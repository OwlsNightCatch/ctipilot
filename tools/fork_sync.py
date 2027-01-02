#!/usr/bin/env python3
"""Run this platform for another organization and keep taking its improvements.

    python3 tools/fork_sync.py init [--apply]     # a fresh copy becomes an empty instance
    python3 tools/fork_sync.py init --adopt [--apply]  # an existing fork becomes one, nothing deleted
    python3 tools/fork_sync.py status             # what upstream has that this instance lacks
    python3 tools/fork_sync.py pull [--ref R]     # take upstream's platform changes, on a branch
    python3 tools/fork_sync.py pull --continue    # after solving the reported conflicts
    python3 tools/fork_sync.py check              # every path classified, no pull touched an instance path

An instance takes the platform and never the intelligence.
`config/fork-manifest.yaml` says which path is which. Guide:
docs/private-deployment.md.

`pull` is not a `git merge`: a merge would bring upstream's entries and its
whole history along. It compares three versions of each platform file (the one
at the last pull, upstream's, this instance's) and writes the result into the
working tree. Upstream is fetched without file contents into a repository of
its own under `.git/`, and only the contents a pull needs are read, so
upstream's entries never enter this instance's history. (A server that does
not filter sends them into that side repository, which is never pushed.)

What a pull does with a file both sides changed:
- text: a three-way merge. A conflict keeps both versions between markers, is
  listed by path and ends the pull with exit 1 before any test runs.
- a config value, a source field, a setting both sides changed: this
  instance's stays, and the line names upstream's.

`pull` commits nothing and pushes nothing. It ends by rendering the profile
into the prompts and running the gate with every test suite, then prints the
commit commands. Never commit a pull together with a fire's output: `check`
fails on a commit that moves the pulled version and touches an instance path.

`init` is a dry run without `--apply`. It deletes only files that are exactly
upstream's. With one file of your own among them it stops and names it, and
`init --adopt` records the upstream commit and leaves every file as it is.

Exit codes: 0 done, 1 something to solve (listed), 2 usage, repository state
or no connection.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts  # noqa: E402
import merge_state  # noqa: E402

MANIFEST = "config/fork-manifest.yaml"
INSTANCE = "config/instance.yaml"
CLASSES = ("platform", "instance", "shared")
MERGES = ("config", "catalogue", "lessons", "json", "by-hand")
# What the running tool needs, taken together from upstream when pull updates itself.
SELF_FILES = ("tools/fork_sync.py", "tools/merge_state.py", "tools/compose_prompts.py")
GIT_MAX = 120    # seconds for a git command on this machine
FETCH_MAX = 180  # seconds for one fetch: 1 to 4 MB, or upstream's whole 110 MB from a server that cannot filter
MARKER = re.compile(r"^(<<<<<<< this instance|>>>>>>> upstream)$", re.M)
MEMORY_INDEX = ".claude/memory/MEMORY.md"

# Per source: true for one deployment only. Everything else is the recipe.
SOURCE_STATE = ("last_successful_fetch", "consecutive_failures", "consecutive_fetch_failures",
                "consecutive_quiet_periods", "contributing_runs")

# The intelligence. No manifest can make it flow, whatever upstream's says.
# A folder's own README.md explains the format and may.
CONTENT = ("entries/", "runs/", "retros/", "intel/", "state/", "threat-model/", "entities/", "work/",
           "docs/audits/")


def is_content(path: str) -> bool:
    return path.startswith(CONTENT) and not re.fullmatch(r"[^/]+/README\.md", path)


class ForkError(RuntimeError):
    """Stops the command with exit 2."""


def _command(args: tuple[str, ...]) -> str:
    """The git command among its options, for a message."""
    return next((a for a in args if a[0] != "-" and "=" not in a), args[0])


def run_git(cwd: Path | str, args: tuple[str, ...], data: bytes | None = None, env: dict | None = None,
            limit: int | None = None) -> subprocess.CompletedProcess:
    """One git command in a process group of its own. git starts more git
    processes, so whatever ends the wait early ends the whole group."""
    limit = limit or GIT_MAX
    p = subprocess.Popen(["git", *args], cwd=cwd, stdin=subprocess.PIPE if data is not None else subprocess.DEVNULL,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, start_new_session=True)
    try:
        out, err = p.communicate(data, timeout=limit)
    except BaseException as exc:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        p.communicate()
        if isinstance(exc, subprocess.TimeoutExpired):
            raise ForkError(f"git {_command(args)} did not end within {limit} s and was stopped") from None
        raise
    return subprocess.CompletedProcess(args, p.returncode, out, err)


def git(root: Path, *args: str, data: bytes | None = None, ok: bool = True, text: bool = True,
        env: dict | None = None, limit: int | None = None):
    p = run_git(root, args, data, env, limit)
    if ok and p.returncode != 0:
        raise ForkError(f"git {_command(args)} failed: {p.stderr.decode('utf-8', 'replace').strip()[-400:]}")
    if not ok:
        return p
    return p.stdout.decode("utf-8", "surrogateescape") if text else p.stdout


# --------------------------------------------------------------------------- manifest

class Manifest:
    """The rules of config/fork-manifest.yaml plus the instance's own paths."""

    def __init__(self, text: str, own: list[str] = ()):  # type: ignore[assignment]
        doc = compose_prompts.parse_yaml_subset(text, source=MANIFEST)
        up = doc.get("upstream") or {}
        self.url, self.branch = up.get("url", ""), up.get("branch") or "main"
        self.rules: list[dict] = doc.get("paths") or []
        self.own = list(own)
        self.problems = self._validate()

    def _validate(self) -> list[str]:
        out, seen = [], set()
        for r in self.rules:
            p, c, m = r.get("path", ""), r.get("class"), r.get("merge")
            if not p or p in seen:
                out.append(f"{MANIFEST}: path {p!r} is empty or stands twice")
            seen.add(p)
            if c not in CLASSES:
                out.append(f"{MANIFEST}: {p}: class {c!r} is none of {', '.join(CLASSES)}")
            if (c == "shared") != bool(m) or (m and m not in MERGES):
                out.append(f"{MANIFEST}: {p}: a shared path, and only one, needs `merge`: {', '.join(MERGES)}")
            if c != "instance" and is_content(p):
                out.append(f"{MANIFEST}: {p}: never flows, its class is instance")
            if c == "shared" and not r.get("why"):
                out.append(f"{MANIFEST}: {p}: a shared path needs its reason (`why`)")
        return out

    @staticmethod
    def _hit(pattern: str, path: str) -> bool:
        return path.startswith(pattern.rstrip("*")) if pattern.endswith(("/", "*")) else path == pattern

    def rule(self, path: str) -> dict | None:
        if is_content(path) or any(self._hit(p, path) for p in self.own):
            return {"path": path, "class": "instance"}
        hits = [r for r in self.rules if self._hit(r["path"], path)]
        return max(hits, key=lambda r: len(r["path"].rstrip("*"))) if hits else None

    def cls(self, path: str) -> str | None:
        r = self.rule(path)
        return r["class"] if r else None


def read_instance(root: Path) -> dict | None:
    """config/instance.yaml, None upstream (the file exists only downstream)."""
    p = root / INSTANCE
    if not p.is_file():
        return None
    doc = compose_prompts.parse_yaml_subset(p.read_text(encoding="utf-8"), source=INSTANCE)
    if not doc.get("synced_commit") or not doc.get("upstream_url"):
        raise ForkError(f"{INSTANCE} needs upstream_url and synced_commit")
    return doc


def need_instance(root: Path) -> dict:
    inst = read_instance(root)
    if inst is None:
        raise ForkError(f"no {INSTANCE}: this is the upstream repository or a copy `init` never ran in")
    return inst


def own_paths(inst: dict | None) -> list[str]:
    own = (inst or {}).get("own_paths") or []
    return [p for p in own if isinstance(p, str) and p.strip("*/ ")]


def load_manifest(root: Path, inst: dict | None) -> Manifest:
    return Manifest((root / MANIFEST).read_text(encoding="utf-8"), own_paths(inst))


# --------------------------------------------------------------------------- upstream

SHALLOW = ("is a shallow clone, and a pull needs upstream's full history. Use the address of a full repository, or "
           "complete the clone with `git -C <its folder> fetch --unshallow`")


def local_shallow(url: str, cwd: Path) -> bool:
    """Whether the address is a folder on this machine that holds a shallow clone."""
    folder = cwd / (url[len("file://"):] if url.startswith("file://") else url)
    if not folder.is_dir():
        return False
    bare = ("--git-dir=.",) if (folder / "HEAD").is_file() else ()
    p = git(folder, *bare, "rev-parse", "--is-shallow-repository", ok=False)
    return p.returncode == 0 and p.stdout.strip() == b"true"


class Upstream:
    """Upstream in a bare repository under .git/, fetched without file contents.

    git must never fetch a missing object here by itself (GIT_NO_LAZY_FETCH).
    With a shallow upstream the parents behind its boundary exist nowhere, and
    each attempt to get one starts the next fetch: 1,400 processes in five
    minutes. So contents come through `prefetch` alone, and a fetch from a
    shallow server ends at once without the branch."""

    def __init__(self, root: Path, url: str, branch: str):
        common = Path(git(root, "rev-parse", "--git-common-dir").strip())
        self.dir = (root / common if not common.is_absolute() else common) / "fork-upstream.git"
        self.url, self.branch = url, branch

    def git(self, *args: str, limit: int | None = None, **kw):
        # named, because git enters a bare repository only by name where safe.bareRepository=explicit is set
        return git(self.dir, "--git-dir=.", *args, env={**os.environ, "GIT_NO_LAZY_FETCH": "1"}, limit=limit, **kw)

    def fetch(self, ref: str | None = None) -> str:
        """Fetch and return the commit of `ref` (default: the upstream branch)."""
        if not (self.dir / "HEAD").is_file():
            self.dir.mkdir(parents=True, exist_ok=True)
            self.git("init", "-q", "--bare", ".")
        if local_shallow(self.url, self.dir):
            raise ForkError(f"upstream {self.url} {SHALLOW}")
        self.git("config", "remote.origin.url", self.url)
        spec = f"+refs/heads/{self.branch}:refs/heads/{self.branch}"
        p = self.git("fetch", "-q", "--filter=blob:none", "origin", spec, "+refs/tags/*:refs/tags/*",
                     ok=False, limit=FETCH_MAX)
        if b"shallow roots are not allowed" in p.stderr:  # git skips the branch and still exits 0
            raise ForkError(f"upstream {self.url} {SHALLOW}")
        if p.returncode != 0:
            raise ForkError(f"cannot fetch {self.url}: {p.stderr.decode('utf-8', 'replace').strip()[-300:]}")
        want = ref or f"refs/heads/{self.branch}"
        got = self.git("rev-parse", "-q", "--verify", want + "^{commit}", ok=False)
        if got.returncode != 0:
            self.git("fetch", "-q", "--filter=blob:none", "origin", f"+{want}:refs/fork/{want}", limit=FETCH_MAX)
            return self.git("rev-parse", f"refs/fork/{want}^{{commit}}").strip()
        return got.stdout.decode().strip()

    def tree(self, commit: str) -> dict[str, tuple[str, str]]:
        """{path: (mode, blob id)}. Needs no file contents."""
        p = self.git("ls-tree", "-r", "-z", commit, ok=False)
        if p.returncode != 0:
            raise ForkError(f"upstream has no commit {commit[:12]}: its history was rewritten, or {INSTANCE} "
                            "names a wrong one. Set synced_commit to the upstream commit this instance is on")
        out = {}
        for rec in p.stdout.decode("utf-8", "surrogateescape").split("\0"):
            if rec:
                meta, path = rec.split("\t", 1)
                mode, kind, oid = meta.split(" ")
                if kind == "blob":
                    out[path] = (mode, oid)
        return out

    def prefetch(self, oids: list[str]) -> None:
        """One request for all contents."""
        if oids:
            self.git("-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "--no-tags",
                     "--no-write-fetch-head", "--filter=blob:none", "origin", "--stdin",
                     data=("\n".join(sorted(set(oids))) + "\n").encode(), ok=False, limit=FETCH_MAX)

    def blob(self, entry: tuple[str, str] | None) -> bytes | None:
        if entry is None:
            return None
        p = self.git("cat-file", "blob", entry[1], ok=False)
        if p.returncode != 0:
            self.prefetch([entry[1]])
            return self.git("cat-file", "blob", entry[1], text=False)
        return p.stdout

    def find_base(self, root: Path) -> str | None:
        """The upstream commit this copy was made from: the newest own commit
        upstream also has, else (a copy without history, such as a template
        repository) an upstream commit with the same files."""
        ups = [ln.split() for ln in self.git("log", "--format=%H %T", self.branch).splitlines()]
        have = {c for c, _ in ups}
        trees: dict[str, str] = {}
        for c, t in ups:
            trees.setdefault(t, c)
        for ln in git(root, "log", "--format=%H %T").splitlines():
            c, t = ln.split()
            if c in have:
                return c
            if t in trees:
                return trees[t]
        return None


# --------------------------------------------------------------------------- merges

def yaml_keys(lines: list[str]) -> dict[tuple, tuple[int, int, str]]:
    """{key path: (first line, line after the last, kind)} for the mappings of
    the config subset. Kinds: map, list, text (block scalar), value. What is
    inside a list belongs to the list."""
    out: dict[tuple, tuple[int, int, str]] = {}

    def blank(ln: str) -> bool:
        return not ln.strip() or ln.lstrip().startswith("#")

    def indent(ln: str) -> int:
        return len(ln) - len(ln.lstrip(" "))

    def mapping(i: int, ind: int, parent: tuple) -> int:
        last = i
        while i < len(lines):
            if blank(lines[i]):
                i += 1
                continue
            if indent(lines[i]) < ind:
                break
            m = re.match(r"\s*([A-Za-z_]\w*)\s*:\s*(.*)$", lines[i])
            if not m:
                raise ForkError(f"cannot read the config line {lines[i]!r}")
            path, val, start, kind = parent + (m.group(1),), m.group(2).strip(), i, "value"
            out[path] = (start, start + 1, kind)  # keeps the file's order, set again below
            i += 1
            if val in ("|", ""):
                j = i
                while j < len(lines) and (blank(lines[j]) if val == "" else not lines[j].strip()):
                    j += 1
                kind = "text" if val == "|" else "list" if lines[j].lstrip().startswith("- ") else "map"
                if kind == "map":
                    i = mapping(j, indent(lines[j]), path)
                else:
                    end = i
                    while i < len(lines) and (blank(lines[i]) or indent(lines[i]) > ind):
                        i += 1
                        end = i if lines[i - 1].strip() and (kind == "text" or not blank(lines[i - 1])) else end
                    i = end
            elif val == "[]":
                kind = "list"
            last = i
            out[path] = (start, last, kind)
        return last

    mapping(0, 0, ())
    return out


_SETTING = re.compile(r"^\s*[A-Za-z_]\w*\s*:\s*(true|false|-?\d+(\.\d+)?)\s*$")


def _emptied(lines: list[str], keys: dict, path: tuple) -> list[str]:
    """The block of one key with its values removed. true, false and numbers
    stay: they are settings of the feature, not facts about an organization."""
    start, end, kind = keys[path]
    head = re.match(r"(\s*[A-Za-z_]\w*\s*:)", lines[start]).group(1)
    if kind == "map":
        out, at = [lines[start]], start + 1
        for sub in [p for p in keys if p[:-1] == path]:
            out += lines[at:keys[sub][0]] + _emptied(lines, keys, sub)
            at = keys[sub][1]
        return out
    if kind == "list":
        return [head + " []"]
    if kind == "value" and _SETTING.search(lines[start]):
        return [lines[start]]
    return [head + ' ""']


def merge_config(base: str, ours: str, theirs: str) -> tuple[str, list[str]]:
    """The instance's file plus every key upstream added since the last pull.
    → (text, notes). A key the instance removed stays removed."""
    t_lines = theirs.splitlines()
    t_keys, b_keys = yaml_keys(t_lines), yaml_keys(base.splitlines())
    lines, notes = ours.splitlines(), []
    for path in t_keys:
        o_keys = yaml_keys(lines)
        parent = path[:-1]
        if path in o_keys or path in b_keys or (parent and o_keys.get(parent, (0, 0, ""))[2] != "map"):
            continue
        start = t_keys[path][0]
        lead = start
        while lead > 0 and (not t_lines[lead - 1].strip() or t_lines[lead - 1].lstrip().startswith("#")):
            lead -= 1
        sibs = [p for p in t_keys if p[:-1] == parent]
        before = [p for p in sibs[:sibs.index(path)] if p in o_keys]
        at = o_keys[before[-1]][1] if before else o_keys[parent][0] + 1 if parent else 0
        block = _emptied(t_lines, t_keys, path)
        lines[at:at] = t_lines[lead:start] + block
        as_set = [ln.strip() for ln in block if _SETTING.search(ln)]
        notes.append(f"new key `{'.'.join(path)}`, " + (
            f"with upstream's setting {', '.join(as_set)}: check that you want it" if as_set
            else "empty: set it if you want the feature"))
    for path in yaml_keys(lines):
        if path in b_keys and path not in t_keys and path[:-1] in {*t_keys, ()}:
            notes.append(f"upstream retired `{'.'.join(path)}`: remove it from your file")
    return "\n".join(lines) + "\n", notes


def set_value(text: str, path: tuple, value: str) -> str:
    """Replace one value of a config file, comments untouched."""
    lines = text.splitlines()
    span = yaml_keys(lines).get(path)
    if span:
        head = re.match(r"(\s*[A-Za-z_]\w*\s*:)", lines[span[0]]).group(1)
        lines[span[0]:span[1]] = [f'{head} "{value}"']
    return "\n".join(lines) + "\n"


def _moved(base, ours, theirs) -> bool:
    return ours != theirs and ours != base and theirs != base


def merge_catalogue(base: str, ours: str, theirs: str) -> tuple[str, list[str]]:
    """sources.json: recipes three-way per source and field, read state always
    this instance's, a source the instance removed stays removed."""
    b, o, t = (json.loads(x) for x in (base or '{"sources": []}', ours, theirs))
    state = {s["id"]: {k: s[k] for k in SOURCE_STATE if k in s} for s in o["sources"]}
    ids = {side: {s["id"]: s for s in doc["sources"]} for side, doc in (("b", b), ("o", o), ("t", t))}
    gone = set(ids["b"]) - set(ids["o"])
    notes = []
    for sid, rec in ids["o"].items():
        tr, br = ids["t"].get(sid), ids["b"].get(sid, {})
        for k in sorted(set(rec) | set(tr or {})) if tr else ():
            if k not in SOURCE_STATE and k != "notes" and _moved(br.get(k), rec.get(k), tr.get(k)):
                notes.append(f"{sid}.{k}: both changed it, kept yours {json.dumps(rec.get(k), ensure_ascii=False)}, "
                             f"upstream has {json.dumps(tr.get(k), ensure_ascii=False)}")
    for doc in (b, o, t):
        doc["sources"] = [{k: v for k, v in s.items() if k not in SOURCE_STATE}
                          for s in doc["sources"] if s["id"] not in gone]
    dump = lambda d: json.dumps(d, ensure_ascii=False)  # noqa: E731
    style = merge_state._json_style(ours)
    out = json.loads(merge_state.merge_sources(dump(b), dump(o), dump(t)))
    new = [s["id"] for s in out["sources"] if s["id"] not in state]
    order = {k: i for i, k in enumerate(next(iter(ids["o"].values()), {}))}
    for i, s in enumerate(out["sources"]):
        s.update(state.get(s["id"], FRESH_STATE))
        keys = ids["o"].get(s["id"], ids["t"].get(s["id"], {}))
        rank = {k: n for n, k in enumerate(keys)} or order
        out["sources"][i] = {k: s[k] for k in sorted(s, key=lambda k: rank.get(k, len(rank)))}
    out["last_updated"] = o.get("last_updated")
    if new:
        notes.append(f"{len(new)} new source(s): {', '.join(new[:8])}{' ...' if len(new) > 8 else ''}")
    dropped = sorted(set(state) - {s["id"] for s in out["sources"]})
    if dropped:
        notes.append(f"{len(dropped)} source(s) upstream removed: {', '.join(dropped[:8])}")
    return merge_state._json_dump(out, style), notes


FRESH_STATE = {"last_successful_fetch": None, "consecutive_failures": 0,
               "consecutive_fetch_failures": 0, "consecutive_quiet_periods": 0}


def merge_json(base: str, ours: str, theirs: str) -> tuple[str, list[str]]:
    """settings.json: key by key, a list keeps both sides' additions and removals."""
    notes: list[str] = []
    none = object()

    def go(b, o, t, at: str):
        if o == t or t == b:
            return o
        if o == b:
            return t
        if isinstance(o, dict) and isinstance(t, dict):
            b = b if isinstance(b, dict) else {}
            out = {k: go(b.get(k, none), o.get(k, none), t.get(k, none), f"{at}.{k}" if at else k)
                   for k in [*o, *(k for k in t if k not in o)]}
            return {k: v for k, v in out.items() if v is not none}
        if isinstance(o, list) and isinstance(t, list):
            b = b if isinstance(b, list) else []
            return [x for x in o if x in t or x not in b] + [x for x in t if x not in o and x not in b]
        notes.append(f"{at}: both changed it, kept yours, upstream has "
                     + ("removed it" if t is none else json.dumps(t)))
        return o

    doc = go(json.loads(base or "{}"), json.loads(ours), json.loads(theirs), "")
    return merge_state._json_dump(doc, merge_state._json_style(ours)), notes


_BLOCK = re.compile(r"^(<!-- ORG-PROFILE:BEGIN (\S+) -->\n)(.*?)(^<!-- ORG-PROFILE:END \2 -->$)", re.M | re.S)


def swap_blocks(text: str, bodies: dict[str, str]) -> str:
    """`text` with its ORG-PROFILE blocks filled from `bodies`, so a
    comparison sees the prompt and not the profile rendered into it."""
    return _BLOCK.sub(lambda m: m.group(1) + bodies.get(m.group(2), m.group(3)) + m.group(4), text)


def block_bodies(text: str) -> dict[str, str]:
    return {m.group(2): m.group(3) for m in _BLOCK.finditer(text)}


def merge_text(base: bytes, ours: bytes, theirs: bytes, union: bool = False) -> tuple[bytes, bool]:
    """git's three-way merge → (content, conflict)."""
    with tempfile.TemporaryDirectory() as td:
        names = []
        for name, data in (("ours", ours), ("base", base), ("theirs", theirs)):
            Path(td, name).write_bytes(data)
            names.append(name)
        p = run_git(td, ("merge-file", "-p", *(["--union"] if union else []), "-L", "this instance",
                         "-L", "last pull", "-L", "upstream", *names))
        if p.returncode >= 128 or p.returncode < 0:  # a binary file
            return ours, True
        return p.stdout, p.returncode != 0


def _index_keys(lines: list[str]) -> dict[str, str]:
    """{linked file: line} of the index entries, by the first link of a line."""
    out: dict[str, str] = {}
    for ln in lines:
        m = re.search(r"\]\(([^)/:]+\.md)\)", ln) if ln.startswith("- ") else None
        if m:
            out.setdefault(m.group(1), ln)
    return out


def merge_index(base: str, ours: str, theirs: str) -> str:
    """The memory index: one line per linked file, so a line pruned here never
    comes back beside a reworded neighbour. A line both sides changed stays ours."""
    b, o, t = (_index_keys(x.splitlines()) for x in (base, ours, theirs))
    lines, prev = [], None
    drop = {ln for k, ln in o.items() if k in b and k not in t and ln == b[k]}
    for ln in ours.splitlines():
        if ln not in drop:
            key = next((k for k, x in o.items() if x == ln), None)
            lines.append(t[key] if key in t and ln == b.get(key) else ln)
    for key, ln in t.items():
        if key in o:
            prev = lines.index(ln if o[key] == b.get(key) else o[key])
        elif key not in b:
            prev = len(lines) if prev is None else prev + 1
            lines.insert(prev, ln)
    return "\n".join(lines) + "\n"


def prune_index(root: Path) -> None:
    """Drop the memory index lines whose files this instance does not have."""
    p = root / MEMORY_INDEX
    if not p.is_file():
        return
    kept = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        links = re.findall(r"\]\(([^)/:]+\.md)\)", ln)
        if not (ln.startswith("- ") and links and not any((p.parent / x).is_file() for x in links)):
            kept.append(ln)
    p.write_text("\n".join(kept) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- pull

class Result:
    def __init__(self) -> None:
        self.taken: list[str] = []      # written, removed or merged clean
        self.conflicts: list[str] = []  # markers in the file, or a choice only a person makes
        self.notes: list[str] = []      # settled for the instance, upstream's value named
        self.by_hand: list[str] = []


def changed_paths(man: Manifest, base: dict, theirs: dict) -> list[str]:
    return sorted(p for p in {*base, *theirs} if base.get(p) != theirs.get(p) and man.cls(p) != "instance")


def merge_one(rule: dict, path: str, b: bytes | None, o: bytes | None, t: bytes | None,
              res: Result) -> bytes | None:
    """The new content of one file this instance holds. None removes it."""
    kind = rule.get("merge") or "text"
    if path.endswith(".md") and b"ORG-PROFILE:BEGIN" in (o or b""):
        mine = block_bodies(o.decode("utf-8"))
        b, t = (x and swap_blocks(x.decode("utf-8"), mine).encode() for x in (b, t))
    if compose_prompts.harness_generated(path):
        # Generated for one harness from agents/, AGENTS.md and config/harnesses.yaml (docs/adr/0090). Upstream's
        # copy is taken as it is, and the compose step of the pull writes the file again from this instance's own
        # sources. A change made here by hand belongs in the source, so it is said and not merged. The `tools:` line
        # is left out of that comparison: it holds this instance's intel providers.
        own = [re.sub(rb"(?m)^tools:.*$", b"", x) for x in (b, o) if x is not None]
        if len(own) == 2 and own[0] != own[1] and o != t:
            res.notes.append(f"{path}: generated, and changed here by hand. The pull writes it again from its sources: "
                             "put your change into agents/, AGENTS.md or config/harnesses.yaml")
        return t
    if path in compose_prompts.AGENT_ROLES and o and (grants := compose_prompts.line_grants(o.decode("utf-8"))):
        # The `capabilities:` line holds this instance's intel providers (docs/adr/0086), composed like a block: the
        # other two sides get the same grants, so only upstream's change of the capabilities themselves is merged.
        b, t = (x and compose_prompts.compose_capabilities_line(x.decode("utf-8"), grants, path).encode() for x in (b, t))
    if o == t or t == b:
        return o
    if t is None:
        if o != b:
            res.conflicts.append(f"{path}: upstream removed or renamed it, you changed it. It stays as yours: "
                                 "move your change to the new place or delete the file")
            return o
        return None
    if path == MEMORY_INDEX:
        return merge_index(*((x or b"").decode("utf-8") for x in (b, o, t))).encode()
    if o == b and kind in ("text", "lessons", "json"):
        return t
    if kind in ("config", "catalogue", "json"):
        fn = {"config": merge_config, "catalogue": merge_catalogue, "json": merge_json}[kind]
        text, notes = fn((b or b"").decode("utf-8"), o.decode("utf-8"), t.decode("utf-8"))
        res.notes += [f"{path}: {n}" for n in notes]
        return text.encode()
    merged, conflict = merge_text(b or b"", o, t, union=kind == "lessons")
    if conflict and kind != "lessons":
        res.conflicts.append(f"{path}: " + ("both changed it, and it is no text: yours stays, compare by hand"
                                            if merged == o else "both changed the same lines, solve the markers"))
    return merged


def drop_empty(d: Path, root: Path) -> None:
    while d != root and d.is_dir() and not any(d.iterdir()):
        d.rmdir()
        d = d.parent


def apply_pull(root: Path, up: Upstream, man: Manifest, base: dict, theirs: dict, by_hand: bool) -> Result:
    res = Result()
    # removals first: a folder can become a file and the other way round
    todo = sorted(changed_paths(man, base, theirs), key=lambda p: p in theirs)
    up.prefetch([x[p][1] for p in todo for x in (base, theirs) if p in x])
    for path in todo:
        rule = man.rule(path)
        if rule is None:
            res.conflicts.append(f"{path}: upstream ships it unclassified, not taken")
            continue
        f = root / path
        if path in theirs and (f.is_dir() or any(d.is_file() for d in f.parents if d != root)):
            res.conflicts.append(f"{path}: a file at upstream and a folder here, or the other way round. Not taken")
            continue
        ours = f.read_bytes() if f.is_file() else None
        b, t = up.blob(base.get(path)), up.blob(theirs.get(path))
        if rule.get("merge") == "by-hand" and not by_hand:
            if ours != t:
                res.by_hand.append(path)
            continue
        if ours is None:
            if b is not None:  # this instance deleted it
                if t is not None:
                    res.notes.append(f"{path}: you removed it, upstream changed it, not taken")
                continue
            if rule.get("merge") == "config":
                keys = yaml_keys(t.decode("utf-8").splitlines())
                res.notes.append(f"{path}: a new config file with {len(keys)} key(s), check its values")
            new = t
        else:
            new = merge_one(rule, path, b, ours, t, res)
        if new is None:
            f.unlink()
            drop_empty(f.parent, root)
        elif new != ours:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(new)
        if path in theirs and f.is_file():
            f.chmod(0o755 if theirs[path][0] == "100755" else 0o644)
        if new != ours:
            res.taken.append(path)
    return res


CHANGELOG_HEAD = re.compile(r"^##\s+v?(\d+)\.(\d+)\s+—\s*(.*)$", re.M)


def newest_version(changelog: str) -> str:
    m = CHANGELOG_HEAD.search(changelog)
    return f"{m.group(1)}.{m.group(2)}" if m else ""


def entries_since(changelog: str, version: str) -> list[str]:
    since = tuple(int(x) for x in version.split(".")) if re.fullmatch(r"\d+\.\d+", version or "") else (0, 0)
    return [f"{m.group(1)}.{m.group(2)} {m.group(3)}" for m in CHANGELOG_HEAD.finditer(changelog)
            if (int(m.group(1)), int(m.group(2))) > since]


def changed_files(root: Path) -> list[str]:
    """Every path that differs from HEAD, untracked ones included."""
    out, recs = [], iter(git(root, "status", "--porcelain", "-z", "-uall").split("\0"))
    for rec in recs:
        if rec:
            out.append(rec[3:])
            if rec[0] in "RC":
                out.append(next(recs))
    return out


def _newer_self(root: Path, up: Upstream, base: dict, theirs: dict) -> Path | None:
    """Upstream's version of this tool in a temporary folder, when it moved.
    The manifest that comes with it may name classes this version cannot
    handle. A copy the instance changed itself is used as it is."""
    if all(base.get(p) == theirs.get(p) for p in SELF_FILES) or any(p not in theirs for p in SELF_FILES):
        return None
    if any((root / p).read_bytes() != up.blob(base.get(p)) for p in SELF_FILES):
        return None
    td = Path(tempfile.mkdtemp(prefix="fork-sync-"))
    for p in SELF_FILES:
        (td / p).parent.mkdir(parents=True, exist_ok=True)
        (td / p).write_bytes(up.blob(theirs[p]))
    return td


def cmd_pull(root: Path, a) -> int:
    inst = need_instance(root)
    if getattr(a, "continue"):
        return finish_pull(root, inst, a.no_gate)
    if changed_files(root):
        raise ForkError("the working tree has changes: commit or stash them first, a pull must be reviewable alone")
    up = Upstream(root, a.upstream or inst["upstream_url"], inst.get("upstream_branch") or "main")
    tip = up.fetch(a.ref)
    base_c = inst["synced_commit"]
    if tip == base_c:
        print(f"pull: nothing new, this instance is at {tip[:12]}")
        return 0
    base, theirs = up.tree(base_c), up.tree(tip)
    if not a.self_updated:
        newer = _newer_self(root, up, base, theirs)
        if newer:
            print("pull: upstream changed this tool, running its version", flush=True)
            return subprocess.run([sys.executable, str(newer / SELF_FILES[0]), "--root", str(root), "pull",
                                   "--self-updated", *(["--ref", a.ref] if a.ref else []),
                                   *(["--upstream", a.upstream] if a.upstream else []),
                                   *(["--by-hand"] if a.by_hand else []),
                                   *(["--no-gate"] if a.no_gate else [])]).returncode
    man = Manifest(up.blob(theirs[MANIFEST]).decode("utf-8") if MANIFEST in theirs
                   else (root / MANIFEST).read_text(encoding="utf-8"), own_paths(inst))
    if man.problems:
        raise ForkError("upstream's manifest does not hold: " + "; ".join(man.problems[:3]))
    branch = git(root, "rev-parse", "--abbrev-ref", "HEAD").strip()
    prefix = _own_git(root).branch_prefix  # the instance's own fire branches, `claude/` unless it names another
    if not branch.startswith(prefix):
        branch = f"{prefix}upstream-{tip[:10]}"
        there = git(root, "rev-list", "--count", f"HEAD..refs/heads/{branch}", "--", ok=False)
        if there.returncode == 0 and there.stdout.strip() != b"0":
            raise ForkError(f"{branch} already holds this pull with commits of its own: publish that branch, or delete "
                            f"it with `git branch -D {branch}` to pull again")
        git(root, "checkout", "-q", "-B", branch)
    res = apply_pull(root, up, man, base, theirs, a.by_hand)
    prune_index(root)
    log = up.blob(theirs.get("prompts/CHANGELOG.md")) or b""
    version = newest_version(log.decode("utf-8"))
    old_version = inst.get("synced_version") or ""
    text = (root / INSTANCE).read_text(encoding="utf-8")
    for key, val in (("synced_commit", tip), ("synced_version", version), ("synced_at", _today())):
        text = set_value(text, (key,), val)
    (root / INSTANCE).write_text(text, encoding="utf-8")
    skipped = sum(1 for p in {*base, *theirs} if base.get(p) != theirs.get(p) and man.cls(p) == "instance")
    print(f"pull: v{old_version or '?'} → v{version or '?'} ({base_c[:10]} → {tip[:10]}) on {branch}")
    print(f"  taken: {len(res.taken)} platform file(s){_by_folder(res.taken)}")
    print(f"  left at upstream: {skipped} changed file(s) of its own content")
    _show("yours stayed, check whether it still fits", res.notes)
    _show("apply by hand, a session's token cannot push a workflow (`status` keeps listing them, "
          "`pull --by-hand` writes them)", res.by_hand)
    _show("CONFLICTS", res.conflicts)
    if res.conflicts:
        print("pull: solve them in the files, then `python3 tools/fork_sync.py pull --continue`. "
              "To drop the pull, its new files included: `git stash -u`")
        return 1
    return finish_pull(root, read_instance(root), a.no_gate)


def _by_folder(paths: list[str]) -> str:
    counts: dict[str, int] = {}
    for p in paths:
        top = p.split("/", 1)[0]
        counts[top] = counts.get(top, 0) + 1
    return " (" + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ")" if counts else ""


def _show(title: str, lines: list[str]) -> None:
    if lines:
        print(f"  {title}:")
        print("\n".join(f"    - {ln}" for ln in lines))


def finish_pull(root: Path, inst: dict, no_gate: bool) -> int:
    """Render the profile, run the suites, the gate and the site build, print the commit."""
    left = [p for p in changed_files(root) if (root / p).is_file()
            and MARKER.search((root / p).read_text(encoding="utf-8", errors="replace"))]
    if left:
        print("pull: conflict markers left in " + ", ".join(left))
        return 1
    steps = [("compose", ["tools/compose_prompts.py", "--write", "--quiet"])]
    if not no_gate:
        steps += [("gate with every test suite", ["tools/check_run.py", "--all", "--no-link-check"]),
                  ("site build", ["site/build.py"])]
    bad = 0
    for name, cmd in steps:
        p = subprocess.run([sys.executable, *cmd], cwd=root, capture_output=True, text=True)
        print(f"pull: {name}: " + ("ok" if p.returncode == 0 else f"exit {p.returncode}"))
        if p.returncode != 0:
            bad = 1
            print("\n".join("    " + ln for ln in (p.stdout + p.stderr).splitlines()[-25:]))
    problems = check(root)
    _show("check", problems)
    if bad or problems:
        print("pull: nothing committed. Fix this, then `python3 tools/fork_sync.py pull --continue`")
        return 1
    gd = Path(git(root, "rev-parse", "--git-dir").strip())
    listing = (root / gd if not gd.is_absolute() else gd) / "fork-pull-paths"
    names = changed_files(root)
    listing.write_text("\n".join(names) + "\n", encoding="utf-8")
    print(f"pull: {len(names)} file(s) to commit. Read `git diff`, then:\n"
          f"  git add --pathspec-from-file={listing}\n"
          f"  git commit -m \"upstream: platform v{inst.get('synced_version')} ({inst['synced_commit'][:10]})\"\n"
          f"  git push -u {_own_git(root).push_remote} {git(root, 'rev-parse', '--abbrev-ref', 'HEAD').strip()}")
    return 0


# --------------------------------------------------------------------------- status

def cmd_status(root: Path, a) -> int:
    inst = need_instance(root)
    up = Upstream(root, a.upstream or inst["upstream_url"], inst.get("upstream_branch") or "main")
    tip, base_c = up.fetch(a.ref), inst["synced_commit"]
    base, theirs = up.tree(base_c), up.tree(tip)
    man = Manifest(up.blob(theirs[MANIFEST]).decode("utf-8") if MANIFEST in theirs
                   else (root / MANIFEST).read_text(encoding="utf-8"), own_paths(inst))
    todo = changed_paths(man, base, theirs)
    flow = [p for p in todo if (man.rule(p) or {}).get("merge") != "by-hand"]
    workflows = []
    for p in sorted(p for p in theirs if (man.rule(p) or {}).get("merge") == "by-hand"):
        f = root / p
        oid = git(root, "hash-object", str(f)).strip() if f.is_file() else None
        if oid != theirs[p][1]:
            workflows.append(p + ("" if oid else " (missing here)"))
    print(f"status: this instance is at v{inst.get('synced_version') or '?'} ({base_c[:10]}, pulled "
          f"{inst.get('synced_at') or '?'}), upstream at {tip[:10]}")
    if tip != base_c:
        log = up.blob(theirs.get("prompts/CHANGELOG.md")) or b""
        _show("upstream CHANGELOG since then", entries_since(log.decode("utf-8"), inst.get("synced_version") or ""))
        print(f"  a pull brings {len(flow)} file(s){_by_folder(flow)}")
        mark = {True: "M", False: "-"}
        shown = flow if a.paths else flow[:30]
        print("\n".join(f"    {'A' if p not in base else mark[p in theirs]} {p}" for p in shown))
        if len(flow) > len(shown):
            print(f"    ... {len(flow) - len(shown)} more (--paths)")
    _show("workflow files that differ from upstream's (apply by hand, or name them in own_paths)", workflows)
    if tip == base_c:
        print("status: nothing to pull")
    return 0


# --------------------------------------------------------------------------- check

def tracked(root: Path) -> list[str]:
    return [p for p in git(root, "ls-files", "-z", "-co", "--exclude-standard").split("\0") if p]


def check(root: Path) -> list[str]:
    """Every problem as one line, empty when the split holds."""
    inst = read_instance(root)
    man = load_manifest(root, inst)
    out = list(man.problems)
    tops = sorted({p for p in tracked(root) if man.cls(p) is None})
    out += [f"{p}: no line of {MANIFEST} covers it. Say whether it flows downstream"
            + (f", or name it in own_paths of {INSTANCE}" if inst else "") for p in tops[:20]]
    if inst is None:
        return out
    for c, hit in mixed_pulls(root):
        if not on_main(root, c):
            out.append(f"commit {c[:10]} pulled upstream and changed {len(hit)} path(s) of this instance: "
                       + ", ".join(hit[:3]) + ". Commit them apart before you publish")
    head = _instance_at(root, "HEAD")
    if head and head.get("synced_commit") != inst["synced_commit"]:
        was = Manifest((root / MANIFEST).read_text(encoding="utf-8"), own_paths(head))
        hit = [n for n in changed_files(root) if n != INSTANCE and was.cls(n) == "instance"]
        if hit:
            out.append(f"an uncommitted pull stands beside {len(hit)} changed path(s) of this instance: "
                       + ", ".join(hit[:3]) + ". Commit them apart")
    return out


def _instance_at(root: Path, commit: str) -> dict | None:
    p = git(root, "show", f"{commit}:{INSTANCE}", ok=False)
    return compose_prompts.parse_yaml_subset(p.stdout.decode("utf-8"), source=INSTANCE) if p.returncode == 0 else None


def mixed_pulls(root: Path) -> list[tuple[str, list[str]]]:
    """[(commit, paths)] of the pulls that also changed what this instance owns:
    a pull stands alone. Each is judged by the rules it ran under, its own
    manifest and the own_paths before it. A path named there later is no
    mixture. A commit that sets synced_commit back is a revert, no pull."""
    log = git(root, "log", "--no-merges", "--reverse", "--format=%H", "-G^synced_commit:", "--", INSTANCE).split()
    seen, out = set(), []
    for c in log:
        now, before = _instance_at(root, c), _instance_at(root, f"{c}^")
        at = (now or {}).get("synced_commit")
        if now and before and at not in seen and before.get("synced_commit") != at:
            text = git(root, "show", f"{c}:{MANIFEST}", ok=False)
            man = Manifest(text.stdout.decode("utf-8") if text.returncode == 0
                           else (root / MANIFEST).read_text(encoding="utf-8"), own_paths(before))
            names = git(root, "diff-tree", "--no-commit-id", "--name-only", "-r", "-z", c).split("\0")
            hit = [n for n in names if n and n != INSTANCE and man.cls(n) == "instance"]
            if hit:
                out.append((c, hit))
        seen |= {at, (before or {}).get("synced_commit")}
    return out


def on_main(root: Path, commit: str) -> bool:
    """Whether the published main branch holds the commit: then nobody can fix it."""
    return git(root, "merge-base", "--is-ancestor", commit, _own_git(root).ref(push=True), ok=False).returncode == 0


def _own_git(root: Path):
    """The instance's own remotes, main branch and branch prefix (tools/gitconf.py).
    Never upstream's: that address stands in config/instance.yaml."""
    import gitconf  # noqa: PLC0415
    return gitconf.resolve(root)


def cmd_check(root: Path, a) -> int:
    problems = check(root)
    for p in problems:
        print(f"check: {p}")
    for c, hit in mixed_pulls(root) if (root / INSTANCE).is_file() else ():
        if on_main(root, c):
            print(f"check: note: the published commit {c[:10]} mixed a pull with {', '.join(hit[:3])}. Nothing to do")
    if not problems:
        role = "instance" if (root / INSTANCE).is_file() else "upstream"
        print(f"check: ok ({role}, {len(tracked(root))} paths classified)")
    return 1 if problems else 0


# --------------------------------------------------------------------------- init

BACKLOG_ROW = re.compile(r"^\| 20\d\d-", re.M)


def _today() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _empty_json(text: str) -> str:
    """The same document without its records: every list and mapping at the top
    empty, every `last_*` stamp gone, versions and descriptions kept."""
    doc = {k: type(v)() if isinstance(v, (list, dict)) else None if k.startswith("last_") else v
           for k, v in json.loads(text).items()}
    return json.dumps(doc, indent=1, ensure_ascii=False) + "\n"


def emptied(path: str):
    """How `init` empties a file the tools expect to exist, None for a file it removes."""
    if re.fullmatch(r"state/[^/]+\.json", path):
        return _empty_json
    if path == "state/coverage_backlog.md":
        return lambda t: "".join(ln for ln in t.splitlines(keepends=True) if not BACKLOG_ROW.match(ln))
    if path == "entities/registry.yaml":
        return lambda t: "schema: 1\nentities:\n"  # no `[]`: the first record is appended below this line
    return None


README = """# {name}

An instance of the [ctipilot]({upstream}) threat-intelligence platform. Autonomous agents research, verify and publish
findings for one organization. The content of this repository is AI-generated and has no human review before
publication.

Rewrite this page for your readers: it is the site's About page.

- Configuration: `config/org-profile.yaml` (the organization) and `config/branding.yaml` (the site).
- Running it: [docs/operating.md](docs/operating.md).
- Taking platform updates: [docs/private-deployment.md](docs/private-deployment.md).
"""

INSTANCE_TEXT = """# This repository is an instance of the platform at upstream_url.
# Written by tools/fork_sync.py. You edit own_paths only.
#
# synced_*    the upstream state this instance holds, moved by `fork_sync.py pull`.
# own_paths   paths that are yours although upstream ships them or knows
#             nothing of them. A pull never touches one, and `check` accepts
#             it. A line ending in / or * covers everything that starts with it.
#             Example: a deploy workflow you replaced
#   - ".github/workflows/deploy-site.yml"

upstream_url: "{url}"
upstream_branch: "{branch}"
synced_commit: "{commit}"
synced_version: "{version}"
synced_at: "{today}"
own_paths: []
"""


def same_repo(a: str, b: str) -> bool:
    """Whether two addresses name one repository: the last two parts of the
    path decide, so ssh, www and a proxy in front change nothing."""
    x, y = (tuple(re.split(r"[/:]", re.sub(r"\.git$", "", u.strip().rstrip("/")).lower())[-2:]) for u in (a, b))
    return len(x) == 2 and x == y


def adopt(root: Path, up: Upstream, theirs: dict, url: str, branch: str, base: str, unknown: list[str],
          apply: bool) -> int:
    """Make an existing fork an instance: write its config/instance.yaml, change no other file."""
    own = sorted({p.split("/", 1)[0] + "/" if "/" in p else p for p in unknown})
    version = newest_version((up.blob(theirs.get("prompts/CHANGELOG.md")) or b"").decode("utf-8"))
    print(f"init: adopt this fork at upstream v{version or '?'} ({base[:10]}). Every file stays, {INSTANCE} is written")
    _show("paths upstream does not know, into own_paths", own)
    same = []
    for rel, key in (("config/branding.yaml", ("site", "url")), ("config/branding.yaml", ("site", "github_repo")),
                     ("config/branding.yaml", ("analytics", "provider")), ("config/org-profile.yaml", ("deployment", "site_url"))):
        was, f = up.blob(theirs.get(rel)), root / rel
        both = [x.splitlines() for x in ((was or b"").decode("utf-8"), f.read_text(encoding="utf-8") if f.is_file() else "")]
        spans = [yaml_keys(x).get(key) for x in both]
        if all(spans) and both[0][spans[0][0]] == both[1][spans[1][0]] and not both[0][spans[0][0]].endswith((' ""', '"none"')):
            same.append(f"{rel}: {'.'.join(key)}")
    _show("still upstream's value, set your own", same)
    if not apply:
        print("init: dry run, nothing written. Run it with --apply")
        return 0
    text = INSTANCE_TEXT.format(url=url, branch=branch, commit=base, version=version, today=_today())
    if own:
        text = text.replace("own_paths: []", "own_paths:\n" + "\n".join(f'  - "{p}"' for p in own))
    (root / INSTANCE).write_text(text, encoding="utf-8")
    print("init: done. Commit it, then `python3 tools/fork_sync.py pull`")
    return 0


def cmd_init(root: Path, a) -> int:
    if (root / INSTANCE).is_file():
        raise ForkError(f"{INSTANCE} exists: this is an instance already, use `pull`")
    man = load_manifest(root, None)
    if man.problems:
        raise ForkError("; ".join(man.problems[:3]))
    url, branch = a.upstream or man.url, man.branch
    files = [p for p in git(root, "ls-files", "-z").split("\0") if p]
    unknown = [p for p in files if man.cls(p) is None]
    if unknown and not a.adopt:
        raise ForkError(f"unclassified paths, init would not know what to do with them: {', '.join(unknown[:5])}")
    import gitconf  # noqa: PLC0415
    own = _own_git(root).push_remote  # where this copy's pushes go: `origin` unless the deployment names another
    origin = gitconf.remote_address(root, own, push=True)
    if a.apply and same_repo(origin, url):
        raise ForkError(f"`{own}` names the upstream repository, so a push would change it. Point {own} at yours "
                        f"first: git remote rename {own} upstream && git remote add {own} <your repository>")
    if a.apply and changed_files(root):
        raise ForkError("the working tree has changes: commit or stash them first")
    up = Upstream(root, url, branch)
    up.fetch()
    base = a.base or up.find_base(root) or ""
    if not base:
        raise ForkError("cannot tell which upstream commit this copy was made from: name it with --base <commit>")
    if not re.fullmatch(r"[0-9a-f]{40}", base):
        raise ForkError("--base takes the full 40-character commit id")
    theirs = up.tree(base)
    if a.adopt:
        return adopt(root, up, theirs, url, branch, base, unknown, a.apply)
    remove = [p for p in files if man.cls(p) == "instance" and not emptied(p) and p != "README.md"
              and not p.endswith("/.gitkeep")]
    empty = [p for p in files if man.cls(p) == "instance" and emptied(p)]
    oids = {}
    for rec in git(root, "ls-files", "-s", "-z").split("\0"):
        if rec:
            meta, path = rec.split("\t", 1)
            oids[path] = meta.split(" ")[1]
    lost = [p for p in [*remove, *empty, "README.md"] if p in oids and oids[p] != theirs.get(p, ("", ""))[1]]
    if lost:
        _show(f"{len(lost)} file(s) that upstream does not have like this", lost)
        raise ForkError("init empties a fresh copy, and these files would be lost. For a fork that keeps its content "
                        "run `init --adopt`. For an empty instance start from a fresh clone")
    print(f"init: remove {len(remove)} file(s) of upstream's content{_by_folder(remove)}")
    print(f"      empty  {', '.join(empty)}")
    print("      reset  the read state of every source, README.md, the memory index, site address and analytics "
          "in config/")
    print(f"      keep   {len(files) - len(remove) - len(empty)} platform file(s), write {INSTANCE}")
    if not a.apply:
        print("init: dry run, nothing written. Run it with --apply")
        return 0
    for p in remove:
        (root / p).unlink()
    for d in {(root / p).parent for p in remove}:
        drop_empty(d, root)
    for p in empty:
        f = root / p
        f.write_text(emptied(p)(f.read_text(encoding="utf-8")), encoding="utf-8")
    src = root / "sources/sources.json"
    if src.is_file():
        text = src.read_text(encoding="utf-8")
        doc = json.loads(text)
        for s in doc["sources"]:
            for k in SOURCE_STATE:
                if k in s:
                    s[k] = FRESH_STATE.get(k)
                    if s[k] is None and k != "last_successful_fetch":
                        del s[k]
        src.write_text(merge_state._json_dump(doc, merge_state._json_style(text)), encoding="utf-8")
    prune_index(root)
    slug = re.search(r"(?i)github\.com[:/]([\w.-]+/[\w.-]+?)(?:\.git)?/?$", origin)
    values = {"config/org-profile.yaml": {("deployment", "site_url"): ""},
              "config/branding.yaml": {
                  ("analytics", "provider"): "none",  # else readers would be counted at upstream's account
                  ("site", "url"): "https://cti.example.org/",
                  ("site", "github_repo"): slug.group(1) if slug else "",
                  ("site", "footer_tagline"): "",
                  ("site", "demo_note"): "",  # an instance is no demo setup
                  ("site", "intro"): "",  # the demo's sentence names its own readers
                  # own object ids from the first day, whatever the address becomes
                  ("stix", "id_namespace"): str(uuid.uuid4())}}
    for rel, vals in values.items():
        f = root / rel
        if f.is_file():
            text = f.read_text(encoding="utf-8")
            for path, val in vals.items():
                text = set_value(text, path, val)
            f.write_text(text, encoding="utf-8")
    version = newest_version((up.blob(theirs.get("prompts/CHANGELOG.md")) or b"").decode("utf-8"))
    (root / "README.md").write_text(README.format(name="CTI platform instance", upstream=re.sub(r"\.git$", "", url)),
                                    encoding="utf-8")
    (root / INSTANCE).write_text(INSTANCE_TEXT.format(url=url, branch=branch, commit=base, version=version,
                                                      today=_today()), encoding="utf-8")
    comp = root / "tools/compose_prompts.py"
    if comp.is_file():
        p = subprocess.run([sys.executable, str(comp), "--write", "--quiet"], cwd=root, capture_output=True, text=True)
        if p.returncode != 0:
            print(p.stderr.strip())
            return 1
    print(f"init: done, at upstream v{version or '?'} ({base[:10]}). Next: fill config/org-profile.yaml and "
          "config/branding.yaml, `python3 tools/compose_prompts.py --write`, `python3 tools/check_run.py --all`, "
          "commit. The steps: docs/private-deployment.md")
    return 0


# --------------------------------------------------------------------------- command line

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init", help="turn a fresh copy into an empty instance (dry run without --apply)")
    p.add_argument("--apply", action="store_true", help="write")
    p.add_argument("--adopt", action="store_true", help="for a fork with content of its own: record upstream, delete nothing")
    p.add_argument("--upstream", help="the upstream address (default: the manifest's)")
    p.add_argument("--base", help="the upstream commit this copy was made from (default: found by itself)")
    p = sub.add_parser("status", help="what upstream has that this instance lacks")
    p.add_argument("--ref", help="an upstream branch, tag or commit (default: its main branch)")
    p.add_argument("--upstream", help=argparse.SUPPRESS)
    p.add_argument("--paths", action="store_true", help="list every file")
    p = sub.add_parser("pull", help="take upstream's platform changes into the working tree, on a branch")
    p.add_argument("--ref", help="an upstream branch, tag or commit (default: its main branch)")
    p.add_argument("--continue", action="store_true", help="after solving conflicts: render, test, print the commit")
    p.add_argument("--by-hand", action="store_true", help="also write workflow files (a person pushes them)")
    p.add_argument("--no-gate", action="store_true", help="skip the suites, the gate and the site build")
    p.add_argument("--upstream", help=argparse.SUPPRESS)
    p.add_argument("--self-updated", action="store_true", help=argparse.SUPPRESS)
    sub.add_parser("check", help="every path is classified and no pull touched an instance path")
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    try:
        return {"init": cmd_init, "status": cmd_status, "pull": cmd_pull, "check": cmd_check}[a.cmd](root, a)
    except (ForkError, compose_prompts.ProfileError, merge_state.MergeError) as exc:
        print(f"fork_sync: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    os.environ.setdefault("GIT_TERMINAL_PROMPT", "0")
    # git runs in groups of its own, so a stop has to reach them through run_git
    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, lambda n, _: sys.exit(128 + n))
    sys.exit(main())

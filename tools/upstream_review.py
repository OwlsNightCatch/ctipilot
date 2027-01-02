#!/usr/bin/env python3
"""Read what the upstream repository changed, and keep what this copy decided about it.

    python3 tools/upstream_review.py status                # fetch upstream, say where the review stands (also without a command)
    python3 tools/upstream_review.py list [--next N]       # the upstream changes nobody decided yet, oldest first
    python3 tools/upstream_review.py show <change>         # one change: its message, its difference, how each file stands here
    python3 tools/upstream_review.py file <path> [--diff]  # upstream's file, or how this copy's differs from it
    python3 tools/upstream_review.py take <path>...        # write upstream's file here, where this copy never changed it
    python3 tools/upstream_review.py decide <change>... --as {adopted | adapted | not-relevant | later} --reason "<why>"
    python3 tools/upstream_review.py decide --same         # every open change whose files already equal upstream's
    python3 tools/upstream_review.py close                 # every change decided: the review moves to upstream's commit
    python3 tools/upstream_review.py compare [--paths]     # every platform file here against upstream's, by content
    python3 tools/upstream_review.py start <commit>        # where the review starts, for a copy without a recorded commit
    python3 tools/upstream_review.py log [--run R]         # what was decided

An organization's own copy and the upstream repository are separate projects.
Nothing is merged: this tool compares upstream's commits and file contents with
the files here, so it needs no common history. A session reads a change, builds
what fits into this copy in its own way, and records the decision in
`state/upstream_review.json`. The next review starts where this one stopped.

It only reads upstream. It fetches into a repository of its own under `.git/`,
whose push address is switched off, and runs no git command there but the ones
listed in READS and SETUP, each with the options listed in OPTIONS and no other.
It holds no code that writes to another repository or calls a web API, and it
never reads upstream's own content (entries, run records, state):
`config/fork-manifest.yaml` says which path is which, and a path it has no line
for is left out. A config file is shown by its keys only. A path that would
leave this folder or name git's own is never listed and never written.

A change is one upstream commit that touched a platform path, or for a source
catalogue the whole difference since the last review (`<path>@<id>`). What only
a merge changed is one change too (`merged@<id>`). Files generated for one
harness are left out: their sources are shown. A submodule is not read.

It runs only where `config/instance.yaml` names an `upstream_url`. Guide:
docs/private-deployment.md. Decision: docs/adr/0092.

Exit codes: 0 done, 1 something is left to do (listed), 2 usage, repository state,
no upstream configured or no connection.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import sys
import traceback
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts  # noqa: E402
import fork_sync as fs  # noqa: E402

LEDGER = "state/upstream_review.json"
SIDE = "upstream-review.git"  # under .git/, never pushed and never part of this copy's history
NO_PUSH = "no-push://upstream-is-read-only"
# Every git command this tool may run on upstream's copy. READS change nothing. SETUP writes, and only on this
# machine: the side repository, its settings, and what a fetch brings. No other command passes `Upstream.git`.
READS = ("rev-parse", "log", "ls-tree", "cat-file")
SETUP = ("init", "config", "fetch")
LOCAL_READS = ("rev-parse", "log", "ls-files")  # on this copy's own repository
# The only options each command may carry. Whatever else starts with `-` is refused, so no caller can add
# `--upload-pack=…`, `--output=…`, `-C <folder>` or `--exec=…`. A word ending in `=` allows any value.
OPTIONS = {"rev-parse": ("-q", "--verify", "--git-common-dir", "--is-shallow-repository"),
           "log": ("-z", "-1", "--no-merges", "--reverse", "--raw", "--no-abbrev", "--no-renames", "--format="),
           "ls-tree": ("-r", "-z"), "cat-file": (), "ls-files": ("-z",), "init": ("-q", "--bare"), "config": (),
           "fetch": ("-q", "--no-tags", "--no-write-fetch-head", "--filter=blob:none", "--stdin")}
LEAD = ("--git-dir=.",)  # before the command
SETTINGS = ("core.quotePath=false", "fetch.negotiationAlgorithm=noop")  # after a leading `-c`
CONFIG_KEYS = ("remote.origin.url", "remote.origin.pushurl")  # the only settings `config` writes
DECISIONS = ("adopted", "adapted", "not-relevant", "later")
FINAL = DECISIONS[:3]  # `later` keeps a change listed
DIFF_MAX = 160  # lines of one file's difference that `show` prints without --full
BLOCK_FILES = {rel for rel, _ in compose_prompts.TARGETS}  # hold blocks rendered from this copy's own config
_BLOCK = re.compile(r"^(<!-- ORG-PROFILE:BEGIN (\S+) -->\n)(.*?)(^<!-- ORG-PROFILE:END \2 -->$)", re.M | re.S)
_SETTING = re.compile(r":\s*(true|false|-?\d+(\.\d+)?)\s*$")
CHANGELOG = "prompts/CHANGELOG.md"
CHANGELOG_HEAD = re.compile(r"^##\s+v?(\d+)\.(\d+)\s+—\s*(.*)$", re.M)
_LOG_HEAD = re.compile(r"\x01([0-9a-f]{40,64})\x02(\d{4}-\d\d-\d\d)\x02(.*)", re.S)
SHALLOW = ("is a shallow clone, and the review needs upstream's full history. Use the address of a full repository, or "
           "complete the clone with `git -C <its folder> fetch --unshallow`")


NO_BASE = ("{why}. `python3 tools/upstream_review.py compare` shows how this copy's files stand against upstream's, "
           "and `python3 tools/upstream_review.py start <commit> --again` sets where the review begins")


def _plain(text: str) -> str:
    """Upstream's words without the characters that steer a terminal."""
    return "".join(ch if ch == "\t" or (ord(ch) >= 32 and ord(ch) != 127 and not 0xD800 <= ord(ch) <= 0xDFFF) else "?"
                   for ch in text)


def _today() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _checked(allowed: tuple[str, ...], args: tuple[str, ...]) -> None:
    """Refuse every git call but an allowed command with its listed options."""
    rest = list(args)
    while rest and rest[0].startswith("-"):
        if rest[0] in LEAD:
            del rest[:1]
        elif rest[0] == "-c" and len(rest) > 1 and rest[1] in SETTINGS:
            del rest[:2]
        else:
            raise fs.ForkError(f"git option {rest[0]} is not one this tool passes: it only reads upstream")
    cmd = rest[0] if rest else ""
    if cmd not in allowed:
        raise fs.ForkError(f"git {cmd} is not a command this tool runs: it only reads upstream")
    for arg in rest[1:]:
        if arg == "--" and cmd == "log":
            break  # paths follow
        if arg.startswith("-") and not any(arg == o or (o.endswith("=") and arg.startswith(o)) for o in OPTIONS[cmd]):
            raise fs.ForkError(f"git {cmd} {arg.split('=')[0]} is not an option this tool passes: it only reads upstream")
    if cmd == "config" and (len(rest) != 3 or rest[1] not in CONFIG_KEYS):
        raise fs.ForkError("git config: this tool sets the fetch and the push address of its own copy, nothing else")


_HIDDEN = "\u200b\u200c\u200d\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2060\u206a\u206b\u206c\u206d\u206e\u206f\ufeff"


def unsafe(path: str) -> bool:
    """A name no file of this copy may get from upstream: it leaves the folder,
    names git's own folder (also as a file system may read it), or holds a
    character that is no plain text."""
    if not path or path.startswith("/") or "\\" in path or ":" in path.split("/")[0]:
        return True
    if any(ord(ch) < 32 or ord(ch) == 127 or 0xD800 <= ord(ch) <= 0xDFFF or ch in _HIDDEN for ch in path):
        return True
    for part in path.split("/"):
        plain = part.casefold().rstrip(". ")
        if part in ("", ".", "..") or plain in (".git", "git~1") or part != part.strip():
            return True
    return False


def checked_address(url: str, branch: str) -> None:
    """Refuse an address that carries a secret or is no plain repository address, and a branch that is no name."""
    if re.match(r"(?i)^[a-z][a-z0-9+.-]*://[^/@]*@", url) and not url.lower().startswith("ssh://"):
        # the value is never printed and never stored: it may be a token
        raise fs.ForkError(f"upstream_url in {fs.INSTANCE} carries a user or a password. Write the address without them")
    if url.startswith("-") or "::" in url or any(ord(ch) < 32 for ch in url):
        raise fs.ForkError("the upstream address is none this tool fetches from: a web or ssh address, or a folder")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", branch) or ".." in branch:
        raise fs.ForkError(f"upstream_branch in {fs.INSTANCE} is no branch name")


def _local(root: Path, *args: str) -> str:
    """A read of this copy's own repository."""
    _checked(LOCAL_READS, args)
    return fs.git(root, *args)


# --------------------------------------------------------------------------- upstream

def local_shallow(url: str, cwd: Path) -> bool:
    """Whether the address is a folder on this machine that holds a shallow clone."""
    folder = cwd / (url[len("file://"):] if url.startswith("file://") else url)
    if not folder.is_dir():
        return False
    args = (*(("--git-dir=.",) if (folder / "HEAD").is_file() else ()), "rev-parse", "--is-shallow-repository")
    _checked(READS, args)
    p = fs.git(folder, *args, ok=False)
    return p.returncode == 0 and p.stdout.strip() == b"true"


class Upstream:
    """Upstream in a bare repository under .git/, fetched without file contents.

    git must never fetch a missing object here by itself (GIT_NO_LAZY_FETCH).
    With a shallow upstream the parents behind its boundary exist nowhere, and
    each attempt to get one starts the next fetch. So contents come through
    `prefetch` alone, and a fetch from a shallow server ends at once without
    the branch."""

    def __init__(self, root: Path, url: str, branch: str):
        common = Path(_local(root, "rev-parse", "--git-common-dir").strip())
        self.dir = (root / common if not common.is_absolute() else common) / SIDE
        checked_address(url, branch)
        self.url, self.branch = url, branch
        self.refused: set[str] = set()  # upstream paths with a name this copy never takes

    def git(self, *args: str, limit: int | None = None, **kw):
        """The one door to upstream's copy. It opens for READS and SETUP only."""
        _checked(READS + SETUP, args)
        # named, because git enters a bare repository only by name where safe.bareRepository=explicit is set
        env = {**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"}
        return fs.git(self.dir, "--git-dir=.", *args, env=env, limit=limit, **kw)

    def fetch(self) -> str:
        """Fetch upstream's branch and return its commit."""
        if not (self.dir / "HEAD").is_file():
            self.dir.mkdir(parents=True, exist_ok=True)
            self.git("init", "-q", "--bare", ".")
        if local_shallow(self.url, self.dir):
            raise fs.ForkError(f"upstream {self.url} {SHALLOW}")
        self.git("config", "remote.origin.url", self.url)
        # Nothing here pushes. Should a person try from this folder, the address leads nowhere and the hook refuses.
        self.git("config", "remote.origin.pushurl", NO_PUSH)
        hook = self.dir / "hooks" / "pre-push"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\necho 'upstream is read-only: this copy never pushes to it' >&2\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)
        spec = f"+refs/heads/{self.branch}:refs/heads/{self.branch}"
        p = self.git("fetch", "-q", "--no-tags", "--filter=blob:none", "origin", spec, ok=False, limit=fs.FETCH_MAX)
        if b"shallow roots are not allowed" in p.stderr:  # git skips the branch and still exits 0
            raise fs.ForkError(f"upstream {self.url} {SHALLOW}")
        if p.returncode != 0:
            raise fs.ForkError(f"cannot fetch {self.url}: {p.stderr.decode('utf-8', 'replace').strip()[-300:]}")
        return self.tip()

    def tip(self) -> str:
        """The upstream commit of the last fetch."""
        p = (self.git("rev-parse", "-q", "--verify", f"refs/heads/{self.branch}^{{commit}}", ok=False)
             if (self.dir / "HEAD").is_file() else None)
        if p is None or p.returncode != 0:
            raise fs.ForkError("upstream was not fetched yet: run `python3 tools/upstream_review.py status`")
        return p.stdout.decode().strip()

    def resolve(self, name: str) -> str | None:
        """The full id of an upstream commit, None when upstream has none by that name."""
        if not re.fullmatch(r"[0-9a-fA-F]{7,64}", name or ""):
            return None
        p = self.git("rev-parse", "-q", "--verify", name + "^{commit}", ok=False)
        return p.stdout.decode().strip() if p.returncode == 0 else None

    def tree(self, commit: str) -> dict[str, tuple[str, str]]:
        """{path: (mode, blob id)}. Needs no file contents."""
        p = self.git("ls-tree", "-r", "-z", commit, ok=False)
        if p.returncode != 0:
            raise fs.ForkError(f"upstream has no commit {commit[:12]}: its history was rewritten, or this copy names a "
                               "wrong one. `compare` works without it, and `start <commit>` sets a new one")
        out = {}
        for rec in p.stdout.decode("utf-8", "surrogateescape").split("\0"):
            if rec:
                meta, path = rec.split("\t", 1)
                mode, kind, oid = meta.split(" ")
                if kind != "blob":
                    continue  # a submodule is not read
                if unsafe(path):
                    self.refused.add(path)
                else:
                    out[path] = (mode, oid)
        return out

    def prefetch(self, oids) -> None:
        """One request for all contents."""
        oids = sorted({o for o in oids if o})
        if oids:
            self.git("-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "--no-tags", "--no-write-fetch-head",
                     "--filter=blob:none", "origin", "--stdin", data=("\n".join(oids) + "\n").encode(), ok=False,
                     limit=fs.FETCH_MAX)

    def blob(self, path: str, oid: str | None) -> bytes | None:
        """The content of one upstream file. Never a file of upstream's own content."""
        if oid is None:
            return None
        if fs.is_content(path):
            raise fs.ForkError(f"{path}: upstream's own content is never read")
        p = self.git("cat-file", "blob", oid, ok=False)
        if p.returncode != 0:
            self.prefetch([oid])
            return self.git("cat-file", "blob", oid, text=False)
        return p.stdout

    def find_base(self, root: Path) -> str | None:
        """The upstream commit a copy was made from: the newest own commit
        upstream also has, else (a copy without history) an upstream commit
        with the same files."""
        ups = [ln.split() for ln in self.git("log", "--format=%H %T", self.branch).splitlines()]
        have = {c for c, _ in ups}
        trees: dict[str, str] = {}
        for c, t in ups:
            trees.setdefault(t, c)
        for ln in _local(root, "log", "--format=%H %T").splitlines():
            c, t = ln.split()
            if c in have:
                return c
            if t in trees:
                return trees[t]
        return None

    def log(self, *spec: str) -> list[dict]:
        """Commits with the files each changed, oldest first, merges left out.
        [{commit, date, subject, files: [(path, before id, after id)]}]"""
        out = self.git("log", "-z", "--no-merges", "--reverse", "--raw", "--no-abbrev", "--no-renames",
                       "--format=%x01%H%x02%cs%x02%s", *spec)
        commits: list[dict] = []
        parts = iter(out.split("\0"))
        for part in parts:
            part = part.lstrip("\n")
            head = _LOG_HEAD.match(part)
            if head:  # a subject may hold any character, so the line is known by its whole form
                commits.append({"commit": head.group(1), "date": head.group(2), "subject": _plain(head.group(3)), "files": []})
            elif part.startswith(":") and commits:
                path = next(parts, "")
                old_mode, new_mode, old, new, _ = part[1:].split(" ")
                if "160000" in (old_mode, new_mode):
                    continue  # a submodule is not read
                if unsafe(path):
                    self.refused.add(path)
                    continue
                commits[-1]["files"].append((path, None if set(old) == {"0"} else old, None if set(new) == {"0"} else new))
        return commits

    def versions(self, paths: list[str]) -> dict[str, set[str]]:
        """{path: every blob id the file ever had upstream}. Needs no file contents."""
        seen: dict[str, set[str]] = {p: set() for p in paths}
        for i in range(0, len(paths), 200):
            for c in self.log(self.branch, "--", *paths[i:i + 200]):
                for path, old, new in c["files"]:
                    seen.setdefault(path, set()).update(o for o in (old, new) if o)
        return seen

    def message(self, commit: str) -> str:
        return "\n".join(_plain(ln) for ln in self.git("log", "-1", "--format=%B", commit).strip().splitlines())


# --------------------------------------------------------------------------- what a path is, and what of it counts

class Scope:
    """Which upstream paths the review reads, and how: the manifest's classes
    plus this copy's own paths."""

    def __init__(self, man: fs.Manifest):
        self.man = man
        self.unclassed: set[str] = set()

    def kind(self, path: str) -> str | None:
        """None for a path the review leaves out, else text, keys, recipes or by-hand."""
        if compose_prompts.harness_generated(path) or unsafe(path) or path == fs.MEMORY_INDEX:
            return None  # generated here, from this copy's own files
        rule = self.man.rule(path)
        if rule is None:
            # Upstream's manifest of today has no line for it: a path of its past, which may be content. Never
            # read, and `status` names it so that nothing is missed without a word.
            self.unclassed.add(path)
            return None
        if rule["class"] == "instance":
            return None
        return rule.get("review") or "text"


def norm(kind: str, path: str, data: bytes | None) -> bytes | None:
    """What of a file counts for the comparison.

    keys     the keys of a config file and its true, false and number settings.
             Every other value is the organization's own.
    recipes  the sources of a catalogue without their read state.
    text     the file as it is. A prompt loses the blocks that are rendered from
             this copy's own config, a definition the grants of its providers.

    A config file or a catalogue that cannot be read this way is never shown as
    it is: only a mark that changes with its content."""
    if data is None:
        return None
    try:
        if kind == "keys":
            lines = data.decode("utf-8").splitlines()
            out = []
            for key, (start, _end, what) in fs.yaml_keys(lines).items():
                m = _SETTING.search(lines[start]) if what == "value" else None
                out.append(f"{'.'.join(key)}: {m.group(1) if m else what}")
            return ("\n".join(out) + "\n").encode()
        if kind == "recipes":
            rows = sorted(({k: v for k, v in s.items() if k not in fs.SOURCE_STATE}
                           for s in json.loads(data).get("sources", [])), key=lambda s: str(s.get("id")))
            return ("\n".join(json.dumps(s, ensure_ascii=False, sort_keys=True, indent=1) for s in rows) + "\n").encode()
        if path in BLOCK_FILES:
            text = _BLOCK.sub(lambda m: m.group(1) + m.group(4), data.decode("utf-8"))
            line = compose_prompts._capabilities_line(text)
            if line:  # the grants of an intel provider are composed from this copy's own profile
                keep = [t.strip() for t in line.group(1).split(",")
                        if t.strip() and not t.strip().startswith(compose_prompts.GRANT_PREFIXES)]
                text = text[:line.start()] + "capabilities: " + ", ".join(keep) + text[line.end():]
            return text.encode()
    except (ValueError, AttributeError, LookupError, TypeError, fs.ForkError):
        if kind in ("keys", "recipes") or path in BLOCK_FILES:
            # never the file as it is: its values are upstream's organization's own
            return f"(not readable as {kind}, content {hashlib.sha256(data).hexdigest()[:16]})\n".encode()
    return data


def by_content(kind: str, path: str) -> bool:
    """Whether two versions of the path are compared by what `norm` leaves, not by their ids."""
    return kind in ("keys", "recipes") or path in BLOCK_FILES


def blob_id(data: bytes, like: str) -> str:
    """git's id of a content, in the hash upstream uses."""
    h = hashlib.sha256 if len(like) == 64 else hashlib.sha1
    return h(b"blob %d\0" % len(data) + data).hexdigest()


def diff(a: bytes | None, b: bytes | None, old: str, new: str) -> list[str]:
    if b"\0" in (a or b"") or b"\0" in (b or b""):
        return ["(no text, not shown)"]
    return list(difflib.unified_diff((a or b"").decode("utf-8", "replace").splitlines(),
                                     (b or b"").decode("utf-8", "replace").splitlines(), old, new, lineterm="", n=3))


def newest_version(changelog: str) -> str:
    m = CHANGELOG_HEAD.search(changelog)
    return f"{m.group(1)}.{m.group(2)}" if m else ""


def entries_since(changelog: str, version: str) -> list[str]:
    since = tuple(int(x) for x in version.split(".")) if re.fullmatch(r"\d+\.\d+", version or "") else (0, 0)
    return [f"{m.group(1)}.{m.group(2)} {m.group(3)}" for m in CHANGELOG_HEAD.finditer(changelog)
            if (int(m.group(1)), int(m.group(2))) > since]


# --------------------------------------------------------------------------- the record of what was decided

class Ledger:
    """state/upstream_review.json: where the review stands and one record per upstream change."""

    def __init__(self, root: Path):
        self.path = root / LEDGER
        self.doc = {"schema_version": 1, "upstream": "", "reviewed_commit": None, "reviewed_at": None,
                    "changes": [], "reviews": []}
        if self.path.is_file():
            try:
                doc = json.loads(self.path.read_text(encoding="utf-8"))
            except ValueError as exc:
                raise fs.ForkError(f"{LEDGER} is no JSON: {exc}") from None
            if not isinstance(doc, dict):
                raise fs.ForkError(f"{LEDGER} is not the record this tool writes")
            self.doc.update(doc)
            for key in ("changes", "reviews"):
                rows = self.doc[key]
                if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows) or (
                        key == "changes" and not all(isinstance(r.get("change"), str) and r.get("decision") in DECISIONS
                                                     for r in rows)):
                    raise fs.ForkError(f"{LEDGER}: `{key}` is not what this tool writes. "
                                       "`python3 tools/fork_sync.py check` names each fault")

    def get(self, change: str) -> dict | None:
        return next((r for r in self.doc["changes"] if r.get("change") == change), None)

    def put(self, rec: dict) -> None:
        self.doc["changes"] = [r for r in self.doc["changes"] if r.get("change") != rec["change"]] + [rec]

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def ledger_problems(root: Path) -> list[str]:
    """Every fault of the record as one line, empty when it holds or does not exist."""
    if not (root / LEDGER).is_file():
        return []
    try:
        doc = json.loads((root / LEDGER).read_text(encoding="utf-8"))
    except ValueError as exc:
        return [f"{LEDGER} is no JSON: {exc}"]
    if not isinstance(doc, dict) or not isinstance(doc.get("changes", []), list) or not isinstance(doc.get("reviews", []), list):
        return [f"{LEDGER} is not the record this tool writes"]
    out, seen = [], set()
    for r in doc.get("changes") or []:
        cid = r.get("change") if isinstance(r, dict) else None
        if not cid or cid in seen:
            out.append(f"{LEDGER}: a record without `change`, or {cid!r} stands twice")
            continue
        seen.add(cid)
        if r.get("decision") not in DECISIONS:
            out.append(f"{LEDGER}: {cid[:12]}: decision {r.get('decision')!r} is none of {', '.join(DECISIONS)}")
        if not str(r.get("reason") or "").strip():
            out.append(f"{LEDGER}: {cid[:12]}: a decision needs its reason")
    return out


# --------------------------------------------------------------------------- one review

def upstream_of(root: Path) -> dict:
    """The upstream this copy names, or the reason why there is nothing to review."""
    inst = fs.read_instance(root)
    if inst is None:
        raise fs.ForkError(f"no {fs.INSTANCE}: this copy names no upstream, so there is nothing to review")
    url = str(inst.get("upstream_url") or "").strip()
    if not url:
        raise fs.ForkError(f"upstream_url in {fs.INSTANCE} is empty: no upstream is configured, nothing to review")
    checked_address(url, str(inst.get("upstream_branch") or "main"))
    return {"url": url, "branch": str(inst.get("upstream_branch") or "main"), "own": fs.own_paths(inst),
            "start": str(inst.get("start_commit") or inst.get("synced_commit") or "")}


class Review:
    def __init__(self, root: Path, fetch: bool = False, url: str | None = None):
        self.root = root
        conf = upstream_of(root)
        self.url = url or conf["url"]
        self.up = Upstream(root, self.url, conf["branch"])
        self.tip = self.up.fetch() if fetch else self.up.tip()
        self.tree = self.up.tree(self.tip)
        text = (self.up.blob(fs.MANIFEST, self.tree[fs.MANIFEST][1]).decode("utf-8") if fs.MANIFEST in self.tree
                else (root / fs.MANIFEST).read_text(encoding="utf-8"))
        man = fs.Manifest(text, conf["own"])
        if man.problems:
            raise fs.ForkError("upstream's manifest does not hold: " + "; ".join(man.problems[:3]))
        self.scope = Scope(man)
        self.ledger = Ledger(root)
        self.base = self.ledger.doc["reviewed_commit"] or conf["start"] or None
        self.lost = ""  # a recorded commit that upstream no longer has
        if self.base and not self.up.resolve(self.base):
            self.lost, self.base = self.base, None
        self._changes: list[dict] | None = None
        self._stand: dict[str, str] = {}
        self._older: dict[str, set[str]] = {}
        self.left_out = 0

    # ---- the changes

    def _in_scope(self, commits: list[dict]) -> list[dict]:
        """The commits that changed a platform path, each with only those files.
        A catalogue is left to `nets`: every fire writes its read state."""
        want = []
        for c in commits:
            for path, old, new in c["files"]:
                if by_content(self.scope.kind(path) or "", path):
                    want += [old, new]
        self.up.prefetch(want)
        out = []
        for c in commits:
            files = []
            for path, old, new in c["files"]:
                kind = self.scope.kind(path)
                if kind in (None, "recipes"):
                    continue
                if by_content(kind, path) and norm(kind, path, self.up.blob(path, old)) == norm(kind, path, self.up.blob(path, new)):
                    continue  # only a value of upstream's own organization moved
                files.append({"path": path, "kind": kind, "before": old, "after": new})
            if files:
                out.append({**c, "change": c["commit"], "files": files})
        return out

    def changes(self) -> list[dict]:
        """Every upstream change since the commit the review stands on, and each one decided `later`."""
        if self._changes is None:
            if not self.base:
                raise fs.ForkError(NO_BASE.format(why=f"upstream has no commit {self.lost[:12]}, where this copy's review "
                                                  "stands (its history was rewritten, or the commit is wrong)"
                                                  if self.lost else "this copy records no upstream commit to start from"))
            every = self.up.log(f"{self.base}..{self.tip}")
            found = self._in_scope(every)
            self.left_out = len(every) - len(found)
            have = {c["change"] for c in found}
            carried = [r["change"] for r in self.ledger.doc["changes"]
                       if r.get("decision") == "later" and r["change"] not in have and "@" not in r["change"]]
            older = self._in_scope([c for sha in carried if self.up.resolve(sha) for c in self.one(sha)])
            self._changes = older + found + self.merged(every) + self.nets()
        return self._changes

    def one(self, sha: str) -> list[dict]:
        """The commit by that id, nothing where it is a merge."""
        return [c for c in self.up.log("-1", sha) if c["commit"] == sha]

    def since(self, key: str) -> str:
        """The upstream commit a change without a commit of its own (`<key>@<id>`)
        is measured from: where an open `later` record of it began, else where
        the review stands. So such a change stays listed after `close`."""
        rec = next((r for r in self.ledger.doc["changes"] if r.get("decision") == "later" and not r.get("closed")
                    and r["change"].split("@")[0] == key and "@" in r["change"] and r.get("from")), None)
        return rec["from"] if rec and self.up.resolve(rec["from"]) else self.base

    def merged(self, every: list[dict]) -> list[dict]:
        """What differs between the two upstream commits and no listed commit
        explains: a merge changed it. One change, so that nothing is missed."""
        base = self.since("merged")
        commits = every if base == self.base else self.up.log(f"{base}..{self.tip}")
        made: dict[str, set] = {}
        for c in commits:
            for path, _old, new in c["files"]:
                made.setdefault(path, set()).add(new)
        old_tree, files = self.up.tree(base), []
        for path in sorted({*old_tree, *self.tree}):
            before, after = (t.get(path, ("", None))[1] for t in (old_tree, self.tree))
            kind = self.scope.kind(path)
            if before == after or kind in (None, "recipes") or after in made.get(path, ()):
                continue
            files.append({"path": path, "kind": kind, "before": before, "after": after})
        self.up.prefetch(o for f in files if by_content(f["kind"], f["path"]) for o in (f["before"], f["after"]))
        files = [f for f in files if not by_content(f["kind"], f["path"])
                 or norm(f["kind"], f["path"], self.up.blob(f["path"], f["before"]))
                 != norm(f["kind"], f["path"], self.up.blob(f["path"], f["after"]))]
        if not files:
            return []
        mark = hashlib.sha1("\n".join(f"{f['path']} {f['after']}" for f in files).encode()).hexdigest()[:10]
        return [{"change": f"merged@{mark}", "commit": "", "date": "", "from": base, "files": files,
                 "subject": f"{len(files)} file(s) differ upstream that no listed commit explains: a merge changed them"}]

    def nets(self) -> list[dict]:
        """A catalogue as one change: how its recipes differ between the two upstream commits."""
        out, trees = [], {}
        for path in sorted(p for p in self.tree if self.scope.kind(p) == "recipes"):
            base = self.since(path)
            if base not in trees:
                trees[base] = self.up.tree(base)
            old, new = (t.get(path, ("", None))[1] for t in (trees[base], self.tree))
            a, b = (norm("recipes", path, self.up.blob(path, o)) for o in (old, new))
            if a != b:
                out.append({"change": f"{path}@{hashlib.sha1(b or b'').hexdigest()[:10]}", "commit": "", "date": "",
                            "subject": f"{path}: the recipes changed since the last review", "from": base,
                            "files": [{"path": path, "kind": "recipes", "before": old, "after": new}]})
        return out

    def todo(self, undecided_only: bool = False) -> list[dict]:
        out = []
        for c in self.changes():
            rec = self.ledger.get(c["change"])
            if rec is None or (rec["decision"] == "later" and not undecided_only):
                out.append(c)
        return out

    def find(self, name: str) -> dict:
        """A change by its id: a commit, also shortened, or `<path>@<id>`."""
        sha = name if "@" in name else self.up.resolve(name)
        hit = next((c for c in self.changes() if c["change"] == sha), None)
        if hit:
            return hit
        if sha and "@" not in name:
            commit = self.one(sha)
            if not commit:
                raise fs.ForkError(f"{name}: a merge. Its changes are listed under the commits it merged, and what "
                                   "only the merge changed as `merged@…`")
            got = self._in_scope(commit)
            if got:
                return got[0]
            raise fs.ForkError(f"{name}: this upstream commit changed nothing the review reads")
        raise fs.ForkError(f"{name}: no upstream change by that name. `list` prints them")

    # ---- how a file stands here

    def older(self, paths: list[str]) -> None:
        """Load every earlier upstream version of the paths, by id."""
        need = [p for p in paths if p not in self._older]
        if need:
            self._older.update(self.up.versions(need))

    def stand(self, path: str) -> str:
        """same, behind (an earlier upstream version, never changed here), differs,
        missing here, removed upstream, or gone."""
        if path not in self._stand:
            self._stand[path] = self._stand_of(path)
        return self._stand[path]

    def _stand_of(self, path: str) -> str:
        kind = self.scope.kind(path) or "text"
        f = self.root / path
        local = f.read_bytes() if f.is_file() else None
        entry = self.tree.get(path)
        if entry is None:
            return "gone" if local is None else "removed upstream"
        if local is None:
            return "missing here"
        if not by_content(kind, path):
            oid = blob_id(local, entry[1])
            if oid == entry[1]:
                return "same"
            self.older([path])
            return "behind" if oid in self._older.get(path, ()) else "differs"
        mine = norm(kind, path, local)
        if mine == norm(kind, path, self.up.blob(path, entry[1])):
            return "same"
        if kind == "text" and self.base:  # a prompt: against the versions since the review's commit
            olds = {o for c in self.up.log(f"{self.base}..{self.tip}", "--", path) for _, o, _ in c["files"] if o}
            self.up.prefetch(olds)
            if any(norm(kind, path, self.up.blob(path, o)) == mine for o in olds):
                return "behind"
        return "differs"

    def stands(self, change: dict) -> dict[str, int]:
        counts: dict[str, int] = {}
        for f in change["files"]:
            s = self.stand(f["path"])
            counts[s] = counts.get(s, 0) + 1
        return counts


def _line(r: Review, c: dict) -> str:
    stands = r.stands(c)
    here = ", ".join(f"{n} {s}" for s, n in sorted(stands.items()))
    rec = r.ledger.get(c["change"])
    note = f"  [later: {rec['reason']}]" if rec else ""
    head = f"{c['commit'][:10]} {c['date']}" if c["commit"] else c["change"]
    return f"{head}  {c['subject']}{fs._by_folder([f['path'] for f in c['files']])}  here: {here}{note}"


# --------------------------------------------------------------------------- commands

def cmd_status(root: Path, a) -> int:
    r = Review(root, fetch=True, url=a.upstream)
    print(f"upstream review: {r.url} ({r.up.branch}), read only")
    if not r.base:
        print(f"  upstream is at {r.tip[:10]}. " + NO_BASE.format(
            why=f"It has no commit {r.lost[:12]}, where this copy's review stands" if r.lost
            else "This copy records no upstream commit to start from"))
        return 1
    at = r.ledger.doc.get("reviewed_at")
    print(f"  reviewed up to {r.base[:10]}" + (f" ({at})" if at else " (where this copy started)") + f", upstream is at {r.tip[:10]}")
    if r.base == r.tip:
        carried = r.todo()
        print("  nothing new upstream" + (f", {len(carried)} change(s) decided `later` are still listed" if carried else ""))
        return 0
    base_tree = r.up.tree(r.base)
    old, new = ((r.up.blob(CHANGELOG, t.get(CHANGELOG, ("", None))[1]) or b"").decode("utf-8", "replace")
                for t in (base_tree, r.tree))
    fs._show("upstream's prompt changelog since then", entries_since(new, newest_version(old)))
    opened, undecided = r.todo(), r.todo(undecided_only=True)
    net = [p for p in {*base_tree, *r.tree} if base_tree.get(p) != r.tree.get(p)
           and r.scope.kind(p) not in (None, "recipes")]
    print(f"  {len(undecided)} change(s) to decide, {len(opened) - len(undecided)} decided `later`, "
          f"{r.left_out} upstream commit(s) left out (its own content only)")
    print(f"  between the two upstream commits {len(net)} platform file(s) differ{fs._by_folder(net)}")
    if r.scope.unclassed:
        print(f"  left out, and never read: {len(r.scope.unclassed)} path(s) of upstream's past that its manifest no longer "
              f"classes{fs._by_folder(sorted(r.scope.unclassed))}")
    if r.up.refused:
        print(f"  left out, and never written: {len(r.up.refused)} upstream path(s) with a name this copy does not take "
              "(git's own folder, a way out of this folder, or a character that is no text)")
    print("  next: `python3 tools/upstream_review.py list`")
    return 0


def cmd_list(root: Path, a) -> int:
    r = Review(root)
    opened = r.todo()
    shown = opened[:a.next] if a.next else opened
    r.older(sorted({f["path"] for c in shown for f in c["files"] if not by_content(f["kind"], f["path"])}))
    for c in shown:
        print(_line(r, c))
    rest = len(opened) - len(shown)
    print(f"list: {len(opened)} open change(s)" + (f", {rest} more not shown" if rest else "")
          + (f", upstream at {r.tip[:10]}" if opened else ": every upstream change up to "
             f"{r.tip[:10]} is decided, `close` moves the review there"))
    return 0


def cmd_show(root: Path, a) -> int:
    r = Review(root)
    c = r.find(a.change)
    r.stands(c)
    print(f"change {c['change']}" + (f"  {c['date']}" if c["date"] else ""))
    print((r.up.message(c["commit"]) if c["commit"] else c["subject"]) + "\n")
    rec = r.ledger.get(c["change"])
    if rec:
        print(f"decided here: {rec['decision']} ({rec.get('decided_at')}): {rec['reason']}\n")
    files = [f for f in c["files"] if not a.path or f["path"] in a.path]
    r.up.prefetch(o for f in files for o in (f["before"], f["after"]))
    for f in files:
        path, kind = f["path"], f["kind"]
        what = "added" if f["before"] is None else "removed" if f["after"] is None else "changed"
        now = r.tree.get(path, ("", None))[1]
        notes = [f"here: {r.stand(path)}"]
        if now != f["after"] and now is not None:
            notes.append("changed again upstream since: judge by `file " + path + " --diff`")
        if kind == "keys":
            notes.append("a config file: only its keys and settings are shown, add a new key here by hand and empty")
        if kind == "by-hand":
            notes.append("a workflow: a person applies it, a session does not write it")
        print(f"--- {what}: {path}  [{'; '.join(notes)}]")
        lines = diff(norm(kind, path, r.up.blob(path, f["before"])), norm(kind, path, r.up.blob(path, f["after"])),
                     "upstream before", "upstream after")
        cut = len(lines) - DIFF_MAX if not a.full else 0
        print("\n".join(_plain(ln) for ln in (lines[:DIFF_MAX] if cut > 0 else lines)))
        if cut > 0:
            print(f"... {cut} more line(s): --full, or --path {path}")
    return 0


def _plain_lines(data: bytes | None) -> str:
    return "".join(_plain(ln) + "\n" for ln in (data or b"").decode("utf-8", "replace").splitlines())


def _readable(r: Review, path: str) -> str:
    kind = r.scope.kind(path)
    if kind is None:
        raise fs.ForkError(f"{path}: not a path the review reads (upstream's own content, a path this copy owns, or "
                           "a file generated for one harness)")
    return kind


def cmd_file(root: Path, a) -> int:
    r = Review(root)
    kind = _readable(r, a.path)
    entry = r.tree.get(a.path)
    theirs = r.up.blob(a.path, entry[1]) if entry else None
    if not a.diff:
        if theirs is None:
            raise fs.ForkError(f"{a.path}: upstream has no such file")
        if kind in ("keys", "recipes"):
            print(f"# {a.path}: " + ("its keys and settings, the values are upstream's organization's own"
                                     if kind == "keys" else "its sources without their read state"))
        sys.stdout.write(_plain_lines(norm(kind, a.path, theirs)))
        return 0
    f = root / a.path
    mine = f.read_bytes() if f.is_file() else None
    print(f"{a.path}: here: {r.stand(a.path)}")
    print("\n".join(_plain(ln) for ln in diff(norm(kind, a.path, mine), norm(kind, a.path, theirs), "here", "upstream now")))
    return 0


def cmd_take(root: Path, a) -> int:
    r = Review(root)
    left, home = 0, root.resolve()
    for path in a.path:
        kind, entry, f = _readable(r, path), r.tree.get(path), root / path
        stand = r.stand(path)
        held = next((rec for rec in r.ledger.doc["changes"] if rec.get("decision") in ("not-relevant", "adapted")
                     and path in (rec.get("paths") or [])), None)
        if unsafe(path) or f.is_symlink() or not f.parent.resolve().is_relative_to(home):
            print(f"take: {path}: not taken, the path does not stay a plain file inside this copy")
            left += 1
        elif kind != "text":
            print(f"take: {path}: not taken, " + ("a person applies a workflow" if kind == "by-hand" else
                                                 "its values are this copy's own: add what is new by hand"))
            left += 1
        elif stand in ("same", "gone"):
            print(f"take: {path}: already as upstream has it")
        elif stand == "removed upstream":
            print(f"take: {path}: upstream removed it. Nothing is deleted here: remove it yourself if this copy follows")
            left += 1
        elif stand == "differs":
            print(f"take: {path}: not taken, this copy changed it. Build upstream's change into it by hand: "
                  f"`show <change> --path {path}` and `file {path} --diff`")
            left += 1
        elif entry[0] == "120000":
            print(f"take: {path}: not taken, a link upstream. Make it by hand if this copy wants it")
            left += 1
        elif held and not a.anyway:
            print(f"take: {path}: not taken, this copy decided {held['decision']} about change {held['change'][:12]} to "
                  "this file, and upstream's file holds that change too. Build the rest by hand, or --anyway takes it")
            left += 1
        else:  # behind, or missing here
            new = r.up.blob(path, entry[1])
            if path in BLOCK_FILES and f.is_file():
                mine = {m.group(2): m.group(3) for m in _BLOCK.finditer(f.read_text(encoding="utf-8"))}
                new = _BLOCK.sub(lambda m: m.group(1) + mine.get(m.group(2), m.group(3)) + m.group(4),
                                 new.decode("utf-8")).encode()
            try:
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(new)
                f.chmod(0o755 if entry[0] == "100755" else 0o644)
            except OSError as exc:
                print(f"take: {path}: not taken, it cannot be written here ({exc.strerror})")
                left += 1
                continue
            print(f"take: {path}: written ({'new here' if stand == 'missing here' else 'was an earlier upstream version'})")
    return 1 if left else 0


def cmd_decide(root: Path, a) -> int:
    r = Review(root)
    if a.same:
        todo = [c for c in r.todo(undecided_only=True) if set(r.stands(c)) <= {"same", "gone"}]
        decision, reason = "adopted", a.reason or "every file already equals upstream's"
    else:
        if not a.change or not a.decision or not (a.reason or "").strip():
            raise fs.ForkError("decide needs a change, --as and --reason (or --same)")
        todo, decision, reason = [r.find(n) for n in a.change], a.decision, a.reason.strip()
    for c in todo:
        was = r.ledger.get(c["change"])
        if was and was["decision"] in FINAL and not a.again:
            raise fs.ForkError(f"{c['change'][:12]} was decided {was['decision']} on {was.get('decided_at')}: nothing is "
                               "judged twice. --again replaces the record")
        key = c["change"].split("@")[0] if "@" in c["change"] else None
        for rec in r.ledger.doc["changes"]:  # one open record per change without a commit of its own
            if key and rec["change"] != c["change"] and "@" in rec["change"] and rec["change"].split("@")[0] == key \
                    and rec["decision"] == "later" and not rec.get("closed"):
                rec["closed"] = f"replaced by {c['change']}"
        r.ledger.put({"change": c["change"], "date": c["date"], "subject": c["subject"], "decision": decision,
                      "reason": reason, "local": sorted(a.local or []), "decided_at": _today(), "run": a.run or "",
                      "paths": sorted(f["path"] for f in c["files"]), **({"from": c["from"]} if key else {})})
        print(f"decide: {c['change'][:12]} {decision}: {c['subject'][:80]}")
    if todo:
        r.ledger.doc["upstream"] = r.url
        r.ledger.save()
    print(f"decide: {len(todo)} record(s) written to {LEDGER}, {len(r.todo(undecided_only=True))} change(s) left to decide")
    return 0


def cmd_close(root: Path, a) -> int:
    r = Review(root)
    left = r.todo(undecided_only=True)
    if left:
        print(f"close: {len(left)} change(s) have no decision yet, the review stays at {r.base[:10]}. "
              "What is decided stays decided, and the next review goes on here")
        return 1
    if r.base == r.tip:
        print(f"close: the review already stands at upstream's commit {r.tip[:10]}")
        return 0
    counts: dict[str, int] = {}
    for rec in r.ledger.doc["changes"]:
        if not rec.get("closed"):
            counts[rec["decision"]] = counts.get(rec["decision"], 0) + 1
            if rec["decision"] in FINAL:
                rec["closed"] = r.tip
    r.ledger.doc["reviews"].append({"closed_at": _today(), "run": a.run or "", "from": r.base, "to": r.tip, "decided": counts})
    r.ledger.doc.update(upstream=r.url, reviewed_commit=r.tip, reviewed_at=_today())
    r.ledger.save()
    print(f"close: the review stands at upstream's commit {r.tip[:10]} ("
          + (", ".join(f"{n} {d}" for d, n in sorted(counts.items())) or "no change to decide") + ")")
    return 0


def cmd_compare(root: Path, a) -> int:
    r = Review(root)
    paths = sorted(p for p in r.tree if r.scope.kind(p) is not None)
    r.older([p for p in paths if not by_content(r.scope.kind(p), p) and (root / p).is_file()
             and blob_id((root / p).read_bytes(), r.tree[p][1]) != r.tree[p][1]])
    r.up.prefetch(r.tree[p][1] for p in paths if by_content(r.scope.kind(p), p))
    groups: dict[str, list[str]] = {}
    for p in paths:
        groups.setdefault(r.stand(p), []).append(p)
    own = fs.Manifest((root / fs.MANIFEST).read_text(encoding="utf-8"), upstream_of(root)["own"])
    only = sorted(p for p in _local(root, "ls-files", "-z").split("\0")
                  if p and p not in r.tree and own.cls(p) in ("platform", "shared") and r.scope.kind(p) is not None)
    print(f"compare: {len(paths)} platform file(s) of upstream at {r.tip[:10]} against this copy, by content")
    for name, note in (("same", "equal"), ("behind", "an earlier upstream version, never changed here: `take` brings upstream's"),
                       ("differs", "this copy changed it, or holds a version upstream never had"),
                       ("missing here", "upstream has it, this copy does not")):
        got = groups.get(name, [])
        print(f"  {name}: {len(got)}{fs._by_folder(got)}  ({note})")
        if a.paths and name != "same":
            print("\n".join(f"    {p}" for p in got))
    print(f"  only here: {len(only)}{fs._by_folder(only)}  (this copy's own platform files, upstream has none)")
    if a.paths:
        print("\n".join(f"    {p}" for p in only))
    return 0


def cmd_start(root: Path, a) -> int:
    conf = upstream_of(root)
    up = Upstream(root, conf["url"], conf["branch"])
    up.tip()
    sha = up.resolve(a.commit)
    if not sha:
        raise fs.ForkError(f"upstream has no commit {a.commit}")
    ledger = Ledger(root)
    if ledger.doc["reviewed_commit"] and not a.again:
        raise fs.ForkError(f"the review already stands at {ledger.doc['reviewed_commit'][:10]}. --again sets it anew")
    ledger.doc["reviews"].append({"started_at": _today(), "at": sha, "reason": a.reason or "", "run": a.run or ""})
    ledger.doc.update(upstream=conf["url"], reviewed_commit=sha, reviewed_at=_today())
    ledger.save()
    print(f"start: the review stands at upstream's commit {sha[:10]}. Everything after it is listed")
    return 0


def cmd_log(root: Path, a) -> int:
    ledger = Ledger(root)
    recs = [r for r in ledger.doc["changes"] if (not a.run or r.get("run") == a.run)
            and (not a.since or str(r.get("decided_at") or "") >= a.since)]
    for r in recs:
        local = f"  -> {', '.join(r['local'])}" if r.get("local") else ""
        print(f"{r['change'][:12]}  {r['decision']:12}  {r.get('subject', '')[:70]}\n    {r['reason']}{local}")
    counts = {d: sum(1 for r in recs if r["decision"] == d) for d in DECISIONS}
    at = ledger.doc.get("reviewed_commit")
    print("- Upstream review (generated): " + ", ".join(f"{n} {d}" for d, n in counts.items())
          + (f". Reviewed up to upstream's commit {at[:10]} ({ledger.doc.get('reviewed_at')})" if at else ". No review closed yet"))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("status", help="fetch upstream and say where the review stands")
    p.add_argument("--upstream", help="read this address instead, such as a clone on this machine")
    p = sub.add_parser("list", help="the upstream changes nobody decided yet, oldest first")
    p.add_argument("--next", type=int, default=0, metavar="N", help="only the N oldest")
    p = sub.add_parser("show", help="one change: message, difference, how each file stands here")
    p.add_argument("change", help="an upstream commit, also shortened, or `<path>@<id>` as `list` prints it")
    p.add_argument("--path", action="append", help="only this file (repeatable)")
    p.add_argument("--full", action="store_true", help="every line of every difference")
    p = sub.add_parser("file", help="upstream's current version of one file")
    p.add_argument("path")
    p.add_argument("--diff", action="store_true", help="how this copy's file differs from it")
    p = sub.add_parser("take", help="write upstream's version of a file here, where this copy never changed it")
    p.add_argument("path", nargs="+")
    p.add_argument("--anyway", action="store_true",
                   help="although this copy decided not-relevant or adapted about an earlier change to the file")
    p = sub.add_parser("decide", help="record what this copy does with a change")
    p.add_argument("change", nargs="*")
    p.add_argument("--as", dest="decision", choices=DECISIONS)
    p.add_argument("--reason", help="why, in one or two sentences")
    p.add_argument("--local", action="append", metavar="PATH", help="a file of this copy the change was built into (repeatable)")
    p.add_argument("--same", action="store_true", help="every open change whose files already equal upstream's: adopted")
    p.add_argument("--again", action="store_true", help="replace a decision already recorded")
    p.add_argument("--run", help="the run id of the audit that decides")
    p = sub.add_parser("close", help="move the review to upstream's commit once every change has a decision")
    p.add_argument("--run", help="the run id of the audit that closes")
    p = sub.add_parser("compare", help="every platform file here against upstream's, by content")
    p.add_argument("--paths", action="store_true", help="name every file that is not equal")
    p = sub.add_parser("start", help="set the upstream commit the review starts from")
    p.add_argument("commit")
    p.add_argument("--reason", help="why there")
    p.add_argument("--again", action="store_true", help="although the review already stands somewhere")
    p.add_argument("--run", help="the run id of the audit")
    p = sub.add_parser("log", help="what was decided")
    p.add_argument("--run", help="only the decisions of this run")
    p.add_argument("--since", metavar="YYYY-MM-DD", help="only decisions from this day on")
    a = ap.parse_args(argv)
    if a.cmd is None:  # a call without a command asks where the review stands
        a = ap.parse_args([*(argv if argv is not None else sys.argv[1:]), "status"])
    root = Path(a.root).resolve()
    try:
        return {"status": cmd_status, "list": cmd_list, "show": cmd_show, "file": cmd_file, "take": cmd_take,
                "decide": cmd_decide, "close": cmd_close, "compare": cmd_compare, "start": cmd_start,
                "log": cmd_log}[a.cmd](root, a)
    except (fs.ForkError, compose_prompts.ProfileError) as exc:
        print(f"upstream_review: {exc}", file=sys.stderr)
        return 2
    except Exception:  # noqa: BLE001 (a fault of this tool is never read as an answer about the review)
        traceback.print_exc()
        print("upstream_review: stopped on a fault of its own, nothing was decided by this call", file=sys.stderr)
        return 2


if __name__ == "__main__":
    import signal
    # git runs in groups of its own, so a stop has to reach them through run_git
    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, lambda n, _: sys.exit(128 + n))
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # `show … | head` ends quietly
    sys.exit(main())

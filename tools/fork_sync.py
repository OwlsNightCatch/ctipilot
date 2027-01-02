#!/usr/bin/env python3
"""Make a copy of this platform an organization's own instance, and check that every path has its class.

    python3 tools/fork_sync.py init [--apply]          # a fresh copy becomes an empty instance
    python3 tools/fork_sync.py init --adopt [--apply]  # an existing fork becomes one, nothing deleted
    python3 tools/fork_sync.py check                   # every path classified, the review record well formed

An instance takes the platform and never the intelligence.
`config/fork-manifest.yaml` says which path is which. Guide:
docs/private-deployment.md.

Nothing here brings upstream's later changes. An instance and upstream are
separate projects: the instance's audit reads upstream with
`tools/upstream_review.py`, which only reads, and builds what fits into its
own copy (docs/adr/0091).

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
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts  # noqa: E402
import merge_state  # noqa: E402

MANIFEST = "config/fork-manifest.yaml"
INSTANCE = "config/instance.yaml"
CLASSES = ("platform", "instance", "shared")
REVIEWS = ("keys", "recipes", "text", "by-hand")  # what of a shared path is upstream's part (tools/upstream_review.py)
GIT_MAX = 120    # seconds for a git command on this machine
FETCH_MAX = 180  # seconds for one fetch: 1 to 4 MB, or upstream's whole 110 MB from a server that cannot filter
MEMORY_INDEX = ".claude/memory/MEMORY.md"

# Per source: true for one deployment only. Everything else is the recipe.
SOURCE_STATE = ("last_successful_fetch", "consecutive_failures", "consecutive_fetch_failures",
                "consecutive_quiet_periods", "contributing_runs")

# The intelligence. No manifest can open it, whatever upstream's says.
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
            p, c, m = r.get("path", ""), r.get("class"), r.get("review")
            if not p or p in seen:
                out.append(f"{MANIFEST}: path {p!r} is empty or stands twice")
            seen.add(p)
            if c not in CLASSES:
                out.append(f"{MANIFEST}: {p}: class {c!r} is none of {', '.join(CLASSES)}")
            if "merge" in r:
                out.append(f"{MANIFEST}: {p}: `merge` is no key any more, nothing merges. A shared path says `review`")
            if (c == "shared") != bool(m) or (m and m not in REVIEWS):
                out.append(f"{MANIFEST}: {p}: a shared path, and only one, needs `review`: {', '.join(REVIEWS)}")
            if c != "instance" and is_content(p):
                out.append(f"{MANIFEST}: {p}: upstream's own content, its class is instance")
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
    return compose_prompts.parse_yaml_subset(p.read_text(encoding="utf-8"), source=INSTANCE)


def own_paths(inst: dict | None) -> list[str]:
    own = (inst or {}).get("own_paths") or []
    if isinstance(own, str):  # one path written without the list
        own = [own]
    return [p for p in own if isinstance(p, str) and p.strip("*/ ")]


def load_manifest(root: Path, inst: dict | None) -> Manifest:
    return Manifest((root / MANIFEST).read_text(encoding="utf-8"), own_paths(inst))


# --------------------------------------------------------------------------- config files and the memory index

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
                if val == "|":
                    kind = "text"
                elif j >= len(lines) or (indent(lines[j]) <= ind and not lines[j].lstrip().startswith("- ")):
                    kind = "value"  # a key without a value: the next line is no child of it
                else:
                    kind = "list" if lines[j].lstrip().startswith("- ") else "map"
                if kind == "value":
                    pass
                elif kind == "map":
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


def set_value(text: str, path: tuple, value: str) -> str:
    """Replace one value of a config file, comments untouched."""
    lines = text.splitlines()
    span = yaml_keys(lines).get(path)
    if span:
        head = re.match(r"(\s*[A-Za-z_]\w*\s*:)", lines[span[0]]).group(1)
        lines[span[0]:span[1]] = [f'{head} "{value}"']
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


def drop_empty(d: Path, root: Path) -> None:
    while d != root and d.is_dir() and not any(d.iterdir()):
        d.rmdir()
        d = d.parent


def changed_files(root: Path) -> list[str]:
    """Every path that differs from HEAD, untracked ones included."""
    out, recs = [], iter(git(root, "status", "--porcelain", "-z", "-uall").split("\0"))
    for rec in recs:
        if rec:
            out.append(rec[3:])
            if rec[0] in "RC":
                out.append(next(recs))
    return out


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


# --------------------------------------------------------------------------- check

def tracked(root: Path) -> list[str]:
    return [p for p in git(root, "ls-files", "-z", "-co", "--exclude-standard").split("\0") if p]


def check(root: Path) -> list[str]:
    """Every problem as one line, empty when every path has its class."""
    inst = read_instance(root)
    man = load_manifest(root, inst)
    out = list(man.problems)
    tops = sorted({p for p in tracked(root) if man.cls(p) is None})
    out += [f"{p}: no line of {MANIFEST} covers it. Say whether it is platform or an instance's own"
            + (f", or name it in own_paths of {INSTANCE}" if inst else "") for p in tops[:20]]
    import upstream_review  # noqa: PLC0415 (it imports this file)
    return out + upstream_review.ledger_problems(root)


def _own_git(root: Path):
    """The instance's own remotes, main branch and branch prefix (tools/gitconf.py).
    Never upstream's: that address stands in config/instance.yaml."""
    import gitconf  # noqa: PLC0415
    return gitconf.resolve(root)


def cmd_check(root: Path, a) -> int:
    problems = check(root)
    for p in problems:
        print(f"check: {p}")
    if not problems:
        role = "instance" if (root / INSTANCE).is_file() else "upstream"
        print(f"check: ok ({role}, {len(tracked(root))} paths classified)")
    return 1 if problems else 0


# --------------------------------------------------------------------------- init

BACKLOG_ROW = re.compile(r"^\| 20\d\d-", re.M)
FRESH_STATE = {"last_successful_fetch": None, "consecutive_failures": 0,
               "consecutive_fetch_failures": 0, "consecutive_quiet_periods": 0}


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
# Written by tools/fork_sync.py init. The file is yours to edit.
#
# upstream_url     the repository this copy learns from. The quality audit reads
#                  it with tools/upstream_review.py and builds what fits into
#                  this copy. Nothing is merged and nothing is ever sent there.
#                  Empty: the audit reads no upstream.
# upstream_branch  its main branch.
# start_commit     the upstream commit this copy was made from. The first review
#                  starts there. Later ones go on from state/upstream_review.json.
# own_paths        paths that are yours although upstream ships them or knows
#                  nothing of them. The review leaves upstream's changes to them
#                  out, and `fork_sync.py check` accepts them. A line ending in
#                  / or * covers everything that starts with it.
#                  Example: a deploy workflow you replaced
#   - ".github/workflows/deploy-site.yml"

upstream_url: "{url}"
upstream_branch: "{branch}"
start_commit: "{commit}"
own_paths: []
"""


def same_repo(a: str, b: str) -> bool:
    """Whether two addresses name one repository: the last two parts of the
    path decide, so ssh, www and a proxy in front change nothing."""
    x, y = (tuple(re.split(r"[/:]", re.sub(r"\.git$", "", u.strip().rstrip("/")).lower())[-2:]) for u in (a, b))
    return len(x) == 2 and x == y


def adopt(root: Path, up, theirs: dict, url: str, branch: str, base: str, unknown: list[str],
          apply: bool) -> int:
    """Make an existing fork an instance: write its config/instance.yaml, change no other file."""
    own = sorted({p.split("/", 1)[0] + "/" if "/" in p else p for p in unknown})
    print(f"init: adopt this fork at upstream's commit {base[:10]}. Every file stays, {INSTANCE} is written")
    _show("paths upstream does not know, into own_paths", own)
    same = []
    for rel, key in (("config/branding.yaml", ("site", "url")), ("config/branding.yaml", ("site", "github_repo")),
                     ("config/branding.yaml", ("analytics", "provider")), ("config/org-profile.yaml", ("deployment", "site_url"))):
        was, f = up.blob(rel, theirs.get(rel, ("", None))[1]), root / rel
        both = [x.splitlines() for x in ((was or b"").decode("utf-8"), f.read_text(encoding="utf-8") if f.is_file() else "")]
        spans = [yaml_keys(x).get(key) for x in both]
        if all(spans) and both[0][spans[0][0]] == both[1][spans[1][0]] and not both[0][spans[0][0]].endswith((' ""', '"none"')):
            same.append(f"{rel}: {'.'.join(key)}")
    _show("still upstream's value, set your own", same)
    if not apply:
        print("init: dry run, nothing written. Run it with --apply")
        return 0
    text = INSTANCE_TEXT.format(url=url, branch=branch, commit=base)
    if own:
        text = text.replace("own_paths: []", "own_paths:\n" + "\n".join(f'  - "{p}"' for p in own))
    (root / INSTANCE).write_text(text, encoding="utf-8")
    print("init: done. Commit it. `python3 tools/upstream_review.py status` then shows what upstream changed since")
    return 0


def cmd_init(root: Path, a) -> int:
    if (root / INSTANCE).is_file():
        raise ForkError(f"{INSTANCE} exists: this is an instance already")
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
    import upstream_review  # noqa: PLC0415 (it imports this file)
    up = upstream_review.Upstream(root, url, branch)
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
    (root / "README.md").write_text(README.format(name="CTI platform instance", upstream=re.sub(r"\.git$", "", url)),
                                    encoding="utf-8")
    (root / INSTANCE).write_text(INSTANCE_TEXT.format(url=url, branch=branch, commit=base), encoding="utf-8")
    comp = root / "tools/compose_prompts.py"
    if comp.is_file():
        p = subprocess.run([sys.executable, str(comp), "--write", "--quiet"], cwd=root, capture_output=True, text=True)
        if p.returncode != 0:
            print(p.stderr.strip())
            return 1
    print(f"init: done, at upstream's commit {base[:10]}. Next: fill config/org-profile.yaml and "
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
    sub.add_parser("check", help="every path is classified and the review record is well formed")
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    try:
        return {"init": cmd_init, "check": cmd_check}[a.cmd](root, a)
    except (ForkError, compose_prompts.ProfileError, merge_state.MergeError) as exc:
        print(f"fork_sync: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    os.environ.setdefault("GIT_TERMINAL_PROMPT", "0")
    # git runs in groups of its own, so a stop has to reach them through run_git
    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, lambda n, _: sys.exit(128 + n))
    import fork_sync  # noqa: PLC0415 (one ForkError for this file and tools/upstream_review.py, which imports it by name)
    sys.exit(fork_sync.main())

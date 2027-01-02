#!/usr/bin/env python3
"""What fires changed in the platform's own code.

A fire may change tools, prompts, agent definitions and the site when it needs
the change, and its branch merges unattended. The weekly audit reads each of
those changes (operator decision of 2026-12-27). The commit title does not
find them: on 2026-12-25 a fire changed `tools/fetch_source.py` in a commit of
its own, titled "tools: ...". Every commit of a cloud session carries a
`Claude-Session:` trailer, and that joins it to the session's `run:` commit.

    python3 tools/fire_changes.py --since <YYYY-MM-DD or commit>
        # each commit of a fire that touched tools/, prompts/, agents/, AGENTS.md,
        # .claude/, memory/, site/, config/, .github/ or a file generated for one harness
        # (CLAUDE.md, .opencode/, opencode.jsonc): date, title, run id, session, files
    python3 tools/fire_changes.py --since <YYYY-MM-DD or commit> --all
        # the commits of audits and other sessions in the same form
    python3 tools/fire_changes.py --diff <commit>
        # that commit's diff for those paths

Whose commit it is, read from the whole history the clone holds:
  fire    its session committed a new run record `runs/<date>/<run-id>-intel.md`,
          or a commit titled `run: <run-id>-intel`
  audit   the same with a `<run-id>-audit` (titles `run:` and `audit:`)
  other   its session committed neither: an interactive session, or a fire that
          stopped before its run commit
Audits and other sessions are left out of the list and named on one line each,
so a wrong guess stays visible. A commit without the trailer is counted.
Both it and a merge name their committer: a cloud session commits as `Claude`,
a session on the operator's machine as `Claude Code`. Anybody can set that name.
What a merge brings in stands in its own commit. A merge that wrote lines
neither side had (a conflict solved by hand, or a change hidden in the merge)
is listed for itself. One that git joined alone is not, and neither is one that
took a side whole.

It reads git only and changes nothing. In a shallow clone that does not reach
back to the date it says so, names the `git fetch` call and exits 3. Exit 2 is
a wrong argument. Stdlib only.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATHS = ("tools/", "prompts/", "agents/", "AGENTS.md", ".claude/", "memory/", "site/", "config/", ".github/", "CLAUDE.md",
         ".opencode/", "opencode.jsonc")
FETCH_MARGIN = 7   # days
RUN_ID = r"\d{4}-\d{2}-\d{2}T\d{4}Z-(?:intel|audit)"
_RECORD_RE = re.compile(rf"^A\truns/\d{{4}}-\d{{2}}-\d{{2}}/({RUN_ID})\.md$", re.M)
_TITLE_RE = re.compile(rf"^(?:run|audit):.*?\b({RUN_ID})\b")
_SINCE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})(?:T(\d{2}:\d{2})(?::\d{2})?Z?)?$")


class Usage(Exception):
    pass


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-c", "core.quotepath=false", *args], cwd=root, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def resolve(root: Path, name: str) -> str:
    """The commit a name stands for, "" when the clone does not hold it."""
    p = git(root, "rev-parse", "--verify", "--quiet", "--end-of-options", f"{name}^{{commit}}")
    return p.stdout.strip() if p.returncode == 0 else ""


def history(root: Path) -> list[dict]:
    """Every commit HEAD reaches, newest first, merges left out, with its files under PATHS."""
    p = git(root, "log", "--no-merges", "--name-status", "--no-renames",
            "--format=%x1e%H%x1f%cI%x1f%cn%x1f%P%x1f%(trailers:key=Claude-Session,valueonly,separator=%x20)%x1f%s%x1f",
            "HEAD")
    if p.returncode != 0:
        raise Usage(f"git log failed: {p.stderr.strip()[:200]}")
    out = []
    for block in p.stdout.split("\x1e")[1:]:
        sha, at, by, parents, session, title, files = block.split("\x1f", 6)
        m = _TITLE_RE.match(title) or _RECORD_RE.search(files)
        out.append({"sha": sha, "at": datetime.fromisoformat(at.replace("Z", "+00:00")).astimezone(timezone.utc),
                    "by": by, "root": not parents.strip(), "session": session.strip(), "title": title,
                    "run_id": m.group(1) if m else "",
                    "files": [f for ln in files.splitlines() if (f := ln.partition("\t")[2]).startswith(PATHS)]})
    return out


def own_merges(root: Path) -> list[dict]:
    """Every merge HEAD reaches that wrote lines under PATHS which no parent had. A file whose two sides
    git joined by itself has an empty combined diff and is not named."""
    p = git(root, "log", "--merges", "--cc", "--patch", "--no-color", "--no-ext-diff", "--no-textconv", "--no-renames",
            "--format=%x1e%H%x1f%cI%x1f%cn%x1f%s%x1f", "HEAD", "--", *PATHS)
    if p.returncode != 0:
        raise Usage(f"git log failed: {p.stderr.strip()[:200]}")
    out = []
    for block in p.stdout.split("\x1e")[1:]:
        sha, at, by, title, patch = (block.split("\x1f", 4) + [""] * 4)[:5]
        if names := re.findall(r"^diff --cc (.+)$", patch, re.M):
            out.append({"sha": sha, "at": datetime.fromisoformat(at.replace("Z", "+00:00")).astimezone(timezone.utc), "by": by,
                        "title": title, "files": names})
    return out


def is_shallow(root: Path) -> bool:
    return git(root, "rev-parse", "--is-shallow-repository").stdout.strip() == "true"


def classify(commits: list[dict]) -> None:
    """Set `whose` (fire, audit, other, or "" without a trailer) and `runs`, the
    run ids its session committed."""
    runs: dict[str, set[str]] = {}
    for c in commits:
        if c["session"] and c["run_id"]:
            runs.setdefault(c["session"], set()).add(c["run_id"])
    for c in commits:
        ids = {c["run_id"]} if c["run_id"] else runs.get(c["session"], set())
        c["runs"] = sorted(ids)
        c["whose"] = ("fire" if any(i.endswith("-intel") for i in ids) else "audit" if ids
                      else "other" if c["session"] else "")


def _remote(root: Path) -> str:
    """The remote and the main branch this checkout reads from (tools/gitconf.py), `origin main` when
    nothing names another. The branch is named: a clone of one branch follows only that one, and
    without the name the call left the main branch as shallow as before (2026-12-27 audit)."""
    try:
        import gitconf  # noqa: PLC0415
        s = gitconf.resolve(root)
        return f"{s.pull_remote} {s.main_branch}"
    except Exception:  # noqa: BLE001 (a hint must never stop the review)
        return "origin main"


def collect(root: Path, since: str) -> dict:
    """{commits, merges, late, fetch}: the classified commits since a date or
    after a commit that touched PATHS. `late` says why the range is cut."""
    shallow, m = is_shallow(root), _SINCE_RE.match(since)
    commits, merges = history(root), own_merges(root)
    classify(commits)
    late = fetch = ""
    if m:
        start = datetime.fromisoformat(f"{m.group(1)}T{m.group(2) or '00:00'}:00+00:00")
        picked, merges = ([c for c in rows if c["at"] >= start] for rows in (commits, merges))
        # Git reads a bare date at the present time of day, so the time stands in full.
        # The margin holds a commit before the range, which shows that the clone reaches it.
        fetch = f"git fetch --shallow-since={(start - timedelta(days=FETCH_MARGIN)):%Y-%m-%dT%H:%M:%SZ} {_remote(root)}"
        if shallow and commits and min(c["at"] for c in commits) > start:
            late = f"this shallow clone begins at {min(c['at'] for c in commits):%Y-%m-%dT%H:%MZ}, after {since}"
    else:
        sha = resolve(root, since)
        fetch = f"git fetch --shallow-since=<YYYY-MM-DDTHH:MM:SSZ, before that commit> {_remote(root)}"
        if not sha:
            if not shallow:
                raise Usage(f"--since {since!r} is no date (YYYY-MM-DD) and no commit of this clone")
            return {"commits": [], "merges": [], "late": f"this shallow clone does not hold the commit {since}", "fetch": fetch}
        after = set(git(root, "rev-list", f"{sha}..HEAD").stdout.split())
        picked, merges = ([c for c in rows if c["sha"] in after] for rows in (commits, merges))
    # git shows the oldest commit of a shallow clone as if it had added every file
    return {"commits": [c for c in picked if c["files"] and not (shallow and c["root"])],
            "merges": merges, "late": late, "fetch": fetch}


def _block(c: dict) -> list[str]:
    run = c["run_id"] or (f"{', '.join(c['runs'])} (by its session)" if c["runs"] else "none")
    return [f"{c['sha'][:9]} {c['at']:%Y-%m-%dT%H:%MZ} {c['title']}", f"  run: {run}",
            f"  session: {c['session'] or 'no trailer'}", f"  files ({len(c['files'])}): {', '.join(c['files'])}"]


def render(got: dict, since: str, everything: bool = False) -> str:
    rows = got["commits"]
    fires = [c for c in rows if c["whose"] == "fire"]
    lines = [f"# Commits of fires since {since} that touched {', '.join(PATHS)}: {len(fires)}"]
    if got["late"]:
        lines.append(f"INCOMPLETE: {got['late']}. Run `{got['fetch']}`, then this command again")
    for c in fires:
        lines += _block(c)
    if not fires:
        lines.append("none")
    for whose, how in (("audit", "their session committed an audit's run record"),
                       ("other", "their session committed no run record: an interactive session, or a fire that stopped before it")):
        some = [c for c in rows if c["whose"] == whose]
        if some:
            lines.append(f"## {'Listed' if everything else 'Left out'}: {len(some)} of {whose} sessions ({how})")
            for c in some:
                lines += _block(c) if everything else [f"{c['sha'][:9]} {c['title'][:110]} ({len(c['files'])} files)"]
    bare = [c for c in rows if not c["whose"]]
    if bare:
        lines.append(f"## Without a `Claude-Session:` trailer, so not attributed: {len(bare)}")
        lines += [f"{c['sha'][:9]} by {c['by']}: {c['title'][:110]} ({len(c['files'])} files)" for c in bare]
    if got["merges"]:
        lines.append(f"## Merges with a change of their own, by anybody: {len(got['merges'])}")
        lines += [f"{c['sha'][:9]} by {c['by']}: {c['title'][:110]} ({len(c['files'])} files): {', '.join(c['files'][:8])}" for c in got["merges"]]
    if fires or got["merges"]:
        lines.append("Read one with `python3 tools/fire_changes.py --diff <commit>`")
    return "\n".join(lines) + "\n"


def diff(root: Path, name: str) -> str:
    sha = resolve(root, name)
    if not sha:
        raise Usage(f"--diff {name!r} is no commit of this clone")
    p = git(root, "show", "--no-color", "--no-ext-diff", "--no-textconv", "--stat", "--patch",
            "--format=%h %cI %s", sha, "--", *PATHS)
    if p.returncode != 0:
        raise Usage(f"git show failed: {p.stderr.strip()[:200]}")
    return p.stdout if p.stdout.strip() else f"{sha[:9]} touched none of {', '.join(PATHS)}\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--since", metavar="DATE_OR_COMMIT", help="YYYY-MM-DD, YYYY-MM-DDTHH:MMZ, or a commit (itself left out)")
    g.add_argument("--diff", metavar="COMMIT", help="print one commit's diff for the platform paths")
    ap.add_argument("--all", action="store_true", help="with --since: list audits and other sessions in full too")
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    try:
        if a.diff:
            sys.stdout.write(diff(root, a.diff))
            return 0
        got = collect(root, a.since)
    except (Usage, ValueError) as exc:
        print(f"fire_changes: {exc}", file=sys.stderr)
        return 2
    sys.stdout.write(render(got, a.since, a.all))
    return 3 if got["late"] else 0


if __name__ == "__main__":
    sys.exit(main())

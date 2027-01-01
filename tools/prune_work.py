#!/usr/bin/env python3
"""Folders under work/ older than 14 days leave the tree.

    python3 tools/prune_work.py [--now YYYY-MM-DDTHH:MM:SSZ]   # what would leave and what stays, changes nothing
    python3 tools/prune_work.py --save                         # first: save into state/ what later fires need of them
    python3 tools/prune_work.py --apply                        # remove them with `git rm`, staged with the five saves, not committed

The history of git keeps every folder: `git log --oneline -- work/<folder>`
finds the commits, `git show <commit>:work/<folder>/<file>` prints a file.

THE BOUND. The days count back from the start of the newest intel fire that
swept (`cadence.last_sweep`), not from today: while no fire runs, nothing gets
older. They are 14, plus every day of the gap before that fire
(`cadence.stretch_days`), which is what the fires' own 14-day memories read.

HOW OLD A FOLDER IS.
  - Its name begins with a date (a run id, a day, an ISO week): that date.
  - Any other name (a review, a one-time program): the later of the day the
    name holds and the last commit that touched the folder. In a shallow clone
    git may not know that commit. Then the day in the name counts alone, and a
    folder without one stays until a clone knows it (`git fetch --deepen`).
  - No name is kept for good.

WHAT STAYS WHATEVER ITS AGE. A run that is still open (its folder holds a
claim file and `runs/` has no record of it), a folder younger than a day, one
with changes that are not committed, and one with a link that leaves work/.

It stops when a file under state/ lacks something the leaving folders hold
(tools/work_state.py) and names the file. It reads and removes only what git
tracks under work/. Files that git ignores there (page bodies of a local clone)
stay on disk and are counted.

Exit: 0 done or nothing to do, 1 a save is missing (nothing removed), 2 a
wrong call or a tree it will not touch.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import cadence  # noqa: E402
import work_state  # noqa: E402

KEEP_DAYS = 14
# Only the removed paths: the audit that prunes has changed and new files of its own under work/.
# Without --no-renames a new file with the text of a removed one hides the removal.
UNDO = ("git diff --cached --no-renames --name-only --diff-filter=D -z -- work/ | "
        "git restore --staged --worktree --pathspec-from-file=- --pathspec-file-nul")
_DAY = re.compile(r"(?<!\d)(\d{4})-(\d\d)-(\d\d)(?!\d)")
_WEEK = re.compile(r"^(\d{4})-W(\d\d)(?!\d)")


def _deepen_hint(n: int) -> str:
    """The command that fetches more history of the main branch, on the remote and branch in force."""
    try:
        import gitconf  # noqa: PLC0415
        s = gitconf.resolve(ROOT)
        return f"git fetch --deepen {n} {s.remote()} {s.main_branch}"
    except Exception:  # noqa: BLE001: a hint never stops the tool
        return f"git fetch --deepen {n} origin main"


class Row(NamedTuple):
    name: str
    files: int
    size: int
    at: datetime | None      # how old the folder is, None when nothing says it
    leaves: bool
    why: str


class Refused(RuntimeError):
    """A tree this tool does not touch."""


def git(*args: str) -> str:
    got = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=ROOT, capture_output=True, text=True)
    if got.returncode:
        raise Refused(f"git {args[0]} failed: {got.stderr.strip()[:300]}")
    return got.stdout


def tracked() -> dict[str, list[str]]:
    """{folder under work/: its tracked paths}."""
    out: dict[str, list[str]] = {}
    for path in git("ls-files", "-z", "--", "work/").split("\0"):
        parts = path.split("/")
        if len(parts) > 2 and parts[0] == "work":
            out.setdefault(parts[1], []).append(path)
    return out


def _end_of(day: date) -> datetime:
    return datetime(day.year, day.month, day.day, 23, 59, 59, tzinfo=timezone.utc)


def named_day(name: str) -> tuple[datetime | None, bool]:
    """(the time a folder's name says, whether the name begins with it). A day
    and a week mean their last second."""
    if when := cadence.run_time(name):
        return when, True
    try:
        if m := _WEEK.match(name):
            return _end_of(date.fromisocalendar(int(m[1]), int(m[2]), 7)), True
        days = list(_DAY.finditer(name))
        if days:
            m = days[0] if days[0].start() == 0 else days[-1]
            return _end_of(date(int(m[1]), int(m[2]), int(m[3]))), m.start() == 0
    except ValueError:
        pass
    return None, False


def last_commit(name: str) -> datetime | None:
    """When a commit last touched the folder, None where a shallow clone cannot know."""
    line = git("log", "-1", "--format=%H %ct", "--", f"work/{name}").split()
    if not line:
        return None
    shallow = ROOT / git("rev-parse", "--git-path", "shallow").strip()
    if shallow.is_file() and line[0] in shallow.read_text(encoding="utf-8").split():
        return None
    return datetime.fromtimestamp(int(line[1]), timezone.utc)


def bound(now: datetime) -> datetime | None:
    """What is older leaves. None before the first fire: then nothing does."""
    last = cadence.last_sweep(now, root=ROOT)
    if last is None:
        return None
    newest = datetime.strptime(last["started"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return newest - timedelta(days=cadence.stretch_days(KEEP_DAYS, newest, root=ROOT))


def _leaves_work(path: Path) -> bool:
    work = (ROOT / "work").resolve()
    return work not in path.resolve().parents


def stays(name: str, paths: list[str], at: datetime | None, now: datetime, dirty: set[str]) -> str:
    """Why a folder stays although it is old enough, "" when it may leave."""
    folder = ROOT / "work" / name
    if folder.is_symlink() or _leaves_work(folder) or any((ROOT / p).is_symlink() and _leaves_work(ROOT / p) for p in paths):
        return "holds a link that leaves work/"
    if at is not None and now - at < timedelta(days=1):
        return "younger than a day"
    if any(p.endswith(".claim") for p in paths) and not (ROOT / "runs" / name[:10] / f"{name}.md").is_file():
        return "open: a claim file and no run record"
    if name in dirty:
        return "holds changes that are not committed"
    return ""


def plan(now: datetime) -> tuple[datetime | None, list[Row]]:
    """(the bound, one row per folder, oldest first)."""
    work = ROOT / "work"
    if work.is_symlink() or (work.exists() and work.resolve() != ROOT.resolve() / "work"):
        raise Refused("work/ is a link")
    limit, rows = bound(now), []
    dirty = {p[3:].strip('"').split("/")[1] for p in git("status", "--porcelain", "--no-renames", "--", "work/").splitlines()
             if p[3:].count("/") > 0}
    for name, paths in tracked().items():
        at, first = named_day(name)
        if not first:
            touched = last_commit(name)
            at = max(filter(None, (at, touched)), default=None)
        size = sum(os.lstat(ROOT / p).st_size for p in paths if os.path.lexists(ROOT / p))
        why = ("no fire on record" if limit is None else f"its age is not known here (`{_deepen_hint(200)}`)"
               if at is None else "" if at < limit else "in the kept days")
        why = why or stays(name, paths, at, now, dirty)
        rows.append(Row(name, len(paths), size, at, not why, why or "older"))
    return limit, sorted(rows, key=lambda r: (r.at is None, r.at or now, r.name))


def _mb(n: int) -> str:
    return f"{n / 1e6:.1f} MB"


def render(limit: datetime | None, rows: list[Row]) -> str:
    out = [f"work/ keeps what is from {limit:%Y-%m-%dT%H:%MZ} on ({KEEP_DAYS} days before the newest fire, longer after a pause)"
           if limit else "no intel fire on record: nothing leaves"]
    for r in rows:
        out.append(f"{'remove' if r.leaves else 'keep':6}  {f'{r.at:%Y-%m-%d}' if r.at else 'no date':10}  {_mb(r.size):>9}  "
                   f"{r.files:>5} files  work/{r.name}" + ("" if r.leaves else f"  ({r.why})"))
    for word, some in (("remove", [r for r in rows if r.leaves]), ("keep", [r for r in rows if not r.leaves])):
        out.append(f"{word}: {len(some)} folder(s), {sum(r.files for r in some)} files, {_mb(sum(r.size for r in some))}")
    return "\n".join(out)


def missing(rows: list[Row]) -> list[tuple[str, str]]:
    return work_state.gaps([ROOT / "work" / r.name for r in rows if r.leaves])


def stage_saves() -> list[str]:
    """Stage the files under state/ that stand in for the folders, so that no
    commit can hold the removal without them."""
    there = [path for path, _ in work_state.OWNERS if (ROOT / path).is_file()]
    if there:
        git("add", "--", *there)
    return there


def remove(rows: list[Row]) -> None:
    names = [r.name for r in rows if r.leaves]
    for i in range(0, len(names), 100):
        git("rm", "-r", "-q", "--", *(f":(top,literal)work/{n}" for n in names[i:i + 100]))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="print the list and change nothing (the default)")
    mode.add_argument("--save", action="store_true", help="fold every run folder of work/ into the files under state/")
    mode.add_argument("--apply", action="store_true", help="stage the saves and remove the listed folders with `git rm`, without a commit")
    ap.add_argument("--now", help="UTC ISO 8601 Z, default the container clock")
    args = ap.parse_args(argv)
    now = datetime.now(timezone.utc)
    if args.now:
        try:
            now = datetime.strptime(args.now, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        except ValueError:
            ap.error("--now takes YYYY-MM-DDTHH:MM:SSZ")
    if args.save:
        for path, changed in work_state.save(work_state.run_folders(ROOT)):
            print(f"save: {path} {'written' if changed else 'holds everything already'}")
        return 0
    try:
        limit, rows = plan(now)
        print(render(limit, rows))
        if not any(r.leaves for r in rows):
            return 0
        lacking = missing(rows)
        for path, folder in lacking:
            print(f"STOP: {path} " + (f"lacks what work/{folder} holds" if (ROOT / path).is_file() else "does not exist"))
        if lacking:
            print("Nothing removed. Run `python3 tools/prune_work.py --save` first")
            return 1
        if not args.apply:
            print("dry run: every save is in place. `--apply` removes the folders")
            return 0
        saves = stage_saves()
        remove(rows)
    except Refused as exc:
        print(f"prune_work: {exc}. Nothing more removed", file=sys.stderr)
        return 2
    left = [r.name for r in rows if r.leaves and (ROOT / "work" / r.name).exists()]
    print(f"removed and staged, with the {len(saves)} file(s) under state/ that keep what later fires need. "
          f"Undo the removal before the commit: `{UNDO}`"
          + (f". {len(left)} of the folders still hold files that git ignores" if left else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The prune of work/ removes what is old and saved, and nothing else.

    python3 tools/test_prune_work.py

Every case runs on a git repository of its own in a temporary directory.
"""
from __future__ import annotations

import contextlib
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prune_work as pw  # noqa: E402

NEWEST = "2026-12-27T0400Z-intel"
NOW = "2026-12-27T14:00:00Z"


def _git(root: Path, *args: str, day: str = "2026-12-26") -> str:
    env = {**os.environ, "GIT_AUTHOR_DATE": f"{day}T12:00:00Z", "GIT_COMMITTER_DATE": f"{day}T12:00:00Z",
           "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args], cwd=root, env=env,
                          capture_output=True, text=True, check=True).stdout


def _record(root: Path, run: str) -> None:
    path = root / "runs" / run[:10] / f"{run}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'---\nrun_id: {run}\nstarted: "{run[:13]}:{run[13:15]}:00Z"\n---\n')


def _folder(root: Path, name: str, file: str = "notes.md") -> Path:
    path = root / "work" / name / file
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x" * 1000)
    return path


class Repo:
    """A repository with these work folders, committed on the day given, and these fires on record."""

    def __init__(self, folders: dict, fires=(NEWEST, "2026-12-26T0400Z-intel"), gaps=()):
        self.root = Path(tempfile.mkdtemp())
        _git(self.root, "init", "-q")
        for keep in ("entries/2026-01-01/a.md", "runs/2026-01-01/old.md", "retros/2026-01-01/old.md", "state/x.json", "docs/a.md"):
            (self.root / keep).parent.mkdir(parents=True, exist_ok=True)
            (self.root / keep).write_text("stays\n")
        for run in fires:
            _record(self.root, run)
        for name, day in folders.items():
            _folder(self.root, name)
            _git(self.root, "add", "-A")
            _git(self.root, "commit", "-q", "-m", name, day=day)
        self.gaps = list(gaps)

    def __enter__(self):
        self.saved = pw.ROOT, pw.work_state.gaps
        pw.ROOT, pw.work_state.gaps = self.root, lambda folders: self.gaps
        return self

    def __exit__(self, *exc):
        pw.ROOT, pw.work_state.gaps = self.saved

    def run(self, *args: str, now: str = NOW) -> tuple[int, str]:
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(out):
            code = pw.main([*args, "--now", now])
        return code, out.getvalue()

    def leaving(self, now: str = NOW) -> set:
        return {r.name for r in pw.plan(datetime.strptime(now, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc))[1] if r.leaves}


OLD, EDGE, YOUNG = "2026-12-13T0359Z-intel", "2026-12-13T0400Z-intel", "2026-12-20T1406Z-audit"


def test_the_bound_is_14_days_before_the_newest_fire_to_the_minute():
    with Repo({OLD: "2026-12-13", EDGE: "2026-12-13", YOUNG: "2026-12-20", NEWEST: "2026-12-26"}) as r:
        assert r.leaving() == {OLD}, r.leaving()


def test_a_pause_stretches_the_days_while_it_lasts_and_after_it():
    later = "2026-12-15T0400Z-intel"
    folders = {OLD: "2026-12-13", EDGE: "2026-12-13", later: "2026-12-15", NEWEST: "2026-12-26"}
    with Repo(folders) as r:
        assert r.leaving("2027-03-01T00:00:00Z") == {OLD}, "nothing gets older while no fire runs"
    back = "2027-01-06T0400Z-intel"   # the first fire after ten days: its own 14-day memories hold 23
    with Repo(folders, fires=(NEWEST, back)) as r:
        assert r.leaving("2027-01-06T14:00:00Z") == {OLD, EDGE}, r.leaving("2027-01-06T14:00:00Z")
    with Repo(folders, fires=(NEWEST, back, "2027-01-07T0400Z-intel")) as r:
        assert r.leaving("2027-01-07T14:00:00Z") == {OLD, EDGE, later}
    with Repo(folders, fires=()) as r:
        assert r.leaving() == set() and "nothing leaves" in r.run()[1]


def test_how_old_a_folder_is_by_its_name_or_its_last_commit():
    folders = {"2026-05-16-5bc123a0": "2026-12-26", "2026-W20-71c96b25": "2026-12-26",      # a date in front decides
               "2026-W50-aaaaaaaa": "2026-12-14",                                          # its Sunday is 12-13, which is kept
               "source-audit-2026-06-20": "2026-06-21", "review-2026-11-01": "2026-12-20",  # still worked on in December
               "migration": "2026-07-01", "program": "2026-12-20"}
    with Repo(folders) as r:
        assert r.leaving() == {"2026-05-16-5bc123a0", "2026-W20-71c96b25", "source-audit-2026-06-20", "migration"}, r.leaving()
        out = r.run()[1]
        assert "work/program  (in the kept days)" in out and "remove: 4 folder(s), 4 files, 0.0 MB" in out, out
    assert pw.named_day("2026-13-45-x") == (None, False) and pw.named_day("notes") == (None, False)


def test_a_shallow_clone_does_not_guess():
    with Repo({"migration": "2026-07-01", "source-audit-2026-06-20": "2026-06-21", "last": "2026-12-26"}) as r:
        clone = Path(tempfile.mkdtemp()) / "c"
        _git(r.root, "clone", "-q", "--depth", "1", f"file://{r.root}", str(clone))
        pw.ROOT = clone
        code, out = r.run()
        assert r.leaving() == {"source-audit-2026-06-20"} and "work/migration  (its age is not known here" in out, out


def test_what_is_open_changed_or_linked_out_stays():
    open_run, closed = "2026-10-21T1147Z-audit", "2026-10-25T1308Z-audit"
    with Repo({OLD: "2026-12-13", open_run: "2026-10-21", closed: "2026-10-25", "2026-10-02-link": "2026-10-02",
               "2026-10-03-inside": "2026-10-03", "2026-10-04T0400Z-intel": "2026-10-04"}) as r:
        for run in (open_run, closed):
            (r.root / "work" / run / "audit.claim").write_text("2026-10-21T11:47:00Z\n")
        _record(r.root, closed)
        os.symlink(r.root / "entries", r.root / "work" / "2026-10-02-link" / "out")
        os.symlink("notes.md", r.root / "work" / "2026-10-03-inside" / "in")
        _git(r.root, "add", "-A"), _git(r.root, "commit", "-q", "-m", "x")
        (r.root / "work" / "2026-10-04T0400Z-intel" / "new.md").write_text("not committed")
        assert r.leaving() == {OLD, closed, "2026-10-03-inside"}, r.leaving()
        out = r.run()[1]
        for why in ("open: a claim file and no run record", "holds a link that leaves work/", "changes that are not committed"):
            assert why in out, (why, out)


def test_a_dry_run_changes_nothing_and_apply_removes_only_under_work():
    with Repo({OLD: "2026-12-13", NEWEST: "2026-12-26"}) as r:
        (r.root / ".gitignore").write_text("*.txt\n")
        _git(r.root, "add", "-A"), _git(r.root, "commit", "-q", "-m", "x")
        _folder(r.root, OLD, "page.txt")
        for args in ((), ("--dry-run",)):
            code, out = r.run(*args)
            assert code == 0 and "dry run" in out and _git(r.root, "status", "--porcelain") == "", out
        code, out = r.run("--apply")
        assert code == 0 and f"remove  2026-12-13     0.0 MB      1 files  work/{OLD}" in out, out
        assert _git(r.root, "status", "--porcelain").splitlines() == [f"D  work/{OLD}/notes.md"]
        assert (r.root / "work" / OLD / "page.txt").is_file() and "1 of the folders still hold files that git ignores" in out, out
        assert f"work/{OLD}" not in r.run()[1], "what git ignores is no folder of this tool"
        assert _git(r.root, "show", f"HEAD:work/{OLD}/notes.md").startswith("xxx"), "the history keeps it"


def test_nothing_leaves_before_every_save_is_in_place():
    with Repo({OLD: "2026-12-13"}, gaps=[("state/x.json", OLD), ("state/watch_snapshots.json", OLD)]) as r:
        for args in ((), ("--apply",)):
            code, out = r.run(*args)
            assert code == 1 and f"STOP: state/x.json lacks what work/{OLD} holds" in out, out
            assert "STOP: state/watch_snapshots.json does not exist" in out and "--save" in out, out
            assert _git(r.root, "status", "--porcelain") == ""


def test_the_undo_brings_back_the_removed_files_and_nothing_else():
    with Repo({OLD: "2026-12-13", YOUNG: "2026-12-20"}) as r:
        own = _folder(r.root, YOUNG, "audit.claim")
        _git(r.root, "add", "-A"), _git(r.root, "commit", "-q", "-m", "x")
        own.write_text("changed by the running audit")
        new, loose = _folder(r.root, YOUNG, "plan.md"), _folder(r.root, YOUNG, "loose.md")
        _git(r.root, "add", str(new))
        before = _git(r.root, "status", "--porcelain")
        code, out = r.run("--apply")
        assert code == 0 and not (r.root / "work" / OLD).exists(), out
        undo = re.search(r"before the commit: `([^`]+)`", out)[1]
        subprocess.run(undo, shell=True, cwd=r.root, check=True, capture_output=True)
        assert (r.root / "work" / OLD / "notes.md").is_file()
        assert own.read_text() == "changed by the running audit" and new.is_file() and loose.is_file()
        assert _git(r.root, "status", "--porcelain") == before, (before, _git(r.root, "status", "--porcelain"))


def test_the_removal_is_staged_with_every_save():
    """The tool itself, in a repository of its own: no save may stay behind."""
    here = Path(__file__).resolve().parents[1]
    with Repo({OLD: "2026-12-13", "2026-12-06T1406Z-audit": "2026-12-06", NEWEST: "2026-12-26"}) as r:
        for part in ("tools", "site", "config", "entities"):
            shutil.copytree(here / part, r.root / part, ignore=shutil.ignore_patterns("_site", "__pycache__", "test_*", "node_modules"))
        shutil.rmtree(r.root / "entries"), shutil.rmtree(r.root / "runs" / "2026-01-01")
        old = "2026-08-02/judged"
        (r.root / "entries" / "2026-08-02").mkdir(parents=True)
        (r.root / "entries" / f"{old}.md").write_text('---\nid: 2026-08-02/judged\ntitle: "A flaw"\npriority: high\n---\nText.\n')
        (r.root / "work" / "2026-12-06T1406Z-audit" / "truth-TA.yaml").write_text(f"- entry: entries/{old}.md\n  verdict: clean\n")
        (r.root / pw.work_state.LEGACY).write_text('{"entries": {}}\n')
        (r.root / ".gitignore").write_text("__pycache__/\n")
        _git(r.root, "add", "-A"), _git(r.root, "commit", "-q", "-m", "x")

        def tool(*args):
            got = subprocess.run([sys.executable, "tools/prune_work.py", *args, "--now", NOW], cwd=r.root, capture_output=True, text=True)
            assert got.returncode == 0, (args, got.stdout[-800:], got.stderr[-1500:])
            return got.stdout
        tool("--save")
        assert old in (r.root / pw.work_state.LEGACY).read_text(), "the save this test is about"
        out = tool("--apply")
        rows = _git(r.root, "status", "--porcelain", "-uall").splitlines()
        assert {row[3:] for row in rows if row[3:].startswith("state/")} == {p for p, _ in pw.work_state.OWNERS}, rows
        assert not [row for row in rows if row[1] != " "], ("something is not staged", rows)
        assert any(row.startswith(f"D  work/{OLD}/") for row in rows) and "with the 5 file(s) under state/" in out, (rows, out)
    import publish_run
    assert {p for p, _ in pw.work_state.OWNERS} <= set(publish_run.FIXED_PATHS)


def test_a_work_folder_that_is_a_link_is_refused():
    with Repo({OLD: "2026-12-13"}) as r:
        (r.root / "work").rename(r.root / "elsewhere")
        os.symlink("elsewhere", r.root / "work")
        code, out = r.run("--apply")
        assert code == 2 and "is a link" in out and (r.root / "elsewhere" / OLD / "notes.md").is_file(), out


def main() -> int:
    tests = [(k, v) for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for name, t in tests:
        try:
            t()
            print(f"  ok   {name}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {name}: {type(exc).__name__}: {str(exc)[:900]}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

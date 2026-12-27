#!/usr/bin/env python3
"""Tests for tools/fire_changes.py: a small repository with a fire, an audit, an
interactive session and a shallow clone of it. No network."""
from __future__ import annotations

import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fire_changes as fc  # noqa: E402

FIRE, AUDIT = "2026-12-03T0355Z-intel", "2026-12-06T1406Z-audit"
S = "https://claude.ai/code/session_"


class Repo:
    def __init__(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="fire-changes-test-"))
        self.root = self.tmp / "repo"
        self.root.mkdir()
        self.git("init", "-q", "-b", "main")
        self.shas: dict[str, str] = {}

    def git(self, *args: str, at: str = "2026-12-01T00:00:00Z") -> str:
        env = {**os.environ, "GIT_AUTHOR_DATE": at, "GIT_COMMITTER_DATE": at}
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args], cwd=self.root,
                              capture_output=True, text=True, check=True, env=env).stdout.strip()

    def commit(self, name: str, at: str, title: str, files: dict[str, str], session: str = "") -> None:
        for path, text in files.items():
            p = self.root / path
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            self.git("add", path)
        trailer = f"\n\nClaude-Session: {S}{session}" if session else ""
        self.git("commit", "-q", "-m", title + trailer, at=at)
        self.shas[name] = self.git("rev-parse", "HEAD")

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def _store() -> Repo:
    r = Repo()
    r.commit("ancient", "2026-10-01T00:00:00Z", "long before", {"README.md": "0\n"})
    r.commit("first", "2026-12-01T00:00:00Z", "everything", {"tools/a.py": "1\n", "README.md": "x\n"})
    r.commit("run", "2026-12-03T05:00:00Z", f"run: {FIRE}", {f"runs/2026-12-03/{FIRE}.md": "r\n", "entries/2026-12-03/x.md": "e\n"}, "fire")
    # the pattern of 2026-12-25: a tool change in a commit of its own, under another title
    r.commit("tool", "2026-12-03T05:01:00Z", "tools: read one more page", {"tools/a.py": "2\n", "docs/b.md": "d\n"}, "fire")
    r.commit("titled", "2026-12-04T05:00:00Z", "intel run 2026-12-04T0355Z: 1 new entry",
             {"runs/2026-12-04/2026-12-04T0355Z-intel.md": "r\n", ".claude/memory/m.md": "m\n"}, "fire2")
    r.commit("audit", "2026-12-06T16:00:00Z", f"audit: {AUDIT} weekly", {"prompts/p.md": "p\n"}, "audit")
    # a title that only speaks about a fire makes its session no fire
    r.commit("review", "2026-12-07T09:00:00Z", f"v9.1: review of the fire {FIRE}", {"site/build.py": "b\n"}, "person")
    r.commit("bare", "2026-12-07T10:00:00Z", "a commit without a trailer", {"tools/c.py": "c\n"})
    r.commit("data", "2026-12-07T11:00:00Z", "run: 2026-12-07T0355Z-intel", {"runs/2026-12-07/2026-12-07T0355Z-intel.md": "r\n"}, "fire3")
    return r


def _run(root: Path, *args: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = fc.main(["--root", str(root), *args])
    return rc, out.getvalue(), err.getvalue()


def test_a_fires_change_is_found_by_its_session_whatever_the_title():
    r = _store()
    try:
        rc, out, _ = _run(r.root, "--since", "2026-12-02")
        head = out.split("\n## ")[0] + "\n"
        assert rc == 0 and out.startswith("# Commits of fires since 2026-12-02 that touched") and head.splitlines()[0].endswith(": 2"), out
        assert f"{r.shas['tool'][:9]} 2026-12-03T05:01Z tools: read one more page\n  run: {FIRE} (by its session)\n" \
               f"  session: {S}fire\n  files (1): tools/a.py\n" in head, out
        assert "run: 2026-12-04T0355Z-intel\n" in head and ".claude/memory/m.md" in head, "a new run record names its fire"
        assert r.shas["run"][:9] not in out and r.shas["data"][:9] not in out, "it touched none of the paths"
        assert "docs/b.md" not in out
    finally:
        r.close()


def test_what_is_left_out_is_named_with_the_reason():
    r = _store()
    try:
        _, out, _ = _run(r.root, "--since", "2026-12-02")
        audit, other, bare = out.split("\n## ")[1:]
        assert audit.startswith("Left out: 1 of audit sessions") and r.shas["audit"][:9] in audit, audit
        assert other.startswith("Left out: 1 of other sessions") and "or a fire that stopped before it" in other, other
        assert r.shas["review"][:9] in other, other
        assert bare.startswith("Without a `Claude-Session:` trailer") and r.shas["bare"][:9] in bare, bare
        _, full, _ = _run(r.root, "--since", "2026-12-02", "--all")
        assert "Listed: 1 of audit sessions" in full and "files (1): prompts/p.md" in full, full
    finally:
        r.close()


def test_the_range_starts_at_a_date_or_after_a_commit():
    r = _store()
    try:
        for since in ("2026-12-04", "2026-12-03T05:02Z", r.shas["tool"], r.shas["tool"][:9]):
            rc, out, _ = _run(r.root, "--since", since)
            assert rc == 0 and out.splitlines()[0].endswith(": 1") and "2026-12-04T0355Z-intel" in out, (since, out)
        rc, out, _ = _run(r.root, "--since", "2026-12-08")
        assert rc == 0 and out.splitlines()[0].endswith(": 0") and out.splitlines()[1] == "none", out
        # the tool commit came after its run commit: the session is known from before the range
        assert FIRE in _run(r.root, "--since", r.shas["run"])[1]
        for bad in ("nonsense", "0" * 40, "--output=x", "2026-13-45"):
            rc, out, err = _run(r.root, f"--since={bad}")
            assert rc == 2 and not out and len(err.splitlines()) == 1, (bad, rc, out, err)
    finally:
        r.close()


def test_the_diff_holds_the_platform_paths_only():
    r = _store()
    try:
        rc, out, _ = _run(r.root, "--diff", r.shas["tool"][:9])
        assert rc == 0 and "+2" in out and "tools/a.py" in out and "docs/b.md" not in out, out
        rc, out, _ = _run(r.root, "--diff", r.shas["run"])
        assert rc == 0 and "touched none of" in out, out
        assert _run(r.root, "--diff", "0" * 40)[0] == 2
        assert not r.git("status", "--porcelain"), "it reads only"
    finally:
        r.close()


def test_a_shallow_clone_says_what_it_lacks():
    r = _store()
    try:
        shallow = r.tmp / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "5", f"file://{r.root}", str(shallow)], check=True, capture_output=True)
        rc, out, _ = _run(shallow, "--since", "2026-12-01")
        assert rc == 3 and "INCOMPLETE: this shallow clone begins at 2026-12-04T05:00Z" in out, out
        # its oldest commit looks as if it had added every file, so it is not read
        assert r.shas["titled"][:9] not in out, out
        rc, out, _ = _run(shallow, "--since", r.shas["first"])
        assert rc == 3 and "does not hold the commit" in out and "git fetch --shallow-since=<YYYY-MM-DDTHH:MM:SSZ, before that commit> origin main" in out, out
        rc, out, _ = _run(shallow, "--since", "2026-12-05")
        assert rc == 0 and "INCOMPLETE" not in out, out
    finally:
        r.close()


def test_the_printed_fetch_call_is_enough():
    # a bare date is read at the present time of day: from noon on the call left out the commit of 1 December 00:00Z
    r = _store()
    try:
        shallow = r.tmp / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "2", f"file://{r.root}", str(shallow)], check=True, capture_output=True)
        rc, out, _ = _run(shallow, "--since", "2026-12-02")
        call = out.split("Run `", 1)[1].split("`", 1)[0]
        assert rc == 3 and call == "git fetch --shallow-since=2026-11-25T00:00:00Z origin main", out
        subprocess.run(call.split(), cwd=shallow, check=True, capture_output=True)
        assert fc.is_shallow(shallow), "the clone is deeper and still shallow"
        rc, out, _ = _run(shallow, "--since", "2026-12-02")
        assert rc == 0 and "INCOMPLETE" not in out and r.shas["tool"][:9] in out and out.splitlines()[0].endswith(": 2"), out
    finally:
        r.close()


def main() -> int:
    if shutil.which("git") is None:
        print("skip: no git")
        return 0
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ok   {t.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {t.__name__}: {exc!r}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

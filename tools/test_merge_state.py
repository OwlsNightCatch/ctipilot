#!/usr/bin/env python3
"""Runs the embedded self-tests of `tools/merge_state.py` and
`tools/compose_prompts.py` as an offline suite.

    python3 tools/test_merge_state.py

Both tools carry their checks behind `--selftest`, which nothing ran: the
auto-merge workflow calls `merge_state.py resolve` on every conflicted push
to main, and `compose_prompts.py --selftest` ran only in the profile
workflow. As a `tools/test_*.py` suite the gate's `tool-tests` runs both on
every fire. Both self-tests work on in-memory data and write nothing.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"{name}_under_test", _HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_merge_state_selftest():
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        rc = _load("merge_state")._selftest()
    assert rc == 0, out.getvalue()[-2000:]


def test_compose_prompts_selftest():
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        rc = _load("compose_prompts").selftest()
    assert rc == 0, "\n".join(l for l in out.getvalue().splitlines() if "FAIL" in l)[-2000:]


def test_resolve_without_a_merge_is_no_success():
    """`git merge` that refused to start leaves no conflicted path. The hand
    recipe and the workflow go on to `git commit` after a 0 (v4.161)."""
    ms = _load("merge_state")
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        try:
            os.chdir(d)
            git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a],  # noqa: E731
                                            check=True, capture_output=True, text=True).stdout.strip()
            git("init", "-q", "-b", "main")
            git("commit", "-q", "--allow-empty", "-m", "a")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                assert ms.cmd_resolve() != 0
            assert "no merge in progress" in out.getvalue(), out.getvalue()
            # a merge in progress whose paths are all resolved stays a success
            git("checkout", "-q", "-b", "b")
            git("commit", "-q", "--allow-empty", "-m", "b")
            git("checkout", "-q", "main")
            git("merge", "--no-ff", "--no-commit", "b")
            with contextlib.redirect_stdout(out):
                assert ms.cmd_resolve() == 0
        finally:
            os.chdir(here)


def main() -> int:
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

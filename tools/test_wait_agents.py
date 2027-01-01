#!/usr/bin/env python3
"""Offline self-test for tools/wait_agents.py.

    python3 tools/test_wait_agents.py
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

_HERE = Path(__file__).resolve().parent
for _name in [k for k in os.environ if k.startswith("CTIPILOT_")]:
    del os.environ[_name]  # a runner's own settings never reach these cases
spec = importlib.util.spec_from_file_location("wait_agents_under_test", _HERE / "wait_agents.py")
wa = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wa)


@contextlib.contextmanager
def run_dir():
    root = Path(tempfile.mkdtemp())
    work = root / "work" / "2026-12-03T0355Z-intel"
    work.mkdir(parents=True)
    saved = wa.ROOT
    wa.ROOT = root
    try:
        yield work
    finally:
        wa.ROOT = saved
        shutil.rmtree(root)


def touch(path: Path, text: str = "", age_s: float = 0.0) -> None:
    path.write_text(text, encoding="utf-8")
    t = time.time() - age_s
    os.utime(path, (t, t))


def call(*argv: str) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        rc = wa.main(["2026-12-03T0355Z-intel", *argv])
    return rc, out.getvalue()


def test_all_returned_exits_zero():
    with run_dir() as w:
        for n in ("S1", "S2"):
            touch(w / f"spawn.{n}.md", age_s=600)
            touch(w / f"findings.{n}.yaml")
            touch(w / f"{n}.ended_at", "2026-12-03T04:40:00Z\n")
        rc, out = call("S1", "S2", "--max-wait", "0")
    assert rc == 0 and "all returned" in out and "findings.S1.yaml written" in out, out


def test_return_without_findings_is_flagged():
    with run_dir() as w:
        touch(w / "spawn.S3.md", age_s=600)
        touch(w / "S3.ended_at", "2026-12-03T04:40:00Z\n")
        rc, out = call("S3", "--max-wait", "0")
    assert rc == 0 and "WITHOUT findings.S3.yaml" in out, out


def test_running_agent_times_out_with_exit_3():
    with run_dir() as w:
        touch(w / "spawn.S1.md", age_s=900)
        touch(w / "S1.progress", "04:10 ncsc-ch 2 items\n04:20 bsi-de 0 items\n", age_s=120)
        touch(w / "S10.progress", "not S1\n")
        rc, out = call("S1", "--max-wait", "0")
    assert rc == 3 and "S1: running" in out and "bsi-de 0 items" in out and "Call again" in out, out


def test_stall_is_called_on_inactivity_only():
    with run_dir() as w:
        touch(w / "spawn.S4.md", age_s=7200)
        touch(w / "S4.progress", "x\n", age_s=3700)
        touch(w / "S2.progress", "fresh\n")  # another agent's write does not keep S4 alive
        rc, out = call("S4", "--max-wait", "0")
    assert rc == 0 and "STALLED" in out and "stalled: S4" in out, out


def test_the_stall_rule_follows_the_runners_setting_and_the_option_wins():
    """A runner with slow inference sets CTIPILOT_STALL_MINUTES once. Without it nothing changes."""
    saved = os.environ.get(wa.STALL_VAR)
    try:
        for setting, option, want in (("", (), "stalled"), ("90", (), "running"), ("90", ("--stall-minutes", "60"), "stalled"),
                                      ("30", (), "stalled"), ("soon", (), "stalled"), ("0", (), "stalled"), ("-5", (), "stalled")):
            os.environ[wa.STALL_VAR] = setting
            if not setting:
                del os.environ[wa.STALL_VAR]
            with run_dir() as w:
                touch(w / "spawn.S4.md", age_s=7200)
                touch(w / "S4.progress", "x\n", age_s=3700)  # silent for 61 minutes and 40 seconds
                rc, out = call("S4", "--max-wait", "0", *option)
            assert (f"S4: {want}" in out or f"{want}: S4" in out) and rc == (0 if want == "stalled" else 3), (setting, option, rc, out)
        os.environ[wa.STALL_VAR] = "90"
        with run_dir() as w:
            touch(w / "spawn.S4.md", age_s=7200)
            touch(w / "S4.progress", "x\n", age_s=5460)  # 91 minutes
            rc, out = call("S4", "--max-wait", "0")
        assert rc == 0 and "stalled: S4" in out, out
    finally:
        os.environ.pop(wa.STALL_VAR, None)
        if saved is not None:
            os.environ[wa.STALL_VAR] = saved


def test_continuation_brief_resets_a_returned_agent():
    with run_dir() as w:
        touch(w / "S2.ended_at", "2026-12-03T04:30:00Z\n", age_s=300)
        touch(w / "findings.S2.yaml", age_s=300)
        touch(w / "spawn.S2.cont.md")
        rc, out = call("S2", "--max-wait", "0")
    assert rc == 3 and "S2: running" in out, out


def test_verifier_names():
    with run_dir() as w:
        touch(w / "spawn.verify.iter2.s1.md", age_s=900)
        touch(w / "verification.iter2.s1.md")
        touch(w / "verify.iter2.s1.ended_at", "2026-12-03T05:10:00Z\n")
        touch(w / "spawn.verify.iter2.s2.md", age_s=900)
        touch(w / "verification.iter2.s2.claims.yaml", "claims: []\n", age_s=30)
        rc, out = call("verify.iter2.s1", "verify.iter2.s2", "--max-wait", "0")
    assert rc == 3 and "verification.iter2.s1.md written" in out and "verify.iter2.s2: running" in out, out


def test_audit_truth_pass_names():
    with run_dir() as w:
        touch(w / "spawn.TA.md", age_s=900)
        touch(w / "truth-TA.yaml")
        touch(w / "truth-TA.ended_at", "2026-12-06T15:40:00Z\n")
        rc, out = call("truth-TA", "--max-wait", "0")
    assert rc == 0 and "truth-TA.yaml written" in out, out


def test_wait_returns_as_soon_as_the_last_agent_ends():
    with run_dir() as w:
        touch(w / "spawn.DR1.md", age_s=60)
        saved = wa.POLL_SECONDS
        wa.POLL_SECONDS = 0.2

        def finish():
            time.sleep(0.5)
            touch(w / "findings.DR1.yaml")
            touch(w / "DR1.ended_at", "2026-12-03T05:00:00Z\n")
        import threading  # noqa: PLC0415
        t = threading.Thread(target=finish)
        t.start()
        start = time.time()
        try:
            rc, out = call("DR1", "--max-wait", "20")
        finally:
            t.join()
            wa.POLL_SECONDS = saved
    assert rc == 0 and time.time() - start < 10, (rc, out)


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

#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/cadence.py`.

    python3 tools/test_cadence.py

The clock decides what a fire after a pause still sees and what a second fire
a day does not read twice. Pins: the anchor, the window at any gap, a memory
that grows with the gap, and reads due by elapsed time.
"""
from __future__ import annotations

import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cadence as cd  # noqa: E402

NOW = datetime(2026, 12, 10, 3, 55, 56, tzinfo=timezone.utc)


def _root(*runs) -> Path:
    root = Path(tempfile.mkdtemp())
    for run_id, extra in runs:
        d = root / "runs" / run_id[:10]
        d.mkdir(parents=True, exist_ok=True)
        at = f"{run_id[:13]}:{run_id[13:15]}:30Z"
        (d / f"{run_id}.md").write_text(
            f'---\nrun_id: {run_id}\nstarted: "{at}"\n{extra}---\n\nstood_down: true in prose\n', encoding="utf-8")
        (root / "work" / run_id).mkdir(parents=True, exist_ok=True)
    return root


def test_the_anchor_is_the_last_intel_run_that_swept():
    root = _root(("2026-12-07T0356Z-intel", ""), ("2026-12-08T0355Z-intel", "stood_down: true\n"),
                 ("2026-12-09T1406Z-audit", ""), ("2026-12-10T0355Z-intel", ""))
    # the fire's own record started at or after `now` and is no anchor
    own = NOW.replace(second=30)
    assert cd.last_sweep(own, root=root)["run_id"] == "2026-12-07T0356Z-intel"
    assert cd.last_sweep(own, kind="audit", root=root)["run_id"] == "2026-12-09T1406Z-audit"
    assert cd.last_sweep(NOW, root=Path(tempfile.mkdtemp())) is None
    root = _root(("2026-12-07T0356Z-intel", ""), ("2026-12-08T0355Z-intel", "stood_down: null\n"),
                 ("2026-12-09T0355Z-intel", "stood_down: overtaken\n"))
    assert cd.last_sweep(own, root=root)["run_id"] == "2026-12-08T0355Z-intel"


def test_two_fires_on_one_day_anchor_on_the_later_one():
    root = _root(("2026-12-09T0355Z-intel", ""), ("2026-12-09T2155Z-intel", ""))
    got = cd.window(NOW, cd.last_sweep(NOW, root=root))
    assert got["anchor"] == "2026-12-09T2155Z-intel" and got["gap_hours"] == 6
    assert got["window_hours"] == 24, "the floor stays: a late-listed item is still inside"


def test_the_window_spans_any_gap():
    last = {"run_id": "x-intel", "started": "2026-12-07T03:56:00Z"}
    assert cd.window(NOW, last) == {"anchor": "x-intel", "gap_hours": 72, "window_hours": 74,
                                    "developing_window_hours": 96}
    far = {"run_id": "x-intel", "started": "2026-11-10T03:56:00Z"}
    assert cd.window(NOW, far)["window_hours"] == 722, "no ceiling drops the older span in silence"
    assert cd.window(NOW, None)["window_hours"] == 26
    assert cd.window(NOW, {"run_id": "x", "started": "soon"})["anchor"] is None


def test_a_memory_grows_with_the_gap_and_only_with_it():
    for last, want in (("2026-12-09T2155Z-intel", 14), ("2026-12-09T0355Z-intel", 14),
                       ("2026-12-07T0356Z-intel", 16), ("2026-11-25T0355Z-intel", 28)):
        assert cd.stretch_days(14, NOW, root=_root((last, ""))) == want, last
    assert cd.stretch_days(14, NOW, root=Path(tempfile.mkdtemp())) == 14


def test_a_slow_read_is_due_by_elapsed_time():
    assert cd.due(None, NOW)
    assert cd.due(NOW - timedelta(hours=23.9), NOW), "a daily fire that drifts still re-reads"
    assert not cd.due(NOW - timedelta(hours=6), NOW)
    assert cd.due(NOW - timedelta(hours=2), NOW, every_hours=1)


def test_the_last_good_read_skips_failed_fires_and_audits():
    root = _root(("2026-12-07T0356Z-intel", ""), ("2026-12-08T0355Z-intel", ""), ("2026-12-09T1406Z-audit", ""),
                 ("2026-12-10T0355Z-intel", ""))
    for rid in ("2026-12-07T0356Z-intel", "2026-12-09T1406Z-audit", "2026-12-10T0355Z-intel"):
        (root / "work" / rid / "ok").write_text("", encoding="utf-8")
    ok = lambda d: (d / "ok").is_file()  # noqa: E731
    got = cd.last_good("2026-12-10T0355Z-intel", NOW, ok, root=root)
    assert got == datetime(2026, 12, 7, 3, 56, tzinfo=timezone.utc)
    assert cd.window(NOW, got)["window_hours"] >= 24 and cd.window(NOW, got)["gap_hours"] == round(
        (NOW - got).total_seconds() / 3600)
    names = [d.name for _, d in cd.earlier_fires("2026-12-10T0355Z-intel", NOW, root=root, hours=50)]
    assert names == ["2026-12-08T0355Z-intel"]


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ok   {t.__name__}")
        except AssertionError as exc:
            failed += 1
            print(f"  FAIL {t.__name__}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)

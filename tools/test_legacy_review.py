#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/legacy_review.py`.

    python3 tools/test_legacy_review.py

Synthetic entries through a stubbed `collect_entries` and a temporary queue
file: --init keeps statuses and marks a vanished pending id folded, --next
lists pending legacy ids oldest first, --done marks a batch reviewed.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("legacy_under_test", _HERE / "legacy_review.py")
lr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lr)

ENTRIES = [
    {"id": "2026-06-02/b", "migrated_from": "briefs/2026-06-02.md"},
    {"id": "2026-06-01/a", "migrated_from": "briefs/2026-06-01.md"},
    {"id": "2026-11-01/new"},
]


class Queue:
    def __init__(self, rows=None):
        self.rows = rows or {}

    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = (lr.STATE, lr.cm.collect_entries)
        lr.STATE = Path(self.tmp.name) / "legacy_review.json"
        if self.rows:
            lr.STATE.write_text(json.dumps({"schema": 1, "entries": self.rows}), encoding="utf-8")
        lr.cm.collect_entries = lambda *a, **k: [dict(e) for e in ENTRIES]
        return self

    def rows_now(self):
        return json.loads(lr.STATE.read_text(encoding="utf-8"))["entries"]

    def __exit__(self, *exc):
        lr.STATE, lr.cm.collect_entries = self.saved
        self.tmp.cleanup()


def _run(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert lr.main(argv) == 0
    return out.getvalue()


def test_init_keeps_statuses_and_folds_vanished_ids():
    with Queue({"2026-06-01/a": {"status": "reviewed", "run_id": "r1"},
                "2026-05-30/gone": {"status": "pending", "run_id": None}}) as q:
        _run(["--init"])
        rows = q.rows_now()
    assert rows["2026-06-01/a"] == {"status": "reviewed", "run_id": "r1"}
    assert rows["2026-06-02/b"]["status"] == "pending"
    assert rows["2026-05-30/gone"]["status"] == "folded"
    assert "2026-11-01/new" not in rows, "only migrated entries are queued"
    assert list(rows) == sorted(rows), "rows are saved sorted"


def test_next_then_done():
    with Queue() as q:
        _run(["--init"])
        assert _run(["--next", "1"]).split() == ["2026-06-01/a"]
        out = _run(["--done", "2026-12-13T1405Z-audit", "2026-06-01/a"])
        assert "reviewed 1" in out and "pending 1" in out, out
        assert _run(["--next", "5"]).split() == ["2026-06-02/b"]
        assert q.rows_now()["2026-06-01/a"]["run_id"] == "2026-12-13T1405Z-audit"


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

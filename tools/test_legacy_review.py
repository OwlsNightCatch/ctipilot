#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/legacy_review.py`.

    python3 tools/test_legacy_review.py

Synthetic entries through a stubbed `collect_entries` and a temporary queue
file: --init keeps statuses and marks a vanished pending id folded, --next
lists pending legacy ids oldest first, --done marks a batch reviewed. The
second queue (--unaudited) is checked on a synthetic work/ tree.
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


UNAUDITED = [
    {"id": "2026-07-05/high-unread", "priority": "high", "entities": ["malware:x"], "run_id": "2026-07-05T0400Z-intel"},
    {"id": "2026-07-06/high-judged", "priority": "high", "entities": ["actor:y"], "cves": [{"id": "CVE-2026-1"}]},
    {"id": "2026-07-07/high-judged-unused", "priority": "high"},
    {"id": "2026-08-01/critical", "priority": "critical"},
    {"id": "2026-08-02/notable", "priority": "notable"},
    {"id": "2026-08-03/recorded", "priority": "high", "updates": [{"run_id": "2026-09-06T1308Z-audit"}]},
    {"id": "2026-08-04/ledger-read", "priority": "high"},
    {"id": "2026-08-05/legacy", "priority": "high", "migrated_from": "briefs/2026-08-05.md"},
    {"id": "2026-10-02/later", "priority": "high", "cves": [{"id": "CVE-2026-1"}]},
    {"id": "2026-10-03/later-too", "priority": "high", "references": ["2026-07-06/high-judged"]},
]


def _unaudited_store(q: Queue) -> Path:
    root = Path(q.tmp.name)
    old, new = root / "work" / "2026-07-12T1308Z-audit", root / "work" / "2026-11-01T1312Z-audit"
    old.mkdir(parents=True), new.mkdir(parents=True)
    (old / "truth-B1.yaml").write_text("- entry: entries/2026-07-06/high-judged.md\n  verdict: imprecision\n"
                                       "- entry: entries/2026-07-07/high-judged-unused.md\n  verdict: clean\n")
    (new / "truth-TA.ledger.yaml").write_text("claims:\n  # entry: 2026-08-04/ledger-read (1 claims)\n"
                                              '  - claim_id: "aaaaaaaaaa"\n')
    (new / "truth-TA.claims.yaml").write_text("claims:\n  - {claim_id: aaaaaaaaaa, verdict: ok}\n")
    lr.ROOT = root
    lr.cm.collect_entries = lambda *a, **k: [dict(e) for e in UNAUDITED]
    return root


def test_the_unaudited_queue_takes_the_entries_no_claim_audit_read():
    root0 = lr.ROOT
    try:
        with Queue({"2026-06-01/a": {"status": "pending", "run_id": None}}) as q:
            root = _unaudited_store(q)
            assert "4 open, 2 of them without any audit verdict" in _run(["--unaudited", "--init"])
            rows = q.rows_now()
            assert {i for i, r in rows.items() if r["status"] == "unaudited"} == {
                "2026-07-05/high-unread", "2026-07-06/high-judged", "2026-07-07/high-judged-unused",
                "2026-08-01/critical"}, rows
            assert rows["2026-06-01/a"]["status"] == "pending", "the legacy queue is left alone"
            # critical first, then no audit verdict, then the most used
            out = _run(["--unaudited", "--next", "9"]).splitlines()
            assert [l.split()[0] for l in out] == [
                "entries/2026-08-01/critical.md", "entries/2026-07-05/high-unread.md",
                "entries/2026-07-06/high-judged.md", "entries/2026-07-07/high-judged-unused.md"], out
            assert "2 newer entries build on it, last audit verdict 2026-07-12 imprecision" in out[2], out
            # --done takes only what the run's truth passes answered in full
            run = "2026-12-27T1406Z-audit"
            work = root / "work" / run
            work.mkdir()
            (work / "truth-TA.ledger.yaml").write_text(
                'claims:\n  # entry: 2026-08-01/critical (2 claims)\n  - claim_id: "bbbbbbbbbb"\n'
                '  - claim_id: "cccccccccc"\n  # entry: 2026-07-05/high-unread (1 claims)\n  - claim_id: "dddddddddd"\n'
                'pages:\n  "https://e.org": {claims: [bbbbbbbbbb]}\n')
            (work / "truth-TA.claims.yaml").write_text(
                "claims:\n  - {claim_id: bbbbbbbbbb, verdict: ok}\n  - {claim_id: cccccccccc, verdict: F3}\n")
            with contextlib.redirect_stderr(io.StringIO()) as err:
                out = _run(["--unaudited", "--done", run, "2026-08-01/critical", "2026-07-05/high-unread",
                            "2026-07-07/high-judged-unused"])
            assert "marked reviewed: 1" in out and "3 open" in out, out
            assert "high-unread: claims without a verdict row" in err.getvalue(), err.getvalue()
            assert "high-judged-unused: in no truth ledger" in err.getvalue(), err.getvalue()
            assert q.rows_now()["2026-08-01/critical"] == {"status": "reviewed", "run_id": run}
            saved = json.loads(lr.STATE.read_text(encoding="utf-8"))
            assert saved["answered"] == {"2026-08-01/critical": run}, "--done keeps what its folder says"
    finally:
        lr.ROOT = root0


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

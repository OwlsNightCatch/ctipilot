#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/build_prior_coverage.py`.

    python3 tools/test_build_prior_coverage.py

Feeds synthetic entries through a stubbed `content_model.collect_entries`, so
no entry file is read and nothing under work/ is written outside a temporary
directory.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("bpc_under_test", _HERE / "build_prior_coverage.py")
bpc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bpc)


def _entry(eid, date, disc, upd=None, updates=None, **kw):
    e = {"id": eid, "kind": "vulnerability", "date": date, "discovered_at": disc,
         "updated_at": upd or disc, "updates": updates or [], "priority": "notable",
         "title": eid, "headline": "h", "summary": "s",
         "cves": [{"id": "CVE-2026-1"}], "entities": ["product:x"], "actions": ["do it"],
         "sources": [{"url": "https://a.example/advisory"}]}
    e.update(kw)
    return e


ENTRIES = [
    # in window by its folder date
    _entry("2026-12-05/new", "2026-12-05", "2026-12-05T04:00:00Z"),
    # old, re-floated by a non-internal update inside the window
    _entry("2026-10-01/floated", "2026-10-01", "2026-10-01T04:00:00Z", "2026-12-06T04:00:00Z",
           updates=[{"at": "2026-12-06T04:00:00Z", "type": "update", "summary": "dev"},
                    {"at": "2026-12-06T05:00:00Z", "type": "correction", "summary": "fix",
                     "internal": True}]),
    # old, only a correction inside the window: updated_at never moved
    _entry("2026-10-02/corrected", "2026-10-02", "2026-10-02T04:00:00Z",
           updates=[{"at": "2026-12-06T04:00:00Z", "type": "correction", "summary": "c"}]),
    # out of window entirely
    _entry("2026-09-01/old", "2026-09-01", "2026-09-01T04:00:00Z"),
    # a deep dive 20 days back: outside a 14-day window, inside the 30-day history
    _entry("2026-11-17/dive", "2026-11-17", "2026-11-17T04:00:00Z", deep_dive=True,
           deep_dive_category="campaign"),
]


class Stub:
    def __enter__(self):
        self.saved = bpc.cm.collect_entries
        bpc.cm.collect_entries = lambda *a, **k: [dict(e) for e in ENTRIES]
        return self

    def __exit__(self, *exc):
        bpc.cm.collect_entries = self.saved


def test_window_by_date_or_update_activity():
    with Stub():
        ids = [r["id"] for r in bpc.build_records(14, "2026-12-07")]
    assert ids == ["2026-10-01/floated", "2026-12-05/new"], ids


def test_last_development_and_last_changed_skip_internal_records():
    with Stub():
        rec = {r["id"]: r for r in bpc.build_records(14, "2026-12-07")}["2026-10-01/floated"]
    assert rec["update_count"] == 2
    assert rec["last_update"]["type"] == "correction"
    assert rec["last_development"] == {"at": "2026-12-06T04:00:00Z", "summary": "dev"}
    assert rec["last_changed_at"] == "2026-12-06T04:00:00Z", rec["last_changed_at"]
    assert rec["primary_source_url"] == "https://a.example/advisory"
    assert rec["cves"] == ["CVE-2026-1"] and rec["actions"] == ["do it"]


def test_deep_dive_history_reaches_thirty_days():
    with Stub():
        hist = bpc.build_deep_dive_history("2026-12-07")
    assert hist == [{"id": "2026-11-17/dive", "date": "2026-11-17",
                     "deep_dive_category": "campaign"}], hist


def test_main_writes_both_files_one_record_per_line():
    import contextlib
    import io
    with Stub(), tempfile.TemporaryDirectory() as d:
        saved = sys.argv
        sys.argv = ["x", "2026-12-07T0355Z-intel", "14", "--out-dir", d]
        try:
            with contextlib.redirect_stdout(io.StringIO()) as out:
                assert bpc.main() == 0
        finally:
            sys.argv = saved
        full_text = (Path(d) / "prior_coverage.json").read_text(encoding="utf-8")
        full = json.loads(full_text)
        keys = json.loads((Path(d) / "prior_coverage_keys.json").read_text(encoding="utf-8"))
    assert full["today"] == "2026-12-07", "today comes from the run id"
    assert full["record_count"] == 2 and len(full["records"]) == 2
    assert full["deep_dive_history"][0]["id"] == "2026-11-17/dive"
    assert sum(1 for line in full_text.splitlines() if line.startswith('  {"id":')) == 3
    assert all(set(r) == set(bpc._KEYS_FIELDS) for r in keys["records"]), keys["records"][0]
    assert "never Read it" in out.getvalue()


def test_the_window_grows_by_the_length_of_a_pause():
    import contextlib
    import io
    saved, argv = bpc.ROOT, sys.argv
    got = {}
    try:
        for last in ("2026-12-06", "2026-11-30"):
            with Stub(), tempfile.TemporaryDirectory() as d:
                bpc.ROOT = Path(d)
                day = Path(d) / "runs" / last
                day.mkdir(parents=True)
                (day / f"{last}T0355Z-intel.md").write_text(f'---\nstarted: "{last}T03:55:00Z"\n---\n', encoding="utf-8")
                sys.argv = ["x", "2026-12-07T0355Z-intel", "14", "--out-dir", d]
                with contextlib.redirect_stdout(io.StringIO()):
                    assert bpc.main() == 0
                got[last] = json.loads((Path(d) / "prior_coverage.json").read_text(encoding="utf-8"))
    finally:
        bpc.ROOT, sys.argv = saved, argv
    assert got["2026-12-06"]["window_days"] == 14 and got["2026-12-06"]["record_count"] == 2
    # a week without a fire: what the last fire saw as covered (the 11-17 deep dive) still is
    assert got["2026-11-30"]["window_days"] == 20 and got["2026-11-30"]["record_count"] == 3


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

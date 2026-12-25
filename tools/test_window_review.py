#!/usr/bin/env python3
"""Stdlib tests for tools/window_review.py."""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import window_review as wr  # noqa: E402

SINCE = datetime(2026, 12, 1, tzinfo=timezone.utc)
UNTIL = datetime(2026, 12, 8, tzinfo=timezone.utc)


def _entry(eid, disc, **kw):
    e = {"id": eid, "discovered_at": disc, "kind": "vulnerability", "priority": "notable",
         "classification": {"reliability": "B", "credibility": 2}, "actions": [],
         "techniques": ["T1190"], "references": [], "updates": [], "cves": [], "sources": []}
    e.update(kw)
    return e


def _run(entries, runs=(), sources=(), health=None, backlog=()):
    return wr.review(list(entries), list(runs), list(sources), health or {}, list(backlog), SINCE, UNTIL)


def test_counts_cover_only_entries_new_in_the_window():
    d = _run([_entry("a", "2026-12-02T01:00:00Z", priority="high", actions=["x", "y", "z"]),
              _entry("b", "2026-12-03T01:00:00Z", techniques=[]),
              _entry("old", "2026-11-20T01:00:00Z", priority="high")])
    assert d["new"] == 2 and d["priority"] == {"high": 1, "notable": 1}
    assert abs(d["high_share"] - 0.5) < 1e-9
    text = wr.render(d)
    assert "high share 50% (above a quarter" in text, text
    assert "3 or more: a (3)" in text and "none: b" in text, text


def test_records_in_the_window_count_and_many_reader_facing_ones_are_listed():
    recs = [{"at": f"2026-12-0{i}T05:00:00Z", "type": "update"} for i in (2, 3, 4)]
    recs.append({"at": "2026-12-05T05:00:00Z", "type": "correction", "internal": True})
    recs.append({"at": "2026-11-25T05:00:00Z", "type": "update"})
    d = _run([_entry("x", "2026-11-01T00:00:00Z", updates=recs)])
    assert d["new"] == 0 and d["touched"] == 1
    assert d["records"] == {"update": 3, "internal": 1}
    assert d["many_records"] and d["many_records"][0][0] == "x"


def test_publish_status_other_than_ok_or_main_only_is_listed():
    runs = [{"run_id": "r1", "started": "2026-12-02T03:55:00Z", "publish_status": "ok"},
            {"run_id": "r2", "started": "2026-12-03T03:55:00Z", "publish_status": "pending"},
            {"run_id": "r3", "started": "2026-12-04T03:55:00Z"},
            {"run_id": "r4", "started": "2026-12-04T05:00:00Z", "stood_down": True},
            {"run_id": "r0", "started": "2026-11-20T03:55:00Z"}]
    d = _run([], runs=runs)
    assert d["unpublished"] == [("r2", "pending"), ("r3", "missing")], d["unpublished"]


def test_essential_sources_no_window_entry_cites_are_listed_by_host():
    sources = [{"id": "cited", "tier": "essential", "status": "active", "url": "https://www.cert.example/advisories/"},
               {"id": "silent", "tier": "essential", "status": "active", "url": "https://quiet.example/"},
               {"id": "std", "tier": "standard", "status": "active", "url": "https://other.example/"}]
    e = _entry("a", "2026-12-02T00:00:00Z", sources=[{"url": "https://cert.example/advisories/x"}])
    d = _run([e], sources=sources)
    assert d["essential_uncited"] == ["silent"], d["essential_uncited"]


def test_weak_sources_skip_demoted_records():
    health = {"a": {"status": "active", "content_verdict": "stale", "class": "ok"},
              "b": {"status": "demoted", "content_verdict": "stale", "class": "ok"},
              "c": {"status": "active", "content_verdict": "relevant", "class": "bridge-ok"}}
    assert [w[0] for w in _run([], health=health)["weak_sources"]] == ["a"]


def test_cve_pairs_need_a_window_entry_and_no_link():
    c = [{"id": "CVE-2026-1"}]
    entries = [_entry("new", "2026-12-02T00:00:00Z", cves=c),
               _entry("old", "2026-10-02T00:00:00Z", cves=c),
               _entry("older", "2026-09-02T00:00:00Z", cves=c),
               _entry("linked", "2026-12-03T00:00:00Z", cves=[{"id": "CVE-2026-2"}], references=["old2"]),
               _entry("old2", "2026-10-03T00:00:00Z", cves=[{"id": "CVE-2026-2"}])]
    pairs = _run(entries)["cve_pairs"]
    assert ("CVE-2026-1", "new", "old") in pairs and ("CVE-2026-1", "new", "older") in pairs
    assert not any(p[1:] == ("old", "older") for p in pairs), pairs
    assert not any("CVE-2026-2" == p[0] for p in pairs), pairs


def test_backlog_rows_past_expiry_and_without_one():
    rows = [{"item": "a", "held_until": "2026-12-01"}, {"item": "b", "held_until": "2026-12-20"},
            {"item": "c", "held_until": None}]
    d = _run([], backlog=rows)
    assert [b["item"] for b in d["backlog_expired"]] == ["a"]
    assert [b["item"] for b in d["backlog_unconditioned"]] == ["c"]
    assert "past expiry 2026-12-01: a" in wr.render(d)


def test_over_length_analyses_list_active_entries_and_count_the_store():
    long = " ".join(["w"] * 230)  # the shared count: a notable entry holds 220 words
    entries = [_entry("new", "2026-12-02T00:00:00Z", body=long),
               _entry("old", "2026-10-02T00:00:00Z", body=long),
               _entry("legacy", "2026-05-02T00:00:00Z", body=long, migrated_from="briefs/x.md"),
               _entry("longer", "2026-12-03T00:00:00Z", body=long + " w" * 40, priority="routine"),
               _entry("deep", "2026-12-03T00:00:00Z", body="w\n\n## Depth\n\n" + long, deep_dive=True),
               _entry("cited", "2026-12-04T00:00:00Z", body=" ".join(["w ([V, 2026-12-01](https://x.example/a))"] * 220))]
    d = _run(entries)
    assert d["over_bound"] == [("longer", 270, 100), ("new", 230, 220)], d["over_bound"]
    assert d["store_over_bound"] == 3
    assert "- new: 230 words (bound 220)" in wr.render(d)


def test_since_forms():
    assert wr.parse_since("2026-12-01") == SINCE
    assert wr.parse_since("2026-12-01T00:00Z") == SINCE


def main() -> int:
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  ok   {name}")
        except AssertionError as exc:
            failed += 1
            print(f"  FAIL {name}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

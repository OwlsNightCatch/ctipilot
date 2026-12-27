#!/usr/bin/env python3
"""Offline self-test for the unconfirmed-fire lister in tools/run_summary.py.

    python3 tools/test_run_summary.py
"""
from __future__ import annotations

import importlib.util
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run_summary_under_test", _HERE / "run_summary.py")
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)


def _run(rid: str, verdicts: str, **extra) -> dict:
    iters = [{"n": i + 1, "verdict": "CLEAN" if v == "C" else "NEEDS_FIXES", "findings": []}
             for i, v in enumerate(verdicts)]
    rec = {"run_id": rid, "kind": "intel", "started": rid[:10] + "T03:55:00Z",
           "verification": {"iterations": iters}}
    rec.update(extra)
    return rec


def test_the_unregistered_sentinel_is_never_an_id_to_fix():
    # Phase 6 prescribes `id: unregistered` for a failed page no record covers;
    # the 2026-12-04 digest told the next fire to fix it.
    got = rs._unregistered_ids(["unregistered", "baselland-ch", "bsi-de"], {"bsi-de"})
    assert got == ["baselland-ch"], got


def test_a_shared_host_counts_only_the_candidates_own_account():
    # 2026-10-11 and 2026-11-20: two github.com candidates were promoted on
    # citations of unrelated repositories (one and two own-account runs).
    cm = rs.cm
    assert cm.cites_source("https://github.com/acme/tool/security/advisories/GHSA-x",
                           "https://github.com/acme/tool/security/advisories")
    assert cm.cites_source("https://raw.githubusercontent.com/Acme/notes/main/a.txt",
                           "https://github.com/acme/notes")
    assert not cm.cites_source("https://github.com/php/php-src/commit/abc",
                               "https://github.com/acme/notes")
    assert cm.cites_source("https://blog.vendor.example/post", "https://vendor.example/")
    assert not cm.cites_source("https://othervendor.example/post", "https://vendor.example/")
    entries = [
        {"run_id": f"2026-11-0{i}T0355Z-intel",
         "sources": [{"url": f"https://github.com/someone{i}/poc/blob/main/x.py"}]}
        for i in range(1, 5)
    ] + [{"run_id": "2026-11-09T0355Z-intel",
          "sources": [{"url": "https://github.com/acme/notes/blob/main/n.txt"}]}]
    real = cm.collect_entries
    cm.collect_entries = lambda: entries
    try:
        due = rs._promotion_due(
            [{"id": "acme-notes", "status": "candidate", "url": "https://github.com/acme/notes"}], 3)
    finally:
        cm.collect_entries = real
    assert due == [], due


def test_outcome_labels():
    assert rs.verification_outcome(_run("2026-12-01T0355Z-intel", "NNCC")) is None
    assert rs.verification_outcome({"run_id": "x"}) is None
    out = rs.verification_outcome(_run("2026-12-01T0355Z-intel", "NN", verification_residual_count=1))
    assert out.startswith("NEEDS_FIXES at iteration 2, residual 1 (early exit"), out
    out = rs.verification_outcome(_run("2026-12-01T0355Z-intel", "NNC"))
    assert out == "unconfirmed CLEAN at iteration 3", out
    rec = _run("2026-12-01T0355Z-intel", "NC")
    rec["verification"]["confirmation_waived"] = "single CLEAN at iteration cap"
    assert "waived: single CLEAN" in rs.verification_outcome(rec)
    rec = _run("2026-12-01T0355Z-intel", "NN")
    rec["verification"]["budget_cut"] = "ten verifier spawns used"
    assert "budget cut: ten verifier" in rs.verification_outcome(rec)


def test_lister_keeps_only_unconfirmed_fires_that_touched_entries():
    early = _run("2026-12-02T1135Z-intel", "NN", verification_residual_count=1,
                 updated_entry_ids=["2026-11-28/old-entry", "2026-12-02/new-entry"])
    early["verification"]["iterations"][-1]["findings"] = [
        {"code": "F3", "entry": "2026-11-28/old-entry", "summary": "count bound to the wrong page",
         "remediation_applied": "recited"},
        {"code": "F11", "summary": "advisory on the record"}]
    runs = [
        _run("2026-11-25T0355Z-intel", "NN"),                      # before the window
        _run("2026-12-01T0355Z-intel", "NNCC"),                    # confirmed
        _run("2026-12-01T1300Z-intel", "NN"),                      # touched nothing
        _run("2026-12-02T0355Z-intel", "N", stood_down="overtaken"),
        early,
    ]
    entries = [{"id": "2026-12-02/new-entry", "run_id": "2026-12-02T1135Z-intel"},
               {"id": "2026-11-25/a", "run_id": "2026-11-25T0355Z-intel"},
               {"id": "2026-12-01/b", "run_id": "2026-12-01T0355Z-intel"}]
    rows = rs.unconfirmed_fires("2026-11-30", runs=runs, entries=entries)
    assert [r["run_id"] for r in rows] == ["2026-12-02T1135Z-intel"], rows
    row = rows[0]
    assert row["published"] == ["2026-12-02/new-entry"], row
    assert row["updated"] == ["2026-11-28/old-entry"], row
    assert row["leads"][0]["applied"] == "recited" and row["leads"][1]["entry"] == "(run record)", row
    text = rs.render_unconfirmed(rows, "2026-11-30")
    assert "published 2026-12-02/new-entry" in text and "| no fix applied" in text, text
    assert rs.render_unconfirmed([], "2026-11-30").endswith("none\n")
    totals = rs.loop_outcomes("2026-11-30", runs=runs)
    assert totals == {"fires": 3, "confirmed": 1, "fix_checked": 0, "needs_fixes_final": 2,
                      "unconfirmed_clean": 0, "iterations": 8}, totals   # the stood-down fire is not counted
    assert "3 fire(s) with a verifier loop, 1 confirmed CLEAN, 2 ended on NEEDS_FIXES" in \
        rs.render_unconfirmed(rows, "2026-11-30", totals)


def test_a_clean_fix_check_leaves_no_unread_fix():
    fx = _run("2026-12-03T0355Z-intel", "NC", verification_residual_count=0)
    fx["verification"]["iterations"][-1]["role"] = "fix-check"
    assert rs.verification_outcome(fx) == rs.FIX_CHECKED
    bad = _run("2026-12-03T1300Z-intel", "NN", verification_residual_count=1)
    bad["verification"]["iterations"][-1]["role"] = "fix-check"
    assert "the fix-check's own findings" in rs.verification_outcome(bad)
    entries = [{"id": "2026-12-03/a", "run_id": "2026-12-03T0355Z-intel"},
               {"id": "2026-12-03/b", "run_id": "2026-12-03T1300Z-intel"}]
    rows = rs.unconfirmed_fires("2026-12-03", runs=[fx, bad], entries=entries)
    assert [r["run_id"] for r in rows] == ["2026-12-03T1300Z-intel"], rows
    totals = rs.loop_outcomes("2026-12-03", runs=[fx, bad])
    assert totals["fix_checked"] == 1 and totals["needs_fixes_final"] == 1, totals
    assert "1 early exit(s) with a CLEAN fix-check" in rs.render_unconfirmed(rows, "2026-12-03", totals)


def test_the_list_names_the_claims_no_pass_read():
    # v4.158: the 2026-12-20 audit's last fixes, and text a fire edited after its CLEAN fix-check
    cut, fixed, late = (_run(f"2026-12-0{d}T0355Z-intel", v, verification_residual_count=0)
                        for d, v in ((4, "NN"), (5, "NC"), (6, "NC")))
    for r in (fixed, late):
        r["verification"]["iterations"][-1]["role"] = "fix-check"
    entries = [{"id": f"2026-12-0{d}/e", "run_id": f"2026-12-0{d}T0355Z-intel"} for d in (4, 5, 6)]
    rows = rs.unconfirmed_fires("2026-12-04", runs=[cut, fixed, late], entries=entries, fix_checked=True)
    assert len(rows) == 3, rows
    claim = {"claim_id": "aaaaaaaaaa", "entry": "2026-12-06/e", "surface": "headline", "text": "New words"}
    asked = []

    def unread(fires):
        asked.extend(fires)
        return {cut["run_id"]: None, fixed["run_id"]: [], late["run_id"]: [claim]}

    got = rs.attach_unread(rows, unread)
    assert [r["run_id"] for r in got] == [cut["run_id"], late["run_id"]], got
    assert asked[0] == (cut["run_id"], ["2026-12-04/e"]), asked
    root, tmp = rs.ROOT, Path(tempfile.mkdtemp())
    rs.ROOT = tmp      # the hint says why a fire is not known, and what helps
    try:
        text = rs.render_unconfirmed(got, "2026-12-04")
        assert "not known, its folder left work/ after 14 days" in text and "git show <commit>:work/" in text, text
        assert "--deepen" not in text, "a deeper clone brings back no folder"
        (tmp / "work" / cut["run_id"]).mkdir(parents=True)
        assert "not known, the fire recorded no base commit" in rs.render_unconfirmed(got, "2026-12-04")
        (tmp / "work" / cut["run_id"] / "base.sha").write_text("0" * 40)
        text = rs.render_unconfirmed(got, "2026-12-04")
        assert "not known, the fire's base commit is not in this clone (`git fetch --deepen" in text, text
    finally:
        rs.ROOT = root
    assert "no pass has read since: 1" in text and "- 2026-12-06/e headline [aaaaaaaaaa]: New words" in text, text


def test_a_timestamp_bound_leaves_out_that_days_earlier_fire():
    assert rs._before("2026-12-06T03:55:00Z", "2026-12-06T14:06Z")
    assert not rs._before("2026-12-06T14:06:00Z", "2026-12-06T14:06Z")
    assert not rs._before("2026-12-06T03:55:00Z", "2026-12-06")
    assert rs._before("2026-12-05T23:59:00Z", "2026-12-06")


def test_a_probe_quiet_record_advances_its_cursor():
    runs = [{"kind": "intel", "started": "2026-12-06T03:55:00Z",
             "sub_agents": {"S1": {"sources_attempted": ["a"]}}, "probe": {"quiet": ["q"]},
             "fetch_failures": [{"id": "a"}]}]
    got = rs._last_attempted_at(runs)
    assert got == {"q": "2026-12-06T03:55:00Z"}, got


def test_a_source_is_read_back_to_its_last_good_read():
    from datetime import datetime, timezone
    now = datetime(2026, 12, 10, 3, 55, tzinfo=timezone.utc)

    def fire(day, ids, failed=()):
        return {"kind": "intel", "started": f"2026-12-{day}T03:55:00Z",
                "sub_agents": {"S1": {"sources_attempted": list(ids)}},
                "fetch_failures": [{"id": i} for i in failed]}
    srcs = [{"id": i, "status": "active", "tier": t, "last_successful_fetch": d} for i, t, d in (
        ("ess", "essential", "2026-12-10"), ("ess-down", "essential", "2026-12-09"),
        ("std", "standard", "2026-12-08"), ("fresh", "candidate", None), ("ess-new", "essential", None))]
    srcs.append({"id": "gone", "status": "demoted", "tier": "standard"})
    runs = [fire("07", ["ess", "ess-down"]), fire("08", ["std", "ess", "ess-down"], ["ess-down"]),
            fire("09", ["ess", "ess-down"], ["ess-down"])]
    got = rs.lookbacks(srcs, runs, now, 26)
    # the failed essential reaches back over both fires that could not read it
    assert got == {"ess": 26, "ess-down": 74, "std": 50, "fresh": 168, "ess-new": 26}, got
    # a six-day pause after a sweep three days old loses no day to a cap
    late = datetime(2026, 12, 17, 3, 55, tzinfo=timezone.utc)
    assert rs.lookbacks(srcs, runs, late, 194)["std"] == 218
    assert rs._lookback_hours(late, "2026-06-01T04:00:00Z", "") == rs.LOOKBACK_MAX_HOURS


def test_the_rotation_rests_a_record_tried_today_and_ranks_by_time():
    from datetime import datetime, timezone
    now = datetime(2026, 12, 10, 16, 0, tzinfo=timezone.utc)
    runs = [{"kind": "intel", "started": f"2026-12-{at}:00Z",
             "sub_agents": {"S3": {"sources_attempted": ids}}, "fetch_failures": bad}
            for at, ids, bad in (("09T03:55", ["c-yesterday"], []), ("10T03:55", ["z-dawn"], []),
                                 ("10T10:00", ["a-noon", "b-failed"], [{"id": "b-failed"}]))]
    srcs = [{"id": i, "status": "active", "tier": "standard"}
            for i in ("a-noon", "b-failed", "c-yesterday", "d-never", "z-dawn")]
    rows = rs._rotation(srcs, runs, now)
    assert [(r["id"], r["due"]) for r in rows] == [
        ("b-failed", False), ("d-never", True), ("c-yesterday", True), ("z-dawn", False), ("a-noon", False)], rows


def test_promotion_counts_days_not_fires():
    cands = [{"id": "c", "status": "candidate", "url": "https://lab.example/blog"}]
    cites = lambda *rids: [{"run_id": r, "sources": [{"url": "https://lab.example/blog/p"}]} for r in rids]  # noqa: E731
    real = rs.cm.collect_entries
    try:
        rs.cm.collect_entries = lambda: cites("2026-12-02T0355Z-intel", "2026-12-02T1135Z-intel", "2026-12-02T2049Z-intel")
        assert rs._promotion_due(cands, 3) == [], "one busy day is one contribution"
        rs.cm.collect_entries = lambda: cites("2026-12-02T0355Z-intel", "2026-12-05T0355Z-intel", "2026-12-09T0355Z-intel")
        assert rs._promotion_due(cands, 3)[0]["contributing_days"] == 3
    finally:
        rs.cm.collect_entries = real


def test_the_pd7_window_comes_from_the_last_intel_fire():
    from datetime import datetime, timezone
    now = datetime(2026, 12, 7, 3, 55, 40, tzinfo=timezone.utc)
    got = rs.pd7_window(now, {"run_id": "2026-12-06T0355Z-intel", "started": "2026-12-06T03:55:51Z"})
    assert got == {"anchor": "2026-12-06T0355Z-intel", "gap_hours": 24, "window_hours": 26,
                   "developing_window_hours": 72}, got
    wide = rs.pd7_window(now, {"run_id": "x", "started": "2026-12-05T03:55:00Z"})
    assert (wide["gap_hours"], wide["window_hours"], wide["developing_window_hours"]) == (48, 50, 72), wide
    none = rs.pd7_window(now, None)
    assert none == {"anchor": None, "gap_hours": 24, "window_hours": 26,
                    "developing_window_hours": 72}, none


def test_the_state_brief_lists_the_last_intel_fires_drop_subjects():
    summary = {"now": "2026-12-08T03:55:00Z",
               "runs": {"last_intel_run": {"run_id": "r1"}, "last_run": {"run_id": "r1"},
                        "last_intel_drops": ["Nokia Threat Intelligence Report 2026 (S3)"]},
               "sources": {"active_count": 1, "candidate_ids": [], "demoted_ids": []},
               "cves": {"count": 0, "recent": []},
               "window24h": {"operational_total": 0, "entries_by_kind": {}, "entries_updated": 0,
                             "critical_count": 0, "high_count": 0, "deep_dives_today": 0}}
    text = rs.brief(summary)
    assert "borderline drops of the last intel fire: 1" in text, text
    assert "  - Nokia Threat Intelligence Report 2026 (S3)" in text, text


def test_the_scope_line_prints_only_when_the_profile_uses_a_block():
    import types
    from datetime import datetime, timedelta, timezone
    saved = sys.modules.get("scope_rules")
    today = datetime.now(timezone.utc).date()

    def day(n):
        return (today + timedelta(days=n)).isoformat()

    def line(active, every, surface):
        sys.modules["scope_rules"] = types.SimpleNamespace(
            load_rules=lambda profile=None: active, _all_rules=lambda profile=None: every,
            load_attack_surface=lambda profile=None: surface)
        return rs.scope_line()
    try:
        empty = {"reviewed": None, "components": [], "suppliers": [], "services": []}
        assert line([], [], empty) == []
        a, b, c = ({"id": "a", "review_by": day(90)}, {"id": "b", "review_by": day(10)},
                   {"id": "c", "review_by": day(-1)})
        got = line([a, b], [a, b, c], empty)
        assert got == [f"- organization scope: 2 active exclusion rule(s), 1 due for review (b by {day(10)}), "
                       "1 expired (excludes nothing until the organization renews it), "
                       "attack_surface not configured"], got
        used = {**empty, "suppliers": [{"name": "x"}], "reviewed": day(-10)}
        assert line([a], [a], used)[0].endswith("1 active exclusion rule(s), 0 expired, attack_surface configured")
        assert line([], [], {**used, "reviewed": day(-400)})[0].endswith("configured, due for review")
        sys.modules["scope_rules"] = None  # the module cannot be imported
        assert rs.scope_line() == []
    finally:
        sys.modules.pop("scope_rules", None)
        if saved is not None:
            sys.modules["scope_rules"] = saved


def test_sweep_gaps_names_the_tail_and_a_stretch_no_fire_swept():
    from datetime import datetime, timezone
    since = datetime(2026, 12, 6, 14, 6, tzinfo=timezone.utc)
    now = datetime(2026, 12, 13, 14, 5, tzinfo=timezone.utc)
    runs = [{"run_id": f"2026-12-{d:02d}T0355Z-intel", "kind": "intel",
             "started": f"2026-12-{d:02d}T03:55:00Z", "window_hours": 26} for d in (6, 7, 10, 11, 12, 13)]
    runs.append({"run_id": "2026-12-08T0355Z-intel", "kind": "intel", "started": "2026-12-08T03:55:00Z",
                 "window_hours": 26, "stood_down": "duplicate-run"})
    runs.append({"run_id": "2026-12-06T1406Z-audit", "kind": "audit", "started": "2026-12-06T14:06:00Z",
                 "window_hours": 170})
    doc = rs.sweep_gaps(since, now, runs)
    # the 12-06 fire's window ends before the audit window starts and is not listed
    assert doc["fires"] == ["2026-12-07T0355Z-intel", "2026-12-10T0355Z-intel", "2026-12-11T0355Z-intel",
                            "2026-12-12T0355Z-intel", "2026-12-13T0355Z-intel"], doc["fires"]
    # 12-07 03:55 to the 12-10 fire's window start (12-09 01:55): the stood-down fire swept nothing
    # the 12-07 fire's window (from 12-06 01:55) reaches back past the audit start
    assert doc["unswept"] == [
        {"from": "2026-12-07T03:55Z", "to": "2026-12-09T01:55Z", "hours": 46.0, "tail": False, "long": True},
        {"from": "2026-12-13T03:55Z", "to": "2026-12-13T14:05Z", "hours": 10.2, "tail": True, "long": False},
    ], doc["unswept"]
    text = rs.render_sweep_gaps(doc)
    assert "46 h, no intel fire swept it) LONG" in text and "next fire's window covers it" in text, text
    assert "—" not in text and ";" not in text
    covered = rs.sweep_gaps(since, now, [{"run_id": "x", "kind": "intel", "started": "2026-12-13T14:00:00Z",
                                          "window_hours": 200}])
    assert covered["unswept"][0]["hours"] == 0.1 and covered["unswept"][0]["tail"], covered


def test_the_error_rate_reads_the_fields_and_says_na_for_a_record_without_them():
    def audit(rid, **extra):
        return {"run_id": rid, "kind": "audit", "started": rid[:13] + ":06:00Z", **extra}
    runs = [audit("2026-12-13T1406Z-audit"),
            audit("2026-12-20T1406Z-audit"),
            audit("2026-12-27T1406Z-audit", truth_entries_read=50, truth_entries_factual_error=3),
            audit("2027-01-03T1406Z-audit", truth_entries_read=30, truth_entries_factual_error=0),
            audit("2027-01-04T1406Z-audit", stood_down="a second audit"),
            audit("2026-12-06T1406Z-audit", truth_entries_read=9, truth_entries_factual_error=9),
            _run("2026-12-28T0355Z-intel", "CC")]
    files = {"2026-12-13T1406Z-audit": {"clean": 15, "factual-error": 5}}
    rows = rs.error_rates("2026-12-13", runs, lambda rid: (files.get(rid, {}), {}))
    assert [(r["run_id"][:10], r["read"], r["wrong"], r["from"]) for r in rows] == [
        ("2026-12-13", 20, 5, "files"), ("2026-12-20", None, None, None),
        ("2026-12-27", 50, 3, "record"), ("2027-01-03", 30, 0, "record")], rows
    text = rs.render_error_rates(rows, "2026-12-13")
    assert "- 2026-12-27T1406Z-audit: 3 of 50 entries (6.0%)" in text, text
    assert "- 2026-12-13T1406Z-audit: n/a in the record, its truth pass files give 5 of 20 (25.0%)" in text, text
    assert "- 2026-12-20T1406Z-audit: n/a" in text, text
    assert "By the record's fields: 3 of 80 entries (3.8%) over 2 of 4 audits" in text, text
    assert "With the truth pass files of the others: 8 of 100 entries (8.0%) over 3 of 4 audits" in text, text
    none = rs.render_error_rates(rs.error_rates("2027-02-01", runs, lambda rid: ({}, {})), "2027-02-01")
    assert "no audit" in none, none


def test_no_queue_lists_entries_to_trim():
    # operator decision D4, 2026-12-27: a published entry is not shortened for its length
    import contextlib
    import io
    assert not hasattr(rs, "over_budget")
    argv, sys.argv = sys.argv, ["run_summary.py", "--over-budget-since", "2026-12-18"]
    try:
        with contextlib.redirect_stderr(io.StringIO()) as err:
            rs.main()
        raise AssertionError("the option still exists")
    except SystemExit as exc:
        assert exc.code == 2 and "unrecognized arguments" in err.getvalue(), err.getvalue()
    finally:
        sys.argv = argv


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

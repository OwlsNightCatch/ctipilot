#!/usr/bin/env python3
"""Stdlib tests for tools/fire_review.py: python3 tools/test_fire_review.py"""
from __future__ import annotations

import importlib.util
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fire_review_under_test", _HERE / "fire_review.py")
fr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fr)

RUN = "2026-12-26T0355Z-intel"


def _fire(root: Path) -> None:
    work = root / "work" / RUN
    work.mkdir(parents=True)
    (work / "verification.iter1.s1.findings.yaml").write_text(
        "- code: F3\n  claim_id: aaaaaaaaaa\n  entry: e1\n  summary: dropped hedge\n"
        "- code: F11\n  claim_id: bbbbbbbbbb\n  entry: e1\n  summary: builds on link\n"
        "- code: F3\n  claim_id: cccccccccc\n  entry: e2\n  summary: dropped hedge two\n", encoding="utf-8")
    (work / "verification.iter1.s1.md").write_text("closed\n", encoding="utf-8")
    (work / "verification.iter2.findings.yaml").write_text("[]\n", encoding="utf-8")
    (work / "remediation.iter1.txt").write_text(
        "1 | applied | version | 9.8 is no fixed version\n"
        "2 | declined | - | the gate's dedup check requires it in references[]\n"
        "3 | applied | version | 7.2\n", encoding="utf-8")
    (work / "unplaced.iter1.txt").write_text(
        "aaaaaaaaaa e1 (title): 9.8\ndddddddddd e2 (summary): 7.2\n", encoding="utf-8")


def test_review_counts_classes_list_yield_and_gate_declines():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        _fire(root)
        assert fr.fires("2026-12-26", root) == [RUN]
        r = fr.review(RUN, root)
        assert r["iterations"] == 2 and r["first"] == 3 and r["truth"] == 2, r
        # the F11 is advisory: its own count, no class, no editorial
        assert r["editorial"] == 0 and r["advisory"] == 1, r
        assert r["classes"] == {"version": 2}, r["classes"]
        assert r["lists"] == {"unplaced": {"flags": 2, "found": 1, "own": 1, "missed": 1}}, r["lists"]
        assert len(r["declined_gate"]) == 1 and "#2" in r["declined_gate"][0], r["declined_gate"]
        text = fr.render([r])
        assert "unplaced: 2 flag(s), 1 with a first-pass finding, 1 of its own class, 1 own-class" in text, text
        assert "(2 truth, 0 editorial, 1 advisory)" in text, text
        assert "Findings declined for the gate: 1" in text, text


def test_later_pass_yield_by_scope_reason_and_left_out_fires():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        _fire(root)
        work = root / "work" / RUN
        (work / "scope.iter1.s1.yaml").write_text("# role: first\nclaims:\n  - claim_id: \"aaaaaaaaaa\"\n    why: all\n")
        (work / "verification.iter1.claims.yaml").write_text(
            "claims:\n  - claim_id: \"dddddddddd\"\n    verdict: ok\n")
        (work / "scope.iter2.s1.yaml").write_text(
            "# role: post-fix\nclaims:\n  - claim_id: \"dddddddddd\"\n    why: class-sweep\n"
            "  - claim_id: \"eeeeeeeeee\"\n    why: changed\n")
        (work / "verification.iter2.findings.yaml").write_text(
            "- code: F3\n  claim_id: eeeeeeeeee\n  entry: e1\n  summary: still flat\n"
            "- code: F3\n  claim_id: dddddddddd\n  entry: e1\n  summary: (low confidence) maybe\n")
        (work / "scope.iter3.yaml").write_text(
            "# role: confirmation\nclaims:\n  - claim_id: \"dddddddddd\"\n    why: all\n")
        y = fr.scope_yield(work)
        assert y[("pass 2", "changed", "0")] == {"claims": 1, "truth": 1, "editorial": 0}, y
        assert y[("pass 2", "class-sweep", "1")]["truth"] == 0, y
        assert ("pass 3+", "confirmation pass", "1") in y and len(y) == 3, y
        old = root / "work" / "2026-12-27T0355Z-intel"
        old.mkdir()
        (old / "verification.iter1.findings.yaml").write_text("[]\n")
        (old / "verification.iter1.md").write_text("closed\n")
        half = root / "work" / "2026-12-29T0355Z-intel"  # the second shard stalled
        half.mkdir()
        for f in ("scope.iter1.s1.yaml", "scope.iter1.s2.yaml", "verification.iter1.s1.md", "verification.iter1.s2.claims.yaml"):
            (half / f).write_text("claims:\n")
        (root / "work" / "2026-12-28T0355Z-intel").mkdir()
        left = fr.omitted("2026-12-26", root)
        assert left == [("2026-12-28T0355Z-intel", "no verifier pass"),
                        ("2026-12-29T0355Z-intel", "first pass unfinished: no verification.iter1.s2.md")], left
        # a clean first pass leaves no remediation file and counts all the same
        assert fr.fires("2026-12-26", root) == [RUN, old.name]
        clean = fr.review(old.name, root)
        assert clean["truth"] == clean["first"] == 0 and "2026-12-27" in fr.render([clean])
        text = fr.render([fr.review(RUN, root)], left)
        assert "| pass 2 | changed | 0 | 1 | 1 | 0 | 100.0% |" in text, text
        assert "Left out: 2 fire(s)" in text, text


def test_the_sheet_trial_reports_the_restating_rate_and_its_exit_rule():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        _fire(root)
        work = root / "work" / RUN

        def row(c, entry, surface, text):
            return (f'  - claim_id: "{c * 10}"\n    entry: {entry}\n    surface: "{surface}"\n    kind: cited\n'
                    f'    text: "{text}"\n    urls: ["https://x.example/a"]\n')
        (work / "claims.iter1.yaml").write_text(
            "# run_id: x\nclaims:\n" + row("a", "e1", "title", "Flat title") + row("d", "e1", "body", "Prose.")
            + row("e", "e1", "body", "**Detection:** Search the logs.") + row("f", "e1", "actions[0]", "Patch.")
            + row("c", "e2", "body", "More prose.") + row("b", "e2", "registry actor:x", "A summary."), encoding="utf-8")
        got = fr.restating_rate(work)
        assert fr._rates(got) == ((1, 3), (1, 3)), got      # title of title, Detection, actions. The F11 stays out
        r = fr.review(RUN, root)
        assert r["sheet"] is False and "Sheet trial" not in fr.render([r])
        (root / "runs" / RUN[:10]).mkdir(parents=True)
        rec = root / "runs" / RUN[:10] / f"{RUN}.md"
        rec.write_text("---\nprompt_version: v4.156\n---\n")
        assert not fr.with_sheet(RUN, root)
        rec.write_text("---\nprompt_version: v4.157\n---\n")
        r = fr.review(RUN, root)
        text = fr.render([r])
        assert "1 of 3 claims (33.3%), other claims 1 of 3 claims (33.3%), sheet trial" in text, text
        assert "4 more fire(s) before the exit rule applies" in text, text

        def trial(truth, other_truth, n=5):
            c = fr.Counter({("title", "claims"): 20, ("title", "truth"): truth,
                            ("other", "claims"): 40, ("other", "truth"): other_truth})
            return next(ln for ln in fr.render([{**r, "restating": c}] * n).splitlines() if ln.startswith("Sheet trial"))
        assert trial(2, 4) == ("Sheet trial: 5 fire(s), restating fields 10 of 100 claims (10.0%), other claims 20 of 200 "
                               "claims (10.0%) (baseline 13.5% against 8.5% before the sheet): "
                               "at or below the other claims: keep the sheet"), trial(2, 4)
        assert trial(1, 1).endswith("above the other claims: take the sheet out of the prompt"), "a low rate alone keeps nothing"
        assert trial(1, 1, n=4).endswith("1 more fire(s) before the exit rule applies")
        assert trial(0, 0).endswith("keep the sheet")
        rec.unlink()
        (work / "sheet.md").write_text("# Restating sheet\n")
        assert fr.with_sheet(RUN, root), "a committed sheet marks a trial fire"


def test_a_fire_without_its_list_says_so():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        _fire(root)
        (root / "work" / RUN / "unplaced.iter1.txt").unlink()
        assert fr.review(RUN, root)["lists"] == {"unplaced": None} and "unplaced" in fr.render([fr.review(RUN, root)])


def test_latency_and_dropped_first_over_the_new_high_entries():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)

        def entry(day, slug, event, found, priority="high", cve=None):
            p = root / "entries" / day / f"{slug}.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(f"---\ntitle: {slug}\nevent_date: {event}\ndiscovered_at: {found}\n"
                         f"run_id: {found[:13]}{found[14:16]}Z-intel\npriority: {priority}\n"
                         + (f"cves:\n  - id: {cve}\n" if cve else "") + "---\nText.\n", encoding="utf-8")
        entry("2026-12-25", "old", "2026-12-01", "2026-12-25T04:00:00Z")
        entry("2026-12-26", "a", "2026-12-26", "2026-12-26T04:00:00Z", cve="CVE-2026-1001")
        entry("2026-12-27", "b", "2026-12-26", "2026-12-27T04:00:00Z", "critical")
        entry("2026-12-28", "c", "2026-12-26", "2026-12-28T04:00:00Z", cve="CVE-2026-10015")
        entry("2026-12-28", "n", "2026-12-01", "2026-12-28T04:00:00Z", "notable")
        entry("2026-12-28", "nodate", "null", "2026-12-28T04:00:00Z")
        for day, text in (("2026-12-20", "- borderline-drop: Foo CVE-2026-1001 \u2014 no exploitation. Reopen on one.\n"),
                          ("2026-12-28", "- borderline-drop: Bar CVE-2026-10015 \u2014 same fire.\n")):
            (root / "runs" / day).mkdir(parents=True)
            (root / "runs" / day / f"{day}T0400Z-intel.md").write_text(text, encoding="utf-8")
        got = fr.outcomes("2026-12-26", root)
        assert got["entries"] == 4 and got["median_hours"] == 28.0, got
        assert [(h, e) for h, e in got["slowest"]] == [(52, "2026-12-28/c"), (28, "2026-12-27/b"), (4, "2026-12-26/a")], got
        assert got["dropped"] == [("2026-12-26/a", "CVE-2026-1001", "2026-12-20T0400Z-intel",
                                   "no exploitation. Reopen on one.")], got
        text = fr.render_outcomes(got)
        assert "median 28.0 h from event_date to discovered_at over 3 of 4 new critical and high entries" in text, text
        assert "1 of 4 were dropped by an earlier fire first" in text and "2026-12-20T0400Z-intel" in text, text
        assert "no new critical or high entry" in fr.render_outcomes(fr.outcomes("2027-01-01", root))


def test_latency_runs_from_the_cve_record_and_day_only_values_stay_out():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)

        def entry(slug, *cves, found="2026-12-26T04:00:00Z"):
            p = root / "entries" / "2026-12-26" / f"{slug}.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(f"---\ntitle: {slug}\nevent_date: 2026-12-25\ndiscovered_at: {found}\n"
                         "run_id: 2026-12-26T0355Z-intel\npriority: high\n"
                         + ("cves:\n" + "".join(f"  - id: {c}\n" for c in cves) if cves else "") + "---\nText.\n",
                         encoding="utf-8")
        said = {"CVE-2026-1001": "2026-12-25T16:00:00.123Z", "CVE-2026-1002": "2026-12-20T00:00:01Z",
                "CVE-2026-1003": "2026-12-25", "CVE-2026-1004": "2026-12-25T00:00:00.000Z",
                "CVE-2026-1005": "", "CVE-2026-1006": "2026-12-27T00:30:00Z", "CVE-2020-1007": "2020-01-01T01:00:00Z",
                "CVE-2026-1008": "2026-12-26T00:00:01Z"}
        entry("twelve", "CVE-2026-1002", "CVE-2026-1001")   # the newest record counts
        entry("four", "CVE-2026-1008")
        entry("day", "CVE-2026-1003")
        entry("midnight", "CVE-2026-1004")
        entry("norecord", "CVE-2026-1005")
        entry("nocve")
        entry("early", "CVE-2026-1006")
        entry("old", "CVE-2020-1007")
        entry("unread", "CVE-2026-1001", "CVE-2026-9999")
        asked = []

        def published(ids):
            asked.extend(ids)
            return {i: said[i] for i in ids if i in said}
        got = fr.outcomes("2026-12-26", root, published)
        c = got["cve"]
        assert [h for h, _ in c["hours"]] == [12.0, 4.0] and c["median_hours"] == 8.0, c
        assert (c["day_only"], c["no_cve"], c["no_record"], c["early"], c["over"], c["unread"]) == (2, 1, 1, 1, 1, 1), c
        assert len(asked) == len(set(asked)) == 9, asked
        text = fr.render_outcomes(got)
        assert "median 8.0 h from the CVE record's first published timestamp to discovered_at over 2 of 9" in text, text
        assert "2 with a day but no time in the record" in text and "1 on the site before the record" in text, text
        assert "Latency, day precision (the old figure" in text and "median 28.0 h from event_date" in text, text
        # nothing is asked, and nothing is claimed, without a reader
        off = fr.render_outcomes(fr.outcomes("2026-12-26", root))
        assert "Latency from CVE records: not measured" in off, off


def test_the_cve_calls_are_bounded_and_a_dead_api_stops_them():
    calls = []

    def fetch(url, **kw):
        calls.append(url)
        if url.endswith("CVE-2026-2"):
            return 404, b"{}", {}
        return 200, b'{"cveMetadata": {"datePublished": "2026-12-25T16:00:00Z"}}', {}
    r = fr.CveDates(fetch=fetch, limit=3)
    assert r(["CVE-2026-1", "CVE-2026-2", "CVE-2026-3", "CVE-2026-4"]) == \
        {"CVE-2026-1": "2026-12-25T16:00:00Z", "CVE-2026-2": "", "CVE-2026-3": "2026-12-25T16:00:00Z"}
    assert len(calls) == 3 and r.calls == 3, calls
    assert all(u.startswith("https://cveawg.mitre.org/api/cve/CVE-") for u in calls), calls
    calls.clear()

    def dead(url, **kw):
        calls.append(url)
        raise RuntimeError("transport")
    r = fr.CveDates(fetch=dead)
    assert r([f"CVE-2026-{n}" for n in range(50)]) == {} and len(calls) == fr.CVE_FAILS, calls


def test_no_fire_in_the_window():
    with tempfile.TemporaryDirectory() as d:
        assert fr.fires("2026-12-26", Path(d)) == [] if (Path(d) / "work").mkdir() is None else False


def test_budget_counts_new_entries_in_and_past_the_margin():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        runs = {"2026-12-26T0355Z-intel": "4.159", "2026-12-25T0355Z-intel": "4.158"}
        for rid, v in runs.items():
            (root / "runs" / rid[:10]).mkdir(parents=True)
            (root / "runs" / rid[:10] / f"{rid}.md").write_text(f"---\nrun_id: {rid}\nprompt_version: \"{v}\"\n---\n")
        for name, n, rid in (("fits", 100, RUN), ("near", 120, RUN), ("past", 130, RUN),
                             ("older", 500, "2026-12-25T0355Z-intel")):
            p = root / "entries" / rid[:10] / f"{name}.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(f"---\nrun_id: {rid}\npriority: routine\nsummary: \"S.\"\n---\n\n"
                         + "Two words. " * (n // 2) + "\n", encoding="utf-8")
        b = fr.budget("2026-12-25", root)
        assert b["entries"] == 3 and [x.split("/")[-1] for x in b["margin"] + b["past"]] == ["near", "past"], b
        text = fr.render_budget(b)
        assert "inside the margin of 1.25: 1 of 3 (33%), past the margin: 1 of 3 (33%)" in text, text
        assert "No new entry" in fr.render_budget(fr.budget("2026-12-27", root))
        # R4 minor 11: a new target would show first just below the bound (90 to 100 words)
        assert b["main_near"] == 1 and "within 10% below it: 1 of 3 (33%)" in text, text
        assert b["staged"] == 0 and "stage allowance" in text, text


def test_updates_print_with_their_change_lines():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        p = root / "entries" / "2026-12-20" / "e.md"
        p.parent.mkdir(parents=True)
        rec = ("  - at: \"2026-12-2{0}T05:00:00Z\"\n    run_id: 2026-12-2{0}T0355Z-intel\n    type: {1}\n"
               "    summary: \"Summary {0}.\"\n    fields: [body]\n")
        p.write_text("---\nrun_id: 2026-12-20T0355Z-intel\npriority: high\nupdates:\n" + rec.format(5, "update")
                     + rec.format(6, "update") + "    change:\n      kind: fix\n      line: \"Install 2.0.\"\n"
                     + rec.format(7, "update") + rec.format(8, "correction")
                     + rec.format(9, "correction").replace("-29T05", "-29T04")
                     + "    change:\n      kind: action\n      line: \"Block 8443, not 443.\"\n"
                     + rec.format(9, "update") + "    internal: true\n---\n\nText.\n", encoding="utf-8")
        for n, v in ((5, "4.158"), (6, "4.159"), (7, "4.159"), (8, "4.159"), (9, "4.159")):
            r = root / "runs" / f"2026-12-2{n}" / f"2026-12-2{n}T0355Z-intel.md"
            r.parent.mkdir(parents=True)
            r.write_text(f"---\nprompt_version: \"{v}\"\n---\n")
        text = fr.render_updates(fr.updates("2026-12-25", root))
        assert "2 returned to the feed, 1 of them corrections, 1 quiet" in text, text
        assert "- returned [correction, action] 2026-12-20/e (high): Block 8443, not 443." in text, text
        assert "Summary 8" not in text, "a quiet correction never asked to return"
        assert "- returned [update, fix] 2026-12-20/e (high): Install 2.0." in text, text
        assert "- quiet 2026-12-20/e (high): Summary 7." in text and "Summary 5" not in text, text
        assert "No update" in fr.render_updates(fr.updates("2027-01-01", root))


def main() -> int:
    tests = [(n, f) for n, f in globals().items() if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  ok   {name}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {name}: {exc!r}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

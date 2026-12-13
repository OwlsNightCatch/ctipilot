#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/verify_close.py`.

    python3 tools/test_verify_close.py

The close decides whether a verifier pass is complete and renders the report
`run_record.py verification ingest` reads, so it pins: a gap writes nothing,
the counts follow ingest's rules, and the report keeps the header lines ingest
and `claim_ledger.py --findings` parse.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))
spec = importlib.util.spec_from_file_location("verify_close_under_test", _HERE / "verify_close.py")
vc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vc)
import claim_ledger as cl  # noqa: E402

RUN = "2026-12-03T0355Z-intel"
SCOPE = """# run_id: 2026-12-03T0355Z-intel
# iteration: 2
# role: post-fix
claims:
  - claim_id: aaaaaaaaaa
    entry: 2026-12-03/widget-rce
    surface: "body"
    kind: cited
    text: "Fixed in 5.4.1."
  - claim_id: bbbbbbbbbb
    entry: 2026-12-03/widget-rce
    surface: "summary"
    kind: frontmatter
    text: "Widget Server RCE."
pages:
  "https://vendor.example/sa-1": {fetch: cache, body: null, claims: [aaaaaaaaaa]}
"""
NOTES = """model: "Claude Sonnet 5.5 (`claude-sonnet-5-5`)"
deltas:
  - "#1 confirmed fixed: the version now reads 5.4.1"
coverage: "no missed angle found"
retro:
  - "one grep per page held"
telemetry: "webfetch_calls=0 websearch_calls=0 bridge_fetches=3 urls_checked=2"
"""


def _work(claims: str, findings: str, notes: str = NOTES) -> Path:
    root = Path(tempfile.mkdtemp())
    work = root / "work" / RUN
    work.mkdir(parents=True)
    (work / "scope.iter2.s1.yaml").write_text(SCOPE, encoding="utf-8")
    (work / "verification.iter2.s1.claims.yaml").write_text(claims, encoding="utf-8")
    (work / "verification.iter2.s1.findings.yaml").write_text(findings, encoding="utf-8")
    (work / "verification.iter2.s1.notes.yaml").write_text(notes, encoding="utf-8")
    (work / "verify.iter2.s1.started_at").write_text("2026-12-03T05:00:00Z\n", encoding="utf-8")
    vc.ROOT = root
    return work


def _run(work: Path) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = vc.main([RUN, "iter2.s1"])
    return rc, buf.getvalue()


def test_a_gap_writes_nothing_and_names_each_problem():
    work = _work("claims:\n  - {claim_id: aaaaaaaaaa, verdict: F3, source_url: null, passage: x}\n",
                 "- code: F3\n  entry: 2026-12-03/widget-rce\n  summary: the page says 5.4.2\n",
                 NOTES.replace('coverage: "no missed angle found"\n', ""))
    rc, out = _run(work)
    assert rc == 1, out
    assert "claim bbbbbbbbbb: in scope, no verdict row" in out, out
    assert "verdict F3 but no finding names claim_id aaaaaaaaaa" in out, out
    assert "coverage missing" in out, out
    assert not (work / "verification.iter2.s1.md").exists() and not (work / "verify.iter2.s1.ended_at").exists()


def test_a_complete_pass_renders_the_report_and_the_return_block():
    work = _work(
        "claims:\n  - {claim_id: aaaaaaaaaa, verdict: F3, source_url: \"https://vendor.example/sa-1\", "
        "passage: \"Fixed in 5.4.2\"}\n  - {claim_id: bbbbbbbbbb, verdict: ok, source_url: null, passage: \"\"}\n",
        "- code: F3\n  category: claim-not-supported\n  class: version\n  entry: 2026-12-03/widget-rce\n"
        "  claim_id: aaaaaaaaaa\n  url_or_quote: \"Fixed in 5.4.1.\"\n  summary: \"the advisory table gives 5.4.2\"\n"
        "- code: F11\n  category: editorial-advisory\n  entry: 2026-12-03/widget-rce\n  summary: \"one clause too long\"\n"
        "- code: F8\n  category: needs-more-research\n  entry: 2026-12-03/widget-rce\n"
        "  summary: \"(low confidence) the exposure line could name the default port\"\n")
    rc, out = _run(work)
    assert rc == 0, out
    lines = out.strip().splitlines()
    assert lines[0] == "**Model:** Claude Sonnet 5.5 (`claude-sonnet-5-5`)", lines
    assert lines[1].startswith("**Timestamps:** started_at=2026-12-03T05:00:00Z · ended_at="), lines
    assert "**Verdict:** NEEDS_FIXES" in lines and "**Counts:** truth=1 editorial=0 advisory=2" in lines, lines
    assert lines[-1].endswith("claims_in_scope=2 claims_checked=2") and "bridge_fetches=3" in lines[-1], lines
    report = (work / "verification.iter2.s1.md").read_text(encoding="utf-8")
    assert report.splitlines()[0] == lines[0] and report.splitlines()[1] == lines[1]
    assert "### Deltas" in report and "### F3 Citation does not support the claim" in report, report
    assert "#1 · 2026-12-03/widget-rce · claim aaaaaaaaaa · \"Fixed in 5.4.1.\"" in report, report
    assert "NEEDS_FIXES (truth: 1, editorial: 0, advisory: 2)" in report and "## Retro" in report, report
    assert (work / "verify.iter2.s1.ended_at").is_file()
    # the readers downstream: the verdict line --findings prints, and ingest's header lines
    got = cl.report_lines(work / "verification.iter2.s1.md")
    assert "NEEDS_FIXES (truth: 1" in got[0] and "**Model:**" in got[1], got
    assert vc.rr.parse_model_line(lines[0]) == ("Claude Sonnet 5.5", "claude-sonnet-5-5")


def test_a_clean_pass_with_unreadable_rows_needs_no_finding():
    work = _work("claims:\n  - {claim_id: aaaaaaaaaa, verdict: unreadable, source_url: null, passage: \"\"}\n"
                 "  - {claim_id: bbbbbbbbbb, verdict: ok, source_url: null, passage: \"\"}\n", "[]\n")
    rc, out = _run(work)
    assert rc == 0 and "**Verdict:** CLEAN" in out, out
    report = (work / "verification.iter2.s1.md").read_text(encoding="utf-8")
    assert "### Verdict\n\nCLEAN\n" in report and "(ok 1, unreadable 1)" in report, report


def test_a_pass_whose_ok_rows_share_a_page_note_does_not_close():
    # v4.123: the close refuses rows a script defaulted to ok with one note
    ids = [f"{i:010x}" for i in range(8)]
    scope = SCOPE.split("pages:")[0] + "".join(
        f'  - claim_id: {i}\n    entry: 2026-12-03/widget-rce\n    surface: "body"\n    kind: cited\n'
        f'    text: "Claim {i}."\n' for i in ids) + "pages:\n"
    rows = "claims:\n" + "".join(
        f'  - {{claim_id: {i}, verdict: ok, source_url: null, passage: "Read the vendor page on 12-11"}}\n'
        for i in ["aaaaaaaaaa", "bbbbbbbbbb"] + ids)
    work = _work(rows, "[]\n")
    (work / "scope.iter2.s1.yaml").write_text(scope, encoding="utf-8")
    rc, out = _run(work)
    assert rc == 1 and "one passage on 10 ok rows" in out, out
    assert not (work / "verification.iter2.s1.md").exists()


def test_unquoted_all_digit_ids_match_their_scope_ids():
    work = _work("claims:\n  - {claim_id: aaaaaaaaaa, verdict: ok, source_url: null, passage: \"\"}\n"
                 "  - {claim_id: bbbbbbbbbb, verdict: ok, source_url: null, passage: \"\"}\n", "[]\n")
    scope = (work / "scope.iter2.s1.yaml").read_text(encoding="utf-8")
    (work / "scope.iter2.s1.yaml").write_text(scope.replace("aaaaaaaaaa", "0123456701").replace(
        "bbbbbbbbbb", "9876543210"), encoding="utf-8")
    (work / "verification.iter2.s1.claims.yaml").write_text(
        "claims:\n  - {claim_id: 0123456701, verdict: F4, source_url: null, passage: \"\"}\n"
        "  - {claim_id: 9876543210, verdict: ok, source_url: null, passage: \"\"}\n", encoding="utf-8")
    (work / "verification.iter2.s1.findings.yaml").write_text(
        "- code: F4\n  category: truth\n  claim_id: 0123456701\n  entry: 2026-12-03/widget-rce\n"
        "  url_or_quote: \"x\"\n  summary: wrong version\n  fix: restate it\n", encoding="utf-8")
    problems, _ = vc.check(work, "iter2.s1")
    assert not [p for p in problems if "no verdict row" in p or "outside scope" in p or "no finding names" in p], problems


def test_a_rating_row_takes_its_editorial_codes_and_a_body_row_does_not():
    work = _work("claims:\n  - {claim_id: aaaaaaaaaa, verdict: F16, source_url: null, passage: \"\"}\n"
                 "  - {claim_id: bbbbbbbbbb, verdict: F18, source_url: null, passage: \"\"}\n",
                 "- code: F16\n  claim_id: aaaaaaaaaa\n  entry: 2026-12-03/widget-rce\n  summary: high, not critical\n"
                 "- code: F18\n  claim_id: bbbbbbbbbb\n  entry: 2026-12-03/widget-rce\n  summary: generic\n")
    scope = (work / "scope.iter2.s1.yaml").read_text(encoding="utf-8")
    (work / "scope.iter2.s1.yaml").write_text(scope.replace('surface: "body"', 'surface: "rating"').replace(
        'surface: "summary"', 'surface: "actions[0]"'), encoding="utf-8")
    problems, _ = vc.check(work, "iter2.s1")
    assert not problems, problems
    (work / "scope.iter2.s1.yaml").write_text(scope, encoding="utf-8")
    problems, _ = vc.check(work, "iter2.s1")
    assert any("aaaaaaaaaa: verdict F16 is not one of" in p and "surface: body" in p for p in problems), problems
    assert any("bbbbbbbbbb: verdict F18 is not one of" in p for p in problems), problems


def test_a_bad_tag_is_refused():
    assert vc.main([RUN, "truth-TA"]) == 2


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

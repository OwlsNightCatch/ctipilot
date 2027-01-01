#!/usr/bin/env python3
"""Offline self-test for `tools/findings_digest.py`.

    python3 tools/test_findings_digest.py

The digest is what Phase 2 triages on, so it must keep every triage fact (an
open ledger row, a borderline reason, a domain's extra decisions) while the
claim rows stay behind `--items`.
"""
from __future__ import annotations

import importlib.util
import shutil
import sys
import tempfile
from pathlib import Path

import yaml

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("findings_digest_under_test", _HERE / "findings_digest.py")
fd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fd)

RUN = "2026-12-03T0355Z-intel"
S1 = {
    "domain": "S1", "run_id": RUN,
    "items": [
        {"title": "Widget RCE exploited (CVE-2026-1)", "novelty": "new", "verification": "MULTI-SOURCE",
         "confidence": "HIGH", "cves": ["CVE-2026-1"], "entity_keys": ["product:widget"],
         "sources": [{"url": "https://vendor.example/sa-1", "publisher": "Vendor", "date": "2026-12-02",
                      "role": "primary"}, {"url": "https://cert.example/1", "publisher": "CERT"}],
         "summary": "Vendor says CVE-2026-1 is exploited.\nFixed in 4.2.2.",
         "claims": [{"text": "fixed in 4.2.2", "kind": "fact", "owner": "Vendor",
                     "source_url": "https://vendor.example/sa-1", "passage": "SECRET-PASSAGE fixed in 4.2.2"}],
         "evidence": [{"quote": "is being exploited", "source_url": "https://vendor.example/sa-1"}],
         "extended_notes": "NOTES-TEXT"},
        {"title": "Marginal library bug", "novelty": "new", "borderline": True,
         "borderline_reason": "no exploitation, niche runtime", "summary": "A bug."},
    ],
    "cve_table": [{"cve": "CVE-2026-1", "fixed": "4.2.2"}, {"cve": "CVE-2026-9", "fixed": "1.0"}],
    "coverage_gaps": [{"source_id": "x", "reason": "listing is a script shell"}],
    "source_ledger": [{"id": "a", "attempted": True}, {"id": "b", "attempted": False},
                      {"id": "c", "attempted": False, "note": "feed 404"}],
    "backlog_checks": [{"row": "B-12", "outcome": "no new fact"}],
    "retro": {"friction": "none"},
}


def _store() -> Path:
    root = Path(tempfile.mkdtemp())
    work = root / "work" / RUN
    work.mkdir(parents=True)
    (work / "findings.S1.yaml").write_text(yaml.safe_dump(S1, allow_unicode=True), encoding="utf-8")
    (work / "findings.S2.yaml").write_text("items: [unclosed\n", encoding="utf-8")
    fd.ROOT = root
    return root


def test_digest_keeps_triage_facts_and_leaves_claims_behind():
    root = _store()
    try:
        text = fd.digest(RUN)
        assert "S1#1 [new | MULTI-SOURCE/HIGH] Widget RCE exploited" in text, text
        assert "CVEs CVE-2026-1" in text and "Vendor, 2026-12-02 <https://vendor.example/sa-1> · +1 more" in text
        assert "summary: Vendor says CVE-2026-1 is exploited. Fixed in 4.2.2." in text
        assert "S1#2 [new | borderline] Marginal library bug" in text
        assert "borderline: no exploitation, niche runtime" in text
        assert "OPEN (no reason): b" in text and "not attempted: c: feed 404" in text, text
        assert "no ledger row" not in text, "no slice twin, no slice check"
        (root / "work" / RUN / "slice.S1.json").write_text('[{"id": "a"}, {"id": "d"}]', encoding="utf-8")
        assert "OPEN (no ledger row, 1): d" in fd.digest(RUN), fd.digest(RUN)
        (root / "work" / RUN / "slice.S1.json").unlink()
        assert "coverage_gaps:" in text and "backlog_checks:" in text and "B-12" in text, text
        assert "SECRET-PASSAGE" not in text and "NOTES-TEXT" not in text and "friction" not in text, text
        assert "## S2: findings.S2.yaml unreadable" in text, text
        assert "S2" not in fd.digest(RUN, {"S1"}).split("## S1")[0]
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_the_requirements_an_item_answers_show_on_its_line_and_whole():
    item = {"title": "Widget RCE", "novelty": "new", "requirements": ["RFI-2026-001", "PIR-001"]}
    assert fd.digest_item("S1#1", item)[0] == "S1#1 [new | answers RFI-2026-001, PIR-001] Widget RCE", fd.digest_item("S1#1", item)
    plain = fd.digest_item("S1#1", {"title": "Widget RCE", "novelty": "new"})
    assert plain[0] == "S1#1 [new] Widget RCE" and plain == fd.digest_item("S1#1", {**item, "requirements": []}), plain
    root = _store()
    try:
        doc = {"items": [item, {"title": "Other", "novelty": "new"}]}
        (root / "work" / RUN / "findings.S1.yaml").write_text(yaml.safe_dump(doc), encoding="utf-8")
        both = fd.full_items(RUN, ["S1#1", "S1#2"]).split("# S1#2")
        assert "requirements:\n- RFI-2026-001\n- PIR-001" in both[0] and "requirements" not in both[1], both
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_a_long_summary_shows_its_head_and_items_prints_it_whole():
    long = "Vendor says the flaw is exploited. " + "Detail sentence about versions and scope. " * 40
    head = fd._head(" ".join(long.split()))
    assert len(head) < fd.SUMMARY_HEAD + 40, len(head)
    assert head.startswith("Vendor says the flaw is exploited.") and "chars in --items)" in head, head
    assert fd._head("short text") == "short text"


def test_items_prints_the_whole_record_with_its_cve_rows():
    root = _store()
    try:
        text = fd.full_items(RUN, ["S1#1", "S1#5", "S9#1", "nonsense"])
        assert "SECRET-PASSAGE" in text and "NOTES-TEXT" in text and "is being exploited" in text, text
        assert "fixed: 4.2.2" in text and "CVE-2026-9" not in text, text
        assert "# S1#5: S1 has 2 item(s)" in text and "# S9#1: no such file" in text, text
        assert "# nonsense: not an item id" in text, text
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_a_version_is_handed_on_as_the_worker_wrote_it():
    root = _store()
    try:
        # no quotes in the worker's file: YAML reads 5.10 as 5.1, 0 as a number and 2026-12-05 as a date
        (root / "work" / RUN / "findings.S3.yaml").write_text(
            'items:\n  - title: "Widget Server exploited"\n    cves: ["CVE-2026-1"]\n    kev: true\n'
            'cve_table:\n  - cve: CVE-2026-1\n    cvss: 9.8\n    fixed: 5.10\n'
            '    affected_ranges: [{ product: "Widget Server", introduced: 0, fixed: 5.10 }]\n'
            '    fixed_versions: [5.10, 2026-12-05]\n    ranges_complete: false\n', encoding="utf-8")
        text = fd.full_items(RUN, ["S3#1"])
        assert "fixed: '5.10'" in text and "introduced: '0'" in text and "- '5.10'" in text, text
        assert "- '2026-12-05'" in text and "5.1\n" not in text, text
        assert "cvss: 9.8" in text and "ranges_complete: false" in text and "kev: true" in text, \
            f"only versions are handed on as text: {text}"
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_a_claim_no_decision_names_is_surfaced():
    root = _store()
    try:
        (root / "work" / RUN / "claimed.tsv").write_text(
            "S1\tCVE-2026-1\tWidget RCE exploited CVE-2026-1\n"
            "S1\tCVE-2026-77\tnetkit telnetd pre-authentication environment injection CVE-2026-77\n"
            "S1\thttps://cert.example/1\tCERT note on the widget\n"
            "S1\tMarginal library story\tMarginal library bug in a niche runtime\n"
            "S1\tCVE-2026-88\tdropped later\n"
            "S1\tCVE-2026-88\tRELEASED: not ours\n"
            "S2\tCVE-2026-99\tsomething S2 holds\n", encoding="utf-8")
        doc = dict(S1)
        doc["candidate_sources"] = [{"id": "ow", "why": "surfaced the netkit telnetd pre-auth disclosure"}]
        got = fd.unaccounted_claims(RUN, "S1", doc)
        assert len(got) == 1 and "CVE-2026-77" in got[0], got
        assert fd.unaccounted_claims(RUN, "S3", doc) == []
        out = fd.digest(RUN, {"S1"})
        assert "claimed but undecided: CVE-2026-77" in out, out
    finally:
        shutil.rmtree(root)


def test_a_new_item_on_a_page_an_entry_cites_is_named():
    # Xen Orchestra, 2026-12-22: published on 12-02 without CVE ids, judged again as new and dropped
    root = Path(tempfile.mkdtemp())
    try:
        def entry(eid: str, run: str, *urls: str) -> None:
            path = root / "entries" / f"{eid}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"---\nrun_id: {run}\nsources:\n" + "".join(f'  - url: "{u}"\n' for u in urls)
                            + "---\n\nBody https://b.example/only-in-the-body\n", encoding="utf-8")
        kev = "https://kev.example/catalogue"
        entry("2026-12-02/xo", "2026-12-02T1507Z-intel", "https://www.v.example/GHSA-1/", kev)
        entry("2026-11-01/a", "x", kev)
        entry("2026-11-02/b", "x", kev)
        entry("2026-12-22/own", RUN, "https://v.example/GHSA-2")
        pages = fd.cited_pages(RUN, root)
        item = {"title": "XO", "novelty": "new", "sources": [
            {"url": "https://v.example/GHSA-1"}, {"url": kev}, {"url": "https://v.example/GHSA-2"}]}
        got = fd.stored_lines(item, pages)
        assert len(got) == 1 and "STORE: 2026-12-02/xo already cites https://v.example/GHSA-1" in got[0], got
        assert got[0] in fd.digest_item("S1#1", item, pages)
        assert not fd.stored_lines({**item, "novelty": "update-of:2026-12-02/xo"}, pages)
    finally:
        shutil.rmtree(root)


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

#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/kev_window_diff.py`.

    python3 tools/test_kev_window_diff.py

Pins the v4.26 additions: the negative-KEV phrasing that marks a stale
statement (and the listing statement that clears it), and that the Phase 0
artefact is never replaced by a later re-run without --force. Pins the v4.88
untagged rows: an entry that says exploited but not cisa-kev for a listed CVE.
"""
from __future__ import annotations

import importlib.util
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kev_window_diff_under_test", _HERE / "kev_window_diff.py")
kw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kw)


def _stale(text: str) -> bool:
    return bool(kw._NOT_KEV_RE.search(text)) and not kw._KEV_ADDED_RE.search(kw._NOT_KEV_RE.sub(" ", text))


def test_negative_kev_statements():
    assert _stale("Drupal says it is exploited, but the flaw is not on the list of known exploited vulnerabilities.")
    assert _stale("CVE-2026-1 is not yet listed in KEV.")
    assert _stale("It is absent from CISA's KEV catalog.")
    assert not _stale("CISA added the flaw to KEV on 2026-11-27.")
    assert not _stale("It was not on KEV on 2026-11-26; CISA added it to KEV on 2026-11-27.")
    assert not _stale("Exploitation is confirmed by the vendor.")


def test_the_ransomware_flag_is_checked_over_a_rolling_year():
    """A fixed start date let this look grow for ever."""
    import contextlib
    import io
    import json
    saved, argv = kw._store_cve_ids, sys.argv
    cov = {"entry": "2026-01-01/x", "entries": ["2026-01-01/x"], "stale": [], "ransomware": False}
    kev = {"vulnerabilities": [{"cveID": c, "dateAdded": d, "knownRansomwareCampaignUse": "Known"}
                               for c, d in (("CVE-2026-0001", "2026-01-20"), ("CVE-2027-0001", "2027-01-20"))]}
    kw._store_cve_ids = lambda: ({c: dict(cov) for c in ("CVE-2026-0001", "CVE-2027-0001")}, set())
    try:
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "kev.json").write_text(json.dumps(kev))
            sys.argv = ["kev_window_diff.py", "--since", "2027-02-01", "--json", "--kev-file", f"{d}/kev.json"]
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                assert kw.main() == 0
    finally:
        kw._store_cve_ids, sys.argv = saved, argv
    assert [r["cve"] for r in json.loads(out.getvalue())["ransomware_unreflected"]] == ["CVE-2027-0001"], out.getvalue()


def test_a_negative_about_another_cve_is_not_a_contradiction():
    text = ("CVE-2026-142748 lets an unauthenticated attacker run code; CISA's KEV catalogue flags known "
            "ransomware campaign use. For the separate IIS2Bleed flaw (CVE-2026-145705), Previdian says "
            "the flaw is not in CISA's catalogue ([Previdian](https://previdian.com/CVE-2026-145705)).")
    assert not kw.says_not_kev(text, "CVE-2026-142748")
    other = ("For the separate flaw (CVE-2026-145705), Previdian says the flaw is not in CISA's catalogue. "
             "CVE-2026-142748 is exploited.")
    assert not kw.says_not_kev(other, "CVE-2026-142748")
    assert kw.says_not_kev(other, "CVE-2026-145705")
    assert kw.says_not_kev("Drupal says it is exploited, but the flaw is not on the list of known exploited "
                           "vulnerabilities.", "CVE-2026-1")


def test_persist_never_replaces_the_phase0_artefact():
    with tempfile.TemporaryDirectory() as d:
        saved = kw.ROOT
        kw.ROOT = Path(d)
        try:
            kw._persist("2026-12-03T0355Z-intel", "first")
            kw._persist("2026-12-03T0355Z-intel", "second")
            dest = Path(d) / "work" / "2026-12-03T0355Z-intel" / "kev-window.txt"
            assert dest.read_text() == "first\n"
            kw._persist("2026-12-03T0355Z-intel", "third", force=True)
            assert dest.read_text() == "third\n"
        finally:
            kw.ROOT = saved


def _store(entries: dict[str, str]) -> dict:
    with tempfile.TemporaryDirectory() as d:
        saved = kw.ROOT
        kw.ROOT = Path(d)
        try:
            for eid, fm in entries.items():
                path = Path(d) / "entries" / f"{eid}.md"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f'---\nid: "{eid}"\nkind: vulnerability\n{fm}---\n\nBody.\n')
            return kw._store_cve_ids()[0]
        finally:
            kw.ROOT = saved


def test_an_exploited_cve_without_the_kev_tag_is_flagged_outside_legacy():
    # v4.88: on 2026-12-06 sixteen listed CVEs read kev false in data/cves.json
    # because the entry already said exploited when CISA listed the flaw
    cov = _store({
        "2026-11-25/gt13": "cves:\n  - id: CVE-2026-61500\n    status: [exploited, patch-available]\nmigrated_from: null\n",
        "2026-07-13/hfs": "cves:\n  - id: CVE-2026-61500\n    status: [exploited, cisa-kev]\nmigrated_from: null\n",
        "2026-06-28/legacy": "cves:\n  - id: CVE-2026-61500\n    status: [exploited]\nmigrated_from: briefs/2026-06-28.md\n",
        "2026-05-30/badhost": "cves:\n  - id: CVE-2026-48710\n    status: [patch-available]\nmigrated_from: null\n",
    })
    assert cov["CVE-2026-61500"]["untagged"] == ["2026-11-25/gt13"], cov
    assert cov["CVE-2026-61500"]["stale"] == []
    # a record that does not say exploited is COVERED-STALE, never untagged
    assert cov["CVE-2026-48710"]["stale"] == ["2026-05-30/badhost"] and cov["CVE-2026-48710"]["untagged"] == []
    vulns = [{"cveID": "CVE-2026-61500", "dateAdded": "2026-11-30"},
             {"cveID": "CVE-2026-48710", "dateAdded": "2026-09-02"},
             {"cveID": "CVE-2026-99999", "dateAdded": "2026-12-01"}]
    rows = kw.kev_untagged(vulns, cov)
    assert rows == [{"cve": "CVE-2026-61500", "date_added": "2026-11-30", "entries": ["2026-11-25/gt13"]}], rows


def test_a_cve_taken_out_of_the_catalog_is_named():
    # 2026-12-27: PingIDM's two CVEs left the catalog on 12-17 and the entry said listed for nine days
    cov = _store({
        "2026-12-05/pingidm": "cves:\n  - id: CVE-2026-80325\n    status: [exploited, cisa-kev]\nmigrated_from: null\n",
        "2026-12-06/other": "cves:\n  - id: CVE-2026-61500\n    status: [exploited, cisa-kev]\n  - id: CVE-2026-70000\n    status: [exploited]\nmigrated_from: null\n",
    })
    vulns = [{"cveID": "CVE-2026-61500"}] + [{"cveID": f"CVE-2020-{n}"} for n in range(kw.KEV_MIN_ROWS)]
    assert kw.kev_removed(vulns, cov) == [{"cve": "CVE-2026-80325", "entries": ["2026-12-05/pingidm"]}]
    assert kw.kev_removed(vulns[:10], cov) == [], "a short catalog is a bad read"


def test_the_window_reaches_back_to_the_last_good_kev_read():
    from argparse import Namespace
    root, saved = Path(tempfile.mkdtemp()), kw.ROOT
    for rid, read in (("2026-12-07T0356Z-intel", True), ("2026-12-10T0355Z-intel", False)):
        (root / "work" / rid).mkdir(parents=True)
        (root / "runs" / rid[:10]).mkdir(parents=True)
        (root / "runs" / rid[:10] / f"{rid}.md").write_text(
            f'---\nstarted: "{rid[:13]}:{rid[13:15]}:00Z"\n---\n', encoding="utf-8")
        if read:
            (root / "work" / rid / "kev-window.txt").write_text("x", encoding="utf-8")
    args = lambda run_id, **kwargs: Namespace(**{"since": None, "window_hours": None, "now": None,  # noqa: E731
                                                 "run_id": run_id, **kwargs})
    kw.ROOT = root
    try:
        # the 12-10 fire read no KEV: the next one owes its days too
        assert str(kw._since_from_args(args("2026-12-11T0355Z-intel"))) == "2026-12-07"
        assert str(kw._since_from_args(args("2026-12-11T0355Z-intel", window_hours=26))) == "2026-12-07"
        # an audit, and an explicit start, mean what they say
        assert str(kw._since_from_args(args("2026-12-11T1406Z-audit", window_hours=26))) == "2026-12-10"
        assert str(kw._since_from_args(args("2026-12-11T0355Z-intel", since="2026-12-11"))) == "2026-12-11"
        (root / "work" / "2026-12-10T0355Z-intel" / "kev-window.txt").write_text("x", encoding="utf-8")
        assert str(kw._since_from_args(args("2026-12-11T0355Z-intel"))) == "2026-12-10"
    finally:
        kw.ROOT = saved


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

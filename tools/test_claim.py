#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/claim.py`.

    python3 tools/test_claim.py

A false "held" makes an agent drop a story nobody drills, so the exact rules
(shared CVE, URL or key) carry the refusal and a word match only asks the agent
to look. The fixtures are rows from the 2026-12-02 fires' real ledgers.
"""
from __future__ import annotations

import importlib.util
import io
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("claim_under_test", _HERE / "claim.py")
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)

RUN = "2026-12-02T1507Z-intel"


def _fresh():
    cl.ROOT = Path(tempfile.mkdtemp())
    return cl.ledger(RUN)


def _claim(*args, **kw):
    out = io.StringIO()
    with redirect_stdout(out):
        rc = cl.claim(RUN, *args, **kw)
    return rc, out.getvalue()


def test_a_free_story_is_claimed_and_written_in_the_old_shape():
    path = _fresh()
    rc, out = _claim("S1", "CVE-2026-140409 / zitadel 4.20.3", "ZITADEL missing authentication")
    assert rc == 0 and out.startswith("claimed"), out
    assert path.read_text() == "S1\tCVE-2026-140409 / zitadel 4.20.3\tZITADEL missing authentication\n"


def test_a_shared_cve_or_url_is_held():
    _fresh()
    _claim("S3", "CVE-2026-124827", "Django4Shell GeoDjango RasterField")
    rc, out = _claim("S1", "Django GeoDjango", "Django4Shell CVE-2026-124827 staff RCE")
    assert rc == 3 and "held by S3" in out and "CVE-2026-124827" in out, out
    _claim("S1", "https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071", "Vates XOA")
    rc, out = _claim("S2", "http://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071/?x=1",
                     "Xen Orchestra updater")
    assert rc == 3 and "held by S1" in out, out


def test_free_text_keys_for_one_story_are_flagged_not_refused():
    _fresh()
    _claim("S4", "Czech DIA Portal obcana defacement root cause",
           "Czech Citizen Portal hack: unpatched CMS since 2023 plus supplier access error (DIA director 2026-12-01/02)")
    rc, out = _claim("S2", "Czech DIA Portal obcana editorial system intrusion (Gothic Panda defacement)",
                     "Czech citizen-portal access path stated by DIA director")
    assert rc == 2 and "possibly the same story" in out and "S4" in out, out
    rc, out = _claim("S2", "Czech DIA Portal obcana editorial system intrusion (Gothic Panda defacement)",
                     "Czech citizen-portal access path stated by DIA director", force=True)
    assert rc == 0, out


def test_a_url_key_still_matches_a_story_by_its_title():
    _fresh()
    _claim("S3", "Total Waste Solutions (TWS) Flanders municipalities waste platform breach",
           "Flemish municipalities hacked via waste platform supplier TWS")
    rc, out = _claim("S2", "https://www.vrt.be/vrtnws/nl/2026/11/29/vvsg-vraagt-om-getroffen-gemeentes/",
                     "Total Waste Solutions (TWS) recycling-park software supplier breach, Flemish municipalities")
    assert rc == 2 and "S3" in out, out


def test_unrelated_stories_of_one_kind_do_not_collide():
    _fresh()
    for row in [("S1", "Atlassian critical Data Center advisory December 2026 Java4Shell Jira",
                 "Atlassian Jira/Confluence/Bitbucket Data Center critical advisory after Java4Shell"),
                ("S2", "Ionos public cloud incident 2026-12", "Ionos confirms unauthorised access to Public Cloud"),
                ("S3", "European Commission AI-assisted cyberattack Oct-Nov 2026",
                 "EC internal systems intrusion detected 22 Oct, confirmed 19 Nov")]:
        assert _claim(*row)[0] == 0
    rc, out = _claim("S4", "Init SE cloud ticketing attack Deutschlandticket",
                     "Init cloud provider cyberattack public transport ticketing apps")
    assert rc == 0, out


def test_own_claims_never_block_and_a_release_frees_the_story():
    _fresh()
    _claim("S3", "CVE-2026-124827", "Django4Shell GeoDjango RasterField")
    rc, out = _claim("S3", "CVE-2026-124827", "Django4Shell again")
    assert rc == 0 and out.startswith("already yours"), out
    _claim("S3", "CVE-2026-124827", "dropped as borderline, S1 may drill", release=True)
    rc, out = _claim("S1", "CVE-2026-124827", "Django4Shell")
    assert rc == 0 and out.startswith("claimed"), out


def test_hand_written_release_rows_are_honoured():
    path = _fresh()
    path.parent.mkdir(parents=True)
    path.write_text("S3\tCVE-2026-124827\tDjango4Shell\n"
                    "S3\tCVE-2026-124827\tRELEASED: S3 dropped Django4Shell as borderline; S1 may drill\n")
    assert _claim("S1", "CVE-2026-124827", "Django4Shell")[0] == 0


def test_the_cli_parses_both_forms():
    _fresh()
    out = io.StringIO()
    with redirect_stdout(out):
        assert cl.main([RUN, "S1", "CVE-2026-1", "Widget RCE"]) == 0
        assert cl.main([RUN, "S1", "--release", "CVE-2026-1", "dropped"]) == 0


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

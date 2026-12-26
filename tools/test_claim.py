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
import re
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


def test_a_free_story_is_claimed_with_its_time():
    path = _fresh()
    rc, out = _claim("S1", "CVE-2026-140409 / zitadel 4.20.3", "ZITADEL missing authentication")
    assert rc == 0 and out.startswith("claimed"), out
    row = path.read_text()
    assert row.startswith("S1\tCVE-2026-140409 / zitadel 4.20.3\tZITADEL missing authentication\t"), row
    assert re.fullmatch(r".*\t\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z\n", row, re.S), row


def test_a_clash_prints_the_holders_status():
    # 2026-12-18 retro R8: the second agent could not see whether the holder had decided
    path = _fresh()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("S3\tCVE-2026-124827\tDjango4Shell\n")  # a row of the old shape still reads
    rc, out = _claim("S1", "Django GeoDjango", "Django4Shell CVE-2026-124827 staff RCE")
    assert rc == 3 and "claim time not recorded" in out and "no findings.S3.yaml yet" in out, out
    (path.parent / "findings.S3.yaml").write_text("items:\n  - title: Django4Shell CVE-2026-124827\n")
    rc, out = _claim("S1", "Django GeoDjango", "Django4Shell CVE-2026-124827 staff RCE")
    assert rc == 3 and "findings.S3.yaml names it: decided" in out, out


def test_a_shared_cve_or_url_is_held():
    _fresh()
    _claim("S3", "CVE-2026-124827", "Django4Shell GeoDjango RasterField")
    rc, out = _claim("S1", "Django GeoDjango", "Django4Shell CVE-2026-124827 staff RCE")
    assert rc == 3 and "held by S3" in out and "CVE-2026-124827" in out, out
    _claim("S1", "https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071", "Vates XOA")
    rc, out = _claim("S2", "http://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071/?utm_source=x",
                     "Xen Orchestra updater")
    assert rc == 3 and "held by S1" in out, out
    # v4.114: two NCSC.ch hub posts are two pages, not one host
    rc, out = _claim("S1", "https://security-hub.ncsc.admin.ch/#/posts/13298", "Linux netfilter conntrack")
    assert rc == 0, out
    rc, out = _claim("S2", "https://security-hub.ncsc.admin.ch/#/posts/13304", "TeamViewer remote code execution")
    assert rc == 0, out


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


def test_two_pages_that_differ_in_the_query_are_two_stories():
    """The identity of a page includes its query (an advisory portal's
    `?id=`), a tracking parameter does not."""
    held = [{"agent": "S2", "key": "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0400", "title": "Acme Gateway", "at": "x"},
            {"agent": "S2", "key": "https://vendor.example/blog/orchid?utm_source=rss&p=7", "title": "Orchid loader", "at": "x"}]
    assert cl.match("S1", "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0501", "Zephyr Mail", held)[0] == "free"
    assert cl.match("S1", "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0400", "Gateway flaw", held)[0] == "held"
    assert cl.match("S1", "https://www.vendor.example/blog/orchid/?p=7&utm_medium=x", "A stealer", held)[0] == "held"
    assert cl.match("S1", "https://vendor.example/blog/orchid?p=7", "A stealer", held)[0] == "held"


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


def test_spelling_variants_of_one_key_are_held():
    _fresh()
    _claim("S4", "CHU de Bordeaux", "Bordeaux university hospital cyberattack, emergency mode")
    rc, out = _claim("S2", "CHU Bordeaux", "French hospital ransomware, Bordeaux")
    assert rc == 3 and "held by S4" in out and "same key" in out, out
    _claim("S1", "Hôpital de Genève HUG", "HUG outage")
    rc, out = _claim("S3", "hopital geneve HUG", "Geneva hospital IT outage")
    assert rc == 3 and "held by S1" in out, out


def test_a_one_word_key_alone_is_never_a_refusal():
    _fresh()
    _claim("S1", "Ivanti campaign", "Ivanti EPMM exploitation wave")
    rc, out = _claim("S2", "Ivanti vulnerability", "Ivanti Connect Secure new advisory")
    assert rc != 3, out


def test_a_url_slug_matches_its_entity_string_twin():
    _fresh()
    _claim("S2", "Chrome P-256 certificate policy", "Chrome distrusts P-256 certificates in 2027")
    rc, out = _claim("S3", "https://security.googleblog.com/2026/12/chrome-p-256-certificate-policy-change.html",
                     "Google root program change")
    assert rc == 2 and "S2" in out, out


def test_two_shared_names_ask_even_when_the_words_differ():
    # 2026-12-07 03:55Z: S2 and S3 both drilled one story under different keys
    _fresh()
    _claim("S2", "pqc:ai-firms-encryption-weaknesses",
           "OpenAI and Anthropic find weaknesses in internet encryption, urge post-quantum migration")
    rc, out = _claim("S3", "https://www.anthropic.com/news/joint-statement-cryptography",
                     "Anthropic OpenAI joint statement on cryptography weaknesses, P-256 phase-out, Chrome distrust")
    assert rc == 2 and "same names: anthropic, openai" in out, out
    # one shared name, or the home country and a month, is no match
    _fresh()
    _claim("S4", "Qilin Swiss dental chain", "Qilin lists a Swiss dental chain, December 2026")
    assert _claim("S2", "Akira Swiss canton school", "Akira lists a Swiss cantonal school, December 2026")[0] == 0
    # two names on two stories with different CVEs: different stories
    _fresh()
    _claim("S1", "CVE-2026-1111", "Microsoft Exchange OWA spoofing")
    assert _claim("S3", "CVE-2026-2222", "Microsoft Exchange EWS deserialisation")[0] == 0


def test_a_one_name_key_asks_and_a_prior_drop_is_printed():
    # v4.122: S2 and S4 of the 2026-12-10 fire both drilled IONOS under keys
    # sharing one word, and agents re-drilled stories an earlier fire dropped
    _fresh()
    _claim("S4", "IONOS cyberattack", "IONOS discloses a cyberattack on its hosting platform")
    rc, out = _claim("S2", "IONOS group compromise customer data", "Hosting provider breach notice")
    assert rc == 2 and "same name: iono" in out, out
    day = cl.ROOT / "runs" / "2026-12-01"
    day.mkdir(parents=True)
    (day / "2026-12-01T0355Z-intel.md").write_text(
        "- borderline-drop: Lattice crypto key-recovery preprint — no implementation or exploitation; "
        "reopen when a vendor ships a fix\n", encoding="utf-8")
    rc, out = _claim("S3", "Lattice crypto key-recovery", "Preprint on lattice key recovery")
    assert rc == 0 and "An earlier fire dropped this story" in out and "reopen when a vendor ships" in out, out



def test_the_drop_memory_grows_by_a_pause():
    _fresh()
    for day in ("2026-12-01", "2026-12-16"):
        (cl.ROOT / "runs" / day).mkdir(parents=True)
    (cl.ROOT / "runs" / "2026-12-01" / "2026-12-01T0355Z-intel.md").write_text(
        "- borderline-drop: Lattice crypto preprint \u2014 no implementation.\n", encoding="utf-8")
    last = cl.ROOT / "runs" / "2026-12-16" / "2026-12-16T0355Z-intel.md"
    last.write_text("---\nstarted: 2026-12-16T03:55:00Z\n---\n", encoding="utf-8")
    assert not cl.prior_drops("2026-12-17T0355Z-intel", "Lattice crypto preprint", ""), "16 days, daily fires"
    last.unlink()  # no fire since 12-01: a pause of 16 days
    (cl.ROOT / "runs" / "2026-12-01" / "2026-12-01T0355Z-intel.md").write_text(
        "---\nstarted: 2026-12-01T03:55:00Z\n---\n- borderline-drop: Lattice crypto preprint \u2014 no implementation.\n",
        encoding="utf-8")
    assert len(cl.prior_drops("2026-12-17T0355Z-intel", "Lattice crypto preprint", "")) == 1


def test_a_drop_is_found_by_the_words_of_the_claims_title():
    # 2026-12-25: S2 claimed the HESPERIS story under an entity key and the drop
    # line of the same day's fire was not printed
    _fresh()
    day = cl.ROOT / "runs" / "2026-12-01"
    day.mkdir(parents=True, exist_ok=True)
    (day / "2026-12-01T0355Z-intel.md").write_text(
        "- borderline-drop: France Interior Ministry HESPERIS \u2014 no vector. Reopen on ANSSI stating a vector.\n"
        "- borderline-drop: Webmin CVE-2026-149213 \u2014 authenticated.\n"
        "- borderline-drop: Czech Interior Ministry account detail (2026-12-14) \u2014 an interview.\n"
        "- borderline-drop: PaperCut December bulletin \u2014 minor.\n"
        "- borderline-drop: SUOMIRAT (Elastic), Unit 42 identity extortion, Pendlock \u2014 no nexus.\n",
        encoding="utf-8")

    def drops(key, title):
        return cl.prior_drops("2026-12-03T0355Z-intel", key, title)
    hit = drops("incident:france-interior-hesperis-mail-compromise-2026-12",
                "French Interior Ministry HESPERIS mail accounts compromised")
    assert len(hit) == 1 and "Reopen on ANSSI" in hit[0], hit
    assert not drops("CVE-2026-158983", "Webmin local user gets root (CVE-2026-158983)")
    assert not drops("product:papercut-ng", "PaperCut NG/MF zero-days exploited, December 2026")
    assert not drops("incident:suez-cyberattack-2026-12", "Suez cyberattack takes customer services down")
    assert len(drops("malware:pendlock", "Pendlock ransomware hits a hospital")) == 1


def test_four_shared_words_ask_although_the_titles_are_long():
    # v4.154 (2026-12-25 retro R4): one NCSC.ch notice claimed from its BACS
    # page and its hub post shared four of eight story words
    claims = [{"agent": "S2", "key": "https://www.bacs.admin.ch/de/26-bedrohung-festtage-de",
               "title": "BACS: raised threat from AI-agent attacks, extra protective measures over the holidays",
               "at": "x"}]
    state, _ = cl.match("S1", "NCSC-CH holiday season AI agents measures",
                        "NCSC Switzerland holiday-season protective measures against AI-agent cyberattacks", claims)
    assert state == "possible", state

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

#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/coverage_lookup.py`.

    python3 tools/test_coverage_lookup.py

Since v4.26 every dedup decision of a fire goes through this tool (the
coverage brief, `check` and `entity`), so a silent miss here is a duplicate
entry or a missed update. Pins: CVE lookups across the window, the store
and cves_seen; URL normalisation; registry resolution through aliases and
tombstones; and the brief line's truncation markers.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("coverage_lookup_under_test", _HERE / "coverage_lookup.py")
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)

WINDOW_REC = {
    "id": "2026-11-28/acme-gateway-rce", "kind": "vulnerability", "priority": "high",
    "title": "Acme Gateway pre-auth RCE", "headline": "Acme Gateway pre-auth RCE exploited",
    "summary": "Acme fixed a pre-auth RCE.", "cves": ["CVE-2026-11111"],
    "entities": ["actor:canon-crew"], "last_changed_at": "2026-11-28T04:00:00Z", "update_count": 1,
    "last_development": {"at": "2026-11-29T04:00:00Z", "summary": "Exploitation confirmed."},
}
STORE = [
    {"id": "2026-11-28/acme-gateway-rce", "kind": "vulnerability", "priority": "high",
     "discovered_at": "2026-11-28T04:00:00Z",
     "cves": [{"id": "CVE-2026-11111", "status": ["exploited", "cisa-kev"]}],
     "sources": [{"url": "https://www.acme.example/advisories/AS-1/"}]},
    {"id": "2026-09-01/old-widget-flaw", "kind": "vulnerability", "priority": "medium",
     "discovered_at": "2026-09-01T04:00:00Z", "cves": [{"id": "CVE-2026-22222"}],
     "sources": [{"url": "https://widget.example/psirt"}]},
]
REGISTRY = {
    "actor:canon-crew": {"name": "Canon Crew", "aliases": ["UNC9999", "Paper Tiger"]},
    "actor:old-alias-crew": {"name": "Old Alias Crew", "merged_into": "actor:canon-crew"},
}


def _index():
    idx = cl.Index(None)
    idx.coverage = {"records": [WINDOW_REC], "today": "2026-12-02", "window_days": 14}
    idx.window = {WINDOW_REC["id"]: WINDOW_REC}
    idx._entries = STORE
    idx._registry = REGISTRY
    idx._cves_seen = {"CVE-2026-22222": {"first_seen": "2026-09-01", "last_seen": "2026-09-02",
                                          "title": "Widget flaw"}}
    return idx


def test_cve_in_window_prints_full_record():
    out = "\n".join(cl.check_cve(_index(), "cve-2026-11111"))
    assert "IN-WINDOW 2026-11-28/acme-gateway-rce" in out, out
    assert "summary: Acme fixed a pre-auth RCE." in out, out
    assert "last development 2026-11-29T04:00:00Z" in out, out
    assert "CVE-2026-11111 status in this entry: exploited, cisa-kev" in out, out
    assert "NO MATCH" not in out, out


def test_cve_outside_window_points_at_the_store_entry():
    out = "\n".join(cl.check_cve(_index(), "CVE-2026-22222"))
    assert "STORE 2026-09-01/old-widget-flaw" in out, out
    assert "outside the window" in out and "an update record on it" in out, out
    assert "cves_seen: first 2026-09-01" in out, out


def test_a_cve_an_entry_only_names_points_at_that_entry():
    idx = _index()
    idx._entries = STORE + [
        {"id": "2026-11-30/widget-chain", "kind": "threat", "priority": "high",
         "discovered_at": "2026-11-30T04:00:00Z", "cves": [{"id": "CVE-2026-22222"}],
         "body": "The chain starts with CVE-2026-44444 and ends with CVE-2026-444445."},
    ]
    out = "\n".join(cl.check_cve(idx, "CVE-2026-44444"))
    assert "NAMED STORE 2026-11-30/widget-chain" in out and "names it in its text" in out, out
    assert "NO MATCH" not in out, out
    out = "\n".join(cl.check_cve(idx, "CVE-2026-4444"))
    assert "NAMED" not in out and "NO MATCH" in out, out
    out = "\n".join(cl.check_cve(idx, "CVE-2026-22222"))
    assert "STORE 2026-11-30/widget-chain" in out and "NAMED" not in out, out


def test_unknown_cve_is_no_match():
    out = cl.check_cve(_index(), "CVE-2026-33333")
    assert out[-1].strip().startswith("NO MATCH"), out


def test_url_normalisation():
    idx = _index()
    for variant in ("http://acme.example/advisories/AS-1", "https://www.acme.example/advisories/AS-1/#fix",
                    "HTTPS://WWW.ACME.EXAMPLE/advisories/AS-1"):
        out = "\n".join(cl.check_url(idx, variant))
        assert "IN-WINDOW 2026-11-28/acme-gateway-rce (" in out and "summary:" in out, (variant, out)
    assert "NO MATCH" in "\n".join(cl.check_url(idx, "https://acme.example/advisories/AS-2"))
    printed = set()
    cl.check_url(idx, "https://acme.example/advisories/AS-1", printed)
    again = "\n".join(cl.check_url(idx, "https://acme.example/advisories/AS-1", printed))
    assert "summary:" not in again and "2026-11-28/acme-gateway-rce" in again, again
    # v4.114: a hash-router page keeps its route, an anchor still goes
    hub = cl._norm_url("https://security-hub.ncsc.admin.ch/#/posts/13298")
    assert hub != cl._norm_url("https://security-hub.ncsc.admin.ch/#/posts/12551"), hub
    assert hub == cl._norm_url("http://security-hub.ncsc.admin.ch/#/posts/13298/")


def test_alias_and_tombstone_resolve_to_the_canonical_key():
    idx = _index()
    out = "\n".join(cl.check_name(idx, "unc9999"))
    assert "REGISTRY actor:canon-crew" in out, out
    assert "IN-WINDOW 2026-11-28/acme-gateway-rce" in out, out
    out = "\n".join(cl.check_name(idx, "Old Alias Crew"))
    assert "actor:old-alias-crew → merged into actor:canon-crew" in out, out
    assert "IN-WINDOW 2026-11-28/acme-gateway-rce" in out, out


def test_name_matches_window_headline_and_short_names_stay_exact():
    idx = _index()
    out = "\n".join(cl.check_name(idx, "Acme Gateway"))
    assert "IN-WINDOW 2026-11-28/acme-gateway-rce" in out, out
    assert "NO MATCH" in "\n".join(cl.check_name(idx, "RCE")), "a 3-letter query must not phrase-match"
    assert "NO MATCH" in "\n".join(cl.check_name(idx, "Nonexistent Group"))


def test_a_busy_name_prints_its_own_entry_whole_and_each_record_once_per_call():
    idx = _index()
    recs = {}
    for i, title in enumerate(["Unit 99 sees agent campaigns", "Vendor bug exploited by a crew",
                               "Canon Crew: the umbrella entry", "Report on agent tooling",
                               "Another relay of agent activity"]):
        rid = f"2026-11-2{i}/rec-{i}"
        recs[rid] = dict(WINDOW_REC, id=rid, title=title, headline=title, cves=[],
                         entities=(["actor:canon-crew"] if i == 2 else ["tool:x", "actor:canon-crew"]),
                         last_changed_at=f"2026-12-0{5 - i}T00:00:00Z")
    idx.window = recs
    printed: set = set()
    out = cl.check_name(idx, "Canon Crew", printed=printed)
    full = [ln for ln in out if ln.startswith("  IN-WINDOW") and "records)" in ln]
    short = [ln for ln in out if "also names it" in ln]
    assert len(full) == cl.NAME_FULL_RECORDS and len(short) == 2, out
    assert "rec-2" in full[0], full  # the entity's own entry leads although it is older
    again = cl.check_name(idx, "UNC9999", printed=printed)
    assert any("printed above" in ln for ln in again), again
    assert not any("summary:" in ln for ln in again), again


def test_entity_mode_skips_the_window():
    out = "\n".join(cl.check_name(_index(), "Paper Tiger", with_window=False))
    assert "REGISTRY actor:canon-crew" in out and "IN-WINDOW" not in out, out


def test_entity_mode_prints_the_entries_that_carry_the_key_with_their_paths():
    idx = _index()
    idx._entries = [dict(STORE[0], entities=["actor:canon-crew"], title="Acme Gateway pre-auth RCE",
                         path="entries/2026-11-28/acme-gateway-rce.md", updated_at="2026-11-29T04:00:00Z"),
                    dict(STORE[1], entities=[], title="Widget flaw", path="entries/2026-09-01/old-widget-flaw.md")]
    out = "\n".join(cl.check_name(idx, "Old Alias Crew", with_window=False))
    assert "  ENTRY entries/2026-11-28/acme-gateway-rce.md · 2026-11-29 · Acme Gateway pre-auth RCE" in out, out
    assert "old-widget-flaw" not in out, out
    # a correction that returned its entry is its newest activity, though `updated_at` stays
    idx._entries[1].update(entities=["actor:canon-crew"], updates=[
        {"at": "2026-12-01T04:00:00Z", "type": "correction", "change": {"kind": "priority", "line": "Raised to high"}}])
    rows = [ln for ln in cl.check_name(idx, "Old Alias Crew", with_window=False) if "  ENTRY " in ln]
    assert ["old-widget-flaw.md · 2026-12-01" in rows[0], "acme-gateway-rce.md · 2026-11-29" in rows[1]] == [True, True], rows


def test_a_product_key_finds_entries_that_carry_it_only_in_affected_products():
    # v4.150 (2026-12-21 fire, R1): the HashiCorp CI entry named Vault only in
    # affected_products[], and neither lookup reached it
    idx = _index()
    idx._registry = dict(REGISTRY, **{"product:hashicorp-vault": {"type": "product", "name": "HashiCorp Vault",
                                                                  "aliases": ["Vault"]}})
    idx._entries = [dict(STORE[1], entities=[], title="HashiCorp CI compromise",
                         affected_products=["HashiCorp Vault"], path="entries/2026-12-10/hashicorp-ci.md",
                         discovered_at="2026-12-10T04:00:00Z")]
    out = "\n".join(cl.check_name(idx, "HashiCorp Vault", with_window=False))
    assert "  ENTRY entries/2026-12-10/hashicorp-ci.md" in out, out
    rec = dict(WINDOW_REC, id="2026-12-10/hashicorp-ci", title="CI pipeline compromise", headline="CI breach",
               entities=[], products=["product:hashicorp-vault"])
    idx.window = {rec["id"]: rec}
    out = "\n".join(cl.check_name(idx, "HashiCorp Vault"))
    assert "2026-12-10/hashicorp-ci" in out, out


def test_entity_mode_names_the_other_records_that_share_the_name():
    idx = _index()
    idx._registry = {
        "actor:brand-crew": {"type": "actor", "name": "Brand Crew", "aliases": ["Falcon"],
                             "ambiguous_labels": ["Falcon"]},
        "product:crowdstrike-falcon": {"type": "product", "name": "CrowdStrike Falcon"},
        "malware:falcon-c2": {"type": "malware", "name": "Falcon C2", "summary": "A browser C2."},
        "incident:falcon-c2-breach-2026-11": {"type": "incident", "name": "Falcon C2 breach"},
        "tool:falcon-loader": {"type": "tool", "name": "Falcon Loader",
                               "relations": [{"to": "actor:brand-crew", "type": "attributed-to"}]},
        "product:old-falcon": {"type": "product", "name": "Old Falcon", "merged_into": "product:crowdstrike-falcon"},
    }
    idx._entries = []
    out = cl.check_name(idx, "Falcon", with_window=False)
    shares = [ln.split(" — ")[0] for ln in out if ln.startswith("  SHARES THE NAME")]
    assert shares == ["  SHARES THE NAME product:crowdstrike-falcon", "  SHARES THE NAME malware:falcon-c2"], out
    assert out[1].startswith("  REGISTRY actor:brand-crew"), out
    assert "key the one the source describes" in out[-1], out
    # a name no other record carries prints no collision block
    assert not any("SHARES" in ln for ln in cl.check_name(idx, "Brand Crew", with_window=False))
    assert "—" not in out[-1] and ";" not in out[-1]


def test_brief_line_truncates_and_marks():
    rec = dict(WINDOW_REC, deep_dive=True, cves=[f"CVE-2026-{1000 + i}" for i in range(8)],
               actions=["a", "b"])
    line = cl._brief_line(rec)
    assert "vulnerability/high DEEP" in line, line
    assert "CVE-2026-1005 +2" in line and "CVE-2026-1006" not in line, line
    assert "actions 2" in line and "last dev 2026-11-29: Exploitation confirmed." in line, line
    assert "(1 rec)" in line, line


def test_cover_notes_say_whether_the_entry_cites_the_publisher_and_is_older():
    # v4.122 (2026-12-13 retro R1): S1 and S3 grepped entries to learn that a
    # covered item came from a publisher the entry never cited, after it last moved.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "entries" / "2026-12-11").mkdir(parents=True)
        (root / "entries" / "2026-12-11" / "iis-flaw.md").write_text(
            "---\nsources:\n  - url: https://www.watchtowr.com/labs/iis\n---\nBody "
            "([MSRC](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-1)).\n", encoding="utf-8")
        cov = {"records": [{"id": "2026-12-11/iis-flaw", "updated_at": "2026-12-12T04:35:54Z"}]}
        note = cl.cover_noter("r", root, coverage=cov)
        assert note("2026-12-11/iis-flaw", "https://0patch.com/blog/x", "2026-12-12T20:45Z") == \
            " (publisher not cited, dated after its last update)"
        assert note("2026-12-11/iis-flaw", "https://watchtowr.com/labs/other", "2026-12-12") == \
            " (publisher cited, older than its last update)"
        assert note("2026-12-11/iis-flaw", "", "") == ""
        # news-search items carry RFC 822 dates, compared as instants
        assert note("2026-12-11/iis-flaw", "https://0patch.com/blog/x", "Sat, 12 Dec 2026 20:45:00 GMT") == \
            " (publisher not cited, dated after its last update)"
        assert note("2026-12-11/iis-flaw", "https://0patch.com/blog/x", "Fri, 11 Dec 2026 09:30:00 GMT") == \
            " (publisher not cited, older than its last update)"
        assert note("2026-12-09/gone", "https://msrc.microsoft.com/x", "2026-12-12") == " (publisher not cited)"


def test_title_matcher_names_covered_stories_without_generic_words():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries" / "2026-12-05").mkdir(parents=True)
        body = ("---\nid: x\n---\nPingIDM runs the script. Ping Identity says PingIDM is fixed. "
                "The government portal was down. The government said so. Government officials. "
                "Patch the TeamCity servers and the TeamCity agents.\n")
        (root / "entries" / "2026-12-05" / "a.md").write_text(body, encoding="utf-8")
        cov = {"records": [
            {"id": "2026-12-05/pingidm-kev", "cves": ["CVE-2026-80325"],
             "title": "Ping Identity PingIDM flaws exploited",
             "entities": ["product:ping-identity-pingidm", "incident:city-portal-outage"]},
            {"id": "2026-12-02/teamcity-bypass", "cves": "['CVE-2026-136858']",
             "headline": "TeamCity build-agent takeover",
             "entities": "['product:jetbrains-teamcity']"}]}
        reg = {"product:ping-identity-pingidm": {"name": "Ping Identity PingIDM"},
               "incident:city-portal-outage": {"name": "City government portal outage"},
               "product:jetbrains-teamcity": {"name": "JetBrains TeamCity"}}
        m = cl.title_matcher("2026-12-06T0355Z-intel", root, coverage=cov, registry=reg)
        assert m("CISA Warns of PingIDM Flaws Under Active Exploitation") == [
            ("pingidm", "2026-12-05/pingidm-kev")]
        assert m("FAQ on the bypass", "https://x.example/cve-2026-136858-faq") == [
            ("CVE-2026-136858", "2026-12-02/teamcity-bypass")]
        assert m("Hackers exploit TeamCity flaw")[0][1] == "2026-12-02/teamcity-bypass"
        # "government" sits in an alias but the store writes it lowercase: no hint
        assert m("Attacks against government networks") == []
        assert cl.title_matcher("no-such-run", root)("PingIDM") == []


def test_title_matcher_keeps_descriptive_names_and_platforms_out():
    """v4.71: an incident alias lends no ordinary word ("Super" of "Super U"
    marked every Super League headline), a platform an entry merely lists
    (Red Hat Enterprise Linux) points at no entry whose title or headline
    lacks it, and a coined victim name (pCloud) still counts."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries" / "2026-12-05").mkdir(parents=True)
        body = ("---\nid: x\n---\nShoppers at Super U and Leclerc stores. The French chains "
                "said French stores reopened. Users of pCloud Pass and the pCloud vaults. "
                "Builds of Red Hat Enterprise Linux are fixed. The Ruthenium kernel too.\n")
        (root / "entries" / "2026-12-05" / "a.md").write_text(body, encoding="utf-8")
        cov = {"records": [
            {"id": "2026-10-13/fridge-attack", "title": "Refrigeration controllers attacked",
             "entities": ["incident:fridge-attack"]},
            {"id": "2026-12-02/pcloud", "title": "pCloud Pass intrusion",
             "entities": ["incident:pcloud-intrusion"]},
            {"id": "2026-11-27/nfs2root", "title": "NFS2ROOT: Linux nfsd heap overflow",
             "headline": "fixed in RHEL 9", "entities": ["product:red-hat-enterprise-linux"]}]}
        reg = {"incident:fridge-attack": {"name": "Refrigeration attack on French stores (2026)",
                                          "aliases": ["attaque des frigos Super U Leclerc"]},
               "incident:pcloud-intrusion": {"name": "pCloud Pass intrusion (November 2026)"},
               "product:red-hat-enterprise-linux": {"name": "Red Hat Enterprise Linux"}}
        m = cl.title_matcher("2026-12-06T0355Z-intel", root, coverage=cov, registry=reg)
        assert m("Super League: YB wins again") == []
        assert m("French group buys a Dutch firm") == []
        assert m("attaque des frigos Super U Leclerc : enquete") == [
            ("attaque des frigos super u leclerc", "2026-10-13/fridge-attack")]
        assert m("pCloud confirms vault access") == [("pcloud", "2026-12-02/pcloud")]
        assert m("Red Hat Enterprise Linux (libfontenc): Schwachstelle") == []


def test_title_matcher_needs_a_second_name_word_for_a_trailing_word():
    """v4.75: a plain word that only follows a vendor in its names
    ("Conductor" of "Juniper Session Smart Conductor", "Comet" of "GL.iNet
    Comet KVM") marks only beside another word of that name, while a coined
    word (vCenter) and a leading vendor word (Juniper) still stand alone."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries" / "2026-12-01").mkdir(parents=True)
        (root / "entries" / "2026-12-01" / "a.md").write_text(
            "---\nid: x\n---\nJuniper ships the Session Smart Conductor and the Juniper Conductor web UI. "
            "VMware vCenter Server and the vCenter appliance. The GL.iNet Comet KVM and "
            "the Comet firmware.\n", encoding="utf-8")
        cov = {"records": [
            {"id": "2026-11-26/juniper", "title": "Juniper Session Smart Conductor root RCE",
             "entities": ["product:session-smart-conductor"]},
            {"id": "2026-11-20/vcenter", "title": "VMware vCenter auth bypass exploited",
             "entities": ["product:vcenter-server"]},
            {"id": "2026-11-23/glinet", "title": "GL.iNet Comet KVM devices infected",
             "entities": ["product:gl-inet-comet-kvm"]}]}
        reg = {"product:session-smart-conductor": {"name": "Juniper Session Smart Conductor"},
               "product:vcenter-server": {"name": "VMware vCenter Server"},
               "product:gl-inet-comet-kvm": {"name": "GL.iNet Comet KVM"}}
        m = cl.title_matcher("r", root, coverage=cov, registry=reg)
        assert m("coper octo a conductor for mobile mayhem") == []
        assert m("session smart conductor hotfix released") == [("conductor", "2026-11-26/juniper")]
        assert m("Juniper patches the Conductor again") == [("conductor", "2026-11-26/juniper")]
        assert m("vcenter authentication bypass critical") == [("vcenter", "2026-11-20/vcenter")]
        assert m("Comet users say their private searches went to Perplexity") == []
        assert m("New Comet KVM firmware closes the hole") == [("comet", "2026-11-23/glinet")]
        assert m("Juniper Networks security advisory") == [("juniper", "2026-11-26/juniper")]


def test_title_matcher_reads_a_leak_claim_as_its_victim():
    """2026-12-06: a leak-site claim names the group first, and the group's
    covered entry is about an earlier victim, so only the words after the
    verb mark ("Booba Project claims The Dureco AG" is a new victim, not the
    Booba water-plant entry). The group still marks in an ordinary headline."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries" / "2026-11-29").mkdir(parents=True)
        (root / "entries" / "2026-11-29" / "a.md").write_text(
            "---\nid: x\n---\nBooba hit a water plant. The Booba operators and Booba Project "
            "leak site. Wasserwerk Nordtal confirmed it.\n", encoding="utf-8")
        cov = {"records": [
            {"id": "2026-11-29/booba-water", "title": "Booba ransomware at a water plant",
             "entities": ["actor:booba-project", "incident:wasserwerk-nordtal"]}]}
        reg = {"actor:booba-project": {"name": "Booba Project", "aliases": ["Booba"]},
               "incident:wasserwerk-nordtal": {"name": "Wasserwerk Nordtal ransomware attack"}}
        m = cl.title_matcher("r", root, coverage=cov, registry=reg)
        assert m("Booba Project claims The Dureco AG (CH, Manufacturing)") == []
        assert m("Booba revendique une attaque contre Exemple SA") == []
        assert m("Booba claims the Wasserwerk Nordtal ransomware attack") == [
            ("wasserwerk nordtal ransomware attack", "2026-11-29/booba-water")]
        assert m("Booba ransomware hits another utility") == [("booba", "2026-11-29/booba-water")]


def test_title_matcher_points_a_cve_at_an_older_entry():
    """v4.82: a CVE only an entry older than the coverage window carries is
    marked "(older entry)": a development on it is an update record there
    (the 12-05 fire's S1 left Huntback's Zimbra CVE-2026-73570 analysis
    unmarked)."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries" / "2026-08-20").mkdir(parents=True)
        (root / "entries" / "2026-08-20" / "zimbra.md").write_text(
            "---\nid: 2026-08-20/zimbra\ncves:\n  - id: CVE-2026-73570\n    cvss: \"8.9\"\n---\nBody.\n",
            encoding="utf-8")
        cov = {"records": [{"id": "2026-12-04/other", "title": "Other", "cves": ["CVE-2026-10001"]}]}
        m = cl.title_matcher("r", root, coverage=cov, registry={})
        assert m("Inside a botnet's Zimbra module for CVE-2026-73570") == [
            ("CVE-2026-73570 (older entry)", "2026-08-20/zimbra")]
        assert m("CVE-2026-10001 patched") == [("CVE-2026-10001", "2026-12-04/other")]
        assert m("CVE-2026-99999 is new") == []


def test_title_matcher_counts_platform_words_outside_the_window_only():
    """v4.73: a word many older entries use is a platform (PowerShell) and
    marks nothing, while a story the window's own entries carry many times
    (ARTEX) still marks them, newest activity first."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        day = root / "entries" / "2026-12-01"
        day.mkdir(parents=True)
        old = root / "entries" / "2026-10-01"
        old.mkdir(parents=True)
        recs = []
        for n in range(10):
            (day / f"artex-{n}.md").write_text(
                f"---\nid: x\n---\nThe actor ran ARTEX against target {n}. Patch the ARTEX consoles.\n",
                encoding="utf-8")
            recs.append({"id": f"2026-12-01/artex-{n}", "title": f"ARTEX campaign {n}",
                         "entities": ["tool:artex"]})
            (old / f"ps-{n}.md").write_text(
                "---\nid: x\n---\nThe loader ran PowerShell twice. Block the PowerShell downloads.\n",
                encoding="utf-8")
        recs.append({"id": "2026-12-01/ps-toolkit", "title": "A PowerShell toolkit",
                     "entities": ["tool:windows-powershell"]})
        reg = {"tool:artex": {"name": "ARTEX"},
               "tool:windows-powershell": {"name": "Windows PowerShell"}}
        m = cl.title_matcher("r", root, coverage={"records": recs}, registry=reg)
        got = m("ARTEX Was Taken Down But New Consoles Showed Up")
        assert got[:2] == [("artex", "2026-12-01/artex-0"), ("artex", "2026-12-01/artex-1")], got
        assert m("PowerShell script to scan Active Directory") == []


def test_research_drops_keep_the_subject_and_check_prints_the_reason():
    text = ("SimpleSAMLphp saml2 — the impact is forged logout messages for CVE-2026-142239. "
            "Reopen on an assertion-forgery path.")
    sub = cl._drop_subject(text)
    assert sub == "SimpleSAMLphp saml2 [CVE-2026-142239]", sub
    drops = [("2026-12-02T1823Z-intel", text),
             ("2026-12-01T0356Z-intel", "RabbitMQ OAuth2 proxy (needs a client secret) — no exploitation")]
    got = cl.drop_matches("CVE-2026-142239", drops)
    assert len(got) == 1 and "Reopen on an assertion-forgery path." in got[0], got
    assert cl.drop_matches("rabbitmq oauth2", drops)[0].startswith("  DROPPED by 2026-12-01T0356Z-intel")
    assert cl.drop_matches("Keycloak", drops) == []
    assert cl.drop_matches("CVE-2026-1422", drops) == [], "a CVE id is matched whole"
    again = drops + [("2026-11-30T0355Z-intel", "SimpleSAMLphp saml2 logout forgery — no exploitation")]
    got = cl.drop_matches("SimpleSAMLphp saml2", again)
    assert len(got) == 3 and got[0].startswith("  DROPPED 2 times") and "2026-11-30T0355Z-intel" in got[0], got


def test_a_drop_older_than_the_window_comes_from_the_history():
    drop = {"at": "2026-08-01T04:00Z", "run": "2026-08-01T0355Z-intel", "what": "dropped", "why": "gate", "note": "needs a login", "facts": None}
    saved = cl.ROOT
    with tempfile.TemporaryDirectory() as d:
        cl.ROOT = Path(d)
        try:
            assert cl.earlier_drop("CVE-2026-1422", []) == [], "no history yet"
            (cl.ROOT / "state").mkdir()
            (cl.ROOT / "state" / "cve_history.jsonl").write_text("".join(
                json.dumps({"id": c, "events": e}, separators=(",", ":")) + "\n" for c, e in
                (("CVE-2026-1422", [drop, {**drop, "what": "returned"}]), ("CVE-2026-14223", [{**drop, "what": "lead"}]))), encoding="utf-8")
            got = cl.earlier_drop("cve-2026-1422", [])
            assert len(got) == 1 and "2026-08-01T0355Z-intel (reason: gate" in got[0] and "needs a login" in got[0], got
            assert cl.earlier_drop("CVE-2026-14223", []) == [] == cl.earlier_drop("CVE-2026-142", [])
        finally:
            cl.ROOT = saved


def test_an_admitted_flaw_is_no_drop_and_a_row_of_this_fire_is_named():
    drop = {"at": "2026-08-01T05:00Z", "run": "2026-08-01T0355Z-intel", "what": "dropped", "why": "gate", "note": "needs a login", "facts": None}
    came = {**drop, "at": "2026-12-28T04:00Z", "run": "2026-12-28T0355Z-intel", "what": "admitted", "why": "score", "note": ""}
    saved, run = cl.ROOT, "2026-12-28T0355Z-intel"
    with tempfile.TemporaryDirectory() as d:
        cl.ROOT = Path(d)
        try:
            (cl.ROOT / "state").mkdir()
            (cl.ROOT / "state" / "cve_history.jsonl").write_text("".join(
                json.dumps({"id": c, "events": e}, separators=(",", ":")) + "\n" for c, e in
                (("CVE-2026-1", [drop, came]), ("CVE-2026-2", [came, {**drop, "at": "2026-12-29T04:00Z"}]), ("GHSA-aaaa-bbbb-cccc", [drop]))), encoding="utf-8")
            got = cl.earlier_drop("CVE-2026-1", [])
            assert len(got) == 1 and "ADMITTED" in got[0] and "DROPPED" not in got[0] and "rule-admitted.md" in got[0], got
            assert "DROPPED" in cl.earlier_drop("CVE-2026-2", [])[0], "the later word counts"
            assert "DROPPED" in cl.earlier_drop("ghsa-aaaa-BBBB-cccc", [])[0], "an advisory of GitHub without a CVE id"
            assert cl.stream_row(run, "CVE-2026-1") == [], "no stream file"
            work = cl.ROOT / "work" / run
            work.mkdir(parents=True)
            (work / "cve-stream.json").write_text(json.dumps({"due": [{"id": "due-1a2b3c4d", "cves": ["CVE-2026-1"], "rule": "score", "disposition": None}],
                                                              "leads": [{"id": "L04", "cves": [{"id": "CVE-2026-3"}], "disposition": None}]}), encoding="utf-8")
            due, lead = cl.stream_row(run, "cve-2026-1"), cl.stream_row(run, "CVE-2026-3")
            assert len(due) == 1 and "due-1a2b3c4d" in due[0] and "without triage" in due[0], due
            assert len(lead) == 1 and "L04" in lead[0] and "S8" in lead[0], lead
            assert cl.stream_row(run, "CVE-2026-4") == []
            (work / "cve-stream.json").write_text("{", encoding="utf-8")
            assert cl.stream_row(run, "CVE-2026-1") == []
        finally:
            cl.ROOT = saved


def test_unkeyed_lists_designations_two_entries_name_that_no_record_carries():
    idx = _index()
    idx._entries = [
        {"id": "a", "title": "NoName057(16) DDoS wave", "body": "Pro-Russian NoName057(16) and APT 28."},
        {"id": "b", "title": "Hacktivists", "body": "NoName057(16) claimed it. UNC9999 again."},
        {"id": "c", "title": "Other", "body": "Storm-2561 once. UNC9999 is Canon Crew. Paper Tiger too."},
        {"id": "d", "title": "More", "body": "Earth Estries overlaps. APT28 here."},
    ]
    rows = dict(cl.unkeyed_designations(idx, 2))
    assert rows.get("NoName057(16)") == ["a", "b"], rows
    assert rows.get("APT28") == ["a", "d"], "APT 28 and APT28 are one designation"
    assert "UNC9999" not in rows, "an alias of a live record is keyed"
    assert "Paper Tiger" not in rows, "a vendor animal name carried as an alias is keyed"
    assert "Storm-2561" not in rows and "Earth Estries" not in rows, "one entry is a passing mention"
    assert dict(cl.unkeyed_designations(idx, 1)).get("Storm-2561") == ["c"]


def test_a_scope_rule_marks_a_name_and_never_hides_the_record():
    import contextlib
    import io
    rule = {"id": "no-acme", "name": "Acme gateways", "match": ["Acme Gateway"], "effect": "drop",
            "reason": "test", "added": "2026-06-01", "review_by": "2026-12-31"}
    module, shipped = cl.scope_rules_for("2026-12-02T0355Z-intel")
    assert module is not None and isinstance(shipped, list)
    assert cl.scope_line(module, [], "Acme Gateway") == [], "silent without a rule"
    assert cl.scope_line(module, [rule], "Widget") == []
    got = cl.scope_line(module, [rule], "Acme Gateway pre-auth RCE")
    assert len(got) == 1 and got[0].startswith("  SCOPE no-acme: "), got
    idx, saved = _index(), (cl.Index, cl.recent_drops, cl.scope_rules_for)
    cl.Index, cl.recent_drops = (lambda run_id: idx), (lambda today, days: [])
    cl.scope_rules_for = lambda run_id: (module, [rule])
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            cl.main(["check", "2026-12-02T0355Z-intel", "Acme Gateway", "CVE-2026-11111"])
    finally:
        cl.Index, cl.recent_drops, cl.scope_rules_for = saved
    out = buf.getvalue()
    assert out.count("SCOPE no-acme") == 1 and "2026-11-28/acme-gateway-rce" in out, out


def test_the_drop_list_reaches_back_over_a_pause():
    # a fire four days after the last one listed the drops of three empty days
    root, saved = Path(tempfile.mkdtemp()), cl.ROOT
    day = root / "runs" / "2026-12-07"
    day.mkdir(parents=True)
    (day / "2026-12-07T0356Z-intel.md").write_text(
        '---\nstarted: "2026-12-07T03:56:00Z"\n---\n\nborderline-drop: Exim flaw \u2014 no exploitation\n', encoding="utf-8")
    cl.ROOT = root
    try:
        assert cl.drop_days("2026-12-08T0356Z-intel", 3) == 3
        span = cl.drop_days("2026-12-11T0356Z-intel", 3)
        assert span == 6 and len(cl.recent_drops("2026-12-11", span)) == 1 and not cl.recent_drops("2026-12-11", 3)
    finally:
        cl.ROOT = saved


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

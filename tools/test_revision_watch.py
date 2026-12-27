#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/revision_watch.py`.

    python3 tools/test_revision_watch.py

The watch decides which revised advisories reach an agent, so a false
"unchanged" is a blind spot on covered critical findings and a false
"changed" spends an agent's tokens. Pins: seeding, a quiet re-read, a real
revision ranked by signal words, an unreadable read keeping the old
snapshot, the activity cutoff, per-request tokens, and the Phase 6 snapshot.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("revision_watch_under_test", _HERE / "revision_watch.py")
rw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rw)

ADV = "https://vendor.example/security/advisory/SA-2026-01"
NEWS = "https://news.example/story/vendor-bug"
BASE = "\n".join(["---", "title: SA-2026-01", 'fetched: "2026-12-01"', "---",
                  "# SA-2026-01 Remote code execution in Widget Server",
                  "Affected: Widget Server 5.0 to 5.4.", "Fixed in 5.4.1.",
                  "The vendor is not aware of exploitation."] + [f"Filler line {i} about the product." for i in range(30)])


def _entry(root: Path, date: str, slug: str, updated: str, urls: list) -> None:
    d = root / "entries" / date
    d.mkdir(parents=True, exist_ok=True)
    src = "".join(f"  - url: {u}\n    publisher: Example\n    role: primary\n" for u in urls)
    (d / f"{slug}.md").write_text(
        f"---\ntitle: Widget Server RCE\nkind: vulnerability\npriority: high\n"
        f"discovered_at: {date}T04:00:00Z\nupdated_at: {updated}\nrun_id: {date}T0400Z-intel\n"
        f"sources:\n{src}---\n\nBody.\n", encoding="utf-8")


def _store():
    tmp = Path(tempfile.mkdtemp())
    (tmp / "work").mkdir()
    _entry(tmp, "2026-11-28", "widget-server-rce", "2026-11-30T04:00:00Z", [ADV, NEWS])
    _entry(tmp, "2026-10-01", "old-widget-bug", "2026-10-02T04:00:00Z",
           ["https://vendor.example/security/advisory/SA-2025-99"])
    rw.ROOT = tmp
    return tmp


def _check(run_id, text, now="2026-12-02T04:00:00Z"):
    when = datetime.strptime(now, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return rw.check(run_id, when, days=14, workers=1, fetcher=lambda u: (text, None))


def test_only_living_pages_of_active_entries_are_watched():
    _store()
    pages = rw.active_pages(datetime(2026, 12, 2, 4, 0, tzinfo=timezone.utc), 14)
    assert list(pages) == [ADV], pages
    assert pages[ADV] == ["2026-11-28/widget-server-rce"]


def test_a_returned_correction_keeps_the_pages_of_its_entry_watched():
    # it does not move `updated_at` (ADR 0060), so the record alone says that the entry is active again
    root = _store()
    now = datetime(2026, 12, 20, 4, 0, tzinfo=timezone.utc)
    path = root / "entries" / "2026-11-28" / "widget-server-rce.md"
    text = path.read_text()
    record = ("updates:\n  - at: 2026-12-19T04:00:00Z\n    run_id: 2026-12-19T0400Z-intel\n    type: correction\n"
              "    summary: The fix is 5.4.2.\n    fields: [actions]\n")
    change = "    change:\n      kind: fix\n      line: Patch to 5.4.2, not 5.4.1.\n"
    for updates, want in ((record + change, [ADV]), (record, []), (record.replace("correction", "improvement") + change, [])):
        path.write_text(text.replace("sources:\n", updates + "sources:\n", 1))
        hot = set()
        pages, _ = rw.watched_pages(now, 14, hot)
        assert list(pages) == want and hot == set(want), (updates, pages, hot)


def test_a_vendors_own_pages_behind_a_critical_or_high_entry_are_watched():
    # 2026-12-25: the critical SEPPmail entry's status incident, notice and
    # revision history matched no pattern, and the hotfix note was missed
    root = _store()
    now = datetime(2026, 12, 2, 4, 0, tzinfo=timezone.utc)
    own = ["https://widgetco.statuspal.example/incidents/260837",
           "https://www.widgetco.example/de/sicherheitsinformation-gina/",
           "https://docs.widgetco.example/en/20_revision-history.html"]
    other = ["https://news.example/widgetco-story", "https://www.widgetco.example/brochure.pdf"]
    _entry(root, "2026-12-01", "widgetco-gina", "2026-12-01T04:00:00Z", own + other)
    path = root / "entries" / "2026-12-01" / "widgetco-gina.md"
    text = path.read_text().replace("sources:\n", "entities: [product:widgetco-mail-gateway]\nsources:\n")
    path.write_text(text)
    pages, victim = rw.watched_pages(now, 14)
    assert set(own) <= set(pages) and not set(other) & set(pages) and not victim, pages
    # a cited CVE record (ADR 0055) changes for reasons beside the fix and stays out of the watch
    record = "https://www.cve.org/CVERecord?id=CVE-2026-1111"
    path.write_text(text.replace(own[0], record))
    assert record in path.read_text() and record not in rw.watched_pages(now, 14)[0]
    path.write_text(text.replace("priority: high", "priority: notable"))
    assert list(rw.active_pages(now, 14)) == [ADV]
    path.write_text(text)
    assert not set(own) & set(rw.active_pages(datetime(2026, 12, 20, tzinfo=timezone.utc), 14)), "the window still bounds it"


def test_first_read_seeds_and_a_quiet_reread_reports_nothing():
    root = _store()
    doc = _check("2026-12-01T0400Z-intel", BASE)
    assert doc["seeded"] == [ADV] and not doc["changed"], doc
    assert (root / "work" / "2026-12-01T0400Z-intel" / "advisory-watch.json").is_file()
    doc = _check("2026-12-02T0400Z-intel", BASE.replace('"2026-12-01"', '"2026-12-02"'))
    assert not doc["changed"] and doc["unchanged"] == 1, "a new fetched: date is not a revision"
    snap = json.loads((root / "work" / "2026-12-02T0400Z-intel" / "advisory-watch.json").read_text())
    assert snap["pages"] == {}, "an unchanged page writes no row"


def test_a_revision_is_listed_with_its_added_lines_signal_first():
    _store()
    _check("2026-12-01T0400Z-intel", BASE)
    revised = BASE.replace("The vendor is not aware of exploitation.",
                           "Revision 2 (2026-12-02): the vendor is aware of exploitation in the wild.") \
        + "\nAnother filler paragraph."
    doc = _check("2026-12-02T0400Z-intel", revised)
    assert len(doc["changed"]) == 1, doc
    c = doc["changed"][0]
    assert c["entries"] == ["2026-11-28/widget-server-rce"] and c["since"] == "2026-12-01T0400Z-intel"
    assert c["signal"] and c["added"][0].startswith("Revision 2"), c["added"]
    assert c["added_count"] == 2 and c["removed_count"] == 1
    text = rw.render(doc)
    assert "update-of:<entry-id>" in text and "! Revision 2" in text and ADV in text
    # the next fire compares with the revised read, not the seed
    doc = _check("2026-12-03T0400Z-intel", revised)
    assert not doc["changed"], "an accepted revision is not reported twice"


def test_a_page_re_rendered_by_another_reader_is_reseeded_not_a_revision():
    _store()
    _check("2026-12-01T0400Z-intel", BASE)
    other = "\n".join(["Title: SA-2026-01", "Markdown Content:", "[Sign in](https://vendor.example/login)"]
                      + [f"Rendered block {i} with chrome and links" for i in range(40)])
    doc = _check("2026-12-02T0400Z-intel", other)
    assert not doc["changed"] and [r["url"] for r in doc["rerendered"]] == [ADV], doc
    text = rw.render(doc)
    assert "Re-rendered" in text and "Rendered block" not in text, text
    # the new rendering is the baseline: the next fire compares with it
    assert not _check("2026-12-03T0400Z-intel", other)["changed"]


def test_victim_channels_of_incident_entries_are_watched_and_rendered_for_s4():
    root = _store()
    d = root / "entries" / "2026-11-30"
    d.mkdir(parents=True, exist_ok=True)
    status = "https://hosterstatus.example/fr/incident-42"
    news = "https://press.example/hoster-breach"
    pdf = "https://www.hoster.example/files/notice.pdf"
    (d / "hoster-breach.md").write_text(
        "---\ntitle: Hoster breach\nkind: incident\npriority: medium\n"
        "discovered_at: 2026-11-30T04:00:00Z\nupdated_at: 2026-11-30T04:00:00Z\n"
        "run_id: 2026-11-30T0400Z-intel\nentities:\n  - incident:hoster-webhosting-backup-download-2026-11\n"
        "  - product:hoster-web-hosting\nsources:\n"
        f"  - url: {status}\n    role: primary\n  - url: {news}\n    role: corroborating\n"
        f"  - url: {pdf}\n    role: corroborating\n---\n\nBody.\n", encoding="utf-8")
    now = datetime(2026, 12, 2, 4, 0, tzinfo=timezone.utc)
    pages, victim = rw.watched_pages(now, 14)
    assert victim == {status}, victim
    assert sorted(pages) == sorted([ADV, status]), pages
    assert rw.victim_tokens(["incident:gl-inet-goodcloud-2026", "actor:x"]) >= {"glinet", "goodcloud"}
    page = BASE.replace("SA-2026-01", "Incident 42")
    _check("2026-12-01T0400Z-intel", page)
    doc = _check("2026-12-02T0400Z-intel", page + "\nUpdate 2 December: customer passwords were reset.")
    assert len(doc["changed"]) == 2 and {c["victim"] for c in doc["changed"]} == {True, False}
    s1, s4 = rw.render(doc), rw.render(doc, victim=True)
    assert status not in s1 and ADV in s1 and "1 changed of 1 watched" in s1, s1
    assert status in s4 and ADV not in s4 and "revision-watch-victim" in s4, s4
    assert "+ Update 2 December" in s4
    assert rw.render({"changed": [], "pages": 1}, victim=True) == "", "no incident pages, no S4 section"



def test_home_region_incidents_without_a_victim_page_are_listed_for_s4():
    # v4.126 (2026-12-13 audit): the Bedag entry cited press relays only, so
    # the provider's 12 December status reached no fire
    root = _store()
    (root / "config").mkdir()
    (root / "config" / "org-profile.yaml").write_text('organization:\n  home_region: "switzerland"\n', encoding="utf-8")
    d = root / "entries" / "2026-12-12"
    d.mkdir(parents=True, exist_ok=True)

    def incident(slug, regions, urls, at="2026-12-12T04:00:00Z"):
        src = "".join(f"  - url: {u}\n    role: primary\n" for u in urls)
        (d / f"{slug}.md").write_text(
            f"---\ntitle: {slug}\nkind: incident\npriority: high\nregions: [{regions}]\n"
            f"discovered_at: {at}\nupdated_at: null\nrun_id: 2026-12-12T0400Z-intel\n"
            f"entities:\n  - incident:{slug}-2026-12\nsources:\n{src}---\n\nBody.\n", encoding="utf-8")
    incident("bedag-cyberattack", "switzerland", ["https://press.example/bedag-attack"])
    incident("pkzh-cyberattack", "switzerland", ["https://www.pkzh.example/cyberangriff", "https://press.example/pkzh"])
    incident("czech-ministry-outage", "europe", ["https://press.example/czech"])
    incident("older-cantonal-breach", "switzerland", ["https://press.example/old"], at="2026-12-08T04:00:00Z")
    now = datetime(2026, 12, 13, 4, 0, tzinfo=timezone.utc)
    got = rw.unfollowed_incidents(now)
    assert got == [{"entry": "2026-12-12/bedag-cyberattack", "victim": "bedag cyberattack",
                    "primary": "press.example"}], got
    doc = {"victim_pages": [], "changed": [], "unfollowed": got}
    s4 = rw.render(doc, victim=True)
    assert "no victim page cited" in s4, s4
    # v4.150: the line names the press host the entry rests on
    assert "- 2026-12-12/bedag-cyberattack (bedag cyberattack; primary press.example)" in s4, s4
    assert "id: victim-page" in s4
    assert rw.unfollowed_incidents(now, region="") == []

def test_a_three_letter_victim_matches_a_whole_host_label_only():
    # v4.150 (2026-12-21 fire, R6): SIG Geneva's notice sat on ww2.sig-ge.ch,
    # which no four-letter token reached
    toks = rw.victim_tokens(["incident:sig-geneve-customer-data-theft-2026-12"])
    assert "=sig" in toks, toks
    assert rw.first_party("https://ww2.sig-ge.ch/actualites/communique", toks)
    assert not rw.first_party("https://www.bluewin.ch/de/news/sig-daten", toks)
    assert not rw.first_party("https://design.ch/article", toks)
    # a stop word or a number never becomes a label token
    assert not any(t.startswith("=") for t in rw.victim_tokens(["incident:the-breach-2026-12"]))
    assert not any(t.startswith("=") for t in rw.victim_tokens(["product:sig-tool"]))


def test_a_switch_to_or_from_the_reader_is_a_re_rendering():
    _store()
    _check("2026-12-01T0400Z-intel", BASE)
    reader = ("Title: SA-2026-01\n\nURL Source: " + ADV + "\n\nMarkdown Content:\n" + BASE
              + "\n" + "\n".join(f"- Name: cookie_{i}" for i in range(60)))
    doc = _check("2026-12-02T0400Z-intel", reader)
    assert not doc["changed"] and [r["url"] for r in doc["rerendered"]] == [ADV], doc
    # and back to `extract`: the reader snapshot meets a plain read
    doc = _check("2026-12-03T0400Z-intel", BASE + "\nFixed in 5.4.2 as well.")
    assert not doc["changed"] and [r["url"] for r in doc["rerendered"]] == [ADV], doc
    # the same transport twice still reports a real revision
    doc = _check("2026-12-04T0400Z-intel", BASE + "\nFixed in 5.4.2 as well.\nExploitation observed.")
    assert len(doc["changed"]) == 1, doc


def test_a_victim_pages_moving_link_grid_is_no_revision():
    assert rw.nav_line("| [WinScan2PDF](https://x.example/a) | [WinPing](https://x.example/b) |")
    assert rw.nav_line("**\u00a9 2026 by Nenad Hrg: [x.de](https://x.de/) \u2022 [x.com](https://x.com/)**")
    assert not rw.nav_line("Update 2 December: customer passwords were reset, see [notice](https://x.example/n).")
    assert not rw.nav_line("Fixed in [5.4.1](https://x.example/r) and [5.3.9](https://x.example/s) for all customers")
    root = _store()
    d = root / "entries" / "2026-11-30"
    d.mkdir(parents=True, exist_ok=True)
    status = "https://hosterstatus.example/fr/incident-42"
    (d / "hoster-breach.md").write_text(
        "---\ntitle: Hoster breach\nkind: incident\npriority: medium\n"
        "discovered_at: 2026-11-30T04:00:00Z\nupdated_at: 2026-11-30T04:00:00Z\n"
        "run_id: 2026-11-30T0400Z-intel\nentities:\n  - incident:hoster-webhosting-backup-download-2026-11\n"
        f"sources:\n  - url: {status}\n    role: primary\n---\n\nBody.\n", encoding="utf-8")
    page = BASE.replace("SA-2026-01", "Incident 42")
    grid = lambda a, b: f"| [{a}](https://h.example/{a}) | [{b}](https://h.example/{b}) |"
    _check("2026-12-01T0400Z-intel", page + "\n" + grid("Alpha", "Beta"))
    doc = _check("2026-12-02T0400Z-intel", page + "\n" + grid("Gamma", "Delta"))
    assert not [c for c in doc["changed"] if c["victim"]], doc["changed"]
    doc = _check("2026-12-03T0400Z-intel", page + "\n" + grid("Gamma", "Delta") + "\nService restored on 3 December.")
    assert [c["url"] for c in doc["changed"] if c["victim"]] == [status], doc["changed"]


def test_in_place_advisories_beyond_the_living_pattern_are_watched():
    for u in ("https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-1",
              "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0512",
              "https://cert.europa.eu/publications/security-advisories/2026-022/",
              "https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777",
              "https://www.solarwinds.com/trust-center/security-advisories/CVE-2026-1",
              "https://support.citrix.com/external/article/CTX697367/x.html",
              "https://www.oracle.com/security-alerts/cspunov2026.html",
              "https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/",
              "https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-x",
              "https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/",
              "https://www.n-able.com/blog/n-able-vulnerability-remediation-update",
              "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/",
              "https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md",
              "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-1.md",
              # 2026-12-13 audit: discloser write-ups named for their CVE and
              # vendor incident notices are revised in place too.
              "https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation/",
              "https://www.rapid7.com/blog/post/etr-nemesiis-net-framework/",
              "https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce",
              "https://kubiobuilder.com/security-incident-dec-5th/"):
        assert rw.watched(u), u
    for u in ("https://api.github.com/repos/a/b/security-advisories?per_page=100",
              "https://www.bleepingcomputer.com/news/security/x/",
              "https://github.com/Cacti/documentation/blob/develop/User-Management.md",
              "https://github.com/mandiant/Vulnerability-Disclosures",
              "https://www.rapid7.com/blog/post/2026/12/01/quarterly-threat-report/",
              "https://nvd.example/cve-2026-1/details"):
        assert not rw.watched(u), u
    short = "---\ntitle: EUVD-2026-1\n---\n" + "Base score 9.8, exploited: yes. " * 10
    assert rw.readable(short, "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-1") is None
    assert rw.readable(short, ADV), "a short read of an ordinary page stays unreadable"


def test_distribution_cve_pages_are_living():
    for u in ("https://access.redhat.com/security/cve/cve-2026-99362",
              "https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json",
              "https://ubuntu.com/security/CVE-2026-99362",
              "https://security-tracker.debian.org/tracker/CVE-2026-99362",
              "https://www.suse.com/security/cve/CVE-2026-99362.html"):
        assert rw.LIVING_RE.search(u), u
    assert not rw.LIVING_RE.search("https://ubuntu.com/blog/kernel-news")


def test_the_section_asks_for_the_condition_of_a_fix():
    # 2026-12-25: S1 dropped Ubuntu's Java4Shell fix as already in the entry,
    # which never said that it needs a paid subscription
    _store()
    _check("2026-12-01T0400Z-intel", BASE)
    text = rw.render(_check("2026-12-02T0400Z-intel", BASE + "\nFixed in 5.3.9 with a paid subscription."))
    assert "only when the entry carries its condition too" in text and "not only the fixed version" in text, text


def test_an_unreadable_read_keeps_the_old_snapshot():
    _store()
    _check("2026-12-01T0400Z-intel", BASE)
    doc = _check("2026-12-02T0400Z-intel", "<html><portal-app></portal-app></html>")
    assert doc["unreadable"] and not doc["changed"] and not doc["seeded"]
    doc = _check("2026-12-03T0400Z-intel", BASE + "\nFixed in 5.3.9 as well.")
    assert len(doc["changed"]) == 1 and doc["changed"][0]["since"] == "2026-12-01T0400Z-intel"


def test_a_page_that_answers_404_is_gone_not_unreadable():
    _store()
    _check("2026-12-01T0400Z-intel", BASE)
    when = datetime(2026, 12, 2, 4, 0, tzinfo=timezone.utc)
    doc = rw.check("2026-12-02T0400Z-intel", when, days=14, workers=1, fetcher=lambda u: (
        None, f"fetch_source: upstream HTTP 404 for {u}: the page does not exist at this address"))
    gone = [u for u in doc["unreadable"] if u.get("gone")]
    assert gone and gone[0]["url"] == ADV and gone[0]["since"] == "2026-12-01T0400Z-intel", doc["unreadable"]
    text = rw.render(doc)
    assert "Gone (HTTP 404 or 410" in text and "last read by 2026-12-01T0400Z-intel" in text, text
    assert "Unreadable this fire" not in text, text
    # v4.122: the header counts a gone page apart from the unreadable ones
    assert " 0 unreadable, 1 gone, " in text.splitlines()[0], text.splitlines()[0]
    assert ", 0 unreadable, 1 gone" in rw.summary_line(doc), rw.summary_line(doc)
    doc = rw.check("2026-12-03T0400Z-intel", when, days=14, workers=1,
                   fetcher=lambda u: (None, "fetch_source: transport timed out"))
    assert not any(u.get("gone") for u in doc["unreadable"]) and "Unreadable this fire" in rw.render(doc)


def test_per_request_tokens_are_not_revisions():
    a = "Contact [email](https://x.example/cdn-cgi/l/email-protection#a1b2c3d4)"
    b = "Contact [email](https://x.example/cdn-cgi/l/email-protection#ffeedd00)"
    assert rw.normalise(a) == rw.normalise(b)
    assert rw.normalise('<script nonce="abc123">') == rw.normalise('<script nonce="zzz999">')


def test_reader_headers_cookie_banners_and_bullet_styles_are_not_revisions():
    # The CCB Danfoss advisory and a Quest KB page reported a change on four
    # fires in a row (2026-12-06 audit): a reader's Published Time header,
    # bullets printed "-" on one read and "*" on the next, a cookie banner.
    a = BASE + "\n- **Update and Secure:** upgrade as soon as fixes ship."
    b = ("Published Time: Tue, 01 Dec 2026 13:13:18 GMT\n" + BASE
         + "\n* **Update and Secure:** upgrade as soon as fixes ship.\nManage my Cookies\n"
           "Reject All Accept Cookies\nNo results for undefined\n\u00a9 ALL RIGHTS RESERVED.")
    assert rw.normalise(a) == rw.normalise(b)
    old = rw.fingerprint(a, "2026-12-01T04:00:00Z")
    d = rw.diff(old, b)
    assert d["added"] == [] and d["removed"] == 0, d
    # A norm-3 snapshot is still diffed the norm-3 way, so the upgrade alone
    # reports nothing, and a real added line still shows.
    assert rw.normalise(b, 3) != rw.normalise(a, 3)
    d = rw.diff(old, b + "\n* Fixed in 5.4.2.")
    assert d["added"] == ["- Fixed in 5.4.2."], d
    assert rw.normalise("Session cookie forged by an unauthenticated user") != [], "cookie prose stays"


def test_script_shell_portals_are_read_through_their_csaf_twin():
    assert rw.read_url("https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4427") == \
        "https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4427.json"
    assert rw.read_url(ADV) == ADV
    assert rw._twin("https://msrc.microsoft.com/update-guide/en-US/vulnerability/CVE-2026-116928") == \
        ("https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-116928", ["url", "--direct"])


def test_an_entry_still_saying_no_patch_is_watched_at_any_age():
    # v4.88: 27 entries marked a CVE no-patch from July on, outside the 14-day watch
    tmp = _store()
    old_adv = "https://vendor.example/security/advisory/SA-2026-07"
    legacy_adv = "https://vendor.example/security/advisory/SA-2026-05"
    for slug, url, extra in (("old-unpatched", old_adv, "migrated_from: null\n"),
                             ("legacy-unpatched", legacy_adv, "migrated_from: briefs/2026-07-01.md\n")):
        d = tmp / "entries" / "2026-07-01"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{slug}.md").write_text(
            "---\ntitle: Unpatched flaw\nkind: vulnerability\npriority: high\n"
            "discovered_at: 2026-07-01T04:00:00Z\nupdated_at: null\nrun_id: 2026-07-01T0400Z-intel\n"
            f"cves:\n  - id: CVE-2026-7\n    status: [no-patch]\n{extra}"
            f"sources:\n  - url: {url}\n    publisher: Example\n    role: primary\n"
            "  - url: https://blog.example/unpatched-writeup\n    publisher: Blog\n    role: corroboration\n"
            "---\n\nBody.\n", encoding="utf-8")
    pages = rw.active_pages(datetime(2026, 12, 2, 4, 0, tzinfo=timezone.utc), 14)
    assert old_adv in pages and pages[old_adv] == ["2026-07-01/old-unpatched"], pages
    assert legacy_adv not in pages and "https://blog.example/unpatched-writeup" not in pages, pages
    # the October entry without a no-patch CVE stays outside the window
    assert "https://vendor.example/security/advisory/SA-2025-99" not in pages


DSA = "https://www.danfoss.com/en/service-and-support/danfoss-security-advisories/dsa-2026-12-01/"


def _danfoss_store() -> Path:
    """The two entries on DSA-2026-12-01 as the fire of 2026-12-23 met them:
    the October one active, the August one last moved on 11-26."""
    root = _store()
    _entry(root, "2026-10-13", "danfoss-ak-sm-supermarket-attack", "2026-12-20T04:00:00Z", [DSA])
    _entry(root, "2026-08-28", "claroty-danfoss-ak-sm-800a", "2026-11-26T04:00:00Z",
           [DSA.rstrip("/"), "https://www.danfoss.com/en/security-advisories/dsa-2025-08-01/"])
    return root


def test_a_changed_page_names_every_entry_that_cites_it_whatever_its_age():
    # 2026-12-23: the page named the fix 5.5.2, only the October entry was listed, and the
    # August one kept telling its reader that no released firmware closes the flaw
    _danfoss_store()
    october, august = "2026-10-13/danfoss-ak-sm-supermarket-attack", "2026-08-28/claroty-danfoss-ak-sm-800a"
    _check("2026-12-22T0400Z-intel", BASE, now="2026-12-22T04:00:00Z")
    read = []

    def fetcher(url):
        read.append(url)
        return BASE + "\nThis vulnerability has been fixed in software version 5.5.2.", None
    doc = rw.check("2026-12-23T0400Z-intel", datetime(2026, 12, 23, 4, 0, tzinfo=timezone.utc), workers=1,
                   fetcher=fetcher)
    assert [(c["url"], c["entries"]) for c in doc["changed"]] == [(DSA, [october, august])], doc["changed"]
    # the join reads nothing: neither the entry's own spelling of the URL nor its other advisory
    assert read == [DSA], read
    section = rw.render(doc)
    assert f"entries {october}, {august}" in section and "whatever its age" in section, section


def test_an_older_entry_adds_no_page_and_makes_none_hot():
    root = _danfoss_store()
    now = datetime(2026, 12, 24, 4, 0, tzinfo=timezone.utc)
    hot, joined = set(), {}
    pages, victim = rw.watched_pages(now, 14, hot, joined)
    assert set(pages) == {DSA} and not victim and hot == set(), (pages, victim, hot)
    assert joined == {DSA: ["2026-08-28/claroty-danfoss-ak-sm-800a"]}, joined
    # with the active entry gone the page leaves the watch: the join never starts one
    (root / "entries" / "2026-10-13" / "danfoss-ak-sm-supermarket-attack.md").unlink()
    assert rw.watched_pages(now, 14)[0] == {}
    # a fragment is another page on a single-page site (an NCSC hub post), never the same one
    hub = "https://security-hub.ncsc.admin.ch/#/posts/"
    _entry(root, "2026-12-22", "hub-new", "2026-12-22T04:00:00Z", [hub + "13396"])
    _entry(root, "2026-08-01", "hub-old", "2026-08-01T04:00:00Z", [hub + "12820"])
    assert rw.watched_pages(now, 14)[0] == {hub + "13396": ["2026-12-22/hub-new"]}


def test_an_older_entrys_quiet_correction_hides_no_dated_revision():
    # `last_moved` counts a correction without a change line, entry activity does not: an entry that
    # is only joined may have moved after the page's stated date while the active one did not
    root = _danfoss_store()
    old = root / "entries" / "2026-08-28" / "claroty-danfoss-ak-sm-800a.md"
    old.write_text(old.read_text().replace(
        "sources:\n", "updates:\n  - at: 2026-12-22T04:00:00Z\n    run_id: 2026-12-22T0400Z-intel\n"
        "    type: correction\n    summary: A date.\n    fields: [body]\nsources:\n", 1))
    october = root / "entries" / "2026-10-13" / "danfoss-ak-sm-supermarket-attack.md"
    october.write_text(october.read_text().replace("2026-12-20T04", "2026-12-19T04"))
    text = BASE.replace("---\n", "---\ndate_modified: 2026-12-21\n", 1)
    doc = rw.check("2026-12-23T0400Z-intel", datetime(2026, 12, 23, 4, 0, tzinfo=timezone.utc), workers=1,
                   fetcher=lambda u: (text, None))
    assert [(d["stated"], len(d["entries"])) for d in doc["dated"]] == [("2026-12-21", 2)], doc["dated"]


def test_cisa_ics_advisories_are_read_through_their_csaf_record():
    url = "https://www.cisa.gov/news-events/ics-advisories/icsa-26-190-01"
    assert rw.watched(url)
    assert rw._twin(url) == ("ICSA-26-190-01", ["cisa", "csaf"])
    assert not rw.watched("https://www.cisa.gov/news-events/news/some-story")


def test_json_records_diff_field_by_field():
    a = json.dumps({"cveNumber": "CVE-2026-1", "exploited": "Exploitation Less Likely",
                    "notes": ["x" * 40] * 20, "revisions": [{"v": "1.0"}]})
    b = json.dumps({"cveNumber": "CVE-2026-1", "exploited": "Exploitation Detected",
                    "notes": ["x" * 40] * 20, "revisions": [{"v": "1.0"}, {"v": "1.1"}]})
    prior = rw.fingerprint(a, "2026-12-01T04:00:00Z")
    d = rw.diff(prior, b)
    assert '"exploited": "Exploitation Detected",' in d["added"], d["added"]
    assert len(d["added"]) <= 4, d["added"]


def test_a_capped_prior_never_claims_unhashed_lines_as_added():
    lines = [f"line {i}" for i in range(rw.MAX_LINES + 50)]
    prior = rw.fingerprint("\n".join(lines), "2026-12-01T04:00:00Z")
    assert prior["capped"]
    d = rw.diff(prior, "\n".join(lines))
    assert d["added"] == [], d["added"][:3]


def test_phase6_snapshot_reads_the_runs_cached_bodies():
    root = _store()
    _check("2026-12-01T0400Z-intel", BASE)
    cache = root / "work" / "2026-12-02T0400Z-intel" / "quote-bodies"
    cache.mkdir(parents=True)
    body = cache / "x.extract.txt"
    body.write_text(f"<!-- {ADV} -->\n" + BASE + "\nFixed in 5.4.2.", encoding="utf-8")

    class FS:
        @staticmethod
        def body_cache_path(url, mode, run_id=None):
            return body if (url, mode) == (ADV, "extract") else cache / "missing.txt"

    sys.modules["fetch_source"] = FS
    try:
        res = rw.snapshot("2026-12-02T0400Z-intel", datetime(2026, 12, 2, 6, 0, tzinfo=timezone.utc))
    finally:
        del sys.modules["fetch_source"]
    assert res["written"] == 1, res
    doc = _check("2026-12-03T0400Z-intel", BASE + "\nFixed in 5.4.2.")
    assert not doc["changed"], "the fire's own read is the baseline for the next fire"


def test_the_dates_in_text_block_is_no_revision():
    old = '---\ntitle: "Advisory"\ndate_guess: "2024-04-08"  # inferred\nfetched: "2026-12-01"\n---\n' + "Fixed in 4.2.2. " * 40
    new = ('---\ntitle: "Advisory"\ndate_guess: "2024-04-08"  # inferred, the metadata states no date\n'
           'dates_in_text:  # printed in the page\'s visible text\n'
           '  - "2026-12-02: Date de la première version › 02 décembre 2026"\n'
           'fetched: "2026-12-03"\n---\n' + "Fixed in 4.2.2. " * 40)
    prior = rw.fingerprint(old, "2026-12-01T00:00Z")
    assert rw.fingerprint(new, "2026-12-03T00:00Z")["sha"] == prior["sha"]
    assert rw.diff(prior, new)["added"] == [], rw.diff(prior, new)


def test_session_guids_are_scrubbed_and_old_snapshots_diff_the_old_way():
    nav = "* [Austria](javascript:Select('AT','/kb/1', '{g}');)"
    a = BASE + "\n" + nav.format(g="cc9f059b-9419-4b68-ac64-22fc70c87aa3")
    b = BASE + "\n" + nav.format(g="0d1e2f3a-4b5c-4d6e-8f70-112233445566")
    assert rw.normalise(a) == rw.normalise(b), "a per-session GUID is no revision"
    assert rw.normalise(a, 1) != rw.normalise(b, 1), "norm 1 keeps the pre-v4.52 scrubbing"
    # A pre-v4.52 snapshot (no `norm`) of the same page: diffed with its own
    # scrubbing, so the upgrade alone never reports the page as changed.
    old = rw.fingerprint(a, "2026-12-01T04:00:00Z")
    old.pop("norm")
    old["lines"] = " ".join(rw.line_hash(x) for x in rw.normalise(a, 1))
    old["sha"] = rw.fingerprint_sha(a, 1)
    d = rw.diff(old, a)
    assert d["added"] == [] and d["removed"] == 0, d
    # The first read after the upgrade, with fresh GUIDs, reports nothing
    # either, while a real added line still shows.
    d = rw.diff(old, b)
    assert d["added"] == [] and d["removed"] == 0, d
    d = rw.diff(old, b + "\nFixed in 5.4.2.")
    assert d["added"] == ["Fixed in 5.4.2."] and d["removed"] == 0, d
    assert rw.fingerprint(a, "2026-12-02T04:00:00Z")["norm"] == rw.NORM


def test_a_github_advisory_without_its_api_record_is_partial_not_revised():
    root = _store()
    gh = "https://github.com/acme/widget/security/advisories/GHSA-abcd-efgh-jkmp"
    _entry(root, "2026-11-29", "widget-lib-bug", "2026-11-30T04:00:00Z", [gh])
    record = "\n".join([rw.GH_RECORD, "", "- Severity: High", "- CVE ID: CVE-2026-1111",
                        "- Package: npm widget · affected < 2.1.0 · patched 2.1.0"])
    head, sep, rest = BASE.partition("---\n# ")
    full = head + sep.replace("# ", "") + record + "\n\n# " + rest
    when = lambda s: datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

    def run(run_id, gh_text, now):
        return rw.check(run_id, when(now), days=14, workers=1,
                        fetcher=lambda u: ((gh_text if u == gh else BASE), None))
    # A page the API never answers for (a repository the session's GitHub
    # proxy refuses) is seeded and compared prose with prose.
    doc = run("2026-12-01T0400Z-intel", BASE, "2026-12-02T04:00:00Z")
    assert gh in doc["seeded"] and not doc["partial"], doc
    doc = run("2026-12-02T0400Z-intel", BASE + "\nExploitation has been observed.", "2026-12-02T05:00:00Z")
    assert [c["url"] for c in doc["changed"]] == [gh], "a prose-only page still shows its revisions"
    # Its first full read completes the snapshot silently, never "+10 lines".
    doc = run("2026-12-03T0400Z-intel", full, "2026-12-03T05:00:00Z")
    assert gh in doc["seeded"] and not doc["changed"], doc
    # A later read without the record (the API's limit answer) is partial:
    # not compared, the full snapshot stands, and the next full read is quiet.
    doc = run("2026-12-04T0400Z-intel", BASE, "2026-12-04T05:00:00Z")
    assert doc["partial"] == [gh] and not doc["changed"] and not doc["unreadable"], doc
    assert "1 partial" in rw.render(doc) and "Nothing to open" in rw.render(doc)
    doc = run("2026-12-05T0400Z-intel", full, "2026-12-05T05:00:00Z")
    assert not doc["changed"] and gh not in doc["seeded"] and not doc["partial"], doc
    # A real change in the record is still a revision.
    doc = run("2026-12-06T0400Z-intel", full.replace("patched 2.1.0", "patched 2.1.1"), "2026-12-06T05:00:00Z")
    assert [c["url"] for c in doc["changed"]] == [gh], doc
    assert rw.partial(ADV, BASE, rw.fingerprint(full, "2026-12-01T00:00:00Z")) is None, \
        "only GitHub advisories carry the API record"


def test_ncsc_hub_posts_are_watched_through_their_api_record():
    root = _store()
    csh = "https://security-hub.ncsc.admin.ch/#/posts/13093"
    _entry(root, "2026-11-30", "cisco-expressway", "2026-11-30T04:00:00Z", [csh])
    assert csh in rw.active_pages(datetime(2026, 12, 2, 4, 0, tzinfo=timezone.utc), 14), "a hub post is living"
    assert rw.read_url(csh) == "https://security-hub.ncsc.admin.ch/api/v1/posts/13093/details"
    body = "\n".join(["##### SEVERITY AND IMPACT:", "- **Current exploitation status**: UNKNOWN"]
                     + [f"- Affected line {i}" for i in range(40)])
    rec = lambda b, hist: json.dumps({"id": 13093, "title": "Cisco", "content": b, "history": hist})
    one = [{"timestamp": "2026-10-22T12:53:01Z", "type": "Published"}]
    old = rec(body, one)
    new = rec(body.replace("UNKNOWN", "Actively Exploited"), one + [{"timestamp": "2026-11-23T08:00:00Z",
                                                                      "type": "Updated"}])
    d = rw.diff(rw.fingerprint(old, "2026-12-01T04:00:00Z"), new)
    assert "- **Current exploitation status**: Actively Exploited" in d["added"], d["added"]
    assert d["removed"] >= 1, d
    assert len(d["added"]) <= 6, ("the revised line shows as itself, not the body rewritten", d["added"])
    # a norm-2 snapshot of the same record diffs the old way: no change by itself
    two = rw.fingerprint(old, "2026-12-01T04:00:00Z")
    two["lines"] = " ".join(dict.fromkeys(rw.line_hash(x) for x in rw.normalise(old, 2)))
    two["norm"], two["sha"] = 2, rw.fingerprint_sha(old, 2)
    assert rw.diff(two, old)["added"] == [] and rw.diff(two, old)["removed"] == 0


def test_a_publisher_revision_note_on_affected_products_is_marked_for_checking():
    # 2026-12-06 audit: the 2026-12-04 fire called two Cisco revision rows churn
    assert rw.REVNOTE.search("1.9 Changed UCS Director from affected to not affected. Added Intersight. "
                             "Updated fixed release information. Affected Products Interim 2026-DEC-03")
    assert rw.REVNOTE.search("1.16 Updated NX-OS Software fixed release dates. Affected Products Final")
    assert not rw.REVNOTE.search("Updated the page footer and navigation links")
    doc = {"pages": 1, "unchanged": 0, "changed": [{
        "url": ADV, "entries": ["2026-11-28/widget-server-rce"], "since": "2026-12-01T0400Z-intel",
        "since_at": "2026-12-01T04:00:00Z", "added_count": 2, "removed_count": 0, "signal": True,
        "added": ["1.9 Changed Widget Director from affected to not affected.", "Copyright 2026"]}]}
    text = rw.render(doc)
    assert "  ! 1.9 Changed Widget Director" in text and "  + Copyright 2026" in text
    assert "never churn" in text


def test_an_euvd_epss_move_is_no_revision_but_an_exploitation_date_is():
    head = "Assigner: GitHub_M. Published Nov 30, 2026, 10:25:25 PM.\n"
    a = head + "EPSS: 10.79. Exploited since Dec 10, 2026, 12:00:00 AM.\n"
    b = head + "EPSS: 12.46. Exploited since Dec 10, 2026, 12:00:00 AM.\n"
    c = head + "EPSS: 12.46. Exploited since Dec 11, 2026, 12:00:00 AM.\n"
    fa = rw.fingerprint(a, "2026-12-12T04:00:00Z")
    assert fa["sha"] == rw.fingerprint(b, "2026-12-13T04:00:00Z")["sha"]
    assert not rw.diff(fa, b)["added"]
    assert rw.diff(fa, c)["added"], rw.diff(fa, c)


def test_a_form_token_is_no_revision():
    # 2026-12-27 audit: Evidian's advisory and Ivanti's status page, read as markup
    a = ('<meta name="csrf-token" content="Pd9Lm75H">\n<meta name="issued" content="1798381122">\n'
         '<form id="s" method="post"><input type="hidden" name="authenticity_token" value="8ZwtL5"></form>\nHotfix 3 is out.\n')
    b = a.replace("Pd9Lm75H", "Zz1").replace("1798381122", "1798385640").replace("8ZwtL5", "mF4pq")
    fa = rw.fingerprint(a, "2026-12-26T04:00:00Z")
    assert fa["norm"] == rw.NORM >= 7
    assert fa["sha"] == rw.fingerprint(b, "2026-12-27T04:00:00Z")["sha"] and not rw.diff(fa, b)["added"]
    assert rw.diff(fa, b.replace("Hotfix 3", "Hotfix 4"))["added"] == ["Hotfix 4 is out."]
    # an older snapshot is compared the way it was hashed
    assert rw.fingerprint_sha(a, 6) != rw.fingerprint_sha(b, 6)


def test_an_euvd_updated_stamp_alone_is_no_revision():
    # 2026-12-20 audit: EUVD-2026-141864 was listed as revised on the 12-18 and
    # 12-19 fires with only its record head's "updated" stamp moved.
    a = ("Assigner: Ping Identity. Published Dec 2, 2026, 8:46:50 PM, updated Dec 17, 2026, 8:13:22 PM.\n"
         "Exploited since Dec 16, 2026, 12:00:00 AM.\n")
    b = a.replace("Dec 17, 2026, 8:13:22 PM", "Dec 18, 2026, 4:55:21 AM")
    c = b.replace("Dec 16, 2026", "Dec 15, 2026")
    fa = rw.fingerprint(a, "2026-12-18T04:00:00Z")
    assert fa["norm"] == rw.NORM >= 6
    assert fa["sha"] == rw.fingerprint(b, "2026-12-19T04:00:00Z")["sha"]
    assert not rw.diff(fa, b)["added"]
    assert rw.diff(fa, c)["added"], rw.diff(fa, c)
    # only the record head's stamp: a vendor page's "updated" line still compares
    assert rw.normalise("Advisory updated Dec 17, 2026, 8:13:22 PM") != rw.normalise("Advisory updated Dec 18, 2026, 8:13:22 PM")


def test_a_revision_older_than_the_first_snapshot_is_led_by_its_stated_date():
    # 2026-12-13 audit: Danfoss DSA-2026-12-02 was revised on 2026-11-30 with
    # the exploitation; the page entered the watch on 2026-12-06, after the
    # revision, so no comparison could show it. Its update log named the date.
    root = _store()
    logged = BASE.replace('fetched: "2026-12-01"', 'fetched: "2026-12-01"\ndates_in_text:\n'
                          '  - "2026-11-29: Update log › 29 November, 2026: Update › 20 November, 2026: Publication"\n'
                          '  - "2026-11-20: 20 November, 2026: Publication"')
    assert rw.stated_update(logged) == "2026-11-29"
    assert rw.stated_update(BASE) == "" and rw.stated_update(logged.replace("Update", "Note")) == ""
    assert rw.stated_update('---\ndate_modified: "2026-11-27"\n---\nBody') == "2026-11-27"
    doc = _check("2026-12-01T0400Z-intel", logged)
    assert doc["seeded"] == [ADV], doc
    assert doc["dated"] == [{"url": ADV, "entries": ["2026-11-28/widget-server-rce"],
                             "stated": "2026-11-29", "moved": "2026-11-28"}], doc["dated"]
    text = rw.render(doc)
    assert "Dated after its entry last moved" in text and "the page says 2026-11-29" in text
    assert "Nothing to triage here" not in text
    assert "1 dated after their entry" in rw.summary_line(doc)
    snap = json.loads((root / "work" / "2026-12-01T0400Z-intel" / "advisory-watch.json").read_text())
    assert snap["pages"][ADV]["shown"] == "2026-11-29"
    # Phase 6 re-writes the first-read page's row from the cache and keeps the date
    cache = root / "work" / "2026-12-01T0400Z-intel" / "quote-bodies"
    cache.mkdir(parents=True)
    body = cache / "x.extract.txt"
    body.write_text(f"<!-- {ADV} -->\n" + logged, encoding="utf-8")

    class FS:
        @staticmethod
        def body_cache_path(url, mode, run_id=None):
            return body if (url, mode) == (ADV, "extract") else cache / "missing.txt"

    sys.modules["fetch_source"] = FS
    try:
        assert rw.snapshot("2026-12-01T0400Z-intel", datetime(2026, 12, 1, 6, 0, tzinfo=timezone.utc))["written"] == 1
    finally:
        del sys.modules["fetch_source"]
    snap = json.loads((root / "work" / "2026-12-01T0400Z-intel" / "advisory-watch.json").read_text())
    assert snap["pages"][ADV]["shown"] == "2026-11-29", snap
    # shown once: the next fire reads the same log quietly
    doc = _check("2026-12-02T0400Z-intel", logged)
    assert not doc["dated"] and not doc["changed"], doc
    # an update the entry already followed leads nothing
    assert rw.dated_after(ADV, logged, ["e"], None, moved=lambda e: "2026-11-29T05:00:00Z") is None
    assert rw.dated_after(ADV, logged, ["e"], {"shown": "2026-11-29"}, moved=lambda e: "2026-11-01") is None


def test_a_dated_revision_note_ranks_first_and_is_marked():
    # 2026-12-14 fire: Unit 42's "Updated Dec. 13 ... to add ..." footer sat
    # among the 37 added lines the slice left out
    note = ("Updated Dec. 13, 2026 at 2:20 PT to add additional details on attacks observed "
            "against our unpatched honeypot Exchange Server.")
    added = [f"Cluster {i}: the attacker ran a miner and a web shell on the host." for i in range(12)] + [note]
    assert rw.rank(added)[0] == note
    assert rw.revision_note(note) and rw.marked(note)
    for stamp in ("Updated 14 Dec 2026", "Last updated: December 13, 2026", "Aktualisiert am 13.12.2026"):
        assert rw.DATED_NOTE.search(stamp) and not rw.revision_note(stamp), stamp
    assert not rw.marked("Between Dec. 12 and 13, 2026, we observed four additional clusters")
    doc = {"pages": 1, "unchanged": 0, "changed": [{
        "url": ADV, "entries": ["2026-11-28/widget-server-rce"], "since": "2026-12-01T0400Z-intel",
        "since_at": "2026-12-01T04:00:00Z", "added_count": 13, "removed_count": 0, "signal": True,
        "added": rw.rank(added)[:rw.SHOWN_LINES]}]}
    text = rw.render(doc)
    assert "  ! Updated Dec. 13, 2026" in text and "names that revision and its date" in text


def test_a_fixed_build_row_worded_as_an_upgrade_is_a_signal_line():
    # v4.148: Synology's revision added "Upgrade to <build> or above" rows with
    # no signal word, and the slice tagged the page "no signal words"
    row = "| DSM 7.2.2 | Critical | Upgrade to 7.2.2-72806-11 or above. |"
    assert rw.SIGNAL.search(row), row
    assert rw.SIGNAL.search("Update to version 4.4.6.4 or later")
    assert not rw.SIGNAL.search("| DSM 7.2.2 | Critical | Synology |")


OLD = "https://vendor.example/security/advisory/SA-2026-77"


def _run_record(tmp: Path, run_id: str) -> None:
    d = tmp / "runs" / run_id[:10]
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{run_id}.md").write_text(f'---\nstarted: "{run_id[:13]}:{run_id[13:15]}:00Z"\n---\n', encoding="utf-8")


def _reads(run_id: str, now: str, fail: set = frozenset()):
    """(doc, urls the check read) at `now`."""
    got: list = []
    when = datetime.strptime(now, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

    def fetcher(u):
        got.append(u)
        return (None, "HTTP 503") if u in fail else (BASE, None)
    return rw.check(run_id, when, days=14, workers=1, fetcher=fetcher), sorted(got)


def test_a_page_read_today_rests_until_it_is_a_day_old():
    # four fires on 2026-12-02 read about 100 pages each; the watch holds 380
    # now, and every fire read every one of them again
    tmp = _store()
    _entry(tmp, "2026-11-25", "quiet-story", "2026-11-26T04:00:00Z", [OLD])
    _, first = _reads("2026-12-02T0400Z-intel", "2026-12-02T04:00:00Z")
    assert first == [ADV, OLD]
    doc, second = _reads("2026-12-02T1000Z-intel", "2026-12-02T10:00:00Z")
    # ADV backs a high entry that moved two days ago: every fire reads it
    assert second == [ADV] and doc["rested"] == 1 and doc["pages"] == 1, doc
    text = rw.render(doc)
    assert "0 changed of 2 watched" in text and "1 left out: a fire read them in the last 20 h" in text, text
    assert "1 left out as read" in rw.summary_line(doc)
    # an audit checks the fires, so it reads everything and rests nothing
    doc, audit = _reads("2026-12-02T1400Z-audit", "2026-12-02T14:00:00Z")
    assert audit == [ADV, OLD] and doc["rested"] == 0
    _, third = _reads("2026-12-02T1600Z-intel", "2026-12-02T16:00:00Z")
    assert third == [ADV], "the audit's read moves no fire's clock"
    _, next_day = _reads("2026-12-03T0355Z-intel", "2026-12-03T03:55:00Z")
    assert next_day == [ADV, OLD], "a daily fire reads every page"


def test_a_failed_read_does_not_rest():
    tmp = _store()
    _entry(tmp, "2026-11-25", "quiet-story", "2026-11-26T04:00:00Z", [OLD])
    _reads("2026-12-02T0400Z-intel", "2026-12-02T04:00:00Z", fail={OLD})
    doc, second = _reads("2026-12-02T1000Z-intel", "2026-12-02T10:00:00Z")
    assert OLD in second and doc["rested"] == 0


def test_a_pause_drops_no_page_out_of_the_watch():
    tmp = _store()
    _run_record(tmp, "2026-12-13T0400Z-intel")
    late = datetime(2026, 12, 16, 4, 0, tzinfo=timezone.utc)
    # ADV's entry moved on 11-30: watched on 12-13, 16 days old on 12-16
    assert list(rw.active_pages(late, 14)) == [ADV]
    doc, got = _reads("2026-12-16T0400Z-intel", "2026-12-16T04:00:00Z")
    assert got == [ADV] and doc["days"] == 16, doc["days"]


def test_an_unfollowed_victim_is_asked_once_a_day():
    tmp = _store()
    saved, rw.unfollowed_incidents = rw.unfollowed_incidents, lambda now, hours=72: [{"entry": "e", "victim": "v", "hours": hours}]
    try:
        doc, _ = _reads("2026-12-02T0400Z-intel", "2026-12-02T04:00:00Z")
        assert [u["entry"] for u in doc["unfollowed"]] == ["e"]
        doc, _ = _reads("2026-12-02T1000Z-intel", "2026-12-02T10:00:00Z")
        assert doc["unfollowed"] == []
        _run_record(tmp, "2026-12-02T1000Z-intel")
        doc, _ = _reads("2026-12-05T1000Z-intel", "2026-12-05T10:00:00Z")
        assert doc["unfollowed"][0]["hours"] == 120, "three days, and the two the pause added"
    finally:
        rw.unfollowed_incidents = saved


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

#!/usr/bin/env python3
"""Stdlib-only offline self-test for the page checks of `tools/check_run.py`.

    python3 tools/test_check_run.py

`quote-literal` and `citation-cve` compare an entry's quotes and CVE ids with
the cited page as `_page_text` normalises it. Each case below is a false
positive an audit hit on a real page; the cases make no network call (the
`citation-cve` case stubs the bridge subprocess and the cache directory).
The `entry-shape` case stubs the committed copy of an entry this fire updated.
"""
from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _load():
    spec = importlib.util.spec_from_file_location("check_run_under_test", _HERE / "check_run.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cr = _load()
sys.path.insert(0, str(_HERE))
import suite_profile  # noqa: E402

suite_profile.fixed_rules()
sk = cr._quote_skeleton


def test_slug_defects_are_named():
    title = "pCloud Pass intrusion: attackers gained access to an encrypted vault copy"
    assert "inside a word" in cr._slug_defect("2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte", title)
    assert "stopword 'the'" in cr._slug_defect("2026-12-02/shibboleth-sp-critical-flaw-in-the", "Shibboleth SP critical flaw in the ECP endpoint")
    assert cr._slug_defect("2026-12-02/pcloud-pass-intrusion-attackers-gained-access", title) is None
    assert cr._slug_defect("2026-12-02/example-flaw-2", "Example flaw") is None
    # a title revised after the path was chosen is not a defect
    assert cr._slug_defect("2026-12-02/acme-gateway-flaw", "Acme Gateway: pre-auth RCE") is None


def test_retro_required_from_v430_after_the_verifier_loop():
    root = Path(tempfile.mkdtemp())
    run_id = "2026-12-03T0355Z-intel"
    try:
        def gate(run, pre_verify=False):
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            cr.check_retro(run, run_id, root, pre_verify=pre_verify)
            return list(cr.FAILS), list(cr.WARNS)
        old = {"kind": "intel", "prompt_version": "v4.29"}
        assert gate(old) == ([], [])
        new = {"kind": "intel", "prompt_version": "v4.30"}
        assert gate(new, pre_verify=True) == ([], [])
        fails, _ = gate(new)
        assert fails and "missing" in fails[0], fails
        path = root / "retros" / "2026-12-03" / f"{run_id}.md"
        path.parent.mkdir(parents=True)
        path.write_text("---\nretro_of: " + run_id + "\nrun_kind: intel\nprompt_version: v4.30\n"
                        "written_at: 2026-12-03T05:00:00Z\nfacts: {}\nsuggestions: []\n---\n\n"
                        "## What went well\n\nTODO\n", encoding="utf-8")
        fails, _ = gate(new)
        assert any("unanswered" in f for f in fails) and any("missing" in f for f in fails), fails
        assert gate({"kind": "triage", "prompt_version": "v4.30"}) == ([], [])
    finally:
        shutil.rmtree(root)
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_dedup_skips_a_product_only_overlap_between_distinct_cves():
    # v4.154 (2026-12-25 retro R3): a shared Debian product made the fire link
    # an unrelated kernel flaw as "Builds on"; an actor overlap still warns
    reg = {"product:debian": {"kind": "product"}, "actor:x": {"kind": "actor"}}
    run = {"run_id": "2026-12-25T0355Z-intel", "date": "2026-12-25"}

    def entry(i, cves, ents, refs=()):
        return {"id": f"2026-12-2{i}/e{i}", "date": f"2026-12-2{i}", "cves": [{"id": c} for c in cves],
                "entities": list(ents), "references": list(refs)}
    old = entry(4, ["CVE-2026-1"], ["product:debian", "actor:x"])
    cases = [(entry(5, ["CVE-2026-2"], ["product:debian"]), 0),
             (entry(5, [], ["product:debian"]), 1),             # no CVE of its own: still asks
             (entry(5, ["CVE-2026-2"], ["actor:x"]), 1)]
    for new, want in cases:
        cr.WARNS.clear()
        cr.check_dedup(run, [new], [old, new], reg)
        got = [w for w in cr.WARNS if w.startswith("dedup")]
        assert len(got) == want, (new, got)
    cr.WARNS.clear()


def test_extract_keeps_literal_angle_brackets():
    # 2026-10-18 audit: an AhnLab quote with "<FIRST 4 digits of UUID>" failed
    # because trafilatura's markdown went through the HTML tag stripper.
    md = "The mutex is named Global\\<FIRST 4 digits of UUID> and created at start."
    assert sk("named Global\\<FIRST 4 digits of UUID> and") in sk(cr._page_text(md, "extract"))


def test_html_still_strips_tags_and_keeps_description_meta():
    page = ('<html><head><meta property="og:description" content="Patch CVE-2026-1234 now &amp; '
            'restart."></head><body><p>Shell <b>only</b></p></body></html>')
    text = cr._page_text(page, "html")
    assert "<b>" not in text and "Shell only" in text
    assert "Patch CVE-2026-1234 now & restart." in text


def test_opens_in_new_window_label_removed():
    page = "<p>A malicious <a href='x'>Artifactory(opens in a new window)</a> plugin was found.</p>"
    assert sk("Artifactory plugin was found") in sk(cr._page_text(page, "html"))
    md = "the [Artifactory (opens in a new tab)](https://example.org) plugin was found"
    assert sk("the Artifactory plugin was found") in sk(cr._page_text(md, "extract"))


def test_cache_header_is_not_page_text():
    raw = "<!-- https://example.org/advisories/CVE-2026-55555 -->\nAn advisory with no id in it."
    for mode in ("extract", "html"):
        assert "cve202655555" not in sk(cr._page_text(raw, mode)), mode


def test_pdf_without_text_is_unreadable():
    image_only = {"content_streams": 0, "chars": 0, "text": "",
                  "notes": "decode: none; no text objects found — this is very likely a scanned "
                           "or image-only PDF"}
    stray = {"content_streams": 2, "chars": 7, "text": "x 1 ? z",
             "notes": "decode: simple; suspiciously little text for a document with text objects"}
    good = {"content_streams": 5, "chars": 900, "text": "CVE-2026-4242 is exploited " * 30,
            "notes": "decode: simple"}
    assert cr._page_text(json.dumps(image_only), "pdf") is None
    assert cr._page_text("<!-- https://e.org/r.pdf -->\n" + json.dumps(stray), "pdf") is None
    assert "cve20264242" in sk(cr._page_text(json.dumps(good), "pdf"))
    assert cr._page_text(json.dumps(good)[:80], "pdf") is None, "a copy cut short is no page text"


def test_bot_challenge_page_is_unreadable():
    # drupal.org answers the container with this wall: its CSS and script text
    # clear the size floor, and both transports return the raw HTML.
    wall = ("<!doctype html>\n<html lang=\"en\"><head>\n<title>Client Challenge</title>\n"
            "<style>#loading-error { font-size: 16px; display: none; }</style></head><body>"
            "<noscript>JavaScript is disabled in your browser.</noscript>"
            "<script>function loadScript(src) { return new Promise(() => {}); }</script>"
            + "<div>A required part of this site couldn't load.</div>" * 20 + "</body></html>")
    for mode in ("html", "extract"):
        assert cr._page_text("<!-- https://www.drupal.org/sa-core-2026-014 -->\n" + wall, mode) is None, mode
    anubis = "<html><head><title>Making sure you&#39;re not a bot!</title></head><body>x</body></html>"
    assert cr._page_text(anubis, "html") is None
    # trafilatura's rendering of the same wall: the site's name in the head, the
    # wall's heading in the text (lore.kernel.org, 2026-12-06).
    anubis_md = ("<!-- https://lore.kernel.org/x/ -->\n---\ntitle: LF git repositories\n---\n"
                 "# Making sure you're not a bot!\n\nLoading...\n\n" + "This is a measure against bots. " * 30)
    assert cr._page_text(anubis_md, "extract") is None
    anubis_reader = ("Title: LF git repositories\n\nURL Source: https://lore.kernel.org/x/\n\n"
                     "Markdown Content:\nLoading...\n\n" + "This is a measure against bots. " * 20
                     + "\n\nPlease note that Anubis requires the use of modern JavaScript features.\n")
    assert cr._page_text(anubis_reader, "jina") is None
    assert cr._page_text("---\ntitle: x\n---\n# Making sure your patch applies\n\n" + "text " * 200,
                         "extract") is not None
    article = "<html><head><title>Drupal core - Critical - SA-CORE-2026-014</title></head><body>" \
              "<p>Field UI allows remote code execution.</p></body></html>"
    assert "fielduiallowsremotecodeexecution" in sk(cr._page_text(article, "html"))


def test_empty_single_page_app_shell_is_unreadable():
    # security-advisory.acronis.com serves this Vue shell on every transport but
    # the reader; the page checks must treat it as unreadable, never as a page
    # that lacks the quoted passage (2026-12-04, SEC-12645).
    shell = ("<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\">"
             "<title>Acronis Advisory Database - Acronis</title></head><body><noscript>"
             "<strong>Please enable JavaScript to continue.</strong></noscript>"
             "<div id=\"app\"></div></body></html>")
    for mode in ("html", "extract"):
        assert cr._page_text("<!-- https://security-advisory.acronis.com/advisories/SEC-12645 -->\n" + shell, mode) is None, mode
    page = "<html><body><noscript>Enable JavaScript.</noscript><div id=\"app\"><p>High severity issue</p></div></body></html>"
    assert "highseverityissue" in sk(cr._page_text(page, "html"))


def test_reader_copy_is_page_checked():
    # A page only the reader renders (an empty single-page-app shell to
    # every direct transport) is checked against the reader's cached markdown.
    # Its `URL Source:` line and the `Links/Buttons:` index are not page text.
    import hashlib
    url = "https://security-advisory.acronis.com/advisories/SEC-12645"
    reader = ("Title: SEC-12645 Acronis Backup plugin\n\nURL Source: " + url + "?CVE-2026-11111\n\n"
              "Published Time: 2026-12-02\n\nMarkdown Content:\n"
              + "The [Acronis Backup plugin](https://example.org/x) for cPanel lets a remote user run commands. " * 12
              + "\nLinks/Buttons:\n- [CVE-2026-22222](https://example.org/cve)\n")
    text = cr._page_text("<!-- " + url + " -->\n" + reader, "jina")
    assert sk("backup plugin for cpanel lets a remote user") in sk(text), text[:200]
    assert "2026-11111" not in text and "2026-22222" not in text and "2026-12-02" in text
    assert cr._page_text(reader, "url") == text, "a reader body cached under url reads the same"
    tmp = Path(tempfile.mkdtemp(prefix="check-run-test-"))
    saved = (cr.WORK_DIR, cr._CACHE_ONLY)
    try:
        cr.WORK_DIR, cr._CACHE_ONLY = tmp, True
        key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
        cache = tmp / "2026-12-04T0355Z-intel" / "quote-bodies"
        cache.mkdir(parents=True)
        (cache / f"{key}.extract.txt").write_text(
            f"<!-- {url} -->\n<html><body><noscript><strong>Please enable JavaScript to continue."
            "</strong></noscript><div id=\"app\"></div></body></html>", encoding="utf-8")
        (cache / f"{key}.jina.txt").write_text(f"<!-- {url} -->\n" + reader, encoding="utf-8")
        skel = cr._page_skeletons([url], "2026-12-04T0355Z-intel")[url]
        assert len(skel) == 1 and sk("lets a remote user run commands") in skel[0], skel
        texts = cr._cached_page_texts(url, "2026-12-04T0355Z-intel")
        assert any("for cpanel lets a remote user" in t for t in texts), texts
        assert not cr._cached_text_names_cve(url, "2026-12-04T0355Z-intel", "CVE-2026-11111")
    finally:
        cr.WORK_DIR, cr._CACHE_ONLY = saved
        shutil.rmtree(tmp, ignore_errors=True)


def test_a_structured_read_of_a_browser_only_page_is_page_checked():
    # `extract` reads a BSI WID portal page through its CSAF document, so
    # the cached extract body is compared instead of skipping the page.
    import hashlib
    url = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4427"
    body = ("# Atlassian Confluence: Schwachstelle ermöglicht Codeausführung (WID-SEC-W-2026-4427)\n"
            "published 2026-11-11 · current release 2026-11-14 · version 3\n\n## Angriff\n"
            + "Ein entfernter, anonymer Angreifer kann eine Schwachstelle in Atlassian Confluence ausnutzen. " * 10
            + "\n\n## Vulnerabilities\n- CVE-2026-90436 · CVSS 9.8\n")
    tmp = Path(tempfile.mkdtemp(prefix="check-run-test-"))
    saved = (cr.WORK_DIR, cr._CACHE_ONLY)
    try:
        cr.WORK_DIR, cr._CACHE_ONLY = tmp, True
        key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
        cache = tmp / "2026-12-05T0355Z-intel" / "quote-bodies"
        cache.mkdir(parents=True)
        (cache / f"{key}.extract.txt").write_text(f"<!-- {url} -->\n{body}", encoding="utf-8")
        skel = cr._page_skeletons([url], "2026-12-05T0355Z-intel")[url]
        assert len(skel) == 1 and sk("anonymer Angreifer kann eine Schwachstelle") in skel[0], skel
        other = "https://wid.cert-bund.de/portal/wid/kurzinformationen"
        okey = hashlib.sha1(other.encode("utf-8")).hexdigest()[:16]
        (cache / f"{okey}.extract.txt").write_text(f"<!-- {other} -->\n{body}", encoding="utf-8")
        assert cr._page_skeletons([other], "2026-12-05T0355Z-intel")[other] == [], \
            "a portal page with no API record is still left to the verifier"
    finally:
        cr.WORK_DIR, cr._CACHE_ONLY = saved
        shutil.rmtree(tmp, ignore_errors=True)


def test_citation_cve_counts_image_only_pdf_as_unreadable():
    tmp = Path(tempfile.mkdtemp(prefix="check-run-test-"))
    saved = (cr.WORK_DIR, subprocess.run, cr.warn, cr.ok)
    warns, oks = [], []
    # Image bytes decoded as text (ANSSI's report before the 10-18 reader fix)
    # clear the size floor, so only the reader's own verdict can mark them.
    junk = "JFIF Exif MM 0 ICC_PROFILE lcms mntrRGB XYZ acsp " * 40
    image_only = json.dumps({"content_streams": 0, "chars": len(junk), "text": junk,
                             "notes": "no text objects found"})

    class Done:
        returncode, stdout, stderr = 0, image_only, ""

    try:
        cr.WORK_DIR = tmp
        cr.subprocess.run = lambda *a, **k: Done()
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = lambda label, detail="": oks.append((label, detail))
        entry = {"id": "2026-10-01/example", "updates": [],
                 "body": "ANSSI ties the campaign to CVE-2026-77777 "
                         "([ANSSI, 2026-09-30](https://cert.ssi.gouv.fr/uploads/report.pdf))."}
        cr.check_citation_cves([entry], "2026-10-21T0000Z-audit", skip=False)
        assert not [w for w in warns if w[0] == "citation-cve"], warns
        assert any("not machine-checkable" in d for lbl, d in oks if lbl == "citation-cve"), oks
    finally:
        cr.WORK_DIR, cr.subprocess.run, cr.warn, cr.ok = saved
        shutil.rmtree(tmp, ignore_errors=True)


def test_cached_text_names_cve_when_the_next_cell_starts_with_a_digit():
    """A CVE row beside its publication date skeletonizes to `cve2026127072` +
    `12012026`, which the whole-id guard on skeletons rejects; the raw cached
    text still names the id (CERT@VDE VDE-2026-116, 2026-12-02)."""
    import hashlib
    import tempfile
    from pathlib import Path as P
    url = "https://example.invalid/advisory/1/"
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    old = cr.WORK_DIR
    with tempfile.TemporaryDirectory() as d:
        cr.WORK_DIR = P(d)
        try:
            qb = P(d) / "rid" / "quote-bodies"
            qb.mkdir(parents=True)
            (qb / f"{key}.html.txt").write_text(
                f"<!-- {url} -->\n<tr><td>CVE-2026-127072</td><td>12/01/2026 09:00</td></tr>"
                "<tr><td>CVE-2026-1270723</td></tr>", encoding="utf-8")
            assert cr._cached_text_names_cve(url, "rid", "CVE-2026-127072")
            assert not cr._cached_text_names_cve(url, "rid", "CVE-2026-12707")
            assert not cr._cached_text_names_cve(url, "rid", "CVE-2026-99999")
        finally:
            cr.WORK_DIR = old


def test_cached_html_does_not_vouch_from_navigation_scripts_or_hidden_text():
    """Only rendered content names an id — a related-advisories menu,
    a script payload, an HTML comment or a hidden element does not."""
    import hashlib
    import tempfile
    from pathlib import Path as P
    url = "https://example.invalid/advisory/2/"
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    old = cr.WORK_DIR
    with tempfile.TemporaryDirectory() as d:
        cr.WORK_DIR = P(d)
        try:
            qb = P(d) / "rid" / "quote-bodies"
            qb.mkdir(parents=True)
            (qb / f"{key}.html.txt").write_text(
                f"<!-- {url} -->\n<nav><a>CVE-2026-1111</a></nav><script>var c='CVE-2026-2222'</script>"
                "<!-- CVE-2026-3333 --><div hidden>CVE-2026-4444</div>"
                "<a data-id=\"CVE-2026-5555\">x</a><main><p>Fixes CVE-2026-6666.</p></main>",
                encoding="utf-8")
            for cve in ("CVE-2026-1111", "CVE-2026-2222", "CVE-2026-3333", "CVE-2026-4444",
                        "CVE-2026-5555"):
                assert not cr._cached_text_names_cve(url, "rid", cve), cve
            assert cr._cached_text_names_cve(url, "rid", "CVE-2026-6666")
        finally:
            cr.WORK_DIR = old


def test_ioc_scan_skips_versions_the_entry_declares():
    text = "Central On-Premises 4.24.0.0 is exposed."
    assert cr._scan_iocs(text), "an unexplained four-part number must still flag"
    assert cr._scan_iocs(text, {"4.24.0.0"}) == []


def test_entry_shape_title_limit():
    saved = (cr._committed_entry, cr.warn, cr.ok, cr.fail)
    warns = []
    run = "2026-12-03T0355Z-intel"
    long_title = "CVE-2026-1, Acme Gateway: pre-auth RCE " + "x" * 150
    try:
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = cr.fail = lambda label, detail="": None
        new = {"id": "2026-12-03/acme", "run_id": run, "title": long_title, "headline": "Short",
               "body": "Acme fixed it ([Acme, 2026-12-03](https://acme.example/as-1)).",
               "sources": [{"url": "https://acme.example/as-1", "date": "2026-12-03"}]}
        cr._committed_entry = lambda eid: None
        cr.check_entry_shape_v417([new], [], run, enforce=True)
        assert any("title is" in d and "within 160" in d for _, d in warns), warns
        warns.clear()
        short = dict(new, title="CVE-2026-1, Acme Gateway: pre-auth RCE (CVSS 9.8)")
        cr.check_entry_shape_v417([short], [], run, enforce=True)
        assert not [d for _, d in warns if "title is" in d], warns
        # An update that lengthens a title past the limit warns; an already-long
        # title the fire did not lengthen does not.
        upd = {"id": "2026-11-01/acme", "run_id": "2026-11-01T0355Z-intel", "title": long_title,
               "headline": "Short", "body": "x", "updates": [{"run_id": run, "fields": ["title"]}]}
        cr._committed_entry = lambda eid: ({"headline": "Short", "title": "Short title"}, "x")
        cr.check_entry_shape_v417([], [upd], run, enforce=True)
        assert any("lengthened the title" in d for _, d in warns), warns
        warns.clear()
        cr._committed_entry = lambda eid: ({"headline": "Short", "title": long_title}, "x")
        cr.check_entry_shape_v417([], [upd], run, enforce=True)
        assert not [d for _, d in warns if "title" in d], warns
    finally:
        cr._committed_entry, cr.warn, cr.ok, cr.fail = saved


def test_a_label_matching_any_dated_version_of_a_page_passes():
    # CERT-FR's alert carries one sources[] record per dated version; a label
    # matching any of them is the page's own date (2026-12-13 audit).
    saved = (cr._committed_entry, cr.warn, cr.ok, cr.fail)
    warns = []
    run = "2026-12-13T1406Z-audit"
    u = "https://cert.example/alerte/ALE-012/"
    try:
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = cr.fail = lambda label, detail="": None
        cr._committed_entry = lambda eid: None
        new = {"id": "2026-12-13/acme", "run_id": run, "title": "Acme", "headline": "Short",
               "body": f"CERT-FR alerted ([CERT-FR, 2026-10-12]({u})).",
               "sources": [{"url": u, "date": "2026-10-12"}, {"url": u, "date": "2026-10-16"}]}
        cr.check_entry_shape_v417([new], [new], run, enforce=True)
        assert not [d for _, d in warns if "inline citation dated" in d], warns
        bad = dict(new, body=f"CERT-FR alerted ([CERT-FR, 2026-12-01]({u})).")
        cr.check_entry_shape_v417([bad], [bad], run, enforce=True)
        assert any("inline citation dated 2026-12-01" in d and "2026-10-12, 2026-10-16" in d
                   for _, d in warns), warns
    finally:
        cr._committed_entry, cr.warn, cr.ok, cr.fail = saved


def test_entry_shape_flags_growth_of_an_updated_entry():
    saved = (cr._committed_entry, cr.warn, cr.ok, cr.fail)
    warns = []
    run = "2026-10-25T1308Z-audit"
    long_main = " ".join(["word"] * 600)
    try:
        cr._committed_entry = lambda eid: ({"headline": "Short"}, " ".join(["word"] * 500))
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = cr.fail = lambda label, detail="": None
        grown = {"id": "2026-10-01/grown", "run_id": "2026-10-01T0256Z-intel", "headline": "Short",
                 "body": long_main, "updates": [{"run_id": run, "fields": ["body"]}]}
        cr.check_entry_shape_v417([], [grown], run, enforce=True)
        assert any("grew the main analysis from 500 to 600" in d for _, d in warns), warns
        warns.clear()
        # Shrinking a long entry, or an internal metadata record, never warns.
        cr._committed_entry = lambda eid: ({"headline": "Short"}, " ".join(["word"] * 700))
        cr.check_entry_shape_v417([], [grown], run, enforce=True)
        meta = dict(grown, updates=[{"run_id": run, "fields": ["cves"]}])
        cr.check_entry_shape_v417([], [meta], run, enforce=True)
        assert not [d for _, d in warns if "grew" in d], warns
    finally:
        cr._committed_entry, cr.warn, cr.ok, cr.fail = saved


def test_entry_shape_flags_a_long_summary_the_fire_wrote():
    saved = (cr._committed_entry, cr.warn, cr.ok, cr.fail)
    warns = []
    run = "2026-12-14T0355Z-intel"
    long_summary = " ".join(["word"] * 120)
    try:
        cr._committed_entry = lambda eid: ({"headline": "Short", "summary": long_summary}, "x")
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = cr.fail = lambda label, detail="": None
        new = {"id": "2026-12-14/acme", "run_id": run, "title": "T", "headline": "Short",
               "summary": long_summary,
               "body": "Acme fixed it ([Acme, 2026-12-14](https://acme.example/as-1)).",
               "sources": [{"url": "https://acme.example/as-1", "date": "2026-12-14"}]}
        cr.check_entry_shape_v417([new], [new], run, enforce=True)
        assert any("summary is 120 words (limit 100)" in d for _, d in warns), warns
        warns.clear()
        # an update that changed the summary is judged on the summary it leaves
        upd = {"id": "2026-11-19/nginx", "run_id": "2026-11-19T0355Z-intel", "headline": "Short",
               "summary": long_summary, "body": "x", "updates": [{"run_id": run, "fields": ["summary"]}]}
        cr.check_entry_shape_v417([], [upd], run, enforce=True)
        assert any("2026-11-19/nginx: summary is 120 words" in d for _, d in warns), warns
        warns.clear()
        # a record that left the summary alone, a short summary, or a run before v4.122 never warns
        cr.check_entry_shape_v417([], [dict(upd, updates=[{"run_id": run, "fields": ["cves"]}])], run,
                                  enforce=True)
        cr.check_entry_shape_v417([], [dict(upd, summary="Acme fixed it.")], run, enforce=True)
        cr.check_entry_shape_v417([], [upd], run, enforce=True, summary_rule=False)
        assert not [d for _, d in warns if "summary is" in d], warns
        # a critical action may name the bulletin id `fixed` carries instead of a build
        crit = dict(new, summary="Acme fixed it.", priority="critical",
                    cves=[{"id": "CVE-2026-1", "fixed": "122.040.056.31800 and later per XRX26-022"}],
                    immediate_action={"title": "Patch", "action": "Install the SPAR release XRX26-022 lists"})
        cr.check_entry_shape_v417([crit], [crit], run, enforce=True)
        assert not [d for _, d in warns if "immediate_action" in d], warns
        vague = dict(crit, immediate_action={"title": "Patch", "action": "Update now"})
        cr.check_entry_shape_v417([vague], [vague], run, enforce=True)
        assert [d for _, d in warns if "immediate_action names none" in d], warns
    finally:
        cr._committed_entry, cr.warn, cr.ok, cr.fail = saved


def test_entry_shape_flags_uncited_source_added_by_an_update():
    saved = (cr._committed_entry, cr.warn, cr.ok, cr.fail)
    warns = []
    run = "2026-11-13T0256Z-intel"
    old = {"url": "https://vendor.example/advisory", "date": "2026-11-12"}
    added = {"url": "https://euvd.example/api?id=EUVD-1", "date": "2026-11-13"}
    body = "Fixed in 2.0 ([Vendor, 2026-11-12](https://vendor.example/advisory))."
    try:
        cr._committed_entry = lambda eid: ({"headline": "Short", "sources": [old]}, body)
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = cr.fail = lambda label, detail="": None
        e = {"id": "2026-11-12/example", "run_id": "2026-11-12T0255Z-intel", "headline": "Short",
             "body": body, "sources": [old, added], "evidence": [],
             "updates": [{"run_id": run, "type": "update", "fields": ["sources"]}]}
        cr.check_entry_shape_v417([], [e], run, enforce=True)
        assert any("this fire added source https://euvd.example" in d for _, d in warns), warns
        warns.clear()
        # Cited in a section, or present before the fire: no warning.
        cited = dict(e, body=body + "\n\n## Update — x\n\nScored 9.8 ([EUVD, 2026-11-13](https://euvd.example/api?id=EUVD-1)).")
        cr.check_entry_shape_v417([], [cited], run, enforce=True)
        cr._committed_entry = lambda eid: ({"headline": "Short", "sources": [old, added]}, body)
        cr.check_entry_shape_v417([], [e], run, enforce=True)
        assert not [d for _, d in warns if "added source" in d], warns
    finally:
        cr._committed_entry, cr.warn, cr.ok, cr.fail = saved


def test_entry_shape_flags_source_whose_last_citation_a_record_removed():
    saved = (cr._committed_entry, cr.warn, cr.ok, cr.fail)
    warns = []
    run = "2026-11-27T0355Z-intel"
    vendor = {"url": "https://vendor.example/advisory", "date": "2026-11-16"}
    cert = {"url": "https://cert.example/WID-1", "date": "2026-11-17"}
    before = ("Fixed in 2.0 ([Vendor, 2026-11-16](https://vendor.example/advisory)); "
              "rated critical ([CERT, 2026-11-17](https://cert.example/WID-1)).")
    after = "Fixed in 2.0 ([Vendor, 2026-11-16](https://vendor.example/advisory))."
    try:
        cr._committed_entry = lambda eid: ({"headline": "Short", "sources": [vendor, cert]}, before)
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = cr.fail = lambda label, detail="": None
        e = {"id": "2026-11-18/example", "run_id": "2026-11-18T0356Z-intel", "headline": "Short",
             "body": after, "sources": [vendor, cert], "evidence": [],
             "updates": [{"run_id": run, "type": "update", "fields": ["body"]}]}
        cr.check_entry_shape_v417([], [e], run, enforce=True)
        assert any("removed the last citation of source https://cert.example/WID-1" in d
                   for _, d in warns), warns
        warns.clear()
        # The record dropped the sources[] row too, or the source is still cited by evidence: clean.
        cr.check_entry_shape_v417([], [dict(e, sources=[vendor])], run, enforce=True)
        cr.check_entry_shape_v417([], [dict(e, evidence=[{"source_url": cert["url"]}])], run, enforce=True)
        assert not [d for _, d in warns if "last citation" in d], warns
    finally:
        cr._committed_entry, cr.warn, cr.ok, cr.fail = saved


def test_citation_tokens_extracts_dates_versions_cvss_and_skips_own_reads():
    toks = cr._clause_tokens("Fixed in 2.5.8.13 on 2026-12-01 (CVSS 9.8), listed as of 2026-12-02 and "
                             "reported November 25, 2026 by [x](https://e.org/2026-11-30)")
    kinds = {(k, shown) for k, shown, _ in toks}
    assert ("version", "2.5.8.13") in kinds and ("date", "2026-12-01") in kinds, kinds
    assert ("cvss", "CVSS 9.8") in kinds and ("date", "November 25, 2026") in kinds, kinds
    assert not any(shown == "2026-12-02" for _, shown, _ in toks), "an 'as of' date is the run's own read"
    assert not any("2026-11-30" in shown for _, shown, _ in toks), "a URL is not clause text"
    assert not cr._clause_tokens("Operators may 5 times retry"), "lower-case 'may' is not a month"


def test_cvss_whole_score_matches_its_integer_form():
    # A page that prints a whole score without its decimal still carries it
    assert cr._token_on_pages("cvss", "10.0", ["rated cvss 10 by the vendor"])
    assert cr._token_on_pages("cvss", "9.0", ["scored 9/10"])
    assert not cr._token_on_pages("cvss", "10.0", ["cvss 10.1 per the cna"])
    assert not cr._token_on_pages("cvss", "9.8", ["cvss 9 overall"])
    assert not cr._token_on_pages("cvss", "10.0", ["version 110 ships"])
    # NCSC-NL prints its revision table day-first with hyphens (2026-12-20 audit)
    assert cr._token_on_pages("date", ("2026", 8, 12, 0), ["| 1.0.1 | 12-08-2026 09:37 | actief misbruik |"])
    assert not cr._token_on_pages("date", ("2026", 8, 12, 0), ["| 1.0.1 | 112-08-2026 |"])
    # a date without a year matches the ISO date of a page (2026-12-27 audit)
    assert cr._token_on_pages("date", (None, 12, 5, 0), ["intrusion timeline (utc, 2026-12-05):"])
    assert not cr._token_on_pages("date", (None, 12, 5, 0), ["2026-12-15 and 2026-05-12"])
    assert not cr._token_on_pages("date", ("2025", 12, 5, 0), ["intrusion timeline (utc, 2026-12-05):"])
    assert not cr._token_on_pages("cvss", "9.0", ["9 vulnerabilities fixed in release 9"])
    assert cr._token_on_pages("cvss", "10.0", ["a base score of 10 (critical)"])
    assert cr._token_on_pages("cvss", "10.0", ["CVSSv3.1: 10 critical"])


def test_citation_tokens_date_renderings_match_page_forms():
    # HPE CSAF text prints "2026-Dec-1"; Atlassian prints "December 1"; CERTs print 01.12.2026.
    payload = ("2026", 12, 1, 0)
    for page in ("publication date 2026-dec-1", "released on december 1, 2026",
                 "stand: 01.12.2026", '<time datetime="2026-12-01t08:00:00z">'):
        assert cr._token_on_pages("date", payload, [page]), page
    assert not cr._token_on_pages("date", payload, ["december 10, 2026 and 2026-12-11"])
    # Japanese revision tables print 2026年12月17日 (2026-12-20 audit)
    assert cr._token_on_pages("date", ("2026", 12, 17, 0), ["| 2026年12月17日 15:50 | 更新"])
    assert not cr._token_on_pages("date", ("2026", 12, 1, 0), ["2026年12月17日"])
    assert cr._token_on_pages("version", "9.2.30", ["9.2.30 (lts)"])
    assert not cr._token_on_pages("version", "9.2.3", ["9.2.30 (lts)"]), "a prefix is not the version"
    assert cr._token_on_pages("version", "37.3.1.1", ["the current version is `pls.37.3.1.1` cr"])
    assert not cr._token_on_pages("version", "3.1.1", ["pls.37.3.1.1"]), "a suffix is not the version"
    assert not cr._token_on_pages("version", "7.3.1", ["17.3.1"])


def test_citation_tokens_revision_only_date_is_flagged():
    payload = ("2026", 11, 20, 0)
    rev_only = ["revision history: 1.1 updated 2026-11-20 to add the fixed release table"]
    assert cr._date_only_in_revision_context(payload, rev_only)
    release = ["initial public release 2026-11-20", "revision history: updated 2026-11-20"]
    assert not cr._date_only_in_revision_context(payload, release)


def test_citation_tokens_end_to_end_with_absence_exemption():
    tmp = Path(tempfile.mkdtemp())
    saved = (cr.WORK_DIR, cr.warn, cr.ok, cr._CACHE_ONLY)
    warns = []
    try:
        import hashlib
        cr.WORK_DIR = tmp
        cr._CACHE_ONLY = True
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = lambda *a, **k: None
        url = "https://vendor.example/advisory-1"
        key = hashlib.sha1(url.encode()).hexdigest()[:16]
        (tmp / "r1" / "quote-bodies").mkdir(parents=True)
        page = ("Advisory published 2026-11-20. Affected 4.1.0 to 4.1.6. Fixed in 4.1.7. " * 30)
        (tmp / "r1" / "quote-bodies" / f"{key}.extract.txt").write_text(f"<!-- {url} -->\n{page}")
        body = (f"The vendor fixed it in 4.1.7 ([Vendor]({url})). It shipped on 2026-11-21 ([Vendor]({url})). "
                f"Version 4.1.5 appears in neither list ([Vendor]({url})).\n")
        e = {"id": "2026-11-21/x", "run_id": "r1", "body": body, "updates": []}
        cr.check_citation_tokens([e], "r1", skip=False, updated_ids=set())
        assert len(warns) == 1 and "2026-11-21" in warns[0][1], warns
    finally:
        cr.WORK_DIR, cr.warn, cr.ok, cr._CACHE_ONLY = saved
        shutil.rmtree(tmp, ignore_errors=True)


def test_field_tokens_checks_fix_fields_against_the_entrys_pages():
    tmp = Path(tempfile.mkdtemp())
    saved = (cr.WORK_DIR, cr.warn, cr.ok, cr._CACHE_ONLY)
    warns = []
    try:
        import hashlib
        cr.WORK_DIR = tmp
        cr._CACHE_ONLY = True
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = lambda *a, **k: None
        (tmp / "r1" / "quote-bodies").mkdir(parents=True)
        pages = {"https://vendor.example/sa-1": "Affected 4.1.0 to 4.1.6. Fixed in 4.1.7 and 3.9.12. " * 30,
                 "https://news.example/story": "The vendor shipped a fix. " * 40}
        for url, page in pages.items():
            key = hashlib.sha1(url.encode()).hexdigest()[:16]
            (tmp / "r1" / "quote-bodies" / f"{key}.extract.txt").write_text(f"<!-- {url} -->\n{page}")
        srcs = [{"url": u} for u in pages]
        e = {"id": "2026-11-21/x", "run_id": "r1", "body": "", "updates": [], "sources": srcs,
             "cves": [{"id": "CVE-2026-1", "affected": "4.1.0 to 4.1.6", "fixed": "4.1.7, 3.9.12"}],
             "actions": ["Upgrade to 4.1.8 on every exposed node."]}
        cr.check_field_tokens([e], "r1", skip=False, updated_ids=set())
        assert len(warns) == 1 and "actions[0]" in warns[0][1] and "4.1.8" in warns[0][1], warns
        warns.clear()
        e["sources"] = srcs + [{"url": "https://unread.example/portal"}]
        cr.check_field_tokens([e], "r1", skip=False, updated_ids=set())
        assert not warns, "an entry with an unreadable cited page is not machine-checkable"
        # The CVSS score too, on any cited page
        e["sources"] = srcs
        e["actions"] = []
        e["cves"][0]["cvss"] = "9.8"
        cr.check_field_tokens([e], "r1", skip=False, updated_ids=set())
        assert len(warns) == 1 and "cves[0].cvss" in warns[0][1] and "score" in warns[0][1], warns
        warns.clear()
        key = hashlib.sha1(b"https://news.example/story").hexdigest()[:16]
        (tmp / "r1" / "quote-bodies" / f"{key}.extract.txt").write_text(
            "<!-- https://news.example/story -->\n" + "The flaw carries a CVSS v3.1 base score of 9.8. " * 20)
        e["cves"][0]["cvss"] = "9.8"
        cr.check_field_tokens([e], "r1", skip=False, updated_ids=set())
        assert not warns, warns
    finally:
        cr.WORK_DIR, cr.warn, cr.ok, cr._CACHE_ONLY = saved
        shutil.rmtree(tmp, ignore_errors=True)


def test_a_stale_entities_added_fails_before_the_commit():
    import types
    run_id = "2026-12-04T0355Z-intel"
    fake = types.ModuleType("run_record")
    fake.FACTS_PREFIX = "- Facts (generated):"
    fake.facts = lambda rid: {"entities_added": ["product:new-a", "product:new-b"]}
    fake.facts_line = lambda f: "- Facts (generated): x"
    saved = (sys.modules.get("run_record"), cr._record_uncommitted, cr.cm.load_registry, cr.ROOT,
             list(cr.FAILS))
    tmp = Path(tempfile.mkdtemp())
    try:
        (tmp / "runs" / "2026-12-04").mkdir(parents=True)
        (tmp / "runs" / "2026-12-04" / f"{run_id}.md").write_text(
            "---\nrun_id: x\n---\n\n- Facts (generated): x\n", encoding="utf-8")
        sys.modules["run_record"] = fake
        cr._record_uncommitted = lambda rel: True
        cr.cm.load_registry = lambda *a, **k: {"product:new-a": {}, "product:new-b": {}, "actor:old": {}}
        cr.ROOT = tmp
        run = {"kind": "intel", "prompt_version": "v4.45",
               "entities_added": ["product:new-a", "product:dropped-in-a-fix"]}
        del cr.FAILS[:]
        cr.check_run_facts(run, run_id)
        msg = " ".join(cr.FAILS)
        assert "product:dropped-in-a-fix" in msg and "product:new-b" in msg and "run_record.py fill" in msg, msg
        del cr.FAILS[:]
        run["entities_added"] = ["product:new-a", "product:new-b", "actor:old"]  # a merged key stays legal
        cr.check_run_facts(run, run_id)
        assert cr.FAILS == [], cr.FAILS
    finally:
        mod, cr._record_uncommitted, cr.cm.load_registry, cr.ROOT, fails = saved
        if mod is None:
            sys.modules.pop("run_record", None)
        else:
            sys.modules["run_record"] = mod
        cr.FAILS[:] = fails
        shutil.rmtree(tmp)



def test_routine_constituency_incident_may_carry_an_empty_mapping():
    attack = {"attack_version": "18.1", "techniques": {"T1486": {}}}
    profile = {"organization": {"home_region": "switzerland", "sector": "public-sector",
                                "additional_sectors": []}}
    def entry(eid, **kw):
        e = {"id": eid, "kind": "incident", "priority": "routine", "regions": ["switzerland"],
             "sectors": ["public-sector", "water"], "techniques": [], "body": "No vector is known."}
        e.update(kw)
        return e
    es = [entry("ok-commune"),
          entry("notable", priority="notable"),
          entry("abroad", regions=["germany"]),
          entry("private", sectors=["healthcare"]),
          entry("threat", kind="threat")]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_attack_mapping(es, attack, enforce=True, profile=profile)
        failed = " | ".join(cr.FAILS)
        assert "ok-commune" not in failed, failed
        for eid in ("notable", "abroad", "private", "threat"):
            assert f"{eid}:" in failed, (eid, failed)
        assert not any("ok-commune" in w for w in cr.WARNS), cr.WARNS
        cr.FAILS.clear()
        cr.check_attack_mapping(es[:1], attack, enforce=True)
        assert any("ok-commune" in f for f in cr.FAILS), "without the profile the rule stays strict"
        cr.FAILS.clear(); cr.WARNS.clear()
        long = entry("long", body=" ".join(["word"] * 130) + "\n\n**Defender takeaway:** " + " ".join(["x"] * 60))
        cr.check_attack_mapping([long], attack, enforce=True, profile=profile)
        assert not cr.FAILS and any("long:" in w and "130 words" in w for w in cr.WARNS), (cr.FAILS, cr.WARNS)
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def _outage(**kw):
    return {"id": "2026-12-28/ok", "kind": "outage", "priority": "notable", "techniques": [],
            "entities": ["product:exchange-online"], "regions": ["switzerland"], "sectors": ["healthcare"],
            "body": "The hospital's network failed. It rules out an attack.", **kw}


def test_an_outage_maps_nothing_and_names_no_attacker():
    attack = {"attack_version": "18.1", "techniques": {"T1498": {}}}

    def judge(e):
        fails, warns = _judge(cr.check_outage_form, [e], attack)
        more = _judge(cr.check_attack_mapping, [e], attack, enforce=True)
        return fails + more[0], warns + more[1]
    assert judge(_outage()) == ([], [])
    assert judge(_outage(entities=[], techniques=None)) == ([], [])
    for bad, named in ((dict(techniques=["T1498"]), "T1498"), (dict(entities=["actor:noname057"]), "actor:noname057"),
                       (dict(entities=["campaign:eastwood"]), "campaign:eastwood"),
                       (dict(entities=["malware:wiper"]), "malware:wiper"), (dict(entities=["tool:ddosia"]), "tool:ddosia")):
        fails, _ = judge(_outage(**bad))
        assert len(fails) == 1 and fails[0].startswith("outage-form") and named in fails[0], (bad, fails)
        assert "source states an attack" in fails[0] and "only suspected, the entry stays an outage" in fails[0], fails
    # a suspicion alone is no reason for a mapping: the outage passes as it is
    assert judge(_outage(body="The operator suspects an attack as of 27 December.")) == ([], [])
    # an id in the prose gets one warning that says take it out, never "mirror it into techniques[]"
    fails, warns = judge(_outage(body="It resembled T1498."))
    assert not fails and len(warns) == 1 and warns[0].startswith("outage-form") and "T1498" in warns[0], (fails, warns)
    assert judge(_outage(body="The switch model T9999 failed.")) == ([], []), "a T-number the dataset lacks is no technique"


def test_an_incident_without_techniques_still_fails_and_an_outage_is_no_attack():
    attack = {"attack_version": "18.1", "techniques": {"T1498": {}}}
    e = _outage(kind="incident", entities=["actor:noname057"])
    assert _judge(cr.check_outage_form, [e]) == ([], []), "the check reads outages only"
    fails, _ = _judge(cr.check_attack_mapping, [e], attack, enforce=True)
    assert len(fails) == 1 and "incident entry with empty techniques[]" in fails[0], fails
    assert "outage" not in cr.ATTACK_REQUIRED_KINDS | cr.ATTACK_EXPECTED_KINDS
    # a CVE an outage names is not one "the actor used"
    run = "2026-12-28T0355Z-intel"
    named = dict(run_id=run, cves=[], updates=[], body="The vendor names CVE-2026-1111 as the bug.")
    assert _judge(cr.check_campaign_cves, [_outage(**named)], run) == ([], [])
    assert len(_judge(cr.check_campaign_cves, [_outage(kind="incident", **named)], run)[1]) == 1


def test_an_outage_is_a_kind_with_a_section():
    assert "outage" in cr.cm.KINDS and cr.cm.KIND_DAILY_SECTION["outage"] == "active-threats"
    assert set(cr.cm.KIND_DAILY_SECTION) == set(cr.cm.KINDS)
    assert "withdrawn" in cr.cm.CHANGE_KINDS
    e = {"id": "2026-12-28/x", "kind": "outage"}
    named = {"techniques": [], "body": "It resembled T1498."}
    assert cr.cm.entry_technique_ids(dict(named, kind="outage")) == []
    assert cr.cm.entry_technique_ids(dict(named, kind="incident")) == ["T1498"]
    assert not any("kind 'outage'" in m for m in cr.cm.validate_entry(e, {}))


def main() -> int:
    tests =[v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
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


def test_source_date_flags_update_stamps_and_spares_printed_dates():
    pub = {"published": ("2026-11-25", "JSON-LD datePublished"),
           "modified": ("2026-12-01", "JSON-LD dateModified")}
    assert cr.source_date_problem("2026-11-25", pub) is None
    assert "modification date" in cr.source_date_problem("2026-12-01", pub)
    assert cr.source_date_problem("2026-11-26", pub) is None          # a day apart: a timezone
    assert "3 days" in cr.source_date_problem("2026-11-28", pub)
    assert cr.source_date_problem("2026-12-01", {"printed": ("2026-12", "time")}) is None
    onapsis = cr._visible_page_text(
        "<html><head><meta property='article:modified_time' content='2026-12-01'>"
        "<script type='application/ld+json'>{\"datePublished\":\"2026-11-25\"}</script></head>"
        "<body><p>Published: November 25, 2026 | Updated: December 1, 2026</p></body></html>", None)
    assert "2026-11-25" not in onapsis and "datepublished" not in onapsis, onapsis
    assert cr.date_stamp_kind(2026, 12, 1, onapsis) == "revision-only"
    assert cr.date_stamp_kind(2026, 11, 25, onapsis) == "other"
    assert cr.date_stamp_kind(2026, 11, 3, onapsis) == "absent"
    german = "christof kerkmann 27.11.2026 - 15:46 uhr aktualisiert"
    assert cr.date_stamp_kind(2026, 11, 27, german) == "revision-only"
    changelog = "version 3.20.2 (2026-11-19) fixed an unauthenticated file write"
    assert cr.date_stamp_kind(2026, 11, 19, changelog) == "other"


def test_a_source_date_an_update_moved_is_checked():
    # 2026-12-17 retro R5: an update re-dated an existing CCCS source to the page's
    # revision stamp, and the check skipped every source the entry already had
    import hashlib
    import subprocess as sp
    tmp = Path(tempfile.mkdtemp())
    old_work, old_cache = cr.WORK_DIR, cr._CACHE_ONLY
    try:
        url = "https://cyber.example/advisory-1"
        ent = tmp / "entries" / "2026-11-17" / "e.md"
        ent.parent.mkdir(parents=True)
        ent.write_text(f'---\ntitle: "E"\nsources:\n  - url: "{url}"\n    date: "2026-11-10"\n---\nBody.\n')
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
        for cmd in (["git", "init", "-q"], ["git", "add", "."], ["git", "commit", "-qm", "b"]):
            sp.run(cmd, cwd=tmp, check=True, env=env, capture_output=True)
        assert cr._committed_source_dates({"id": "2026-11-17/e"}, tmp) == {url: "2026-11-10"}
        cache = tmp / "work" / "R1" / "quote-bodies"
        cache.mkdir(parents=True)
        key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
        (cache / f"{key}.html.txt").write_text(
            f"<!-- {url} -->\n<html><head><meta name='dcterms.issued' content='2026-11-10'>"
            "<meta name='dcterms.modified' content='2026-12-16'></head><body><p>Date: November 10, 2026</p>"
            "<p>Updated: December 16, 2026</p></body></html>")
        cr.WORK_DIR, cr._CACHE_ONLY = tmp / "work", True
        for cited, warned in (("2026-11-10", False), ("2026-12-16", True)):
            e = {"id": "2026-11-17/e", "sources": [{"url": url, "date": cited}]}
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            cr.check_source_dates([e], "R1", skip=False, updated_entries=[e], content_root=tmp)
            assert bool([w for w in cr.WARNS if "source-date" in w]) == warned, (cited, cr.WARNS, cr.PASSES)
    finally:
        cr.WORK_DIR, cr._CACHE_ONLY = old_work, old_cache
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        shutil.rmtree(tmp, ignore_errors=True)


def test_source_urls_trusts_pages_the_fire_read():
    tmp = Path(tempfile.mkdtemp())
    try:
        cache = tmp / "work" / "R1" / "quote-bodies"
        cache.mkdir(parents=True)
        (cache / "a.extract.txt").write_text("<!-- https://github.com/x/tracker/ -->\n" + "text " * 100)
        (cache / "b.html.txt").write_text("<!-- https://short.example/p -->\nchallenge")
        (tmp / "work" / "R1" / "bodies.tsv").write_text(
            "url\tmode\tchars\tsha256\tfetched_at\nhttps://forum.example/note\thtml\t4000\tab\t2026-12-02T18:00:00Z\n")
        got = cr._run_read_urls("R1", tmp)
        assert "https://github.com/x/tracker/" in got and "https://github.com/x/tracker" in got, got
        assert "https://forum.example/note" in got and "https://short.example/p" not in got, got
        assert cr._run_read_urls(None, tmp) == set() and cr._run_read_urls("R9", tmp) == set()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_quiet_console_shows_only_what_needs_action():
    import io
    out = io.StringIO()
    q = cr._QuietConsole(out)
    for line in ["check_run.py — scope: r1", "", "== store: registry ==", "  PASS registry: ok",
                 "", "== entry schema ==", "  FAIL schema: e1: missing title", "  extra detail for e1",
                 "", "== quotes ==", "  ... fetching 2 cited page(s) ...", "  PASS quote-literal: 3 found",
                 "", "summary: 2 pass · 0 warn · 1 fail · 1 acknowledged", "", "FAILURES:",
                 "  - schema: e1: missing title", "", "ACKNOWLEDGED (settled history):", "  - old: thing"]:
        print(line, file=q)
    q.flush()
    text = out.getvalue()
    assert "PASS" not in text and "registry" not in text and "fetching" not in text, text
    assert "== entry schema ==\n  extra detail for e1" in text, text
    assert "summary: 2 pass" in text and "  - schema: e1: missing title" in text, text
    assert "old: thing" not in text and "== quotes ==" not in text, text


def test_record_api_citations_point_at_the_human_record_page():
    assert cr.record_api_page("https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-141890") \
        == "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890"
    assert cr.record_api_page("https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-1") \
        == "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-1"
    assert "<EUVD id>" in cr.record_api_page("https://euvdservices.enisa.europa.eu/api/search?text=x")
    assert cr.record_api_page("https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890") is None
    assert cr.record_api_page("https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-1") is None
    try:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        api = "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-1"
        mine = {"id": "2026-12-03/new", "discovered_at": "2026-12-03T04:00:00Z", "sources": [], "body": ""}
        older = {"id": "2026-12-02/old", "discovered_at": "2026-12-02T23:40:00Z",
                 "sources": [{"url": api}], "body": f"Scored 7.5 ([EUVD]({api}))."}
        before = dict(older, id="2026-11-30/past", discovered_at="2026-11-30T03:00:00Z")
        cr.check_record_api_citations([mine], earlier_entries=[mine, older, before])
        assert len(cr.WARNS) == 1 and "2026-12-02/old" in cr.WARNS[0], cr.WARNS
        assert "internal improvement record" in cr.WARNS[0], cr.WARNS
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()



def test_cvss_format_holds_the_score_alone():
    assert cr.cvss_format_defect(None) is None
    assert cr.cvss_format_defect("9.8") is None
    assert cr.cvss_format_defect("10.0") is None
    assert "quote it" in cr.cvss_format_defect(9.8)
    assert "null" in cr.cvss_format_defect("n/a")
    assert '"9.8" alone' in cr.cvss_format_defect("9.8 (CVSS 3.1, VulnCheck CNA)")
    assert "not a CVSS base score" in cr.cvss_format_defect("Critical 20/25 (Drupal risk score)")
    assert "not a CVSS base score" in cr.cvss_format_defect("11.2")
    assert "`cvss_version`" in cr.cvss_format_defect("9.8 (CVSS 3.1)"), "the version has a key of its own"
    try:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        e = {"id": "2026-12-03/x", "discovered_at": "2026-12-03T04:00:00Z",
             "cves": [{"id": "CVE-2026-1", "cvss": "9.8"}, {"id": "CVE-2026-2", "cvss": "n/a"}]}
        old = dict(e, id="2026-11-01/y", discovered_at="2026-11-01T04:00:00Z")
        cr.check_cvss_format([e, old], store_mode=True)
        assert len(cr.WARNS) == 1 and "CVE-2026-2" in cr.WARNS[0], cr.WARNS
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_fix_check_closes_an_early_exit():
    run = {"run_id": "2026-12-03T0355Z-intel", "prompt_version": "v4.60",
           "verification": {"iterations": [
               {"iteration": 1, "role": "first", "verdict": "NEEDS_FIXES"},
               {"iteration": 2, "role": "fix-check", "verdict": "CLEAN"}]}}
    try:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        cr.check_verification_confirmation(run)
        assert not cr.FAILS and not cr.WARNS, (cr.FAILS, cr.WARNS)
        run["verification"]["iterations"][-1]["role"] = "post-fix"
        cr.check_verification_confirmation(run)
        assert cr.FAILS and "unconfirmed" in cr.FAILS[0], cr.FAILS
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()

def test_an_audits_budget_cut_explains_an_unconfirmed_clean():
    run = {"run_id": "2026-12-13T1405Z-audit", "kind": "audit", "prompt_version": "v4.87",
           "verification": {"budget_cut": "ten verifier spawns used", "iterations": [
               {"iteration": 1, "role": "first", "verdict": "NEEDS_FIXES"},
               {"iteration": 2, "role": "post-fix", "verdict": "CLEAN"}]}}
    try:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        cr.check_verification_confirmation(run)
        assert not cr.FAILS and cr.WARNS and "budget cut" in cr.WARNS[0], (cr.FAILS, cr.WARNS)
        cr.WARNS.clear()
        run["kind"] = "intel"
        cr.check_verification_confirmation(run)
        assert cr.FAILS, "an intel fire has no spawn budget"
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()



def test_no_document_links_into_a_folder_that_leaves():
    tmp = Path(tempfile.mkdtemp())
    commit = "https://github.com/o/r/blob/34380693a/work/x/a.md"
    try:
        for rel, text in (("docs/a.md", f"Text `work/x/a.md`, `[x](../work/x/a.md)` and [the commit]({commit}).\n```\n[y](../work/y.md)\n```\n"),
                          ("docs/audits/b.md", "[r](../../work/platform-review-2026-12-25/)\n[s][1]\n\n[1]: ../../work/x/s.md\n"),
                          ("prompts/c.md", "[z](https://github.com/o/r/tree/main/work/x) [own](../docs/work/a.md)"),
                          ("README.md", '<a href="work/x">x</a>')):
            (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            (tmp / rel).write_text(text, encoding="utf-8")
        cr.FAILS.clear(); cr.PASSES.clear()
        cr.check_work_links(tmp)
        got = [f.split(" → ")[0].split(": ")[-1] + " " + f.split(" → ")[1].split(":")[0] for f in cr.FAILS]
        assert sorted(got) == ["README.md work/x", "docs/audits/b.md work/platform-review-2026-12-25", "docs/audits/b.md work/x/s.md",
                               "prompts/c.md work/x"], cr.FAILS
        for rel in ("docs/audits/b.md", "prompts/c.md", "README.md"):
            (tmp / rel).unlink()
        cr.FAILS.clear()
        cr.check_work_links(tmp)
        assert not cr.FAILS and cr.PASSES, cr.FAILS
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_a_fire_answers_only_for_the_links_it_wrote():
    tmp = Path(tempfile.mkdtemp())
    saved, run = (cr.ROOT, cr.WORK_DIR), "2026-12-27T0400Z-intel"

    def git(*args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args], cwd=tmp, check=True,
                              capture_output=True, text=True).stdout.strip()

    def gate():
        cr.FAILS.clear(); cr.PASSES.clear()
        cr.check_work_links(tmp, run)
        return [f.split(" → ")[0].split(": ")[-1] for f in cr.FAILS]
    try:
        old, own = tmp / "docs" / "audits" / "old.md", tmp / "docs" / "own.md"
        old.parent.mkdir(parents=True)
        old.write_text("[r](../../work/x/a.md)\n", encoding="utf-8")
        own.write_text("Text.\n", encoding="utf-8")
        git("init", "-q"), git("add", "-A"), git("commit", "-q", "-m", "x")
        cr.ROOT, cr.WORK_DIR = tmp, tmp / "work"
        (tmp / "work" / run).mkdir(parents=True)
        (tmp / "work" / run / "base.sha").write_text(git("rev-parse", "HEAD") + "\n")
        assert gate() == [] and cr.PASSES, "an old report's link never stops a fire"
        new = tmp / "docs" / "audits" / "new.md"
        new.write_text("[r](../../work/x/a.md)\n", encoding="utf-8")
        assert gate() == ["docs/audits/new.md"], cr.FAILS
        own.write_text("[r](../work/x/a.md)\n", encoding="utf-8")
        git("add", "-A"), git("commit", "-q", "-m", "the fire's own commit")
        assert gate() == ["docs/audits/new.md", "docs/own.md"], ("a commit in the fire hides nothing", cr.FAILS)
        cr.FAILS.clear()
        cr.check_work_links(tmp)
        assert len(cr.FAILS) == 3, ("--all reads every document", cr.FAILS)
    finally:
        cr.ROOT, cr.WORK_DIR = saved
        shutil.rmtree(tmp, ignore_errors=True)
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_the_audit_reports_pasted_facts_line_is_checked():
    tmp = Path(tempfile.mkdtemp())
    saved = cr.ROOT
    try:
        (tmp / "docs" / "audits").mkdir(parents=True)
        rep = tmp / "docs" / "audits" / "2026-12-13-quality-audit.md"
        cr.ROOT = tmp
        line = "- Facts (generated): 0 new entries (none) · 2 changelog records on 2 existing entries."
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        cr._check_report_facts("2026-12-13", "2026-12-13T1405Z-audit", line, "- Facts (generated):")
        assert not cr.WARNS, "no report yet is no warning"
        rep.write_text("# Audit\n\n" + line.replace("2 changelog", "3 changelog") + "\n", encoding="utf-8")
        cr._check_report_facts("2026-12-13", "2026-12-13T1405Z-audit", line, "- Facts (generated):")
        assert cr.WARNS and "differs from disk" in cr.WARNS[0], cr.WARNS
        cr.WARNS.clear()
        rep.write_text("# Audit\n\n" + line + "\n", encoding="utf-8")
        cr._check_report_facts("2026-12-13", "2026-12-13T1405Z-audit", line, "- Facts (generated):")
        assert not cr.WARNS, cr.WARNS
    finally:
        cr.ROOT = saved
        shutil.rmtree(tmp, ignore_errors=True)
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_the_entries_readme_is_no_silent_edit():
    root = Path(tempfile.mkdtemp())
    try:
        git = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True, check=True)
        git("init", "-q"); git("config", "user.email", "t@example.invalid"); git("config", "user.name", "t")
        (root / "entries" / "2026-12-03").mkdir(parents=True)
        for rel in ("README.md", "2026-12-03/x.md"):
            (root / "entries" / rel).write_text("a\n", encoding="utf-8")
        git("add", "-A"); git("commit", "-qm", "base")

        def fails(rel):
            (root / "entries" / rel).write_text("b\n", encoding="utf-8")
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            cr.check_silent_edits({"prompt_version": "v4.160"}, "2026-12-04T0355Z-intel", {}, root)
            return list(cr.FAILS)
        assert fails("README.md") == []
        got = fails("2026-12-03/x.md")
        assert len(got) == 1 and "2026-12-03/x.md" in got[0] and "README" not in got[0], got
    finally:
        cr.FAILS.clear(); cr.PASSES.clear()
        shutil.rmtree(root, ignore_errors=True)


def test_changelog_fields_names_only_what_moved():
    import shutil as _sh
    import tempfile as _tf
    root = Path(_tf.mkdtemp())
    run_id = "2026-12-03T0356Z-intel"
    entry = root / "entries" / "2026-11-27" / "x.md"
    entry.parent.mkdir(parents=True)

    def text(cred, fields):
        recs = "" if fields is None else (
            "updates:\n  - at: \"2026-12-03T04:14:35Z\"\n    run_id: " + run_id + "\n    type: update\n"
            "    summary: \"s\"\n    fields: [" + ", ".join(fields) + "]\n")
        return ("---\nid: 2026-11-27/x\nrun_id: 2026-11-27T0355Z-intel\ntitle: \"T\"\n"
                f"classification:\n  reliability: B\n  credibility: {cred}\n" + recs + "---\n\nBody.\n")
    try:
        git = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True, check=True)
        git("init", "-q"); git("config", "user.email", "t@example.invalid"); git("config", "user.name", "t")
        entry.write_text(text(2, None), encoding="utf-8")
        git("add", "-A"); git("commit", "-qm", "base")
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        entry.write_text(text(2, ["title", "classification"]), encoding="utf-8")
        cr.check_changelog_declares_diff(None, run_id, root, enforce=True)
        assert not cr.FAILS and len(cr.WARNS) == 1, (cr.FAILS, cr.WARNS)
        assert "['classification', 'title']" in cr.WARNS[0] and "entry_record.py amend" in cr.WARNS[0], cr.WARNS
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        entry.write_text(text(1, ["classification"]), encoding="utf-8")
        cr.check_changelog_declares_diff(None, run_id, root, enforce=True)
        assert not cr.FAILS and not cr.WARNS, (cr.FAILS, cr.WARNS)
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        entry.write_text(text(1, ["body"]), encoding="utf-8")
        cr.check_changelog_declares_diff(None, run_id, root, enforce=True)
        assert cr.FAILS and "classification" in cr.FAILS[0] and not cr.WARNS, (cr.FAILS, cr.WARNS)
        # a commit in the middle of the run hides nothing it holds
        saved = cr.ROOT, cr._fire_refs
        start = git("rev-parse", "HEAD").stdout.strip()
        git("commit", "-qam", "fire, first round")
        try:
            cr.ROOT, cr._fire_refs = root, lambda rid: [start]
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            cr.check_changelog_declares_diff(None, run_id, root, enforce=True)
            assert cr.FAILS and "classification" in cr.FAILS[0], (cr.FAILS, cr.WARNS)
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            entry.write_text(text(1, ["classification"]), encoding="utf-8")
            cr.check_changelog_declares_diff(None, run_id, root, enforce=True)
            assert not cr.FAILS and not cr.WARNS, (cr.FAILS, cr.WARNS)
        finally:
            cr.ROOT, cr._fire_refs = saved
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        _sh.rmtree(root, ignore_errors=True)


def test_an_internal_record_never_shortens_an_analysis():
    import shutil as _sh
    import tempfile as _tf
    root = Path(_tf.mkdtemp())
    run_id = "2026-12-08T0355Z-intel"
    entry = root / "entries" / "2026-11-27" / "x.md"
    entry.parent.mkdir(parents=True)
    para = lambda n, w: " ".join(f"{w}{i}" for i in range(n)) + "."

    def text(main, rtype=None):
        recs = "" if rtype is None else (
            "updates:\n  - at: \"2026-12-08T04:14:35Z\"\n    run_id: " + run_id + f"\n    type: {rtype}\n"
            "    summary: \"s\"\n    fields: [body]\n    internal: true\n")
        return "---\nid: 2026-11-27/x\nrun_id: 2026-11-27T0355Z-intel\ntitle: \"T\"\n" + recs + "---\n\n" + main + "\n"
    keep, cut = para(400, "k"), para(200, "c")
    try:
        git = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True, check=True)
        git("init", "-q"); git("config", "user.email", "t@example.invalid"); git("config", "user.name", "t")
        entry.write_text(text(keep + " " + cut), encoding="utf-8")
        git("add", "-A"); git("commit", "-qm", "base")
        # A cut is a reader-facing change at any length and in any record type.
        for rtype in ("improvement", "correction"):
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            entry.write_text(text(keep, rtype), encoding="utf-8")
            cr.check_changelog_declares_diff(None, run_id, root, enforce=True)
            assert len(cr.FAILS) == 1 and "only record is `internal: true`" in cr.FAILS[0], cr.FAILS
            assert "No published entry is shortened for its length" in cr.FAILS[0], cr.FAILS
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        _sh.rmtree(root, ignore_errors=True)


def test_internal_record_may_reorder_paragraphs():
    """2026-12-13 audit: putting the labelled lines back into the contract
    order moves whole paragraphs without changing a word, which tells the
    reader nothing new, so an internal record may carry it. An edit inside a
    moved paragraph still counts."""
    import shutil as _sh
    import tempfile as _tf
    root = Path(_tf.mkdtemp())
    run_id = "2026-12-13T1406Z-audit"
    entry = root / "entries" / "2026-08-12" / "x.md"
    entry.parent.mkdir(parents=True)
    para = lambda n, w: " ".join(f"{w}{i}" for i in range(n)) + "."
    narr, take, tri = para(80, "n"), "**Defender takeaway:** " + para(60, "d"), "**Triage:** " + para(60, "t")

    def text(paras, internal=True):
        recs = "" if internal is None else (
            "updates:\n  - at: \"2026-12-13T14:33:23Z\"\n    run_id: " + run_id + "\n    type: update\n"
            "    summary: \"s\"\n    fields: [body]\n    internal: true\n")
        return ("---\nid: 2026-08-12/x\nrun_id: 2026-08-12T0355Z-intel\ntitle: \"T\"\n" + recs
                + "---\n\n" + "\n\n".join(paras) + "\n")
    try:
        git = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True, check=True)
        git("init", "-q"); git("config", "user.email", "t@example.invalid"); git("config", "user.name", "t")
        entry.write_text(text([narr, take, tri], None), encoding="utf-8")
        git("add", "-A"); git("commit", "-qm", "base")
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        entry.write_text(text([narr, tri, take]), encoding="utf-8")
        cr.check_changelog_declares_diff(None, run_id, root, enforce=True)
        assert not cr.FAILS, cr.FAILS
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        entry.write_text(text([narr, tri.replace("t5 t6", "x5 x6 y7 y8 y9 y10 y11 y12 y13 y14 y15 y16 y17"), take]),
                         encoding="utf-8")
        cr.check_changelog_declares_diff(None, run_id, root, enforce=True)
        assert cr.FAILS and "only record is `internal: true`" in cr.FAILS[0], cr.FAILS
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        _sh.rmtree(root, ignore_errors=True)


def test_a_suffixless_pdf_with_a_pdf_cache_counts_as_pdf():
    import shutil as _sh
    import tempfile as _tf
    d = Path(_tf.mkdtemp())
    try:
        assert not cr._cached_as_pdf(d, "abc")
        assert not cr._cached_as_pdf(None, "abc")
        (d / "abc.pdf.txt").write_text("<!-- u -->\n{}", encoding="utf-8")
        assert cr._cached_as_pdf(d, "abc")
    finally:
        _sh.rmtree(d, ignore_errors=True)


def test_labelled_lines_takeaway_and_order():
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        ok = "Narr.\n\n**Exposure:** x\n\n**Detection:** y\n\n**Defender takeaway:** z\n"
        swapped = "Narr.\n\n**Defender takeaway:** z\n\n**Detection:** y\n"
        none = "Narr.\n\n**Detection:** y\n"
        late = "Narr.\n\n## Update — 2026-12-04T04:00:00Z\n\n**Defender takeaway:** z\n"
        es = [{"id": "a", "body": ok}, {"id": "b", "body": swapped},
              {"id": "c", "body": none}, {"id": "d", "body": none}, {"id": "e", "body": late}]
        cr.check_labelled_lines(es, {"a", "b", "c", "e"}, {"prompt_version": "4.64"})
        assert len(cr.FAILS) == 2 and any("c: no" in f for f in cr.FAILS), cr.FAILS
        assert any("e: no" in f for f in cr.FAILS), cr.FAILS
        assert len(cr.WARNS) == 2 and any("b: labelled lines" in w for w in cr.WARNS) \
            and any("d: no" in w for w in cr.WARNS), cr.WARNS
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        takeaway = "Narr.\n\n**Exposure:** x\n\n**Defender takeaway:** z\n"
        ex = [{"id": "x", "body": takeaway, "cves": [{"id": "CVE-2026-1", "status": ["exploited", "patch-available"]}]},
              {"id": "k", "body": ok, "cves": [{"id": "CVE-2026-2", "status": ["cisa-kev"]}]},
              {"id": "p", "body": takeaway, "cves": [{"id": "CVE-2026-3", "status": ["poc-public"]}]},
              {"id": "u", "body": takeaway, "cves": [{"id": "CVE-2026-4", "status": ["exploited"]}]}]
        cr.check_labelled_lines(ex, {"x", "k", "p"}, {"prompt_version": "4.64"})
        assert not cr.FAILS and len(cr.WARNS) == 1 and "x: a CVE is exploited" in cr.WARNS[0], cr.WARNS
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        cr.check_labelled_lines(es, {"c"}, {"prompt_version": "4.63"})
        assert not cr.FAILS and not cr.WARNS, (cr.FAILS, cr.WARNS)
        # One to three sentences each, on a new entry
        long = ("Narr.\n\n**Detection:** One. Two (see [it](https://x.example/a.b)). Three, e.g. v1.2 here. "
                "Four.\n\n**Defender takeaway:** z\n")
        ls = [{"id": "n", "body": long}, {"id": "o", "body": long}]
        cr.check_labelled_lines(ls, {"n"}, {"prompt_version": "4.122"})
        assert len(cr.WARNS) == 1 and "n: the `**Detection:**` paragraph runs to 4 sentences" in cr.WARNS[0], cr.WARNS
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        cr.check_labelled_lines(ls, {"n"}, {"prompt_version": "4.121"})
        assert not cr.WARNS, cr.WARNS
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_detection_line_opening_with_a_negative_warns_on_a_new_entry():
    neg = ["the advisory states no post-exploitation behaviour, so there is no behaviour-specific hunt; VPN logs.",
           "no source publishes the exploitation path or indicators, so the classes follow from the flaw class.",
           "Datadog names no log events. From the mechanism, watch the audit records.",
           "Microsoft's two pages publish no indicators for this flaw.",
           "Apple's document and [The Hacker News](https://x.example/a) give no indicators, so there is nothing to match.",
           "there is nothing to detect on the host.",
           "neither Cisco nor CISA publishes an indicator."]
    pos = ["OpenSec says the traffic is valid NFS with no network signature and names kernel warnings.",
           "web-server access logs, not the Service Provider's own logs: SAML posts with no referrer.",
           "management API requests that succeeded without an associated administrator login.",
           "in the module list, modules no administrator installed.",
           "CAREL asks operators to preserve device logs before updating, and says a clean review proves nothing."]
    for t in neg:
        assert cr._NEGATIVE_OPENING_RE.search(cr._labelled_paragraphs(f"**Detection:** {t}")[0][1]), t
    for t in pos:
        assert not cr._NEGATIVE_OPENING_RE.search(t), t
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        es = [{"id": i, "body": f"Narr.\n\n**Detection:** {neg[0]}\n\n**Defender takeaway:** z\n"} for i in "no"]
        cr.check_labelled_lines(es, {"n"}, {"prompt_version": "4.156"})
        assert not cr.WARNS, cr.WARNS
        cr.check_labelled_lines(es, {"n"}, {"prompt_version": "4.157"})
        assert len(cr.WARNS) == 1 and "n: the `**Detection:**` paragraph opens" in cr.WARNS[0], cr.WARNS
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_a_long_immediate_action_warns_only_where_this_fire_wrote_it():
    def e(i, action, **kw):
        return {"id": i, "title": "t", "body": "x ([P, 2026-12-25](https://x.example/a))",
                "sources": [{"url": "https://x.example/a", "date": "2026-12-25"}],
                "immediate_action": {"title": "t", "action": action}, **kw}
    long, three = "word " * 61, "One here. Two here. Three here."
    es = [e("new", long), e("ok", "Block access now. Update to 7.2.4 when it ships."), e("three", three),
          e("old", long, updates=[{"run_id": "R", "fields": ["body"]}]),
          e("upd", long, updates=[{"run_id": "R", "fields": ["immediate_action.action"]}])]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_entry_shape_v417(es[:3], es, "R", True, slug_rule=False)
        assert not [w for w in cr.WARNS if "immediate_action" in w], cr.WARNS
        cr.check_entry_shape_v417(es[:3], es, "R", True, slug_rule=False, immediate_rule=True)
        hit = sorted(w.split(": ")[1] for w in cr.WARNS if "immediate_action runs" in w)
        assert len(hit) == 3 and all(any(x in h for h in hit) for x in ("new", "three", "upd")), cr.WARNS
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_a_generic_reason_for_dropping_an_unauthenticated_critical_warns():
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            work = root / "work" / "R"
            work.mkdir(parents=True)
            row = "      - {{ cve: {0}, product: \"{1}\", cvss: \"{2}\", vector: \"{3}\", type: \"{4}\" }}\n"
            (work / "findings.S1.yaml").write_text(
                "items:\n  - title: \"Acme identity broker login bypass\"\n    summary: \"A remote flaw.\"\n    cve_table:\n"
                + row.format("CVE-2026-2001", "Acme broker", "9.6 (vendor)", "AV:N/AC:L/PR:N/UI:N", "login bypass")
                + row.format("CVE-2026-2002", "Acme broker", "9.6 (vendor)", "AV:N/AC:L/PR:L/UI:N", "privilege gain")
                + row.format("CVE-2026-2003", "Acme broker", "8.8 (vendor)", "AV:N/AC:L/PR:N/UI:N", "login bypass")
                + row.format("CVE-2026-2004", "Acme agent", "9.3 (vendor)", "AV:L/AC:L/PR:N/UI:N", "unauthenticated escape")
                + row.format("CVE-2026-2005", "Acme agent", "9.8", "network", "unauthenticated code execution")
                + "  - title: \"Acme filter rule evasion\"\n    summary: \"A remote flaw.\"\n    cve_table:\n"
                + row.format("CVE-2026-2009", "Acme filter", "9.1", "AV:N/PR:N", "firewall rule evasion")
                + row.format("CVE-2026-2010", "Acme filter", "9.8", "AV:N/PR:N", "deserialization of untrusted data")
                + "  - title: \"Samba AD DC pre-auth heap overflow\"\n    summary: \"A remote flaw.\"\n    cve_table:\n"
                + row.format("CVE-2026-2011", "Samba", "9.8", "AV:N/PR:N", "remote code execution")
                + "source_ledger:\n  - id: anssi-fr\n    note: 'Ops Console CVE-2026-2006 (pre-auth takeover, no score "
                  "read) and CVE-2026-2007: dropped, patch cycle'\n", encoding="utf-8")
            (work / "slice.S1.md").write_text(
                "  - EUVD-2026-1 CVE-2026-2007 9.2 \u00b7 Ops Console\n  - EUVD-2026-2 CVE-2026-2008 9.9 \u00b7 Other\n",
                encoding="utf-8")

            def warns(line, version="4.157"):
                cr.WARNS.clear()
                cr.check_drop_reasons({"prompt_version": version, "body": f"- {line}"}, "R", root)
                return list(cr.WARNS)
            bd = "borderline-drop: "
            for line in ("Acme CVE-2026-2001 \u2014 no exploitation or proof of concept. Reopen on either.",
                         "Acme CVE-2026-2001 \u2014 not in KEV, no vendor statement.",
                         "Acme CVE-2026-2005 \u2014 single source, regular patch cycle.",
                         "Acme CVE-2026-2010 \u2014 no KEV listing.",
                         "Acme CVE-2026-2001 \u2014 requires no authentication, patch cycle.",
                         "Acme CVE-2026-2001 \u2014 needs no login but patch cycle.",
                         "Acme CVE-2026-2001 \u2014 pre-authenticated takeover, patch cycle.",
                         "Acme CVE-2026-2001 \u2014 works without a valid account and with no user interaction, patch cycle.",
                         "Acme CVE-2026-2001 \u2014 the advisory covers three flaws, no exploitation.",
                         "Samba CVE-2026-2011 \u2014 not internet-facing, no exploitation.",
                         "Acme CVE-2026-2001 \u2014 a domain controller is internal, no proof of concept.",
                         "Acme identity broker login bypass \u2014 no public exploit.",
                         "Ops Console CVE-2026-2006 and CVE-2026-2007 \u2014 patch cycle. Reopen on exploitation."):
                w = warns(bd + line)
                assert len(w) == 1 and "name the precondition" in w[0], (line, w)
            both = w[0]
            assert "score CVE-2026-2007 at 9.2 (EUVD window) and call CVE-2026-2006 reachable without" in both, both
            # since v4.166 the scores of the window stand in the file of the CVE stream, not in a slice
            slice_md = (work / "slice.S1.md").read_text(encoding="utf-8")
            (work / "slice.S1.md").write_text("", encoding="utf-8")
            facts = {"CVE-2026-2007": {"score": [9.2, "4.0", "cna"]}}
            for doc in ({"leads": [{"product": "Ops Console", "cves": [{"id": "CVE-2026-2007", "score": [9.2, "4.0", "cna"]}]}]},
                        {"leads": [{"product": "Ops Console", "cves": [{"id": "CVE-2026-2007", "cvss": {"score": 9.2}}]}]},
                        {"leads": [], "due": [{"product": "Ops Console", "cves": ["CVE-2026-2007"], "facts": facts}]}):
                (work / "cve-stream.json").write_text(json.dumps(doc), encoding="utf-8")
                w = warns(bd + line)
                assert len(w) == 1 and "score CVE-2026-2007 at 9.2 (CVE stream) and call CVE-2026-2006" in w[0], (doc, w)
            for doc in ({"leads": [{"cves": [{"id": "CVE-2026-2007", "score": [8.9, "4.0", "cna"]}]}]}, []):
                (work / "cve-stream.json").write_text(json.dumps(doc), encoding="utf-8")
                assert not warns(bd + line), doc
            (work / "cve-stream.json").unlink()
            (work / "slice.S1.md").write_text(slice_md, encoding="utf-8")
            for line in ("Acme CVE-2026-2001 \u2014 needs a non-default broker flow, no exploitation.",
                         "Acme CVE-2026-2001 \u2014 a server that is not internet-facing, and no proof of concept exists.",
                         "Acme CVE-2026-2005 \u2014 internal management server, regular patch cycle.",
                         "Acme CVE-2026-2009 \u2014 no exploitation.",
                         "Acme CVE-2026-2001 \u2014 already covered, no exploitation.",
                         "Acme CVE-2026-2001 \u2014 needs an authenticated step, patch cycle.",
                         "Acme CVE-2026-2001 \u2014 only with a valid account, no exploitation.",
                         "Samba CVE-2026-2011 \u2014 off by default, not internet-facing, no exploitation.",
                         "Acme CVE-2026-2001 \u2014 the entry covers it, no exploitation.",
                         "Acme CVE-2026-2001 \u2014 out of nexus. Reopen on exploitation, it is not in KEV.",
                         "Acme CVE-2026-2002 \u2014 no exploitation.", "Acme CVE-2026-2003 \u2014 no exploitation.",
                         "Acme CVE-2026-2004 \u2014 no exploitation.", "Other CVE-2026-2008 \u2014 no exploitation."):
                assert not warns(bd + line), line
            assert not warns("out-of-window: Acme CVE-2026-2001 \u2014 no exploitation.")
            assert not warns(bd + "Acme CVE-2026-2001 \u2014 no exploitation.", version="4.156")
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_the_threat_model_state_loads_or_fails():
    import json
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "threat_model.json"

        def run(text):
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            if text is not None:
                path.write_text(text, encoding="utf-8")
            cr.check_threat_model_state(path)
            return len(cr.FAILS), len(cr.WARNS)
        try:
            assert run(None) == (0, 0), "absent until the first audit"
            import threat_model
            good = threat_model.dump_state({"snapshots": [{"run_id": "2026-12-27T1406Z-audit", "as_of": "2026-12-27T00:00:00Z",
                                                         "entries": 3, "top": {"actor": ["x"]}}], "pins": []})
            assert run(good) == (0, 0)
            assert run(json.dumps(json.loads(good))) == (0, 1), "another layout means a hand edit"
            for bad in ("{", "[]", '{"snapshots": []}', '{"snapshots": [{}], "pins": []}'):
                assert run(bad) == (1, 0), bad
        finally:
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


RUN_T = "2026-12-26T0355Z-intel"
_PIR = "---\nid: PIR-001\ntype: pir\ntitle: Edge\nquestion: Which edge flaws are exploited?\ncreated_at: 2026-12-01\nreview_by: 2027-12-01\n---\nWhy.\n"
_EVT = ("---\nid: EVT-2027-x\ntype: event\ntitle: X\norigin: agent\ncreated_by: " + RUN_T + "\ncreated_at: 2026-12-26\n"
        "starts: 2027-01-01\nends: 2027-01-02\nwhy: It draws attackers.\nsources:\n  - url: https://a.example/x\n---\nText.\n")


class _ThreatRepo:
    """A repository with one operator requirement on origin/main, and a fire's
    branch whose work/<run-id>/base.sha is where it started."""

    def __enter__(self):
        import threat_records
        self.tr, self.saved = threat_records, (cr.ROOT, cr.WORK_DIR, threat_records.DIR, threat_records.context, cr._main_branch)
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        cr.ROOT, cr.WORK_DIR, threat_records.DIR = self.root, self.root / "work", self.root / "threat-model"
        threat_records.context = lambda: None  # the store's own references are the tool's tests
        cr._main_branch = lambda: "main"  # an organization's profile may name another
        self.git("init", "-q", "-b", "main")
        self.put("requirements/PIR-001.md", _PIR)
        self.commit("base")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.git("checkout", "-q", "-b", "claude/fire")
        (self.root / "work" / RUN_T).mkdir(parents=True)
        self.base()
        return self

    def __exit__(self, *exc):
        cr.ROOT, cr.WORK_DIR, self.tr.DIR, self.tr.context, cr._main_branch = self.saved
        self.tmp.cleanup()
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()

    def git(self, *args):
        import subprocess
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args], cwd=self.root,
                              check=True, capture_output=True, text=True).stdout

    def base(self):
        (self.root / "work" / RUN_T / "base.sha").write_text(self.git("rev-parse", "HEAD"), encoding="utf-8")

    def put(self, name, text):
        path = self.root / "threat-model" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def commit(self, msg):
        self.git("add", "-A", "threat-model")
        self.git("commit", "-qm", msg)

    def gate(self, run_id=RUN_T):
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        cr.check_threat_model_records(run_id)
        return list(cr.FAILS), list(cr.WARNS)


def test_a_requirement_a_fire_writes_by_hand_fails():
    with _ThreatRepo() as r:
        assert r.gate() == ([], [])
        r.put("requirements/PIR-002.md", _PIR.replace("PIR-001", "PIR-002"))
        for when in ("in the working tree", "committed"):
            fails, warns = r.gate()
            assert len(fails) == 1 and "PIR-002.md" in fails[0] and "origin: agent" in fails[0], (when, fails)
            if when != "committed":
                r.commit("mid-run")
        assert r.gate(None) == ([], []), "--all judges the store, not a fire"


def test_an_operator_record_a_fire_writes_by_hand_fails_and_its_own_record_passes():
    with _ThreatRepo() as r:
        r.put("events/EVT-2027-x.md", _EVT)
        assert r.gate() == ([], []), "an agent's record of this fire"
        r.put("events/EVT-2027-x.md", _EVT.replace("origin: agent\ncreated_by: " + RUN_T + "\n", ""))
        assert "origin: agent" in r.gate()[0][0]
        r.put("events/EVT-2027-x.md", _EVT.replace(RUN_T, "2026-12-20T0355Z-intel"))
        assert len(r.gate()[0]) == 1, "another run's name"


def test_an_operator_edit_committed_in_the_middle_of_a_run_fails():
    with _ThreatRepo() as r:
        r.put("requirements/PIR-001.md", _PIR.replace("Which edge", "Which other"))
        assert "question changed" in r.gate()[0][0]
        r.commit("mid-run")
        assert "question changed" in r.gate()[0][0], "a commit does not hide it"
        (r.root / "threat-model" / "requirements" / "PIR-001.md").unlink()
        r.commit("gone")
        assert "was deleted" in r.gate()[0][0]


def test_an_operators_files_from_main_or_from_before_the_fire_pass():
    with _ThreatRepo() as r:
        r.git("checkout", "-q", "main")
        r.put("requirements/PIR-002.md", _PIR.replace("PIR-001", "PIR-002"))
        r.put("requirements/PIR-001.md", _PIR.replace("Which edge", "Which other"))
        r.commit("operator")
        r.git("update-ref", "refs/remotes/origin/main", "HEAD")
        r.git("checkout", "-q", "claude/fire")
        r.put("events/EVT-2027-x.md", _EVT)
        r.commit("fire")
        assert r.gate() == ([], []), "before the sync"
        r.git("merge", "-q", "--no-edit", "main")
        assert r.gate() == ([], []), "after the sync"
        r.put("requirements/PIR-001.md", _PIR)
        assert "question changed" in r.gate()[0][0], "a merge that lost the operator's edit"
        r.git("checkout", "-q", "--", ".")
        r.put("requirements/PIR-003.md", _PIR.replace("PIR-001", "PIR-003"))
        r.commit("an operator's commit on this branch, before the fire")
        r.base()
        assert r.gate() == ([], [])


def test_a_broken_operator_file_the_fire_did_not_touch_only_warns():
    with _ThreatRepo() as r:
        r.put("requirements/PIR-001.md", _PIR.replace("title: Edge\n", "").replace("2027-12-01", "2026-12-02"))
        r.commit("operator")
        r.git("update-ref", "refs/remotes/origin/main", "HEAD")
        fails, warns = r.gate()
        assert not fails and len(warns) == 1 and "title is missing" in warns[0], (fails, warns)
        assert len(r.gate(None)[0]) == 1, "the store gate fails on it"
        r.put("requirements/PIR-001.md", "---\nid: [\n")
        assert r.gate()[0], "the fire broke it further"
        r.put("requirements/PIR-001.md", _PIR.replace("2027-12-01", "2026-12-02"))
        r.commit("overdue")
        r.git("update-ref", "refs/remotes/origin/main", "HEAD")
        assert r.gate() == ([], []) == r.gate(None), "a passed review_by is for the audit's `review`"


def test_an_entrys_requirements_name_records_that_exist():
    saved = cr._threat_record_ids, cr._committed_entry, cr._fire_refs
    seen = []
    try:
        cr._threat_record_ids = lambda: {"RFI-2026-001", "PIR-001"}
        cr._fire_refs = lambda run_id: ["BASE"]
        cr._committed_entry = lambda eid, ref="HEAD": seen.append(ref) or (
            ({"requirements": ["RFI-2025-009"]}, "") if eid == "old" else None)

        def run(*entries):
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            cr.check_entry_requirements(list(entries), RUN_T)
            return list(cr.FAILS)
        assert not run({"id": "a"}, {"id": "b", "requirements": []}, {"id": "c", "requirements": ["PIR-001"]})
        assert "RFI-2026-002" in run({"id": "a", "requirements": ["RFI-2026-002"]})[0]
        assert len(run({"id": "a", "requirements": "PIR-001"})) == 1, "a list, not one id"
        assert not run({"id": "old", "requirements": ["RFI-2025-009", "PIR-001"]}), "its record was deleted later"
        assert len(run({"id": "old", "requirements": ["RFI-2025-009", "PIR-009"]})) == 1
        assert set(seen) == {"BASE"}, "an entry committed in the middle of the run is judged against its start"
    finally:
        cr._threat_record_ids, cr._committed_entry, cr._fire_refs = saved
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_the_entity_window_grows_by_a_pause():
    import cadence
    run = {"run_id": "R", "date": "2026-12-20", "started": "2026-12-20T04:00:00Z"}
    new = {"id": "2026-12-20/n", "date": "2026-12-20", "entities": ["actor:x"]}
    old = {"id": "2026-12-03/o", "date": "2026-12-03", "entities": ["actor:x"], "discovered_at": "2026-12-03T04:00:00Z"}
    saved = cadence.stretch_days
    try:
        for days, want in ((14, 0), (18, 1)):
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            cadence.stretch_days = lambda n, now, **kw: days if n == 14 else n
            cr.check_dedup(run, [new], [new, old])
            assert len(cr.WARNS) == want, (days, cr.WARNS)
    finally:
        cadence.stretch_days = saved
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_an_old_run_record_is_checked_for_its_structure_only():
    row = {"iteration": 1, "verdict": "CLEAN"}
    old = {"run_id": "2026-07-14T0410Z-intel", "path": "runs/x.md", "kind": "weekly", "prompt_version": "v4.0",
           "started": "2026-07-14T04:10:00Z", "completed": "2026-07-14T04:20:00Z", "duration_seconds": 10 ** 6,
           "verification": {"iterations": [dict(row, ended_at="2026-07-14T09:00:00Z")]}}
    saved = cr.cm.validate_run_record
    try:
        cr.cm.validate_run_record = lambda r: []
        assert _judge(cr.check_all_run_records, [old]) == ([], [])
        assert _judge(cr.check_run_record, old, old["run_id"]) == ([], [])
        assert _judge(cr.check_all_run_records, [dict(old, prompt_version="v4.169")]) == ([], []), "the run id says the era"
        for version in ("v4.1", "v3.169", "v0.169", "latest", None):  # a slip in the version switches no rule off
            new = dict(old, run_id="2026-08-28T0410Z-intel", prompt_version=version)
            assert cr._rated_runs([new]) == {new["run_id"]}, version
            fails, warns = _judge(cr.check_all_run_records, [new])
            for part in ("kind 'weekly'", "without updated_entry_ids", "precedes"):
                assert any(part in f for f in fails), (version, part, fails)
            for part in ("no publish_status", "stall threshold", "unconfirmed"):
                assert any(part in w for w in warns), (version, part, warns)
        cr.cm.validate_run_record = lambda r: ["run_id missing"]
        assert _judge(cr.check_all_run_records, [old])[0] == ["run-record: run_id missing"], "its structure still counts"
    finally:
        cr.cm.validate_run_record = saved


def test_a_new_record_names_the_version_its_fire_read():
    log = "# L\n\n## 4.169 — 2026-12-27 (c)\n\n## 4.168 — 2026-12-27 (b)\n\n## 4.17 — 2026-10-03 (d)\n\n## 4.16 — 2026-10-02 (a)\n\n## 4.15 — 2026-10-01 (z)\n"
    saved = cr.CHANGELOG, cr.subprocess.run
    with tempfile.TemporaryDirectory() as d:
        cr.CHANGELOG = Path(d) / "CHANGELOG.md"
        cr.CHANGELOG.write_text(log, encoding="utf-8")
        committed, edited = False, False

        def git(cmd, **_):
            out = ("" if committed else " M x") if "status" in cmd else ("prompts/x.md" if edited else "")
            return subprocess.CompletedProcess(cmd, 0, stdout=out)
        judge = lambda version, day="2026-12-27": _judge(cr.check_prompt_version, {  # noqa: E731
            "run_id": f"{day}T0355Z-intel", "path": "runs/x.md", "date": day, "prompt_version": version}, Path(d))
        try:
            cr.subprocess.run = git
            for edited in (False, True):
                assert judge("v4.169") == ([], [])
                for slip in ("v3.169", "v0.169", "v4.16", "v4.170", "garbage"):
                    fails, _ = judge(slip)
                    assert len(fails) == 1 and "banner of the prompt" in fails[0], (slip, fails)
            assert len(judge("v4.168")[0]) == 1, "this fire edited a prompt and did not bump it"
            edited = False
            fails, warns = judge("v4.168")
            assert not fails and "trails" in warns[0], "another fire moved the version on"
            committed = True
            assert judge("v3.169")[0] == [], "a committed record never changes"
        finally:
            cr.CHANGELOG, cr.subprocess.run = saved


def test_a_new_entry_with_a_retired_key_fails():
    fails, _ = _judge(cr.check_retired_keys, [{"id": "a", "horizon": "strategic"}, {"id": "b", "weekly_section": None}, {"id": "c"}])
    assert len(fails) == 2 and "horizon" in fails[0] and "weekly_section" in fails[1], fails
    assert _judge(cr.check_retired_keys, [{"id": "c"}]) == ([], [])


def test_a_fire_is_an_intel_run_or_an_audit():
    assert _judge(cr.check_run_kind, {"kind": "intel"}) == ([], []) == _judge(cr.check_run_kind, None)
    fails, _ = _judge(cr.check_run_kind, {"kind": "weekly"})
    assert len(fails) == 1 and "weekly" in fails[0], fails


def test_the_suites_run_side_by_side_and_every_failure_is_named():
    import time  # noqa: PLC0415
    root, saved = Path(tempfile.mkdtemp()), cr.ROOT
    try:
        (root / "tools").mkdir()
        for name, body in (("a", "time.sleep(1.5)"), ("b", "time.sleep(1.5)"), ("c", "print('boom c'); sys.exit(1)"),
                           ("d", "print('boom d'); sys.exit(1)")):
            (root / "tools" / f"test_{name}.py").write_text(f"import sys, time\n{body}\n", encoding="utf-8")
        cr.ROOT = root
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        t0 = time.monotonic()
        cr.check_tool_tests(False)
        took = time.monotonic() - t0
        assert len(cr.FAILS) == 2 and "boom c" in cr.FAILS[0] and "boom d" in cr.FAILS[1] and not cr.PASSES, cr.FAILS
        assert took < 2.9 or (os.cpu_count() or 1) < 2, took
        assert all((cr.Path(__file__).parent / n).is_file() for n in cr.SLOW_SUITES), cr.SLOW_SUITES
    finally:
        cr.ROOT = saved
        cr.FAILS.clear(); cr.PASSES.clear()
        shutil.rmtree(root, ignore_errors=True)


def test_drop_reasons_name_active_scope_rules_and_never_the_model():
    import types
    saved = sys.modules.get("scope_rules")
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "work" / "R").mkdir(parents=True)
            (root / "work" / "R" / "findings.S1.yaml").write_text(
                "items:\n  - title: \"Webmin PAM conversation login bypass to root\"\n    cves: [CVE-2026-1001]\n"
                "cve_table:\n"
                "  - { cve: CVE-2026-1001, product: \"Webmin\", cvss: \"8.7 (CVSS 4.0)\", kev: false, exploited: \"yes, per the vendor\" }\n"
                "  - { cve: CVE-2026-1002, product: \"Webmin\", cvss: \"5.1\", kev: false, exploited: \"yes\" }\n"
                "  - { cve: CVE-2026-1003, product: \"Webmin\", cvss: \"8.8\", kev: false, exploited: \"none reported\" }\n"
                "  - { cve: CVE-2026-1004, product: \"Webmin\", cvss: \"9.8\", kev: false, exploited: \"none reported\" }\n",
                encoding="utf-8")
            sys.modules["scope_rules"] = types.SimpleNamespace(load_rules=lambda profile=None: [{"id": "no-panels"}])

            def warns(*lines, version="4.157"):
                cr.WARNS.clear()
                cr.check_drop_reasons({"prompt_version": version, "body": "\n".join(f"- {x}" for x in lines)}, "R", root)
                return list(cr.WARNS)
            good = "borderline-drop: Webmin CVE-2026-1003 \u2014 scope:no-panels, no exploitation found. Reopen on exploitation."
            assert not warns(good, "borderline-drop: Webmin CVE-2026-1002 \u2014 scope:no-panels, minor.",
                             "borderline-drop: A threat map vendor report \u2014 no vector.",
                             "borderline-drop: OpenSSH flaw \u2014 needs root, outside OpenSSH's threat model.",
                             "borderline-drop: Torch flaw \u2014 the flaw is not in the model weights."), cr.WARNS
            assert not warns("borderline-drop: Foo portal \u2014 out of scope: no Swiss nexus.",
                             "borderline-drop: Foo portal \u2014 out of scope:no Swiss nexus."), cr.WARNS
            w = warns("borderline-drop: Plesk flaw \u2014 scope:no-plesk, nothing.")
            assert len(w) == 1 and "scope:no-plesk, which is no active rule" in w[0], w
            w = warns("borderline-drop: Webmin CVE-2026-1001 \u2014 scope:no-panels, nothing.")
            assert len(w) == 1 and "CVE-2026-1001 exploited (CVSS 8.7" in w[0], w
            w = warns("borderline-drop: Webmin CVE-2026-1004 \u2014 scope:no-panels, no exploitation found.")
            assert len(w) == 1 and "CVE-2026-1004 critical (CVSS 9.8" in w[0], "a critical is never scoped out"
            w = warns("borderline-drop: Webmin PAM login bypass \u2014 scope:no-panels, nothing.")
            assert len(w) == 1 and "exploited" in w[0], w
            for why in ("not on the threat map", "off-map class", "the vendor is absent from the map",
                        "not in the threat model", "outside our landscape"):
                w = warns(f"borderline-drop: Acme flaw \u2014 {why}.")
                assert len(w) == 1 and "threat model as a reason" in w[0], (why, w)
            assert not warns("borderline-drop: Plesk flaw \u2014 scope:no-plesk.", version="4.156")
            sys.modules["scope_rules"] = None  # the import fails: the rule ids go unchecked, the rest holds
            assert not warns("borderline-drop: Plesk flaw \u2014 scope:no-plesk, nothing.")
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        sys.modules.pop("scope_rules", None)
        if saved is not None:
            sys.modules["scope_rules"] = saved


def test_a_long_or_cross_referencing_sourcing_note_warns_on_this_fires_entries():
    run_id = "2026-12-04T0355Z-intel"
    two = ("CISA lists the flaw as exploited (e.g. in KEV) and the U.S. agency names no actor. "
           "The score is the vendor's [advisory](https://example.com/a.b.c), version 7.2.1 fixed.")
    three = two + " Onapsis reports its own sensor sightings."
    padded = "; ".join(["the vendor bulletin owns the score and the fixed build"] * 12) + "."
    xref = "The vendor owns the score. The mechanism is in an earlier entry."
    rec = {"at": "2026-12-04T04:30:00Z", "run_id": run_id, "type": "update",
           "fields": ["sourcing_note", "body"], "summary": "s"}
    old_rec = dict(rec, run_id="2026-12-01T0355Z-intel")
    es = [{"id": "n2", "run_id": run_id, "sourcing_note": two, "body": "x"},
          {"id": "n3", "run_id": run_id, "sourcing_note": three, "body": "x"},
          {"id": "nw", "run_id": run_id, "sourcing_note": padded, "body": "x"},
          {"id": "nx", "run_id": run_id, "sourcing_note": xref, "body": "x"},
          {"id": "u3", "run_id": "2026-12-01T0355Z-intel", "sourcing_note": three,
           "body": "x", "updates": [rec]},
          {"id": "o3", "run_id": "2026-12-01T0355Z-intel", "sourcing_note": three,
           "body": "x", "updates": [old_rec]}]
    assert cr._sentence_count(two) == 2 and cr._sentence_count(three) == 3
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_reader_text_internals(es, run_id, enforce_v417=True)
        joined = " | ".join(cr.WARNS)
        assert not cr.FAILS
        assert "n3: sourcing_note runs 3 sentences" in joined, joined
        assert "u3: sourcing_note runs 3 sentences" in joined, joined
        assert "nw: sourcing_note runs" in joined and "words" in joined, joined
        assert "nx: sourcing_note says 'an earlier entry'" in joined, joined
        assert "n2:" not in joined and "o3:" not in joined, joined
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_repeated_frontmatter_keys_fail_and_lookalikes_pass():
    dup = ("sources_changed:\n  - id: censys-advisories\n    change: a\n    change: b\n"
           "  - id: x\n    change: c\n")
    assert cr.cm.duplicate_keys(dup) == [(4, "change")]
    assert cr.cm.duplicate_keys("a: 1\nb: 2\na: 3\n") == [(3, "a")]
    assert cr.cm.duplicate_keys("u:\n  - at: 1\n    f:\n      k: 1\n      k: 2\n") == [(5, "k")]
    clean = ("summary: >\n  change: a\n  change: b\nother: 1\n"
             "x:\n  a: 1\ny:\n  a: 2\n"
             "u:\n  - at: 1\n    run_id: r\n  - at: 2\n    run_id: s\n"
             "notes:\n  - 'a: b'\n  - 'a: c'\nt:\n  - T1\n  - T2\n")
    assert cr.cm.duplicate_keys(clean) == []
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        bad = Path(d) / "r.md"
        bad.write_text("---\n" + dup + "---\nbody\n", encoding="utf-8")
        good = Path(d) / "g.md"
        good.write_text("---\n" + clean + "---\nbody\n", encoding="utf-8")
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        try:
            cr.check_frontmatter_duplicate_keys([("runs/r", bad), ("entries/g", good)])
            joined = " | ".join(cr.FAILS)
            assert "runs/r: frontmatter line 4 repeats the key 'change'" in joined, joined
            assert "entries/g" not in joined, joined
        finally:
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_composition_narration_warns_on_this_fires_text_and_summaries():
    run_id = "2026-12-07T0355Z-intel"
    rec = {"at": "2026-12-07T04:30:00Z", "run_id": run_id, "type": "update", "fields": ["body"],
           "summary": "Rapid7 confirmed exploitation. The entry now carries a second action."}
    old = dict(rec, run_id="2026-12-01T0355Z-intel", at="2026-12-01T04:30:00Z",
               summary="The section adds the fixed build.")
    body = ("Main text with the flaws covered here.\n\n## Update — 2026-12-07T04:30:00Z\n\n"
            "The section adds the patch date.\n")
    es = [{"id": "n1", "run_id": run_id, "title": "t", "summary": "The main analysis lists two flaws.",
           "body": "x", "updates": []},
          {"id": "u1", "run_id": "2026-12-01T0355Z-intel", "title": "t", "body": body,
           "updates": [old, rec]},
          {"id": "ok", "run_id": run_id, "title": "Entry point flaw", "summary": "The KEV entry adds it.",
           "body": ("The first action after tunnelling through the controller was a scan. Europol "
                    "announced a new action against the botnet."), "updates": []},
          {"id": "n2", "run_id": run_id, "title": "t", "summary": "x",
           "body": "The detection text and the second action now describe the artifact.", "updates": []},
          {"id": "n3", "run_id": run_id, "title": "t", "summary": "Huntress's hunt for it and a second action.",
           "body": "The first action and the triage advice in this entry still said no fix existed.",
           "updates": []},
          {"id": "n4", "run_id": run_id, "title": "t", "summary": "Removes the old action.",
           "body": "The first action string was a quoted scalar.", "updates": []}]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_reader_text_internals(es, run_id, enforce_v417=True)
        joined = " | ".join(cr.WARNS)
        assert "n1: summary says 'The main analysis'" in joined, joined
        assert "u1: updates[2026-12-07T04:30:00Z].summary says 'The entry now carries'" in joined, joined
        assert "u1: body section 2026-12-07T04:30:00Z says 'The section adds'" in joined, joined
        assert "n2: body says 'the second action now'" in joined, joined
        assert "n3: summary says 'a second action'" in joined, joined
        assert "n3: body says 'The first action and the triage advice'" in joined, joined
        assert "n4: summary says 'Removes the old action'" in joined, joined
        assert "n4: body says 'The first action string'" in joined, joined
        assert "covered here" not in joined, "an updated entry's older main text is not this fire's"
        assert "2026-12-01T04:30:00Z" not in joined and "ok:" not in joined, joined
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()



def test_v4140_narration_forms_warn_and_threat_prose_passes():
    """The phrasings 17 of 20 verifier narration findings of 2026-12-04 to 12-13 carried."""
    run_id = "2026-12-12T0356Z-intel"
    rec = {"at": "2026-12-12T05:00:00Z", "run_id": run_id, "type": "update", "fields": ["body"],
           "summary": "Nestle's statements reach the entry through two outlets."}
    rec2 = dict(rec, summary="The earlier entry told readers to reset passwords; Rapid7 now says more.")
    body = ("Old text.\n\n## Update — 2026-12-12T05:00:00Z\n\n"
            "Synology revised the bulletin, so the 2026-11-29 section now says DSM 6.2 is unfixed.\n")
    es = [{"id": "n1", "run_id": run_id, "title": "t",
           "summary": "The entry's title now describes the water-plant case.",
           "body": "No page cited here shows exploitation. Hosts are checked as described under that flaw's entry.",
           "updates": []},
          {"id": "u1", "run_id": "2026-12-01T0355Z-intel", "title": "t", "body": body, "updates": [rec]},
          {"id": "u2", "run_id": "2026-12-01T0355Z-intel", "title": "t", "body": "Old.", "updates": [rec2]},
          {"id": "n2", "run_id": run_id, "title": "t", "summary": "The entry moves to high priority.",
           "body": "The ASP.NET flaw is covered under the existing entry.", "updates": []},
          {"id": "c1", "run_id": run_id, "title": "t", "summary": "x",
           "body": "The 2026-12-01 section said the affected range was unconfirmed. Rapid7 now lists it.",
           "updates": []},
          {"id": "ok", "run_id": run_id, "title": "Loader writes a Run key",
           "summary": "The loader overwrites the registry entry's value and the .rsrc section carries the payload.",
           "body": ("Each section carries a XOR-encoded blob, and the entry point flaw lets the actor reach "
                    "the console. The registry entry stays after reboot."), "updates": []}]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_reader_text_internals(es, run_id, enforce_v417=True)
        joined = " | ".join(cr.WARNS)
        assert "n1: summary says \"The entry's title\"" in joined, joined
        assert "n1: body says 'cited here'" in joined, joined
        assert "u1: body section 2026-12-12T05:00:00Z says 'the 2026-11-29 section now says'" in joined, joined
        assert "u1: updates[2026-12-12T05:00:00Z].summary says 'reach the entry'" in joined, joined
        assert "u2: updates[2026-12-12T05:00:00Z].summary says 'The earlier entry'" in joined, joined
        assert "n2: summary says 'The entry moves'" in joined, joined
        assert "n2: body says 'the existing entry'" in joined, joined
        assert "ok:" not in joined and "c1:" not in joined, joined
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_an_open_vendor_status_this_fire_wrote_carries_its_date():
    run_id = "2026-12-07T0355Z-intel"
    rec = {"at": "2026-12-07T04:30:00Z", "run_id": run_id, "type": "update",
           "fields": ["summary", "body"], "summary": "s"}
    old = dict(rec, run_id="2026-12-01T0355Z-intel", at="2026-12-01T04:30:00Z", fields=["title"])
    body = ("Axis has no fixed release yet.\n\n## Update — 2026-12-07T04:30:00Z\n\n"
            "Acronis is preparing a fixed build for 1.9.4.\n")
    es = [{"id": "n1", "run_id": run_id, "title": "Exploited, no update yet",
           "headline": "As of 2026-12-04 Microsoft has not released a patch.",
           "summary": "The vendor has no security update yet. The advisory read on 2026-12-04 is at 1.0.",
           "body": "Fixes are pending for 15.0.x. The end-of-life product gets no fix.", "updates": []},
          {"id": "u1", "run_id": "2026-12-01T0355Z-intel", "title": "No patch yet (old title)",
           "summary": "As of 2026-12-07, Axis says it is preparing a fix.", "body": body,
           "updates": [old, rec]},
          {"id": "u2", "run_id": "2026-12-01T0355Z-intel", "title": "No fix yet", "body": "x",
           "updates": [old]},
          {"id": "ok", "run_id": run_id, "title": "Entered through unpatched Exchange servers",
           "summary": "On November 24, 2026 the vendor said no fix is available yet.",
           "body": "No patch applies, because the report describes exposure.", "updates": []}]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_status_as_of(es, run_id)
        joined = " | ".join(cr.WARNS)
        assert not cr.FAILS
        assert "n1: title says 'no update yet'" in joined, joined
        assert "n1: summary says 'no security update yet'" in joined, "the date sits in the next sentence only"
        assert "n1: body says 'Fixes are pending'" in joined, joined
        assert "n1: headline" not in joined, joined
        assert "u1: body section 2026-12-07T04:30:00Z says 'is preparing a fixed build'" in joined, joined
        assert "u1: body says 'no fixed release yet'" in joined, "the record names body"
        assert "u1: title" not in joined and "u1: summary" not in joined, joined
        assert "u2:" not in joined and "ok:" not in joined, joined
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()

def test_status_as_of_reads_kev_state_pending_branches_and_unavailable_fixes():
    # v4.122 (review of the 2026-12-10 fire): three undated changeable states passed
    run_id = "2026-12-10T0355Z-intel"
    es = [{"id": "n1", "run_id": run_id, "title": "t", "updates": [],
           "summary": "CISA's catalogue does not list it. Fixes shipped for 11.2, some branches pending.",
           "body": "Microsoft says the permanent fix is not yet available. It is not in KEV."},
          {"id": "ok", "run_id": run_id, "title": "t", "updates": [],
           "summary": "As of 2026-12-10 CISA's catalogue does not list it.",
           "body": "The release notes list a pending reboot flag. The product is in KEV since 2025."}]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_status_as_of(es, run_id)
        joined = " | ".join(cr.WARNS)
        assert "n1: summary says \"CISA's catalogue does not list\"" in joined, joined
        assert "n1: body says 'fix is not yet available'" in joined, joined
        assert "ok:" not in joined, joined
        assert cr._OPEN_STATUS_RE.search("some branches pending")
        assert cr._OPEN_STATUS_RE.search("not yet listed in KEV")
        # 2026-12-16 retro R3: exploitation and exploit-code states
        for s in ("No source reports exploitation, and CISA does not list it.", "There is no public proof of concept.",
                  "The flaw is not reported exploited."):
            assert cr._OPEN_STATUS_RE.search(s), s
        assert not cr._OPEN_STATUS_RE.search("Exploitation was reported by two vendors.")
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_a_translation_marker_stands_on_a_quotation():
    # 2026-12-27 fire, retro R4: the marker stood on paraphrases in two entries
    run_id = "2026-12-27T1406Z-audit"
    at = "2026-12-27T15:00:00Z"
    es = [{"id": "n1", "run_id": run_id, "updates": [], "summary": "No ransom was paid (translated from German).",
           "body": 'The notice says "no data left" (translated from German). It was stopped (translated from German).'},
          {"id": "u1", "run_id": "2026-12-01T0355Z-intel", "summary": "Old text (translated from French).",
           "updates": [{"at": at, "run_id": run_id, "fields": ["body"]}],
           "body": "Old main text (translated from French).\n\n## Update \u2014 2026-12-27T15:00:00Z\n\n"
                   "The office says \u201cit is over\u201d (translated from French)."}]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_translation_marker(es, run_id)
        joined = " | ".join(cr.WARNS)
        assert "n1: summary has" in joined and joined.count("n1: body has") == 1, joined
        assert "u1" not in joined, "text of earlier fires, and a quoted passage, raise nothing"
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_a_kev_status_the_fire_wrote_rests_on_a_cited_page():
    # v4.122 (2026-12-13 audit retro R2)
    import hashlib
    import tempfile as _tf
    run_id = "2026-12-13T0356Z-intel"
    vendor = "https://vendor.example/advisory/1"
    rec = {"at": "2026-12-13T05:00:00Z", "run_id": run_id, "type": "update", "fields": ["cves"], "summary": "s"}
    kev = [{"id": "CVE-2026-1", "status": ["exploited", "cisa-kev"]}]
    es = [{"id": "new-bare", "run_id": run_id, "cves": kev, "sources": [{"url": vendor}], "updates": []},
          {"id": "new-feed", "run_id": run_id, "cves": kev, "updates": [],
           "sources": [{"url": vendor}, {"url": "https://www.cisa.gov/sites/default/files/feeds/"
                                                 "known_exploited_vulnerabilities.json"}]},
          {"id": "upd", "run_id": "2026-12-01T0355Z-intel", "cves": kev, "sources": [{"url": vendor}],
           "updates": [rec]},
          {"id": "upd-body", "run_id": "2026-12-01T0355Z-intel", "cves": kev, "sources": [{"url": vendor}],
           "updates": [dict(rec, fields=["body"])]},
          {"id": "cached", "run_id": run_id, "cves": kev, "updates": [],
           "sources": [{"url": "https://cert.example/kev-note"}]}]
    old_dir = cr.WORK_DIR
    with _tf.TemporaryDirectory() as d:
        cr.WORK_DIR = Path(d)
        bodies = Path(d) / run_id / "quote-bodies"
        bodies.mkdir(parents=True)
        key = hashlib.sha1(b"https://cert.example/kev-note").hexdigest()[:16]
        (bodies / f"{key}.extract.txt").write_text(
            "CISA added CVE-2026-1 to its Known Exploited Vulnerabilities catalogue.", encoding="utf-8")
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        try:
            cr.check_kev_tags(es, run_id)
            joined = " | ".join(cr.WARNS)
            assert "new-bare: CVE-2026-1 carries cisa-kev" in joined and "upd: CVE-2026-1" in joined, joined
            assert "new-feed:" not in joined and "upd-body:" not in joined and "cached:" not in joined, joined
            assert not cr.FAILS
        finally:
            cr.WORK_DIR = old_dir
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_audit_report_word_figures_match_current_counts():
    # v4.122 (2026-12-13 audit retro R1): three closing-loop findings were
    # word counts the report typed before the last fixes moved them
    import tempfile as _tf
    old_root = cr.ROOT
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries" / "2026-12-10").mkdir(parents=True)
        (root / "entries" / "2026-12-10" / "a.md").write_text(
            "---\ntitle: \"A\"\n---\n" + "word " * 12 + "\n", encoding="utf-8")
        (root / "docs" / "audits").mkdir(parents=True)
        report = root / "docs" / "audits" / "2026-12-13-quality-audit.md"
        report.write_text("Trimmed A (analysis 12/550). Still over: B 1,021/550.\n"
                          "Trimmed to 12/220 words and 13/280 words, 3/100 pages.\n", encoding="utf-8")
        cr.ROOT = root
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        try:
            cr._check_report_word_figures(report)
            joined = " | ".join(cr.WARNS)
            assert "word figure(s) 1,021/550, 13/280 match no entry's current" in joined, joined
        finally:
            cr.ROOT = old_root
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_a_campaign_entry_lists_the_cves_its_analysis_names():
    # v4.122 (v4.111 rule): the 2026-12-10 GT13 record named six tried CVEs, cves[] held two
    run_id = "2026-12-10T0355Z-intel"
    rec = {"at": "2026-12-10T05:00:00Z", "run_id": run_id, "type": "update", "fields": ["body"], "summary": "s"}
    body = "Sensors saw CVE-2026-1001 and CVE-2026-2002 tried.\n\n## Update — 2026-12-10T05:00:00Z\n\nCVE-2026-9009.\n"
    es = [{"id": "t", "kind": "threat", "run_id": run_id, "body": body, "updates": [],
           "cves": [{"id": "CVE-2026-1001"}]},
          {"id": "v", "kind": "vulnerability", "run_id": run_id, "body": body, "updates": [], "cves": []},
          {"id": "i", "kind": "incident", "run_id": "2026-12-01T0355Z-intel", "body": body, "updates": [rec],
           "cves": [{"id": "CVE-2026-1001"}, {"id": "cve-2026-2002"}]},
          {"id": "j", "kind": "incident", "run_id": "2026-12-01T0355Z-intel", "body": body,
           "updates": [dict(rec, fields=["summary"])], "cves": []},
          # A link the text marks as unproven is not a CVE the actor used
          {"id": "u", "kind": "incident", "run_id": run_id, "cves": [], "updates": [],
           "body": "The only reported path is Deník N's unconfirmed link to NemesIIS, CVE-2026-3003, "
                   "which Microsoft fixed.\n\nAnalysts suspect CVE-2026-3003 again.\n"}]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_campaign_cves(es, run_id)
        joined = " | ".join(cr.WARNS)
        assert len(cr.WARNS) == 1 and "t: the analysis names CVE-2026-2002 and cves[]" in joined, joined
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()



def test_a_vulnerability_text_naming_a_cve_batch_lists_it():
    # The 2026-12-13 audit's nginx update named six newly fixed CVEs, cves[] none
    run_id = "2026-12-13T1406Z-audit"
    rec = {"at": "2026-12-13T15:29:53Z", "run_id": run_id, "type": "update", "fields": ["body"], "summary": "s"}
    batch = "nginx 1.31.11 fixes CVE-2026-137663, CVE-2026-141128 and CVE-2026-141132."
    body = ("Like CVE-2025-0001 and CVE-2025-0002 before it.\n\n## Update — 2026-12-02T19:15:56Z\n\n" + batch
            + "\n\n## Update — 2026-12-13T15:29:53Z\n\n" + batch + "\n")
    es = [{"id": "n", "kind": "vulnerability", "run_id": "2026-11-19T0355Z-intel", "body": body, "updates": [rec],
           "cves": [{"id": "CVE-2026-141132"}]},
          {"id": "m", "kind": "vulnerability", "run_id": "2026-11-19T0355Z-intel", "body": body, "updates": [rec],
           "cves": []},
          {"id": "o", "kind": "vulnerability", "run_id": "2026-11-19T0355Z-intel", "body": body,
           "updates": [dict(rec, run_id="2026-12-02T0355Z-intel")], "cves": []},
          # Three names as context (an alternative cause, a precedent) are no batch
          {"id": "p", "kind": "vulnerability", "run_id": run_id, "updates": [], "cves": [],
           "body": "Previdian cannot attribute the attempt to it rather than CVE-2026-12744 and "
                   "CVE-2026-12745. The 2024 bypass CVE-2024-7593 has been in KEV since 24 September 2024.\n"}]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        cr.check_campaign_cves(es, run_id)
        joined = " | ".join(cr.WARNS)
        # two context names in the main analysis and two missing in n's section are fine,
        # m's section of this fire names three, o's sections are another fire's
        assert len(cr.WARNS) == 1 and "m: its section 2026-12-13T15:29:53Z names 3 CVEs" in joined, joined
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def _judge(fn, *args, **kw):
    """(FAILs, WARNs) one check reports."""
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        fn(*args, **kw)
        return list(cr.FAILS), list(cr.WARNS)
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_word_budget_judges_only_entries_of_new_fires_and_the_parts_a_fire_wrote():
    run = "2026-12-26T0355Z-intel"
    long = " ".join(["Word goes here."] * 80)
    base = {"kind": "threat", "priority": "routine", "headline": "H", "summary": long, "updates": [],
            "body": f"{long}\n\n**Defender takeaway:** Decide.\n\n## Update — 2026-12-26T05:00:00Z\n\n{long}\n"}
    new = dict(base, id="2026-12-26/new", run_id=run)
    old = dict(base, id="2026-12-20/old", run_id="2026-12-20T0355Z-intel")
    runs = {"2026-12-20T0355Z-intel": {"prompt_version": "4.158"}, "2026-12-27T0355Z-intel": {"prompt_version": "v4.160"}}
    assert cr._short_entry_ids([new, old], runs, {"run_id": run, "prompt_version": "4.159"}) == {"2026-12-26/new"}
    fails, warns = _judge(cr.check_word_budget, [new, old], run, {"2026-12-26/new"})
    joined = " | ".join(warns)
    assert not fails and "/old" not in joined, joined
    assert "summary is 240 words (bound 45)" in joined and "main analysis is 243 words (bound 100)" in joined, joined
    assert "section 2026-12-26T05:00:00Z is 240 words (bound 80)" in joined, joined
    # above the bound and inside the margin: a note, no warning and no failure
    import contextlib
    import io
    near = dict(new, summary="S.", body=" ".join(["Word goes here."] * 40))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert _judge(cr.check_word_budget, [near], run, {near["id"]}) == ([], [])
    assert "NOTE word-budget: 2026-12-26/new: main analysis is 120 words (bound 100), inside the margin." in out.getvalue()
    assert "PASS word-budget" in out.getvalue(), out.getvalue()


def test_a_later_fire_answers_only_for_what_its_record_made_longer():
    # docs/adr/0066: no published entry is shortened for its length
    run = "2026-12-28T0355Z-intel"
    words = lambda n: " ".join(["Word goes here."] * (n // 3))  # noqa: E731
    long = "The " + " ".join(["long"] * 54) + " sentence ends."
    base = {"id": "2026-12-26/x", "run_id": "2026-12-26T0355Z-intel", "kind": "threat", "priority": "routine", "headline": "H",
            "summary": words(90), "updates": [], "actions": ["Do " + "this " * 90],
            "body": f"{words(180)}\n\n{long}\n\n**Defender takeaway:** Decide."}
    section = "\n\n## Correction \u2014 2026-12-28T05:00:00Z\n\n"
    rec = [{"at": "2026-12-28T05:00:00Z", "run_id": run, "type": "correction", "fields": ["body", "summary", "actions"]}]
    saved = cr._committed_entry, cr._fire_refs

    def judge(published=base, **kw):
        e = dict(base, **{"updates": rec, **kw})
        cr._committed_entry = lambda eid, ref="HEAD": (published, published["body"]) if published else None
        cr._fire_refs = lambda rid: ["HEAD"]
        fails, warns = _judge(cr.check_word_budget, [e], run, {e["id"]})
        assert not fails
        return [w for w in warns if w.startswith("word-budget")]
    try:
        # touched, and no part longer than published: nothing, however long it stands
        assert judge() == []
        assert judge(body=base["body"].replace("Word goes here.", "Word went here.", 1)) == []
        assert judge(body=base["body"].replace("long long", "long", 1), summary=words(60)) == [], "a shorter wording has not grown"
        assert judge(actions=["Do that.", *base["actions"]]) == [], "a published action that moved down is not new"
        # grown: one warning that never asks for a cut in the published text
        # up to 12 words are a note: a necessary correction may find nothing to shorten
        assert judge(body=words(12) + " " + base["body"]) == []
        assert judge(actions=[base["actions"][0] + "and that too"]) == []
        assert judge(body=base["body"].replace("sentence ends", "sentence ends five words later than before")) == []
        warns = judge(body=words(15) + " " + base["body"])
        assert len(warns) == 1 and "main analysis is" in warns[0] and "before this fire" in warns[0], warns
        assert "Shorten what this record added" in warns[0] and "Never cut the published text" in warns[0], warns
        assert "Cut what changes no decision" not in warns[0], warns
        # a new long sentence or action is the record's own text, the published ones beside it are not named
        warns = judge(body=base["body"].replace(words(180), words(90)) + "\n\n" + long.replace("long", "new"))
        assert len(warns) == 1 and "1 sentence(s)" in warns[0] and "The new new" in warns[0], warns
        warns = judge(actions=[*base["actions"], "Then " + "that " * 95])
        assert len(warns) == 1 and "actions[1]" in warns[0], warns
        # an over-long citation label is named where it replaces a short one, a published one is not
        cited = lambda n: base["body"] + " Word ([" + "Publisher " * n + ", 2026-12-26](https://v.example/a))."  # noqa: E731
        warns = judge(dict(base, body=cited(2)), body=cited(20))
        assert len(warns) == 1 and "citation label of" in warns[0], warns
        assert judge(dict(base, body=cited(20)), body=cited(20).replace("v.example/a", "v.example/b")) == []
        # the record's own section is new text, also where the published copy cannot be read
        for published in (base, None):
            warns = judge(published, body=base["body"] + section + words(120))
            assert len(warns) == 1 and "section 2026-12-28T05:00:00Z is 120 words" in warns[0], warns
        # the same text in a new entry of this fire is judged as before
        warns = judge(run_id=run, updates=[])
        assert any("main analysis is" in w and "Cut what changes no decision" in w for w in warns) and len(warns) >= 4, warns
    finally:
        cr._committed_entry, cr._fire_refs = saved


def test_the_budget_replaces_the_older_length_checks():
    run = "2026-12-26T0355Z-intel"
    e = {"id": "2026-12-26/n", "run_id": run, "title": "T", "headline": "H", "summary": "w " * 110, "updates": [],
         "sources": [], "body": "word " * 560 + "([V, 2026-12-26](https://v.example/a))"}
    for ids, n in ((set(), 2), ({"2026-12-26/n"}, 0)):
        _, warns = _judge(cr.check_entry_shape_v417, [e], [e], run, True, slug_rule=False, budgeted=ids)
        assert sum("limit" in w for w in warns) == n, warns


def test_headline_and_summary_state_no_number_the_body_and_fields_lack():
    e = {"headline": "Acme Vigor2962, 3910: 26 of 32 flaws unfixed in 10.1", "body":
         "Vigor3910 has thirty-two flaws, 32 in all, seen by over a thousand sensors on 2026-12-23 "
         "([V, 2026-12-24](https://v.example/2026/26/7000)).",
         "summary": "As of 25 December, 1,000 sensors saw CVE-2026-1111 (CVSS 3.1 9.8) and CVE-2026-2222 on "
                    "23 December and 2026-12-22. Vigor2962 is one of three.",
         "cves": [{"id": "CVE-2026-1111", "cvss": 9.8, "fixed": "10.1"}], "actions": ["Do three things."]}
    assert cr._facts_only_in_the_lead(e) == ["CVE-2026-2222", "2026-12-22", "26"], cr._facts_only_in_the_lead(e)


def test_change_lines_are_judged_from_v4159_on():
    import entry_record as er
    run = "2026-12-26T0355Z-intel"
    rec = {"at": "2026-12-26T05:00:00Z", "run_id": run, "type": "update", "fields": ["body"]}
    e = {"id": "2026-12-20/x", "run_id": "2026-12-20T0355Z-intel", "updates": [rec]}
    saved = er.record_problems
    try:
        er.record_problems = lambda *a, **k: ["the record moves fix and carries no change line",
                                              "the change line is 30 words (bound 25)",
                                              er.Soft("a correction moves fix")]
        fails, warns = _judge(cr.check_change_lines, {"prompt_version": "4.159"}, [e], run)
        assert len(fails) == 1 and "carries no change line" in fails[0], (fails, warns)
        assert len(warns) == 1 and "30 words" in warns[0], "the correction is a NOTE and counts as nothing"
        assert _judge(cr.check_change_lines, {"prompt_version": "4.158"}, [e], run) == ([], [])
    finally:
        er.record_problems = saved


def test_a_change_line_is_scanned_like_any_reader_text():
    run = "2026-12-26T0355Z-intel"
    e = {"id": "2026-12-20/x", "run_id": "r0", "headline": "H", "summary": "S", "body": "B", "updates": [
        {"at": "2026-12-26T05:00:00Z", "run_id": run, "type": "update", "summary": "S",
         "change": {"kind": "check", "line": "As of this run, block 45.77.12.9 \u2014 now."}}]}
    fails, _ = _judge(cr.check_no_iocs, [e])
    assert fails and "45.77.12.9" in fails[0], fails
    _, warns = _judge(cr.check_reader_text_internals, [e], run, True)
    assert any("change line" in w and "em dash" in w for w in warns), warns


def test_a_takeaway_is_optional_beside_actions_from_v4159_on():
    e = {"id": "n", "body": "Text.\n\n**Exposure:** All. Of. Them. Are. Hit.", "actions": ["Install 2.0."]}
    assert _judge(cr.check_labelled_lines, [e], {"n"}, {"prompt_version": "4.159"}) == ([], [])
    fails, _ = _judge(cr.check_labelled_lines, [dict(e, actions=[])], {"n"}, {"prompt_version": "4.159"})
    assert len(fails) == 1 and "no `actions[]`" in fails[0], fails
    fails, warns = _judge(cr.check_labelled_lines, [e], {"n"}, {"prompt_version": "4.158"})
    assert len(fails) == 1 and any("5 sentences" in w for w in warns), (fails, warns)


def test_a_stream_lead_without_a_disposition_warns():
    lead = lambda n, done: {"id": n, "vendor": "Example", "product": "Box", "cves": [{"id": "CVE-2099-10001"}], "disposition": done}  # noqa: E731
    with tempfile.TemporaryDirectory() as d:
        work = Path(d) / "work" / "r1"
        work.mkdir(parents=True)
        assert _judge(cr.check_stream_leads, "r1", Path(d)) == ([], []), "a run before the stream has no file"
        for text, want in ((json.dumps({"leads": [lead("L01", "dropped:gate"), lead("L02", "covered:x")]}), ""), (json.dumps({"leads": []}), ""),
                           (json.dumps({"leads": [lead("L01", "dropped:gate"), lead("L02", None)]}), "L02 Example Box (CVE-2099-10001)"), ("{", "cannot be read")):
            (work / "cve-stream.json").write_text(text, encoding="utf-8")
            fails, warns = _judge(cr.check_stream_leads, "r1", Path(d))
            assert not fails and len(warns) == bool(want) and want in " ".join(warns), (text, warns)


def test_a_fire_that_could_not_read_the_rules_does_not_look_quiet():
    """The loader's own text, once, and no line that says all is settled. Read in the fire, or damaged since."""
    import vuln_known as vk
    said = "vulnerability-rules.yaml: line 7: rule 'x': 'explioted' is no word of a rule"

    def broken():
        raise ValueError(said)

    def judged(doc) -> tuple[list[str], list[str]]:
        with tempfile.TemporaryDirectory() as d:
            work = Path(d) / "work" / "r1"
            work.mkdir(parents=True)
            (work / "cve-stream.json").write_text(json.dumps(doc), encoding="utf-8")
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            try:
                cr.check_stream_leads("r1", Path(d))
                cr.check_rule_admissions("r1", Path(d), [])
                assert not cr.FAILS
                return list(cr.WARNS), list(cr.PASSES)
            finally:
                cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    warns, passes = judged({"leads": [], "due": [], "rules_error": said})
    assert len(warns) == 1 and said in warns[0] and "stream r1 --again" in warns[0] and "vuln.py check" in warns[0] and not passes, (warns, passes)
    before = vk.shipped_rules
    try:
        vk.shipped_rules = broken
        warns, passes = judged({"leads": [], "due": []})
        assert len(warns) == 1 and said in warns[0] and not passes, (warns, passes)
    finally:
        vk.shipped_rules = before
    assert judged({"leads": [], "due": []})[0] == [] and len(judged({"leads": [], "due": []})[1]) == 2


def test_a_computed_advisory_needs_an_entry_or_a_reason_to_wait():
    row = lambda n, state, wait=None: {"id": f"adv-0000000{n}", "component": "Example Gateway", "state": state, "wait": wait, "cves": [{"id": "CVE-2099-10001"}]}  # noqa: E731
    entry = lambda run, *ids: {"id": "2099-01-01/x", "run_id": run, "updates": [], "rule_advisory": {"ids": list(ids)} if ids else None}  # noqa: E731
    with tempfile.TemporaryDirectory() as d:
        work = Path(d) / "work" / "r1"
        work.mkdir(parents=True)
        assert _judge(cr.check_rule_advisories, "r1", Path(d), []) == ([], []), "no product, no file"
        for rows, entries, want in (
                ([], [], ""), ([row(1, "new")], [entry("r1", "adv-00000001")], ""), ([row(1, "new")], [entry("r1")], "adv-00000001 Example Gateway (CVE-2099-10001)"),
                ([row(1, "changed")], [entry("r0", "adv-00000001")], "without an entry of this fire"),
                ([row(1, "changed")], [{**entry("r0", "adv-00000001"), "updates": [{"run_id": "r1", "type": "update"}]}], ""),
                ([row(1, "waiting", {"run": "r1"}), row(2, "written")], [], ""), ([row(1, "waiting", {"run": "r0"})], [], "adv-00000001"),
                ([row(n % 10, "new", {"run": "r1"}) for n in range(10)] + [row(1, "new")], [], "")):
            (work / "advisories.json").write_text(json.dumps({"advisories": rows}), encoding="utf-8")
            fails, warns = _judge(cr.check_rule_advisories, "r1", Path(d), entries)
            assert not fails and len(warns) == bool(want) and want in " ".join(warns), (rows, warns)
        (work / "advisories.json").write_text("{", encoding="utf-8")
        assert "cannot be read" in _judge(cr.check_rule_advisories, "r1", Path(d), [])[1][0]


def test_a_rule_advisory_block_needs_a_row_of_this_fire():
    # an invented block took an entry past the relevance gate on a profile without products, where no file exists
    entry = lambda run, *ids, **more: {"id": "2099-01-01/x", "run_id": run, "updates": [], "rule_advisory": {"ids": list(ids)}, **more}  # noqa: E731
    later = {"updates": [{"run_id": "r1", "type": "update"}]}
    row = {"id": "adv-00000001", "component": "Example Gateway", "state": "new", "wait": None, "cves": [{"id": "CVE-2099-10001"}]}
    saved = cr.ROOT, cr._fire_refs, cr._committed_entry
    try:
        with tempfile.TemporaryDirectory() as d:
            work = Path(d) / "work" / "r1"
            work.mkdir(parents=True)
            cr.ROOT, cr._fire_refs = Path(d), lambda run: ["base"]
            before: list = []
            cr._committed_entry = lambda entry_id, ref="HEAD": ({"rule_advisory": {"ids": before}} if before else {}, "")
            judge = lambda e: _judge(cr.check_rule_advisories, "r1", Path(d), [e])  # noqa: E731
            for text, why in ((None, "does not have"), (json.dumps({"advisories": []}), "no row there"), ("{", "cannot be read"), ("[]", "cannot be read"),
                              (json.dumps({"advisories": [row]}), "no row there")):
                if text is not None:
                    (work / "advisories.json").write_text(text, encoding="utf-8")
                before[:] = []
                for e in (entry("r1", "adv-0000dead"), entry("r0", "adv-0000dead", **later)):
                    fails, _ = judge(e)
                    assert len(fails) == 1 and "adv-0000dead" in fails[0] and why in fails[0], (text, fails)
                assert not judge(entry("r0", "adv-0000dead"))[0], "an entry this fire did not touch"
                before[:] = ["adv-0000dead"]
                assert not judge(entry("r0", "adv-0000dead", **later))[0], "an id an earlier fire's file gave"
                assert "adv-0000beef" in judge(entry("r0", "adv-0000dead", "adv-0000beef", **later))[0][0]
            assert _judge(cr.check_rule_advisories, "r1", Path(d), [entry("r1", "adv-00000001")]) == ([], [])
    finally:
        cr.ROOT, cr._fire_refs, cr._committed_entry = saved


BLOCK = {"ids": ["due-1a2b3c4d"], "rule": "score", "family": "network-edge", "computed_at": "2026-12-28T03:57Z"}


def test_the_block_of_a_rule_admitted_entry_is_checked():
    import vuln_rules as vr
    problems = lambda block, **more: cr.cm.rule_admission_problems({"kind": "vulnerability", "cves": [{"id": "CVE-2099-1"}], "rule_admission": block, **more})  # noqa: E731
    assert cr.cm.ENTRY_DEFAULTS["rule_admission"] is None and set(BLOCK) == set(cr.cm.RULE_ADMISSION_KEYS)
    assert not problems(BLOCK) and not problems(None) and not cr.cm.rule_admission_problems({}), "an entry that triage admitted has none"
    assert not problems({**BLOCK, "ids": ["due-1a2b3c4d", "due-0000beef"], "rule": "exploited"}, kind="threat"), "the entry that covers the flaw can be of another kind"
    assert all(not problems({**BLOCK, "rule": r["name"]}) for r in vr.load_rules().all), "every rule of the file"
    assert not problems({**BLOCK, "family": None}), "a rule can admit a product that is in no group"
    for bad in ([], "due-1a2b3c4d", {**BLOCK, "ids": []}, {**BLOCK, "ids": ["due-1a2b3c4d"] * 2}, {**BLOCK, "ids": ["adv-1a2b3c4d"]}, {**BLOCK, "ids": "due-1a2b3c4d"},
                {**BLOCK, "rule": "relevant"}, {**BLOCK, "family": ""}, {**BLOCK, "family": "Network Edge"}, {**BLOCK, "computed_at": "yesterday"},
                {**BLOCK, "priority": "high"}, {k: v for k, v in BLOCK.items() if k != "family"}):
        assert problems(bad), bad
    assert any("cves" in p for p in problems(BLOCK, cves=[])), "the rule reads a CVE record"
    # a rule that left the file stays the name of an old entry when the history holds it, and a file that cannot be read refuses nothing
    names, cr.cm.rule_names = cr.cm.rule_names, None
    try:
        for have, good in ((frozenset({"gone-rule"}), True), (frozenset(), False), (None, True)):
            cr.cm.rule_names = lambda: have
            assert bool(problems({**BLOCK, "rule": "gone-rule"})) is not good
    finally:
        cr.cm.rule_names = names
    # an entry with a bad block fails as a whole
    assert any("rule_admission.rule" in e for e in cr.cm.validate_entry({"id": "x", "rule_admission": {**BLOCK, "rule": "x"}}, {}))


def test_a_due_finding_needs_an_entry_or_a_word():
    due = lambda n, word=None, **more: {"id": f"due-0000000{n}", "vendor": "Example", "product": "Gateway", "cves": [f"CVE-2099-1000{n}"], "disposition": word, "wait": None, **more}  # noqa: E731
    entry = lambda run, *ids, **more: {"id": "2099-01-01/x", "run_id": run, "updates": [], "cves": [{"id": "CVE-2099-10001"}], "rule_admission": {"ids": list(ids)} if ids else None, **more}  # noqa: E731
    two = {"cves": ["CVE-2099-10001", "CVE-2099-10002"]}
    with tempfile.TemporaryDirectory() as d:
        work = Path(d) / "work" / "r1"
        work.mkdir(parents=True)
        judge = lambda entries: _judge(cr.check_rule_admissions, "r1", Path(d), entries)  # noqa: E731
        assert judge([]) == ([], []), "a run before the stream has no file"
        for rows, entries, want in (
                (None, [], ""), ([], [], ""), ([due(1)], [entry("r1", "due-00000001")], ""), ([due(1)], [entry("r1")], "due-00000001 Example Gateway (CVE-2099-10001)"),
                ([due(1)], [entry("r0", "due-00000001")], "due-00000001"), ([due(1)], [entry("r0", "due-00000001", updates=[{"run_id": "r1", "type": "update"}])], ""),
                ([due(1, "wait"), due(2, "covered"), due(3, "mismatch"), due(4, "scope"), due(5, "rule-no-longer-met")], [], ""),
                # an entry settles it only when every CVE of the finding stands in an entry
                ([due(1, **two)], [entry("r1", "due-00000001")], "2099-01-01/x lacks CVE-2099-10002"), ([due(1, "entry:2099-01-01/x", **two)], [entry("r1", "due-00000001")], "2099-01-01/x lacks CVE-2099-10002"),
                ([due(1, **two)], [entry("r1", "due-00000001"), entry("r0", id="2099-01-01/y", cves=[{"id": "CVE-2099-10002"}])], ""),
                ([due(1, "wait", **two)], [entry("r1", "due-00000001")], ""),
                ([due(1, "entry:2099-01-01/x")], [entry("r1", "due-00000001")], ""), ([due(1, "entry:2099-01-01/gone")], [entry("r0")], "due-00000001"),
                ([due(1, "update:2099-01-01/x")], [entry("r0")], "")):
            (work / "cve-stream.json").write_text(json.dumps({"leads": [], **({"due": rows} if rows is not None else {})}), encoding="utf-8")
            fails, warns = judge(entries)
            assert not fails and len(warns) == bool(want) and want in " ".join(warns), (rows, entries, warns)
        assert "covered|wait|mismatch" in _judge(cr.check_rule_admissions, "r1", Path(d), [])[1][0]
        (work / "cve-stream.json").write_text("{", encoding="utf-8")
        assert "cannot be read" in judge([])[1][0]


def test_a_rule_admission_block_needs_a_finding_of_this_fire():
    entry = lambda run, *ids, **more: {"id": "2099-01-01/x", "run_id": run, "updates": [], "cves": [{"id": "CVE-2099-10001"}], "rule_admission": {"ids": list(ids)}, **more}  # noqa: E731
    later = {"updates": [{"run_id": "r1", "type": "update"}]}
    row = {"id": "due-00000001", "vendor": "Example", "product": "Gateway", "disposition": "wait", "cves": ["CVE-2099-10001"]}
    saved = cr.ROOT, cr._fire_refs, cr._committed_entry
    try:
        with tempfile.TemporaryDirectory() as d:
            work = Path(d) / "work" / "r1"
            work.mkdir(parents=True)
            cr.ROOT, cr._fire_refs = Path(d), lambda run: ["base"]
            before: list = []
            cr._committed_entry = lambda entry_id, ref="HEAD": ({"rule_admission": {"ids": before}} if before else {}, "")
            judge = lambda e: _judge(cr.check_rule_admissions, "r1", Path(d), [e])  # noqa: E731
            for text, why in ((None, "does not have"), (json.dumps({"leads": []}), "no finding there"), ("{", "cannot be read"), ("[]", "cannot be read"),
                              (json.dumps({"leads": [], "due": [row]}), "no finding there")):
                if text is not None:
                    (work / "cve-stream.json").write_text(text, encoding="utf-8")
                before[:] = []
                for e in (entry("r1", "due-0000dead"), entry("r0", "due-0000dead", **later)):
                    fails, _ = judge(e)
                    assert len(fails) == 1 and "due-0000dead" in fails[0] and why in fails[0], (text, fails)
                assert not judge(entry("r0", "due-0000dead"))[0], "an entry this fire did not touch"
                before[:] = ["due-0000dead"]
                assert not judge(entry("r0", "due-0000dead", **later))[0], "an id an earlier fire's file gave"
                assert "due-0000beef" in judge(entry("r0", "due-0000dead", "due-0000beef", **later))[0][0]
            assert _judge(cr.check_rule_admissions, "r1", Path(d), [entry("r1", "due-00000001")]) == ([], [])
            (work / "cve-stream.json").write_text(json.dumps({"leads": [], "due": [], "due_carried": [{**row, "disposition": None}]}), encoding="utf-8")
            assert _judge(cr.check_rule_admissions, "r1", Path(d), [entry("r1", "due-00000001")]) == ([], []), "one over the bound, written early"
            assert _judge(cr.check_rule_admissions, "r1", Path(d), []) == ([], []), "it waits for the next fire"
            # the block of the profile's own rule is another check's
            assert judge({"id": "2099-01-01/y", "run_id": "r1", "updates": [], "rule_advisory": {"ids": ["adv-0000dead"]}}) == ([], [])
    finally:
        cr.ROOT, cr._fire_refs, cr._committed_entry = saved


def test_what_the_stream_read_counts_as_an_attempt():
    sources = {"sources": [{"id": i, "tier": "essential", "status": "active"} for i in ("enisa-euvd", "cisa-kev")]}
    run = lambda *quiet: {"kind": "intel", "sub_agents": {"S1": {"sources_attempted": ["cisa-kev"]}}, "probe": {"quiet": list(quiet)}}  # noqa: E731
    assert not _judge(cr.check_essential_coverage, run("enisa-euvd"), sources)[1]
    assert "enisa-euvd" in _judge(cr.check_essential_coverage, run(), sources)[1][0]
    assert "enisa-euvd" in _judge(cr.check_essential_coverage, {**run(), "probe": None}, sources)[1][0]


def test_the_rule_in_the_block_is_the_rule_of_the_finding():
    entry = lambda rule, *ids: {"id": "2099-01-01/x", "run_id": "r1", "updates": [], "cves": [{"id": "CVE-2099-10001"}], "rule_admission": {"ids": list(ids), "rule": rule}}  # noqa: E731
    row = lambda n, **more: {"id": f"due-0000000{n}", "vendor": "Example", "product": "Gateway", "disposition": None, "cves": ["CVE-2099-10001"], **more}  # noqa: E731
    one, two, three = "due-00000001", "due-00000002", "due-00000003"
    with tempfile.TemporaryDirectory() as d:
        work = Path(d) / "work" / "r1"
        work.mkdir(parents=True)
        (work / "cve-stream.json").write_text(json.dumps({"leads": [], "due": [row(1, rule="rule-a"), row(2, rule="rule-b")], "due_carried": [row(3)]}), encoding="utf-8")
        judge = lambda e: _judge(cr.check_rule_admissions, "r1", Path(d), [e])  # noqa: E731
        for good in (entry("rule-a", one, two), entry("rule-b", one, two)):
            assert judge(good) == ([], []), "an entry with two findings names the rule of one"
        fails, warns = judge(entry("rule-c", one, two))
        assert not fails and len(warns) == 1 and "'rule-c'" in warns[0] and "rule-a" in warns[0] and "Copy `rule`" in warns[0]
        assert judge(entry("rule-c", one, two, three)) == ([], []), "a finding without a rule on record settles nothing"


def test_a_closed_backlog_row_names_an_entry_that_exists():
    old = "| 2026-12-01 | **A.** | ~~published~~ as `2026-12-01/gone` by `r0`. |"
    text = lambda *rows: "## Open\n\n| 2026-12-26 | r | see `2026-12-01/no-check-here` |\n\n## Struck\n\n" + "\n".join(rows) + "\n"  # noqa: E731
    entries = [{"id": "2026-12-26/here", "merged_from": ["2026-12-20/folded"]}]
    with tempfile.TemporaryDirectory() as d:
        assert _judge(cr.check_backlog_ids, "r1", Path(d), entries, None) == ([], []), "no file"
        (Path(d) / "state").mkdir()
        for row, want in (("~~published~~ as `2026-12-26/here`, the other in `2026-12-20/folded` by `r1`.", ""), ("~~struck~~, no entry.", ""),
                          ("~~published~~ as `2026-12-26/not-here`.", "`2026-12-26/not-here`")):
            (Path(d) / cr.BACKLOG).write_text(text(f"| 2026-12-26 | **B**, see `2026-12-02/item-cell`. | {row} |", old), encoding="utf-8")
            fails, warns = _judge(cr.check_backlog_ids, "r1", Path(d), entries, text(old))
            assert not fails and len(warns) == bool(want) and want in " ".join(warns), (row, warns)
        assert _judge(cr.check_backlog_ids, "r1", Path(d), entries, None) == ([], []), "without git only rows that name the run"
        assert "gone" in _judge(cr.check_backlog_ids, "r0", Path(d), entries, None)[1][0]


def test_page_checks_read_a_covered_sentence_on_the_page_that_covers_it():
    # R4 M1: one unreadable page among the sources switched the check off, and a
    # value on another page of the entry passed as if its citation carried it
    import hashlib
    saved = (cr.WORK_DIR, cr._CACHE_ONLY)
    a, b, c = "https://a.example/advisory-1", "https://b.example/advisory-2", "https://c.example/unread-3"
    pages = {a: "CVE-2026-1111 is fixed in 4.1.7. ", b: "CVE-2026-3333 is fixed in 5.5.5. "}

    def judge(body: str) -> tuple[list[str], list[str]]:
        e = {"id": "2026-12-26/x", "run_id": "r1", "body": body, "updates": [], "sources": [{"url": u} for u in (a, b, c)]}
        out = []
        for check, kw in ((cr.check_citation_tokens, {"updated_ids": set()}), (cr.check_citation_cves, {})):
            fails, warns = _judge(check, [e], "r1", skip=False, **kw)
            out.append(fails + warns)
        return tuple(out)

    with tempfile.TemporaryDirectory() as d:
        cr.WORK_DIR, cr._CACHE_ONLY = Path(d), True
        try:
            (Path(d) / "r1" / "quote-bodies").mkdir(parents=True)
            for u, t in pages.items():
                key = hashlib.sha1(u.encode()).hexdigest()[:16]
                (Path(d) / "r1" / "quote-bodies" / f"{key}.extract.txt").write_text(f"<!-- {u} -->\n" + t * 40)
            end_a, end_c = f"It is severe ([A, 2026-12-01]({a})).", f"It is severe ([C, 2026-12-01]({c}))."
            assert judge(f"CVE-2026-1111 is fixed in 4.1.7. {end_a}") == ([], []), "on the covering page"
            tokens, cves = judge(f"CVE-2026-3333 is fixed in 5.5.5. {end_a}")
            assert len(tokens) == len(cves) == 1 and all(f"cite that page: {b}" in x for x in tokens + cves), (tokens, cves)
            tokens, cves = judge(f"CVE-2026-2222 is fixed in 9.9.9. {end_a}")
            assert len(tokens) == len(cves) == 1 and "9.9.9" in tokens[0] and "CVE-2026-2222" in cves[0], (tokens, cves)
            assert "cite that page" not in tokens[0] + cves[0]
            assert judge(f"CVE-2026-2222 is fixed in 9.9.9. {end_c}") == ([], []), "the covering page is unread"
            assert judge(f"**Exposure:** CVE-2026-3333 below 5.5.5. {end_a}") == ([], []), "a labelled line restates"
            assert len(judge(f"**Exposure:** All below 9.9.9. {end_a}")[0]) == 1
            assert judge("No citation covers 6.6.6 here.") == ([], [])
        finally:
            cr.WORK_DIR, cr._CACHE_ONLY = saved


def _run_warns(check, *args, **kw):
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        check(*args, **kw)
        return list(cr.WARNS), list(cr.FAILS)
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_multi_source_with_credibility_2_warns_and_never_fails():
    def e(i, verification, cred):
        return {"id": i, "kind": "threat", "verification": verification,
                "classification": {"reliability": "B", "credibility": cred}}
    es = [e("bad", "multi-source", "2"), e("bad-int", "multi-source", 2), e("ok1", "multi-source", "1"),
          e("ok2", "single-source", "2"), e("ok3", "multi-source", "3"), {"id": "none", "verification": "multi-source"}]
    warns, fails = _run_warns(cr.check_source_label, es, enforce=True)
    assert not fails and [w.split(": ")[1] for w in warns] == ["bad", "bad-int"], (warns, fails)
    assert "relabel it `single-source`" in warns[0] and "name that party" in warns[0]
    assert _run_warns(cr.check_source_label, es, enforce=False) == ([], [])


def test_a_score_names_its_cvss_version():
    d = cr.cvss_version_defect
    assert d({"cvss": "9.8", "cvss_version": "3.1"}) is None and d({"cvss": None}) is None
    assert "add `cvss_version`" in d({"cvss": "9.8"})
    assert "add `cvss_version`" in d({"cvss": "9.8", "cvss_version": None})
    assert "quoted" in d({"cvss": "9.8", "cvss_version": 3.1}) and "none of" in d({"cvss": "9.8", "cvss_version": "v3"})
    assert "without a score" in d({"cvss": None, "cvss_version": "4.0"})
    es = [{"id": "new", "cves": [{"id": "CVE-2026-1", "cvss": "9.8"}, {"id": "CVE-2026-2", "cvss": "7.5"},
                                 {"id": "CVE-2026-3", "cvss": "7.5", "cvss_version": "4.0"}, {"id": "CVE-2026-4", "cvss": None}]}]
    warns, fails = _run_warns(cr.check_cvss_version, es, enforce=True)
    assert not fails and len(warns) == 1 and "CVE-2026-1, CVE-2026-2: a score" in warns[0], (warns, fails)
    assert _run_warns(cr.check_cvss_version, es, enforce=False) == ([], [])


def test_the_review_checks_judge_new_entries_of_new_runs_only():
    """End to end: the gate on a fixture store, by the run's prompt version."""
    import contextlib
    import io
    run_id = "2026-12-27T0355Z-intel"
    row = '  - id: CVE-2026-1\n    cvss: "9.8"\n    epss: null\n    status: [exploited]\n'
    entry = ("---\nschema: 1\nid: 2026-12-27/{0}\nkind: threat\nrun_id: {1}\ntitle: T\nverification: multi-source\n"
             "classification:\n  reliability: B\n  credibility: \"2\"\nsources:\n"
             "  - url: https://www.cve.org/CVERecord?id=CVE-2026-1111\n    publisher: P\n    role: primary\ncves:\n{2}{3}---\nBody.\n")
    for version, want in (("v4.163", 1), ("v4.162", 0)):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for sub in ("entries/2026-12-27", "runs/2026-12-27", "entities"):
                (root / sub).mkdir(parents=True)
            (root / "entities" / "registry.yaml").write_text("entities: []\n", encoding="utf-8")
            (root / "entries/2026-12-27/new.md").write_text(entry.format("new", run_id, row, ""), encoding="utf-8")
            (root / "entries/2026-12-27/old.md").write_text(entry.format("old", "2026-12-26T0355Z-intel", row, (
                f"updates:\n  - at: 2026-12-27T04:00:00Z\n    run_id: {run_id}\n    type: update\n    summary: S.\n"
                "    fields: [body]\n")), encoding="utf-8")
            (root / "runs/2026-12-27" / f"{run_id}.md").write_text(
                f"---\nrun_id: {run_id}\nkind: intel\nprompt_version: {version}\nstarted: 2026-12-27T03:55:00Z\n---\nNotes.\n",
                encoding="utf-8")
            cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
            saved = cr._CACHE_ONLY
            cr._CACHE_ONLY = True
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    cr.run_checks(run_id, all_mode=False, skip_build_tests=True, skip_link_check=True, content_root=root)
                for check in ("source-label", "cvss-version"):
                    hits = [w for w in cr.WARNS if w.startswith(check)]
                    assert len(hits) == want and all("2026-12-27/new" in h for h in hits), (version, check, hits)
                # the CVE record exception reads the version of the run that first published the entry
                cited = {m.split(" cites ")[0].split("/")[-1]: m for m in cr.FAILS if m.startswith("blocked-source")}
                assert ("never primary" in cited["new"]) == bool(want) and "derived data sheets" in cited["old"], (version, cited)
                assert not [m for m in cr.WARNS + cr.FAILS if "epss" in m.lower()], "nothing asks for an EPSS value"
            finally:
                cr._CACHE_ONLY = saved
                cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


_DROP_FINDINGS = """items:
  - title: "Acme broker login bypass"
    cves: [CVE-2026-3001]
    cve_table:
      - { cve: CVE-2026-3001, product: "Acme broker", cvss: "9.6", vector: "AV:N/PR:N", type: "login bypass", exploited: "none reported" }
  - title: "ServiceDesk sandbox escape"
    cves: [CVE-2026-3002]
    cve_table:
      - { cve: CVE-2026-3002, product: "ServiceDesk", cvss: "9.3", kev: false, exploited: "contradicted: the record says limited exploitation" }
      - { cve: CVE-2026-3003, product: "ServiceDesk", kev: "yes, added 2026-12-09", exploited: "" }
      - { cve: CVE-2026-3004, product: "ServiceDesk", exploited: "no exploitation reported, SSVC exploitation none" }
"""


def _drop_store(d, triage=None, body=None, version="v4.163"):
    root = Path(d)
    run_id = "2026-12-27T0355Z-intel"
    work = root / "work" / run_id
    work.mkdir(parents=True)
    (work / "findings.S1.yaml").write_text(_DROP_FINDINGS, encoding="utf-8")
    if triage is not None:
        (work / "triage.json").write_text(json.dumps(triage), encoding="utf-8")
    if body is not None:
        (root / "runs" / "2026-12-27").mkdir(parents=True)
        (root / "runs" / "2026-12-27" / f"{run_id}.md").write_text(
            f"---\nrun_id: {run_id}\nprompt_version: {version}\n---\n{body}\n", encoding="utf-8")
    return root, run_id


def _drops_command(root, run_id):
    import contextlib
    import io
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = cr.report_drops(run_id, root)
    return code, out.getvalue()


def test_the_drop_check_runs_on_triage_before_the_run_record_exists():
    reason = "no exploitation or proof of concept"
    shapes = [{"drops": {"S1#1": f"Acme broker CVE-2026-3001: {reason}"}},
              {"drops": {"S1#1": reason}},
              {"dropped": [{"item": "S1#1", "reason": reason, "reopen": "exploitation"}]},
              {"dropped": [{"src": "S1.1", "title": "Acme broker CVE-2026-3001", "reason": reason}]},
              {"borderline_drops": [f"borderline-drop: Acme broker CVE-2026-3001 \u2014 {reason}"]},
              {"borderline_drops": [f"Acme broker CVE-2026-3001 (S1): {reason}"]},
              {"candidates": [{"id": "S1#1", "disposition": "drop", "reason": reason}, {"id": "S1#2", "disposition": "new"}]}]
    for triage in shapes:
        with tempfile.TemporaryDirectory() as d:
            root, run_id = _drop_store(d, triage)
            code, out = _drops_command(root, run_id)
            assert code == 0 and out.count("QUESTION") == 1 and "1 drop(s) read, 1 questioned, 0 without" in out, (triage, out)
            # the same drop, logged later: the gate says the same words
            logged = [("borderline-drop", f"Acme broker CVE-2026-3001 \u2014 {reason}. Reopen on exploitation.")]
            gate = cr.drop_problems(logged, run_id, root)
            assert len(gate) == 1 and gate[0].split(" is dropped on ")[1] in out, (gate, out)


def test_the_drop_check_reads_the_auth_field_and_an_authentication_bypass():
    """2026-12-27: three authentication bypasses scored 9.1 to 9.8 were dropped
    unquestioned. Their rows said `auth: "none"` and carried no vector string."""
    def rows(summary="A flaw.", title="Acme gateway flaw", **row):
        row = {"cve": "CVE-2026-4001", "cvss": "9.8", "vector": "network", "type": "remote code execution"} | row
        with tempfile.TemporaryDirectory() as d:
            work = Path(d) / "work" / "R"
            work.mkdir(parents=True)
            (work / "findings.S1.yaml").write_text(json.dumps(
                {"items": [{"title": title, "summary": summary, "cve_table": [row]}]}), encoding="utf-8")
            return [r[0] for r in cr._unauthenticated_criticals("R", Path(d))[0]]
    # the field alone says it, in the wordings of December's findings files
    for auth in ("none", "None", "no", "none (PR:N)", "none, no user interaction", "none (needs an empty or unset HMAC key)",
                 "none if modules enabled and externally accessible", "no login", "not required", "not needed", "pre-auth",
                 "anonymous"):
        assert rows(auth=auth) == ["CVE-2026-4001"], auth
    # a field that says a login is needed, or says nothing, is no such statement
    for auth in ("none stated", "none specified", "none disclosed", "not specified", "not disclosed", "unspecified", "none known", "not stated", "unknown", "n/a", "", None, "low", "required", "authenticated (low privilege)",
                 "administrator", "valid brokered account", "Viewer role or anonymous Viewer", "no information"):
        assert rows(auth=auth) == [], auth
    # a bypass needs no login by its nature, unless its row says that it does
    for kind in ("authentication bypass", "auth bypass (hard-coded key)", "auth-bypass", "missing authentication (CWE-306)",
                 "bypass of authentication in the API"):
        for auth in ("none", "none stated", "none specified", "none disclosed", "not stated", "not specified", "not disclosed", "unspecified", "unknown",
                     "", None):
            assert rows(type=kind, auth=auth) == ["CVE-2026-4001"], (kind, auth)
        for auth in ("low", "required", "valid brokered account", "authenticated (low privilege)", "Backup Viewer"):
            assert rows(type=kind, auth=auth) == [], (kind, auth)
    assert rows(title="Acme gateway: three critical authentication bypasses", type="hard-coded key") == ["CVE-2026-4001"]
    assert rows(type="authorization bypass") == [], "that attacker may hold an account"
    # the other conditions stand: score, network path, control of the product
    for row in ({"cvss": "8.9"}, {"vector": "adjacent network"}, {"vector": "AV:L/AC:L/PR:N/UI:N"}, {"vector": "AV:N/AC:L/PR:L/UI:N"},
                {"vector": "n/s", "type": "code execution"}, {"type": "denial of service"}):
        assert rows(auth="none", **row) == [], row

    findings = {"items": [{
        "title": "Apinizer API Gateway before 2027.01.02: three critical authentication bypasses",
        "summary": "Three flaws, all network-reachable without privileges or user interaction by their CVSS 3.1 vectors.",
        "cves": [f"CVE-2026-16{n}" for n in ("0189", "0190", "0191")],
        "cve_table": [{"cve": f"CVE-2026-16{n}", "cvss": score, "type": f"auth bypass ({why})", "vector": "network", "auth": "none"}
                      for n, score, why in (("0191", "9.8", "hard-coded key"), ("0190", "9.4", "missing authentication"),
                                            ("0189", "9.1", "signature verification"))]}]}
    triage = ("CVE-2026-160189 CVE-2026-160190 CVE-2026-160191 Apinizer API gateway: the CNA records name authentication bypass only, "
              "state no anonymous path to admin control, no precondition or mechanism detail, no proof of concept, no exploitation and "
              "no vendor release note; niche Turkish product with no known use here. Reopen on exploitation, a public proof of concept "
              "or a Swiss operator.")
    logged = ("- borderline-drop: Apinizer API gateway CVE-2026-160189, CVE-2026-160190 and CVE-2026-160191 \u2014 the CNA records name a "
              "weakness class for each (signature verification, missing authentication, hard-coded key) and versions before 2027.01.02 "
              "as affected, with no proof of concept, exploitation or vendor note, and no known use here. Reopen on exploitation.")
    named = "- borderline-drop: Apinizer CVE-2026-160191 \u2014 "
    for drops, body, count in (({"S1#1": triage}, None, 1), ({}, logged, 1),
                               ({}, named + "needs the token plugin, a non-default setting, no exploitation.", 0),
                               ({}, named + "only an install that keeps the default admin password, no exploitation.", 0)):
        with tempfile.TemporaryDirectory() as d:
            root, run_id = _drop_store(d, {"drops": drops}, body)
            (root / "work" / run_id / "findings.S1.yaml").write_text(json.dumps(findings), encoding="utf-8")
            code, out = _drops_command(root, run_id)
            assert code == 0 and f"1 drop(s) read, {count} questioned" in out, out
            assert not count or "CVE-2026-160191 (CVSS 9.8)" in out and "name the precondition" in out, out


def test_the_drop_command_names_missing_reasons_and_missing_files():
    with tempfile.TemporaryDirectory() as d:
        root, run_id = _drop_store(d)
        code, out = _drops_command(root, run_id)
        assert code == 2 and "no drop found" in out, out
    with tempfile.TemporaryDirectory() as d:
        root, run_id = _drop_store(d, {"drops": ["S1#1 broker", "Quiet portal: needs a valid account"], "publish": {"S1#2": {}}})
        code, out = _drops_command(root, run_id)
        assert code == 0 and "NO REASON for 1 drop(s)" in out and "S1#1 broker" in out and "QUESTION" not in out, out
    with tempfile.TemporaryDirectory() as d:  # the logged line settles the triage row of the same CVE
        root, run_id = _drop_store(d, {"drops": {"S1#1": "Acme CVE-2026-3001: no exploitation"}},
                                   "- borderline-drop: Acme CVE-2026-3001 \u2014 needs a non-default flow.")
        code, out = _drops_command(root, run_id)
        assert code == 0 and "1 drop(s) read, 0 questioned" in out, out


def test_a_generic_note_on_a_severe_open_lead_is_questioned():
    """The notes of `vuln.py stream-drop` are drops like any other. In a trial fire 27 leads of 9.0 and up went out on "patch cycle"."""
    generic = "patch cycle, no exploitation reported"

    def lead(n, note=generic, score=9.8, way="NNN", why="dropped:gate"):
        return {"id": f"L{n:02}", "vendor": "Acme", "product": "Portal", "disposition": why, "note": note, "origin": "stream", "rule": "score",
                "cves": [{"id": f"CVE-2099-1{n:04}", "title": "t", "way": way, "cvss": {"score": score, "vector": "", "by": "cna", "version": "3.1"} if score else None}]}
    with tempfile.TemporaryDirectory() as d:
        root, run_id = _drop_store(d)
        path = root / "work" / run_id / "cve-stream.json"

        def warns(*leads, version="4.165"):
            path.write_text(json.dumps({"leads": list(leads), "due": []}), encoding="utf-8")
            return _judge(cr.check_drop_reasons, {"prompt_version": version, "body": ""}, run_id, root)
        fails, said = warns(lead(1), lead(2, way="NNR"), lead(3, "not in KEV"))
        assert not fails and len(said) == 1 and "3 leads" in said[0] and "L01, L02, L03" in said[0] and "stream-drop" in said[0], "one line, however many leads"
        assert "31 leads" in warns(*(lead(n) for n in range(1, 32)))[1][0] and "and 11 more" in warns(*(lead(n) for n in range(1, 32)))[1][0]
        for fine in (lead(1, "needs a valid account, no exploitation reported"), lead(1, "rarely deployed browser game"), lead(1, "off by default, patch cycle"), lead(1, score=8.9), lead(1, score=None),
                     lead(1, way="NLN"), lead(1, way="LNN"), lead(1, way=""), lead(1, why="dropped:duplicate"), lead(1, why="dropped:carried"), lead(1, why=None), lead(1, "internal tool, patch cycle")):
            assert warns(fine) == ([], []), fine
        assert warns(lead(1), version="4.150") == ([], []), "a run from before the check"
        asked = cr._questioned_score
        assert asked() == 9.0, "the shipped file"
        try:
            for bar, low, high in ((None, 0, 0), (8.0, 1, 1), (9.5, 0, 1)):
                cr._questioned_score = lambda: bar
                assert (len(warns(lead(1, score=8.9))[1]), len(warns(lead(1))[1])) == (low, high), bar
                assert bool(cr._unauthenticated_criticals(run_id, root)[1]) == bool(high), "the drops of the record ask from the same score on"
        finally:
            cr._questioned_score = asked
        path.write_text("{", encoding="utf-8")
        assert _judge(cr.check_drop_reasons, {"prompt_version": "4.165", "body": ""}, run_id, root) == ([], []), "check_stream_leads names a damaged file"
        warns(lead(1), lead(2, "needs a login"))
        code, out = _drops_command(root, run_id)
        assert code == 0 and out.count("QUESTION") == 1 and "2 drop(s) read, 1 questioned" in out, out


def test_two_drops_in_one_paragraph_are_two_drops():
    body = ("- borderline-drop: A \u2014 minor. Reopen on exploitation. borderline-drop: B \u2014 no vector. out-of-window: C\n"
            "- borderline-drop: D \u2014 minor.")
    assert [(k, x.split()[0]) for k, x in cr.record_drops(body)] == [
        ("borderline-drop", "A"), ("borderline-drop", "B"), ("out-of-window", "C"), ("borderline-drop", "D")]


def test_a_group_of_products_is_not_dropped_on_one_generic_phrase():
    # 2026-12-23: OpenWrt's unauthenticated heap corruption went out inside such a group
    got = cr._group_drops([
        "Trend Micro Apex One, Ubiquiti, Axios, Nextcloud 2FA and OpenWrt uhttpd releases \u2014 no exploitation reported and no exposure "
        "that forces an out-of-cycle step. Reopen on exploitation.",
        "GitLab ExifTool, Plone and Keycloak releases \u2014 no KEV listing or public exploit."])
    assert len(got) == 2 and "drops 5 products" in got[0] and "drops 3 products" in got[1], got
    assert not cr._group_drops([
        "XWiki CVE-2026-152679, A and B \u2014 no exploitation reported.",                      # an id: the score check reads it
        "One vendor's release (A, B, C and D) \u2014 no exploitation reported.",
        "A, B and C \u2014 each needs a login, no exploitation reported.",
        "A, B and C \u2014 private companies with no vector stated. Reopen on exploitation."])


def test_a_drop_gives_its_own_reason_and_names_every_flaw():
    # the 2026-12-22 line behind XWiki's missed guest code execution
    got = cr._borrowed_drops(["XWiki CVE-2026-152679 and three siblings \u2014 same reasoning as Xen Orchestra. Reopen on exploitation."])
    assert len(got) == 2 and "'same reasoning as Xen Orchestra'" in got[0] and "does not name" in got[1], got
    assert any("same reasoning" in m for m in cr.drop_problems(
        [("borderline-drop", "XWiki CVE-2026-152679 \u2014 same reasoning as Xen Orchestra.")], "r", Path("/nonexistent")))
    assert not cr._borrowed_drops([
        "Xen Orchestra CVE-2026-91974, CVE-2026-91975 and CVE-2026-91976 \u2014 the port is closed by default. Reopen on the same as above.",
        "Example CVE-2026-1234 \u2014 needs an administrator login, the same product as the 12-02 entry."])


def test_a_detection_line_without_a_triage_line_is_a_question_and_no_warning():
    import contextlib
    import io
    body = "Narr.\n\n**Detection:** y\n\n**Defender takeaway:** z\n"
    es = [{"id": "n1", "body": body}, {"id": "old", "body": body},
          {"id": "n2", "body": body.replace("**Defender", "**Triage:** t\n\n**Defender")},
          {"id": "n3", "body": "Narr.\n\n**Defender takeaway:** z\n"}]
    cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
    try:
        for version, asked in (("4.170", True), ("4.169", False)):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cr.check_labelled_lines(es, {"n1", "n2", "n3"}, {"prompt_version": version})
            assert ("1 new entry has a Detection line and no Triage line: n1." in out.getvalue()) is asked, out.getvalue()
            assert not cr.FAILS and not cr.WARNS, (cr.FAILS, cr.WARNS)
    finally:
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()


def test_a_guess_about_the_estate_does_not_drop_an_exploited_flaw():
    with tempfile.TemporaryDirectory() as d:
        root, run_id = _drop_store(d)

        def q(line, on=True, kind="borderline-drop"):
            return cr.drop_problems([(kind, line)], run_id, root, estate_guess=on)
        questioned = (
            # the wording of the fires that dropped the known cases
            "ServiceDesk CVE-2026-3002 \u2014 hosted instances patched by the vendor, exploitation statements contradict, no Swiss "
            "self-hosted exposure shown. Reopen on a KEV listing.",
            "Blog CVE-2026-9001 \u2014 exploitation reported by JPCERT/CC, but no known Swiss public-sector use.",
            "Blog CVE-2026-9002 (vendor reports observed attacks, but no source ties the product to Swiss or European public "
            "bodies and it is not on KEV; reopen on a KEV listing)",
            "Forms CVE-2026-9003 (exploitation rests on one researcher's logs, the vendor is silent, no constituency deployment)",
            "ServiceDesk CVE-2026-3003 \u2014 deployment in the constituency unknown, Swiss use not known.",
            # 2026-11-14 and 2026-12-10, both KEV-listed, as the fires logged them
            "UnrealIRCd CVE-2026-114713 (KEV 2026-11-13, vendor says exploited) \u2014 no constituency nexus for the IRC server "
            "software, doubt about relevance resolves to drop. Reopen on a Swiss or public-sector victim.",
            "WhatsApp CVE-2026-23871 (KEV 2026-12-09): client flaw, no actor, no constituency path.")
        for line in questioned:
            got = q(line)
            assert len(got) == 1 and "unknown, never excluded" in got[0], (line, got)
            # every way out that decision record 0054 names: a small impact is a reason too
            assert "name the precondition that stops it or another reason that holds alone, or publish" in got[0], got
            assert not q(line, on=False), "the switch is off"
        for line in (
                "Blog CVE-2026-9001 \u2014 no exploitation and no known Swiss use.",
                "Blog CVE-2026-9001 \u2014 no KEV listing, public exploit or exploitation report and no Swiss deployment known.",
                "ServiceDesk CVE-2026-3004 \u2014 no Swiss deployment known.",
                "ServiceDesk CVE-2026-3003 \u2014 scope:no-servicedesk, no Swiss use.",
                "ServiceDesk CVE-2026-3003 \u2014 needs an administrator and a non-default setting, no Swiss use.",
                "ServiceDesk CVE-2026-3003 \u2014 niche product, one vendor's telemetry. Reopen on a Swiss deployment.",
                "Espionage report \u2014 exploitation of old bugs, no Swiss victim.",
                # a victim abroad is no guess about the product (2026-12-24)
                "Ministry breach through CVE-2026-9004 \u2014 exploited, out of nexus. Reopen on European targeting.",
                "Blog CVE-2026-9005 \u2014 exploited, not a new flaw, re-open on a Swiss nexus."):
            got = [p for p in q(line) if "never excluded, so" in p]
            assert not got, (line, got)
        assert not q(questioned[1], kind="out-of-window")


def test_the_estate_rule_waits_for_its_switch_and_its_version():
    line = "borderline-drop: Blog CVE-2026-9001 \u2014 exploitation reported by JPCERT/CC, but no known Swiss public-sector use."
    saved = cr.QUESTION_ESTATE_GUESS_DROPS
    # the operator decided it (ADR 0054), so switching it off needs another decision
    assert saved is True
    try:
        for on, version, want in ((False, "v4.163", 0), (True, "v4.163", 1), (True, "v4.162", 0)):
            cr.QUESTION_ESTATE_GUESS_DROPS = on
            with tempfile.TemporaryDirectory() as d:
                root, run_id = _drop_store(d, {"drops": [line]})
                warns, fails = _run_warns(cr.check_drop_reasons, {"prompt_version": version, "body": line}, run_id, root)
                assert (len(warns), fails) == (want, []), (on, version, warns)
                assert ("QUESTION" in _drops_command(root, run_id)[1]) == on
    finally:
        cr.QUESTION_ESTATE_GUESS_DROPS = saved


_CVE_PAGE = "https://www.cve.org/CVERecord?id=CVE-2026-1111"
# every address that opens the same record, or names its page, and is not the citable form
_CVE_PAGE_VARIANTS = tuple(u.format("CVE-2026-1111") for u in (
    "https://www.cve.org/cverecord?id={}", "https://www.cve.org/%43VERecord?id={}", "https://www.cve.org/%63verecord?id={}",
    "http://www.cve.org/CVERecord?id={}", "https://cve.org/CVERecord?id={}", "https://WWW.CVE.org/CVERecord?id={}",
    "https://www.cve.org:443/CVERecord?id={}", "https://www.cve.org//CVERecord/?id={}", "https://www.cve.org/#/CVERecord?id={}",
    "https://www.cve.org/CVERecord?id={}#solutions", "https://www.cve.org/CVERecord?id={}&tab=adp",
    "https://www.cve.org/CVERecord?tab=adp&id={}", "https://www.cve.org/CVERecord?id=%43VE-2026-1111"))
_CITING = {"new": {"prompt_version": "4.163"}, "old": {"prompt_version": "4.162"}}


def _citing(url=_CVE_PAGE, role="corroborating", first="primary", cves=("CVE-2026-1111",), run_id="new", body=None, **kw):
    return {"id": "2026-12-27/x", "run_id": run_id, "cves": [{"id": c} for c in cves],
            "body": body if body is not None else f"Fixed in 2.4 ([CVE Program, 2026-12-27]({url})).",
            "sources": [{"url": "https://psirt.example/1", "publisher": "V", "role": first},
                        {"url": url, "publisher": "CVE Program", "role": role}], **kw}


def test_the_cve_record_page_may_be_cited_for_fix_data_only_in_one_form():
    def fails(e, runs=_CITING):
        got, warns = _judge(cr.check_blocked_sources, [e], runs)
        assert not warns
        return got
    assert fails(_citing()) == []
    api = "https://cveawg.mitre.org/api/cve/CVE-2026-1111"
    nvd_api = "https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2026-1111"
    for e, why in (
            (_citing(role="primary"), "never primary"),
            (_citing(first="corroborating"), "another source that is primary"),
            (_citing(cves=("CVE-2026-2222",)), "CVE-2026-1111 is not in the entry's cves[]"),
            (_citing(cves=()), "is not in the entry's cves[]"),
            (_citing("https://nvd.nist.gov/vuln/detail/CVE-2026-1111"), "NVD per-CVE pages"),
            (_citing("https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-1111"), "MITRE per-CVE pages"),
            (_citing(api), "CVE Services API record"), (_citing(nvd_api), "NVD REST API"),
            *((_citing(u), f"the only form to cite is {_CVE_PAGE}, ") for u in _CVE_PAGE_VARIANTS),
            *((_citing(u, run_id="old"), "derived data sheets") for u in _CVE_PAGE_VARIANTS),
            (_citing("https://www.cve.org/CVERecord/SearchResults?query=CVE-2026-1111"),
             "the only form to cite is https://www.cve.org/CVERecord?id=CVE-..., "),
            (_citing("https://www.cve.org/CVERecord"), "the only form to cite is"),
            (_citing(run_id="old"), "derived data sheets"), (_citing(run_id="unknown"), "derived data sheets")):
        got = fails(e)
        # once for the sources[] row, once for the same URL in the body
        assert len(got) == 2 and all(why in f for f in got), (why, got)
    assert len(fails(_citing(), {})) == 2, "no run record says which rules the entry was written under"
    # the body may not cite what sources[] does not hold
    e = _citing()
    e["sources"].pop()
    got = fails(e)
    assert len(got) == 1 and "in the body" in got[0] and "it is not in sources[]" in got[0], got
    # nor in another spelling than sources[] holds
    got = fails(_citing(body=f"Fixed in 2.4 ([CVE Program, 2026-12-27]({_CVE_PAGE_VARIANTS[0]}))."))
    assert len(got) == 1 and "in the body" in got[0] and f"the only form to cite is {_CVE_PAGE}, " in got[0], got
    # other pages of the site, and another host that ends alike, are not this page
    for u in ("https://www.cve.org/Media/News/item/news/2026/12/01/x", "https://www.notcve.org/CVERecord?id=CVE-2026-1111"):
        assert fails(_citing(u)) == [], u


def test_the_site_and_the_tools_know_the_same_cve_record_pages():
    # two copies of one decision: a page only one of them knows would count as
    # a source on the site and not in the gate, or the other way round
    fs = cr._fetch_source_tool()
    pages = (_CVE_PAGE, *_CVE_PAGE_VARIANTS, "https://www.cve.org/CVERecord", "https://www.cve.org/CVERecord/",
             "https://www.cve.org/CVERecord?id=x", "https://www.cve.org/CVERecord/SearchResults?query=x",
             "https://www.cve.org/x/../CVERecord?id=CVE-2026-1111", "https://www.cve.org./CVERecord?id=CVE-2026-1111",
             f"  {_CVE_PAGE}\n")
    others = ("https://www.cve.org/", "https://www.cve.org/Media/News/item/news/2026/12/01/x",
              "https://www.cve.org/About/Overview#/CVERecord", "https://www.notcve.org/CVERecord?id=CVE-2026-1111",
              "https://cve.org.example/CVERecord?id=CVE-2026-1111", "https://example.org/?u=https://www.cve.org/CVERecord",
              "https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-1111", "https://cveawg.mitre.org/api/cve/CVE-2026-1111",
              "https://nvd.nist.gov/vuln/detail/CVE-2026-1111", "https://psirt.example/advisories/CVE-2026-1111",
              "https://security-hub.ncsc.admin.ch/#/posts/12551", "https://www.bleepingcomputer.com/news/security/x/",
              "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?search=CVE-2026-1111",
              "https://github.com/advisories/GHSA-aaaa-bbbb-cccc", "https://[broken/CVERecord", "CVERecord", "", None)
    for urls, want in ((pages, True), (others, False)):
        for u in urls:
            got = {"site": cr.cm.is_cve_record(u), "tools": fs.cve_record_page(u) is not None}
            assert got == {"site": want, "tools": want}, (u, got)


def test_the_per_cve_pages_of_nvd_and_mitre_are_refused_in_any_case():
    for u in ("https://nvd.nist.gov/vuln/detail/CVE-2026-1111", "https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-1111",
              "https://cveawg.mitre.org/api/cve/CVE-2026-1111", "https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2026-1111"):
        host, _, path = u.partition("//")[2].partition("/")
        for spelling in (u, f"https://{host}/{path.lower()}", f"https://{host.upper()}/{path.upper()}"):
            fails, _ = _judge(cr.check_blocked_sources, [_citing(spelling)], _CITING)
            assert len(fails) == 2 and all("data sheet" in f for f in fails), (spelling, fails)
    # the databases' other pages are no per-CVE page
    for u in ("https://nvd.nist.gov/general/news/x", "https://cve.mitre.org/news/archives/x"):
        assert _judge(cr.check_blocked_sources, [_citing(u)], _CITING) == ([], []), u


def test_the_cve_list_repository_is_refused_as_the_cve_record_is():
    path = "CVEProject/cvelistV5"
    for u in (f"https://github.com/{path}", f"https://github.com/{path}/blob/main/cves/2026/1xxx/CVE-2026-1111.json",
              f"https://www.github.com/{path}/tree/main/cves", f"https://github.com/{path.lower()}/releases",
              f"https://raw.githubusercontent.com/{path}/main/cves/2026/1xxx/CVE-2026-1111.json",
              f"https://RAW.githubusercontent.com/{path.upper()}/refs/heads/main/cves/2026/1xxx/CVE-2026-1111.json"):
        fails, _ = _judge(cr.check_blocked_sources, [_citing(u)], _CITING)
        assert len(fails) == 2 and all("data sheet" in f for f in fails), (u, fails)
    # any other repository may be cited, one with a like name included
    for u in ("https://github.com/acme/app/security/advisories/GHSA-aaaa-bbbb-cccc", "https://github.com/acme/cvelistV5/blob/main/x",
              f"https://github.com/{path}-tools/blob/main/x", "https://raw.githubusercontent.com/acme/app/main/SECURITY.md"):
        assert _judge(cr.check_blocked_sources, [_citing(u)], _CITING) == ([], []), u


def test_the_cve_record_never_counts_as_a_source():
    for u in (_CVE_PAGE, *_CVE_PAGE_VARIANTS):
        fails, warns = _judge(cr.check_single_source_flags, [_citing(u, verification="multi-source")])
        assert not warns and len(fails) == 1 and "never counts as a source" in fails[0], (u, fails, warns)
    e = _citing(verification="multi-source")
    e["sources"].append({"url": "https://lab.example/2", "role": "corroborating"})
    assert _judge(cr.check_single_source_flags, [e]) == ([], [])
    assert _judge(cr.check_single_source_flags, [_citing(verification="multi-source", closed_sources=[{"title": "T"}])]) == ([], [])
    # the national-CERT hint reads the one real source
    e = _citing(verification="single-source")
    e["sources"][0]["url"] = "https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-0001/"
    fails, warns = _judge(cr.check_single_source_flags, [e])
    assert not fails and len(warns) == 1 and "should this be single-source-national-cert" in warns[0], warns
    # two news sites and the record are still two news sites
    e = _citing(verification="multi-source")
    e["sources"][0]["url"] = "https://www.bleepingcomputer.com/news/security/x/"
    e["sources"].append({"url": "https://www.securityweek.com/x/", "role": "corroborating"})
    fails, warns = _judge(cr.check_aggregator_only, [e])
    assert len(warns) == 1 and "2 sources, all news-aggregator hosts" in warns[0], warns


def test_a_kev_status_never_rests_on_the_cve_record():
    saved = cr._cached_page_names_kev
    try:
        cr._cached_page_names_kev = lambda url, run, cve: "psirt" not in url
        for u in (_CVE_PAGE, *_CVE_PAGE_VARIANTS):
            e = _citing(u)
            e["cves"][0]["status"] = ["exploited", "cisa-kev"]
            fails, warns = _judge(cr.check_kev_tags, [e], "new")
            assert len(warns) == 1 and "carries cisa-kev" in warns[0], (u, warns)
    finally:
        cr._cached_page_names_kev = saved


def test_the_gate_asks_corrections_for_a_line_from_v4163_on():
    import entry_record as er
    run = "2026-12-27T0355Z-intel"
    e = {"id": "2026-12-20/x", "updates": [{"at": "2026-12-27T05:00:00Z", "run_id": run, "type": "correction", "fields": ["actions"]}]}
    saved, asked = er.record_problems, []
    try:
        er.record_problems = lambda *a, corrections, **k: asked.append(corrections) or []
        for version in ("4.162", "4.163"):
            assert _judge(cr.check_change_lines, {"prompt_version": version}, [e], run) == ([], [])
        assert asked == [False, True], asked
    finally:
        er.record_problems = saved


def test_the_gate_refuses_the_line_of_a_correction_on_an_old_entry():
    # C3a: the entry tool and the gate read one age limit, on the entry's own diff
    run, line = "2026-12-27T0355Z-intel", "    change:\n      kind: action\n      line: \"Block 8443, not 443.\"\n"
    base = ("---\npriority: high\ndiscovered_at: \"{0}\"\nrun_id: 2026-11-20T0355Z-intel\nupdates: []\n"
            "actions:\n  - \"Block 443.\"\n---\n\nText.\n")
    rec = (f"updates:\n  - at: \"2026-12-27T05:00:00Z\"\n    run_id: {run}\n    type: correction\n"
           "{0}    summary: \"S.\"\n    fields: [actions]\n")
    for first, lined, want in (("2026-11-28T05:00:00Z", True, ""), ("2026-11-28T05:00:00Z", False, "carries no change line"),
                               ("2026-11-26T05:00:00Z", False, ""), ("2026-11-26T05:00:00Z", True, "more than 30 days before")):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / "entries" / first[:10] / "x.md"
            p.parent.mkdir(parents=True)
            p.write_text(base.replace("{0}", first), encoding="utf-8")
            for cmd in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "base"]):
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *cmd], cwd=root, check=True)
            p.write_text(p.read_text().replace("updates: []\n", rec.replace("{0}", line if lined else ""))
                         .replace("Block 443", "Block 8443"), encoding="utf-8")
            e = cr.cm.load_entry(p, root)
            fails, warns = _judge(cr.check_change_lines, {"prompt_version": "4.163"}, [e], run, root)
            assert not warns and len(fails) == bool(want) and want in "".join(fails), (first, lined, fails, warns)


def test_the_gate_holds_an_update_of_an_old_entry_to_three_cases_from_v4165_on():
    # C2.3: age from discovered_at to the record, 30 days included, on the entry's own diff
    run = "2026-12-28T0355Z-intel"
    base = ("---\npriority: high\ndiscovered_at: \"{0}\"\nrun_id: 2026-11-20T0355Z-intel\nupdates: []\n"
            "cves:\n  - id: CVE-2026-1111\n    status: [patch-available]\n    fixed: \"1.2\"\n"
            "actions:\n  - \"Block 443.\"\n---\n\nText.\n")
    young, old = "2026-11-28T05:00:00Z", "2026-11-28T04:59:59Z"
    task = ("Block 443.", "Rotate every service account key.")
    exploited = ("status: [patch-available]", "status: [patch-available, exploited]")
    for version, first, swap, kind, want in (
            ("4.165", young, task, "action", ""), ("4.165", old, task, "action", "30 days"),
            ("4.164", old, task, "action", ""), ("4.165", old, task, None, ""), ("4.165", young, task, None, "carries no change line"),
            ("4.165", old, exploited, "exploited", ""), ("4.165", old, exploited, None, "carries no change line"),
            ("4.165", old, ("priority: high", "priority: critical"), "priority", ""),
            ("4.165", old, ('fixed: "1.2"', 'fixed: "1.3"'), "withdrawn", ""),
            ("4.165", old, ('fixed: "1.2"', 'fixed: "1.3"'), "fix", "30 days")):
        line = f"    change:\n      kind: {kind}\n      line: \"What changed.\"\n" if kind else ""
        rec = (f"updates:\n  - at: \"2026-12-28T05:00:00Z\"\n    run_id: {run}\n    type: update\n"
               f"{line}    summary: \"S.\"\n    fields: [actions, cves, priority]\n")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / "entries" / first[:10] / "x.md"
            p.parent.mkdir(parents=True)
            p.write_text(base.replace("{0}", first), encoding="utf-8")
            for cmd in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "base"]):
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *cmd], cwd=root, check=True)
            text = p.read_text()
            assert swap[0] in text
            p.write_text(text.replace("updates: []\n", rec).replace(*swap), encoding="utf-8")
            e = cr.cm.load_entry(p, root)
            fails, warns = _judge(cr.check_change_lines, {"prompt_version": version}, [e], run, root)
            assert not warns and len(fails) == bool(want) and want in "".join(fails), (version, first, kind, fails, warns)


def test_notification_rows_are_well_formed_and_do_not_stay_owed():
    now = cr.datetime(2026, 12, 28, 12, 0, 0, tzinfo=cr.timezone.utc)
    ok_row = {"about": "2026-12-27/some-entry", "outcome": "sent", "at": "2026-12-27T05:10:00Z"}

    def judge(rows, started="2026-12-27T03:55:00Z"):
        return cr.notification_problems({"run_id": "R", "started": started, "publish_notifications": rows}, now)
    assert cr.notification_problems({"run_id": "R", "started": "2026-12-01T00:00:00Z"}, now) == ([], []), "no key, no rule"
    assert judge([]) == ([], []) and judge([ok_row, dict(ok_row, about="pipeline", outcome="failed", reason="no tool")]) == ([], [])
    for rows, why in ((None, "no list"), ({"about": "pipeline"}, "no list"), (["x"], "no mapping"),
                      ([dict(ok_row, about="some-entry")], "no entry id"), ([dict(ok_row, outcome="done")], "is not one of"),
                      ([dict(ok_row, at="yesterday")], "no UTC timestamp"), ([dict(ok_row, outcome="withheld")], "needs its reason"),
                      ([dict(ok_row, outcome="failed", reason=" ")], "needs its reason")):
        fails, warns = judge(rows)
        assert len(fails) == 1 and why in fails[0] and not warns, (rows, fails, warns)
    owed = [dict(ok_row, outcome="owed")]
    assert judge(owed) == ([], ["R: the notification for 2026-12-27/some-entry is still owed, no outcome was recorded"])
    assert judge(owed, started="2026-12-28T03:55:00Z") == ([], []), "a fire of today still has time"
    # the store gate reports both
    fails, warns = _judge(cr.check_all_run_records, [{"run_id": "R", "started": "2026-12-01T00:00:00Z", "prompt_version": "4.163",
                                                      "publish_notifications": owed + ["x"]}])
    assert any("is no mapping" in f for f in fails) and any("still owed" in w for w in warns), (fails, warns)


def test_an_old_record_may_name_a_field_that_left_the_schema():
    # `update_of` left the schema, and the records that removed it stay as they are
    rec = lambda f: {"id": "2026-06-07/x", "updates": [{"at": "2026-08-29T00:00:00Z", "run_id": "R", "type": "correction", "fields": [f]}]}
    for field, warned in (("update_of", 0), ("no_such_field", 1)):
        cr.FAILS.clear(); cr.WARNS.clear(); cr.PASSES.clear()
        cr.check_entry_updates([rec(field)], {"R": {}}, store_mode=True)
        assert not cr.FAILS and len(cr.WARNS) == warned, (field, cr.FAILS, cr.WARNS)
    assert "update_of" not in cr.cm.ENTRY_DEFAULTS, "the field itself stays out of the schema"


# --- detection code (docs/adr/0083) ---------------------------------------------------
_CODE_CITE = "([Vendor, 2026-12-28](https://vendor.example/advisory))"
_CODE_RULE = """  ```sigma derived
  title: Web server account starts a shell
  status: experimental
  logsource:
    category: process_creation
  detection:
    selection_parent:
      ParentImage|endswith: '\\\\w3wp.exe'
    selection_child:
      Image|endswith:
        - '\\\\cmd.exe'
        - '\\\\powershell.exe'
    condition: all of selection_*
  ```"""


def _code_entry(rule: str = _CODE_RULE, **kw) -> dict:
    body = ("How the flaw works " + _CODE_CITE + ".\n\n**Detection:** look back to 20 October 2026:\n\n"
            "- Web server logs: requests to the template endpoint that carry script tags " + _CODE_CITE + ".\n"
            "- Process creation: shells started by the web server account " + _CODE_CITE + ".\n" + rule + "\n\n"
            "**Defender takeaway:** Patch first.")
    return {"id": "2026-12-31/x", "run_id": "R", "kind": "vulnerability", "priority": "high", "title": "T", "headline": "H",
            "summary": "A flaw.", "updates": [], "actions": [], "body": body,
            "sources": [{"url": "https://vendor.example/advisory", "role": "primary"}], **kw}


def _code_fails(e: dict, profile: dict | None = None) -> list[str]:
    fails, warns = _judge(cr.check_detection_code, [e], profile if profile is not None else {})
    assert not warns, warns
    return fails


def test_detection_code_passes_under_its_item_and_nowhere_else():
    assert _code_fails(_code_entry()) == []
    assert _code_fails({"id": "2026-12-01/old", "body": "No code. `inline` only.\n\n**Detection:** a paragraph."}) == []
    # no check of prose reads a line of the rule as a sentence or a claim
    e = _code_entry()
    bare = dict(e, body=e["body"].replace(_CODE_RULE + "\n", ""))
    assert cr._prose_blocks(e["body"]) == cr._prose_blocks(bare["body"])
    assert cr._uncited_sentences(e["body"]) == cr._uncited_sentences(bare["body"])
    assert cr._citation_clauses(e["body"]) == cr._citation_clauses(bare["body"])
    # the fields, a changelog section and every other part of the body stay prose
    for key, value in (("summary", "A flaw.\n```\nwhoami\n```"), ("actions", ["Run:\n```commands derived\nwhoami\n```"]),
                       ("cves", [{"id": "CVE-2026-0001", "affected": "```\nall\n```"}]),
                       ("evidence", [{"quote": "said:\n~~~\nwhoami\n~~~", "source_url": "https://vendor.example/advisory"}]),
                       ("immediate_action", {"title": "t", "action": "```whoami```"}),
                       ("updates", [{"at": "2026-12-31T05:00:00Z", "summary": "```x```"}])):
        fails = _code_fails(_code_entry(**{key: value}))
        assert len(fails) == 1 and "holds a code fence" in fails[0], (key, fails)
    sect = _code_entry()
    sect["body"] += "\n\n## Update — 2026-12-31T05:00:00Z\n\nA rule was added.\n\n```sigma derived\ntitle: x\n```"
    assert any("a changelog section says what was added" in f for f in _code_fails(sect)), _code_fails(sect)
    loose = _code_entry()
    loose["body"] = loose["body"].replace("**Defender takeaway:**", "```commands derived\nwhoami\n```\n\n**Defender takeaway:**")
    assert any("outside a Detection item" in f for f in _code_fails(loose))
    tilde = _code_entry(rule="  ~~~\n  whoami\n  ~~~")
    assert any("`~~~` fence" in f for f in _code_fails(tilde))


def test_detection_code_must_hang_on_its_item_and_say_what_it_is():
    cases = (
        (_CODE_RULE.replace("  logsource:", "\n  logsource:"), "holds an empty line"),
        ("\n" + _CODE_RULE, "an empty line stands before"),
        (_CODE_RULE + "\n" + _CODE_RULE, "second of its item"),
        (_CODE_RULE.replace("sigma derived", "sigma"), "the fence line reads"),
        (_CODE_RULE.replace("sigma derived", "sigma source"), "the fence line reads"),
        (_CODE_RULE.replace("sigma derived", "yara derived"), "`yara` is no format this deployment reads"),
        (_CODE_RULE.replace("sigma derived", "sigma source license=unknown"), "link the page, do not copy"),
        (_CODE_RULE.replace("sigma derived", "sigma source license=None"), "link the page, do not copy"),
        (_CODE_RULE.replace("sigma derived", "sigma source license=<id>"), "the fence line reads"),
        (_CODE_RULE.replace("  ```", "  ````"), "the fence line reads three backticks"),
        ("  ```vendorql derived\n  process where parent is a web server\n  ```", "`vendorql` is no format"),
    )
    for rule, word in cases:
        fails = _code_fails(_code_entry(rule=rule))
        assert any(word in f for f in fails), (word, fails)
        assert all(f.startswith("detection-code: 2026-12-31/x: ") for f in fails), fails
    # an instance names its own format, and then the block is scanned and not checked for structure
    own = {"detection": {"formats": ["VendorQL"]}}
    assert _code_fails(_code_entry(rule=cases[-1][0]), own) == []
    # code taken over names its license, and its item cites the page
    taken = _CODE_RULE.replace("sigma derived", "sigma source license=DRL-1.1")
    assert _code_fails(_code_entry(rule=taken)) == []
    # every item with a block cites its own page, derived or taken over: the citation of the item above does not count
    for rule in (taken, _CODE_RULE):
        uncited = _code_entry(rule=rule)
        uncited["body"] = uncited["body"].replace("web server account " + _CODE_CITE, "web server account")
        fails = _code_fails(uncited)
        assert len(fails) == 1 and "hangs on an item without a citation" in fails[0], fails


def test_a_sigma_block_has_the_structure_of_a_rule():
    rule = "\n".join(ln[2:] for ln in _CODE_RULE.splitlines()[1:-1])
    assert cr.sigma_defects(rule) == []
    for old, new, word in (
            ("title: Web server account starts a shell\n", "", "`title` is missing"),
            ("  category: process_creation", "  definition: none", "`logsource` names no"),
            ("condition: all of selection_*", "condition: selection_parent and filter", "names `filter`"),
            ("condition: all of selection_*", "condition: selection_parent | count() > 5", "aggregation"),
            ("  condition: all of selection_*", "", "`detection` needs at least one selection"),
            ("'\\\\w3wp.exe'", "\"\\w3wp.exe\"", "no YAML a parser reads")):
        assert old in rule, old
        got = cr.sigma_defects(rule.replace(old, new))
        assert len(got) == 1 and word in got[0], (word, got)
    assert "not one mapping" in cr.sigma_defects("- a\n- b")[0]
    for old, new, word in (("condition: all of selection_*", "condition: not", "names no selection"),
                           ("    Image|endswith:\n      - '\\\\cmd.exe'\n      - '\\\\powershell.exe'\n", "", "the selection `selection_child` is empty")):
        assert old in rule, old
        got = cr.sigma_defects(rule.replace(old, new))
        assert len(got) == 1 and word in got[0], (word, got)
    only_time = "title: T\nlogsource:\n  product: linux\ndetection:\n  timeframe: 5m\n  condition: timeframe"
    assert any("at least one selection" in d for d in cr.sigma_defects(only_time))
    assert cr.sigma_defects(rule.replace("all of selection_*", "1 of them")) == []
    assert cr.sigma_defects(rule.replace("all of selection_*", "1 of selection_* and not (selection_child or selection_parent)")) == []
    assert cr.sigma_defects(rule.replace("  condition: all of selection_*", "  condition:\n    - selection_parent\n    - selection_child")) == []
    broken = _code_entry(rule=_CODE_RULE.replace("all of selection_*", "selection"))
    assert any("names `selection`, which `detection` does not define" in f for f in _code_fails(broken))
    # a `commands` block has no structure to check
    assert _code_fails(_code_entry(rule="  ```commands derived\n  findstr /s /i \"<?php\" C:\\inetpub\\wwwroot\\*.aspx\n  ```")) == []


def test_detection_code_carries_no_indicator():
    def held(line: str, fmt: str = "commands") -> list[str]:
        return _code_fails(_code_entry(rule=f"  ```{fmt} derived\n  {line}\n  ```"))

    for line, word in (("grep 44d88612fea8a8f36de82e1278abb02f /var/log/app.log", "MD5"),
                       ("grep 185.220.101.7 access.log   # fixed in build 7", "routable IPv4"),
                       ("grep 9.23.1.47 access.log and 9.24.1.26", "routable IPv4"),
                       ("curl -s https://updates.example.net/check", "link(s)"),
                       ("grep -r 'cdn-telemetry.top' /var/log/dns/", "host-shaped"),
                       ("grep -ri '*.cdn-telemetry.online' /var/log/dns/", "host-shaped"),
                       ("grep -i 'Cdn-Telemetry.Live' dns.log", "host-shaped"),
                       ("grep -E 'cdn-telemetry\\.dev' dns.log", "host-shaped"),
                       ("grep -- -telemetry.cloud dns.log", "host-shaped"),
                       ("grep x@cdn-telemetry.store mail.log", "host-shaped"),
                       ("dir \\\\files.corp-share.tech\\drop", "host-shaped"),
                       # a pattern cannot tell a provider's service from an attacker's domain: the sign names it
                       ("grep 'sts.cloud-provider.example' audit.json", "host-shaped"),
                       ("jq 'select(.process.parent.name == \"sh\")' events.json", "dotted type or field name"),
                       ("grep 2a03:2880:f12f:83:face:b00c:0:25de access.log", "routable IPv6"),
                       ("grep '2001:4860:4860::8888' access.log", "routable IPv6"),
                       ("grep -c '^185.220.101.' access.log", "start of a routable IPv4"),
                       ("grep -E '185\\.220\\.101\\.7' access.log", "routable IPv4"),
                       ("grep 'evil[.]example' dns.log", "defanged"),
                       ):
        fails = held(line)
        assert len(fails) == 1 and word in fails[0] and "carries no indicator" in fails[0], (line, fails)
    for line in ("grep -c 'POST /cgi-bin/site_active.pl' /var/log/httpd/access_log",
                 "Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4688} | Where-Object { $_.Message -match 'w3wp.exe' }",
                 "dir C:\\Windows\\Microsoft.NET\\Framework64\\v4.0.30319\\Temporary*",
                 "powershell -c \"[System.Net.Dns]::GetHostName()\"",
                 "ss -tnp | grep 10.0.0.5",
                 "ss -tnp | grep -c '192.168.1.'",
                 "ip -6 addr | grep -c 'fe80::1'; ping6 -c1 ::1; grep 2001:db8::25 /var/log/app.log",
                 "date +%H:%M:%S; ip link | grep aa:bb:cc:dd:ee:ff",
                 "ls -la /etc/ld.so.preload /tmp/a.sh /usr/lib/systemd/system/sshd.service",
                 "if ($proc.Name -eq 'cmd.exe') { $proc.Path }",
                 "find /var/www -name '*.php' -newer /etc/passwd",
                 "jq 'select(.Image == \"w3wp.exe\" and .User != \"S-1-5-18\")' events.json"):
        assert held(line) == [], (line, held(line))
    # prose keeps its exemptions, and only the strict scan drops them
    text = "Fixed in version 9.23.1.47 and 9.24.1.26."
    assert cr._scan_iocs(text) == [] and len(cr._scan_iocs(text, strict=True)) == 1
    assert cr._scan_iocs("OID 1.3.6.1.4.1.9.9.96", strict=True) == [] and cr._scan_iocs("bind 192.168.1.20", strict=True) == []
    # a Sigma rule may name the entry's own pages under `references`, and no other
    refs = _CODE_RULE.replace("  status: experimental", "  references:\n    - https://vendor.example/advisory")
    assert _code_fails(_code_entry(rule=refs)) == []
    other = _code_fails(_code_entry(rule=refs.replace("vendor.example/advisory", "blog.example/post")))
    assert any("none of the entry's `sources[].url`" in f for f in other) and any("link(s)" in f for f in other), other
    assert cr._key_shapes("AKIA" + "A" * 16) and cr._key_shapes("nothing here") == []
    # the one list of file endings holds no ending that is also a top level domain
    assert not cr._CODE_FILE_ENDINGS & set("com net org sh py pl so zip app dev io me ps rs md mov".split())
    # the tags of the rule format are no host names, and a tag that is none stays one
    tagged = _CODE_RULE.replace("  status: experimental", "  tags:\n    - attack.execution\n    - attack.t1059.001")
    assert _code_fails(_code_entry(rule=tagged)) == []
    assert any("host-shaped" in f for f in _code_fails(_code_entry(rule=tagged.replace("attack.execution", "cdn.telemetry"))))


def test_the_gate_refuses_in_code_what_the_site_build_stops_on():
    """A fire that passes the gate may not stop `python3 site/build.py`, nor make
    it warn. The gate asks every row of `table()` in site/build_stops.py, the
    list the build's self check runs: a row that reads a written file of each
    block and each other text, in the forms the build writes (as it stands,
    escaped, as a JSON string), a row that reads the content of a feed of the
    rendered entry. A row without a case here fails this test."""
    import html
    import json
    import build_stops as bs
    import build
    key, dash = "ghp_" + "Z9" * 18, bs.EM_DASH

    def held(line: str, fmt: str = "commands") -> list[str]:
        return _code_fails(_code_entry(rule=f"  ```{fmt} derived\n  {line}\n  ```"))

    def in_run(e: dict) -> list[str]:
        fails, warns = _judge(cr.check_detection_code, [e], {}, True)
        assert not warns, warns
        return fails

    def whole(**kw) -> dict:
        return dict(_code_entry(), date="2026-12-31", slug="x", discovered_at="2026-12-31T08:00:00Z", **kw)

    # One case per row of the build's table. The row's own test hits it, and the gate refuses it with its fix. A row that
    # reads a written file gets a line of a block. A row that reads the content of a feed gets a change of the entry.
    cases = {
        "placeholder": "echo $CODE1",
        "refresh": "grep -c 'http-equiv=refresh' index.html",
        "em-dash": f"# every shell {dash} also the short ones",
        "tracking-parameter": "grep -c '?utm_source=' access.log",
        "key": f"grep {key} config",
        "feed-emphasis": lambda e: e.update(body=e["body"].replace("shells started", "shells ** started")),
        "feed-link": lambda e: e.update(body=e["body"].replace("How the flaw works", "How [the flaw](https://vendor.example/a b) works")),
    }
    rows = {row.name: row for row in bs.table()}
    for name, row in rows.items():
        assert name in cases and name in cr._BUILD_STOPS, (
            f"the table of site/build_stops.py has the row `{name}`, and the gate does not refuse what it looks for. Give it "
            "words and a fix in `_BUILD_STOPS` of tools/check_run.py (`_build_stops` runs every row that reads a written "
            "file, `_feed_warnings` the rows of the feed), and a case in this test that the gate refuses")
        words, fix = cr._BUILD_STOPS[name]
        if row.reads == "feed-content":
            e = whole()
            cases[name](e)
            assert name in build.entry_feed_warnings(e), (name, "the case of this test makes the build warn no more")
            fails = in_run(e)
            assert len(fails) == 1 and words in fails[0] and fix in fails[0] and "The site build warns on it" in fails[0], (name, fails)
            assert _code_fails(e) == [], "the feed rows are asked of the entries of a run, the whole store is not rendered"
            continue
        assert row.reads in ("page", "page-or-feed", "file"), (
            f"the row `{name}` reads `{row.reads}`, a form `_build_stops` of tools/check_run.py does not know: say there "
            "how the build writes the text of an entry into it")
        line = cases[name]
        assert any(row.hits(w) for w in (html.escape(line), line, json.dumps(line))), (name, "the case of this test hits the row no more")
        fails = held(line)
        assert len(fails) == 1 and words in fails[0] and fix in fails[0] and "The site build stops or warns on it" in fails[0], (name, fails)
    assert set(cases) == set(rows) == set(cr._BUILD_STOPS), "a case or words for a row the table no longer has"
    assert in_run(whole()) == [] and cr._build_stops("echo a" + bs.PLACEHOLDER_BYTE + "b") == [": ".join(cr._BUILD_STOPS["placeholder"])]
    # the feed rows see every text the build writes into a feed: a title, a summary
    for kw, name in (({"title": "A **bold** title"}, "feed-emphasis"), ({"summary": "See [the page](https://vendor.example/advisory)."}, "feed-link")):
        assert any(cr._BUILD_STOPS[name][0] in f for f in in_run(whole(**kw))), (kw, in_run(whole(**kw)))
    glob = whole()
    glob["body"] = glob["body"].replace("How the flaw works", "How the flaw reads `/var/www/**` works")
    assert in_run(glob) == [], "two asterisks in an inline code span are code"
    # the gate holds no pattern of its own: it asks each row, and the build runs every row by name
    import inspect
    gate, site = inspect.getsource(cr._build_stops), (cr.SITE_DIR / "build.py").read_text(encoding="utf-8")
    assert ".table()" in gate and "row.hits(" in gate and "re." not in gate and "_key_shapes(w)" in gate
    names, checks = {n for n in vars(bs) if n.isupper()}, inspect.getsource(build.self_check) + inspect.getsource(build.redirects)
    assert {n for s in rows.values() for n in s.patterns} == names and all(f'"{n}"' in checks for n in rows) and "build_stops." in site, (
        "the build no longer reads a pattern of site/build_stops.py through a row, or its self check runs a row no more")
    # a text pattern of the self check stands in the shared module: the three left in it read no text of an entry
    local = inspect.getsource(build.self_check).count("re.compile(") + inspect.getsource(build.redirects).count("re.compile(")
    assert local == 4, (f"`self_check` and `redirects` of site/build.py hold {local} patterns of their own, 4 before. A pattern "
                        "that text of an entry can reach goes into site/build_stops.py, so that the gate runs it too. "
                        "Otherwise set this number")
    # the key scan is the build's function, on the whole block and in each form the build writes
    assert cr._BUILD_KEY_SCAN[0] is build.scan_for_secrets
    for line, why in ((f"grep {key} config", "as it stands"),
                      (f"grep {key}\u00e9 config", "a letter outside ASCII is an escape in the data files")):
        assert build.scan_for_secrets(json.dumps(line)), why
        fails = held(line)
        assert len(fails) == 1 and "shape of a key" in fails[0] and "describe the value in words" in fails[0], (why, fails)
    assert build.scan_for_secrets(f"{key}\u00e9") == [], "the second case is one the raw text hides"
    tagged = _CODE_RULE.replace("  status: experimental", "  tags:\n    - attack.ghp_" + "z9" * 18)
    assert any("shape of a key" in f for f in _code_fails(_code_entry(rule=tagged))), "a tag of a rule is scanned too"
    cited = "https://vendor.example/advisory?" + key
    ref = _code_entry(rule=_CODE_RULE.replace("  status: experimental", f"  references:\n    - {cited}"))
    ref["sources"] = [{"url": cited, "role": "primary"}]
    assert any("shape of a key" in f for f in _code_fails(ref)), "and so is a cited page under `references`"
    # what the build lets pass, the gate lets pass
    for line in ("grep -c 'http-equiv=\"refresh\"' index.html", "ip link show LINK1", "echo DECODE12 ENCODE3", "grep -c 'utm' access.log",
                 "test $EXIT_CODE1 -eq 0"):
        assert not any(row.hits(w) for row in rows.values() for w in (html.escape(line), json.dumps(line))), line
        assert held(line) == [], (line, held(line))
    # prose and an inline code span reach the same files, so the same call reads every other text of the entry
    def prose(text: str, where: str = "**Defender takeaway:** Patch first.") -> list[str]:
        e = _code_entry()
        e["body"] = e["body"].replace(where, where + " " + text) if where != "narrative" else text + "\n\n" + e["body"]
        return _code_fails(e)

    for text, word in (("The page holds `<meta http-equiv=refresh>`.", "`http-equiv=refresh`"), ("The page sets http-equiv=refresh.", "`http-equiv=refresh`"),
                       ("Links carry `?utm_source=mail`.", "a tracking parameter"), (f"The file holds `{key}`.", "a string in the shape of a key"),
                       ("It prints `CODE12`.", "the word `CODE`"), ("It prints CODE12.", "the word `CODE`")):
        fails = prose(text)
        assert len(fails) == 1 and f"the body outside its code blocks holds {word}" in fails[0], (text, fails)
    field = _code_entry()
    field["summary"] = "The page sets http-equiv=refresh."
    assert any("summary holds `http-equiv=refresh`" in f for f in _code_fails(field))
    # the build takes an em dash out of prose and spares it in a span, but the ticket text carries a labelled line as it is
    assert any("inline code span of a labelled line holds an em dash" in f for f in prose(f"Check `a {dash} b`."))
    assert prose(f"The actor signs as `a {dash} b` {dash} always.", "narrative") == []
    assert prose("The page holds `<meta http-equiv=\"refresh\">` and `CODE` and `utm`.") == []
    old = {"id": "2026-06-06/old", "body": f"Text `[SINGLE-SOURCE {dash} one]`.\n\n**Detection:** a paragraph with `w3wp.exe`."}
    assert _code_fails(old) == []


def test_the_scan_sees_what_the_build_sees():
    """The build removes control characters and direction overrides when it
    loads an entry, and scans after that. The gate reads each text as written
    and as loaded (the build's own `_strip_controls`), and refuses a character
    a reader cannot see: in any text what the load removes, in code every one."""
    import ast
    import collections
    import html
    import json
    import build_stops as bs
    import build
    key, dash, rlo = "ghp_" + "Z9" * 18, bs.EM_DASH, "\u202e"
    assert cr._key_shapes("") == [] and cr._BUILD_KEY_SCAN[1] is build._strip_controls, "the gate strips with the build's own function"
    assert cr._as_loaded(f"a{rlo}b\x01c\x7fd\te\nf") == "abcd\te\nf"

    def held(line: str) -> list[str]:
        return _code_fails(_code_entry(rule=f"  ```commands derived\n  {line}\n  ```"))

    def prose(text: str, where: str = "**Defender takeaway:** Patch first.") -> list[str]:
        e = _code_entry()
        e["body"] = e["body"].replace(where, where + " " + text) if where != "narrative" else text + "\n\n" + e["body"]
        return _code_fails(e)

    # a stop with a removed character inside it: the build finds it after the load, the text as written hides it
    def keyed(t: str) -> bool:
        return bool(build.scan_for_secrets(t) or build.scan_for_secrets(json.dumps(t)))

    cut = {
        "a direction override in a key": (f"grep -c ghp_{rlo}{'Z9' * 18} config", keyed, "shape of a key"),
        "a control character in a key": (f"grep -c ghp_\x01{'Z9' * 18} config", keyed, "shape of a key"),
        "a delete character in a key": (f"grep -c ghp_\x7f{'Z9' * 18} config", keyed, "shape of a key"),
        "in the refresh attribute": (f"grep -c http-equiv={rlo}refresh index.html", lambda t: bs.REFRESH_RE.search(html.escape(t)), "http-equiv=refresh"),
        "in a tracking parameter": (f"grep -c '?utm{rlo}_source=' access.log", lambda t: bs.UTM_RE.search(html.escape(t)), "tracking parameter"),
        "in a placeholder": (f"echo $CODE{rlo}1", lambda t: bs.CODE_PLACEHOLDER_STRICT_RE.search(t), "renderer placeholder"),
    }
    for name, (line, build_hits, word) in cut.items():
        assert not build_hits(line) and build_hits(build._strip_controls(line)), (name, "the case of this test is none any more")
        fails = held(line)
        assert len(fails) == 2 and word in fails[0] and "The site build stops or warns on it" in fails[0], (name, fails)
        assert "the site removes when it loads the entry (U+" in fails[1] and "take them out" in fails[1], (name, fails)
    # the same in prose, in an inline span and in a field: the stop and the character, each by its name
    for text, word in ((f"The file holds `ghp_{rlo}{'Z9' * 18}`.", "a string in the shape of a key"), (f"It prints `CODE{rlo}1`.", "the word `CODE`"),
                       (f"The page sets http-equiv={rlo}refresh.", "`http-equiv=refresh`")):
        fails = prose(text, "narrative")
        assert len(fails) == 2 and f"the body outside its code blocks holds {word}" in fails[0], (text, fails)
        assert "U+202E right-to-left override" in fails[1], fails
    # a character the load removes is refused wherever it stands, also where it hides no stop
    assert any("the body outside its code blocks holds character(s) the site removes" in f for f in prose(f"A name{rlo} reads backwards.", "narrative"))
    field = _code_entry()
    field["summary"] = "A flaw\x07."
    assert any("summary holds character(s) the site removes" in f and "U+0007 control character" in f for f in _code_fails(field))
    # in code no character a reader cannot see: zero width, a mark of direction, a soft hyphen, a line separator
    for ch, name in (("\u200b", "zero width space"), ("\u200f", "right-to-left mark"), ("\u00ad", "soft hyphen"),
                     ("\u2028", "line separator"), ("\ufeff", "zero width no-break space"), ("\u2060", "word joiner")):
        assert build._strip_controls(ch) == ch, "the load keeps this one, so only the gate stands before the page"
        fails = held(f"grep -c pass{ch}word config")
        assert len(fails) == 1 and f"character(s) a reader cannot see (U+{ord(ch):04X} {name})" in fails[0], (name, fails)
        assert prose(f"A word{ch} with it.", "narrative") == [], "prose may need one (a joiner, a mark in a name)"
    assert held("grep -c\tpassword config") == [] and held("grep -c p\u00e4ssword config") == []
    # an em dash in an inline span of a line that only the site reads as a labelled line: the ticket text carries it
    span = f"`setup {dash} done`"
    assert prose(f"The log says {span}.", "narrative") == [], "the control: a span of the story is spared by the build"
    for name, e in (("a variant of a label", dict(_code_entry(), body=_code_entry()["body"] + f"\n\n**Triage note:** the log says {span}.")),
                    ("another variant", dict(_code_entry(), body=_code_entry()["body"].replace("**Defender takeaway:** Patch first.",
                                                                                              f"**Defender note:** the log says {span}."))),
                    ("a label inside a paragraph", dict(_code_entry(), body=_code_entry()["body"].replace(
                        "How the flaw works", f"How the flaw works. **Triage:** the log says {span}. More"))),
                    ("the takeaway of a changelog section", dict(_code_entry(), body=_code_entry()["body"].replace(
                        "\n\n**Defender takeaway:** Patch first.", "") + f"\n\n## Update \u2014 2026-12-31T10:00:00Z\n\nNew facts.\n\n"
                        f"**Defender takeaway:** the log says {span}."))):
        fails = _code_fails(e)
        assert len(fails) == 1 and "inline code span of a labelled line holds an em dash" in fails[0], (name, fails)
    # the self check records an error or a warning at these places and no other. A new one is a new stop
    fn = next(n for n in ast.parse((cr.SITE_DIR / "build.py").read_text(encoding="utf-8")).body
              if isinstance(n, ast.FunctionDef) and n.name == "self_check")
    sites = collections.Counter(f"{n.func.value.id}.{n.func.attr}" for n in ast.walk(fn)
                                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                                and n.func.attr in ("append", "extend") and isinstance(n.func.value, ast.Name))
    assert dict(sites) == {"errors.append": 7, "errors.extend": 1, "warnings.append": 6, "emdash_pages.append": 2,
                           "utm_pages.append": 1, "umami_warnings.append": 1}, (
        f"`self_check` of site/build.py records at other places than before: {dict(sorted(sites.items()))}. A check that "
        "text of an entry can reach, a plain `in text` test included, gets its pattern in site/build_stops.py and a row in "
        "`_BUILD_STOPS` of tools/check_run.py, so that the gate refuses what the build stops on. Then set these numbers")


def test_only_entries_of_new_fires_are_held_to_the_detection_form():
    runs = {"OLD": {"prompt_version": "4.170"}, "NEW": {"prompt_version": "v4.171"}, "LATER": {"prompt_version": "4.172"}}
    takeaway = "\n\n**Defender takeaway:** Patch."
    para = {"id": "2026-12-31/para", "run_id": "NEW", "actions": [], "cves": [],
            "body": "Text.\n\n**Detection:** web server logs show requests to the endpoint." + takeaway}
    old = dict(para, id="2026-12-20/old", run_id="OLD")
    orphan = dict(para, id="2026-12-21/orphan", run_id="GONE")
    listed = dict(para, id="2026-12-31/listed", body="Text.\n\n**Detection:** look back to 20 October 2026:\n\n"
                  "- Web server logs: requests to the endpoint.\n- **Process creation:** a shell under the web server."
                  + takeaway)
    classless = dict(listed, id="2026-12-31/classless", body=listed["body"].replace("Web server logs:", "IIS logs:"))
    wordy = dict(listed, id="2026-12-31/wordy", body=listed["body"].replace("look back to 20 October 2026:",
                                                                         "Look back to 20 October 2026. The logs rotate weekly:"))
    none = dict(para, id="2026-12-31/none", body="Text." + takeaway)
    # a label the gate does not know is no way around the form
    near = dict(para, id="2026-12-31/near", body=para["body"].replace("**Detection:**", "**Detection and hunting:**"))
    colon = dict(para, id="2026-12-31/colon", body=para["body"].replace("**Detection:**", "**Detection**:"))
    es = [para, old, orphan, listed, classless, wordy, none, near, colon]
    for run in ({"run_id": "NEW", "prompt_version": "4.171"}, {"run_id": "LATER", "prompt_version": "4.172"}):
        ids = cr._short_entry_ids(es, runs, run, cr.DETECTION_ITEMS_FROM)
        assert ids == {e["id"] for e in es} - {old["id"], orphan["id"]}, ids
        new_ids = {e["id"] for e in es if e["run_id"] == run["run_id"]}
        fails, warns = _judge(cr.check_labelled_lines, es, new_ids, run, ids)
        assert not warns and len(fails) == 5, (fails, warns)
        assert all(f.startswith("detection-items: ") for f in fails)
        joined = " | ".join(fails)
        assert "/para: the `**Detection:**` part is a paragraph" in joined and "Web server logs" in joined, joined
        assert "/classless: 1 Detection item(s) open with no telemetry class (\"IIS logs: requests" in joined, joined
        assert "/wordy: the `**Detection:**` list has a lead-in of 2 sentences" in joined, joined
        assert "/near: a paragraph opens with `**Detection and hunting:**`: the label is the fixed string" in joined, joined
        assert "/colon: a paragraph opens with `**Detection**:`" in joined, joined
    # Each label once. A second Detection part on an entry of the list form is refused, whichever reader of labels
    # sees it: the gate's (a label that opens a paragraph) or the site's (bold words that open with Hunting, too).
    # An older entry keeps its warning and nothing more.
    more = "\n\n**Detection:** in the same period:\n\n- Process creation: a script host under the web server."
    twice = dict(listed, id="2026-12-31/twice", body=listed["body"].replace(takeaway, more + takeaway))
    bold = dict(listed, id="2026-12-31/bold", body=listed["body"].replace("Text.", "Text. **Hunting leads** stand in the report."))
    aged = dict(twice, id="2026-12-20/aged", run_id="OLD")
    run, both = {"run_id": "NEW", "prompt_version": "4.171"}, [listed, twice, bold, aged]
    ids = cr._short_entry_ids(both, runs, run, cr.DETECTION_ITEMS_FROM)
    fails, warns = _judge(cr.check_labelled_lines, both, {e["id"] for e in both if e["run_id"] == "NEW"}, run, ids)
    assert len(fails) == 2 and all("the main analysis has 2 Detection parts" in f and "merge them into one" in f for f in fails), fails
    assert "/twice: " in fails[0] and "/bold: " in fails[1] and all(f.startswith("detection-items: ") for f in fails), fails
    assert len(warns) == 2 and all("repeated" in w for w in warns) and "/aged: " in warns[1], warns
    # a fire on the prompt before the form judges nothing by it, and neither does a caller without the ids
    assert cr._short_entry_ids(es, runs, {"run_id": "NEW", "prompt_version": "4.170"}, cr.DETECTION_ITEMS_FROM) == set()
    assert _judge(cr.check_labelled_lines, es, {e["id"] for e in es}, {"run_id": "NEW", "prompt_version": "4.171"}) == ([], [])
    assert cr._short_entry_ids(es, runs, None) == {e["id"] for e in es} - {orphan["id"]}, "the word budget keeps its own version"


def _row(**kw):
    return {"id": "CVE-2026-1111", "vector": "network", "auth": "pre-auth", "status": ["patch-available"],
            "affected": "All before 41.3, plus 42.0 and 42.1", "fixed": "42.2 and 41.3", **kw}


RANGES = [{"product": "Example Server", "introduced": "0", "fixed": "41.3"},
          {"product": "Example Server", "introduced": "42.0", "last_affected": "42.1"}]


def test_structured_versions_have_one_shape_wherever_they_stand():
    names = ["Example Server"]
    d = lambda **kw: cr.cm.range_defects(_row(**kw), names)  # noqa: E731
    assert d() == [], "a row without the keys has no defect: the keys stand on new entries only"
    assert d(affected_ranges=RANGES, fixed_versions=["41.3", "42.2"], ranges_complete=True) == []
    assert d(affected_ranges=[], fixed_versions=[], ranges_complete=False) == [], "nothing stated is a legal statement"
    assert d(affected_ranges=[{"product": "Example Server", "introduced": "42.0"}], fixed_versions=[],
             ranges_complete=True) == [], "a range without an end is open: no fixed version yet"
    assert d(affected_ranges=[dict(RANGES[0], scheme="semver")], fixed_versions=["41.3"], ranges_complete=True) == []
    assert d(affected_ranges=[{"product": "Example Server", "introduced": "42.0", "last_affected": "42.0"}],
             fixed_versions=[], ranges_complete=True) == [], "one affected version starts and ends at itself"
    assert d(affected_ranges=[dict(RANGES[0], fixed="123.xxx.006.29800")], fixed_versions=["123.xxx.006.29800"],
             ranges_complete=False) == [], "a build with a model code in the middle is a version as the page prints it"
    # A bound for a branch whose start the page does not state ("11.x before 11.2.3") gives no range:
    # the fix stands in `fixed_versions`, and the row says that its ranges are not complete
    assert d(affected_ranges=[], fixed_versions=["11.2.3", "10.0.25"], ranges_complete=False) == []
    cases = [
        (dict(affected_ranges=[{"product": "Example Server", "introduced": "11.x", "fixed": "11.2.3"}], fixed_versions=[],
              ranges_complete=False), "affected_ranges[0].introduced is '11.x', a pattern for a branch and no version"),
        (dict(affected_ranges=[{"product": "Example Server", "introduced": "11.0", "last_affected": "11.0.*"}],
              fixed_versions=[], ranges_complete=False), "affected_ranges[0].last_affected is '11.0.*', a pattern"),
        (dict(affected_ranges=[{"product": "Example Server", "introduced": "42 X", "fixed": "42.2"}], fixed_versions=[],
              ranges_complete=False), "a start is never computed"),
        (dict(affected_ranges=RANGES, fixed_versions=["41.3", "42.2", "41.3"], ranges_complete=True),
         "fixed_versions[2] repeats '41.3': every first fixed version stands once"),
        (dict(affected_ranges=RANGES), "the three keys come together, `fixed_versions`, `ranges_complete` missing"),
        (dict(ranges_complete=False), "the three keys come together, `affected_ranges`, `fixed_versions` missing"),
        # the parser reads an unquoted 42.10 as the number 42.1: silent data loss
        (dict(affected_ranges=[dict(RANGES[0], fixed=42.10)], fixed_versions=[], ranges_complete=True),
         "affected_ranges[0].fixed is 42.1, a YAML float: quote every version"),
        (dict(affected_ranges=RANGES, fixed_versions=[41], ranges_complete=True), "fixed_versions[0] is 41, a YAML int"),
        (dict(affected_ranges=RANGES, fixed_versions=["42.2 and 41.3"], ranges_complete=True),
         "fixed_versions[0] is '42.2 and 41.3': one version as the cited page prints it"),
        (dict(affected_ranges=[dict(RANGES[0], fixed="no fix planned")], fixed_versions=[], ranges_complete=False),
         "affected_ranges[0].fixed is 'no fix planned': one version"),
        (dict(affected_ranges=[dict(RANGES[0], last_affected="41.2")], fixed_versions=[], ranges_complete=True),
         "has `fixed` and `last_affected`: one end only"),
        (dict(affected_ranges=[dict(RANGES[0], product="Example Server 41")], fixed_versions=[], ranges_complete=True),
         "product 'Example Server 41' is none of the entry's `affected_products[]`"),
        (dict(affected_ranges=[{"product": "Example Server", "fixed": "41.3"}], fixed_versions=[], ranges_complete=True),
         "affected_ranges[0] has no `introduced`: the start the cited page states"),
        (dict(affected_ranges=[dict(RANGES[0], status="affected")], fixed_versions=[], ranges_complete=True),
         "has the key `status`, which is none of"),
        (dict(affected_ranges=["before 41.3"], fixed_versions=[], ranges_complete=False), "affected_ranges[0] is 'before 41.3': a mapping"),
        (dict(affected_ranges=None, fixed_versions=[], ranges_complete=False), "`affected_ranges` is None: a list of ranges"),
        (dict(affected_ranges=RANGES, fixed_versions="41.3", ranges_complete=True), "`fixed_versions` is '41.3': a list"),
        (dict(affected_ranges=RANGES, fixed_versions=[], ranges_complete="true"), "`ranges_complete` is 'true': `true` or `false`"),
        (dict(affected_ranges=[], fixed_versions=["41.3"], ranges_complete=True), "`ranges_complete: true` without a range"),
        # a key that looks like one of the three and is not would pass in silence
        (dict(affected_range=RANGES), "key `affected_range` is none of affected_ranges, fixed_versions, ranges_complete"),
        (dict(fixed_version=["41.3"]), "key `fixed_version` is none of"),
        (dict(range_complete=True), "key `range_complete` is none of"),
        (dict(affected_versions=["41.0"]), "key `affected_versions` is none of"),
    ]
    for kw, want in cases:
        got = d(**kw)
        assert any(want in g for g in got), (kw, got)
    # the keys other rows of the store carry stay legal
    assert d(note="x", cvss_note="y", status_note="z", epss=0.4, cvss_version="3.1") == []
    # the build and the gate see the same check: it stands in the content model
    taxonomy = {"cve_vectors": {"network"}, "cve_auth": {"pre-auth"}, "cve_status": {"patch-available"}}
    e = {"id": "2026-12-31/x", "affected_products": names, "cves": [_row(affected_ranges=RANGES)]}
    assert any("CVE-2026-1111: the three keys come together" in m for m in cr.cm.validate_entry(e, taxonomy))
    # the subset parser keeps a quoted version and turns a bare one into a number
    doc = cr.cm.parse_yaml_subset('fixed_versions: ["42.10", 42.10]\nranges_complete: true\n')
    assert doc == {"fixed_versions": ["42.10", 42.1], "ranges_complete": True}, doc
    # no row of the store has a defect (a copy without entries has no row)
    rows = [(e["id"], c, e.get("affected_products")) for e in cr.cm.collect_entries(cr.ROOT / "entries", cr.ROOT)
            for c in e.get("cves") or [] if isinstance(c, dict)]
    assert not [i for i, c, names in rows if cr.cm.range_defects(c, names)]


def test_a_new_entry_says_ranges_complete_on_every_row_and_an_older_one_is_never_asked():
    runs = {"OLD": {"prompt_version": "4.171"}}
    new = {"id": "2026-12-31/new", "run_id": "NEW", "cves": [_row(), _row(id="CVE-2026-2222", affected_ranges=[],
                                                                       fixed_versions=[], ranges_complete=False)]}
    full = dict(new, id="2026-12-31/full", cves=[_row(affected_ranges=RANGES, fixed_versions=["41.3"], ranges_complete=True)])
    bare = dict(new, id="2026-12-31/no-cve", cves=[])
    old = dict(new, id="2026-12-20/old", run_id="OLD")
    orphan = dict(new, id="2026-12-21/orphan", run_id="GONE")
    es = [new, full, bare, old, orphan]
    for run in ({"run_id": "NEW", "prompt_version": "4.172"}, {"run_id": "NEW", "prompt_version": "v4.180"}):
        owed = cr._short_entry_ids(es, runs, run, cr.STRUCTURED_VERSIONS_FROM)
        assert owed == {new["id"], full["id"], bare["id"]}, owed
        fails, warns = _judge(cr.check_structured_versions, es, [], owed)
        assert not warns and len(fails) == 1, (fails, warns)
        assert fails[0].startswith("structured-versions: 2026-12-31/new: CVE-2026-1111 without `ranges_complete`"), fails
    # a fire that started on the prompt before the keys owes nothing, whenever it publishes
    assert cr._short_entry_ids(es, runs, {"run_id": "NEW", "prompt_version": "4.171"}, cr.STRUCTURED_VERSIONS_FROM) == set()
    assert _judge(cr.check_structured_versions, es, [], set()) == ([], [])
    # A row that a later update adds to an entry that is new enough owes the keys like the rows it was published
    # with, and an update of an older entry is never asked
    runs = {"OLD": {"prompt_version": "4.171"}, "FIRST": {"prompt_version": "4.172"}}
    grown = dict(new, id="2026-12-31/grown", run_id="FIRST")
    aged = dict(new, id="2026-12-20/aged", run_id="OLD")
    owed = cr._short_entry_ids([grown, aged], runs, {"run_id": "LATER", "prompt_version": "4.175"}, cr.STRUCTURED_VERSIONS_FROM)
    assert owed == {grown["id"]}, owed
    saved, cr_er = None, __import__("entry_record")
    saved, cr_er.ranges_backfill = cr_er.ranges_backfill, lambda *a, **k: ""
    try:
        fails, warns = _judge(cr.check_structured_versions, [], [grown, aged], owed)
    finally:
        cr_er.ranges_backfill = saved
    assert not warns and len(fails) == 1 and "2026-12-31/grown: CVE-2026-1111 without `ranges_complete`" in fails[0] \
        and "a row that an update adds too" in fails[0], fails


def test_a_version_without_quotes_that_another_reader_types_fails():
    # This repo's parser keeps these as text, so the shape check passes them. PyYAML reads a date, 62, 16 and 1000.0,
    # and the store is read by other parsers: a version is the same string in each of them.
    front = ('cves:\n  - id: CVE-2026-1111\n    affected: "before 41.3"\n    affected_ranges:\n'
             '      - { product: "Example Server", introduced: %s, fixed: %s }\n'
             '    fixed_versions: [%s]\n    ranges_complete: false\n')
    assert cr.unquoted_versions(front % ('"0"', '"41.3"', '"41.3", "2024-06-01", "1:2", "0x10", "1e3"')) == []
    got = cr.unquoted_versions(front % ('"0"', "2024-06-01", "1:2, 0x10, 1.2.3, v1.2"))
    assert len(got) == 3 and "CVE-2026-1111: affected_ranges[0].fixed stands without quotes" in got[0] \
        and "takes '2024-06-01' as a date" in got[0], got
    assert "fixed_versions[0]" in got[1] and "'1:2' as a int (62)" in got[1] and "fixed_versions[1]" in got[2], got
    # a bare number is the shape check's finding (the repo's parser reads it as one too), said once
    assert cr.unquoted_versions(front % ("0", "42.10", "41")) == []
    assert cr.unquoted_versions('cves:\n  - id: CVE-2026-1111\n    fixed: 2024-06-01\n') == [], "only the structured keys"
    # in the gate: on the file of an entry of the fire, old or new, and over the whole store
    tmp = Path(tempfile.mkdtemp())
    try:
        (tmp / "entries" / "2026-12-31").mkdir(parents=True)
        (tmp / "entries" / "2026-12-31" / "x.md").write_text(
            "---\n" + front % ('"0"', "2024-06-01", '"41.3"') + "---\n\nBody.\n", encoding="utf-8")
        e = {"id": "2026-12-31/x", "run_id": "NEW", "cves": [_row(affected_ranges=[], fixed_versions=[], ranges_complete=False)]}
        fails, warns = _judge(cr.check_structured_versions, [e], [], {e["id"]}, tmp)
        assert not warns and len(fails) == 1 and "structured-versions: 2026-12-31/x: CVE-2026-1111: " \
            "affected_ranges[0].fixed stands without quotes" in fails[0], fails
        fails, _ = _judge(cr.check_version_quotes, [e], tmp)
        assert len(fails) == 1 and "stands without quotes" in fails[0], fails
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # no entry on file has the keys yet, so none fails
    assert _judge(cr.check_version_quotes, cr.cm.collect_entries(cr.ROOT / "entries", cr.ROOT)) == ([], [])


def test_structured_versions_start_with_the_prompt_that_states_them():
    head = cr.CHANGELOG_HEAD_RE.search((cr.ROOT / "prompts" / "CHANGELOG.md").read_text(encoding="utf-8"))
    assert cr._prompt_version_tuple(head.group(1)) >= cr.STRUCTURED_VERSIONS_FROM, "the gate asks for keys no prompt states yet"
    import entry_record as er
    assert er.RANGES_SINCE == cr.STRUCTURED_VERSIONS_FROM, "the record tool and the gate start the keys with the same version"
    import findings_close as fc
    assert fc.PRODUCT_SUMMARY_WORDS == cr.PRODUCT_SUMMARY_WORDS, "the worker and the gate hold a summary to the same bound"
    prompt = (cr.ROOT / "prompts" / "cti-run.md").read_text(encoding="utf-8")
    assert all(f"`{k}`" in prompt for k in cr.cm.RANGE_ROW_KEYS) and "`summary_source`" in prompt
    template = (cr.ROOT / "prompts" / "entry-template.md").read_text(encoding="utf-8")
    assert all(f"{k}:" in template for k in cr.cm.RANGE_ROW_KEYS)
    worker = (cr.ROOT / ".claude" / "agents" / "cti-research.md").read_text(encoding="utf-8")
    assert all(k in worker for k in (*cr.cm.RANGE_ROW_KEYS, "product_summaries"))


def test_every_structured_version_is_looked_up_on_the_cited_pages():
    tmp = Path(tempfile.mkdtemp())
    saved = (cr.WORK_DIR, cr.warn, cr.ok, cr._CACHE_ONLY)
    warns = []
    try:
        import hashlib
        cr.WORK_DIR = tmp
        cr._CACHE_ONLY = True
        cr.warn = lambda label, detail="": warns.append((label, detail))
        cr.ok = lambda *a, **k: None
        (tmp / "r1" / "quote-bodies").mkdir(parents=True)
        url = "https://vendor.example/sa-1"
        key = hashlib.sha1(url.encode()).hexdigest()[:16]
        (tmp / "r1" / "quote-bodies" / f"{key}.extract.txt").write_text(
            f"<!-- {url} -->\n" + "All versions before 41.3 are affected, and 42.0 through 42.1-RC2. Fixed in 141.5. " * 30)
        row = _row(affected="before 41.3", fixed="41.3", affected_ranges=[
            {"product": "Example Server", "introduced": "0", "fixed": "41.3"},
            {"product": "Example Server", "introduced": "42.0", "last_affected": "42.1-rc2"}],
            fixed_versions=["41.3"], ranges_complete=True)
        e = {"id": "2026-12-31/x", "run_id": "r1", "body": "", "updates": [], "sources": [{"url": url}], "cves": [row]}
        cr.check_field_tokens([e], "r1", skip=False, updated_ids=set())
        assert not warns, f"a version of two parts is found, the start \"0\" is no version of a page: {warns}"
        # a version no cited page carries is a claim without a source, in a range and in the list alike
        row["affected_ranges"][1]["last_affected"] = "42.3"
        row["fixed_versions"] = ["41.3", "41.5"]
        cr.check_field_tokens([e], "r1", skip=False, updated_ids=set())
        got = " | ".join(d for _, d in warns)
        assert len(warns) == 2 and "cves[0].affected_ranges[1].last_affected states version '42.3'" in got, warns
        assert "cves[0].fixed_versions[1] states version '41.5'" in got, "41.5 inside 141.5 is another number"
        # A structured version is one whole version: 42.1 is not on a page that prints 42.1.5 (a bare `42.10` that
        # lost its zero would pass otherwise), and a sentence's full stop after it ends no version
        warns.clear()
        (tmp / "r1" / "quote-bodies" / f"{key}.extract.txt").write_text(
            f"<!-- {url} -->\n" + "Fixed in 42.1.5 and in 41.3. Builds before 7.2.2-h1 are open. " * 30)
        row["affected_ranges"] = [{"product": "Example Server", "introduced": "0", "fixed": "41.3"}]
        row["fixed_versions"] = ["41.3", "42.1", "7.2.2-H1"]
        cr.check_field_tokens([e], "r1", skip=False, updated_ids=set())
        assert len(warns) == 1 and "cves[0].fixed_versions[1] states version '42.1'" in warns[0][1], warns
        assert cr._token_on_pages("version", "42.1", ["fixed in 42.1.5"]), "a version in a sentence is found as before"
        assert not cr._token_on_pages("whole-version", "42.1", ["fixed in 42.1.5"])
        assert cr._token_on_pages("whole-version", "42.1", ["fixed in v42.1."])
    finally:
        cr.WORK_DIR, cr.warn, cr.ok, cr._CACHE_ONLY = saved
        shutil.rmtree(tmp, ignore_errors=True)
    # a release of four parts that only a structured key names is no address
    body = "Appliances that answer as 12.5.40.7 are open to the flaw."
    plain = {"id": "2026-12-31/y", "body": body, "cves": [_row()]}
    keyed = dict(plain, cves=[_row(affected_ranges=[], fixed_versions=["12.5.40.7"], ranges_complete=False)])
    assert _judge(cr.check_no_iocs, [plain])[0] and not _judge(cr.check_no_iocs, [keyed])[0]


def test_what_a_product_is_names_its_page_and_keeps_its_bound():
    cite = " (Example Corp, 2026-12-31)."
    rec = lambda **kw: {"key": "product:example-server", "type": "product", "name": "Example Server", **kw}  # noqa: E731
    d = cr.product_summary_defects
    page = "https://vendor.example/products/example-server"
    assert d(rec()) == [] and d(rec(summary="A summary from before the key, of any length. " * 12)) == [], \
        "a record without `summary_source` is not judged: the summaries on file stay as they are"
    assert d(rec(summary="Application server that runs business applications" + cite, summary_source=page)) == []
    assert d(rec(summary=" ".join(["word"] * 35) + cite, summary_source=page)) == [], "the citation is not counted"
    assert any("36 words without its citation, at most 35" in m
               for m in d(rec(summary=" ".join(["word"] * 36) + cite, summary_source=page)))
    assert any("does not close with `(Publisher, YYYY-MM-DD)`" in m for m in d(rec(summary="A server.", summary_source=page)))
    assert any("`summary_source` without a `summary`" in m for m in d(rec(summary_source=page)))
    for bad in ("vendor.example/products", "ftp://vendor.example/x", "", None, "https://vendor.example/a b"):
        assert any("the http or https address" in m for m in d(rec(summary="A server" + cite, summary_source=bad))), bad
    if shutil.which("git") is None:
        print("  skip the run scope of test_what_a_product_is_names_its_page_and_keeps_its_bound: no git")
        return
    tmp = Path(tempfile.mkdtemp())
    try:
        reg = tmp / "entities" / "registry.yaml"
        reg.parent.mkdir()

        def write(**summaries):
            text = "schema: 1\nentities:\n"
            for slug, name in (("new-server", "New Server"), ("old-gateway", "Old Gateway"), ("old-tool", "Old Tool"),
                               ("bare-tool", "Bare Tool")):
                text += f'  - key: "product:{slug}"\n    type: product\n    name: {name}\n    aliases: []\n'
                for k, v in (summaries.get(slug.replace("-", "_")) or {}).items():
                    text += f'    {k}: "{v}"\n'
            reg.write_text(text, encoding="utf-8")
            return cr.cm.load_registry(reg)
        on_file = {"summary": "Gateway of Example Corp, with fifty words that nobody counts" + cite}
        write(old_gateway=on_file)
        g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a],  # noqa: E731
                                      cwd=tmp, capture_output=True, text=True, check=True)
        g("init", "-q"); g("add", "-A"); g("commit", "-qm", "base")
        # The fire's new entry names New Server and Bare Tool (and a name without a record). Old Gateway has a
        # summary on file, Old Tool has none, and only older entries name those two.
        new = [{"id": "2026-12-31/x", "run_id": "r1", "affected_products": ["New Server", "Bare Tool", "Example Corp Suite"]}]
        judge = lambda registry, **kw: _judge(cr.check_product_summaries, registry, run_id="r1", new_entries=new,  # noqa: E731
                                              content_root=tmp, **kw)
        gateway_page = "https://vendor.example/products/old-gateway"
        wrote = {"summary": "Application server that runs business applications" + cite}
        notes, keep = [], cr.note
        cr.note = lambda label, detail="": notes.append(detail)
        try:
            # nothing written: the record on file passes, and the products without a summary are a note, never a warning
            assert judge(write(old_gateway=on_file)) == ([], [])
            assert len(notes) == 1 and "2 product(s) of this fire's new entries have no summary (Bare Tool, New Server)" in notes[0], notes
            # the note is for fires that owe the summary: an entry of a fire on an older prompt is not listed
            del notes[:]
            assert judge(write(old_gateway=on_file), owed=set()) == ([], []) and not notes, notes
            assert judge(write(old_gateway=on_file), owed={"2026-12-31/x"}) == ([], []) and len(notes) == 1, notes
            # a summary this fire wrote for a product of its new entry needs the page it rests on
            fails, warns = judge(write(old_gateway=on_file, new_server=wrote))
            assert not warns and len(fails) == 1 and "product:new-server: this fire wrote the summary and names no `summary_source`" in fails[0], fails
            assert judge(write(old_gateway=on_file, new_server={**wrote, "summary_source": page})) == ([], [])
            # a summary on file is never rewritten, with a page or without, and never loses its text or gains a page
            for changed in ({"summary": "The leading gateway of Example Corp" + cite, "summary_source": gateway_page},
                            {"summary": "Gateway of Example Corp" + cite}, {**on_file, "summary_source": gateway_page}, {}):
                fails, _ = judge(write(old_gateway=changed))
                assert len(fails) == 1 and "product:old-gateway: this fire changed a summary that stood on the record" in fails[0], (changed, fails)
            # and no product of an older entry gets one: nothing is backfilled
            fails, _ = judge(write(old_gateway=on_file, old_tool={"summary": "Tool of Example Corp" + cite,
                                                                   "summary_source": "https://vendor.example/products/old-tool"}))
            assert len(fails) == 1 and "product:old-tool: this fire gave the record a summary, and no new entry of the fire " \
                "names the product" in fails[0], fails
            # the reviewer's case: one fire does all three, and only the summary of its own product stands
            fails, _ = judge(write(new_server={**wrote, "summary_source": page},
                                   old_gateway={"summary": "The leading gateway" + cite, "summary_source": gateway_page},
                                   old_tool={"summary": "Tool of Example Corp" + cite, "summary_source": gateway_page}))
            assert sorted(f.split(":")[2] for f in fails) == ["old-gateway", "old-tool"], fails
        finally:
            cr.note = keep
        # Outside a fire there is no run id and the whole store is read: only the form of a record that names its
        # page. That is how the operator corrects a summary.
        assert _judge(cr.check_product_summaries, write(old_gateway={"summary": "Gateway of Example Corp" + cite,
                                                                      "summary_source": gateway_page},
                                                        new_server=wrote), content_root=tmp) == ([], [])
        fails, _ = _judge(cr.check_product_summaries, write(new_server={"summary": "A server.", "summary_source": page}),
                          content_root=tmp)
        assert len(fails) == 1 and "does not close with" in fails[0], fails
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # every product without a summary is named, however many there are
    registry = {f"product:tool-{n:02d}": {"key": f"product:tool-{n:02d}", "type": "product", "name": f"Tool {n:02d}", "aliases": []}
                for n in range(1, 13)}
    registry["product:tool-03"]["summary"] = "Said."
    got = cr.cm.products_without_summary([{"affected_products": [f"Tool {n:02d}" for n in range(1, 13)] + ["Tool 99"]}], registry)
    assert [name for _, name in got] == [f"Tool {n:02d}" for n in range(1, 13) if n != 3], got
    # no record on file fails
    assert _judge(cr.check_product_summaries, cr.cm.load_registry(cr.ROOT / "entities" / "registry.yaml")) == ([], [])


def test_the_detection_form_starts_with_the_prompt_that_states_it():
    head = cr.CHANGELOG_HEAD_RE.search((cr.ROOT / "prompts" / "CHANGELOG.md").read_text(encoding="utf-8"))
    assert cr._prompt_version_tuple(head.group(1)) >= cr.DETECTION_ITEMS_FROM, "the gate asks for a form no prompt states yet"
    import word_budget as wb
    assert wb.ITEMS_SINCE == cr.DETECTION_ITEMS_FROM, "the outline and the gate start the list form with the same version"
    prompt = (cr.ROOT / "prompts" / "cti-run.md").read_text(encoding="utf-8")
    assert "`- <Class>: <sign>`" in prompt and "telemetry_classes" in prompt
    assert set(cr.SHIPPED_CODE_FORMATS) == {"sigma", "commands"} and all(f"`{f}`" in prompt for f in cr.SHIPPED_CODE_FORMATS)


if __name__ == "__main__":
    sys.exit(main())

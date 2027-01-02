#!/usr/bin/env python3
"""Stdlib-only offline self-test for the `extract` ladder's no-trafilatura path.

    python3 tools/test_fetch_source_extract.py

Without trafilatura the ladder used to return the raw HTML of every page,
100 to 400 K characters of markup a research agent then reads in full. It
now falls back to stdlib text (`stdlib-direct`) and says so once on stderr.
A page with no main content comes back as slimmed markup (links, dates and
JSON data kept, scripts dropped), and a client-rendered shell is never
dumped: the reader renders it or the call fails with a pointer to WebFetch.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import subprocess
import sys
import types
import unittest.mock
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fetch_source_extract_under_test", _HERE / "fetch_source.py")
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)

PARA = ("Acme fixed a pre-authentication remote code execution flaw in Gateway 4.2 and says "
        "attackers exploited it against exposed management interfaces before the patch. ")
PAGE = f"""<!doctype html><html><head><title>Acme advisory AS-1</title>
<script>var tracking = "do not keep this";</script><style>.x{{color:red}}</style></head>
<body><header><nav><a href="/">Home</a> Products Support</nav></header>
<main><h1>Advisory AS-1</h1><p>{PARA * 3}</p><ul><li>Gateway 4.2.0 to 4.2.6</li></ul></main>
<footer>Copyright Acme</footer></body></html>"""


def test_stdlib_readable_keeps_main_text_only():
    out = fs.stdlib_readable(PAGE, "https://acme.example/as-1")
    assert out.startswith("---\ntitle: Acme advisory AS-1\nurl: https://acme.example/as-1\n---\n"), out[:120]
    assert "# Advisory AS-1" in out and "- Gateway 4.2.0 to 4.2.6" in out, out
    assert "pre-authentication remote code execution" in out
    for gone in ("tracking", "color:red", "Products Support", "Copyright"):
        assert gone not in out, gone
    assert "<" not in out, "no markup survives"


def test_stdlib_readable_without_main_uses_the_body():
    html = f"<html><body><div><p>{PARA * 3}</p></div><aside>related links</aside></body></html>"
    out = fs.stdlib_readable(html)
    assert "pre-authentication" in out and "related links" not in out, out


def test_extract_page_falls_back_to_stdlib_text_without_trafilatura():
    saved = (fs.fetch, fs._trafilatura, fs._jina_fetch, sys.stderr)
    fs.fetch = lambda url, accept=None: (200, PAGE.encode(), {})
    fs._trafilatura = lambda: None
    fs._jina_fetch = lambda url: (_ for _ in ()).throw(AssertionError("must not spend reader credit"))
    fs._warned_no_trafilatura = False
    err = io.StringIO()
    sys.stderr = err
    try:
        text, method = fs.extract_page("https://acme.example/as-1")
        fs.extract_page("https://acme.example/as-1")
    finally:
        fs.fetch, fs._trafilatura, fs._jina_fetch, sys.stderr = saved
    assert method == "stdlib-direct", method
    assert "<html" not in text.lower() and "Advisory AS-1" in text
    assert err.getvalue().count("trafilatura is not installed") == 1, err.getvalue()


LISTING = ("<!doctype html><html><head><title>Advisories</title>"
           '<link rel="stylesheet" href="/site.css"><link rel="alternate" type="application/rss+xml" href="/feed.xml">'
           '<script>window.app = {"big": "' + "x" * 5000 + '"};</script>'
           '<script type="application/ld+json">{"@type": "WebPage", "datePublished": "2026-12-01"}</script>'
           "<style>.row{color:red}</style><!-- build 1234 --></head><body>"
           '<svg><path d="M0 0L10 10"/></svg><table>'
           + "".join(f'<tr style="height:2px"><td><a href="/adv/AS-{i}">Advisory AS-{i}: Gateway flaw</a></td>'
                     f'<td><time datetime="2026-11-{i:02d}">Nov {i}</time></td></tr>' for i in range(1, 30))
           + "</table></body></html>")


def test_slim_html_keeps_what_recipes_grep():
    out = fs.slim_html(LISTING)
    for kept in ('href="/adv/AS-7"', '<time datetime="2026-11-07">', '"datePublished": "2026-12-01"',
                 'rel="alternate" type="application/rss+xml" href="/feed.xml"', "Advisory AS-29: Gateway flaw"):
        assert kept in out, kept
    for gone in ("window.app", "color:red", "build 1234", "<svg", "site.css", 'style="'):
        assert gone not in out, gone
    assert len(out) < len(LISTING) / 2, (len(out), len(LISTING))


def _ladder(page: str, jina, browser=lambda url: None):
    saved = (fs.fetch, fs._trafilatura_fetch, fs._jina_fetch, fs.extract_readable, fs._browser_render)
    fs._browser_render = browser
    fs.fetch = lambda url, accept=None: (200, page.encode(), {})
    fs._trafilatura_fetch = lambda url: None
    fs._jina_fetch = jina
    fs.extract_readable = lambda html, url=None: "---\ntitle: x\n---\nMenu"  # no main content found
    try:
        return fs.extract_page("https://vendor.example/advisories")
    finally:
        fs.fetch, fs._trafilatura_fetch, fs._jina_fetch, fs.extract_readable, fs._browser_render = saved


def test_listing_comes_back_slimmed_without_reader_credit():
    text, method = _ladder(LISTING, lambda url: (_ for _ in ()).throw(AssertionError("no reader credit")))
    assert method == "direct-raw" and 'href="/adv/AS-1"' in text and "window.app" not in text, method


SHELL = ("<!doctype html><html><head><title>Support</title><script>" + "var a=1;" * 20000
         + "</script></head><body><div id=app>Loading</div></body></html>")


def test_small_static_page_is_not_a_shell():
    page = ("<!doctype html><html><head><title>blog</title>" + '<meta name="x" content="' + "y" * 2000 + '">'
            '</head><body><nav><a href="/">home</a></nav><main><ul><li><span class="date">2026-10-21</span> '
            '<a href="/blog/smb-signing/">Defeating enforced SMB signing</a></li></ul></main></body></html>')
    text, method = _ladder(page, lambda url: (_ for _ in ()).throw(AssertionError("no reader credit")))
    assert method == "direct-raw" and 'href="/blog/smb-signing/"' in text, method


def test_client_rendered_shell_is_never_dumped():
    rendered = "Title: Support\n\nMarkdown Content:\n" + "Advisory text with fixed versions. " * 40
    text, method = _ladder(SHELL, lambda url: rendered)
    assert method == "jina" and text == rendered, method
    for reader in (lambda url: "Title: Support\n\nMarkdown Content:\nLoading\n\nLinks/Buttons:\n- [x](https://a)",
                   lambda url: (_ for _ in ()).throw(RuntimeError("HTTP 402"))):
        try:
            _ladder(SHELL, reader)
        except RuntimeError as exc:
            assert "client-rendered shell" in str(exc) and "fetch tool" in str(exc), exc
        else:
            raise AssertionError("a shell must fail with guidance, not return its markup")


def test_a_shell_is_rendered_in_the_browser_before_the_reader():
    no_credit = lambda url: (_ for _ in ()).throw(AssertionError("no reader credit"))
    text, method = _ladder(SHELL, no_credit, browser=lambda url: "Advisory text")
    assert (text, method) == ("Advisory text", "browser")
    # a page that is no shell, or that served a challenge, never opens the browser
    never = lambda url: (_ for _ in ()).throw(AssertionError("no browser"))
    assert _ladder(LISTING, no_credit, browser=never)[1] == "direct-raw"
    blocked = "<html><head><title>Just a moment...</title></head><body>" + "x " * 400 + "cf-challenge</body></html>"
    assert _ladder(blocked, lambda url: "Title: x\n\nMarkdown Content:\ntext", browser=never)[1] == "jina"


def test_a_rendered_page_keeps_its_table_cells_and_drops_a_challenge():
    prose = "RSA has addressed a critical vulnerability in the CT-KIP service. " * 12
    page = {"status": 200, "url": "https://vendor.example/a", "text": "RSA-2026-21\nCVE-2026-103052\nCritical\n" + prose * 2,
            "html": "<html><body><main><p>" + prose + "</p></main></body></html>"}
    saved = (fs.subprocess.run, fs._check_url)
    fs._check_url = lambda url: None
    run = lambda page, rc=0: lambda *a, **k: types.SimpleNamespace(returncode=rc, stdout=json.dumps(page).encode())
    try:
        with unittest.mock.patch("shutil.which", return_value="/usr/bin/node"):
            fs.subprocess.run = run(page)
            text = fs._browser_render("https://vendor.example/a")
            assert "CVE-2026-103052" in text and "## Visible text of the rendered page" in text, text
            for bad in (dict(page, status=404), dict(page, text="Loading"), dict(page, url="https://vendor.example/login"),
                        dict(page, html="<html><title>Just a moment...</title><body>cf-challenge</body></html>")):
                fs.subprocess.run = run(bad)
                assert fs._browser_render("https://vendor.example/a") is None, bad
            fs.subprocess.run = run(page, rc=1)
            assert fs._browser_render("https://vendor.example/a") is None
        with unittest.mock.patch("shutil.which", return_value=None):
            assert fs._browser_render("https://vendor.example/a") is None
    finally:
        fs.subprocess.run, fs._check_url = saved


def test_the_renderer_refuses_private_addresses():
    import shutil
    if not shutil.which("node"):
        return
    code = ("const r=require(process.argv[1]);(async()=>{const o=[];for(const h of ['127.0.0.1','10.1.2.3','169.254.169.254',"
            "'172.16.0.1','192.168.1.1','100.64.0.1','::1','fd00::1','::ffff:10.0.0.1'])o.push(r.privateAddress(h));"
            "o.push(!r.privateAddress('93.184.216.34'));o.push(!(await r.allowed('http://example.com/')));"
            "o.push(!(await r.allowed('https://127.0.0.1/')));o.push(!(await r.allowed('file:///etc/passwd')));console.log(o.every(Boolean))})()")
    out = subprocess.run(["node", "-e", code, str(_HERE / "render_page.js")], capture_output=True, text=True, timeout=30)
    assert out.stdout.strip() == "true", out


def test_a_missing_page_never_reaches_the_reader():
    saved = (fs.fetch, fs._trafilatura_fetch, fs._jina_fetch)
    page = b"<html><body><h1>Page not found</h1><p>" + b"Sorry, nothing lives here. " * 20 + b"</p></body></html>"
    fs.fetch = lambda url, accept=None, **_k: (404, page, {})
    fs._trafilatura_fetch = lambda url: (_ for _ in ()).throw(AssertionError("no second direct rung on a 404"))
    fs._jina_fetch = lambda url, **_k: (_ for _ in ()).throw(AssertionError("must not spend reader credit"))
    try:
        for call in (fs.extract_page, fs.smart_fetch):
            try:
                call("https://vendor.example/security/bulletin/2026-12-01")
            except fs.PageGone as exc:
                assert "does not exist" in str(exc) and "404" in str(exc), exc
            else:
                raise AssertionError("a 404 must end the ladder")
        # an app shell served with 404 is no verdict: the reader renders it
        shell = b"<html><head>" + b"<script src='/app.js'></script>" * 800 + b"</head><body><div id=root></div></body></html>"
        fs.fetch = lambda url, accept=None, **_k: (404, shell, {})
        fs._jina_fetch = lambda url, **_k: "Title: Bulletin\n\nMarkdown Content:\n" + "Fixed in 4.2. " * 40
        text, method = fs.smart_fetch("https://app.example/advisories/77")
        assert method == "jina", method
    finally:
        fs.fetch, fs._trafilatura_fetch, fs._jina_fetch = saved


def test_an_api_read_never_reaches_the_reader():
    # v4.151 (2026-12-22 S3): a short Bugzilla REST answer went to the reader
    saved = (fs.fetch, fs._jina_fetch)
    fs._jina_fetch = lambda url, **_k: (_ for _ in ()).throw(AssertionError("must not spend reader credit"))
    try:
        fs.fetch = lambda url, accept=None, **_k: (200, b'{"bugs":[{"id":1,"status":"NEW"}]}', {})
        text, method = fs.smart_fetch("https://bugzilla.example/rest/bug/1?include_fields=id,status")
        assert method == "direct" and '"status":"NEW"' in text, (method, text)
        fs.fetch = lambda url, accept=None, **_k: (503, b"busy", {})
        for url in ("https://bugzilla.example/rest/bug/1", "https://x.example/data/index.json",
                    "https://x.example/api/v1/items?page=2"):
            try:
                fs.smart_fetch(url)
            except RuntimeError as exc:
                assert "no reader fallback" in str(exc), exc
            else:
                raise AssertionError("a failed API read must end the ladder")
    finally:
        fs.fetch, fs._jina_fetch = saved


def test_a_pdf_served_without_a_pdf_suffix_reads_as_text():
    # v4.152 (2026-12-23 R4): CAREL's advisory link served a PDF that extract
    # cached as 233 KB of PDF bytes
    import zlib
    payload = b"BT /F1 12 Tf (Affected: boss Mini 1.6.0 and earlier) Tj ET"
    comp = zlib.compress(payload)
    pdf = (b"%PDF-1.7\n1 0 obj<</Length " + str(len(comp)).encode() + b"/Filter/FlateDecode>>stream\n"
           + comp + b"\nendstream endobj\ntrailer<<>>\n%%EOF" + b" " * 600)
    saved = (fs.fetch, fs._jina_fetch)
    fs._jina_fetch = lambda url, **_k: (_ for _ in ()).throw(AssertionError("must not spend reader credit"))
    try:
        fs.fetch = lambda url, accept=None, **_k: (200, pdf, {"Content-Type": "application/octet-stream"})
        url = "https://cms.vendor.example/documents/d/global/202673_security_advisory"
        for reader in (fs.extract_page, fs.smart_fetch):
            text, method = reader(url)
            assert method == "pdf", (reader, method)
            assert "Affected: boss Mini 1.6.0 and earlier" in text and "%PDF" not in text, text
            assert text.startswith(f"PDF document: {url}"), text
        fs.fetch = lambda url, accept=None, **_k: (200, b"%PDF-1.7\n/Encrypt 5 0 R\n" + b"x" * 600, {})
        text, method = fs.extract_page(url)
        assert method == "pdf" and "not extractable here" in text and "encrypted" in text, text
    finally:
        fs.fetch, fs._jina_fetch = saved


def test_a_forum_post_link_extracts_that_post_alone():
    # v4.152 (2026-12-23 R2): the extract of a Proxmox /post-878896 link led
    # with the thread's first post, another advisory
    def post(pid, subject):
        return (f'<article class="message message--post js-post" data-author="PSA" data-content="post-{pid}" '
                f'id="js-post-{pid}"><div class="message-content"><article class="message-body">'
                f'<h3>Subject: {subject}</h3><p>{subject} details. ' + "Words of the advisory body. " * 12
                + '</p></article></div></article>')
    page = ("<html><head><title>Security advisories | Forum</title></head><body><div class=\"block-body\">"
            + post(1, "PSA-0136 SDN command injection") + post(2, "PSA-0144 spiceterm and vncterm")
            + post(3, "PSA-0150 PAM ticket") + "</div></body></html>")
    text = fs.forum_post(page, "https://forum.example/threads/advisories.149331/post-2")
    assert text and "PSA-0144" in text and "PSA-0136" not in text and "PSA-0150" not in text, text
    last = fs.forum_post(page, "https://forum.example/threads/advisories.149331/page-7#post-3")
    assert last and "PSA-0150" in last and "PSA-0144" not in last, last
    assert fs.forum_post(page, "https://forum.example/threads/advisories.149331/") is None
    assert fs.forum_post(page, "https://forum.example/threads/advisories.149331/post-9") is None
    saved = fs.fetch
    try:
        fs.fetch = lambda url, accept=None, **_k: (200, page.encode(), {})
        text, method = fs.extract_page("https://forum.example/threads/advisories.149331/post-2")
        assert method == "forum-post" and "PSA-0144" in text and "PSA-0136" not in text, (method, text)
        # the thread page lists every post, each with its permalink
        text, method = fs.extract_page("https://forum.example/threads/advisories.149331/latest")
        assert method == "forum-thread" and "3 posts on this page" in text, (method, text)
        for pid, subject in ((1, "PSA-0136"), (2, "PSA-0144"), (3, "PSA-0150")):
            assert f"## Post {pid} (undated), https://forum.example/threads/advisories.149331/post-{pid}" in text, text
            assert subject in text
    finally:
        fs.fetch = saved


def test_status_chips_survive_extraction():
    # v4.153 (2026-12-24 R2): ubuntu.com's "Ubuntu Pro" chip is a button the
    # extract dropped, so a subscriber-only fix read as open to every host
    cell = ('<td>Fixed <span class="u-text--muted">in 5.4.0-259.279</span><div><button href="/pro" '
            'class="js-tooltip p-chip p-tooltip--top-center"><span class="p-chip__value">Ubuntu Pro</span>'
            '<span class="p-tooltip__message cve-chip u-hide" role="tooltip">Fix available with '
            '<a href="/pro">Ubuntu Pro</a>.</span></button></div></td>')
    out = fs.inline_chips(f"<table><tr><td>20.04 LTS focal</td>{cell}</tr></table>")
    assert "<button" not in out and "(Fix available with Ubuntu Pro)" in out, out
    bare = '<button class="p-chip"><span class="p-chip__value">Ubuntu Pro</span></button>'
    assert fs.inline_chips(bare) == " <span>(Ubuntu Pro)</span>", fs.inline_chips(bare)
    plain = "<p>No chips here <button>Copy</button></p>"
    assert fs.inline_chips(plain) == plain


def test_github_advisory_extract_carries_its_record():
    rec = {"ghsa_id": "GHSA-639q-f4mp-w69f", "cve_id": None, "severity": "high",
           "published_at": "2026-12-01T10:19:27Z", "updated_at": "2026-12-01T10:19:27Z",
           "cvss_severities": {"cvss_v3": {"vector_string": "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H",
                                           "score": 8.1}, "cvss_v4": {"vector_string": None}},
           "vulnerabilities": [{"package": {"ecosystem": "npm", "name": "xo-server-auth-ldap"},
                                "vulnerable_version_range": "<= 0.10.12", "patched_versions": "0.10.14"}],
           "cwes": [{"cwe_id": "CWE-287"}], "credits": [{"login": "hgrgr", "type": "reporter"}]}
    md = ('---\ntitle: "LDAP bypass"\ndate_guess: "2026-12-01"  # inferred\nfetched: "2026-12-02"\n---\n'
          "### Summary\n\nsession.signIn accepts password null.\n")
    saved = fs.github_advisory_record
    fs.github_advisory_record = lambda url: rec
    try:
        out = fs.enrich_github_advisory(
            "https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f", md)
    finally:
        fs.github_advisory_record = saved
    assert "date_guess" not in out and 'date_published: "2026-12-01"' in out, out
    for want in ("- CVE ID: No known CVE", "- Severity: High", "affected <= 0.10.12 · patched 0.10.14",
                 "- Credits: hgrgr (reporter)", "CVSS v3 vector: CVSS:3.1/AV:N/AC:H"):
        assert want in out, (want, out)
    assert "8.1" not in out, "the page shows only the vector, so the score stays out"
    assert out.index("## Advisory record") < out.index("### Summary")
    assert fs._GHSA_RE.match("https://github.com/advisories/GHSA-wpwg-r92p-fjjh")
    assert not fs._GHSA_RE.match("https://github.com/vatesfr/xen-orchestra/security/advisories")


def test_grep_windows_long_lines_and_reads_raw_html_as_text():
    import re as _re
    table = "| Product | Fixed |" + " | Widget Router 4.1 | 4.1.9 |" * 60 + " | Edge Gateway 7.2 | 7.2.14 |" + " x" * 400
    view = fs.grep_view("intro\n" + table + "\nnext line\n", _re.compile("Edge Gateway", _re.I), context=1)
    hit = next(ln for ln in view.splitlines() if "Edge Gateway" in ln and not ln.startswith("#"))
    assert len(hit) < 700 and "7.2.14" in hit and "window(s) of a" in hit, hit
    ctx = fs.grep_view("x" * 900 + "\nEdge Gateway 7.2\n", _re.compile("Edge"), context=1)
    assert "… [900 chars]" in ctx, ctx
    raw = ("<html><head><script>var a='First Published';</script><style>p{}</style></head><body>"
           "<div class='ud-published'><p>First Published:</p><p>2026 November 18 16:00 GMT</p></div>"
           "<table><tr><th>Release</th><th>First Fixed</th></tr><tr><td>9.0</td><td>9.0.2.0300</td></tr></table>"
           "</body></html>")
    text = fs.html_lines(raw)
    assert "var a" not in text and "First Published:\n2026 November 18 16:00 GMT" in text, text
    assert "9.0 | 9.0.2.0300 |" in text, text


def test_adobe_bulletins_are_sorted_by_card_date_and_feed_shaped():
    from datetime import datetime as _dt, timezone as _tz
    card = lambda apsb, prod, date, prio, cves: {
        "contentArea": {"title": apsb, "detailText": f"caas:mnemonics/{prod}", "description": f"Priority {prio} Security update",
                        "url": f"https://www.adobe.com/trust/security/products/{prod}/{apsb.lower()}"},
        "search": {"search": " ".join(cves)}, "cardDate": f"{date}T00:00:00.000Z", "modifiedDate": "2026-09-30T15:15:11.000Z"}
    doc = {"cards": [card("APSB26-01", "dreamweaver", "2026-01-13", 3, ["CVE-2026-21267"]),
                     card("APSB26-208", "animate", "2026-11-19", 1, ["CVE-2026-121284"]),
                     card("APSB26-194", "adobe-campaign", "2026-11-24", 2, [f"CVE-2026-12{i:04d}" for i in range(8)])]}
    rows = fs.adobe_bulletins(doc)
    assert [r["apsb"] for r in rows] == ["APSB26-194", "APSB26-208", "APSB26-01"], rows
    assert rows[0]["product"] == "campaign" and rows[1]["priority"] == 1, rows
    lines = fs.adobe_lines(rows, 20, days=14, now=_dt(2026, 12, 2, tzinfo=_tz.utc))
    assert lines[0].startswith("# adobe: 2 of 3 bulletin(s) in the last 14 day(s)"), lines
    assert lines[1].startswith("2026-11-24 | APSB26-194 | campaign | Priority 2 | 8 CVE(s): ") and "… 2 more" in lines[1], lines
    feed = fs.adobe_feed(rows, 2)
    assert feed["items"][1] == {"title": "APSB26-208 animate (Priority 1, 1 CVEs)",
                                "link": "https://www.adobe.com/trust/security/products/animate/apsb26-208",
                                "published": "2026-11-19T00:00:00Z"}, feed


def test_ncsc_csh_recent_prints_one_line_per_post_and_a_probe_feed():
    content = ("##### SEVERITY AND IMPACT:\n- **Current exploitation status**: Actively Exploited\n\n"
               "##### CVEs IN THIS ADVISORY:\n- CVE-2026-125812 CVSS3.1: 9.8\n\n##### REFERENCES:\nPrimary:\n"
               "- Source Advisory: https://vendor.example/advisory/1\n\nSupporting:\n- News: https://news.example/x\n")
    doc = {"posts": [
        {"id": 13093, "created": "2026-10-22T12:53:01Z", "title": "[Advisory] Cisco: Expressway",
         "history": [{"timestamp": "2026-10-22T12:53:01Z"}, {"timestamp": "2026-11-23T08:00:00Z"}],
         "content": "- Current exploitation status: Exploited\nhttps://cisco.example/sa"},
        {"id": 13279, "created": "2026-12-01T15:11:43.97Z", "title": "[Advisory] WP Rocket (CVE-2026-125812)",
         "history": [{"timestamp": "2026-12-01T15:11:43.97Z"}], "content": content}]}
    lines = fs.ncsc_lines(doc)
    assert lines[0].startswith("# ncsc-csh: 2 post(s), newest first"), lines
    assert lines[1] == ("2026-12-01T15:11Z | 13279 | [Advisory] WP Rocket (CVE-2026-125812) | exploitation: "
                        "Actively Exploited | CVEs: CVE-2026-125812 | https://vendor.example/advisory/1"), lines[1]
    assert "(revised 2026-11-23)" in lines[2] and "exploitation: Exploited" in lines[2], lines[2]
    feed = fs.ncsc_feed([{"id": 13093, "created": "2026-10-22T12:53:01Z", "lastChange": "2026-11-23T08:00:00Z",
                          "title": "[Advisory] Cisco: Expressway"},
                         {"id": 13279, "created": "2026-12-01T15:11:43Z", "lastChange": "2026-12-01T15:11:43Z",
                          "title": "[Advisory] WP Rocket"}])
    assert feed["items"][0] == {"title": "[Advisory] Cisco: Expressway (revised 2026-11-23)",
                                "link": "https://security-hub.ncsc.admin.ch/#/posts/13093",
                                "published": "2026-11-23T08:00:00Z"}, feed
    assert feed["items"][1]["published"] == "2026-12-01T15:11:43Z", feed


def test_a_github_api_limit_answer_is_retried_once():
    calls = []

    def fake_fetch(url, **kw):
        calls.append(url)
        return (429, b"", {"Retry-After": "0"}) if len(calls) == 1 else (200, b'{"ghsa_id": "x"}', {})
    saved, saved_sleep = fs.fetch, fs.time.sleep
    fs.fetch, fs.time.sleep = fake_fetch, lambda s: None
    try:
        rec = fs.github_advisory_record("https://github.com/acme/w/security/advisories/GHSA-639q-f4mp-w69f")
        assert rec == {"ghsa_id": "x"} and len(calls) == 2, (rec, calls)
        for code, body in ((404, b""), (403, b'{"message":"GitHub access to this repository is not enabled"}')):
            calls.clear()
            fs.fetch = lambda url, **kw: (calls.append(url) or (code, body, {}))
            assert fs.github_advisory_record("https://github.com/advisories/GHSA-639q-f4mp-w69f") is None
            assert len(calls) == 1, ("only a limit answer is retried, never a refusal", code)
        calls.clear()
        fs.fetch = lambda url, **kw: (calls.append(url) or (403, b"You have exceeded a secondary rate limit", {}))
        fs.github_advisory_record("https://github.com/advisories/GHSA-639q-f4mp-w69f")
        assert len(calls) == 2, "a 403 naming the rate limit is the limit answer"
    finally:
        fs.fetch, fs.time.sleep = saved, saved_sleep


def test_a_feed_refusing_the_feed_accept_header_is_read_with_a_browsers():
    rss = ("<?xml version='1.0'?><rss version='2.0'><channel><title>Security Announcements</title>"
           "<item><title>[20261201] - Core - PHP object injection</title>"
           "<link>https://developer.joomla.org/security-centre/1120.html</link>"
           "<pubDate>Tue, 01 Dec 2026 10:00:00 +0000</pubDate></item></channel></rss>")
    calls = []

    def fetch_text(url, accept=""):
        calls.append(accept)
        if accept.startswith("application/rss+xml"):
            raise RuntimeError(f"upstream HTTP 415 for {url}")
        return rss
    saved = (fs.fetch_text, fs._jina_feed_items)
    fs.fetch_text = fetch_text
    fs._jina_feed_items = lambda *a, **k: (_ for _ in ()).throw(AssertionError("no reader"))
    try:
        out = fs.feed_recent("https://developer.joomla.org/security-centre.feed?type=rss", 5)
    finally:
        fs.fetch_text, fs._jina_feed_items = saved
    assert len(out["items"]) == 1 and len(calls) == 2, (out, calls)


def test_feed_no_jina_never_calls_the_reader():
    """The planner's probe of a webfetch record: a refused direct read fails
    without the metered reader, and the default still falls back to it."""
    saved = (fs.fetch_text, fs._jina_feed_items)
    def refused(url, **_k):
        raise RuntimeError(f"upstream HTTP 403 Forbidden for {url}")
    fs.fetch_text = refused
    fs._jina_feed_items = lambda *a, **k: (_ for _ in ()).throw(AssertionError("no reader"))
    try:
        try:
            fs.feed_recent("https://w.example/feed/", 5, jina=False)
        except RuntimeError as exc:
            assert "the reader was not tried (--no-jina)" in str(exc) and "HTTP 403" in str(exc), exc
        else:
            raise AssertionError("a refused read must fail")
        fs._jina_feed_items = lambda *a, **k: [{"title": "t", "link": "https://w.example/a", "published": "",
                                               "summary": ""}]
        out = fs.feed_recent("https://w.example/feed/", 5)
        assert out["method"] == "jina" and len(out["items"]) == 1, out
    finally:
        fs.fetch_text, fs._jina_feed_items = saved


def test_transport_error_is_one_line_not_a_traceback():
    saved = (fs.fetch, sys.stderr)
    def timeout(url, **_k):
        raise TimeoutError("The read operation timed out")
    fs.fetch = timeout
    err = io.StringIO()
    sys.stderr = err
    try:
        rc = fs.main(["url", "--direct", "https://slow.example/blog/"])
    finally:
        fs.fetch, sys.stderr = saved
    assert rc == 1, rc
    assert err.getvalue().strip() == ("fetch_source: TimeoutError reading https://slow.example/blog/: "
                                      "The read operation timed out"), err.getvalue()


def test_akamai_refusal_names_the_remedy():
    body = (b"<HTML><HEAD> <TITLE>Access Denied</TITLE> </HEAD><BODY> <H1>Access Denied</H1> You don't have "
            b"permission to access this server.<P> Reference&#32;&#35;18&#46;2a7b <P>https&#58;&#47;&#47;errors"
            b"&#46;edgesuite&#46;net</BODY></HTML>")
    msg = fs._http_error(403, "https://www.admin.ch/de/newnsb", body, {"Server": "AkamaiGHost"})
    assert "Akamai" in msg and "fetch tool" in msg, msg
    assert "Akamai" in fs._http_error(403, "https://www.blick.ch/x", body, {}), "the body alone is enough"
    assert fs._http_error(403, "https://x.example/", b"Forbidden", {}) == "upstream HTTP 403 for https://x.example/"
    assert fs._http_error(404, "https://x.example/", body, {"Server": "AkamaiGHost"}).endswith("x.example/")


def test_structured_recipe_json_is_cached_under_its_url():
    """`ncsc-nl csaf` printed the CSAF JSON without caching it, so the
    verifier fetched the document again to check a citation of it."""
    import shutil  # noqa: PLC0415
    run = "2026-01-01T0000Z-cachetest"
    url = "https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json"
    saved = (fs.fetch, fs._CACHE_RUN)
    fs.fetch = lambda u, accept=None, max_bytes=None: (200, b'{"document": {"title": "MiCollab"}}', {})
    fs._CACHE_RUN = run
    try:
        assert fs.ncsc_nl_csaf("NCSC-2026-0514")["document"]["title"] == "MiCollab"
        path = fs.body_cache_path(url, "html")
        assert path is not None and path.is_file(), path
        assert path.read_text(encoding="utf-8").startswith(f"<!-- {url} -->\n{{")
    finally:
        fs.fetch, fs._CACHE_RUN = saved
        shutil.rmtree(_HERE.parent / "work" / run, ignore_errors=True)


def test_feed_item_links_are_upgraded_to_https():
    rss = (b'<?xml version="1.0"?><rss version="2.0"><channel><title>Chrome Releases</title>'
           b'<item><title>Stable Channel Update</title>'
           b'<link>http://chromereleases.googleblog.com/2026/12/stable.html</link>'
           b'<pubDate>Tue, 01 Dec 2026 20:00:00 GMT</pubDate></item></channel></rss>')
    saved = fs.fetch
    fs.fetch = lambda url, accept=None, **_k: (200, rss, {})
    try:
        out = fs.feed_recent("https://feeds.feedburner.com/GoogleChromeReleases", 5)
    finally:
        fs.fetch = saved
    assert out["items"][0]["link"] == "https://chromereleases.googleblog.com/2026/12/stable.html", out
    long = "<p>" + "Security fix CVE-2026-1 in V8 &amp; Blink. " * 400 + "</p>"
    text = fs._summary_text(long)
    assert "<p>" not in text and "&amp;" not in text and "V8 & Blink" in text
    assert len(text) < fs.FEED_SUMMARY_MAX + 200 and "read the item link" in text, len(text)
    try:
        fs._check_url("http://chromereleases.googleblog.com/x.html")
    except ValueError as exc:
        assert "fetch https://chromereleases.googleblog.com/x.html instead" in str(exc), exc
    else:
        raise AssertionError("http must stay refused")


def test_trafilatura_import_prints_no_socks_warning():
    """urllib3 warns about missing PySocks when trafilatura imports it: two
    stderr lines per fetch that an agent reading `2>&1` used to pay for."""
    import subprocess  # noqa: PLC0415
    code = ("import importlib.util, sys; "
            f"spec = importlib.util.spec_from_file_location('fs', {str(_HERE / 'fetch_source.py')!r}); "
            "m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); "
            "sys.exit(0 if m._trafilatura() is not None else 3)")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=120)
    if r.returncode == 3:
        return  # trafilatura not installed here: nothing to check
    assert r.returncode == 0, r.stderr[-400:]
    assert "SOCKS" not in r.stderr, r.stderr[-400:]


def test_page_dates_and_labels_name_what_each_date_is():
    html = ("<html><head><meta property='article:modified_time' content='2026-12-01T17:38:22+00:00' />"
            "<script type='application/ld+json'>{\"datePublished\":\"2026-11-25T17:35:32+00:00\","
            "\"dateModified\":\"2026-12-01T17:38:22+00:00\"}</script></head><body></body></html>")
    d = fs.page_dates(html)
    assert d["published"] == ("2026-11-25", "JSON-LD datePublished"), d
    assert d["modified"][0] == "2026-12-01", d
    md = "---\ntitle: \"X\"\ndate: \"2026-12-01\"\nfiledate: \"2026-12-02\"\n---\nbody"
    out = fs.label_dates(md, html)
    assert 'date_published: "2026-11-25"' in out and 'date_modified: "2026-12-01"' in out, out
    assert "\ndate:" not in out and 'fetched: "2026-12-02"' in out and out.endswith("---\nbody"), out
    month = fs.label_dates(md, '<time datetime="2026-12">December 2026</time>')
    assert 'date_printed: "2026-12"' in month and "date_published" not in month, month
    bare = fs.label_dates(md, "<html><body>no dates</body></html>")
    assert 'date_guess: "2026-12-01"' in bare and "never cite" in bare, bare
    assert fs.page_dates('<time itemprop="datePublished" datetime="2026-11-03">x</time>')["published"][0] \
        == "2026-11-03"
    assert fs.label_dates("no front matter", html) == "no front matter"


def test_dates_the_page_prints_outside_its_metadata_are_listed():
    # CERT-FR prints its dates in a document table, a researcher blog in a
    # sidebar timeline: neither has a publication date in its metadata, and
    # on 2026-12-02 a verifier read both as "the page prints no date".
    certfr = ("<html><head><title>x</title><script>var d='2020-01-01';</script></head><body>"
              "<table><tr><td>Date de la première version</td><td>02 décembre 2026</td></tr>"
              "<tr><td>Date de la dernière version</td><td>02 décembre 2026</td></tr></table>"
              "<p>Le 16 novembre 2026, Mitel a publié un avis de sécurité.</p></body></html>")
    found = fs.text_dates(certfr)
    assert [d for d, _ in found] == ["2026-12-02", "2026-11-16"], found
    assert found[0][1].startswith("Date de la première version › 02 décembre 2026"), found
    md = "---\ntitle: \"X\"\ndate: \"2024-04-08\"\nfiledate: \"2026-12-02\"\n---\nbody"
    out = fs.label_dates(md, certfr)
    assert 'date_guess: "2024-04-08"' in out and "metadata states no date" in out, out
    assert 'dates_in_text:' in out and '  - "2026-12-02: Date de la première version' in out, out
    assert out.index("dates_in_text") < out.index("fetched:") and out.endswith("---\nbody"), out
    blog = ("<aside><h4>Timeline</h4><ul><li>13 Nov 2026</li><li>Reported privately</li>"
            "<li>19 Nov 2026</li><li>Patch released</li><li>24.11.2026</li><li>CVE</li>"
            "<li>2026-11-26</li><li>Disclosed</li><li>November 27, 2026</li></ul></aside>"
            "<footer>Last updated: 1 December 2026</footer>")
    days = [d for d, _ in fs.text_dates(blog)]
    assert days == ["2026-11-13", "2026-11-19", "2026-11-24", "2026-11-26", "2026-12-01"], days
    # a page whose metadata marks its publication date gets no list
    marked = '<meta property="article:published_time" content="2026-11-25">' + certfr
    assert "dates_in_text" not in fs.label_dates(md, marked)
    assert fs.text_dates("<p>no dates, 31.02.2026 is not one</p>") == []
    # Cisco prints year first in its header and its revision table (the
    # 2026-12-02 20:49Z verifier needed a raw-HTML grep for both)
    cisco = ("<div>First Published: 2026 November 18 16:00 GMT</div><div>Last Updated: 2026 December 2 "
             "19:47 GMT</div><table><tr><td>1.5</td><td>Final</td><td>2026-NOV-30</td></tr></table>")
    assert [d for d, _ in fs.text_dates(cisco)] == ["2026-11-18", "2026-12-02", "2026-11-30"]


def test_sitemap_entries_list_posts_newest_first_under_the_prefix():
    body = ("<urlset><url><loc>https://x.example/blog</loc><lastmod>2026-12-01</lastmod></url>"
            "<url><loc>https://x.example/blog/old-post/</loc><lastmod>2026-10-01T08:00:00Z</lastmod></url>"
            "<url><loc>https://x.example/blog/new_post.html</loc><lastmod>2026-11-30T05:28:59.521Z</lastmod></url>"
            "<url><loc>https://x.example/blog/undated</loc></url>"
            "<url><loc>https://x.example/about</loc><lastmod>2026-12-02</lastmod></url></urlset>")
    rows = fs.sitemap_entries(body, "https://x.example/blog/")
    assert [r["loc"].rsplit("/", 2)[-2:] for r in rows][0] == ["blog", "new_post.html"], rows
    assert [r["lastmod"][:10] for r in rows] == ["2026-11-30", "2026-10-01", ""], rows
    assert fs._slug_title(rows[0]["loc"]) == "new post"
    assert fs._slug_title("https://x.example/blog/old-post/") == "old post"
    assert len(fs.sitemap_entries(body)) == 5


def test_run_reads_print_a_bounded_head_with_the_grep_path():
    import contextlib, io, shutil
    run = "2026-01-01T0000Z-captest"
    body = "word " * 10000  # 50,000 characters
    saved = fs.extract_page
    fs.extract_page = lambda url: (body, "stub")
    try:
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            fs.main(["--run", run, "extract", "https://x.example/long"])
        text = out.getvalue()
        # the slack holds the trailer and the two header marks
        assert len(text) < fs.DEFAULT_PRINT_CHARS + 500, len(text)
        assert "truncated at 20000 of 50000 chars; cached at work/" in text, text[-200:]
        full = io.StringIO()
        with contextlib.redirect_stdout(full), contextlib.redirect_stderr(io.StringIO()):
            fs.main(["--run", run, "--max-chars", "0", "extract", "https://x.example/long"])
        assert len(full.getvalue()) >= 50000, len(full.getvalue())
        bare = io.StringIO()  # without --run nothing is cached, so nothing is cut
        with contextlib.redirect_stdout(bare), contextlib.redirect_stderr(io.StringIO()):
            fs.main(["extract", "https://x.example/long"])
        assert len(bare.getvalue()) >= 50000
    finally:
        fs.extract_page = saved
        fs._CACHE_RUN = None
        shutil.rmtree(Path(fs.__file__).resolve().parent.parent / "work" / run, ignore_errors=True)


RELEASE = ("<!doctype html><html><head><title>Zammad 7.3.1: Security Updates</title></head><body>"
           "<nav><a href='/'>Product</a><a href='/pricing'>Pricing</a></nav><main><h1>Zammad 7.3.1</h1>"
           "<p>December 2, 2026. Zammad 7.3.1 and 7.2.4 are security releases addressing the same "
           "vulnerabilities. Self-hosted installations should upgrade as soon as possible.</p>"
           "<h2>Vulnerabilities patched</h2><ul>"
           + "".join(f"<li>Flaw number {i}: a customer could change agent-only ticket fields via the API</li>"
                     for i in range(1, 8))
           + "</ul></main><footer>Imprint</footer></body></html>")


def test_prose_in_main_is_read_when_trafilatura_finds_only_the_title():
    text, method = _ladder(RELEASE, lambda url: (_ for _ in ()).throw(AssertionError("no reader credit")))
    assert method == "stdlib-main", method
    assert "Flaw number 7" in text and "Pricing" not in text and "<li>" not in text, text


def test_a_listing_inside_main_keeps_its_links():
    page = ("<!doctype html><html><head><title>Advisories</title></head><body><main><ul>"
            + "".join(f'<li><a href="/adv/AS-{i}">Advisory AS-{i}: gateway authentication flaw fixed</a></li>'
                      for i in range(1, 30)) + "</ul></main></body></html>")
    text, method = _ladder(page, lambda url: (_ for _ in ()).throw(AssertionError("no reader credit")))
    assert method == "direct-raw" and 'href="/adv/AS-29"' in text, method


def test_a_meta_refresh_stub_is_followed_to_the_page():
    stub = ('<!DOCTYPE html><html lang="en-US"><meta charset="utf-8"><title>Redirecting&hellip;</title>'
            '<link rel="canonical" href="/cases/DIVD-2026-00015/">'
            '<meta http-equiv="refresh" content="0; url=/cases/DIVD-2026-00015/">'
            '<h1>Redirecting&hellip;</h1><a href="/cases/DIVD-2026-00015/">Click here</a></html>')
    assert fs.refresh_target(stub, "https://csirt.divd.nl/DIVD-2026-00015") == \
        "https://csirt.divd.nl/cases/DIVD-2026-00015/"
    assert fs.refresh_target(RELEASE, "https://zammad.com/x") is None
    pages = {"https://csirt.divd.nl/DIVD-2026-00015": stub, "https://csirt.divd.nl/cases/DIVD-2026-00015/": RELEASE}
    saved = (fs.fetch, fs._trafilatura_fetch, fs.extract_readable)
    fs.fetch = lambda url, accept=None: (200, pages[url].encode(), {})
    fs._trafilatura_fetch = lambda url: None
    fs.extract_readable = lambda html, url=None: (f"---\ntitle: case\nurl: {url}\n---\n" + "Case text. " * 60
                                                  if "Flaw number" in html else None)
    try:
        text, method = fs.extract_page("https://csirt.divd.nl/DIVD-2026-00015")
    finally:
        fs.fetch, fs._trafilatura_fetch, fs.extract_readable = saved
    assert method == "trafilatura-direct" and text.startswith(
        "---\nredirected_from: https://csirt.divd.nl/DIVD-2026-00015"), text[:200]
    assert "url: https://csirt.divd.nl/cases/DIVD-2026-00015/" in text, text[:300]
    # `url` (smart_fetch) reads a plain page directly and follows a stub to the raw page,
    # never through the reader: on 2026-12-02 its stub check raised NameError on every
    # direct 200 and each read fell through to the metered reader
    saved = (fs.fetch, fs._jina_fetch)
    fs.fetch = lambda url, accept=None, **_k: (200, pages[url].encode(), {})
    fs._jina_fetch = lambda url, **_k: (_ for _ in ()).throw(AssertionError("reader called"))
    try:
        plain, how = fs.smart_fetch("https://csirt.divd.nl/cases/DIVD-2026-00015/")
        hop, hop_how = fs.smart_fetch("https://csirt.divd.nl/DIVD-2026-00015")
    finally:
        fs.fetch, fs._jina_fetch = saved
    assert how == "direct" and plain == RELEASE, how
    assert hop_how == "direct" and hop.startswith("redirected_from: https://csirt.divd.nl/DIVD-2026-00015"), hop[:120]
    assert "Flaw number" in hop, hop[:300]


def test_grep_view_keeps_the_head_and_merges_windows():
    import re as _re
    text = ("---\ntitle: Advisory\ndate_published: \"2026-12-01\"\n---\n"
            + "\n".join(f"line {i}" for i in range(1, 21))
            + "\nFixed in 4.2.2 for CVE-2026-1\nline 22\nfixed again\n")
    out = fs.grep_view(text, _re.compile("fixed", _re.I), 1)
    assert out.startswith("---\ntitle: Advisory\ndate_published"), out
    assert "2 matching line(s)" in out and out.count("\n--\n") == 1, out
    assert "25: Fixed in 4.2.2 for CVE-2026-1" in out and "24: line 20" in out and "27: fixed again" in out, out
    assert "line 5" not in out, out
    miss = fs.grep_view(text, _re.compile("exploited"), 2)
    assert "no line of this body" in miss and "title: Advisory" in miss, miss
    assert not miss.startswith("---") and "date_published" in miss, "a miss prints the head's title and dates only"
    title_only = fs.grep_view(text, _re.compile("Advisory"), 2)
    assert "no line of this body" in title_only, "the metadata head is never a match"


def test_cached_grep_reads_a_pdf_body_as_text():
    import contextlib
    import json as _json
    import shutil
    import tempfile
    root = Path(tempfile.mkdtemp())
    run = "2026-12-03T0355Z-intel"
    try:
        url = "https://vendor.example/advisory.pdf"
        saved = fs.body_cache_path
        fs.body_cache_path = lambda u, m, run_id=None: root / f"x.{m}.txt"
        (root / "x.pdf.txt").write_text(f"<!-- {url} -->\n" + _json.dumps(
            {"text": "Intro\nAffected: 7.10.2 and earlier\nFixed: 7.10.3", "chars": 40}, indent=2),
            encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = fs.main(["--run", run, "--grep", "fixed|affected", "--context", "0", "cached", url])
        out = buf.getvalue()
        assert rc == 0 and "2: Affected: 7.10.2 and earlier" in out and "3: Fixed: 7.10.3" in out, out
        assert '"text"' not in out, out
    finally:
        fs.body_cache_path = saved
        fs._GREP = None
        shutil.rmtree(root)


def test_cached_grep_reads_several_urls_in_one_call():
    import contextlib
    import shutil
    import tempfile
    root = Path(tempfile.mkdtemp())
    run = "2026-12-03T0355Z-intel"
    a, b, c = "https://a.example/one", "https://b.example/two", "https://c.example/none"
    try:
        saved = fs.body_cache_path
        fs.body_cache_path = lambda u, m, run_id=None: root / f"{u.split('/')[2]}.{m}.txt"
        (root / "a.example.extract.txt").write_text(f"<!-- {a} -->\nIntro\nFixed in 4.2\n", encoding="utf-8")
        (root / "b.example.extract.txt").write_text(f"<!-- {b} -->\nOther\nFixed in 9.1\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = fs.main(["--run", run, "--grep", "fixed", "--context", "0", "cached", a, b])
        out = buf.getvalue()
        assert rc == 0 and "Fixed in 4.2" in out and "Fixed in 9.1" in out and f"({a})" in out, out
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = fs.main(["--run", run, "cached", a, c])
        assert rc == 1 and "a.example.extract.txt" in buf.getvalue() and f"no cached body for {c}" in buf.getvalue()
    finally:
        fs.body_cache_path = saved
        fs._GREP = None
        shutil.rmtree(root)


def test_bsi_rss_prints_one_line_per_advisory_newest_first():
    from datetime import datetime as _dt, timezone as _tz
    xml = ("<?xml version='1.0'?><rss><channel>"
           "<item><title>[NEU] [hoch] Widget: RCE</title>"
           "<link>https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4000</link>"
           "<pubDate>Wed, 02 Dec 2026 10:00:00 GMT</pubDate></item>"
           "<item><title>[UPDATE] [mittel] Gadget: DoS</title>"
           "<link>https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3999</link>"
           "<pubDate>Wed, 02 Dec 2026 12:30:00 +0100</pubDate></item>"
           "</channel></rss>")
    out = fs.bsi_rss_lines(xml)
    assert out[0].startswith("# bsi-rss: 2 of 2 item(s), the feed reaches back to 2026-12-02T10:00Z"), out
    assert out[1] == "2026-12-02T11:30Z | WID-SEC-2026-3999 | [UPDATE] [mittel] Gadget: DoS", out
    assert out[2] == "2026-12-02T10:00Z | WID-SEC-2026-4000 | [NEU] [hoch] Widget: RCE", out
    recent = fs.bsi_rss_lines(xml, hours=1.5, now=_dt(2026, 12, 2, 12, 0, tzinfo=_tz.utc))
    assert len(recent) == 2 and "1 of 2 item(s) in the last 1.5 h" in recent[0], recent
    # The portal API backfills what the 250-item feed no longer holds,
    # and a row the feed carries in the same minute is not printed twice.
    older = [(_dt(2026, 12, 2, 10, 0, 30, tzinfo=_tz.utc), "WID-SEC-2026-4000", "[NEU] [hoch] Widget: RCE"),
             (_dt(2026, 12, 2, 7, 23, tzinfo=_tz.utc), "WID-SEC-2026-3990", "[NEU] [hoch] Door: auth bypass")]
    full = fs.bsi_rss_lines(xml, hours=24, now=_dt(2026, 12, 2, 13, 0, tzinfo=_tz.utc), older=older)
    assert "3 of 3 item(s) in the last 24 h" in full[0] and "1 older item(s) from the portal API" in full[0], full
    assert full[-1] == "2026-12-02T07:23Z | WID-SEC-2026-3990 | [NEU] [hoch] Door: auth bypass", full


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


def test_ransomware_live_claims_keep_country_less_swiss_rows_and_drop_onion_links():
    from datetime import datetime, timezone
    rows = [
        {"victim": "AIM Consulting SA", "group": "aurora", "country": "", "activity": "Professional Services",
         "discovered": "2026-11-26T15:54:52.1+00:00", "domain": "AIM Consulting SA", "press": None,
         "description": "a Swiss managed IT-services provider based in Ticino",
         "claim_url": "http://abc.onion/blog/aim", "url": "https://www.ransomware.live/id/QUlN"},
        {"post_title": "The Dureco AG", "group_name": "Booba Project", "country": "CH", "activity": "Manufacturing",
         "discovered": "2026-12-01T15:52:24+00:00", "website": "www.dureco.ch"},
        {"victim": "Example GmbH", "group": "play", "country": "", "discovered": "2026-11-30T10:00:00+00:00",
         "domain": "example.ch", "press": [{"link": "https://news.example/x"}]},
        {"victim": "Hospital", "group": "Whitearmor", "country": "BR", "discovered": "2026-12-02T18:14:28+00:00"},
        {"victim": "AIM Consulting SA", "group": "aurora", "country": "", "discovered": "2026-11-26T15:54:52+00:00",
         "description": "Swiss"},
    ]
    ch = fs.rl_claims(rows, "CH")
    assert [c["victim"] for c in ch] == ["The Dureco AG", "Example GmbH", "AIM Consulting SA"], ch
    assert ch[1]["press"] is True and ch[2]["press"] is False
    lines = fs.rl_claim_lines(ch, 10, 7, "countryvictims/CH", now=datetime(2026, 12, 2, 23, 0, tzinfo=timezone.utc))
    assert lines[0].startswith("# ransomware-live countryvictims/CH: 3 of 3 claim(s) in the last 7 day(s)"), lines
    assert lines[1] == ("2026-12-01 15:52 | Booba Project | The Dureco AG | CH | Manufacturing | www.dureco.ch | "
                        "press: no | https://www.ransomware.live/id/VGhlIER1cmVjbyBBR0BCb29iYSBQcm9qZWN0"), lines
    assert ".onion" not in "\n".join(lines) and lines[3].endswith("https://www.ransomware.live/id/QUlN"), lines
    old = fs.rl_claim_lines(ch, 10, 3, "x", now=datetime(2026, 12, 2, 23, 0, tzinfo=timezone.utc))
    assert len(old) == 3, old  # the 26 November claim is outside three days


def test_ransomware_live_attacks_are_dated_lines_with_the_press_link():
    rows = [{"date": "2026-11-15", "added": "2026-11-18", "victim": "Canton de Basel-Landschaft", "country": "CH",
             "domain": "baselland.ch", "claim_gang": False, "url": "https://www.bazonline.ch/x"},
            {"date": "2026-11-24", "added": "2026-11-26", "victim": "Planzer", "country": "CH",
             "domain": "planzer.ch", "claim_gang": True, "url": "https://www.digitec.ch/y"}]
    lines = fs.rl_attack_lines(rows, 5, None, "countrycyberattacks/CH")
    assert lines[0].startswith("# ransomware-live countrycyberattacks/CH: 2 of 2 press-reported"), lines
    assert lines[1] == "2026-11-24 | 2026-11-26 | Planzer | CH | planzer.ch | gang claimed: yes | https://www.digitec.ch/y"


def test_cisa_kev_lines_answer_for_the_ids_asked_and_the_additions_since_a_date():
    cat = {"catalogVersion": "2026.11.30", "dateReleased": "2026-11-30T17:00:00.000Z", "vulnerabilities": [
        {"cveID": "CVE-2026-1111", "dateAdded": "2026-11-30", "vendorProject": "Acme", "product": "Gateway",
         "vulnerabilityName": "Acme Gateway Path Traversal", "knownRansomwareCampaignUse": "Known"},
        {"cveID": "CVE-2026-2222", "dateAdded": "2026-11-20", "vendorProject": "Acme", "product": "Portal",
         "vulnerabilityName": "Acme Portal SSRF", "knownRansomwareCampaignUse": "Unknown"}]}
    lines = fs.kev_lines(cat, ["cve-2026-2222", "CVE-2026-9999"], since="2026-11-28")
    assert lines == [
        "# CISA KEV catalogue 2026.11.30, released 2026-11-30, 2 records",
        "CVE-2026-1111 · added 2026-11-30 · Acme Gateway · Acme Gateway Path Traversal · ransomware: known",
        "CVE-2026-2222 · added 2026-11-20 · Acme Portal · Acme Portal SSRF",
        "CVE-2026-9999 · not in KEV"], lines
    assert fs.kev_lines(cat, [], since="2026-12-01")[1] == "no addition on or after 2026-12-01"

def test_grep_takes_greps_own_flags_and_several_patterns():
    assert fs._grep_argv(["--run", "R", "--grep", "-i", "teamcity", "-A0", "cached", "u"]) == \
        ["--grep", "teamcity", "--context", "0", "--run", "R", "cached", "u"]
    assert fs._grep_argv(["--grep", "a.b", "--grep", "-F", "x.y", "-C", "3", "extract", "u"]) == \
        ["--grep", "(?:a.b)|(?:x\\.y)", "--context", "3", "extract", "u"]
    assert fs._grep_argv(["extract", "-i"]) == ["extract", "-i"], "no --grep: argv untouched"
    # typed after the subcommand, both global flags still lead
    assert fs._grep_argv(["--run", "R", "cached", "u", "--grep", "fixed", "-B", "4"]) == \
        ["--grep", "fixed", "--context", "4", "--run", "R", "cached", "u"]
    assert fs._grep_argv(["--run", "R", "cached", "u", "--grep", "x", "--context", "1"]) == \
        ["--grep", "x", "--context", "1", "--run", "R", "cached", "u"]
    # a pattern starting with a dash is joined to its flag (2026-12-14 verifier)
    assert fs._grep_argv(["--run", "R", "--grep", "-rc1", "cached", "u"]) == ["--grep=-rc1", "--run", "R", "cached", "u"]


def test_global_flags_after_the_subcommand_move_in_front():
    assert fs._hoist_globals(["--run", "R", "extract", "--fresh", "https://x.example/a"]) == \
        ["--run", "R", "--fresh", "extract", "https://x.example/a"]
    assert fs._hoist_globals(["cached", "https://x.example/a", "--max-chars", "0", "--run", "R"]) == \
        ["--max-chars", "0", "--run", "R", "cached", "https://x.example/a"]
    assert fs._hoist_globals(["url", "--direct", "https://x.example/a"]) == ["url", "--direct", "https://x.example/a"]
    assert fs._hoist_globals(["news-search", "Hackerangriff Gemeinde", "--langs", "de", "--days", "2"]) == \
        ["news-search", "Hackerangriff Gemeinde", "--langs", "de", "--days", "2"]


def test_msrc_cve_text_reads_like_the_update_guide_page():
    rec = {"cveNumber": "CVE-2026-1", "cveTitle": "Visio RCE", "releaseDate": "2026-11-24T08:00:00-08:00",
           "releaseNumber": "2026-Nov", "latestRevisionDate": "2026-12-02T08:00:00-08:00", "issuingCna": "Microsoft",
           "severity": "Critical", "impact": "Remote Code Execution", "baseScore": 9.8, "temporalScore": 8.5,
           "vectorString": "CVSS:3.1/AV:N", "publiclyDisclosed": "No", "exploited": "No",
           "latestSoftwareRelease": "Exploitation Less Likely", "description": "<p>Double free in Visio.</p>",
           "articles": [{"title": "", "description": "<p>How could an attacker exploit this?</p><p>If an Exchange "
                         "server uses the &quot;Visio filter&quot;, exploitation could occur.</p>"}],
           "revisions": [{"version": "1.2", "revisionDate": "2026-12-02T08:00:00-08:00",
                          "description": "<p>Updated FAQs.</p>"}]}
    text = fs.msrc_cve_text(rec)
    assert "CVSS base score 9.8, temporal score 8.5, vector CVSS:3.1/AV:N." in text, text
    assert "Exploited: No. Latest software release: Exploitation Less Likely." in text, text
    assert '\nIf an Exchange server uses the "Visio filter", exploitation could occur.\n' in text, text
    assert "1.2 2026-12-02: Updated FAQs." in text and "<p>" not in text and "## \n" not in text, text

def test_the_msrc_page_text_carries_its_security_updates_table():
    # v4.122 (2026-12-12 retro R3): a revision that added products could be
    # stated as affected but never with a fixed build, the cached text had no table.
    rows = [{"product": "Microsoft .NET Framework 4.8", "platform": "Windows Server 2016", "productStatus": "fixed",
             "customerActionRequired": True,
             "kbArticles": [{"articleName": "5137295", "downloadName": "Security Update", "fixedBuildNumber": "4.8.4813.0"}]},
            {"product": "Azure Front Door", "platform": None, "productStatus": "fixed", "customerActionRequired": False,
             "kbArticles": []}]
    rec = {"cveNumber": "CVE-2026-2", "cveTitle": "x", "revisions": [{"version": "1", "revisionDate": "2026-12-08"}]}
    text = fs.msrc_cve_text(rec, rows)
    assert ("## Security Updates (product | platform | update | fixed build | status)\n"
            "Azure Front Door | - | no update listed | - | fixed, no customer action\n"
            "Microsoft .NET Framework 4.8 | Windows Server 2016 | KB5137295 Security Update | 4.8.4813.0 | fixed\n") in text, text
    assert text.index("## Security Updates") < text.index("## Revisions"), text
    assert "Security Updates" not in fs.msrc_cve_text(rec), "no table read, none printed"
    unread = fs.msrc_cve_text(dict(rec, _affected_error="upstream HTTP 500"))
    assert "not read: upstream HTTP 500 (says nothing about the fixes)" in unread, unread


def test_a_hub_post_page_prints_its_history_and_last_change():
    # v4.122 (2026-12-12 retro R4): the post API's history rows carry `type` and
    # `timestamp`, and a revised post states when it changed
    post = {"id": 13360, "tlpStatus": "Clear", "created": "2026-12-11T10:41:30Z", "title": "[Advisory] X: RCE",
            "lastChange": "2026-12-12T08:00:00Z",
            "history": [{"timestamp": "2026-12-11T10:41:30Z", "type": "Published"},
                        {"timestamp": "2026-12-12T08:00:00Z", "type": "Updated"}],
            "summary": "Two flaws.", "content": "##### AFFECTED PRODUCTS:\n- X 1.2",
            "citation_url": "https://security-hub.ncsc.admin.ch/#/posts/13360"}
    text = fs.csh_post_text(post)
    assert text.startswith("# [Advisory] X: RCE\n\ncreated 2026-12-11 · last change 2026-12-12 · history "
                           "Published 2026-12-11, Updated 2026-12-12 · https://security-hub"), text
    assert "Two flaws.\n\n##### AFFECTED PRODUCTS:\n- X 1.2\n" in text, text


def test_a_fragmented_pdf_decode_reads_as_running_lines():
    # v4.122 (2026-12-11 retro R1): every text run on its own line, so a grep for
    # a CVE id or a bulletin number found nothing in the Xerox and BACS PDFs.
    runs = ["Xerox® Security Bulletin XRX26", "-", "023", " ", "Microsoft .NET Vulnerability (CVE", "-", "2026",
            "-", "142748)", " ", "Bulletin Date: ", "December 10, 2026", "", "T", "LP: CLEAR", " ", "Report Is",
            "CERT", " Polska", "(", "CERT", ".", "PL", ")", " ", "initi ", "\u2011", " ated", " ", "Contents",
            "................................", "3"] * 2
    text = "\n".join(runs)
    flowed, done = fs._pdf_flow(text)
    assert done, flowed
    line = flowed.split("\n")[0]
    for want in ("XRX26-023", "(CVE-2026-142748)", "Bulletin Date: December 10, 2026"):
        assert want in line, (want, line)
    assert "TLP: CLEAR Report Is CERT Polska (CERT.PL) initiated Contents … 3" in flowed, flowed
    alnum = lambda t: "".join(c for c in t if c.isalnum())
    assert alnum(flowed) == alnum(text), "only whitespace, hyphenation and dot leaders change"
    table = "\n".join(f"Product {i} | fixed in version 4.{i}.1 and later on every supported platform" for i in range(50))
    assert fs._pdf_flow(table) == (table, False), "a decode with whole lines stays as it is"
    # 2026-12-17 retro R3: a decode with an empty line after every run (BACS's
    # report) flows into sentences too, not one run per line
    spaced = "\n\n".join(["Es hat ", "am 24. November", " ", "gewarnt", ".", " ", "Spezifische HTTP", "-",
                           "User", "-", "Agents", ": Im Webumfeld", " ", "verwenden AOF", " ", "oft", "."] * 4)
    flowed, done = fs._pdf_flow(spaced)
    assert done and len(flowed.splitlines()) <= 8, flowed
    assert "Spezifische HTTP-User-Agents: Im Webumfeld verwenden AOF oft." in flowed, flowed
    assert alnum(flowed) == alnum(spaced)


def test_a_rail_taken_for_the_story_is_replaced_by_the_paragraph_run_and_a_real_story_is_kept():
    story = [f"Paragraph {i} of the story says the attacker probed {i} payment providers between November 17 "
             f"and 25 and then moved on to the next stage of the operation." for i in range(1, 25)]
    page = ("<html><head><title>x</title></head><body><div class='bodytext'><h3>READ MORE</h3><ul>"
            + "".join(f"<li><a href='/a{i}'>Related story {i}</a></li>" for i in range(5)) + "</ul>"
            + "".join(f"<p>{t}</p><script>ad()</script>" for t in story) + "</div></body></html>")
    head = "---\ntitle: Story\nurl: https://example.test/s\n---\n"
    rail = head + "### READ MORE\n" + "\n".join(f"- #### Related story {i} 3 hours ago" for i in range(5))
    out = fs._missed_story(rail, page)
    assert out and out.startswith(head) and out[len(head):].startswith("Paragraph 1 of the story"), out
    assert "Related story" not in out, "the run starts at its first real paragraph"
    read = head + "\n\n".join(story[:10])
    assert fs._missed_story(read, page) is None, "an extraction with prose is never replaced"


def test_euvd_and_msrc_record_pages_read_through_their_apis():
    rec = {"id": "EUVD-2026-141890", "aliases": "CVE-2026-136858\n", "assigner": "JetBrains",
           "datePublished": "Dec 2, 2026, 3:01:22 PM", "dateUpdated": "Dec 2, 2026, 3:01:22 PM",
           "baseScore": 9.1, "baseScoreVersion": "3.1", "baseScoreVector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N",
           "epss": 0.4, "description": "In JetBrains  TeamCity before 2026.1.7 agent impersonation was possible",
           "references": "https://www.jetbrains.com/privacy-security/issues-fixed/\n",
           "enisaIdProduct": [{"product": {"name": "TeamCity", "vendor": {"name": "JetBrains"}},
                               "product_version": "0 <2026.1.7"}]}
    text = fs.euvd_record_text(rec)
    assert text.startswith("# EUVD-2026-141890 (CVE-2026-136858)\nAssigner: JetBrains."), text
    assert "CVSS 3.1 base score 9.1, vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N." in text, text
    assert "Affected products: JetBrains TeamCity <2026.1.7." in text, text
    assert "TeamCity before 2026.1.7 agent" in text and "## References\nhttps://www.jetbrains.com/" in text, text
    asked = []
    old = fs.enisa_euvd_advisory, fs.msrc_cve, fs.msrc_cve_text, fs.msrc_affected
    fs.enisa_euvd_advisory = lambda i: asked.append(i) or rec
    fs.msrc_cve = lambda c: asked.append(c) or {}
    fs.msrc_affected = lambda c: []
    fs.msrc_cve_text = lambda r, products=None: "msrc text"
    try:
        for url in ("https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890",
                    "https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/euvd-2026-141890/"):
            assert fs.structured_page(url)[1] == "euvd-api", url
        assert fs.structured_page("https://msrc.microsoft.com/update-guide/en-us/vulnerability/CVE-2026-1") \
            == ("msrc text", "msrc-api")
        assert fs.structured_page("https://euvd.enisa.europa.eu/") is None
        assert fs.structured_page("https://msrc.microsoft.com/blog/2026/12/x/") is None
    finally:
        fs.enisa_euvd_advisory, fs.msrc_cve, fs.msrc_cve_text, fs.msrc_affected = old
    assert asked == ["EUVD-2026-141890", "EUVD-2026-141890", "CVE-2026-1"], asked


def test_bsi_and_ncsc_nl_portal_pages_read_through_their_csaf():
    # v4.67 (2026-12-05 retro R4): both portals are Angular shells in every
    # transport; `extract` reads the CSAF document and prints the page's text.
    doc = {"document": {"title": "Atlassian Confluence: Schwachstelle ermöglicht Codeausführung",
                        "aggregate_severity": {"text": "kritisch"},
                        "publisher": {"name": "Bundesamt für Sicherheit in der Informationstechnik"},
                        "notes": [{"category": "legal_disclaimer", "text": "Haftung …"},
                                  {"category": "summary", "title": "Angriff", "text": "Ein entfernter Angreifer kann Code ausführen."},
                                  {"category": "other", "title": "CWE-502", "text": "Deserialization of Untrusted Data"}],
                        "references": [{"category": "external", "summary": "Rapid7 ETR",
                                        "url": "https://www.rapid7.com/blog/post/etr-x/"}],
                        "tracking": {"id": "WID-SEC-W-2026-4427", "version": "3",
                                     "initial_release_date": "2026-11-11T23:00:00.000+00:00",
                                     "current_release_date": "2026-11-14T23:00:00.000+00:00",
                                     "revision_history": [{"date": "2026-11-11T23:00:00.000+00:00", "number": "1",
                                                           "summary": "Initiale Fassung"},
                                                          {"date": "2026-11-14T23:00:00.000+00:00", "number": "3",
                                                           "summary": "Exploit-Status aktualisiert"}]}},
           "product_tree": {"branches": [{"name": "Atlassian", "branches": [
               {"name": "Confluence", "product": {"name": "Atlassian Confluence <9.2.9", "product_id": "T1"}}]}]},
           "vulnerabilities": [{"product_status": {"known_affected": ["T1"]}},
                               {"cve": "CVE-2026-90436", "scores": [{"cvss_v3": {"baseScore": 9.8,
                                "vectorString": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"}}]}]}
    text = fs.csaf_text(doc)
    assert text.startswith("# Atlassian Confluence: Schwachstelle ermöglicht Codeausführung (WID-SEC-W-2026-4427)\n"
                           "published 2026-11-11 · current release 2026-11-14 · version 3 · severity kritisch"), text
    assert "Haftung" not in text and "## Angriff\nEin entfernter Angreifer" in text, text
    assert "## Weaknesses\nCWE-502 Deserialization of Untrusted Data" in text, text
    assert "- Atlassian Confluence <9.2.9" in text and "(no CVE id)" not in text, text
    assert "- CVE-2026-90436 · CVSS 9.8 CVSS:3.1/AV:N" in text, text
    assert "- Rapid7 ETR <https://www.rapid7.com/blog/post/etr-x/>" in text, text
    assert "- 2026-11-14 v3: Exploit-Status aktualisiert" in text, text
    asked = []
    old = fs.bsi_csaf, fs.ncsc_nl_csaf
    fs.bsi_csaf = lambda i: asked.append(i) or doc
    fs.ncsc_nl_csaf = lambda i: asked.append(i) or doc
    try:
        assert fs.structured_page("https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4427")[1] \
            == "bsi-csaf"
        assert fs.structured_page("https://advisories.ncsc.nl/advisory?id=NCSC-2026-0530")[1] == "ncsc-nl-csaf"
        assert fs.structured_page("https://wid.cert-bund.de/portal/wid/kurzinformationen") is None
        assert fs.has_structured_read("https://advisories.ncsc.nl/advisory?id=NCSC-2026-0530")
        assert not fs.has_structured_read("https://advisories.ncsc.nl/advisories")
    finally:
        fs.bsi_csaf, fs.ncsc_nl_csaf = old
    assert asked == ["WID-SEC-2026-4427", "NCSC-2026-0530"], asked


def test_csaf_json_gated_pages_and_parliament_affairs():
    # 2026-12-20 retro: a Red Hat VEX document read as one 500 KB JSON line, a
    # gated solution article read as nothing, and the Federal Council's answers
    # on cyber affairs were found only by a hand-typed query.
    doc = {"document": {"title": "Quay flaw", "tracking": {"initial_release_date": "2026-11-11"}},
           "product_tree": {"branches": [{"product": {"name": "Red Hat Quay 3.12", "product_id": "q312"}}],
                            "relationships": [{"full_product_name": {
                                "name": "registry.redhat.io/quay/quay-rhel9@sha256:" + "a" * 64 + "_amd64 as a component of Red Hat Quay 3.12",
                                "product_id": "q312:img"}}]},
           "vulnerabilities": [{"cve": "CVE-2026-123710", "scores": [{"cvss_v3": {"baseScore": 9.8}}],
                                "product_status": {"fixed": ["q312:img"], "known_not_affected": ["a", "b"]},
                                "remediations": [{"category": "vendor_fix", "details": "Apply the update.",
                                                  "url": "https://access.redhat.com/errata/RHSA-2026:99027",
                                                  "product_ids": ["q312:img"]}]}]}
    rows = fs.csaf_remediation_rows(doc)
    assert rows[1] == "- product status: fixed 1, known_not_affected 2", rows
    assert rows[2] == ("- vendor_fix: Apply the update. <https://access.redhat.com/errata/RHSA-2026:99027> (1 product(s): "
                       "registry.redhat.io/quay/quay-rhel9_amd64 as a component of Red Hat Quay 3.12)"), rows
    url = "https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json"
    old = fs.fetch_json
    fs.fetch_json = lambda u: doc
    try:
        text, how = fs.structured_page(url)
    finally:
        fs.fetch_json = old
    assert how == "csaf-json" and fs.has_structured_read(url), how
    assert "## Product status and remediations by CVE" in text and "@sha256" not in text, text
    assert fs.gated_page("## Issue\n\n## Subscriber Exclusive Content\n\nA Red Hat subscription provides access.")
    assert not fs.gated_page("Subscriber exclusive content " + "x" * 6000)
    assert not fs.gated_page("A long article about a breach with no wall.")
    assert fs._odata_time("/Date(1797589230873)/") == "2026-12-18T10:20:30Z"
    feed = fs.parlament_feed([{"id": 20264794, "number": "26.4794", "type": "Interpellation",
                               "title": "Cyberangriff auf den Softwarelieferanten von PUBLICA", "status": "Eingereicht",
                               "answered": False, "modified": "2026-12-15T09:00:00Z", "submitted": "2026-12-14",
                               "url": fs.PARLAMENT_AFFAIR.format(20264794)}])
    assert feed["items"][0] == {"title": "26.4794 Interpellation: Cyberangriff auf den Softwarelieferanten von PUBLICA "
                                         "(Eingereicht, submitted 2026-12-14)",
                                "link": "https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20264794",
                                "published": "2026-12-15T09:00:00Z"}, feed
    # 2026-12-20 audit: a record edit a month after the answer dates the item by the answer.
    edited = fs.parlament_feed([{"id": 20264364, "number": "26.4364", "type": "Interpellation", "title": "KI",
                                 "status": "Stellungnahme zum Vorstoss liegt vor", "answered": True,
                                 "modified": "2026-12-18T10:20:30Z", "submitted": "2026-09-30",
                                 "event": "2026-11-18T00:00:00Z", "url": fs.PARLAMENT_AFFAIR.format(20264364)}])
    assert edited["items"][0]["published"] == "2026-11-18T00:00:00Z", edited


def test_parlament_falls_back_to_openparldata():
    # 2026-12-25 review: ws.parlament.ch answered 403 on every transport from
    # 12-24 on, and it was the only route to two Federal Council answers.
    today = datetime.now(timezone.utc)
    day = lambda n: (today - timedelta(days=n)).strftime("%Y-%m-%dT00:00:00")
    ev = lambda n, title: {"date": day(n) if n is not None else None, "title": {"de": title}}
    aff = lambda i, ext, number, title, state, events: {
        "id": i, "external_id": ext, "number": number, "title": {"de": title}, "type_name": {"de": "Interpellation"},
        "state_name": {"de": state}, "begin_date": day(40), "updated_at": day(0), "events": {"data": events}}
    hits = {"Cyber": [
        aff(1, "20268086", "26.8086", "Cyberangriff auf PUBLICA", "Erledigt",
            [ev(6, "Eingereicht"), ev(2, "Schriftliche Beantwortung der Frage"), ev(None, "Erledigt")]),
        # A bulk re-import moves `updated_at` on a 2007 motion, and an agenda
        # date lies ahead: neither makes an old affair news.
        aff(2, "20073689", "07.3689", "Cyberkriminalit\u00e4t", "Erledigt", [ev(6000, "Eingereicht"), ev(-30, "Traktandiert")]),
        aff(3, "20260001", "26.0001", "Hybride Bedrohung", "Eingereicht", [ev(1, "Eingereicht")])],
        "Hacker": [aff(4, "20264999", "26.4999", "Hacker und Cyber", "Eingereicht", [ev(1, "Eingereicht")])]}
    hits["Cyber"].append(hits["Hacker"][0])
    calls = []

    def fake(url):
        calls.append(url)
        if url.startswith(fs.PARLAMENT_ODATA):
            raise RuntimeError("upstream HTTP 403 for " + url)
        term = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)["search"][0]
        return {"meta": {"total_records": 1}, "data": hits[term]}

    old, fs.fetch_json = fs.fetch_json, fake
    try:
        rows, source, note = fs.parlament_read(7, ("Cyber", "Hacker"))
        assert [r["number"] for r in rows] == ["26.4999", "26.8086"], rows
        assert source == fs.PARLAMENT_FALLBACK and "HTTP 403" in note and "ws.parlament.ch" in note, (source, note)
        assert "api.openparldata.ch" in note and len(note) < 200, note
        assert rows[1]["answered"] and not rows[0]["answered"], rows
        assert rows[1]["event"] == day(2) + "Z" and rows[1]["url"] == fs.PARLAMENT_AFFAIR.format("20268086"), rows
        assert rows[1]["texts"] == "https://api.openparldata.ch/v1/affairs/1/texts", rows
        assert len(calls) == 3, calls
        feed = fs.parlament_feed(rows, source, note)
        assert feed["source"] == fs.PARLAMENT_FALLBACK and feed["note"] == note and feed["count"] == 2, feed
        # The API carried the answer of 12-07 only at 12-09T04:53, outside a daily
        # fire's window: the feed dates an item by the record change, at most three
        # days after the event, and the title states the event's own date.
        assert feed["items"][1]["published"] == day(0) + "Z", feed
        assert f"latest event {day(2)[:10]}" in feed["items"][1]["title"], feed
        hits["Cyber"][0]["events"]["data"][1]["date"] = day(5)
        rows, source, note = fs.parlament_read(7, ("Cyber",))
        assert fs.parlament_feed(rows, source, note)["items"][1]["published"] == day(2) + "Z", rows
        # The primary answers: no call to the fallback, no note.
        calls.clear()
        fs.fetch_json = lambda url: calls.append(url) or {"d": {"results": []}}
        assert fs.parlament_read(7, ("Cyber",)) == ([], fs.PARLAMENT_ODATA, "") and len(calls) == 1, calls
        # Both hosts down: the error names both.
        def down(url):
            raise RuntimeError(f"upstream HTTP {403 if url.startswith(fs.PARLAMENT_ODATA) else 502} for {url}")
        fs.fetch_json = down
        try:
            fs.parlament_read(7, ("Cyber",))
            raise AssertionError("both hosts down must raise")
        except RuntimeError as exc:
            assert "HTTP 403" in str(exc) and "HTTP 502" in str(exc), exc
        # A fallback body without its list is a failure, never "no affair".
        fs.fetch_json = lambda url: (_ for _ in ()).throw(RuntimeError("HTTP 403")) if url.startswith(fs.PARLAMENT_ODATA) else {"detail": "x"}
        try:
            fs.parlament_read(7, ("Cyber",))
            raise AssertionError("a body without data must raise")
        except RuntimeError as exc:
            assert "no affair list" in str(exc), exc
    finally:
        fs.fetch_json = old


def test_acronis_and_red_hat_pages_read_their_records():
    # 2026-12-19 retro: Acronis pages are a Vue shell and a Red Hat CVE page
    # hides its dates and fix states in page data, so verifiers hunted copies.
    sec = {"id": "SEC-12799", "cve": "CVE-2026-155513", "cwes": ["CWE-862"], "summary": "Local privilege escalation",
           "severity": {"name": "high", "cvss": {"score": 8.8, "vector": "CVSS:3.0/AV:L"}},
           "products": [{"name": "Acronis Backup plugin for cPanel & WHM", "patched": "1.9.3.1040", "platforms": ["Linux"]}],
           "description": None, "references": None, "credits": None,
           "published": "2026-12-18T12:00:00Z", "updated": "2026-12-19T08:00:00Z"}
    upd = {"id": "UPD-2612-c862-3fbe", "summary": "Plugin 1.9.3 HF6", "description": "Fixes 2 high.\n",
           "product": "Acronis Backup plugin for cPanel & WHM", "platforms": ["Linux"],
           "advisories": ["SEC-12799", "SEC-12800"], "published": "2026-12-18T12:00:00Z", "updated": None}
    rh = {"name": "CVE-2026-127227", "public_date": "2026-12-15T14:30:00Z", "threat_severity": "Critical",
          "cvss3": {"cvss3_base_score": "9.6", "cvss3_scoring_vector": "CVSS:3.1/AV:N"}, "cwe": "CWE-841",
          "bugzilla": {"description": "keycloak: account takeover", "url": "https://bugzilla.redhat.com/show_bug.cgi?id=1"},
          "details": ["A flaw was found.", "A flaw was found."], "statement": "Rated Critical.",
          "mitigation": {"value": "No mitigation."},
          "affected_release": [{"product_name": "RHBK 26.4", "advisory": "RHSA-2026:1", "release_date": "2026-12-15T00:00:00Z",
                                "package": f"pkg{i}"} for i in range(6)],
          "package_state": [{"product_name": "RHEL 9", "package_name": "keycloak", "fix_state": "Not affected"}]}
    asked = []
    old = fs.fetch_json

    def fake(u):
        asked.append(u)
        if "/updates/" in u:
            return upd
        if u.endswith("SEC-12800"):
            raise RuntimeError("HTTP 500")
        return sec if "acronis" in u else rh
    fs.fetch_json = fake
    try:
        adv, how = fs.structured_page("https://security-advisory.acronis.com/advisories/SEC-12799")
        assert how == "acronis-api", how
        notice, _ = fs.structured_page("https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe")
        cve, how = fs.structured_page("https://access.redhat.com/security/cve/cve-2026-127227")
        assert how == "redhat-api", how
        assert fs.structured_page("https://security-advisory.acronis.com/") is None
        assert fs.has_structured_read("https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe")
        assert fs.has_structured_read("https://access.redhat.com/security/cve/CVE-2026-127227")
    finally:
        fs.fetch_json = old
    assert asked[0] == "https://security-advisory.acronis.com/api/v1/advisories/SEC-12799", asked
    assert asked[-1] == "https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-127227.json", asked
    assert "Published: 2026-12-18T12:00:00Z · Updated: 2026-12-19T08:00:00Z" in adv, adv
    assert "- Acronis Backup plugin for cPanel & WHM: fixed in build 1.9.3.1040 (Linux)" in adv, adv
    assert "| SEC-12799 | CVE-2026-155513 | high 8.8 | Local privilege escalation | " in notice, notice
    assert "| SEC-12800 |  |  |  |  |" in notice and "Updated: not revised" in notice, notice
    assert cve.startswith("# CVE-2026-127227 (Red Hat): keycloak: account takeover\n\nPublic date: 2026-12-15"), cve
    assert cve.count("A flaw was found.") == 1, cve
    assert "| RHBK 26.4 | RHSA-2026:1 | 2026-12-15 | pkg0, pkg1, pkg2, pkg3 (+2 more) |" in cve, cve
    assert "| RHEL 9 | keycloak | Not affected |" in cve and "## Mitigation\n\nNo mitigation." in cve, cve
    # the EUVD vendor probe matches the vendor as a word: "Apple" listed "appleple" (2026-12-19)
    assert not fs._vendor_word("Apple").search("appleple") and fs._vendor_word("TP-Link").search("TP-Link Systems")


def test_sonicwall_and_siemens_advisories_read_their_records():
    # 2026-12-18 retro: the SonicWall page is a script shell whose transports drop
    # the affected and fixed tables, and a Siemens SSA extract flattens which
    # mitigation belongs to which CVE.
    rec = {"advisory_id": "SNWLID-2026-0024", "title": "SMA 1000 Auth Bypass", "published_when": "2026-12-17T13:50:50Z",
           "last_updated_when": "2026-12-17T13:50:50Z", "impact": "critical", "cvss": "9.8", "cve": "CVE-2026-152654",
           "summary": "<p>A remote attacker <b>can</b> read the configuration.&nbsp;</p>",
           "workaround": "<ol><li><strong>Restrict access.</strong> Allow TCP 8443 only from admin networks.</li></ol>",
           "fixed_software": "<table><tr><td><p>Fixed Product</p></td><td><p>Fixed</p><p>Version(s)</p></td></tr>"
                             "<tr><td>SMA1000 Models - 6210</td><td>12.4.3-04052 (platform-hotfix) and higher</td></tr></table>",
           "credits": "", "references": ""}
    text = fs.sonicwall_advisory_text(rec)
    assert text.startswith("# SMA 1000 Auth Bypass (SNWLID-2026-0024)\npublished 2026-12-17 · last updated 2026-12-17"
                           " · impact critical · CVSS 9.8 · CVE-2026-152654"), text
    assert "## Summary\nA remote attacker can read the configuration." in text, text
    assert "- Restrict access. Allow TCP 8443 only from admin networks." in text, text
    assert "| Fixed Product | Fixed Version(s) |\n| SMA1000 Models - 6210 | 12.4.3-04052 (platform-hotfix) and higher |" in text, text
    assert "## Credits" not in text, text
    url = "https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024"
    asked = []
    old = fs.fetch_json
    fs.fetch_json = lambda u: asked.append(u) or (rec if "sonicwall" in u else {
        "product_tree": {"branches": [{"branches": [{"product": {"name": "SIMATIC IPC BX-32A", "product_id": "1"}},
                                                    {"product": {"name": "COMOS Web", "product_id": "2"}}]}]},
        "vulnerabilities": [{"cve": "CVE-2026-142748", "title": "CVE-2026-142748",
                             "scores": [{"cvss_v3": {"baseScore": 9.8}}],
                             "remediations": [{"category": "vendor_fix", "details": "Install the  updates.",
                                               "product_ids": ["1", "2"]},
                                              {"category": "mitigation", "details": "Restrict access.",
                                               "product_ids": ["2"]}]}]})
    try:
        assert fs.structured_page(url)[1] == "sonicwall-api" and fs.has_structured_read(url)
        assert fs.structured_page("https://psirt.global.sonicwall.com/vuln-list") is None
        block = fs.siemens_remediation_block("https://cert-portal.siemens.com/productcert/html/ssa-135195.html")
        assert fs.siemens_remediation_block("https://cert-portal.siemens.com/productcert/pdf/ssa-135195.pdf") == ""
    finally:
        fs.fetch_json = old
    assert asked == ["https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024",
                     "https://cert-portal.siemens.com/productcert/csaf/ssa-135195.json"], asked
    assert "### CVE-2026-142748 (CVSS 9.8)\n" in block, block
    assert "- vendor_fix: Install the updates. (2 product(s): SIMATIC IPC BX-32A, COMOS Web)" in block, block
    assert "- mitigation: Restrict access. (1 product(s): COMOS Web)" in block, block


def test_a_europol_page_reads_its_cms_record():
    # 2026-12-18 retro R7: the pages are a script shell, the CMS API serves them
    node = {"title": "Teenager suspected of leading KillSec", "published": 1790859629, "updated": 1793523601,
            "articleType": {"title": "Press Release"}, "subtitle": "Three arrests and eight searches",
            "introduction": "<p>On 30 September 2026, law enforcement took control of the leak site.</p>",
            "body": "<p>The action was part of Operation KillSwitch.</p><p>Led by Hamburg.</p>",
            "countries": [{"code": "BE", "name": "Belgium"}, {"code": "CH", "name": "Switzerland"}]}
    text = fs.europol_node_text(node)
    assert text.startswith("# Teenager suspected of leading KillSec\n\npublished 2026-10-01 · updated 2026-11-01 · "
                           "Press Release\n\nThree arrests"), text
    assert "control of the leak site.\n\nThe action was part of Operation KillSwitch.\nLed by Hamburg." in text, text
    assert "Countries: Belgium, Switzerland" in text, text
    asked = []
    old = fs.fetch_json
    fs.fetch_json = lambda u: asked.append(u) or node
    try:
        assert fs.structured_page("https://www.europol.europa.eu/media-press/newsroom/news/x-y")[1] == "europol-api"
        assert fs.structured_page("https://www.europol.europa.eu/cms/sites/default/files/a.pdf") is None
    finally:
        fs.fetch_json = old
    assert asked == ["https://www.europol.europa.eu/cms/api/node?url=%2Fmedia-press%2Fnewsroom%2Fnews%2Fx-y"], asked


def test_a_security_hub_post_url_reads_the_post_record():
    # 2026-12-13 audit: `extract` on a hub post URL cached the SPA dashboard
    post = {"id": 13350, "title": "[Advisory] Ivanti: Critical RCE", "created": "2026-12-10T10:24:11Z",
            "summary": "Ivanti fixed CVE-2026-1 (CVSS 10.0).", "content": "##### SEVERITY\n- CVSS 10.0",
            "citation_url": "https://security-hub.ncsc.admin.ch/#/posts/13350"}
    text = fs.csh_post_text(post)
    assert text.startswith("# [Advisory] Ivanti: Critical RCE\n\ncreated 2026-12-10 · https://"), text
    assert "Ivanti fixed CVE-2026-1 (CVSS 10.0)." in text and "- CVSS 10.0" in text, text
    asked, old = [], fs.ncsc_post
    fs.ncsc_post = lambda i: asked.append(i) or post
    try:
        assert fs.structured_page("https://security-hub.ncsc.admin.ch/#/posts/13350")[1] == "ncsc-csh-api"
        assert fs.structured_page("https://security-hub.ncsc.admin.ch/#/dashboard") is None
        assert fs.has_structured_read("https://security-hub.ncsc.admin.ch/#/posts/13350")
    finally:
        fs.ncsc_post = old
    assert asked == [13350], asked


def test_api_listings_print_feed_items_for_the_probe():
    # MSRC, EDGAR 8-K and ransomware.live claims in feed's JSON shape
    rows = [{"cveNumber": "CVE-2026-1", "cveTitle": "Windows SMB Remote Code Execution Vulnerability",
             "releaseDate": "2026-12-02T08:00:00-08:00", "latestRevisionDate": "2026-12-02T08:00:00-08:00",
             "exploited": "Yes", "publiclyDisclosed": "No", "baseScore": 9.8,
             "revisions": [{"description": "<p>Information published.</p>"}]},
            {"cveNumber": "CVE-2026-2", "cveTitle": "Microsoft Office Visio Remote Code Execution Vulnerability",
             "releaseDate": "2026-11-24T08:00:00-08:00", "latestRevisionDate": "2026-12-01T08:00:00-08:00",
             "exploited": "No", "revisions": [{"description": "<p>Information published.</p>"},
                                              {"description": "<p>Updated FAQ information. This is an "
                                                              "informational change only.</p>"}]},
            {"cveNumber": "CVE-2026-3", "cveTitle": "Chromium Edge Remote Code Execution Vulnerability",
             "releaseDate": "2026-10-20T08:00:00-08:00", "latestRevisionDate": "2026-12-01T09:00:00-08:00",
             "exploited": "Yes", "revisions": [{"description": "<p>Information published.</p>"},
                                               {"description": "<p>Added Microsoft Edge &amp; Exploited: Yes.</p>"}]}]
    msrc = fs.msrc_feed(rows)
    assert msrc["items"][0] == {"title": "CVE-2026-1 Windows SMB Remote Code Execution Vulnerability [exploited] "
                                         "(CVSS 9.8)", "link": fs.MSRC_CVE_PAGE + "CVE-2026-1",
                                "published": "2026-12-02T08:00:00-08:00"}, msrc
    # an informational revision is left out, a substantive one carries its text
    assert [i["link"].rsplit("/", 1)[1] for i in msrc["items"]] == ["CVE-2026-1", "CVE-2026-3"], msrc
    assert msrc["items"][1]["title"].endswith("(revised: Added Microsoft Edge & Exploited: Yes.)"), msrc
    assert msrc["items"][1]["published"] == "2026-12-01T09:00:00-08:00"
    edgar = fs.edgar_feed({"query": {"item": "1.05"}, "hits": [
        {"display_name": "Acme Corp (CIK 1)", "form": "8-K", "items": ["1.05", "9.01"], "file_date": "2026-12-01",
         "filing_url": "https://www.sec.gov/Archives/edgar/data/1/1/"},
        {"display_name": "Other (CIK 2)", "form": "8-K", "items": ["8.01"], "file_date": "2026-12-02",
         "filing_url": "https://www.sec.gov/Archives/edgar/data/2/2/"}]})
    assert [i["title"] for i in edgar["items"]] == ["Acme Corp (CIK 1): 8-K Items 1.05, 9.01"], edgar
    assert edgar["items"][0]["published"] == "2026-12-01"
    claims = [{"date": "2026-12-02 23:51", "group": "Inception", "victim": "Example AG", "country": "CH",
               "sector": "Healthcare", "press": False, "record": "https://www.ransomware.live/id/x"}]
    rl = fs.rl_feed(claims, 5)
    assert rl["items"] == [{"title": "Inception claims Example AG (CH, Healthcare)",
                            "link": "https://www.ransomware.live/id/x", "published": "2026-12-02T23:51:00Z"}], rl
    # A feedless PSIRT's EUVD records, one item per advisory they cite
    def rec(i, cve, score, ref, when, product="vCenter Server", vendor="VMware", exploited=""):
        return {"id": i, "cves": [cve], "score": score, "vendor": vendor, "product_names": [f"n/a {product}"],
                "published": when, "exploited_since": exploited, "ref": ref,
                "url": f"https://euvd.enisa.europa.eu/vulnerability/{i}"}
    adv = "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/1"
    advs = fs.euvd_vendor_advisories([
        rec("EUVD-1", "CVE-2026-2", 9.8, adv, "2026-11-26T10:08"),
        rec("EUVD-2", "CVE-2026-1", 7.5, adv, "2026-11-26T10:09", product="ESX", exploited="2026-11-27"),
        rec("EUVD-3", "CVE-2026-3", None, "", "2026-11-25T06:50", product="SiteMinder", vendor="Broadcom")])
    assert [a["link"] for a in advs] == [adv, "https://euvd.enisa.europa.eu/vulnerability/EUVD-3"], advs
    assert advs[0]["cves"] == ["CVE-2026-1", "CVE-2026-2"] and advs[0]["products"] == ["vCenter Server", "ESX"]
    feed = fs.euvd_vendor_feed(advs)
    assert feed["items"][0] == {"title": "VMware: vCenter Server; ESX · 2 CVE(s) CVE-2026-1, CVE-2026-2 · max 9.8 "
                                         "· exploited (EUVD)", "link": adv, "published": "2026-11-26T10:09:00Z",
                                "cves": ["CVE-2026-1", "CVE-2026-2"], "exploited": True}, feed
    assert feed["items"][1]["title"] == "Broadcom: SiteMinder · 1 CVE(s) CVE-2026-3", feed
    # a page per CVE groups by host, product and day
    per = fs.euvd_vendor_advisories([
        rec(f"EUVD-{n}", f"CVE-2026-{n}", 8.5, f"https://psirt.example/CVE-2026-{n}", f"2026-12-02T16:2{n}",
            product="Endpoint Security", vendor="WatchGuard") for n in (4, 5, 6)])
    assert len(per) == 1 and per[0]["link"] == "https://psirt.example/CVE-2026-4", per
    assert per[0]["cves"] == ["CVE-2026-4", "CVE-2026-5", "CVE-2026-6"], per


def test_ghsa_rows_lines_and_feed():
    from datetime import datetime, timezone
    # GitHub's reviewed advisories, compact; withdrawn ones dropped
    raw = [
        {"ghsa_id": "GHSA-aaaa", "cve_id": "CVE-2026-1", "html_url": "https://github.com/advisories/GHSA-aaaa",
         "summary": "Foo:  auth bypass", "severity": "critical", "published_at": "2026-12-06T10:00:00Z",
         "cvss_severities": {"cvss_v3": {"score": 9.8}, "cvss_v4": {"score": None}},
         "vulnerabilities": [{"package": {"ecosystem": "npm", "name": "foo"}},
                             {"package": {"ecosystem": "npm", "name": "foo"}}]},
        {"ghsa_id": "GHSA-bbbb", "cve_id": None, "html_url": "https://github.com/advisories/GHSA-bbbb",
         "summary": "Bar RCE", "severity": "critical", "published_at": "2026-12-01T10:00:00Z",
         "cvss_severities": {"cvss_v4": {"score": 9.3}}, "vulnerabilities": []},
        {"ghsa_id": "GHSA-cccc", "withdrawn_at": "2026-12-02T00:00:00Z", "published_at": "2026-12-06T11:00:00Z"}]
    rows = fs.ghsa_rows(raw)
    assert [r["id"] for r in rows] == ["GHSA-aaaa", "GHSA-bbbb"], rows
    assert rows[0]["cvss"] == 9.8 and rows[0]["packages"] == ["npm:foo"] and rows[0]["summary"] == "Foo: auth bypass"
    assert rows[1]["cvss"] == 9.3 and rows[1]["cve"] == ""
    feed = fs.ghsa_feed(rows)
    assert feed["items"][0] == {"title": "Foo: auth bypass (npm:foo, CVSS 9.8)",
                                "link": "https://github.com/advisories/GHSA-aaaa",
                                "published": "2026-12-06T10:00:00Z", "cves": ["CVE-2026-1"]}, feed
    assert feed["items"][1]["cves"] == [] and feed["items"][1]["title"] == "Bar RCE (?, CVSS 9.3)"
    lines = fs.ghsa_lines(rows, days=2, now=datetime(2026, 12, 7, 8, 0, tzinfo=timezone.utc))
    assert len(lines) == 2 and lines[1].startswith("2026-12-06T10:00Z | GHSA-aaaa | CVE-2026-1 | 9.8 | npm:foo"), lines


def test_ghsa_listing_page_rows_when_the_api_is_rate_limited():
    page = """<div class="Box-row Box-row--focus-gray p-0 js-navigation-item"  >
      <a href="/advisories/GHSA-vm84-8c4p-64hx" class="Link--primary h4 js-navigation-open" data-pjax>
        Algernon: Authorization bypass &amp; more
      </a>
      <span title="Severity: critical" class="Label Label--danger">Critical</span>
      <div class="mt-1"><span class="text-bold">CVE-2026-68548</span> was published for
        <span>github.com/xyproto/algernon</span> (Go)
        <relative-time datetime="2026-12-04T21:14:58Z" class="no-wrap">Dec 4, 2026</relative-time></div></div>
    <div class="Box-row Box-row--focus-gray p-0 js-navigation-item"  >
      <a href="/advisories/GHSA-aaaa-bbbb-cccc" class="Link--primary">No CVE yet</a>
      <span title="Severity: critical">Critical</span> was published for <span>left-pad</span> (npm)
      <relative-time datetime="2026-12-03T01:00:00Z">Dec 3</relative-time></div>
    <nav class="paginate-container"></nav>"""
    rows = fs.ghsa_html_rows(page)
    assert [r["id"] for r in rows] == ["GHSA-vm84-8c4p-64hx", "GHSA-aaaa-bbbb-cccc"], rows
    assert rows[0] == {"date": "2026-12-04T21:14:58", "id": "GHSA-vm84-8c4p-64hx", "cve": "CVE-2026-68548",
                       "severity": "critical", "cvss": None, "packages": ["Go:github.com/xyproto/algernon"],
                       "summary": "Algernon: Authorization bypass & more",
                       "url": "https://github.com/advisories/GHSA-vm84-8c4p-64hx"}, rows[0]
    assert rows[1]["cve"] == "" and rows[1]["packages"] == ["npm:left-pad"], rows[1]


def test_redhat_cve_rows_lines_and_feed():
    raw = [{"CVE": "CVE-2026-1", "severity": "critical", "public_date": "2026-12-03T10:36:42Z",
            "bugzilla_description": "mbedtls:  auth bypass", "CWE": "CWE-295", "cvss3_score": "9.1"},
           {"CVE": "CVE-2026-2", "severity": "critical", "public_date": "2026-12-04T17:00:23Z",
            "bugzilla_description": "kernel: UAF", "CWE": None, "cvss3_score": None},
           {"severity": "critical"}]
    rows = fs.redhat_cve_rows(raw)
    assert [r["cve"] for r in rows] == ["CVE-2026-2", "CVE-2026-1"], rows
    assert rows[1]["url"] == "https://access.redhat.com/security/cve/cve-2026-1" and rows[1]["summary"] == "mbedtls: auth bypass"
    feed = fs.redhat_cve_feed(rows)
    assert feed["items"][1]["title"] == "mbedtls: auth bypass (CVE-2026-1, Red Hat critical, CVSS 9.1)", feed
    assert feed["items"][0]["title"] == "kernel: UAF (CVE-2026-2, Red Hat critical)" and feed["items"][0]["cves"] == ["CVE-2026-2"]
    lines = fs.redhat_cve_lines(rows, 3)
    assert lines[1] == ("2026-12-04T17:00Z | CVE-2026-2 | critical | ? | - | kernel: UAF | "
                        "https://access.redhat.com/security/cve/cve-2026-2"), lines



def test_cve_record_lines_put_the_vendor_advisory_and_cisa_adp_first():
    # The CVE Program's record as a lookup (2026-12-13 audit: a
    # verifier fetched the JSON by hand to settle a cves[].cvss value)
    doc = {"cveMetadata": {"cveId": "CVE-2026-1", "state": "PUBLISHED", "assignerShortName": "acme",
                           "datePublished": "2026-12-01T08:00:00Z", "dateUpdated": "2026-12-03T09:00:00Z"},
           "containers": {
               "cna": {"title": "Widget  RCE", "descriptions": [{"lang": "en", "value": "A flaw   in Widget."}],
                       "metrics": [{"cvssV3_1": {"baseScore": 9.8, "baseSeverity": "CRITICAL",
                                                 "vectorString": "CVSS:3.1/AV:N"}}],
                       "affected": [{"vendor": "Acme", "product": "Widget", "defaultStatus": "unaffected",
                                     "versions": [{"version": "1.0", "status": "unaffected"},
                                                  {"version": "2.0", "lessThan": "2.4.1", "status": "affected",
                                                   "changes": [{"at": "2.4.1", "status": "unaffected"}]}]}],
                       "references": [{"url": "https://blog.example/x"},
                                      {"url": "https://acme.example/psirt/1", "tags": ["vendor-advisory"]}]},
               "adp": [{"providerMetadata": {"shortName": "CISA-ADP"},
                        "metrics": [{"other": {"type": "ssvc", "content": {
                            "options": [{"Exploitation": "active"}, {"Automatable": "yes"}],
                            "timestamp": "2026-12-02T00:00:00Z"}}},
                                    {"other": {"type": "kev", "content": {"dateAdded": "2026-12-02"}}}]}]}}
    lines = fs.cve_record_lines(doc)
    assert lines[0].startswith("# CVE-2026-1 · PUBLISHED · CNA acme · published 2026-12-01 · updated 2026-12-03"), lines
    # what the record may be cited for is the operator's decision of 2026-12-26 (ADR 0055)
    assert "never cve.org" not in lines[0] and "never as the source of a finding" in lines[0], lines[0]
    assert "for a fixed version or a workaround only" in lines[0] and "never this API" in lines[0], lines[0]
    assert "title: Widget RCE" in lines and "description: A flaw in Widget." in lines
    assert "CNA cvssV3_1: 9.8 CRITICAL CVSS:3.1/AV:N" in lines
    assert "ADP CISA-ADP SSVC: Exploitation active, Automatable yes (as of 2026-12-02)" in lines
    assert "ADP CISA-ADP KEV: added 2026-12-02" in lines
    assert "affected: Acme Widget: 2.0 < 2.4.1 affected (fixed 2.4.1); 1.0 unaffected (default unaffected)" in lines
    refs = [x for x in lines if x.startswith("ref: ")]
    assert refs == ["ref: https://acme.example/psirt/1 [vendor-advisory]", "ref: https://blog.example/x"], refs
    assert fs.CVE_ID_RE.match("CVE-2026-142748") and not fs.CVE_ID_RE.match("GHSA-x")


def test_cve_record_lines_print_what_an_adp_container_links():
    # 2026-10-28: CISA's container linked the research behind a KEV row that the
    # vendor bulletin did not have, and the recipe printed the CNA's links only
    doc = {"cveMetadata": {"cveId": "CVE-2026-2", "state": "PUBLISHED"},
           "containers": {
               "cna": {"references": [{"url": "https://acme.example/psirt/2", "tags": ["vendor-advisory"]}]},
               "adp": [{"providerMetadata": {"shortName": "CISA-ADP"},
                        "references": [{"url": "https://acme.example/psirt/2"},
                                       {"url": "https://lab.example/research", "tags": ["exploit"]},
                                       *({"url": f"https://lab.example/{n}"} for n in range(9))]},
                       {"providerMetadata": {"shortName": "CVE"}, "references": [{"url": "https://lab.example/research"}]}]}}
    refs = [x for x in fs.cve_record_lines(doc) if x.startswith("ref")]
    assert refs[0] == "ref: https://acme.example/psirt/2 [vendor-advisory]", refs
    assert refs[1] == "ref (ADP CISA-ADP): https://lab.example/research [exploit]", refs
    assert refs[-1] == "ref (ADP CISA-ADP): … 2 more" and len(refs) == 10, refs   # the CNA's link and the other container's copy once
    whole = [x for x in fs.cve_record_lines(doc, whole=True) if x.startswith("ref (")]
    assert len(whole) == 10 and "more" not in whole[-1], whole

def test_cve_record_lines_print_the_records_own_fix_and_workaround_text():
    # The Evidian entry of 2026-12-23 said the fixed builds need a login while
    # the record listed five of them in `solutions`, a field nothing printed.
    builds = ["9.0.10.8 Evolution 10 HotFix 2", "9.0.10.9 Evolution 10 PL1 HotFix 4",
              "9.0.10.12 Evolution 10 PL2 HotFix 8", "9.0.10.14 Evolution 10 PL3 HotFix 6",
              "9.0.10.15 Evolution 10 PL4 HotFix 2"]
    doc = {"cveMetadata": {"cveId": "CVE-2026-2", "state": "PUBLISHED"},
           "containers": {
               "cna": {"providerMetadata": {"shortName": "OCD"},
                       "affected": [{"vendor": "Evidian", "product": "WAM"}],
                       "solutions": [{"lang": "fr", "value": "Texte en double."},
                                     {"lang": "en", "value": "\n".join(builds)}],
                       "workarounds": [{"lang": "en", "value": "Lock the service.\n\n" + "x" * 5000}],
                       "references": [{"url": "https://vendor.example/a"}]},
               "adp": [{"providerMetadata": {"shortName": "ADP-1"},
                        "workarounds": [{"value": "Block the path."}]}]}}
    lines = fs.cve_record_lines(doc)
    fix = [x for x in lines if x.startswith("solution")]
    assert fix == ["solution (the record's own text, CNA OCD): " + " / ".join(builds)], fix
    work = [x for x in lines if x.startswith("workaround")]
    assert work[0].startswith("workaround (the record's own text, CNA OCD): Lock the service. / xxx"), work[0][:90]
    assert len(work[0]) < 1800 and "[cut at 1500 of 5020 characters" in work[0], work[0][-160:]
    assert work[1] == "workaround (the record's own text, ADP ADP-1): Block the path.", work
    # a record without either field prints neither line, and a text in another
    # language is printed when the record has no English one
    cna = doc["containers"]["cna"]
    del cna["workarounds"], doc["containers"]["adp"]
    cna["solutions"] = cna["solutions"][:1]
    lines = fs.cve_record_lines(doc)
    assert "solution (the record's own text, CNA OCD): Texte en double." in lines, lines
    del cna["solutions"]
    assert not [x for x in fs.cve_record_lines(doc) if x.startswith(("solution", "workaround"))]


def _long_cve_record() -> dict:
    """A record that the lookup view cuts in every list it has."""
    return {"cveMetadata": {"cveId": "CVE-2026-146670", "state": "PUBLISHED", "datePublished": "2026-12-20T08:00:00Z"},
            "containers": {
                "cna": {"providerMetadata": {"shortName": "OCD"},
                        "descriptions": [{"lang": "en", "value": "A flaw. " * 100 + "End of the description."}],
                        "affected": [{"vendor": "Evidian", "product": f"WAM {i}",
                                      "versions": [{"version": f"{i}.{n}", "status": "affected"} for n in range(9)]}
                                     for i in range(10)],
                        "solutions": [{"lang": "en", "value": "9.0.10.8 HotFix 2\n" + "filler " * 300 + "\n9.0.10.15 HotFix 2"}],
                        "workarounds": [{"lang": "en", "value": "Close port 9764."}],
                        "references": [{"url": f"https://vendor.example/{i}"} for i in range(10)]},
                "adp": [{"providerMetadata": {"shortName": "CISA-ADP"},
                         "affected": [{"vendor": "Evidian", "product": "WAM", "versions": [
                             {"version": "0", "lessThan": "9.0.10.8", "status": "affected"}]}]}]}}


def test_a_cve_record_page_reads_whole_through_its_api_record():
    asked, old = [], fs.fetch_json
    fs.fetch_json = lambda u: asked.append(u) or _long_cve_record()
    try:
        text, how = fs.structured_page("https://www.cve.org/CVERecord?id=cve-2026-146670")
        # no other page of the site, nor the hosts that stay refused
        for other in ("https://www.cve.org/", "https://www.cve.org/CVERecord/SearchResults?query=x",
                      "https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-146670",
                      "https://nvd.nist.gov/vuln/detail/CVE-2026-146670", fs.CVE_API + "CVE-2026-146670"):
            assert fs.structured_page(other) is None and not fs.has_structured_read(other), other
    finally:
        fs.fetch_json = old
    assert how == "cve-api" and asked == [fs.CVE_API + "CVE-2026-146670"], (how, asked)
    # the gate reads the page through `extract` only when this says so
    for u in ("https://www.cve.org/CVERecord?id=CVE-2026-146670", "http://cve.org/%43verecord/?x=1&id=cve-2026-146670#top"):
        assert fs.has_structured_read(u) and fs.cve_record_page(u) == fs.CVE_PAGE + "CVE-2026-146670", u
    # a page of the family without a readable id is known, and has no record to read
    for u in ("https://www.cve.org/CVERecord", "https://www.cve.org/CVERecord?id=x", "https://www.cve.org/CVERecord/SearchResults"):
        assert fs.cve_record_page(u) == fs.CVE_PAGE + "CVE-..." and fs.cve_page_id(u) is None, u
    for u in ("https://www.cve.org/", "https://notcve.org/CVERecord?id=CVE-2026-1", "https://[broken/CVERecord", "", None):
        assert fs.cve_record_page(u) is None and fs.cve_page_id(u) is None, u
    # A quote from the end of the record has to be found, so nothing is cut
    for want in ("End of the description.", "affected: Evidian WAM 9: ", "9.8 affected", "9.0.10.15 HotFix 2",
                 "affected (ADP CISA-ADP): Evidian WAM: 0 < 9.0.10.8 affected", "ref: https://vendor.example/9"):
        assert want in text, want
    assert "[cut at" not in text and "more" not in text, text
    # the body is the record's text: the tool's own advice is no part of it
    assert "cite" not in text and text.startswith("# CVE-2026-146670 · PUBLISHED · CNA OCD"), text[:200]


def test_a_cve_record_page_is_cached_under_the_url_an_entry_cites():
    import contextlib, io, tempfile
    url, run = "https://www.cve.org/CVERecord?id=CVE-2026-146670", "2026-12-26T0000Z-intel"

    def cli(*argv) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = fs.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    saved = {n: getattr(fs, n) for n in ("fetch_json", "body_cache_path", "extract_page", "_CACHE_RUN", "_GREP")}
    fs.fetch_json = lambda u: _long_cve_record()
    fs.extract_page = lambda u, _hops=0: (_ for _ in ()).throw(AssertionError("the page is a script shell"))
    try:
        for argv in (("extract", url), ("extract", url.replace("www.", "")), ("cve-record", "CVE-2026-146670")):
            with tempfile.TemporaryDirectory() as tmp:
                fs.body_cache_path = lambda u, mode, run_id=None, tmp=tmp: (
                    Path(tmp) / "work" / run / "quote-bodies" / f"{fs.hashlib.sha1(u.encode()).hexdigest()[:16]}.{mode}.txt"
                    if run_id or fs._CACHE_RUN else None)
                code, out, err = cli("--run", run, *argv)
                assert code == 0 and "9.0.10.8 HotFix 2" in out, (argv, out[:300], err)
                if argv[0] == "extract":
                    # the normal header first, then the record
                    assert out.startswith("---\nhost_known: ") and "\n---\n# CVE-2026-146670" in out, out[:300]
                    assert "for a fixed version or a workaround only" in err, err
                else:
                    assert f"cached under {url}" in err, err
                # another spelling reads the same body and names the form to cite
                code, out, err = cli("--run", run, "cached", url.replace("CVERecord", "cverecord") + "&x=1")
                assert code == 0 and out.strip().endswith(".extract.txt") and f"is read as {url}, the only form" in err, (out, err)
                code, out, _ = cli("--run", run, "cached", url)
                assert code == 0 and out.strip().endswith(".extract.txt"), out
                code, out, _ = cli("--run", run, "--grep", "9764|10\\.15", "cached", url)
                assert code == 0 and "Close port 9764." in out and "9.0.10.15 HotFix 2" in out, (argv, out)
    finally:
        for n, v in saved.items():
            setattr(fs, n, v)


def test_spaces_around_an_address_are_no_other_spelling():
    import contextlib, io
    seen, saved = [], fs.extract_page
    fs.extract_page = lambda u, _hops=0: seen.append(u) or (_ for _ in ()).throw(RuntimeError("stop"))
    try:
        for cmd in ("extract", "cached"):
            err = io.StringIO()
            with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(err), \
                    contextlib.suppress(RuntimeError, SystemExit):
                fs.main([cmd, " https://example.org/a "])
            assert "is read as" not in err.getvalue(), (cmd, err.getvalue())
        assert seen == ["https://example.org/a"] and "no cached body for https://example.org/a\n" in out.getvalue(), (seen, out.getvalue())
    finally:
        fs.extract_page = saved


def test_broadcom_listing_rows_lines_and_feed():
    from datetime import datetime, timezone
    # The portal's listing API, a revised advisory dated by its revision
    doc = {"success": True, "data": {"list": [
        {"affectedCve": "CVE-2026-123890, CVE-2026-123891", "documentId": "VCDSA39495",
         "notificationUrl": "https://support.broadcom.com/x/39495", "published": "19 November 2026",
         "severity": "CRITICAL", "title": "VMSA-2026-0009: VMware vCenter  updates",
         "updated": "2026-12-02T08:01:22.974914"},
        {"affectedCve": "", "documentId": "VTDSA39846", "notificationUrl": "https://support.broadcom.com/x/39846",
         "published": "25 November 2026", "severity": "HIGH", "title": "Tanzu Advisory for GHSA-x",
         "updated": "2026-11-25T10:00:00"}]}}
    rows = fs.broadcom_rows(doc, "VC")
    assert rows[0] == {"date": "2026-11-19", "updated": "2026-12-02", "id": "VCDSA39495", "segment": "VC",
                       "severity": "Critical", "title": "VMSA-2026-0009: VMware vCenter updates",
                       "cves": ["CVE-2026-123890", "CVE-2026-123891"],
                       "url": "https://support.broadcom.com/x/39495"}, rows
    feed = fs.broadcom_feed(rows)
    assert feed["items"][0]["published"] == "2026-12-02T00:00:00Z", feed
    assert feed["items"][0]["title"].endswith("(Critical, 2 CVEs, revised 2026-12-02, first published 2026-11-19)")
    assert feed["items"][1]["title"] == "Tanzu Advisory for GHSA-x (High, 0 CVEs)", feed
    assert feed["items"][1]["published"] == "2026-11-25T00:00:00Z"
    now = datetime(2026, 12, 3, 8, 0, tzinfo=timezone.utc)
    lines = fs.broadcom_lines(rows, days=2, now=now)
    assert len(lines) == 2 and lines[1].startswith("2026-11-19 | 2026-12-02 | VCDSA39495 | VMware Cloud Foundation"), lines
    assert "sign-in" in lines[0]


def test_ico_listing_rows_lines_and_feed():
    from datetime import datetime, timezone
    # 2026-12-13: the ICO's listing renders client-side from its search API
    doc = {"results": [
        {"filterItemMetaData": "10 December 2026, Announcement", "title": "ico.org.uk  unavailable this weekend",
         "createdDateTime": "2026-12-09T15:47:54.657Z", "url": "/about-the-ico/media-centre/news-and-blogs/2026/12/a/",
         "description": ""},
        {"filterItemMetaData": "", "title": "Fine issued", "createdDateTime": "2026-11-20T09:00:00Z",
         "url": "https://ico.org.uk/b/", "description": "We fined a company."},
        "not a row"], "pagination": {}}
    rows = fs.ico_rows(doc)
    assert rows[0] == {"date": "2026-12-10", "section": "news", "kind": "Announcement",
                       "title": "ico.org.uk unavailable this weekend",
                       "description": "",
                       "url": "https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/a/"}, rows
    # no display date: the item's creation day
    assert rows[1]["date"] == "2026-11-20" and rows[1]["kind"] == "", rows
    feed = fs.ico_feed(rows)
    assert feed["items"][0] == {"title": "ico.org.uk unavailable this weekend (ICO news: Announcement)",
                                "link": rows[0]["url"], "published": "2026-12-10"}, feed
    assert feed["items"][1]["title"] == "Fine issued (ICO news)", feed
    lines = fs.ico_lines(rows, days=7, now=datetime(2026, 12, 13, 22, 0, tzinfo=timezone.utc))
    assert len(lines) == 2 and lines[1].startswith("2026-12-10 | news | Announcement | "), lines
    enf = fs.ico_rows({"results": [{"filterItemMetaData": "27 November 2026, Reprimands, Local government",
                                    "title": "Dudley Metropolitan Borough Council", "url": "/action/x/"}]},
                      "enforcement")
    assert enf[0]["section"] == "enforcement" and enf[0]["kind"] == "Reprimands, Local government", enf


def test_a_reader_landing_on_a_sign_in_page_is_a_wall_not_content():
    # 2026-12-03: Broadcom's Symantec advisories render Broadcom's sign-in screen
    url = "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39897"
    signin = ("Title: Sign In\n\nURL Source: " + url + "\n\nFinal URL: https://access.broadcom.com/default/ui/v1/signin/"
              "\n\nMarkdown Content:\n" + "Products Solutions Support Company " * 40)
    assert fs.reader_signin(signin, url) == "https://access.broadcom.com/default/ui/v1/signin/"
    assert fs.reader_signin("Title: Login | Example\n\nbody " * 3, "https://x.example/a") == "a sign-in screen"
    # an article about a sign-in flaw, or a page that is itself a login page, is content
    assert fs.reader_signin("Title: Sign in with Apple flaw lets attackers\n\nbody", "https://x.example/a") is None
    assert fs.reader_signin(signin, "https://access.broadcom.com/default/ui/v1/signin/") is None
    saved = fs.fetch, fs._trafilatura_fetch, fs._jina_fetch
    fs.fetch = lambda u, **k: (403, b"", {})  # the direct rungs fail, the reader renders the redirect
    fs._trafilatura_fetch = lambda u: None
    fs._jina_fetch = lambda u, **k: signin
    try:
        for call in (lambda: fs.extract_page(url), lambda: fs.smart_fetch(url)):
            try:
                call()
                raise AssertionError("a sign-in page was returned as content")
            except RuntimeError as e:
                assert "redirects to a sign-in page (https://access.broadcom.com/" in str(e), e
                assert "EUVD record" in str(e), e
    finally:
        fs.fetch, fs._trafilatura_fetch, fs._jina_fetch = saved


def test_the_reader_passing_a_feed_through_as_xml_parses_with_dates():
    # 2026-12-03: lab52, Schneier and Sophos refuse this container, and the
    # reader returned their raw feed, which the heading scrape read as empty
    xml = ('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>L</title>'
           '<item><title>Backdoors in the Dungeon</title><link>https://l.example/blog/b/</link>'
           '<pubDate>Thu, 01 Oct 2026 08:00:00 +0000</pubDate></item></channel></rss>')
    saved = fs._jina_fetch, fs.cache_put
    try:
        fs._jina_fetch = lambda url, **_k: xml
        fs.cache_put = lambda *a, **k: False
        items = fs._jina_feed_items("https://l.example/blog/feed/", 5)
    finally:
        fs._jina_fetch, fs.cache_put = saved
    assert [(i["title"], i["link"]) for i in items] == [("Backdoors in the Dungeon", "https://l.example/blog/b/")], items
    assert items[0]["published"].startswith("Thu, 01 Oct 2026"), items


def test_a_truncated_read_lists_the_headings_after_the_cut():
    body = "intro line\n" * 10 + "# Overview\n" + "x" * 500 + "\n## Detection\nfoo\n### Mitigation steps\nbar\n"
    out = io.StringIO()
    old, sys.stdout = sys.stdout, out
    try:
        fs._emit(body, "https://example.org/post", "extract", 200)
    finally:
        sys.stdout = old
    text = out.getvalue()
    assert "[truncated at 200 of" in text, text
    assert "# sections after the cut:\nL13: ## Detection\nL15: ### Mitigation steps\n" in text, text
    assert "L11: # Overview" not in text, text  # printed above the cut
    assert fs.cut_outline("no headings here\n" * 50, 100) == ""


def test_a_cut_json_answer_says_it_will_not_parse():
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fs._emit('{"value": [' + ", ".join(['{"a": 1}'] * 400) + "]}", "https://ws.example/odata", "url", 200)
    out = buf.getvalue()
    assert "the JSON is cut and will not parse" in out and "--max-chars 0" in out, out[-300:]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fs._emit("plain text " * 100, "https://x.example/p", "url", 200)
    assert "will not parse" not in buf.getvalue()


def test_a_news_sitemap_lists_its_own_titles_and_publication_dates():
    body = ("<urlset><url><loc>https://n.example/2026/12/02/a/</loc><news:news><news:publication>"
            "<news:name>N</news:name></news:publication><news:publication_date>2026-12-02T14:42:58+00:00"
            "</news:publication_date><news:title><![CDATA[WhatsApp logs out older iPhones]]></news:title>"
            "</news:news></url><url><loc>https://n.example/2026/12/01/b-c/</loc><lastmod>2026-12-01T05:00:00Z"
            "</lastmod></url></urlset>")
    rows = fs.sitemap_entries(body)
    assert rows[0] == {"loc": "https://n.example/2026/12/02/a/", "lastmod": "2026-12-02T14:42:58+00:00",
                       "title": "WhatsApp logs out older iPhones"}, rows
    assert rows[1] == {"loc": "https://n.example/2026/12/01/b-c/", "lastmod": "2026-12-01T05:00:00Z"}, rows

def test_an_html_listing_reads_as_an_undated_sitemap():
    page = ('<html><body><a href="/blog/">Blog</a><a href="/blog/vigilo-open-source">'
            'CERT-EU open-sourced its harness for code review</a>'
            '<a href="/blog/vigilo-open-source"><img src="x.png"></a>'
            '<a href="https://cert.example/blog/artex#top">Read more</a>'
            '<a href="/about">About</a></body></html>')
    rows = fs.listing_links(page, "https://cert.example/blog", "https://cert.example/blog/")
    assert [r["loc"] for r in rows] == ["https://cert.example/blog/vigilo-open-source",
                                        "https://cert.example/blog/artex"], rows
    assert rows[0]["title"] == "CERT-EU open-sourced its harness for code review"
    saved = fs.fetch_text
    try:
        fs.fetch_text = lambda *a, **k: page
        res = fs.sitemap_recent("https://cert.example/blog", 10, "https://cert.example/blog/")
    finally:
        fs.fetch_text = saved
    assert res["count"] == 2 and res["dated_by"].startswith("none"), res
    assert not any(i["published"] for i in res["items"]), "an HTML listing carries no dates"
    assert res["items"][1]["title"] == "artex", "a generic link text falls back to the slug"
    # A path prefix is read against the listing's host
    try:
        fs.fetch_text = lambda *a, **k: page
        rel = fs.sitemap_recent("https://cert.example/blog", 10, "/blog/")
    finally:
        fs.fetch_text = saved
    assert rel["count"] == 2 and rel["prefix"] == "https://cert.example/blog/", rel


def test_a_listing_match_keeps_only_article_links():
    # v4.150 (2026-12-21 fire, R6): tio.ch's topic page lists tags and section
    # pages beside its articles, and the probe printed them as new items
    page = ('<html><body><a href="https://www.tio.ch/temi/hacker">Hacker</a>'
            '<a href="https://www.tio.ch/ticino/attualita/1912345/attacco-al-comune">Attacco al comune</a>'
            '<a href="https://www.tio.ch/svizzera/cronaca">Cronaca</a>'
            '<a href="https://www.tio.ch/svizzera/cronaca/1912399/dati-rubati">Dati rubati</a></body></html>')
    saved = fs.fetch_text
    try:
        fs.fetch_text = lambda *a, **k: page
        res = fs.sitemap_recent("https://www.tio.ch/temi/attacco-informatico", 10, "https://www.tio.ch/",
                                match="/[0-9]{6,}/")
        whole = fs.sitemap_recent("https://www.tio.ch/temi/attacco-informatico", 10, "https://www.tio.ch/")
    finally:
        fs.fetch_text = saved
    assert [i["link"] for i in res["items"]] == [
        "https://www.tio.ch/ticino/attualita/1912345/attacco-al-comune",
        "https://www.tio.ch/svizzera/cronaca/1912399/dati-rubati"], res["items"]
    assert res["count"] == 2 and res["match"] == "/[0-9]{6,}/", res
    assert res["total_in_sitemap"] == 2, "the probe's cap note compares against the matching pages"
    assert whole["count"] == 4 and "match" not in whole, whole


def test_a_json_listing_index_reads_as_a_dated_sitemap():
    # OFAC's recent-actions page renders from /recent-actions/index.json
    index = ('[{"category":"sanctions-list-updates","date":"2026-12-17","id":"a","title":"Venezuela-related '
             'Designation Removal","url":"/recent-actions/20261217/"},'
             '{"category":"sanctions-list-updates","date":"2026-12-18","id":"b","title":"Counter Terrorism '
             'Designations","url":"/recent-actions/20261218/"},'
             '{"date":"2026-12-15","title":"Elsewhere","url":"https://other.example/x"}]')
    saved = fs.fetch_text
    try:
        fs.fetch_text = lambda *a, **k: index
        res = fs.sitemap_recent("https://ofac.example/recent-actions/index.json", 10,
                                "https://ofac.example/recent-actions/")
    finally:
        fs.fetch_text = saved
    assert res["count"] == 2 and res["dated_by"].startswith("the index"), res
    assert [i["published"] for i in res["items"]] == ["2026-12-18", "2026-12-17"], res["items"]
    assert res["items"][0]["link"] == "https://ofac.example/recent-actions/20261218/", res["items"]
    assert res["items"][0]["title"] == "Counter Terrorism Designations"
    assert fs._json_listing_rows('{"a": 1}', "https://x.example/", "") is None
    assert fs._json_listing_rows("[1, 2]", "https://x.example/", "") is None
    assert fs._json_listing_rows("<urlset></urlset>", "https://x.example/", "") is None


def test_a_page_named_in_its_query_takes_its_title_from_that_slug():
    ag = ("https://www.ag.ch/de/medien/medienmitteilungen?mm=leitung-kantonaler-sozialdienst-neu-geregelt-"
          "066e5fa6-1f30-4e97-9af3-7fa13b97cdca_de")
    assert fs._slug_title(ag) == "leitung kantonaler sozialdienst neu geregelt", fs._slug_title(ag)
    # a short id, a paging or tracking parameter and a plain path slug keep the path
    assert fs._slug_title("https://www.bacs.admin.ch/de/nsb?id=99736") == "nsb"
    assert fs._slug_title("https://example.org/blog/my-post-title.html?utm_source=feed") == "my post title"
    assert fs._slug_title("https://example.org/news/a-longer-path-title?page=2") == "a longer path title"


def test_dirindex_rows_parse_apache_and_nginx_listings():
    apache = ('<img src="/icons/back.gif" alt="[PARENTDIR]"> <a href="/community/">Parent Directory</a>   -\n'
              '<a href="?C=M;O=A">Last modified</a>\n'
              '<img alt="[TXT]"> <a href="secadv_20261130.txt">secadv_20261130.txt</a>      2026-11-30 13:41  3.5K\n'
              '<img alt="[TXT]"> <a href="secadv_20261202c.txt">secadv_20261202c.txt</a>   2026-12-02 18:14  4.0K\n'
              '<img alt="[DIR]"> <a href="old/">old/</a>                                  2025-01-01 10:00    -\n')
    rows = fs.dirindex_rows(apache, "https://shibboleth.net/community/advisories/")
    assert [r["name"] for r in rows] == ["secadv_20261202c.txt", "secadv_20261130.txt"], rows
    assert rows[0]["url"] == "https://shibboleth.net/community/advisories/secadv_20261202c.txt"
    assert rows[0]["modified"] == "2026-12-02T18:14:00Z"
    table = '<tr><td><a href="a.txt">a.txt</a></td><td align="right">2026-10-01 09:05  </td></tr>'
    assert fs.dirindex_rows(table, "https://x.example/d/")[0]["modified"] == "2026-10-01T09:05:00Z"
    nginx = '<a href="b%20c.txt">b c.txt</a>                02-Dec-2026 18:14    4096'
    r = fs.dirindex_rows(nginx, "https://x.example/d/")[0]
    assert r["name"] == "b c.txt" and r["modified"] == "2026-12-02T18:14:00Z", r
    signed = ("-----BEGIN PGP SIGNED MESSAGE-----\nHash: SHA512\n\n"
              "Shibboleth Service Provider Security Advisory [02 December 2026]\n\nbody")
    assert fs.dirindex_heading(signed) == "Shibboleth Service Provider Security Advisory [02 December 2026]"


def test_an_empty_description_falls_back_to_content_encoded():
    rss = ('<?xml version="1.0"?><rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/"><channel>'
           '<item><title>Full</title><link>https://x.example/1</link><description></description>'
           '<content:encoded><![CDATA[<p>The whole body</p>]]></content:encoded></item>'
           '<item><title>Teaser</title><link>https://x.example/2</link><description>Short teaser</description>'
           '<content:encoded><![CDATA[<p>Longer body</p>]]></content:encoded></item>'
           '</channel></rss>')
    items = {i["title"]: i["summary"] for i in fs._parse_rss(rss, limit=10)}
    assert items["Full"] == "<p>The whole body</p>", items
    assert items["Teaser"] == "Short teaser", items


def test_a_malformed_feed_keeps_its_readable_items():
    rss = ('<?xml version="1.0"?><rss version="2.0" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel>'
           '<item><title>Good one</title><link>https://x.example/1</link><pubDate>Thu, 03 Dec 2026 03:05:09 +0000</pubDate>'
           '<dc:creator>a</dc:creator></item>'
           '<item><title>Broken</title><description><p>unclosed</description></item>'
           '<item><title>Tom & Jerry</title><link>https://x.example/2</link></item>'
           '</channel></rss>')
    items = fs._parse_rss(rss, limit=10)
    assert [i["title"] for i in items] == ["Good one", "Tom & Jerry"], items
    atom = ('<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>A</title><link href="https://x.example/a"/>'
            '<updated>2026-12-03T00:00:00Z</updated></entry><entry><title>B<b></title></entry></feed>')
    assert [i["title"] for i in fs._parse_rss(atom, limit=10)] == ["A"]
    try:
        fs._parse_rss("<html><body>not a feed</p></body></html>", limit=5)
    except Exception:
        pass
    else:
        raise AssertionError("a page that is no feed still fails")


def test_euvd_json_retries_the_rate_limit():
    # 2026-12-06: two of the planner's parallel EUVD vendor probes failed on
    # HTTP 429. The API read retries it, waiting the server's Retry-After.
    answers = [(429, b"slow down", {"Retry-After": "3"}), (200, b'{"items": [], "total": 0}', {})]
    waits = []
    old_fetch, old_put = fs.fetch, fs.cache_put
    fs.fetch = lambda url, **kw: answers.pop(0)
    fs.cache_put = lambda *a, **kw: None
    try:
        assert fs.euvd_json("https://euvdservices.enisa.europa.eu/api/search?x=1", sleep=waits.append) == \
            {"items": [], "total": 0}
        assert waits == [3.0], waits
        # a limit that never lifts ends in the error after at most 20 s of waiting
        fs.fetch = lambda url, **kw: (429, b"slow down", {})
        waits.clear()
        try:
            fs.euvd_json("https://euvdservices.enisa.europa.eu/api/search?x=2", sleep=waits.append)
            raise AssertionError("expected the 429 to surface")
        except RuntimeError as exc:
            assert "429" in str(exc), exc
        assert len(waits) == 3 and sum(waits) <= 20.0, waits
    finally:
        fs.fetch, fs.cache_put = old_fetch, old_put


def test_table_rows_the_extract_dropped_are_appended_once():
    # 2026-12-16 retro R4: a Fortinet PSIRT sidebar (Severity, CVSSv3 Score,
    # Known Exploited) and a Siemens remediation table's product names were
    # missing from the cached extract, so verifiers read the raw html.
    html = ("<html><body><script>var t='<tr><td>x</td><td>y</td></tr>';</script><table>"
            "<tr><td>Severity</td><td> <i></i> High </td></tr>"
            "<tr><td>Known Exploited</td><td>No</td></tr>"
            "<tr><td>Known Exploited</td><td>No</td></tr>"
            "<tr><td>CVSSv3 Score</td><td><a href='x'>8.1</a></td></tr>"
            "<tr><td>Product</td><td>Fix</td><td>Notes</td></tr>"
            "<tr><td>Kept</td><td>in the extract</td></tr>"
            "<tr><td><table><tr><td>Desigo CC V8</td></tr></table> All versions</td>"
            "<td>Currently no fix is available</td></tr>"
            "</table></body></html>")
    md = "---\ntitle: A\n---\n| Kept | [in the extract](https://x.example) |\n"
    block = fs.dropped_table_rows(html, md)
    rows = [ln for ln in block.splitlines() if ln.startswith("| ")]
    assert rows == ["| Severity | High |", "| Known Exploited | No |", "| CVSSv3 Score | 8.1 |",
                    "| Product | Fix | Notes |",
                    "| Desigo CC V8 All versions | Currently no fix is available |"], rows
    # 2026-12-17: a four-column Affected Products table (Barracuda) is kept whole,
    # a row of seven cells or a long cell is not a data row
    wide = ("<table><tr><td>ESG</td><td>9.1.x and earlier</td><td>Yes</td><td>Upgrade to 9.4.0.033.</td></tr>"
            "<tr>" + "<td>c</td>" * 7 + "</tr><tr><td>k</td><td>" + "x" * 201 + "</td></tr></table>")
    assert fs.dropped_table_rows(wide, "").splitlines()[-1] == "| ESG | 9.1.x and earlier | Yes | Upgrade to 9.4.0.033. |"
    assert fs.dropped_table_rows(wide, "").count("\n| ") == 1
    assert fs.dropped_table_rows(html, md + "Severity High Known Exploited No CVSSv3 Score 8.1 Product Fix Notes "
                                 "Desigo CC V8 All versions Currently no fix is available") == ""
    assert fs._looks_blocked('<html><head><title>Client Challenge</title></head><body><noscript>Please enable '
                             'JavaScript to proceed.</noscript></body></html>'), "a bot-defence interstitial"
    assert not fs._looks_blocked("<html><body><noscript>Please enable JavaScript to continue.</noscript>"
                                 + "<p>Real advisory text about the flaw and its fix.</p>" * 60 + "</body></html>")
    capped = fs.dropped_table_rows("<table>" + "".join(f"<tr><td>k{i}</td><td>v{i}</td></tr>" for i in range(45))
                                   + "</table>", "")
    assert capped.count("\n| ") == 40 and "5 more such row(s)" in capped, capped


def test_a_teaser_extract_gets_the_article_text_the_page_embeds():
    # 2026-12-15 retro R1/R5: Inside IT subscriber articles serve trafilatura a
    # teaser while the whole text sits in __NEXT_DATA__ as Draft.js blocks.
    import json as _json
    blocks = [{"key": "a", "text": "Die Schule hat am 21. November einen Angriff entdeckt. " * 6, "type": "unstyled"},
              {"key": "b", "text": "Nicht auf Lösegeldforderung eingegangen", "type": "header-two"},
              {"key": "c", "text": "Zum Angriff hat sich die Bande bekannt. " * 8, "type": "unstyled"},
              {"key": "d", "text": "", "type": "atomic"}]
    data = {"props": {"pageProps": {"post": {"elements": [{"data": {"rawState": {"blocks": blocks}}}],
                                             "tags": [{"text": "x", "type": "tag"}]}}}}
    html = f'<html><script id="__NEXT_DATA__" type="application/json">{_json.dumps(data)}</script></html>'
    teaser = "---\ntitle: T\n---\nDie Ransomware-Bande hat die Schule attackiert.\n\nInside IT Abo\n"
    block = fs.embedded_article_block(html, teaser)
    assert "embeds in its __NEXT_DATA__" in block and "## Nicht auf Lösegeldforderung eingegangen" in block, block
    assert "Zum Angriff hat sich die Bande bekannt." in block and "\n\n\n" not in block.strip(), block
    whole = teaser + " ".join(" ".join(b["text"].split()) for b in blocks)
    assert fs.embedded_article_block(html, whole) == "", "an extract that carries the text gets no block"
    assert fs.embedded_article_block("<html>no data</html>", teaser) == ""
    assert fs.embedded_article_block('<script id="__NEXT_DATA__">{broken</script>', teaser) == ""


def test_the_euvd_window_reads_a_long_span_whole():
    # 662 records in the ten days to 2026-12-25: the five-page budget cut the oldest
    total, pages, saved = 662, [], fs.euvd_json

    def fake(url, **_kw):
        if "exploitedvulnerabilities" in url:
            return []
        page = int(urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)["page"][0])
        pages.append(page)
        return {"total": total, "items": [{"id": f"EUVD-{n}"} for n in range(page * 100, min(total, page * 100 + 100))]}
    fs.euvd_json = fake
    try:
        now = datetime(2026, 12, 25, 14, 20)
        doc = fs.enisa_euvd_window(now - timedelta(hours=252), now)
        assert len(doc["critical"]) == total and not doc["truncated"] and pages == list(range(7)), pages
        assert fs.enisa_euvd_window(now - timedelta(hours=24), now)["truncated"], "a day keeps its five pages"
    finally:
        fs.euvd_json = saved


def test_a_brotli_body_nobody_asked_for_is_decoded_or_refused():
    # grafana.com, 2026-12-27: `content-encoding: br` on a request for identity
    import shutil
    if not shutil.which("node"):
        return
    page = b"<html>" + b"advisory " * 400 + b"</html>"
    packed = subprocess.run(["node", "-e", "process.stdin.pipe(require('zlib').createBrotliCompress()).pipe(process.stdout)"],
                            input=page, capture_output=True, timeout=60).stdout
    assert packed and packed != page
    head = {"Content-Encoding": "br"}
    assert fs._inflate_unrequested(packed, head, 10_000) == page
    for body, cap, said in ((packed, 100, "exceeds cap"), (b"not brotli at all", 10_000, "does not decode")):
        try:
            fs._inflate_unrequested(body, head, cap)
            raise AssertionError("no refusal")
        except RuntimeError as exc:
            assert said in str(exc), exc


def test_a_github_commit_page_reads_as_its_patch_and_a_text_file_as_itself():
    # the page loads its diff by script: Unit 42's Domino post of 2026-12-21
    asked = []
    patch = b"From 0123abc Mon Sep 17 00:00:00 2001\nSubject: [PATCH] Add post\n\n+The server task starts a shell\n"

    def fake(url, **kw):
        asked.append(url)
        return 200, patch, {}
    old, fs.fetch = fs.fetch, fake
    try:
        text, method = fs.extract_page("https://github.com/o/r/commit/0123abcdef?diff=split#top")
        assert method == "github-patch" and "+The server task starts a shell" in text
        assert asked == ["https://github.com/o/r/commit/0123abcdef.patch"], asked
        patch = b"A note\n"
        assert fs.extract_page("https://github.com/o/r/blob/main/d/2026-12-21-x.txt#L3") == ("A note\n", "github-file")
        assert asked[1:] == ["https://raw.githubusercontent.com/o/r/main/d/2026-12-21-x.txt"], asked
        assert fs.github_source("https://github.com/o/r/blob/main/x.py") is None and len(asked) == 2
        patch = b"<html>rate limited</html>"
        assert fs.github_source("https://github.com/o/r/commit/0123abcdef") is None, "no patch falls back to the page"
    finally:
        fs.fetch = old


def test_reader_keys_come_from_one_variable_only():
    saved = {k: fs.os.environ.pop(k, None) for k in ("JINA_API_KEYS", "JINA_API_" + "KEY")}
    err = io.StringIO()
    try:
        fs.os.environ["JINA_API_" + "KEY"] = "alone"
        fs._ONE_KEY_NOTED = False
        with contextlib.redirect_stderr(err):
            assert fs._jina_keys() == [] == fs._jina_keys(), "the variable for one key is gone"
        said = err.getvalue()
        assert said.count("\n") == 1 and "JINA_API_KEYS" in said and "alone" not in said, said
        fs.os.environ["JINA_API_KEYS"] = "first, second;first\nthird"
        assert fs._jina_keys() == ["first", "second", "third"]
    finally:
        for k, v in saved.items():
            fs.os.environ.pop(k, None)
            if v is not None:
                fs.os.environ[k] = v


def test_the_manifest_hash_ignores_the_day_of_the_read():
    import contextlib
    import tempfile
    work, saved = Path(tempfile.mkdtemp()), fs._work_root
    page = '<!-- https://example.org/a -->\n---\ntitle: "A"\nfetched: "{day}"\n---\nThe fix is in {fix}.\n'
    for run, day, fix in (("R1", "2026-12-20", "10.1"), ("R2", "2026-12-21", "10.1"), ("R3", "2026-12-21", "10.2")):
        (work / run / "quote-bodies").mkdir(parents=True)
        (work / run / "quote-bodies" / "a.extract.txt").write_text(page.format(day=day, fix=fix), encoding="utf-8")
    fs._work_root = lambda: work
    try:
        first, later, edited = (fs.cache_manifest(r)[0] for r in ("R1", "R2", "R3"))
        assert first["url"] == "https://example.org/a" and first["mode"] == "extract", first
        assert first["sha256"] != later["sha256"] and first["text_sha256"] == later["text_sha256"], (first, later)
        # an edit that keeps the length is the case the length check misses
        assert later["chars"] == edited["chars"] and later["text_sha256"] != edited["text_sha256"], edited
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert fs.main(["--run", "R1", "manifest"]) == 0
        head, row = (line.split("\t") for line in out.getvalue().splitlines())
        # readers of older manifests take the first columns by place
        assert head == ["url", "mode", "chars", "sha256", "fetched_at", "text_sha256"], head
        assert row[5] == first["text_sha256"] and row[2] == str(first["chars"]), row
    finally:
        fs._work_root = saved


if __name__ == "__main__":
    sys.exit(main())

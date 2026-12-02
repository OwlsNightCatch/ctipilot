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

import importlib.util
import io
import sys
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


def _ladder(page: str, jina):
    saved = (fs.fetch, fs._trafilatura_fetch, fs._jina_fetch, fs.extract_readable)
    fs.fetch = lambda url, accept=None: (200, page.encode(), {})
    fs._trafilatura_fetch = lambda url: None
    fs._jina_fetch = jina
    fs.extract_readable = lambda html, url=None: "---\ntitle: x\n---\nMenu"  # no main content found
    try:
        return fs.extract_page("https://vendor.example/advisories")
    finally:
        fs.fetch, fs._trafilatura_fetch, fs._jina_fetch, fs.extract_readable = saved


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
            assert "client-rendered shell" in str(exc) and "WebFetch" in str(exc), exc
        else:
            raise AssertionError("a shell must fail with guidance, not return its markup")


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
    assert "Akamai" in msg and "WebFetch" in msg, msg
    assert "Akamai" in fs._http_error(403, "https://www.blick.ch/x", body, {}), "the body alone is enough"
    assert fs._http_error(403, "https://x.example/", b"Forbidden", {}) == "upstream HTTP 403 for https://x.example/"
    assert fs._http_error(404, "https://x.example/", body, {"Server": "AkamaiGHost"}).endswith("x.example/")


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

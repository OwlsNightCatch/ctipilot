#!/usr/bin/env python3
"""Offline self-test for `fetch_source.py news-search` (Google News, country-scoped).

    python3 tools/test_fetch_source_news.py

No network: `fetch_text` is replaced by a stub that serves a canned Google
News RSS body per language.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fetch_source_under_test", _HERE / "fetch_source.py")
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)

RSS = """<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>t</title>
<item><title>Gemeinde X meldet Cyberangriff - Nau</title>
<link>https://news.google.com/rss/articles/AAA?oc=5</link>
<pubDate>Wed, 02 Dec 2026 09:30:00 GMT</pubDate><source url="https://www.nau.ch">Nau</source></item>
<item><title>Older item - Blick</title><link>https://news.google.com/rss/articles/BBB</link>
<pubDate>Mon, 30 Nov 2026 07:00:00 GMT</pubDate><source url="https://www.blick.ch">Blick</source></item>
</channel></rss>"""


def _stub(urls):
    def fetch_text(url, **_kw):
        urls.append(url)
        if "hl=it" in url:
            raise RuntimeError("upstream HTTP 503")
        return RSS
    return fetch_text


def test_news_search_parses_and_dedups():
    urls: list[str] = []
    saved, saved_sleep = fs.fetch_text, fs.time.sleep
    fs.fetch_text, fs.time.sleep = _stub(urls), (lambda _s: None)
    try:
        out = fs.news_search("Cyberangriff Gemeinde", langs="de,fr,it", days=3, count=10)
    finally:
        fs.fetch_text, fs.time.sleep = saved, saved_sleep
    assert out["count"] == 2, out  # de and fr return the same two items: deduplicated
    first = out["items"][0]
    assert first["title"] == "Gemeinde X meldet Cyberangriff", first
    assert first["publisher"] == "Nau" and first["publisher_site"] == "https://www.nau.ch"
    assert first["pointer"].startswith("https://news.google.com/")
    assert "when:3d" in urls[0] and "gl=CH" in urls[0] and "ceid=CH:de" in urls[0], urls[0]
    assert out["errors"] == {"it": "upstream HTTP 503"}, out.get("errors")
    assert sum("hl=it" in u for u in urls) == 2  # one retry, then give up on that language


def test_compact_rendering_drops_the_pointer():
    out = {"query": "Cyberangriff Gemeinde", "country": "DE", "days": 3, "count": 1,
           "items": [{"title": "Cy\u00adber\u00adan\u00adgriff auf Neuried", "publisher": "SWR",
                      "publisher_site": "https://www.swr.de", "lang": "de",
                      "published": "Wed, 02 Dec 2026 09:30:00 GMT",
                      "pointer": "https://news.google.com/rss/articles/AAA?oc=5"}],
           "errors": {"it": "upstream HTTP 503"}}
    text = fs.render_news(out, "de")
    assert "news.google.com" not in text, text
    assert "2026-12-02 09:30Z | SWR | swr.de | de | Cy\u00adber" in text, text
    assert text.splitlines()[0].startswith('news-search "Cyberangriff Gemeinde" · country DE · de'), text
    assert text.rstrip().endswith("errors: it=upstream HTTP 503"), text


def test_soft_hyphens_are_stripped_from_titles():
    body = RSS.replace("Gemeinde X meldet", "Ge\u00admein\u00adde X meldet")
    saved, saved_sleep = fs.fetch_text, fs.time.sleep
    fs.fetch_text, fs.time.sleep = (lambda url, **kw: body), (lambda _s: None)
    try:
        out = fs.news_search("x", langs="de", days=3, count=5)
    finally:
        fs.fetch_text, fs.time.sleep = saved, saved_sleep
    assert out["items"][0]["title"] == "Gemeinde X meldet Cyberangriff", out["items"][0]


def test_news_search_all_languages_failing_raises():
    saved, saved_sleep = fs.fetch_text, fs.time.sleep
    fs.fetch_text = lambda url, **kw: (_ for _ in ()).throw(RuntimeError("down"))
    fs.time.sleep = lambda _s: None
    try:
        fs.news_search("x", langs="de")
    except RuntimeError as exc:
        assert "every language" in str(exc)
    else:
        raise AssertionError("expected RuntimeError")
    finally:
        fs.fetch_text, fs.time.sleep = saved, saved_sleep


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

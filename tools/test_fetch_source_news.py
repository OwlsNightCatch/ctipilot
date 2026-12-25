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
    assert sum("hl=it" in u for u in urls) == 3  # two retries (v4.122), then give up on that language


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


def test_title_score_tolerates_kickers_and_diacritics():
    lead = "Anhörung in Sitten VS: Bar-Besitzerin Jessica Moretti sagt erneut alleine aus"
    assert fs._title_score(lead, "Anhörung in Sitten VS - Bar-Besitzerin Jessica Moretti sagt erneut "
                                 "alleine aus") == 1.0
    assert fs._title_score("Glarner Landrat spricht weniger Geld", "Kampf gegen Ebola-Epidemie") == 0.0
    assert fs._title_score("Cy\u00adber\u00adan\u00adgriff auf Neuried", "Cyberangriff auf Neuried") == 1.0


def test_resolver_reads_feeds_first_then_news_sitemaps():
    home = ('<html><head><link rel="alternate" type="application/rss+xml" href="/feed/"></head></html>')
    feed = ("<rss><channel><item><title>Blog post about Ionos</title>"
            "<link>https://pub.example/ionos-post/</link></item></channel></rss>")
    robots = "User-agent: *\nSitemap: https://pub.example/news-sitemap.xml\n"
    news = ('<urlset xmlns:news="x"><url><loc>https://pub.example/a/cyberangriff-gemeinde-x</loc>'
            "<news:news><news:title><![CDATA[Cyberangriff auf Gemeinde X: Verwaltung offline]]>"
            "</news:title></news:news></url></urlset>")
    pages = {"https://pub.example/": home, "https://pub.example/feed/": feed,
             "https://pub.example/robots.txt": robots}
    calls: list[str] = []

    def fetch_text(url, **_kw):
        calls.append(url)
        if url in pages:
            return pages[url]
        raise RuntimeError("upstream HTTP 404")

    def fetch_xml(url):
        calls.append(url)
        if url == "https://pub.example/news-sitemap.xml":
            return news
        raise RuntimeError("upstream HTTP 404")

    saved = fs.fetch_text, fs._fetch_xml
    fs.fetch_text, fs._fetch_xml = fetch_text, fetch_xml
    try:
        cache: dict = {}
        hit = fs.news_resolve("Blog post about Ionos", "https://pub.example", _cache=cache)
        assert hit["matches"][0]["url"] == "https://pub.example/ionos-post/", hit
        assert "https://pub.example/news-sitemap.xml" not in calls  # the feed answered
        hit = fs.news_resolve("Cyberangriff auf Gemeinde X", "pub.example", _cache=cache)
        assert hit["matches"][0]["url"] == "https://pub.example/a/cyberangriff-gemeinde-x", hit
        n = len(calls)
        miss = fs.news_resolve("Völlig anderes Thema heute", "https://pub.example", _cache=cache)
        assert not miss["matches"] and 'site:pub.example' in miss["note"], miss
        assert len(calls) == n  # one host is read once per call chain
    finally:
        fs.fetch_text, fs._fetch_xml = saved


def test_a_retitled_article_resolves_by_its_publication_time():
    news = ('<urlset xmlns:news="x"><url><loc>https://pub.example/story/klaeranlage-1</loc><news:news>'
            "<news:publication_date>2026-12-03T04:36:57+01:00</news:publication_date>"
            "<news:title>Cyberangriff auf Kläranlage: Büro-IT in der Schweiz zwei Wochen lahmgelegt</news:title>"
            "</news:news></url><url><loc>https://pub.example/story/sport-2</loc><news:news>"
            "<news:publication_date>2026-12-03T04:37:30+01:00</news:publication_date>"
            "<news:title>Eishockey: Davos gewinnt</news:title></news:news></url></urlset>")

    def fetch_text(url, **_kw):
        if url == "https://pub.example/robots.txt":
            return "Sitemap: https://pub.example/news-sitemap.xml\n"
        raise RuntimeError("upstream HTTP 404")

    def fetch_xml(url):
        if url == "https://pub.example/news-sitemap.xml":
            return news
        raise RuntimeError("upstream HTTP 404")

    saved = fs.fetch_text, fs._fetch_xml
    fs.fetch_text, fs._fetch_xml = fetch_text, fetch_xml
    try:
        lead = "Cyberangriff auf Schweizer Kläranlage: Warnung kam wegen einer Datei auf einem Computer"
        miss = fs.news_resolve(lead, "pub.example")
        assert not miss["matches"], ("titles differ: no time, no match", miss)
        hit = fs.news_resolve(lead, "pub.example", published="2026-12-03T03:36:00Z")
        assert [m["url"] for m in hit["matches"]] == ["https://pub.example/story/klaeranlage-1"], hit
        assert hit["matches"][0]["by"] == "publication time", hit
        late = fs.news_resolve(lead, "pub.example", published="Wed, 03 Dec 2026 03:50:00 GMT")
        assert not late["matches"], ("fourteen minutes off is another article", late)
    finally:
        fs.fetch_text, fs._fetch_xml = saved


def test_an_older_lead_resolves_by_its_dated_sitemap_slug():
    # v4.82: 20 Minuten keeps one URL-only sitemap per language and day. A
    # lead older than the two-day news sitemap is found by its slug there
    index = ('<sitemapindex><sitemap><loc>https://pub.example/sitemaps/de/2026-12-04.xml</loc></sitemap>'
             '<sitemap><loc>https://pub.example/sitemaps/de/2026-12-03.xml</loc></sitemap></sitemapindex>')
    day = ('<urlset><url><loc>https://pub.example/story/cyberangriff-auf-gemeinde-nordtal-legt-'
           'verwaltung-lahm-103600001</loc></url><url><loc>https://pub.example/story/davos-gewinnt-'
           '103600002</loc></url></urlset>')
    fetched: list[str] = []

    def fetch_text(url, **_kw):
        if url == "https://pub.example/robots.txt":
            return "Sitemap: https://pub.example/sitemaps/de/news.xml\nSitemap: https://pub.example/sitemaps/de/articles.xml\n"
        raise RuntimeError("upstream HTTP 404")

    def fetch_xml(url):
        fetched.append(url)
        if url == "https://pub.example/sitemaps/de/news.xml":
            return '<urlset xmlns:news="x"></urlset>'
        if url == "https://pub.example/sitemaps/de/articles.xml":
            return index
        if url == "https://pub.example/sitemaps/de/2026-12-03.xml":
            return day
        raise RuntimeError("upstream HTTP 404")

    saved = fs.fetch_text, fs._fetch_xml
    fs.fetch_text, fs._fetch_xml = fetch_text, fetch_xml
    try:
        lead = "Cyberangriff auf Gemeinde Nordtal legt Verwaltung lahm"
        hit = fs.news_resolve(lead, "pub.example", published="Thu, 03 Dec 2026 10:15:00 GMT")
        assert [m["url"] for m in hit["matches"]] == [
            "https://pub.example/story/cyberangriff-auf-gemeinde-nordtal-legt-verwaltung-lahm-103600001"], hit
        assert hit["matches"][0]["by"] == "dated sitemap slug", hit
        assert fetched.count("https://pub.example/sitemaps/de/2026-12-03.xml") >= 1
        assert not fs.news_resolve(lead, "pub.example")["matches"]  # no date, no dated look-up
    finally:
        fs.fetch_text, fs._fetch_xml = saved


def test_news_memory_serves_an_audit_over_its_window():
    # v4.82: an audit leaves out what the intel fires of its own window
    # listed. An intel fire keeps its 48 h memory
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for run, key in (("2026-12-01T0355Z-intel", "a.ch|alpha"), ("2026-12-05T0355Z-intel", "b.ch|beta"),
                         ("2026-11-20T0355Z-intel", "c.ch|gamma")):
            (root / run).mkdir()
            (root / run / fs.NEWS_SEEN).write_text(f"{key}\t\t\n", encoding="utf-8")
        audit = fs.news_seen("2026-12-06T1406Z-audit", 171, work_root=root)
        assert audit == {"a.ch|alpha": "2026-12-01T0355Z-intel", "b.ch|beta": "2026-12-05T0355Z-intel"}, audit
        assert fs.news_seen("2026-12-06T0355Z-intel", work_root=root) == {"b.ch|beta": "2026-12-05T0355Z-intel"}
        assert fs.news_seen("2026-12-06T1406Z-other", 171, work_root=root) == {}


def test_the_news_memory_reaches_the_last_fire_after_a_pause():
    import tempfile
    root, saved = Path(tempfile.mkdtemp()), fs._work_root
    for last in ("2026-12-07T0356Z-intel", "2026-12-05T0355Z-intel"):
        (root / "work" / last).mkdir(parents=True)
        (root / "work" / last / fs.NEWS_SEEN).write_text(f"{last[8:10]}.ch|alpha\t\t\n", encoding="utf-8")
        (root / "runs" / last[:10]).mkdir(parents=True)
        (root / "runs" / last[:10] / f"{last}.md").write_text(
            f'---\nstarted: "{last[:13]}:{last[13:15]}:00Z"\n---\n', encoding="utf-8")
    fs._work_root = lambda: root / "work"
    try:
        assert fs.news_memory("2026-12-08T0355Z-intel") == 48
        hours = fs.news_memory("2026-12-10T0355Z-intel")
        assert hours == 74 and fs.news_seen("2026-12-10T0355Z-intel", hours) == {"07.ch|alpha": "2026-12-07T0356Z-intel"}
    finally:
        fs._work_root = saved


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


def test_an_intel_fire_sees_only_articles_no_fire_of_the_last_48h_listed():
    import tempfile
    work = Path(tempfile.mkdtemp())
    saved = (fs.fetch_text, fs.time.sleep, fs._work_root)
    fs.fetch_text, fs.time.sleep = _stub([]), (lambda _s: None)
    fs._work_root = lambda: work
    try:
        first = fs.news_search("Cyberangriff Gemeinde", langs="de", run_id="2026-12-01T0455Z-intel")
        assert first["count"] == 2 and "hidden_seen" not in first, first
        seen = (work / "2026-12-01T0455Z-intel" / fs.NEWS_SEEN).read_text()
        assert seen.count("\n") == 2 and "nau.ch|" in seen, seen
        # a caller that prints only part of the list records what it printed
        fs.news_search("Cyberangriff Gemeinde", langs="de", run_id="2026-12-01T1455Z-intel", remember=False,
                       show_seen=True)
        assert not (work / "2026-12-01T1455Z-intel").exists()
        # the next day's fire hides both, and says so
        nxt = fs.news_search("Cyberangriff Gemeinde", langs="de", run_id="2026-12-02T0455Z-intel")
        assert nxt["count"] == 0 and nxt["hidden_seen"] == 2, nxt
        assert nxt["hidden_seen_in"] == ["2026-12-01T0455Z-intel"]
        assert "left out" in fs.render_news(nxt) and "an empty result" not in fs.render_news(nxt)
        # a query Google answers with nothing says so, never reads as filtered (2026-12-02 S2)
        empty = {"query": "x", "country": "CH", "days": 1, "count": 0, "items": []}
        assert "an empty result, not a filtered one" in fs.render_news(empty)
        # the same fire re-running its query, --show-seen, an audit and a stale fire see everything
        assert fs.news_search("Cyberangriff Gemeinde", langs="de", run_id="2026-12-02T0455Z-intel")["count"] == 0
        assert fs.news_search("Cyberangriff Gemeinde", langs="de", run_id="2026-12-01T0455Z-intel")["count"] == 2
        assert fs.news_search("Cyberangriff Gemeinde", langs="de", run_id="2026-12-02T0455Z-intel",
                              show_seen=True)["count"] == 2
        assert fs.news_search("Cyberangriff Gemeinde", langs="de", run_id="2026-12-06T1400Z-audit")["count"] == 2
        assert fs.news_search("Cyberangriff Gemeinde", langs="de", run_id="2026-12-04T0600Z-intel")["count"] == 2
    finally:
        fs.fetch_text, fs.time.sleep, fs._work_root = saved


def test_resolution_never_outlives_its_budget():
    import time
    saved = fs.news_resolve

    def fake(title, site, _cache=None, published=None):
        if "slow" in site:
            time.sleep(5)
        return {"matches": [{"url": f"{site}/article"}]}

    fs.news_resolve = fake
    items = [{"title": "a", "publisher_site": "https://fast.example"},
             {"title": "b", "publisher_site": "https://slow.example"}]
    try:
        t0 = time.monotonic()
        fs.resolve_items(items, budget_s=0.5)
        took = time.monotonic() - t0
    finally:
        fs.news_resolve = saved
    assert took < 2, took
    assert items[0].get("url") == "https://fast.example/article" and "url" not in items[1], items


def test_a_lead_missing_from_a_full_news_sitemap_is_marked_redated():
    # 2026-12-06: heise pieces from May showed as 2026-12-05 in Google News
    from datetime import datetime, timedelta, timezone
    from email.utils import format_datetime
    now = datetime(2026, 12, 6, 4, 0, tzinfo=timezone.utc)
    fresh = format_datetime(now - timedelta(hours=10))
    old = format_datetime(now - timedelta(days=4))
    miss = {"matches": [], "sitemap_articles": 120}
    assert fs._likely_redated({"published": fresh}, miss, now)
    assert not fs._likely_redated({"published": old}, miss, now), "an old date is no re-dating"
    assert not fs._likely_redated({"published": fresh}, dict(miss, sitemap_articles=12), now)
    assert not fs._likely_redated({"published": fresh}, {"matches": [{"url": "u"}]}, now)
    assert not fs._likely_redated({"published": "not a date"}, miss, now)
    # with the sitemaps' span known, the span decides, not the fixed 36 h
    spanned = dict(miss, sitemap_since="2026-12-04T07:31:37Z")
    assert fs._likely_redated({"published": format_datetime(now - timedelta(hours=40))}, spanned, now)
    assert not fs._likely_redated({"published": format_datetime(now - timedelta(hours=50))}, spanned, now)
    # 2026-12-07: a lead minutes old, or newer than the sitemaps' newest article,
    # is not yet in them (SRF and bluewin on LG Energy Solution)
    assert not fs._likely_redated({"published": format_datetime(now - timedelta(minutes=8))}, miss, now)
    assert not fs._likely_redated({"published": format_datetime(now - timedelta(hours=2))}, spanned, now)
    trailing = dict(spanned, sitemap_until=(now - timedelta(hours=6)).strftime("%Y-%m-%dT%H:%M:%SZ"))
    assert not fs._likely_redated({"published": format_datetime(now - timedelta(hours=4))}, trailing, now)
    assert fs._likely_redated({"published": format_datetime(now - timedelta(hours=8))}, trailing, now)
    line = fs.render_news({"query": "SAP", "country": "DE", "days": 2, "count": 1, "items": [
        {"title": "SAP patch", "publisher": "heise", "publisher_site": "https://www.heise.de",
         "published": fresh, "lang": "de", "redated": 120}]})
    assert "not among the 120 articles of the publisher's news sitemaps" in line, line
    assert fs.redated_note({"title": "x"}) == ""


def test_a_search_with_run_marks_covered_stories():
    # v4.72: the planner's covered-story marks on the agent's own searches
    import types
    calls = []
    fake = types.ModuleType("coverage_lookup")
    fake.title_matcher = lambda run_id: (calls.append(run_id) or
                                         (lambda title, link="": [("infomaniak", "2026-12-05/infomaniak")]
                                          if "Infomaniak" in title else []))
    saved = sys.modules.get("coverage_lookup")
    sys.modules["coverage_lookup"] = fake
    try:
        items = [{"title": "Infomaniak: Backups gestohlen"}, {"title": "Gemeinde X meldet Cyberangriff"}]
        fs.mark_covered(items, None)
        assert calls == [] and "covered" not in items[0], "no run, no marks"
        fs.mark_covered(items, "2026-12-06T0355Z-intel")
        assert items[0]["covered"] == ["infomaniak → 2026-12-05/infomaniak"] and "covered" not in items[1], items
        text = fs.render_news({"query": "Cyberangriff", "country": "CH", "days": 2, "count": 2, "items": [
            dict(items[0], publisher="Nau", publisher_site="https://www.nau.ch", lang="de",
                 published="Sat, 05 Dec 2026 09:30:00 GMT"), items[1]]})
        assert "Backups gestohlen [covered? infomaniak → 2026-12-05/infomaniak]" in text, text
        assert "triage a false match as new" in text, text
        fake.title_matcher = lambda run_id: 1 / 0
        fs.mark_covered([{"title": "x"}], "r")  # a broken matcher never fails the search
    finally:
        if saved is None:
            sys.modules.pop("coverage_lookup", None)
        else:
            sys.modules["coverage_lookup"] = saved


def test_a_busy_edition_never_takes_the_whole_list():
    # v4.135: 25 recent Italian-edition items from Italy and 5 older Swiss items
    # in the German edition, one Swiss item in the Italian edition
    def item(i, lang, host, day):
        return {"title": f"t{lang}{i}", "publisher": host, "publisher_site": f"https://www.{host}",
                "published": f"{day:02d} Dec 2026 10:{i:02d}:00 GMT", "lang": lang}
    items = [item(i, "it", "ansa.it", 13) for i in range(25)]
    items += [item(i, "de", "nau.ch", 10) for i in range(5)]
    items.append(item(0, "it", "tio.ch", 9))
    out = fs._news_cut(items, 20, "CH")
    assert len(out) == 20, len(out)
    assert sum(it["lang"] == "de" for it in out) == 5, out           # the quiet edition keeps all it has
    assert any(it["publisher_site"].endswith("tio.ch") for it in out)  # home press first in its share
    dates = [fs._parse_feed_date(it["published"]) for it in out]
    assert dates == sorted(dates, reverse=True), "printed newest first"
    few = items[:3]
    assert fs._news_cut(few, 20, "CH") == fs._newest_first(few, 20)
    assert fs._news_cut([item(0, "en", "bbc.co.uk", 9), item(1, "en", "x.com", 13)], 1, "GB")[0][
        "publisher"] == "bbc.co.uk"


def test_an_unquoted_phrase_in_an_or_list_is_explained():
    note = fs.or_phrase_note("Cyberangriff OR Datenleck OR attacco informatico")
    assert "'informatico' after the last OR" in note and '("attacco informatico")' in note, note
    assert "inside the OR list" in fs.or_phrase_note("cyberattaque OR fuite de données OR piratage")
    assert "before the first OR" in fs.or_phrase_note("Kanton Cyberangriff OR Hackerangriff")
    assert fs.or_phrase_note('"attacco informatico" OR ransomware') == ""
    assert fs.or_phrase_note("Cyberangriff Gemeinde") == ""
    text = fs.render_news({"query": "a OR b c", "country": "CH", "days": 3, "count": 0, "items": [],
                           "query_note": fs.or_phrase_note("a OR b c")}, "de")
    assert "'c' after the last OR" in text, text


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

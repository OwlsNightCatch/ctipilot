#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/plan_sweep.py`.

    python3 tools/test_plan_sweep.py

Since v4.26 a feed the probe reports as quiet costs no agent turn, so a
wrong `quiet` verdict is a blind spot. Pins: the domain allocation order,
and every probe state (failed, quiet, undated, new, all-cited, stale), with
the window and clock-skew bounds that decide what counts as new.
"""
from __future__ import annotations

import importlib.util
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("plan_sweep_under_test", _HERE / "plan_sweep.py")
ps = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ps)

NOW = datetime(2026, 12, 2, 4, 0, tzinfo=timezone.utc)


def _feed(*items):
    return {"items": [{"title": t, "link": l, "published": p} for t, l, p in items], "method": "direct"}


def test_domain_allocation_order():
    assert ps.domain_of(["vulns", "news"]) == "S1"
    assert ps.domain_of(["vendor-psirt"]) == "S1"
    assert ps.domain_of(["vulns", "breaches"]) == "S4", "breaches outranks vulns"
    assert ps.domain_of(["ransomware", "gov"]) == "S4"
    assert ps.domain_of(["ch-eu"]) == "S2"
    assert ps.domain_of(["research"]) == "S3"
    assert ps.domain_of(None) == "S3"


def test_parse_date_forms():
    assert ps._parse_date("Tue, 01 Dec 2026 10:00:00 GMT") == datetime(2026, 12, 1, 10, 0, tzinfo=timezone.utc)
    assert ps._parse_date("2026-12-01T10:00:00Z") == datetime(2026, 12, 1, 10, 0, tzinfo=timezone.utc)
    assert ps._parse_date("2026-12-01T10:00:00").tzinfo is not None, "naive dates are read as UTC"
    assert ps._parse_date("") is None and ps._parse_date("not a date") is None


def test_failed_and_empty_feeds():
    assert ps.assess({}, 24, NOW, {}, {"error": "timeout"})["state"] == "failed"
    assert ps.assess({}, 24, NOW, {}, {"items": []})["state"] == "quiet"


def test_undated_feed_is_quiet_only_once_an_earlier_fire_saw_its_newest_item():
    r = ps.assess({}, 24, NOW, {}, _feed(("A", "https://x.example/a", "")))
    assert r["state"] == "undated" and r["items"][0]["link"] == "https://x.example/a", r
    text = ps.render_slice("S2", [{"id": "europol", "probe": r, "slice_reason": "new"}], 24)
    assert "not known to be in the window" in text and "unseen in-window" not in text, text
    feed = _feed(("A", "https://x.example/a", ""), ("B", "https://x.example/b", ""), ("C", "https://x.example/c", ""))
    r = ps.assess({}, 24, NOW, {}, feed, {"x.example/b": "2026-12-01T0355Z-intel"})
    assert r["state"] == "undated" and [i["link"] for i in r["items"]] == \
        ["https://x.example/a", "https://x.example/b"], r
    assert r["items"][1]["triaged_in"] == "2026-12-01T0355Z-intel", r
    r = ps.assess({}, 24, NOW, {"x.example/a": "2026-12-01/e"}, feed)
    assert r["state"] == "quiet", r


def test_drupal_display_dates_parse():
    assert ps._parse_date("2 December 2026 - 22:00") == datetime(2026, 12, 2, 22, 0, tzinfo=timezone.utc)
    assert ps._parse_date("December 2, 2026") == datetime(2026, 12, 2, tzinfo=timezone.utc)
    assert ps._parse_date("not a date") is None


def test_new_item_in_window_and_cited_marking():
    cited = {"x.example/old": "2026-11-30/old-entry"}
    r = ps.assess({}, 24, NOW, cited, _feed(
        ("Fresh", "https://x.example/fresh", "2026-12-01T20:00:00Z"),
        ("Covered", "https://www.x.example/old/", "2026-12-01T21:00:00Z"),
        ("Too old", "https://x.example/older", "2026-11-20T10:00:00Z")))
    assert r["state"] == "new", r
    titles = {i["title"]: i for i in r["items"]}
    assert set(titles) == {"Fresh", "Covered"}, titles
    assert titles["Covered"]["seen_in"] == "2026-11-30/old-entry"
    assert "seen_in" not in titles["Fresh"]


def test_all_cited_is_quiet_with_items():
    cited = {"x.example/a": "2026-12-01/a"}
    r = ps.assess({}, 24, NOW, cited, _feed(("A", "https://x.example/a", "2026-12-01T20:00:00Z")))
    assert r["state"] == "quiet" and "already cited" in r["note"] and r["items"], r


def test_far_future_item_is_not_new():
    r = ps.assess({}, 24, NOW, {}, _feed(("Skewed", "https://x.example/s", "2026-12-03T04:00:00Z")))
    assert r["state"] == "quiet", r


def test_date_only_item_counts_for_the_whole_day():
    # The window opens at 2026-12-01T04:00Z: a release dated only 2026-12-01
    # is in it, one dated 2026-11-30 is not, and today's date is never "future".
    r = ps.assess({}, 24, NOW, {}, _feed(("Federal release", "https://x.example/fr", "2026-12-01"),
                                          ("Older release", "https://x.example/old", "2026-11-30"),
                                          ("Today", "https://x.example/today", "2026-12-02")))
    assert r["state"] == "new", r
    got = {i["title"]: i["published"] for i in r["items"]}
    assert got == {"Federal release": "2026-12-01", "Today": "2026-12-02"}, got
    r = ps.assess({}, 24, NOW, {}, _feed(("Midnight stamp", "https://x.example/m", "Tue, 01 Dec 2026 00:00:00 GMT")))
    assert r["state"] == "new" and r["items"][0]["published"] == "2026-12-01", r
    r = ps.assess({}, 24, NOW, {}, _feed(("Timed", "https://x.example/t", "Tue, 01 Dec 2026 03:59:00 GMT")))
    assert r["state"] == "quiet", "a real time before the window stays out"


def test_items_an_earlier_fire_triaged_are_remembered():
    import json as _json
    import shutil as _sh
    import tempfile as _tf
    root = Path(_tf.mkdtemp())
    try:
        old = root / "2026-12-01T2000Z-intel"
        old.mkdir()
        recs = [{"id": "r1", "probe": {"state": "new", "items": [
                    {"title": "A", "link": "https://x.example/a"},
                    {"title": "C", "link": "https://x.example/c", "seen_in": "2026-12-01/c"}]}},
                {"id": "r2", "probe": {"state": "new", "items": [{"title": "B", "link": "https://x.example/b"}]}}]
        (old / "slice.S1.json").write_text(_json.dumps(recs), encoding="utf-8")
        (old / "findings.S1.yaml").write_text(
            "domain: S1\nsource_ledger:\n  - { id: r1, attempted: true }\n"
            "  - { id: r2, attempted: false, note: stalled }\n", encoding="utf-8")
        too_old = root / "2026-11-28T2000Z-intel"
        too_old.mkdir()
        (too_old / "slice.S1.json").write_text(_json.dumps(
            [{"id": "r3", "probe": {"items": [{"title": "D", "link": "https://x.example/d"}]}}]), encoding="utf-8")
        (too_old / "findings.S1.yaml").write_text("source_ledger:\n  - { id: r3, attempted: true }\n",
                                                  encoding="utf-8")
        tri = ps.triaged_links("2026-12-02T0400Z-intel", NOW, work_root=root)
        assert tri == {"x.example/a": "2026-12-01T2000Z-intel"}, tri
        r = ps.assess({}, 24, NOW, {}, _feed(("A", "https://www.x.example/a/", "2026-12-01T20:00:00Z")), tri)
        assert r["state"] == "quiet" and r["items"][0]["triaged_in"] == "2026-12-01T2000Z-intel", r
        r = ps.assess({}, 24, NOW, {}, _feed(("A", "https://x.example/a", "2026-12-01T20:00:00Z"),
                                             ("B", "https://x.example/b", "2026-12-01T21:00:00Z")), tri)
        assert r["state"] == "new", r
        text = ps.render_slice("S1", [{"id": "r1", "probe": r}], 24)
        assert "1 unseen in-window item(s), 1 triaged and dropped by an earlier fire" in text, text
        assert "x.example/b" in text and "x.example/a>" not in text, text
    finally:
        _sh.rmtree(root)


def test_a_release_day_points_msrc_at_its_triage():
    # v4.115: a Patch Tuesday's rows go past the twelve the slice shows
    feed = _feed(*[(f"CVE-2026-{n} Windows X Vulnerability", f"https://msrc.microsoft.com/update-guide/"
                    f"vulnerability/CVE-2026-{n}", "2026-12-01T16:00:00Z") for n in range(20)])
    assert ps.assess({}, 24, NOW, {}, feed).get("reaches_back_to") == "2026-12-01T16:00Z"
    # the recipe read its whole seven days: not a short feed
    r = {**ps.assess({}, 24, NOW, {}, {**feed, "complete_since": "2026-11-25T04:00:00Z"}), "feed": "msrc recent 60"}
    assert "reaches_back_to" not in r, r
    text = ps.render_slice("S1", [{"id": "msrc-update-guide", "probe": r}], 24)
    assert "8 more in the probe, ranked below these: `python3 tools/fetch_source.py --run <run-id> msrc triage 2026-Dec`" \
        in text, text
    assert "--items msrc-update-guide`" not in text, text
    other = ps.render_slice("S1", [{"id": "r1", "probe": {**r, "feed": "https://x.example/rss"}}], 24)
    assert "8 more: `python3 tools/plan_sweep.py <run-id> --items r1`" in other, other
    assert ps._release_tag("2026-12") == "2026-Dec" and ps._release_tag("") == "<YYYY-Mon>"


def test_an_oracle_advisory_points_at_its_triage():
    feed = _feed(("Oracle Critical Security Patch Update Advisory - December 2026",
                  "https://www.oracle.com/security-alerts/cspudec2026.html", "2026-12-01T20:00:00Z"),
                 ("Security Alert CVE-2026-1", "https://www.oracle.com/security-alerts/alert-cve-2026-1.html",
                  "2026-12-01T21:00:00Z"))
    r = ps.assess({}, 24, NOW, {}, feed)
    text = ps.render_slice("S1", [{"id": "oracle-cpu", "probe": r}], 24)
    assert ("    `python3 tools/fetch_source.py --run <run-id> oracle triage "
            "https://www.oracle.com/security-alerts/cspudec2026.html` prints") in text, text
    assert "oracle triage https://www.oracle.com/security-alerts/alert-cve" not in text, text


def test_a_failed_model_or_search_says_so():
    def broken(*a, **k):
        raise RuntimeError("HTTP 503")
    doc = ps.threat_watch("r", NOW, 24, names=["ARTEX"], search=broken)
    assert "HTTP 503" in doc.get("error", "") and doc["names"] == ["ARTEX"], doc
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ps.print_plan({"run_id": "r", "window_hours": 24, "probed": 0, "probes": {}, "plan": {},
                       "press": {"items": 12}, "threat_watch": {"error": doc["error"], "names": []},
                       "threat_model": {"error": "ValueError: x"}, "scope_marks": 0})
    assert "press sweep: 12 headline(s) (end of slice.S4.md) · active-threat watch failed: RuntimeError: HTTP 503" \
        in buf.getvalue(), buf.getvalue()
    assert "threat model failed: ValueError: x" in buf.getvalue(), buf.getvalue()


def test_each_slice_opens_with_its_own_mission():
    for d, words in (("S1", "in-the-wild exploitation"), ("S2", "home-region"),
                     ("S3", "primary technical research"), ("S4", "disclosed incidents")):
        text = ps.render_slice(d, [], 24)
        assert text.startswith(f"# Your mission ({d})") and words in text, (d, text[:200])
        others = {"S1", "S2", "S3", "S4"} - {d}
        assert not any(f"## {o}:" in text for o in others), (d, text[:400])
    assert "Evidence quotes are required" in ps.mission("S5")
    assert ps.mission("S9") == "" and ps.render_slice("S9", [], 24).startswith("# Slice S9")
    import tempfile as _tf
    with _tf.TemporaryDirectory() as tmp:
        assert ps.mission("S1", Path(tmp) / "missing.md") == ""


def test_a_failed_probe_names_its_cause_and_the_reader_that_works():
    err = ps._probe_error(
        "fetch_source: proxy credential note (not a failure; the fetch continues)\n"
        "fetch_source: feed unreadable for https://x.example/feed/: direct=(upstream HTTP 403 for "
        "https://x.example/feed/); jina returned no items", ["feed", "https://x.example/feed/", "30"])
    assert err == "feed unreadable: direct=(upstream HTTP 403); jina returned no items", err
    rec = {"id": "x", "publisher": "X", "url": "https://x.example/", "probe": {"state": "failed", "error": err}}
    text = ps.render_slice("S3", [rec], 24)
    assert "probe: failed — feed unreadable: direct=(upstream HTTP 403)" in text and "`WebFetch`" in text, text
    rec["probe"]["error"] = "timeout after 45s"
    assert "`WebFetch`" not in ps.render_slice("S3", [rec], 24)
    rec["probe"]["error"] = "feed unreadable: direct=(The read operation timed out); jina returned no items"
    assert "`WebFetch`" in ps.render_slice("S3", [rec], 24)
    # a record already pinned to WebFetch goes there first, with no walled extract call
    rec["fetch_method"] = "webfetch"
    text = ps.render_slice("S3", [rec], 24)
    assert "read the listing with `WebFetch` (the record's fetch method" in text and "extract <url>` once" not in text


def test_a_listing_recipe_names_the_command_the_probe_ran():
    rec = {"id": "msrc-update-guide", "publisher": "MSRC", "url": "https://msrc.example/", "recipe": "msrc recent 10",
           "probe": {"state": "new", "feed": "msrc recent 60",
                     "items": [{"title": "CVE-1 X [exploited]", "link": "https://msrc.example/x",
                                "published": "2026-12-02T01:00Z"}]}}
    assert "probed as `msrc recent 60 --feed`" in ps.render_slice("S1", [rec], 24)
    rec["probe"]["feed"] = "ghsa 100 --feed"   # v4.122: never "--feed --feed"
    assert "probed as `ghsa 100 --feed`:" in ps.render_slice("S1", [rec], 24)
    rec["probe"]["feed"] = "msrc recent 10 --feed"
    assert "probed as" not in ps.render_slice("S1", [rec], 24)
    rec["probe"]["feed"] = "https://x.example/feed/"
    assert "probed as" not in ps.render_slice("S1", [rec], 24)


def test_stale_feed():
    r = ps.assess({}, 24, NOW, {}, _feed(("Ancient", "https://x.example/z", "2026-08-01T00:00:00Z")))
    assert r["state"] == "stale-feed" and r["newest"] == "2026-08-01", r
    # a low-cadence publisher's own limit holds: quiet, not stale
    r = ps.assess({"max_staleness_days": 260}, 24, NOW, {},
                  _feed(("Ancient", "https://x.example/z", "2026-08-01T00:00:00Z")))
    assert r["state"] == "quiet", r


def test_lookback_widens_the_window():
    feed = _feed(("Two days", "https://x.example/2d", "2026-11-30T06:00:00Z"))
    assert ps.assess({}, 24, NOW, {}, feed)["state"] == "quiet"
    assert ps.assess({}, 72, NOW, {}, feed)["state"] == "new"


def test_feedless_record_is_probed_through_its_sitemap():
    rec = {"id": "x", "health_cmd": ["sitemap", "https://x.example/sitemap.xml", "--prefix",
                                     "https://x.example/blog/"]}
    n = str(ps.PROBE_ITEMS)
    assert ps._probe_argv(rec) == ["sitemap", "https://x.example/sitemap.xml", str(ps.SITEMAP_PROBE_ITEMS),
                                   "--prefix", "https://x.example/blog/"], ps._probe_argv(rec)
    assert ps._probe_argv({"id": "y", "rss_url": "https://y.example/feed"}) == \
        ["feed", "https://y.example/feed", n]
    assert ps._probe_argv({"id": "z", "url": "https://z.example/blog"}) is None
    # a record the container is walled out of never probes through the metered reader
    assert ps._probe_argv({"id": "w", "fetch_method": "webfetch", "rss_url": "https://w.example/feed/"}) == \
        ["feed", "https://w.example/feed/", n, "--no-jina"]
    # v4.54: a parsed listing recipe with feed-shaped --json is probed like a feed
    assert ps._probe_argv({"id": "adobe-psirt", "health_cmd": ["adobe", "20"]}) == ["adobe", n, "--feed"]
    # v4.64: Broadcom's listing API through the record's own count
    assert ps._probe_argv({"id": "broadcom-vmware-security-advisories",
                           "health_cmd": ["broadcom", "20", "--feed"]}) == ["broadcom", "20", "--feed"]
    # the ICO's listing API, through the record's own page count
    assert ps._probe_argv({"id": "ico-uk", "health_cmd": ["ico", "1", "--feed"]}) == ["ico", "1", "--feed"]
    # v4.64: a directory listing of advisory files, only through a health_cmd naming its URL
    di = ["dirindex", "https://shibboleth.net/community/advisories/", "12", "--peek", "6", "--feed"]
    assert ps._probe_argv({"id": "shibboleth-sp-advisories", "health_cmd": di}) == di
    assert ps._probe_argv({"id": "x", "health_cmd": ["dirindex", "https://x.example/d/"]}) is None
    # v4.56: a listing that reads the whole span itself wins over the record's raw feed
    bsi = {"id": "bsi-de", "fetch_method": "rss", "url": "https://wid.cert-bund.de/content/public/securityAdvisory/rss",
           "health_cmd": ["bsi-rss", "--hours", "48", "--feed"]}
    assert ps._probe_argv(bsi) == ["bsi-rss", "--hours", "48", "--feed"], ps._probe_argv(bsi)
    assert ps._probe_argv({k: v for k, v in bsi.items() if k != "health_cmd"})[0] == "feed"
    assert ps._probe_argv({"id": "ncsc-ch-security-hub", "health_cmd": ["ncsc-csh", "recent", "1", "--json"]}) == \
        ["ncsc-csh", "recent", n, "--feed"]
    # v4.64: MSRC's own CVEs and 8-K filings, ransomware.live only with its country named
    assert ps._probe_argv({"id": "msrc", "health_cmd": ["msrc", "recent", "10"]}) == ["msrc", "recent", n, "--feed"]
    assert ps._probe_argv({"id": "edgar", "health_cmd": ["sec-edgar", "8k"]}) == ["sec-edgar", "8k", "--feed"]
    rl = ["ransomware-live", "claims", "--country", "CH", "--count", "60", "--feed"]
    assert ps._probe_argv({"id": "rl", "health_cmd": rl}) == rl
    assert ps._probe_argv({"id": "rl", "health_cmd": ["ransomware-live", "claims", "--count", "5"]}) is None
    # v4.64: a feedless PSIRT through its EUVD records, only with the vendor named
    ev = ["enisa-euvd", "vendor", "VMware", "Broadcom", "--days", "7", "--feed"]
    assert ps._probe_argv({"id": "vmware", "health_cmd": ev}) == ev
    assert ps._probe_argv({"id": "euvd", "health_cmd": ["enisa-euvd", "window", "--hours", "24"]}) is None
    # a recipe's own span widens to the lookback (the audit's 170 h), never narrows
    assert ps._span_argv(ev, 170) == ["enisa-euvd", "vendor", "VMware", "Broadcom", "--days", "8", "--feed"]
    assert ps._span_argv(ev, 24) == ev
    assert ps._span_argv(["bsi-rss", "--hours", "48", "--feed"], 170)[2] == "171"
    assert ps._span_argv(["feed", "https://x.example/feed", "60"], 500) == ["feed", "https://x.example/feed", "60"]
    # an EUVD vendor advisory whose every CVE is covered or dropped folds, unless exploited
    known = {"CVE-2026-1": ("seen", "cves_seen"), "CVE-2026-2": ("triaged", "2026-12-01T2049Z-intel")}
    adv = {"items": [
        {"title": "V: P · 1 CVE(s)", "link": "https://v.example/a1", "published": "2026-12-02T01:00:00Z",
         "cves": ["CVE-2026-1"], "exploited": False},
        {"title": "V: P · 2 CVE(s)", "link": "https://v.example/a2", "published": "2026-12-02T02:00:00Z",
         "cves": ["CVE-2026-1", "CVE-2026-2"], "exploited": False},
        {"title": "V: P · 1 CVE(s)", "link": "https://v.example/a3", "published": "2026-12-02T03:00:00Z",
         "cves": ["CVE-2026-2"], "exploited": True},
        {"title": "V: P · 2 CVE(s)", "link": "https://v.example/a4", "published": "2026-12-02T03:30:00Z",
         "cves": ["CVE-2026-1", "CVE-2026-9"], "exploited": False}]}
    r = ps.assess({}, 24, NOW, {}, adv, known=known)
    marks = {i["link"][-2:]: (i.get("seen_in"), i.get("triaged_in")) for i in r["items"]}
    assert marks == {"a1": ("cves_seen", None), "a2": (None, "2026-12-01T2049Z-intel"),
                     "a3": (None, None), "a4": (None, None)}, marks
    assert r["state"] == "new", r
    # sitemap items are feed-shaped, so the window rule and the quiet verdict apply unchanged
    feed = _feed(("old post", "https://x.example/blog/old", "2026-11-20T08:00:00.521Z"))
    assert ps.assess(rec, 48, NOW, {}, feed)["state"] == "quiet"


def test_a_feed_that_stops_inside_the_lookback_is_never_quiet():
    # NOW is 2026-12-02T04:00Z: both items sit inside a 24 h lookback, so the
    # feed cannot show what the source published before 2026-12-01T22:00Z.
    feed = _feed(("A", "https://x.example/a", "2026-12-02T03:00:00Z"),
                 ("B", "https://x.example/b", "2026-12-01T22:00:00Z"))
    cited = {ps._norm_url("https://x.example/a"): "e1", ps._norm_url("https://x.example/b"): "e2"}
    r = ps.assess({}, 24, NOW, cited, feed)
    assert r["state"] == "partial" and r["reaches_back_to"] == "2026-12-01T22:00Z", r
    r = ps.assess({}, 24, NOW, {}, feed)
    assert r["state"] == "new" and r["reaches_back_to"] == "2026-12-01T22:00Z", r
    text = ps.render_slice("S1", [{"id": "x", "probe": r, "slice_reason": "new"}], 24)
    assert "reaches back only to 2026-12-01T22:00Z" in text, text
    # a feed reaching past the lookback start is complete: quiet stays quiet
    deep = _feed(("A", "https://x.example/a", "2026-12-02T03:00:00Z"),
                 ("Old", "https://x.example/o", "2026-11-25T03:00:00Z"))
    r = ps.assess({}, 24, NOW, {ps._norm_url("https://x.example/a"): "e1"}, deep)
    assert r["state"] == "quiet" and "reaches_back_to" not in r, r
    # a recipe that read its whole span says so (BSI's filtered backfill, EUVD
    # by day): its quiet stretch is no short feed, unless the span ends late
    r = ps.assess({}, 24, NOW, cited, {**feed, "complete_since": "2026-12-01T03:00:00Z"})
    assert r["state"] == "quiet" and "reaches_back_to" not in r, r
    r = ps.assess({}, 24, NOW, cited, {**feed, "complete_since": "2026-12-01T12:00:00Z"})
    assert r["state"] == "partial", r


def test_a_site_wide_resave_is_flagged_not_listed():
    resaved = _feed(*[(f"2022 post {i}", f"https://kela.example/blog/2022-post-{i}", f"2026-12-02T01:0{i}:00Z")
                      for i in range(9)], ("Old", "https://kela.example/blog/o", "2026-11-20T03:00:00Z"))
    r = ps.bulk_rewrite(ps.assess({}, 24, NOW, {}, resaved))
    assert r["state"] == "new" and r["bulk_rewrite"] == {"date": "2026-12-02", "count": 9}, r
    text = ps.render_slice("S3", [{"id": "kela", "probe": r, "slice_reason": "new"}], 24)
    assert "site-wide re-save" in text and text.count("2022 post") == ps.BULK_SHOWN, text
    # a few posts on one day is an ordinary busy day
    busy = _feed(*[(f"post {i}", f"https://x.example/blog/p{i}", f"2026-12-02T01:0{i}:00Z") for i in range(4)],
                 ("Old", "https://x.example/blog/o", "2026-11-20T03:00:00Z"))
    assert "bulk_rewrite" not in ps.bulk_rewrite(ps.assess({}, 24, NOW, {}, busy))
    # pages an earlier fire's probe listed are old posts re-saved, not new ones
    links = {ps._norm_url(f"https://kela.example/blog/2022-post-{i}") for i in range(9)}
    r = ps.bulk_rewrite(ps.assess({}, 24, NOW, {}, resaved), links)
    assert r["state"] == "quiet" and r["bulk_rewrite"]["relisted"] == 9 and "items" not in r, r
    r = ps.bulk_rewrite(ps.assess({}, 24, NOW, {}, resaved), set(list(links)[:5]))
    assert r["state"] == "new" and len(r["items"]) == 4 and "5 listed by an earlier fire" in r["note"], r
    # v4.122: nine new news posts on one day are a busy newsroom, not a re-save
    news = _feed(*[(f"story {i}", f"https://news.example/news/story-{i}", f"2026-12-02T01:0{i}:00Z")
                   for i in range(9)], ("Old", "https://news.example/news/o", "2026-11-20T03:00:00Z"))
    assert "bulk_rewrite" not in ps.bulk_rewrite(ps.assess({}, 24, NOW, {}, news))
    assert "bulk_rewrite" not in ps.bulk_rewrite(ps.assess({}, 24, NOW, {}, news), {"https://news.example/news/o"})


def test_a_failed_planner_sweep_says_so_in_its_slice():
    # v4.122: the 2026-12-10 S3 slice carried no threat watch and no word why
    err = {"error": "RuntimeError: HTTP 503"}
    text = ps.failed_sweeps("S3", "2026-12-10T0355Z-intel", threats=err)
    assert text.startswith("## Active-threat press watch: not read\nThe planner's run failed (RuntimeError: HTTP 503)"), text
    assert ps.failed_sweeps("S4", "r", threats=err) == ""
    assert "revision_watch.py check r --now" in ps.failed_sweeps("S1", "r", watch=err)
    assert ps.failed_sweeps("S3", "r", threats={"items": []}) == ""


def test_a_page_an_earlier_fire_listed_is_marked_as_a_moved_lastmod():
    # 2026-12-07 03:55Z: air-security re-saved five old pages on one lastmod
    # (one of them already cited), gambit added one post and re-dated an old one
    air = _feed(*[(s, f"https://air.example/blog-posts/{s}", "2026-12-02T01:02:00Z")
                  for s in ("mcpjacking", "office-party", "plugin4shell", "repojacking", "skilljacking")])
    air_known = {ps._url_key(f"https://air.example/blog-posts/{s}")
                 for s in ("mcpjacking", "office-party", "plugin4shell", "repojacking", "skilljacking")}
    cited = {ps._norm_url("https://air.example/blog-posts/plugin4shell"): "2026-09-22/plugin4shell"}
    r = ps.mark_relisted(ps.bulk_rewrite(ps.assess({}, 24, NOW, cited, air), air_known), air_known)
    assert r["state"] == "quiet" and r["relisted"] == 4 and "items" not in r and "re-save" in r["note"], r
    gambit = _feed(("ai across the intrusion lifecycle", "https://gb.example/blog-posts/ai-across", "2026-12-02T01:55:00Z"),
                   ("ai cyberattacks autonomous agents", "https://gb.example/blog-posts/ai-agents", "2026-12-02T01:29:00Z"))
    known = {ps._url_key("https://gb.example/blog-posts/ai-across")}
    r = ps.mark_relisted(ps.assess({}, 24, NOW, {}, gambit), known)
    assert r["state"] == "new" and [i.get("relisted") for i in r["items"]] == [None, True], r
    assert "note" not in r, r
    text = ps.render_slice("S3", [{"id": "gambit", "probe": r}], 24)
    assert text.count("[listed before: its lastmod moved") == 1 and "ai-agents> [" not in text, text
    # a single old page whose lastmod moved stays (a revision can matter), with a note
    one = ps.mark_relisted(ps.assess({}, 24, NOW, {}, _feed(gambit_item := (
        "ai across the intrusion lifecycle", "https://gb.example/blog-posts/ai-across", "2026-12-02T01:55:00Z"))),
        known)
    assert one["state"] == "new" and one["items"][0]["relisted"] and "revision" in one["note"], (gambit_item, one)
    # nothing known: the row is unchanged
    assert ps.mark_relisted(ps.assess({}, 24, NOW, {}, gambit), set()) == ps.assess({}, 24, NOW, {}, gambit)


def test_listed_links_remember_every_probed_item_for_a_week():
    import json as _json
    import shutil as _sh
    import tempfile as _tf
    root = Path(_tf.mkdtemp())
    try:
        for name, link in (("2026-12-01T0355Z-intel", "https://kela.example/blog/a"),
                           ("2026-11-20T0355Z-intel", "https://kela.example/blog/old")):
            (root / name).mkdir()
            (root / name / "probe.json").write_text(_json.dumps(
                {"probes": {"kela": {"state": "new", "items": [{"link": link}]}}}), encoding="utf-8")
        got = ps.listed_links("2026-12-02T0355Z-intel", NOW, work_root=root)
        assert got == {"kela": {ps._norm_url("https://kela.example/blog/a")}}, got
        # v4.62: every page of a sitemap an earlier fire read, out of its window too
        old = [f"https://kela.example/blog/2022-post-{i}" for i in range(9)]
        (root / "2026-12-01T0355Z-intel" / "sitemap-known.json").write_text(
            _json.dumps({"kela": [ps._url_key(u) for u in old]}), encoding="utf-8")
        got = ps.listed_links("2026-12-02T0355Z-intel", NOW, work_root=root)
        assert {ps._url_key(u) for u in old} <= got["kela"], got
        resaved = _feed(*[(f"2022 post {i}", u, f"2026-12-02T01:0{i}:00Z") for i, u in enumerate(old)],
                        ("Fresh", "https://kela.example/blog/fresh", "2026-12-02T01:30:00Z"))
        r = ps.bulk_rewrite(ps.assess({}, 24, NOW, {}, resaved), got["kela"])
        assert r["state"] == "new" and [i["title"] for i in r["items"]] == ["Fresh"], r
        assert r["bulk_rewrite"]["relisted"] == 9, r
        # v4.63: the packed form reads the same, a v4.62 twelve-digit list included
        import hashlib as _h
        legacy = [_h.sha1(ps._norm_url(u).encode()).hexdigest()[:12] for u in old]
        packed = ps.pack_known({"kela": [ps._url_key(u) for u in old], "kela-2": [ps._url_key(u) for u in old],
                                "other": [ps._url_key(old[0])]},
                               {"kela": "https://kela.example/sm.xml", "kela-2": "https://kela.example/sm.xml",
                                "other": "https://o.example/sm.xml"})
        assert packed["kela-2"] == "=kela" and len(packed["kela"]) == 9 * ps.URL_KEY_LEN, packed
        back = ps.unpack_known({**packed, "legacy": legacy})
        assert back["kela"] == back["kela-2"] == back["legacy"] == {ps._url_key(u) for u in old}, back
        assert back["other"] == {ps._url_key(old[0])}, back
    finally:
        _sh.rmtree(root)


def test_a_sitemap_that_listed_every_page_is_never_partial():
    res = _feed(("A", "https://x.example/a", "2026-12-02T01:00:00Z"), ("B", "https://x.example/b", "2026-12-02T02:00:00Z"))
    assert ps.assess({}, 24, NOW, {}, res)["reaches_back_to"], "a feed of two in-window items may be short"
    res["total_in_sitemap"] = 2
    assert "reaches_back_to" not in ps.assess({}, 24, NOW, {}, res)


def test_items_view_lists_what_the_slice_leaves_out():
    import json as _json
    import shutil as _sh
    import tempfile as _tf
    many = _feed(*[(f"post {i}", f"https://x.example/p{i}", f"2026-12-02T0{i % 9}:00:00Z") for i in range(14)])
    r = ps.assess({}, 24, NOW, {}, many, {"x.example/p0": "2026-12-01T2000Z-intel"})
    text = ps.render_slice("S1", [{"id": "r1", "probe": r}], 24)
    assert "more: `python3 tools/plan_sweep.py <run-id> --items r1`" in text, text
    assert "(`--items r1` lists them)" in text, text
    root = Path(_tf.mkdtemp())
    old_root = ps.ROOT
    try:
        (root / "work" / "RUN").mkdir(parents=True)
        (root / "work" / "RUN" / "probe.json").write_text(_json.dumps({"probes": {"r1": r}}), encoding="utf-8")
        ps.ROOT = root
        out = ps.probe_items("RUN", ["r1", "r9"])
        assert out.count("\n  - ") == 14 and "[triaged in 2026-12-01T2000Z-intel]" in out, out
        assert "## r9: not probed this fire" in out, out
    finally:
        ps.ROOT = old_root
        _sh.rmtree(root)


def test_the_sources_of_the_cve_stream_are_in_no_slice():
    """EUVD and GitHub's advisories reach a fire through the CVE stream (S8). S1 read them a second time."""
    import json
    import tempfile
    root = Path(tempfile.mkdtemp())
    for p in ps.ROOT.iterdir():
        if p.name != "work":
            (root / p.name).symlink_to(p)
    known = {s["id"] for s in json.loads((ps.ROOT / "sources" / "sources.json").read_text(encoding="utf-8"))["sources"]}
    assert set(ps.STREAM_SOURCES) == {"enisa-euvd", "github-advisory"} <= known
    asked = []
    stubs = {"ROOT": root, "_probe_argv": lambda s: asked.append(s["id"]), "press_sweep": lambda *a: {}, "neighbour_sweep": lambda *a: {},
             "threat_watch_names": lambda *a, **k: [], "threat_watch": lambda *a, **k: {}, "supplier_watch_names": lambda *a: []}
    old = {k: getattr(ps, k) for k in stubs}
    check, digest = ps.revision_watch.check, ps.threat_model.write_digest
    try:
        for k, v in stubs.items():
            setattr(ps, k, v)
        ps.revision_watch.check, ps.threat_model.write_digest = (lambda *a: {}), (lambda *a: None)
        doc = ps.build("2026-12-28T0355Z-intel", 24, NOW, 12, 2, True)
    finally:
        for k, v in old.items():
            setattr(ps, k, v)
        ps.revision_watch.check, ps.threat_model.write_digest = check, digest
    out = root / "work" / "2026-12-28T0355Z-intel"
    ids = {d: {r["id"] for r in json.loads((out / f"slice.{d}.json").read_text(encoding="utf-8"))} for d in ps.DOMAINS}
    assert not set(ps.STREAM_SOURCES) & (set().union(*ids.values()) | set(asked)), "neither in a slice nor probed"
    planned = json.dumps(doc["plan"])
    assert "enisa-euvd" not in planned and "github-advisory" not in planned and "euvd" not in doc
    assert "msrc-update-guide" in ids["S1"], "a Patch Tuesday is judged as a release"
    assert "euvd-exploited-vendor-watch" in ids["S1"] | set(doc["plan"]["S1"]["rested"]) | {s for s in asked}, "the watch below 9.0 stays"
    assert not (out / "slice.S8.md").exists(), "the slice of S8 is the stream's"
    text = (out / "slice.S1.md").read_text(encoding="utf-8")
    assert "## enisa-euvd" not in text and "enisa-euvd window" not in text


def test_euvd_section_folds_batches_and_covered_cves():
    import fetch_source as fs
    def rec(i, vendor, cve, score=9.3):
        return {"id": f"EUVD-2026-{i}", "cves": [cve], "score": score, "vendor": vendor,
                "products": [f"{vendor} Box <2.{i}"], "product_names": [f"{vendor} Box"],
                "published": "2026-12-02T18:31", "updated": "", "exploited_since": "",
                "summary": "pre-auth RCE", "url": ""}
    doc = {"since": "2026-12-01T20:00", "until": "2026-12-02T20:00", "min_score": 9.0, "total": 7,
           "truncated": False,
           "critical": [rec(1, "vBulletin", "CVE-2026-137330")]
                       + [rec(10 + i, "WatchGuard", f"CVE-2026-1387{i:02d}", 9.0 + i / 10) for i in range(4)]
                       + [rec(20, "Mitel", "CVE-2026-5000")],
           "exploited": [dict(rec(30, "TYPO3", "CVE-2026-125160", 6.3), exploited_since="2026-11-30")]}
    text = "\n".join(fs.euvd_lines(doc, {"CVE-2026-5000": "2026-11-20", "CVE-2026-125160": "2026-11-30"}))
    assert "6 record(s), 5 with no CVE in cves_seen" in text, text
    assert "WatchGuard: 4 records, max 9.3" in text and "vendor batch" in text, text
    assert "EUVD-2026-1 CVE-2026-137330 9.3 · vBulletin Box <2.1" in text, text
    assert "exploited since 2026-11-30 · pre-auth RCE · in cves_seen since 2026-11-30" in text, text
    assert "already in cves_seen (1): CVE-2026-5000 (2026-11-20)" in text, text
    # v4.48: records an earlier fire triaged fold into one line, batches included
    memo = {"EUVD-2026-1": "2026-12-02T1823Z-intel", "EUVD-2026-10": "2026-12-02T1823Z-intel"}
    text = "\n".join(fs.euvd_lines(doc, {"CVE-2026-5000": "2026-11-20"}, triaged=memo))
    assert "6 record(s), 5 with no CVE in cves_seen, 2 of them already triaged by an earlier fire" in text, text
    assert ("triaged and dropped by 2026-12-02T1823Z-intel (2, not covered since): CVE-2026-137330 "
            "(vBulletin Box), CVE-2026-138700 (WatchGuard Box)") in text, text
    assert "EUVD-2026-1 CVE-2026-137330" not in text and "WatchGuard: 4 records" not in text, text
    assert "EUVD-2026-11 CVE-2026-138701" in text, "three WatchGuard records left: listed one by one"
    assert "EUVD-2026-30" in text, "the exploited listing is never folded"


def test_euvd_rows_whose_record_says_exploited_lead_and_never_fold():
    # v4.150: Quantum CatDV's record said "exploited in the wild" past the
    # 160-character summary and sat among router batches until S1 read it
    import fetch_source as fs
    item = {"id": "EUVD-2026-162503", "aliases": "CVE-2026-156441", "baseScore": 9.1,
            "description": "Quantum CatDV Server before 10.8.1 does not properly restrict creation of user "
                           "accounts. A remote attacker can create an administrator account. This "
                           "vulnerability has been exploited in the wild.",
            "enisaIdProduct": [], "enisaIdVendor": [{"vendor": {"name": "Quantum"}}]}
    row = fs._euvd_row(item)
    assert row["exploited_note"] == "has been exploited in the wild", row
    assert fs.EUVD_EXPLOITED_RE.search("a heap overflow in the parser. Was ZDI-CAN-12345 "
                                       "(Zero Day Initiative)") is None

    def rec(i):
        return {"id": f"EUVD-2026-{i}", "cves": [f"CVE-2026-90{i:02d}"], "score": 9.3, "vendor": "Quantum",
                "products": ["Quantum Box"], "product_names": ["Quantum Box"], "published": "2026-12-21T01:00",
                "updated": "", "exploited_since": "", "summary": "pre-auth RCE", "url": ""}
    doc = {"since": "a", "until": "b", "min_score": 9.0, "truncated": False,
           "critical": [rec(i) for i in range(4)] + [row], "exploited": []}
    lines = fs.euvd_lines(doc, {})
    assert lines[1].startswith("  - EUVD-2026-162503 CVE-2026-156441") and \
        'the record says "has been exploited in the wild"' in lines[1], lines
    assert any("Quantum: 4 records" in ln for ln in lines), lines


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


def test_a_wordpress_feed_that_stops_short_is_paged_back_to_the_lookback():
    from datetime import timedelta
    pages = {
        "https://wp.example/feed/": [("a", NOW - timedelta(hours=2)), ("b", NOW - timedelta(hours=6))],
        "https://wp.example/feed/?paged=2": [("c", NOW - timedelta(hours=12)), ("d", NOW - timedelta(hours=30))],
        "https://wp.example/feed/?paged=3": [("e", NOW - timedelta(hours=40))],
        "https://same.example/feed/": [("x", NOW - timedelta(hours=1)), ("y", NOW - timedelta(hours=3))],
        "https://same.example/feed/?paged=2": [("x", NOW - timedelta(hours=1)), ("y", NOW - timedelta(hours=3))],
    }
    asked = []
    def fake(argv):
        asked.append(argv[1])
        return {"items": [{"title": t, "link": f"{argv[1]}#{t}".replace("?paged=2", "").replace("?paged=3", ""),
                           "published": ts.strftime("%Y-%m-%dT%H:%M:%SZ")} for t, ts in pages.get(argv[1], [])]}
    saved = ps.probe_feed
    ps.probe_feed = fake
    try:
        res = ps.probe_deep(["feed", "https://wp.example/feed/", "60"], NOW - timedelta(hours=24))
        assert [i["title"] for i in res["items"]] == ["a", "b", "c", "d"] and res["paged"] == 2, res
        assert "https://wp.example/feed/?paged=3" not in asked, "page 2 reached back, so page 3 is never read"
        same = ps.probe_deep(["feed", "https://same.example/feed/", "60"], NOW - timedelta(hours=24))
        assert len(same["items"]) == 2 and "paged" not in same, "a feed that ignores paged adds nothing"
        asked.clear()
        ps.probe_deep(["feed", "https://plain.example/rss.xml", "60"], NOW - timedelta(hours=24))
        assert asked == ["https://plain.example/rss.xml"], "only WordPress-style feeds are paged"
    finally:
        ps.probe_feed = saved


def test_a_partial_feed_is_quiet_where_earlier_probes_swept_the_gap():
    import json as _json
    import shutil as _sh
    import tempfile as _tf
    root = Path(_tf.mkdtemp())
    try:
        def fire(name, now, probes, attempted=()):
            d = root / name
            d.mkdir()
            (d / "probe.json").write_text(_json.dumps({"now": now, "window_hours": 24, "probes": probes}),
                                          encoding="utf-8")
            (d / "slice.S2.json").write_text("[]", encoding="utf-8")
            (d / "findings.S2.yaml").write_text("source_ledger:\n" + "".join(
                f"  - {{ id: {a}, attempted: true }}\n" for a in attempted) or "source_ledger: []\n",
                encoding="utf-8")
        fire("2026-12-01T1500Z-intel", "2026-12-01T15:00:00Z", {
            "nz": {"state": "quiet", "note": "newest item 2026-12-01"},
            "und": {"state": "quiet", "note": "undated feed: its newest item was cited or triaged by an earlier fire"},
            "busy": {"state": "new", "items": [{"title": str(i), "link": f"https://b.example/{i}"}
                                               for i in range(ps.MAX_ITEMS + 1)]},
            "seen": {"state": "new", "items": [{"title": "s", "link": "https://s.example/s"}]}},
            attempted=("busy",))
        fire("2026-12-01T2200Z-intel", "2026-12-01T22:00:00Z", {
            "nz": {"state": "partial", "reaches_back_to": "2026-12-01T12:00Z"},
            "fail": {"state": "failed", "error": "403"}})
        cov = ps.probe_cover("2026-12-02T0400Z-intel", NOW, work_root=root)
        assert set(cov) == {"nz"}, ("undated, failed, unattempted and over-long new probes prove nothing", cov)
        feed = _feed(("Old", "https://nz.example/a", "2026-12-01T21:00:00Z"),
                     ("Older", "https://nz.example/b", "2026-12-01T20:00:00Z"))
        tri = {"nz.example/a": "2026-12-01T2200Z-intel", "nz.example/b": "2026-12-01T2200Z-intel"}
        assert ps.assess({}, 24, NOW, {}, feed, tri)["state"] == "partial", "no memory, the gap stays open"
        r = ps.assess({}, 24, NOW, {}, feed, tri, cov["nz"])
        assert r["state"] == "quiet" and "2026-12-01T1500Z-intel" in r["note"] \
            and "2026-12-01T2200Z-intel" in r["note"], r
        r = ps.assess({}, 24, NOW, {}, feed, tri, [s for s in cov["nz"] if s[2].endswith("2200Z-intel")])
        assert r["state"] == "partial", ("the 22:00Z probe reached back to 12:00Z only: 04:00 to 12:00 is open", r)
        fresh = _feed(("New", "https://nz.example/n", "2026-12-02T03:00:00Z"),
                      ("Old", "https://nz.example/a", "2026-12-01T21:00:00Z"))
        r = ps.assess({}, 24, NOW, {}, fresh, tri, cov["nz"])
        assert r["state"] == "new" and "reaches_back_to" not in r, r
        assert ps._covered(NOW - timedelta(hours=24), NOW, []) is None
    finally:
        _sh.rmtree(root, ignore_errors=True)


def test_a_news_sitemap_health_cmd_goes_ahead_of_the_feed():
    rec = {"id": "x", "rss_url": "https://x.example/feed/",
           "health_cmd": ["sitemap", "https://x.example/news-sitemap.xml"]}
    assert ps._probe_argv(rec) == ["sitemap", "https://x.example/news-sitemap.xml", str(ps.SITEMAP_PROBE_ITEMS)]
    assert ps._probe_argv({"id": "y", "rss_url": "https://x.example/feed/"})[0] == "feed"



def test_a_sitemap_without_dates_lists_pages_added_since_the_last_read():
    # v4.63: bacs.admin.ch's sitemap carries no lastmod. A record may ask the
    # probe to read past the default count, since every page is compared.
    rec = {"id": "ncsc-ch-focus", "health_cmd": ["sitemap", "https://b.example/sitemap/de.xml", "1500"]}
    assert ps._probe_argv(rec) == ["sitemap", "https://b.example/sitemap/de.xml", "1500"], ps._probe_argv(rec)
    pages = ["https://b.example/de/a", "https://b.example/de/b", "https://b.example/de/26w49-de",
             "https://b.example/de/c"]
    res = {"items": [{"title": u.rsplit("/", 1)[1], "link": u, "published": ""} for u in pages],
           "total_in_sitemap": 4}
    first = ps.undated_sitemap(res, set(), {})
    assert first["state"] == "baseline" and "4 pages are recorded" in first["note"], first
    listed = {ps._norm_url(pages[0]), ps._url_key(pages[1])}
    cited = {ps._norm_url(pages[3]): "2026-12-01T0400Z-intel"}
    row = ps.undated_sitemap(res, listed, cited)
    assert row["state"] == "new", row
    assert [i["link"] for i in row["items"]] == pages[2:], row
    assert row["items"][1]["seen_in"] == "2026-12-01T0400Z-intel" and "seen_in" not in row["items"][0]
    every = listed | {ps._url_key(pages[2]), ps._url_key(pages[3])}
    assert ps.undated_sitemap(res, every, {})["state"] == "quiet"
    capped = ps.undated_sitemap({**res, "total_in_sitemap": 900}, every, {})
    assert "holds 900 pages and the probe read 4" in capped["note"], capped
    slice_md = ps.render_slice("S2", [
        {"id": "ncsc-ch-focus", "probe": {"feed": "x", **row}, "slice_reason": "new"},
        {"id": "bacs-press", "probe": {"feed": "x", **first}, "slice_reason": "rotation"}], 24)
    assert "probe: new, 1 page(s) new to the sitemap, 1 already cited" in slice_md, slice_md
    assert "26w49-de <https://b.example/de/26w49-de>" in slice_md, slice_md
    assert "probe: baseline — first read of a sitemap without dates" in slice_md, slice_md


def test_a_refused_sitemap_is_read_through_the_listing_page():
    from datetime import timedelta
    rec = {"id": "danfoss", "url": "https://d.example/advisories/",
           "health_cmd": ["sitemap", "https://d.example/sitemap.xml", "--prefix", "https://d.example/advisories/"]}
    argv = ps._probe_argv(rec)
    asked = []
    def fake(a):
        asked.append(a[1])
        if a[1].endswith("sitemap.xml"):
            return {"error": "upstream HTTP 403"}
        return {"items": [{"title": "dsa 1", "link": "https://d.example/advisories/dsa-1/", "published": ""}]}
    saved = ps.probe_feed
    ps.probe_feed = fake
    try:
        first = ps.probe_deep(argv, NOW - timedelta(hours=24))
        got_argv, got = ps.listing_fallback(rec, argv, first, NOW - timedelta(hours=24))
        assert got_argv[1] == rec["url"] and "--prefix" in got_argv, got_argv
        assert got["items"] and "sitemap refused (upstream HTTP 403)" in got["fallback"], got
        # a sitemap that hangs past the probe budget falls back too (v4.71)
        hung = ps.listing_fallback(rec, argv, {"error": "timeout after 45s"}, NOW - timedelta(hours=24))
        assert hung[0][1] == rec["url"] and "timeout after 45s" in hung[1]["fallback"], hung
        # a non-refusal error, or a record without a listing of its own, stays as it was
        same = ps.listing_fallback(rec, argv, {"error": "parse error"}, NOW)
        assert same == (argv, {"error": "parse error"}), same
        bare = dict(rec, url="https://d.example/sitemap.xml")
        assert ps.listing_fallback(bare, argv, first, NOW)[1] is first
    finally:
        ps.probe_feed = saved


def test_press_sweep_keeps_the_window_and_one_line_per_article():
    # v4.65: one OR query per language on the home country's edition, the
    # window only, a duplicate across languages once, newest first.
    now = datetime(2026, 12, 4, 3, 55, tzinfo=timezone.utc)
    calls = []

    def search(query, langs, days, count, country, run_id):
        calls.append((langs, days, country, " OR " in query))
        rows = {"de": [("Roche offenbar von Cyberattacke getroffen", "https://www.derstandard.at", "Thu, 03 Dec 2026 22:16:00 GMT"),
                       ("Alter Hackerangriff", "https://www.nzz.ch", "Mon, 01 Dec 2026 09:00:00 GMT"),
                       ("Roche enquête\n\nLes hackers affirment", "https://www.facebook.com", "Thu, 03 Dec 2026 09:00:00 GMT")],
                "fr": [("Cyberattaque contre une commune vaudoise", "https://www.24heures.ch", "Thu, 03 Dec 2026 10:00:00 GMT")],
                "it": [("Roche offenbar von Cyberattacke getroffen", "https://www.derstandard.at", "Thu, 03 Dec 2026 22:16:00 GMT"),
                       ("Attacco informatico alla clinica Moncucco", "https://www.rsi.ch", "Thu, 03 Dec 2026 18:00:00 GMT")]}[langs]
        return {"items": [{"title": t, "publisher": "P", "publisher_site": site, "published": pub, "lang": langs}
                          for t, site, pub in rows], "hidden_seen": 2 if langs == "de" else 0}

    def resolve(items, budget):
        for it in items:
            if "rsi.ch" in it["publisher_site"]:
                it["url"] = "https://www.rsi.ch/info/ticino/moncucco"

    doc = ps.press_sweep("2026-12-04T0355Z-intel", now, 26, region="switzerland", search=search, resolve=resolve)
    assert [c[0] for c in calls] == ["de", "fr", "it"] and all(c[1] == 2 and c[2] == "CH" and c[3] for c in calls), calls
    titles = [i["title"] for i in doc["items"]]
    assert titles == ["Attacco informatico alla clinica Moncucco", "Cyberattaque contre une commune vaudoise",
                      "Roche offenbar von Cyberattacke getroffen", "Roche enquête Les hackers affirment"], titles
    # .ch outlets first, then the rest newest first, and a multi-line title is one line
    assert doc["older"] == 1 and doc["hidden_seen"] == 2
    text = ps.render_press(doc)
    assert "2026-12-03 18:00Z | P | rsi.ch | it | Attacco informatico alla clinica Moncucco → https://www.rsi.ch/info/ticino/moncucco" in text, text
    assert "2 article(s) an earlier fire's agents already saw" in text
    # v4.72: a headline naming a covered incident carries the covered mark
    doc["items"][2]["covered"] = ["roche → 2026-12-03/roche-intrusion"]
    marked = ps.render_press(doc)
    assert "Roche offenbar von Cyberattacke getroffen" in marked and \
        "[covered? roche → 2026-12-03/roche-intrusion]" in marked, marked
    # an intel fire catching up after a long gap asks for all of it (an audit stops at seven days)
    calls.clear()
    assert ps.press_sweep("2026-11-29T1307Z-intel", now, 170, region="switzerland", search=search,
                          resolve=resolve) != {}
    assert calls and all(c[1] == 8 for c in calls), calls
    # v4.82: an audit gets the sweep over up to seven days, without what the
    # intel fires of its window listed
    audit_calls = []

    def audit_search(query, langs, days, count, country, run_id, memory_hours=48):
        audit_calls.append((langs, days, memory_hours))
        return {"items": []}

    doc = ps.press_sweep("2026-11-29T1307Z-audit", now, 170, region="switzerland", search=audit_search,
                         resolve=lambda items, budget: None)
    assert audit_calls == [("de", 7, 171), ("fr", 7, 171), ("it", 7, 171)], audit_calls
    assert doc["days"] == 7 and doc["items"] == []
    assert ps.press_sweep("r", now, 26, region="", search=search) == {}, "no home region, no home press"


def test_neighbour_sweep_lists_public_sector_incidents_of_the_window():
    # v4.151 (R4 of the 2026-12-22 fire): Planet IC and LMU reached S4 only
    # through its own --country DE searches
    now = datetime(2026, 12, 22, 3, 55, tzinfo=timezone.utc)
    asked = []

    def search(query, langs, days, count, country, run_id):
        asked.append((country, langs, days))
        rows = {"DE": [("Hackerangriff auf LMU München: Ministerium zieht Konsequenzen", "https://www.sueddeutsche.de",
                        "Mon, 21 Dec 2026 13:46:00 GMT"),
                       ("Alter Angriff auf eine Kommune", "https://www.mainpost.de", "Fri, 18 Dec 2026 09:00:00 GMT")],
                "AT": [("Hackerangriff auf LMU München: Ministerium zieht Konsequenzen", "https://www.derstandard.at",
                        "Mon, 21 Dec 2026 13:46:00 GMT")],
                "FR": [("Le Géoportail luxembourgeois mis hors ligne", "https://www.virgule.lu",
                        "Mon, 21 Dec 2026 23:00:00 GMT"),
                       # v4.152: a home-country outlet is the press sweep's line
                       ("Cyberattaque contre la Vaudoise", "https://www.bluewin.ch", "Mon, 21 Dec 2026 22:00:00 GMT")],
                # v4.152: Google News matched the query on the body only
                "IT": [("Lago di Como, addio alla spiaggetta", "https://www.cdt.ch", "Mon, 21 Dec 2026 21:00:00 GMT"),
                       ("Articles", "https://www.ticsante.com", "Mon, 21 Dec 2026 20:00:00 GMT")]}[country]
        return {"items": [{"title": t, "publisher": "P", "publisher_site": site, "published": pub, "lang": langs}
                          for t, site, pub in rows], "hidden_seen": 1 if country == "DE" else 0}

    doc = ps.neighbour_sweep("2026-12-22T0355Z-intel", now, 26, region="switzerland", search=search,
                             resolve=lambda items, budget: None)
    assert [a[0] for a in asked] == ["DE", "AT", "FR", "IT"] and all(a[2] == 2 for a in asked), asked
    assert [i["title"] for i in doc["items"]] == ["Le Géoportail luxembourgeois mis hors ligne",
                                                  "Hackerangriff auf LMU München: Ministerium zieht Konsequenzen"]
    text = ps.render_neighbours(doc)
    assert "## Neighbour public-sector sweep" in text and "| virgule.lu | FR | Le Géoportail" in text, text
    assert "1 article(s) an earlier fire's agents already saw" in text
    assert doc["off_topic"] == 3 and "3 headline(s) naming no cyber incident" in text, text
    assert ps.neighbour_sweep("r", now, 26, region="atlantis", search=search) == {}


def test_press_sweep_fetches_deep_enough_to_keep_the_home_press():
    # A big foreign story filled news-search's newest-first cut before the
    # home-first sort (dry run 2026-12-04: 45 lines, no Swiss outlet, six in the window).
    now = datetime(2026, 12, 4, 15, 0, tzinfo=timezone.utc)
    asked = []

    def search(query, langs, days, count, country, run_id):
        asked.append(count)
        sec = {"de": 0, "fr": 10, "it": 20}[langs]  # distinct stories, never one outlet's translations
        rows = [(f"CHU story {langs} {n}", "https://www.lemonde.fr", f"Fri, 04 Dec 2026 14:{59 - n:02d}:{sec:02d} GMT")
                for n in range(40)]
        if langs == "fr":
            rows.append(("Un géant suisse de la pharma visé", "https://www.blick.ch", "Fri, 04 Dec 2026 12:29:00 GMT"))
        return {"items": [{"title": t, "publisher": "P", "publisher_site": site, "published": pub, "lang": langs}
                          for t, site, pub in rows[:count]], "hidden_seen": 0}

    doc = ps.press_sweep("2026-12-04T1500Z-intel", now, 12, region="switzerland", search=search,
                         resolve=lambda items, budget: None)
    assert all(c >= 100 for c in asked), asked
    assert doc["items"][0]["title"] == "Un géant suisse de la pharma visé", doc["items"][:2]
    assert len(doc["items"]) == ps.PRESS_MAX_ITEMS


def test_a_saturated_week_long_press_query_is_asked_term_by_term():
    # v4.98: the 2026-12-07 seven-day German query returned 99 of Google's 100
    # most relevant articles; asked term by term it gave 29 Swiss articles
    # against 22. A day's query stays one call.
    now = datetime(2026, 12, 7, 8, 0, tzinfo=timezone.utc)
    asked = []

    def search(query, langs, days, count, country, run_id, **kw):
        asked.append((langs, query))
        if " OR " in query:
            rows = [(f"Foreign story {langs} {n}", "https://www.example.de") for n in range(100)]
        elif query in ("Datenleck", "fuite de données"):
            rows = [(f"Datenleck bei Bernexpo {langs}", "https://www.nau.ch")]
        else:
            rows = []
        return {"items": [{"title": t, "publisher": "P", "publisher_site": site, "lang": langs,
                           "published": "Fri, 04 Dec 2026 10:00:00 GMT"} for t, site in rows], "hidden_seen": 0}

    doc = ps.press_sweep("2026-12-07T1400Z-audit", now, 170, region="switzerland", search=search,
                         resolve=lambda items, budget: None)
    de_terms = [q for lang, q in asked if lang == "de" and " OR " not in q]
    assert de_terms == ["Cyberangriff", "Hackerangriff", "Cyberattacke", "Ransomware", "Datenleck",
                        "Datendiebstahl", "DDoS"], de_terms
    assert doc["items"][0]["title"].startswith("Datenleck bei Bernexpo"), doc["items"][:2]
    asked.clear()
    ps.press_sweep("2026-12-07T0400Z-intel", now, 24, region="switzerland", search=search,
                   resolve=lambda items, budget: None)
    assert all(" OR " in q for _, q in asked) and len(asked) == 3, asked

    # an audit's memory hides what the intel fires listed: Google's answer was
    # still saturated
    def hiding(query, langs, days, count, country, run_id, **kw):
        out = search(query, langs, days, count, country, run_id)
        if " OR " in query:
            out = {"items": out["items"][:30], "hidden_seen": 70}
        return out
    asked.clear()
    ps.press_sweep("2026-12-07T1400Z-audit", now, 170, region="switzerland", search=hiding,
                   resolve=lambda items, budget: None)
    assert len(asked) > 3, asked


def test_press_sweep_puts_foreign_headlines_without_a_security_word_last():
    # 2026-12-06: the query matches article text, so a stock analysis whose body
    # mentions an attack carries no security word in its title. Among the
    # foreign press it comes after every headline that does, the home press
    # keeps its place, and the Italian "rubati i dati" counts as one. One
    # outlet's translation of a story in the same minute is one line, while
    # a second story the same language's query returned stays.
    now = datetime(2026, 12, 6, 20, 0, tzinfo=timezone.utc)

    def search(query, langs, days, count, country, run_id):
        rows = {"de": [("Munich Re: Abwärtstrend setzt sich fort - Aktienanalyse", "https://www.aktiencheck.de", "Sun, 06 Dec 2026 19:00:00 GMT"),
                       ("Gemeinde informiert über Vorfall", "https://www.nau.ch", "Sun, 06 Dec 2026 10:00:00 GMT"),
                       ("Nordex: Probleme nach Cyberattacke halten an", "https://www.aktiencheck.de", "Sun, 06 Dec 2026 12:00:00 GMT")],
                "fr": [("Cyberattaque majeure en Afrique du Sud", "https://informat.ro", "Sun, 06 Dec 2026 16:33:00 GMT"),
                       ("Autre cyberattaque", "https://informat.ro", "Sun, 06 Dec 2026 16:33:00 GMT")],
                "it": [("Rubati i dati sulla fertilità dei pazienti", "https://www.matricedigitale.it", "Sun, 06 Dec 2026 11:00:00 GMT"),
                       ("Grande attacco informatico in Sudafrica", "https://informat.ro", "Sun, 06 Dec 2026 16:33:00 GMT")]}[langs]
        return {"items": [{"title": t, "publisher": "P", "publisher_site": site, "published": pub, "lang": langs}
                          for t, site, pub in rows], "hidden_seen": 0}

    doc = ps.press_sweep("2026-12-06T2000Z-intel", now, 16, region="switzerland", search=search,
                         resolve=lambda items, budget: None)
    assert [i["title"] for i in doc["items"]] == [
        "Gemeinde informiert über Vorfall", "Cyberattaque majeure en Afrique du Sud", "Autre cyberattaque",
        "Nordex: Probleme nach Cyberattacke halten an",
        "Rubati i dati sulla fertilità dei pazienti", "Munich Re: Abwärtstrend setzt sich fort - Aktienanalyse"], doc["items"]


def test_a_busy_feed_leads_with_its_security_headlines():
    # v4.64: past the slice cap the titles with a security word come first
    def it(n, title):
        return {"title": title, "link": f"https://news.example/{n}", "published": f"2026-12-02T{23 - n:02d}:00:00Z"}
    items = [it(n, f"Verkehrsunfall {n}") for n in range(14)]
    items.append(it(14, "Cyberangriff auf Gemeindeverwaltung"))
    items.append(it(15, "Datenleck bei Spital"))
    row = ps.security_first({"state": "new", "items": items}, categories=["ch-eu", "news"])
    assert [i["title"] for i in row["items"][:2]] == ["Cyberangriff auf Gemeindeverwaltung", "Datenleck bei Spital"], row
    assert row["security_first"] == 2 and len(row["items"]) == 16
    assert row["items"][2]["title"] == "Verkehrsunfall 0"
    # v4.65: a low-yield press feed shows its security headlines and three others
    assert row["shown"] == 5 and ps.shown_count(row) == 5, row
    # v4.65: general press with no security word in 15 or more unseen headlines is quiet
    plain = [it(n, f"Verkehrsunfall {n}") for n in range(15)]
    quiet = ps.security_first({"state": "new", "items": plain}, categories=["news"])
    assert quiet["state"] == "quiet" and quiet["quiet_press"] == 15 and "security word" in quiet["note"], quiet
    few = {"state": "new", "items": plain[:14]}
    assert ps.security_first(few, categories=["news"])["state"] == "new"  # under 15 the agent reads the titles
    # an authority's feed keeps every headline: a policy step can carry no security word
    gov = ps.security_first({"state": "new", "items": plain}, categories=["gov", "ch-eu"])
    assert gov["state"] == "new" and "shown" not in gov
    assert "shown" not in ps.security_first({"state": "new", "items": items}, categories=["gov", "ch-eu"])
    # under the cap, all matching already in front, or a re-saved sitemap: unchanged
    short = {"state": "new", "items": items[:12]}
    assert ps.security_first(short) is short
    assert ps.shown_count(short) == ps.MAX_ITEMS and ps.shown_count({"bulk_rewrite": {}}) == ps.MAX_ITEMS
    assert ps.shown_count({"bulk_rewrite": {"count": 9}}) == ps.BULK_SHOWN
    sec = {"state": "new", "items": [it(n, f"Ransomware {n}") for n in range(15)]}
    assert ps.security_first(sec) is sec
    bulk = {"state": "new", "items": items, "bulk_rewrite": {"date": "2026-12-02", "count": 16}}
    assert ps.security_first(bulk) is bulk
    psirt = {"state": "new", "items": items}
    assert ps.security_first(psirt, categories=["vendor-psirt"]) is psirt
    assert not ps._SECURITY_TITLE_RE.search("Warren Buffett was inspiratiebron")
    assert ps._SECURITY_TITLE_RE.search("Des pirates visent une commune")
    # v4.65: the two headlines a replay of every earlier fire found an agent had needed
    assert ps._SECURITY_TITLE_RE.search("Des données clients des TPG compromises via leur boutique en ligne")
    assert ps._SECURITY_TITLE_RE.search("Umweltamt legt vertrauliche Dokumente ins Altpapier")
    # 2026-12-06: English and the other languages' data-protection words (nl-times)
    assert ps._PRESS_TITLE_RE.search("Dutch organisations warned of weaknesses in current data protection systems")
    assert ps._PRESS_TITLE_RE.search("Hospital confirms data breach affecting patients")
    # a seen or triaged item never moves ahead and never counts
    seen = [dict(items[14], seen_in="x")] + items[:14] + [items[15]]
    row = ps.security_first({"state": "new", "items": seen})
    assert row["items"][0]["title"] == "Datenleck bei Spital" and row["security_first"] == 1, row


def test_general_press_decides_quiet_without_bare_attack_words():
    violent = [{"title": f"Messerattacke am Bahnhof {n}", "published": "2026-12-06T05:00:00Z",
                "link": f"https://p.example/{n}"} for n in range(3)] + \
              [{"title": f"Wetter und Verkehr {n}", "published": "2026-12-06T05:00:00Z",
                "link": f"https://p.example/w{n}"} for n in range(20)]
    row = {"state": "new", "items": violent}
    assert ps.security_first(row, categories=["news"], general_news=True)["state"] == "quiet"
    assert ps.security_first(row, categories=["news"])["state"] == "new", "IT press keeps the broad words"
    cyber = violent + [{"title": "Cyberangriff auf Gemeinde X", "published": "2026-12-06T06:00:00Z",
                        "link": "https://p.example/c"}]
    out = ps.security_first({"state": "new", "items": cyber}, categories=["news"], general_news=True)
    assert out["state"] == "new" and out["items"][0]["link"] == "https://p.example/c", out
    assert ps._PRESS_TITLE_RE.search("Angriff auf IT-Systeme der Stadtverwaltung")
    assert not ps._PRESS_TITLE_RE.search("Nach Angriff in Kiew: Botschafter einbestellt")


def test_general_press_under_the_cap_shows_its_security_headlines_and_three_others():
    # 2026-12-06: nl-times (10 unseen) and swissinfo (8) showed every headline on
    # 2026-12-06 because each held fewer unseen items than the slice cap
    def it(n, title):
        return {"title": title, "link": f"https://p.example/{n}", "published": f"2026-12-06T{20 - n:02d}:00:00Z"}
    sport = [it(n, f"Feyenoord verliert Spiel {n}") for n in range(9)]
    row = ps.security_first({"state": "new", "items": sport + [it(9, "Datenleck bei Spital")]},
                            categories=["news", "ch-eu"], general_news=True)
    assert row["items"][0]["title"] == "Datenleck bei Spital" and ps.shown_count(row) == 4, row
    assert row["state"] == "new" and len(row["items"]) == 10
    none = ps.security_first({"state": "new", "items": sport}, categories=["news"], general_news=True)
    assert none["state"] == "new" and ps.shown_count(none) == 3, none
    # past the cap with no security headline but under the quiet bound: three, not twelve
    busy = [it(n % 20, f"Verkehr {n}") for n in range(14)]
    assert ps.shown_count(ps.security_first({"state": "new", "items": busy}, categories=["news"],
                                            general_news=True)) == 3
    # a feed whose headlines are a quarter security or more, or one with three
    # or fewer unseen, keeps every line
    half = {"state": "new", "items": sport[:3] + [it(9, "Cyberangriff auf Gemeinde")]}
    assert ps.security_first(half, categories=["news"], general_news=True) is half
    tiny = {"state": "new", "items": sport[:3]}
    assert ps.security_first(tiny, categories=["news"], general_news=True) is tiny
    # security press under the cap, an authority's feed and a vendor feed
    # scoped general-news for the health check are never trimmed
    it_press = {"state": "new", "items": sport}
    assert ps.security_first(it_press, categories=["news"]) is it_press
    assert ps.security_first(it_press, categories=["gov", "ch-eu"], general_news=True) is it_press
    assert ps.security_first(it_press, categories=["vendor-psirt"], general_news=True) is it_press
    assert ps.security_first(it_press, categories=["ch-eu"], general_news=True) is it_press


def test_a_quiet_essential_record_shows_notes_only_on_a_feed_gap():
    quiet = {"state": "quiet", "note": "feed read, nothing in-window"}
    plain = ps.render_slice("S3", [{"id": "a", "tier": "essential", "probe": quiet,
                                    "notes_tail": "2026-11-20: feed reads cleanly"}], 24)
    assert "notes …" not in plain, plain
    gap = ps.render_slice("S3", [{"id": "b", "tier": "essential", "probe": quiet,
                                  "notes_tail": "the labs RSS feed does not carry the FAQ pages"}], 24)
    assert "notes …" in gap and "does not carry" in gap, gap


def test_a_hash_route_page_is_its_own_page():
    # v4.114: NCSC.ch's security hub lists posts as host/#/posts/<id>. Dropping
    # the fragment made every post the bare host, so a May entry citing one
    # post marked the hub's three new advisories of 2026-12-04 as cited.
    new = "https://security-hub.ncsc.admin.ch/#/posts/13298"
    old = "https://security-hub.ncsc.admin.ch/#/posts/12551"
    assert ps._norm_url(new) != ps._norm_url(old), ps._norm_url(new)
    assert ps._norm_url(new + "/") == ps._norm_url(new.replace("https://", "http://"))
    assert ps._norm_url("https://x.example/a/#section-2") == ps._norm_url("https://x.example/a")
    assert not ps._is_page(ps._norm_url("https://security-hub.ncsc.admin.ch/"))
    assert ps._is_page(ps._norm_url(new)) and ps._is_page(ps._norm_url("https://x.example/a"))
    feed = _feed(("[Advisory] Linux Kernel: Firewall Bypass", new, "2026-12-02T03:00:00Z"),
                 ("Old", "https://security-hub.ncsc.admin.ch/#/posts/12000", "2026-11-25T03:00:00Z"))
    r = ps.assess({}, 24, NOW, {ps._norm_url(old): "2026-05-08/ivanti-epmm"}, feed)
    assert r["state"] == "new" and not any("seen_in" in i for i in r.get("items") or []), r
    r = ps.assess({}, 24, NOW, {ps._norm_url(new): "2026-12-02/linux-netfilter"}, feed)
    assert r["state"] == "quiet", r

def test_a_catch_up_window_hands_s3_every_record_the_probe_could_not_read():
    ranked = [f"r{i}" for i in range(14)]
    taken = ps.take_rotation(ranked, 10, 26)
    assert taken == [f"r{i}" for i in range(10)], taken
    # a gap of more than a day (window over 26 h): none waits for a later fire
    taken = ps.take_rotation(ranked, 10, 50)
    assert taken == ranked, taken
    # the other domains pass no window and keep the cut
    assert len(ps.take_rotation(ranked, 10)) == 10


def test_a_sweep_that_failed_is_owed_by_the_next_fire():
    # 2026-12-10, 72 h after the last fire: 503 on three press queries and on
    # the threat watch. The next fire asked for one day, so two were never searched
    import json
    import tempfile
    root, saved = Path(tempfile.mkdtemp()), ps.ROOT
    for run, doc in (("2026-12-07T0356Z-intel", {"press": {"items": 9}, "threat_watch": {"items": 2}}),
                     ("2026-12-10T0355Z-intel", {"press": {"items": 9, "errors": {"de": "503"}},
                                                 "threat_watch": {"error": "503"}, "supplier_watch": {"items": 3}})):
        (root / "work" / run).mkdir(parents=True)
        (root / "work" / run / "probe.json").write_text(json.dumps(doc), encoding="utf-8")
    ps.ROOT = root
    now = datetime(2026, 12, 11, 3, 55, tzinfo=timezone.utc)
    try:
        got = [ps.sweep_window(r, now, 26, k) for r, k in (
            ("2026-12-11T0355Z-intel", "press"), ("2026-12-11T0355Z-intel", "threat_watch"),
            ("2026-12-11T0355Z-intel", "supplier_watch"), ("2026-12-11T1406Z-audit", "press"))]
        assert got == [98, 98, 26, 26], got
    finally:
        ps.ROOT = saved


def test_the_press_cap_never_cuts_a_home_security_headline():
    now = datetime(2026, 12, 10, 3, 55, tzinfo=timezone.utc)

    def search(query, langs, days, count, country, run_id):
        if langs != "de" or " OR " not in query:
            return {"items": []}
        return {"items": [{"title": f"Cyberangriff Gemeinde {n}", "publisher": "P", "publisher_site": "https://www.nau.ch",
                           "published": "Wed, 09 Dec 2026 10:00:00 GMT", "lang": "de"} for n in range(60)]
                + [{"title": f"Story {n}", "publisher": "P", "publisher_site": "https://example.com",
                    "published": "Wed, 09 Dec 2026 10:00:00 GMT", "lang": "de"} for n in range(5)]}
    doc = ps.press_sweep("2026-12-10T0355Z-intel", now, 74, region="switzerland", search=search,
                         resolve=lambda items, budget: None)
    assert len(doc["items"]) == 60 and doc["unshown"] == 5 and doc["unshown_home"] == 0, doc["unshown"]


def test_a_pause_lengthens_the_reach_of_a_rotating_name():
    # last searched five days before a ten day pause: the first fire after it
    # reaches back to that search, not only over the pause
    root, saved, asked = Path(tempfile.mkdtemp()), ps.ROOT, []
    (root / "runs" / "2026-12-10").mkdir(parents=True)
    (root / "runs" / "2026-12-10" / "2026-12-10T0355Z-intel.md").write_text('---\nstarted: "2026-12-10T03:55:00Z"\n---\n', encoding="utf-8")
    ps.ROOT = root
    now = datetime(2026, 12, 20, 3, 55, tzinfo=timezone.utc)
    try:
        doc = ps.threat_watch("2026-12-20T0355Z-intel", now, 242, resolve=lambda items, budget: None,
                              names=[{"name": "GT13", "why": "home, rotating", "searched": "2026-12-05T03:55:00Z"}],
                              search=lambda q, days, **k: asked.append(days) or {"items": []})
    finally:
        ps.ROOT = saved
    assert asked == [15] and doc["since"]["GT13"].isoformat() == "2026-12-05T02:55:00+00:00", (asked, doc["since"])


def test_a_post_the_feed_lists_late_is_unseen_whatever_its_date():
    # Acronis, 2026-12-21: not in the feed on 12-22, older than the lookback on 12-23
    import json
    import tempfile
    now = datetime(2026, 12, 23, 3, 55, tzinfo=timezone.utc)
    link = "https://www.acronis.example/en/tru/posts/starling/"
    feed = {"items": [{"title": "Starling", "link": link, "published": "Mon, 21 Dec 2026 00:00:00 GMT"},
                      {"title": "Old", "link": "https://www.acronis.example/old/", "published": "Thu, 17 Dec 2026 00:00:00 GMT"},
                      {"title": "Older", "link": "https://www.acronis.example/older/", "published": "Mon, 02 Nov 2026 00:00:00 GMT"}]}
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for run, at, row in (
                ("2026-12-21T0355Z-intel", "2026-12-21T03:55:00Z", {"state": "quiet", "note": "newest item 2026-12-10"}),
                ("2026-12-22T0355Z-intel", "2026-12-22T03:55:00Z", {"state": "quiet", "note": "newest item 2026-12-17"}),
                ("2026-12-01T0355Z-intel", "2026-12-01T03:55:00Z", {"state": "quiet", "newest": "2026-11-30T00:00:00Z"})):
            (root / run).mkdir()
            (root / run / "probe.json").write_text(json.dumps({"now": at, "window_hours": 26, "probes": {"acronis-tru": row}}))
        before = ps.last_newest("2026-12-23T0355Z-intel", now, root)
        assert before["acronis-tru"].date().isoformat() == "2026-12-17", before
    assert ps.assess({}, 26, now, {}, feed)["state"] == "quiet", "without the last read nothing says it is new"
    row = ps.assess({}, 26, now, {}, feed, newest_before=before["acronis-tru"])
    assert row["state"] == "new" and [i["title"] for i in row["items"]] == ["Starling"] and row["items"][0]["late"], row
    assert row["newest"].startswith("2026-12-21"), row
    # handed over once: the next fire's last read holds its date
    again = ps.assess({}, 26, now + timedelta(days=1), {}, feed, newest_before=ps._parse_date(row["newest"]))
    assert again["state"] == "quiet", again
    # an item an entry cites or a fire triaged stays seen
    assert ps.assess({}, 26, now, {ps._norm_url(link): "2026-12-22/x"}, feed, newest_before=before["acronis-tru"])["state"] == "quiet"


def test_threat_watch_lines():
    # v4.114: one English query, a line only where the title names a watched name
    names = ["GT13", "ARTEX", "Coruna"]
    now = datetime(2026, 12, 7, 3, 56, tzinfo=timezone.utc)
    asked = []

    def search(query, langs, days, count, country, run_id):
        asked.append((query, langs, days, country))
        rows = [("China-linked hackers used Artex to breach CIA and FBI systems", "Sun, 06 Dec 2026 14:41:00 GMT"),
                ("Deportivo Coruna win again", "Sun, 06 Dec 2026 15:00:00 GMT"),
                ("Coruna exploit kit returns with new iOS chain", "Sun, 06 Dec 2026 16:00:00 GMT"),
                ("Old ARTEX story", "Tue, 01 Dec 2026 09:00:00 GMT"),
                ("Market wrap for the week", "Sun, 06 Dec 2026 10:00:00 GMT")]
        return {"items": [{"title": t, "publisher": "P", "publisher_site": "https://news.example", "published": d}
                          for t, d in rows], "hidden_seen": 1}

    doc = ps.threat_watch("2026-12-07T0356Z-intel", now, 24, names=names, search=search,
                          resolve=lambda items, budget: None)
    assert asked == [('"GT13" OR "ARTEX" OR "Coruna"', "en", 1, "US")], asked
    titles = [i["title"] for i in doc["items"]]
    assert titles == ["Coruna exploit kit returns with new iOS chain",
                      "China-linked hackers used Artex to breach CIA and FBI systems"], titles
    assert doc["older"] == 1 and doc["off_topic"] == 2 and doc["hidden_seen"] == 1, doc
    text = ps.render_threat_watch(doc)
    assert "GT13, ARTEX, Coruna" in text and "breach CIA and FBI" in text, text
    assert ps.threat_watch("r", now, 24, names=[], search=search) == {}


def test_threat_watch_caps_a_busy_name_and_reaches_back_for_a_rotating_one():
    # 48 of the 65 headlines printed from 2026-12-20 to 12-25 named ARTEX
    now = datetime(2026, 12, 25, 4, 0, tzinfo=timezone.utc)
    names = [{"name": "ARTEX", "why": "ranked", "searched": "2026-12-24T03:55:00Z"},
             {"name": "Qilin", "why": "home, rotating", "searched": "2026-12-21T03:55:00Z"},
             {"name": "BravoX", "why": "new or rising", "searched": None}]
    asked = []

    def search(query, langs, days, count, country, run_id):
        asked.append((query, days))
        rows = ([(f"ARTEX hits victim {i}", f"Thu, 24 Dec 2026 1{i}:00:00 GMT") for i in range(6)]
                if "ARTEX" in query else
                [("Qilin ransomware claims a canton", "Tue, 22 Dec 2026 09:00:00 GMT"),
                 ("Qilin before its last search", "Sun, 20 Dec 2026 09:00:00 GMT"),
                 ("BravoX extortion group named", "Sat, 19 Dec 2026 09:00:00 GMT")])
        return {"items": [{"title": t, "publisher": "P", "published": d} for t, d in rows]}

    doc = ps.threat_watch("r", now, 24, names=names, search=search, resolve=lambda items, budget: None)
    assert asked == [('"ARTEX"', 1), ('"Qilin" OR "BravoX"', 7)], asked
    titles = [i["title"] for i in doc["items"]]
    assert len([t for t in titles if "ARTEX" in t]) == ps.THREAT_WATCH_PER_NAME == 3, titles
    assert "Qilin ransomware claims a canton" in titles and "BravoX extortion group named" in titles, titles
    assert "Qilin before its last search" not in titles and doc["older"] == 1, doc
    text = ps.render_threat_watch(doc)
    assert "ranked: ARTEX; home, rotating: Qilin from 12-21; new or rising: BravoX from 12-18" in text, text
    assert "Beyond the newest 3 per name: ARTEX 3 more" in text, text


def test_a_name_of_ordinary_words_needs_a_security_word():
    assert not ps._coined("The Gentlemen") and not ps._coined("Coruna") and not ps._coined("Salt Typhoon")
    assert all(ps._coined(n) for n in ("ARTEX", "ShinyHunters", "PLUME CASTLE", "Storm-3429", "BravoX"))


def test_one_failed_watch_query_keeps_the_other():
    now = datetime(2026, 12, 25, 4, 0, tzinfo=timezone.utc)

    def search(query, **k):
        if "Qilin" in query:
            raise RuntimeError("HTTP 503")
        return {"items": [{"title": "ARTEX again", "published": "Thu, 24 Dec 2026 12:00:00 GMT"}]}
    doc = ps.threat_watch("r", now, 24, search=search, resolve=lambda items, budget: None,
                          names=[{"name": "ARTEX", "searched": "2026-12-24T03:55:00Z"}, {"name": "Qilin", "searched": None}])
    assert "error" not in doc and len(doc["items"]) == 1, doc
    # a name whose search failed keeps its lookback: probe.json's `names` are what the next fire counts as searched
    assert doc["names"] == ["ARTEX"] and doc["unsearched"] == ["Qilin"], doc
    text = ps.render_threat_watch(doc)
    assert "HTTP 503" in text and "Qilin" not in text.split("(searched:")[1].split(").")[0], text
    assert "Not searched, the query failed: Qilin" in text, text


def test_a_build_stores_the_searched_names_and_says_what_failed():
    import tempfile
    root = Path(tempfile.mkdtemp())  # the store by symlink, its own work/
    for p in ps.ROOT.iterdir():
        if p.name != "work":
            (root / p.name).symlink_to(p)
    out = root / "work" / "2026-12-02T0355Z-intel"

    def search(query, **k):
        if "Qilin" in query:
            raise RuntimeError("HTTP 503")
        if "Example Hosting" in query:
            return {"items": [{"title": "Ransomware hits Example Hosting", "published": "Wed, 02 Dec 2026 01:30:00 GMT"}]}
        return {"items": [{"title": "ARTEX again", "published": "Wed, 02 Dec 2026 01:00:00 GMT"}]}

    def broken(*a, **k):
        raise RuntimeError("watch broke")
    watch = ps.threat_watch
    stubs = {"ROOT": root, "_probe_argv": lambda s: [], "press_sweep": lambda *a: {},
             "neighbour_sweep": lambda *a: {},
             "threat_watch_names": lambda *a, **k: [{"name": "ARTEX", "searched": "2026-12-01T03:55:00Z"},
                                                    {"name": "Qilin", "searched": None}],
             "threat_watch": lambda *a, **k: watch(*a, **k, search=search, resolve=lambda items, budget: None)}
    old = {k: getattr(ps, k) for k in stubs}
    question = {"key": "RFI-2026-001", "id": "RFI-2026-001", "type": "rfi", "priority": "high", "domain": "S3", "since": None,
                "until": "2027-01-10", "background": "", "question": "Who sells the kit?"}
    fire_tasks, surface = ps.threat_model.fire_tasks, ps.threat_model.attack_surface
    check, digest = ps.revision_watch.check, ps.threat_model.write_digest
    try:
        for k, v in stubs.items():
            setattr(ps, k, v)
        ps.revision_watch.check, ps.threat_model.write_digest = broken, lambda *a: None
        ps.threat_model.fire_tasks = lambda *a: [question]
        ps.threat_model.attack_surface = lambda: {"suppliers": [{"name": "Example Hosting AG", "criticality": "high"}]}
        doc = ps.build("2026-12-02T0355Z-intel", 24, NOW, 12, 2, True)
        s1, s3 = (out / "slice.S1.md").read_text(), (out / "slice.S3.md").read_text()
    finally:
        for k, v in old.items():
            setattr(ps, k, v)
        ps.revision_watch.check, ps.threat_model.write_digest = check, digest
        ps.threat_model.fire_tasks, ps.threat_model.attack_surface = fire_tasks, surface
    assert doc["threat_watch"]["names"] == ["ARTEX"] and doc["threat_watch"]["unsearched"] == ["Qilin"], doc["threat_watch"]
    assert "Not searched, the query failed: Qilin" in s3, s3[-900:]
    assert "again artex" in (out / "news-seen.tsv").read_text(), "the shown lines are remembered in this root, never in the repository's own work/"
    assert "## Revision watch: not read\nThe planner's run failed (RuntimeError: watch broke)" in s1, s1[-900:]
    assert "did not run for this slice" not in s1, "one failure, one line"
    # the organization's question stands above the records of its own domain, and the next fire knows it was asked
    assert "Threat model tasks" not in s1 and s3.index("Who sells the kit?") < s3.index("# Slice S3"), s3[:900]
    assert doc["threat_tasks"] == ["RFI-2026-001"], doc["threat_tasks"]
    # the organization's suppliers have their own headlines, in S4's slice alone
    s4 = (out / "slice.S4.md").read_text()
    assert "Ransomware hits Example Hosting" in s4 and "Example Hosting" not in s1 + s3, s4[-900:]
    assert doc["supplier_watch"]["names"] == ["Example Hosting"] and doc["supplier_watch"]["items"] == 1, doc["supplier_watch"]
    assert "example hits hosting ransomware" in (out / "news-seen.tsv").read_text()


def test_the_sweep_ends_inside_its_call_and_names_what_it_did_not_read():
    """A stalled network must not hold the call past the 600 s a Bash call
    allows: feeds left at the deadline are failed probes, which rotation and
    the slice carry, and a watch still running is an error of its own."""
    import tempfile
    import threading
    import time
    root = Path(tempfile.mkdtemp())
    for p in ps.ROOT.iterdir():
        if p.name != "work":
            (root / p.name).symlink_to(p)
    hold = threading.Event()
    stubs = {"ROOT": root, "SWEEP_MAX": 1.0, "LATE_GRACE": 0.2, "_late": False,
             "_probe_argv": lambda s: ["feed", "https://x.example/rss", "5"],
             "probe_feed": lambda argv, timeout=45: (time.sleep(0.4), {"error": "HTTP 503"})[1],
             "press_sweep": lambda *a: hold.wait(30) and {},
             "neighbour_sweep": lambda *a: {}, "threat_watch_names": lambda *a, **k: [],
             "threat_watch": lambda *a, **k: {}, "supplier_watch_names": lambda *a: []}
    old = {k: getattr(ps, k) for k in stubs}
    check, digest = ps.revision_watch.check, ps.threat_model.write_digest
    try:
        for k, v in stubs.items():
            setattr(ps, k, v)
        ps.revision_watch.check, ps.threat_model.write_digest = (lambda *a: {}), (lambda *a: None)
        t0 = time.monotonic()
        doc = ps.build("2026-12-02T0355Z-intel", 24, NOW, 12, 2, True)
        took, late = time.monotonic() - t0, ps._late
        slices = "".join(p.read_text() for p in (root / "work" / "2026-12-02T0355Z-intel").glob("slice.S*.md"))
    finally:
        hold.set()
        for k, v in old.items():
            setattr(ps, k, v)
        ps.revision_watch.check, ps.threat_model.write_digest = check, digest
    assert took < 15 and late, (took, late)
    skipped = [p for p in doc["probes"].values() if "time limit" in str(p.get("error"))]
    assert len(skipped) > 100 and all(p["state"] == "failed" for p in skipped), len(skipped)
    assert "time limit" in doc["press"]["error"], doc["press"]
    assert "Home-country press sweep: not read" in slices and "time limit" in slices


def test_a_failed_neighbour_query_is_owed_to_the_next_fire():
    now = datetime(2026, 12, 25, 4, 0, tzinfo=timezone.utc)

    def search(query, **k):
        if k["country"] == "AT":
            raise RuntimeError("HTTP 503")
        return {"items": []}
    near = ps.neighbour_sweep("2026-12-25T0355Z-intel", now, 26, region="switzerland", search=search)
    assert near["errors"], near
    assert ps.press_errors({"errors": {"de": "503"}, "neighbours": near}) == {"de": "503", **near["errors"]}
    assert ps.press_errors({"items": [], "neighbours": {"error": "RuntimeError: x"}}) == {"neighbours": "RuntimeError: x"}
    assert ps.press_errors({"items": []}) == {} and "not read" in ps.render_neighbours({"error": "RuntimeError: x"})


def test_an_event_in_its_lead_window_adds_its_terms_in_the_home_languages():
    now = datetime(2026, 12, 25, 4, 0, tzinfo=timezone.utc)
    rec = ps.threat_records.parse('---\nid: EVT-2027-vote\ntype: event\ntitle: "Vote"\ncreated_at: "2026-12-01"\nstarts: "2027-01-05"\n'
                                  'ends: "2027-01-05"\nwhy: "x"\nwatch_terms: ["Volksabstimmung", "WEF"]\n---\n')
    picked = ps.threat_watch_names("r", now, tmap={"pins": [], "watch": []}, searched={"wef": "2026-12-24T03:55:00Z"}, records=[rec])
    assert [(p["name"], p["why"], p["searched"]) for p in picked] == [
        ("Volksabstimmung", "event", None), ("WEF", "event", "2026-12-24T03:55:00Z")], picked
    asked = []

    def search(query, langs, days, count, country, run_id):
        asked.append((country, langs))
        assert query.startswith('("Volksabstimmung" OR "WEF") ('), query
        rows = [("Hackerangriff vor der Volksabstimmung", "Thu, 24 Dec 2026 12:00:00 GMT"),
                ("WEF: das Programm steht", "Thu, 24 Dec 2026 13:00:00 GMT")] if langs == "de" else []
        return {"items": [{"title": t, "published": d} for t, d in rows]}
    with _Profile('  home_region: "switzerland"\n'):
        doc = ps.threat_watch("r", now, 24, names=picked, search=search, resolve=lambda items, budget: None)
    with _Profile('  name: "x"\n'):
        ps.threat_watch("r", now, 24, names=picked, search=lambda q, **k: asked.append(("none", k["country"])) or {}, resolve=None)
    assert asked == [("US", "en"), ("CH", "de"), ("CH", "fr"), ("CH", "it"), ("none", "US")], asked
    assert [i["title"] for i in doc["items"]] == ["Hackerangriff vor der Volksabstimmung"], "a term needs a security word beside it"
    assert "event: Volksabstimmung from 12-18, WEF" in ps.render_threat_watch(doc), ps.render_threat_watch(doc)


class _Profile:
    """A made-up config/org-profile.yaml for one test."""
    def __init__(self, organization: str):
        self.text = "profile_version: 1\norganization:\n" + organization

    def __enter__(self):
        self.dir, self.root = tempfile.TemporaryDirectory(), ps.ROOT
        ps.ROOT = Path(self.dir.name)
        (ps.ROOT / "config").mkdir()
        (ps.ROOT / "config" / "org-profile.yaml").write_text(self.text, encoding="utf-8")

    def __exit__(self, *exc):
        ps.ROOT = self.root
        self.dir.cleanup()


def test_the_shipped_profile_keeps_its_press_edition_and_queries():
    """Byte for byte what v4.157 asked: a change here changes every Swiss fire."""
    with _Profile('  home_region: "switzerland"\n'):
        ed = ps.press_edition()
    assert (ed["country"], ed["hosts"], ed["note"]) == ("CH", (".ch", ".li"), ""), ed
    assert list(ed["queries"].items()) == [
        ("de", "Cyberangriff OR Hackerangriff OR Cyberattacke OR Ransomware OR Datenleck OR Datendiebstahl OR DDoS"),
        ("fr", 'cyberattaque OR piratage OR rançongiciel OR ransomware OR "fuite de données" OR "attaque informatique" OR DDoS'),
        ("it", '"attacco informatico" OR cyberattacco OR ransomware OR "attacco hacker" OR "furto di dati" OR DDoS')], ed


def test_a_fork_gets_its_own_press_from_the_profile():
    def edition(org):
        with _Profile(org):
            ed = ps.press_edition()
        return ed.get("country"), list(ed.get("queries") or {}), ed.get("hosts"), ed.get("note")
    # the home region alone is enough where it is one country
    assert edition('  home_region: "uk"\n') == ("GB", ["en"], (".uk",), "")
    assert edition('  home_region: "us"\n')[:2] == ("US", ["en"])
    # a wider region: the profile names the country, its languages follow
    press = '  home_region: "europe"\n  press:\n    country: "%s"\n    languages: %s\n'
    assert edition(press % ("be", "[]")) == ("BE", ["nl", "fr"], (".be",), "")
    assert edition(press % ("BE", '["fr"]'))[:2] == ("BE", ["fr"]), "the profile's own languages win"
    # an empty block is the shipped default and changes nothing
    assert edition('  home_region: "switzerland"\n  press:\n    country: ""\n    languages: []\n')[:2] == ("CH", ["de", "fr", "it"])
    # a country the table lacks still works when its languages are known
    assert edition(press % ("LI", '["de"]')) == ("LI", ["de"], (".li",), "")


def test_an_unknown_country_falls_back_to_english_and_says_so():
    def edition(org):
        with _Profile(org):
            return ps.press_edition()
    press = '  home_region: "nordics"\n  press:\n    country: "%s"\n    languages: %s\n'
    for org, named in ((press % ("FI", "[]"), "FI"), ('  home_region: "dach"\n', "dach"), (press % ("FI", '["fi"]'), "fi")):
        ed = edition(org)
        assert (ed["country"], list(ed["queries"])) == ("US", ["en"]), ed
        assert named in ed["note"] and "organization.press" in ed["note"], ed["note"]
    # a language without a query is named, the others are searched
    ed = edition(press % ("SE", '["sv", "fi"]'))
    assert (ed["country"], list(ed["queries"])) == ("SE", ["sv"]) and "fi" in ed["note"], ed
    # the note reaches the agent and the console
    with _Profile('  home_region: "dach"\n'):
        doc = ps.press_sweep("r", NOW, 24, search=lambda q, **k: {"items": []}, resolve=lambda i, b: None)
    assert doc["note"] and doc["note"] in ps.render_press(doc), doc
    assert "--country DE|AT" not in ps.render_press(doc), "the neighbour list is Switzerland's"


def test_event_terms_follow_the_profile_and_ask_no_edition_twice():
    now = datetime(2026, 12, 25, 4, 0, tzinfo=timezone.utc)
    picked = [{"name": "Eurovision", "why": "event", "event": "EVT-x", "searched": None}]

    def asked(org):
        out = []

        def search(query, langs, days, count, country, run_id):
            out.append((country, langs))
            row = {"title": "Dataintrång före Eurovision", "published": "Thu, 24 Dec 2026 12:00:00 GMT"}
            return {"items": [row] if langs == "sv" else []}
        with _Profile(org):
            doc = ps.threat_watch("r", now, 24, names=picked, search=search, resolve=lambda i, b: None)
        return out, [i["title"] for i in doc.get("items") or []]
    got, titles = asked('  home_region: "nordics"\n  press:\n    country: "SE"\n    languages: []\n')
    assert got == [("US", "en"), ("SE", "sv")] and titles == ["Dataintrång före Eurovision"], (got, titles)
    assert asked('  home_region: "us"\n')[0] == [("US", "en")]


def test_supplier_names_are_watched_in_the_home_languages_and_read_by_s4():
    now = datetime(2026, 12, 25, 4, 0, tzinfo=timezone.utc)
    surface = {"suppliers": [{"name": "Example Hosting AG", "criticality": "high"}, {"name": "Sample Payroll", "criticality": "low"}]}
    picked = ps.supplier_watch_names("r", surface, {"example hosting": "2026-12-24T03:55:00Z"})
    assert [(p["name"], p["why"], p["searched"]) for p in picked] == [
        ("Example Hosting", "supplier", "2026-12-24T03:55:00Z"), ("Sample Payroll", "supplier", None)], picked
    assert ps.supplier_watch_names("r", {}, {}) == []
    asked = []

    def search(query, langs, days, count, country, run_id):
        asked.append((country, langs))
        assert query.startswith('("Example Hosting" OR "Sample Payroll") (') and ("ransomware" in query.lower()), query
        rows = [("Ransomware bei Example Hosting: Kantone betroffen", "Thu, 24 Dec 2026 12:00:00 GMT"),
                ("Example Hosting baut aus", "Thu, 24 Dec 2026 13:00:00 GMT")] if langs == "de" else []
        return {"items": [{"title": t, "published": d} for t, d in rows]}
    with _Profile('  home_region: "switzerland"\n'):
        doc = ps.threat_watch("r", now, 24, names=picked, search=search, resolve=lambda i, b: None)
    assert asked == [("US", "en"), ("CH", "de"), ("CH", "fr"), ("CH", "it")], asked
    assert [i["title"] for i in doc["items"]] == ["Ransomware bei Example Hosting: Kantone betroffen"], doc["items"]
    text = ps.render_supplier_watch(doc)
    assert text.startswith("## Supplier press watch") and "Example Hosting, Sample Payroll from 12-18" in text and "Kantone betroffen" in text, text
    assert "supplier:<name>" in text and "Active-threat" not in text
    assert ps.render_supplier_watch({"names": [], "error": "HTTP 503"}) == ""
    assert "Supplier press watch: not read" in ps.failed_sweeps("S4", "r", suppliers={"error": "HTTP 503"})
    assert ps.failed_sweeps("S3", "r", suppliers={"error": "HTTP 503"}) == ""


def test_scope_marks_ask_and_never_drop():
    import types
    stub = types.ModuleType("scope_rules")
    stub.load_rules = lambda profile=None: [{"id": "no-mainframe", "match": ["Example Mainframe"]}]
    seen = []

    def match(rules, products, exploited=False, severity=None):
        seen.append((products, exploited, severity))
        if exploited:
            return None
        return rules[0] if all("Example Mainframe" in p for p in products) else None
    stub.match = match
    before = sys.modules.get("scope_rules")
    sys.modules["scope_rules"] = stub
    try:
        hit = ps.scope_matcher()
        items = [{"title": "Example Mainframe 5.1 security update", "link": "https://a.example/1"},
                 {"title": "Example Mainframe zero-day exploited", "link": "https://a.example/2"},
                 {"title": "Other product advisory", "link": "https://a.example/3"},
                 {"title": "Example Mainframe old item", "link": "https://a.example/4", "seen_in": "2026-12-01/x"}]
        titles = [i["title"] for i in items]
        assert ps.mark_scope(items, hit) == 1
        assert [i["title"] for i in items] == titles, "a mark never removes or reorders"
        assert [i.get("scope") for i in items] == ["no-mainframe", None, None, None], items
        assert seen[1][1:] == (True, "critical"), "an exploited title of unknown severity counts as critical"
        rec = {"id": "s", "publisher": "P", "url": "https://a.example/",
               "probe": {"state": "new", "items": items}}
        text = ps.render_slice("S1", [rec], 24)
        assert "security update <https://a.example/1> [scope? no-mainframe]" in text, text
        assert text.count("[scope?") == 1 and "zero-day exploited" in text and "Other product" in text, text
        stub.load_rules = lambda profile=None: []
        assert ps.scope_matcher() is None and ps.mark_scope(items, None) == 0
    finally:
        if before is None:
            sys.modules.pop("scope_rules", None)
        else:
            sys.modules["scope_rules"] = before


def test_scope_marks_with_the_real_rules_module():
    import scope_rules
    rules = [{"id": "no-mainframe", "name": "Example Mainframe", "match": ["Example Mainframe"], "effect": "drop"}]
    load, scope_rules.load_rules = scope_rules.load_rules, lambda *a, **k: rules
    try:
        hit = ps.scope_matcher()
    finally:
        scope_rules.load_rules = load
    items = [{"title": "Example Mainframe 5.1 security update"}, {"title": "Example Mainframe exploited in the wild"},
             {"title": "Gateway update"}]
    assert ps.mark_scope(items, hit) == 1 and items[0]["scope"] == "no-mainframe", items
    assert "never to a critical item" in ps.SCOPE_NOTE


def test_an_oracle_item_linking_another_months_advisory_follows_its_title():
    # 2026-12-15: Oracle's feed linked the December CSPU to cspunov2026.html,
    # which an entry cites, so the source read as quiet
    it = {"title": "Oracle Critical Security Patch Update Advisory - December 2026",
          "link": "https://www.oracle.com/security-alerts/cspunov2026.html", "published": "2026-12-15T13:00Z"}
    ps.oracle_link(it)
    assert it["link"] == "https://www.oracle.com/security-alerts/cspudec2026.html", it
    assert it["feed_link"].endswith("cspunov2026.html")
    q = {"title": "Oracle Critical Patch Update Advisory - January 2027",
         "link": "https://www.oracle.com/security-alerts/cpujan2027.html"}
    ps.oracle_link(q)
    assert "feed_link" not in q, "a matching link is left alone"
    now = ps.datetime(2026, 12, 16, 3, 55, tzinfo=ps.timezone.utc)
    cited = {ps._norm_url("https://www.oracle.com/security-alerts/cspunov2026.html"): "2026-11-18/java4shell"}
    res = ps.assess({"id": "oracle-cpu"}, 26, now, cited, {"items": [dict(it, link=it["feed_link"])]})
    assert res["state"] == "new" and res["items"][0]["link"].endswith("cspudec2026.html"), res


if __name__ == "__main__":
    sys.exit(main())

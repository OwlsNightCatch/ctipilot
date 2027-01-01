#!/usr/bin/env python3
"""Stdlib-only offline self-test for the `source_health.py` walled check.

    python3 tools/test_source_health.py

Makes no network calls: `_content_fetch` is stubbed, so the cases run in a
fresh routine container with no egress budget.

Why this exists: v4.18 gives a `fetch_method: webfetch` record the verdict
`webfetch-only` (handled, action `none`) when the container is walled out of
its host, because the agent-side `WebFetch` tool reads it from outside. The
2026-09-30 audit's verifier showed that the first version counted every shell
marker as a wall, so a 404 or a parked domain on a webfetch record was also
called handled and its `needs-demote` was silenced. These cases pin the split:
a challenge page or a refused transport is a wall, a dead page is not. The
same wall test decides when a documented unreachable `blocked` host
(ssd-disclosure) is a handled coverage gap rather than a recipe to demote.
"""

from __future__ import annotations

import importlib.util
import os
import sys
from datetime import datetime, timezone

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load_module():
    """Import source_health.py by path, it is a script, not a package."""
    path = os.path.join(_HERE, "source_health.py")
    spec = importlib.util.spec_from_file_location("source_health_under_test", path)
    if spec is None or spec.loader is None:  # pragma: no cover
        raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sh = _load_module()
_NOW = datetime(2026, 9, 30, 12, 0, tzinfo=timezone.utc)
_RECORD = {"id": "example", "fetch_method": "webfetch", "url": "https://example.org/news/"}


def _assess(body: str) -> dict:
    """Run the content check on a stubbed read of `body`."""
    real = sh._content_fetch
    sh._content_fetch = lambda s, timeout: ("extract+direct", body, body, [])
    try:
        return sh._content_assess(dict(_RECORD), timeout=1.0, now=_NOW)
    finally:
        sh._content_fetch = real


def _assess_record(body: str, record: dict) -> dict:
    """Same stubbed read as `_assess`, for a caller-supplied source record."""
    real = sh._content_fetch
    sh._content_fetch = lambda s, timeout: ("feed", body, body, [])
    try:
        return sh._content_assess(dict(record), timeout=1.0, now=_NOW)
    finally:
        sh._content_fetch = real


_QUIET_NEWS = "\n".join(
    f"2026-09-29 Regional election results and weather outlook for the weekend, item {i}"
    for i in range(30))


def test_general_news_feed_with_no_security_terms_is_relevant():
    """A quiet-day general-news feed is readable, dated and current: not irrelevant."""
    rec = dict(_RECORD, fetch_method="rss", content_scope="general-news")
    assert _assess_record(_QUIET_NEWS, rec)["content_verdict"] == "relevant"


def test_security_scoped_source_with_no_security_terms_stays_irrelevant():
    """The floor drops only for the declared general-news scope."""
    rec = dict(_RECORD, fetch_method="rss")
    assert _assess_record(_QUIET_NEWS, rec)["content_verdict"] == "irrelevant"


def test_a_titles_only_vendor_feed_is_judged_by_its_own_page():
    """CrowdStrike's feed: product titles, while its category page carries the research."""
    rec = dict(_RECORD, fetch_method="rss", url="https://www.vendor.example/blog/research/",
               rss_url="https://www.vendor.example/blog/feed/")
    real = sh._run_fetch
    sh._run_fetch = lambda argv, timeout: (
        "# Research\nEspionage campaign exploits a zero-day; ransomware threat actors")
    try:
        got = _assess_record(_QUIET_NEWS, rec)
    finally:
        sh._run_fetch = real
    assert got["content_verdict"] == "relevant", got
    assert "espionage" in got["content_terms"], got
    # a feed on another host never borrows the page's verdict
    rec_other = dict(rec, rss_url="https://feeds.elsewhere.example/feed/")
    sh._run_fetch = lambda argv, timeout: "Espionage campaign exploits a zero-day; ransomware"
    try:
        assert _assess_record(_QUIET_NEWS, rec_other)["content_verdict"] == "irrelevant"
    finally:
        sh._run_fetch = real


def test_an_empty_query_feed_is_a_quiet_result_and_an_empty_listing_stays_broken():
    # v4.122 (2026-12-13 retro R5): Red Hat's critical CVEs of three days were
    # none and the feed-shaped answer read as a shell (needs-content-fix).
    body = '{"source": "https://access.redhat.com/hydra/rest/securitydata/cve.json", "items": []}'
    real = sh._content_fetch
    sh._content_fetch = lambda s, timeout: ("health_cmd", body, body, [])
    try:
        quiet = sh._content_assess({"id": "redhat-product-security-cve", "fetch_method": "bridge",
                                    "health_cmd": ["redhat-cve", "--days", "3", "--feed"]}, timeout=1.0, now=_NOW)
        broken = sh._content_assess({"id": "cert-x", "fetch_method": "bridge",
                                     "health_cmd": ["feed", "https://cert.example/rss"]}, timeout=1.0, now=_NOW)
    finally:
        sh._content_fetch = real
    assert quiet["content_verdict"] == "relevant" and quiet["content_empty_result_set"], quiet
    assert broken["content_verdict"] != "relevant", broken


def test_latvian_security_news_is_relevant():
    """CERT.LV's news stream is Latvian: its own vocabulary must count."""
    body = "\n".join(
        f"2026-10-02 CERT.LV kiberdrošības situācija: ievainojamību atklāšana un uzbrukumi, ziņa {i}"
        for i in range(12))
    assert _assess_record(body, dict(_RECORD, fetch_method="bridge"))["content_verdict"] == "relevant"


def test_marker_sets_are_disjoint_and_complete():
    assert not set(sh._CHALLENGE_MARKERS) & set(sh._DEAD_MARKERS)
    assert set(sh._SHELL_MARKERS) == set(sh._CHALLENGE_MARKERS) | set(sh._DEAD_MARKERS)


def test_blocked_transport_is_walled():
    for cls in ("ua-blocked", "bridge-blocked", "reader-quota"):
        assert sh._walled(cls, []), cls


def test_reachable_without_markers_is_not_walled():
    assert not sh._walled("ok", [])
    assert not sh._walled("ok", None)


def test_challenge_page_is_walled():
    c = _assess("<html><title>Just a moment...</title>Checking your browser before accessing</html>")
    assert c["content_verdict"] == "shell", c
    assert sh._walled("ok", c["content_shell_markers"]), c["content_shell_markers"]


def test_dead_page_is_not_walled():
    c = _assess("<html><h1>404 Not Found</h1>The requested URL was not found.</html>")
    assert c["content_verdict"] == "shell", c
    assert c["content_shell_markers"] == ["404 not found"], c["content_shell_markers"]
    assert not sh._walled("ok", c["content_shell_markers"])


def test_parked_domain_is_not_walled():
    c = _assess("<html>This domain is for sale. Buy this domain today.</html>")
    assert c["content_verdict"] == "shell", c
    assert not sh._walled("ok", c["content_shell_markers"]), c["content_shell_markers"]


def test_documented_blocked_host_wall_is_handled():
    assert "ssd-disclosure" in sh.TRANSPORT_BLOCKED_UNREACHABLE
    c = _assess("<html><title>Robot Challenge Screen</title>sgcaptcha</html>")
    assert c["content_verdict"] == "shell", c
    assert sh._blocked_handled("blocked", "ssd-disclosure", c["content_verdict"], 202,
                               c["content_shell_markers"])
    # With an empty reader pool the direct transports return nothing at all
    # (SiteGround answers HTTP 202 with no readable body): still the known wall.
    assert sh._blocked_handled("blocked", "ssd-disclosure", "unreadable", 202, [])


def test_blocked_handling_needs_listing_and_a_wall():
    assert not sh._blocked_handled("blocked", "not-listed", "shell", 202, ["captcha"])
    assert not sh._blocked_handled("jina", "ssd-disclosure", "shell", 202, ["captcha"])
    assert not sh._blocked_handled("blocked", "ssd-disclosure", "relevant", 200, [])
    assert not sh._blocked_handled("blocked", "ssd-disclosure", "unreadable", 404, [])
    c = _assess("<html><h1>404 Not Found</h1></html>")
    assert not sh._blocked_handled("blocked", "ssd-disclosure", c["content_verdict"], 200,
                                   c["content_shell_markers"])


def test_blocked_record_is_probed_without_the_reader():
    calls = []
    real = sh._run_fetch
    sh._run_fetch = lambda argv, timeout: (calls.append(argv), "")[1]
    try:
        transport, text, _, _ = sh._content_fetch(
            {"id": "ssd-disclosure", "fetch_method": "blocked",
             "url": "https://ssd-disclosure.com/advisories/"}, timeout=1.0)
    finally:
        sh._run_fetch = real
    assert transport == "direct" and not text.strip(), (transport, text)
    assert calls == [["url", "https://ssd-disclosure.com/advisories/", "--direct"]], calls


def test_recipe_content_read_retries_once_on_an_empty_answer():
    # 2026-12-13 19:20Z: one empty ransomware-live API answer became a repair order
    calls = []
    answers = iter(["", '{"items": [{"title": "ven0m claims X (CH)"}]}'])
    real, real_sleep = sh._run_fetch, sh.time.sleep
    sh._run_fetch = lambda argv, timeout: (calls.append(argv), next(answers))[1]
    sh.time.sleep = lambda s: None
    try:
        transport, text, _, _ = sh._content_fetch(
            {"id": "ransomware-live", "fetch_method": "api", "url": "https://www.ransomware.live/",
             "health_cmd": ["ransomware-live", "claims", "--feed"]}, timeout=1.0)
    finally:
        sh._run_fetch, sh.time.sleep = real, real_sleep
    assert transport == "health_cmd" and "ven0m" in text, (transport, text)
    assert len(calls) == 2, calls


def test_probe_timeout_raises_the_bridge_budget_only_when_set():
    sh = _load_module()
    assert sh._bridge_timeout({}, 12.0) == 45.0
    assert sh._bridge_timeout({"probe_timeout": 120}, 12.0) == 120.0
    assert sh._bridge_timeout({"probe_timeout": 10}, 12.0) == 45.0
    assert sh._bridge_timeout({"probe_timeout": "bad"}, 12.0) == 45.0


def test_direct_refusal_status_is_a_wall_but_a_404_is_not():
    import types
    real = sh.subprocess.run
    def fake(stderr, rc=1):
        return lambda *a, **k: types.SimpleNamespace(returncode=rc, stdout="", stderr=stderr)
    try:
        sh.subprocess.run = fake("fetch_source: upstream HTTP 403 for https://x.example/")
        assert sh._direct_refused("https://x.example/", timeout=1.0)
        sh.subprocess.run = fake("fetch_source: upstream HTTP 429 for https://x.example/")
        assert sh._direct_refused("https://x.example/", timeout=1.0)
        sh.subprocess.run = fake("fetch_source: upstream HTTP 404 for https://x.example/")
        assert not sh._direct_refused("https://x.example/", timeout=1.0)
        sh.subprocess.run = fake("", rc=0)
        assert not sh._direct_refused("https://x.example/", timeout=1.0)
        sh.subprocess.run = fake("urllib.error.URLError: <urlopen error [Errno 104] Connection reset by peer>")
        assert sh._direct_refused("https://x.example/", timeout=1.0)
        sh.subprocess.run = fake("fetch_source: TimeoutError reading https://x.example/: "
                                 "The read operation timed out")
        assert sh._direct_refused("https://x.example/", timeout=1.0)
        sh.subprocess.run = fake("urllib.error.URLError: <urlopen error timed out>")
        assert not sh._direct_refused("https://x.example/", timeout=1.0)
        sh.subprocess.run = fake("socket.timeout: timed out")
        assert not sh._direct_refused("https://x.example/", timeout=1.0)
    finally:
        sh.subprocess.run = real


def test_webfetch_record_with_refused_browser_ua_is_not_flagged_for_a_bridge():
    """A webfetch record the container UA gets 403 on is handled by the agent-side WebFetch."""
    assert sh._webfetch_reach_wall("webfetch", "ua-blocked", "needs-bridge")
    assert not sh._webfetch_reach_wall("bridge", "ua-blocked", "needs-bridge")
    assert not sh._webfetch_reach_wall("webfetch", "ua-blocked", "none")
    assert not sh._webfetch_reach_wall("webfetch", "client-error", "needs-demote")
    # a 403/429 from a host not on the known list is the same wall (2026-12-06 audit)
    assert sh._webfetch_reach_wall("webfetch", "client-error", "needs-bridge")
    assert not sh._webfetch_reach_wall("rss", "client-error", "needs-bridge")


def test_webfetch_record_with_http_400_is_a_wall_not_a_gone_resource():
    """bfv-verfassungsschutz-de: 400 to the container, the feed reads through WebFetch."""
    action, _ = sh._action("candidate", "webfetch", "client-error", 400)
    assert action == "needs-bridge"
    action, _ = sh._action("candidate", "rss", "client-error", 400)
    assert action == "needs-demote"


def test_javascript_reload_interstitial_counts_as_a_challenge_page():
    """developer.joomla.org serves a 'One moment, please...' reload page to in-container transports."""
    assert "one moment, please" in sh._CHALLENGE_MARKERS
    assert sh._walled("ok", ["one moment, please"])


def test_large_interstitial_with_no_security_vocabulary_is_a_shell():
    """The reload page is thousands of bytes of inline CSS; size alone must not make it relevant."""
    html = ("<html><title>One moment, please...</title><style>" + "a{color:red}" * 900 + "</style>"
            "<script>window.location.reload()</script></html>")
    s = {"id": "joomla-security-centre", "url": "https://developer.joomla.org/x", "fetch_method": "webfetch"}
    orig = sh._content_fetch
    sh._content_fetch = lambda s, timeout: ("extract+direct", html, html, [])
    try:
        res = sh._content_assess(s, timeout=1.0, now=sh.datetime.now(sh.timezone.utc))
    finally:
        sh._content_fetch = orig
    assert res["content_verdict"] == "shell", res
    assert sh._walled("ok", res["content_shell_markers"])


def test_an_undated_listing_is_not_dated_from_its_headlines_or_links():
    """Rbb24's politics listing read as an undated sitemap was called
    stale from a date in an older article's link path."""
    import json as _json
    items = [{"title": f"Regional politics story {i} warnung sicherheit", "published": "",
              "link": f"https://news.example/politik/beitrag/2026/0{1 + i % 6}/0{1 + i % 8}/story-{i}.html"}
             for i in range(12)]
    body = _json.dumps({"source": "sitemap", "count": 12, "dated_by": "none (an HTML listing)",
                        "items": items})
    real = sh._content_fetch
    sh._content_fetch = lambda s, timeout: ("health_cmd", body, body, [])
    try:
        res = sh._content_assess({"id": "listing", "url": "https://news.example/politik/",
                                  "content_scope": "general-news",
                                  "health_cmd": ["sitemap", "https://news.example/politik/"]},
                                 timeout=1.0, now=_NOW)
    finally:
        sh._content_fetch = real
    assert res["newest_item"] is None and res["content_verdict"] == "relevant", res
    # a dated sitemap keeps its item dates
    dated = _json.dumps({"source": "sitemap", "count": 12, "dated_by": "lastmod",
                         "items": [dict(i, published="2026-03-0%d" % (1 + n % 9)) for n, i in enumerate(items)]})
    sh._content_fetch = lambda s, timeout: ("health_cmd", dated, dated, [])
    try:
        res = sh._content_assess({"id": "listing", "url": "https://news.example/politik/",
                                  "content_scope": "general-news",
                                  "health_cmd": ["sitemap", "https://news.example/politik/"]},
                                 timeout=1.0, now=_NOW)
    finally:
        sh._content_fetch = real
    assert res["newest_item"] is not None and res["content_verdict"] == "stale", res


def test_dump_state_one_record_per_line_round_trips():
    import json as _json
    state = {"schema_version": 4, "schema": "x", "last_updated": "2026-12-02T04:00:00Z",
             "last_full_sweep": "2026-12-02T04:00:00Z", "history_cap": 12,
             "runs": [{"fetched_at": "2026-12-02T04:00:00Z", "by_class": {"ok": 2},
                       "flagged": ["b"]}],
             "latest": {"a": {"id": "a", "action": "none", "content_terms": ["cve", "ü"]},
                        "b": {"id": "b", "action": "needs-bridge"}}}
    text = sh.dump_state(state)
    assert _json.loads(text) == state, "round trip changed the data"
    lines = text.splitlines()
    assert sum(1 for ln in lines if ln.lstrip().startswith('"a": {')) == 1
    assert sum(1 for ln in lines if ln.lstrip().startswith('"b": {')) == 1
    assert len(lines) == 14, len(lines)


def test_a_fires_sweep_has_a_budget_and_the_probe_is_the_bridges_browser():
    """A fire passes --if-older-than and no budget, inside a 600 s call. The
    workflow and a hand run name their own, or none."""
    import contextlib
    import io
    import tempfile
    from pathlib import Path

    class Pool:
        def __init__(self, max_workers):
            pass

        def submit(self, *a):
            return object()

        def shutdown(self, **k):
            pass
    saved, argv = {k: getattr(sh, k) for k in ("SOURCES_JSON", "STATE_JSON", "ThreadPoolExecutor", "wait")}, sys.argv
    waits: list = []
    with tempfile.TemporaryDirectory() as d:
        try:
            sh.SOURCES_JSON, sh.STATE_JSON = Path(d) / "sources.json", Path(d) / "health.json"
            sh.SOURCES_JSON.write_text('{"sources": [{"id": "a", "url": "https://a.example/", "status": "active"}]}')
            sh.ThreadPoolExecutor = Pool
            sh.wait = lambda futs, timeout, return_when: waits.append(timeout) or (set(), futs)
            for flags in (["--if-older-than", "20"], [], ["--if-older-than", "20", "--budget", "9"]):
                sys.argv = ["source_health.py", "--dry-run", *flags]
                with contextlib.redirect_stdout(io.StringIO()):
                    assert sh.main() == 0
        finally:
            sys.argv = argv
            for k, v in saved.items():
                setattr(sh, k, v)
    assert sh.FIRE_BUDGET - 5 < waits[0] <= sh.FIRE_BUDGET and waits[1] is None and 4 < waits[2] <= 9, waits
    assert 300 <= sh.FIRE_BUDGET <= 480, sh.FIRE_BUDGET
    import fetch_source
    assert sh.DESKTOP_UA == fetch_source.BROWSER_UA and sh.BROWSER_CLIENT_HINTS == fetch_source.BROWSER_CLIENT_HINTS


def test_compact_run_keeps_counts_and_flagged_ids():
    run = {"fetched_at": "t", "by_class": {"ok": 1}, "by_action": {"none": 1, "needs-bridge": 1},
           "by_verdict": {"relevant": 2},
           "results": [{"id": "a", "action": "none"}, {"id": "b", "action": "needs-bridge"}]}
    c = sh._compact_run(run)
    assert "results" not in c
    assert c["flagged"] == ["b"] and c["by_action"]["needs-bridge"] == 1
    assert sh._compact_run(c) == c, "compacting twice must be stable"


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
        except AssertionError as e:
            failed += 1
            print(f"FAIL {t.__name__}: {e}")
        except Exception as e:  # noqa: BLE001, a crash is a failure too
            failed += 1
            print(f"ERROR {t.__name__}: {type(e).__name__}: {e}")
        else:
            print(f"ok   {t.__name__}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())


#!/usr/bin/env python3
"""Offline self-test of `vuln_feeds.py` (ENISA's EUVD, Microsoft's update guide, GitHub's reviewed
advisories) and of `poc` in `vuln_sources.trim`.

    python3 tools/test_vuln_feeds.py

tools/fixtures/vuln/feed-*.json are answers of the three sources of 2026-12-27, cut to a few records
and to the fields that are read. No test uses the network.
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vuln_feeds as vf  # noqa: E402
import vuln_sources as vs  # noqa: E402

DATA = Path(__file__).resolve().parent / "fixtures" / "vuln"
EUVD, MSRC, GITHUB = (json.loads((DATA / f"feed-{n}.json").read_text(encoding="utf-8")) for n in ("euvd", "msrc", "github"))
NOW = datetime(2026, 12, 27, 11, 0, tzinfo=timezone.utc)
CURSOR = "2026-12-26T20:00:00Z"
READERS = {"euvd": vf.euvd, "msrc": vf.msrc, "github": vf.github}
KEYS = {"exploited", "since", "poc", "score", "way", "ref", "title", "vendor", "product", "pub", "mod", "gone", "src",
        "ghsa", "no_action", "vector"}  # the last three are additions to the interface, see the module's docstring


@contextlib.contextmanager
def answering(answer):
    """Every page comes from `answer(address, parameters)`: a document, bytes, (document, headers) or an error."""
    asked, before = [], (vs.fetch, vf._github_get)

    def fetch(url, limit=0, headers=None):
        parts = urllib.parse.urlsplit(url)
        q = dict(urllib.parse.parse_qsl(parts.query))
        asked.append((url, q, headers or {}, limit))
        got = answer(url, q)
        if isinstance(got, Exception):
            raise got
        got, said = got if isinstance(got, tuple) else (got, {})
        return 200, said, got if isinstance(got, bytes) else json.dumps(got).encode()
    vs.fetch = vf._github_get = fetch
    try:
        yield asked
    finally:
        vs.fetch, vf._github_get = before


def euvd_page(url, q, doc=EUVD):
    if q.get("exploited"):
        return doc["exploited"] if q["page"] == "0" else {"items": [], "total": doc["exploited"]["total"]}
    page = int(q["page"])
    return doc["scores"][page] if page < len(doc["scores"]) else {"items": [], "total": doc["scores"][0]["total"]}


RECORDED = {"euvd": euvd_page, "msrc": lambda u, q: MSRC, "github": lambda u, q: GITHUB}


def read(name, answer=None, cursor=CURSOR, **k):
    with answering(answer or RECORDED[name]) as asked:
        got = READERS[name](cursor, NOW, **k)
    return got, asked


def refused(name, answer, *needles):
    try:
        got, _ = read(name, answer)
    except vs.SourceError as exc:
        assert all(n in str(exc) for n in needles), f"{name}: {exc}"
    else:
        raise AssertionError(f"{name}: no error, but {got}")


# --- what each source says ----------------------------------------------------

def test_euvd_gives_score_way_and_who_exploits():
    got, asked = read("euvd")
    assert got["CVE-2026-160167"] == {
        "src": "euvd", "score": [6.9, "4.0", "euvd"], "way": "NNN", "vector": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:L/VA:L/SC:N/SI:N/SA:N/E:P", "vendor": "TastSong", "product": "CrazyCar",
        "title": got["CVE-2026-160167"]["title"], "pub": "2026-12-27", "mod": "2026-12-27"}, got["CVE-2026-160167"]
    assert "ref" not in got["CVE-2026-160167"], "a database of flaws is not the vendor's advisory"
    assert got["CVE-2026-16040"]["mod"] == "2026-12-27" and not {"score", "way", "vendor"} & set(got["CVE-2026-16040"]), "0.0 without a version is no score, `Unknown` no vendor"
    hit = got["CVE-2026-125615"]
    assert hit["exploited"] == ["euvd"] and hit["since"] == "2026-12-23" and hit["score"] == [9.3, "4.0", "euvd"]
    assert sum("exploited" in m for m in got.values()) == EUVD["exploited"]["total"] == 3
    assert all(set(m) <= KEYS and m["src"] == "euvd" for m in got.values())


def test_euvd_exploited_flaws_are_asked_by_change_and_without_a_score():
    """An old flaw that somebody starts to exploit has an old day of publication."""
    _, asked = read("euvd")
    q = [q for _, q, _, _ in asked if q.get("exploited")]
    assert len(q) == 1 and "fromUpdatedDate" in q[0] and "fromDate" not in q[0] and "fromScore" not in q[0]
    assert q[0]["fromUpdatedDate"] == "2026-12-20", "a week back: the flag may arrive later than the change"
    assert all("fromScore" not in q for _, q, _, _ in asked)
    old = [i for i in EUVD["exploited"]["items"] if "2024" in i["datePublished"]]
    assert len(old) == 1 and vf.CVE.findall(old[0]["aliases"])[0] in read("euvd")[0]


def test_euvd_catches_up_after_a_long_gap():
    """The service refuses a caller after some 190 pages. A cursor of last month must not ask for more each day."""
    _, asked = read("euvd", cursor="2026-11-27T00:00:00Z")
    assert [q.get("fromDate") or q["fromUpdatedDate"] for _, q, _, _ in asked] == ["2026-11-26", "2026-12-25", "2026-12-25"]


def test_euvd_reads_the_second_page_and_stops_at_what_was_read():
    got, asked = read("euvd")
    assert [q["page"] for _, q, _, _ in asked if not q.get("exploited")] == ["0", "1"]
    assert got["CVE-2026-160414"]["score"][0] >= 9 and got["CVE-2026-160415"]["score"][0] >= 9
    got, asked = read("euvd", cursor="2026-12-27T10:30:00Z")
    assert [q["page"] for _, q, _, _ in asked if not q.get("exploited")] == ["0", "1"], "six hours of overlap reach to 04:30"
    doc = copy.deepcopy(EUVD)
    doc["scores"][0]["items"][1]["dateUpdated"] = "Dec 26, 2026, 10:00:00 AM"
    got, asked = read("euvd", lambda u, q: euvd_page(u, q, doc), cursor="2026-12-27T10:30:00Z")
    assert [q["page"] for _, q, _, _ in asked if not q.get("exploited")] == ["0"], "newest change first: the rest was read"
    doc["scores"][0]["items"].reverse()
    _, asked = read("euvd", lambda u, q: euvd_page(u, q, doc), cursor="2026-12-27T10:30:00Z")
    assert [q["page"] for _, q, _, _ in asked if not q.get("exploited")] == ["0", "1"], "in another order every page is read"


def test_a_mark_keeps_the_vector_of_its_score_as_the_source_writes_it():
    """For the facts of a CVE (tools/vuln_facts.py): the vector stands beside the score it belongs to, and no score is made from one."""
    assert vf._score(9.8, "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", "euvd") == {"score": [9.8, "3.1", "euvd"], "way": "NNN", "vector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"}
    for bad in ("CVSS:3.1/AV:N; rm -rf /", "CVSS:3.1/AV:N/<b>", "A" * 201, "CVSS:3.1/AV:N\u202e", None, 7, ["CVSS:3.1/AV:N"]):
        got = vf._score(7.5, bad, "cna")
        assert got["score"][0] == 7.5 and got["vector"] == "", (bad, got)
    assert vf._score(0, "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", "cna") == {} and vf._score("x", "", "cna") == {}, "a vector alone is no score"
    got = read("euvd")[0]
    assert all(set(m) <= KEYS and ("vector" not in m or "score" in m) for m in got.values()), "a mark without a score has no vector"


def test_msrc_gives_exploitation_and_its_own_score():
    got, asked = read("msrc")
    row = got["CVE-2026-142748"]
    assert row == {"src": "msrc", "exploited": ["msrc"], "score": [9.8, "3.1", "cna"], "way": "NNN", "vector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H/E:F/RL:O/RC:C", "vendor": "Microsoft", "product": ".NET Framework",
                   "title": ".NET Framework Remote Code Execution Vulnerability", "pub": "2026-12-08", "mod": "2026-12-23",
                   "ref": "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748"}, row
    assert "since" not in row, "a revision for another reason is not the day it was exploited"
    assert "exploited" not in got["CVE-2026-125148"] and got["CVE-2026-125148"]["no_action"] is True, "a cloud service Microsoft fixes alone"
    assert "no_action" not in row and all(set(m) <= KEYS for m in got.values()) and len(got) == 4
    assert asked[0][2].get("Accept") == "application/json", "with a wildcard the service answers in XML"


def test_msrc_detected_counts_and_another_authors_flaw_brings_only_that():
    doc = copy.deepcopy(MSRC)
    doc["value"][2]["latestSoftwareRelease"] = "Exploitation Detected"
    doc["value"][0].update(issuingCna="Chrome", cveTitle="Chromium: a flaw")
    got, _ = read("msrc", lambda u, q: doc)
    assert got["CVE-2026-125148"]["exploited"] == ["msrc"]
    assert got["CVE-2026-142748"] == {"src": "msrc", "exploited": ["msrc"], "mod": "2026-12-23"}, "Microsoft is not the author of this one"


def test_msrc_looks_two_days_behind_the_cursor():
    """Every revision is stamped 08:00 in Redmond, also one that appears hours later."""
    _, asked = read("msrc", cursor="2026-12-08T17:00:00Z")
    assert "latestRevisionDate gt 2026-12-06T17:00:00Z" in asked[0][1]["$filter"] and "isMariner eq false" in asked[0][1]["$filter"]


def test_msrc_reads_the_second_page_and_wants_every_row():
    rows = [dict(MSRC["value"][0], cveNumber=f"CVE-2099-{10000 + i}") for i in range(620)]

    def pages(url, q, n=620):
        return {"@odata.count": n, "value": rows[int(q["$skip"]):int(q["$skip"]) + 500]}
    got, asked = read("msrc", pages)
    assert len(got) == 620 and [q["$skip"] for _, q, _, _ in asked] == ["0", "500"]
    refused("msrc", lambda u, q: pages(u, q, 900), "620 of 900")
    assert read("msrc", lambda u, q: {"@odata.count": 0, "value": []})[0] == {}, "a quiet day that says so"


def test_github_keeps_an_advisory_without_a_cve():
    got, asked = read("github")
    assert got["GHSA-xjv7-6w92-42r7"] == {
        "src": "github", "score": [6.9, "4.0", "cna"], "way": "NNN", "vector": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N", "product": "pip:marimo", "title": "marimo vulnerable to proxy abuse of /mpl/{port}/",
        "ref": "https://github.com/advisories/GHSA-xjv7-6w92-42r7", "pub": "2025-10-01", "mod": "2026-12-27"}, got["GHSA-xjv7-6w92-42r7"]
    q = asked[0][1]
    assert q["type"] == "reviewed" and q["sort"] == "updated" and q["modified"] == ">=2026-12-26T19:00:00Z" and "severity" not in q
    assert "Authorization" not in asked[0][2]


def test_github_gives_a_cve_its_word_and_not_a_score():
    got, _ = read("github")
    row = got["CVE-2026-138383"]
    assert row["ghsa"] == ["GHSA-9fgc-pq3h-6vf8"] and row["product"] == "go:github.com/forceu/gokapi" and "GHSA-9fgc-pq3h-6vf8" not in got
    assert not {"score", "way"} & set(row), "GitHub is the author of a GHSA row only"
    row = got["CVE-2026-135352"]
    assert row["ghsa"] == ["GHSA-xgmw-vgg5-rr4v"] and "gone" not in row, "a title that names one CVE"
    assert "GHSA-xgmw-vgg5-rr4v" not in got and "GHSA-g4r6-w5jw-q3j6" not in got


def test_github_withdrawn_sets_gone_and_two_cves_in_a_title_are_no_cve():
    got, _ = read("github")
    assert got["GHSA-g8g5-48h4-5r8h"]["gone"] == "2026-12-23"
    assert [k for k, m in got.items() if "gone" in m] == ["GHSA-g8g5-48h4-5r8h"]
    doc = copy.deepcopy(GITHUB)
    doc[3]["summary"] += " and CVE-2026-1111"
    assert "GHSA-xgmw-vgg5-rr4v" in read("github", lambda u, q: doc)[0]
    doc[3].update(summary="A flaw", identifiers=[{"type": "CVE", "value": "CVE-2026-2222"}])
    assert "CVE-2026-2222" in read("github", lambda u, q: doc)[0]


def test_github_two_advisories_of_one_cve_are_one():
    doc = copy.deepcopy(GITHUB)
    doc[1]["cve_id"] = "CVE-2026-138383"
    row = read("github", lambda u, q: doc)[0]["CVE-2026-138383"]
    assert row["ghsa"] == ["GHSA-9fgc-pq3h-6vf8", "GHSA-xjv7-6w92-42r7"] and row["pub"] == "2025-10-01" and row["mod"] == "2026-12-27"


def test_github_follows_the_link_of_the_next_page_and_no_other_address():
    link = "https://api.github.com/advisories?type=reviewed&after=abc"

    def pages(url, q):
        return GITHUB[2:] if q.get("after") else (GITHUB[:2], {"link": f'<{link}>; rel="next"'})
    got, asked = read("github", pages)
    assert len(got) == 4 and [u for u, *_ in asked][1] == link
    refused("github", lambda u, q: (GITHUB[:2], {"link": '<https://a.example/x?after=1>; rel="next"'}), "next page")
    refused("github", lambda u, q: (GITHUB[:2], {"link": f'<{link}>; rel="next"'}), "pages")
    refused("github", lambda u, q: [] if q.get("after") else (GITHUB[:2], {"link": f'<{link}>; rel="next"'}), "empty")
    assert read("github", lambda u, q: [])[0] == {}, "nothing changed since the last read"


# --- what is no answer --------------------------------------------------------

def test_a_bad_answer_raises_at_each_source():
    for name in READERS:
        refused(name, lambda u, q: vs.SourceError(f"{u}: HTTP 403"), "HTTP 403")
        whole = json.dumps(RECORDED[name]("", {"page": "0"})).encode()
        for body in (b"", whole[:len(whole) // 2], b"<html>try later</html>", b"\xff\xfe", b"[" * 100000, b"null", b"7", b'{"error": "x"}', b'["x"]', b'[null]'):
            refused(name, lambda u, q: body)
    refused("euvd", lambda u, q: {"items": [], "total": 0}, "empty")
    refused("euvd", lambda u, q: {"items": EUVD["scores"][0]["items"], "total": 9} if q["page"] == "0" else {"items": [], "total": 9}, "empty")
    refused("msrc", lambda u, q: {"value": MSRC["value"]}, "count")


def test_a_changed_shape_raises_at_each_source():
    def without(doc, key):
        if isinstance(doc, dict):
            return {k: without(v, key) for k, v in doc.items() if k != key}
        return [without(v, key) for v in doc] if isinstance(doc, list) else doc
    for name, keys in (("euvd", ("id", "aliases", "datePublished", "dateUpdated", "baseScore", "total", "items")),
                       ("msrc", ("cveNumber", "exploited", "latestRevisionDate", "value")),
                       ("github", ("ghsa_id", "cve_id", "withdrawn_at", "updated_at", "published_at", "summary"))):
        for key in keys:
            refused(name, lambda u, q: without(RECORDED[name](u, q), key))
    refused("euvd", lambda u, q: euvd_page(u, {k: v for k, v in q.items() if k != "exploited"}), "exploited")  # the word is ignored: not every flaw is exploited
    doc = copy.deepcopy(MSRC)
    doc["value"][0]["exploited"] = True
    refused("msrc", lambda u, q: doc)


def test_one_damaged_record_among_many_costs_one_record():
    doc = {"@odata.count": 40, "value": [dict(MSRC["value"][0], cveNumber=f"CVE-2099-{10000 + i}") for i in range(39)] + [{"cveNumber": None}]}
    assert len(read("msrc", lambda u, q: doc)[0]) == 39


def test_a_reading_ends_in_time_and_after_a_bound_of_pages():
    before, clock = vf.time.monotonic, [0.0]
    vf.time.monotonic = lambda: clock[0]
    try:
        def slow(url, q):
            clock[0] += 16
            return euvd_page(url, q)
        refused("euvd", slow, "30 seconds")
        assert len(read("euvd", slow, limit=300)[0]) == 7, "the first filling has more time"
    finally:
        vf.time.monotonic = before
    refused("euvd", lambda u, q: {**EUVD["scores"][0], "total": 480000}, "480000")


def test_a_busy_service_is_asked_again():
    n, before, slept = [0], vf.time.sleep, []
    vf.time.sleep = slept.append

    def busy(url, q):
        n[0] += 1
        return vs.SourceError(f"{url}: HTTP 429") if n[0] in (1, 2) else euvd_page(url, q)
    try:
        assert len(read("euvd", busy)[0]) == 7 and slept == [2, 4]
        refused("euvd", lambda u, q: vs.SourceError("x: HTTP 429"), "HTTP 429")
    finally:
        vf.time.sleep = before


# --- GitHub's token and its refusals ------------------------------------------

SECRET = "not-a-real-token.for_the-test"
REFUSED = json.loads((DATA / "feed-github-refused.json").read_text(encoding="utf-8"))


@contextlib.contextmanager
def github_answers(answer, **env):
    """One layer lower: `urlopen` gives `answer(request)`. Yields the requests. No token but those in `env`, and
    this deployment is on GitHub unless `env` says otherwise."""
    asked, before = [], urllib.request.urlopen
    env = {"CTIPILOT_GITHUB_REPO": "owner/name", **env}
    had = {k: os.environ.pop(k, None) for k in {"CTIPILOT_GITHUB_TOKEN", "GITHUB_TOKEN", "GH_TOKEN", *env}}

    def urlopen(req, timeout=0):
        asked.append(req)
        return answer(req)
    urllib.request.urlopen = urlopen
    os.environ.update(env)
    try:
        yield asked
    finally:
        urllib.request.urlopen = before
        for k, v in had.items():
            os.environ.pop(k, None)
            if v is not None:
                os.environ[k] = v


class Answer(io.BytesIO):
    headers = {"Content-Type": "application/json"}


def advisories(req):
    return Answer(json.dumps(GITHUB).encode())


def refusing(name):
    def answer(req):
        case = REFUSED[name]
        raise urllib.error.HTTPError(req.full_url, case["status"], "x", case["headers"], io.BytesIO(json.dumps(case["body"]).encode()))
    return answer


def failure(answer, **env):
    with github_answers(answer, **env) as asked:
        try:
            vf.github(CURSOR, NOW)
        except vs.SourceError as exc:
            return exc, asked
    raise AssertionError("no error")


def test_the_token_goes_to_github_and_nowhere_else():
    sent = lambda req: req.get_header("Authorization")  # noqa: E731
    for env, want in (({"GITHUB_TOKEN": SECRET}, SECRET), ({"GH_TOKEN": SECRET}, SECRET), ({"GITHUB_TOKEN": "first", "GH_TOKEN": SECRET}, "first"),
                      ({"GITHUB_TOKEN": "", "GH_TOKEN": SECRET}, SECRET), ({"GITHUB_TOKEN": SECRET + "\n"}, SECRET),
                      ({"GITHUB_TOKEN": "", "GH_TOKEN": ""}, None), ({}, None), ({"GITHUB_TOKEN": "a\r\nX-Other: b"}, None)):
        with github_answers(advisories, **env) as asked:
            got = vf.github(CURSOR, NOW)
        assert [sent(q) for q in asked] == [want and f"Bearer {want}"], env.keys()
        assert SECRET not in json.dumps(got)
    with github_answers(advisories, GITHUB_TOKEN=SECRET) as asked:
        for url in ("https://a.example/advisories", "https://github.com/advisories", "https://api.github.com.a.example/x", "https://api.github.com@a.example/x",
                    "https://x.api.github.com/", "http://api.github.com/advisories", "https://api.github.com:8443/x"):
            vf._github_get(url, 5, {})
        assert [sent(q) for q in asked] == [None] * 7
        vf._github_get("https://api.github.com/advisories", 5, {})
        assert sent(asked[-1])
        on = urllib.request.HTTPRedirectHandler().redirect_request(asked[-1], None, 302, "x", {}, "https://a.example/x")
        assert sent(on) is None and on.get_header("User-agent") == vs.AGENT, "a redirect leaves it behind"


def test_our_own_name_wins_and_theirs_count_on_github_only():
    own, theirs = "CTIPILOT_GITHUB_TOKEN", {"GITHUB_TOKEN": "theirs", "GH_TOKEN": "theirs-too"}
    for env, want in (({own: SECRET}, SECRET), ({own: SECRET, **theirs}, SECRET), ({own: "", **theirs}, "theirs"),
                      ({own: "a\r\nX-Other: b", **theirs}, None),   # a broken one is seen, not replaced
                      ({"CTIPILOT_GITHUB_REPO": "none", **theirs}, None), ({"CTIPILOT_GITHUB_REPO": "none", own: SECRET, **theirs}, SECRET),
                      ({"CTIPILOT_GITHUB_REPO": "no repository", **theirs}, None)):   # a config nobody can read is no yes
        with github_answers(advisories, **env) as asked:
            got = vf.github(CURSOR, NOW)
        assert got and [q.get_header("Authorization") for q in asked] == [want and f"Bearer {want}"], sorted(env)
        assert SECRET not in json.dumps(got) and "theirs" not in json.dumps(got)


def test_the_config_decides_whether_theirs_count():
    import branding_config
    saved = branding_config.load_branding
    try:
        for repo, want in (("owner/name", "Bearer theirs"), ("", None)):
            branding_config.load_branding = lambda *a, v=repo, **k: {"site": {"github_repo": v}}
            with github_answers(advisories, CTIPILOT_GITHUB_REPO="", GITHUB_TOKEN="theirs") as asked:
                vf.github(CURSOR, NOW)
            assert [q.get_header("Authorization") for q in asked] == [want], repo
        shipped = saved(Path(__file__).resolve().parents[1] / "nowhere.yaml")
        assert shipped["site"]["github_repo"], "by default the watch of GitHub's runner sends the token of its job"
    finally:
        branding_config.load_branding = saved


def test_the_other_sources_never_get_the_token():
    page = {"euvdservices.enisa.europa.eu": lambda q: euvd_page("", q), "api.msrc.microsoft.com": lambda q: MSRC}

    def answer(req):
        at = urllib.parse.urlsplit(req.full_url)
        return Answer(json.dumps(page[at.hostname](dict(urllib.parse.parse_qsl(at.query)))).encode())
    with github_answers(answer, CTIPILOT_GITHUB_TOKEN=SECRET, GITHUB_TOKEN=SECRET, GH_TOKEN=SECRET) as asked:
        assert vf.euvd(CURSOR, NOW) and vf.msrc(CURSOR, NOW)
    assert len(asked) == 4 and not any(q.get_header("Authorization") for q in asked)


def test_the_token_is_in_no_error():
    def broken(req):
        raise ValueError(f"Invalid header value {req.get_header('Authorization')!r}")
    for name in ("GITHUB_TOKEN", "CTIPILOT_GITHUB_TOKEN"):
        assert "[masked]" in str(failure(broken, **{name: SECRET})[0])
        for answer in (broken, *map(refusing, REFUSED)):
            exc, asked = failure(answer, **{name: SECRET})
            assert asked[0].get_header("Authorization") and SECRET not in str(exc) and SECRET not in repr(exc)


def test_github_not_reachable_from_a_cloud_container():
    exc, asked = failure(refusing("policy"))
    assert type(exc) is vf.NotReachable and "not reachable from this place" in str(exc) and len(asked) == 1


def test_github_limit_says_when_it_resets():
    exc, asked = failure(refusing("limit"))
    assert type(exc) is vf.RateLimited and exc.until == "2026-12-27T12:40:00Z" and exc.until in str(exc) and len(asked) == 1
    before, vf.time.time = vf.time.time, lambda: 1798372800  # 2026-12-27T12:00:00Z
    try:
        assert failure(refusing("secondary"))[0].until == "2026-12-27T12:01:00Z", "its own wait, not the reset of the other limit"
    finally:
        vf.time.time = before
    for headers in ({}, {"Retry-After": "soon"}, {"X-RateLimit-Remaining": "0"}, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "9" * 30}):
        exc = vf._refusal(429, {k.lower(): v for k, v in headers.items()}, b"")
        assert type(exc) is vf.RateLimited and exc.until == "" and "does not say" in str(exc), headers


def test_any_other_failure_of_github_is_neither():
    exc, _ = failure(refusing("other"))
    assert type(exc) is vs.SourceError and str(exc) == "GitHub: HTTP 403"
    assert type(vf._refusal(502, {}, b"\xff<html>")) is vs.SourceError

    def cut(req):
        got = advisories(req)
        got.headers = {"Content-Length": "9999999"}
        return got
    for answer in (cut, lambda req: Answer(b"<html>")):
        assert type(failure(answer)[0]) is vs.SourceError


# --- the cursor ---------------------------------------------------------------

def test_a_title_keeps_its_signs_and_says_that_it_was_cut():
    long = "Thing <= 1.7.1 lets an attacker without an account send a <b class=x>request</b> to the management page that runs arbitrary commands on the host"
    want = "Thing <= 1.7.1 lets an attacker without an account send a request to the management page that runs arbitrary commands…"
    e, m, g = copy.deepcopy(EUVD), copy.deepcopy(MSRC), copy.deepcopy(GITHUB)
    for page in (e["exploited"], *e["scores"]):
        for it in page["items"]:
            it["description"] = long
    for x in m["value"]:
        x["cveTitle"] = long
    for x in g:
        x["summary"] = long
    for name, answer in (("euvd", lambda u, q: euvd_page(u, q, e)), ("msrc", lambda u, q: m), ("github", lambda u, q: g)):
        titles = {r["title"] for r in read(name, answer)[0].values() if r.get("title")}
        assert titles == {want}, (name, titles)
    assert vf._text("n/a", "title") == "" and vf._text("Thing <v2.0 and >v1", "title") == "Thing < v2.0 and >v1"
    assert vf._text("word " * 40, "product") == ("word " * 16).strip(), "a name gets no mark, it is compared"


def test_the_cursor_may_be_missing_a_time_or_a_text():
    for cursor in ("", None):
        assert read("github", cursor=cursor)[1][0][1]["modified"] == ">=2026-12-25T10:00:00Z", "two days at the first read"
    assert read("github", cursor=datetime(2026, 12, 26, 20, 0, tzinfo=timezone.utc))[1][0][1]["modified"] == ">=2026-12-26T19:00:00Z"
    assert read("github", cursor="2027-05-01T00:00:00Z")[1][0][1]["modified"] == ">=2026-12-27T10:00:00Z", "a cursor from the future reads from now"
    try:
        read("github", cursor="yesterday")
    except vs.SourceError:
        pass
    else:
        raise AssertionError("no error")


def test_the_requests_name_nobody():
    for name in READERS:
        for url, _, headers, limit in read(name)[1]:
            assert url.startswith(("https://euvdservices.enisa.europa.eu/api/search?", "https://api.msrc.microsoft.com/sug/", "https://api.github.com/advisories?"))
            assert set(headers) <= {"Accept"} and 0 < limit <= 30


# --- text from outside --------------------------------------------------------

def test_hostile_text_is_cut():
    bad = "\x1b]8;;x\x07 \u202e<script>alert(1)</script>" + "A" * 10240
    e, m, g = copy.deepcopy(EUVD), copy.deepcopy(MSRC), copy.deepcopy(GITHUB)
    e["scores"][0]["items"][0].update(description=bad, references=f"https://tastsong.example/{bad}")
    e["scores"][0]["items"][0]["enisaIdVendor"][0]["vendor"]["name"] = bad
    e["scores"][0]["items"][0]["enisaIdProduct"][0]["product"]["name"] = bad
    m["value"][0].update(cveTitle=bad, tag=bad)
    g[1].update(summary=bad, html_url="javascript:alert(1)")
    g[1]["vulnerabilities"][0]["package"]["name"] = bad
    for row in (read("euvd", lambda u, q: euvd_page(u, q, e))[0]["CVE-2026-160167"], read("msrc", lambda u, q: m)[0]["CVE-2026-142748"],
                read("github", lambda u, q: g)[0]["GHSA-xjv7-6w92-42r7"]):
        assert len(row["title"]) <= 120 and len(row["product"]) <= 80 and len(row.get("vendor", "")) <= 60 and len(row.get("ref", "")) <= 200
        text = json.dumps(row, ensure_ascii=False)
        assert not vs.UNSAFE.search(text) and "<script" not in text and "javascript" not in text, text[:300]
    g[1].update(ghsa_id="GHSA-../../x")
    refused("github", lambda u, q: g)
    for score in (99, "NaN", "inf", True, -1, None):
        m["value"][0].update(baseScore=score)
        assert "score" not in read("msrc", lambda u, q: m)[0]["CVE-2026-142748"], score


def test_an_address_holds_no_substitution_quote_bracket_or_hidden_character():
    good = "https://vendor.example/a;v=1/b_(c)?x=1&y=2#z"
    assert vf._url(good) == good and re.fullmatch(vs.WEB + "{4,400}", good)
    # these stay, real addresses have them, so the quotes on a command line are still needed
    assert all(vf._url(f"https://a.example/{x}") for x in (";id", "&id", "a)b", "x*"))
    for bad in ("https://a.example/$(id)", "https://a.example/`id`", "https://a.example/x|sh", "https://a.example/;{id,-a}", "https://a.example/x\\y",
                "https://a.example/x](javascript:alert(1))", "https://a.example/x\n- row", "https://a.example/ x", "https://a.example/a'b", "https://a.example/a\u202egpj.exe",
                "https://a.example/a\u200bb", "https://ex\u0430mple.org/a", "https://a.example/a\x07b", "javascript:alert(1)",
                "data:text/html,x", "file:///etc/passwd", "//a.example/x", None, 7):
        assert vf._url(bad) == "" and not re.fullmatch(vs.WEB + "{4,400}", str(bad)), bad


def test_a_day_is_a_real_day_in_plain_digits():
    for text, want in (("2026-12-27T10:00:00Z", "2026-12-27"), ("2026-12-27", "2026-12-27"), ("\uff12\uff10\uff12\uff16-01-02", ""), ("2026-99-99", ""),
                       ("0001-01-01T00:00:00", "0001-01-01"), ("2026-02-30", ""), ("2026-12-271", ""), ("../../../etc", ""), ("", ""), (None, "")):
        assert vs._day(text) == want, text


def test_the_way_in_from_every_version_of_a_vector():
    for vector, want in (("CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H", "NNR"), ("CVSS:4.0/AV:A/AC:L/AT:N/PR:H/UI:P/VC:H", "AHP"),
                         ("AV:N/AC:L/Au:N/C:C/I:C/A:C", "NN-"), ("AV:L/AC:L/Au:S/C:C/I:C/A:C", "LL-"), ("CVSS:3.1/AV:N", ""), ("", ""), (None, "")):
        assert vf.way(vector) == want, vector


# --- a public exploit in a CVE record -----------------------------------------

def record(cna=None, adp=None) -> dict:
    return {"cveMetadata": {"cveId": "CVE-2099-1", "state": "PUBLISHED"}, "containers": {"cna": cna or {}, "adp": adp or []}}


def test_poc_in_a_record():
    ssvc = lambda word: {"providerMetadata": {"shortName": "CISA-ADP"}, "metrics": [{"other": {"type": "ssvc", "content": {"options": [{"Exploitation": word}]}}}]}  # noqa: E731
    ref = {"url": "https://a.example/x", "tags": ["exploit", "issue-tracking"]}
    text = lambda t: {"exploits": [{"lang": "en", "value": t}]}  # noqa: E731
    for want, raw in ((["cisa"], record(adp=[ssvc("poc")])), (["ref"], record({"references": [ref]})),
                      (["ref"], record(adp=[{"providerMetadata": {"shortName": "CISA-ADP"}, "references": [ref]}])),
                      (["cna"], record(text("A proof of concept is public."))),
                      (["cisa", "cna", "ref"], record({"references": [ref], **text("See https://www.exploit-db.com/exploits/1")}, [ssvc("poc")])),
                      (None, record(adp=[ssvc("active")])), (None, record(adp=[ssvc("none")])), (None, record({"references": [{"url": "x", "tags": ["patch", None]}, {"url": "y"}]})), (None, record())):
        assert vs.trim(raw).get("poc") == want, (want, vs.trim(raw).get("poc"))


def test_an_author_who_knows_of_no_exploit_names_none():
    """53 of the 60 texts in the records changed from 2026-12-10 to 12-27 say that the author knows of none."""
    for text in ("Palo Alto Networks is not aware of any malicious exploitation of this issue.", "No public exploit is known at the time of writing.",
                 "The Cisco PSIRT is not aware of any public announcements or malicious use of the vulnerability that is described in this advisory.",
                 "We are unaware of a public proof of concept.", "There is no known proof-of-concept or public exploit.", "No public exploit is known. Exploitation requires a single HTTP request.",
                 "In December 2026, the Cisco PSIRT became aware of active exploitation of this vulnerability.", "none", ""):
        assert vs.exploit_said([{"lang": "en", "value": text}]) is False, text
    for text in ("The Cisco PSIRT is aware that proof-of-concept exploit code is available for the vulnerability.", "A public exploit exists.", "Exploit code is publicly available.",
                 "For the post-installation configuration at least one weaponised exploit has been used in the wild.", "There is a Metasploit module.",
                 "We are not aware of attacks. A PoC has been published by the reporter."):
        assert vs.exploit_said([{"lang": "en", "value": text}]) is True, text
    assert vs.exploit_said("x") is False and vs.exploit_said(None) is False and vs.exploit_said([{"value": 3}, None]) is False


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

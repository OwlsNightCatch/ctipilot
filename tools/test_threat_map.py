#!/usr/bin/env python3
"""Stdlib-only offline self-test for `site/threat_map_model.py` and
`tools/threat_map.py`.

    python3 tools/test_threat_map.py

Two properties carry the map: one busy entry cannot take a ranking (the first
prototype's top list came from one entry with 13 names and 14 updates), and the
map only ever raises (three quarters of the actors that hit next were unknown
to it, so a map used as a filter would blind the pipeline).
"""
from __future__ import annotations

import contextlib
import copy
import importlib.util
import io
import json
import re
import sys
import tempfile
import types
from datetime import datetime, timedelta, timezone
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("threat_map_under_test", _HERE / "threat_map.py")
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)
tm, cm = t.tm, t.cm

# the real store is read once: every command below reads it and none changes it
_STORE, _REGISTRY = cm.collect_entries(), cm.load_registry()
cm.collect_entries, cm.load_registry = lambda *a, **k: _STORE, lambda *a, **k: _REGISTRY

NOW = datetime(2026, 12, 25, 12, 0, tzinfo=timezone.utc)
LENS = {"home_region": "switzerland", "sectors": ["public-sector"]}
CLASSES = {"network-edge": {"name": "Network edge", "match": ["gateway", "fortios"]},
           "mail-gateway": {"name": "Mail gateways", "match": ["mail-gateway"]},
           "identity": {"name": "Identity and access", "match": ["cas", "sso", "key*"]},
           "web-cms": {"name": "Web CMS and shops", "match": ["cms"]}}
TECH = {"T1190": {"name": "Exploit Public-Facing Application", "tactics": ["initial-access"]},
        "T1078": {"name": "Valid Accounts", "tactics": ["initial-access", "persistence"]},
        "T1078.004": {"name": "Cloud Accounts", "tactics": ["initial-access"], "parent": "T1078"},
        "T1204": {"name": "User Execution", "tactics": ["execution"]},
        "T1657": {"name": "Financial Theft", "tactics": ["impact"]}}
REG = {f"actor:a{i}": {"name": f"Actor{i}", "type": "actor"} for i in range(40)}
REG |= {"tool:busy": {"name": "BUSY", "type": "tool"}, "actor:old": {"name": "Old", "merged_into": "actor:a1"},
        "campaign:long": {"name": "A long campaign title (December 2026)", "type": "campaign"}}
_n = 0


def _e(days: float, **kw) -> dict:
    """An entry discovered `days` before NOW."""
    global _n
    _n += 1
    at = NOW - timedelta(days=days)
    return {"id": f"{at:%Y-%m-%d}/e{_n}", "kind": "threat", "priority": "notable", "discovered_at": f"{at:%Y-%m-%dT%H:%M:%SZ}",
            "updates": [], "entities": [], "techniques": [], "affected_products": [], "regions": [], "sectors": [],
            "tags": [], **kw}


def _up(days: float, **kw) -> dict:
    return {"at": f"{NOW - timedelta(days=days):%Y-%m-%dT%H:%M:%SZ}", "type": "update", **kw}


def _build(entries, **kw):
    kw = {"as_of": NOW, "classes": CLASSES, "techniques": TECH, "lens": LENS, **kw}
    return tm.build(entries, REG, **kw)


def _keys(doc, kind):
    return [r["key"] for r in doc["rows"][kind]]


def test_the_same_store_gives_the_same_bytes():
    es = [_e(i, entities=[f"actor:a{i % 5}"], techniques=["T1190"], affected_products=["Acme Gateway"]) for i in range(20)]
    a, b = (json.dumps(tm.export(_build(x, as_of=None))) for x in (es, list(reversed(copy.deepcopy(es)))))
    assert a == b


def test_one_busy_entry_does_not_take_the_ranking():
    busy = _e(20, priority="critical", entities=[f"actor:a{i}" for i in range(10, 23)],
              updates=[_up(d) for d in range(14)])
    steady = [_e(d, entities=["actor:a1"]) for d in (1, 5)]
    doc = _build([busy] + steady)
    assert _keys(doc, "actor") == ["actor:a1"], "a name with one entry is new, not ranked"
    # one vote per entry: with a second entry each, the busy story's names still share its weight
    doc = _build([busy, _e(30, entities=[f"actor:a{i}" for i in range(10, 23)])] + steady)
    assert _keys(doc, "actor")[0] == "actor:a1", _keys(doc, "actor")[:3]
    row = next(r for r in doc["rows"]["actor"] if r["key"] == "actor:a10")
    assert row["entries"] == 2, "fourteen updates are one vote"


def test_weight_decays_and_only_a_new_fact_renews_it():
    old = [_e(200, entities=["actor:a1"], updates=[_up(1, type="correction"), _up(1, internal=True)]) for _ in range(2)]
    new = [_e(3, entities=["actor:a2"]) for _ in range(2)]
    doc = _build(old + new)
    assert _keys(doc, "actor") == ["actor:a2", "actor:a1"]
    assert doc["rows"]["actor"][1]["last_seen"] == f"{NOW - timedelta(days=200):%Y-%m-%d}"
    assert _keys(_build([_e(400, entities=["actor:a1"]) for _ in range(2)]), "actor") == [], "older than a year falls out"


def test_as_of_rebuilds_the_past():
    es = [_e(40, entities=["actor:a1"]), _e(35, entities=["actor:a1"]), _e(2, entities=["actor:a2"]), _e(1, entities=["actor:a2"])]
    past = _build(es, as_of=NOW - timedelta(days=30))
    assert _keys(past, "actor") == ["actor:a1"] and past["entries"] == 2, past["entries"]


def test_here_is_counted_beside_the_rank_and_never_multiplied_in():
    es = [_e(1, techniques=["T1190"], regions=["switzerland"], sectors=["public-sector"]),
          _e(1, techniques=["T1190"], regions=["switzerland"], sectors=["finance"]),
          _e(1, techniques=["T1190"], regions=["global"])]
    row = _build(es)["rows"]["technique"][0]
    assert (row["entries"], row["here"], row["here_sector"]) == (3, 2, 1), row
    a = _build([_e(1, id="2026-12-24/x", techniques=["T1078"], regions=["switzerland"]),
                _e(1, id="2026-12-24/y", techniques=["T1190"])])
    assert [r["weight"] for r in a["rows"]["technique"]] == [1.0, 1.0], "a home entry weighs like any other"


def test_every_row_names_its_evidence_and_a_missing_vector():
    es = [_e(1, entities=["actor:a1"], techniques=["T1657"]), _e(2, entities=["actor:a1", "actor:old"], techniques=["T1657"]),
          _e(1, entities=["actor:a2"], techniques=["T1078.004"]), _e(2, entities=["actor:a2"], techniques=["T1204"])]
    doc = _build(es)
    ids = {e["id"] for e in es}
    for kind in tm.KINDS:
        for r in doc["rows"][kind]:
            assert r["evidence"] and set(r["evidence"]) <= ids, r
    rows = {r["key"]: r for r in doc["rows"]["actor"]}
    assert rows["actor:a1"]["entries"] == 2 and "actor:old" not in rows, "a tombstone votes once, for its survivor"
    assert rows["actor:a1"]["vectors"] == [] and rows["actor:a1"]["no_vector"] == 2
    assert rows["actor:a2"]["vectors"] == ["T1078", "T1204"], rows["actor:a2"]
    assert "no access vector mapped" in t.render(doc)
    assert "T1078: " not in t.render(doc) and "Valid Accounts: Cloud Accounts" in t.render(doc)


def test_home_incidents_show_what_they_do_not_state():
    home = {"kind": "incident", "regions": ["switzerland"], "sectors": ["public-sector"]}
    es = [_e(3, **home, tags=["supply-chain"]), _e(4, **home, techniques=["T1190", "T1657"]), _e(5, **home),
          _e(120, **home), _e(3, kind="incident", regions=["global"], sectors=["public-sector"])]
    p = _build(es)["patterns"]
    assert (p["incidents"], p["supplier"], p["extortion"], p["no_vector"]) == (3, 1, 1, 2), p
    assert len(p["evidence"]["no_vector"]) == 2
    assert "3 in our sector, 1 through a supplier, 2 state no access vector" in tm.digest(_build(es))


def test_product_classes_match_whole_words_and_the_longest_term_wins():
    assert tm.product_class("Acme Mail Gateway 7", CLASSES) == "mail-gateway"
    assert tm.product_class("product:apereo-cas", CLASSES) == "identity"
    assert tm.product_class("Cascade", CLASSES) is None and tm.product_class("", CLASSES) is None
    assert tm.product_class("Keycloak", CLASSES) == "identity", "an open term"
    real = tm.load_classes()
    for product, cid in (("Citrix NetScaler ADC", "network-edge"), ("Proxmox Mail Gateway", "mail-gateway"),
                         ("Proxmox VE", "virtualization"), ("Cisco IOS XE", "network-edge"), ("Apple iOS", "mobile-device"),
                         ("SEPPmail Secure E-Mail Gateway", "mail-gateway"), ("Siemens SIMATIC S7-1500", "ot-building-automation"),
                         ("Siemens Teamcenter", "erp-business-app"), ("Veeam Backup & Replication", "backup-storage"),
                         ("miniOrange SAML SSO for Joomla", "web-cms"), ("Microsoft Windows Server", "server-os")):
        assert tm.product_class(product, real) == cid, (product, tm.product_class(product, real))
    for cid, rec in real.items():
        assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", cid) and rec["name"] and rec["match"], cid
        assert len(rec["name"]) <= 40 and "," not in rec["name"], (cid, "the digest joins names with commas")
        assert all(cm.slugify(m) == m.strip("*").strip("-") for m in rec["match"]), cid
    terms = [m for rec in real.values() for m in rec["match"]]
    assert len(terms) == len(set(terms)), "one term, one class"


def test_the_surface_raises_from_one_to_two_and_never_lowers():
    es = [_e(1, id="2026-12-24/a", affected_products=["Acme Gateway"]), _e(1, id="2026-12-24/b", affected_products=["Other CMS"]),
          _e(2, id="2026-12-23/c", affected_products=["Third SSO"])]
    base = _build(es)
    assert not base["surface"]["configured"] and "no attack surface is configured" in tm.digest(base) + t.render(base)
    surface = {"reviewed": "2026-12-01", "components": [
        {"class": "web-cms", "exposure": "internal"}, {"class": "identity", "name": "Third SSO", "exposure": "internet-facing"}]}
    index = tm.surface_index(surface)
    assert tm.surface_factor(index, "other-cms", "web-cms") == (1.5, "web-cms")
    assert tm.surface_factor(index, "third-sso", "identity") == (2.0, "Third SSO")
    assert tm.surface_factor(index, "acme-gateway", "network-edge") == (1.0, None)
    odd = tm.surface_index({"components": [{"class": "nope", "exposure": "internal", "criticality": "low"}, {}],
                            "suppliers": [{"name": "Example Hosting AG"}], "services": [{"depends_on": "web-cms, identity"}]})
    for slug, cid in (("x", None), ("example-hosting-ag-portal", None), ("x", "web-cms"), ("x", "network-edge")):
        assert 1.0 <= tm.surface_factor(odd, slug, cid)[0] <= 2.0, (slug, cid)
    doc = _build(es, surface=surface)
    assert set(_keys(doc, "product_class")) == set(_keys(base, "product_class")), "no key leaves the map"
    assert _keys(doc, "product_class")[0] == "identity" and doc["rows"]["product_class"][0]["surface"] == ["Third SSO"]
    assert "(2 items, reviewed 2026-12-01)" in tm.digest(doc), tm.digest(doc)


def test_a_withheld_surface_reaches_no_published_map():
    surface = {"publish": False, "components": [{"class": "web-cms", "exposure": "internet-facing", "name": "Secret CMS"}]}
    assert tm.published_surface(surface) == {} == tm.published_surface(None)
    assert tm.published_surface({**surface, "publish": True})["components"]
    es = [_e(1, affected_products=["Secret CMS"]), _e(1, affected_products=["Acme Gateway"])]
    assert json.dumps(tm.export(_build(es, surface=tm.published_surface(surface)))) == json.dumps(tm.export(_build(es)))


def test_nothing_the_map_returns_can_remove_an_entry():
    es = [_e(1, entities=["actor:a1"], techniques=["T1190"]), _e(300, affected_products=["Unknown Thing"], priority="routine")]
    frozen = copy.deepcopy(es)
    doc = _build(es)
    tm.watch_names(doc)
    tm.digest(doc)
    assert es == frozen, "the entries are read and never changed"
    assert "never excludes" in tm.digest(doc) and "no reason to drop" in tm.digest(doc)


def test_the_headline_watch_takes_five_three_and_two():
    es = []
    for i in range(1, 9):                                    # ranked names
        es += [_e(20 + i, entities=[f"actor:a{i}"], priority="high"), _e(25 + i, entities=[f"actor:a{i}"])]
    es.append(_e(2, entities=["actor:a20", "actor:a21", "actor:a22"]))   # three new names from one entry
    es += [_e(3 + i, entities=[f"actor:a{23 + i}"]) for i in range(3)]
    es += [_e(100 + i, entities=[f"actor:a{30 + i}"], regions=["switzerland"]) for i in range(4)]
    es += [_e(1, entities=["campaign:long"]), _e(2, entities=["campaign:long"])]
    doc = _build(es)
    names = tm.watch_names(doc)
    why = [n["why"] for n in names]
    assert (why.count("map"), why.count("new or rising"), why.count("home, rotating")) == (5, 3, 2), names
    assert len({n["entry"] for n in names}) == 10, "one name per entry"
    assert not any("campaign" in n["key"] for n in names), "no headline carries a descriptive title"
    # rotation: what a fire searched last goes to the back
    first = [n["name"] for n in names if n["why"] == "home, rotating"]
    again = tm.watch_names(doc, {n.lower(): "2026-12-24T04:00:00Z" for n in first})
    second = [n["name"] for n in again if n["why"] == "home, rotating"]
    assert not set(first) & set(second), (first, second)
    assert [n["name"] for n in names if n["why"] == "map"] == [n["name"] for n in again if n["why"] == "map"]


def test_pins_lead_the_watch_expire_and_stay_marked():
    pins = [{"kind": "actor", "key": "actor:a39", "reason": "https://a.example/x", "since": "2026-12-20", "until": "2027-01-10",
             "run_id": "2026-12-20T1406Z-audit"},
            {"kind": "product_class", "key": "web-cms", "reason": "x", "since": "2026-10-01", "until": "2026-12-01", "run_id": "r"}]
    es = [_e(300, entities=["actor:a39"])] + [_e(i + 1, entities=[f"actor:a{i // 2}"]) for i in range(20)]
    doc = _build(es, pins=pins)
    assert [p["key"] for p in doc["pins"]] == ["actor:a39"], "an expired pin is inactive"
    assert tm.watch_names(doc)[0]["name"] == "Actor39" and "Pinned by the audit: Actor39 (until 2027-01-10)" in tm.digest(doc)
    assert [r["weight"] for r in doc["rows"]["actor"]] == [r["weight"] for r in _build(es)["rows"]["actor"]], "a pin moves no rank"


_CHECK = dict(registry=REG, classes=CLASSES, techniques=TECH, entry_ids={"2026-12-01/known"}, pins=[])


def _pin(kind="actor", key="actor:a1", reason="seen in https://a.example/x", until="2027-01-31",
         run="2026-12-27T1400Z-audit", **kw):
    return t.pin_problem(kind, key, reason, until, run, **{**_CHECK, **kw})


def test_a_pin_needs_a_known_key_a_citation_and_an_end():
    assert _pin() is None and _pin(reason="see 2026-12-01/known") is None
    assert _pin("vector", "T1190") is None and _pin("vector", "T1204") is None and _pin("product_class", "identity") is None
    for bad, word in ((_pin(key="actor:nobody"), "no known"), (_pin("vector", "T1657"), "no known"),
                      (_pin(reason="a hunch"), "cite"), (_pin(reason="see 2026-12-01/unknown"), "cite"),
                      (_pin(reason="https://a.example/x beacons to 192.0.2.7"), "indicator"),
                      (_pin(until="2026-12-27"), "1 to 90"), (_pin(until="2027-06-01"), "1 to 90"), (_pin(until="soon"), "no date")):
        assert bad and word in bad, (bad, word)
    five = [{"kind": "actor", "key": f"actor:a{i}", "until": "2027-01-20"} for i in range(2, 7)]
    assert "5 pins are active" in _pin(pins=five)
    assert _pin(key="actor:a2", pins=five) is None, "renewing a pin takes no new slot"
    assert _pin(pins=[{**five[0], "until": "2026-12-01"}] + five[1:]) is None, "an expired pin holds no slot"


def _run(*argv) -> tuple:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = t.main(list(argv))
    return code, out.getvalue(), err.getvalue()


def _with_state(fn):
    old = t.STATE
    t.STATE = Path(tempfile.mkdtemp()) / "threat_map.json"
    try:
        fn()
    finally:
        t.STATE = old


def test_only_an_audit_writes_the_state_and_the_text_is_canonical():
    def body():
        for argv in (("snapshot", "--run-id", "2026-12-25T0355Z-intel"),
                     ("pin", "vector", "T1190", "--reason", "https://a.example", "--until", "2027-01-01",
                      "--run-id", "2026-12-25T0355Z-intel")):
            code, _, err = _run(*argv)
            assert code == 1 and "only an audit" in err and not t.STATE.exists(), argv
        assert _run("pin", "vector", "T1190", "--reason", "https://a.example/x", "--until", "2027-01-31",
                    "--run-id", "2026-12-27T1400Z-audit")[0] == 0
        assert _run("snapshot", "--run-id", "2026-12-27T1400Z-audit")[0] == 0
        text = t.STATE.read_text()
        assert _run("snapshot", "--run-id", "2026-12-27T1400Z-audit")[0] == 0 and t.STATE.read_text() == text, "idempotent"
        doc = json.loads(text)
        assert t.dump_state({"pins": doc["pins"], "snapshots": list(reversed(doc["snapshots"]))}) == text
        assert set(doc["snapshots"][0]["top"]) == set(tm.KINDS) and len(text) < 20000, len(text)
        # a later audit drops the expired pin
        assert "1 expired" in _run("snapshot", "--run-id", "2027-02-07T1400Z-audit")[1]
        assert json.loads(t.STATE.read_text())["pins"] == []
        code, _, err = _run("unpin", "vector", "T1190", "--run-id", "2027-02-07T1400Z-audit")
        assert code == 1 and "no pin" in err
    _with_state(body)


def test_the_review_names_each_miss_with_its_entry():
    kev = Path(tempfile.mkdtemp()) / "kev.json"
    kev.write_text(json.dumps({"vulnerabilities": [
        {"vendorProject": "Mitel", "product": "MiCollab", "dateAdded": f"2026-12-{d}"} for d in (10, 11, 12)]
        + [{"vendorProject": "Nobody", "product": "Unheardof", "dateAdded": "2026-12-12"}]}))

    def body():
        code, text, _ = _run("review", "--since", "2026-12-18", "--as-of", "2026-12-25", "--kev-file", str(kev))
        assert code == 0 and "rebuilt as of 2026-12-18" in text, text[:300]
        assert re.search(r"- actor, top 15: \d+/\d+", text), text[:900]
        misses = text.split("## Misses")[1].split("\n## ")[0]
        assert re.search(r"^- 2026-12-\d\d/[a-z0-9-]+ \((critical|high|notable|routine)(, here)?\): ", misses, re.M), misses[:400]
        assert "\n## Headline watch yield" in text, text[:1500]
        assert "telephony 3" in text and "no class matches: Nobody Unheardof" in text, text[-900:]
        assert _run("snapshot", "--run-id", "2026-12-27T1400Z-audit")[0] == 0
        bad = _run("review", "--kev-file", "/nonexistent", "--as-of", "2026-12-25")[1]
        assert "KEV not read" in bad, "a failed check says it did not run"
    _with_state(body)


def test_searched_names_come_from_earlier_fires_alone():
    old = t.WORK
    t.WORK = Path(tempfile.mkdtemp())
    try:
        for run, doc in (("2026-12-23T0355Z-intel", {"names": ["ARTEX", "Qilin"]}), ("2026-12-24T0355Z-intel", {"names": ["ARTEX"]}),
                         ("2026-12-24T0900Z-intel", {"names": ["Failed"], "error": "HTTP 503"}),
                         ("2026-12-24T1220Z-replay", {"names": ["Replayed"]}), ("2026-11-01T0355Z-intel", {"names": ["Ancient"]}),
                         ("2026-12-25T0355Z-intel", {"names": ["Now"]})):
            (t.WORK / run).mkdir()
            (t.WORK / run / "probe.json").write_text(json.dumps({"threat_watch": doc}))
        got = t.searched_names("2026-12-25T0355Z-intel")
        assert got == {"artex": "2026-12-24T03:55:00Z", "qilin": "2026-12-23T03:55:00Z"}, got
    finally:
        t.WORK = old


def test_the_watch_yield_counts_what_the_agent_traced_to_it():
    old = t.WORK
    t.WORK = Path(tempfile.mkdtemp())
    head = "## Probe\n2026-12-22 01:00Z | Not | the.watch | Line\n\n## Active-threat press watch (run by the planner)\n(searched: A)\n"
    lines = ("2026-12-22 02:00Z | News | news.example | Qilin hits a canton → https://www.news.example/a?x=1\n"
             "? | Lab | lab.example | ARTEX, again (redated)\n2026-12-22 04:00Z | B | b.example | Unrelated\n")
    item = 'items:\n  - title: "{}"\n    sources:\n      - {{ url: "{}", publisher: "P" }}\n    discovery_trace: "{}"\n'

    def fire(run, names, section, findings):
        (t.WORK / run).mkdir()
        (t.WORK / run / "probe.json").write_text(json.dumps({"threat_watch": {"names": names}}))
        if section is not None:
            (t.WORK / run / "slice.S3.md").write_text(section)
        if findings is not None:
            (t.WORK / run / "findings.S3.yaml").write_text(findings)
    led = item.format("Canton hit", "https://canton.example/n", "first seen at: Active-threat press watch, Qilin line -> primary") + "    borderline: true\n"
    other = item.format("Qilin again", "https://news.example/a", "first seen at: hackernews (probe)").replace("items:\n", "")
    named = item.format("ARTEX paper", "https://lab.example/p", "first seen at: lab-blog (rss)").replace("items:\n", "")
    both = item.format("Late", "https://z.example/p", "first seen at: z feed and the press watch -> z").replace("items:\n", "")
    try:
        fire("2026-12-22T0355Z-intel", ["Qilin", "ARTEX"], head + lines + "\n## Next\n" + lines, led + other + named + both)
        fire("2026-12-23T0355Z-intel", ["Qilin"], head, "items: []\n")
        fire("2026-12-24T0355Z-intel", ["Qilin"], head + lines, None)
        fire("2026-12-24T0455Z-intel", ["Qilin"], head + lines, "items: [\n")
        fire("2026-12-24T1220Z-replay", ["Qilin"], head + lines, led)
        fire("2026-12-10T0355Z-intel", ["Qilin"], head + lines, led)
        entry = _e(3, run_id="2026-12-01T0355Z-intel", sources=[{"url": "https://canton.example/n"}],
                   updates=[{"run_id": "2026-12-22T0355Z-intel"}])
        stranger = _e(3, run_id="2026-12-23T0355Z-intel", sources=[{"url": "https://canton.example/n"}])
        since, until = t.moment("2026-12-20"), t.moment("2026-12-25")
        got = t.watch_yield([entry, stranger], since, until)
        assert [r["run"] for r in got] == ["2026-12-22T0355Z-intel", "2026-12-23T0355Z-intel", "2026-12-24T0355Z-intel",
                                           "2026-12-24T0455Z-intel"], got
        first = got[0]
        assert (len(first["names"]), first["headlines"]) == (2, 3), first
        assert first["led"] == ["Canton hit"] and first["records"] == [entry["id"]], first
        assert first["also"] == ["Qilin again", "ARTEX paper", "Late"], first
        assert got[1]["headlines"] == 0 and got[1]["led"] == [] and not got[1]["missing"], got[1]
        assert "findings" in got[2]["missing"] and "findings" in got[3]["missing"], got[2:]
        text = "\n".join(t.yield_lines(got))
        assert "4 fires, 5 names searched, 9 headlines" in text, text
        assert "3 headlines led to 1 findings item(s) and 1 entry record(s)" in text and "2 fire(s) not counted" in text, \
            "an unread fire is no zero: " + text
        assert "1 item(s) (1 borderline)" in text and "Canton hit" in text and entry["id"] in text, text
        assert "discovery_trace" in text, "the review says what the number rests on"
        assert "no fire" in "\n".join(t.yield_lines([]))
    finally:
        t.WORK = old


def test_the_surface_comes_from_the_scope_module_and_a_broken_profile_costs_no_map():
    before = sys.modules.get("scope_rules")
    stub = types.ModuleType("scope_rules")
    try:
        stub.load_attack_surface = lambda profile=None: {"components": [{"class": "identity"}]}
        sys.modules["scope_rules"] = stub
        assert t.attack_surface()["components"]

        def broken(profile=None):
            raise ValueError("bad profile")
        stub.load_attack_surface = broken
        with contextlib.redirect_stderr(io.StringIO()) as err:
            assert t.attack_surface() == {} and "bad profile" in err.getvalue()
        sys.modules["scope_rules"] = None  # not importable
        assert t.attack_surface() == {}
    finally:
        sys.modules.pop("scope_rules", None)
        if before is not None:
            sys.modules["scope_rules"] = before


def test_the_real_store_gives_a_short_digest_and_no_indicator():
    code, text, _ = _run("digest")
    assert code == 0 and len(text) < 1300, len(text)
    for kind in ("Access", "Actors and tools", "New or rising", "Technology"):
        assert re.search(rf"^- {kind}: \S", text, re.M), text
    code, doc, _ = _run("build", "--json")
    assert json.loads(doc)["schema"] == 1
    assert not re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b|\b[0-9a-f]{32,}\b|\[\.\]|hxxp", doc + text), "an indicator in the map"


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"  ok   {fn.__name__}")
        except AssertionError as exc:
            failed += 1
            print(f"  FAIL {fn.__name__}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)

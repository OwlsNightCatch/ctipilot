#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/threat_model.py`,
`tools/threat_records.py` and `site/threat_landscape.py`.

    python3 tools/test_threat_model.py

Three properties carry the model. One busy entry cannot take a ranking (the
first prototype's top list came from one entry with 13 names and 14 updates).
The model only ever raises (three quarters of the actors that hit next were
unknown to it, so a model used as a filter would blind the pipeline). And an
operator's record survives every agent command unchanged except for appended
evidence, answers and changes.

The commands run on a made-up store and an empty attack surface, so the suite
passes in a fork without entries and in one that filled its profile. One test
reads the real store, in the public example alone.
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
spec = importlib.util.spec_from_file_location("threat_model_under_test", _HERE / "threat_model.py")
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)
tm, tr, cm = t.tm, t.tr, t.cm
import scope_rules  # noqa: E402
import suite_profile  # noqa: E402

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


STORE = [_e(d, techniques=["T1190"], affected_products=["Citrix NetScaler ADC"], entities=["actor:a1"]) for d in (20, 40, 60)] + [
    _e(1, id="2026-12-24/gateway", run_id="2026-12-24T0355Z-intel", priority="high", techniques=["T1190"], cves=[{"id": "CVE-2026-11111"}],
       affected_products=["Citrix NetScaler ADC"], title="NetScaler flaw exploited", summary="Exploited since 3 December, CVE-2026-11111, 1,200 systems."),
    _e(2, id="2026-12-23/sso-flaw", priority="high", techniques=["T1078"], affected_products=["Keycloak"], title="Keycloak flaw"),
    _e(5, id="2026-12-20/council", kind="incident", regions=["switzerland"], sectors=["public-sector"], tags=["ransomware"],
       title="A municipality reports extortion")]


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


def test_region_and_sector_weight_a_vote_and_stay_visible():
    es = [_e(1, techniques=["T1190"], regions=["switzerland"], sectors=["public-sector"]),
          _e(1, techniques=["T1190"], regions=["switzerland"], sectors=["finance"]),
          _e(1, techniques=["T1190"], regions=["global"])]
    row = _build(es)["rows"]["technique"][0]
    assert (row["entries"], row["here"], row["here_sector"]) == (3, 2, 1), row
    a = _build([_e(1, techniques=["T1078"], regions=["switzerland"], sectors=["public-sector"]), _e(1, techniques=["T1190"]),
                _e(1, techniques=["T1657"], sectors=["public-sector"])])
    assert [(r["key"], r["weight"]) for r in a["rows"]["technique"]] == [("T1078", 1.0), ("T1657", 0.5), ("T1190", 0.333)], a["rows"]
    b = _build([_e(1, techniques=["T1078"], regions=["switzerland"]), _e(1, techniques=["T1190"])], lens={"home_region": "", "sectors": []})
    assert [r["weight"] for r in b["rows"]["technique"]] == [1.0, 1.0], "a profile without a region weighs nothing up"


def test_rows_generalize_and_say_how_sure_they_are():
    home = {"kind": "incident", "regions": ["switzerland"], "sectors": ["public-sector"]}
    es = [_e(d, techniques=["T1190", "T1657"], affected_products=["Acme Gateway"], sectors=["public-sector"]) for d in (1, 5, 40, 50, 60)]
    es += [_e(d, techniques=["T1078"], affected_products=["Acme SSO"]) for d in (70, 80, 200)]
    es += [_e(2, **home, tags=["ransomware", "data-breach"]), _e(3, kind="incident", regions=["us"], tags=["phishing"])]
    doc = _build(es)
    rows = {r["key"]: r for r in doc["rows"]["exposure"]}
    assert rows["T1190@network-edge"]["name"] == "Network edge: Exploit Public-Facing Application" and set(
        rows["T1190@network-edge"]["evidence"]) <= {e["id"] for e in es}, rows
    assert {k: r["confidence"] for k, r in rows.items()} == {"T1190@network-edge": "high", "T1078@identity": "medium"}, rows
    assert _keys(doc, "sector_technique") == ["T1657@public-sector"], "the vector most entries share is no row of its own"
    assert _keys(doc, "incident") == ["ransomware"], "home incidents alone, and no tag that says nothing"
    assert doc["rows"]["incident"][0]["confidence"] == "low"
    later = _build(es, as_of=NOW + timedelta(days=200))
    assert {r["confidence"] for r in later["rows"]["exposure"]} == {"low"}, "time without a new fact costs confidence"


def test_the_hit_rate_counts_what_stood_there_before():
    es = [_e(d, techniques=["T1190"], affected_products=["Acme Gateway"]) for d in (30, 31)]
    es += [_e(3, id="2026-12-22/hit", priority="high", techniques=["T1190"], affected_products=["Acme Gateway"]),
           _e(2, id="2026-12-23/miss", priority="critical", techniques=["T1078"], affected_products=["Acme SSO"]),
           _e(1, id="2026-12-24/silent", priority="high"), _e(1, id="2026-12-24/other", techniques=["T1190"]),
           _e(2, id="2026-12-23/home", kind="incident", priority="routine", regions=["switzerland"], tags=["phishing"])]
    store = types.SimpleNamespace(entries=es, registry=REG, classes=CLASSES, techniques=TECH, lens=LENS,
                                  build=lambda as_of: _build(es, as_of=as_of))
    row = t.hit_rate(store, NOW, 1, [])[0]
    assert (row["targets"], row["carried"], row["others"], row["others_carried"]) == (4, 1, 1, 0), row
    assert row["missed"] == ["2026-12-23/miss"] and sorted(row["silent"]) == ["2026-12-23/home", "2026-12-24/silent"], row
    scn = tr.parse(_scenario(vectors='["T1078"]', product_classes='["identity"]', created_at='"2026-12-01"'))
    assert t.hit_rate(store, NOW, 1, [scn])[0]["by"] == {"exposure": 1, "scenario": 1}
    young = tr.parse(_scenario(vectors='["T1078"]', product_classes='["identity"]', created_at='"2026-12-22"'))
    assert t.hit_rate(store, NOW, 1, [young])[0]["carried"] == 1, "a scenario written after the week began carried nothing"
    text = "\n".join(t.hit_lines([row]))
    assert "1/4 (25 %)" in text and "2026-12-23/miss" in text, text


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
    assert "In 90 days 3 in our sector, 2 of them state no access vector" in tm.digest(_build(es))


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
    assert set(_keys(doc, "product_class")) == set(_keys(base, "product_class")), "no key leaves the model"
    assert _keys(doc, "product_class")[0] == "identity" and doc["rows"]["product_class"][0]["surface"] == ["Third SSO"]
    assert "(2 items, reviewed 2026-12-01)" in tm.digest(doc), tm.digest(doc)


# A made-up organization: every name here is an example.
SURFACE = {"reviewed": "2026-12-01", "components": [
    {"class": "network-edge", "name": "Acme Gateway", "vendor": "Acme", "exposure": "internet-facing", "criticality": "high", "notes": "two sites"},
    {"class": "web-cms", "name": "", "vendor": "", "exposure": "internal", "criticality": "low", "notes": ""},
    {"class": "", "name": "Beta Files", "vendor": "Beta Corp", "exposure": "internal", "criticality": "medium", "notes": ""}],
    "suppliers": [{"name": "Example Hosting AG", "relationship": "managed service provider", "criticality": "high", "notes": ""},
                  {"name": "Sample Payroll", "relationship": "payroll", "criticality": "low", "notes": ""}],
    "services": [{"name": "citizen portal", "criticality": "high", "depends_on": ["web-cms"], "notes": ""}]}


def test_a_legacy_publish_key_is_ignored_and_never_an_error():
    text = ('---\nid: PIR-001\ntype: pir\ntitle: "X"\ncreated_at: "2026-12-01"\n{}question: "Which VPN flaws are exploited?"\n---\n')
    plain = tr.parse(text.format(""))
    for value in ("publish: false\n", "publish: true\n", 'publish: "no"\n', "publish:\n"):
        rec = tr.parse(text.format(value))
        assert tr.problems_of(rec) == tr.problems_of(plain) and not tr.unknown(rec) and "publish" not in rec, (value, tr.problems_of(rec))
        assert tr.digest([rec], NOW) == tr.digest([plain], NOW) and tr.tasks([rec], NOW) == tr.tasks([plain], NOW), value
    assert "publish" not in tr.COMMON | set(tr.ORDER) and "publish" not in plain
    assert not hasattr(tm, "published_surface"), "nothing configured is withheld"


def test_an_unknown_key_of_a_record_is_named():
    rec = tr.parse('---\nid: PIR-001\ntype: pir\ntitle: "X"\ncreated_at: "2026-12-01"\nvisibility: x\nquestion: "Which VPN flaws are exploited?"\n---\n')
    assert tr.unknown(rec) == ["visibility"] and any("unknown field(s) visibility" in p for p in tr.problems_of(rec))


def test_the_digest_carries_the_whole_organization_part():
    doc = _build([_e(1, affected_products=["Acme Gateway"])], surface=SURFACE)
    text = t.digest_text(doc, [], NOW, SURFACE)
    for word in ("Acme Gateway", "Beta Files (Beta Corp", "internet-facing", "web-cms", "two sites", "Example Hosting AG", "managed service provider",
                 "Sample Payroll", "citizen portal", "reviewed 2026-12-01"):
        assert word in text, (word, text)
    assert "Acme Acme" not in text, "a product that carries its vendor's name says it once"
    assert text.index("Acme Gateway") < text.index("Beta Files") and text.index("What the organization runs") < text.index("**Landscape**")
    bare = _build([_e(1, affected_products=["Acme Gateway"])])
    empty = {"reviewed": "", "components": [], "suppliers": [], "services": []}
    assert t.digest_text(bare, [], NOW, {}) == t.digest_text(bare, [], NOW, empty)
    assert "What the organization runs" not in t.digest_text(bare, [], NOW, empty)


def test_the_surface_gives_the_domains_watch_duties_by_elapsed_time():
    rows = tr.tasks([], NOW, {}, SURFACE)
    by = {r["key"]: r for r in rows}
    assert {k: r["domain"] for k, r in by.items()} == {"ORG-products": "S1", "ORG-suppliers": "S4", "ORG-services": "S4"}, by
    assert "Acme Gateway" in by["ORG-products"]["question"] and "Beta Files (Beta Corp)" in by["ORG-products"]["question"]
    assert "web-cms" not in by["ORG-products"]["question"], "a class without a product starts no sweep"
    assert all(n in by["ORG-suppliers"]["question"] for n in ("Example Hosting AG", "Sample Payroll", "Acme", "Beta Corp"))
    assert "citizen portal" in by["ORG-services"]["question"]
    assert by["ORG-products"]["priority"] == "high"
    ago = lambda hours: {k: tr.stamp(NOW - timedelta(hours=hours)) for k in by}  # noqa: E731
    due = lambda hours: [r["key"] for r in tr.tasks([], NOW, ago(hours), SURFACE)]  # noqa: E731
    assert due(6) == [] and due(22) == ["ORG-products", "ORG-suppliers"] and len(due(24 * 9)) == 3, (due(6), due(22), due(216))
    assert tr.tasks([], NOW, {}, {}) == tr.tasks([], NOW) == []
    only = tr.tasks([], NOW, {}, {"suppliers": SURFACE["suppliers"][1:]})
    assert [(r["key"], r["priority"]) for r in only] == [("ORG-suppliers", "low")], only
    s1, s4 = t.task_section("S1", rows), t.task_section("S4", rows)
    assert "product:<name>" in s1 and "surface_sweep" in s4 and "supplier:<name>" in s4, s1
    assert "last asked" in tr.task_line(tr.tasks([], NOW, ago(48), SURFACE)[0])
    pir = tr.parse('---\nid: PIR-001\ntype: pir\ntitle: "X"\ncreated_at: "2026-01-01"\ndomain: S1\nquestion: "Which VPN flaws are exploited?"\n---\n')
    assert "surface_sweep" not in t.task_section("S1", tr.tasks([pir], NOW)), "without a surface the section stays as it was"


def test_supplier_names_for_the_headline_watch_rotate():
    names = lambda surface, searched=None: [(r["name"], r["supplier"]) for r in tr.supplier_terms(surface, searched or {})]  # noqa: E731
    assert names(SURFACE) == [("Example Hosting", "Example Hosting AG"), ("Sample Payroll", "Sample Payroll")], names(SURFACE)
    assert names({}) == names(None) == []
    many = {"suppliers": [{"name": f"Firm {i:02} GmbH", "criticality": "high" if i < 2 else "low"} for i in range(30)]}
    seen, searched = set(), {}
    for turn in range(4):
        got = [n for n, _ in names(many, searched)]
        assert len(got) == tr.SUPPLIER_TERMS and {"Firm 00", "Firm 01"} <= set(got), got
        seen |= set(got)
        searched.update({n.lower(): f"2026-12-{20 + turn}T04:00:00Z" for n in got})
    assert len(seen) == 30, "every supplier gets its turn"


def test_nothing_the_model_returns_can_remove_an_entry():
    es = [_e(1, entities=["actor:a1"], techniques=["T1190"]), _e(300, affected_products=["Unknown Thing"], priority="routine")]
    frozen = copy.deepcopy(es)
    doc = _build(es)
    tm.watch_names(doc)
    tm.digest(doc)
    assert es == frozen, "the entries are read and never changed"
    assert "admits nothing by itself" in t.digest_text(doc, [], NOW) and "no reason to drop" in t.digest_text(doc, [], NOW)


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
    assert (why.count("ranked"), why.count("new or rising"), why.count("home, rotating")) == (5, 3, 2), names
    assert len({n["entry"] for n in names}) == 10, "one name per entry"
    assert not any("campaign" in n["key"] for n in names), "no headline carries a descriptive title"
    # rotation: what a fire searched last goes to the back
    first = [n["name"] for n in names if n["why"] == "home, rotating"]
    again = tm.watch_names(doc, {n.lower(): "2026-12-24T04:00:00Z" for n in first})
    second = [n["name"] for n in again if n["why"] == "home, rotating"]
    assert not set(first) & set(second), (first, second)
    assert [n["name"] for n in names if n["why"] == "ranked"] == [n["name"] for n in again if n["why"] == "ranked"]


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


def _with_state(fn, entries=None):
    """Run a command body on the made-up store, with its own state, records and
    work directories, an empty attack surface and a fixed clock."""
    root = Path(tempfile.mkdtemp())
    new = {(t, "STATE"): root / "state" / "threat_model.json", (t, "WORK"): root / "work", (tr, "DIR"): root / "threat-model",
           (t, "_now"): lambda: NOW, (cm, "collect_entries"): lambda *a, **k: STORE if entries is None else entries,
           (cm, "load_registry"): lambda *a, **k: REG, (tm, "org_lens"): lambda *a, **k: LENS,
           (scope_rules, "load_attack_surface"): lambda *a, **k: {}}
    old = {(o, k): getattr(o, k) for o, k in new}
    try:
        for (o, k), v in new.items():
            setattr(o, k, v)
        (root / "work").mkdir()
        return fn()
    finally:
        for (o, k), v in old.items():
            setattr(o, k, v)


def test_an_empty_store_names_no_date():
    def body():
        for argv in (("build",), ("snapshot", "--run-id", "2026-12-27T1400Z-audit")):
            code, out, err = _run(*argv)
            assert code == 0 and "0 entries" in out and "1970" not in out, (argv, out, err)
    _with_state(body, [])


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
        assert set(doc["snapshots"][0]["top"]) == set(tm.ROW_KINDS) and len(text) < 20000, len(text)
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
        assert re.search(r"- Actors, campaigns, malware and tools, top 15: \d+/\d+", text), text[:1900]
        assert "- missed although they name one (1): 2026-12-23/sso-flaw" in text, text[:900]
        assert "## Records to check\nnone" in text, text[:1500]
        assert "\n## Headline watch yield" in text, text[:1500]
        assert "telephony 3" in text and "no class matches: Nobody Unheardof" in text, text[-900:]
        assert _run("snapshot", "--run-id", "2026-12-27T1400Z-audit")[0] == 0
        bad = _run("review", "--kev-file", "/nonexistent", "--as-of", "2026-12-25")[1]
        assert "KEV not read" in bad, "a failed check says it did not run"
    _with_state(body)


def test_searched_names_come_from_earlier_fires_alone():
    old = t.WORK
    t.WORK = Path(tempfile.mkdtemp()) / "work"
    try:
        for run, doc in (("2026-12-23T0355Z-intel", {"names": ["ARTEX", "Qilin"]}), ("2026-12-24T0355Z-intel", {"names": ["ARTEX"]}),
                         ("2026-12-24T0900Z-intel", {"names": ["Failed"], "error": "HTTP 503"}),
                         ("2026-12-24T1220Z-replay", {"names": ["Replayed"]}), ("2026-11-01T0355Z-intel", {"names": ["Ancient"]}),
                         ("2026-12-25T0355Z-intel", {"names": ["Now"]})):
            (t.WORK / run).mkdir(parents=True)
            (t.WORK / run / "probe.json").write_text(json.dumps({"threat_watch": doc}))
        got = t.searched_names("2026-12-25T0355Z-intel")
        assert got == {"artex": "2026-12-24T03:55:00Z", "qilin": "2026-12-23T03:55:00Z"}, got
    finally:
        t.WORK = old


def test_questions_rest_and_catch_up_by_the_shared_clock():
    """Four fires a day ask once, an audit answers for no fire, and a pause of
    any length forgets no question that was asked before it."""
    pir = tr.parse('---\nid: PIR-001\ntype: pir\ntitle: "X"\ncreated_at: "2026-01-01"\nevery_days: 1\nquestion: "Which VPN flaws are exploited?"\n---\n')
    asked = {"PIR-001": "2026-12-24T03:55:00Z"}
    due = {now: bool(tr.tasks([pir], t.moment(now), asked)) for now in
           ("2026-12-24T09:55:00Z", "2026-12-24T21:55:00Z", "2026-12-25T00:30:00Z", "2026-12-25T03:20:00Z", "2026-12-29T03:55:00Z")}
    assert list(due.values()) == [False, False, True, True, True], due
    old = t.WORK
    root = Path(tempfile.mkdtemp())
    t.WORK = root / "work"
    try:
        for run in ("2026-08-10T0355Z-intel", "2026-08-11T1406Z-audit"):
            (t.WORK / run).mkdir(parents=True)
            (t.WORK / run / "probe.json").write_text(json.dumps({"threat_tasks": ["PIR-001"]}))
            (t.WORK / run / "findings.S1.yaml").write_text('source_ledger:\n  - { id: a, note: "PIR-001: nothing found, searched x" }\n')
        (root / "runs" / "2026-08-10").mkdir(parents=True)
        (root / "runs" / "2026-08-10" / "2026-08-10T0355Z-intel.md").write_text('---\nstarted: "2026-08-10T03:55:00Z"\n---\n')
        rows = tr.tasks([pir], t.moment("2026-12-25T03:55:00Z"))
        got = t.task_memory("2026-12-25T0355Z-intel", rows, [pir])  # 137 days later, past the 100 day memory
        assert got == ({"PIR-001": "2026-08-10T03:55:00Z"}, {}), got
    finally:
        t.WORK = old


def test_the_watch_yield_counts_what_the_agent_traced_to_it():
    old = t.WORK
    t.WORK = Path(tempfile.mkdtemp()) / "work"
    head = "## Probe\n2026-12-22 01:00Z | Not | the.watch | Line\n\n## Active-threat press watch (run by the planner)\n(searched: A)\n"
    lines = ("2026-12-22 02:00Z | News | news.example | Qilin hits a canton → https://www.news.example/a?x=1\n"
             "? | Lab | lab.example | ARTEX, again (redated)\n2026-12-22 04:00Z | B | b.example | Unrelated\n")
    item = 'items:\n  - title: "{}"\n    sources:\n      - {{ url: "{}", publisher: "P" }}\n    discovery_trace: "{}"\n'

    def fire(run, names, section, findings):
        (t.WORK / run).mkdir(parents=True)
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


def test_the_surface_comes_from_the_scope_module_and_a_broken_profile_costs_no_model():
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


# ── the records ─────────────────────────────────────────────────────────────

INTEL, AUDIT = "2026-12-25T0355Z-intel", "2026-12-20T1406Z-audit"
OPERATOR = {  # written by hand: comments, a list on one line, an odd indent, no `origin`
    "requirements/PIR-001.md": '''---
id: PIR-001
type: pir
title: "Remote access"   # ours
priority: high
created_at: "2026-12-01"
review_by: "2027-06-01"
question: "How do attackers enter through remote access?"
elements:
    - question: "Which VPN gateway flaws are exploited?"
      every_days: 1
    - question: "Which groups buy stolen accounts?"
---

Why we ask.
''',
    "requirements/RFI-2026-001.md": '''---
id: RFI-2026-001
type: rfi
title: "NetScaler"
priority: high
requester: "Head of operations"
created_at: "2026-12-20"
ltiov: "2027-01-10"   # the upgrade window
question: "Is the NetScaler flaw exploited?"
search_terms: ["NetScaler"]
# the tools write below
answers: []
---

Background text.
''',
    "events/EVT-2027-vote.md": '''---
id: EVT-2027-vote
type: event
title: "Federal vote"
created_at: "2026-12-01"
starts: "2027-01-05"
ends: "2027-01-05"
why: "Voting services draw overload attacks."
hypotheses: ["Hacktivists overload cantonal sites."]
watch_terms: ["Volksabstimmung", "e-voting"]
actions: ["Test the scrubbing switch."]
---
''',
    "scenarios/SCN-edge.md": '''---
id: SCN-edge
type: scenario
title: "An exposed gateway opens the network"
created_at: "2026-12-01"
review_by: "2027-06-01"
vectors: ["T1190"]
product_classes: ["network-edge"]
impact: "Loss of the internal network."
evidence:   # cases
    - "2026-12-20/council"
---
'''}


def _put(files: dict) -> None:
    for name, text in files.items():
        (tr.DIR / name).parent.mkdir(parents=True, exist_ok=True)
        (tr.DIR / name).write_text(text)


def _file(text: str) -> str:
    path = Path(tempfile.mkdtemp()) / "rec.md"
    path.write_text(text)
    return str(path)


def _doc(rtype: str, base: dict, **kw) -> str:
    rows = {**base, **kw}
    return "---\n" + f"type: {rtype}\n" + "".join(f"{k}: {v}\n" for k, v in rows.items() if v is not None) + "---\n"


def _scenario(**kw) -> str:
    return _doc("scenario", {"title": '"Gateway to network"', "vectors": '["T1190"]', "product_classes": '["network-edge"]',
                             "impact": '"Loss of the network."', "evidence": '["2026-12-24/gateway"]'}, **kw)


def _event(**kw) -> str:
    return _doc("event", {"title": '"Winter summit"', "starts": '"2027-01-02"', "ends": '"2027-01-04"', "why": '"Officials travel."',
                          "watch_terms": '["Winter summit"]',
                          "sources": '\n  - url: "https://a.example/summit"\n    publisher: "Host"\n    quote: "The summit takes place from 2 to 4 January."'}, **kw)


def test_an_operator_record_survives_every_agent_command():
    def body():
        _put(OPERATOR)
        paths = {name: tr.DIR / name for name in OPERATOR}
        E = "2026-12-24/gateway"
        for argv in (("answer", "RFI-2026-001", "--outcome", "partial", "--summary", "Exploited since 3 December.", "--entries", E),
                     ("evidence", "EVT-2027-vote", E, "--why", "the same portal"), ("evidence", "SCN-edge", E),
                     ("sweep",), ("status", "EVT-2027-vote", "cancelled", "--why", "https://a.example/x"),
                     ("revise", "SCN-edge", "--file", _file(_scenario(evidence=None)), "--why", f"see {E}"),
                     ("add", "--file", _file(_scenario(id="SCN-edge")), "--distinct", "x")):
            _run(*argv, "--run-id", INTEL)
        for argv in (("status", "SCN-edge", "retired", "--why", f"see {E}"), ("confirm", "SCN-edge", "--review-by", "2027-03-01", "--why", "x"),
                     ("status", "PIR-001", "retired", "--why", f"see {E}"), ("snapshot",), ("sweep",)):
            _run(*argv, "--run-id", AUDIT)
        # long after every date: the sweep writes one line each and leaves the status alone
        t._now = lambda: NOW + timedelta(days=400)
        code, first, _ = _run("sweep", "--run-id", INTEL)
        after = {n: p.read_text() for n, p in paths.items()}
        assert "RFI-2026-001: expired" in first and "EVT-2027-vote: past" in first, first
        _run("sweep", "--run-id", INTEL)
        assert {n: p.read_text() for n, p in paths.items()} == after, "a second sweep writes nothing"
        t._now = lambda: NOW
        for name, before in OPERATOR.items():
            now = after[name]
            assert tr.tampered(before, now) is None, (name, tr.tampered(before, now))
            kept = [ln for ln in before.splitlines() if ln != "answers: []"]
            left = iter(now.splitlines())
            assert all(any(ln == x for x in left) for ln in kept), f"{name}: a line of the operator is gone or moved\n{now}"
        rfi, scn = tr.parse(after["requirements/RFI-2026-001.md"]), tr.parse(after["scenarios/SCN-edge.md"])
        assert [a["outcome"] for a in rfi["answers"]] == ["partial"] and rfi["status"] == "open" and len(rfi["changes"]) == 2, rfi
        assert scn["evidence"] == ["2026-12-20/council", E], scn["evidence"]
        assert after["requirements/PIR-001.md"] == OPERATOR["requirements/PIR-001.md"]
    _with_state(body)


def test_tampering_is_named_and_the_check_finds_it_against_git():
    old = OPERATOR["scenarios/SCN-edge.md"]
    assert tr.tampered(old, old) is None
    for new, word in ((old.replace("exposed gateway", "old gateway"), "title"), (None, "deleted"),
                      (old.replace('    - "2026-12-20/council"\n', ""), "evidence lost"), (old + "\nMore text.\n", "text"),
                      (old.replace("created_at", "origin: agent\ncreated_at"), "origin")):
        assert word in str(tr.tampered(old, new)), (word, tr.tampered(old, new))
    import subprocess

    def body():
        _put(OPERATOR)
        git = lambda *a: subprocess.run(["git", "-C", str(tr.DIR.parent), "-c", "user.name=t", "-c", "user.email=t@t.example", *a],  # noqa: E731
                                        check=True, capture_output=True)
        git("init", "-q")
        git("add", "threat-model")
        git("commit", "-qm", "x")
        code, out, _ = _run("check", "--since-ref", "HEAD")
        assert code == 0 and "4 record(s), 0 error(s)" in out, out
        path = tr.DIR / "scenarios/SCN-edge.md"
        path.write_text(old.replace("exposed gateway", "old gateway"))
        code, out, _ = _run("check", "--since-ref", "HEAD")
        assert code == 1 and "FAIL SCN-edge.md: title changed" in out, out
        path.unlink()
        assert "SCN-edge was deleted" in _run("check", "--since-ref", "HEAD")[1]
        assert _run("check", "--since-ref", "nope")[0] == 1, "a comparison that did not run is no pass"
    _with_state(body)


def test_an_agent_adds_what_a_source_states_and_nothing_else():
    def body():
        def add(text, *more, run=INTEL):
            return _run("add", "--file", _file(text), "--run-id", run, *more)
        code, out, err = add(_scenario())
        path = tr.DIR / "scenarios/SCN-gateway-to-network.md"
        rec = tr.parse(path.read_text())
        assert code == 0 and rec["origin"] == "agent" and rec["created_by"] == INTEL and rec["review_by"] == "2027-03-25", (out, err)
        assert add(_scenario(origin="operator", title='"Another way in"', vectors='["T1078"]', product_classes='["identity"]',
                             evidence='["2026-12-23/sso-flaw"]'))[0] == 0
        assert tr.parse((tr.DIR / "scenarios/SCN-another-way-in.md").read_text())["origin"] == "agent", "an agent cannot sign as the operator"
        for text, word in ((_scenario(title='"The same again"'), "covers it"), (_scenario(evidence=None), "at least one entry"),
                           (_scenario(title='"X"', evidence='["2026-12-23/sso-flaw"]'), "does not show"),
                           (_scenario(evidence='["2026-12-01/none"]'), "no such entry"),
                           (_scenario(vectors='["T9999"]'), "ATT&CK"), (_scenario(product_classes='["nope"]'), "class of"),
                           (_scenario(vectors="[]"), "nothing could ever match"), (_scenario(impact='"Beacon to 192.0.2.7"'), "indicator"),
                           (_scenario(colour="red"), "unknown field"),
                           (_doc("rfi", {"title": '"x"', "question": '"y"', "ltiov": '"2027-01-01"'}), "operator's to set")):
            code, out, err = add(text)
            assert code == 1 and word in err, (word, out, err)
        assert _run("add", "--file", _file(_scenario()), "--run-id", "2026-12-25T0355Z-replay")[0] == 1
        # an event: its page must carry the quote
        code, out, err = add(_event())
        assert code == 0 and "was not compared" in out, (out, err)
        assert (tr.DIR / "events/EVT-2027-winter-summit.md").is_file()
        assert "covers it" in add(_event(title='"The winter summit week"', starts='"2027-01-03"'))[2]
        assert "over" in add(_event(title='"Old"', starts='"2026-11-02"', ends='"2026-11-04"'))[2]
        assert "names the page" in add(_event(title='"No source"', sources=None))[2]
        import fetch_source as fs
        cache = t.WORK / INTEL / "quote-bodies" / fs.body_cache_path("https://a.example/summit", "extract", INTEL).name
        cache.parent.mkdir(parents=True)
        cache.write_text("<!-- https://a.example/summit -->\n" + "The council meets again next year. " * 60)
        assert "does not carry the quote" in add(_event(title='"Council"', watch_terms='["Council"]'), "--distinct", "x")[2]
    _with_state(body)


def test_agent_records_are_revised_confirmed_and_ended():
    def body():
        _run("add", "--file", _file(_event()), "--run-id", INTEL)
        rid, path = "EVT-2027-winter-summit", tr.DIR / "events/EVT-2027-winter-summit.md"
        new = _file('---\nstarts: "2027-01-09"\nends: "2027-01-11"\n---\n')
        assert "must cite" in _run("revise", rid, "--file", new, "--why", "moved", "--run-id", INTEL)[2]
        assert _run("revise", rid, "--file", new, "--why", "moved, https://a.example/new", "--run-id", INTEL)[0] == 0
        said = tr.parse(next(tr.DIR.rglob(f"{rid}.md")).read_text())["changes"][-1]["summary"]
        assert re.match(r"Revised [a-z_, ]+: moved, https://a.example/new", said), f"a merge reads the fields from it: {said}"
        assert "nothing changes" in _run("revise", rid, "--file", new, "--why", "moved, https://a.example/new", "--run-id", INTEL)[2]
        rec = tr.parse(path.read_text())
        assert rec["starts"] == "2027-01-09" and rec["created_by"] == INTEL and len(rec["changes"]) == 2, rec
        assert "does not take" in _run("revise", rid, "--file", _file("---\norigin: operator\n---\n"), "--why", "https://a.example", "--run-id", INTEL)[2]
        assert "no audit has confirmed it" in _run("review", "--kev-file", "/nonexistent", "--as-of", "2026-12-25")[1]
        assert _run("confirm", rid, "--review-by", "2027-01-20", "--why", "the host's page", "--run-id", INTEL)[0] == 1
        assert _run("confirm", rid, "--review-by", "2027-01-20", "--why", "the host's page", "--run-id", "2026-12-27T1400Z-audit")[0] == 0
        assert "no audit has confirmed it" not in _run("review", "--kev-file", "/nonexistent", "--as-of", "2026-12-25")[1]
        t._now = lambda: datetime(2027, 1, 10, tzinfo=timezone.utc)
        assert "running" in _run("sweep", "--run-id", INTEL)[1] and tr.parse(path.read_text())["status"] == "running"
        t._now = lambda: datetime(2027, 1, 12, tzinfo=timezone.utc)
        assert "past" in _run("sweep", "--run-id", INTEL)[1] and tr.parse(path.read_text())["status"] == "past"
        t._now = lambda: NOW
        _run("add", "--file", _file(_scenario()), "--run-id", INTEL)
        why = ("--why", "see 2026-12-24/gateway")
        assert "only an audit" in _run("status", "SCN-gateway-to-network", "retired", *why, "--run-id", INTEL)[2]
        assert _run("status", "SCN-gateway-to-network", "retired", *why, "--run-id", AUDIT)[0] == 0
        assert _run("check")[0] == 0, _run("check")[1]
    _with_state(body)


def test_an_answer_says_only_what_its_entries_say():
    def body():
        _put(OPERATOR)
        E = "2026-12-24/gateway"

        def answer(*argv):
            return _run("answer", "RFI-2026-001", *argv, "--run-id", INTEL)
        for argv, word in ((("--outcome", "answered", "--summary", "Yes."), "needs the entries"),
                           (("--outcome", "answered", "--summary", "Yes, 4,500 systems.", "--entries", E), "4,500"),
                           (("--outcome", "answered", "--summary", "CVE-2026-22222 too.", "--entries", E), "CVE-2026-22222"),
                           (("--outcome", "answered", "--summary", "Yes.", "--entries", "2026-12-24/nope"), "no such entry"),
                           (("--outcome", "nothing-found"), "what was searched"),
                           (("--outcome", "nothing-found", "--summary", "Probably safe.", "--searched", "x"), "only what was searched"),
                           (("--outcome", "nothing-found", "--searched", "x", "--lead", "no link"), "title and a URL")):
            code, out, err = answer(*argv)
            assert code == 1 and word in err, (argv, out, err)
        assert answer("--outcome", "nothing-found", "--searched", "vendor and CERT pages", "--lead", "A forum post | https://b.example/1")[0] == 0
        assert "nothing written" in answer("--outcome", "nothing-found", "--searched", "again")[1], "one a week"
        assert [x["id"] for x in t.fire_tasks(INTEL)].count("RFI-2026-001") == 1, "it stays open"
        code, out, err = answer("--outcome", "answered", "--summary", "Yes, since 3 December on 1,200 systems.", "--entries", E)
        rec = tr.parse((tr.DIR / "requirements/RFI-2026-001.md").read_text())
        assert code == 0 and rec["answers"][0]["leads"] == [{"title": "A forum post", "url": "https://b.example/1"}], (err, rec)
        assert tr.state(rec, NOW) == "answered" and "RFI-2026-001" not in [x["id"] for x in t.fire_tasks(INTEL)]
        assert tr.answering(rec, STORE) == [E]
        # a wrong answer: the later one takes its place, both stay in the file
        path, first = tr.DIR / "requirements/RFI-2026-001.md", rec["answers"][-1]
        more = ("--outcome", "partial", "--summary", "More.", "--entries", E)
        assert "--why" in answer(*more)[2], "an answered request takes a new answer only as a correction"
        t._now = lambda: NOW + timedelta(hours=1)
        assert answer(*more, "--why", "The date is not in the entry.")[0] == 0
        rec = tr.parse(path.read_text())
        assert rec["answers"][1] == first and rec["answers"][2]["supersedes"] == first["at"], rec["answers"]
        assert tr.current_answer(rec)["summary"] == "More." and tr.state(rec, NOW) == "open", "partly answered again"
        assert "partly answered" in tr.digest([rec], NOW) and "The date is not in the entry." in rec["changes"][-1]["summary"]
        # withdrawn: nothing stands, and no older answer comes back
        t._now = lambda: NOW + timedelta(hours=2)
        assert answer("--outcome", "nothing-found", "--searched", "the vendor", "--why", "The entry was wrong.")[0] == 0
        rec = tr.parse(path.read_text())
        assert tr.current_answer(rec) is None and tr.state(rec, NOW) == "open" and tr.answering(rec, STORE) == [], rec["answers"]
        # the next answer needs no reason, and an audit can correct one too
        t._now = lambda: NOW + timedelta(hours=3)
        assert answer("--outcome", "answered", "--summary", "Yes.", "--entries", E)[0] == 0
        assert _run("answer", "RFI-2026-001", *more, "--why", "Only in part.", "--run-id", AUDIT)[0] == 1, "one second, one answer"
        t._now = lambda: NOW + timedelta(hours=4)
        assert _run("answer", "RFI-2026-001", *more, "--why", "Only in part.", "--run-id", AUDIT)[0] == 0
        assert not t.record_problems()[0], t.record_problems()
        t._now = lambda: NOW
        assert "RFI-2026-001: partial since" in _run("review", "--kev-file", "/nonexistent", "--as-of", "2026-12-26")[1]
        bad = path.read_text().replace(f'supersedes: "{first["at"]}"', 'supersedes: "2026-01-01T00:00:00Z"')
        assert any("supersedes" in x for x in tr.problems_of(tr.parse(bad))), "it names an answer of this request"
    _with_state(body)


def test_a_list_item_of_the_wrong_type_is_named_and_costs_one_record():
    good = OPERATOR["scenarios/SCN-edge.md"]
    cases = [(good.replace("impact:", "services:\n  - Citizen portal: login and forms\nimpact:"), "services item 1"),
             (good.replace('    - "2026-12-20/council"', "    - 2026-12-20/council: x"), "evidence item 1"),
             (good.replace("impact:", "actors: [7]\nimpact:"), "actors item 1"),
             (OPERATOR["events/EVT-2027-vote.md"].replace('["Volksabstimmung", "e-voting"]', "\n  - Vote: the day"), "watch_terms item 1"),
             (OPERATOR["requirements/RFI-2026-001.md"].replace("answers: []", "answers:\n  - nothing"), "answer 1"),
             (OPERATOR["requirements/PIR-001.md"].replace('elements:', 'sources: ["https://a.example"]\nelements:'), "sources item 1"),
             (good.replace('impact: "Loss of the internal network."', "impact:\n  loss: all"), "impact")]
    for text, word in cases:
        found = [x for x in tr.problems_of(tr.parse(text)) if not x.startswith("warning: ")]
        assert found and word in found[0], (word, found)

    def body():
        _put({**OPERATOR, "scenarios/SCN-edge.md": cases[0][0], "events/EVT-2027-vote.md": cases[3][0]})
        code, out, _ = _run("check")
        assert code == 1 and "put it in quotes" in out, out
        recs = t.records()
        assert sorted(r["id"] for r in recs) == ["PIR-001", "RFI-2026-001"], "the others count"
        assert "PIR-001" in _run("digest")[1] and tr.watch_terms(recs, NOW) == []
        _put({"scenarios/SCN-edge.md": cases[1][0]})
        assert _run("check")[0] == 1 and _run("sweep", "--run-id", INTEL)[0] == 0
    _with_state(body)


def test_a_version_is_no_address():
    for text in ("Is SEPPmail 15.1.2.2 enough?", "Fixed in 2.5.8.13.", "Is SEPPmail 15.1.2.2 enough and what does 15.1.3.1 add, 15.1.4.0 or later?",
                 "Versions 2.5.0.1 through 2.5.8.13 are affected.", "Upgrade to 15.1.2.2 before the end of support.", "Hotfix 9.1.0.4 and v15.1.2.2",
                 "SEPPmail before 15.1.2.2", "SEPPmail 15.1.2.2, 15.1.3.1 and 16.0.1.1", "Versions v12.1.0.0 to 12.1.1.2 and 10.0.8.0 to 10.0.8.12", "Update to 5.2.3.16+", "release 8.0.4044.0", "SEPPmail 15.1 (15.1.0.18) and earlier", "Affected are 5.2.x before 5.2.3.18", "every build before 25.1.1.3", "Fixed releases are 5.2.3.18, 6.1.3.10 and 6.4.2.12", "Affected are 25.1.1.1 and prior", "Upgrade every router to version 5.0.0.105", "The OID 1.3.6.1.4.1.9 is read."):
        assert tr.indicator(text, {"seppmail"}) is None, (text, tr.indicator(text, {"seppmail"}))
    for text in ("Beacon to 45.61.136.12", "Block 185.220.101.4 at the proxy.", "The C2 server 91.92.243.7:443 answers", "traffic through 45.61.136.12",
                 "fixed in March, then seen from 45.61.136.12", "before 45.61.136.12 was reached over the proxy", "Update the blocklist with 45.61.136.12",
                 "The build server 45.61.136.12", "Contact 192.0.2.7", "The version host 45.61.136.0/24", "After the update it sent data to 45.61.136.12", "The affected host used 45.61.136.12", "Seen on 45.61.136.12 and 185.220.101.4",
                 "a fix is out, the operators moved to 45.61.136.12", "45.61.136.12", "evil[.]example", "a" * 32, "hxxps://x.example",
                 # neighbours prove nothing: the review's three sentences, and lists
                 "Infrastructure at 91.92.93.94, 91.92.93.95 and 185.1.2.3.", "Two kits were run from 91.92.93.94 and 185.1.2.3.",
                 "The kit used 91.92.93.94, 91.92.93.95.", "91.92.93.94, 91.92.93.95, 185.1.2.3", "91.92.93.94 / 91.92.93.95", "91.92.93.94 to 91.92.93.99",
                 # an address beside a version
                 "SEPPmail 15.1.2.2 and 91.92.93.94", "SEPPmail 15.1.2.2, 91.92.93.94", "91.92.93.94 and SEPPmail 15.1.2.2", "The kit hit SEPPmail 15.1.3, 91.92.93.94",
                 "91.92.93.94 exploits SEPPmail before 15.1.2.2", "Versions 15.1.2.2 and 91.92.93.94", "Fixed in 15.1.2.2. The kit used 91.92.93.94.",
                 "Payload hosted since 91.92.93.94", "The affected portal answered 91.92.93.94", "The portal was patched, then 91.92.93.94 came back",
                 "The victim upgraded its portal before 91.92.93.94 appeared", "It pulled the firmware from 91.92.93.94", "It went to 91.92.93.94 and later to 185.1.2.3",
                 "Upgraded devices moved to 91.92.93.94", "The group released builds through 91.92.93.94", "Attackers exploited SEPPmail 15.1.2.2 using 15.1.9.9", "The Management Server 91.92.93.94", "It used 91.92.93.94 and earlier it used 185.1.2.3", "Citrix says\n\n91.92.93.94", "2001:db8::1", "The kit used 2a02:4780:1:2::5.", "https://91.92.93.94/x",
                 "http://[2001:db8::1]/", "91.92.93(.)94"):
        assert tr.indicator(text, {"beacon", "seppmail", "citrix"}), text
    assert not any(tr.indicator(x, set()) for x in ("At 10:15:30 UTC", "std::vector", "https://a.example/2026/1.2.3.4.5/x"))

    def two(store_text="Is the NetScaler flaw exploited?"):
        _put({**OPERATOR, "requirements/RFI-2026-001.md": OPERATOR["requirements/RFI-2026-001.md"].replace(
            store_text, "The kit used 91.92.93.94, 91.92.93.95 and 185.1.2.3.")})
        assert _run("check")[0] == 1 and "indicator (91.92.93.94)" in _run("check")[1], _run("check")[1]
    _with_state(two)

    def body():
        _put({**OPERATOR, "requirements/RFI-2026-001.md": OPERATOR["requirements/RFI-2026-001.md"].replace(
            "Is the NetScaler flaw exploited?", "Is NetScaler 15.1.2.2 enough?")})
        store = [{**STORE[0], "id": "2026-12-24/fixed", "summary": "Fixed in 2.5.8.13.", "affected_products": ["Citrix NetScaler ADC"]}, *STORE]
        cm.collect_entries, keep = (lambda *a, **k: store), cm.collect_entries
        tr.product_words.cache_clear()
        try:
            assert _run("check")[0] == 0, _run("check")[1]
            code, _, err = _run("answer", "RFI-2026-001", "--outcome", "answered", "--summary", "Fixed in 2.5.8.13.", "--entries", "2026-12-24/fixed",
                                "--run-id", INTEL)
            assert code == 0, err
        finally:
            cm.collect_entries = keep
            tr.product_words.cache_clear()
    _with_state(body)


def test_a_folded_actor_key_still_matches():
    def body():
        _put({"scenarios/SCN-edge.md": OPERATOR["scenarios/SCN-edge.md"].replace(
            'vectors: ["T1190"]\nproduct_classes: ["network-edge"]', 'actors: ["actor:old"]')})
        ctx = tr.context()
        rec = tr.parse((tr.DIR / "scenarios/SCN-edge.md").read_text())
        entry = {**STORE[0], "entities": ["actor:a1"], "techniques": [], "affected_products": []}
        assert t._shows(rec, entry, ctx, cm.product_alias_index(ctx["registry"]), "") == ["actor:a1"]
        assert t.records()[0]["actors"] == ["actor:a1"], "a reader sees the key that stands"
        s = t.Store()
        s.entries = [{**entry, "discovered_at": "2026-12-24T04:00:00Z"}]
        assert sum(r["by"]["scenario"] + r["others_carried"] for r in t.hit_rate(s, NOW)) == 1
    _with_state(body)


def test_an_operators_comment_is_part_of_the_record():
    for name, old in OPERATOR.items():
        grown = tr.append(old, {"changes": [tr.change(NOW, INTEL, "x")]})
        assert tr.tampered(old, grown) is None
        assert all(ln in grown for ln in old.splitlines() if "#" in ln), name
        for line in (ln for ln in old.splitlines() if "#" in ln):
            bare = line.split("#")[0].rstrip()
            assert "comment" in str(tr.tampered(old, grown.replace(line, bare))), (name, line)
    old = OPERATOR["scenarios/SCN-edge.md"]
    grown = tr.append(old, {"evidence": ["2026-12-24/gateway"], "changes": [tr.change(NOW, INTEL, "x")]})
    assert "comment" in str(tr.tampered(old, grown.replace("impact:", "# agent was here\nimpact:")))
    inline = OPERATOR["requirements/RFI-2026-001.md"].replace("answers: []", "answers: []   # newest last")
    assert "# newest last" in tr.append(inline, {"answers": [{"at": "x"}], "changes": [tr.change(NOW, INTEL, "x")]})


def test_a_folded_entry_resolves_to_its_survivor():
    """fold_entries.py removes a duplicate's file and leaves its id on the
    survivor as `merged_from`. Record lists only grow, so the old id stays."""
    twice, once, keep = "2026-12-19/twice", "2026-12-20/council", "2026-12-24/gateway"
    # `twice` went into `once`, and `once` into `keep`, which names both
    store = [{**e, "updates": e["updates"] + [_up(1, run_id=INTEL, merged_from=[once, twice])]} if e["id"] == keep else e
             for e in STORE if e["id"] != once]
    assert tr.folded(store) == {once: keep, twice: keep}, tr.folded(store)
    chain = [{"id": "2026-12-21/c", "updates": [{"merged_from": "2026-12-21/b"}]}, {"id": "2026-12-21/b", "updates": [{"merged_from": ["2026-12-21/a"]}]}]
    assert tr.folded(chain) == {"2026-12-21/a": "2026-12-21/b"}, "an entry that still stands is not folded"
    answer = '''answers:
  - at: "2026-12-21T04:00:00Z"
    by: 2026-12-21T0355Z-intel
    outcome: partial
    summary: "Yes, on 4,321 systems."
    entries: ["2026-12-20/council"]
'''
    rfi = OPERATOR["requirements/RFI-2026-001.md"].replace("answers: []\n", answer)

    def body():
        _put({**OPERATOR, "requirements/RFI-2026-001.md": rfi})
        errors, warnings = t.record_problems()
        assert errors == [], errors
        assert any("4,321" in w and "changed since" in w for w in warnings), warnings
        by = {r["id"]: r for r in t.records()}
        assert by["SCN-edge"]["evidence"] == [keep], "readers see the entry that stands"
        assert tr.answering(by["RFI-2026-001"], store) == tr.answering(tr.parse(rfi), store) == [keep]
        assert "1 case(s)" in tr.digest(t.records(), NOW, store)
        # an operator's file is not rewritten, and the survivor is no new case
        code, out, err = _run("evidence", "SCN-edge", keep, once, "--run-id", INTEL)
        assert code == 0 and "nothing new" in out, (out, err)
        assert (tr.DIR / "scenarios/SCN-edge.md").read_text() == OPERATOR["scenarios/SCN-edge.md"]
        assert "SCN-edge (T1190, network-edge): recorded" in _run("match", once)[1], _run("match", once)
        # what an agent writes now names the survivor, and new text is held to it
        code, out, err = _run("add", "--file", _file(_scenario(evidence=f'["{once}"]')), "--distinct", "another way in", "--run-id", INTEL)
        assert code == 0, err
        new = next(p for p in (tr.DIR / "scenarios").glob("*.md") if p.stem != "SCN-edge")
        assert tr.parse(new.read_text())["evidence"] == [keep], new.read_text()
        assert _run("answer", "RFI-2026-001", "--outcome", "partial", "--summary", "On 4,321 systems.", "--entries", once, "--run-id", INTEL)[0] == 1
        assert _run("answer", "RFI-2026-001", "--outcome", "partial", "--summary", "Yes.", "--entries", once, "--run-id", INTEL)[0] == 0
        assert tr.parse((tr.DIR / "requirements/RFI-2026-001.md").read_text())["answers"][-1]["entries"] == [keep]
        # the measure reads what a scenario looks for and never its cases
        s = t.Store()
        named, plain = t.records(), [{**r, "evidence": []} if r["type"] == "scenario" else r for r in t.records()]
        assert t.hit_rate(s, NOW, scenarios=named) == t.hit_rate(s, NOW, scenarios=plain)
        # an id nothing folded is still wrong
        _put({"scenarios/SCN-edge.md": OPERATOR["scenarios/SCN-edge.md"].replace(once, "2026-12-20/nope")})
        assert any("no such entry: 2026-12-20/nope" in e for e in t.record_problems()[0])
    _with_state(body, store)


def test_dates_decide_and_never_the_number_of_fires():
    recs = [tr.parse(x) for x in OPERATOR.values()]
    day = lambda d: datetime.fromisoformat(d + "T04:00:00+00:00")  # noqa: E731
    keys = lambda now, asked=None: [x["key"] for x in tr.tasks(recs, now, asked)]  # noqa: E731
    assert keys(day("2026-12-25")) == ["RFI-2026-001", "PIR-001#1", "PIR-001#2", "EVT-2027-vote"], keys(day("2026-12-25"))
    assert "EVT-2027-vote" not in keys(day("2026-12-20")) and "EVT-2027-vote" in keys(day("2026-12-22")), "a 14-day lead"
    assert "EVT-2027-vote" in keys(day("2027-01-05")) and "EVT-2027-vote" not in keys(day("2027-01-06"))
    assert "RFI-2026-001" in keys(day("2027-01-10")) and "RFI-2026-001" not in keys(day("2027-01-11"))
    # several fires a day ask a daily question once, a gap asks what it missed and says since when
    asked = {"PIR-001#1": "2026-12-25T04:00:00Z", "PIR-001#2": "2026-12-25T04:00:00Z"}
    at = lambda text: cm.parse_ts(text)  # noqa: E731
    assert "PIR-001#1" not in keys(at("2026-12-25T16:00:00Z"), asked) and "PIR-001#1" in keys(at("2026-12-26T03:00:00Z"), asked)
    assert "PIR-001#2" not in keys(day("2026-12-31"), asked) and "PIR-001#2" in keys(day("2027-01-01"), asked)
    late = next(x for x in tr.tasks(recs, day("2027-01-08"), asked) if x["key"] == "PIR-001#2")
    assert "last asked 2026-12-25, look back to it" in tr.task_line(late), tr.task_line(late)
    assert [x["domain"] for x in tr.tasks(recs, day("2026-12-25"))] == ["S1", "S1", "S3", "S2"]


def test_a_fire_gets_its_questions_by_domain_and_remembers_them():
    def body():
        _put(OPERATOR)
        for run, doc in (("2026-12-24T0355Z-intel", {"threat_tasks": ["PIR-001#2"]}), ("2026-12-24T0900Z-replay", {"threat_tasks": ["PIR-001#1"]})):
            (t.WORK / run).mkdir(parents=True)
            (t.WORK / run / "probe.json").write_text(json.dumps(doc))
            (t.WORK / run / "findings.S3.yaml").write_text("items:\n  - title: x\n    requirements: [PIR-001]\n")
        code, out, _ = _run("tasks", INTEL)
        assert code == 0 and "PIR-001** (high, not asked before): Which VPN gateway" in out and "stolen accounts" not in out, out
        assert "RFI-2026-001: the store names its search terms in 2026-12-24/gateway" in out, out
        assert out.index("S1:") < out.index("S2:") < out.index("**EVT-2027-vote**"), out
        rows = t.fire_tasks(INTEL)
        assert "Hacktivists overload" in t.task_section("S2", rows) and t.task_section("S4", rows) == ""
        code, out, _ = _run("digest", "--run", INTEL)
        for text in ("RFI-2026-001 (high, needed by 2027-01-10)", "In the store: 2026-12-24/gateway", "EVT-2027-vote (medium, 2027-01-05, in 11 days)",
                     "Actions: Test the scrubbing switch.", "SCN-edge (medium, 1 case(s))", "**Landscape**"):
            assert text in out, (text, out)
        assert (t.WORK / INTEL / "threat-model.md").read_text() == out
        code, out, _ = _run("match", "2026-12-24/gateway")
        assert "→ SCN-edge (T1190, network-edge): `evidence SCN-edge 2026-12-24/gateway`" in out and "→ RFI-2026-001" in out, out
        assert "none matches" in _run("match", "2026-12-23/sso-flaw")[1]
    _with_state(body)


def test_a_printed_question_is_asked_only_when_its_fire_left_a_trace():
    """The planner writes `threat_tasks` before an agent starts. A weekly
    question that an agent skipped rested for a week as if it was asked."""
    def body():
        _put(OPERATOR)
        folder = t.WORK / "2026-12-24T0355Z-intel"
        folder.mkdir(parents=True)
        keys = ["PIR-001#1", "PIR-001#2", "RFI-2026-001", "EVT-2027-vote"]
        (folder / "probe.json").write_text(json.dumps({"threat_tasks": keys}))
        since = lambda: {x["key"]: (x["since"] or "")[:10] for x in t.fire_tasks("2026-12-24T0900Z-intel")}  # noqa: E731
        assert since() == dict.fromkeys(keys, ""), "nobody searched: all come back within the day, none claims it was asked"
        code, out, _ = _run("tasks", "2026-12-24T0900Z-intel")
        assert code == 0 and "PIR-001#2: printed 2026-12-24 with no trace of a search" in out and "last asked" not in out, out
        # one domain's trace speaks for its own question, another record's id for none
        (folder / "findings.S1.yaml").write_text('  - { id: a, note: "PIR-001: nothing found, searched gateways" }\n')
        (folder / "findings.S3.yaml").write_text('  - { id: b, note: "PIR-0011 and XPIR-001 are other ids" }\n')
        assert set(since()) == {"PIR-001#2", "RFI-2026-001", "EVT-2027-vote"}, since()
        (folder / "findings.S3.yaml").write_text('  - { id: b, note: "PIR-001: not searched, the reader was down" }\n')
        assert "PIR-001#2" in since()
        (folder / "findings.S3.yaml").write_text("items:\n  - requirements: [PIR-001]\n")
        assert set(since()) == {"RFI-2026-001", "EVT-2027-vote"}, since()
        # what the fire's main agent wrote into the record counts, what another run wrote does not
        note = 'changes:\n  - at: "2026-12-24T05:00:00Z"\n    by: {}\n    summary: "Evidence: 2026-12-20/council."\n---\n'
        for by, due in (("2026-12-23T0355Z-intel", True), ("2026-12-24T0355Z-intel", False)):
            _put({"events/EVT-2027-vote.md": OPERATOR["events/EVT-2027-vote.md"][:-4] + note.format(by)})
            assert ("EVT-2027-vote" in since()) is due, (by, since())
        # a later fire that only printed it does not renew what an earlier one asked
        late = t.WORK / "2026-12-31T0355Z-intel"
        late.mkdir()
        (late / "probe.json").write_text(json.dumps({"threat_tasks": ["PIR-001#2"]}))
        row = next(x for x in t.fire_tasks("2026-12-31T0900Z-intel") if x["key"] == "PIR-001#2")
        assert (row["since"], row["printed"]) == ("2026-12-24T03:55:00Z", "2026-12-31T03:55:00Z"), row
    _with_state(body)


def test_the_slice_says_what_makes_a_question_asked():
    rows = tr.tasks([], NOW, None, SURFACE)
    text = t.task_section("S1", rows)
    assert "leaves its id in your findings file" in text and "not searched" in text and "each `ORG-` id" in text, text


def test_a_broken_record_costs_a_fire_that_record_alone():
    def body():
        _put(OPERATOR)
        _put({"events/EVT-2027-bad.md": "---\nid: EVT-2027-bad\ntype: event\ntitle: x\ncreated_at: soon\nstarts: \"2027-01-01\"\nends: \"2026-01-01\"\nwhy: y\n---\n",
              "scenarios/SCN-worse.md": "---\n- nonsense\n---\n", "requirements/README.md": "not a record\n"})
        (tr.DIR / "requirements/README.md").unlink()
        code, out, err = _run("digest", "--run", INTEL)
        assert code == 0 and "SCN-edge" in out and "EVT-2027-bad" in err and "SCN-worse" in err, (out[:300], err)
        code, out, _ = _run("check")
        assert code == 1 and "created_at 'soon' is no date" in out and "SCN-worse.md: does not parse" in out, out
        assert _run("sweep", "--run-id", INTEL)[0] == 0
    _with_state(body)


def test_the_readme_examples_are_valid_records_and_the_example_ships_empty():
    text = (_HERE.parent / "threat-model" / "README.md").read_text(encoding="utf-8")
    found = [tr.parse(b) for b in re.findall(r"```yaml\n(.*?)```", text, re.S)]
    assert [r["type"] for r in found] == ["pir", "rfi", "event", "scenario"]
    ctx = {"entries": {}, "registry": {}, "classes": tm.load_classes(), "tags": set(),
           "techniques": (cm.load_attack_dataset() or {}).get("techniques") or {}}
    for r in found:
        assert tr.problems_of(r, ctx) == [] and r["origin"] == "operator", (r["id"], tr.problems_of(r, ctx))
        assert r["id"] in text and f"{tr.FOLDERS[r['type']]}/" in text
        assert set(r["_given"]) <= tr.COMMON | tr.FIELDS[r["type"]]


def test_a_comment_behind_a_value_is_no_part_of_it():
    for line, want in (('a: "x # y"  # c', 'a: "x # y"'), ("a: b#c", "a: b#c"), ("a: it's  # c", "a: it's"), ("a:   # c", "a:"),
                       ("# whole", "# whole"), ('a: ["x", "y"]  # c', 'a: ["x", "y"]')):
        assert tr._plain(line) == want, (line, tr._plain(line))
    assert tr._plain("a: >\n  text # kept\nb: 1 # c") == "a: >\n  text # kept\nb: 1"


def test_the_real_store_gives_a_short_digest_and_no_indicator():
    if not suite_profile.only_upstream("test_the_real_store_gives_a_short_digest_and_no_indicator",
                                       "a young store has no ranking yet, and the gate checks its records"):
        return
    code, text, _ = _run("digest")
    landscape = "**Landscape**" + text.split("**Landscape**")[1]
    assert code == 0 and len(landscape) < 1500, len(landscape)
    for kind in ("Exposures", "Techniques in our sector", "Incidents in", "Names, weak evidence"):
        assert re.search(rf"^- {kind}\b.*: \S", landscape, re.M), landscape
    code, doc, _ = _run("build", "--json")
    assert json.loads(doc)["schema"] == tm.SCHEMA
    assert not re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b|\b[0-9a-f]{32,}\b|\[\.\]|hxxp", doc + text), "an indicator in the model"
    assert _run("check")[0] == 0, _run("check")[1]


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"  ok   {fn.__name__}")
        except Exception as exc:  # noqa: BLE001 (one broken test never hides the others)
            failed += 1
            print(f"  FAIL {fn.__name__}: {type(exc).__name__}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)

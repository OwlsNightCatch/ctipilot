#!/usr/bin/env python3
"""Offline self-test of the computed vulnerability layer: `vuln.py`, `vuln_engine.py`,
`vuln_sources.py` and `config/product-names.yaml`.

    python3 tools/test_vuln.py

A row that is cleared wrongly makes a team skip an update, so most tests pin what must NOT be
answered. tools/fixtures/vuln/ holds real CVE records with the answers a person checked
against the vendors, for made-up versions of no real organization.
"""
from __future__ import annotations

import contextlib
import gzip
import importlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts as cp  # noqa: E402
import vuln  # noqa: E402
import vuln_readback as rb  # noqa: E402
import vuln_engine as ve  # noqa: E402
import vuln_names as vn  # noqa: E402
import vuln_rules as vr  # noqa: E402
import vuln_known as vk  # noqa: E402
import vuln_rows as vw  # noqa: E402
import vuln_stream as vt  # noqa: E402
import vuln_sources as vs  # noqa: E402
import suite_profile  # noqa: E402

suite_profile.fixed_rules()  # before anything reads them. tools/test_vuln_rows.py gets them by importing this file

DATA = Path(__file__).resolve().parent / "fixtures" / "vuln"
TODAY, NOW = date(2026, 12, 25), datetime(2026, 12, 25, 12, 0, tzinfo=timezone.utc)
TABLE = vuln.load_table()
CASES = json.loads((DATA / "cases.json").read_text(encoding="utf-8"))
RECORDS = {r["cve"]: r for r in map(json.loads, (DATA / "records.jsonl").read_text(encoding="utf-8").splitlines())}
REDHAT = json.loads((DATA / "redhat.json").read_text(encoding="utf-8"))
RHEL = "red-hat-enterprise-linux-9"


def component(key="p", version=None, **k) -> dict:
    versions = [version] if isinstance(version, str) else version or []
    return {"name": key, "key": key, "class": "x", "versions": versions, "version_as_of": "2026-12-10", "exposure": "internal", "criticality": "medium", **k}


def rule(**k) -> dict:
    return {"cve": ["Example | Product"], "parts": [], "other": [], "assigners": ["example"], "scheme": "dotted", "branch": "2", "tested": "2026-12-25", **k}


def fact(*versions, match="name", **k) -> dict:
    """One made-up record. A version row is (lowest, end) or (lowest, end, "through") or a mapping."""
    rows = [v if isinstance(v, dict) else {"status": "affected", "version": v[0], "lessThanOrEqual" if len(v) > 2 else "lessThan": v[1]} for v in versions]
    row = {"vendor": "Example", "product": "Product", "defaultStatus": k.pop("default", "unaffected"), "versions": rows, "at": "affected[0]"}
    return {"cve": "CVE-2099-10001", "match": match, "affected": [row], "assigner": "example", "title": "t", "ssvc": None, "kev": "", "cvss": [], **k}


def answer(f, version, r=None, sources_ok=True, **c) -> tuple:
    return ve.compute(f, component(version=version, **c), r or rule(), TODAY, sources_ok)


def stored(cve: str, key: str) -> dict | None:
    """The fact the update would store for a real record."""
    got = ve.matches(RECORDS[cve], TABLE[key])
    if not got:
        return None
    f = {**RECORDS[cve], "match": got[0], "affected": got[1], "beside": got[2]}
    if cve in REDHAT and TABLE[key].get("redhat"):
        f["statement"] = {**vs.redhat_statement(REDHAT[cve], TABLE[key]["redhat"]), "read": TODAY.isoformat()}
    return f


# --- real records ------------------------------------------------------------

def test_every_hand_checked_case():
    wrong = []
    for cve, key, want, reason, fix in CASES["cases"]:
        f = stored(cve, key)
        if f is None:
            got = ("no match", "", "", "")
        else:
            got = ve.compute(f, component(key, CASES["versions"][key], patched_through="2026-12-10"), TABLE[key], TODAY)
        if (got[0], got[1], got[3] or "") != (want, reason, fix):
            wrong.append((cve, key, got, (want, reason, fix)))
    assert not wrong, wrong
    assert len(CASES["cases"]) >= 48


def test_a_net_framework_flaw_is_not_decided_by_the_windows_build():
    key = "microsoft-windows-11-24h2"
    f = stored("CVE-2026-142748", key)
    assert f["match"] == "part"
    for build in ("10.0.26100.1", "10.0.26100.99999"):
        assert ve.compute(f, component(key, build), TABLE[key], TODAY)[:2] == ("cannot-tell", "bundled-part")


def test_a_fixed_release_named_unaffected_is_no_all_clear_for_an_older_one():
    """"Red Hat build of Keycloak 26.6.8: unaffected" means fixed in 26.6.8."""
    key = "red-hat-build-of-keycloak-26-4"
    r = {**TABLE[key], "cve": [*TABLE[key]["cve"], "Red Hat | Red Hat build of Keycloak 26.6.* | CVE-2026-97846"]}
    got = ve.matches(RECORDS["CVE-2026-97846"], r)
    assert got and got[0] == "name"
    out = ve.compute({**RECORDS["CVE-2026-97846"], "match": "name", "affected": got[1]}, component(key, "26.4.16"), r, TODAY)
    assert out[:2] == ("cannot-tell", "package-needed") and "26.6.8" in out[3], out


def vendor_answer(cve, key, version) -> tuple:
    at = {"patched_through": version} if TABLE[key]["scheme"] == "rpm" else {"versions": [version]}
    return ve.compute(stored(cve, key), component(key, "9", **at), TABLE[key], TODAY)


def test_the_answer_turns_exactly_at_the_vendors_fix():
    wrong = [(cve, key, version, want, got) for cve, key, version, want, _ in CASES["vendor"]
             if (got := vendor_answer(cve, key, version))[0] != want]
    assert not wrong, wrong


def test_a_palo_alto_hotfix_counts_for_its_own_maintenance_release():
    """`lessThan` often holds the lowest hotfix of the branch, `changes` the fix of every other release."""
    key = "palo-alto-networks-pan-os"
    assert vendor_answer("CVE-2025-0108", key, "10.2.10-h13")[3] == "10.2.10-h14"
    assert vendor_answer("CVE-2026-0272", key, "11.1.13-h5")[3] == "11.1.13-h7"
    assert vendor_answer("CVE-2026-0272", key, "11.1.9")[3] == "11.1.10-h27", "the next release with a fix"
    good, bad = "unaffected", "affected"
    f = lambda *at, end="11.1.6-h3", low="11.1.0": fact({"status": "affected", "version": low, "lessThan": end,  # noqa: E731
                                                          "changes": [{"at": a, "status": s} for a, s in at]})
    ask = lambda f, v: answer(f, v, rule(scheme="panos"))[:2]  # noqa: E731
    again = f(("11.1.6-h3", good), ("11.1.6-h7", bad), ("11.1.6-h12", good))
    assert ask(again, "11.1.6-h9")[0] == "affected" and ask(again, "11.1.6-h5") == ("cannot-tell", "fix-later")
    assert ask(again, "11.1.6-h12")[0] == "fixed-installed" and ask(f(("11.1.6-h3", good), ("11.1.6-h7", bad)), "11.1.6-h9")[0] == "affected"
    assert ask(f(("11.1.6-h3", good), ("11.1.8-h?", good)), "11.1.6-h3") == ("cannot-tell", "version-form")
    assert ask(f(("11.1.6-h3", good), end="11.1.6"), "11.1.6-h2")[0] != "fixed-installed"
    assert ask(f(low="11.1.6-h1"), "11.1.5") == ("cannot-tell", "below-range")
    assert ask(f(end="11.1.6"), "11.1.6-h2") == ("cannot-tell", "bound-short") and ask(f(end="11.1.6"), "11.1.7-h2")[0] == "fixed-installed"
    two = f(("11.1.6-h3", good)); two["affected"][0]["versions"] += f(end="11.1.7")["affected"][0]["versions"]
    assert ask(two, "11.1.6-h3") == ("cannot-tell", "ranges-overlap") and ask(two, "11.1.7")[0] == "fixed-installed"
    assert ask(f(end="11.1.4-h4, 11.1.6-h1"), "11.1.5-h9") == ("affected", "in-range"), "several fixes in one field"


def test_a_part_or_a_similar_name_in_the_same_record_clears_nothing():
    f = stored("CVE-2026-50304", "microsoft-windows-server-2022")
    got = vendor_answer("CVE-2026-50304", "microsoft-windows-server-2022", "10.0.20348.5400")
    assert f["match"] == "name" and got[:2] == ("cannot-tell", "bundled-part") and ".NET" in got[2], got
    rows = lambda *names: [{"vendor": v, "product": "Tomcat" if v == "Apache" else "Apache Tomcat", "defaultStatus": "unaffected",  # noqa: E731
                            "versions": [{"status": "affected", "version": "10.1.0", "lessThanOrEqual": e}]} for v, e in names]
    r = TABLE["apache-tomcat"]
    kind, hit, beside = ve.matches({"affected": rows(("Apache Software Foundation", "10.1.60"), ("Apache", "10.1.70"))}, r)
    assert kind == "name" and [b["product"] for b in beside] == ["Tomcat"], beside
    f = {**fact(), "affected": hit, "beside": beside, "assigner": "apache"}
    assert answer(f, "10.1.62", r)[:2] == ("cannot-tell", "name-unconfirmed")
    assert answer({**f, "beside": []}, "10.1.62", r)[0] == "fixed-installed" and answer(f, "10.1.60", r)[0] == "affected"


def test_a_bound_that_names_the_release_clears_no_build_of_it():
    dotted = rule(branch="1")
    for end, ours in (("12.3.2", "12.3.2.4165"), ("12.3.2.0", "12.3.2.4165"), ("12.3", "12.3.2.4165"), ("12", "12.0.1")):
        assert answer(fact(("12.0", end) if end != "12" else ("11", end)), ours, dotted)[:2] == ("cannot-tell", "bound-short"), (end, ours)
    assert answer(fact(("8.0", "8.0 U3")), "8.0U3m", rule(scheme="vsphere"))[:2] == ("cannot-tell", "bound-short")
    assert answer(fact(("12.0", "12.3.2")), "12.3.3.1", dotted)[0] == "fixed-installed"
    assert answer(fact(("12.0", "12.3.2")), "12.3.20", dotted)[0] == "fixed-installed", "12.3.20 is no build of 12.3.2"


def test_a_later_change_in_our_branch_clears_nothing_and_the_detail_names_the_range_we_passed():
    f = fact({"status": "affected", "version": "7.4.0", "lessThan": "7.4.5", "changes": [{"at": "7.4.9", "status": "unaffected"}]})
    assert answer(f, "7.4.6")[:2] == ("cannot-tell", "fix-later") and answer(f, "7.4.9")[0] == "fixed-installed"
    assert answer(fact(("7.4.0", "7.4.4", "through"), ("7.4.7", "7.4.12")), "7.4.5")[2] == "7.4.5 > 7.4.4"


# --- the second reader --------------------------------------------------------

def test_the_second_reader_finds_every_class_the_review_found():
    say = lambda f, v, beside=(), **k: rb.contradiction(f["affected"], list(beside), v, **k)  # noqa: E731
    low = fact({"status": "affected", "version": "11.1.0", "lessThan": "11.1.4-h34", "changes": [
        {"at": "11.1.4-h34", "status": "unaffected"}, {"at": "11.1.13-h7", "status": "unaffected"}]})
    assert "later fix, 11.1.13-h7" in say(low, "11.1.13-h5", hotfixes=True) and not say(low, "11.1.13-h7", hotfixes=True)
    assert not say(low, "11.1.14", hotfixes=True) and not say(low, "11.1.4-h34", hotfixes=True)
    assert "Tomcat" in say(fact(("10.1.0", "10.1.9")), "10.1.62", [{"product": "Tomcat"}])
    assert "not our build" in say(fact(("12", "12.3.2")), "12.3.2.4165") and "not our build" in say(fact(("8.0", "8.0 U3")), "8.0 U3m")
    again = fact({"status": "affected", "version": "7.4.0", "lessThan": "7.4.3", "changes": [{"at": "7.4.5", "status": "affected"}]})
    assert "affected again" in say(again, "7.4.6")
    assert say(fact(("7.4.0", "7.4.9")), "7.4.8") and say(fact(("7.4.0", "7.4.9", "through")), "7.4.9") and not say(fact(("7.4.0", "7.4.9")), "7.4.9")
    assert say(fact(("10.1.0-M1", "10.1.0")), "10.1.0-M5") and not say(fact(("10.1.0-M1", "10.1.0")), "10.1.0")
    assert "vuln_engine" not in Path(rb.__file__).read_text(encoding="utf-8").split('"""')[2], "it shares no code"
    keep, rb.contradiction = rb.contradiction, lambda *a, **k: "it says otherwise"
    try:
        got = ve.evaluate(fact(("7.4.0", "7.4.5")), component(version="7.4.9"), rule(), TODAY)
    finally:
        rb.contradiction = keep
    assert (got["answer"], got["reason"]) == ("cannot-tell", "readers-disagree") and "it says otherwise" in got["detail"]


def test_no_tested_rule_contradicts_a_stored_record_next_to_any_fix():
    """What the review did by hand, over the fixtures. `vuln.py readback` does it over the full list."""
    e = vuln.Estate({"attack_surface": {"components": [{"name": k, "product": k, "versions": []} for k in TABLE]},
                     "vulnerability_layer": {"answers": []}}, TABLE)
    state = SimpleNamespace(facts={(cve, key): {**f, "product": key} for cve in RECORDS for key in TABLE if (f := stored(cve, key))})
    tried, cleared, wrong = vuln.readback(e, state, TODAY)
    assert not wrong and tried > 1000 and cleared > 100, (tried, cleared, wrong[:5])
    keep, ve._by_hotfix = ve._by_hotfix, lambda own, v, ours, *_: ("fixed-installed", "fixed-in-branch", "wrong on purpose", None)
    try:
        assert len(vuln.readback(e, state, TODAY)[2]) > 20, "a broken rule is found"
    finally:
        ve._by_hotfix = keep


def test_an_exploited_flaw_the_record_clears_is_confirmed_once():
    r = rule(corrected=[])
    f = {**fact(("7.4.0", "7.4.5")), "kev": "2026-12-20"}
    row = lambda r=r, f=f, v="7.4.9", **k: ve.evaluate(f, component(version=v), r, TODAY, **k)  # noqa: E731
    assert row()["answer"] == "fixed-installed" and row()["confirm"] is True
    assert row(f={**f, "kev": ""})["confirm"] is False and row(f={**f, "kev": ""}, entry_exploited=True)["confirm"] is True
    settled = rule(corrected=["CVE-2099-10001 | 7.4.5 | https://example.org/advisory"])
    assert row(settled)["confirm"] is False and row(settled)["answer"] == "fixed-installed"
    assert row(v="7.4.1")["confirm"] is False
    a = {"cve": "CVE-2099-10001", "component": "p", "answer": "not-affected", "reason": "read", "date": "2026-12-01", "review_by": "2026-12-30"}
    assert row(answers=[a])["confirm"] is False


def test_a_fix_the_vendor_moved_later_counts():
    """Broadcom found its first vCenter fix incomplete, corrected the advisory and left the CVE record."""
    f, r = stored("CVE-2024-38812", "vmware-vcenter-server"), TABLE["vmware-vcenter-server"]
    ask = lambda version, rule=r: ve.compute(f, component("vmware-vcenter-server", version), rule, TODAY)  # noqa: E731
    assert ask("8.0 U3b", {**r, "corrected": []})[0] == "fixed-installed"  # what the record alone says
    assert ask("8.0 U3b")[1::2] == ("record-outdated", "8.0 U3d")
    assert ask("8.0 U3a")[0] == "affected" and ask("8.0 U3a")[3] == "8.0 U3d"
    assert ask("7.0 U3s")[3] == "7.0 U3t"
    assert "CVE | fixed version" in "".join(vuln.table_problems({"x": {**r, "corrected": ["CVE-2024-38812 | soon"]}}))


def test_a_fixed_version_is_a_question_when_the_vendor_asks_for_more():
    """The fifth class: the comparison is right and the vendor says the update alone does not close the flaw."""
    for cve, key, version, below in (("CVE-2026-94182", "papercut-mf", "25.0.14", "25.0.13"), ("CVE-2026-94182", "papercut-mf", "26.0.7", "26.0.6"),
                                     ("CVE-2026-125165", "typo3-cms", "14.3.12", "14.3.11"), ("CVE-2024-56337", "apache-tomcat", "10.1.34", "10.1.33"),
                                     ("CVE-2024-21302", "microsoft-windows-server-2019", "10.0.17763.9245", ""), ("CVE-2024-21302", "microsoft-windows-server-2022", "10.0.20348.5870", ""),
                                     ("CVE-2024-21302", "microsoft-windows-11-24h2", "10.0.26100.10248", ""), ("CVE-2026-0386", "microsoft-windows-server-2022", "10.0.20348.4648", "10.0.20348.4646"),
                                     ("CVE-2024-38202", "microsoft-windows-server-2019", "10.0.17763.6414", "10.0.17763.6413"),
                                     ("CVE-2024-38202", "microsoft-windows-server-2022", "10.0.20348.2762", "10.0.20348.2761")):
        r = TABLE[key]
        got = ve.evaluate(stored(cve, key), component(key, version), r, TODAY)
        assert (got["answer"], got["reason"]) == ("cannot-tell", "more-than-update") and "https://" in got["detail"], (cve, got)
        assert ve.compute(stored(cve, key), component(key, version), {**r, "more_than_update": []}, TODAY)[0] == "fixed-installed", "what the record alone says"
        if below:
            low = ve.evaluate(stored(cve, key), component(key, below), r, TODAY)
            assert low["answer"] == "affected" and any("more than the update" in n for n in low["notes"]), (cve, low)
    problems = "".join(vuln.table_problems({"x": {**TABLE["typo3-cms"], "more_than_update": ["CVE-2026-125165 | soon"], "by_vendor": "maybe"}}))
    assert "besides the update" in problems and "by_vendor" in problems


def test_no_row_of_a_comparison_carries_the_old_words():
    """Ruling 10: only a vendor's statement or a person says "not affected". Every output is searched."""
    import re
    old = re.compile(r"not[ _-]*affected|unaffected version|\bcleared\b|closes", re.I)
    r = TABLES["example-product"]
    table = {"example-product": {**r, "more_than_update": ["CVE-2099-10009 | switch the old login off as well | https://example.org/a"]},
             "example-linux": {**TABLES["example-linux"]}}
    e = estate(PRODUCT, {**PRODUCT, "name": "Linux", "product": "example-linux", "versions": ["9"], "patched_through": "2026-12-10"}, table=table)
    good = {"status": "unaffected", "version": "7.4.0", "lessThan": "7.4.9"}
    rows = {"CVE-2099-10001": fact(("7.4.0", "7.4.5")), "CVE-2099-10002": fact(good), "CVE-2099-10008": fact(("7.4.0", "7.4.3")), "CVE-2099-10009": fact(("7.4.0", "7.4.5"))}
    facts = {(c, "example-product"): {**f, "cve": c, "product": "example-product", "published": "2024-01-01" if c.endswith("8") else "2026-12-01", "kev": "2026-12-02"} for c, f in rows.items()}
    facts["CVE-2099-10003", "example-linux"] = {**fact(), "cve": "CVE-2099-10003", "product": "example-linux", "published": "2026-12-01",
                                                "statement": {"state": "fixed", "packages": ["p"], "last": "2026-12-02", "advisory": "", "read": "2026-12-25"}}
    state = SimpleNamespace(facts=facts, answers={}, names={}, cursor={"sources": {"cve-list": {"read": "2026-12-25T11:00Z"}}, "rules": e.fingerprints(), "from": {k: vuln.ALL for k in table}})
    got = {r["cve"]: (r["answer"], r["reason"]) for r in vuln.compute(e, state, NOW)}
    assert got == {"CVE-2099-10001": ("fixed-installed", "fixed-in-branch"), "CVE-2099-10002": ("fixed-installed", "vendor-range"), "CVE-2099-10003": ("fixed-installed", "errata-installed"),
                   "CVE-2099-10008": ("fixed-installed", "fixed-in-branch"), "CVE-2099-10009": ("cannot-tell", "more-than-update")}, got
    outputs = {"show": vuln.show(e, state, NOW, {}), "show --all": vuln.show(e, state, NOW, {}, all_=True), "json": vuln.show(e, state, NOW, {}, as_json=True),
               "json --all": vuln.show(e, state, NOW, {}, all_=True, as_json=True), "check": "\n".join(sum(vuln.check(e, table, state, NOW, {}), [])),
               "readback": str(vuln.readback(e, state, TODAY)), **{c: vuln.explain(e, state, NOW, {}, c) for c, _ in facts}}
    for name, text in outputs.items():
        text = text.replace("unaffected 7.4.0 to before 7.4.9", "")  # explain quotes the record itself
        assert not old.search(text), (name, old.search(text)[0], text[max(0, old.search(text).start() - 80):][:200])
        if name in ("show", "show --all", "json --all") or got.get(name, ("",))[0] == "fixed-installed":
            assert ve.FIXED_NOTE in text, name
    data = json.loads(outputs["json --all"])
    assert all(ve.FIXED_NOTE in r["notes"] for r in data["fixed_installed"]) and len(data["fixed_installed"]) == 4 and "not_affected" not in data
    assert "switch the old login off" in outputs["CVE-2099-10009"]
    for reason in (*ve.COMPARED, "errata-installed"):
        assert ve.REASONS[reason][0] == "fixed-installed" and not old.search(ve.REASONS[reason][1])
    docs = [Path(vuln.ROOT) / f for f in ("config/product-names.yaml", "docs/adr/0044-a-computed-vulnerability-layer-beside-the-entries.md")]
    assert not [f.name for f in docs if re.search(r"not[ _-]affected", f.read_text(encoding="utf-8").replace("0045-not-affected", ""), re.I)]
    for name in ("docs/vulnerability-layer.md", "docs/adr/0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md"):
        for part in (Path(vuln.ROOT) / name).read_text(encoding="utf-8").splitlines():  # the two that explain the words say whose they are
            assert not re.search(r"not[ _-]affected", part.replace("0045-not-affected", ""), re.I) or re.search(r"vendor|person|statement|known_not_affected|never", part), (name, part[:160])


def test_a_statement_still_says_not_affected_and_nobody_elses_word_does():
    every = lambda **k: fact({"status": "unaffected", "version": "*", **k})  # noqa: E731
    assert answer(every(), "7.4.9")[:2] == ("not-affected", "vendor-says-so")
    assert answer(every(), "7.4.9", rule(by_vendor="no"))[:2] == ("cannot-tell", "not-vendor-record"), "written by a third party"
    for tested in ("2026-12-25", ""):  # N3: with a bound it is a range like every other
        got = ve.evaluate(every(lessThan="10.1.5"), component(version="10.1.62"), rule(tested=tested), TODAY)
        assert (got["answer"], got["reason"]) == ("cannot-tell", "branch-not-listed"), got
    assert ve.evaluate(every(lessThanOrEqual="7.4.9"), component(version="7.4.9"), rule(), TODAY)["reason"] == "vendor-range"
    assert "speaks for our version" in rb.contradiction(every(lessThan="10.1.5")["affected"], [], "10.1.62")
    keep, asked = rb.contradiction, []
    rb.contradiction = lambda *a, **k: asked.append(a) or "it says otherwise"
    try:
        assert ve.evaluate(every(), component(version="7.4.9"), rule(tested=""), TODAY)["reason"] == "readers-disagree" and asked, "the second reader is asked here too"
    finally:
        rb.contradiction = keep


def test_shapes_that_say_nothing_about_our_version_clear_nothing():
    later = fact({"status": "unaffected", "version": "13.4.42", "lessThanOrEqual": "*"})
    assert answer(later, "14.1.0", rule(branch="1"))[:2] == ("cannot-tell", "branch-not-listed") and answer(later, "13.4.50", rule(branch="1"))[0] == "fixed-installed"
    assert rb.contradiction(later["affected"], [], "14.1.0", 1) and not rb.contradiction(later["affected"], [], "13.4.50", 1)
    one = fact({"status": "affected", "version": "11.1.2-h9", "lessThan": "11.1.2-h14", "changes": [{"at": "11.1.2-h14", "status": "unaffected"}]})
    two = json.loads(json.dumps(one))
    two["affected"][0]["versions"][0]["changes"].append({"at": "11.1.3-h10", "status": "unaffected"})  # CVE-2024-9472: "and all later versions"
    pan = rule(scheme="panos")
    assert answer(one, "11.1.13", pan)[:2] == ("cannot-tell", "branch-not-listed") and answer(one, "11.1.2-h14", pan)[0] == "fixed-installed"
    assert answer(two, "11.1.13", pan)[0] == "fixed-installed"
    assert rb.contradiction(one["affected"], [], "11.1.13", hotfixes=True) and not rb.contradiction(two["affected"], [], "11.1.13", hotfixes=True)
    line, vs_ = fact(("8.0 U2", "8.0 U2e")), rule(scheme="vsphere")
    assert answer(line, "8.0 U3a", vs_)[:2] == ("cannot-tell", "branch-not-listed") and answer(line, "8.0 U2e", vs_)[0] == "fixed-installed"
    assert answer(fact(("8.0", "8.0 U2e")), "8.0 U3a", vs_)[0] == "fixed-installed", "a range of the whole branch"
    assert rb.contradiction(line["affected"], [], "8.0 U3a") and not rb.contradiction(line["affected"], [], "8.0 U2e")


# --- what must never be answered ---------------------------------------------

def test_unsafe_versions_are_refused():
    f = fact(("7.4.0", "7.4.13"), ("7.2.0", "7.2.20"))
    for version, reason in (("7.4.13 hotpatch", "hotpatch-build"), ("7.4.13-hotfix2", "hotfix-build"), ("7.4.13.0.1.2-ENG", "hotfix-build"),
                            ("seven", "version-form"), ("7.4.x", "version-form"), ([], "version-missing"),
                            ("automatic", "updates-itself"), ("hosted", "hosted-service"), ("7.6.1", "branch-not-listed")):
        assert answer(f, version)[:2] == ("cannot-tell", reason), (version, answer(f, version))


def test_unsafe_records_are_refused():
    e = lambda **k: {"status": "affected", **k}  # noqa: E731
    for f, version, reason, r in (
            (fact(("2025.1", "2026.4")), "26.4", "scheme-changed", rule(branch="0")),
            (fact(("7.4.0", "7.4.5"), ("7.4.0", "7.4.20")), "7.4.10", "ranges-overlap", None),
            (fact(("7.4.0", "7.4.5"), ("0", "8.0.0")), "7.4.10", "ranges-overlap", None),
            (fact(("7.4.9", "7.4.5")), "7.4.10", "range-broken", None),
            (fact(("7.0.0", "7.4", "through")), "7.4.10", "bound-short", None),
            (fact(("7.4.0", "7.4.5-hotfix1")), "7.4.10", "hotfix-build", None),
            (fact(("7.4.0", "the fifth update")), "7.4.10", "version-form", None),
            (fact(("7.4.8", "7.4.9")), "7.4.2", "below-range", None),
            (fact(e(version="7.4.3")), "7.4.10", "single-versions", None),
            (fact(e(version="see advisory")), "7.4.10", "single-versions", None),
            (fact(e(version="0", lessThan="*", changes=[{"at": "7.4.9-hotfix1", "status": "unaffected"}])), "7.4.10", "hotfix-build", None),
            (fact(), "7.4.10", "branch-not-listed", None),
            (fact(e(version="7.4.1")), "7.4.10", "list-without-ranges", rule(scheme="list"))):
        got = answer(f, version, r)
        assert got[:2] == ("cannot-tell", reason), (reason, got)


def test_a_looked_up_fix_needs_the_vendor_a_tested_rule_and_a_fresh_version():
    f = fact(("7.4.0", "7.4.9"))
    assert answer(f, "7.4.9") == ("fixed-installed", "fixed-in-branch", "7.4.9 >= 7.4.9", "7.4.9")
    assert answer(f, "7.4.8")[:2] == ("affected", "in-range")
    for got, reason in ((answer({**f, "assigner": "someone"}, "7.4.9"), "not-vendor-record"),
                        (answer(f, "7.4.9", rule(tested="")), "rule-untested"),
                        (answer(fact(("7.4.0", "7.4.9"), default="affected"), "7.4.9"), "default-affected"),
                        (answer(f, "7.4.9", version_as_of="2026-06-01"), "version-old"),
                        (answer(f, "7.4.9", version_as_of=""), "version-old"),
                        (answer(f, "7.4.9", version_as_of="2027-01-01"), "version-old"),
                        (answer(f, "7.4.9", sources_ok=False), "source-unread"),
                        (answer({**f, "unread": True}, "7.4.9"), "source-unread")):
        assert got[:2] == ("cannot-tell", reason), (reason, got)
    assert answer(f, "7.4.8", sources_ok=False)[0] == "affected", "bad news needs no fresh source"


def test_the_worst_of_several_versions_or_rows_counts():
    f = fact(("7.4.0", "7.4.9"))
    assert answer(f, ["7.4.9", "7.4.1"])[0] == "affected"
    assert answer(f, ["7.4.9", "7.6.1"])[0] == "cannot-tell"
    two = {**f, "affected": f["affected"] + fact(("7.4.0", "7.4.12"))["affected"]}
    assert answer(two, "7.4.9")[0] == "affected"


def test_a_similar_name_or_a_nameless_record_is_a_question():
    r = rule(like="product (plus|edition)", other=["Example | Product Plus Viewer | CVE-2099-1"])
    record = lambda product, vendor="Example", text="": {"affected": [{"vendor": vendor, "product": product}], "title": "", "text": text}  # noqa: E731
    assert ve.matches(record("PRODUCT"), r)[0] == "name"
    assert ve.matches(record("Product Edition 9"), r)[0] == "like"
    assert ve.matches(record("Product Plus Viewer"), r) is None and ve.matches(record("Thing"), r) is None
    assert ve.matches(record("Product", "Else"), rule())[0] == "like", "the vendor differs"
    assert ve.matches(record("n/a", text="A flaw in product edition 3"), r)[0] == "text"
    assert answer(fact(match="like"), "7.4.9")[:2] == ("cannot-tell", "name-unconfirmed")


def test_a_distribution_is_decided_by_the_vendors_statement():
    r, f = rule(scheme="rpm", redhat="Red Hat Enterprise Linux 9"), fact(default="affected")
    say = lambda state, last="2026-12-01", read="2026-12-20", **c: answer({**f, "statement": {"state": state, "packages": ["samba"], "last": last, "read": read}}, "9.8", r, **c)[:2]  # noqa: E731
    old = {"patched_through": "2026-12-10"}
    assert say("fixed", **old) == ("fixed-installed", "errata-installed")
    assert say("fixed", "2026-12-10", **old) == ("affected", "erratum-after-patch-date"), "the same day may have come after the update"
    assert say("fixed") == ("cannot-tell", "patch-date-missing")
    assert say("open", **old) == ("affected", "no-fix-if-installed")
    assert say("open", packages=["openssl"], **old) == ("cannot-tell", "package-not-listed")
    assert say("open", packages=["Samba"], **old)[0] == "affected"
    assert say("not-affected") == ("not-affected", "vendor-says-so")
    for read in ("", "2026-12-17", "2027-01-01"):  # changed since, older than a week, impossible
        assert say("not-affected", read=read) == say("fixed", read=read, **old) == ("cannot-tell", "source-unread"), read
    assert say("not-affected", read="2026-12-18")[0] == "not-affected" and say("open", read="")[0] == "affected"
    assert say("investigating") == ("cannot-tell", "vendor-investigates")
    assert say("unread") == ("cannot-tell", "source-unread")
    assert say("none") == ("cannot-tell", "package-needed")
    assert say("fixed", sources_ok=False, **old) == ("cannot-tell", "source-unread")
    assert answer(f, "9.8", r)[:2] == ("cannot-tell", "package-needed"), "without a statement"


def test_a_fix_for_one_package_and_an_open_one_beside_it():
    # CVE-2026-80789 on 2026-12-26: the erratum for `kernel` was out, only `kernel-rt` was open, and the answer was "no fix yet"
    release = "Red Hat Enterprise Linux 9"
    doc = {"affected_release": [{"product_name": release, "package": "kernel-0:5.14.0-741.36.1.el9_9", "release_date": "2026-12-16T00:00:00Z", "advisory": "RHSA-2026:116455"},
                                {"product_name": release, "package": "perf-0:5.14.0-1.el9", "release_date": "2026-11-02T00:00:00Z", "advisory": "RHSA-2026:100"}],
           "package_state": [{"product_name": release, "fix_state": "Affected", "package_name": "kernel-rt"}]}
    said = vs.redhat_statement(doc, release)
    assert said["also"] == {"last": "2026-12-16", "advisory": "RHSA-2026:116455", "packages": ["kernel", "perf"], "older": {"perf": ["2026-11-02", "RHSA-2026:100"]}}
    oval = vv._said({"open": [("Affected", ["kernel-rt"])], "ask": [], "clean": False, "impact": "important", "score": None,
                     "fixed": [("2026-12-16", "RHSA-2026:116455", ["kernel"]), ("2026-11-02", "RHSA-2026:100", ["perf"])]})
    assert oval["also"] == said["also"], "both sources of Red Hat say the same"
    assert vv._few({**said["also"], "packages": ["perf", *(f"a{n}" for n in range(20))]}, ["perf"])["older"] == {"perf": ["2026-11-02", "RHSA-2026:100"]}
    r = rule(scheme="rpm", redhat=release)
    say = lambda state="open", **c: answer({**fact(default="affected"), "statement": {**said, "state": state, "read": "2026-12-20"}}, "9.8", r, **c)  # noqa: E731
    fixed = "fixed in kernel (RHSA-2026:116455 of 2026-12-16), perf (RHSA-2026:100 of 2026-11-02)"
    for c in ({"patched_through": "2026-11-30"}, {"patched_through": "2026-12-16"}, {}, {"patched_through": "2026-11-30", "packages": ["kernel", "kernel-rt"]}):
        assert say(**c) == ("affected", "erratum-after-patch-date", f"{fixed}, open in kernel-rt", "errata of 2026-12-16"), c
        assert say("investigating", **c)[:3] == ("affected", "erratum-after-patch-date", f"{fixed}, under investigation in kernel-rt"), c
    # the erratum is installed: what stays open is named, and so is what was fixed
    assert say(patched_through="2026-12-20") == ("affected", "no-fix-if-installed", f"open in kernel-rt, {fixed}", None)
    assert say(patched_through="2026-11-30", packages=["kernel-rt"]) == ("affected", "no-fix-if-installed", f"open in kernel-rt, {fixed}", None)
    assert say(patched_through="2026-11-30", packages=["kernel"]) == ("affected", "erratum-after-patch-date", fixed, "errata of 2026-12-16")
    assert say(patched_through="2026-11-30", packages=["samba"])[1] == "package-not-listed"
    # and the sentence of the advisory, which the research agent reads
    row = lambda reason, detail, fix: vr._sentences({"cve": "CVE-2099-1001", "reason": reason}, {"detail": detail, "fixed": fix, "exploited": None, "entry": None}, "9.8", {"name": "Linux", "patched_through": "2026-11-30"}, release)[0]  # noqa: E731
    text = row(*say(patched_through="2026-11-30")[1:])
    assert "RHSA-2026:116455" in text and "open in kernel-rt" in text and "no fix" not in text, text
    assert "names no fix for the open package: open in kernel-rt" in row(*say(patched_through="2026-12-20")[1:])


def test_red_hats_statement_takes_the_worst_word():
    doc = {"affected_release": [{"product_name": RHEL, "package": "samba-0:4.1", "release_date": "2026-12-01T00:00:00Z", "advisory": "A"},
                                {"product_name": RHEL, "package": "ipa-0:4", "release_date": "2026-12-05T00:00:00Z", "advisory": "B"},
                                {"product_name": "other", "package": "x-1", "release_date": "2026-12-09T00:00:00Z"}]}
    got = vs.redhat_statement(doc, RHEL)
    assert (got["state"], got["last"], got["advisory"], got["packages"]) == ("fixed", "2026-12-05", "B", ["ipa", "samba"])
    state = lambda *s: vs.redhat_statement({**doc, "package_state": [{"product_name": RHEL, "fix_state": x, "package_name": "p"} for x in s]}, RHEL)["state"]  # noqa: E731
    assert state("Not affected", "Affected") == "open" and state("Will not fix") == "open"
    assert state("Under investigation") == "investigating" and state("Not affected") == "fixed"
    assert vs.redhat_statement({"package_state": {"product_name": RHEL, "fix_state": "Not affected"}}, RHEL)["state"] == "not-affected"
    assert vs.redhat_statement({}, RHEL)["state"] == "none"


# --- priority ----------------------------------------------------------------

def test_priority_and_missing_facts():
    row = lambda policy=None, entry=False, f=None, **c: ve.evaluate(  # noqa: E731
        f or fact(("7.4.0", "7.4.9")), component(version="7.4.1", **c), rule(), TODAY, policy=policy, entry_exploited=entry)
    ssvc = {"exploitation": "none", "automatable": "yes", "impact": "total"}
    base = fact(("7.4.0", "7.4.9"), ssvc=ssvc)
    assert row()["class"] == "update"
    assert row(f={**base, "kev": "2026-12-20"})["class"] == "update", "the engine holds no rule of its own. `vuln.compute` makes a row urgent that a rule takes"
    assert row({"urgent": ["exploited"]}, entry=True)["class"] == "urgent"
    assert row(f=base)["class"] == "update" and row({"urgent": ["exposed + automatable + total"]}, f=base, exposure="internet-facing")["class"] == "urgent"
    assert row(f=base, exposure="internet-facing")["deadline"] == "3 days"
    assert row({"deadline": "none"}, f=base)["deadline"] == ""
    assert row({"urgent": ["high-criticality + automatable"]}, f=base, criticality="high")["class"] == "urgent"
    assert row({"urgent": ["kev"]}, entry=True)["class"] == "update"
    assert row(f={**base, "kev": None})["severity"]["exploited"] is None, "an unread catalogue is no `no`"
    v = row(f=fact(("7.4.0", "7.4.9"), cvss=[[9.8, "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"]]), exposure="internet-facing")
    assert any("CISA has not assessed" in n for n in v["notes"])
    q = ve.evaluate({**fact(match="like"), "kev": "2026-12-20"}, component(version="7.4.1"), rule(), TODAY, policy={"urgent": ["exploited"]})
    assert (q["answer"], q["class"]) == ("cannot-tell", "urgent"), "an exploited flaw is urgent while the question is open"


def test_a_persons_answer_counts_until_its_review_day():
    a = {"cve": "CVE-2099-10001", "component": "p", "answer": "not-affected", "reason": "off", "date": "2026-12-01", "review_by": "2026-12-25"}
    row = lambda a: ve.evaluate(fact(("7.4.0", "7.4.9")), component(version="7.4.1"), rule(), TODAY, answers=[a])  # noqa: E731
    got = row(a)
    assert (got["answer"], got["reason"], got["class"], got["computed"]) == ("not-affected", "answered-by-person", "none", "affected (in-range)")
    assert row({**a, "review_by": "2026-12-24"})["answer"] == "affected"
    assert row({**a, "component": "q"})["answer"] == "affected"


def test_every_answer_uses_the_fixed_vocabulary():
    source = Path(ve.__file__).read_text(encoding="utf-8")
    for reason in ve.REASONS:
        assert source.count(f'"{reason}"') >= 2, f"{reason} is never given"
    assert set(ve.URGENT_WORDS) == cp.LAYER_URGENT_WORDS and set(ve.SELF_MANAGED) == cp.LAYER_SELF_MANAGED


# --- the naming table --------------------------------------------------------

def test_the_naming_table_is_valid_and_says_what_is_tested():
    assert vuln.table_problems(TABLE) == [], vuln.table_problems(TABLE)
    proven = {}
    for cve, key, version, want, page in CASES["vendor"]:
        assert page.startswith("https://") and "nvd.nist.gov" not in page and "cve.org" not in page, page
        order = ve.parse(TABLE[key]["scheme"], version) or version
        proven.setdefault((key, cve, order[:int(TABLE[key]["branch"])]), []).append((order, want))
    turns = {key for (key, *_), rows in proven.items() for (a, x) in rows for (b, y) in rows if a < b and x != "fixed-installed" == y}
    for key, r in TABLE.items():
        if r.get("tested"):
            assert key in turns, f"{key} is marked tested without a vendor case at the fix and one just below it"
    broken = {"bad key": {**TABLE["typo3-cms"], "scheme": "magic"}, "x": {**TABLE["typo3-cms"], "cve": ["TYPO3 | TYPO3 CMS"], "example": "?", "tseted": "1"}}
    text = "\n".join(vuln.table_problems(broken))
    for needle in ("slug", "magic", "CVE that shows it", "not readable", "tseted"):
        assert needle in text, (needle, text)


# --- sources -----------------------------------------------------------------

def _git(cwd, *args, day="2026-12-01"):
    env = {**os.environ, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null", "GIT_AUTHOR_DATE": f"{day}T00:00:00Z", "GIT_COMMITTER_DATE": f"{day}T00:00:00Z"}
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(name, None)
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false", *args], cwd=cwd, env=env, check=True, capture_output=True, timeout=30)


def raw_record(cve, product="Product", vendor="Example", state="PUBLISHED", published="2026-12-10", versions=(("7.4.0", "7.4.9"),), **k) -> dict:
    cna = {"title": f"Flaw in {product}", "affected": [{"vendor": vendor, "product": product, "defaultStatus": "unaffected",
           "versions": [{"status": "affected", "version": a, "lessThan": b} for a, b in versions]}]}
    return {"cveMetadata": {"cveId": cve, "state": state, "datePublished": f"{published}T00:00:00Z", "dateUpdated": k.get("updated", published), "assignerShortName": "example"},
            "containers": {"cna": cna}}


def _put(repo: Path, record, cve=None):
    cve = cve or record["cveMetadata"]["cveId"]
    _, year, number = cve.split("-")
    f = repo / "cves" / year / f"{number[:-3]}xxx" / f"{cve}.json"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(record if isinstance(record, str) else json.dumps(record), encoding="utf-8")


@contextlib.contextmanager
def origin():
    """A local git repository in the layout of the CVE list, and a cache folder."""
    with tempfile.TemporaryDirectory() as d:
        repo = Path(d) / "origin"
        repo.mkdir()
        _git(repo, "init", "-q", "-b", "main")
        _git(repo, "config", "uploadpack.allowFilter", "true")
        _git(repo, "config", "uploadpack.allowAnySHA1InWant", "true")
        _put(repo, raw_record("CVE-2099-0001", published="2026-10-01"))
        (repo / "cves" / "delta.json").write_text("[]", encoding="utf-8")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "1", day="2026-11-01")
        _git(repo, "tag", "cve_2026-11-23_0000Z")
        yield repo, Path(d) / "cache"


def test_the_cve_list_is_read_by_what_changed():
    with origin() as (repo, cache):
        _put(repo, raw_record("CVE-2099-10001"))
        _put(repo, "{broken", "CVE-2099-10002")
        (repo / "cves" / "delta.json").write_text("[1]", encoding="utf-8")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "2", day="2026-12-10")
        reader = vs.CveList(cache, f"file://{repo}")
        reader.refresh()
        first = reader.commit
        blobs = reader.changed(reader.state_of("2026-11-25"), added=True)
        assert set(blobs) == {"CVE-2099-10001", "CVE-2099-10002"}, blobs
        got = dict(reader.records(blobs))
        assert got["CVE-2099-10002"] is None and got["CVE-2099-10001"]["affected"][0]["product"] == "Product"
        assert set(reader.blobs(["CVE-2099-0001", "CVE-2099-77777"])) == {"CVE-2099-0001"}
        _put(repo, raw_record("CVE-2099-10003"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-11")
        again = vs.CveList(cache, f"file://{repo}")
        again.refresh()
        assert set(again.changed(again.base(first, "2026-12-10"))) == {"CVE-2099-10003"}, "only what is new since the last read"
        shutil.rmtree(cache)
        again.refresh()
        assert set(again.changed(again.base(first, "2026-12-10"))) == {"CVE-2099-10003"}, "the last commit is fetched again"
        assert again.base("0" * 40, "2026-11-25") == "refs/tags/cve_2026-11-23_0000Z", "a lost commit falls back to the day"
        try:
            again.state_of("2026-10-01")
        except vs.SourceError as exc:
            assert "no daily tag" in str(exc)
        else:
            raise AssertionError("a day without a tag was read")
        again.refresh(whole=True)
        assert len(again.all()) == 4 and sum(r is not None for _, r in again.records(again.all())) == 3
        keep, vs.CLONE_KEEP = vs.CLONE_KEEP, 1
        try:
            again.tidy()
        finally:
            vs.CLONE_KEEP = keep
        assert not again.dir.exists(), "the contents of a backfill do not stay"


def test_the_copy_is_read_where_git_enters_a_bare_repository_only_by_name():
    names = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "safe.bareRepository", "GIT_CONFIG_VALUE_0": "explicit"}
    saved = {k: os.environ.get(k) for k in names}
    with origin() as (repo, cache):
        os.environ.update(names)
        try:
            reader = vs.CveList(cache, f"file://{repo}")
            reader.refresh()
            assert set(reader.all()) == set(reader.blobs(["CVE-2099-0001"])) == {"CVE-2099-0001"}
            assert [c for c, r in reader.records(reader.all()) if r] == ["CVE-2099-0001"]
        finally:
            for k, v in saved.items():
                os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)


def test_a_dead_source_raises_and_nothing_hangs():
    def fails(call, *needles):
        try:
            call()
        except vs.SourceError as exc:
            assert all(n in str(exc) for n in needles), exc
        else:
            raise AssertionError("no error")
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        fails(lambda: vs.CveList(root / "c", f"file://{d}/none").refresh(), "git fetch failed")
        start = time.monotonic()
        fails(lambda: vs.run_git(root, ("-c", "alias.wait=!sleep 30 & sleep 30", "wait"), limit=1), "was stopped")
        assert time.monotonic() - start < 10, "the whole process group ends, not only git"
        kev = root / "kev.json"
        kev.write_text(json.dumps({"vulnerabilities": [{"cveID": "CVE-2099-1", "dateAdded": "2026-12-01"}]}), encoding="utf-8")
        fails(lambda: vs.read_kev((kev.as_uri(), "file:///none")), "only 1 rows")
        kev.write_text(json.dumps({"vulnerabilities": [{"cveID": f"CVE-2099-{i}", "dateAdded": "2026-12-01"} for i in range(1200)]}), encoding="utf-8")
        assert len(vs.read_kev(("file:///none", kev.as_uri()))) == 1200, "the second address"
        epss = root / "e.gz"
        epss.write_bytes(gzip.compress(b"#model_version:v1,score_date:2026-12-24T00:00:00Z\ncve,epss,percentile\nCVE-2099-1,0.5,0.9\n"))
        assert vs.read_epss(epss.as_uri()) == ("2026-12-24", {"CVE-2099-1": 0.5})
        epss.write_bytes(b"no gzip")
        fails(lambda: vs.read_epss(epss.as_uri()))
        page = root / "CVE-2099-1.json"
        page.write_text(json.dumps(json.dumps({"package_state": [{"product_name": RHEL, "fix_state": "Affected", "package_name": "p"}]})), encoding="utf-8")
        got = vs.read_redhat(["CVE-2099-1"], RHEL, f"file://{d}/{{}}.json")
        assert got["CVE-2099-1"]["state"] == "open", "an answer encoded twice"


def test_a_server_that_drips_is_cut_at_the_limit():
    class Drip(BaseHTTPRequestHandler):
        def do_GET(self):
            head = self.path == "/head"
            self.wfile.write(b"HTTP/1.1 200 OK\r\nX-Slow: " if head else b"HTTP/1.1 200 OK\r\n\r\n")
            with contextlib.suppress(OSError):
                for _ in range(40):
                    self.wfile.write(b"x")
                    self.wfile.flush()
                    time.sleep(0.2)

        def log_message(self, *_):
            pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), Drip)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env = {k: os.environ.pop(k) for k in list(os.environ) if k.lower() in ("http_proxy", "all_proxy")}
    try:
        for part in ("head", "body"):
            start = time.monotonic()
            try:
                vs.get(f"http://127.0.0.1:{server.server_port}/{part}", 1)
            except vs.SourceError as exc:
                assert "too slow" in str(exc), exc
            else:
                raise AssertionError("read to the end")
            assert time.monotonic() - start < 3, f"the limit counts for the whole answer, the {part} too"
    finally:
        os.environ.update(env)
        server.shutdown()
        server.server_close()


def test_no_request_can_name_a_product_or_an_organization():
    """Whole public files, and CVE ids to Red Hat. Nothing else is ever formatted into an address."""
    source = Path(vs.__file__).read_text(encoding="utf-8")
    assert source.count(".format(") == 1 and "url.format(cve)" in source
    assert "ctipilot" not in source.lower() and "org-profile" not in source, "the agent name is neutral"
    for word in ("urlopen", "Popen", "requests"):
        assert word not in Path(vuln.__file__).read_text(encoding="utf-8"), "only vuln_sources.py talks to the outside"


# --- the command -------------------------------------------------------------

def estate(*components, layer=None, table=None) -> vuln.Estate:
    layer = {"urgent": [], "deadline": "", "opencve_url": "", "answers": [], **(layer or {})}
    return vuln.Estate({"attack_surface": {"components": []}, "vulnerability_layer": {**layer, "components": list(components)}}, table or TABLES)


TABLES = {"example-product": {**{k: [] for k in vuln.TABLE_LISTS}, "name": "Product", "like": "", **rule(cve=["Example | Product | CVE-2099-10001"])},
          "example-linux": {**{k: [] for k in vuln.TABLE_LISTS}, "name": "Linux", **rule(cve=["Example | Linux | CVE-2099-10001"], scheme="rpm", redhat="Linux")}}
PRODUCT = {"name": "Gateway", "class": "network-edge", "exposure": "internet-facing", "criticality": "high", "product": "example-product",
           "versions": ["7.4.5"], "version_as_of": "2026-12-20"}


class FakeNet:
    def __init__(self, repo, cache):
        self.cve_list = vs.CveList(cache, f"file://{repo}")
        self.kev = lambda: {"CVE-2099-0001": "2026-12-05"}
        self.epss = lambda: ("2026-12-24", {"CVE-2099-10001": 0.42})
        self.redhat = lambda cves, product: {c: {"state": "open", "packages": ["p"], "last": "", "advisory": "", "read": "2026-12-25"} for c in cves}


@contextlib.contextmanager
def world():
    """A CVE list with four new records, and state and cache folders of the test's own."""
    with origin() as (repo, cache):
        _put(repo, raw_record("CVE-2099-10001"))
        _put(repo, raw_record("CVE-2099-10002", versions=(("7.4.0", "7.4.5"),)))
        _put(repo, raw_record("CVE-2099-10003", product="Product Suite"))
        _put(repo, raw_record("CVE-2099-10004", published="2026-09-01"))
        _put(repo, "{broken", "CVE-2099-10005")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "2", day="2026-12-10")
        before, vuln.CACHE = vuln.CACHE, cache
        try:
            yield repo, FakeNet(repo, cache), cache.parent / "state"
        finally:
            vuln.CACHE = before


def run_update(e, folder, net, now=NOW, **k) -> tuple[int, vuln.State, str]:
    said, state = [], vuln.State(folder)
    if not state.cursor:
        k.setdefault("since", "2026-11-25")
    return vuln.update(e, state, net, now, say=said.append, **k), vuln.State(folder), "\n".join(said)


def test_update_and_show_from_end_to_end():
    with world() as (repo, net, folder):
        e = estate(PRODUCT, {"name": "", "class": "identity"}, {**PRODUCT, "name": "Unknown", "product": "gone"})
        code, state, said = run_update(e, folder, net)
        assert code == 0, said
        got = {c: (a["answer"], a["reason"], a["class"]) for (c, _), a in state.answers.items()}
        assert got == {"CVE-2099-0001": ("affected", "in-range", "urgent"),  # old, but CISA listed it in the window
                       "CVE-2099-10001": ("affected", "in-range", "update"),
                       "CVE-2099-10002": ("fixed-installed", "fixed-in-branch", "none"),
                       "CVE-2099-10003": ("cannot-tell", "name-unconfirmed", "question")}, got
        assert state.cursor["unread"] == ["CVE-2099-10005"]
        text = vuln.show(e, state, NOW, {"CVE-2099-0001": [("2026-12-05/example", False)]})
        assert text.startswith("Computed from public records, not reviewed.")
        for needle in ("URGENT (1)", "KEV 2026-12-05", "2026-12-05/example", "Gateway -> 7.4.9: holds the fix for 2 CVEs", "Unknown (gone)", "class identity", "is this Gateway?",
                       "CVE-2099-10005", "flaws without a CVE"):
            assert needle in text, (needle, text)
        assert "CVE-2099-10002" not in text and "CVE-2099-10002" in vuln.show(e, state, NOW, {}, all_=True)
        data = json.loads(vuln.show(e, state, NOW, {}, as_json=True))
        assert data["counts"]["affected"] == 2 and data["updates"][0]["target"] == "7.4.9"
        why = vuln.explain(e, state, NOW, {}, "CVE-2099-10002", "gateway")
        assert "FIXED VERSION INSTALLED, BY THE RECORD" in why and ve.FIXED_NOTE in why and "affected 7.4.0 to before 7.4.5" in why and "affected[0], written by example" in why
        assert "no all-clear" in vuln.explain(e, state, NOW, {}, "CVE-2099-4444")
        # a second run reads nothing twice and writes the same bytes
        before = (folder / "answers.jsonl").read_bytes(), (folder / "facts.jsonl").read_bytes()
        code, state, said = run_update(e, folder, net, NOW + timedelta(hours=6))
        assert code == 0 and "0 new or changed" in said and "CVE list: 1 records read" in said, said  # the broken one again
        assert before == ((folder / "answers.jsonl").read_bytes(), (folder / "facts.jsonl").read_bytes())


def test_an_older_start_is_said_and_can_be_read_later():
    with world() as (repo, net, folder):
        e = estate(PRODUCT, {**PRODUCT, "name": "Linux", "product": "example-linux", "versions": []})
        assert "Gateway: not computed yet" in "\n".join(vuln.check(e, TABLES, vuln.State(folder), NOW, {})[1])
        run_update(estate(PRODUCT), folder, net)
        text = vuln.show(e, vuln.State(folder), NOW, {})
        assert "Computed from 2026-11-25, older CVE records not computed: Gateway" in text and "Not computed yet" in text and ": Linux" in text
        assert "Gateway: computed from 2026-11-25, older CVE records not computed" in "\n".join(vuln.check(e, TABLES, vuln.State(folder), NOW, {})[1])
        _, state, said = run_update(e, folder, net)  # the new product reads its whole past, the first keeps its start
        assert "the whole CVE list once for 1 products" in said and state.cursor["from"] == {"example-product": "2026-11-25", "example-linux": vuln.ALL}, said
        assert ("CVE-2099-10004", "Gateway") not in state.answers
        code, state, said = run_update(e, folder, net, since="all")
        assert code == 0 and state.answers["CVE-2099-10004", "Gateway"]["answer"] == "affected", said
        assert "older CVE records not computed" not in vuln.show(e, state, NOW, {})
        assert "Gateway: every CVE record computed" in "\n".join(vuln.check(e, TABLES, state, NOW, {})[1])
        _, state, said = run_update(e, folder, net, since="2026-12-01")
        assert "once for" not in said and state.cursor["from"]["example-product"] == vuln.ALL, "a later day never forgets what was computed"


def test_old_open_questions_are_one_line_and_old_affected_rows_stay():
    with world() as (repo, net, folder):
        for n, product, day in ((7, "Product Suite", "2020-01-01"), (8, "Product Suite", "2020-01-02"), (9, "Product", "2020-01-03")):
            _put(repo, raw_record(f"CVE-2099-1000{n}", product=product, published=day))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-11")
        net.kev = lambda: {"CVE-2099-10007": "2021-01-01"}
        e = estate(PRODUCT)
        _, state, _ = run_update(e, folder, net, since="all")
        text = vuln.show(e, state, NOW, {})
        assert "OLDER QUESTIONS (2 CVEs known for more than a year, 1 of them exploited)" in text, text
        assert "Gateway: 2 open, 1 exploited (CVE-2099-10007). name-unconfirmed 2" in text and "URGENT (0)" in text, text
        assert "Gateway -> 7.4.9: holds the fix for 4 CVEs" in text, "an affected row never moves away because it is old"
        data = json.loads(vuln.show(e, state, NOW, {}, as_json=True))
        assert data["older_questions"][0]["cves"] == ["CVE-2099-10007", "CVE-2099-10008"]
        net.kev = lambda: {"CVE-2099-10007": "2026-12-20"}
        _, state, _ = run_update(e, folder, net, NOW + timedelta(hours=1))
        assert "URGENT (1)" in vuln.show(e, state, NOW, {}), "a fresh listing brings an old flaw back"


def test_updates_name_the_one_fix_that_closes_every_row():
    changes = lambda *at: {"status": "affected", "version": "11.1.0", "lessThan": at[0], "changes": [{"at": a, "status": "unaffected"} for a in at]}  # noqa: E731
    table = {"fw": {**TABLES["example-product"], "scheme": "panos"}}
    e = estate({**PRODUCT, "product": "fw", "versions": ["11.1.13-h5"]}, table=table)
    state = SimpleNamespace(cursor={"sources": {"cve-list": {"read": "2026-12-25T11:00Z"}}, "rules": e.fingerprints(), "from": {"fw": vuln.ALL}}, answers={}, names={}, facts={
        (cve, "fw"): {**fact(changes(*at)), "cve": cve, "product": "fw", "published": "2026-12-01", "kev": kev}
        for cve, at, kev in (("CVE-2099-20001", ("11.1.4-h1", "11.1.13-h7"), ""), ("CVE-2099-20002", ("11.1.4-h1", "11.1.13-h19", "11.1.16-h8"), "2026-12-20"),
                             ("CVE-2099-20003", ("11.1.4-h1", "11.1.16-h2"), ""))})
    data = json.loads(vuln.show(e, state, NOW, {}, as_json=True))
    assert [(u["target"], len(u["cves"]), u["exploited"]) for u in data["updates"]] == [("11.1.16-h8", 3, 1)], "11.1.16-h2 would leave the exploited one open"
    del state.facts["CVE-2099-20003", "fw"]
    assert "Gateway -> 11.1.13-h19: holds the fix for 2 CVEs" in vuln.show(e, state, NOW, {})
    why = vuln.explain(e, state, NOW, {}, "CVE-2099-20001")
    assert "Fix: 11.1.13-h7" in why and "In our branch it goes on: 11.1.4-h1 unaffected; 11.1.13-h7 unaffected" in why, why


def _state(e, facts) -> SimpleNamespace:
    return SimpleNamespace(facts={(f["cve"], f["product"]): f for f in facts}, answers={}, names={},
                           cursor={"sources": {"cve-list": {"read": "2026-12-25T11:00Z"}}, "rules": e.fingerprints(), "from": {k: vuln.ALL for k in e.rules}})


def test_every_configured_version_gets_its_own_update():
    e = estate({**PRODUCT, "versions": ["7.4.1", "7.2.1"]}, {**PRODUCT, "name": "Second", "versions": ["7.2.1"]})
    made = lambda c, a, b: {**fact(("7.4.0", a), ("7.2.0", b)), "cve": c, "product": "example-product", "published": "2026-12-01"}  # noqa: E731
    state = _state(e, [made("CVE-2099-20001", "7.4.5", "7.2.5"), made("CVE-2099-20002", "7.4.9", "7.2.3")])
    rows = vuln.compute(e, state, NOW)
    got = {(t["component"], t["version"], t["target"], len(t["cves"])) for t in vuln.tasks(rows, e, state, TODAY)}
    assert got == {("Gateway", "7.4.1", "7.4.9", 2), ("Gateway", "7.2.1", "7.2.5", 2), ("Second", "7.2.1", "7.2.5", 2)}, got
    text = vuln.show(e, state, NOW, {})
    assert "Gateway 7.4.1 -> 7.4.9" in text and "Gateway 7.2.1 -> 7.2.5" in text and "Second -> 7.2.5" in text, text
    assert "Version 7.2.1: affected (in-range)" in vuln.explain(e, state, NOW, {}, "CVE-2099-20001")
    # the reviewer's case, in both orders, against the real NetScaler records
    key = "citrix-netscaler"
    cves = [c for c in RECORDS if (f := stored(c, key)) and f["match"] == "name"]
    for versions in (["13.1-64.23", "14.1-73.37"], ["14.1-73.37", "13.1-64.23"]):
        e = estate({**PRODUCT, "name": "ADC", "product": key, "versions": versions}, table=TABLE)
        state = _state(e, [{**stored(c, key), "product": key} for c in cves])
        got = {(t["version"], t["target"]) for t in vuln.tasks(vuln.compute(e, state, NOW), e, state, TODAY)}
        assert {("13.1-64.23", "13.1-64.43"), ("14.1-73.37", "14.1-73.64")} <= got, got


def test_an_update_says_when_it_is_not_enough():
    key = "papercut-mf"
    e = estate({**PRODUCT, "name": "Print", "product": key, "versions": ["25.0.13"]}, table=TABLE)
    state = _state(e, [{**stored("CVE-2026-94182", key), "product": key}])
    assert "Print -> 25.0.14: holds the fix for 1 CVEs (CVE-2026-94182). the vendor asks for more than the update: CVE-2026-94182" in vuln.show(e, state, NOW, {})


def test_old_exploited_rows_are_a_count_unless_a_third_party_wrote_the_record():
    made = lambda c, day, kev="2022-01-01": {**fact(("7.4.0", "7.4.5")), "cve": c, "product": "example-product", "published": day, "kev": kev}  # noqa: E731
    facts = [made("CVE-2099-20001", "2025-12-26"), made("CVE-2099-20002", "2025-12-25"), made("CVE-2099-20003", "2020-01-01")]
    e = estate(PRODUCT)
    text = vuln.show(e, _state(e, facts), NOW, {})
    assert "VENDOR (1, and 2 older)" in text and "  Gateway: CVE-2099-20001\n" in text and "Gateway: 2 known for more than a year" in text and "CVE-2099-20003" not in text, text
    assert "CVE-2099-20003" in vuln.show(e, _state(e, facts), NOW, {}, all_=True)
    assert json.loads(vuln.show(e, _state(e, facts), NOW, {}, as_json=True))["confirm"] == [{"component": "Gateway", "cves": ["CVE-2099-20001"], "older": 2}]
    e = estate(PRODUCT, table={"example-product": {**TABLES["example-product"], "by_vendor": "no"}})
    assert "VENDOR (3, and 0 older)" in vuln.show(e, _state(e, facts), NOW, {})
    assert {k for k, r in TABLE.items() if r.get("by_vendor") == "no"} == {"veeam-backup-replication", "seppmail-secure-e-mail-gateway"}


def test_an_old_flaw_that_cisa_lists_now_is_named():
    tomcat = estate({**PRODUCT, "name": "Tomcat", "product": "apache-tomcat", "versions": ["10.1.14"]}, table=TABLE)
    of = lambda kev: {**stored("CVE-2023-45648", "apache-tomcat"), "product": "apache-tomcat", "kev": kev}  # noqa: E731  published 2023-10-10
    for kev, row in (("2026-12-16", {"cves": ["CVE-2023-45648"], "older": 0}), ("2025-12-26", {"cves": ["CVE-2023-45648"], "older": 0}),
                     ("2025-12-25", {"cves": [], "older": 1})):
        state = _state(tomcat, [of(kev)])
        assert json.loads(vuln.show(tomcat, state, NOW, {}, as_json=True))["confirm"] == [{"component": "Tomcat", **row}], kev
        assert ("  Tomcat: CVE-2023-45648\n" in vuln.show(tomcat, state, NOW, {})) is bool(row["cves"]), kev


def test_show_says_what_fixed_does_not_mean_and_names_what_needs_more():
    ids = [f"CVE-2099-3000{n}" for n in range(1, 6)]
    e = estate(PRODUCT, table={"example-product": {**TABLES["example-product"], "more_than_update": [f"{c} | switch it off | https://example.org/a" for c in ids]}})
    made = lambda c, day: {**fact(("7.4.0", "7.4.5")), "cve": c, "product": "example-product", "published": day}  # noqa: E731
    state = _state(e, [made("CVE-2099-10001", "2026-12-01"), *(made(c, "2026-12-01") for c in ids[:4]), made(ids[4], "2020-01-01")])
    text, data = vuln.show(e, state, NOW, {}), json.loads(vuln.show(e, state, NOW, {}, as_json=True))
    assert data["confirm"] == [] and data["counts"] == {"fixed-installed": 1, "cannot-tell": 5}, data["counts"]
    assert ve.FIXED_NOTE in text.splitlines()[0] and ve.FIXED_NOTE in data["note"], "no row is exploited, the sentence stands all the same"
    assert all(c in text for c in ids) and data["older_questions"][0]["more_than_update"] == [ids[4]], text


def test_an_exploited_and_cleared_flaw_is_listed_until_it_is_settled():
    with world() as (repo, net, folder):
        net.kev = lambda: {"CVE-2099-10002": "2026-12-05"}
        e = estate(PRODUCT)
        _, state, _ = run_update(e, folder, net)
        text = vuln.show(e, state, NOW, {})
        assert "CONFIRM ONCE WITH THE VENDOR (1, and 0 older)" in text and ve.FIXED_NOTE in text and "\n  Gateway: CVE-2099-10002\n" in text, text
        assert json.loads(vuln.show(e, state, NOW, {}, as_json=True))["confirm"] == [{"component": "Gateway", "cves": ["CVE-2099-10002"], "older": 0}]
        assert "confirm once with the vendor: CVE-2099-10002" in "\n".join(vuln.check(e, TABLES, state, NOW, {})[1])
        assert "Confirm once" in vuln.explain(e, state, NOW, {}, "CVE-2099-10002")
        table = {"example-product": {**TABLES["example-product"], "corrected": ["CVE-2099-10002 | 7.4.5 | https://example.org/a"]}}
        assert "VENDOR (0, and 0 older)" in vuln.show(estate(PRODUCT, table=table), state, NOW, {})


def test_a_name_of_the_vendor_that_no_rule_matches_is_a_hole():
    with world() as (repo, net, folder):
        for n, product in ((1, "Productsuite/product"), (2, "product-lite"), (3, "Else")):
            _put(repo, raw_record(f"CVE-2099-3000{n}", product=product))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-11")
        net.kev = lambda: {"CVE-2099-30001": "2026-12-12"}
        table = {"example-product": {**TABLES["example-product"], "name": "Productsuite", "like": "^never$"}}
        e = estate(PRODUCT, table=table)
        _, state, _ = run_update(e, folder, net)
        assert state.names["example-product"]["Example | Productsuite/product"] == [1, "CVE-2099-30001", ["CVE-2099-30001"]], state.names
        text = vuln.show(e, state, NOW, {})
        assert "names by the author of Gateway's records (example)" in text and "1 exploited CVEs among them. Example | Productsuite/product (1, newest CVE-2099-30001)" in text, text
        _put(repo, raw_record("CVE-2099-30004", product="Productsuite/product"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-12")
        for hours in (1, 2):  # a new record counts once
            _, state, _ = run_update(e, folder, net, NOW + timedelta(hours=hours))
            assert state.names["example-product"]["Example | Productsuite/product"][0] == 2, state.names
    grafana = TABLE["grafana-oss"]
    assert ve.matches(RECORDS["CVE-2026-21721"], grafana)[0] == "name" and ve.matches(RECORDS["CVE-2025-41117"], grafana)[0] == "name"
    assert vuln._related(TABLE["vmware-esxi"], "n/a | ESXi and Horizon DaaS") and vuln._related(TABLE["atlassian-jira-software-data-center"], "Atlassian | Jira Server")
    assert vuln._related(TABLE["microsoft-windows-server-2019"], "Microsoft | Windows Server") and not vuln._related(TABLE["microsoft-windows-server-2019"], "Microsoft | SQL Server 2019")


def test_an_old_statement_of_the_vendor_runs_out():
    with world() as (repo, net, folder):
        e = estate({**PRODUCT, "name": "Linux", "product": "example-linux", "versions": ["9"], "patched_through": "2026-12-01"})
        _put(repo, raw_record("CVE-2099-10006", product="Linux", versions=()))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-11")
        net.redhat = lambda cves, product: {c: {"state": "not-affected", "packages": ["p"], "last": "", "advisory": "", "read": "2026-12-25"} for c in cves}
        _, state, _ = run_update(e, folder, net)
        assert state.answers["CVE-2099-10006", "Linux"]["answer"] == "not-affected"
        _, state, _ = run_update(e, folder, net, NOW + timedelta(days=5), vendor=False)
        assert state.answers["CVE-2099-10006", "Linux"]["answer"] == "not-affected"
        _, state, _ = run_update(e, folder, net, NOW + timedelta(days=8), vendor=False)
        assert state.answers["CVE-2099-10006", "Linux"]["reason"] == "source-unread", "the same statement is not good for ever"


def test_a_listing_that_came_while_the_catalogue_was_down_is_read_later():
    with world() as (repo, net, folder):
        e, kev = estate({**PRODUCT, "versions": ["automatic"]}), net.kev
        run_update(e, folder, net)

        def dead():
            raise vs.SourceError("down")
        net.kev = dead
        _put(repo, raw_record("CVE-2099-40001"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-28")
        _, state, _ = run_update(e, folder, net, NOW + timedelta(days=3))
        assert ("CVE-2099-10001", "Gateway") not in state.answers
        net.kev = lambda: {**kev(), "CVE-2099-10001": "2026-12-26"}  # listed on a day before the last commit read
        _, state, _ = run_update(e, folder, net, NOW + timedelta(days=4))
        assert state.answers["CVE-2099-10001", "Gateway"]["class"] == "urgent", state.answers


def test_a_product_without_a_tested_rule_is_named_and_its_open_rows_explained():
    with world() as (repo, net, folder):
        table = {**TABLES, "example-product": {**TABLES["example-product"], "tested": ""}}
        e = estate({**PRODUCT, "versions": ["7.4.9"]}, table=table)
        _, state, _ = run_update(e, folder, net)
        assert {a["reason"] for a in state.answers.values()} >= {"rule-untested"}
        text = vuln.show(e, state, NOW, {})
        assert "a version that looks fixed stays a question (rule-untested): Gateway" in text and "no test covers this product's version rule yet" in text
        assert 'no tested version rule' in "\n".join(vuln.check(e, table, state, NOW, {})[1])


def test_a_new_version_answers_from_the_stored_facts():
    with world() as (repo, net, folder):
        run_update(estate(PRODUCT), folder, net)
        moved = estate({**PRODUCT, "versions": ["7.4.9"]})
        state = vuln.State(folder)
        assert {r["cve"]: r["answer"] for r in vuln.compute(moved, state, NOW)}["CVE-2099-10001"] == "fixed-installed"
        assert any("differ from the last update" in r for r in vuln.check(moved, TABLES, state, NOW, {})[1])


def test_a_withdrawn_or_renamed_record_leaves_and_a_changed_one_is_read_again():
    with world() as (repo, net, folder):
        run_update(estate(PRODUCT), folder, net)
        _put(repo, raw_record("CVE-2099-10001", state="REJECTED"))
        _put(repo, raw_record("CVE-2099-10002", versions=(("7.4.0", "7.4.6"),)))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-20")
        _, state, _ = run_update(estate(PRODUCT), folder, net, NOW + timedelta(days=1))
        assert ("CVE-2099-10001", "Gateway") not in state.answers
        a = state.answers["CVE-2099-10002", "Gateway"]
        assert (a["answer"], a["since"]) == ("affected", "2026-12-26"), a


def test_a_new_product_or_name_reads_the_window_again():
    with world() as (repo, net, folder):
        run_update(estate(PRODUCT), folder, net)
        other = estate(PRODUCT, {**PRODUCT, "name": "Suite", "product": "", "names": {"cve": ["Example | Product Suite"], "scheme": "dotted", "branch": "2"}})
        assert any("Not computed yet" in h for h in vuln.holes(other, vuln.State(folder), [], NOW))
        _, state, _ = run_update(other, folder, net, since="2026-11-25")
        assert state.answers["CVE-2099-10003", "Suite"]["answer"] == "affected"
        _, state, _ = run_update(estate(other.components[1]), folder, net)
        assert {k[1] for k in state.facts} == {"own:suite"}, "a product that left the profile leaves the state"


def test_a_failed_read_keeps_the_affected_rows_and_drops_every_all_clear():
    with world() as (repo, net, folder):
        e = estate(PRODUCT)
        run_update(e, folder, net)

        def dead(*_):
            raise vs.SourceError("down")
        net.cve_list.refresh = dead
        code, state, said = run_update(e, folder, net, NOW + timedelta(hours=1))
        assert code == 1 and "could not be read" in said
        assert state.answers["CVE-2099-10001", "Gateway"]["answer"] == "affected"
        assert state.answers["CVE-2099-10002", "Gateway"]["reason"] == "source-unread"
        assert "THE CVE LIST" in vuln.show(e, state, NOW, {})
        net = FakeNet(repo, vuln.CACHE)
        net.kev = dead
        code, state, _ = run_update(e, folder, net, NOW + timedelta(hours=2))
        assert code == 0 and state.answers["CVE-2099-0001", "Gateway"]["class"] == "urgent", "a listing is not taken back"
        assert "KEV could not be read" in vuln.show(e, state, NOW + timedelta(hours=2), {})
        late = vuln.compute(e, state, NOW + timedelta(hours=60))
        assert {r["answer"] for r in late} == {"affected", "cannot-tell"}, "an old read supports no all-clear"


def test_a_product_that_updates_itself_shows_only_exploited_flaws():
    with world() as (repo, net, folder):
        _, state, _ = run_update(estate({**PRODUCT, "versions": ["automatic"]}), folder, net)
        assert {(c, a["reason"], a["class"]) for (c, _), a in state.answers.items()} == {("CVE-2099-0001", "updates-itself", "urgent")}


def test_the_empty_profile_computes_nothing_and_ends_with_0():
    none = vuln.Estate({"attack_surface": {"components": [{"name": "", "class": "identity"}]}, "vulnerability_layer": {"answers": []}}, TABLE)
    assert len(none.unnamed) == 1
    before, vuln.load_estate = vuln.load_estate, lambda: none
    try:
        for args in (["update"], ["show"], ["explain", "CVE-2099-10001"], ["check"]):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                assert vuln.main(args) == 0, args
            assert "No product is configured" in out.getvalue()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert vuln.main(["show", "--json"]) == 0
        assert "No product is configured" in json.loads(out.getvalue())["note"] and json.loads(out.getvalue())["urgent"] == []
    finally:
        vuln.load_estate = before


def test_check_names_what_is_wrong():
    e = estate({**PRODUCT, "versions": ["7.4.x"], "version_as_of": "2027-01-01"}, {**PRODUCT, "name": "Unknown", "product": "gone"})
    with tempfile.TemporaryDirectory() as d:
        problems = "\n".join(vuln.check(e, TABLES, vuln.State(Path(d)), NOW, {})[0])
        for needle in ("'7.4.x' is not readable", "lies in the future", "'gone' is not in"):
            assert needle in problems, (needle, problems)
        (Path(d) / "facts.jsonl").write_text("{broken\n", encoding="utf-8")
        try:
            vuln.State(Path(d))
        except vuln.LayerError as exc:
            assert "delete the folder" in str(exc)
        else:
            raise AssertionError("a damaged state was read")


def test_mostly_unreadable_records_are_an_outage_and_bad_news_stays():
    with world() as (repo, net, folder):
        e = estate({**PRODUCT, "name": "Linux", "product": "example-linux", "versions": ["9"], "patched_through": "2026-12-01"})
        _put(repo, raw_record("CVE-2099-10006", product="Linux", versions=()))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-11")
        _, state, _ = run_update(e, folder, net)
        assert state.answers["CVE-2099-10006", "Linux"]["reason"] == "no-fix-if-installed"
        net.redhat = lambda cves, product: {c: {"state": "unread", "error": "x", "read": "2026-12-27"} for c in cves}
        _, state, _ = run_update(e, folder, net, NOW + timedelta(days=2))
        assert state.answers["CVE-2099-10006", "Linux"]["answer"] == "affected"
        for i in range(30):
            _put(repo, "{broken", f"CVE-2099-2{i:04}")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-20")
        code, after, said = run_update(e, folder, net, NOW + timedelta(days=3))
        assert code == 1 and "could not be read" in said and after.cursor["commit"] == state.cursor["commit"], said


def test_text_from_a_record_cannot_steer_the_terminal():
    assert "\x1b" not in vuln.line("a\x1b[2Jb\nc") and "\n" not in vuln.line("a\nb")
    raw = raw_record("CVE-2099-10001")
    raw["containers"]["cna"]["title"] = "a\x1b]8;;x\x07b\u202ec"
    assert vs.trim(raw)["title"] == "a ]8;;x b c"


# --- rules, advisories and ids ------------------------------------------------

NO_FILE = vr.Rules([], {"due_per_fire": 8, "leads_per_fire": 30})


def outcome(rules=(), urgent=(), answer="affected", **facts) -> str:
    """Of the shipped file, or of lines in the profile alone."""
    known = {w: False for w in cp.RULE_WORDS} | {"surface": True, "cvss": None, "epss": None, "age": 3, "exploited-age": None, "product": "product:p", "vendor": "vendor:v"}
    of = vr.effective({"rules": list(rules), "urgent": list(urgent)}, NO_FILE if rules or urgent else None)
    return vr.decide({"answer": answer}, {**known, **{k.replace("_", "-"): v for k, v in facts.items()}}, of)[0]


def test_the_shipped_rules_about_own_products_and_the_operators_example():
    assert [r["name"] for r in vr.effective({})] == [r["name"] for r in vr.shipped().surface]
    assert [r["name"] for r in vr.effective({"rules": ["analyse: open + poc"]})][-1] == "analyse: open + poc" and len(vr.effective({"rules": ["analyse: open + poc"]})) == len(vr.effective({})) + 1, "a line of an old profile is added"
    for want, answer, facts in (
            ("advisory", "affected", {"exploited": True}), ("analyse", "cannot-tell", {"exploited": True}), ("", "fixed-installed", {"exploited": True}),
            ("advisory", "affected", {"exposed": True, "cvss": 9.0}), ("analyse", "cannot-tell", {"exposed": True, "cvss": 9.8}),
            # an exposed product from 7.0 on, any product from 9.0 on, and any public exploit: a lead, looser than for a product of the list (record 0089)
            ("analyse", "affected", {"exposed": True, "cvss": 8.9}), ("analyse", "affected", {"exposed": True, "cvss": 7.0}), ("", "affected", {"exposed": True, "cvss": 6.9}), ("", "affected", {"exposed": True}),
            ("analyse", "affected", {"cvss": 9.8}), ("analyse", "cannot-tell", {"cvss": 9.0}), ("", "affected", {"cvss": 8.9}), ("analyse", "cannot-tell", {"cvss": 9.1, "automatable": True, "total": True}),
            ("analyse", "affected", {"exposed": True, "automatable": True, "total": True}), ("", "affected", {"automatable": True, "total": True}), ("", "affected", {"exposed": True, "automatable": True}),
            ("analyse", "affected", {"exposed": True, "poc": True}), ("analyse", "affected", {"poc": True}), ("analyse", "cannot-tell", {"poc": True}),
            ("", "fixed-installed", {"exposed": True, "cvss": 9.8, "poc": True}), ("", "not-affected", {"exposed": True, "cvss": 9.8, "poc": True}),
            ("ignore", "cannot-tell", {"self-updating": True}), ("ignore", "affected", {"self-updating": True, "cvss": 8.0, "exposed": True, "poc": True}), ("analyse", "cannot-tell", {"self-updating": True, "exploited": True})):
        assert outcome(answer=answer, **facts) == want, (want, answer, facts)
    mine = ["advisory: exposed + cvss > 9"]  # the operator's example is one line
    assert outcome(mine, exposed=True, cvss=9.1) == "advisory" and not outcome(mine, exposed=True, cvss=9.0) and not outcome(mine, cvss=10.0)
    assert outcome(mine, answer="cannot-tell", exposed=True, cvss=9.1) == "analyse", "no advisory says affected when nobody can tell"
    assert not outcome(mine, answer="not-affected", exposed=True, cvss=9.1)


def test_the_strongest_outcome_wins_and_ignore_never_hides_an_exploited_flaw():
    both = ["ignore: vendor = vendor:v", "advisory: product = product:p + cvss >= 9"]
    assert outcome(both, cvss=9.5) == "advisory" and outcome(both, cvss=5.0) == "ignore"
    leads = ["analyse: open + cvss >= 5", "ignore: self-updating"]
    assert outcome(leads, cvss=5.0) == "analyse" and outcome(leads, cvss=5.0, self_updating=True) == "ignore", "ignore beats a lead"
    assert outcome(leads, cvss=5.0, self_updating=True, exploited=True) == outcome(leads, cvss=5.0, self_updating=True, exploited=None) == "analyse"
    assert outcome([*leads, "advisory: cvss >= 5"], cvss=5.0, self_updating=True) == "advisory" and outcome([*leads, "advisory: cvss >= 5"], answer="cannot-tell", cvss=5.0, self_updating=True) == "analyse", "where nobody can tell an entry rule makes a lead, and no ignore rule stops it"
    entry, bare = "advisory: cvss >= 5", {"cvss": 5.0, "self_updating": True}
    for hush, want in (("ignore: self-updating", "analyse"), ("ignore: affected + self-updating", "analyse"), ("ignore: cannot-tell + self-updating", "ignore"), ("ignore: open + self-updating", "ignore"), ("ignore: surface + self-updating", "ignore")):
        assert outcome([entry, hush], answer="cannot-tell", **bare) == outcome([hush, entry], answer="cannot-tell", **bare) == want, (hush, "an ignore rule that takes cannot-tell by its own word is meant for it")
        assert outcome([entry, hush], **bare) == "advisory", "nothing stops an entry where the version is affected"
        assert outcome([entry, hush], answer="cannot-tell", **{**bare, "exploited": True}) == "analyse"
    named = lambda rules: vr.decide({"answer": "cannot-tell"}, {**{w: False for w in cp.RULE_WORDS}, "cvss": 5.0, "self-updating": True, "exposed": True}, vr.effective({"rules": rules}, NO_FILE))[1]  # noqa: E731
    assert named([entry, "analyse: open + exposed", "ignore: self-updating"]) == "analyse: open + exposed" and named([entry, "ignore: self-updating"]) == entry, "a rule written for a lead names the reason better"
    assert not outcome(both, cvss=5.0, exploited=True) and not outcome(both, cvss=5.0, exploited=None), "an unreadable catalogue hides nothing"
    assert not outcome(["advisory: cvss < 5"]) and not outcome(["advisory: not cvss < 5"]), "an unknown score fires neither way"
    assert outcome(["analyse: open + cvss none"], answer="cannot-tell") == "analyse" and not outcome(["analyse: exposed + age <= 30"], answer="cannot-tell", exposed=True)
    assert outcome(["analyse: epss >= 0.5 + age <= 30"], epss=0.6) == "analyse"
    assert outcome(urgent=["exposed + total"], exposed=True, total=True) == "advisory", "`urgent` of step one maps to rules"
    assert outcome(urgent=["exposed + total"], answer="cannot-tell", exposed=True, total=True) == "analyse" and not outcome(urgent=["exposed + total"], exploited=True)


def test_the_authors_score_counts_and_never_the_highest():
    assert ve.score({"cvss": [[7.5, "CVSS:3.1/x", "cna"], [9.8, "CVSS:3.1/y", "cisa"]]}) == {"score": 7.5, "vector": "CVSS:3.1/x", "by": "cna", "version": "3.1"}
    assert ve.score({"cvss": [[8.8, "CVSS:3.1/y", "cna"], [9.9, "CVSS:4.0/x", "cna"]]}) == {"score": 9.9, "vector": "CVSS:4.0/x", "by": "cna", "version": "4.0"}, "the newest version of one author"
    assert ve.score({"cvss": [[9.9, "CVSS:4.0/x", "cisa"], [8.8, "CVSS:3.0/y", "cna"]]})["score"] == 8.8, "the author before CISA, whatever the version"
    assert ve.score({"cvss": [[9.8, "CVSS:4.0/x", "euvd"], [7.0, "CVSS:3.1/y", "cisa"]]})["by"] == "cisa" and ve.score({"cvss": [[9.8, "CVSS:3.1/x", "euvd"]]})["by"] == "euvd"
    assert ve.score({"cvss": [[6.0, "CVSS:3.1/x", "vendor"], [9.8, "CVSS:4.0/y", "cna"]]})["by"] == "vendor", "a product of the profile: its vendor's own list first"
    old = "AV:N/AC:L/Au:N/C:P/I:P/A:P"
    assert ve.score({"cvss": [[7.5, old, "cna"]]})["version"] == "2.0" and ve.score({"cvss": [[7.5, old, "cna"], [8.1, "CVSS:3.0/x", "cna"]]})["version"] == "3.0"
    assert ve.score({"cvss": [[9.8, "CVSS:3.1/y", "cisa"]]})["by"] == "cisa" and ve.score({"cvss": [[9.8, "x", "other"]]}) is None and ve.score({}) is None
    assert ve.score({"cvss": [[9.8, "CVSS:3.1/y"]]})["score"] == 9.8, "a row stored by step one stays readable"


def test_a_computed_advisory_says_only_what_the_records_say():
    e = estate({**PRODUCT, "versions": ["7.4.5"]}, {**PRODUCT, "name": "Linux", "product": "example-linux", "versions": [], "patched_through": "2026-11-01"})
    e.rules["example-product"].update(registry="product:example", vendor="vendor:example")
    v31 = "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
    facts = [{**fact(("7.4.0", "7.4.9"), kev="2026-12-20"), "product": "example-product", "published": "2026-12-10", "cvss": [[9.8, v31, "cna"]], "ref": "https://vendor.example.org/1"},
             {**fact(("7.4.0", "7.4.8")), "cve": "CVE-2099-10002", "product": "example-product", "published": "2026-12-10", "cvss": [[9.1, v31, "cisa"]]},
             {**fact(("7.4.0", "7.4.9")), "cve": "CVE-2099-10003", "product": "example-product", "published": "2026-12-10", "cvss": [[5.0, "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:L/A:N", "cna"]]},
             {**fact(("1", "2"), kev="2026-12-21"), "cve": "CVE-2099-10004", "product": "example-linux", "published": "2026-12-10",
              "statement": {"state": "open", "packages": ["p"], "last": "", "advisory": "", "read": "2026-12-25"}}]
    for f in facts:
        f.setdefault("updated", "2026-12-10")
    state = _state(e, facts)
    with tempfile.TemporaryDirectory() as d:
        state.dir = Path(d)
        got = vuln.advise(e, state, NOW, {"CVE-2099-10002": [("2026-12-11/example", False)]})
        assert json.loads((Path(d) / "advisories.json").read_text(encoding="utf-8")) == got
    gate, linux = next(a for a in got if a["component"] == "Gateway"), next(a for a in got if a["component"] == "Linux")
    assert len(got) == 2 and [c["id"] for c in gate["cves"]] == ["CVE-2099-10001", "CVE-2099-10002"] and gate["update"] == "7.4.9", gate
    assert gate["rule"] == "own-affected-and-exploited" and gate["product_id"] == "product:example" and gate["vendor_id"] == "vendor:example" and gate["entry"] is None and gate["cves"][1]["entry"] == "2026-12-11/example"
    assert "priority" not in gate and "priority" not in linux and gate["wait"] is None and gate["cves"][0]["vex_status"] == "known_affected" and gate["cpe"] == [] and "purl" in gate and "vendor_cpe" in gate
    assert gate["cves"][0]["vendor_url"] == "https://vendor.example.org/1" and gate["cves"][0]["exploited"] == {"by": ["kev"], "since": "2026-12-20"} and gate["cves"][1]["cvss"]["by"] == "cisa"
    assert gate["sentences"] == ["CVE-2099-10001: the CVE record lists version 7.4.5 of Product as affected.", "CVE-2099-10001: the record names 7.4.9 as the fixed version for the branch of 7.4.5.",
                                 "CVE-2099-10001: CISA lists the flaw as exploited, in its KEV catalogue since 2026-12-20.", "CVE-2099-10002: the CVE record lists version 7.4.5 of Product as affected.",
                                 "CVE-2099-10002: the record names 7.4.8 as the fixed version for the branch of 7.4.5.", f"{ve.FIXED_NOTE}.",
                                 "A published entry exists: 2026-12-11/example."]
    assert linux["if_installed"] and linux["update"] is None and "if the package is installed" in linux["sentences"][0] and linux["sentences"][-1] == "No published entry exists."
    for a in got:
        assert not any(w in " ".join(a["sentences"]).lower() for w in ("not affected", "not exploited", "safe", "must", "within")), a
    text = vuln.show(e, state, NOW, {})
    assert "URGENT (3)" in text and "COMPUTED ADVISORIES (2, 3 CVEs)" in text and "FOR AN AGENT TO ANALYSE (0)" in text


NAMES = vuln.load_names(TABLE)


def test_one_id_for_every_spelling():
    for text, product, vendor in (("NetScaler ADC", "product:citrix-netscaler", "vendor:citrix"), ("Citrix | NetScaler ADC", "product:citrix-netscaler", "vendor:citrix"),
                                  ("PAN-OS", "product:palo-alto-networks-pan-os", "vendor:palo-alto-networks"), ("paloaltonetworks", None, "vendor:palo-alto-networks"),
                                  ("Windows Server 2022", "product:microsoft-windows-server", "vendor:microsoft"), ("Example Widget 9", None, None)):
        got = NAMES.resolve(text)
        assert (got["product_id"], got["vendor_id"], got["candidates"]) == (product, vendor, []), (text, got)
    assert NAMES.resolve("Windows Server 2022")["edition"] == "microsoft-windows-server-2022" and NAMES.resolve("Windows Server")["edition"] is None
    for text, want in (("Cisco ASA", "product:cisco-secure-firewall-adaptive-security-appliance-asa"), ("Palo Alto PAN-OS", "product:palo-alto-networks-pan-os"), ("Nobody Thing", None)):
        assert NAMES.resolve(text)["product_id"] == want, text
    small = vn.Names({}, [], {f"product:{k}": {"type": "product", "name": n} for k, n in (("a-access-manager", "Alpha Access Manager"), ("b-access-manager", "Beta Access Manager"))})
    assert small.resolve("Access Manager")["candidates"] == ["product:a-access-manager", "product:b-access-manager"] and "ambiguous" in vn.say(small, "Access Manager")
    assert small.product_id("Beta", "Access Manager") == "product:b-access-manager" and small.product_id("Gamma", "Access Manager") is None
    assert vn.vendor_words("TP-Link Systems Inc.") == "tp link systems" and vn.vendor_words("SAP_SE") == "sap" and NAMES.vendor_id("SEPPmail AG") == "vendor:seppmail"


def test_the_vendors_page_comes_from_the_records_references():
    raw = raw_record("CVE-2099-10001", vendor="Cisco")
    urls = [{"url": "https://github.com/x"}, {"url": "https://sec.cloudapps.cisco.com/a"}, {"url": "https://other.example.org/b", "tags": ["vendor-advisory"]}]
    for refs, want in ((urls, urls[2]["url"]), (urls[:2], urls[1]["url"]), (urls[:1], ""), ([{"url": "javascript:alert(1)", "tags": ["vendor-advisory"]}], "")):
        raw["containers"]["cna"]["references"] = refs
        assert vs.trim(raw)["ref"] == want, refs


def test_the_ids_of_the_table_exist():
    assert not vuln.name_problems(TABLE), vuln.name_problems(TABLE)
    bad = {"x": {**TABLES["example-product"], "registry": "product:gone", "vendor": "vendor:gone"}}
    said = " ".join(vn.problems(bad, [{"key": "vendor:a", "name": "A"}, {"key": "vendor:b", "name": "B", "aliases": ["A Inc."]}, {"key": "oops", "name": "C"}], NAMES.registry))
    assert not [p for p in vn.problems({"x": {**TABLES["example-product"], "registry": "product:gone", "vendor": "vendor:a"}}, [{"key": "vendor:a", "name": "A"}], {}, instance=True)]
    assert "no live product" in said and "is no key of `vendors`" in said and "names vendor:b and vendor:a" in said and "vendor oops" in said


# --- the stream ----------------------------------------------------------------

REAL = {r["cveMetadata"]["cveId"]: r for r in json.loads((DATA / "stream.json").read_text(encoding="utf-8"))}
RUN, NEXT = "2026-12-24T0355Z-intel", "2026-12-25T0355Z-intel"
CRITICAL = "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"


def flaw(cve, vendor="Cisco", product="Example Gateway", *, score=9.8, vector=CRITICAL, exploitation="none", automatable="yes", impact="total", at="2026-12-23", published="2026-12-23", ssvc=True) -> dict:
    raw = raw_record(cve, product, vendor, published=published)
    raw["containers"]["cna"]["metrics"] = [{"cvssV3_1": {"baseScore": score, "vectorString": vector}}]
    if ssvc:
        raw["containers"]["adp"] = [{"providerMetadata": {"shortName": "CISA-ADP"}, "metrics": [{"other": {"type": "ssvc", "content": {
            "timestamp": at, "options": [{"Exploitation": exploitation}, {"Automatable": automatable}, {"Technical Impact": impact}]}}}]}]
    return raw


def row_of(raw: dict, **marks) -> dict:
    return vw.build(vs.trim(raw), [{"src": "kev", **marks}] if marks else [], "2026-12-24", vk.shipped())


def test_the_stream_rules_on_real_records():
    way, likely = "most-severe-and-likely-exploited", {c: 0.42 for c in (*REAL, "CVE-2099-10001")}  # none of these products is on the list, so the score needs the EPSS value
    judge, alone = vr.Judge(vk.shipped_rules(), vk.shipped(), "2026-12-24", likely), vr.Judge(vk.shipped_rules(), vk.shipped(), "2026-12-24")
    row, rule = {c: row_of(r) for c, r in REAL.items()}, lambda r, j=judge: (j.won(r) or {"name": ""})["name"]
    assert row["CVE-2026-142119"]["exploited"] == {"by": ["kev", "cisa"], "since": "2026-12-15"}
    assert judge.by_score(row["CVE-2026-149307"]) and "exploited" not in row["CVE-2026-149307"], "a proof of concept is no exploitation"
    assert rule(row["CVE-2022-38649"]) == way and row["CVE-2022-38649"]["score"][2] == "cisa"
    assert judge.by_score(row["CVE-2022-51022"]) == (row["CVE-2022-51022"]["score"][0] >= 9.3), "CISA's partial impact changes nothing"
    assert rule(row_of(flaw("CVE-2099-10001", ssvc=False))) == way, "nobody waits for CISA"
    for r in (row["CVE-2026-149307"], row["CVE-2022-38649"], row_of(flaw("CVE-2099-10001"))):
        assert not rule(r, alone) and not alone.by_score(r), (r["id"], "a score alone is no lead in a product that is not on the list, also with a public exploit")
    assert rule(row["CVE-2026-142119"], alone) == rule(row["CVE-2026-155261"], alone) == "exploited-anywhere" and row["CVE-2026-155261"]["score"][0] < 7, "exploited is a lead in any product at any score"
    assert rule(row_of(flaw("CVE-2099-10001", vendor="Fortinet", product="FortiOS")), alone) == "severe-in-a-well-known-product"
    assert rule(row_of(flaw("CVE-2099-10001", vendor="Fortinet", product="FortiOS", score=7.0, vector="CVSS:3.1/AV:N/AC:L/PR:L/UI:R/S:U/C:H/I:L/A:N")), alone) == "high-over-the-network-in-a-well-known-product", "a listed product: from 7.0 over the network"
    for vector in ("CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:H", "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H", "CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", ""):
        assert not rule(row_of(flaw("CVE-2099-10001", vector=vector))), vector


def test_cisas_word_counts_when_cisa_wrote_the_record():
    raw = json.loads(json.dumps(REAL["CVE-2026-155261"]))
    want = {"exploitation": "active", "automatable": "yes", "impact": "partial", "at": "2026-12-17"}
    assert "adp" not in raw["containers"] and vs.trim(raw)["ssvc"] == want and row_of(raw)["exploited"] == {"by": ["cisa"], "since": "2026-12-17"}
    adp = flaw("CVE-2026-155261", exploitation="none")["containers"]["adp"]
    raw["containers"]["adp"] = adp
    assert vs.trim(raw)["ssvc"]["exploitation"] == "none", "the enrichment is the later word"
    del raw["containers"]["adp"]
    raw["cveMetadata"]["assignerShortName"] = raw["containers"]["cna"]["providerMetadata"]["shortName"] = "example"
    assert vs.trim(raw)["ssvc"] is None, "another author's assessment is not CISA's"


def test_strings_of_a_record_are_plain_and_short_everywhere():
    evil = "Ev\x00il\n\x1b[31m\u202e\u2028\ud800 \u2014 <b>`x`" + "A" * 5000
    with stream_world() as (repo, net, root, entries):
        bad = flaw("CVE-2099-10020", vendor=evil, product=evil, exploitation="active", impact=evil, at=evil)
        bad["containers"]["cna"].update(title=evil, metrics=[{"cvssV3_1": {"baseScore": 9.8, "vectorString": CRITICAL + evil}}, {"cvssV3_0": {"baseScore": float("nan"), "vectorString": evil}}])
        _put(repo, bad)
        _put(repo, flaw("CVE-2099-10021", vendor=evil[::-1], product=evil))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        rows = {**net.kev(), "CVE-2099-0001": {"added": "2026-12-23", "vendor": evil, "product": evil, "title": evil}}
        net.kev = lambda: rows
        for lists in (vs.CveList(root / "none", "file:///nonexistent"), net.cve_list):  # the catalogue alone, then both
            net.cve_list = lists
            doc, _ = run_stream(net, root, entries, again=True)
            vt.close(RUN, root, entries, say=lambda *a: None)
            assert ("CVE-2099-10020" in json.dumps(doc["leads"])) == (doc["status"] == "ok") and "CVE-2099-0001" in json.dumps(doc["leads"]), (doc["status"], doc["holes"], [c["id"] for x in doc["leads"] for c in x["cves"]])
            for f in (vt.path_of(root, RUN), root / "state" / "cve_stream.json"):
                stack = [json.loads(f.read_text(encoding="utf-8"))]
                while stack:
                    x = stack.pop()
                    stack += [*x, *x.values()] if isinstance(x, dict) else x if isinstance(x, list) else []
                    assert not isinstance(x, str) or not vs.UNSAFE.search(x), (f.name, x)
                    if isinstance(x, dict) and "cves" in x and "rule" in x:
                        assert max(len(str(x[k])) for k in ("vendor", "product", "day")) <= 120 and all(len(c["title"]) <= 160 and len((c["cvss"] or {"vector": ""})["vector"]) <= 200 for c in x["cves"]), x
    assert "\u2014" in vs.plain(evil), "a dash is a character like any other"


def likely(net, *cves, value=0.42) -> None:
    """These flaws get an EPSS value above the bar of the shipped rule `most-severe-and-likely-exploited`: the one way to a lead for a flaw
    that nobody exploits in a product that is not on the list. Without it a score raises nothing there (record 0089)."""
    day, scores = net.epss()
    scores = {**scores, **dict.fromkeys(cves, value)}
    net.epss = lambda: (day, scores)


@contextlib.contextmanager
def stream_world():
    """A CVE list with a daily tag, a root of its own, and one published entry. Every flaw of this world is likely to be exploited by
    its EPSS value, so its score and its way decide whether a product that is not on the list gets a lead. A test that adds a flaw gives it
    a value with `likely`, or leaves it without one."""
    with origin() as (repo, cache):
        old = flaw("CVE-2099-10009", published="2026-06-01", at="2026-06-02")
        for r in (old, flaw("CVE-2099-10010", score=5.0, published="2026-12-01")):
            _put(repo, r)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "2", day="2026-12-22")
        _git(repo, "tag", "cve_2026-12-23_0000Z")
        old["containers"]["cna"]["title"] = "Only the title changed"
        for r in (old, flaw("CVE-2099-10010", published="2026-12-01"), flaw("CVE-2099-10001", product="Example Gateway 7", published="2026-12-23"), flaw("CVE-2099-10002", product="Example Gateway 9"),
                  flaw("CVE-2099-10003", vendor="Nobody", product="Thing"), flaw("CVE-2099-10004", vendor="Nobody", product="Thing", score=4.3, exploitation="active"),
                  flaw("CVE-2099-10005", vendor="Google", product="Chrome"), flaw("CVE-2099-10006", product="Covered Box"), flaw("CVE-2099-10007", product="Stale Box", exploitation="active"),
                  flaw("CVE-2099-10008", score=8.8, impact="partial"),
                  flaw("CVE-2099-10011", vector="CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H")):
            _put(repo, r)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-24")
        root = cache.parent / "out"
        kev = {"CVE-2099-0001": {"added": "2026-12-23", "vendor": "Quantum", "product": "CatDV", "title": "Listed"}, "CVE-2099-10007": {"added": "2026-12-23", "vendor": "Cisco", "product": "Stale Box", "title": "t"},
               "CVE-2020-0001": {"added": "2020-01-01", "vendor": "Cisco", "product": "Old", "title": "old"}}
        net = SimpleNamespace(cve_list=vs.CveList(cache, f"file://{repo}"), kev=lambda: kev, epss=lambda: ("2026-12-24", {f"CVE-2099-100{n:02}": 0.42 for n in range(1, 12)}),
                              feeds={name: lambda cursor, now, limit=30: {} for name in vt.FEEDS})
        entries = [{"id": "2026-12-23/box", "run_id": "2026-12-23T0355Z-intel", "affected_products": ["Cisco Covered Box"],
                    "cves": [{"id": "CVE-2099-10006", "status": []}, {"id": "CVE-2099-10007", "status": ["patch-available"]}]}]
        yield repo, net, root, entries


def run_stream(net, root, entries, run=RUN, now=NOW - timedelta(days=1), **k) -> tuple[dict, str]:
    said, vt.clock = [], lambda: now + timedelta(hours=1)
    assert vt.stream(run, root, net, NAMES, entries, vt.store_rows(entries), now, root=root, say=said.append, **k) == 0
    return json.loads(vt.path_of(root, run).read_text(encoding="utf-8")), "\n".join(said)


def test_the_stream_from_records_to_dispositions():
    with stream_world() as (repo, net, root, entries):
        doc, said = run_stream(net, root, entries)
        leads = {c["id"]: x for x in doc["leads"] for c in x["cves"]}
        assert doc["status"] == "ok" and set(doc) >= {"computed_at", "window", "status", "sources", "rules", "cap", "leads", "carried_over", "holes"}
        assert set(leads) == {"CVE-2099-0001", "CVE-2099-10001", "CVE-2099-10002", "CVE-2099-10003", "CVE-2099-10004", "CVE-2099-10005", "CVE-2099-10006", "CVE-2099-10007", "CVE-2099-10010"}, leads.keys()
        assert leads["CVE-2099-10001"] is leads["CVE-2099-10002"], "one vendor, product and day is one lead"
        one = leads["CVE-2099-10001"]
        assert one["vendor_id"] == "vendor:cisco" and one["product_id"] is None and (one["rule"], one["why"]) == ("most-severe-and-likely-exploited", "critical") and one["origin"] == "stream" and one["cves"][0]["epss"] == 0.42
        assert one["cves"][0]["cvss"] == {"score": 9.8, "vector": CRITICAL, "by": "cna", "version": "3.1"} and one["cves"][0]["way"] == "NNN" and one["cves"][0]["automatable"] is True and one["cves"][0]["impact"] == "total"
        assert leads["CVE-2099-0001"]["cves"][0]["exploited"] == {"by": ["kev"], "since": "2026-12-23"} and leads["CVE-2099-0001"]["also_kev_window"]
        assert leads["CVE-2099-10004"]["cves"][0]["exploited"]["by"] == ["cisa"], "exploited counts at any vendor and score"
        assert leads["CVE-2099-10006"]["disposition"] == "covered:2026-12-23/box"
        stale = leads["CVE-2099-10007"]
        assert stale["disposition"] is None and stale["store"] == {"entry": "2026-12-23/box", "says_exploited": False, "seen_in": []} and "does not say exploited" in said
        assert [x["rule"] for x in doc["leads"][:3]] == ["exploited-anywhere"] * 3 and "exploited-anywhere" not in [x["rule"] for x in doc["leads"][3:]], "exploited first"
        assert leads["CVE-2099-10003"]["rule"] == "most-severe-and-likely-exploited" and leads["CVE-2099-10005"]["rule"] == "severe-in-a-well-known-product", "a score alone makes no entry for a browser, and the rule about the list names it first"
        assert not doc["due"] and "unknown_vendors" not in doc and "whose record or advisory is not public yet" in " ".join(doc["holes"])
        # the same fire again reads nothing and keeps what is there
        assert vt.drop(RUN, root, one["id"].lower(), "gate", "no exploitation, no exposure", say=lambda *a: None) == 0
        net.kev = net.epss = None
        again, text = run_stream(net, root, entries)
        assert "nothing was read again" in text and next(x for x in again["leads"] if x["id"] == one["id"])["note"] == "no exploitation, no exposure"
        for bad in ((one["id"], "boring", "x"), ("L99", "gate", "x"), (one["id"], "gate", " ")):
            assert vt.drop(RUN, root, *bad, say=lambda *a: None) == 2
        # an entry, an update, and what is left
        entries += [{"id": "2026-12-24/catdv", "run_id": RUN, "affected_products": [], "cves": [{"id": "CVE-2099-0001", "status": ["exploited"]}]}]
        entries[0]["updates"] = [{"run_id": RUN, "type": "update"}]
        heard = []
        assert vt.close(RUN, root, entries, say=heard.append) == 1 and "NO DISPOSITION" in "\n".join(heard) and "CVE-2099-10004" in "\n".join(heard)
        done = {c["id"]: x["disposition"] for x in json.loads(vt.path_of(root, RUN).read_text(encoding="utf-8"))["leads"] for c in x["cves"]}
        assert done["CVE-2099-0001"] == "entry:2026-12-24/catdv" and done["CVE-2099-10007"] == "update:2026-12-23/box" and done["CVE-2099-10001"] == "dropped:gate" and done["CVE-2099-10004"] is None
        for x in json.loads(vt.path_of(root, RUN).read_text(encoding="utf-8"))["leads"]:
            if not x["disposition"]:
                vt.drop(RUN, root, x["id"], "carried", "tomorrow", say=lambda *a: None)
        assert vt.close(RUN, root, entries, say=lambda *a: None) == 0
        # an entry the verifier dropped takes its disposition with it
        assert vt.close(RUN, root, entries[:1], say=lambda *a: None) == 1
        vt.close(RUN, root, entries, say=lambda *a: None)
        # the next day: only what is new and what was carried
        _put(repo, flaw("CVE-2099-10012", published="2026-12-25", at="2026-12-25"))
        _put(repo, flaw("CVE-2099-10001", product="Example Gateway 7", published="2026-12-23", exploitation="active", at="2026-12-25"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-25")
        net.kev, net.epss = (lambda: {"CVE-2099-0001": {"added": "2026-12-23", "vendor": "Quantum", "product": "CatDV", "title": "Listed"}}), (lambda: ("2026-12-25", {}))
        likely(net, "CVE-2099-10003", "CVE-2099-10012")  # the lead that waits is asked again with the value of the day, and the new flaw needs one
        doc, said = run_stream(net, root, entries, NEXT, NOW)
        leads = {c["id"]: x for x in doc["leads"] for c in x["cves"]}
        assert set(leads) == {"CVE-2099-10001", "CVE-2099-10003", "CVE-2099-10004", "CVE-2099-10005", "CVE-2099-10012"}, (leads.keys(), "a score lead that is exploited now comes again")
        assert leads["CVE-2099-10004"]["carried_from"] == RUN and leads["CVE-2099-10001"]["why"] == "exploited" and doc["window"]["from"] == "2026-12-24T00:00:00Z"
        for x in doc["leads"]:
            vt.drop(NEXT, root, x["id"], "gate", "x", say=lambda *a: None)
        assert vt.close(NEXT, root, entries, say=lambda *a: None) == 0
        state = json.loads((root / "state" / "cve_stream.json").read_text(encoding="utf-8"))
        assert state["version"] == 2 and state["due"] == [] and state["last_read"] == "2026-12-25T12:00:00Z" and state["leads"][0]["run_id"] == NEXT and state["carried_over"]["count"] == 0
        assert sum(c["id"] == "CVE-2099-10004" for x in state["leads"] for c in x["cves"]) == 1, "a carried lead stands once, under the newest fire"
        before, heard = (root / "state" / "cve_stream.json").read_bytes(), []
        assert vt.review("2026-12-24", root, say=heard.append) == 0 and "2 fires" in heard[0] and "gate" in heard[1]
        assert before == (root / "state" / "cve_stream.json").read_bytes(), "the audit's view writes nothing"
        assert vt.close("2026-12-26T0355Z-intel", root, entries, say=heard.append) == 0 and "read no stream" in heard[-1]


def test_the_cap_carries_the_rest_to_the_next_fire():
    with stream_world() as (repo, net, root, entries):
        for i in range(40):
            _put(repo, flaw(f"CVE-2099-2{i:04}", product=f"Box {chr(97 + i // 20)}{chr(97 + i % 20)}"))
        likely(net, *(f"CVE-2099-2{i:04}" for i in range(40)))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, _ = run_stream(net, root, entries)
        todo = [x for x in doc["leads"] if not x["disposition"]]
        assert len(todo) == doc["cap"] == vk.shipped_rules().lead_cap == 30 and doc["leads"][-1]["disposition"], "covered leads stand after the 30 and do not count"
        assert all(any(c["exploited"] for c in x["cves"]) for x in todo[:3])
        n = doc["carried_over"]
        assert n["count"] == 16 and len(n["ids"]) == len(set(n["ids"])) and any("16 leads carried over" in h for h in doc["holes"]), n
        for x in todo:
            vt.drop(RUN, root, x["id"], "gate", "x", say=lambda *a: None)
        assert vt.close(RUN, root, entries, say=lambda *a: None) == 0
        assert json.loads((root / "state" / "cve_stream.json").read_text(encoding="utf-8"))["carried_over"]["ids"] == sorted(n["ids"])
        # an outage the next day keeps the carried ones waiting, and the day after they come
        good, net.cve_list = net.cve_list, vs.CveList(root / "none", "file:///nonexistent")
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert doc["status"] == "source-unread" and set(doc["carried_over"]["ids"]) == set(n["ids"]) and not doc["leads"]
        vt.close(NEXT, root, entries, say=lambda *a: None)
        net.cve_list = good
        doc, _ = run_stream(net, root, entries, "2026-12-26T0355Z-intel", NOW + timedelta(days=1))
        assert {c["id"] for x in doc["leads"] for c in x["cves"]} == set(n["ids"]) and all(x["carried_from"] == RUN for x in doc["leads"]) and doc["carried_over"]["count"] == 0


def test_a_line_separator_in_a_record_does_not_break_the_facts():
    state = vuln.State(Path(tempfile.mkdtemp()))
    try:
        state.facts, state.answers, state.names, state.cursor = {("CVE-2099-1", "p"): {"cve": "CVE-2099-1", "product": "p", "affected": [{"vendor": "a\u2028b\x85c"}]}}, {}, {}, {}
        state.write()
        assert state._lines("facts")[0]["affected"][0]["vendor"] == "a\u2028b\x85c"
    finally:
        shutil.rmtree(state.dir)


def _site(name: str):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "site"))
    return importlib.import_module(name)


# one string per pattern of site/build.py, built here so that this file holds no token
KEYS = {"AWS access key id": "AKIA" + "B" * 16, "AWS secret access key (heuristic)": "AWS_Secret_Access_Key = " + "a" * 40, "GitHub fine-grained PAT": "github_pat_" + "A" * 22 + "_" + "B" * 59,
        "GitHub classic / OAuth token": "ghs_" + "A" * 40, "Anthropic API key": "sk-ant-api03-" + "A" * 30, "OpenAI API key": "sk-proj-" + "A" * 40, "Slack token": "xoxb-" + "1" * 12,
        "Stripe live key": "rk_live_" + "A" * 24, "Google API key": "AIza" + "A" * 35, "PEM private key block": "-----BEGIN OPENSSH PRIVATE KEY-----", "JWT (eyJ. style)": "eyJ" + "a" * 10 + "." + "b" * 10 + "." + "c" * 10}


def test_a_string_in_the_shape_of_a_key_reaches_no_file():
    build = _site("build")
    import publish_run as pr
    assert sorted(KEYS) == sorted(label for label, _ in build._SECRET_PATTERNS), "a new pattern needs a string here"
    os.environ["EXAMPLE_API_KEY"] = own = "made-up-value-of-this-container-0001"
    try:
        with stream_world() as (repo, net, root, entries):
            for i, key in enumerate([*KEYS.values(), own]):
                hot = flaw(f"CVE-2099-3{i:04}", vendor=f"Maker {key}", product=f"Box {key}", exploitation="active")
                hot["containers"]["cna"]["title"] = f"Flaw {key} in {i}"
                _put(repo, hot)
                _put(repo, flaw(f"CVE-2099-4{i:04}", vendor=f"Nobody {key}", product="Thing"))
            _git(repo, "add", "-A")
            _git(repo, "commit", "-qm", "4", day="2026-12-24")
            doc, said = run_stream(net, root, entries)
            for x, key in zip(doc["leads"], [*KEYS.values(), own]):
                vt.drop(RUN, root, x["id"], "gate", f"a note with {key} in it", say=lambda t: None)
            vt.close(RUN, root, entries, say=lambda *a: None)
            files = [vt.path_of(root, RUN), root / "state" / "cve_stream.json"]
            for text in [said, *(f.read_text(encoding="utf-8") for f in files)]:
                assert not build.scan_for_secrets(text) and pr.mask_keys(text) == text, build.scan_for_secrets(text)
            assert "[masked]" in files[1].read_text(encoding="utf-8") and "a note with [masked] in it" in files[1].read_text(encoding="utf-8")
            _git(root, "init", "-q")
            _git(root, "add", "-f", "state/cve_stream.json", f"work/{RUN}/cve-stream.json")
            assert pr.leaked_keys(root) == [], "the check before a push finds nothing"
        state = vuln.State(Path(tempfile.mkdtemp()))
        try:
            state.facts = {("CVE-2099-1", "p"): {"title": KEYS["JWT (eyJ. style)"], "text": own}}
            state.answers, state.names, state.cursor = {}, {"p": [KEYS["Slack token"]]}, {"rules": {}}
            state.write()
            text = "".join(f.read_text(encoding="utf-8") for f in state.dir.iterdir())
            assert not build.scan_for_secrets(text) and own not in text and text.count("[masked]") == 2, text
        finally:
            shutil.rmtree(state.dir)
    finally:
        del os.environ["EXAMPLE_API_KEY"]
    assert vs.safe({"title": "CVE-2026-1234 in a high-risk box"}) == {"title": "CVE-2026-1234 in a high-risk box"}


def test_a_read_without_the_catalogue_is_read_again():
    def dead():
        raise vs.SourceError("HTTP 503")
    for first in (True, False):  # the very first read, or one after a good read
        with stream_world() as (repo, net, root, entries):
            good = net.kev
            if not first:
                run_stream(net, root, entries)
                for x in json.loads(vt.path_of(root, RUN).read_text(encoding="utf-8"))["leads"]:
                    vt.drop(RUN, root, x["id"], "gate", "x", say=lambda *a: None)
                vt.close(RUN, root, entries, say=lambda *a: None)
            # a vendor only KEV names, one the store names, and a flaw the first fire carried over
            _put(repo, flaw("CVE-2099-10030", vendor="Quantum", product="Tape", at="2026-12-24"))
            _put(repo, flaw("CVE-2099-10031", product="New Box", at="2026-12-24"))
            likely(net, "CVE-2099-10030", "CVE-2099-10031")
            _git(repo, "add", "-A")
            _git(repo, "commit", "-qm", "4", day="2026-12-25")
            net.kev = dead
            doc, _ = run_stream(net, root, entries, NEXT, NOW)
            ids = {c["id"] for x in doc["leads"] for c in x["cves"]}
            assert doc["status"] == "source-unread" and {"CVE-2099-10030", "CVE-2099-10031"} <= ids
            for x in doc["leads"]:
                vt.drop(NEXT, root, x["id"], "gate", "x", say=lambda *a: None)
            vt.close(NEXT, root, entries, say=lambda *a: None)
            net.kev = good
            doc, _ = run_stream(net, root, entries, "2026-12-26T0355Z-intel", NOW + timedelta(days=1))
            ids = {c["id"] for x in doc["leads"] for c in x["cves"]}
            assert doc["status"] == "ok" and not {"CVE-2099-10030", "CVE-2099-10031"} & ids, (first, ids)


def test_a_carried_flaw_comes_again_until_somebody_decides():
    with stream_world() as (repo, net, root, entries):
        good = net.kev
        _put(repo, flaw("CVE-2099-10030", vendor="Quantum", product="Tape", at="2026-12-24"))
        likely(net, "CVE-2099-10030")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, _ = run_stream(net, root, entries)
        for x in doc["leads"]:
            vt.drop(RUN, root, x["id"], "carried" if x["cves"][0]["id"] == "CVE-2099-10030" else "gate", "x", say=lambda *a: None)
        vt.close(RUN, root, entries, say=lambda *a: None)

        def dead():
            raise vs.SourceError("HTTP 503")
        net.kev = dead
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert [(x["cves"][0]["id"], x["carried_from"]) for x in doc["leads"]] == [("CVE-2099-10030", RUN)] and "no longer under a rule" not in " ".join(doc["holes"]), "its row is enough, without the catalogue"
        vt.close(NEXT, root, entries, say=lambda *a: None)
        net.kev = good
        doc, _ = run_stream(net, root, entries, "2026-12-26T0355Z-intel", NOW + timedelta(days=1))
        assert [(x["cves"][0]["id"], x["carried_from"]) for x in doc["leads"]] == [("CVE-2099-10030", RUN)] and doc["carried_over"]["count"] == 0


def test_the_state_file_says_what_was_read_and_each_number_once():
    with stream_world() as (repo, net, root, entries):
        for i in range(40):
            _put(repo, flaw(f"CVE-2099-2{i:04}", product=f"Box {chr(97 + i // 20)}{chr(97 + i % 20)}"))
        likely(net, *(f"CVE-2099-2{i:04}" for i in range(40)))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, _ = run_stream(net, root, entries)
        assert any("16 leads carried over" in h for h in doc["holes"])
        vt.close(RUN, root, entries, say=lambda *a: None)
        state = json.loads((root / "state" / "cve_stream.json").read_text(encoding="utf-8"))
        assert state["holes"] == [vt.NO_CVE] and state["carried_over"]["count"] and "unknown_vendors" not in state
        assert state["sources"] == doc["sources"] and state["sources"]["kev"] == {"read_at": "2026-12-24T12:00:00Z", "ok": True}, state["sources"]
        assert set(state["sources"]) == {"cve-list", "kev", "epss", *vt.FEEDS} == set(state["cursor"]) - {"from", "commit", "commit_date"} | {"epss"}


def test_records_without_a_name_stay_apart():
    with stream_world() as (repo, net, root, entries):
        for cve, how in (("CVE-2099-10050", "active"), ("CVE-2099-10051", "active"), ("CVE-2099-10052", "none")):
            _put(repo, flaw(cve, vendor="n/a", product="n/a", exploitation=how))
        likely(net, "CVE-2099-10052")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, said = run_stream(net, root, entries)
        bare = [[c["id"] for c in x["cves"]] for x in doc["leads"] if not x["product"]]
        assert sorted(bare) == [["CVE-2099-10050"], ["CVE-2099-10051"], ["CVE-2099-10052"]], bare


def test_a_second_try_keeps_the_numbers_of_the_leads():
    with stream_world() as (repo, net, root, entries):
        good, net.cve_list = net.cve_list, vs.CveList(root / "none", "file:///nonexistent")
        ids = lambda d: {x["cves"][0]["id"]: x["id"] for x in d["leads"]}  # noqa: E731
        first = ids(run_stream(net, root, entries)[0])
        net.cve_list = good
        second = ids(run_stream(net, root, entries)[0])
        assert first and first.items() <= second.items() and len(set(second.values())) == len(second) > len(first), (first, second)


def test_the_line_of_a_lead_says_who_says_exploited_and_since_when():
    with stream_world() as (repo, net, root, entries):
        _, said = run_stream(net, root, entries)
        own = {"id": "L01", "vendor": "A", "product": "B", "rule": "analyse: open + exploited", "store": {"entry": None, "says_exploited": None, "seen_in": []}, "also_kev_window": False, "carried_from": None,
               "disposition": None, "cves": [{"id": "CVE-2099-1", "title": "t", "cvss": None, "exploited": {"by": ["entry"], "since": None}}]}
        assert "exploited, an entry says so" in vt.show_lead(own)
        assert "in CISA KEV since 2026-12-23" in said and "CISA says active, assessed 2026-12-23" in said and "exploited since" not in said, said


def test_a_range_that_ends_with_an_affected_version_names_no_fix():
    row = {"cve": "CVE-2099-10001", "reason": "in-range"}
    said = vr._sentences(row, {"fixed": "after 10.1.61", "exploited": None, "entry": None}, "10.1.50", PRODUCT, "Tomcat")
    assert said[1] == "CVE-2099-10001: the record lists versions through 10.1.61 as affected and names no fixed version for the branch of 10.1.50.", said


def test_an_exploited_flaw_and_fresh_ones_are_two_leads():
    with stream_world() as (repo, net, root, entries):
        _put(repo, flaw("CVE-2099-10040", product="Example Gateway 7", score=5.3, exploitation="active", at="2026-12-23"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, _ = run_stream(net, root, entries)
        mine = {x["rule"]: [c["id"] for c in x["cves"]] for x in doc["leads"] if x["product"].startswith("Example Gateway") and x["day"] == "2026-12-23"}
        assert mine == {"exploited-anywhere": ["CVE-2099-10040"], "most-severe-and-likely-exploited": ["CVE-2099-10001", "CVE-2099-10002", "CVE-2099-10010"]}, mine
        assert all(bool(c["exploited"]) == (x["rule"] == "exploited-anywhere") for x in doc["leads"] for c in x["cves"])


def test_a_score_alone_raises_nothing_for_a_product_that_is_not_on_the_list():
    """Record 0089. Off the list a flaw needs exploitation, or an EPSS value from the bar on: at the read that sees its score, or at
    a later read, once, while no rule ever raised it. A listed product gets a lead from 7.0 on over the network and from 9.0 on at
    all. Every flaw gets its row, whatever the rules say."""
    local, login = CRITICAL.replace("AV:N", "AV:L"), "CVSS:3.1/AV:N/AC:L/PR:L/UI:R/S:U/C:H/I:L/A:N"
    want = {"CVE-2099-10060": None, "CVE-2099-10061": None, "CVE-2099-10062": "most-severe-and-likely-exploited", "CVE-2099-10063": "high-over-the-network-in-a-well-known-product",
            "CVE-2099-10064": None, "CVE-2099-10065": "severe-in-a-well-known-product", "CVE-2099-10066": "high-over-the-network-in-a-well-known-product"}
    mine = lambda doc: {c["id"]: x["rule"] for x in doc["leads"] for c in x["cves"] if c["id"] in want}  # noqa: E731
    with stream_world() as (repo, net, root, entries):
        for r in (flaw("CVE-2099-10060", vendor="Nobody", product="Widget"), flaw("CVE-2099-10061", vendor="Nobody", product="Gadget"), flaw("CVE-2099-10062", vendor="Nobody", product="Gizmo"),
                  flaw("CVE-2099-10063", vendor="Fortinet", product="FortiOS", score=7.0, vector=login), flaw("CVE-2099-10064", vendor="Fortinet", product="FortiProxy", score=8.9, vector=local),
                  flaw("CVE-2099-10065", vendor="Fortinet", product="FortiWeb", vector=local), flaw("CVE-2099-10066", vendor="Fortinet", product="FortiManager", score=8.9)):
            _put(repo, r)
        likely(net, "CVE-2099-10061", value=0.049)
        likely(net, "CVE-2099-10062", value=0.05)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, _ = run_stream(net, root, entries)
        assert mine(doc) == {c: r for c, r in want.items() if r}, mine(doc)
        for x in doc["leads"]:
            if not x["disposition"]:
                vt.drop(RUN, root, x["id"], "gate", "x", say=lambda *a: None)
        assert vt.close(RUN, root, entries, say=lambda *a: None) == 0
        rows = vw.load(root / vw.FOLDER)[0]
        assert {c: rows[c].get("rule") for c in want} == want, "a row for each, and the name of the rule only where one raised it"
        # The value comes a day later, for one flaw with its record as it was and for one whose record changes: each is a lead once.
        # A value alone is not enough: the flaw on the machine stays without a lead, and so does the one that a fire dropped.
        likely(net, "CVE-2099-10060", "CVE-2099-10061", "CVE-2099-10064")
        late = flaw("CVE-2099-10061", vendor="Nobody", product="Gadget")
        late["containers"]["cna"]["title"] = "Another title"
        _put(repo, late)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "5", day="2026-12-25")
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert mine(doc) == {"CVE-2099-10060": "most-severe-and-likely-exploited", "CVE-2099-10061": "most-severe-and-likely-exploited"}, (mine(doc), "an EPSS value that reaches the bar after the row raises the flaw")
        assert "CVE-2099-10009" not in {c["id"] for x in doc["leads"] for c in x["cves"]}, "a flaw from before the first day of the rows has a value in this world and is never asked by it"
        for x in doc["leads"]:
            if not x["disposition"]:
                vt.drop(NEXT, root, x["id"], "gate", "x", say=lambda *a: None)
        assert vt.close(NEXT, root, entries, say=lambda *a: None) == 0
        rows = vw.load(root / vw.FOLDER)[0]
        assert rows["CVE-2099-10060"]["rule"] == rows["CVE-2099-10061"]["rule"] == "most-severe-and-likely-exploited" and "rule" not in rows["CVE-2099-10064"]
        # once: the value is still there at the next read, and nothing comes again
        third = "2026-12-26T0355Z-intel"
        doc, _ = run_stream(net, root, entries, third, NOW + timedelta(hours=1))
        assert not mine(doc), mine(doc)
        assert vt.close(third, root, entries, say=lambda *a: None) == 0
        # exploitation raises it in any product
        _put(repo, flaw("CVE-2099-10060", vendor="Nobody", product="Widget", exploitation="active", at="2026-12-26"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "6", day="2026-12-26")
        doc, _ = run_stream(net, root, entries, "2026-12-27T0355Z-intel", NOW + timedelta(days=1))
        assert mine(doc) == {"CVE-2099-10060": "exploited-anywhere"}, mine(doc)


def test_a_lead_that_waits_on_an_epss_value_outlives_a_read_without_the_values():
    """The rule of the lead asks for an EPSS value. A read that gets none does not know whether the rule still holds, so the lead
    waits on. Only a read that has the values and finds the flaw under the bar ends it."""
    def dead():
        raise vs.SourceError("HTTP 503")
    with stream_world() as (repo, net, root, entries):
        good = net.epss
        _put(repo, flaw("CVE-2099-10030", vendor="Quantum", product="Tape", at="2026-12-24"))
        likely(net, "CVE-2099-10030")
        with_value = net.epss
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, _ = run_stream(net, root, entries)
        assert {x["rule"] for x in doc["leads"] if x["cves"][0]["id"] == "CVE-2099-10030"} == {"most-severe-and-likely-exploited"}
        for x in doc["leads"]:
            vt.drop(RUN, root, x["id"], "carried" if x["cves"][0]["id"] == "CVE-2099-10030" else "gate", "x", say=lambda *a: None)
        vt.close(RUN, root, entries, say=lambda *a: None)
        history = lambda: [e for x in (root / "state" / "cve_history.jsonl").read_text(encoding="utf-8").splitlines() if "CVE-2099-10030" in x for e in json.loads(x)["events"]]  # noqa: E731
        net.epss = dead
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        holes = " ".join(doc["holes"])
        assert doc["status"] == "ok" and "CVE-2099-10030" in doc["carried_over"]["ids"] and "no longer under a rule" not in holes, (doc["carried_over"], doc["holes"])
        assert "A lead that waits under one of them waits on" in holes, doc["holes"]
        vt.close(NEXT, root, entries, say=lambda *a: None)
        assert not any(e["what"] == "dropped" and e.get("why") == "rule-no-longer-met" for e in history()), history()
        net.epss = with_value
        third = "2026-12-26T0355Z-intel"
        doc, _ = run_stream(net, root, entries, third, NOW + timedelta(days=1))
        assert [(x["cves"][0]["id"], x["carried_from"]) for x in doc["leads"]] == [("CVE-2099-10030", RUN)], "with the values back it is a lead again, from the fire that postponed it"
        vt.drop(third, root, doc["leads"][0]["id"], "carried", "x", say=lambda *a: None)
        vt.close(third, root, entries, say=lambda *a: None)
        net.epss = good  # the values are read, and this flaw has none any more
        doc, _ = run_stream(net, root, entries, "2026-12-27T0355Z-intel", NOW + timedelta(days=2))
        assert not doc["leads"] and "CVE-2099-10030" not in (doc["carried_over"].get("ids") or []) and "no longer under a rule: CVE-2099-10030" in " ".join(doc["holes"]), doc["holes"]


def test_a_dead_source_never_stops_a_fire():
    def dead():
        raise vs.SourceError("HTTP 503")

    def hang():
        time.sleep(30)
    with stream_world() as (repo, net, root, entries):
        good_list, good_kev = net.cve_list, net.kev
        net.epss = dead
        doc, said = run_stream(net, root, entries, "2026-12-24T0300Z-intel")
        assert doc["status"] == "ok" and not doc["sources"]["epss"]["ok"] and {x["rule"] for x in doc["leads"]} == {"exploited-anywhere", "severe-in-a-well-known-product"}, "the fire goes on with the leads that need no EPSS value"
        assert any("These rules ask for it and held for nothing: most-severe-and-likely-exploited" in h for h in doc["holes"]), doc["holes"]
        net.cve_list = vs.CveList(root / "none", "file:///nonexistent")
        doc, said = run_stream(net, root, entries)
        assert doc["status"] == "source-unread" and "NOT READ: cve-list" in said and [x["cves"][0]["id"] for x in doc["leads"]] == ["CVE-2099-10007", "CVE-2099-0001"], said
        net.cve_list, net.kev = good_list, hang
        before, vt.KEV_MAX = vt.KEV_MAX, 1
        try:
            doc, said = run_stream(net, root, entries)  # a read that failed is tried again without --again
        finally:
            vt.KEV_MAX = before
        assert doc["status"] == "source-unread" and doc["sources"]["cve-list"]["ok"] and "not done within 1 seconds" in said and any(x["why"] == "exploited" for x in doc["leads"])
        vt.close(RUN, root, entries, say=lambda *a: None)
        state = json.loads((root / "state" / "cve_stream.json").read_text(encoding="utf-8"))
        assert state["status"] == "source-unread" and state["last_read"] is None and "kev" not in state["cursor"], "the next fire reads KEV from the last good read"
        net.kev = good_kev
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert "CVE-2099-0001" not in {c["id"] for x in doc["leads"] for c in x["cves"]} or doc["status"] == "ok"
        for broken in ("[]", "{", '{"leads": [{}], "cursor": {"commit": "gone", "commit_date": "x"}}'):  # a damaged state file
            (root / "state" / "cve_stream.json").write_text(broken, encoding="utf-8")
            doc, _ = run_stream(net, root, entries, "2026-12-26T0355Z-intel", NOW, again=True)
            assert doc["holes"], broken
        run_stream(net, root, entries, "2026-12-27T0355Z-intel", NOW, estate=lambda: 1 / 0)


def test_the_profiles_products_add_leads_that_never_reach_the_public_file():
    with stream_world() as (repo, net, root, entries):
        e = estate({**PRODUCT, "name": "Secret Gateway", "versions": []})
        e.rules["example-product"].update(registry="product:example", vendor="vendor:example")
        facts = {}
        for n, day in (("CVE-2099-10001", "2026-12-23"), ("CVE-2099-30001", "2026-12-20"), ("CVE-2099-30002", "2026-01-20")):
            facts[n, "example-product"] = {**fact(("7.4.0", "7.4.9"), kev=day), "cve": n, "product": "example-product", "published": day, "updated": day}
        state = _state(e, list(facts.values()))
        more = ["The products of the profile: a remark"]
        run = lambda r, now: run_stream(net, root, entries, r, now, estate=lambda: (vuln.compute(e, state, now, {}), e, facts, list(more)))[0]  # noqa: E731
        doc = run(RUN, NOW - timedelta(days=1))
        mine = [x for x in doc["leads"] if x["origin"] == "estate"]
        assert [c["id"] for x in mine for c in x["cves"]] == ["CVE-2099-30001"] and mine[0]["product_id"] == "product:example", "a flaw of the year before is in `show`, not a lead"
        assert mine[0]["estate"][0]["component"] == "Secret Gateway" and mine[0]["estate"][0]["answer"] == "cannot-tell"
        assert next(x for x in doc["leads"] if any(c["id"] == "CVE-2099-10001" for c in x["cves"]))["origin"] == "stream", "a CVE of the stream gets the answer and no second lead"
        for x in doc["leads"]:
            if not x["disposition"]:
                vt.drop(RUN, root, x["id"], "gate", "x", say=lambda *a: None)
        assert vt.close(RUN, root, entries, say=lambda *a: None) == 0
        public = (root / "state" / "cve_stream.json").read_text(encoding="utf-8")
        assert "Secret" not in public and "profile" not in public and "30001" not in public and "estate" not in public
        assert json.loads((root / "state" / "vuln" / "stream.json").read_text(encoding="utf-8"))["raised"] == {"CVE-2099-30001": RUN, "CVE-2099-10001": RUN}
        assert not [x for x in run(NEXT, NOW)["leads"] if x["origin"] == "estate"], "raised once"


def test_leads_on_own_products_wait_while_the_products_cannot_be_compared():
    """A damaged rules file, or a profile that cannot be read: what waits is given on, however old it is."""
    with stream_world() as (repo, net, root, entries):
        mem, waits = root / "state" / "vuln" / "stream.json", {"CVE-2099-30001": "2026-11-20T0355Z-intel"}
        mem.parent.mkdir(parents=True)
        mem.write_text(json.dumps({"version": 1, "raised": {}, "carried": waits, "leads": []}), encoding="utf-8")

        def broken():
            raise ValueError("vulnerability-rules.yaml: line 7")
        doc, said = run_stream(net, root, entries, estate=broken)
        assert doc["carried_estate"] == waits and "line 7" in said, doc["carried_estate"]
        vt.close(RUN, root, entries, say=lambda *a: None)
        assert json.loads(mem.read_text(encoding="utf-8"))["carried"] == waits


# --- the vendors' own lists ---------------------------------------------------

import bz2  # noqa: E402

import vuln_history as vh  # noqa: E402
import vuln_vendor as vv  # noqa: E402

JIRA, PANOS = "atlassian-jira-software-data-center", "palo-alto-networks-pan-os"
OVAL = (DATA / "vendor-oval.xml").read_bytes()
PAN = json.loads((DATA / "vendor-paloalto.json").read_text(encoding="utf-8"))


@contextlib.contextmanager
def fetching(answer):
    """Every page comes from `answer(url, headers)`. Yields the addresses that were asked."""
    asked, before = [], vs.fetch

    def fetch(url, limit=0, headers=None):
        asked.append((url, headers or {}))
        return answer(url, headers or {})
    vs.fetch = fetch
    try:
        yield asked
    finally:
        vs.fetch = before


def broken(call, *needles):
    try:
        call()
    except vs.SourceError as exc:
        assert all(n in str(exc) for n in needles), exc
    else:
        raise AssertionError("no error")


def test_red_hats_file_is_read_without_its_unaffected_components():
    got = vv.parse_oval(bz2.compress(OVAL))
    rows = got["rows"]
    assert got["stamp"].startswith("2026-12-") and got["definitions"] == OVAL.count(b"<definition ") == 5
    ruby = rows["CVE-2026-97229"]
    assert (ruby["state"], ruby["last"], ruby["impact"]) == ("fixed", "2026-11-09", "moderate") and "ruby" in ruby["packages"] and ruby["advisory"] == "RHSA-2026:96120", ruby
    firefox = [c for c, r in rows.items() if r["state"] == "not-affected"]
    assert firefox and all(not rows[c]["packages"] for c in firefox), "a definition titled Unaffected components is no finding"
    assert {r["state"] for r in rows.values()} == {"fixed", "not-affected", "open", "investigating"}
    assert next(r for r in rows.values() if r["state"] == "open")["fix_states"] and next(r for r in rows.values() if r["state"] == "investigating")["fix_states"] == ["Under investigation"]
    both = OVAL.replace(b"</definitions>", OVAL[OVAL.index(b"<definition "):OVAL.index(b"</definition>") + 13].replace(next(c for c, r in rows.items() if r["state"] == "investigating").encode(), b"CVE-2026-97229") + b"</definitions>")
    r = vv.parse_oval(bz2.compress(both))["rows"]["CVE-2026-97229"]
    assert r["state"] == "investigating" and r["also"]["last"] == "2026-11-09", "a package that is still open is not hidden by the fix of another"
    broken(lambda: vv.parse_oval(bz2.compress(OVAL)[:-400]), "Red Hat OVAL")
    broken(lambda: vv.parse_oval(bz2.compress(OVAL[:OVAL.rindex(b"</definitions>")])), "ends before")
    broken(lambda: vv.parse_oval(b"<html>"), "Red Hat OVAL")


def test_red_hats_file_is_asked_for_only_when_it_changed_and_fails_closed():
    packed, now = bz2.compress(OVAL), datetime.fromisoformat(vv.parse_oval(bz2.compress(OVAL))["stamp"]).replace(tzinfo=timezone.utc) + timedelta(hours=3)
    with tempfile.TemporaryDirectory() as d, fetching(lambda url, h: (304, {}, b"") if h else (200, {"last-modified": "Sat, 26 Dec 2026 07:28:00 GMT"}, packed)) as asked:
        first = vv.read_oval("RHEL9/rhel-9", Path(d), now)
        assert vv.read_oval("RHEL9/rhel-9", Path(d), now) == first and [h for _, h in asked] == [{}, {"If-Modified-Since": "Sat, 26 Dec 2026 07:28:00 GMT"}]
        assert asked[0][0] == "https://security.access.redhat.com/data/oval/v2/RHEL9/rhel-9-including-unpatched.oval.xml.bz2"
        broken(lambda: vv.read_oval("RHEL9/rhel-9", Path(d), now + timedelta(days=5)), "older than 4 days")
        broken(lambda: vv.read_oval("RHEL9/rhel-9", Path(d), now, before=11), "only 5 definitions")
    with tempfile.TemporaryDirectory() as d, fetching(lambda url, h: (404, {}, b"")):
        broken(lambda: vv.read_oval("RHEL9/rhel-9", Path(d), now), "HTTP 404")


def test_which_rows_of_red_hats_file_count():
    said = lambda **k: {"state": "open", "packages": ["p"], "last": "", "impact": "moderate", "fix_states": ["Fix deferred"], **k}  # noqa: E731
    assert vv.oval_wanted(said(), "2026-12-01", [], False) == "Fix deferred"
    for hot in (vv.oval_wanted(said(), "2026-12-01", [], True), vv.oval_wanted(said(impact="critical"), "2026-12-01", [], False), vv.oval_wanted(said(), "2026-12-01", ["p"], False)):
        assert hot == ""
    fixed = said(state="fixed", last="2026-12-10", fix_states=[])
    assert vv.oval_wanted(fixed, "2026-12-01", [], False) == "" and vv.oval_wanted(fixed, "2026-12-11", [], False) == "fixed before the last full update"
    assert vv.oval_wanted(fixed, "2026-12-11", [], True) == "", "an exploited flaw is shown with its erratum, so that somebody confirms it once"


def test_atlassians_list_answers_for_one_version():
    body = (DATA / "vendor-atlassian.json").read_bytes()
    with fetching(lambda url, h: (200, {"content-encoding": "gzip"}, gzip.compress(body))) as asked:
        rows = vv.read_atlassian("Jira Software Data Center")
        broken(lambda: vv.read_atlassian("Confluence Data Center"), "has no Confluence")
        assert {u for u, _ in asked} == {vv.ATLASSIAN_URL}, "the whole file, no product in the address"
    with fetching(lambda url, h: (200, {}, b"{}")):
        broken(lambda: vv.read_atlassian("Jira Software Data Center"))
    assert "CVE-2026-21589" in rows and all(r["fixed"] for r in rows.values())
    r = TABLE[JIRA]
    row = lambda affected, fixed: {**fact(match="vendor-list"), "affected": [], "assigner": "atlassian", "list": {"affected": affected, "fixed": fixed, "read": "2026-12-25"}}  # noqa: E731
    say = lambda f, v: tuple(ve.evaluate({**f, "product": JIRA}, component(JIRA, v), r, TODAY, sources_ok=True)[k] for k in ("answer", "reason", "fix"))  # noqa: E731
    assert say(row(["10.3.20", "10.3.26"], ["10.3.29", "11.3.12"]), "10.3.26") == ("affected", "vendor-list", "10.3.29")
    assert say(row(["10.3.20"], ["10.3.26"]), "10.3.29")[:2] == ("fixed-installed", "vendor-list")
    assert say(row(["10.3.29"], ["10.3.26"]), "10.3.29")[:2] == ("cannot-tell", "vendor-list-contradicts")
    assert say(row(["11.3.1"], ["11.3.12"]), "10.3.29")[:2] == ("cannot-tell", "vendor-list-silent"), "silence is never an all-clear"


def pan_answer(url, headers):
    tail = url.removeprefix(vv.PALOALTO_URL)
    return 200, {}, json.dumps(PAN["list"] if tail.startswith("?") else PAN["pages"][tail]).encode()


def test_palo_altos_pages_are_read_for_what_the_record_does_not_name():
    with fetching(pan_answer) as asked:
        rows, seen = vv.read_paloalto("PAN-OS", {"CVE-2026-0322"}, {}, "2026-09-26")
        assert {u.removeprefix(vv.PALOALTO_URL) for u, _ in asked} == {"?limit=200", "CVE-2026-109618", "CVE-2026-111497", "PAN-SA-2026-0015"}, "no request names the product"
        del asked[:]
        assert vv.read_paloalto("PAN-OS", {"CVE-2026-0322"}, seen, "2026-09-26")[0] == {} and len(asked) == 1, "a page is read again only when it changed"
    assert rows["CVE-2026-109618"]["attacked"] and not rows["CVE-2026-109618"]["bulletin"] and rows["CVE-2026-46300"]["bulletin"] and set(rows) == {"CVE-2026-109618", "CVE-2026-111497", "CVE-2026-46300"}
    say = {}
    for cve, row in rows.items():
        f = {**fact(match="vendor-list"), "cve": cve, "product": PANOS, "assigner": "x"}
        vv.fold_in(f, "paloalto", row, "2026-12-25")
        for v in ("11.1.13-h5", "11.1.13-h16", "12.2.4"):
            r = ve.evaluate(f, component(PANOS, v), TABLE[PANOS], TODAY, sources_ok=True)
            say[cve, v] = r["answer"], r["reason"], r["fix"]
    assert say["CVE-2026-109618", "11.1.13-h5"] == ("affected", "in-range", "11.1.13-h16") and say["CVE-2026-109618", "11.1.13-h16"][:2] == ("cannot-tell", "default-affected")
    assert say["CVE-2026-111497", "12.2.4"] == ("affected", "in-range", "12.2.4-h1"), "a range that starts at 12.2 starts at 12.2.0"
    assert say["CVE-2026-46300", "12.2.4"][:2] == ("cannot-tell", "vendor-bulletin")
    with fetching(lambda url, h: (200, {}, b"[]")):
        broken(lambda: vv.read_paloalto("PAN-OS", set(), {}, "2026-09-26"), "only 0 advisories")


def test_a_flaw_whose_record_never_names_the_product_gets_a_row_from_the_vendors_file():
    rows = {k: {**{x: [] for x in vuln.TABLE_LISTS}, **TABLE[k]} for k in (RHEL,)}
    e = estate({**PRODUCT, "name": "Servers", "product": RHEL, "versions": ["9.8"], "patched_through": "2026-10-01"}, table=rows)
    parsed = vv.parse_oval(bz2.compress(OVAL))
    with world() as (repo, net, folder):
        _put(repo, flaw("CVE-2026-97229", vendor="GitLab", product="GitLab", exploitation="active", published="2026-12-05"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-11")
        net.oval = lambda name, cache, now, before: parsed
        net.redhat = lambda cves, product: (_ for _ in ()).throw(AssertionError("the file answers, no request by CVE id"))
        code, state, said = run_update(e, folder, net)
        assert code == 0 and ("CVE-2026-97229", RHEL) in state.facts, said
        row = next(r for r in vuln.compute(e, state, NOW) if r["cve"] == "CVE-2026-97229")
        assert (row["answer"], row["reason"], row["match"]) == ("affected", "erratum-after-patch-date", "vendor-list") and row["severity"]["exploited"] and row["vex_status"] == "known_affected", row
        assert state.cursor["vendor"][RHEL]["definitions"] == 5 and "redhat-oval RHEL9" in state.cursor["sources"]
        kept = (folder / "facts.jsonl").read_bytes()

        def dead(*_):
            raise vs.SourceError("Red Hat OVAL: HTTP 503")
        net.oval = dead
        code, state, said = run_update(e, folder, net, now=NOW + timedelta(hours=20))
        assert code == 0 and "could not be read" in said and state.cursor["sources"]["redhat-oval RHEL9"]["error"] and (folder / "facts.jsonl").read_bytes() == kept, "nothing is cleared"
        assert any("Red Hat OVAL" in h for h in vuln.holes(e, state, vuln.compute(e, state, NOW), NOW))


def test_a_transfer_that_broke_off_is_tried_again_and_no_other_error():
    before, asked = vs._fetch_once, []

    def once(url, limit, headers):
        asked.append(url)
        if len(asked) <= breaks:
            raise vs.SourceError(f"{url}: {why}")
        return 200, {}, b"whole"
    vs._fetch_once = once
    try:
        for why, breaks, times, works in (("cut off after 1 of 5 bytes", 2, 3, True), ("cut off after 1 of 5 bytes", 9, 3, False), ("HTTP 503", 1, 1, False)):
            del asked[:]
            if works:
                assert vs.fetch("https://a.example/x")[2] == b"whole"
            else:
                broken(lambda: vs.fetch("https://a.example/x"), why)
            assert len(asked) == times, (why, asked)
    finally:
        vs._fetch_once = before


def test_a_vendor_list_that_was_not_read_is_named_to_the_fire():
    ours = estate({**PRODUCT, "product": PANOS, "versions": ["11.1.13-h5"]}, table={PANOS: TABLE[PANOS]})
    state = type("S", (), {"cursor": {"sources": {"paloalto": {"read": "2026-12-25T04:00Z", "error": "cut off"}}}})
    assert len(vuln.vendor_holes(ours, state)) == 1 and "last good read 2026-12-25T04:00Z" in vuln.vendor_holes(ours, state)[0]
    state.cursor["sources"]["paloalto"]["error"] = ""
    assert vuln.vendor_holes(ours, state) == [] and vuln.vendor_holes(estate(PRODUCT), state) == []


def test_the_empty_profile_and_other_products_ask_no_vendor():
    asked = []
    with world() as (repo, net, folder):
        for name in ("oval", "atlassian", "paloalto", "redhat"):
            setattr(net, name, lambda *a, name=name: asked.append(name) or {})
        run_update(estate(PRODUCT), folder, net)
    assert not asked, asked
    source = Path(vv.__file__).read_text(encoding="utf-8")
    assert "urlopen" not in source and "ctipilot" not in source.lower() and "org-profile" not in source
    with contextlib.redirect_stdout(io.StringIO()) as out, fetching(lambda url, h: (_ for _ in ()).throw(AssertionError(url))):
        if not vuln.load_estate().components:  # the shipped profile, also with files an earlier profile left behind
            files = lambda: {str(f): f.read_bytes() for f in (vuln.ROOT / "state" / "vuln").rglob("*") if f.is_file()}  # noqa: E731
            before = files()
            assert vuln.main(["update"]) == 0 and vuln.main(["advisories", RUN]) == 0 and "no advisories" in out.getvalue() and files() == before


def test_the_table_is_plain_yaml_and_its_standard_names_have_their_form():
    import yaml
    text = vuln.TABLE.read_text(encoding="utf-8")
    ours, theirs = cp.parse_yaml_subset(text, source="t"), yaml.safe_load(text)
    assert {**theirs, "schema": str(theirs["schema"])} == {**ours, "schema": str(ours["schema"])}, "the site reads the file with another reader"
    names = [c for r in theirs["products"] for c in r.get("cpe") or []]
    assert len(names) > 15 and all(vn.CPE.fullmatch(c) for c in names) and all(vn.PURL.fullmatch(u) for r in theirs["products"] for u in r.get("purl") or [])
    assert all(vn.CPE_VENDOR.fullmatch(v["cpe"]) for v in theirs["vendors"]), "every vendor has its CPE part"
    assert {r["key"] for r in theirs["products"] if r.get("list")} == {RHEL, JIRA, PANOS}
    got = NAMES.standard("Apache Software Foundation", "Apache Tomcat")
    assert got["vendor_cpe"] == "apache" and got["cpe"] == ["cpe:2.3:a:apache:tomcat"] and got["purl"], got
    assert NAMES.standard("Nobody", "Thing") == {"vendor_cpe": None, "cpe": [], "purl": []}


# --- the triage history --------------------------------------------------------

def test_a_drop_line_names_its_cves_in_the_subject_only():
    record = "\n".join(["- borderline-drop: Example Gate CVE-2099-1001 (S1) \u2014 needs a login, unlike CVE-2099-1002. Reopen on exploitation.",
                        "- `borderline-drop: S1-12 Shop CVE-2099-1003, CVE-2099-1004: three conditions, see [the page](https://example.org/a_(b))`",
                        "borderline-drop: Example report \u2014 a different product than CVE-2099-1005.", "Nothing here CVE-2099-1006.",
                        "borderline-drop: One CVE-2099-1007 - a hyphen with spaces cuts too borderline-drop: Two CVE-2099-1008 \u2013 so does a short dash"])
    got = vh.drop_lines(record)
    assert [x["cves"] for x in got] == [["CVE-2099-1001"], ["CVE-2099-1003", "CVE-2099-1004"], [], ["CVE-2099-1007"], ["CVE-2099-1008"]], got
    assert got[0]["names"] == {"CVE-2099-1001": "Example Gate"} and got[0]["notes"]["CVE-2099-1001"].startswith("needs a login") and got[1]["names"]["CVE-2099-1004"] == "Shop" and "https" not in got[1]["notes"]["CVE-2099-1003"] and got[2]["named_later"]


def test_a_line_about_several_products_names_each():
    for line, want in (("WatchBox AP CVE-2099-1 and CVE-2099-2 (9.3, unused), Mailer 10.1 CVEs CVE-2099-3 and CVE-2099-4 (reserved)", ["WatchBox AP", "WatchBox AP", "Mailer 10.1", "Mailer 10.1"]),
                       ("Patch Day (CVE-2099-1 App Server memory corruption CVSS 9.9; CVE-2099-2 Commerce)", ["Patch Day", "Patch Day"]),
                       ("Advisories 13043 (Backup & Restore CVE-2099-1, low-privileged), 13022 (Mailer CVE-2099-2)", ["Backup & Restore", "Mailer"]),
                       ("Name server release (14 flaws, two crash bugs, CVE-2099-1/CVE-2099-2)", ["Name server release"] * 2), ("Gate (S1) CVE-2099-1 (+ CVE-2099-2)", ["Gate", "Gate"]),
                       ("CVE-2099-1 Portal ransomware flag, both covered", ["Portal ransomware flag"]), ("CVE-2099-1", [""]),
                       ("KEV: 51 more CVE-2099-1", [""]), ("Gate CVE-2099-1, the fix is already carried by the CVE-2099-2 entry", ["Gate", "Gate"])):
        line = line.replace("CVE-2099-", "CVE-2099-100")
        assert list(vh._names(line).values()) == want, (line, vh._names(line))


def test_a_name_from_a_drop_line_is_the_product_alone():
    # sweep row S-013: the line named the country of the victim, and the page printed "Bangladesh GeoServer" as the product
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "entities").mkdir()
        (root / "entities" / "registry.yaml").write_text("entities:\n" + "".join(
            f'  - key: "product:{k}"\n    type: product\n    name: "{n}"\n' for k, n in (("geoserver", "GeoServer"), ("joomla", "Joomla"))), encoding="utf-8")
        named = vh.namer(root)
        for words, want in (("Bangladesh GeoServer", "GeoServer"), ("GeoServer", "GeoServer"), ("A builder for Joomla", "A builder for Joomla"), ("Nobody Knows It", "Nobody Knows It"),
                            ("ransomware flag", ""), ("", "")):
            assert named(words) == want, (words, named(words))
        (root / "runs" / "2026-12-24").mkdir(parents=True)
        (root / "runs" / "2026-12-24" / "2026-12-24T0355Z-intel.md").write_text("- borderline-drop: Bangladesh GeoServer CVE-2099-36401 \u2014 out of nexus\n", encoding="utf-8")
        vh.of_run("2026-12-24T0355Z-intel", root, {}, "2026-12-24T05:00Z")
        assert [e["name"] for e in vh.load(root / vh.PUBLIC)["CVE-2099-36401"]] == ["GeoServer"]


def test_each_cve_of_a_drop_line_has_its_own_reason():
    # four real lines: every id had the text behind the last product, so WinRAR carried a reason about LiteLLM
    def notes(line: str) -> dict:
        got = vh.drop_lines("- borderline-drop: " + line)
        return got[0]["notes"]

    got = notes("Veeam KB4934 (authenticated Backup Viewer role), Rejetto HFS CVE-2026-61500 canary attempts (honeypot-only, dropped by the 2026-10-06 fire), LibreOffice and OpenOffice "
                "CVE-2026-63277 and CVE-2026-59265 (needs Java and a user opening the file), Ghostscript CVE-2026-101258 (local, CVSS 7.8).")
    assert got == {"CVE-2026-61500": "honeypot-only, dropped by the 2026-10-06 fire", "CVE-2026-63277": "needs Java and a user opening the file",
                   "CVE-2026-59265": "needs Java and a user opening the file", "CVE-2026-101258": "local, CVSS 7.8"}
    got = notes("UAT-6275 and TAG-193 (Talos; CIS governments only, a generic WinRAR CVE-2025-8088 Startup-folder chain), Check Point on LiteLLM CVE-2026-35029 and CVE-2026-59823 (fixed 2026-04-17) (S3).")
    assert got == {"CVE-2025-8088": "", "CVE-2026-35029": "fixed 2026-04-17", "CVE-2026-59823": "fixed 2026-04-17"}
    got = notes("Red Hat Ruby errata and the Metasploit module for GitLab CVE-2026-97229 (no delta on a covered entry); React Server Components CVE-2026-126187, Rails CVE-2026-126082, MongoDB, OpenSSL (all Low).")
    assert got == {"CVE-2026-97229": "no delta on a covered entry", "CVE-2026-126187": "", "CVE-2026-126082": ""}, "what follows another product is no reason"
    got = notes("RabbitMQ (needs a secret); TYPO3 CVE-2026-125160 and Rejetto HFS CVE-2026-61500 KEV listings (bookkeeping); IGEL row (churn: reopen when Atlassian's advisory lands); Wireshark 4.6.")
    assert got == {"CVE-2026-125160": "", "CVE-2026-61500": "bookkeeping"}
    # a common reason after a dash or colon outside brackets belongs to the last subject, a semicolon ends the one before
    assert notes("A CVE-2099-1001 and B CVE-2099-1002 (old) \u2014 no exploitation; reopen on KEV") == dict.fromkeys(("CVE-2099-1001", "CVE-2099-1002"), "no exploitation; reopen on KEV")
    assert notes("A CVE-2099-1001 (niche); B CVE-2099-1002 \u2014 contradictory record") == {"CVE-2099-1001": "niche", "CVE-2099-1002": "contradictory record"}
    assert notes("Box (CVE-2099-1001: token theft) \u2014 patched in October") == {"CVE-2099-1001": "patched in October"}
    assert notes("Box CVE-2099-1001 / 8066 (end of life), Cam (x)") == {"CVE-2099-1001": "end of life"} and notes("Box CVE-2099-1001, niche carrier product") == {"CVE-2099-1001": "niche carrier product"}
    assert notes("Box (CVE-2099-1001 fixed in 4.61, unused); Blank (Vendor removed 131)") == {"CVE-2099-1001": "fixed in 4.61, unused"} and notes("Box CVE-2099-1001 (open") is not None


def test_a_line_of_pairs_gives_each_cve_its_own_reason():
    # nine events of old run records carried the reasons of the products behind them, and those had no event
    pairs = lambda line: [(x["names"], x["notes"]) for x in vh.drop_lines("- borderline-drop: " + line)]  # noqa: E731
    got = pairs("OTRS CE 6 and Znuny CVE-2026-93582 (S1; 9.4) \u2014 needs a backend, 6.x is end of life, no exploitation; AnyDesk CVE-2026-109390 (S1) \u2014 fixed in 8.0.3 on 2026-06-23; "
                "IBM WebSphere Liberty CVE-2026-93909 and CVE-2026-93895 (S1; 9.1) \u2014 need a feature, not exploited.")
    assert got == [({"CVE-2026-93582": "OTRS CE 6 and Znuny"}, {"CVE-2026-93582": "needs a backend, 6.x is end of life, no exploitation"}), ({"CVE-2026-109390": "AnyDesk"}, {"CVE-2026-109390": "fixed in 8.0.3 on 2026-06-23"}),
                   ({"CVE-2026-93909": "IBM WebSphere Liberty", "CVE-2026-93895": "IBM WebSphere Liberty"}, dict.fromkeys(("CVE-2026-93909", "CVE-2026-93895"), "need a feature, not exploited."))]
    got = pairs("SharePoint CVE-2026-124223 and CVE-2026-124222 added on 2026-11-16 \u2014 authenticated 8.8, not exploited. Zyxel CPE CVE-2026-79614 \u2014 off by default. Splunk SVD-2026-1101 \u2014 advance notice.")
    assert [n for _, n in got] == [dict.fromkeys(("CVE-2026-124223", "CVE-2026-124222"), "authenticated 8.8, not exploited."), {"CVE-2026-79614": "off by default."}, {}]
    got = pairs("Citrix XenServer CVE-2026-79610, CVE-2026-102700 (S2) \u2014 needs a privileged guest, exploitation unknown. SAP Patch Day (16 notes), NGINX CVE-2026-97205 (high complexity), Gitea CVE-2026-59774 (fixed).")
    assert [n for _, n in got] == [dict.fromkeys(("CVE-2026-79610", "CVE-2026-102700"), "needs a privileged guest, exploitation unknown.")]
    # a reason that names a flaw stays whole, and an id deep in a bracket starts nothing
    for line, note in (("Box CVE-2099-1001 \u2014 needs an account; reopen on a fix for CVE-2099-1002.", "needs an account; reopen on a fix for CVE-2099-1002."),
                       ("Box CVE-2099-1001 \u2014 niche. Operation Snow (Labs; Voice XXE CVE-2099-1002, KEV) and CL-STA-1238 \u2014 one victim.", "niche. Operation Snow (Labs; Voice XXE CVE-2099-1002, KEV) and CL-STA-1238 \u2014 one victim.")):
        assert pairs(line)[0][1] == {"CVE-2099-1001": note} and len(pairs(line)) == 1, pairs(line)
    assert pairs("Box CVE-2099-1001 \u2014 no exploitation;")[0][1] == {"CVE-2099-1001": "no exploitation"}


def test_what_brings_a_dropped_cve_back():
    old = {"at": "2026-12-10T04:00Z", "facts": {"cisa": "none", "kev": None, "scored": False}}
    news = lambda was=old, listed="", active="", public=False, severe=False, **f: vh.news({**was, "facts": {**was["facts"], **f}} if was["facts"] else was, listed, active, public, severe)  # noqa: E731
    assert news() == "" and news(listed="2026-12-20", active="2026-12-20") == "exploited" and news(active="2026-12-20") == "exploited"
    assert news(public=True) == "public-exploit" and news(public=True, cisa="poc") == "" and news(severe=True) == "critical" and news(severe=True, **{"cisa": "poc"}) == "critical"
    judge, alone = vr.Judge(vk.shipped_rules(), vk.shipped(), "2026-12-24", {"CVE-2099-10001": 0.42}), vr.Judge(vk.shipped_rules(), vk.shipped(), "2026-12-24")
    now = row_of(flaw("CVE-2099-10001"))
    assert judge.new_score(now, None) and judge.new_score(now, 9.2) and not judge.new_score(now, 9.3) and not judge.new_score(row_of(flaw("CVE-2099-10001", score=8.9)), None), "news only when a rule needed the higher score"
    assert not alone.new_score(now, None) and not alone.new_score(now, 9.2), "a product that is not on the list: no score is news while nobody calls the flaw likely to be exploited"
    listed = row_of(flaw("CVE-2099-10001", vendor="Fortinet", product="FortiOS"))
    assert alone.new_score(listed, None) and alone.new_score(listed, 6.9) and not alone.new_score(listed, 7.0) and not alone.new_score(listed, 8.9), "a listed product over the network: a rule took it from 7.0 on, so 9.8 after 8.9 is no news"
    local = row_of(flaw("CVE-2099-10001", vendor="Fortinet", product="FortiOS", vector=CRITICAL.replace("AV:N", "AV:L")))
    assert alone.new_score(local, 8.9) and not alone.new_score(local, 9.0), "and not over the network: from 9.0 on"
    assert news(listed="2026-12-20", active="2026-12-20", cisa="active") == "", "the fire knew that somebody exploits it"
    assert news(listed="2026-11-01", active="2026-11-01") == "" and news(listed="2026-12-07", active="2026-12-07") == "exploited", "a listing reaches the catalogue some days late"
    bare = {"at": "2026-10-21T02:56Z", "facts": None}
    assert vh.news(bare, "2026-10-20", "2026-10-20", True, True) == "" and vh.news(bare, "2026-10-21", "2026-10-21", False, False) == "exploited"


def test_a_damaged_history_is_never_written_over():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        line = "borderline-drop: Gate CVE-2099-1001 \u2014 niche\nborderline-drop: a report \u2014 no CVE"
        n = settle_run(root, [], "2026-12-01T0355Z-intel", line)
        once = (root / vh.PUBLIC).read_bytes()
        assert n["borderline"] == 1 and list(vh.load(root / vh.PUBLIC)) == ["CVE-2099-1001"]
        settle_run(root, [], "2026-12-01T0355Z-intel", line)
        assert (root / vh.PUBLIC).read_bytes() == once, "a second call adds nothing"
        (root / vh.PUBLIC).write_bytes(once + b"{half a line\n")
        try:
            settle_run(root, [], "2026-12-03T0355Z-intel", line)
        except vh.Damaged as exc:
            assert "kept as it is" in str(exc)
        else:
            raise AssertionError("a damaged history was written over")
        assert (root / vh.PUBLIC).read_bytes().endswith(b"{half a line\n")


def settle_run(root, entries, run, notes="", records=None):
    (root / "runs" / run[:10]).mkdir(parents=True, exist_ok=True)
    (root / "runs" / run[:10] / f"{run}.md").write_text(f'---\ncompleted: "{run[:10]}T06:00:00Z"\n---\n{notes}\n', encoding="utf-8")
    return vh.of_run(run, root, vt.store_rows(entries), "2026-12-31T00:00Z", records)


def commit(repo, day, *records):
    for r in records:
        _put(repo, r)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", day, day=day)


def test_a_dropped_flaw_that_enters_kev_comes_back_with_its_old_reason():
    with stream_world() as (repo, net, root, entries):
        doc, _ = run_stream(net, root, entries)
        for x in doc["leads"]:
            if not x["disposition"]:
                vt.drop(RUN, root, x["id"], "gate", "needs a setting nobody uses", say=lambda *a: None)
        vt.close(RUN, root, entries, say=lambda *a: None)
        asked = []
        read = lambda ids: asked.extend(ids) or {i: ({"score": 9.8, "by": "cna", "cisa": "none", "auto": "yes", "impact": "partial", "kev": None, "scored": False}, "Cisco Quiet Box") for i in ids}  # noqa: E731
        n = settle_run(root, entries, RUN, "borderline-drop: Quiet Box CVE-2099-10008 \u2014 partial impact", read)
        assert asked == ["CVE-2099-10008"], "only what no lead has read"
        was = vh.load(root / vh.PUBLIC)
        assert [e["what"] for e in was["CVE-2099-10001"]] == ["lead", "dropped"] and was["CVE-2099-10001"][1] == {
            "at": "2026-12-24T13:00Z", "run": RUN, "what": "dropped", "why": "gate", "note": "needs a setting nobody uses", "name": "Cisco Example Gateway 7",
            "facts": {"score": 9.8, "by": "cna", "cisa": "none", "auto": "yes", "impact": "total", "kev": None, "scored": True}}, was["CVE-2099-10001"]
        assert was["CVE-2099-10008"][0]["why"] == "borderline" and was["CVE-2099-10008"][0]["name"] == "Cisco Quiet Box" and n["borderline"] == 1
        assert "CVE-2099-10006" not in was, "a covered lead is no event"
        before = (root / vh.PUBLIC).read_bytes()
        assert not sum(settle_run(root, entries, RUN, "borderline-drop: Quiet Box CVE-2099-10008 \u2014 partial impact", read).values()) and (root / vh.PUBLIC).read_bytes() == before, "a second call changes nothing"
        # the next day CISA lists one, knows an exploit for a second, and the third stays as it was
        commit(repo, "2026-12-25", flaw("CVE-2099-10008", score=8.8, impact="partial", exploitation="poc", at="2026-12-25"))
        kev = {**net.kev(), "CVE-2099-10001": {"added": "2026-12-25", "vendor": "Cisco", "product": "Example Gateway", "title": "t"}}
        net.kev = lambda: kev
        doc, said = run_stream(net, root, entries, NEXT, NOW)
        got = {x["cves"][0]["id"]: x for x in doc["leads"]}
        assert set(got) == {"CVE-2099-10001", "CVE-2099-10008"}, got.keys()
        one, two = got["CVE-2099-10001"], got["CVE-2099-10008"]
        assert (one["returned"], one["rule"]) == ("exploited", "exploited-anywhere") and len(one["cves"]) == 1 and [e["what"] for e in one["history"]] == ["dropped", "lead"] and one["history"][0]["note"] == "needs a setting nobody uses"
        assert (two["returned"], two["rule"]) == ("public-exploit", "came-back") and doc["leads"][0] is one and "BACK with a new fact, dropped on 2026-12-24" in said and "needs a setting nobody uses" in said
        # left open: the state is an open lead, and the day after it is still the same return
        vt.close(NEXT, root, entries, say=lambda *a: None)
        rows = vh.load(root / vh.PUBLIC)
        assert [e["what"] for e in rows["CVE-2099-10001"]] == ["lead", "dropped", "returned"] and rows["CVE-2099-10001"][2]["note"] == "CISA KEV since 2026-12-25"
        third = "2026-12-26T0355Z-intel"
        doc, _ = run_stream(net, root, entries, third, NOW + timedelta(days=1))
        assert {x["cves"][0]["id"]: x["returned"] for x in doc["leads"]} == {"CVE-2099-10001": "exploited", "CVE-2099-10008": "public-exploit"} and all(x["carried_from"] == NEXT for x in doc["leads"])
        for x in doc["leads"]:
            vt.drop(third, root, x["id"], "scope", "still no", say=lambda *a: None)
        vt.close(third, root, entries, say=lambda *a: None)
        assert [e["what"] for e in vh.load(root / vh.PUBLIC)["CVE-2099-10001"]] == ["lead", "dropped", "returned", "dropped"]
        doc, _ = run_stream(net, root, entries, "2026-12-27T0355Z-intel", NOW + timedelta(days=2))
        assert not doc["leads"], "nothing new, so nothing comes back"
        # the site shows the same two rows
        import cve_history as page
        stored, ok = page.load(root / vh.PUBLIC)
        rec = page.build({"CVE-2099-10001": stored["CVE-2099-10001"]}, entries=[], first_seen={}, named=set(), carried=set(), site_url="", mask=lambda t: t)["cves"]["CVE-2099-10001"]
        text = vh.timeline("CVE-2099-10001", root, [])
        assert ok and rec["state"] == "dropped" and "Dropped since 2026-12-2" in text and "Back as a lead" in text and len(text.splitlines()) == len(rec["events"]) + 2, text


def test_a_long_pause_compares_every_drop_and_an_old_drop_comes_back_years_later():
    with stream_world() as (repo, net, root, entries):
        old = {"at": "2024-03-01T04:00Z", "run": "2024-03-01T0400Z-intel", "what": "dropped", "why": "borderline", "note": "niche", "facts": None, "name": "Box"}
        vh.write(root / vh.PUBLIC, {"CVE-2099-10009": [old], "CVE-2020-0001": [old], "CVE-2099-0001": [old]})
        doc, _ = run_stream(net, root, entries)
        got = {c["id"]: x["returned"] for x in doc["leads"] for c in x["cves"] if x["returned"]}
        assert got == {"CVE-2099-0001": "exploited"}, (got, "listed years after its drop, the one listed in 2020 was known then")


def test_a_lead_whose_entry_names_only_a_part_leaves_no_flaw_open():
    with stream_world() as (repo, net, root, entries):
        doc, _ = run_stream(net, root, entries)
        assert len(next(x for x in doc["leads"] if any(c["id"] == "CVE-2099-10001" for c in x["cves"]))["cves"]) == 3
        mine = [*entries, {"id": "2026-12-24/gateway", "run_id": RUN, "affected_products": [], "cves": [{"id": "CVE-2099-10001", "status": []}]}]
        vt.close(RUN, root, mine, say=lambda *a: None)
        rows = vh.load(root / vh.PUBLIC)
        assert [e["what"] for e in rows["CVE-2099-10001"]] == ["lead"] and [(e["what"], e["why"]) for e in rows["CVE-2099-10002"]] == [("lead", "critical"), ("dropped", "not-in-entry")]
        assert "2026-12-24/gateway" in rows["CVE-2099-10002"][1]["note"]
        mine[-1]["cves"].append({"id": "CVE-2099-10002", "status": []})  # the fire adds it before it ends
        vt.close(RUN, root, mine, say=lambda *a: None)
        assert [e["what"] for e in vh.load(root / vh.PUBLIC)["CVE-2099-10002"]] == ["lead"]


def test_a_covered_flaw_with_a_history_notes_its_exploitation():
    with stream_world() as (repo, net, root, entries):
        entries[0]["cves"][1]["status"] = ["exploited"]
        vh.write(root / vh.PUBLIC, {"CVE-2099-10007": [{"at": "2026-12-20T04:00Z", "run": "2026-12-20T0355Z-intel", "what": "lead", "why": "critical", "note": "", "facts": None}]})
        run_stream(net, root, entries)
        vt.close(RUN, root, entries, say=lambda *a: None)
        got = vh.load(root / vh.PUBLIC)["CVE-2099-10007"]
        assert [(e["what"], e["why"]) for e in got] == [("lead", "critical"), ("exploited", "kev")] and got[1]["note"] == "CISA KEV since 2026-12-23"


def test_a_state_file_that_cannot_be_read_is_never_written_over():
    with stream_world() as (repo, net, root, entries):
        path = root / "state" / "cve_stream.json"
        path.parent.mkdir(parents=True)
        path.write_text('{"version": 1, <<<<<<< HEAD', encoding="utf-8")
        doc, said = run_stream(net, root, entries)
        assert doc["leads"] and "cannot be read" in " ".join(doc["holes"]), "the fire goes on"
        heard = []
        assert vt.close(RUN, root, entries, say=heard.append) == 2 and "NOT WRITTEN" in heard[0] and path.read_text(encoding="utf-8").endswith("HEAD")
        try:
            vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, say=heard.append)
        except vh.Damaged:
            pass
        else:
            raise AssertionError("the watch went on")


def test_a_watch_hands_its_lead_to_the_next_fire_once():
    with stream_world() as (repo, net, root, entries):
        heard = []
        look = lambda now: vt.watch(root, net, NAMES, entries, vt.store_rows(entries), now, say=heard.append)  # noqa: E731
        assert look(NOW) is False and "first read belongs to a fire" in heard[-1] and not (root / "state").exists()
        doc, _ = run_stream(net, root, entries)
        for x in doc["leads"]:
            if not x["disposition"]:
                vt.drop(RUN, root, x["id"], "gate", "x", say=lambda *a: None)
        vt.close(RUN, root, entries, say=lambda *a: None)
        path, history = root / "state" / "cve_stream.json", root / vh.PUBLIC
        good, kept, net.cve_list = net.cve_list, (path.read_bytes(), history.read_bytes()), vs.CveList(root / "none", "file:///nonexistent")
        assert look(NOW - timedelta(hours=9)) is False and "nothing was written" in heard[-1] and kept == (path.read_bytes(), history.read_bytes())
        net.cve_list = good
        commit(repo, "2026-12-25", flaw("CVE-2099-10012", published="2026-12-24", at="2026-12-24"), flaw("CVE-2099-10013", vendor="Nobody", product="Thing", score=4.0))
        likely(net, "CVE-2099-10012", "CVE-2099-10013")
        assert look(NOW - timedelta(hours=8)) is True
        state = json.loads(path.read_text(encoding="utf-8"))
        lead = state["leads"][0]
        assert (lead["id"], lead["run_id"], lead["disposition"]) == ("W01", "2026-12-25T0400Z-watch", None) and state["carried_over"] == {
            "count": 1, "ids": ["CVE-2099-10012"], "since": {**state["carried_over"]["since"], "CVE-2099-10012": "2026-12-25T0400Z-watch"}}
        assert state["reads"][0] == {"at": "2026-12-25T04:00:00Z", "by": "2026-12-25T0400Z-watch", "read": 2, "met": 1, "leads": 1, "rows": 2, "due": 0} and len(state["reads"]) == 2
        assert {"CVE-2099-10012", "CVE-2099-10013"} <= set(vw.load(root / vw.FOLDER)[0]) and vh.load(history)["CVE-2099-10012"][0]["run"].endswith("-watch")
        assert look(NOW - timedelta(hours=6)) is True and sum(c["id"] == "CVE-2099-10012" for x in json.loads(path.read_text(encoding="utf-8"))["leads"] for c in x["cves"]) == 1, "a second watch adds no copy"
        doc, _ = run_stream(net, root, entries, "2026-12-25T1155Z-intel", NOW)
        assert [(x["cves"][0]["id"], x["found_at"], x["carried_from"]) for x in doc["leads"]] == [("CVE-2099-10012", "2026-12-25T04:00Z", None)], doc["leads"]
        vt.drop("2026-12-25T1155Z-intel", root, "L01", "gate", "x", say=lambda *a: None)
        vt.close("2026-12-25T1155Z-intel", root, entries, say=lambda *a: None)
        state = json.loads(path.read_text(encoding="utf-8"))
        assert state["carried_over"]["ids"] == [] and sum(c["id"] == "CVE-2099-10012" for x in state["leads"] for c in x["cves"]) == 1 and [e["what"] for e in vh.load(history)["CVE-2099-10012"]] == ["lead", "dropped"]
        assert not run_stream(net, root, entries, "2026-12-26T0355Z-intel", NOW + timedelta(days=1))[0]["leads"], "once, not twice"


def test_reads_join_without_counting_twice():
    r = {"at": "2026-12-25T04:00:00Z", "by": "x", "read": 1}
    assert vt.join_reads([r], [r, {**r, "by": "y"}]) == [{**r, "by": "y"}, r]


def test_an_advisory_goes_to_an_entry_an_update_or_waits():
    cve = lambda i, hot=None: {"id": i, "exploited": hot}  # noqa: E731
    adv = lambda i, *c, component="Gate": {"id": i, "component": component, "cves": list(c), "computed_at": "2026-12-25T04:00Z"}  # noqa: E731
    block = {"rule_advisory": {"ids": ["adv-00000001"], "component": "Gate"}, "cves": [{"id": "CVE-2099-1"}]}
    entries = [{"id": "2026-12-20/own", **block}, {"id": "2026-12-19/other", "cves": [{"id": "CVE-2099-3"}]}]
    rows = {a["id"]: a for a in vr.placed([adv("adv-00000001", cve("CVE-2099-1")), adv("adv-00000002", cve("CVE-2099-1"), cve("CVE-2099-9")), adv("adv-00000003", cve("CVE-2099-3")),
                                           adv("adv-00000004", cve("CVE-2099-4", {"by": ["kev"]})), adv("adv-00000005", cve("CVE-2099-1"), component="Else")], entries, {"adv-00000003": {"run": RUN, "at": "x", "tried": "y"}})}
    assert {i[-1]: (a["state"], a["entry"]) for i, a in rows.items()} == {"1": ("written", "2026-12-20/own"), "2": ("changed", "2026-12-20/own"), "3": ("waiting", None), "4": ("new", None), "5": ("new", None)}
    assert next(iter(rows)) == "adv-00000004" and rows["adv-00000003"]["held_by"] == {} and rows["adv-00000003"]["references"] == ["2026-12-19/other"] and rows["adv-00000003"]["wait"]["tried"] == "y"


def test_an_advisory_never_goes_to_another_products_entry():
    # a PAN-OS advisory was sent to the entry on printers with the same PHP flaw, because that entry was newer
    ids = {"Example Networks GateOS": "product:gateos", "Example Networks GateOS 11.1": "product:gateos"}.get
    adv = {"id": "adv-00000001", "component": "Firewalls", "product_id": "product:gateos", "priority": "high", "computed_at": "x", "cves": [{"id": "CVE-2099-1001", "exploited": None}]}
    entry = lambda i, product, *cves, body="", **k: {"id": i, "affected_products": [product], "cves": [{"id": c} for c in cves], "body": body, **k}  # noqa: E731
    printer, gate, gate2 = entry("2026-11-02/printer", "Printer", "CVE-2099-1001"), entry("2026-10-22/gate", "Example Networks GateOS", "CVE-2099-1001"), entry("2026-10-25/gate", "Example Networks GateOS 11.1", "CVE-2099-1001")
    text = entry("2026-12-01/gate-text", "Example Networks GateOS", body="Chained with CVE-2099-1001.")
    place = lambda *e, **a: vr.placed([{**adv, **a}], list(e), {}, ids)[0]  # noqa: E731
    for entries, held, others in (((printer, gate), gate, [printer]), ((gate, printer), gate, [printer]), ((printer, gate, gate2), gate2, [gate, printer]),  # its own product, then the newest
                                  ((printer, gate, text), gate, [printer]), ((printer, text), text, [printer])):  # in `cves[]` before a mention, a mention of the product before another product
        got = place(*entries)
        assert got["held_by"] == {"CVE-2099-1001": held["id"]} and got["references"] == [e["id"] for e in others] and (got["state"], got["entry"]) == ("new", None), got
    got = place(printer, entry("2026-12-02/printer-text", "Printer", body="CVE-2099-1001"))
    assert got["held_by"] == {} and got["references"] == [printer["id"]] and got["state"] == "new", "nobody is about the product: a new entry that links the others"
    assert place(entry("2026-12-02/a", "Printer", body="CVE-2099-1001"), entry("2026-12-03/b", "Printer", body="CVE-2099-1001"))["references"] == ["2026-12-03/b"]
    block = {"rule_advisory": {"ids": ["adv-0000beef"], "component": "Old name", "product_id": "product:gateos"}}
    assert place(printer, entry("2026-10-01/by-block", "Appliance", "CVE-2099-1001", **block))["held_by"] == {"CVE-2099-1001": "2026-10-01/by-block"}
    assert place(printer, product_id=None)["held_by"] == {} and place(printer, product_id=None, component="PRINTER")["held_by"] == {"CVE-2099-1001": printer["id"]}, "without an id the name decides"
    assert place()["references"] == [] and vuln.product_ids()("Palo Alto Networks PAN-OS") == "product:palo-alto-networks-pan-os"


def test_advisories_of_an_emptied_profile_are_not_current():
    before = vuln.OUT, vuln.STATE
    none, some = SimpleNamespace(components=[]), SimpleNamespace(components=[{"name": "Example Gateway"}])
    with tempfile.TemporaryDirectory() as d:
        vuln.OUT, vuln.STATE = Path(d), Path(d) / "state" / "vuln"
        try:
            vuln.STATE.mkdir(parents=True)
            state, work = vuln.STATE / "advisories.json", Path(d) / "work" / RUN / "advisories.json"
            assert vuln.left_over(none) == ""
            rows = json.loads((DATA / "advisories.json").read_text(encoding="utf-8"))
            rows[1]["component"] = "Gone Server"
            state.write_text(json.dumps(rows), encoding="utf-8")
            said: list = []
            assert vuln.advisories_command(RUN, [], said.append, none) == 0 and not work.exists()
            assert said[-1] == "no advisories" and "2 advisories of products the profile no longer names" in said[0] and "not current" in said[0] and "git rm -r state/vuln" in said[0], said
            said.clear()
            assert vuln.advisories_command(RUN, [], said.append, some) == 0 and "Gone Server" in said[0] and "git rm" not in said[0]
            assert [a["component"] for a in json.loads(work.read_text(encoding="utf-8"))["advisories"]] == ["Example Gateway"]
            with contextlib.redirect_stdout(io.StringIO()) as out:
                vuln.link_advisories([], some)
                assert [a["component"] for a in json.loads(state.read_text(encoding="utf-8"))] == ["Example Gateway"]
                vuln.link_advisories([], none)
            assert json.loads(state.read_text(encoding="utf-8")) == [] and out.getvalue().count("Taken out") == 2, "the site reads this file"
            state.write_text("{", encoding="utf-8")
            said.clear()
            assert vuln.advisories_command(RUN, [], said.append, none) == 0 and "damaged" in said[0] and said[-1] == "no advisories"
        finally:
            vuln.OUT, vuln.STATE = before


def test_the_stream_names_an_entry_whose_kev_listing_is_gone():
    # an entry called two flaws KEV-listed, and three weeks later the catalogue held neither
    with stream_world() as (_, net, root, entries):
        entries += [{"id": "2026-12-05/idm", "run_id": "r0", "affected_products": [], "cves": [{"id": "CVE-2099-8001", "status": ["exploited", "cisa-kev"]}, {"id": "CVE-2099-0001", "status": ["cisa-kev"]}, {"id": "CVE-2099-8002", "status": ["exploited"]}]}]
        doc, said = run_stream(net, root, entries)
        line = f"check: 2026-12-05/idm says CISA KEV lists CVE-2099-8001, and the catalogue read at {doc['computed_at']} does not"
        assert line in said and line in doc["said_in_fields"]
        vt.close(RUN, root, entries, say=lambda *a: None)
        assert "check:" not in (root / "state" / "cve_stream.json").read_text(encoding="utf-8"), "a line for the fire, not for the public page"

        def dead():
            raise vs.SourceError("no answer")
        net.kev = dead
        assert "check:" not in run_stream(net, root, entries, again=True)[1], "an unread catalogue says nothing"


def test_the_advisory_commands_write_the_file_of_the_fire():
    with tempfile.TemporaryDirectory() as d:
        before, vuln.OUT, vuln.STATE = (vuln.OUT, vuln.STATE), Path(d), Path(d) / "state" / "vuln"
        said = []
        try:
            assert vuln.advisories_command(RUN, [], said.append) == 0 and said == ["no advisories"] and not list(Path(d).iterdir())
            vuln.STATE.mkdir(parents=True)
            shutil.copy(DATA / "advisories.json", vuln.STATE / "advisories.json")
            assert vuln.advisories_command(RUN, [], said.append) == 0
            work = Path(d) / "work" / RUN / "advisories.json"
            assert [a["state"] for a in json.loads(work.read_text(encoding="utf-8"))["advisories"]] == ["new", "waiting"] and said[1].startswith("adv-1a2b3c4d  new  Example Gateway 9.0.5 -> 9.0.7: CVE-2099-10001")
            assert vuln.advisory_wait(RUN, "adv-1a2b3c4d", "the vendor's page asks for a login", NOW, said.append) == 0 and vuln.advisory_wait(RUN, "adv-ffffffff", "x", NOW, said.append) == 2 and vuln.advisory_wait(RUN, "adv-1a2b3c4d", " ", NOW, said.append) == 2
            assert json.loads(work.read_text(encoding="utf-8"))["advisories"][0]["state"] == "waiting" and json.loads((vuln.STATE / "advisories.json").read_text(encoding="utf-8"))[0]["wait"]["run"] == RUN
            vuln.link_advisories([{"id": "2026-12-25/text", "cves": [], "rule_advisory": {"ids": ["adv-1a2b3c4d"], "component": "Example Gateway"}}])
            one = json.loads((vuln.STATE / "advisories.json").read_text(encoding="utf-8"))[0]
            assert one["entry"] == "2026-12-25/text" and one["wait"] is None
        finally:
            vuln.OUT, vuln.STATE = before


def test_a_damaged_advisory_file_never_reads_as_none():
    before = vuln.OUT, vuln.STATE, vuln.load_estate
    with tempfile.TemporaryDirectory() as d:
        vuln.OUT, vuln.STATE = Path(d), Path(d) / "state" / "vuln"
        try:
            vuln.STATE.mkdir(parents=True)
            vuln.load_estate = lambda: SimpleNamespace(components=[{"name": "Example Gateway"}])
            state, work = vuln.STATE / "advisories.json", Path(d) / "work" / RUN / "advisories.json"
            said: list = []
            for text in ("{", "{}", "null", '["x"]', '[{"id": "adv-1a2b3c4d"}]', '[{"id": "adv-1a2b3c4d", "computed_at": 5, "cves": []}]'):
                state.write_text(text, encoding="utf-8")
                for call in (lambda: vuln.advisories_command(RUN, [], said.append), lambda: vuln.advisory_wait(RUN, "adv-1a2b3c4d", "x", NOW, said.append), lambda: vuln.link_advisories([])):
                    try:
                        call()
                    except vuln.LayerError as exc:
                        assert "damaged" in str(exc) and "not the same as none" in str(exc)
                    else:
                        raise AssertionError(f"{text} was read as no advisories")
                assert not said and not work.exists() and state.read_text(encoding="utf-8") == text
                err = io.StringIO()
                with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                    assert vuln.main(["advisories", RUN]) == 2
                assert "damaged" in err.getvalue() and "Traceback" not in err.getvalue()
            shutil.copy(DATA / "advisories.json", state)
            assert vuln.advisories_command(RUN, [], said.append) == 0
            for text in ("{", "[]", '{"advisories": 1}', '{"advisories": ["x"]}'):
                work.write_text(text, encoding="utf-8")
                try:
                    vuln.advisory_wait(RUN, "adv-1a2b3c4d", "asks for a login", NOW, said.append)
                except vuln.LayerError as exc:
                    assert "damaged" in str(exc)
                else:
                    raise AssertionError(text)
        finally:
            vuln.OUT, vuln.STATE, vuln.load_estate = before


def test_a_malformed_lead_file_is_an_error_in_words():
    with stream_world() as (_, net, root, entries):
        path, said = vt.path_of(root, RUN), []
        path.parent.mkdir(parents=True, exist_ok=True)
        good, _ = run_stream(net, root, entries)
        assert vh.fire_leads(path) and vh.fire_leads(root / "nothing.json") is None
        for text in ("{", "[]", "null", '{"leads": []}', json.dumps({**good, "leads": ["x"]}), json.dumps({**good, "leads": [{"id": "L01"}]}), json.dumps({**good, "carried_over": []}),
                     json.dumps({**good, "leads": [{**good["leads"][0], "cves": []}]})):
            path.write_text(text, encoding="utf-8")
            for call in (lambda: vt.drop(RUN, root, "L01", "gate", "x", say=said.append), lambda: vt.close(RUN, root, entries, say=said.append), lambda: vh.of_run(RUN, root, {}, "2026-12-26T05:00Z")):
                try:
                    call()
                except vh.Damaged as exc:
                    assert "stream" in str(exc)
                else:
                    raise AssertionError(text)
            assert not said and path.read_text(encoding="utf-8") == text
            heard: list = []
            assert vt.review("2026-12-01", root, say=heard.append) == 0 and "its file cannot be read" in " ".join(heard)
            doc, out = run_stream(net, root, entries)  # the fire goes on, says what is lost and keeps the damaged file
            assert doc["leads"] and "dispositions are gone" in out and (path.parent / "cve-stream.damaged.json").read_text(encoding="utf-8") == text


def test_one_bound_holds_for_all_reads_of_a_stream_call():
    assert vt.TOTAL_MAX + 60 < 600, "the Bash tool ends a call after 600 seconds"
    with vt.at_most(5, time.monotonic() + 100):
        pass
    try:
        with vt.at_most(90, time.monotonic() + 0.5):
            raise AssertionError("no time was left")
    except vt.Overdue as exc:
        assert str(vt.TOTAL_MAX) in str(exc)
    with stream_world() as (_, net, root, entries):
        doc, said = run_stream(net, root, entries, end=time.monotonic())
        assert doc["status"] == "source-unread" and not doc["leads"] and said.count("no time left") >= 3 and doc["cursor"].get("commit") is None
        doc, _ = run_stream(net, root, entries, again=True, end=time.monotonic() + 60)
        assert doc["status"] == "ok" and doc["leads"], "the next call goes on from the last good read"
    text = io.StringIO()
    with contextlib.redirect_stdout(text), contextlib.suppress(SystemExit):
        vuln.main(["stream", "--help"])
    assert f"{vt.TOTAL_MAX} seconds" in " ".join(text.getvalue().split())


def test_the_state_file_keeps_the_kev_dates_of_the_cves_on_file():
    # 91 CVEs of the catalogue read "Exploited: Not reported" on the site, because only entries said who exploits what
    with stream_world() as (_, net, root, entries):
        quiet, path = (lambda *a: None), root / "state" / "cve_stream.json"
        block = lambda: json.loads(path.read_text(encoding="utf-8")).get("kev")  # noqa: E731
        rows = lambda *ids: {c: {"added": "2021-11-03", "vendor": "Example", "product": "Box", "title": "Listed"} for c in ids}  # noqa: E731
        entries += [{"id": "2026-12-01/text", "run_id": "r0", "affected_products": [], "cves": [], "body": "The actor also used CVE-2098-20000."}]
        vh.write(root / vh.PUBLIC, {"CVE-2097-1001": [{"at": "2026-10-19T02:56Z", "run": "2026-10-19T0256Z-intel", "what": "dropped", "why": "borderline", "note": "", "facts": None}]})
        had = net.kev()
        net.kev = lambda: {**had, **rows("CVE-2098-20000", "CVE-2098-10003", "CVE-2097-1001", "CVE-2096-9999", "CVE-2099-10006")}
        run_stream(net, root, entries)
        entries += [{"id": "2026-12-24/new", "run_id": RUN, "affected_products": [], "cves": [{"id": "CVE-2098-10003", "status": []}]}]  # written after the read
        vt.close(RUN, root, entries, say=quiet)
        first = block()
        named = {"CVE-2097-1001", "CVE-2098-10003", "CVE-2098-20000", "CVE-2099-10006"}
        assert named <= set(first["listed"]) and "CVE-2096-9999" not in first["listed"] and first["listed"]["CVE-2098-20000"] == "2021-11-03", first
        assert list(first["listed"]) == sorted(first["listed"], key=vh._number) and first["read_at"] == "2026-12-24T12:00:00Z", first
        text = path.read_text(encoding="utf-8")
        vt.close(RUN, root, entries, say=quiet)
        assert block() == first and path.read_text(encoding="utf-8") == text, "the same call writes the same file"

        def dead():
            raise vs.SourceError("no answer")
        net.kev = dead  # a fire and a watch without the catalogue keep the block and its date
        run_stream(net, root, entries, NEXT, NOW)
        vt.close(NEXT, root, entries, say=quiet)
        assert block() == first
        vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, say=quiet)
        assert block() == first
        net.kev = lambda: {**had, **rows("CVE-2098-20000")}
        vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(hours=2), say=quiet)
        now = block()
        assert now["read_at"] > first["read_at"] and "CVE-2097-1001" not in now["listed"] and "CVE-2098-20000" in now["listed"], "a full read replaces the block"
        assert vt.remember_kev(root, first, entries) and block()["read_at"] == now["read_at"], "an older read never moves the date back"
        for bad in (None, {}, {"read_at": "x"}, {"read_at": "2027-01-01T00:00:00Z", "listed": []}):
            assert vt.remember_kev(root, bad, entries) is None


def test_an_entry_dropped_after_the_close_gives_its_lead_back():
    # Phase 5.7 drops a new entry: `stream-drop` with the reason, then `stream-close`. Nobody edits a state file by hand
    with stream_world() as (_, net, root, entries):
        quiet = lambda *a: None  # noqa: E731
        doc, _ = run_stream(net, root, entries)
        lead = next(x for x in doc["leads"] if any(c["id"] == "CVE-2099-0001" for c in x["cves"]))
        for x in doc["leads"]:
            if x is not lead and not x["disposition"]:
                vt.drop(RUN, root, x["id"], "gate", "x", say=quiet)
        gone = {"id": "2026-12-24/catdv", "run_id": RUN, "affected_products": [], "cves": [{"id": "CVE-2099-0001", "status": []}]}
        assert vt.close(RUN, root, [*entries, gone], say=quiet) == 0
        files = [root / "state" / "cve_stream.json", root / vh.PUBLIC, vt.path_of(root, RUN)]
        assert "2026-12-24/catdv" in "".join(f.read_text(encoding="utf-8") for f in files)
        assert vt.drop(RUN, root, lead["id"], "gate", "the verifier found no source for it", say=quiet) == 0 and vt.close(RUN, root, entries, say=quiet) == 0
        assert "2026-12-24/catdv" not in "".join(f.read_text(encoding="utf-8") for f in files)
        event = vh.last(vh.load(files[1])["CVE-2099-0001"])
        assert (event["what"], event["why"], event["note"]) == ("dropped", "gate", "the verifier found no source for it")


def test_the_block_of_a_rule_made_entry_is_checked():
    import content_model as cm
    good = {"ids": ["adv-1a2b3c4d"], "component": "Example Gateway", "product_id": None, "rule": "advisory: exposed + cvss > 9", "computed_at": "2026-12-26T03:57Z"}
    assert cm.ENTRY_DEFAULTS["rule_advisory"] is None and not cm.rule_advisory_problems(good, "vulnerability")
    for bad, kind in ((good, "threat"), ({**good, "ids": []}, "vulnerability"), ({**good, "ids": ["x"]}, "vulnerability"), ({**good, "more": 1}, "vulnerability"), ({k: v for k, v in good.items() if k != "rule"}, "vulnerability"),
                      ({**good, "computed_at": "yesterday"}, "vulnerability"), ([], "vulnerability")):
        assert cm.rule_advisory_problems(bad, kind), (bad, kind)


def test_one_cve_is_told_from_the_real_state_files():
    import content_model as cm
    import cve_history as page
    entries = cm.collect_entries()
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        vh.write(root / vh.PUBLIC, {"CVE-2099-1001": [{"at": "2026-10-19T02:56Z", "run": "2026-10-19T0256Z-intel", "what": "dropped", "why": "borderline", "note": "niche", "facts": None, "name": "Box"}]})
        some = next((c["id"] for e in reversed(entries) for c in e.get("cves") or []), None)  # a new instance has no entry yet
        assert some is None or f"{page.STATE_WORDS['entry']} since" in vh.timeline(some, root, entries)
        assert vh.timeline("CVE-2099-1001", root, entries).startswith(f"CVE-2099-1001  Box: Dropped since 2026-10-19, {page.WHY_WORDS['borderline']}")
        assert "no all-clear" in vh.timeline("CVE-2099-1002", root, entries)
        given = next(((c["id"], u) for e in entries for u in e.get("updates") or [] if "cves" in (u.get("fields") or []) for c in e.get("cves") or []
                      if (json.loads((vuln.ROOT / "state" / "cves_seen.json").read_text(encoding="utf-8")) and c.get("first_seen") == str(u["at"])[:10])), None)
        assert given is None or page.WHAT_WORDS["added"] in vh.timeline(given[0], root, entries)


# --- an open end, a platform, a branch in the name, the record's own words ----

def said_by(cve: str, version: str, r: dict, row: int = 0) -> tuple:
    """The answer of one row of a real record under a rule, before anything that depends on the author."""
    return ve._by_version(RECORDS[cve]["affected"][row], version, r)


def test_an_open_range_holds_only_its_own_branch_when_the_record_names_a_higher_one():
    """F5 writes a row for each branch, and "13.1.0 to *" says that 13.1 gets no fix. CVE-2025-35995 calls 17.5 unaffected in the same row."""
    big = lambda cve, v, **k: ve.compute(stored(cve, "f5-big-ip"), component("f5-big-ip", v), {**TABLE["f5-big-ip"], **k}, TODAY)  # noqa: E731
    assert big("CVE-2025-35995", "17.5.1.3")[:2] == ("cannot-tell", "open-elsewhere"), "the record contradicts itself only for a reader who takes * for every later version"
    assert big("CVE-2023-22281", "17.5.1.3")[:2] == ("cannot-tell", "branch-not-listed") and "13.1.0 to before *" in big("CVE-2023-22281", "17.5.1.3")[2]
    assert big("CVE-2023-28406", "17.1.1")[:2] == ("cannot-tell", "open-elsewhere")
    for cve, own in (("CVE-2023-22281", "13.1.5"), ("CVE-2023-28406", "13.1.5"), ("CVE-2023-28406", "17.0.0.2")):
        assert big(cve, own)[:2] == ("affected", "open-range"), (cve, own, "its own branch stays affected")
    assert big("CVE-2023-22281", "17.0.0")[:2] == ("affected", "in-range")
    # two open ranges with a hotfix each: the hotfix of our own branch, not of the older one
    assert "16.1.5.2" in big("CVE-2025-24312", "16.1.5")[2] and "15.1.10.6" in big("CVE-2025-24312", "15.1.10")[2]
    two = [{"status": "affected", "version": b, "lessThan": "*", "changes": [{"at": f"{h}-EHF", "status": "unaffected"}]} for b, h in (("15.1.0", "15.1.9.1"), ("16.1.0", "16.1.5.1"))]
    assert answer(fact(*two), "16.1.5")[3] == answer(fact(*two[::-1]), "16.1.5")[3] == "hotfix 16.1.5.1-EHF"
    # Whatever the rule may be allowed to clear, a range that is set aside never opens the way to an all-clear.
    trusted = {"tested": "2026-12-25", "assigners": ["f5"], "default_affected": "ok"}
    for cve in ("CVE-2025-35995", "CVE-2023-22281", "CVE-2023-28406", "CVE-2025-24312", "CVE-2026-41225"):
        for branch in ("13.1", "14.1", "15.1", "16.1", "17.0", "17.1", "17.5", "18.0", "21.0", "21.1"):
            for last in ("0", "1.99", "9.9"):
                assert big(cve, f"{branch}.{last}", **trusted)[0] not in ve.CLEARED, (cve, branch, last)


def test_an_open_range_of_other_vendors_keeps_its_meaning():
    two, three = rule(branch="2"), rule(branch="1")
    # WatchGuard: 11.0 without an end, 12.0 to 12.12.1, 2025.1 to 2026.2.1
    assert said_by("CVE-2026-13050", "11.8.4", two)[:2] == ("affected", "open-range") and said_by("CVE-2026-13050", "12.5.3", two)[0] == "affected"
    assert said_by("CVE-2026-13050", "12.13.0", two)[0] == "cannot-tell", "it lies after the fix, only the open 11.8 made it affected"
    # Vaadin: "15.0.0 to *" and the single version 19.0.0. A single version ends nothing: 17 is affected and 20 stays so
    for v in ("17.0.0", "20.0.0"):
        assert said_by("CVE-2021-31406", v, three)[:2] == ("affected", "open-range"), v
    # ISPConfig: 3.2.0 and 3.3.0, both through *. The last open range reaches on
    assert said_by("CVE-2026-61518", "3.3.4", two)[0] == said_by("CVE-2026-61518", "3.4.0", two)[0] == said_by("CVE-2026-61518", "3.2.9", two)[0] == "affected"
    # Red Hat's ModemManager: one open range alone means every later version
    assert said_by("CVE-2026-95622", "1.26.0", two)[:2] == said_by("CVE-2026-95622", "2.0", two)[:2] == ("affected", "open-range")
    assert said_by("CVE-2026-89208", "2.5", two)[0] == "cannot-tell", "Siemens writes V2.3, which the scheme cannot read"
    # Fortinet ends a branch with 7.4.*, which is no open range
    assert ve.compute(stored("CVE-2026-142391", "fortinet-fortios"), component("fortinet-fortios", "7.4.12"), TABLE["fortinet-fortios"], TODAY)[:2] == ("affected", "no-fix-in-branch")
    good = {"status": "unaffected", "version": "3.0", "lessThan": "*"}
    assert answer(fact(("1.0", "*"), good), "2.5")[:2] == ("affected", "open-range"), "the next branch it names is unaffected: the range reaches to there"
    assert answer(fact(("1.0", "*"), good), "3.0.4")[:2] == ("cannot-tell", "open-elsewhere") and answer(fact(("0", "*"), good), "3.0.4")[0] == "affected"
    assert answer(fact(("1", "*"), ("1.4.0", "1.4.5")), "1.6.0")[0] == "affected", "\"1 to *\" names no branch of two numbers"
    assert answer(fact(("1.0", "*"), ("2.0", "2.4")), "2.5", three)[:2] == ("cannot-tell", "ranges-overlap"), "at the fix of our branch the open range still keeps it a question"


def test_the_open_range_rule_changes_no_other_products_answer():
    """Every product of the table but BIG-IP, over every stored record and the versions next to its bounds."""
    asked, seen = 0, set()
    for cve in RECORDS:
        for key, r in TABLE.items():
            f = stored(cve, key)
            if key == "f5-big-ip" or not f or f["match"] != "name" or r["scheme"] in ("rpm", "list", "words"):
                continue
            seen.add(r["vendor"])
            bounds = {str(e.get(k)) for row in f["affected"] for e in row.get("versions") or [] for k in ("version", "lessThan", "lessThanOrEqual") if e.get(k)}
            for v in sorted({n for b in bounds if ve.parse(r["scheme"], b) for n in vuln._near(b)}):
                asked, now = asked + 1, ve.compute(f, component(key, v), r, TODAY)
                keep, ve._only_its_branch = ve._only_its_branch, lambda *_: False
                try:
                    assert ve.compute(f, component(key, v), r, TODAY) == now, (cve, key, v, now)
                finally:
                    ve._only_its_branch = keep
    assert asked > 500 and len(seen) >= 8, (asked, seen)


def test_a_platform_counts_with_the_vendors_longer_name_and_no_other_edition_does():
    key = "microsoft-windows-11-24h2"
    f = stored("CVE-2026-70354", key)  # it names only "… for x64-based Systems" and "… for ARM64-based Systems"
    assert f and f["match"] == "part" and ve.compute(f, component(key, "10.0.26100.1"), TABLE[key], TODAY)[:2] == ("cannot-tell", "bundled-part")
    on = lambda key, platform: ve.matches({"affected": [{"vendor": "Microsoft", "product": "Microsoft .NET Framework 4.8", "platforms": [platform]}]}, TABLE[key])  # noqa: E731
    for platform in ("Windows 11 version 24H2", "Windows 11 Version 24H2 for x64-based Systems", "Windows 11 Version 24H2 for ARM64-based Systems"):
        assert on(key, platform)[0] == "part", platform
    for platform in ("Windows 11 Version 25H2 for x64-based Systems", "Windows 11 Version 24H2 Preview", "Windows 11", "Windows 10 Version 22H2 for x64-based Systems", "Windows 11 HLK 24H2", "Windows Server 2025"):
        assert on(key, platform) is None, platform
    for key, yes, no in (("microsoft-windows-server-2022", ("Windows Server 2022", "Windows Server 2022 (Server Core installation)"),
                          ("Windows Server 2022, 23H2 Edition (Server Core installation)", "Windows Server 2022 Datacenter: Azure Edition", "Windows Server 2025", "Windows Server 2019")),
                         ("microsoft-windows-server-2019", ("Windows Server 2019 (Server Core installation)",), ("Windows Server 2016", "Windows Server 2012 R2", "Windows Server 2019 R2"))):
        assert all(on(key, p)[0] == "part" for p in yes) and not any(on(key, p) for p in no), key


def test_a_record_that_names_only_another_branch_is_a_question():
    key = "red-hat-build-of-keycloak-26-4"
    f = stored("CVE-2026-97846", key)  # it names only 26.6.8
    assert f and f["match"] == "branch" and "26.6.8" in ve.compute(f, component(key, "26.4.16"), TABLE[key], TODAY)[2]
    assert ve.compute(f, component(key, "26.4.16"), TABLE[key], TODAY)[:2] == ("cannot-tell", "branch-not-listed")
    names = lambda *n, key=key: (ve.matches({"affected": [{"vendor": "Red Hat", "product": p, "versions": []} for p in n]}, TABLE[key]) or [None])[0]  # noqa: E731
    assert names("Red Hat build of Keycloak 26.4.17") == names("Red Hat build of Keycloak 26.6", "Red Hat build of Keycloak 26.4") == "name"
    assert names("Red Hat build of Keycloak 26.2") == names("Red Hat build of Keycloak 24") == "branch"
    assert names("Red Hat Single Sign-On 7") is None and names("Red Hat Enterprise Linux 8", key=RHEL) is None, "a whole number in our own name is another product"


def test_csaf_has_no_word_for_cannot_tell():
    assert "under_investigation" not in ve.VEX.values(), "it would promise an investigation that nobody runs"
    ask = lambda v: ve.evaluate(fact(("7.4.0", "7.4.5")), component(version=v), rule(), TODAY)  # noqa: E731
    assert ask("7.6.1")["answer"] == "cannot-tell" and ask("7.6.1")["vex_status"] is None and ask("7.4.1")["vex_status"] == "known_affected"


def test_the_words_of_a_record_are_kept_as_one_plain_line():
    text = RECORDS["CVE-2026-126253"]["solutions"]
    assert text.split(" / ")[2] == "Upgrade to FortiOS version 7.4.13 or above", text
    raw = raw_record("CVE-2099-10001")
    raw["containers"]["cna"].update(solutions=[{"lang": "de", "value": "Auf 7.4.13 heben"}, {"lang": "en", "value": "Upgrade\u202e to <b>7.4.13</b>\\n\n  if a < b\x1b[2J"}],
                                    workarounds=[{"lang": "en", "value": " None. "}], configurations=[{"lang": "en", "value": "x " * 2000}])
    got = vs.trim(raw)
    assert got["solutions"] == "Upgrade to 7.4.13 / if a < b [2J" and "workarounds" not in got and len(got["configurations"]) == vs.TEXT_MAX and got["configurations"].endswith("…"), got
    for nothing in ("none", "N/A", "n/a.", "-", "", "null", "Not available", None, 7):
        assert vs.said([{"lang": "en", "value": nothing}]) == "", nothing
    assert vs.said("text") == vs.said(None) == vs.said([None]) == "" and vs.said([{"value": "No fix is planned"}]) == "No fix is planned"
    assert vs.said([{"lang": "de", "value": "Auf 7.4.13 heben"}]) == "Auf 7.4.13 heben", "another language is better than nothing"


def test_the_words_of_a_record_reach_the_advisory_and_explain():
    """CVE-2026-126253: the ranges end with "through 7.4.12", and only `solutions` names 7.4.13."""
    key = "fortinet-fortios"
    e = estate({**PRODUCT, "name": "FortiGate", "product": key, "versions": ["7.4.12"]}, table={key: {**{k: [] for k in vuln.TABLE_LISTS}, **TABLE[key]}})
    note = "Limit access / to the management interface"
    f = {**stored("CVE-2026-126253", key), "product": key, "kev": "2026-12-20", "workarounds": note, "configurations": "Only with SSL-VPN"}
    twin = {**f, "cve": "CVE-2099-10002"}
    bare = {**{k: v for k, v in f.items() if k not in vs.TEXT_FIELDS}, "cve": "CVE-2099-10003"}
    with tempfile.TemporaryDirectory() as d:
        state = _state(e, [f, twin, bare])
        state.dir = Path(d)
        (a,) = vuln.advise(e, state, NOW, {})
    by = {c: [s for s in a["sentences"] if s.startswith(c)] for c in ("CVE-2026-126253", "CVE-2099-10002", "CVE-2099-10003")}
    assert not any("names no fixed version" in s for s in by["CVE-2026-126253"] + by["CVE-2099-10002"]) and any("names no fixed version" in s for s in by["CVE-2099-10003"]), a["sentences"]
    quotes = [s for s in a["sentences"] if "in its own words" in s]
    assert len(quotes) == 2 and "7.4.13 or above" in quotes[0] and 'the CVE record says under "solutions", in its own words: "' in quotes[0] and note in quotes[1], quotes
    assert all(s.startswith("CVE-2026-126253, CVE-2099-10002: ") or s.startswith("CVE-2099-10002, CVE-2026-126253: ") for s in quotes), "one sentence for the same text"
    assert next(c for c in a["cves"] if c["id"] == "CVE-2026-126253")["solutions"] == f["solutions"] and "solutions" not in next(c for c in a["cves"] if c["id"] == "CVE-2099-10003")
    why = vuln.explain(e, state, NOW, {}, "CVE-2026-126253")
    assert 'The record, in its own words under "solutions": "Upgrade to FortiOS version 8.0.2' in why and 'under "configurations": "Only with SSL-VPN"' in why, why


def test_an_update_without_a_fix_says_when_the_record_has_a_text_on_it():
    e = estate({**PRODUCT, "versions": ["7.4.5"]})
    f = {**fact(("7.4.0", "7.4.*"), kev="2026-12-20"), "product": "example-product", "published": "2026-12-10", "updated": "2026-12-10"}
    told = {**f, "cve": "CVE-2099-10002", "solutions": "Move to 7.6.1"}
    text = vuln.show(e, _state(e, [f, told]), NOW, {})
    assert "Gateway 7.4.5 -> no fix in the version ranges" in text and "1 with a text on the fix in the record" in text and "Move to 7.6.1" not in text, text
    said = vr._sentences({"cve": f["cve"], "reason": "no-fix-in-branch"}, {"fixed": None, "exploited": None, "entry": None, "solutions": "x"}, "7.4.5", PRODUCT, "Product")
    assert said[1] == "CVE-2099-10001: the version ranges of the record end without a fix for the branch of 7.4.5. What it says about the fix is quoted below.", said
    assert "no fix named" in vuln.show(e, _state(e, [f]), NOW, {})


def test_a_long_text_is_quoted_by_the_lines_of_our_branch():
    table = "VERSION MINOR SUGGESTED / " + " / ".join(f"PAN-OS {b} {b}.0 through {b}.9 Upgrade to {b}.10 or later. {'x' * 60}" for b in ("12.2", "12.1", "11.2", "11.1", "10.2", "111.1"))
    got = vr.quoted(table, "11.1.13-h5", 2)
    assert got.startswith("… PAN-OS 11.1 ") and got.count("PAN-OS") == 1 and got.endswith("…") and len(got) <= vr.QUOTE_MAX, got
    assert vr.quoted(table, "9.0.1", 2).startswith("VERSION") and len(vr.quoted(table, "9.0.1", 2)) <= vr.QUOTE_MAX
    assert vr.quoted('say "yes"', "1.0", 2) == "say 'yes'"


def test_the_words_of_an_open_source_record_do_not_count_for_the_product_that_ships_it():
    """A row that only the vendor's list gives: the CVE record speaks about the part."""
    with fetching(pan_answer):
        rows, _ = vv.read_paloalto("PAN-OS", {"CVE-2026-0322"}, {}, "2026-09-26")
    f = {**fact(match="vendor-list"), "cve": "CVE-2026-109618", "product": PANOS, "solutions": "Upgrade to PHP 8.5.1"}
    rows["CVE-2026-109618"]["texts"] = {"workarounds": "Restrict the interface"}
    vv.fold_in(f, "paloalto", rows["CVE-2026-109618"], "2026-12-25")
    assert "solutions" not in f and f["workarounds"] == "Restrict the interface"
    assert vr.own_words([("the vendor's advisory", {"id": f["cve"], **f})], "11.1.13", 2) == ['CVE-2026-109618: the vendor\'s advisory says under "workarounds", in its own words: "Restrict the interface"']


def test_explain_gives_the_true_reason_for_a_flaw_without_a_row():
    rows = {k: {**{x: [] for x in vuln.TABLE_LISTS}, **TABLE[k]} for k in (RHEL,)}
    linux = {**PRODUCT, "name": "Servers", "product": RHEL, "versions": ["9.8"], "patched_through": "2026-12-10"}
    said = vv.parse_oval(bz2.compress(OVAL))["rows"]
    of = lambda s: next(c for c, r in sorted(said.items()) if r["state"] == s)  # noqa: E731
    ask = lambda e, cve, product="": vuln.explain(e, SimpleNamespace(facts={}, answers={}, names={}, cursor={"rules": e.fingerprints(), "from": {k: vuln.ALL for k in e.rules}}), NOW, {}, cve, product)  # noqa: E731
    e, before = estate(linux, table=rows), vuln.CACHE
    with tempfile.TemporaryDirectory() as d:
        vuln.CACHE = Path(d)
        try:
            assert "cannot tell why. Red Hat's file" in ask(e, "CVE-2026-97229"), "without a copy of the file nothing is guessed"
            stamp = datetime.fromisoformat(vv.parse_oval(bz2.compress(OVAL))["stamp"]).replace(tzinfo=timezone.utc)
            with fetching(lambda url, h: (200, {}, bz2.compress(OVAL))):
                vv.read_oval("RHEL9/rhel-9", Path(d) / "vendor", stamp)
            fixed = ask(e, "CVE-2026-97229")
            assert "RHSA-2026:96120 of 2026-11-09" in fixed and "before the last full update of 2026-12-10" in fixed and "Either its record" not in fixed, fixed
            assert "calls its packages unaffected" in ask(e, of("not-affected")) and "ties this flaw to it" in ask(e, "CVE-2099-4444")
            waits = ask(e, of("investigating"))
            assert '"Under investigation"' in waits and "rated moderate by Red Hat" in waits, waits
            assert "By Red Hat's file" in ask(e, of("open")) and "a row is due" in ask(e, of("open")), "important and open: the update would have kept it"
            assert "states no `patched_through`" in ask(estate({**linux, "patched_through": ""}, table=rows), "CVE-2026-97229")
            for text in (fixed, waits, ask(e, of("not-affected"))):
                assert "no all-clear" in text and "CVERecord?id=CVE" in text
        finally:
            vuln.CACHE = before
    both = estate(PRODUCT, {**PRODUCT, "name": "Browser", "versions": ["automatic"], "product": "example-linux"})
    text = ask(both, "CVE-2099-4444")
    assert "cannot tell why" in text and "Gateway, Browser (updates itself" in text and "is no monitored component" in ask(both, "CVE-2099-4444", "Toaster")
    late = vuln.explain(both, SimpleNamespace(facts={}, answers={}, names={}, cursor={"rules": both.fingerprints(), "from": {k: "2026-09-26" for k in both.rules}}), NOW, {}, "CVE-2099-4444")
    assert "computed from 2026-09-26" in late and "not computed yet" in vuln.explain(both, SimpleNamespace(facts={}, answers={}, names={}, cursor={}), NOW, {}, "CVE-2099-4444")


# --- what a record states, for a matcher of another project (state/cve_facts/) ---

STATED = {r["cveMetadata"]["cveId"]: r for r in json.loads((DATA / "facts-records.json").read_text(encoding="utf-8"))}
LISTING = {v["cveID"]: v for v in json.loads((DATA / "facts-kev.json").read_text(encoding="utf-8"))["vulnerabilities"]}


def test_one_entry_of_versions_in_plain_words_and_nothing_is_compared():
    say = ve.stated_entry
    assert say({"status": "affected", "version": "7.4.0", "lessThan": "7.4.5", "versionType": "semver"}) == {"range": {"scheme": "semver", "introduced": "7.4.0", "fixed": "7.4.5"}, "fixed": ["7.4.5"]}
    assert say({"status": "affected", "version": "7.2.0", "lessThanOrEqual": "7.2.9"}) == {"range": {"introduced": "7.2.0", "last_affected": "7.2.9"}, "fixed": []}, "no scheme is invented"
    assert say({"status": "affected", "version": "7.6.0", "lessThan": "*"}) == {"range": {"introduced": "7.6.0"}, "fixed": []}, "an open end"
    for start in ("0", "", "*", "unspecified", "n/a", None):
        assert say({"status": "affected", "version": start, "lessThan": "1.2.3"})["range"] == {"introduced": "0", "fixed": "1.2.3"}, start
    assert say({"status": "affected", "version": "7.0.3"}) == {"version": "7.0.3"} and say({"status": "unaffected", "version": "7.4.5"}) is None
    assert say({"status": "affected", "version": "9.0", "lessThan": "2.0"})["range"] == {"introduced": "9.0", "fixed": "2.0"}, "a range that runs backwards is the record's word. Nothing here compares two versions"
    unclear = [{"status": "unknown", "version": "1.0", "lessThan": "2.0"}, {"status": "affected", "version": "before 2.0"}, {"status": "affected", "version": ""}, {"status": "affected", "version": "0"},
               {"status": "affected", "version": "1.0", "lessThanOrEqual": "9.0.x"}, {"status": "affected", "version": "1.0", "lessThan": "all later versions"}, {"status": "affected", "version": "1.0", "lessThan": 2},
               {"status": "affected", "version": 1.10, "lessThan": "2.0"}, {"status": "affected", "version": "1.0", "lessThan": "2.0", "lessThanOrEqual": "2.0"}, {"version": "1.0"}, "1.0", None, 7,
               {"status": "affected", "version": "1.0 || curl x", "lessThan": "2.0"}, {"status": "affected", "version": "1" * 81, "lessThan": "2.0"}, {"status": "affected", "version": "<1.0"}]
    for e in unclear:
        assert say(e) == {"unclear": True} or say(e) == {"unclear": True, "fixed": []}, (e, say(e))
    # `changes[]`: the range of the entry's own bounds is never dropped. It is clear only when the one change repeats the fix
    step = lambda *c, **k: say({"status": "affected", "version": "1.0", "lessThan": "3.0", **k, "changes": list(c)})  # noqa: E731
    assert step({"at": "3.0", "status": "unaffected"}) == {"range": {"introduced": "1.0", "fixed": "3.0"}, "fixed": ["3.0"]} == step({"at": " 3.0 ", "status": "unaffected"}), "the change says what `lessThan` says"
    assert step({"at": "2.5", "status": "unaffected"}, {"at": "2.7", "status": "affected"}, {"at": "soon", "status": "unaffected"}, "x") == {"range": {"introduced": "1.0", "fixed": "3.0"}, "fixed": ["3.0", "2.5"], "unclear": True}
    for other in ([{"at": "2.5", "status": "unaffected"}], [{"at": "3.0", "status": "affected"}], [{"at": "3.0", "status": "unaffected"}] * 2, [{"at": 3.0, "status": "unaffected"}], ["3.0"], "3.0", {"at": "3.0"}):
        got = say({"status": "affected", "version": "1.0", "lessThan": "3.0", "changes": other})
        assert got["range"] == {"introduced": "1.0", "fixed": "3.0"} and got["unclear"] is True, (other, got)
    assert step({"at": "1.5", "status": "unaffected"}, lessThan="*") == {"range": {"introduced": "1.0"}, "fixed": ["1.5"], "unclear": True}, "an open end with a fix inside: the bounds stay the record's, and the line says that there is more"
    assert step({"at": "3.0", "status": "unaffected"}, lessThan=None, lessThanOrEqual="3.0")["unclear"] is True, "a change at an inclusive end takes that end back"
    assert say({"status": "affected", "version": "1.0", "changes": [{"at": "1.2", "status": "unaffected"}]}) == {"version": "1.0", "unclear": True, "fixed": ["1.2"]}
    assert step({"at": "3.0", "status": "unaffected"}, lessThan="2.x") == {"unclear": True, "fixed": ["3.0"]} and step({"at": "3.0", "status": "unaffected"}, status="unknown") == {"unclear": True, "fixed": ["3.0"]}, "bounds that are not clear give no range"
    assert say({"status": "affected", "version": "1.0", "lessThan": "2.0", "changes": []}) == {"range": {"introduced": "1.0", "fixed": "2.0"}, "fixed": ["2.0"]}
    # a scheme that is no word is left out, and the entry is unclear: nobody knows how its versions are read
    for odd in ("semver; rm", "Enterprise Support Only", "x" * 41, 7, ["semver"]):
        assert say({"status": "affected", "version": "1.0", "lessThan": "2.0", "versionType": odd}) == {"range": {"introduced": "1.0", "fixed": "2.0"}, "fixed": ["2.0"], "unclear": True}, odd
        assert say({"status": "affected", "version": "1.0", "versionType": odd}) == {"version": "1.0", "unclear": True}, odd
    for none in (None, ""):
        assert "unclear" not in say({"status": "affected", "version": "1.0", "lessThan": "2.0", "versionType": none}), "a record without a scheme is the usual case"


# Items of `versions[]` as real records of the CVE list write them (read from the local copy on 2026-12-31), by what a reader takes them for.
TWO_IN_ONE = ["3.1.9-3.6.3", "2.0.0-3.6.3", "3.0.6-6.1.8", "1.0-6.4.4", "4.5.0-4.5.36", "5.0.0-5.0.59", "1.0-4.2", "1.0.0-1.18.23", "3.0.0-3.5.1.41", "6.1.0.0-6.1.1.0", "4.0.0-5.4.8", "1.6.0-5.4.10",
              "V2.0~V3.1.1", "V2.6.0~V3.1.1", "1.0.0~2.0.0", "2.2+", "2.3+"]                                      # a range in one text
MAYBE_TWO = ["26.2.7-7", "3.5.0-5", "10.0.0-10", "7.0.0-0", "15.5.1-055", "13.0.5-007", "14.0.0-698", "1.6.0-641",  # a revision or a build, or a range to a major version
             "5.0.109-260603", "3.3.0-250113", "1.04-20250721", "0-v0.0.3", "0-pre-0.0.1", "V3.4.0-B20201026.2033", "1.4.9-lp160.5.14", "10.11.00.", "X15.2.4."]
ONE = ["1.0", "2.6.12", "26.0.0.0", "12.2.1.4.0", "17", "v1.44.0", "X8.11.2", "r5.1", "MT6993", "WSA8845H", "V100R023C10SPC103", "X1E80100",            # plain, with a name
       "4.36.0F", "16.12.4a", "1.0.3b7", "16.12.1z2", "2.18B03", "1.20.P006", "7.22EXT", "25.2.a", "1.04B04Beta", "2v29",                                # a letter behind
       "0.3.0-beta.1", "1.13.0-canary.1", "8.11.0-alpha1", "7.0.2-rc1", "0.0.2-r1", "4.0.0-beta", "3.5.1-SNAPSHOT", "10.0.2-ce", "7.0.2-rc2-oss", "2.0.5-ice-edt", "0.4.0-beta-last-jdk8",
       "1.83.14-stable.patch.3", "71.8.0.6-r5", "17-qpr2", "3.11.2.dev0", "2.0.4.RC.1",                                                                  # a pre-release and the like
       "6.20.0+2024.02.00.225-alpha", "4000.10.0-rel.25+186e89d",                                                                                        # a build behind a plus
       "20250509", "2026.09.10", "R.260610", "2026.10.01_01", "7.7.5_20210919", "9.1.2u.6322_20220609", "4.1.2cu.5268_B20221104", "RELEASE.2025-10-15T17-29-55Z",  # a date
       "Fuji-16.9.5", "Denali-16.3.7", "NetBSD-10.0", "ZTELIFE-SCP-V4.25.11.01", "May-26-V1.2.06.0061", "Q-8750", "thread-reference-20221027", "IQ_V1.1.4", "SHS_066_250604.hex",
       "1.0_1.0.3_Build_20240624_Rel.41062", "16.03.13.11_multi", "e86f42664ccfff9bcc515503ae68de28d811b74f", "commit_2f065267a5526b551d05d8feb485f05edbc56fe5"]


def test_a_single_version_that_may_be_two_stays_as_written_and_its_product_is_not_complete():
    """A matcher compares an item of `versions` as text. "3.1.9-3.6.3" matches no installed version, so a product with such an item
    must never be called complete. The rule may take one version for two, never two for one."""
    assert len(TWO_IN_ONE) + len(MAYBE_TWO) + len(ONE) >= 90 and not {*TWO_IN_ONE, *MAYBE_TWO} & set(ONE)
    for v in [*TWO_IN_ONE, *MAYBE_TWO, *ONE]:
        assert ve.stated_version(v) == v, f"{v}: the text guard takes it, so it reaches the list"
    for v in [*TWO_IN_ONE, *MAYBE_TWO, "2.0-1", "2024-01-15", "5-7", "v1.0-v2.0", "R1.0-R2.5", "1.0-beta-2", "2.4.52-1ubuntu4.3", "1.2-"]:
        assert ve.spans(v), v
        assert ve.stated_entry({"status": "affected", "version": v}) == {"version": v, "unclear": True}, f"{v}: as the record writes it, nothing is split or converted"
        got = ve.stated({"versions": [{"status": "affected", "version": v}, {"status": "affected", "version": "9.9.9"}]})
        assert got == {"ranges": [], "versions": [v, "9.9.9"], "fixed_versions": [], "ranges_complete": False}, (v, got)
    for v in [*ONE, "1.0-beta", "1.2.3+4", "1.2.3a", "2024.01.15", "20240115"]:
        assert not ve.spans(v), v
        assert ve.stated_entry({"status": "affected", "version": v}) == {"version": v}, v
    assert ve.stated({"versions": [{"status": "affected", "version": v} for v in ONE[:50]]})["ranges_complete"] is True
    # what is no single token never reached the list, and still does not: the product is not complete without it
    for v in ["3.1.9 - 3.6.3", "3.1.9 to 3.6.3", "3.1.9 through 3.6.3", "1.0, 1.1", "<2.0", ">=1.0", "=1.0", "1.*", "3.1.9\u20133.6.3", "3.1.9\u20143.6.3"]:
        assert ve.stated_version(v) == "" and ve.stated({"versions": [{"status": "affected", "version": v}]}) == {"ranges": [], "versions": [], "fixed_versions": [], "ranges_complete": False}, v
    # the bounds of a range are no items of `versions`: a revision there is the usual case, and the range stays clear
    assert ve.stated({"versions": [{"status": "affected", "version": "2.4.50-1", "lessThan": "2.4.52-1ubuntu4.3", "versionType": "deb"}]})["ranges_complete"] is True
    # the pattern stands in one place
    assert ve.SPAN.pattern.count("|") == 2 and sum("SPAN" in line and "re.compile" in line for line in Path(ve.__file__).read_text(encoding="utf-8").splitlines()) == 1
    # on the line of the store: the item as written, and the product not complete
    raw = {"cveMetadata": STATED["CVE-2099-60001"]["cveMetadata"], "containers": {"cna": {"affected": [
        {"vendor": "Example", "product": "Joined", "defaultStatus": "unaffected", "versions": [{"status": "affected", "version": "3.1.9-3.6.3"}]},
        {"vendor": "Example", "product": "Single", "defaultStatus": "unaffected", "versions": [{"status": "affected", "version": "3.1.9"}, {"status": "affected", "version": "4.0.0-beta"}]}]}}}
    joined, single = vs.trim(raw)["stated"]["affected"]
    assert joined == {"vendor": "Example", "product": "Joined", "default": "unaffected", "versions": ["3.1.9-3.6.3"], "ranges_complete": False}, joined
    assert single["versions"] == ["3.1.9", "4.0.0-beta"] and single["ranges_complete"] is True


def test_ranges_complete_says_that_every_statement_was_taken_and_never_that_the_rest_is_safe():
    one = {"status": "affected", "version": "1.0", "lessThan": "1.4"}
    whole = lambda **k: ve.stated(k)["ranges_complete"]  # noqa: E731
    assert whole(versions=[one]) and whole(versions=[one], defaultStatus="unknown") and whole(versions=[one], defaultStatus="unaffected"), "a missing or unknown default with clear ranges"
    assert not whole() and not whole(versions=[]) and not whole(versions="1.0") and not whole(versions=[one], defaultStatus="affected")
    assert not whole(versions=[one, {"status": "unknown", "version": "2.0"}]) and not whole(versions=[one, {"status": "affected", "version": "all"}])
    inside, again = {**one, "changes": [{"at": "1.2", "status": "unaffected"}]}, {**one, "changes": [{"at": "1.4", "status": "unaffected"}]}
    assert ve.stated({"versions": [inside]}) == {"ranges": [{"introduced": "1.0", "fixed": "1.4"}], "versions": [], "fixed_versions": ["1.4", "1.2"], "ranges_complete": False}, "a fix inside the range: the range stays, and the line says that the record says more"
    assert ve.stated({"versions": [again]}) == {"ranges": [{"introduced": "1.0", "fixed": "1.4"}], "versions": [], "fixed_versions": ["1.4"], "ranges_complete": True}, "a change that repeats the fix"
    assert not whole(versions=[{**one, "versionType": "Enterprise Support Only"}]) and whole(versions=[{**one, "versionType": "semver"}])
    got = ve.stated({"versions": [{"status": "affected", "version": f"{n}.0", "lessThan": f"{n}.9"} for n in range(300)] + [{"status": "affected", "version": f"{n}.5.1"} for n in range(57)]})
    assert len(got["ranges"]) == ve.STATED_MAX == 50 and len(got["fixed_versions"]) == 50 and len(got["versions"]) == 50 and got["ranges_complete"] is False, "a cut list is not complete"
    assert (got["ranges_cut"], got["versions_cut"]) == (250, 7), "and it says how many it left out"
    full = ve.stated({"versions": [{"status": "affected", "version": f"{n}.0", "lessThan": f"{n}.9"} for n in range(50)]})
    assert full["ranges_complete"] is True and "ranges_cut" not in full and "versions_cut" not in full, "no cut, no count"
    got = ve.stated({"versions": [one, one, {"status": "affected", "version": "2.0"}, {"status": "affected", "version": "2.0"}, {"status": "unaffected", "version": "1.4"}]})
    assert got == {"ranges": [{"introduced": "1.0", "fixed": "1.4"}], "versions": ["2.0"], "fixed_versions": ["1.4"], "ranges_complete": True}, got


def test_trim_keeps_what_a_record_states_and_the_shape_of_the_rest():
    raw = STATED["CVE-2099-60001"]
    got = vs.trim(raw)
    assert got["cvss"] == [[9.8, CRITICAL, "cna"], [9.3, got["cvss"][1][1], "cna"], [9.1, got["cvss"][2][1], "cisa"]] and set(got["affected"][0]) == {"vendor", "product", "defaultStatus", "versions"}, "what the rows and the rules read stays as it was"
    said = got["stated"]
    assert said["cvss"][0] == {"score": 9.8, "version": "3.1", "severity": "CRITICAL", "vector": CRITICAL, "by": "cna"} and [(s["version"], s["by"]) for s in said["cvss"]] == [("3.1", "cna"), ("4.0", "cna"), ("3.1", "cisa")]
    assert said["kev_ref"] == "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2099-60001"
    assert said["exploit"] == [f"https://research.example.org/poc/{n}" for n in (1, 2, 3)], "three at most, and an address that is none is left out"
    first, second = said["affected"]
    assert first["cpe"] == ["cpe:2.3:o:fortinet:fortios:7.4.0:*:*:*:*:*:*:*", "cpe:/o:fortinet:fortios:7.2"], "both forms as written, once, and what is no CPE name is left out"
    assert first["default"] == "unaffected" and first["versions"] == ["7.0.3"] and first["fixed_versions"] == ["7.4.5"] and first["ranges_complete"] is True
    assert first["ranges"] == [{"scheme": "semver", "introduced": "7.4.0", "fixed": "7.4.5"}, {"scheme": "semver", "introduced": "7.2.0", "last_affected": "7.2.9"}, {"scheme": "semver", "introduced": "7.6.0"}]
    assert (second["package"], second["purl"], second["collection"], second["default"]) == ("@example/thing-lib", "pkg:npm/%40example/thing-lib", "https://registry.example.org/npm", "unknown")
    assert said["cut"] == 0 and "cpe" not in second
    # no score, and a default that says affected
    bare = vs.trim(STATED["CVE-2099-60002"])["stated"]
    assert bare["cvss"] == [] and bare["affected"] == [{"vendor": "Example", "product": "Open Door", "default": "affected", "ranges_complete": False}] and bare["kev_ref"] == "" and bare["exploit"] == []
    # the cut: 50 products of a record, 50 ranges and 50 CPE names of a product
    many, long = vs.trim(STATED["CVE-2099-60003"])["stated"], vs.trim(STATED["CVE-2099-60004"])["stated"]
    assert len(many["affected"]) == vs.PRODUCTS_MAX == 50 and many["cut"] == 250 and all(p["ranges_complete"] for p in many["affected"]), "a cut list of products is marked on the line, not on a product"
    kernel = long["affected"][0]
    assert len(kernel["ranges"]) == 50 and len(kernel["cpe"]) == vs.CPES_MAX == 50 and kernel["ranges_complete"] is False and long["cut"] == 0
    assert (kernel["cpe_cut"], kernel["ranges_cut"]) == (250, 250), "the count of what each cut left out"
    assert not any(k in p for p in said["affected"] for k in ("cpe_cut", "ranges_cut", "versions_cut")), "and no count where nothing was cut"
    names = [f"cpe:2.3:a:example:thing:{n}:*:*:*:*:*:*:*" for n in range(51)]
    assert vs._product({"vendor": "Example", "product": "Thing", "cpes": names})["cpe_cut"] == 1 and "cpe_cut" not in vs._product({"vendor": "Example", "product": "Thing", "cpes": names[:1] * 50 + names[:2] + ["no name"] * 60})


def test_text_from_outside_fits_a_pattern_and_a_bound_or_is_left_out():
    odd = vs.trim(STATED["CVE-2099-60005"])["stated"]
    assert odd["cvss"] == [{"score": 7.5, "version": "3.1", "by": "cna"}, {"score": 5.0, "version": "2.0", "vector": "AV:N/AC:L/Au:N/C:P/I:N/A:N", "by": "cna"}], odd["cvss"]
    box, plain = odd["affected"]
    assert box == {"vendor": "Example", "product": "Odd Box", "ranges": [{"introduced": "3.0", "fixed": "3.5"}], "fixed_versions": ["3.5"], "ranges_complete": False}, box
    assert plain == {"vendor": "Example", "product": "Plain Box", "ranges": [{"scheme": "semver", "introduced": "1.0", "fixed": "1.4"}], "fixed_versions": ["1.4"], "ranges_complete": True}, plain
    assert odd["exploit"] == [], "a tag that is no list tags nothing"
    for good in ("cpe:2.3:a:example:thing:1.0:*:*:*:*:*:*:*", "cpe:2.3:o:example:thing_os:-:*:*:*:*:*:x64:*", "cpe:2.3:a:example:c\\+\\+_lib:*:*:*:*:*:*:*:*", "cpe:/a:example:thing:1.0", "cpe:/o:example:thing%20os"):
        assert vs.fits(good, vs.CPE_NAME) == good, good
    for bad in ("not a cpe", "cpe:2.3:a:example:thing", "cpe:2.3:x:example:thing:1.0:*:*:*:*:*:*:*", "cpe:2.3:a:example:thing:$(id):*:*:*:*:*:*:*", "cpe:2.3:a:example:th ing:1:*:*:*:*:*:*:*",
                "cpe:2.3:a:example:thing:1.0:*:*:*:*:*:*:*\n", "cpe:2.3:a:example:`x`:1.0:*:*:*:*:*:*:*", "cpe:2.3:a:example:" + "t" * 300 + ":1.0:*:*:*:*:*:*:*", None, 5, ["cpe:/a:b:c"], "cpe:/a:example:<b>"):
        assert vs.fits(bad, vs.CPE_NAME) == "", bad
    assert vs.fits("pkg:npm/%40example/thing-lib@1.2.3", vs.PURL, 300) and not vs.fits("pkg:npm/thing lib", vs.PURL, 300) and not vs.fits("pkg:npm/$(id)", vs.PURL, 300) and not vs.fits("npm/thing", vs.PURL, 300)
    assert vs.fits("Example Package Manager", vs.PACKAGE) and not vs.fits("thing  lib", vs.PACKAGE) and not vs.fits("thing ", vs.PACKAGE) and not vs.fits("a, b", vs.PACKAGE) and not vs.fits("thing\tlib", vs.PACKAGE)
    assert vs.fits("@example/thing-lib", vs.PACKAGE) and vs.fits("org.example:thing", vs.PACKAGE) and not vs.fits("thing; rm -rf /", vs.PACKAGE) and not vs.fits("a" * 201, vs.PACKAGE) and not vs.fits("`id`", vs.PACKAGE)
    assert vs.address("https://research.example.org/poc/1") and not vs.address("javascript:alert(1)") and not vs.address("https://research.example.org/`id`") and not vs.address("https://x.example.org/" + "a" * 200)
    assert ve.stated_version("1.2.3-rc1+build.5") == "1.2.3-rc1+build.5" and ve.stated_version("2:1.0~beta") == "2:1.0~beta" and not ve.stated_version("version one") and not ve.stated_version("7.4.*")
    # a record in a shape nobody foresaw costs the line and never the row
    keep = vs._stated_of
    vs._stated_of = lambda *a: 1 / 0
    try:
        got = vs.trim(STATED["CVE-2099-60001"])
    finally:
        vs._stated_of = keep
    assert got["stated"] is None and got["cvss"] and got["affected"] and row_of(STATED["CVE-2099-60001"])["score"] == [9.3, "4.0", "cna"]


def test_a_listing_of_the_catalogue_keeps_its_due_date_and_its_word_about_ransomware():
    row = vs.kev_row(LISTING["CVE-2099-60001"])
    assert row == {"added": "2026-12-27", "vendor": "Fortinet", "product": "FortiOS", "title": "Fortinet FortiOS Example Vulnerability", "due": "2027-01-17", "ransomware": "Known"}, row
    assert vs.kev_row(LISTING["CVE-2099-60002"])["ransomware"] == "Unknown", "the catalogue's own word, not a yes or a no"
    odd = vs.kev_row(LISTING["CVE-2099-60006"])
    assert set(odd) == {"added", "vendor", "product", "title"}, "a due date that is no day and a word that is none are left out"
    assert set(vs.kev_row({"cveID": "CVE-2099-1", "dateAdded": "2026-12-01"})) == {"added", "vendor", "product", "title"}, "an old listing without the two fields"
    assert vt.kev_mark(row) == {"src": "kev", "exploited": ["kev"], "since": "2026-12-27", "vendor": "Fortinet", "product": "FortiOS", "title": "Fortinet FortiOS Example Vulnerability"}, "the mark of the row is as it was"


def test_a_status_that_a_source_takes_back_is_an_event_of_its_own_kind():
    hot = {"id": "CVE-2099-10001", "exploited": {"by": ["kev", "cisa", "euvd"], "since": "2026-12-20"}, "poc": ["cisa", "ref"]}
    less = lambda **k: vh.weaker(hot, {**hot, **k})  # noqa: E731
    assert less() == [] and vh.weaker(None, hot) == [] and vh.weaker(hot, None) == []
    assert less(exploited={"by": ["cisa", "euvd"], "since": "2026-12-20"}) == ["kev-removed"]
    assert less(exploited={"by": ["kev", "euvd"], "since": "2026-12-20"}) == ["cisa-not-active"]
    assert less(exploited={"by": ["euvd"], "since": "2026-12-20"}) == ["kev-removed", "cisa-not-active"], "the strongest first"
    assert less(poc=[]) == ["no-public-exploit"] and less(poc=["ref"]) == [], "one word less is not none"
    assert vh.weaker({"id": "x", "poc": ["cisa"]}, {"id": "x", "exploited": {"by": ["cisa"], "since": "2026-12-21"}}) == [], "from a public exploit to exploited is no loss"
    assert set(vh.WEAKER) == set(vh.WEAKER_WORDS) and vh.ORDER["weaker"] == vh.ORDER["exploited"] and "weaker" not in vh.DECIDES
    doc = {"computed_at": "2026-12-28T04:00:00Z", "leads": [], "weaker": [{"cve": "CVE-2099-10001", "why": "kev-removed", "note": "CISA KEV no longer lists it", "name": "Example Thing", "facts": {"score": 9.8, "by": "cna"}},
                                                                            {"cve": "CVE-2099-10002", "why": "something-else", "note": "", "name": "", "facts": None}]}
    events = vh.stream_events("2026-12-28T0355Z-intel", doc, "stream", {}, {}, "2026-12-28T05:00Z")
    assert events == {"CVE-2099-10001": [{"at": "2026-12-28T04:00Z", "run": "2026-12-28T0355Z-intel", "what": "weaker", "why": "kev-removed", "note": "CISA KEV no longer lists it", "facts": {"score": 9.8, "by": "cna"}, "name": "Example Thing"}]}, events
    assert vh.stream_events("r", doc, "estate", {}, {}, "2026-12-28T05:00Z") == {}
    history = {}
    assert vh.settle(history, "2026-12-28T0355Z-intel", events, False) == 1 and vh.settle(history, "2026-12-28T0355Z-intel", events, False) == 0, "a second close writes nothing new"
    only = history["CVE-2099-10001"]
    assert vh.last(only) is None and vh.decided(only) == [] and vh.dropped(history, set()) == {} and vw.status({"id": "CVE-2099-10001"}, only, {}, set())[0] == "tracked", "it decides nothing"
    assert vt.on_file([], history) == set(), "and the flaw is not one that the store names"
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "cve_history.jsonl"
        assert vh.write(path, history) and vh.load(path) == history, "the file takes the new kind"
        path.write_text(path.read_text(encoding="utf-8").replace('"weaker"', '"stronger"'), encoding="utf-8")
        try:
            vh.load(path)
            raise AssertionError("a kind of event that nobody knows was read")
        except vh.Damaged as exc:
            assert "cannot be read" in str(exc)
        # the command and the site say the same of such a CVE: what happened, and never a finding or a decision
        import cve_history as page
        assert {k: page.WHY_WORDS[k] for k in vh.WEAKER} == vh.WEAKER_WORDS and "weaker" in page.WHAT_WORDS and page._ORDER["weaker"] == vh.ORDER["weaker"]
        root = Path(d) / "repo"
        (root / "state").mkdir(parents=True)
        assert vh.write(root / vh.PUBLIC, history)
        said = vh.timeline("CVE-2099-10001", root, []).splitlines()
        assert said[0] == "CVE-2099-10001  Example Thing: Public status weaker since 2026-12-28, CISA KEV no longer lists it", said
        assert said[1].startswith("  2026-12-28T04:00  Public status weaker: CISA KEV no longer lists it") and said[1].endswith("[CVSS 9.8 by cna, not assessed by CISA]  (2026-12-28T0355Z-intel)"), said
        assert said[-1] == "No rule raised it and nothing was decided about it. A weaker public status is no all-clear." and not any(w in " ".join(said) for w in ("Named in a finding", "Dropped", "decision about publishing")), said
        named = vh.timeline("CVE-2099-10001", root, [{"id": "2026-12-24/other", "title": "A finding that names CVE-2099-10001 in passing", "cves": []}]).splitlines()
        assert named[0].startswith("CVE-2099-10001  Example Thing: Named in a finding") and "Public status weaker: CISA KEV no longer lists it" in named[1], named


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

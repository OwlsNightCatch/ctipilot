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
import vuln_stream as vt  # noqa: E402
import vuln_sources as vs  # noqa: E402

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
            assert not re.search(r"not[ _-]affected", part.replace("0045-not-affected", ""), re.I) or re.search(r"vendor|person|statement", part), (name, part[:160])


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
    assert row(f={**base, "kev": "2026-12-20"})["class"] == "urgent"
    assert row(entry=True)["class"] == "urgent"
    assert row(f=base)["class"] == "update" and row(f=base, exposure="internet-facing")["class"] == "urgent"
    assert row(f=base, exposure="internet-facing")["deadline"] == "3 days"
    assert row({"deadline": "none"}, f=base)["deadline"] == ""
    assert row({"urgent": ["high-criticality + automatable"]}, f=base, criticality="high")["class"] == "urgent"
    assert row({"urgent": ["kev"]}, entry=True)["class"] == "update", "an own policy replaces the default"
    assert row(f={**base, "kev": None})["severity"]["exploited"] is None, "an unread catalogue is no `no`"
    v = row(f=fact(("7.4.0", "7.4.9"), cvss=[[9.8, "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"]]), exposure="internet-facing")
    assert v["class"] == "urgent" and any("CISA has not assessed" in n for n in v["notes"])
    q = ve.evaluate({**fact(match="like"), "kev": "2026-12-20"}, component(version="7.4.1"), rule(), TODAY)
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

def outcome(rules=(), urgent=(), answer="affected", **facts) -> str:
    known = {w: False for w in cp.LAYER_RULE_WORDS} | {"cvss": None, "epss": None, "age": 3, "product": "product:p", "vendor": "vendor:v"}
    return vr.decide({"answer": answer}, {**known, **{k.replace("_", "-"): v for k, v in facts.items()}}, vr.effective({"rules": list(rules), "urgent": list(urgent)}))[0]


def test_the_default_rules_and_the_operators_example():
    assert [r["text"] for r in vr.effective({})] == list(cp.LAYER_RULES_DEFAULT)
    for want, answer, facts in (
            ("advisory", "affected", {"exploited": True}), ("analyse", "cannot-tell", {"exploited": True}), ("", "fixed-installed", {"exploited": True}),
            ("advisory", "affected", {"exposed": True, "cvss": 9.0}), ("", "affected", {"exposed": True, "cvss": 8.9}), ("", "affected", {"cvss": 9.8}),
            ("analyse", "cannot-tell", {"exposed": True, "cvss": 9.8}), ("analyse", "affected", {"exposed": True, "automatable": True, "total": True}),
            ("analyse", "affected", {"exposed": True, "poc": True}), ("", "affected", {"poc": True}), ("analyse", "cannot-tell", {"cvss": 9.1, "automatable": True, "total": True}),
            ("ignore", "cannot-tell", {"self-updating": True}), ("analyse", "cannot-tell", {"self-updating": True, "exploited": True})):
        assert outcome(answer=answer, **facts) == want, (want, answer, facts)
    mine = ["advisory: exposed + cvss > 9"]  # the operator's example is one line
    assert outcome(mine, exposed=True, cvss=9.1) == "advisory" and not outcome(mine, exposed=True, cvss=9.0) and not outcome(mine, cvss=10.0)
    assert outcome(mine, answer="cannot-tell", exposed=True, cvss=9.1) == "analyse", "no advisory says affected when nobody can tell"
    assert not outcome(mine, answer="not-affected", exposed=True, cvss=9.1)


def test_the_strongest_outcome_wins_and_ignore_never_hides_an_exploited_flaw():
    both = ["ignore: vendor = vendor:v", "advisory: product = product:p + cvss >= 9"]
    assert outcome(both, cvss=9.5) == "advisory" and outcome(both, cvss=5.0) == "ignore"
    assert not outcome(both, cvss=5.0, exploited=True) and not outcome(both, cvss=5.0, exploited=None), "an unreadable catalogue hides nothing"
    assert not outcome(["advisory: cvss < 5"]) and not outcome(["advisory: not cvss < 5"]), "an unknown score fires neither way"
    assert outcome(["analyse: open + cvss none"], answer="cannot-tell") == "analyse" and not outcome(["analyse: exposed + age <= 30"], answer="cannot-tell", exposed=True)
    assert outcome(["analyse: epss >= 0.5 + age <= 30"], epss=0.6) == "analyse"
    assert outcome(urgent=["exposed + total"], exposed=True, total=True) == "advisory", "`urgent` of step one maps to rules"
    assert outcome(urgent=["exposed + total"], answer="cannot-tell", exposed=True, total=True) == "analyse" and not outcome(urgent=["exposed + total"], exploited=True)


def test_the_authors_score_counts_and_never_the_highest():
    assert ve.score({"cvss": [[7.5, "CVSS:3.1/x", "cna"], [9.8, "CVSS:3.1/y", "cisa"]]}) == {"score": 7.5, "vector": "CVSS:3.1/x", "by": "cna"}
    assert ve.score({"cvss": [[9.9, "CVSS:4.0/x", "cna"], [8.8, "CVSS:3.1/y", "cna"]]})["score"] == 8.8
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
    assert gate["rule"] == "advisory: affected + exploited" and gate["product_id"] == "product:example" and gate["vendor_id"] == "vendor:example" and gate["entry"] == "2026-12-11/example"
    assert gate["cves"][0]["vendor_url"] == "https://vendor.example.org/1" and gate["cves"][0]["exploited"] == {"by": ["kev"], "since": "2026-12-20"} and gate["cves"][1]["cvss"]["by"] == "cisa"
    assert gate["sentences"] == ["CVE-2099-10001: the CVE record lists version 7.4.5 of Product as affected.", "CVE-2099-10001: the record names 7.4.9 as the fixed version for the branch of 7.4.5.",
                                 "CVE-2099-10001: CISA lists the flaw as exploited, in its KEV catalogue since 2026-12-20.", "CVE-2099-10002: the CVE record lists version 7.4.5 of Product as affected.",
                                 "CVE-2099-10002: the record names 7.4.8 as the fixed version for the branch of 7.4.5.", "The record does not say whether the vendor asks for more than the update.",
                                 "A reviewed entry exists: 2026-12-11/example."]
    assert linux["if_installed"] and linux["update"] is None and "if the package is installed" in linux["sentences"][0] and linux["sentences"][-1] == "No reviewed entry exists."
    for a in got:
        assert not any(w in " ".join(a["sentences"]).lower() for w in ("not affected", "not exploited", "safe", "must", "within")), a
    text = vuln.show(e, state, NOW, {})
    assert "COMPUTED ADVISORIES (2, 3 CVEs)" in text and "FOR AN AGENT TO ANALYSE (0)" in text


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


def test_the_stream_rules_on_real_records():
    rec = {c: vs.trim(r) for c, r in REAL.items()}
    assert vt.exploited(rec["CVE-2026-142119"], "") == "2026-12-15"
    assert vt.scored(rec["CVE-2026-149307"]) and not vt.exploited(rec["CVE-2026-149307"], ""), "a proof of concept is no exploitation"
    assert vt.scored(rec["CVE-2022-38649"]) and ve.score(rec["CVE-2022-38649"])["by"] == "cisa"
    assert not vt.scored(rec["CVE-2022-51022"]), "CISA says partial impact"
    assert not vt.scored(vs.trim(flaw("CVE-2099-10001", ssvc=False))), "a vector does not stand in for CISA"
    for vector in ("CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H", "CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:H", ""):
        assert not vt.scored(vs.trim(flaw("CVE-2099-10001", vector=vector))), vector


def test_cisas_word_counts_when_cisa_wrote_the_record():
    raw = json.loads(json.dumps(REAL["CVE-2026-155261"]))
    want = {"exploitation": "active", "automatable": "yes", "impact": "partial", "at": "2026-12-17"}
    assert "adp" not in raw["containers"] and vs.trim(raw)["ssvc"] == want and vt.exploited(vs.trim(raw), "") == "2026-12-17"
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
                    if isinstance(x, dict) and "cves" in x:
                        assert max(len(str(x[k])) for k in ("vendor", "product", "day")) <= 120 and all(len(c["title"]) <= 160 and len((c["cvss"] or {"vector": ""})["vector"]) <= 200 for c in x["cves"]), x
                    if isinstance(x, dict) and "count" in x and "vendor" in x:
                        assert len(x["vendor"]) <= 120
    assert "\u2014" in vs.plain(evil), "a dash is a character like any other"


def test_known_vendors_are_computed_and_browsers_and_phones_left_out():
    known = vt.Known(NAMES, {"CVE-2099-1": {"vendor": "Quantum", "product": "CatDV"}, "CVE-2099-2": {"vendor": "Trend Micro", "product": "x"}},
                     [{"affected_products": ["Apache Tomcat 10", "Mirth Connect"]}])
    assert known("Apache Software Foundation", "CXF") and known("Trend Micro, Inc.", "Apex One") and known("Quantum", "Other") and known("n/a", "Mirth Connect") and known("NextGen", "Mirth Connect")
    both = vt.Known(NAMES, {"CVE-2099-1": {"vendor": "Delta Electronics", "product": "x"}, "CVE-2099-2": {"vendor": "ThinkPHP", "product": "x"}}, [])
    assert both("deltaww", "DIAView") and both("TopThink", "think") and not known("deltaww", "DIAView"), "the record's own spelling"
    assert not known("Nobody", "Thing") and not known("n/a", "n/a") and not known("Apa", "x")
    assert vt.mobile("Google", "Chrome") and vt.mobile("Apple", "iOS and iPadOS") and vt.mobile("Mozilla", "Firefox") and vt.mobile("Samsung Mobile", "Samsung Mobile Devices")
    assert not vt.mobile("Cisco", "IOS XE") and not vt.mobile("Apple", "macOS") and not vt.mobile("Google", "Cloud SDK")


@contextlib.contextmanager
def stream_world():
    """A CVE list with a daily tag, a root of its own, and one published entry."""
    with origin() as (repo, cache):
        old = flaw("CVE-2099-10009", published="2026-06-01", at="2026-06-02")
        for r in (old, flaw("CVE-2099-10010", ssvc=False, published="2026-12-01")):
            _put(repo, r)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "2", day="2026-12-22")
        _git(repo, "tag", "cve_2026-12-23_0000Z")
        old["containers"]["cna"]["title"] = "Only the title changed"
        for r in (old, flaw("CVE-2099-10010", published="2026-12-01"), flaw("CVE-2099-10001", product="Example Gateway 7", published="2026-12-23"), flaw("CVE-2099-10002", product="Example Gateway 9"),
                  flaw("CVE-2099-10003", vendor="Nobody", product="Thing"), flaw("CVE-2099-10004", vendor="Nobody", product="Thing", score=4.3, exploitation="active"),
                  flaw("CVE-2099-10005", vendor="Google", product="Chrome"), flaw("CVE-2099-10006", product="Covered Box"), flaw("CVE-2099-10007", product="Stale Box", exploitation="active"),
                  flaw("CVE-2099-10008", impact="partial"), flaw("CVE-2099-10011", ssvc=False)):
            _put(repo, r)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "3", day="2026-12-24")
        root = cache.parent / "out"
        kev = {"CVE-2099-0001": {"added": "2026-12-23", "vendor": "Quantum", "product": "CatDV", "title": "Listed"}, "CVE-2099-10007": {"added": "2026-12-23", "vendor": "Cisco", "product": "Stale Box", "title": "t"},
               "CVE-2020-0001": {"added": "2020-01-01", "vendor": "Cisco", "product": "Old", "title": "old"}}
        net = SimpleNamespace(cve_list=vs.CveList(cache, f"file://{repo}"), kev=lambda: kev, epss=lambda: ("2026-12-24", {"CVE-2099-10001": 0.42}))
        entries = [{"id": "2026-12-23/box", "run_id": "2026-12-23T0355Z-intel", "affected_products": ["Cisco Covered Box"],
                    "cves": [{"id": "CVE-2099-10006", "status": []}, {"id": "CVE-2099-10007", "status": ["patch-available"]}]}]
        yield repo, net, root, entries


def run_stream(net, root, entries, run=RUN, now=NOW - timedelta(days=1), **k) -> tuple[dict, str]:
    said = []
    assert vt.stream(run, root, net, NAMES, entries, vt.store_rows(entries), now, root=root, say=said.append, **k) == 0
    return json.loads(vt.path_of(root, run).read_text(encoding="utf-8")), "\n".join(said)


def test_the_stream_from_records_to_dispositions():
    with stream_world() as (repo, net, root, entries):
        doc, said = run_stream(net, root, entries)
        leads = {c["id"]: x for x in doc["leads"] for c in x["cves"]}
        assert doc["status"] == "ok" and set(doc) >= {"computed_at", "window", "status", "sources", "rules", "cap", "leads", "carried_over", "holes"}
        assert set(leads) == {"CVE-2099-0001", "CVE-2099-10001", "CVE-2099-10002", "CVE-2099-10004", "CVE-2099-10006", "CVE-2099-10007", "CVE-2099-10010"}, leads.keys()
        assert leads["CVE-2099-10001"] is leads["CVE-2099-10002"], "one vendor, product and day is one lead"
        one = leads["CVE-2099-10001"]
        assert one["vendor_id"] == "vendor:cisco" and one["product_id"] is None and one["rule"] == vt.SCORE and one["origin"] == "stream" and one["cves"][0]["epss"] == 0.42
        assert one["cves"][0]["cvss"] == {"score": 9.8, "vector": CRITICAL, "by": "cna"} and one["cves"][0]["automatable"] is True and one["cves"][0]["impact"] == "total"
        assert leads["CVE-2099-0001"]["cves"][0]["exploited"] == {"by": ["kev"], "since": "2026-12-23"} and leads["CVE-2099-0001"]["also_kev_window"]
        assert leads["CVE-2099-10004"]["cves"][0]["exploited"]["by"] == ["cisa"], "exploited counts at any vendor and score"
        assert leads["CVE-2099-10006"]["disposition"] == "covered:2026-12-23/box"
        stale = leads["CVE-2099-10007"]
        assert stale["disposition"] is None and stale["store"] == {"entry": "2026-12-23/box", "says_exploited": False, "seen_in": []} and "does not say exploited" in said
        assert [x["rule"] for x in doc["leads"]].index(vt.SCORE) == 3, "exploited first"
        assert doc["unknown_vendors"] == [{"day": "2026-12-24", "vendor": "Nobody", "count": 1}]
        holes = " ".join(doc["holes"])
        assert "1 flaws of CVSS 9.0 or more at known vendors wait for CISA" in holes and "without a CVE id" in holes and "Nobody (1)" in holes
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
        doc, said = run_stream(net, root, entries, NEXT, NOW)
        leads = {c["id"]: x for x in doc["leads"] for c in x["cves"]}
        assert set(leads) == {"CVE-2099-10001", "CVE-2099-10004", "CVE-2099-10012"}, (leads.keys(), "a score lead that is exploited now comes again")
        assert leads["CVE-2099-10004"]["carried_from"] == RUN and leads["CVE-2099-10001"]["rule"] == "exploited" and doc["window"]["from"] == "2026-12-24T00:00:00Z"
        for x in doc["leads"]:
            vt.drop(NEXT, root, x["id"], "gate", "x", say=lambda *a: None)
        assert vt.close(NEXT, root, entries, say=lambda *a: None) == 0
        state = json.loads((root / "state" / "cve_stream.json").read_text(encoding="utf-8"))
        assert state["version"] == 1 and state["last_read"] == "2026-12-25T12:00:00Z" and state["leads"][0]["run_id"] == NEXT and state["carried_over"]["count"] == 0
        assert sum(c["id"] == "CVE-2099-10004" for x in state["leads"] for c in x["cves"]) == 1, "a carried lead stands once, under the newest fire"
        before, heard = (root / "state" / "cve_stream.json").read_bytes(), []
        assert vt.review("2026-12-24", root, say=heard.append) == 0 and "2 fires" in heard[0] and "gate" in heard[1]
        assert before == (root / "state" / "cve_stream.json").read_bytes(), "the audit's view writes nothing"
        assert vt.close("2026-12-26T0355Z-intel", root, entries, say=heard.append) == 0 and "read no stream" in heard[-1]


def test_the_cap_carries_the_rest_to_the_next_fire():
    with stream_world() as (repo, net, root, entries):
        for i in range(20):
            _put(repo, flaw(f"CVE-2099-2{i:04}", product=f"Box {chr(97 + i)}"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, _ = run_stream(net, root, entries)
        todo = [x for x in doc["leads"] if not x["disposition"]]
        assert len(todo) == vt.CAP and doc["leads"][-1]["disposition"], "covered leads stand after the 15 and do not count"
        assert all(any(c["exploited"] for c in x["cves"]) for x in todo[:3])
        n = doc["carried_over"]
        assert n["count"] == 9 and len(n["ids"]) == len(set(n["ids"])) and any("9 leads carried over" in h for h in doc["holes"]), n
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
            _git(repo, "add", "-A")
            _git(repo, "commit", "-qm", "4", day="2026-12-25")
            net.kev = dead
            doc, _ = run_stream(net, root, entries, NEXT, NOW)
            ids = {c["id"] for x in doc["leads"] for c in x["cves"]}
            assert doc["status"] == "source-unread" and "CVE-2099-10031" in ids and "CVE-2099-10030" not in ids
            assert not doc["unknown_vendors"], "without the catalogue nobody knows which vendor is unknown"
            for x in doc["leads"]:
                vt.drop(NEXT, root, x["id"], "gate", "x", say=lambda *a: None)
            vt.close(NEXT, root, entries, say=lambda *a: None)
            net.kev = good
            doc, _ = run_stream(net, root, entries, "2026-12-26T0355Z-intel", NOW + timedelta(days=1))
            ids = {c["id"] for x in doc["leads"] for c in x["cves"]}
            assert doc["status"] == "ok" and "CVE-2099-10030" in ids and "CVE-2099-10031" not in ids, (first, ids)


def test_a_carried_flaw_waits_while_the_catalogue_is_not_read():
    with stream_world() as (repo, net, root, entries):
        good = net.kev
        _put(repo, flaw("CVE-2099-10030", vendor="Quantum", product="Tape", at="2026-12-24"))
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
        assert doc["carried_over"] == {"count": 1, "ids": ["CVE-2099-10030"], "since": {"CVE-2099-10030": RUN}} and "no longer under a rule" not in " ".join(doc["holes"]), doc
        vt.close(NEXT, root, entries, say=lambda *a: None)
        net.kev = good
        doc, _ = run_stream(net, root, entries, "2026-12-26T0355Z-intel", NOW + timedelta(days=1))
        assert [(x["cves"][0]["id"], x["carried_from"]) for x in doc["leads"]] == [("CVE-2099-10030", RUN)] and doc["carried_over"]["count"] == 0


def test_the_state_file_says_what_was_read_and_each_number_once():
    cs = _site("cve_stream")
    with stream_world() as (repo, net, root, entries):
        for i in range(20):
            _put(repo, flaw(f"CVE-2099-2{i:04}", product=f"Box {chr(97 + i)}"))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, _ = run_stream(net, root, entries)
        assert sum(bool(cs._OWN_FIELD_RE.match(h)) for h in doc["holes"]) == 2, ("the fire reads both", doc["holes"])
        vt.close(RUN, root, entries, say=lambda *a: None)
        state = json.loads((root / "state" / "cve_stream.json").read_text(encoding="utf-8"))
        assert not [h for h in state["holes"] if cs._OWN_FIELD_RE.match(h)] and state["carried_over"]["count"] and state["unknown_vendors"] and vt.NO_CVE in state["holes"]
        assert state["sources"] == doc["sources"] and state["sources"]["kev"] == {"read_at": "2026-12-24T12:00:00Z", "ok": True}, state["sources"]
        assert cs._unread(state) == []


def test_records_without_a_name_stay_apart_and_are_counted():
    with stream_world() as (repo, net, root, entries):
        for cve, how in (("CVE-2099-10050", "active"), ("CVE-2099-10051", "active"), ("CVE-2099-10052", "none")):
            _put(repo, flaw(cve, vendor="n/a", product="n/a", exploitation=how))
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "4", day="2026-12-24")
        doc, said = run_stream(net, root, entries)
        bare = [[c["id"] for c in x["cves"]] for x in doc["leads"] if not x["product"]]
        assert sorted(bare) == [["CVE-2099-10050"], ["CVE-2099-10051"]], bare
        assert any("1 critical flaws whose record names no product" in h and "CVE-2099-10052" in h for h in doc["holes"]), doc["holes"]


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
        assert mine == {"exploited": ["CVE-2099-10040"], vt.SCORE: ["CVE-2099-10001", "CVE-2099-10002", "CVE-2099-10010"]}, mine
        assert all(bool(c["exploited"]) == (x["rule"] == "exploited") for x in doc["leads"] for c in x["cves"])


def test_a_dead_source_never_stops_a_fire():
    def dead():
        raise vs.SourceError("HTTP 503")

    def hang():
        time.sleep(30)
    with stream_world() as (repo, net, root, entries):
        good_list, good_kev = net.cve_list, net.kev
        net.epss = dead
        doc, said = run_stream(net, root, entries, "2026-12-24T0300Z-intel")
        assert doc["status"] == "ok" and not doc["sources"]["epss"]["ok"] and doc["leads"], "no rule needs EPSS"
        net.cve_list = vs.CveList(root / "none", "file:///nonexistent")
        doc, said = run_stream(net, root, entries)
        assert doc["status"] == "source-unread" and "NOT READ: cve-list" in said and [x["cves"][0]["id"] for x in doc["leads"]] == ["CVE-2099-10007", "CVE-2099-0001"], said
        net.cve_list, net.kev = good_list, hang
        before, vt.KEV_MAX = vt.KEV_MAX, 1
        try:
            doc, said = run_stream(net, root, entries)  # a read that failed is tried again without --again
        finally:
            vt.KEV_MAX = before
        assert doc["status"] == "source-unread" and doc["sources"]["cve-list"]["ok"] and "not done within 1 seconds" in said and any(x["rule"] == "exploited" for x in doc["leads"])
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

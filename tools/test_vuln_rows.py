#!/usr/bin/env python3
"""The rows of the vulnerability stream, their files, their status, and the due findings from the first read to the
entry. No test uses the network. Run: python3 tools/test_vuln_rows.py"""
from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import sys
import tempfile
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merge_state as ms  # noqa: E402
import vuln  # noqa: E402
import vuln_facts as vfa  # noqa: E402
import vuln_feeds as vf  # noqa: E402
import vuln_history as vh  # noqa: E402
import vuln_known as vk  # noqa: E402
import vuln_rows as vw  # noqa: E402
import vuln_rules as vr  # noqa: E402
import vuln_sources as vs  # noqa: E402
import vuln_stream as vt  # noqa: E402
from test_vuln import CRITICAL, LISTING, NAMES, NEXT, NOW, RUN, STATED, commit, flaw, likely, run_stream, stream_world  # noqa: E402

LIST, TODAY, THIRD = vk.shipped(), "2026-12-28", "2026-12-26T0355Z-intel"
V4 = "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"
QUIET = {"say": lambda *a: None}
EXPLOITED, SEVERE = "exploited-in-a-well-known-product", "severe-in-a-well-known-product"
LIKELY, BY_SCORE = "most-severe-and-likely-exploited", "most-severe-over-the-network-without-a-login-or-a-click"  # the second stood in the file until record 0089


def changed(*pairs) -> vr.Rules:
    """The shipped file of rules with other words in it, as an operator would change it."""
    text = vr.RULES.read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in text, a
        text = text.replace(a, b, 1)
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / vr.RULES.name
        path.write_text(text, encoding="utf-8")
        return vr.load_rules(path, vk.shipped().keys)


SHIPPED = vk.shipped_rules()
# The tests below follow a finding from the record to the entry. Most of them use rules that make an entry of a score as well,
# except for a product that updates itself, so that they see both kinds. No line of code changes for that. A test of the
# shipped rules hands in `SHIPPED`.
BOTH = changed((f'when: "{SHIPPED.get(SEVERE)["when"]}"\n    then: "lead"', f'when: "{SHIPPED.get(SEVERE)["when"]} + not group = self-updating"\n    then: "entry"'))
vk.shipped_rules = lambda: BOTH
JUDGE = vr.Judge(BOTH, vk.shipped(), "2026-12-28")
# The shipped rules as an operator would loosen them: the most severe flaws are a lead in any product, without the EPSS value. A GitHub
# advisory without a CVE is on no list and has no EPSS value, so among the shipped rules only exploitation raises it.
ANYWHERE = changed((" + epss >= 0.05", ""))


def rec(cve="CVE-2099-1001", **k) -> dict:
    return {"cve": cve, "state": "PUBLISHED", "title": "A flaw", "published": "2026-12-27", "updated": "2026-12-27", "affected": [{"vendor": "Fortinet", "product": "FortiOS"}],
            "cvss": [[9.8, CRITICAL, "cna"]], "ssvc": None, "ref": "", **k}


def row(cve="CVE-2099-1001", **k) -> dict:
    return {**vw.build(rec(cve), [], TODAY, LIST), **k}


def keys_of(doc) -> set[str]:
    return set().union(*({k} | keys_of(v) for k, v in doc.items())) if isinstance(doc, dict) and doc else set().union(*map(keys_of, doc)) if isinstance(doc, list) and doc else set()


def ids(doc: dict, part: str = "due") -> list[str]:
    return [c if isinstance(c, str) else c["id"] for x in doc[part] for c in x["cves"]]


# --- the row -------------------------------------------------------------------

def test_a_row_has_the_columns_of_the_contract():
    r = vw.build(rec(poc=["ref", "cisa"], ssvc={"exploitation": "active", "automatable": "yes", "impact": "total", "at": "2026-12-26"}, ref="https://vendor.example.org/a",
                     affected=[{"vendor": "Nobody", "product": "Thing"}, {"vendor": "Fortinet, Inc.", "product": "FortiOS"}, {"vendor": "Fortinet", "product": "FortiOS"}]),
                 [{"src": "euvd", "exploited": ["euvd"], "since": "2026-12-25", "score": [7.0, "3.1", "euvd"], "way": "LLR"}], TODAY, LIST)
    assert r == {"id": "CVE-2099-1001", "pub": "2026-12-27", "seen": TODAY, "mod": "2026-12-27", "vendor": "Fortinet, Inc.", "product": "FortiOS", "more": 2, "title": "A flaw", "score": [9.8, "3.1", "cna"],
                 "way": "NNN", "exploited": {"by": ["cisa", "euvd"], "since": "2026-12-25"}, "poc": ["cisa", "ref"], "auto": "yes", "impact": "total", "ref": "https://vendor.example.org/a",
                 "src": ["cve", "euvd"], "known": "network-edge"}, r
    assert list(r) == [k for k in ms.ROW_KEYS if k in r] and "epss" not in r
    bare = vw.build(rec(affected=[{"vendor": "n/a", "product": "n/a"}], cvss=[], title=""), [], TODAY, LIST)
    assert set(bare) == {"id", "pub", "seen", "mod", "src"}, "a key without a value is left out"


def test_the_score_of_a_row_says_whose_it_is_and_the_way_belongs_to_it():
    build = lambda cvss, *marks: vw.build(rec(cvss=cvss), list(marks), TODAY, LIST)  # noqa: E731
    local = "CVSS:3.1/AV:L/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H"
    r = build([[7.3, local, "cna"], [9.3, V4, "cna"], [9.9, CRITICAL, "cisa"]])
    assert r["score"] == [9.3, "4.0", "cna"] and r["way"] == "NNN"
    r = build([[7.3, local, "cna"], [9.9, CRITICAL, "cisa"]])
    assert r["score"] == [7.3, "3.1", "cna"] and r["way"] == "LLR", "the author before CISA, never the highest"
    euvd = {"src": "euvd", "score": [9.1, "3.1", "euvd"], "way": "NLN"}
    assert build([[5.0, local, "cisa"]], euvd)["score"][2] == "cisa" and build([], euvd)["score"] == [9.1, "3.1", "euvd"] and build([], euvd)["way"] == "NLN"
    r = build([[10.0, "AV:N/AC:L/Au:N/C:C/I:C/A:C", "cna"]])
    assert r["score"] == [10.0, "2.0", "cna"] and r["way"] == "NN-"
    assert build([[8.0, local, "cna"]], {"src": "msrc", "score": [9.9, "3.1", "cna"], "way": "NNN"})["score"][0] == 8.0, "the record's own word before a copy of it"


def test_the_product_that_decides_names_the_row_and_no_action_stays():
    office = [{"vendor": "Microsoft", "product": "Microsoft 365 Apps for Enterprise"}, {"vendor": "Microsoft", "product": "Microsoft SharePoint Server 2019"}]
    r = vw.build(rec(affected=office), [], TODAY, LIST)
    assert "SharePoint" in r["product"], "the server names the row, whatever stands first"
    msrc = {"src": "msrc", "no_action": True}
    r = vw.build(rec(affected=office), [msrc], TODAY, LIST)
    assert r["no_action"] is True and JUDGE.raises(r) is None and JUDGE.raises({k: v for k, v in r.items() if k != "no_action"}) == ("entry", SEVERE) and "no_action" in vw.KEYS, "no rule about the list takes what needs nothing done"
    assert vr.Judge(BOTH, LIST, TODAY, {r["id"]: 0.05}).raises(r) == ("lead", LIKELY), "it is a lead when it is likely to be exploited, as in any product"
    assert vw.build(rec(affected=office), [], TODAY, LIST, r)["no_action"] is True, "Microsoft's word came in another read"
    assert "no_action" not in vw.build(rec(affected=office), [{"src": "msrc"}], TODAY, LIST, r), "and Microsoft can take it back"


def test_what_a_source_said_earlier_stays_and_only_the_record_corrects_itself():
    old = vw.build(rec(ssvc={"exploitation": "active", "automatable": "yes", "impact": "total", "at": "2026-12-20"}, poc=["ref"]), [{"src": "msrc", "exploited": ["msrc"]}, {"src": "euvd"}], "2026-12-21", LIST)
    assert old["exploited"] == {"by": ["cisa", "msrc"], "since": "2026-12-20"}
    r = vw.build(rec(updated="2026-12-28"), [], TODAY, LIST, old)
    assert r["exploited"] == {"by": ["msrc"], "since": "2026-12-20"} and "poc" not in r and r["seen"] == "2026-12-21" and r["src"] == ["cve", "euvd", "msrc"], r
    marked = vw.build({"cve": "CVE-2099-1001"}, [{"src": "euvd", "exploited": ["euvd"], "since": "2026-12-27", "mod": "2026-12-28"}], TODAY, LIST, r)
    assert marked["exploited"]["by"] == ["euvd", "msrc"] and marked["score"] == r["score"] and marked["product"] == "FortiOS" and marked["mod"] == r["mod"]
    late = vw.build({"cve": "CVE-2099-1001"}, [{"src": "msrc", "exploited": ["msrc"]}], TODAY, LIST)
    assert late["exploited"] == {"by": ["msrc"], "since": TODAY}, "Microsoft names no day"


def test_a_withdrawn_flaw_keeps_its_row_and_an_advisory_without_a_cve_has_its_own():
    old = row()
    gone = vw.build(rec(state="REJECTED", updated="2026-12-29", affected=[], cvss=[], title=""), [], "2026-12-29", LIST, old)
    assert gone["gone"] == "2026-12-29" and gone["title"] == "A flaw" and JUDGE.raises(gone) is None
    assert vw.build(rec(state="REJECTED"), [], TODAY, LIST) is None
    g, mark = "GHSA-aaaa-bbbb-cccc", {"src": "github", "product": "npm:thing", "title": "t", "score": [9.8, "3.1", "cna"], "way": "NNN", "pub": "2026-12-27", "mod": "2026-12-28"}
    r = vw.build({"cve": g}, [mark], TODAY, LIST)
    assert r["id"] == g and "vendor" not in r and "known" not in r and vr.Judge(ANYWHERE, LIST, TODAY).raises(r) == ("lead", LIKELY) and vw.path_of(r) == "2026/2026-12-27.jsonl"
    assert JUDGE.raises(r) is None and JUDGE.raises({**r, "exploited": {"by": ["euvd"], "since": TODAY}}) == ("lead", "exploited-anywhere"), "on no list and without an EPSS value: the shipped rules raise it only when somebody exploits it"
    assert vw.build({"cve": g}, [{**mark, "gone": "2026-12-28"}], TODAY, LIST) is None and vw.build({"cve": g}, [{**mark, "gone": "2026-12-28"}], TODAY, LIST, r)["gone"] == "2026-12-28"


def test_hostile_text_is_cut_and_carries_no_markup():
    evil = "<script>`x`\x1b[31m\u202e\n" + "A" * 9000
    r = vw.build(rec(title=evil, affected=[{"vendor": evil, "product": evil}]), [], TODAY, LIST)
    assert len(r["title"]) <= 120 and len(r["vendor"]) <= 60 and len(r["product"]) <= 80 and not any(c in vw.line(r) for c in "<>`\x1b\u202e") and vw.line(r).count("\n") == 1


def title_of(text: str) -> str:
    """The title of the row that a record with this title gets, from the raw record on."""
    raw = flaw("CVE-2099-1001")
    raw["containers"]["cna"]["title"] = text
    return vw.build(vs.trim(raw), [], TODAY, LIST).get("title", "")


def test_a_title_keeps_its_comparison_signs():
    for text in ("LocateAndFilter <= 1.7.1 - SQL Injection", "Thing < 2.0 and >= 1.4", "Thing <2.0 and >=1.4 reads a file", "Settings > Users -> Add", "A short one", "3 << 2 >> 1"):
        assert title_of(text) == text, title_of(text)
    assert title_of("Thing <v2.0 and >=v1.4") == "Thing < v2.0 and >=v1.4", "a browser would open a tag at `<v`, so a space goes between"
    assert title_of("Thing <v2.0 and > v1.4") == "Thing < v2.0 and > v1.4", "a range is no tag"


def test_a_title_loses_its_tags_and_no_bracket_can_open_one():
    assert title_of("XSS <script>alert(1)</script> in Thing") == "XSS alert(1) in Thing"
    assert title_of("XSS <img src=x onerror=alert(1)> in Thing <= 1.2") == "XSS in Thing <= 1.2"
    assert title_of("A <b>bold</b> word<br/> and <!-- a remark --> more") == "A bold word and more"
    assert title_of("Read of /api/<id>/x and Map<String,Object> by `name`") == "Read of /api/ id /x and Map String,Object by name", "a placeholder is a word of the sentence"
    for evil in ("<scr<script>ipt>alert(1)</scr</script>ipt>", "a <img src=x onerror=alert(1)", "<<script>>x", "</p", "<!x", "<?x", "<svg/onload=alert(1)>", "<v1 onclick=alert(1)>x",
                 "<a href='>'>x", "<\u200bscript>x</script>", "<\nscript>x", "<" * 300 + "script>", "< script>x</ script>", "<script>=1</script>", "x" * 118 + " <script src=y>"):
        got = title_of(evil)
        assert not re.search(r"<[A-Za-z/!?]", got) and len(got) <= 120, (evil[:40], got)


def test_a_long_title_ends_on_a_whole_word_and_says_that_it_was_cut():
    words = "An attacker can use this flaw in the management page of the product to execute arbitrary commands as the user that runs the service"
    got = title_of(words)
    assert got == "An attacker can use this flaw in the management page of the product to execute arbitrary commands as the user that runs…" and len(got) <= 120, got
    assert title_of("a" * 120) == "a" * 120 and title_of("a " * 59 + "bc") == "a " * 59 + "bc", "what fits is not touched"
    assert title_of("a" * 121) == "a" * 119 + "…" and title_of("Short " + "\u6f0f" * 200) == "Short " + "\u6f0f" * 113 + "…", "one endless word, or a language without spaces"
    assert title_of("x" * 100 + " versions <= 1.7.1.2.3.4") == "x" * 100 + " versions…", "a sign without its number says nothing"
    assert title_of("<b x=1>" * 60 + "word " * 60).endswith("word…") and title_of("word " * 20 + "<b x=1>" * 20) == ("word " * 20).strip(), "only words that are missing count"
    once = title_of(words)
    assert vw.build(rec(title=once), [], TODAY, LIST)["title"] == once, "cut once, not at every read"


# --- when a rule starts ----------------------------------------------------------

def test_a_rule_fires_when_it_starts_and_never_because_it_still_holds():
    calm, hot = row(score=[5.0, "3.1", "cna"]), row(exploited={"by": ["kev"], "since": TODAY})
    assert vw.starts(row(), None, JUDGE) == ("entry", SEVERE) and vw.starts(row(), calm, JUDGE) == ("entry", SEVERE)
    assert vw.starts(row(), row(), JUDGE) is None and vw.starts(row(title="new words"), row(), JUDGE) is None
    assert vw.starts(hot, row(), JUDGE) == ("entry", EXPLOITED) and vw.starts(hot, hot, JUDGE) is None and vw.starts(row(), hot, JUDGE) is None
    other = {k: v for k, v in row(product="Other").items() if k != "known"}
    likely_now = vr.Judge(BOTH, LIST, TODAY, {"CVE-2099-1001": 0.05})
    assert vw.starts(other, None, likely_now) == ("lead", LIKELY) and vw.starts(row(), other, likely_now) == ("entry", SEVERE), "a lead whose record now names a listed product"
    assert vw.starts(other, None, JUDGE) is None and vw.starts(row(), other, JUDGE) == ("entry", SEVERE), "a score alone starts nothing in a product that is not on the list"
    assert vw.starts(other, other, likely_now) is None and vw.starts({**other, "title": "new words"}, other, likely_now) is None, "an EPSS value that came after the row starts nothing: both rows are asked with the value of today"
    assert vw.starts(row(gone=TODAY), None, JUDGE) is None


def test_the_rows_of_one_release_are_one_finding():
    ms_row = lambda cve, product, **k: {**row(cve), "vendor": "Microsoft", "product": product, "known": "operating-systems", "rule_at": TODAY, **k}  # noqa: E731
    rows = [ms_row("CVE-2099-1002", "Windows Server 2022"), ms_row("CVE-2099-1001", "Windows 10 Version 22H2"), ms_row("CVE-2099-1003", "Windows 11", rule_at="2026-12-27"),
            {**row("CVE-2099-1004"), "rule_at": TODAY}, {**row("CVE-2099-1005"), "product": "FortiMail", "known": "mail", "rule_at": TODAY}]
    got = {tuple(f["cves"]): f for f in vw.group(rows, {})}
    assert set(got) == {("CVE-2099-1001", "CVE-2099-1002"), ("CVE-2099-1003",), ("CVE-2099-1004",), ("CVE-2099-1005",)}, "one vendor, one family, one day"
    one = got["CVE-2099-1001", "CVE-2099-1002"]
    import hashlib
    assert one["id"] == "due-" + hashlib.sha256(b"CVE-2099-1001").hexdigest()[:8] and one["family"] == "operating-systems" and one["disposition"] is one["wait"] is None and one["carried"] == 0
    assert set(one) == {"id", "rule", "family", "vendor", "product", "cves", "facts", "refs", "why", "covered_by", "history", "first_day", "carried", "wait", "disposition"}
    shared = "https://vendor.example.org/bulletin-7"
    joined = vw.group([{**r, "ref": shared} for r in rows[3:]], {})
    assert len(joined) == 1 and joined[0]["refs"] == [shared], "one advisory, two families"
    own = "https://vendor.example.org/CVE-2099-1004"
    assert len(vw.group([{**r, "ref": own} for r in rows[3:]], {})) == 2 and len(vw.group([{**r, "ref": "https://vendor.example.org/"} for r in rows[3:]], {})) == 2, "an address of one CVE, or a bare host, joins nothing"
    star = [{**row(f"CVE-2099-{n}"), "vendor": "Commvault", "product": p, "known": "backup", "rule_at": TODAY} for n, p in ((2001, "Command Center"), (2002, "Web Server"), (2003, "Command Center"))]
    assert sorted(f["cves"] for f in vw.group(star, {})) == [["CVE-2099-2001", "CVE-2099-2003"], ["CVE-2099-2002"]], "`*` covers unrelated products"


# --- the status ------------------------------------------------------------------

def test_the_status_is_the_first_line_that_holds():
    event = lambda what, why="score", **k: {"at": "2026-12-27T04:00Z", "run": RUN, "what": what, "why": why, "note": "", "facts": None, **k}  # noqa: E731
    r, i = row(rule="first"), "CVE-2099-1001"
    for events, held, waits, want in (([event("dropped", "gate")], {i}, {i}, ("entry", "first")), ([event("dropped", "gate")], set(), {i}, ("lead", "first")),
                                      ([event("lead", "critical")], set(), set(), ("lead", "first")), ([event("lead", "critical", rule="first"), event("admitted", "exploited", rule="second")], set(), set(), ("lead", "second")),
                                      ([event("dropped", "gate"), event("returned", "exploited", rule="came-back")], set(), set(), ("lead", "came-back")), ([event("lead"), event("dropped", "gate")], set(), set(), ("dropped", "first")),
                                      ([event("lead"), event("dropped", "gate"), event("exploited", "kev")], set(), set(), ("dropped", "first")), ([], set(), set(), ("tracked", "first"))):
        assert vw.status(r, events, held, waits) == want, (events, held, waits)
    assert vw.status(row(), [], set(), set()) == ("tracked", None)


# --- the files -------------------------------------------------------------------

def test_the_file_follows_from_the_day_and_equal_rows_write_no_byte():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / vw.FOLDER
        rows = [row("CVE-2099-10000"), row("CVE-2099-9999"), row("CVE-2024-1001", pub="2024-03-05"), row("CVE-2099-7000", pub=vw.FIRST_DAY), row("GHSA-aaaa-bbbb-cccc")]
        assert vw.write(root, rows) == ["2026/2026-11-27.jsonl", "2026/2026-12-27.jsonl", "older/2024-03.jsonl"]
        assert [json.loads(x)["id"] for x in (root / "2026/2026-12-27.jsonl").read_text(encoding="utf-8").splitlines()] == ["CVE-2099-9999", "CVE-2099-10000", "GHSA-aaaa-bbbb-cccc"], "by number"
        assert vw.write(root, list(reversed(rows))) == [] and vw.check(root) == []
        have, bad = vw.load(root)
        assert have == {r["id"]: r for r in rows} and not bad and set(vw.load(root, "2026-12-01")[0]) == {"CVE-2099-10000", "CVE-2099-9999", "CVE-2024-1001", "GHSA-aaaa-bbbb-cccc"}
        assert vw.write(root, [row("CVE-2099-9999", mod="2026-12-01", title="older")]) == [], "a row on file whose record is newer stays"
        for f in root.rglob("*.jsonl"):
            text = f.read_text(encoding="utf-8")
            assert ms.merge_cve_rows(text, text, text) == text, "a merge writes the same bytes"


def test_a_damaged_line_costs_one_row_and_a_message():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / vw.FOLDER
        vw.write(root, [row("CVE-2099-1001"), row("CVE-2099-1002"), row("CVE-2099-1003")])
        path = root / "2026/2026-12-27.jsonl"
        lines = path.read_text(encoding="utf-8").splitlines()
        path.write_text("\n".join([lines[0], lines[1][:40], lines[2], '{"id":"CVE-2099-1004","pub":7}', "[]"]) + "\n", encoding="utf-8")
        have, bad = vw.load(root)
        assert set(have) == {"CVE-2099-1001", "CVE-2099-1003"} and len(bad) == 3 and "line 2" in bad[0], bad
        assert len(vw.check(root)) == 3
        assert vw.load(root / "nowhere") == ({}, [])


def test_the_check_names_every_kind_of_fault():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / vw.FOLDER
        (root / "2026").mkdir(parents=True)
        (root / "older").mkdir()
        (root / "2026/2026-12-27.jsonl").write_text(vw.line(row("CVE-2099-3000")) + vw.line(row("CVE-2099-2000", epss=0.1)), encoding="utf-8")
        (root / "older/2026-12.jsonl").write_text(vw.line(row("CVE-2099-3000")), encoding="utf-8")
        said = "\n".join(vw.check(root))
        assert "unknown keys: epss" in said and "not in the order" in said and "belongs into 2026/2026-12-27.jsonl" in said and "stands in 2026/2026-12-27.jsonl as well" in said, said


# --- from the sources to the entry ---------------------------------------------------

def forti(cve, product="FortiOS", **k) -> dict:
    return flaw(cve, vendor="Fortinet", product=product, **k)


def entry(name, run, cves, block=(), **k) -> dict:
    return {"id": f"{run[:10]}/{name}", "run_id": run, "affected_products": [], "cves": [{"id": c, "status": k.pop("status", [])} for c in cves],
            **({"rule_admission": {"ids": list(block), "rule": "score", "family": "network-edge", "computed_at": "2026-12-24T12:00Z"}} if block else {}), **k}


def quiet(doc, root, run, entries) -> int:
    """Drops every open lead and closes."""
    for x in doc["leads"]:
        if not x["disposition"]:
            vt.drop(run, root, x["id"], "gate", "x", **QUIET)
    return vt.close(run, root, entries, **QUIET)


def state_of(root) -> dict:
    return json.loads((root / "state" / "cve_stream.json").read_text(encoding="utf-8"))


def test_from_the_record_to_the_entry_nothing_is_lost_or_doubled():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001"), forti("CVE-2099-50002", "FortiProxy"))
        doc, said = run_stream(net, root, entries)
        work = root / "work" / RUN
        assert len(doc["due"]) == 1 and doc["due"][0]["cves"] == ["CVE-2099-50001", "CVE-2099-50002"] and "50001" not in json.dumps(doc["leads"]), doc["due"]
        due = doc["due"][0]["id"]
        assert "DUE FINDINGS" in said and due in said and not (root / "state").exists(), "a fire writes the store when it closes"
        text = (work / "slice.S8.md").read_text(encoding="utf-8")
        assert text.index(f"**{due}**") < text.index("**L01**") < text.index("## Read state") and "9.8 (CVSS 3.1, the record's author)" in text and "- euvd: read" in text and len(text.encode()) <= vt.SLICE_MAX
        (root / "sources").mkdir()
        (root / "sources" / "sources.json").write_text(json.dumps({"sources": [{"id": "enisa-euvd"}, {"id": "github-advisory"}, {"id": "else"}]}), encoding="utf-8")
        doc, _ = run_stream(net, root, entries, again=True)
        assert [(x["id"], x["probe"]["state"]) for x in json.loads((work / "slice.S8.json").read_text(encoding="utf-8"))] == [("enisa-euvd", "read"), ("github-advisory", "read")]
        # open: exit 1 and the finding waits
        heard = []
        for x in doc["leads"]:
            if not x["disposition"]:
                vt.drop(RUN, root, x["id"], "gate", "x", **QUIET)
        assert vt.close(RUN, root, entries, say=heard.append) == 1 and f"NO DISPOSITION {due}" in "\n".join(heard) and "vuln.py due" in "\n".join(heard)
        # an entry that has the flaws and not the id does not count, one with the id does
        heard.clear()
        assert vt.close(RUN, root, [*entries, entry("forti", RUN, ["CVE-2099-50001", "CVE-2099-50002"])], say=heard.append) == 1 and "does not name" in "\n".join(heard)
        entries.append(entry("forti", RUN, ["CVE-2099-50001", "CVE-2099-50002"], [due]))
        assert vt.close(RUN, root, entries, **QUIET) == 0
        first = {f: f.read_bytes() for f in root.joinpath("state").rglob("*") if f.is_file()}
        assert vt.close(RUN, root, entries, **QUIET) == 0 and {f: f.read_bytes() for f in root.joinpath("state").rglob("*") if f.is_file()} == first, "a second close writes the same bytes"
        rows, bad = vw.load(root / vw.FOLDER)
        history = vh.load(root / vh.PUBLIC)
        assert not bad and rows["CVE-2099-50001"]["rule"] == SEVERE and rows["CVE-2099-10008"].get("rule") is None and vw.check(root / vw.FOLDER) == []
        assert [(e["what"], e["why"]) for e in history["CVE-2099-50001"]] == [("admitted", "score")] and state_of(root)["due"][0]["disposition"] == "entry:2026-12-24/forti"
        assert vw.status(rows["CVE-2099-50001"], history["CVE-2099-50001"], {"CVE-2099-50001"}, set()) == ("entry", SEVERE)
        # nothing new: the watch and the next fire bring none of it again
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=9), **QUIET) is True
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert not doc["due"] and not doc["leads"] and doc["rows"] == 0, (doc["due"], doc["leads"])
        assert "priority" not in keys_of(doc) | keys_of(state_of(root)) | keys_of(list(rows.values()))


def test_a_watch_finds_it_and_the_next_fire_gets_it_once():
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        commit(repo, "2026-12-25", forti("CVE-2099-50001"))
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=8), **QUIET) is True
        state = state_of(root)
        assert [(d["run_id"], d["disposition"], d["carried"]) for d in state["due"]] == [("2026-12-25T0400Z-watch", None, 0)] and state["reads"][0]["due"] == 1 and vw.load(root / vw.FOLDER)[0]["CVE-2099-50001"]
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=7), **QUIET) is True and len(state_of(root)["due"]) == 1
        # a second flaw of the same release on the same day joins it
        commit(repo, "2026-12-25", forti("CVE-2099-50002"))
        doc, _ = run_stream(net, root, entries, "2026-12-25T1155Z-intel", NOW)
        assert [d["cves"] for d in doc["due"]] == [["CVE-2099-50001", "CVE-2099-50002"]] and doc["due"][0]["id"] == state["due"][0]["id"]
        entries.append(entry("forti", "2026-12-25T1155Z-intel", ["CVE-2099-50001", "CVE-2099-50002"], [doc["due"][0]["id"]]))
        assert vt.close("2026-12-25T1155Z-intel", root, entries, **QUIET) == 0 and len(state_of(root)["due"]) == 1
        assert [e["what"] for e in vh.load(root / vh.PUBLIC)["CVE-2099-50001"]] == ["admitted"], "admitted once"


def test_twenty_findings_give_eight_now_exploited_first_and_the_rest_later():
    with stream_world() as (repo, net, root, entries):
        # 20 products of a vendor that the list names with `*` are 20 findings
        commit(repo, "2026-12-24", *(flaw(f"CVE-2099-6{n:04}", vendor="Commvault", product=f"Module {chr(97 + n)}", exploitation="active" if n in (17, 19) else "none") for n in range(20)))
        doc, said = run_stream(net, root, entries)
        assert len(doc["due"]) == 8 and len(doc["due_carried"]) == 12 and doc["due_cap"] == 8 and "12 due findings carried over" in said
        assert [d["rule"] for d in doc["due"]] == [EXPLOITED] * 2 + [SEVERE] * 6 and {"CVE-2099-60017", "CVE-2099-60019"} == set(ids(doc)[:2])
        for d in doc["due"]:
            entries.append(entry(d["id"], RUN, d["cves"], [d["id"]], status=["exploited"]))
        assert quiet(doc, root, RUN, entries) == 0
        seen, runs = set(ids(doc)), ((NEXT, 0, 8, 4, [1] * 8, [2] * 4), (THIRD, 1, 4, 0, [2] * 4, []))
        for run, later, now_due, left, carried, more in runs:
            doc, _ = run_stream(net, root, entries, run, NOW + timedelta(days=later))
            assert (len(doc["due"]), len(doc["due_carried"]), [d["carried"] for d in doc["due"]], [d["carried"] for d in doc["due_carried"]]) == (now_due, left, carried, more)
            assert not seen & set(ids(doc))
            again, _ = run_stream(net, root, entries, run, NOW + timedelta(days=later), again=True)
            assert [d["carried"] for d in again["due_carried"]] == more, "a second call of one fire counts no further"
            seen |= set(ids(doc))
            for d in doc["due"]:
                entries.append(entry(d["id"], run, d["cves"], [d["id"]]))
            assert vt.close(run, root, entries, **QUIET) == 0
        assert len(seen) == 20


def test_the_three_words_of_an_agent():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001"), forti("CVE-2099-50002"), flaw("CVE-2099-50003", vendor="Commvault", product="Web Server"), flaw("CVE-2099-50004", vendor="GitLab", product="GitLab"))
        entries.append(entry("part", "2026-12-23T0355Z-intel", ["CVE-2099-50001"]))
        doc, _ = run_stream(net, root, entries)
        by = {d["vendor"]: d for d in doc["due"]}
        say = []
        word = lambda d, w, note="a line", held=entries, run=RUN: vt.settle(run, root, d["id"], w, note, held, NAMES, NOW, say=say.append)  # noqa: E731
        assert by["Fortinet"]["covered_by"] == ["2026-12-23/part"], "an entry holds a part: the rest is an update"
        assert word(by["Fortinet"], "covered") == 2 and "CVE-2099-50002" in say[-1], "refused while a CVE is missing"
        assert word(by["Fortinet"], "boring") == 2 and word(by["Fortinet"], "wait", " ") == 2 and word({"id": "due-00000000"}, "wait") == 2
        assert vt.drop(RUN, root, by["Fortinet"]["id"], "gate", "x", say=say.append) == 2 and "gets an entry" in say[-1], "no word for not relevant"
        assert word(by["Fortinet"], "covered", held=[*entries, entry("rest", NEXT, ["CVE-2099-50002"])]) == 0
        assert word(by["Commvault"], "wait", "the vendor's page asks for a login") == 0 and word(by["GitLab"], "mismatch", "the record is about GitLab Pages for Example") == 0
        doc = json.loads(vt.path_of(root, RUN).read_text(encoding="utf-8"))
        lead = doc["leads"][-1]
        assert lead["from_due"] == by["GitLab"]["id"] and lead["cves"][0]["id"] == "CVE-2099-50004" and lead["disposition"] is None and lead["rule"] == SEVERE
        assert run_stream(net, root, entries, again=True)[0]["leads"][-1]["id"] == lead["id"] or lead["id"] in {x["id"] for x in doc["leads"]}, "a second call keeps the lead"
        doc = json.loads(vt.path_of(root, RUN).read_text(encoding="utf-8"))
        assert {d["vendor"]: d["disposition"] for d in doc["due"]} == {"Fortinet": "covered", "Commvault": "wait", "GitLab": "mismatch"}
        assert quiet(doc, root, RUN, entries) == 0
        history, rows = vh.load(root / vh.PUBLIC), vw.load(root / vw.FOLDER)[0]
        assert [e["what"] for e in history["CVE-2099-50004"]] == ["lead", "dropped"] and rows["CVE-2099-50004"]["rule"] == SEVERE and [e["what"] for e in history["CVE-2099-50003"]] == ["admitted"]
        # it comes again, behind the fresh one, until somebody can cite a page
        commit(repo, "2026-12-25", forti("CVE-2099-50009"))
        doc, said = run_stream(net, root, entries, NEXT, NOW)
        assert ids(doc) == ["CVE-2099-50009", "CVE-2099-50003"] and doc["due"][1]["wait"]["tried"].startswith("the vendor's page") and "no page to cite since" in said
        late = NOW + timedelta(days=15)
        assert vt.gaps(doc["due"], NOW) == [] and len(vt.gaps(doc["due"], late)) == 1 and by["Commvault"]["id"] in vt.gaps(doc["due"], late)[0]


def test_a_mismatch_that_waits_stays_a_lead_and_a_carried_lead_can_become_due():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", flaw("CVE-2099-50004", vendor="GitLab", product="GitLab"), forti("CVE-2099-50001", score=6.0, exploitation="poc"))
        doc, _ = run_stream(net, root, entries)
        assert vt.settle(RUN, root, doc["due"][0]["id"], "mismatch", "another product", entries, NAMES, NOW, **QUIET) == 0
        for x in json.loads(vt.path_of(root, RUN).read_text(encoding="utf-8"))["leads"]:
            if not x["disposition"]:
                vt.drop(RUN, root, x["id"], "carried" if x["cves"][0]["id"][9:14] in ("50004", "50001") else "gate", "x", **QUIET)
        assert vt.close(RUN, root, entries, **QUIET) == 0 and state_of(root)["carried_over"]["ids"] == ["CVE-2099-50001", "CVE-2099-50004"]
        commit(repo, "2026-12-25", forti("CVE-2099-50001", score=6.0, exploitation="active", at="2026-12-25"))
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert ids(doc, "leads") == ["CVE-2099-50004"] and doc["leads"][0]["carried_from"] == RUN and ids(doc) == ["CVE-2099-50001"], (doc["leads"], doc["due"])
        vt.close(NEXT, root, entries, **QUIET)
        state = state_of(root)
        assert state["carried_over"]["ids"] == ["CVE-2099-50004"] and "CVE-2099-50001" not in {c["id"] for x in state["leads"] for c in x["cves"]}, "it waits once, as a finding"


def test_an_entry_that_says_it_all_leaves_nothing_due():
    with stream_world() as (repo, net, root, entries):
        entries += [entry("one", "2026-12-23T0355Z-intel", ["CVE-2099-50001"]), entry("two", "2026-12-23T0355Z-intel", ["CVE-2099-50002"]), entry("three", "2026-12-23T0355Z-intel", ["CVE-2099-50003"], status=["exploited"])]
        commit(repo, "2026-12-24", forti("CVE-2099-50001"), flaw("CVE-2099-50002", vendor="Commvault", product="Web Server", exploitation="active"), flaw("CVE-2099-50003", vendor="GitLab", product="GitLab", exploitation="active"))
        doc, _ = run_stream(net, root, entries)
        got = {d["cves"][0]: (d["disposition"], d["covered_by"]) for d in doc["due"]}
        assert got == {"CVE-2099-50002": (None, ["2026-12-23/two"]), "CVE-2099-50003": ("covered", ["2026-12-23/three"])}, got
        entries[2]["updates"], entries[2]["rule_admission"] = [{"run_id": RUN, "type": "update", "internal": True}], {"ids": [next(d["id"] for d in doc["due"] if not d["disposition"])]}
        assert quiet(doc, root, RUN, entries) == 0 and {d["disposition"] for d in state_of(root)["due"]} == {"covered", "update:2026-12-23/two"}


def test_a_dropped_flaw_that_meets_the_entry_rule_is_admitted_with_its_history():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001", score=6.0, exploitation="poc"))
        doc, _ = run_stream(net, root, entries)
        lead = next(x for x in doc["leads"] if x["cves"][0]["id"] == "CVE-2099-50001")
        assert lead["rule"] == "public-exploit-for-a-well-known-product" and quiet(doc, root, RUN, entries) == 0
        commit(repo, "2026-12-25", forti("CVE-2099-50001", score=6.0, exploitation="active", at="2026-12-25"))
        doc, said = run_stream(net, root, entries, NEXT, NOW)
        assert ids(doc) == ["CVE-2099-50001"] and not doc["leads"] and [e["what"] for e in doc["due"][0]["history"]] == ["dropped", "lead"] and "dropped before by " + RUN in said
        vt.close(NEXT, root, entries, **QUIET)
        rows, history = vw.load(root / vw.FOLDER)[0], vh.load(root / vh.PUBLIC)
        assert [(e["what"], e["why"]) for e in history["CVE-2099-50001"]] == [("lead", "public-exploit"), ("dropped", "gate"), ("admitted", "exploited")]
        assert vw.status(rows["CVE-2099-50001"], history["CVE-2099-50001"], set(), set()) == ("lead", EXPLOITED) and rows["CVE-2099-50001"]["rule"] == "public-exploit-for-a-well-known-product", "the rule it met first stays"


def test_a_score_that_did_not_change_brings_no_drop_back():
    fact = {"score": 7.4, "by": "cna", "cisa": None, "auto": None, "impact": None, "kev": None, "scored": False}
    drop = lambda i: {"id": i, "events": [{"at": "2026-12-24T05:00Z", "run": RUN, "what": "dropped", "why": "borderline", "note": "x", "facts": fact}], "name": "n"}  # noqa: E731
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", flaw("CVE-2099-50001", vendor="Nobody", product="Thing"), flaw("CVE-2099-50002", vendor="Nobody", product="Thing", score=7.4))
        likely(net, "CVE-2099-50001", "CVE-2099-50002")
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        (root / vh.PUBLIC).write_text("".join(json.dumps(drop(i)) + "\n" for i in ("CVE-2099-50001", "CVE-2099-50002")), encoding="utf-8")
        raw = flaw("CVE-2099-50001", vendor="Nobody", product="Thing")
        raw["containers"]["cna"]["title"] = "Another title"
        commit(repo, "2026-12-25", raw, flaw("CVE-2099-50002", vendor="Nobody", product="Thing", score=9.8))
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert ids(doc, "leads") == ["CVE-2099-50002"] and doc["leads"][0]["returned"] == "critical", doc["leads"]


def test_a_flaw_exploited_after_it_was_due_is_due_again_and_says_so():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001"), flaw("CVE-2099-50003", vendor="GitLab", product="GitLab"))
        doc, _ = run_stream(net, root, entries)
        assert [d["why"] for d in doc["due"]] == [None, None]
        first = {d["vendor"]: d["id"] for d in doc["due"]}
        entries.append(entry("forti", RUN, ["CVE-2099-50001"], [first["Fortinet"]]))
        vt.settle(RUN, root, first["GitLab"], "wait", "no page", entries, NAMES, NOW, **QUIET)
        assert quiet(doc | {"leads": []}, root, RUN, entries) in (0, 1)
        day = vw.load(root / vw.FOLDER)[0]["CVE-2099-50001"]["rule_at"]
        commit(repo, "2026-12-25", *(forti(f"CVE-2099-5000{n}", exploitation="active", at="2026-12-25") if n == 1 else flaw("CVE-2099-50003", vendor="GitLab", product="GitLab", exploitation="active", at="2026-12-25") for n in (1, 3)))
        doc, said = run_stream(net, root, entries, NEXT, NOW)
        by = {d["vendor"]: d for d in doc["due"]}
        why = f"already due on {day}, due again by the rule {EXPLOITED}: append an update to 2026-12-24/forti"
        assert by["Fortinet"]["why"] == why and by["Fortinet"]["id"] == first["Fortinet"] and why in said and f"  - why: {why}" in (root / "work" / NEXT / "slice.S8.md").read_text(encoding="utf-8"), by
        assert by["GitLab"]["why"] is None, "it still waits, so it is the first finding"
        vt.settle(NEXT, root, by["GitLab"]["id"], "wait", "no page", entries, NAMES, NOW, **QUIET)
        for x in doc["leads"]:
            vt.drop(NEXT, root, x["id"], "gate", "x", **QUIET) if not x["disposition"] else None
        heard = []
        entries[-1]["updates"] = [{"run_id": NEXT, "type": "improvement", "internal": True}]
        assert vt.close(NEXT, root, entries, say=heard.append) == 1 and "does not call CVE-2099-50001 exploited" in "\n".join(heard), "the block of the first finding is no answer to the second"
        entries[-1]["cves"][0]["status"] = ["exploited"]
        assert vt.close(NEXT, root, entries, **QUIET) == 0 and next(d["disposition"] for d in state_of(root)["due"] if d["vendor"] == "Fortinet") == "update:2026-12-24/forti"
        assert [(e["what"], e["why"]) for e in vh.load(root / vh.PUBLIC)["CVE-2099-50001"]] == [("admitted", "score"), ("admitted", "exploited")]


def small_list(*lines) -> vk.Known:
    """One group, and the two that the shipped rules or `BOTH` name."""
    text = 'schema: 1\ngroups:\n  - key: "edge"\n    name: "Edge"\n    products:\n' + "".join(f'      - "{x}"\n' for x in lines)
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "list.yaml"
        path.write_text(text, encoding="utf-8")
        return vk.load_list(path)


def test_an_edited_list_raises_nothing_old():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001", score=9.8, vector=CRITICAL.replace("PR:N", "PR:L")))
        empty = small_list("GitLab | gitlab")
        doc, _ = run_stream(net, root, entries, products=empty)
        assert "50001" not in json.dumps(doc["leads"]) + json.dumps(doc["due"]) and quiet(doc, root, RUN, entries) == 0
        raw = forti("CVE-2099-50001", score=9.8, vector=CRITICAL.replace("PR:N", "PR:L"))
        raw["containers"]["cna"]["title"] = "Another title"
        commit(repo, "2026-12-25", raw, forti("CVE-2099-50002"))
        doc, _ = run_stream(net, root, entries, NEXT, NOW, products=small_list("GitLab | gitlab", "Fortinet | fortios"))
        assert ids(doc) == ["CVE-2099-50002"], "the old flaw is on the list now, and that is no news"
        vt.close(NEXT, root, entries, **QUIET)
        assert vw.load(root / vw.FOLDER)[0]["CVE-2099-50001"]["known"] == "edge"


def test_a_source_that_fails_keeps_its_place_and_the_stream_goes_on():
    def dead(cursor, now, limit=30):
        asked.append(cursor)
        raise vs.SourceError("HTTP 403")
    with stream_world() as (repo, net, root, entries):
        asked = []
        commit(repo, "2026-12-24", forti("CVE-2099-50001"))
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        at = state_of(root)["cursor"]["euvd"]
        good = dict(net.feeds)
        net.feeds = dict.fromkeys(vt.FEEDS, dead)
        for run, later, holes in ((NEXT, 0, {"euvd", "msrc"}), (THIRD, 1, {"euvd", "msrc"}), ("2026-12-27T0355Z-intel", 2.1, {"euvd", "msrc", "github"})):
            doc, said = run_stream(net, root, entries, run, NOW + timedelta(days=later))
            assert doc["status"] == "ok" and {h.split()[0] for h in doc["holes"] if "could not be read" in h} == holes, (run, doc["holes"])
            vt.close(run, root, entries, **QUIET)
            assert {state_of(root)["cursor"][k] for k in vt.FEEDS} == {at}, "GitHub's silence is a hole after 48 hours, the cursor stays at once"
        assert set(asked) == {at}
        net.feeds = {**good, "euvd": lambda cursor, now, limit=30: {"CVE-2099-10008": {"src": "euvd", "exploited": ["euvd"], "since": "2026-12-26"}}}
        doc, _ = run_stream(net, root, entries, "2026-12-28T0355Z-intel", NOW + timedelta(days=3))
        assert [(x["cves"][0]["id"], x["rule"]) for x in doc["leads"]] == [("CVE-2099-10008", "exploited-anywhere")], doc["leads"]


def raising(exc):
    def read(cursor, now, limit=30):
        raise exc
    return read


def test_a_source_out_of_reach_is_no_failure_and_keeps_the_time_of_the_watch():
    away = vf.NotReachable("GitHub: not reachable from this place, its proxy allows only the session's own repositories")
    with stream_world() as (repo, net, root, entries):
        good = net.feeds["github"]
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        # a fire reads, a watch reads GitHub before that fire closes, the fire keeps the time of the watch
        net.feeds["github"] = raising(away)
        doc, said = run_stream(net, root, entries, NEXT, NOW)
        mine = doc["sources"]["github"]
        assert mine["state"] == "unreachable" and mine["ok"] is False and "not reachable from this place" in mine["error"] and mine["read_at"] == "2026-12-24T12:00:00Z" and "unread_since" not in mine
        assert "NOT READ" not in said and "github: not reachable from this place, the watch reads it. Last good read 2026-12-24T12:00:00Z" in said and not any("github" in h for h in doc["holes"]) and doc["status"] == "ok"
        text = (root / "work" / NEXT / "slice.S8.md").read_text(encoding="utf-8")
        assert "- github: not reachable from this place" in text and "NOT READ" not in text
        net.feeds["github"] = good
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(hours=1), **QUIET) is True
        at = state_of(root)["cursor"]["github"]
        assert at > mine["read_at"] and state_of(root)["sources"]["github"] == {"read_at": at, "ok": True}
        vt.close(NEXT, root, entries, **QUIET)
        state = state_of(root)
        assert state["sources"]["github"]["read_at"] == at == state["cursor"]["github"] and state["sources"]["github"]["state"] == "unreachable", state["sources"]
        # fires alone for ten days with no watch: silence in the fire, a finding in the check
        net.feeds["github"] = raising(away)
        run, late = "2026-12-29T0355Z-intel", NOW + timedelta(days=4)
        assert vt.unread(state) == []
        doc, said = run_stream(net, root, entries, run, late)
        assert not any("github" in h for h in doc["holes"]) and "NOT READ" not in said and doc["sources"]["github"]["read_at"] == at
        vt.close(run, root, entries, **QUIET)
        found = vt.unread(state_of(root))
        assert len(found) == 1 and found[0].startswith(f"github was read nowhere since {at}"), found


def test_a_used_up_limit_says_until_when_and_counts_as_unread():
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        for until, words in (("2026-12-25T13:00:00Z", "until 2026-12-25T13:00:00Z"), ("", "does not say until when")):
            net.feeds["github"] = raising(vf.RateLimited(f"GitHub: the limit of calls is used up{' until ' + until if until else ', GitHub does not say until when'}", until))
            doc, said = run_stream(net, root, entries, NEXT, NOW, again=not until)
            mine = doc["sources"]["github"]
            assert (mine["state"], mine["until"], mine["ok"], mine["read_at"]) == ("limited", until, False, "2026-12-24T12:00:00Z") and "NOT READ: github" in said and words in said
            assert doc["cursor"]["github"] == "2026-12-24T12:00:00Z"
        vt.close(NEXT, root, entries, **QUIET)
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(days=4), **QUIET) is True
        state = state_of(root)
        assert state["sources"]["github"]["state"] == "limited" and any("github could not be read" in h for h in state["holes"]) and len(vt.unread(state)) == 1


def test_any_other_failure_is_as_before_and_a_source_never_read_has_a_start():
    with stream_world() as (repo, net, root, entries):
        net.feeds["github"] = raising(vs.SourceError("HTTP 500"))
        doc, said = run_stream(net, root, entries)
        mine = doc["sources"]["github"]
        assert mine["state"] == "failed" and mine["read_at"] is None and mine["unread_since"] and "NOT READ: github: HTTP 500" in said and any(h.startswith("github could not be read") for h in doc["holes"])
        quiet(doc, root, RUN, entries)
        assert vt.unread(state_of(root)) == [], "three days are given"
        doc, _ = run_stream(net, root, entries, "2026-12-29T0355Z-intel", NOW + timedelta(days=4))
        assert doc["sources"]["github"]["unread_since"] == mine["unread_since"]
        vt.close("2026-12-29T0355Z-intel", root, entries, **QUIET)
        with command_root() as out:
            (out / "state").mkdir()
            (out / "state" / "cve_stream.json").write_bytes((root / "state" / "cve_stream.json").read_bytes())
            code, text = heard("check")
            assert code == 1 and "github was read nowhere since" in text, text


def test_the_place_in_the_list_moves_only_with_the_rows():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001"))
        doc, _ = run_stream(net, root, entries)
        (root / "work" / RUN / vt.ROWS).unlink()
        heard = []
        assert vt.close(RUN, root, entries, say=heard.append) == 2 and "rows would be lost" in heard[0] and not (root / "state").exists()
        # an unread list raises what the catalogue knows, writes no row and keeps every place
        good, net.cve_list = net.cve_list, vs.CveList(root / "none", "file:///nonexistent")
        kev = {**net.kev(), "CVE-2099-50001": {"added": "2026-12-24", "vendor": "Fortinet", "product": "FortiOS", "title": "t"}}
        net.kev = lambda: kev
        doc, _ = run_stream(net, root, entries, again=True)
        assert doc["status"] == "source-unread" and doc["rows"] == 0 and set(doc["cursor"]) == {"from"}
        assert not doc["due"] and "CVE-2099-50001" in ids(doc, "leads"), "without the record nobody knows how old the flaw is: the day of the listing is no age, so it is a lead"
        entries.append(entry("forti", RUN, ["CVE-2099-50001"], status=["exploited"]))
        quiet(doc, root, RUN, entries)
        net.cve_list = good
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert not [d for d in doc["due"] if "CVE-2099-50001" in d["cves"] and not str(d["disposition"]).startswith("covered")] and vt.close(NEXT, root, entries, **QUIET) in (0, 1) and "CVE-2099-50001" in vw.load(root / vw.FOLDER)[0], "its row comes with the next good read, the finding does not come twice"


def test_an_advisory_that_gets_a_cve_later_is_the_same_flaw():
    g = "GHSA-aaaa-bbbb-cccc"
    mark = {"src": "github", "product": "npm:thing", "title": "t", "score": [9.8, "3.1", "cna"], "way": "NNN", "pub": "2026-12-24", "mod": "2026-12-24"}
    with stream_world() as (repo, net, root, entries):
        net.feeds["github"] = lambda cursor, now, limit=30: {g: mark}
        doc, _ = run_stream(net, root, entries, rules=ANYWHERE)
        assert g in ids(doc, "leads") and quiet(doc, root, RUN, entries) == 0 and vh.load(root / vh.PUBLIC)[g]
        net.feeds["github"] = lambda cursor, now, limit=30: {"CVE-2099-50001": {"src": "github", "ghsa": [g], "pub": "2026-12-24", "mod": "2026-12-25"}}
        commit(repo, "2026-12-25", flaw("CVE-2099-50001", vendor="Nobody", product="thing"), flaw("CVE-2099-50009", vendor="Nobody", product="another thing"))
        doc, _ = run_stream(net, root, entries, NEXT, NOW, rules=ANYWHERE)
        assert "CVE-2099-50001" not in ids(doc, "leads") and "CVE-2099-50009" in ids(doc, "leads"), "a fire judged it under its first id"
        vt.close(NEXT, root, entries, **QUIET)
        rows = vw.load(root / vw.FOLDER)[0]
        assert rows[g]["same_as"] == "CVE-2099-50001" and "CVE-2099-50001" in rows


def test_a_withdrawn_or_excluded_finding_ends_and_an_exploited_one_is_never_excluded():
    rule = [{"id": "no-forti", "name": "Example exclusion", "match": ["FortiOS"], "effect": "drop", "review_by": "2099-01-01"}]
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001"), flaw("CVE-2099-50002", vendor="GitLab", product="GitLab"))
        doc, _ = run_stream(net, root, entries, scope=rule)
        assert {d["vendor"]: d["disposition"] for d in doc["due"]} == {"Fortinet": "scope", "GitLab": None}
        for x in doc["leads"]:
            vt.drop(RUN, root, x["id"], "gate", "x", **QUIET) if not x["disposition"] else None
        vt.close(RUN, root, entries, **QUIET)
        assert [(e["what"], e["why"]) for e in vh.load(root / vh.PUBLIC)["CVE-2099-50001"]] == [("admitted", "score"), ("dropped", "scope")]
        raw = flaw("CVE-2099-50002", vendor="GitLab", product="GitLab")
        raw["cveMetadata"]["state"] = "REJECTED"
        commit(repo, "2026-12-25", raw, forti("CVE-2099-50001", exploitation="active", at="2026-12-25"))
        doc, _ = run_stream(net, root, entries, NEXT, NOW, scope=rule)
        assert {d["vendor"]: d["disposition"] for d in doc["due"]} == {"Fortinet": None, "GitLab": "withdrawn"}, doc["due"]


def test_the_seed_brings_rows_and_no_finding_and_the_next_read_goes_on():
    with stream_world() as (repo, net, root, entries):
        doc, _ = run_stream(net, root, entries)
        quiet(doc, root, RUN, entries)
        state, history = state_of(root), (root / vh.PUBLIC).read_bytes()
        shutil.rmtree(root / vw.FOLDER)
        old = {**{k: v for k, v in state.items() if k != "due"}, "version": 1, "unknown_vendors": [], "cursor": {k: v for k, v in state["cursor"].items() if k not in vt.FEEDS}}
        (root / "state" / "cve_stream.json").write_text(json.dumps(old), encoding="utf-8")  # as the release finds it
        commit(repo, "2026-12-25", forti("CVE-2099-50001"))
        said = []
        assert vt.seed(root, net, JUDGE, NOW - timedelta(hours=2), 2, False, say=said.append) == 0, said
        rows, _ = vw.load(root / vw.FOLDER)
        now_state = state_of(root)
        assert "CVE-2099-10001" in rows and "CVE-2099-50001" not in rows and not any("rule" in r for r in rows.values()), "the list as the last read saw it"
        assert now_state["version"] == 2 and now_state["cursor"]["commit"] == state["cursor"]["commit"] and now_state["leads"] == state["leads"] and set(vt.FEEDS) <= set(now_state["cursor"]) and (root / vh.PUBLIC).read_bytes() == history
        assert vt.seed(root, net, JUDGE, NOW, 2, False, say=said.append) == 2 and "--resume" in said[-1]
        gone = root / vw.FOLDER / vw.path_of(rows["CVE-2099-10001"])
        before = gone.read_bytes()
        gone.write_text("".join(x + "\n" for x in before.decode().splitlines() if "CVE-2099-10001" not in x), encoding="utf-8")
        assert vt.seed(root, net, JUDGE, NOW, 2, True, say=said.append) == 0 and gone.read_bytes() == before, "--resume fills the gap"
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert ids(doc) == ["CVE-2099-50001"] and not doc["leads"], "only what changed after the last read"


def old_title(text: str) -> str:
    """As the rows of the seed got it: every sign gone, cut in the middle of a word."""
    return " ".join(re.sub(r"[<>`]+", " ", text[:160]).split())[:120].strip()


def test_the_titles_of_stored_rows_are_read_again_and_nothing_else_moves():
    long = "A flaw in the management page of Example Gateway before 7.2 lets an attacker without an account send a request that runs arbitrary commands"
    texts = {"CVE-2099-50001": "Example Gateway <= 1.7.1 reads a file", "CVE-2099-50002": long, "CVE-2099-50003": "A short one"}
    with stream_world() as (repo, net, root, entries):
        raws = [flaw(c) for c in texts]
        for raw, text in zip(raws, texts.values()):
            raw["containers"]["cna"]["title"] = text
        commit(repo, "2026-12-24", *raws)
        doc, _ = run_stream(net, root, entries)
        quiet(doc, root, RUN, entries)
        store = root / vw.FOLDER
        rows = vw.load(store)[0]
        good = {c: r["title"] for c, r in rows.items()}
        assert good["CVE-2099-50001"] == texts["CVE-2099-50001"] and good["CVE-2099-50002"].endswith("…")
        marked = {"exploited": {"by": ["kev"], "since": "2026-12-20"}, "seen": "2026-12-01", "rule": SEVERE, "rule_at": "2026-12-24", "no_action": True}
        rows["CVE-2099-50001"].update(marked)
        stale = {c: {**rows[c], "title": old_title(t)} for c, t in texts.items()}
        assert stale["CVE-2099-50001"]["title"] == "Example Gateway = 1.7.1 reads a file"
        other = {"id": "GHSA-aaaa-bbbb-cccc", "pub": "2026-12-23", "seen": "2026-12-24", "mod": "2026-12-23", "title": "Thing = 2", "src": ["github"]}
        vw.write(store, [*stale.values(), other])
        state, said = (root / "state" / "cve_stream.json").read_bytes(), []
        # a record that changed after the last read belongs to the next read, its title too
        raws[2]["containers"]["cna"]["title"] = "Newer words"
        commit(repo, "2026-12-26", raws[2])
        assert vuln.retitle(root, net.cve_list, say=said.append) == 0, said
        now = vw.load(store)[0]
        assert {c: r["title"] for c, r in now.items() if c in good} == good and now[other["id"]] == other, now
        assert all({**now[c], "title": ""} == {**stale[c], "title": ""} for c in texts), "the title alone moved"
        assert "2 titles changed" in said[0] and "1 got a sign back" in said[0] and "1 a clean end" in said[0], said
        assert (root / "state" / "cve_stream.json").read_bytes() == state and not vw.check(store)
        before = {p: p.read_bytes() for p in vw.files(store)}
        assert vuln.retitle(root, net.cve_list, say=said.append) == 0 and "0 titles changed" in said[-1] and before == {p: p.read_bytes() for p in vw.files(store)}, "a second run writes no byte"


def test_a_new_title_and_new_facts_of_one_row_meet_in_a_merge():
    """The titles were read again on one branch while the watch changed the facts on `main`."""
    base = row(title=old_title("Thing <= 1.7.1"), exploited=None)
    base = {k: v for k, v in base.items() if v}
    mine, watch = {**base, "title": "Thing <= 1.7.1"}, {**base, "score": [9.9, "3.1", "cna"], "exploited": {"by": ["kev"], "since": "2026-12-28"}, "src": ["cve", "kev"]}
    path = f"{vw.FOLDER}/{vw.path_of(base)}"
    one, two = (json.loads(ms.merge_path(path, vw.line(base), *map(vw.line, pair), [])) for pair in ((mine, watch), (watch, mine)))
    assert one == two == {**watch, "title": "Thing <= 1.7.1"}, one


def test_a_waiting_finding_that_no_longer_meets_the_rule_ends():
    """The entry rule is asked again at each read. Microsoft's `no_action`, a corrected score and an edit of the list end the finding."""
    word = vt.UNMET
    away = lambda cve, **k: {cve: {"src": "msrc", "no_action": True, "mod": "2026-12-25", **k}}  # noqa: E731
    share = lambda n, **k: flaw(f"CVE-2099-5000{n}", vendor="Microsoft", product="Microsoft SharePoint Server 2019", **k)  # noqa: E731
    local = CRITICAL.replace("AV:N", "AV:L")
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        commit(repo, "2026-12-25", share(1, vector=local), share(2, vector=local), flaw("CVE-2099-50003", vendor="GitLab", product="GitLab"), flaw("CVE-2099-50004", vendor="Commvault", product="Web Server"))
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=8), **QUIET) is True
        assert len(state_of(root)["due"]) == 3
        # one of two needs no action, the score of the third is corrected, the fourth is as it was
        net.feeds["msrc"] = lambda cursor, now, limit=30: away("CVE-2099-50001")
        commit(repo, "2026-12-25", flaw("CVE-2099-50003", vendor="GitLab", product="GitLab", score=6.5))
        doc, said = run_stream(net, root, entries, NEXT, NOW)
        got = {tuple(d["cves"]): d["disposition"] for d in doc["due"]}
        assert got == {("CVE-2099-50002",): None, ("CVE-2099-50004",): None, ("CVE-2099-50001",): word, ("CVE-2099-50003",): word}, got
        assert len({d["id"] for d in doc["due"]}) == 4 and word in said and all(d["note"] for d in doc["due"] if d["disposition"]) and not doc["leads"]
        assert "CVE-2099-50003" not in (root / "work" / NEXT / "slice.S8.md").read_text(encoding="utf-8")
        for d in doc["due"]:
            if not d["disposition"]:
                entries.append(entry(d["id"], NEXT, d["cves"], [d["id"]]))
        assert vt.close(NEXT, root, entries, **QUIET) == 0
        history, rows = vh.load(root / vh.PUBLIC), vw.load(root / vw.FOLDER)[0]
        for c in ("CVE-2099-50001", "CVE-2099-50003"):
            assert [(e["what"], e["why"]) for e in history[c]] == [("admitted", "score"), ("dropped", word)], history[c]
            assert vw.status(rows[c], history[c], set(), set())[0] == "dropped"
        # nothing of it comes again, until the record meets the rule once more
        assert run_stream(net, root, entries, THIRD, NOW + timedelta(days=1))[0]["due"] == []
        vt.close(THIRD, root, entries, **QUIET)
        commit(repo, "2026-12-26", flaw("CVE-2099-50003", vendor="GitLab", product="GitLab", score=9.9))
        assert ids(run_stream(net, root, entries, "2026-12-27T0355Z-intel", NOW + timedelta(days=2))[0]) == ["CVE-2099-50003"]


def test_a_finding_that_waits_past_the_age_bound_ends_and_goes_on_as_a_lead():
    """The shipped rule asks for `age <= 90`. The flaw is 90 days old at the first read and 91 at the next one."""
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries, rules=SHIPPED)[0], root, RUN, entries)
        commit(repo, "2026-12-25", forti("CVE-2099-50001", published="2026-09-26", score=7.0, exploitation="active", at="2026-12-25"), forti("CVE-2099-50002", published="2026-12-24", vector=CRITICAL.replace("AV:N", "AV:L")))
        doc, said = run_stream(net, root, entries, NEXT, NOW, rules=SHIPPED)
        assert ids(doc) == ["CVE-2099-50001"] and doc["due"][0]["rule"] == EXPLOITED and f"rule {EXPLOITED}" in said
        assert [(x["cves"][0]["id"], x["rule"]) for x in doc["leads"]] == [("CVE-2099-50002", SEVERE)], "a score alone is a lead in a product of the list"
        assert quiet(doc, root, NEXT, entries) == 1 and is_waiting(root) == ["CVE-2099-50001"], "nobody wrote the entry in this fire"
        doc, _ = run_stream(net, root, entries, THIRD, NOW + timedelta(days=1), rules=SHIPPED)
        assert [(d["cves"], d["disposition"]) for d in doc["due"]] == [(["CVE-2099-50001"], vt.UNMET)] and EXPLOITED in doc["due"][0]["note"] and "`" not in doc["due"][0]["note"] and "age <= 90" in doc["due"][0]["note"], doc["due"]
        assert [(x["cves"][0]["id"], x["rule"]) for x in doc["leads"]] == [("CVE-2099-50001", "exploited-anywhere")]
        assert quiet(doc, root, THIRD, entries) == 0
        events = vh.load(root / vh.PUBLIC)["CVE-2099-50001"]
        assert [(e["what"], e["why"], e.get("rule")) for e in events] == [("admitted", "exploited", EXPLOITED), ("lead", "exploited", "exploited-anywhere"), ("dropped", "gate", None)], events


def is_waiting(root) -> list[str]:
    return [c for d in state_of(root)["due"] if vt.is_open(d) for c in d["cves"]]


def test_a_changed_rule_ends_what_waits_for_it_and_raises_nothing_old():
    gone, weaker = changed((f'name: "{EXPLOITED}"', 'name: "another-name"')), changed(('then: "entry"', 'then: "lead"'))
    for rules, words in ((gone, "does not stand in config/vulnerability-rules.yaml any more"), (weaker, "has the action lead now")):
        with stream_world() as (repo, net, root, entries):
            quiet(run_stream(net, root, entries, rules=SHIPPED)[0], root, RUN, entries)
            commit(repo, "2026-12-25", forti("CVE-2099-50001", exploitation="active", at="2026-12-25"))
            assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=8), rules=SHIPPED, **QUIET) is True and is_waiting(root) == ["CVE-2099-50001"]
            doc, _ = run_stream(net, root, entries, NEXT, NOW, rules=rules)
            if rules is weaker:
                assert doc["due"][0]["disposition"] == vt.UNMET and words in doc["due"][0]["note"] and ids(doc, "leads") == ["CVE-2099-50001"], doc["due"]
            else:
                assert is_open_in(doc) == ["CVE-2099-50001"] and doc["due"][0]["rule"] == "another-name", "another rule makes the same entry, so the finding stays"
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries, rules=weaker)[0], root, RUN, entries)
        assert run_stream(net, root, entries, NEXT, NOW, rules=BOTH)[0]["due"] == [], "an edit of the rules is no news about an old flaw"


def is_open_in(doc) -> list[str]:
    return [c for d in doc["due"] if vt.is_open(d) for c in d["cves"]]


def test_without_rules_nothing_is_raised_and_nothing_is_lost():
    def broken():
        raise ValueError("vulnerability-rules.yaml: line 7: rule 'x': 'explioted' is no word of a rule")
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries, rules=SHIPPED)[0], root, RUN, entries)
        commit(repo, "2026-12-25", forti("CVE-2099-50001", exploitation="active", at="2026-12-25"))
        vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=8), rules=SHIPPED, **QUIET)
        commit(repo, "2026-12-25", forti("CVE-2099-50002", exploitation="active", at="2026-12-25"))
        before, path, heard, load = vk.shipped_rules, root / "state" / "cve_stream.json", [], vr.load_rules
        kept = path.read_bytes()
        try:
            vk.shipped_rules = vr.load_rules = lambda *a: broken()
            assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=7), say=heard.append) is False and "line 7" in heard[0] and path.read_bytes() == kept
            doc, said = run_stream(net, root, entries, NEXT, NOW)
            assert doc["status"] == "source-unread" and "line 7" in said and not doc["due"] and not doc["leads"] and doc["rules"] == [] and ids(doc, "due_carried") == ["CVE-2099-50001"], doc
            vt.close(NEXT, root, entries, **QUIET)
        finally:
            vk.shipped_rules, vr.load_rules = before, load
        doc, _ = run_stream(net, root, entries, THIRD, NOW + timedelta(days=1), rules=SHIPPED)
        assert sorted(is_open_in(doc)) == ["CVE-2099-50001", "CVE-2099-50002"], "the place in the list stayed, so the next read finds both"


@contextlib.contextmanager
def damaged_config(what: str):
    """The rules file or the list of products cannot be read, as after a wrong edit."""
    def broken(*a):
        raise ValueError("vulnerability-rules.yaml: line 7: rule 'x': 'explioted' is no word of a rule" if what == "rules" else "well-known-products.yaml: line 9: no product")
    before = vk.shipped_rules, vk.shipped, vr.load_rules
    try:
        if what == "rules":
            vk.shipped_rules = vr.load_rules = broken
        else:
            vk.shipped = vk.shipped_rules = broken
        yield
    finally:
        vk.shipped_rules, vk.shipped, vr.load_rules = before


def test_a_fire_without_rules_keeps_every_lead_that_waits():
    """Two leads a fire: the rest waits. A fire that cannot read the rules or the list gives it on, with the fire that postponed it."""
    small = changed(("leads_per_fire: 30", "leads_per_fire: 2"))
    for what in ("rules", "list"):
        with stream_world() as (repo, net, root, entries):
            commit(repo, "2026-12-24", *(flaw(f"CVE-2099-6000{n}", vendor=f"Maker {n}", product="Thing", exploitation="active", at="2026-12-24") for n in range(1, 7)))
            quiet(run_stream(net, root, entries, rules=small)[0], root, RUN, entries)
            had = state_of(root)["carried_over"]
            assert len(had["ids"]) >= 6, had
            with damaged_config(what):
                doc, said = run_stream(net, root, entries, NEXT, NOW)
                assert doc["status"] == "source-unread" and doc["rules_error"].startswith("vulnerability-rules.yaml: line 7" if what == "rules" else "well-known-products.yaml: line 9"), doc.get("rules_error")
                assert doc["carried_over"] == had and f"{had['count']} leads carried over" in said, (had, doc["carried_over"])
                vt.close(NEXT, root, entries, **QUIET)
            assert state_of(root)["carried_over"] == had, state_of(root)["carried_over"]
            doc, _ = run_stream(net, root, entries, THIRD, NOW + timedelta(days=1), rules=SHIPPED)
            assert set(had["ids"]) <= set(ids(doc, "leads")) and "rules_error" not in doc


def test_a_watch_without_rules_says_so_and_ends_well():
    """Exit 0: the job reads six sources and must not fail for a file of the configuration. The place in the list stays, so nothing is lost."""
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        kept = (root / "state" / "cve_stream.json").read_bytes()
        with damaged_config("rules"):
            said = []
            assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, say=said.append) is False
        assert said[0].startswith("RULES NOT READ") and "line 7: rule 'x'" in said[0] and "nothing was written" in said[0] and (root / "state" / "cve_stream.json").read_bytes() == kept, said
        assert said[1:] == [] or all(x.startswith("::warning") for x in said[1:])
        import os
        before = os.environ.get("CTIPILOT_GITHUB_ANNOTATIONS")
        os.environ["CTIPILOT_GITHUB_ANNOTATIONS"] = "1"
        try:
            with damaged_config("rules"):
                said = []
                vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, say=said.append)
        finally:
            os.environ.pop("CTIPILOT_GITHUB_ANNOTATIONS") if before is None else os.environ.update(CTIPILOT_GITHUB_ANNOTATIONS=before)
        assert len(said) == 2 and said[1].startswith("::warning title=") and "line 7" in said[1] and "\n" not in said[1], said
    before, command = vt.watch, vuln.watch_command
    try:
        vt.watch = lambda *a, **k: False
        with contextlib.redirect_stdout(io.StringIO()):
            assert command(False, NOW) == 0
    finally:
        vt.watch = before


def test_a_waiting_lead_that_a_changed_rule_sets_aside_gets_its_end():
    small = changed(("leads_per_fire: 30", "leads_per_fire: 1"))
    hushed = changed((f'  - name: "{EXPLOITED}"', f'  - name: "quiet"\n    when: "vendor = gitlab"\n    then: "ignore"\n  - name: "{EXPLOITED}"'))
    nobody = changed((f'when: "{SHIPPED.get(SEVERE)["when"]}"', 'when: "known-product + cvss >= 9.9"'))
    local = CRITICAL.replace("AV:N", "AV:L")
    for rules, words in ((hushed, "the rule quiet has the action ignore and holds now"), (nobody, f"the rule {SEVERE} does not hold any more: cvss >= 9.9")):
        with stream_world() as (repo, net, root, entries):
            commit(repo, "2026-12-24", flaw("CVE-2099-60001", vendor="GitLab", product="GitLab", vector=local))
            quiet(run_stream(net, root, entries, rules=small)[0], root, RUN, entries)
            assert "CVE-2099-60001" in state_of(root)["carried_over"]["ids"]
            doc, said = run_stream(net, root, entries, NEXT, NOW, rules=rules)
            assert "CVE-2099-60001" not in ids(doc, "leads") and "no longer under a rule: CVE-2099-60001" in said, said
            assert run_stream(net, root, entries, NEXT, NOW, rules=rules)[0]["ended"] == doc["ended"]
            quiet(doc, root, NEXT, entries)
            events = vh.load(root / vh.PUBLIC)["CVE-2099-60001"]
            assert [(e["what"], e["why"]) for e in events] == [("lead", "critical"), ("dropped", vt.UNMET)] or [(e["what"], e["why"]) for e in events] == [("dropped", vt.UNMET)], events
            assert words in events[-1]["note"] and events[-1]["facts"], events
            row_now = vw.load(root / vw.FOLDER)[0]["CVE-2099-60001"]
            assert vw.status(row_now, events, set(), set())[0] == "dropped" and "CVE-2099-60001" not in state_of(root)["carried_over"]["ids"]
            assert not [x for x in state_of(root)["leads"] if x["disposition"] in (None, "dropped:carried") and "CVE-2099-60001" in [c["id"] for c in x["cves"]]], "no open lead is left"
            # a second read in the same fire does not take the end back
            doc, _ = run_stream(net, root, entries, NEXT, NOW, rules=rules, again=True)
            quiet(doc, root, NEXT, entries)
            assert vh.load(root / vh.PUBLIC)["CVE-2099-60001"][-1]["what"] == "dropped"


def test_a_lead_that_waits_under_a_rule_that_left_the_file_ends_or_goes_on_under_the_rule_that_holds_now():
    """Record 0089 took the rule out by which a score alone made a lead in any product. At the next read each lead that waits under it is
    asked again: one that no rule takes now ends with its reason in the history, and one that another rule takes goes on under that rule."""
    rule = lambda name, when: f'  - name: "{name}"\n    when: "{when}"\n    then: "lead"\n'  # noqa: E731
    before = changed(("leads_per_fire: 30", "leads_per_fire: 1"), (rule(LIKELY, SHIPPED.get(LIKELY)["when"]), ""),
                     (rule("exploited-anywhere", "exploited"), rule("exploited-anywhere", "exploited") + rule(BY_SCORE, "cvss >= 9.3 + network + no-privileges + no-user")))
    assert before.get(BY_SCORE) and not before.get(LIKELY) and not SHIPPED.get(BY_SCORE), "the file as it was, and as it is"
    mine = {"CVE-2099-60001": ("Nobody", "Widget"), "CVE-2099-60002": ("Nobody", "Gadget"), "CVE-2099-60003": ("Fortinet", "FortiOS")}
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", *(flaw(c, vendor=v, product=p) for c, (v, p) in mine.items()))
        doc, _ = run_stream(net, root, entries, rules=before)
        assert quiet(doc, root, RUN, entries) == 0 and set(mine) <= set(state_of(root)["carried_over"]["ids"]), "all three wait, the fire took one lead"
        assert {vw.load(root / vw.FOLDER)[0][c]["rule"] for c in mine} == {BY_SCORE}
        likely(net, "CVE-2099-60002")  # the second is likely to be exploited, the third is on the list
        doc, said = run_stream(net, root, entries, NEXT, NOW, rules=SHIPPED)
        now = {c["id"]: (x["rule"], x["carried_from"]) for x in doc["leads"] for c in x["cves"] if c["id"] in mine}
        assert now == {"CVE-2099-60002": (LIKELY, RUN), "CVE-2099-60003": (SEVERE, RUN)}, now
        gone = f"the rule {BY_SCORE} does not stand in config/vulnerability-rules.yaml any more"
        assert [(e["cve"], e["rule"], e["why"], e["note"]) for e in doc["ended"] if e["cve"] in mine] == [("CVE-2099-60001", BY_SCORE, vt.UNMET, gone)] and "no longer under a rule: " in said and "CVE-2099-60001" in said, doc["ended"]
        assert quiet(doc, root, NEXT, entries) == 0
        events = vh.load(root / vh.PUBLIC)
        assert [(e["what"], e["why"], e["note"]) for e in events["CVE-2099-60001"]][-1] == ("dropped", vt.UNMET, gone) and events["CVE-2099-60001"][-1]["facts"]["score"] == 9.8, events["CVE-2099-60001"]
        assert [(e["what"], e["why"]) for e in events["CVE-2099-60003"]][-2:] == [("lead", "critical"), ("dropped", "gate")], "the one that went on was judged by the fire"
        state, rows = state_of(root), vw.load(root / vw.FOLDER)[0]
        assert not set(mine) & set(state["carried_over"]["ids"]) and vw.status(rows["CVE-2099-60001"], events["CVE-2099-60001"], set(), set())[0] == "dropped"
        assert not [x for x in state["leads"] if x["disposition"] in (None, "dropped:carried") and set(mine) & {c["id"] for c in x["cves"]}], "no open lead is left"
        # the ended one comes back when somebody exploits it, like every dropped flaw
        commit(repo, "2026-12-26", flaw("CVE-2099-60001", vendor="Nobody", product="Widget", exploitation="active", at="2026-12-26"))
        doc, _ = run_stream(net, root, entries, THIRD, NOW + timedelta(days=1), rules=SHIPPED)
        assert [(x["rule"], x["returned"]) for x in doc["leads"] if "CVE-2099-60001" in [c["id"] for c in x["cves"]]] == [("exploited-anywhere", "exploited")], doc["leads"]


def test_a_flaw_that_is_due_is_never_called_no_longer_under_a_rule():
    small = changed(("leads_per_fire: 30", "leads_per_fire: 1"))
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001", vector=CRITICAL.replace("AV:N", "AV:L")))
        quiet(run_stream(net, root, entries, rules=small)[0], root, RUN, entries)
        assert "CVE-2099-50001" in state_of(root)["carried_over"]["ids"]
        commit(repo, "2026-12-25", forti("CVE-2099-50001", vector=CRITICAL.replace("AV:N", "AV:L"), exploitation="active", at="2026-12-25"))
        vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=8), rules=SHIPPED, **QUIET)
        assert is_waiting(root) == ["CVE-2099-50001"] and "CVE-2099-50001" in state_of(root)["carried_over"]["ids"]
        doc, said = run_stream(net, root, entries, NEXT, NOW, rules=SHIPPED)
        assert is_open_in(doc) == ["CVE-2099-50001"] and "no longer under a rule" not in said and not doc["ended"], said


def test_after_a_merge_no_flaw_is_due_twice():
    """Two sides that read on their own: with other rules on one of them, and with the same."""
    for other in (changed((f'when: "{SHIPPED.get(SEVERE)["when"]}"\n    then: "lead"', f'when: "{SHIPPED.get(SEVERE)["when"]}"\n    then: "entry"')), SHIPPED):
        with stream_world() as (repo, net, root, entries), tempfile.TemporaryDirectory() as d:
            quiet(run_stream(net, root, entries, rules=SHIPPED)[0], root, RUN, entries)
            base, side = (root / "state" / "cve_stream.json").read_text(encoding="utf-8"), Path(d) / "side"
            shutil.copytree(root, side)
            hot = {"exploitation": "active", "at": "2026-12-25"}
            commit(repo, "2026-12-25", forti("CVE-2099-50002", **hot), *([forti("CVE-2099-50001")] if other is not SHIPPED else []))
            vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=8), rules=SHIPPED, **QUIET)
            if other is SHIPPED:  # this side reads later, when a flaw with a lower number is there as well
                commit(repo, "2026-12-25", forti("CVE-2099-50001", **hot))
            vt.watch(side, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=7), rules=other, **QUIET)
            a, b = ((x / "state" / "cve_stream.json").read_text(encoding="utf-8") for x in (root, side))
            first = json.loads(a)["due"][0]["id"]
            assert {x["id"] for x in json.loads(b)["due"]} != {first}, "the case of the test: two ids"
            for one, two in ((a, b), (b, a)):
                merged = json.loads(ms.merge_path("state/cve_stream.json", base, one, two, []))
                open_now = [x for x in merged["due"] if vt.is_open(x)]
                assert [(x["id"], x["cves"]) for x in open_now] == [(first, ["CVE-2099-50001", "CVE-2099-50002"])], open_now
            # and a file that an older merge left with both is healed by the next read
            both = {**json.loads(a), "due": [*json.loads(b)["due"], *json.loads(a)["due"]]}
            (root / "state" / "cve_stream.json").write_text(json.dumps(both), encoding="utf-8")
            doc, _ = run_stream(net, root, entries, NEXT, NOW, rules=other)
            assert [(x["id"], x["cves"]) for x in doc["due"] if vt.is_open(x)] == [(first, ["CVE-2099-50001", "CVE-2099-50002"])], doc["due"]
            entries.append(entry("forti", NEXT, ["CVE-2099-50001", "CVE-2099-50002"], [first], status=["exploited"]))
            quiet(doc, root, NEXT, entries)
            assert not is_waiting(root), state_of(root)["due"]


def test_an_ignored_flaw_is_raised_when_somebody_exploits_it():
    """The marks of a source that could not be read come with a later read. Then the flaw starts, so ignore hides it for no longer than that."""
    rules = changed((f'  - name: "{EXPLOITED}"', f'  - name: "quiet"\n    when: "vendor = fortinet"\n    then: "ignore"\n  - name: "{EXPLOITED}"'))
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries, rules=rules)[0], root, RUN, entries)
        commit(repo, "2026-12-25", forti("CVE-2099-50001"))
        doc, _ = run_stream(net, root, entries, NEXT, NOW, rules=rules)
        assert "CVE-2099-50001" not in ids(doc) + ids(doc, "leads"), "no lead"
        quiet(doc, root, NEXT, entries)
        assert "CVE-2099-50001" in vw.load(root / vw.FOLDER)[0], "its row stands"
        commit(repo, "2026-12-26", forti("CVE-2099-50001", exploitation="active", at="2026-12-26"))
        doc, _ = run_stream(net, root, entries, THIRD, NOW + timedelta(days=1), rules=rules)
        assert ids(doc) == ["CVE-2099-50001"] and doc["due"][0]["rule"] == EXPLOITED


def test_the_seed_admits_nothing():
    """Decision D22: what met a rule before the first read is no news. It gives rows, no finding, no lead and no event."""
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001", exploitation="active"), forti("CVE-2099-50002"))
        quiet(run_stream(net, root, entries, rules=SHIPPED)[0], root, RUN, entries)
        path, bare = root / "state" / "cve_stream.json", {"due": [], "leads": [], "carried_over": {"count": 0, "ids": [], "since": {}}}
        assert is_waiting(root) == ["CVE-2099-50001"]
        path.write_text(json.dumps({**state_of(root), **bare}), encoding="utf-8")  # a store without rows, findings and history, and a place in the list
        shutil.rmtree(root / vw.FOLDER)
        (root / vh.PUBLIC).unlink()
        assert vt.seed(root, net, vr.Judge(SHIPPED, LIST, TODAY), NOW, 2, False, **QUIET) == 0
        rows = vw.load(root / vw.FOLDER)[0]
        assert vr.Judge(SHIPPED, LIST, "2026-12-25").raises(rows["CVE-2099-50001"]) == ("entry", EXPLOITED), "it meets the rule"
        assert {k: state_of(root)[k] for k in bare} == bare and not (root / vh.PUBLIC).exists() and not any({"rule", "rule_at"} & set(r) for r in rows.values())


def test_a_stronger_rule_raises_a_lead_again_as_a_finding():
    """Without exploitation: the score of an open lead rises above the bound of a rule that makes an entry."""
    rules = changed((f'when: "{SHIPPED.get(SEVERE)["when"]}"\n    then: "lead"', 'when: "known-product + cvss >= 9.5"\n    then: "entry"\n  - name: "nine"\n    when: "known-product + cvss >= 9.0"\n    then: "lead"'))
    local = CRITICAL.replace("AV:N", "AV:L")
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001", score=9.1, vector=local))
        doc, _ = run_stream(net, root, entries, rules=rules)
        assert "CVE-2099-50001" in ids(doc, "leads") and "CVE-2099-50001" not in ids(doc)
        for x in doc["leads"]:
            vt.drop(RUN, root, x["id"], "carried", "later", **QUIET) if not x["disposition"] else None
        vt.close(RUN, root, entries, **QUIET)
        commit(repo, "2026-12-25", forti("CVE-2099-50001", score=9.6, vector=local))
        doc, _ = run_stream(net, root, entries, NEXT, NOW, rules=rules)
        assert "CVE-2099-50001" in ids(doc) and "CVE-2099-50001" not in ids(doc, "leads")


def test_events_from_before_the_rules_had_names_stay_readable():
    old = [{"at": "2026-12-20T04:00Z", "run": "2026-12-20T0355Z-intel", "what": what, "why": why, "note": "", "facts": {"score": 9.8, "by": "cna", "cisa": "none", "auto": None, "impact": None, "kev": None, "scored": True}} for what, why in (("lead", "critical"), ("dropped", "gate"))]
    more = [{**old[0], "at": "2026-12-21T04:00Z", "run": "2026-12-21T0355Z-intel", "what": "admitted", "why": why} for why in ("score", "exploited")]
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / vh.PUBLIC
        vh.write(path, {"CVE-2099-1001": [*old, more[0]], "CVE-2099-1002": [more[1]]})
        text, got = path.read_bytes(), vh.load(path)
        assert vh.write(path, got) is False and path.read_bytes() == text and '"rule"' not in text.decode()
        assert vw.status(row(), got["CVE-2099-1001"], set(), set()) == ("lead", None), "no name is invented for it"
        said = vh.timeline("CVE-2099-1001", Path(d), [])
        assert "2026-12-20" in said and "critical" not in said and "CVSS 9.8" in said, said


def test_a_finding_that_ends_goes_on_as_a_lead_when_the_lead_rule_holds():
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        commit(repo, "2026-12-25", flaw("CVE-2099-50001", vendor="Microsoft", product="Microsoft Exchange Server 2019", exploitation="active", at="2026-12-25"), flaw("CVE-2099-50002", vendor="GitLab", product="GitLab"))
        vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=8), **QUIET)
        assert len(state_of(root)["due"]) == 2
        net.feeds["msrc"] = lambda cursor, now, limit=30: {"CVE-2099-50001": {"src": "msrc", "no_action": True, "mod": "2026-12-25"}}
        likely(net, "CVE-2099-50002")  # off the list, a flaw that nobody exploits is a lead only with this value
        # and the list says now that GitLab runs it itself
        text = 'schema: 1\ngroups:\n  - key: "mail"\n    name: "Mail"\n    products:\n      - "Microsoft | exchange server"\n  - key: "vendor-run"\n    name: "Vendor run"\n    products:\n      - "GitLab | gitlab"\n'
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "list.yaml"
            path.write_text(text, encoding="utf-8")
            products = vk.load_list(path)
        doc, _ = run_stream(net, root, entries, NEXT, NOW, products=products)
        assert {d["disposition"] for d in doc["due"]} == {vt.UNMET} and {(x["cves"][0]["id"], x["rule"]) for x in doc["leads"]} == {("CVE-2099-50001", "exploited-anywhere"), ("CVE-2099-50002", LIKELY)}, (doc["due"], doc["leads"])
        assert vt.close(NEXT, root, entries, **QUIET) == 1
        history, rows = vh.load(root / vh.PUBLIC), vw.load(root / vw.FOLDER)[0]
        assert vw.status(rows["CVE-2099-50001"], history["CVE-2099-50001"], set(), set()) == ("lead", "exploited-anywhere"), "an open lead, and nobody promises an entry"
        assert quiet(doc, root, NEXT, entries) == 0
        history = vh.load(root / vh.PUBLIC)
        assert [(e["what"], e["why"]) for e in history["CVE-2099-50001"]] == [("admitted", "exploited"), ("lead", "exploited"), ("dropped", "gate")], history["CVE-2099-50001"]
        doc, _ = run_stream(net, root, entries, THIRD, NOW + timedelta(days=1), products=products)
        assert not doc["due"] and not doc["leads"]


def test_an_entry_settles_a_finding_only_with_every_cve_of_it():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001"), forti("CVE-2099-50002"))
        doc, _ = run_stream(net, root, entries)
        due = doc["due"][0]["id"]
        entries.append(entry("forti", RUN, ["CVE-2099-50001"], [due]))
        quiet(doc, root, RUN, entries)
        heard = []
        assert vt.close(RUN, root, entries, say=heard.append) == 1
        line = [x for x in heard if due in x and x.startswith("NO DISPOSITION")]
        assert len(line) == 1 and "2026-12-24/forti names it and does not have CVE-2099-50002 in `cves[]`" in line[0] and "CHECK" not in "\n".join(heard), heard
        assert [e["what"] for e in vh.load(root / vh.PUBLIC)["CVE-2099-50002"]] == ["admitted"] and state_of(root)["due"][0]["disposition"] is None
        # another entry may hold the rest
        assert vt.close(RUN, root, [*entries, entry("rest", RUN, ["CVE-2099-50002"])], **QUIET) == 0
        # a finding that grew in a merge is not settled by the block it had before
        entries[-1] = entry("forti", RUN, ["CVE-2099-50001", "CVE-2099-50002"], [due])
        assert vt.close(RUN, root, entries, **QUIET) == 0
        state = state_of(root)
        old = state["due"][0]
        grown = {**old, "run_id": "2026-12-24T1000Z-watch", "disposition": None, "cves": [*old["cves"], "CVE-2099-50003"], "facts": {**old["facts"], "CVE-2099-50003": old["facts"]["CVE-2099-50001"]}}
        (root / "state" / "cve_stream.json").write_text(json.dumps({**state, "due": [grown, old]}), encoding="utf-8")
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert ids(doc) == grown["cves"] and doc["due"][0]["id"] == due
        entries[-1]["updates"], heard = [{"run_id": NEXT, "type": "improvement", "internal": True}], []
        assert vt.close(NEXT, root, entries, say=heard.append) == 1 and "CVE-2099-50003" in "\n".join(heard)


def test_covered_is_refused_while_no_entry_says_exploited():
    with stream_world() as (repo, net, root, entries):
        entries.append(entry("forti", "2026-12-23T0355Z-intel", ["CVE-2099-50001"]))
        commit(repo, "2026-12-24", forti("CVE-2099-50001", exploitation="active"))
        doc, _ = run_stream(net, root, entries)
        due, said = doc["due"][0]["id"], []
        assert vt.settle(RUN, root, due, "covered", "the entry has it", entries, NAMES, NOW, say=said.append) == 2
        assert len(said) == 1 and "CVE-2099-50001" in said[0] and "2026-12-23/forti" in said[0] and "`exploited`" in said[0], said
        entries[-1]["cves"][0]["status"] = ["exploited"]
        assert vt.settle(RUN, root, due, "covered", "the entry says it", entries, NAMES, NOW, **QUIET) == 0


def test_a_byte_that_is_no_utf8_costs_no_other_row():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / vw.FOLDER
        vw.write(root, [row(f"CVE-2099-100{n}", title="A \u00fc flaw") for n in range(1, 6)])
        path = root / "2026/2026-12-27.jsonl"
        lines = path.read_bytes().split(b"\n")
        path.write_bytes(b"\n".join([lines[0].replace(b"A \xc3\xbc", b"A \xff"), lines[1].replace(b'{"id"', b'{\xff"id"'), *lines[2:]]))
        have, bad = vw.load(root)
        assert set(have) == {"CVE-2099-1001", "CVE-2099-1003", "CVE-2099-1004", "CVE-2099-1005"} and len(bad) == 2 and "line 1" in bad[0] and "line 2" in bad[1], bad
        assert vw.check(root), "the check names it"
        with contextlib.redirect_stderr(io.StringIO()) as said:
            vw.write(root, [row("CVE-2099-1009")])
        assert len(vw.load(root)[0]) == 5 and "damaged" in said.getvalue() and vw.check(root) == [], "the file is whole again"


def test_a_file_that_cannot_be_read_is_never_replaced():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / vw.FOLDER
        vw.write(root, [row("CVE-2099-1001"), row("CVE-2099-2001", pub="2026-12-28")])
        bad, other = root / "2026/2026-12-28.jsonl", root / "2026/2026-12-27.jsonl"
        before = other.read_bytes()
        for content in (b"\x00" * 50, b"\xff\xfe{\x00", b"[]\n{\n"):
            bad.write_bytes(content)
            try:
                vw.write(root, [row("CVE-2099-1002"), row("CVE-2099-2002", pub="2026-12-28")])
            except vh.Damaged as exc:
                assert "2026/2026-12-28.jsonl" in str(exc) and "kept as it is" in str(exc), exc
            else:
                raise AssertionError(f"written over {content!r}")
            assert bad.read_bytes() == content and other.read_bytes() == before, "nothing at all was written"
        bad.write_bytes(b"")
        assert vw.write(root, [row("CVE-2099-2002", pub="2026-12-28")]) == ["2026/2026-12-28.jsonl"], "an empty file holds nothing to lose"


def unreadable(net, *cves):
    """The records of `cves` come back as None, as `vuln_sources.CveList.records` says it. Returns how to read them again."""
    before = net.cve_list.records
    net.cve_list.records = lambda blobs: ((c, None if c in cves else r) for c, r in before(blobs))

    def again():
        net.cve_list.records = before
    return again


def test_a_changed_record_that_could_not_be_read_is_read_again():
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        commit(repo, "2026-12-25", forti("CVE-2099-50001"), forti("CVE-2099-50002", "FortiProxy", exploitation="active", at="2026-12-25"))
        again = unreadable(net, "CVE-2099-50001", "CVE-2099-50002")
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW - timedelta(hours=8), **QUIET) is True
        state = state_of(root)
        assert set(state["cursor"]["unread"]) == {"CVE-2099-50001", "CVE-2099-50002"} and not state["due"] and state["cursor"]["cve-list"] == "2026-12-25T04:00:00Z"
        again()
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert ids(doc) == ["CVE-2099-50001", "CVE-2099-50002"] and "unread" not in doc["cursor"], (doc["due"], doc["cursor"])
        assert vt.close(NEXT, root, entries, **QUIET) == 1 and "unread" not in state_of(root)["cursor"] and "CVE-2099-50001" in vw.load(root / vw.FOLDER)[0]


def test_a_record_that_stays_unreadable_is_given_up_after_five_reads():
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        commit(repo, "2026-12-25", forti("CVE-2099-50001"))
        unreadable(net, "CVE-2099-50001")
        for n in range(1, vt.UNREAD_TRIES + 1):
            vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(hours=n), **QUIET)
            state = state_of(root)
            left = (state["cursor"].get("unread") or {}).get("CVE-2099-50001")
            assert (left or {}).get("reads") == (n if n < 5 else None), (n, left)
        assert any("CVE-2099-50001" in h and "5 reads" in h for h in state["holes"]), state["holes"]


def test_a_carried_lead_whose_record_cannot_be_read_waits_on():
    with stream_world() as (repo, net, root, entries):
        doc, _ = run_stream(net, root, entries)
        for x in doc["leads"]:
            if not x["disposition"]:
                vt.drop(RUN, root, x["id"], "carried", "x", **QUIET)
        vt.close(RUN, root, entries, **QUIET)
        waiting = state_of(root)["carried_over"]["ids"]
        unreadable(net, "CVE-2099-10003")
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        assert "CVE-2099-10003" in waiting and set(waiting) <= {*ids(doc, "leads"), *doc["carried_over"]["ids"]}, "the row on file still speaks for it"


def test_the_rows_are_written_before_the_place_moves():
    """A crash between the two: the next read starts at the old place and raises the finding."""
    def crash(*a, **k):
        raise KeyboardInterrupt
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        for how in ("close", "watch"):
            place = state_of(root)["cursor"]["commit"]
            cve, day = ("CVE-2099-50001", "2026-12-25") if how == "close" else ("CVE-2099-50002", "2026-12-26")
            commit(repo, day, forti(cve))
            at = NOW if how == "close" else NOW + timedelta(days=1)
            if how == "close":
                run_stream(net, root, entries, NEXT, at)
            keep = vt._write
            vt._write = lambda path, doc: crash() if path.name == "cve_stream.json" else keep(path, doc)
            try:
                vt.close(NEXT, root, entries, **QUIET) if how == "close" else vt.watch(root, net, NAMES, entries, vt.store_rows(entries), at, **QUIET)
                raise AssertionError("the state was not written")
            except KeyboardInterrupt:
                pass
            finally:
                vt._write = keep
            assert cve in vw.load(root / vw.FOLDER)[0] and state_of(root)["cursor"]["commit"] == place, how
            assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), at + timedelta(hours=1), **QUIET) is True
            assert cve in {c for d in state_of(root)["due"] for c in d["cves"]}, (how, "the row on file does not hide the finding")


def test_a_row_file_that_is_refused_moves_nothing():
    with stream_world() as (repo, net, root, entries):
        doc, _ = run_stream(net, root, entries)
        quiet(doc, root, RUN, entries)
        files = lambda: {f: f.read_bytes() for f in (root / "state").rglob("*") if f.is_file()}  # noqa: E731
        commit(repo, "2026-12-25", forti("CVE-2099-50001"))
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        next((root / vw.FOLDER).glob("*/2026-12-23.jsonl")).write_bytes(b"\x00\x00")
        before, heard = files(), []
        assert vt.close(NEXT, root, entries, say=heard.append) == 2 and "NOT WRITTEN" in heard[-1] and "git checkout" in heard[-1] and files() == before, heard


def test_the_seed_reads_microsoft_and_github_from_the_first_day():
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        shutil.rmtree(root / vw.FOLDER)
        asked = {}

        def feed(name, marks):
            def read(cursor, now, limit=30):
                asked[name] = str(cursor)
                return marks if str(cursor)[:10] <= "2026-12-23" else {}
            return read
        net.feeds.update(msrc=feed("msrc", {"CVE-2099-10001": {"src": "msrc", "no_action": True, "pub": "2026-12-23", "mod": "2026-12-23"}}),
                         github=feed("github", {"GHSA-aaaa-bbbb-cccc": {"src": "github", "product": "npm:thing", "title": "t", "pub": "2026-12-23", "mod": "2026-12-23"}}))
        late = state_of(root)
        late["cursor"].update(msrc="2026-12-25T10:00:00Z", github="2026-12-25T10:00:00Z")
        (root / "state" / "cve_stream.json").write_text(json.dumps(late), encoding="utf-8")
        assert vt.seed(root, net, JUDGE, NOW, 2, False, **QUIET) == 0
        rows, _ = vw.load(root / vw.FOLDER)
        assert asked["msrc"][:10] == asked["github"][:10] == "2026-12-23", asked
        assert rows["CVE-2099-10001"]["no_action"] is True and "msrc" in rows["CVE-2099-10001"]["src"] and "GHSA-aaaa-bbbb-cccc" in rows
        at = state_of(root)["cursor"]
        assert at["msrc"] == "2026-12-25T12:00:00Z" and vt.seed(root, net, JUDGE, NOW + timedelta(hours=5), 2, True, **QUIET) == 0
        assert state_of(root)["cursor"] == at, "`--resume` leaves the rows on file as they are, so what a source said since is still to be read"


def test_the_replay_counts_with_the_functions_of_the_stream_and_writes_no_store():
    with stream_world() as (repo, net, root, entries):
        commit(repo, "2026-12-24", forti("CVE-2099-50001"), forti("CVE-2099-50002"), flaw("CVE-2099-50003", vendor="GitLab", product="GitLab"))
        from test_vuln import _git
        _git(repo, "tag", "cve_2026-12-24_0000Z")
        commit(repo, "2026-12-25", forti("CVE-2099-50004", exploitation="active", at="2026-12-24"), forti("CVE-2099-50001", score=9.9), forti("CVE-2099-50002", exploitation="active", at="2026-12-24"),
               flaw("CVE-2099-50003", vendor="GitLab", product="GitLab", exploitation="active", at="2026-12-24"))
        _git(repo, "tag", "cve_2026-12-25_0000Z")
        entries.append(entry("gitlab", RUN, ["CVE-2099-50003"], discovered_at="2026-12-26T06:00:00Z"))
        said, cache = [], root / "cache"
        got = vt.replay(net, LIST, BOTH, entries, NAMES, 2, "2026-12-25", cache, say=said.append, note=lambda t: None)
        assert got["ahead"] and max(got["ahead"]) >= 2 and any("the rule was earlier for" in line and "counts from its first publication" in line for line in said), ("the entry came two days after the rule", got["ahead"])
        assert (got["findings"], got["new"], got["exploited"], got["by_day"]) == (4, 2, 2, {"2026-12-23": [2, 7], "2026-12-24": [2, 0]}), (got["findings"], got["new"], got["by_day"])
        assert any("A rule asks for EPSS. The replay knows only the values of today" in h for h in got["holes"]) and got["lead_rules"][LIKELY] == 3, (got["holes"], got["lead_rules"])
        values, net.epss = net.epss, lambda: ("2026-12-25", {})
        bare = vt.replay(net, LIST, BOTH, entries, NAMES, 2, "2026-12-25", cache, say=lambda t: None, note=lambda t: None)
        assert LIKELY not in bare["lead_rules"] and bare["by_day"]["2026-12-23"] == [2, 4] and bare["findings"] == got["findings"], (bare["lead_rules"], bare["by_day"], "without a value the score of a product that is not on the list is no lead")
        net.epss = values
        assert got["families"]["network-edge"] == [2, 2] and got["families"]["developer-platforms"] == [2, 0] and not (root / "state").exists() and "4 findings, 2.00 a day" in said[0] and (got["second"], got["distinct"]) == (1, 3) and "Distinct findings: 3, 1.50 a day" in said[1] and "priority" not in keys_of(got)
        net.cve_list = vs.CveList(root / "none", "file:///nonexistent")
        assert vt.replay(net, small_list("GitLab | gitlab"), BOTH, entries, NAMES, 2, "2026-12-25", cache, say=said.append, note=lambda t: None)["distinct"] == 1, "another list needs no second download"


def test_a_damaged_list_of_products_stops_the_read_and_not_the_fire():
    def broken():
        raise ValueError("well-known-products.yaml: `groups` is empty")
    with stream_world() as (repo, net, root, entries):
        before, vk.shipped = vk.shipped, broken
        try:
            doc, said = run_stream(net, root, entries)
        finally:
            vk.shipped = before
        assert doc["status"] == "source-unread" and "`groups` is empty" in said and not doc["leads"] and "commit" not in doc["cursor"]


# --- the commands ------------------------------------------------------------------

@contextlib.contextmanager
def command_root():
    before = vuln.OUT, vuln.STATE
    with tempfile.TemporaryDirectory() as d:
        vuln.OUT, vuln.STATE = Path(d), Path(d) / "state" / "vuln"
        try:
            yield Path(d)
        finally:
            vuln.OUT, vuln.STATE = before


def heard(*argv) -> tuple[int, str]:
    with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(out):
        code = vuln.main(list(argv))
    return code, out.getvalue()


# --- the facts of a CVE, beside the rows (state/cve_facts/) ---------------------

KEV = {c: vs.kev_row(v) for c, v in LISTING.items()}


def fact(cve: str, marks=(), old=None, **k) -> dict:
    return vfa.build(vs.trim(STATED[cve]), list(marks), NAMES, old, **k)


def lines_of(root) -> dict[str, dict]:
    return {i: line for i, (_, line) in vfa.pick(root / vfa.FOLDER)[0].items()}


def snapshot(root, folder) -> dict:
    return {str(f.relative_to(root)): (f.read_bytes(), f.stat().st_mtime_ns) for f in (root / folder).rglob("*") if f.is_file()}


def test_a_facts_line_holds_what_the_sources_state_and_names_what_none_does():
    line = fact("CVE-2099-60001", listing=KEV["CVE-2099-60001"])
    assert list(line) == ["id", "cvss", "kev", "links", "affected"], "the keys in their order, and none without a value"
    assert [(s["score"], s["version"], s["by"]) for s in line["cvss"]] == [(9.8, "3.1", "cna"), (9.3, "4.0", "cna"), (9.1, "3.1", "cisa")], "every score, in the order of the record"
    assert list(line["cvss"][0]) == ["score", "version", "severity", "vector", "by"] and line["cvss"][0]["severity"] == "CRITICAL" and not any("at" in s or "date" in s for s in line["cvss"]), "no date on a score"
    assert line["kev"] == {"added": "2026-12-27", "due": "2027-01-17", "ransomware": "Known"}
    assert line["links"] == {"kev": ["https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2099-60001"], "ref": [f"https://research.example.org/poc/{n}" for n in (1, 2, 3)]}
    first, second = line["affected"]
    assert list(first) == ["vendor", "product", "vendor_id", "product_id", "cpe", "default", "ranges", "versions", "fixed_versions", "ranges_complete"]
    assert (first["vendor_id"], first["product_id"]) == ("vendor:fortinet", "product:fortinet-fortios") and "vendor_id" not in second and "product_id" not in second, "an id only where the table knows exactly one"
    assert second["package"] == "@example/thing-lib" and second["purl"] == "pkg:npm/%40example/thing-lib" and second["ranges"] == [{"scheme": "npm", "introduced": "0", "fixed": "1.2.3"}]
    assert "unstated" not in line and vfa._shape(line) == []
    # the row of the same record holds one score and one name, as before
    r = vw.build(vs.trim(STATED["CVE-2099-60001"]), [vt.kev_mark(KEV["CVE-2099-60001"])], TODAY, LIST)
    assert r["score"] == [9.3, "4.0", "cna"] and set(r) <= set(ms.ROW_KEYS) and "cvss" not in ms.ROW_KEYS and "affected" not in ms.ROW_KEYS
    # nothing stated is said, never left open
    bare = fact("CVE-2099-60002", listing=None)
    assert bare == {"id": "CVE-2099-60002", "affected": [{"vendor": "Example", "product": "Open Door", "default": "affected", "ranges_complete": False}], "unstated": ["cvss"]}, bare
    nothing = vfa.build({"cve": "CVE-2099-60009"}, [], NAMES, None, listing=None)
    assert nothing == {"id": "CVE-2099-60009", "unstated": ["cvss", "affected"]} and vfa._shape(nothing) == [], "a row whose record nobody read"
    words = fact("CVE-2099-60006", listing=KEV["CVE-2099-60006"])
    assert words["kev"] == {"added": "2026-12-25"} and "links" not in words
    got = {p["product"]: p for p in words["affected"]}
    assert list(got) == ["With Changes", "In Words", "Nobody Knows", "No Versions", "Clean", "A Branch", "Empty Version"], "the order of the record, without the product that names nothing"
    assert [p["ranges_complete"] for p in got.values()] == [False, False, False, False, True, False, False]
    assert got["With Changes"]["ranges"] == [{"scheme": "semver", "introduced": "1.0", "fixed": "3.0"}] and got["With Changes"]["fixed_versions"] == ["3.0", "2.5"], "a fix inside a range: the range of the record stays, and the product is not complete"
    assert got["In Words"]["versions"] == ["1.5"] and got["A Branch"]["default"] == "unaffected"
    assert all(isinstance(p["ranges_complete"], bool) for line in (line, bare, words) for p in line["affected"]), "always written"


def test_the_cut_bounds_a_line_and_is_marked():
    many, long = fact("CVE-2099-60003"), fact("CVE-2099-60004")
    assert len(many["affected"]) == 50 and many["cut"] == 250 and [p["product"] for p in many["affected"]][:2] == ["Model 000", "Model 001"] and all(p["ranges_complete"] for p in many["affected"])
    kernel = long["affected"][0]
    assert len(kernel["ranges"]) == 50 and len(kernel["cpe"]) == 50 and kernel["ranges_complete"] is False and "cut" not in long
    assert (kernel["cpe_cut"], kernel["ranges_cut"]) == (250, 250) and "versions_cut" not in kernel, "each cut list says how much it left out, so that a name that is not there is never read as not listed"
    assert list(kernel)[list(kernel).index("cpe") + 1] == "cpe_cut" and list(kernel)[list(kernel).index("ranges") + 1] == "ranges_cut" and vfa._shape(long) == []
    assert not any(k in p for p in fact("CVE-2099-60001")["affected"] for k in vfa.CUT_KEYS), "no cut, no count"
    assert any("the record has 250 more CPE names than the line keeps" in x and "250 more ranges" in x for x in vfa.say(long))
    # a count that the writer never writes: beside a short list, zero, or with `ranges_complete`
    bad = lambda **k: vfa._shape({"id": "CVE-2099-60004", "unstated": ["cvss"], "affected": [{**kernel, **k}]})  # noqa: E731
    assert bad(cpe_cut=0) and bad(cpe=kernel["cpe"][:3]) and bad(ranges_cut="250") and bad(ranges_complete=True) and bad(versions_cut=2) and not bad()
    sizes = {i: len(ms.facts_line(fact(i, listing=KEV.get(i))).encode("utf-8")) for i in STATED}
    assert max(sizes.values()) < 16000 and sizes["CVE-2099-60002"] < 250, sizes
    worst = {"cveMetadata": STATED["CVE-2099-60004"]["cveMetadata"], "containers": {"cna": {"affected": [
        {"vendor": "V" * 300, "product": f"P{n:03d} " + "x" * 300, "cpes": [f"cpe:2.3:a:example:{'p' * 150}:{m}:*:*:*:*:*:*:*" for m in range(300)], "packageName": "n" * 200, "packageURL": "pkg:npm/" + "n" * 290,
         "collectionURL": "https://example.org/" + "c" * 170, "versions": [{"status": "affected", "version": f"{m}." + "1" * 70, "lessThan": f"{m}." + "2" * 70, "versionType": "s" * 40} for m in range(300)]} for n in range(300)]}}}
    line = vfa.build(vs.trim(worst), [], NAMES)
    assert len(line["affected"]) == 50 and line["cut"] == 250 and len(ms.facts_line(line).encode("utf-8")) < vfa.FILE_MAX // 8, "the largest line a record can make is far below one file"


def test_a_version_in_the_shape_of_a_key_is_masked_and_its_product_is_not_complete():
    key = "AKIA" + "IOSFODNN7EXAMPLE"
    raw = {"cveMetadata": STATED["CVE-2099-60001"]["cveMetadata"], "containers": {"cna": {"affected": [
        {"vendor": "Example", "product": "Keyed", "versions": [{"status": "affected", "version": key}, {"status": "affected", "version": "1.0", "lessThan": "1.4"}]},
        {"vendor": "Example", "product": "Plain", "versions": [{"status": "affected", "version": "1.0", "lessThan": "1.4"}]}]}}}
    assert vs.trim(raw)["stated"]["affected"][0]["versions"] == [key], "the record's word until the line is made"
    line = vfa.build(vs.trim(raw), [], NAMES)
    keyed, plain_one = line["affected"]
    assert key not in ms.facts_line(line) and keyed["versions"] == ["[masked]"] and keyed["ranges_complete"] is False and plain_one["ranges_complete"] is True, line
    assert vfa.with_listing(line, None) == line and vfa._shape(line) == []


def test_the_marks_add_their_scores_and_what_was_said_earlier_stays():
    euvd = {"src": "euvd", "score": [8.1, "3.1", "euvd"], "way": "NNN", "vector": "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H"}
    copy = {"src": "msrc", "score": [9.9, "3.1", "cna"], "way": "NNN", "vector": CRITICAL}
    line = fact("CVE-2099-60001", [euvd, copy])
    assert [s["by"] for s in line["cvss"]] == ["cna", "cna", "cisa", "euvd"] and line["cvss"][-1] == {"score": 8.1, "version": "3.1", "vector": euvd["vector"], "by": "euvd"}, "the record first, then the marks, and no copy of the record's own score"
    assert fact("CVE-2099-60002", [copy])["cvss"] == [{"score": 9.9, "version": "3.1", "vector": CRITICAL, "by": "cna"}], "without a score in the record the vendor's feed gives it"
    again = fact("CVE-2099-60001", [], line)
    assert again == line, "EUVD said it in another read"
    assert fact("CVE-2099-60001", [{**euvd, "score": [7.0, "3.1", "euvd"]}], line)["cvss"][-1]["score"] == 7.0 and len(fact("CVE-2099-60001", [{**euvd, "score": [7.0, "3.1", "euvd"]}], line)["cvss"]) == 4, "until EUVD says something else"
    later = vfa.build({"cve": "CVE-2099-60001"}, [{**euvd, "score": [6.0, "3.1", "euvd"]}], NAMES, line)
    assert [s["score"] for s in later["cvss"] if s["by"] == "euvd"] == [6.0], "also in a read without the record"
    # a read without the record: what the record said stays, the mark and the catalogue are heard
    listed = vfa.build({"cve": "CVE-2099-60001"}, [euvd], NAMES, fact("CVE-2099-60001"), listing=KEV["CVE-2099-60001"])
    assert listed["affected"] == line["affected"] and listed["links"]["ref"] == line["links"]["ref"] and listed["kev"]["due"] == "2027-01-17" and [s["by"] for s in listed["cvss"]] == ["cna", "cna", "cisa", "euvd"]
    unlisted = vfa.build({"cve": "CVE-2099-60001"}, [], NAMES, fact("CVE-2099-60001", listing=KEV["CVE-2099-60001"]), listing=None)
    assert "kev" not in unlisted and unlisted["links"] == {"ref": line["links"]["ref"]}, "CISA took the listing back: the address behind it goes with it"
    kept = vfa.build({"cve": "CVE-2099-60001"}, [], NAMES, fact("CVE-2099-60001", listing=KEV["CVE-2099-60001"]))
    assert kept["kev"] == KEV_OF_60001 and kept["links"]["kev"], "nobody read the catalogue, so the listing stays"
    assert fact("CVE-2099-60001")["kev"] == {"added": "2026-12-27"}, "without the catalogue the record's own copy of the day is all there is"
    # the days of a listing are text from outside: what is no day is left out, and the rest of the listing stays
    for odd in ("<script>x", "not a date", "2026-13-45", "", None, 20261227):
        assert fact("CVE-2099-60001", listing={**KEV["CVE-2099-60001"], "added": odd})["kev"] == {"due": "2027-01-17", "ransomware": "Known"}, odd
        assert vfa.with_listing(line, {**KEV["CVE-2099-60001"], "due": odd})["kev"] == {"added": "2026-12-27", "ransomware": "Known"}, odd
    assert fact("CVE-2099-60001", listing={**KEV["CVE-2099-60001"], "added": "2026-12-27T10:00:00Z"})["kev"]["added"] == "2026-12-27"
    # a withdrawn record changes nothing but the listing, and a record that could not be taken apart gets no line
    gone = {**vs.trim(STATED["CVE-2099-60001"]), "state": "REJECTED"}
    assert vfa.build(gone, [], NAMES, line) == line and "kev" not in vfa.build(gone, [], NAMES, fact("CVE-2099-60001", listing=KEV["CVE-2099-60001"]), listing=None)
    assert vfa.build({**vs.trim(STATED["CVE-2099-60001"]), "stated": None}, [], NAMES) is None
    assert vfa.build(vs.trim(STATED["CVE-2099-60001"]), [], None)["affected"][0].get("vendor_id") is None, "without the naming table there is no id"


KEV_OF_60001 = {"added": "2026-12-27", "due": "2027-01-17", "ransomware": "Known"}


def test_the_facts_files_are_written_read_and_checked():
    with tempfile.TemporaryDirectory() as d:
        root, rows = Path(d) / vfa.FOLDER, Path(d) / vw.FOLDER
        mine = {i: vw.build(vs.trim(raw), [], TODAY, LIST) for i, raw in STATED.items()}
        old = row("CVE-2099-1001", pub="2026-06-01")
        vw.write(rows, [*mine.values(), old])
        lines = {i: (vw.path_of(mine[i]), fact(i, listing=KEV.get(i))) for i in STATED}
        lines["CVE-2099-1001"] = (vw.path_of(old), vfa.build({"cve": "CVE-2099-1001"}, [], NAMES, None, listing=None))
        files, notes = vfa.write(root, lines)
        assert files == ["2026/2026-12-27.jsonl", "older/2026-06.jsonl"] and notes == [] and vfa.root_of(rows) == root, (files, notes)
        text = (root / "2026/2026-12-27.jsonl").read_text(encoding="utf-8")
        assert [json.loads(x)["id"] for x in text.splitlines()] == sorted(STATED) and text == "".join(ms.facts_line(lines[i][1]) for i in sorted(STATED)), "one object a line, in the order of the ids"
        assert vfa.write(root, lines) == ([], []), "the same lines again write nothing"
        assert ms.merge_path(f"{vfa.FOLDER}/2026/2026-12-27.jsonl", text, text, text, []) == text, "a merge and a write give the same bytes"
        assert vfa.check(root, rows) == [] and vfa.readback(root) == (7, 2, []) and vfa.counts(root) == (7, 2)
        # the reader
        assert vfa.line_of(root, "CVE-2099-60001", mine["CVE-2099-60001"]) == lines["CVE-2099-60001"][1] == vfa.line_of(root, "CVE-2099-60001")
        assert vfa.line_of(root, "CVE-2099-99999") is None and vfa.line_of(root, "CVE-2099-99999", row("CVE-2099-99999")) is None and vfa.line_of(Path(d) / "none", "CVE-2099-60001") is None
        picked, say = vfa.pick(root, lambda i, text: '"kev":{' in text)
        assert set(picked) == {"CVE-2099-60001", "CVE-2099-60002", "CVE-2099-60006"} and picked["CVE-2099-60001"][0] == "2026/2026-12-27.jsonl" and say == []
        # a damaged line costs that line, here and in every reader
        day = root / "2026/2026-12-27.jsonl"
        day.write_text(text.replace('{"id":"CVE-2099-60002"', '{"id":"CVE-2099-60002" oops', 1), encoding="utf-8")
        got, say = vfa.pick(root)
        assert "CVE-2099-60002" not in got and len(got) == 6 and len(say) == 1 and "line 2 could not be read" in say[0], say
        assert any("line 2 could not be read" in x for x in vfa.check(root, rows)) and vfa.line_of(root, "CVE-2099-60003") is not None
        files, notes = vfa.write(root, {"CVE-2099-60002": lines["CVE-2099-60002"]})
        assert files == ["2026/2026-12-27.jsonl"] and day.read_text(encoding="utf-8") == text and len(notes) == 1, "the next write of that file heals it"
        day.write_bytes(text.encode("utf-8").replace(b"Fortinet", b"Fort\xff\xfeinet", 1))
        assert "CVE-2099-60001" not in vfa.pick(root)[0] and len(vfa.pick(root)[0]) == 6, "a byte that is no UTF-8"
        day.write_text(text, encoding="utf-8")
        # a line without a row, a line that the writer would not write so, a file out of order
        vfa.write(root, {"CVE-2099-60010": ("2026/2026-12-27.jsonl", {"id": "CVE-2099-60010", "unstated": ["cvss", "affected"]})})
        assert vfa.check(root, rows) == [f"{vfa.FOLDER}/2026/2026-12-27.jsonl: 1 lines without a row in {vw.FOLDER}/2026/2026-12-27.jsonl: CVE-2099-60010"], vfa.check(root, rows)
        day.write_text(text, encoding="utf-8")
        hand = text.replace('{"id":"CVE-2099-60002",', '{"note":"by hand","id":"CVE-2099-60002",', 1).replace(',"unstated":["cvss"]', "", 1)
        day.write_text(hand, encoding="utf-8")
        said = vfa.check(root, rows)
        assert any("CVE-2099-60002 has unknown keys: note" in x for x in said) and any("neither `cvss` nor `cvss` in `unstated`" in x for x in said), said
        assert vfa.readback(root)[2] == [f"{vfa.FOLDER}/2026/2026-12-27.jsonl: CVE-2099-60002 is not written as the writer writes it"]
        day.write_text("".join(reversed(text.splitlines(keepends=True))), encoding="utf-8")
        assert any("not in the order of the ids" in x for x in vfa.check(root, rows))
        (root / "2026" / "notes.jsonl").write_text("{}\n", encoding="utf-8")
        assert any("no file of the store has this name" in x for x in vfa.check(root, rows))
        (root / "2026" / "notes.jsonl").unlink()
        day.write_text(text, encoding="utf-8")
        assert vfa.check(root, rows) == []
        for stray in ("2026/2026-12-27.tmp", "notes.txt", "2026/deep/2026-12-27.jsonl"):  # what a write that broke off leaves, and what a hand put there: the folder is staged whole
            (root / stray).parent.mkdir(parents=True, exist_ok=True)
            (root / stray).write_text("x", encoding="utf-8")
            assert vfa.check(root, rows) == [f"{vfa.FOLDER}/{stray}: no file of the store has this name"], vfa.check(root, rows)
            (root / stray).unlink()
        # what is no line of the store is never written
        assert vfa.write(root, {"CVE-2099-60001": ("../../x.jsonl", lines["CVE-2099-60001"][1]), "CVE-2099-60002": ("2026/2026-12-27.jsonl", {"id": "CVE-2099-60003"}), "x": ("2026/2026-12-27.jsonl", {"id": "x"})}) == ([], [])


def test_a_facts_file_above_the_mark_costs_its_lines_and_never_a_row():
    keep = vfa.FILE_MAX
    with stream_world() as (repo, net, root, entries):
        vfa.FILE_MAX = 400
        try:
            heard = []
            doc, _ = run_stream(net, root, entries)
            for x in doc["leads"]:
                if not x["disposition"]:
                    vt.drop(RUN, root, x["id"], "gate", "x", **QUIET)
            assert vt.close(RUN, root, entries, say=heard.append) == 0, heard
            rows = vw.load(root / vw.FOLDER)[0]
            said = [x for x in heard if x.startswith("FACTS NOT WRITTEN")]
            assert len(rows) >= 11 and said and all("no row is" in x for x in said) and "more than the 0 MiB" in said[0], heard
            small = lines_of(root)
            assert small and set(small) < set(rows), "the files of the days with few lines were written"
            assert not any(len(f.read_bytes()) > 400 for f in (root / vfa.FOLDER).rglob("*.jsonl"))
            assert vw.check(root / vw.FOLDER) == [] and vfa.check(root / vfa.FOLDER, root / vw.FOLDER) == [] and state_of(root)["cursor"]["commit"], "the rows and the place are as on any day"
            # a file that is above the mark on disk is left alone and read by nobody
            big = root / vfa.FOLDER / "2026" / "2026-12-23.jsonl"
            big.parent.mkdir(parents=True, exist_ok=True)
            big.write_bytes(b'{"id":"CVE-2099-10001","unstated":["cvss","affected"]}\n' * 20)
            before = big.read_bytes()
            commit(repo, "2026-12-25", flaw("CVE-2099-10012", product="Example Gateway 12", published="2026-12-23"))
            heard = []
            assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, say=heard.append) is True
            assert "CVE-2099-10012" in vw.load(root / vw.FOLDER)[0] and big.read_bytes() == before and any(x.startswith("FACTS NOT WRITTEN") for x in heard), heard
        finally:
            vfa.FILE_MAX = keep
        assert vfa.FILE_MAX == 16 << 20 and vw.FILE_MAX == 4 << 20, "the mark of a row file did not move"


def test_every_new_row_gets_a_line_and_a_second_read_writes_nothing():
    with stream_world() as (repo, net, root, entries):
        doc, _ = run_stream(net, root, entries)
        assert not (root / "state").exists(), "a fire writes the store when it closes"
        carried = [json.loads(x) for x in (root / "work" / RUN / vt.ROWS).read_text(encoding="utf-8").splitlines()]
        assert sum("facts" in x for x in carried) == sum("facts" not in x for x in carried) == doc["rows"], "the lines wait beside the rows of the fire"
        quiet(doc, root, RUN, entries)
        rows, lines = vw.load(root / vw.FOLDER)[0], lines_of(root)
        assert set(lines) == set(rows) and len(rows) >= 11, "every row that the new code wrote has a line"
        assert {vw.path_of(r) for r in rows.values()} == {name for name, _ in vfa.pick(root / vfa.FOLDER)[0].values()}, "in the file with the name of the row's file"
        assert all(not vfa._shape(x) for x in lines.values()) and vfa.check(root / vfa.FOLDER, root / vw.FOLDER) == [] and vfa.readback(root / vfa.FOLDER)[2] == []
        one = lines["CVE-2099-10001"]
        assert one["cvss"] == [{"score": 9.8, "version": "3.1", "vector": CRITICAL, "by": "cna"}] and "unstated" not in one, one
        assert one["affected"] == [{"vendor": "Cisco", "product": "Example Gateway 7", "vendor_id": "vendor:cisco", "default": "unaffected", "ranges": [{"introduced": "7.4.0", "fixed": "7.4.9"}], "fixed_versions": ["7.4.9"], "ranges_complete": True}]
        assert lines["CVE-2099-10007"]["kev"] == {"added": "2026-12-23"} and "kev" not in one
        old = lines["CVE-2099-0001"]
        assert old["kev"] == {"added": "2026-12-23"} and old["unstated"] == ["cvss"] and vfa.pick(root / vfa.FOLDER)[0]["CVE-2099-0001"][0] == "older/2026-10.jsonl", "an older flaw that the catalogue lists now: a new row, so a line"
        # a second read with no change writes nothing, and neither does a second close
        before = snapshot(root, "state/cves"), snapshot(root, vfa.FOLDER)
        assert vt.close(RUN, root, entries, **QUIET) in (0, 1) and (snapshot(root, "state/cves"), snapshot(root, vfa.FOLDER)) == before
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, **QUIET) is True
        assert (snapshot(root, "state/cves"), snapshot(root, vfa.FOLDER)) == before, "no byte and no file was touched"
        # a fire whose read was made by the code before the facts still closes: its rows have no line
        commit(repo, "2026-12-25", forti("CVE-2099-50001"), forti("CVE-2099-50002"))
        doc, _ = run_stream(net, root, entries, NEXT, NOW)
        work = root / "work" / NEXT / vt.ROWS
        work.write_text("".join(x + "\n" for x in work.read_text(encoding="utf-8").splitlines() if '"facts"' not in x or "50002" in x), encoding="utf-8")
        quiet(doc, root, NEXT, entries)
        assert {"CVE-2099-50001", "CVE-2099-50002"} <= set(vw.load(root / vw.FOLDER)[0]) and "CVE-2099-50001" not in lines_of(root) and "CVE-2099-50002" in lines_of(root)


def test_a_flaw_that_gets_no_row_gets_no_line():
    """An old flaw that nobody calls exploited, and whose record changes no key of it, gets no row: it gets no line either."""
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        commit(repo, "2026-12-25", flaw("CVE-2099-0009", product="Example Gateway 7", published="2024-01-10", score=9.8))
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, **QUIET) is True
        assert "CVE-2099-0009" not in vw.load(root / vw.FOLDER)[0] and "CVE-2099-0009" not in lines_of(root)
        assert vfa.check(root / vfa.FOLDER, root / vw.FOLDER) == []


def test_a_row_from_before_the_facts_never_gets_a_line_and_a_row_with_a_line_keeps_it_current():
    """No day in the code decides it. The row on file decides: one that was there without a line stays without."""
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        shutil.rmtree(root / vfa.FOLDER)  # the store as the change finds it: rows, and no facts
        day = root / vw.FOLDER / vw.path_of(vw.load(root / vw.FOLDER)[0]["CVE-2099-10001"])
        was = day.read_bytes()
        commit(repo, "2026-12-25", flaw("CVE-2099-10001", product="Example Gateway 7", published="2026-12-23", score=9.1), forti("CVE-2099-50001", published="2026-12-25"))
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, **QUIET) is True
        rows = vw.load(root / vw.FOLDER)[0]
        assert rows["CVE-2099-10001"]["score"][0] == 9.1 and day.read_bytes() != was, "the old row changed for its own reasons, as on any day"
        assert set(lines_of(root)) == {"CVE-2099-50001"} and vfa.line_of(root / vfa.FOLDER, "CVE-2099-10001", rows["CVE-2099-10001"]) is None, "and the facts store did not hear of it"
        assert [f.name for f in (root / vfa.FOLDER).rglob("*.jsonl")] == ["2026-12-25.jsonl"]
        # the record of the new row changes: its line follows. The old row changes again: still no line
        new = forti("CVE-2099-50001", published="2026-12-25", score=7.5, vector="CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H")
        new["containers"]["cna"]["affected"][0]["versions"] = [{"status": "affected", "version": "7.4.0", "lessThanOrEqual": "7.4.9", "versionType": "semver"}]
        commit(repo, "2026-12-26", new, flaw("CVE-2099-10001", product="Example Gateway 7", published="2026-12-23", score=8.1))
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(days=1), **QUIET) is True
        lines = lines_of(root)
        assert set(lines) == {"CVE-2099-50001"} and lines["CVE-2099-50001"]["cvss"][0]["score"] == 7.5 and lines["CVE-2099-50001"]["affected"][0]["ranges"] == [{"scheme": "semver", "introduced": "7.4.0", "last_affected": "7.4.9"}], lines
        assert vw.load(root / vw.FOLDER)[0]["CVE-2099-10001"]["score"][0] == 8.1
        # a change of the record that changes no fact rewrites the row and not the line
        new["containers"]["cna"]["title"] = "Another title"
        before = snapshot(root, vfa.FOLDER)
        commit(repo, "2026-12-27", new)
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(days=2), **QUIET) is True
        assert vw.load(root / vw.FOLDER)[0]["CVE-2099-50001"]["title"] == "Another title" and snapshot(root, vfa.FOLDER) == before
        assert vfa.check(root / vfa.FOLDER, root / vw.FOLDER) == [] and not hasattr(vfa, "FIRST_DAY") and not hasattr(vfa, "FACTS_DAY")


def test_a_line_that_was_not_written_is_owed_named_and_written_when_its_row_is_made_again():
    """The store says from when on a row has a line: the earliest `seen` of a row with one. A later row without a line is owed one."""
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        shutil.rmtree(root / vfa.FOLDER)  # rows from before the store
        store, facts = root / vw.FOLDER, root / vfa.FOLDER
        assert vfa.owed(facts, vw.load(store)[0]) == ("", [], []), "without a line there is no first day, and nothing is owed"
        commit(repo, "2026-12-25", forti("CVE-2099-50001", published="2026-12-25"), forti("CVE-2099-50002", published="2026-12-25"), forti("CVE-2099-50003", published="2026-12-25"))
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, **QUIET) is True
        day = facts / "2026" / "2026-12-25.jsonl"
        whole = day.read_text(encoding="utf-8").splitlines(keepends=True)
        assert [json.loads(x)["id"] for x in whole] == ["CVE-2099-50001", "CVE-2099-50002", "CVE-2099-50003"] and vfa.owed(facts, vw.load(store)[0]) == ("2026-12-25", [], [])
        # the write of two lines failed: one is not there, one says what an earlier read saw
        day.write_text(whole[0] + whole[2].replace('"score":9.8', '"score":5.5'), encoding="utf-8")
        rows = vw.load(store)[0]
        assert rows["CVE-2099-10001"]["seen"] < "2026-12-25" == rows["CVE-2099-50002"]["seen"]
        assert vfa.owed(facts, rows) == ("2026-12-25", ["CVE-2099-50002"], ["CVE-2099-50003"]), vfa.owed(facts, rows)
        assert vfa.check(facts, store) == [], "no file is wrong: what is owed is said beside the faults"
        # a read that reads neither record leaves both (the rows are judged again, their records are not read), and a row from before the store stays without a line
        commit(repo, "2026-12-26", flaw("CVE-2099-10001", product="Example Gateway 7", published="2026-12-23", score=9.1))
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(days=1), **QUIET) is True
        assert vfa.owed(facts, vw.load(store)[0]) == ("2026-12-25", ["CVE-2099-50002"], ["CVE-2099-50003"]) and "CVE-2099-10001" not in lines_of(root)
        # the rows are made again, one with the row unchanged in every key but the title: both lines are there
        again = forti("CVE-2099-50002", published="2026-12-25")
        again["containers"]["cna"]["title"] = "Another title"
        commit(repo, "2026-12-27", again, forti("CVE-2099-50003", published="2026-12-25", score=9.1))
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(days=2), **QUIET) is True
        lines, rows = lines_of(root), vw.load(store)[0]
        assert set(lines) == {"CVE-2099-50001", "CVE-2099-50002", "CVE-2099-50003"} and lines["CVE-2099-50003"]["cvss"][0]["score"] == 9.1 and rows["CVE-2099-50002"]["seen"] == "2026-12-25"
        assert vfa.owed(facts, rows) == ("2026-12-25", [], []) and vfa.check(facts, store) == [] and vfa.readback(facts)[2] == []
        before = snapshot(root, vfa.FOLDER)
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(days=2), **QUIET) is True and snapshot(root, vfa.FOLDER) == before, "and a read after that writes nothing"
    # the rule itself: a row that is made again and has no line gets one from the first day on, never before it, never a withdrawn one
    r = lambda i, seen, **k: {"id": i, "pub": "2026-12-20", "seen": seen, **k}  # noqa: E731
    now = {"CVE-2099-1": r("CVE-2099-1", "2026-12-24"), "CVE-2099-2": r("CVE-2099-2", "2026-12-25"), "CVE-2099-3": r("CVE-2099-3", "2026-12-26"), "CVE-2099-4": r("CVE-2099-4", "2026-12-26", gone="2026-12-27")}
    built = {i: {"id": i, "unstated": ["cvss", "affected"]} for i in now}
    assert set(vfa.changed(built, now, {}, now, {}, None, "2026-12-25", set(now))) == {"CVE-2099-2", "CVE-2099-3"} and vfa.changed(built, now, {}, now, {}, None) == {} == vfa.changed(built, now, {}, now, {}, None, "", set(now))
    assert set(vfa.changed(built, now, {}, now, {}, None, "2026-12-25", {"CVE-2099-3"})) == {"CVE-2099-3"}, "a row that was made again without its record waits: such a line would say that nothing is stated"
    first = vfa.Since()
    for text in (vw.line(r("CVE-2099-10001", "2026-12-24")), vw.line(r("CVE-2099-10002", "2026-12-26")), vw.line(r("CVE-2099-10003", "2026-12-25", title='x","seen":"2020-01-01"')), "{half"):
        first.row(json.loads(text)["id"] if text.startswith('{"id"') else "x", text)
    assert first.day == "", "no line, no day"
    for i in ("CVE-2099-10003", "CVE-2099-10002", "CVE-2099-99999"):
        first.line(i)
    assert first.day == "2026-12-25", "the earliest day a row with a line was first seen, read from the row and not from a title"


def test_a_listing_reaches_the_line_with_its_details_and_its_removal_is_an_event():
    with stream_world() as (repo, net, root, entries):
        catalogue = dict(net.kev())
        catalogue["CVE-2099-60001"] = KEV["CVE-2099-60001"]
        net.kev = lambda: catalogue
        commit(repo, "2026-12-24", STATED["CVE-2099-60001"], STATED["CVE-2099-60002"])
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        rows, lines = vw.load(root / vw.FOLDER)[0], lines_of(root)
        assert rows["CVE-2099-60001"]["exploited"]["by"] == ["kev", "cisa"] and lines["CVE-2099-60001"]["kev"] == KEV_OF_60001 and lines["CVE-2099-60001"]["links"]["kev"]
        assert lines["CVE-2099-60002"]["unstated"] == ["cvss"] and "kev" not in lines["CVE-2099-60002"]
        assert not any(e["what"] == "weaker" for events in vh.load(root / vh.PUBLIC).values() for e in events)
        # CISA changes the due date and the word about ransomware, and lists nothing anew
        catalogue["CVE-2099-60001"] = {**KEV["CVE-2099-60001"], "due": "2027-01-06", "ransomware": "Unknown"}
        catalogue["CVE-2099-10007"] = {**catalogue["CVE-2099-10007"], "due": "2027-01-13", "ransomware": "Known"}  # its lead is closed, so no read makes its row again
        state = state_of(root)
        assert "CVE-2099-10007" not in {*state["carried_over"]["ids"], *(c for d in state["due"] for c in d["cves"])} and lines["CVE-2099-10007"]["kev"] == {"added": "2026-12-23"}
        before = snapshot(root, "state/cves")
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW, **QUIET) is True
        assert lines_of(root)["CVE-2099-60001"]["kev"] == {"added": "2026-12-27", "due": "2027-01-06", "ransomware": "Unknown"} and snapshot(root, "state/cves") == before, "the line hears it, the row has nothing to say"
        assert lines_of(root)["CVE-2099-10007"] == {**lines["CVE-2099-10007"], "kev": {"added": "2026-12-23", "due": "2027-01-13", "ransomware": "Known"}}, "also the line of a flaw that nothing else brings back"
        assert {i: x for i, x in lines_of(root).items() if i not in ("CVE-2099-60001", "CVE-2099-10007")} == {i: x for i, x in lines.items() if i not in ("CVE-2099-60001", "CVE-2099-10007")}
        # a listing that the catalogue did not have: the line of a row on file hears that too
        catalogue["CVE-2099-60002"] = KEV["CVE-2099-60002"]
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(hours=1), **QUIET) is True
        assert lines_of(root)["CVE-2099-60002"]["kev"] == {"added": "2026-12-26", "due": "2027-01-16", "ransomware": "Unknown"} and vw.load(root / vw.FOLDER)[0]["CVE-2099-60002"]["exploited"]["by"] == ["kev"]
        # CISA takes a listing back
        del catalogue["CVE-2099-60001"]
        said = []
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(hours=2), say=said.append) is True
        row, line = vw.load(root / vw.FOLDER)[0]["CVE-2099-60001"], lines_of(root)["CVE-2099-60001"]
        assert row["exploited"]["by"] == ["cisa"] and "kev" not in line and line["links"] == {"ref": lines["CVE-2099-60001"]["links"]["ref"]} and line["affected"] == lines["CVE-2099-60001"]["affected"], line
        events = vh.load(root / vh.PUBLIC)["CVE-2099-60001"]
        weak = [e for e in events if e["what"] == "weaker"]
        assert len(weak) == 1 and weak[0]["why"] == "kev-removed" and weak[0]["run"].endswith("-watch") and "CISA KEV no longer lists it" in weak[0]["note"] and weak[0]["name"] == "Fortinet FortiOS" and weak[0]["facts"]["kev"] is None, weak
        assert vh.last(events)["what"] != "weaker", "what a fire decided about the flaw stands as it stood"
        # and the next read sees nothing new in it
        assert vt.watch(root, net, NAMES, entries, vt.store_rows(entries), NOW + timedelta(hours=3), **QUIET) is True
        assert [e for e in vh.load(root / vh.PUBLIC)["CVE-2099-60001"] if e["what"] == "weaker"] == weak
        # in a fire: CISA's assessment no longer says active, and the public exploit of another record is gone
        calm = json.loads(json.dumps(STATED["CVE-2099-60001"]))
        calm["containers"]["adp"][0]["metrics"][0]["other"]["content"]["options"][0] = {"Exploitation": "none"}
        calm["containers"]["cna"]["references"] = [r for r in calm["containers"]["cna"]["references"] if "exploit" not in r["tags"]]
        calm["cveMetadata"]["dateUpdated"] = "2026-12-28T09:00:00.000Z"
        commit(repo, "2026-12-25", calm)
        doc, _ = run_stream(net, root, entries, NEXT, NOW + timedelta(hours=4))
        assert [(x["cve"], x["why"]) for x in doc["weaker"]] == [("CVE-2099-60001", "cisa-not-active")] and "no source names a public exploit any more" in doc["weaker"][0]["note"], doc.get("weaker")
        quiet(doc, root, NEXT, entries)
        events = vh.load(root / vh.PUBLIC)["CVE-2099-60001"]
        assert [(e["run"][-5:], e["why"]) for e in events if e["what"] == "weaker"] == [("watch", "kev-removed"), ("intel", "cisa-not-active")], events
        assert "exploited" not in vw.load(root / vw.FOLDER)[0]["CVE-2099-60001"] and "ref" not in (lines_of(root)["CVE-2099-60001"].get("links") or {})
        assert vt.close(NEXT, root, entries, **QUIET) in (0, 1) and len([e for e in vh.load(root / vh.PUBLIC)["CVE-2099-60001"] if e["what"] == "weaker"]) == 2, "a second close adds none"


def test_a_record_that_the_facts_cannot_take_apart_still_gets_its_row():
    keep = vs._stated_of
    with stream_world() as (repo, net, root, entries):
        vs._stated_of = lambda raw, *a: 1 / 0 if raw["cveMetadata"]["cveId"] == "CVE-2099-10002" else keep(raw, *a)
        try:
            commit(repo, "2026-12-24", STATED["CVE-2099-60005"])
            doc, _ = run_stream(net, root, entries)
            quiet(doc, root, RUN, entries)
        finally:
            vs._stated_of = keep
        rows, lines = vw.load(root / vw.FOLDER)[0], lines_of(root)
        assert "CVE-2099-10002" in rows and "CVE-2099-10002" not in lines and any("1 new rows have no facts line" in h and "CVE-2099-10002" in h for h in doc["holes"]), doc["holes"]
        assert rows["CVE-2099-60005"]["product"] == "Odd Box" and [p["product"] for p in lines["CVE-2099-60005"]["affected"]] == ["Odd Box", "Plain Box"], "a record with fields in no shape of the schema"
        assert set(rows) - set(lines) == {"CVE-2099-10002"}


def test_the_seed_writes_the_line_of_each_row_it_puts_on_file():
    with stream_world() as (repo, net, root, entries):
        quiet(run_stream(net, root, entries)[0], root, RUN, entries)
        shutil.rmtree(root / vw.FOLDER)
        shutil.rmtree(root / vfa.FOLDER)
        assert vt.seed(root, net, JUDGE, NOW - timedelta(hours=2), 2, False, **QUIET) == 0
        rows = vw.load(root / vw.FOLDER)[0]
        assert rows and set(lines_of(root)) == set(rows) and vfa.check(root / vfa.FOLDER, root / vw.FOLDER) == []
        assert lines_of(root)["CVE-2099-10007"]["kev"] == {"added": "2026-12-23"}
        # --resume fills a gap in the rows, and gives no line to a row that was there without one
        shutil.rmtree(root / vfa.FOLDER)
        gone = root / vw.FOLDER / vw.path_of(rows["CVE-2099-10001"])
        gone.write_text("".join(x + "\n" for x in gone.read_text(encoding="utf-8").splitlines() if "CVE-2099-10001" not in x), encoding="utf-8")
        assert vt.seed(root, net, JUDGE, NOW, 2, True, **QUIET) == 0 and set(lines_of(root)) == {"CVE-2099-10001"} and "CVE-2099-10001" in vw.load(root / vw.FOLDER)[0]


def test_the_facts_from_the_command_line():
    with command_root() as root:
        mine = vw.build(vs.trim(STATED["CVE-2099-60001"]), [vt.kev_mark(KEV["CVE-2099-60001"])], TODAY, LIST)
        vw.write(root / vw.FOLDER, [mine, row()])
        assert "state/cve_facts" not in heard("watch", "--paths")[1].splitlines()
        code, text = heard("check")
        assert code == 0 and "The facts: no line yet in state/cve_facts" in text and "a row without a line says nothing" in text, text
        code, text = heard("status", "CVE-2099-1001")
        assert code == 0 and "Facts: no line" in text and "says nothing" in text, text
        vfa.write(root / vfa.FOLDER, {"CVE-2099-60001": (vw.path_of(mine), fact("CVE-2099-60001", listing=KEV["CVE-2099-60001"]))})
        code, text = heard("status", "CVE-2099-60001")
        assert code == 0 and "Facts in state/cve_facts/2026/2026-12-27.jsonl:" in text and f"Score 9.8, CVSS 3.1, CRITICAL, by cna, {CRITICAL}" in text and "CISA KEV: added 2026-12-27, due 2027-01-17, ransomware Known" in text, text
        assert "Fortinet FortiOS (vendor:fortinet, product:fortinet-fortios): ranges from 7.4.0 to before 7.4.5 (semver); from 7.2.0 through 7.2.9 (semver); from 7.6.0 and later (semver). versions 7.0.3. fixed in 7.4.5" in text, text
        assert "every stated range is here" in text and "Tagged as an exploit: https://research.example.org/poc/1" in text and all(len(x) <= 500 for x in text.splitlines())
        assert "state/cve_facts" in heard("watch", "--paths")[1].splitlines()
        code, text = heard("check")
        assert code == 0 and "The facts: 1 lines in 1 file of state/cve_facts" in text, text
        code, text = heard("readback")
        assert code == 0 and "The facts: 1 lines in 1 file of state/cve_facts read back, 0 not as the writer writes them" in text, text
        # a line without a row, and a line that somebody wrote by hand
        day = root / vfa.FOLDER / "2026/2026-12-27.jsonl"
        day.write_text(day.read_text(encoding="utf-8") + '{"unstated":["cvss","affected"],"id":"CVE-2099-60009"}\n', encoding="utf-8")
        code, text = heard("check")
        assert code == 1 and "1 lines without a row in state/cves/2026/2026-12-27.jsonl: CVE-2099-60009" in text and "CVE-2099-60009 is not written as the writer writes it" in text, text
        code, text = heard("readback")
        assert code == 1 and "NOT AS WRITTEN state/cve_facts/2026/2026-12-27.jsonl: CVE-2099-60009" in text, text
        day.write_text(day.read_text(encoding="utf-8").replace('{"id":"CVE-2099-60001"', "{", 1), encoding="utf-8")
        code, text = heard("check")
        assert code == 1 and "state/cve_facts/2026/2026-12-27.jsonl line 1 could not be read" in text, text
        code, text = heard("status", "CVE-2099-60001")
        assert code == 0 and "Facts: no line" in text, "a damaged line costs that line"


def test_status_check_and_the_watched_paths_from_the_command_line():
    with command_root() as root:
        code, text = heard("status", "cve-2099-1001")
        assert code == 0 and "no row" in text and "no all-clear" in text and heard("status", "x")[0] == 2
        vw.write(root / vw.FOLDER, [row(rule=SEVERE, rule_at=TODAY, exploited={"by": ["kev"], "since": TODAY}), row("GHSA-aaaa-bbbb-cccc", same_as="CVE-2099-1001")])
        code, text = heard("status", "CVE-2099-1001")
        assert code == 0 and f"tracked, raised by the rule {SEVERE}" in text and f"Today the rule {EXPLOITED} decides: entry" in text and "9.8 (CVSS 3.1, the record's author)" in text and "Also under GHSA-aaaa-bbbb-cccc" in text and "in CISA KEV since" in text, text
        assert "state/cves" in heard("watch", "--paths")[1].splitlines()
        code, text = heard("check")
        assert code == 0 and "2 rows in 1 file, from 2026-12-27 on" in text and "13 groups" in text and "15 in config/vulnerability-rules.yaml, 3 with entry, 1 with ignore, 11 with lead" in text and "vendor run" in text, text
        assert "The facts: no line yet in state/cve_facts" in text and "has no line" not in text
        # the facts: from which day on, the rows that are owed a line and the lines that a read could not replace. Words, no failure: no file is wrong
        late = [row("CVE-2099-1002"), row("CVE-2099-1003", score=[7.5, "3.1", "cna"]), row("CVE-2099-1004", gone=TODAY), row("CVE-2099-1005", seen="2026-12-20")]
        vw.write(root / vw.FOLDER, late)
        of = lambda i, n: (vw.path_of(row(i)), {"id": i, "cvss": [{"score": n, "version": "3.1", "by": "cna"}], "unstated": ["affected"]})  # noqa: E731
        assert vfa.write(root / vfa.FOLDER, {"CVE-2099-1001": of("CVE-2099-1001", 9.8), "CVE-2099-1003": of("CVE-2099-1003", 9.8)})[1] == []
        code, text = heard("check")
        assert code == 0 and f"The facts: 2 lines in 1 file of state/cve_facts, for rows first seen from {TODAY} on" in text, text
        assert f"The facts: 2 rows first seen from {TODAY} on have no line, it could not be made or written: CVE-2099-1002, GHSA-aaaa-bbbb-cccc." in text and "CVE-2099-1004" not in text and "CVE-2099-1005" not in text, text
        assert "The facts: 1 line does not hold the score of its row, a newer line could not be written: CVE-2099-1003." in text, text
        assert "python3 tools/vuln.py check names those" in heard("status", "CVE-2099-1002")[1]
        (root / vw.FOLDER / "2026/2026-12-27.jsonl").write_text("{\n", encoding="utf-8")
        code, text = heard("check")
        assert code == 1 and "state/cves/2026/2026-12-27.jsonl" in text, text
        assert heard("replay", "--days", "0")[0] == 2 and heard("replay", "--end", "2099-01-01")[0] == 2


def test_an_advisory_file_from_before_the_change_keeps_its_notes():
    with command_root() as root:
        rows = json.loads((Path(__file__).resolve().parent / "fixtures" / "vuln" / "advisories.json").read_text(encoding="utf-8"))
        old = [{**a, "priority": "high"} for a in rows]
        assert any(a.get("wait") for a in old)
        vuln.STATE.mkdir(parents=True)
        (vuln.STATE / "advisories.json").write_text(json.dumps(old), encoding="utf-8")
        assert [a.get("wait") for a in vuln.kept_advisories()] == [a.get("wait") for a in rows]


def main() -> int:
    tests = [f for name, f in sorted(globals().items()) if name.startswith("test_") and callable(f)]
    bad = 0
    for f in tests:
        try:
            f()
            print(f"  ok   {f.__name__}")
        except Exception as exc:  # noqa: BLE001
            bad += 1
            import traceback
            print(f"  FAIL {f.__name__}: {exc!r}"[:900])
            print("       " + traceback.format_exc().strip().splitlines()[-3].strip() + " " + traceback.format_exc().strip().splitlines()[-2].strip()[:160])
    print(f"{len(tests) - bad}/{len(tests)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

"""Tests of site/cve_history.py and site/cve_stream.py: the triage history of a
CVE, its page, and the rows, parts and page of /vulnerabilities/, with the
facts of a CVE in parts of their own and the script that shows them.

    python3 site/test_cve_pages.py

Reads the fixtures the tools write their tests with (tools/fixtures/vuln/), so
the site and tools/vuln.py cannot drift apart on a shape, and writes its rows
with tools/vuln_rows.py and its facts lines with tools/vuln_facts.py. Builds
nothing. With node it runs assets/js/vulns.js on those files (site/test_vulns.js).
"""

from __future__ import annotations

import contextlib
import copy
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
import build  # noqa: E402  (for mask_secrets, which the callers pass in)
import cve_history as ch  # noqa: E402
import cve_stream as cs  # noqa: E402
import vuln_facts as vfa  # noqa: E402  (tools/, on the path since cve_stream)
import vuln_known as vk  # noqa: E402
import vuln_rows as vw  # noqa: E402

FIX = ROOT / "tools" / "fixtures" / "vuln"
SITE = "https://x.example/"
FAILED: list[str] = []
N = 0


def check(what: str, got: object, want: object = True) -> None:
    global N
    N += 1
    if got != want:
        FAILED.append(what)
        print(f"  FAIL {what}\n       got  {got!r}\n       want {want!r}")


def text(markup: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", markup)).replace("&#x27;", "'").replace(" ,", ",").replace(" :", ":").strip()


def entry(eid: str, cves: list[str], at: str, updates: list[dict] | None = None) -> dict:
    return {"id": eid, "headline": f"Headline of {eid[11:]}", "title": "T", "discovered_at": at, "run_id": f"{at[:10]}T0355Z-intel",
            "cves": [{"id": c} for c in cves], "updates": updates or [], "body": ""}


def upd(at: str, summary: str, rtype: str = "update", **more) -> dict:
    return {"at": at, "type": rtype, "run_id": f"{at[:10]}T0355Z-intel", "summary": summary, **more}


def history(stored: dict, entries: list[dict] = (), **kw) -> dict:
    base = {"first_seen": {}, "named": set(), "carried": set(), "site_url": SITE, "mask": build.mask_secrets}
    return ch.build(stored, entries=list(entries), **(base | kw))


def ev(at: str, what: str, why: str = "", note: str = "", **more) -> dict:
    return {"at": at, "run": f"{at[:10]}T0355Z-intel", "what": what, "why": why, "note": note, "facts": None, **more}


RUN = "runs/{}/".format
STATE = json.loads((FIX / "cve_stream_state.json").read_text(encoding="utf-8"))
ADV = json.loads((FIX / "advisories.json").read_text(encoding="utf-8"))
STORED, STORED_OK = ch.load(FIX / "cve_history.jsonl")

print("== the state of a CVE ==")
H = history(STORED, carried=set(STATE["carried_over"]["ids"]))["cves"]
check("the fixture is read whole", (STORED_OK, len(STORED)), (True, 6))
check("one state for each CVE", {k[-5:]: v["state"] for k, v in H.items()},
      {"20001": "lead", "20002": "lead", "20003": "dropped", "20004": "dropped", "20005": "dropped", "20006": "lead"})
check("the words of the states are the contract's", list(ch.STATE_WORDS.values()), ["Published", "Open lead", "Dropped", "Named in a finding", "Public status weaker"])
check("and they are the ones of the rows", {k: ch.STATE_WORDS[k] for k in ("entry", "lead", "dropped")}, {k: cs.STATUS_WORDS[k] for k in ("entry", "lead", "dropped")})
check("a dropped CVE that returned says when", H["CVE-2099-20001"]["came_back"], "2026-12-22T03:56Z")
check("one that did not says nothing", H["CVE-2099-20005"]["came_back"], None)
check("a drop has its reason in words", (H["CVE-2099-20003"]["reason"], H["CVE-2099-20004"]["reason"]),
      ("not relevant enough for the readers of this site", "a close call, with too little urgency or reach for a finding"))
check("since is the last drop, not the first", H["CVE-2099-20005"]["since"], "2026-10-21T02:56Z")
check("an exploited event alone changes no state", ch.state_of([ev("2026-01-01T00:00Z", "exploited", "kev")])[0], "named")
# A source took back what it said about a CVE that no rule raised and no entry names: a state of its own, never a finding or a decision.
_wk = [ev("2026-12-25T12:00Z", "weaker", "kev-removed", "CISA KEV listed it on 2026-12-20", run="2026-12-25T1200Z-watch", name="Quiet Thing"), ev("2026-12-28T03:55Z", "weaker", "no-public-exploit")]
_W = history({"CVE-2099-0031": _wk, "CVE-2099-0032": _wk[:1], "CVE-2099-0033": [ev("2026-12-20T03:55Z", "dropped", "gate"), *_wk], "CVE-2099-0034": [*_wk, ev("2026-12-29T03:55Z", "lead", "exploited")]},
             [entry("2026-12-24/held", ["CVE-2099-0035"], "2026-12-24T04:00:00Z")], named={"CVE-2099-0032"})["cves"]
check("a CVE with only a weaker status has a state of its own", (_W["CVE-2099-0031"]["state"], _W["CVE-2099-0031"]["since"], _W["CVE-2099-0031"]["reason"], _W["CVE-2099-0031"]["came_back"]),
      ("weaker", "2026-12-28T03:55Z", "no source names a public exploit any more", None))
check("it is never called named, a lead or a drop", ch.STATE_WORDS[_W["CVE-2099-0031"]["state"]], "Public status weaker")
check("one that an entry names stays named, and keeps the event", (_W["CVE-2099-0032"]["state"], _W["CVE-2099-0032"]["reason"], [e["what"] for e in _W["CVE-2099-0032"]["events"]]), ("named", None, ["weaker"]))
check("a weaker status changes no drop and no lead", (_W["CVE-2099-0033"]["state"], _W["CVE-2099-0033"]["since"], _W["CVE-2099-0034"]["state"], _W["CVE-2099-0034"]["came_back"]), ("dropped", "2026-12-20T03:55Z", "lead", None))
_wb = text(ch.render_block(_W["CVE-2099-0031"], prefix="../../", site_url=SITE, run_url=RUN))
check("the sentence says what happened and claims no decision", ("Public status weaker since" in _wb, "No source names a public exploit any more" in _wb or "no source names a public exploit any more" in _wb,
                                                                "No rule raised the CVE and nothing was decided about it. This is no all-clear." in _wb, "Named in a finding" in _wb, "Dropped" in _wb), (True, True, True, False, False))
check("each event has words, its reason and its note", ("Public status weaker" in _wb, "CISA KEV no longer lists it: CISA KEV listed it on 2026-12-20" in _wb, "Found between two runs." in _wb, "Kev-removed" in _wb, "Weaker." in _wb), (True, True, True, False, False))
check("the words of each reason", [ch.WHY_WORDS[k] for k in ("kev-removed", "cisa-not-active", "no-public-exploit")],
      ["CISA KEV no longer lists it", "CISA's assessment no longer says that it is exploited", "no source names a public exploit any more"])
check("the data file says what the state means", all(w in ch.COMMENT for w in ("weaker (no entry holds or names it", "why of weaker: kev-removed | cisa-not-active | no-public-exploit")))
check("an exploited event and a weaker one of one minute keep their order", [e["what"] for e in ch._sorted([ev("2026-12-25T12:00Z", "dropped"), ev("2026-12-25T12:00Z", "weaker"), ev("2026-12-25T12:00Z", "lead")])], ["lead", "weaker", "dropped"])
check("such a CVE gets no page and stays out of the index of leads and drops", _W["CVE-2099-0031"]["state"] in ("lead", "dropped"), False)
check("a carried CVE is an open lead without an event", history({}, carried={"CVE-2099-0001"})["cves"]["CVE-2099-0001"]["state"], "lead")
_e1 = entry("2026-12-24/gate", ["CVE-2099-20001", "CVE-2099-20003"], "2026-12-24T06:30:00Z") | {"run_id": "2026-12-24T0615Z-intel"}  # a later fire
H2 = history(STORED, [_e1], first_seen={"CVE-2099-20001": "2026-12-24"}, named={"CVE-2099-0009"}, carried=set(STATE["carried_over"]["ids"]))["cves"]
check("an entry goes before everything stored", (H2["CVE-2099-20001"]["state"], H2["CVE-2099-20003"]["state"]), ("entry", "entry"))
check("a lead that was dropped and got an entry came back", H2["CVE-2099-20003"]["came_back"], "2026-12-24T06:30:00Z")
check("a CVE an entry only names", (H2["CVE-2099-0009"]["state"], H2["CVE-2099-0009"]["events"]), ("named", []))
check("what a fire left out of a covered CVE later is no return",
      history({"CVE-2099-0007": [ev("2026-12-25T05:00Z", "dropped", "gate")]}, [entry("2026-12-20/a", ["CVE-2099-0007"], "2026-12-20T04:00:00Z"),
                                                                            entry("2026-12-26/b", ["CVE-2099-0007"], "2026-12-26T04:00:00Z")])["cves"]["CVE-2099-0007"]["came_back"], None)
check("no input is changed", STORED == ch.load(FIX / "cve_history.jsonl")[0])

print("== events from the entries ==")
_multi = entry("2026-12-01/many", ["CVE-2099-0001", "CVE-2099-0002"], "2026-12-01T04:00:00Z", [
    upd("2026-12-02T04:00:00Z", "CVE-2099-0001 has a public exploit now."),
    upd("2026-12-03T04:00:00Z", "The vendor withdrew the second build."),
    upd("2026-12-04T04:00:00Z", "A word was wrong.", "correction"),
    upd("2026-12-05T04:00:00Z", "Better wording.", "improvement"),
    upd("2026-12-06T04:00:00Z", "Product key set.", internal=True)])
M = history({}, [_multi])["cves"]
check("an update about another flaw of the entry is left out", [x["what"] for x in M["CVE-2099-0002"]["events"]], ["published", "updated", "corrected"])
check("the flaw it names has it", [x["what"] for x in M["CVE-2099-0001"]["events"]], ["published", "updated", "updated", "corrected"])
_late = entry("2026-12-01/late", ["CVE-2099-0003"], "2026-12-01T04:00:00Z", [
    upd("2026-12-03T04:00:00Z", "Older change."), upd("2026-12-09T04:00:00Z", "Adds CVE-2099-0003.", fields=["cves", "body"]), upd("2026-12-10T04:00:00Z", "Later change.")])
L = history({}, [_late], first_seen={"CVE-2099-0003": "2026-12-09"})["cves"]["CVE-2099-0003"]
check("an entry that got the CVE later did not cover it on its first day", [(x["what"], x["at"][:10]) for x in L["events"]],
      [("added", "2026-12-09"), ("updated", "2026-12-10")])
check("and the state starts there", L["since"][:10], "2026-12-09")
check("without such a record the entry's own day stands", history({}, [entry("2026-12-01/x", ["CVE-2099-0003"], "2026-12-01T04:00:00Z")],
      first_seen={"CVE-2099-0003": "2026-12-09"})["cves"]["CVE-2099-0003"]["since"][:10], "2026-12-01")

print("== reading the file ==")
with tempfile.TemporaryDirectory() as _td:
    _p, _q = Path(_td) / "a.jsonl", Path(_td) / "b.jsonl"
    check("no file is no history and no damage", ch.load(_p), ({}, True))
    _good = json.dumps({"id": "CVE-2099-0001", "events": [ev("2026-12-02T00:00Z", "dropped", "gate"), ev("2026-12-01T00:00Z", "lead", "critical")]})
    _p.write_text(_good + "\n\n{broken\n" + json.dumps({"id": "../../x", "events": []}) + "\n[1]\n", encoding="utf-8")
    _q.write_text(json.dumps({"id": "CVE-2099-0001", "events": [ev("2026-12-01T00:00Z", "lead", "critical"), ev("2026-12-05T00:00Z", "returned", "exploited"), "x"]}), encoding="utf-8")
    with contextlib.redirect_stderr(io.StringIO()) as _err:
        _got, _ok = ch.load(_p, _q)
    check("two files are one history without a double event, oldest first", [x["what"] for x in _got["CVE-2099-0001"]], ["lead", "dropped", "returned"])
    check("an id that is none never becomes a page", list(_got), ["CVE-2099-0001"])
    check("damage is announced and the rest stands", (_ok, _err.getvalue().count("warning: ")), (False, 2))
    check("and the data file says so", history(_got, ok=_ok)["status"], "incomplete")

print("== the timeline ==")


def block(rec: dict) -> str:
    return ch.render_block(rec, prefix="../../", site_url=SITE, run_url=lambda r: "" if r.startswith("2026-10-19") else RUN(r))


def kinds(markup: str) -> list[str]:
    """The kind of each event of the history, in the order of the page."""
    return re.findall(r"</time> <b>([^<]+)</b>", markup[markup.index("<summary"):] if "<summary" in markup else "")


B = block(H2["CVE-2099-20001"])
check("the decision stands in a sentence above its history", text(B).startswith("What was decided Published on 24 Dec 2026 . It was dropped before and came back on 22 Dec 2026 . History, 3 events"))
check("newest first, with the words of the contract", kinds(B), ["Published.", "Back as a lead.", "Dropped."])
check("the entry is linked", 'href="../../entries/2026-12-24/gate/">Headline of gate</a>' in B)
check("the old reason and the new fact both stand", all(w in text(B) for w in (
    "A close call, with too little urgency or reach for a finding: hosted instances patched by the vendor", "Exploited: CISA KEV since 2026-12-22")))
check("each drop has the all-clear warning only where the CVE is dropped now", ["not an all-clear" in block(H2[c]) for c in ("CVE-2099-20001", "CVE-2099-20005")], [False, True])
check("with what the record said each time", all(w in text(B) for w in (
    "CVSS 8.6 by the record's author", "CISA's assessment: exploitation none, automatable no, impact partial", "exploitation active")))
check("a run is linked, one without a page is not", (len(re.findall(r'href="../../runs/[^"]+/">Run of \d+ \w+ \d{4}, \d\d:\d\d</time> UTC|href="../../runs/[^"]+/">Run of \d+ \w+ \d{4}', B)), block(H["CVE-2099-20005"]).count("Run of ")), (3, 1))
check("a watch is no run", "Found between two runs." in block(H["CVE-2099-20002"]) and "runs/" not in block(H["CVE-2099-20002"]))
check("a reason in brackets loses them", "no fix (yet)" in text(block(history({"CVE-2099-0014": [ev("2026-12-02T04:00Z", "dropped", "borderline", "no fix (yet)")]})["cves"]["CVE-2099-0014"]))
      and "(vendor" not in text(block(history({"CVE-2099-0014": [ev("2026-12-02T04:00Z", "dropped", "borderline", "(vendor reports attacks).")]})["cves"]["CVE-2099-0014"])))
check("a drop is marked as a decision, not an all-clear", "This is a decision about publishing, not an all-clear." in text(block(H["CVE-2099-20005"])))
_said3 = block(H["CVE-2099-20003"])
check("the reason stands in the words of the site, and the agent's note is one level down, in a closed block that says whose words it is (S-013)", (
    "Not relevant enough for the readers of this site." in _said3[:_said3.index("<details")], "A home router" in _said3[:_said3.index("<details")],
    "in its own words" in _said3, "A home router" in _said3[_said3.index("<details"):], "<details open" in _said3), (True, False, True, True, False))
_one = block(history({"CVE-2099-0016": [ev("2026-12-24T04:24Z", "dropped", "borderline", "out of nexus. Reopen on a report")]})["cves"]["CVE-2099-0016"])
check("a single drop has a closed block of its own for the note", "<summary>Note of the agent that decided, in its own words</summary>" in _one and "out of nexus" not in _one[:_one.index("<details")])
_who = history({"CVE-2099-0015": [ev("2026-12-24T04:24Z", "dropped", "borderline", "x", name="Bangladesh GeoServer")]})["cves"]["CVE-2099-0015"]
ch.PRODUCTS = {"geoserver": "product:geoserver", "joomla": "product:joomla"}
check("a name is the product of the record, else the known product in the words of the run (S-013)", (
    ch.name_of(_who), ch.name_of(_who, None, {"vendor": "OSGeo", "product": "GeoServer"}), ch.subject_name("OS CCK for Joomla", ch.PRODUCTS), ch.subject_name("Some Box 3", ch.PRODUCTS)),
    ("GeoServer", "OSGeo GeoServer", "OS CCK for Joomla", "Some Box 3"))
ch.PRODUCTS = {}
check("a run has the time of its id, not of the event (S-009)", "Run of 24 Dec 2026 03:55 UTC" in text(block(_who)))
check("no row prints a note of an agent", ch.short_reason(_who), "A close call, with too little urgency or reach for a finding")
check("one event is told once", ["History" in block(history({"CVE-2099-0014": [ev(f"2026-12-0{d}T04:00Z", "dropped", "gate", "x") for d in range(1, n)]})["cves"]["CVE-2099-0014"]) for n in (2, 3)], [False, True])
check("a CVE that is only named says so", "Nothing was decided about the CVE itself." in block(H2["CVE-2099-0009"]))
_long = {"CVE-2099-0005": [ev(f"2026-11-{d:02d}T04:00Z", "dropped", "gate", f"Round {d}") for d in range(1, 15)]}
_lb = block(history(_long)["cves"]["CVE-2099-0005"])
check("a long history waits behind one line and loses nothing", (len(kinds(_lb)), "History, 14 events" in _lb, "<details open" in _lb), (14, True, False))
_busy = entry("2026-12-01/busy", ["CVE-2099-0006"], "2026-12-01T04:00:00Z", [upd(f"2026-12-{d:02d}T04:00:00Z", f"Vendor {d} lists a build.") for d in range(2, 20)]
              + [upd("2026-12-01T09:00:00Z", "x", change={"kind": "exploited", "line": "Attacks were seen"})])
_bb = block(history({}, [_busy])["cves"]["CVE-2099-0006"])
check("many changes of an entry do not hide the decisions", (kinds(_bb).count("Updated."), "15 earlier changes" in _bb, "Now exploited: Attacks were seen" in text(_bb)), (4, True, True))

# A lead with three CVEs whose entry names one: stream-close drops the two others (tools/vuln_history.py).
_note = "The entry {} came from this lead and does not name this CVE".format
_part = {"CVE-2099-0011": [ev("2026-12-24T03:55Z", "lead", "critical"), ev("2026-12-24T04:40Z", "dropped", "not-in-entry", _note("2026-12-24/gate"), name="Example Gateway")],
         "CVE-2099-0012": [ev("2026-12-24T04:40Z", "dropped", "not-in-entry", _note("2026-12-24/folded"))],
         "CVE-2099-0013": [ev("2026-12-24T04:40Z", "dropped", "not-in-entry", _note("2026-12-24/gone"))]}
_gate = entry("2026-12-24/gate", ["CVE-2099-20001"], "2026-12-24T04:30:00Z", [upd("2026-12-25T04:00:00Z", "x", merged_from="2026-12-24/folded")])
_hp = history(_part, [_gate])["cves"]
check("a CVE its lead's entry does not name is dropped, not open", [(r["state"], r["reason"]) for r in (_hp[c] for c in _part)],
      [("dropped", "the published finding on this product does not name it")] * 3)
check("with a link to that entry, a folded one to its survivor", [_hp[c]["events"][-1]["entry"] for c in _part], ["2026-12-24/gate"] * 2 + [None])
_b11 = block(_hp["CVE-2099-0011"])
check("the row says it once", ('href="../../entries/2026-12-24/gate/">See the published finding</a>' in _b11, text(_b11).count("he published finding on this product does not name it"), "came from this lead" in _b11, "not an all-clear" in _b11), (True, 2, False, True))
check("an entry this site does not have is named, not linked", ("<a href=\"../../entries" in block(_hp["CVE-2099-0013"]), "2026-12-24/gone" in block(_hp["CVE-2099-0013"])), (False, True))
check("the CVEs that wait for a fire", [ch.carried_ids(x) for x in ({"carried_over": {"ids": ["CVE-2099-0001", "x", 3]}}, {"carried_over": None}, None, {"status": "unreadable"})],
      [{"CVE-2099-0001"}, set(), set(), set()])

# Review R8, B: what a fire left out about a CVE that an entry holds is no drop of the CVE.
_held = entry("2026-11-01/held", ["CVE-2099-0021", "CVE-2099-0022"], "2026-11-01T04:30:00Z", [upd("2026-11-05T04:30:00Z", "x", "improvement", fields=["cves"])])
_late = history({"CVE-2099-0021": [ev("2026-10-20T03:55Z", "dropped", "gate", "no source", name="Early name"), ev("2026-11-01T03:55Z", "dropped", "duplicate", "same fire"),
                                   ev("2026-11-08T03:55Z", "dropped", "borderline", "an exploit module changes no decision", name="Modules for a gateway")],
                 "CVE-2099-0022": [ev("2026-11-03T03:55Z", "dropped", "gate", "no detail"), ev("2026-11-09T03:55Z", "dropped", "gate", "later")],
                 "CVE-2099-0023": [ev("2026-11-08T03:55Z", "dropped", "borderline", "named in the text of an entry only")]},
                [_held], first_seen={"CVE-2099-0021": "2026-11-01", "CVE-2099-0022": "2026-11-05"}, named={"CVE-2099-0023"})["cves"]
check("only a drop before the entry is a drop, also in the fire that published it", [e["what"] for e in _late["CVE-2099-0021"]["events"]], ["dropped", "covered", "published", "covered"])
check("an entry that got the CVE later covers it from then on", [e["what"] for e in _late["CVE-2099-0022"]["events"]], ["dropped", "added", "covered"])
check("a CVE an entry holds is never dropped, one its text names can be", [r["state"] for r in _late.values()], ["entry", "entry", "dropped"])
check("a report left out is no return", [r["came_back"] for r in _late.values()], ["2026-11-01T04:30:00Z", "2026-11-05T04:30:00Z", None])
_only = history({"CVE-2099-0021": [ev("2026-11-08T03:55Z", "dropped", "borderline", "x")]}, [_held], first_seen={"CVE-2099-0021": "2026-11-01"})["cves"]["CVE-2099-0021"]
check("a CVE that was never dropped did not come back", (_only["came_back"], _only["reason"], "Dropped" in block(_only)), (None, None, False))
_b21 = block(_late["CVE-2099-0021"])
check("the row says what happened and links the entry", (kinds(_b21), 'href="../../entries/2026-11-01/held/">The published finding stands</a>.' in _b21, "An exploit module changes no decision" in text(_b21) or "an exploit module changes no decision" in text(_b21)),
      (["New report not added.", "Published.", "New report not added.", "Dropped."], True, True))
check("a drop line gives no name to a CVE that an entry holds", (ch.name_of(_late["CVE-2099-0021"]), [e["name"] for e in _late["CVE-2099-0021"]["events"]]), ("", [None] * 4))

print("== a page for a history alone ==")


def page(cid: str, rec: dict, lead: dict | None = None) -> str:
    return ch.render_page_body(cid, rec, prefix="../../", site_url=SITE, run_url=RUN, lead=lead)


_leads = {c["id"]: x for x in STATE["leads"] for c in x["cves"]}
P3 = page("CVE-2099-20003", H["CVE-2099-20003"], _leads["CVE-2099-20003"])
check("the id is the title, the product and the record's own title follow", (re.search(r"<h1[^>]*>(.*?)</h1>", P3)[1], "Facts Example command injection" in text(P3)), ('<span class="nb">CVE-2099-20003</span> D-Link DIR-868L', True))
check("state, exploitation with its day, and score", all(w in text(P3) for w in (
    "Dropped on 24 Dec 2026", "Exploited No report on file. Check CISA KEV . CISA knew a public exploit on 24 Dec 2026 .", "CVSS 9.8 by the record's author")))
check("a KEV listing is said with its day", "Yes, in CISA KEV since 22 Dec 2026" in text(page("CVE-2099-20001", H["CVE-2099-20001"])))
check("a backfilled drop has no facts and claims none", ("No report on file." in page("CVE-2099-20005", H["CVE-2099-20005"]), "CVSS" in page("CVE-2099-20005", H["CVE-2099-20005"])), (True, False))
check("a name kept in the history outlives the stream", "Example Shop" in page("CVE-2099-0008", history({"CVE-2099-0008": [ev("2025-01-01T00:00Z", "dropped", "gate", name="Example Shop")]})["cves"]["CVE-2099-0008"]))
check("the page is small: no block without content", (max(len(page(c, r)) for c, r in H.items()) < 3600, re.findall(r"<h2[^>]*>([^<]+)", P3)), (True, ["Facts", "What was decided", "Public record"]))
check("the page of a dropped CVE does not explain the pipeline (D-167)", re.findall(r"Leads are computed|Agents decide|triage", text(page("CVE-2099-20003", H["CVE-2099-20003"]))), [])
check("a finding that names it in passing is linked", '<a href="../../entries/x/">A &lt;b&gt;</a>' in ch.render_page_body("CVE-2099-20003", H["CVE-2099-20003"], prefix="../../", site_url=SITE, run_url=RUN, named=[("../../entries/x/", "A <b>")]))
check("a drop leaves the index after a year, an open lead never", [ch.in_index(H[c], d) for c, d in (
    ("CVE-2099-20003", "2027-12-20"), ("CVE-2099-20003", "2027-12-25"), ("CVE-2099-20002", "2030-01-01"))], [True, False, True])
_ix = ch.index_row("CVE-2099-20003", H["CVE-2099-20003"], _leads["CVE-2099-20003"])
check("a row of the search index", (_ix["title"], _ix["last_covered"]), ("D-Link DIR-868L", "2026-12-24"))
check("the reason of a drop in one line", ch.short_reason(H["CVE-2099-20003"]), "Not relevant enough for the readers of this site")

# Review R9: X1 (an absence is no statement), X5 (each drop its own reason), X8 (a later drop is no withdrawal).
_kev = ch.kev_block({"kev": {"read_at": "2026-12-26T10:52:00Z", "listed": {"CVE-2099-20003": "2021-11-03", "CVE-2099-20005": "2025-05-19", "CVE-2099-0009": "2022-01-02", "x": "2022-01-02", "CVE-2099-0001": "<b>"}}})
check("the KEV block is read, what is no id or no day is left out", (_kev["read_at"][:10], sorted(_kev["listed"])), ("2026-12-26", ["CVE-2099-0009", "CVE-2099-20003", "CVE-2099-20005"]))
check("without a block nobody has looked", [ch.kev_block(x) for x in (None, {}, {"status": "unreadable"}, {"kev": None}, {"kev": {"listed": []}})], [{"read_at": None, "listed": {}}] * 5)
_none = {"kev": False, "exploited": False}
_all = {**H, **H2}
_said = [text(ch.exploited(c, _all.get(c), kev=_kev, stated=st)[0]) for c in _kev["listed"] for st in (None, _none)]
check("no CVE of the stored list prints a no", [x for x in _said if re.search(r"\b[Nn]o(t|ne)?\b", x) or not re.match(r"Yes, in CISA KEV since \d+ \w+ 20", x)], [])
check("the day is marked as computed, with the day of the read", text(ch.exploited("CVE-2099-0009", None, kev=_kev)[0]), "Yes, in CISA KEV since 2 Jan 2022 (catalogue read 26 Dec 2026 )")
_no = ch.kev_block(None)
check("what the entries say stays theirs", [ch.exploited("CVE-2099-0001", None, kev=_no, stated=s)[0] for s in ({"kev": True, "exploited": True}, {"kev": False, "exploited": True}, _none)],
      ["Yes, in CISA KEV", "Yes", "No report in our findings"])
check("without an entry nobody has assessed it, and the catalogue is one click away", ch.exploited("CVE-2099-0001", None, kev=_kev),
      (f'No report on file. <a href="{ch.KEV_URL}" target="_blank" rel="noopener noreferrer">Check CISA KEV</a>.', ""))
check("the state stands above a report that was left out later", (text(_b21).index("Published on 1 Nov 2026") < text(_b21).index("New report not added")), True)
_pub = "".join([_b21, P3, B, *ch.STATE_WORDS.values(), *ch.WHAT_WORDS.values(), *ch.WHY_WORDS.values()])
check("nothing calls an entry reviewed", re.search(r"reviewed entry", _pub, re.I), None)

print("== words of outside records ==")
_key = "ghp_" + "a1B2" * 9
_odd = history({"CVE-2099-0004": [ev("2026-12-01T00:00Z", "dropped", "gate", f"<script>x</script> \u2014 [doc](https://a.example/x) `code` CODE7 {_key}", name=f"<b>{_key}")]})
_oh = page("CVE-2099-0004", _odd["cves"]["CVE-2099-0004"])
check("nothing of a note is markup", ("<script" in _oh, "<b>[" in _oh, "\u2014" in _oh, "&lt;script&gt;" in _oh, "&amp;lt;" in _oh, "doc code" in _oh), (False, False, False, True, False, True))
check("no string in the shape of a key leaves", (_key in json.dumps(_odd), _key in _oh, "[removed]" in _oh), (False, False, True))
check("a renderer placeholder is broken up", re.search(r"CODE\d", _oh), None)
_unknown = history({"CVE-2099-0004": [ev("2026-12-01T00:00Z", "re-scored", "new-word", "n")]})["cves"]["CVE-2099-0004"]
check("a word this site does not know still shows", (_unknown["state"], "Re scored. New-word: n" in text(block(_unknown))), ("named", True))

print("== words of the new sources and of the rules ==")
_adm1 = history({"CVE-2099-0040": [ev("2026-12-26T04:00Z", "admitted", "score", facts={"score": 9.1, "by": "cisa", "exploited": ["euvd", "msrc"]})],
                 "GHSA-aaaa-bbbb-cccc": [ev("2026-12-26T04:00Z", "dropped", "gate", "no use here")]})["cves"]
check("an admitted finding is an open lead until its entry stands", _adm1["CVE-2099-0040"]["state"], "lead")
_a40 = page("CVE-2099-0040", _adm1["CVE-2099-0040"])
check("its page says that an entry follows", all(w in text(_a40) for w in ("Finding due since 26 Dec 2026 . A rule admitted it, so a finding will be published.", "Admitted by a rule. A score that a rule asks for",
      "exploited, says ENISA's EUVD and Microsoft", "Exploited Yes, says ENISA's EUVD and Microsoft")))
_gh = page("GHSA-aaaa-bbbb-cccc", _adm1["GHSA-aaaa-bbbb-cccc"])
check("an advisory without a CVE has GitHub's id and address, and no CVE record", (">GHSA-aaaa-bbbb-cccc</h1>" in _gh, "https://github.com/advisories/GHSA-aaaa-bbbb-cccc" in _gh, "cve.org" in _gh), (True, True, False))
check("a finding that waits for its entry is carried", ch.carried_ids({"due": [{"id": "due-1", "cves": ["CVE-2099-0041"], "disposition": None}, {"id": "due-2", "cves": ["CVE-2099-0042"], "disposition": "entry:x"}]}), {"CVE-2099-0041"})

print("== the rows of /vulnerabilities/ ==")
KW = {"entries": [entry("2026-12-24/example-gateway-9-0-7", ["CVE-2099-10001"], "2026-12-24T04:30:00Z")], "site_url": SITE,
      "cve_pages": set(STORED), "product_url": lambda k: f"entities/{k}/", "mask": build.mask_secrets}
TODAY = "2026-12-26"


def row(rid: str, pub: str = "2026-12-20", **more) -> dict:
    return {"id": rid, "pub": pub, "seen": pub, "mod": pub, "vendor": "Example", "product": "Gateway", "more": 0, "title": f"Flaw of {rid}", "score": [9.8, "3.1", "cna"], "way": "",
            "exploited": None, "poc": [], "auto": None, "impact": None, "ref": "", "src": ["cve"], **more}


ROWS = [
    row("CVE-2099-10001", exploited={"by": ["kev", "euvd"], "since": "2026-12-23"}, rule="exploited-in-a-well-known-product", rule_at="2026-12-23", known="network-edge", src=["cve", "kev", "euvd"]),
    row("CVE-2099-20001", title="Bad \u2014 <b>title</b> CODE7", rule="came-back", poc=["ref", "cisa"]),
    row("CVE-2099-20003", score=[9.8, "3.1", "cisa"], rule="severe-in-a-well-known-product"),
    row("CVE-2099-30001", score=[5.0, "4.0", "cna"], no_action=True, more=2, ref="https://vendor.example/adv"),
    row("CVE-2099-30002", score=None, title="No score yet", ref="javascript:alert(1)"),
    row("GHSA-aaaa-bbbb-dddd", vendor="npm", product="left-pad", src=["github"]),
    row("GHSA-aaaa-bbbb-eeee", same_as="CVE-2099-30001", src=["github"]),
    row("CVE-2099-30003", pub="2026-08-01", mod="2026-12-25", title="An old one that changed"),
    row("CVE-2099-30004", pub="2026-08-01", mod="2026-08-02", title="An old one that did not"),
    row("CVE-2099-40001", rule="exploited-in-a-well-known-product", known="mail"),
]
DUE = {"id": "due-1", "rule": "exploited-in-a-well-known-product", "family": "mail", "cves": ["CVE-2099-40001"], "facts": {}, "first_day": "2026-12-26", "disposition": "wait", "wait": {"tried": "the vendor's page answers 404"}}
RSTATE = dict(STATE, due=[DUE], reads=[dict(STATE["reads"][0], rows=44, due=3), *STATE["reads"][1:]])


def view(state: object = RSTATE, rows: list[dict] = ROWS, spoil=None, today: str = TODAY, entries: list[dict] = KW["entries"], products: dict | None = None, names: dict | None = None,
         facts: list[dict] | None = None, scope: str | None = None) -> tuple[dict, str]:
    """(the view, the page) of rows that vuln_rows.write put on disk, and of the facts lines that vuln_facts.write put
    beside them, each in the file of its row. `spoil` gets the folder of the rows, the facts stand in `cve_facts` beside
    it. `scope` is which facts lines go out, "listed" or "all" (None: the setting of the site)."""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "cves"
        vw.write(root, rows)
        pub = {r["id"]: r for r in rows}
        vfa.write(vfa.root_of(root), {x["id"]: (vw.path_of(pub[x["id"]]), x) for x in facts or []})
        if spoil:
            spoil(root)
        got, lost = cs.load_rows(root, today, {*STORED, *(c["id"] for e in entries for c in e["cves"])})
        kev = ch.kev_block(state)
        stored = cs.with_aliases(STORED, got)
        hist = history(stored, entries, carried=ch.carried_ids(state), named={"CVE-2099-0009"})["cves"]
        cves = {c["id"]: {"cvss": "9.1", "exploited": False, "entry_ids": [e["id"]]} for e in entries for c in e["cves"]}
        v = cs.build_rows(got, lost, stored=stored, history=hist, state=state, cves=cves, mentions={"CVE-2099-0009": [e["id"] for e in entries]}, entries=entries,
                          names={"CVE-2099-0009": ("A named flaw", "Example Mail"), **(names or {})}, kev=kev, reason=ch.short_reason, pages=set(STORED) | set(cves), products=products or PRODUCTS,
                          today=today, built=f"{today}T12:00:00Z", mask=build.mask_secrets, facts_at=(vfa.root_of(root), root) if facts is not None else None, facts_on_site=scope)
    return v, cs.render_body(v, cs.build(state, None, **KW), prefix="../", site_url=SITE)


def quiet(fn, *a, **kw):
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        return fn(*a, **kw), err.getvalue()


PRODUCTS = cs.known_products()
V, VH = view()
R, VT = V["rows"], text(VH)
check("one status for each row, from entries, open leads and decisions", {i: r["status"] for i, r in R.items() if i.startswith(("CVE-2099-1", "CVE-2099-3", "CVE-2099-4", "GHSA"))
      or i in ("CVE-2099-20001", "CVE-2099-20003")}, {
    "CVE-2099-10001": "entry", "CVE-2099-20001": "lead", "CVE-2099-20003": "dropped", "CVE-2099-30001": "tracked", "CVE-2099-30002": "tracked", "CVE-2099-30003": "tracked",
    "CVE-2099-30004": "tracked", "CVE-2099-40001": "due", "GHSA-aaaa-bbbb-dddd": "tracked"})
check("a tracked CVE has no page here, a dropped one has", (R["CVE-2099-30001"].get("page"), R["CVE-2099-20003"].get("page")), (None, True))
def _row(x: dict) -> str:
    return "".join(cs.row_cells(x, prefix="../"))


_r = {i: _row(x) for i, x in R.items()}
check("no row names the site's own finding as who says it (D-158)", [i for i in _r if re.search(r"published (?:entry|finding)", text(_r[i]))], [])
check("so its row opens the public record, and that of the dropped one the page", ('href="https://www.cve.org/CVERecord?id=CVE-2099-30001" target="_blank"' in _r["CVE-2099-30001"],
      'href="../entities/CVE-2099-20003/"' in _r["CVE-2099-20003"]), (True, True))
check("a row names whose score it is", [re.search(r"Score by ([^.]*?, CVSS [\d.]+)", text(_r[i])) and re.search(r"Score by ([^.]*?, CVSS [\d.]+)", text(_r[i]))[1] for i in ("CVE-2099-30001", "CVE-2099-30002", "GHSA-aaaa-bbbb-dddd")],
      ["the record's author, CVSS 4.0.", None, "GitHub, CVSS 3.1."])
check("and that of one with a page stands there", "Score by CISA, CVSS 3.1" in text(ch.render_page_body("CVE-2099-20003", H["CVE-2099-20003"], prefix="../../", site_url=SITE, run_url=RUN, row=R["CVE-2099-20003"])))
check("the status, exploitation, fix and score of a row are words in cells of their own", [re.sub(r"<[^>]+>", " ", c).split()[:3] for c in re.findall(r'<td role="cell".*?</td>', _r["CVE-2099-10001"])][1:4],
      [["Exploited,", "KEV"], [], ["9.8"]])
check("the rule that chose it, its sources and who exploits it stand on its page", [w for w in ("Exploited, says CISA KEV and ENISA's EUVD", "Named by the CVE list, CISA KEV and ENISA's EUVD.")
      if w not in text(ch.record_html("CVE-2099-10001", R["CVE-2099-10001"]))], [])
check("a row that a rule chose says which", "Chosen by a rule: " in text(_r["CVE-2099-20003"] + _r["CVE-2099-20001"]) and not re.search(r"(?:severe|came|exploited)-", text(_r["CVE-2099-20003"] + _r["CVE-2099-20001"])))
check("an entry links its headline", '<a href="../entries/2026-12-24/example-gateway-9-0-7/">Headline of example-gateway-9-0-7</a>' in _r["CVE-2099-10001"])
check("a dropped one gives the reason", "Not relevant enough for the readers of this site" in _r["CVE-2099-20003"] and "A home router" not in _r["CVE-2099-20003"])
check("a returned one says so", "Came back on 22 Dec 2026" in text(_r["CVE-2099-20001"]))
check("a finding that waits has a label of its own, and says what it waits for", ("Finding due since 26 Dec 2026 Waits for a page that can be cited. Tried so far: the vendor's page answers 404" in text(_r["CVE-2099-40001"]),
      "Open lead" in _r["CVE-2099-40001"]), (True, False))
_carried = view(state=dict(RSTATE, due=[dict(DUE, disposition=None, wait=None)]))[0]["rows"]["CVE-2099-40001"]
check("one that no fire has looked at is due as well", (_carried["status"], _carried["why"]), ("due", "The next run writes it"))
_mis = view(state=dict(RSTATE, due=[dict(DUE, disposition="mismatch")], carried_over={"count": 1, "ids": ["CVE-2099-40001"]}))[0]["rows"]["CVE-2099-40001"]
check("one that was sent back as a lead is no longer due", (_mis["status"], _mis["why"]), ("lead", "Waits for the next run"))
check("the page, the data and the script have the label", (">Finding due</button>" in VH, V["index"]["words"]["status"]["due"], V["index"]["totals"]["due"], V["index"]["counts"][0]["due"]), (True, "Finding due", 1, 1))
check("no customer action needed is a plain word, further products are counted", ("No action for customers, says Microsoft" in _r["CVE-2099-30001"], "and 2 more" in _r["CVE-2099-30001"]), (True, True))
check("a tracked one says that no rule chose it", "No rule chose it" in _r["CVE-2099-30001"])
check("an advisory without a CVE opens GitHub", 'href="https://github.com/advisories/GHSA-aaaa-bbbb-dddd"' in _r["GHSA-aaaa-bbbb-dddd"])
check("one that got its CVE stands there, and its old id is found", ("GHSA-aaaa-bbbb-eeee" in R, R["CVE-2099-30001"]["also"]), (False, ["GHSA-aaaa-bbbb-eeee"]))
check("a record's words are never markup", ("<b>title" in _r["CVE-2099-20001"], "\u2014" in _r["CVE-2099-20001"], bool(re.search(r"CODE\d", _r["CVE-2099-20001"])), "javascript:" in _r["CVE-2099-30002"]), (False,) * 4)
check("the record's own vendor and product win over a name from an entry", cs.lead_name(view(names={"CVE-2099-10001": ("t", "First product of the entry")})[0]["rows"]["CVE-2099-10001"]), "Example Gateway")
check("a CVE without a row has one from what is on file", (R["CVE-2099-20005"]["status"], R["CVE-2099-0009"]["title"], R["CVE-2099-0009"]["named_in"][0], "Named in" in _r["CVE-2099-0009"]),
      ("dropped", "A named flaw", "2026-12-24/example-gateway-9-0-7", True))

print("== what a row takes from its finding ==")
_fe = [entry("2026-12-24/two-flaws", ["CVE-2099-10001", "CVE-2099-10002"], "2026-12-24T04:30:00Z")]
_fr = view(rows=[row("CVE-2099-10001", more=3, product="First of four", title="Buffer < 4096 and > 0 in the pars\u2026"), row("CVE-2099-30001")], entries=_fe,
           names={"CVE-2099-10001": ("Two flaws in one gateway", "Example Gateway"), "CVE-2099-10002": ("Two flaws in one gateway", "Example Mail")})[0]["rows"]
check("a record of several products takes the one of the finding, and both are searched (D-155)", (cs.lead_name(_fr["CVE-2099-10001"]), _fr["CVE-2099-10001"]["listed"]), ("Example Gateway", "Example First of four"))
_tr = view(rows=[], entries=_fe, names={"CVE-2099-10001": ("Two flaws in one gateway", "Example Gateway"), "CVE-2099-10002": ("Two flaws in one gateway", "Example Mail")})[0]["rows"]
check("a title that two CVEs share describes neither (D-154)", [_tr[f"CVE-2099-1000{i}"].get("title") or "" for i in (1, 2)], ["", ""])
_th = _row(_fr["CVE-2099-10001"])
check("the signs and the mark of a cut title are escaped once and cut no second time", ("Buffer &lt; 4096 and &gt; 0 in the pars\u2026" in _th, "&amp;lt;" in _th, _th.count("\u2026")), (True, False, 1))
check("the fix in words, short enough for a cell", [cs.fix_of(f) for f in ({"fixed": "4.2.1", "status_union": ["patch-available"]}, {"fixed": "", "status_union": ["no-fix"]}, {})][0][0], "ok")

print("== the parts ==")
_parts = {p["file"]: p for p in V["index"]["parts"]}
check("a file for the decisions, those on file, the old ones and each day", list(_parts), ["decided.json", "on-file.json", "older.json", "day/2026-12-20.json"])
_ids = {n: [x["id"] for x in xs] for n, xs in V["parts"].items()}
check("an old CVE whose record changed is in older.json, one that did not is nowhere", (_ids["older.json"], "CVE-2099-30004" in str(_ids)), (["CVE-2099-30003"], False))
check("every row but that one is in a part", set(R) - {i for x in _ids.values() for i in x}, {"CVE-2099-30004"})
check("decided holds the decisions, exploited first", (_ids["decided.json"][0], {R[i]["status"] for i in _ids["decided.json"]}), ("CVE-2099-10001", {"entry", "due", "lead", "dropped"}))
check("what is only named waits in on-file.json", _ids["on-file.json"], ["CVE-2099-0009"])
_out = cs.files(V)
check("the files say what the index says", [n for n, p in _parts.items() if len(json.loads(_out[n])["rows"]) != p["rows"] or len(_out[n].encode()) != p["bytes"]], [])
_big, _ = view(rows=[row(f"CVE-2099-{50000 + i}", pub=f"2026-0{1 + i % 3}-05", mod="2026-12-25", title="\u00e9" * 180) for i in range(9000)])
_bf = {n: len(t.encode()) for n, t in cs.files(_big).items()}
check("every part is under 4 MiB, 9,000 long rows are cut", (max(_bf.values()) < 4 << 20, "older-2.json" in _bf), (True, True))
check("and no row is lost by the cut", sum(p["rows"] for p in _big["index"]["parts"] if p["kind"] == "older"), 9000)
check("the totals and the counts by day agree", (sum(V["index"]["totals"].values()), sum(V["index"]["counts"][0][s] for s in cs.STATUS_WORDS)), (len(R), 7))
check("every word of a row stands in the index for the script, and every rule in its list", [w for x in R.values() for w in ([x["status"]] if x["status"] not in V["index"]["words"]["status"] else [])
      + [k for k in [x.get("rule")] if k and k not in [r["name"] for r in V["index"]["rules"]["list"]]]], [])

print("== the page ==")
_list = VH[VH.index("data-vn-rows"):VH.index("data-vn-empty")]
check("it opens on the decisions of 7 days, exploited first, then the newest", re.findall(r'data-id="([^"]+)"', _list),
      ["CVE-2099-10001", "CVE-2099-20002", "CVE-2099-40001", "CVE-2099-20004", "CVE-2099-20003", "CVE-2099-20001"])
check("one line, then the controls, then the rows, then everything else", [VH.index(x) for x in ("<h1", "data-vn-form", "data-vn-rows", 'id="rules"', 'id="products"')],
      sorted(VH.index(x) for x in ("<h1", "data-vn-form", "data-vn-rows", 'id="rules"', 'id="products"')))
check("it says from which day on there are rows, read from the data, and that a missing one clears nothing", (V["index"]["rows_since"],
      "Rows start with the CVEs published on 20 Dec 2026" in VT, "A CVE without a row here is not judged safe." in VT), ("2026-12-20", True, True))
check("it says that nobody reviewed the rows", "The rows come from public records and are not reviewed." in VT)
check("each filter has its control", sorted(set(re.findall(r'<(?:select|input)[^>]* name="(\w+)"', VH))), ["days", "exploited", "family", "q", "score"])
check("and the status its chips", re.findall(r'data-vn-status="(\w+)"', VH), ["decided", "entry", "due", "lead", "dropped", "tracked", "all"])
_rules = PRODUCTS["rules"]
check("each rule of the file is there", [r["name"] for r in _rules], [r["name"] for r in vk.vr.described(vk.shipped_rules())])
check("every rule of the file stands on the page with its action and in words", [r["name"] for r in _rules if r["words"] not in VT], [])
check("and no name of a rule stands on the page (S-012)", [r["name"] for r in _rules if r["name"] in VT or r["name"].replace("-", " ") in VT], [])
check("and in the data, beside the two sentences", (V["index"]["rules"]["list"] == _rules, "exploited-in-a-well-known-product" in V["index"]["rules"]["entry"], "exploited-anywhere" in V["index"]["rules"]["lead"]), (True, True, True))
_fams = vk.shipped().families
check("the list of products is the file's, with its groups", ([f["name"] for f in _fams if f["name"] not in VT.replace("&amp;", "&")], "Run by the vendor" in VT), ([], True))
check("no line of the list is lost", sum(len(f["products"]) for f in PRODUCTS["families"]), sum(len(f["products"]) for f in _fams))
_dropped = {i for i, r in R.items() if r["status"] == "dropped" and r.get("page")}
_dl = VH[VH.index('id="dropped"'):].split("</details>")[0]
check("every dropped CVE with a page has a link in the HTML, and the line says how many (D-079)", (_dropped > set(), set(re.findall(r'href="\.\./entities/([^"]+)/"', _dl)), f"Every dropped CVE, {len(_dropped)}<" in _dl),
      (True, _dropped, True))
check("rules, products, sources and holes are closed blocks", ([x for x in ("rules", "products", "sources", "holes", "data") if not re.search(rf'<details[^>]* id="{x}"', VH)], re.findall(r'<details[^>]* open[^>]*>', VH)), ([], ['<details class="filter js" open data-fold>']))
check("the six sources, each with its last good read", [w for w in ("The CVE list", "CISA KEV", "EPSS", "ENISA's EUVD", "Microsoft", "GitHub") if f"{w} :" not in VT and f"{w}:" not in VT], [])
check("the reads stand by day, a new field without a value counts as none", ("26 Dec 2026 2 reads 1,000 44 3 1" in VT, "25 Dec 2026 774 0 0 0" in VT), (True, True))
check("without a script the data files are linked", [n for n in ("index.json", "decided.json", "on-file.json", "day/2026-12-20.json") if f'href="../data/vulns/{n}"' not in VH], [])
check("no advisories section without an advisory file", "Computed advisories" in VH, False)
_many = [entry(f"2026-12-25/e{i}", [f"CVE-2099-{60000 + i}"], "2026-12-25T04:00:00Z") for i in range(130)]
_mh = view(entries=_many)[1]
check("at most 100 rows in the HTML, and the count says so", (_mh.count("<tr role=\"row\" data-id="), "136 CVEs decided in the last 7 days, 100 shown" in _mh or "135 CVEs decided in the last 7 days, 100 shown" in _mh), (100, True))
_ADVH = cs.render_body(V, cs.build(RSTATE, ADV, **KW), prefix="../", site_url=SITE)
check("an instance's advisories follow the rows, with a link above them", (_ADVH.index("data-vn-rows") < _ADVH.index('id="advisories"'), _ADVH.index('href="#advisories"') < _ADVH.index("data-vn-form"),
      "2 computed advisories for the products" in text(_ADVH)), (True, True, True))
check("an advisory with a text links it, one that waits says what was tried", all(w in text(_ADVH) for w in (
    "Published", "Headline of example-gateway-9-0-7", "No text yet", "the vendor's advisory page answers 404")))

print("== a repository without rows, and a damaged one ==")
_none, _nh = view(rows=[], state=STATE)
check("without a row file the page stands on the history alone, and names no day", (_none["index"]["totals"]["tracked"], _nh.count("data-id=") > 0 and "A CVE without a row here is not judged safe" in _nh, [p["kind"] for p in _none["index"]["parts"]]),
      (1, True, ["decided", "on-file", "older"]))  # the one an entry only names
_zero, _zh = view(rows=[], state=None, entries=[])
check("and without a state file it says that nothing was read", "No run has read the public records yet" in _zh)
check("a damaged state file is not shown as never read", "could not be read by this build" in view(state={"status": "unreadable"})[1])
check("an unread source is named", "EPSS could not be read at the last try" in text(view(state=dict(RSTATE, status="source-unread", sources=dict(STATE["sources"], epss={"ok": False})))[1]))


def _hub(**more) -> tuple[list[str], bool, str]:
    """(unread sources, whether the page warns, the line of GitHub) when a fire cannot reach GitHub."""
    v, h = view(state=dict(RSTATE, sources=dict(STATE["sources"], github={"ok": False, "error": "x", **more})))
    return v["index"]["unread_sources"], "could not be read at the last try" in text(h), re.search(r"GitHub ?: (reviewed .*?(?:UTC|on record))", text(h))[1]


check("GitHub that only the watch reads is no unread source", _hub(state="unreachable", read_at="2026-12-24T09:00:00Z"),
      ([], False, "reviewed advisories, also those without a CVE. Read by the watch between the runs. Last good read 24 Dec 2026 09:00 UTC"))
check("after 3 days without the watch it is one", [_hub(state="unreachable", **x)[:2] for x in ({"read_at": "2026-12-23T09:00:00Z"}, {"read_at": None, "unread_since": "2026-12-23T09:00:00Z"},
      {"read_at": None, "unread_since": "2026-12-26T09:00:00Z"})], [(["GitHub"], True), (["GitHub"], True), ([], False)])
check("a limit or a failure counts at once", [_hub(state=x, read_at="2026-12-26T09:00:00Z")[0] for x in ("limited", "failed")], [["GitHub"]] * 2)
_second = view(state=dict(RSTATE, due=[dict(DUE, cves=["CVE-2099-10001"], disposition=None, why="already due on 2026-12-24, marked exploited since: append an update")]))[0]["rows"]["CVE-2099-10001"]
check("an entry whose flaw is exploited since says that an update follows", (_second["status"], _second["why"]), ("entry", "Reported as exploited since, an update follows"))


def _spoil(root: Path) -> None:
    p = root / "2026" / "2026-12-20.jsonl"
    p.write_text(p.read_text(encoding="utf-8") + "{broken\n" + json.dumps(row("CVE-2099-70001", score=["high"])) + "\n"
                 + json.dumps(row("CVE-2099-70002", exploited={"by": "kev"})) + "\n", encoding="utf-8")
    (root / "2026" / "2026-12-21.jsonl").write_bytes(b"\xff\xfe\x00")


(_dv, _dh), _said = quiet(view, spoil=_spoil)
check("a damaged row file builds with a message", (_said.count("warning: state/cves"), "Some rows on file could not be read" in _dh, sum(h.startswith("Rows on file: ") for h in _dv["index"]["holes"])), (1, True, 4))
check("every whole row beside it stands", set(_dv["rows"]), set(R))
check("the page knows which days are damaged", [(p["day"], p["rows"]) for p in _dv["index"]["parts"] if p["damaged"]], [("2026-12-21", 0), ("2026-12-20", 7)])
with tempfile.TemporaryDirectory() as _td:
    _y = Path(_td) / "well-known-products.yaml"
    _y.write_text("families:\n\t- x\n", encoding="utf-8")
    _pr, _said = quiet(cs.known_products, _y)
    _y2 = Path(_td) / "vulnerability-rules.yaml"
    _y2.write_text("schema: 1\nrules:\n  - name: \"a\"\n    when: \"explioted\"\n    then: \"lead\"\n", encoding="utf-8")
    _pr2, _said2 = quiet(cs.known_products, rules=_y2)
check("a damaged list of products is announced, and the page says so", (_pr["families"], "warning: well-known-products.yaml" in _said, "could not be read" in view(products=_pr)[1]), ([], True, True))
check("the rules still show without the list, though a group cannot be checked", len(_pr["rules"]), len(_rules))
check("damaged rules are announced, and the page shows none and says so", (_pr2["rules"], len(_pr2["families"]) == len(_fams), "warning: vulnerability-rules.yaml" in _said2, cs.NO_RULES in text(view(products=_pr2)[1])), ([], True, True, True))
_kv, _kh = view(rows=[row("CVE-2099-80001", title=f"Flaw {x}", vendor=x, rule="severe-over-the-network-without-a-login") for x in ["ghp_" + "a1B2" * 9]] + ROWS)
check("no string in the shape of a key leaves", ("ghp_a1B2" in json.dumps(cs.files(_kv)), "[removed]" in json.dumps(cs.files(_kv))), (False, True))
for _what, _html in (("page", _ADVH), ("history", "".join(page(c, r) for c, r in H.items())), ("block", B)):
    for _bad in ("not affected", "not exploited", "safe", "secure", "no vulnerability"):
        check(f"the {_what} never says {_bad!r}", bool(re.search(rf"\b{_bad}\b", text(re.sub(r'(?s)<details[^>]* id="(?:rules|products)".*?</details>', "", _html)).replace("is not judged safe", ""), re.I)), False)
    check(f"the {_what} has balanced markup", [t for t in ("section", "article", "ol", "li", "p", "div", "details", "table", "tr", "span", "a", "b", "ul", "form", "label", "select", "button")
                                              if len(re.findall(rf"<{t}[ >]", _html)) != _html.count(f"</{t}>")], [])

print("== leads, reads and advisories ==")
S = cs.build(STATE, ADV, **KW)
check("an advisory has no priority, the tool sets none", [a for a in cs.build(STATE, [dict(ADV[0], priority="high")], **KW)["advisories"] if "priority" in a], [])
check("the reads add up by day, newest first", [(d["day"], d["reads"], d["read"], d["met"], d["leads"]) for d in S["days"]],
      [("2026-12-26", 2, 1000, 1, 1), ("2026-12-25", 1, 774, 0, 0), ("2026-12-24", 1, 1021, 3, 1)])
_gp = cs.build(dict(STATE, reads=[r for r in STATE["reads"] if r["at"][:10] != "2026-12-25"] + [{"at": "2026-12-01T00:00:00Z", "by": "old", "read": 7, "met": 0, "leads": 0}]), None, **KW)
check("a day without a read stands as one, and the table ends after 14", (len(_gp["days"]), [d["reads"] for d in _gp["days"][:3]], "no read, the next one covers this day" in cs._reads_table(_gp["days"]), len(_gp["reads"])),
      (14, [2, 0, 1], True, 4))
check("standard names pass through", (S["leads"][0]["cpe"], S["leads"][0]["purl"], S["leads"][0]["vendor_cpe"], S["advisories"][0]["cves"][0]["vex_status"]),
      (["cpe:2.3:a:apache:tomcat"], ["pkg:maven/org.apache.tomcat/tomcat"], "apache", "known_affected"))
print("== leads on the landing page ==")


def land(state: object) -> str:
    return ch.render_landing(ch.landing(cs.build(state, None, **KW)), prefix="", site_url=SITE)


LH = land(STATE)
check("open leads only, exploited first", re.findall(r'<h3 class="row-t">(?:<a [^>]*>)?([^<]+)', LH), ["ServiceNow Now Platform", "Apache Tomcat"])
check("marked as computed and not reviewed, with a way to all", all(w in text(LH) for w in ("Leads 2 open Not reviewed", "before it becomes a finding", "All leads")) and 'href="vulnerabilities/?status=lead"' in LH)
_many = dict(STATE, leads=[dict(STATE["leads"][0], id=f"L{i}", cves=[dict(STATE["leads"][0]["cves"][0], id=f"CVE-2099-3000{i}")]) for i in range(8)])
check("at most five rows, the rest is counted", (land(_many).count("<article"), "3 more open, 2 CVEs waiting for a public record." in text(land(_many))), (5, True))
_none = dict(STATE, leads=[], carried_over={"count": 0, "ids": []})
_quiet = dict(_none, last_read="2026-12-26T03:56:05Z", reads=STATE["reads"][1:])
check("a read without a lead is one line with its time", text(land(_quiet)),
      "Leads No open lead. The public CVE records were last read 26 Dec 03:56 UTC. All leads")
_done = dict(STATE, leads=[dict(STATE["leads"][0], disposition="dropped:gate")], carried_over={"count": 0, "ids": []})
check("decided leads are no open ones", "No open lead." in text(land(_done)))
check("an unread source never looks quiet", ("leads can be missing" in land(dict(_none, status="source-unread")), "were last read" in land(dict(_none, status="source-unread"))), (True, False))
check("nothing read yet, and a damaged file", ("No run has read" in land(None), "leads can be missing" in land({"status": "unreadable"})), (True, True))

print("== standard names and rule advisories ==")
_names = cs.standard_names({"products": [
    {"key": "a", "registry": "product:x", "cpe": ["cpe:2.3:o:v:x_1"]}, {"key": "b", "registry": "product:x", "cpe": ["cpe:2.3:o:v:x_1", "cpe:2.3:o:v:x_2"], "purl": ["pkg:npm/x"]},
    {"key": "c", "cpe": ["cpe:2.3:a:v:y"]}, {"key": "d", "registry": "product:z"}, "x"]})
check("several editions share one product page", _names, {"product:x": {"cpe": ["cpe:2.3:o:v:x_1", "cpe:2.3:o:v:x_2"], "purl": ["pkg:npm/x"]}})
check("no name at all", cs.standard_names(None), {})
_adm = cs.rule_advisory_html({"rule_advisory": {"ids": ["adv-1"], "component": "Example <Gateway>", "rule": "advisory: exposed + cvss > 9"}}, prefix="../../../")
check("an entry says that a rule admitted it, not triage", text(_adm), "Admitted by a rule for Example &lt;Gateway&gt;, not by triage: exposed, CVSS above 9 . Computed advisories")
check("every other entry says nothing", [cs.rule_advisory_html(x, prefix="") for x in ({}, {"rule_advisory": None})], ["", ""])

_ra = lambda rule, fam="network-edge": text(cs.rule_admission_html({"rule_admission": {"ids": ["due-1"], "rule": rule, "family": fam, "computed_at": "2026-12-26T04:00Z"}}, prefix="../", families=PRODUCTS["families"]))  # noqa: E731
_NAME = "exploited-in-a-well-known-product"
check("an entry that a rule admitted names it, with the group of the product", (_ra(_NAME), _ra(_NAME, None), "(Unknown <b>" in _ra(_NAME, "Unknown <b>")),
      (f"Admitted by a rule, not by triage: {cs.RULE_TEXT[_NAME]} (Network edge). How the rules work", f"Admitted by a rule, not by triage: {cs.RULE_TEXT[_NAME]}. How the rules work", False))
_BLK = {"ids": ["due-1"], "rule": _NAME, "family": "network-edge", "computed_at": "2026-12-27T12:33Z"}
_old_e = entry("2026-12-26/a", ["CVE-2099-0001"], "2026-12-26T04:30:00Z", [upd("2026-12-27T13:00:00Z", "x", fields=["cves", "rule_admission"])])
_line = lambda e, **b: text(cs.rule_admission_html(dict(e, rule_admission=_BLK | b), prefix="")).split(":")[0]  # noqa: E731
check("an entry of triage that the rule extended says that, with the day", _line(_old_e), "Extended on 2026-12-27 by the rule")
check("only one whose own run carried the block was admitted by the rule", [_line(e, computed_at="2026-12-26T03:57Z") for e in (
    dict(_old_e, updates=[]), _old_e, dict(_old_e, updates=[upd("2026-12-27T13:00:00Z", "x", fields=["cves"])]))], ["Admitted by a rule, not by triage"] * 3)
check("every other entry has no such line", [cs.rule_admission_html(x, prefix="") for x in ({}, {"rule_admission": None})], ["", ""])

print("== the facts of a CVE: parts of their own ==")
_VEC = "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"
_BAD = "<img src=x onerror=alert(1)> \u2014 <script>alert(2)</script> CODE7"
# A line with every key the store writes.
F_FULL = {"id": "CVE-2099-30001", "cvss": [{"score": 9.3, "version": "4.0", "severity": "CRITICAL", "vector": _VEC, "by": "cna"}, {"score": 8.8, "version": "3.1", "by": "cisa"},
                                           {"score": 7.0, "version": "3.1", "by": "other"}],
          "kev": {"added": "2026-12-22", "due": "2027-01-12", "ransomware": "Known"},
          "links": {"kev": ["https://vendor.example/advisory/1"], "ref": ["https://research.example/write-up", "https://code.example/poc"]},
          "affected": [{"vendor": "Example", "product": "Example Gateway", "vendor_id": "vendor:example", "product_id": "product:example-gateway",
                        "cpe": ["cpe:2.3:a:example:gateway:*:*:*:*:*:*:*:*", "cpe:2.3:o:example:gateway_os:*:*:*:*:*:*:*:*"], "package": "example-gateway",
                        "purl": "pkg:generic/example-gateway", "collection": "https://packages.example/", "default": "unaffected",
                        "ranges": [{"scheme": "semver", "introduced": "9.0.0", "fixed": "9.0.7"}, {"introduced": "0", "last_affected": "8.4.2"}, {"scheme": "custom", "introduced": "10.0"}],
                        "versions": ["7.1", "7.2"], "fixed_versions": ["9.0.7"], "ranges_complete": True}]}
# One whose lists were cut, with more products than the page opens.
_many = lambda n, word: [f"{word}{i}" for i in range(n)]  # noqa: E731
F_CUT = {"id": "CVE-2099-20001", "cvss": [{"score": 9.8, "version": "3.1", "by": "cna"}],
         "affected": [{"vendor": "Example", "product": "Controller", "cpe": _many(50, "cpe:2.3:h:example:controller_"), "cpe_cut": 8,
                       "ranges": [{"introduced": f"{i}.0", "fixed": f"{i}.5"} for i in range(50)], "ranges_cut": 3, "versions": _many(50, "v"), "versions_cut": 2,
                       "default": "affected", "ranges_complete": False},
                      *({"vendor": "Example", "product": f"Module {i}", "ranges_complete": False} for i in range(10))], "cut": 4}
# One of a record that states nothing, one of an older CVE, and one whose every value is somebody's markup.
F_NONE = {"id": "CVE-2099-30002", "unstated": ["cvss", "affected"]}
F_OLD = {"id": "CVE-2099-30003", "cvss": [{"score": 6.1, "version": "3.1", "by": "euvd"}], "unstated": ["affected"]}
F_BAD = {"id": "CVE-2099-40001", "cvss": [{"score": _BAD, "version": _BAD, "severity": _BAD, "vector": _BAD, "by": _BAD}, {"score": {"a": 1}, "by": ["x"]}],
         "kev": {"added": _BAD, "due": _BAD, "ransomware": _BAD}, "links": {"kev": ["javascript:alert(1)", _BAD], "ref": ["data:text/html,<b>x</b>", "https://ok.example/?q=<b>"]},
         "affected": [{"vendor": _BAD, "product": _BAD, "vendor_id": _BAD, "product_id": _BAD, "cpe": [_BAD, 7, None], "cpe_cut": _BAD, "package": _BAD, "purl": _BAD,
                       "collection": "javascript:alert(2)", "default": _BAD, "ranges": [{"scheme": _BAD, "introduced": _BAD, "fixed": _BAD}, "no range", {"introduced": 3}],
                       "ranges_cut": -1, "versions": _BAD, "versions_cut": 2.5, "fixed_versions": [_BAD], "ranges_complete": _BAD}, {"vendor": ["x"], "product": {"y": 1}, "ranges_complete": False}],
         "cut": _BAD, "unstated": [_BAD]}
F_LONE = {"id": "CVE-2099-30004", "cvss": [{"score": 5.0, "version": "3.1", "by": "cna"}], "unstated": ["affected"]}  # its row stands in no row part: on the site only with "all"
FACTS = [F_FULL, F_CUT, F_NONE, F_OLD, F_BAD, F_LONE]
# The rows of the lines were first seen on other days than they were published. The earliest is the first day of the store.
_SEEN = {"CVE-2099-30001": "2026-12-22", "CVE-2099-20001": "2026-12-21", "CVE-2099-30002": "2026-12-23", "CVE-2099-30003": "2026-12-19", "CVE-2099-40001": "2026-12-24", "CVE-2099-30004": "2026-12-18"}
FROWS = [dict(r, seen=_SEEN.get(r["id"], r["seen"])) for r in ROWS]
VF, VFH = view(rows=FROWS, facts=FACTS)
FI, FOUT = VF["index"], cs.files(VF)
_fp = {p["file"]: p for p in FI["facts_parts"]}
check("the facts stand in files of their own: one for a day of publication, one for a month of older CVEs", [(p["file"], p["kind"], p["pub"], p["lines"]) for p in FI["facts_parts"]],
      [("facts/day/2026-12-20.json", "day", "2026-12-20", 4), ("facts/older/2026-08.json", "older", "2026-08", 1)])
check("the setting of the site is the facts of the listed rows", (cs.FACTS_ON_SITE, FI["coverage"]["facts_on_site"]), ("listed", "listed"))
check("a part says how many of its lines belong to a row that the site lists, and that nothing of it was left out",
      [(p["rows_listed"], p["unread"], p["damaged"]) for p in FI["facts_parts"]] + [FI["facts_unread"]], [(4, 0, False), (1, 0, False), 0])
check("a part of facts has these keys in the index and no other", sorted({k for p in FI["facts_parts"] for k in p}), ["bytes", "damaged", "file", "kind", "lines", "pub", "rows_listed", "sha256", "unread"])
_plain = cs.files(view(rows=FROWS)[0])
check("no row part holds a fact: every row part has the bytes it has without the store", {n: t for n, t in FOUT.items() if n != "index.json" and not n.startswith("facts/")},
      {n: t for n, t in _plain.items() if n != "index.json"})
check("every part, of rows and of facts, is listed with the size and the sha256 of its file", [p["file"] for p in [*FI["parts"], *FI["facts_parts"]]
      if (len(FOUT[p["file"]].encode()), hashlib.sha256(FOUT[p["file"]].encode()).hexdigest()) != (p["bytes"], p["sha256"])], [])
check("and no file of facts is unlisted", sorted(n for n in FOUT if n.startswith("facts/")), sorted(_fp))
_day = json.loads(FOUT["facts/day/2026-12-20.json"])
check("a part says what it is and holds its lines in the order of the ids", (_day["schema"], _day["part"], [x["id"] for x in _day["lines"]], _day["unread"], sorted(_day)),
      (1, "facts/day/2026-12-20", ["CVE-2099-20001", "CVE-2099-30001", "CVE-2099-30002", "CVE-2099-40001"], [], ["lines", "part", "schema", "unread"]))
check("a line is written as the store writes it, key for key", [vfa.facts_line(x).rstrip("\n") for x in (F_CUT, F_FULL, F_NONE, F_BAD)], FOUT["facts/day/2026-12-20.json"].split("[", 1)[1].rsplit('],"unread":[]}', 1)[0].split(",\n"))
check("the line with every key keeps every key", (set(_day["lines"][1]), set(_day["lines"][1]["affected"][0])), ({"id", "cvss", "kev", "links", "affected"}, set(vfa.PRODUCT_KEYS) - {"cpe_cut", "ranges_cut", "versions_cut"}))
check("what was cut is still marked, and what nobody stated is named", ([_day["lines"][0]["affected"][0][k] for k in ("cpe_cut", "ranges_cut", "versions_cut")], _day["lines"][0]["cut"], _day["lines"][2]),
      ([8, 3, 2], 4, {"id": "CVE-2099-30002", "unstated": ["cvss", "affected"]}))
check("a line whose row stands in no part is not published, and a row without a line gets none", ("CVE-2099-30004" in json.dumps(FOUT), "CVE-2099-10001" in "".join(t for n, t in FOUT.items() if n.startswith("facts/"))), (False, False))
check("the first day of the facts is the earliest day a row with a line was first seen, read from the store", FI["facts_since"], "2026-12-18")
with tempfile.TemporaryDirectory() as _td:
    _root = Path(_td) / "cves"
    vw.write(_root, FROWS)
    vfa.write(vfa.root_of(_root), {x["id"]: (vw.path_of(next(r for r in FROWS if r["id"] == x["id"])), x) for x in FACTS})
    _all = cs.load_facts(vfa.root_of(_root), _root)
    _some = cs.load_facts(vfa.root_of(_root), _root, listed={"2026/2026-12-20.jsonl": {"CVE-2099-30001", "CVE-2099-10001"}})
    _nofolder = cs.load_facts(Path(_td) / "nothing", _root)
check("the reader takes the whole store and no row of the page: every file, the first day, the ids of each part", (
    _all["since"], sorted(_all["texts"]), [p["ids"] for p in _all["parts"]], _all["unread"], _all["problems"]),
    ("2026-12-18", ["facts/day/2026-12-20.json", "facts/older/2026-08.json"], [["CVE-2099-20001", "CVE-2099-30001", "CVE-2099-30002", "CVE-2099-40001"], ["CVE-2099-30003", "CVE-2099-30004"]], 0, []))
check("with a list of rows only their lines go out, a file without a listed row gives no part, and the first day is still that of the store",
      (_some["since"], [(p["file"], p["ids"]) for p in _some["parts"]], _some["unread"], _some["problems"]), ("2026-12-18", [("facts/day/2026-12-20.json", ["CVE-2099-30001"])], 0, []))
check("without the folder there is no part, no day and no message", _nofolder, {"texts": {}, "parts": [], "since": "", "unread": 0, "problems": []})
_cov = FI["coverage"]
check("the coverage stands in the index as data", ({k: v for k, v in _cov.items() if k != "text"}, FI["rows_since"]),
      ({"computed": True, "reviewed": False, "sources": ["cve-list", "kev", "epss", "euvd", "msrc", "github"], "rows_from": vw.FIRST_DAY, "row_absent": "no statement", "facts_absent": "no statement",
       "facts_on_site": "listed", "facts_complete_from": cs.back_to(TODAY, cs.KEEP_DAYS), "facts_store": "state/cve_facts/"}, "2026-12-20"))
check("and in words: the sources, the first days, what a missing row and a missing line say, and that nobody reviewed it", [w for w in (
    "Six public sources feed one row per CVE: the CVE list, CISA KEV, EPSS (read, not stored), ENISA's EUVD, Microsoft and GitHub.", f"Rows start with the CVEs published on {vw.FIRST_DAY}.",
    "A missing row is no all-clear.", "exist only for rows first written on or after 2026-12-18. A row from before that day has no facts line and gets none.",
    f"This site holds the facts line of every row it lists, in the files of facts_parts: of every CVE published on or after {cs.back_to(TODAY, cs.KEEP_DAYS)}, and of an earlier one while its row is listed.",
    "The repository keeps every line in state/cve_facts/, one file for each day of publication and one for each month of older CVEs. A consumer who needs a line that is not here reads it there.",
    "is left out and counted in facts_unread.",
    "A row without a facts line says nothing", "Nobody reviewed them.") if w not in " ".join(_cov["text"])], [])
check("the index keeps every key it had, and its comment names the new ones", (sorted(set(V["index"]) - set(FI)), [w for w in ("sha256", "facts_parts", "facts_since", "coverage", "ranges_complete", "unstated", "rows_listed", "unread[]", "damaged", "facts_unread", "facts_complete_from", "facts_on_site", "facts_store", "older/<YYYY-MM>.jsonl") if w not in FI["_comment"]]), ([], []))
check("the page says since when there are facts, where to see them, and that the rows are not reviewed", [w for w in (
    "The search shows every score, the KEV listing and the products with their ranges of a CVE whose id is entered. Facts are on file for rows first written on or after 18 Dec 2026 . A row without them says nothing about scores, products or versions.",
    "The facts of these rows stand in 2 files of their own, which index.json lists.", "The rows come from public records and are not reviewed.") if w not in text(VFH)], [])
check("and has one empty place for them, which a script fills", (VFH.count("data-vn-facts"), '<div class="more-text" data-vn-facts hidden></div>' in VFH), (1, True))

print("== the facts: an empty store, a second build, a change ==")
check("without a line the index has the new keys and no part of facts, and no file is written for them", (V["index"]["facts_since"], V["index"]["facts_parts"], [n for n in cs.files(V) if n.startswith("facts/")],
      "No row has facts yet" in " ".join(V["index"]["coverage"]["text"]), V["index"]["facts_unread"], V["index"]["coverage"]["facts_complete_from"], V["index"]["coverage"]["facts_store"],
      "This site holds the facts line of every row it lists, in the files of facts_parts. The repository keeps every line in state/cve_facts/" in " ".join(V["index"]["coverage"]["text"])),
      (None, [], [], True, 0, None, "state/cve_facts/", True))
check("the page then says that no row has facts yet", "No row has facts on file yet. A row without them says nothing about scores, products or versions." in VT and "files of their own" not in VT, True)
check("an empty folder of facts is the same as none", cs.files(view(rows=FROWS, facts=[])[0]), _plain)
check("every part of rows carries its sha256 there too", [p["file"] for p in V["index"]["parts"] if hashlib.sha256(_out[p["file"]].encode()).hexdigest() != p.get("sha256")], [])
check("a second build of the same store writes the same bytes, the index too", cs.files(view(rows=FROWS, facts=FACTS)[0]) == FOUT, True)
_F2 = cs.files(view(rows=FROWS, facts=[F_FULL, F_CUT, F_NONE, dict(F_OLD, cvss=[{"score": 6.5, "version": "3.1", "by": "euvd"}]), F_BAD, F_LONE])[0])
_i2 = json.loads(_F2["index.json"])
check("a line that changed changes its part and that part's sha256, and nothing else in the index", (
    sorted(n for n in FOUT if FOUT[n] != _F2[n]), [p["file"] for a, p in zip(FI["facts_parts"], _i2["facts_parts"]) if a != p], {k for k in FI if FI[k] != _i2[k]}),
    (["facts/older/2026-08.json", "index.json"], ["facts/older/2026-08.json"], {"facts_parts"}))
# The other value of the setting: every line of the store, also of a row that stands in no part.
VA, VAH = view(rows=FROWS, facts=FACTS, scope="all")
AI, AOUT = VA["index"], cs.files(VA)
check("with the setting on all, every line of the store goes out, also the one whose row the site lists no more", (
    [(p["file"], p["lines"], p["rows_listed"]) for p in AI["facts_parts"]], [x["id"] for x in json.loads(AOUT["facts/older/2026-08.json"])["lines"]],
    "CVE-2099-30004" in "".join(t for n, t in AOUT.items() if not n.startswith("facts/"))),
    ([("facts/day/2026-12-20.json", 4, 4), ("facts/older/2026-08.json", 2, 1)], ["CVE-2099-30003", "CVE-2099-30004"], False))
check("the index says so as data and in words, and no day bounds the facts then", (
    {k: AI["coverage"][k] for k in ("facts_on_site", "facts_complete_from", "facts_store")}, AI["facts_since"],
    "This site holds every facts line of the pipeline's store, in the files of facts_parts, also for a row it lists no more. The same lines stand in the repository in state/cve_facts/." in " ".join(AI["coverage"]["text"]),
    "The facts of every CVE on file stand in 2 files of their own, which index.json lists, also for a CVE that this page lists no more." in text(VAH)),
    ({"facts_on_site": "all", "facts_complete_from": None, "facts_store": "state/cve_facts/"}, "2026-12-18", True, True))
check("the two values differ in the part of the line that is not listed, in the index, and in nothing else", sorted(n for n in set(FOUT) | set(AOUT) if FOUT.get(n) != AOUT.get(n)), ["facts/older/2026-08.json", "index.json"])
check("the same keys stand in the index and in a part with both values", ({k for k in FI} ^ {k for k in AI}, {k for p in FI["facts_parts"] for k in p} ^ {k for p in AI["facts_parts"] for k in p}, set(FI["coverage"]) ^ set(AI["coverage"])), (set(), set(), set()))
check("a second build writes the same bytes with this value too", cs.files(view(rows=FROWS, facts=FACTS, scope="all")[0]) == AOUT, True)
check("every part is listed with its size and sha256 with this value too", [p["file"] for p in [*AI["parts"], *AI["facts_parts"]]
      if (len(AOUT[p["file"]].encode()), hashlib.sha256(AOUT[p["file"]].encode()).hexdigest()) != (p["bytes"], p["sha256"])], [])
check("no row part changes with the setting", {n: t for n, t in AOUT.items() if n != "index.json" and not n.startswith("facts/")}, {n: t for n, t in _plain.items() if n != "index.json"})
check("the first day of the store is the same with both values, though the listed rows hold no line of that day", (FI["facts_since"], AI["facts_since"]), ("2026-12-18", "2026-12-18"))
_bigf = [{"id": r["id"], "cvss": [{"score": 9.8, "version": "3.1", "vector": "V" * 900, "by": "cna"}], "unstated": ["affected"]} for r in ROWS if r["pub"] == "2026-12-20" and not r.get("same_as")] + [
    {"id": f"CVE-2099-{50000 + i}", "cvss": [{"score": 5.0, "version": "3.1", "vector": "\u00e9" * 400, "by": "cna"}], "unstated": ["affected"]} for i in range(9000)]
_bv = view(rows=ROWS + [row(f"CVE-2099-{50000 + i}") for i in range(9000)], facts=_bigf)[0]
_bn = {p["file"]: p for p in _bv["index"]["facts_parts"]}
check("a day of facts above 4 MiB is cut like a row part, and no line is lost", (list(_bn), max(p["bytes"] for p in _bn.values()) < 4 << 20, sum(p["lines"] for p in _bn.values())),
      (["facts/day/2026-12-20.json", "facts/day/2026-12-20-2.json"], True, len(_bigf)))


def _spoil_facts(root: Path) -> None:
    p = vfa.root_of(root) / "2026" / "2026-12-20.jsonl"
    p.write_text(p.read_text(encoding="utf-8") + "{broken\n" + json.dumps({"id": "CVE-2099-20003", "cvss": "none"}) + "\n", encoding="utf-8")


(_sv, _sh), _said = quiet(view, rows=FROWS, facts=FACTS, spoil=_spoil_facts)
_si, _sout = _sv["index"], cs.files(_sv)
check("a damaged line of facts costs only itself and prints no warning of the build, since the store's own check names it", (_said, [p["lines"] for p in _si["facts_parts"]]), ("", [4, 1]))
check("a line whose id can be read is counted and named in its part, one whose id cannot marks the part as damaged", (
    [(p["unread"], p["damaged"]) for p in _si["facts_parts"]], _si["facts_unread"], json.loads(_sout["facts/day/2026-12-20.json"])["unread"], _si["facts_since"]),
    ([(1, True), (0, False)], 2, ["CVE-2099-20003"], "2026-12-18"))
check("the index and the page name both lines", ([h for h in _si["holes"] if h.startswith("Facts on file: ")], "Facts on file: 2026/2026-12-20.jsonl line 5 could not be read" in text(_sh)),
      (["Facts on file: 2026/2026-12-20.jsonl line 5 could not be read (JSONDecodeError)", "Facts on file: 2026/2026-12-20.jsonl line 6 could not be read (ValueError)"], True))
with tempfile.TemporaryDirectory() as _td:
    _root, _fr = Path(_td) / "cves", Path(_td) / "cve_facts"
    vw.write(_root, FROWS)
    vfa.write(_fr, {x["id"]: (vw.path_of(next(r for r in FROWS if r["id"] == x["id"])), x) for x in FACTS})
    _old = _fr / "older" / "2026-08.jsonl"
    _kept = _old.read_text(encoding="utf-8")
    _old.write_text(_kept.replace('"unstated":["affected"]}\n', '"unstated":["affected"\n'), encoding="utf-8")  # both lines of the month lose their end
    _first = cs.load_facts(_fr, _root)
    _mine = cs.load_facts(_fr, _root, listed={"older/2026-08.jsonl": {"CVE-2099-30003"}})
    _other = cs.load_facts(_fr, _root, listed={"2026/2026-12-20.jsonl": {"CVE-2099-30001"}})
    _old.write_text(_kept + "\n" * (vfa.FILE_MAX + 1), encoding="utf-8")  # the file above the mark of the store
    _large = cs.load_facts(_fr, _root)
    _old.write_text(_kept, encoding="utf-8")
    (_fr / "2026" / "notes.txt").write_text("x", encoding="utf-8")
    (_fr / "2026" / "2027-01-01.jsonl").write_text(vfa.facts_line(F_NONE), encoding="utf-8")  # a day in the folder of another year
    _stray = cs.load_facts(_fr, _root)
_op = lambda v: [(p["file"], p["lines"], p["unread"], p["damaged"]) for p in v["parts"] if p["kind"] == "older"]  # noqa: E731
check("the first day does not move when the line of the earliest row cannot be read, and its part names the ids", (
    _first["since"], _op(_first), json.loads(_first["texts"]["facts/older/2026-08.json"]), _first["unread"]),
    ("2026-12-18", [("facts/older/2026-08.json", 0, 2, False)], {"schema": 1, "part": "facts/older/2026-08", "lines": [], "unread": ["CVE-2099-30003", "CVE-2099-30004"]}, 2))
check("with a list of rows the unread line of a listed row is named, the one of another row is not, and the first day stays", (
    _mine["since"], _op(_mine), json.loads(_mine["texts"]["facts/older/2026-08.json"])["unread"], _mine["unread"]), ("2026-12-18", [("facts/older/2026-08.json", 0, 1, False)], ["CVE-2099-30003"], 1))
check("damage in a file without a listed row costs the site nothing and is not counted there, and the first day stays", (_other["since"], _op(_other), _other["unread"], _other["problems"]), ("2026-12-18", [], 0, []))
check("nor when its file is above the mark of the store: every id of the file is named, and nothing reads as no facts", (_large["since"], _op(_large), _large["unread"],
      [p for p in _large["problems"]]), ("2026-12-18", [("facts/older/2026-08.json", 0, 2, False)], 2, ["older/2026-08.jsonl could not be read (larger than 16 MiB)"]))
check("a file whose name is none of the store is not published and is named", (sorted(_stray["texts"]), _stray["unread"], _stray["problems"]),
      (["facts/day/2026-12-20.json", "facts/older/2026-08.json"], 1, ["2026/2027-01-01.jsonl: no file of the store has this name"]))


def _spoil_number(root: Path) -> None:
    p = vfa.root_of(root) / "2026" / "2026-12-20.jsonl"
    p.write_text(p.read_text(encoding="utf-8").replace('"score":9.3', '"score":NaN').replace('"score":9.8', '"score":1e999'), encoding="utf-8")


def _strict(text: str) -> object:
    def no(word: str) -> None:
        raise ValueError(word)
    return json.loads(text, parse_constant=no)


(_nv, _nh), _nsaid = quiet(view, rows=FROWS, facts=FACTS, spoil=_spoil_number)
_nday = _strict(cs.files(_nv)["facts/day/2026-12-20.json"])
check("a number that is no JSON number costs its line and never the part: the file stays JSON for a strict reader", (
    [x["id"] for x in _nday["lines"]], _nday["unread"], _nv["index"]["facts_unread"], [(p["unread"], p["damaged"]) for p in _nv["index"]["facts_parts"]][0], _nv["index"]["facts_since"]),
    (["CVE-2099-30002", "CVE-2099-40001"], ["CVE-2099-20001", "CVE-2099-30001"], 2, (2, False), "2026-12-18"))
check("the build warns about it, because the check of the store lets such a line pass", (_nsaid.count("warning: state/cve_facts: 2 lines are left out, first 2026/2026-12-20.jsonl: the line of CVE-2099-20001 holds a number that is no JSON number"),
      "the line of CVE-2099-30001 holds a number that is no JSON number" in text(_nh)), (1, True))
check("every part of every build of these tests is JSON for a strict reader", [n for v in (VF, VA, _sv, _nv, _bv) for n, t in cs.files(v).items() if not isinstance(_strict(t), dict)], [])
_MARKS = "\u061c\u200b\u200c\u200d\u200e\u200f\u2028\u2029\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069\ufeff"
_mk = lambda word: "".join(c + m for c, m in zip(word, _MARKS * 3))  # noqa: E731
F_MARK = {"id": "CVE-2099-30002", "cvss": [{"score": 7.5, "version": _mk("3.1"), "severity": _mk("HIGH"), "vector": _mk(_VEC[:18]), "by": "cna"}],
          "kev": {"added": "2026-12-22", "ransomware": _mk("Known")}, "links": {"kev": [_mk("https://vendor.example/a")], "ref": ["https://vendor.example/" + _MARKS]},
          "affected": [{"vendor": _mk("Example"), "product": _mk("Gateway") + " Z\u00fcrich \u05e9\u05dc\u05d5\u05dd", "cpe": [_mk("cpe:2.3:a:example:gateway")], "package": _mk("gateway"),
                        "ranges": [{"scheme": _mk("semver"), "introduced": _mk("1.0"), "fixed": _mk("1.2")}], "versions": [_mk("0.9")], "fixed_versions": [_mk("1.2")], "default": _mk("unaffected"),
                        "ranges_complete": True}]}
_mv = view(rows=FROWS, facts=[F_MARK, F_FULL])[0]
_mt = cs.files(_mv)["facts/day/2026-12-20.json"]
_ml = json.loads(_mt)["lines"][1]
check("a mark of direction, a character without a width and a separator of lines leave every text of a facts line", ([hex(ord(c)) for c in _MARKS if c in _mt], _ml["cvss"][0], _ml["links"],
      (_ml["affected"][0]["vendor"], _ml["affected"][0]["product"], _ml["affected"][0]["ranges"], _ml["affected"][0]["cpe"])),
      ([], {"score": 7.5, "version": "3.1", "severity": "HIGH", "vector": _VEC[:18], "by": "cna"}, {"kev": ["https://vendor.example/a"], "ref": ["https://vendor.example/"]},
       ("Example", "Gateway Z\u00fcrich \u05e9\u05dc\u05d5\u05dd", [{"scheme": "semver", "introduced": "1.0", "fixed": "1.2"}], ["cpe:2.3:a:example:gateway"])))
check("the line beside it, which has none, keeps the bytes of the store, and a row keeps what it had", (vfa.facts_line(F_FULL).rstrip("\n") in _mt,
      {n: t for n, t in cs.files(_mv).items() if n != "index.json" and not n.startswith("facts/")} == {n: t for n, t in _plain.items() if n != "index.json"}), (True, True))
_key = "ghp_" + "a1B2" * 9
_kf = cs.files(view(rows=FROWS, facts=[dict(F_NONE, cvss=[{"score": 1.0, "vector": _key, "by": "cna"}], unstated=["affected"]), F_FULL])[0])
check("no string in the shape of a key leaves with a line, and the line beside it stays as it is", (_key in json.dumps(_kf), "[removed]" in _kf["facts/day/2026-12-20.json"], vfa.facts_line(F_FULL).rstrip("\n") in _kf["facts/day/2026-12-20.json"]),
      (False, True, True))
check("no word of the facts that the site adds holds a dash the build refuses", "\u2014" in json.dumps([cs.FACT_WORDS, _cov, FI["_comment"]], ensure_ascii=False), False)

print("== the facts: what the script shows for a CVE id ==")
_JS = (ROOT / "site" / "assets" / "js" / "vulns.js").read_text(encoding="utf-8")
check("the script never writes markup: it has no innerHTML, no insertAdjacentHTML and no document.write", re.findall(r"innerHTML|outerHTML|insertAdjacentHTML|document\.write|\beval\(", _JS), [])
check("and it reads the list of the facts parts in one place, for one id", (_JS.count("listOf(index.facts_parts)"), _JS.count("showFacts(id, run)")), (1, 1))
if shutil.which("node"):
    with tempfile.TemporaryDirectory() as _td:
        for _n, _t in FOUT.items():
            (Path(_td) / _n).parent.mkdir(parents=True, exist_ok=True)
            (Path(_td) / _n).write_text(_t, encoding="utf-8")
        _ask = [{"q": "CVE-2099-30001"}, {"q": "CVE-2099-10001"}, {"q": "CVE-2099-20001"}, {"q": "CVE-2099-30002"}, {"q": "CVE-2099-30003"}, {"q": "CVE-2099-40001"},
                {"q": "Gateway"}, {"q": "CVE-2099-99999"}, {"q": "GHSA-aaaa-bbbb-eeee"}, {"q": "cve-2099-30001", "lose": "facts/"}, {"q": "CVE-2099-20005"}]
        _run = subprocess.run(["node", str(ROOT / "site" / "test_vulns.js"), _td, json.dumps(_ask)], capture_output=True, text=True)
        _plain_dir = Path(_td) / "plain"
        for _n, _t in cs.files(V).items():
            (_plain_dir / _n).parent.mkdir(parents=True, exist_ok=True)
            (_plain_dir / _n).write_text(_t, encoding="utf-8")
        _run0 = subprocess.run(["node", str(ROOT / "site" / "test_vulns.js"), str(_plain_dir), json.dumps([{"q": "CVE-2099-30001"}])], capture_output=True, text=True)
        F_WEEK = {"id": "CVE-2099-60001", "cvss": [{"score": 4.3, "version": "3.1", "by": "cna"}], "unstated": ["affected"]}
        _more = {"spoiled": cs.files(_sv), "week": cs.files(view(rows=FROWS + [row("CVE-2099-60001", pub="2026-12-10")], facts=FACTS + [F_WEEK])[0]), "two": cs.files(_bv), "marks": cs.files(_mv),
                 # A part that still holds the marks, as a build from before this rule wrote it: the script is the second guard.
                 "raw": {**cs.files(_mv), "facts/day/2026-12-20.json": '{"schema":1,"part":"facts/day/2026-12-20","lines":[' + vfa.facts_line(F_MARK).rstrip("\n") + '],"unread":[]}\n'}}
        for _k, _fs in _more.items():
            for _n, _t in _fs.items():
                (Path(_td) / _k / _n).parent.mkdir(parents=True, exist_ok=True)
                (Path(_td) / _k / _n).write_text(_t, encoding="utf-8")
        _asks = {"spoiled": [{"q": "CVE-2099-20003"}, {"q": "CVE-2099-10001"}, {"q": "CVE-2099-30001"}, {"q": "CVE-2099-30003"}], "week": [{"q": "CVE-2099-60001"}, {"q": "CVE-2099-60001", "days": "all"}],
                 "two": [{"q": "CVE-2099-58999"}, {"q": "CVE-2099-50000"}], "marks": [{"q": "CVE-2099-30002"}], "raw": [{"q": "CVE-2099-30002"}]}
        _runs = {k: subprocess.run(["node", str(ROOT / "site" / "test_vulns.js"), str(Path(_td) / k), json.dumps(a)], capture_output=True, text=True) for k, a in _asks.items()}
        _usage = subprocess.run(["node", str(ROOT / "site" / "test_vulns.js")], capture_output=True, text=True)
        _usage2 = subprocess.run(["node", str(ROOT / "site" / "test_vulns.js"), _td, "no list"], capture_output=True, text=True)
    check("the script runs on the files of the build", (_run.returncode, _run.stderr[-400:], _run0.returncode, _run0.stderr[-400:]), (0, "", 0, ""))
    _js = {x["q"]: x for x in json.loads(_run.stdout or "[]")}
    _full, _no, _cutf, _un, _oldf, _badf = (_js.get(q, {}) for q in ("CVE-2099-30001", "CVE-2099-10001", "CVE-2099-20001", "CVE-2099-30002", "CVE-2099-30003", "CVE-2099-40001"))
    _ft = lambda x: re.sub(r"\s+", " ", (x.get("facts") or {}).get("text", ""))  # noqa: E731
    _fk = lambda x, k: (x.get("facts") or {}).get(k) or ""  # noqa: E731
    check("a CVE id shows its row as before, and its facts under it", (_full.get("rows"), _full.get("count", "")[:6], _ft(_full)[:96]),
          (["CVE-2099-30001"], "1 CVE.", "What public records state about CVE-2099-30001 Computed from public records, not reviewed. Score"))
    check("the part of its day is loaded for it, and no other part of facts", [n for n in _full.get("fetched", []) if n.startswith("facts/")], ["facts/day/2026-12-20.json"])
    check("each score with its version, its severity, who gave it and its vector", [w for w in (
        "Score9.3, CVSS 4.0, CRITICAL, by the record's author" + _VEC, "Score8.8, CVSS 3.1, by CISA", "Score7.0, CVSS 3.1, by another party in the record") if w not in _ft(_full)], [])
    check("the KEV listing with its dates, each in a pair of its own", [w for w in ("CISA KEVListed on 22 Dec 2026", "Action due12 Jan 2027", "Ransomware useKnown, in the catalogue's word") if w not in _ft(_full)], [])
    check("the links behind a claim, each a link that opens outside", _fk(_full, "links"), [
        ["https://vendor.example/advisory/1", "https://vendor.example/advisory/1", "_blank", "noopener noreferrer"],
        ["https://research.example/write-up", "https://research.example/write-up", "_blank", "noopener noreferrer"],
        ["https://code.example/poc", "https://code.example/poc", "_blank", "noopener noreferrer"], ["https://packages.example/", "https://packages.example/", "_blank", "noopener noreferrer"]])
    check("the product with its ranges in words, its versions, the fix and what the record says of the rest", [w for w in (
        "Products, 1", "Example Gateway", "AffectedFrom 9.0.0 up to, not including, 9.0.7 (version scheme semver)From the first version up to and including 8.4.2From 10.0 with no end stated (version scheme custom)",
        "Single versions7.1, 7.2", "Fixed in9.0.7", "Other versionsunaffected, in the record's word", "Version dataEvery statement of the record about affected versions is listed here.",
        "Packageexample-gateway", "Package URLpkg:generic/example-gateway", "Collectionhttps://packages.example/",
        "CPEcpe:2.3:a:example:gateway:*:*:*:*:*:*:*:*cpe:2.3:o:example:gateway_os:*:*:*:*:*:*:*:*", "Ids on this sitevendor:example, product:example-gateway") if w not in _ft(_full)], [])
    check("what a reader copies stands in code: the vector, a version, a CPE name, a package", [w for w in (f"<code>{_VEC}</code>", "<code>9.0.7</code>", "<code>cpe:2.3:a:example:gateway:*:*:*:*:*:*:*:*</code>",
          "<code>pkg:generic/example-gateway</code>") if w not in _fk(_full, "html")], [])
    check("it is built from the parts of the design: a heading, pairs, lines, code, links and folds", set(_fk(_full, "tags")) | set(_fk(_cutf, "tags")),
          {"h3", "p", "b", "dl", "dt", "dd", "div", "code", "a", "time", "details", "summary"})
    check("a row without a line says so in plain words, with the first day of the store, and loads its day once", (_ft(_no), [n for n in _no.get("fetched", []) if n.startswith("facts/")], _no.get("rows")),
          ("What public records state about CVE-2099-10001 Computed from public records, not reviewed. No facts on file for this CVE. Facts are on file for rows first written on or after 18 Dec 2026. "
           "A row without them says nothing about scores, products or versions.", ["facts/day/2026-12-20.json"], ["CVE-2099-10001"]))
    check("a CVE whose row comes from the history alone has no line, and no file is asked for", (_js.get("CVE-2099-20005", {}).get("rows"), "No facts on file for this CVE. Facts are on file for rows" in _ft(_js.get("CVE-2099-20005", {})),
           [n for n in _js.get("CVE-2099-20005", {}).get("fetched", []) if n.startswith("facts/")]), (["CVE-2099-20005"], True, []))
    check("a cut list says how much the record holds beyond it, and a long list folds", [w for w in (
        "Products, 11 The record names 4 more than are kept here.", "From 7.0 up to, not including, 7.542 moreFrom 8.0 up to, not including, 8.5", "and 3 more in the record", "and 8 more in the record", "and 2 more in the record",
        "Other versionsaffected, in the record's word", "The record says more about affected versions than is listed here, or less than a match needs. A version outside the list is not cleared.", "3 more products") if w not in _ft(_cutf)], [])
    check("what nobody stated is said, never left blank", [w for w in ("ScoreNo source that was read gives a score.", "Products The author's part of the record names no product, or the record was not read.") if w not in _ft(_un)], [])
    check("an older CVE finds its line in the part of its month", ([n for n in _oldf.get("fetched", []) if n.startswith("facts/")], "Score6.1, CVSS 3.1, by ENISA's EUVD" in _ft(_oldf)), (["facts/older/2026-08.json"], True))
    check("a search for a word loads no facts and shows none", ([n for n in _js.get("Gateway", {}).get("fetched", []) if n.startswith("facts/")], _js.get("Gateway", {}).get("facts"), len(_js.get("Gateway", {}).get("rows", [])) > 1), ([], None, True))
    check("an id without a row says so as before, and shows no facts", (_js.get("CVE-2099-99999", {}).get("empty"), _js.get("CVE-2099-99999", {}).get("facts")), ("CVE-2099-99999 has no row in what was searched. That is not an all-clear.", None))
    check("an earlier id of GitHub shows the facts of its CVE", _ft(_js.get("GHSA-aaaa-bbbb-eeee", {}))[:48], "What public records state about CVE-2099-30001 C")
    check("a part that cannot be loaded says so and offers another try, and never reads as no facts", (_ft(_js.get("cve-2099-30001", {})), _fk(_js.get("cve-2099-30001", {}), "buttons")),
          ("What public records state about CVE-2099-30001 Computed from public records, not reviewed. The facts of this CVE could not be loaded. Try again", ["Try again"]))
    _bh = {k: _fk(_badf, k) for k in ("tags", "html", "text", "links")}
    check("words of a record are text in every field: no element comes from them", (sorted(set(_bh["tags"]) - {"h3", "p", "b", "dl", "dt", "dd", "div", "code", "a", "time", "details", "summary"}),
          "<img" in _bh["html"] or "<script" in _bh["html"], _bh["html"].count("&lt;img src=x onerror=alert(1)&gt;") > 10), ([], False, True))
    check("an address is a link only with http or https, anything else stays text", (_bh["links"], [w for w in ("javascript:alert(1)", "javascript:alert(2)", "data:text/html,<b>x</b>") if w not in _bh["text"]]),
          ([["https://ok.example/?q=<b>", "https://ok.example/?q=<b>", "_blank", "noopener noreferrer"]], []))
    check("a value of another type than the store writes breaks nothing and shows nothing of its own", ("[object Object]" in _bh["text"], "undefined" in _bh["text"], "NaN" in _bh["text"], "<code></code>" in _bh["html"], "2.5 more" in _bh["text"]), (False,) * 5)
    check("the dash and the control bytes of a record are cleaned as in a row", "\u2014" in _bh["text"], False)
    _r0 = json.loads(_run0.stdout or "[{}]")[0]
    check("with an empty store the id shows its row, says that no row has facts yet, and asks for no file of facts", (_r0.get("rows"), _ft(_r0), [n for n in _r0.get("fetched", []) if n.startswith("facts/")]),
          (["CVE-2099-30001"], "What public records state about CVE-2099-30001 Computed from public records, not reviewed. No facts on file for this CVE. No row has facts on file yet. "
           "A row without them says nothing about scores, products or versions.", []))
    check("the script runs on the other builds too", [(k, r.returncode, r.stderr[-300:]) for k, r in _runs.items() if r.returncode or r.stderr], [])
    _got = {k: json.loads(r.stdout or "[]") for k, r in _runs.items()}
    _sp = {x["q"]: x for x in _got["spoiled"]}
    _tail = " A row without them says nothing about scores, products or versions."
    check("a line that is on file and cannot be read is never shown as no facts: the CVE is told that its facts could not be read", (
        _ft(_sp.get("CVE-2099-20003", {})), "No facts on file" in _ft(_sp.get("CVE-2099-20003", {}))),
        ("What public records state about CVE-2099-20003 Computed from public records, not reviewed. The facts of this CVE are on file, and they could not be read." + _tail, False))
    check("beside a line whose id nobody can read, a CVE without a line is told that its facts may be missing, and one with a line shows it", (
        _ft(_sp.get("CVE-2099-10001", {})), "Score9.3, CVSS 4.0" in _ft(_sp.get("CVE-2099-30001", {}))),
        ("What public records state about CVE-2099-10001 Computed from public records, not reviewed. A file of facts that may hold this CVE could not be read in full, so its facts may be missing here." + _tail, True))
    check("a part without damage is not blamed for it", "Score6.1, CVSS 3.1" in _ft(_sp.get("CVE-2099-30003", {})), True)
    _wk = _got["week"] + [{}, {}]
    check("a CVE published before the last 7 days is found with the longer time span, and its facts come from the part of its day", (
        _wk[0].get("rows"), _wk[0].get("facts"), _wk[1].get("rows"), [n for n in _wk[1].get("fetched", []) if n.startswith("facts/")], "Score4.3, CVSS 3.1, by the record's author" in _ft(_wk[1])),
        ([], None, ["CVE-2099-60001"], ["facts/day/2026-12-10.json"], True))
    _tw = _got["two"] + [{}, {}]
    check("a day whose facts were cut into two files loads both, and a CVE of either file shows its facts", (
        [[n for n in x.get("fetched", []) if n.startswith("facts/")] for x in _tw[:2]], ["Score5.0, CVSS 3.1" in _ft(x) for x in _tw[:2]]),
        ([["facts/day/2026-12-20.json", "facts/day/2026-12-20-2.json"]] * 2, [True, True]))
    for _k, _what in (("marks", "no mark of direction or width stands in what the script shows"), ("raw", "nor when the file still holds them: the script removes them from every text and address")):
        _mq = (_got[_k] + [{}])[0]
        check(_what, ([hex(ord(c)) for c in _MARKS if c in _fk(_mq, "text") or c in json.dumps(_fk(_mq, "links"), ensure_ascii=False)],
              "Score7.5, CVSS 3.1, HIGH, by the record's author" in _ft(_mq), _fk(_mq, "links")[:2]),
              ([], True, [["https://vendor.example/a", "https://vendor.example/a", "_blank", "noopener noreferrer"], ["https://vendor.example/", "https://vendor.example/", "_blank", "noopener noreferrer"]]))
    check("without its arguments the runner says how to call it and ends with code 2, with no stack", (
        _usage.returncode, _usage.stderr.strip().startswith("usage: node site/test_vulns.js <folder"), " at " in _usage.stderr, _usage2.returncode, _usage2.stderr.count("\n")), (2, True, False, 2, 1))
else:
    print("  skip  vulns.js on the facts of a CVE (no node here)")

print(f"\n{N - len(FAILED)} of {N} checks passed")
sys.exit(1 if FAILED else 0)

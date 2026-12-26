"""Tests of site/cve_history.py and of what site/cve_stream.py shows beside the
leads: the reads by day, returned leads, unknown vendors, standard names.

    python3 site/test_cve_pages.py

Reads the fixtures the tools write their tests with (tools/fixtures/vuln/), so
the site and tools/vuln.py cannot drift apart on a shape. Builds nothing.
"""

from __future__ import annotations

import contextlib
import copy
import io
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
import build  # noqa: E402  (for mask_secrets, which the callers pass in)
import cve_history as ch  # noqa: E402
import cve_stream as cs  # noqa: E402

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
check("the words of the states are the contract's", [ch.STATE_WORDS[s] for s in ch.STATES], ["Published entry", "Open lead", "Dropped", "Named in an entry"])
check("a dropped CVE that returned says when", H["CVE-2099-20001"]["came_back"], "2026-12-22T03:56Z")
check("one that did not says nothing", H["CVE-2099-20005"]["came_back"], None)
check("a drop has its reason in words", (H["CVE-2099-20003"]["reason"], H["CVE-2099-20004"]["reason"]),
      ("did not meet the inclusion bar", "judged borderline and left out"))
check("since is the last drop, not the first", H["CVE-2099-20005"]["since"], "2026-10-21T02:56Z")
check("an exploited event alone changes no state", ch.state_of([ev("2026-01-01T00:00Z", "exploited", "kev")])[0], "named")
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


B = block(H2["CVE-2099-20001"])
check("newest first, with the words of the contract", re.findall(r"<b>([^<]+)</b>", B), ["Entry published", "Back as a lead", "Dropped"])
check("the entry is linked", 'href="../../entries/2026-12-24/gate/">Headline of gate</a>' in B)
check("the old reason and the new fact both stand", all(w in text(B) for w in (
    "Judged borderline and left out: hosted instances patched by the vendor", "Exploited: CISA KEV since 2026-12-22")))
check("with what the record said each time", all(w in text(B) for w in (
    "CVSS 8.6 by the record's author", "CISA's assessment: exploitation none, automatable no, impact partial", "exploitation active")))
check("a run is linked, one without a page is not", (B.count('aria-label="run '), block(H["CVE-2099-20005"]).count('aria-label="run ')), (3, 1))
check("a watch is no run", "between fires" in block(H["CVE-2099-20002"]) and "runs/" not in block(H["CVE-2099-20002"]))
check("a reason in brackets loses them", "left out: no fix (yet)" in text(block(history({"CVE-2099-0014": [ev("2026-12-02T04:00Z", "dropped", "borderline", "no fix (yet)")]})["cves"]["CVE-2099-0014"]))
      and "left out: vendor reports attacks" in text(block(history({"CVE-2099-0014": [ev("2026-12-02T04:00Z", "dropped", "borderline", "(vendor reports attacks).")]})["cves"]["CVE-2099-0014"])))
check("a drop is marked as a decision, not an all-clear", "not an all-clear" in B)
check("a CVE that is only named says so", "No triage decision of its own is on record" in block(H2["CVE-2099-0009"]))
_long = {"CVE-2099-0005": [ev(f"2026-11-{d:02d}T04:00Z", "dropped", "gate", f"Round {d}") for d in range(1, 15)]}
_lb = block(history(_long)["cves"]["CVE-2099-0005"])
check("a long history folds its older part and loses nothing", (_lb.count("<li"), "9 earlier" in _lb), (14, True))
_busy = entry("2026-12-01/busy", ["CVE-2099-0006"], "2026-12-01T04:00:00Z", [upd(f"2026-12-{d:02d}T04:00:00Z", f"Vendor {d} lists a build.") for d in range(2, 20)]
              + [upd("2026-12-01T09:00:00Z", "x", change={"kind": "exploited", "line": "Attacks were seen"})])
_bb = block(history({}, [_busy])["cves"]["CVE-2099-0006"])
check("many changes of an entry do not hide the decisions", (_bb.count("Entry updated"), "15 earlier changes" in _bb, "Now exploited: Attacks were seen" in _bb), (4, True, True))

# A lead with three CVEs whose entry names one: stream-close drops the two others (tools/vuln_history.py).
_note = "The entry {} came from this lead and does not name this CVE".format
_part = {"CVE-2099-0011": [ev("2026-12-24T03:55Z", "lead", "critical"), ev("2026-12-24T04:40Z", "dropped", "not-in-entry", _note("2026-12-24/gate"), name="Example Gateway")],
         "CVE-2099-0012": [ev("2026-12-24T04:40Z", "dropped", "not-in-entry", _note("2026-12-24/folded"))],
         "CVE-2099-0013": [ev("2026-12-24T04:40Z", "dropped", "not-in-entry", _note("2026-12-24/gone"))]}
_gate = entry("2026-12-24/gate", ["CVE-2099-20001"], "2026-12-24T04:30:00Z", [upd("2026-12-25T04:00:00Z", "x", merged_from="2026-12-24/folded")])
_hp = history(_part, [_gate])["cves"]
check("a CVE its lead's entry does not name is dropped, not open", [(r["state"], r["reason"]) for r in (_hp[c] for c in _part)],
      [("dropped", "not named in the published entry for this lead")] * 3)
check("with a link to that entry, a folded one to its survivor", [_hp[c]["events"][-1]["entry"] for c in _part], ["2026-12-24/gate"] * 2 + [None])
_b11 = block(_hp["CVE-2099-0011"])
check("the row says it once", ('href="../../entries/2026-12-24/gate/">Not named in the published entry for this lead</a>' in _b11, "came from this lead" in _b11, "not an all-clear" in _b11), (True, False, True))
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
check("the row says what happened and links the entry", ("<b>New report not added</b>" in _b21, 'href="../../entries/2026-11-01/held/">The published entry stands</a>: an exploit module changes no decision' in _b21, _b21.count("<b>Dropped</b>")), (True, True, 1))
check("a drop line gives no name to a CVE that an entry holds", (ch.name_of(_late["CVE-2099-0021"]), [e["name"] for e in _late["CVE-2099-0021"]["events"]]), ("", [None] * 4))

print("== a page for a history alone ==")


def page(cid: str, rec: dict, lead: dict | None = None) -> str:
    return ch.render_page_body(cid, rec, prefix="../../", site_url=SITE, run_url=RUN, lead=lead)


_leads = {c["id"]: x for x in STATE["leads"] for c in x["cves"]}
P3 = page("CVE-2099-20003", H["CVE-2099-20003"], _leads["CVE-2099-20003"])
check("the id is the title, the product and the record's own title follow", ('<h1>CVE-2099-20003</h1>' in P3, "D-Link DIR-868L: Example command injection" in text(P3)), (True, True))
check("state, exploitation with its day, and score", all(w in text(P3) for w in (
    "Triage Dropped since 2026-12-24", "Exploited Not assessed here, CISA knew a public exploit on 2026-12-24", "CVSS 9.8 by the record's author")))
check("a KEV listing is said with its day", "Yes, CISA KEV since 2026-12-22" in page("CVE-2099-20001", H["CVE-2099-20001"]))
check("a backfilled drop has no facts and claims none", ("Not assessed here</a>" in page("CVE-2099-20005", H["CVE-2099-20005"]), "CVSS" in page("CVE-2099-20005", H["CVE-2099-20005"])), (True, False))
check("a name kept in the history outlives the stream", "Example Shop" in page("CVE-2099-0008", history({"CVE-2099-0008": [ev("2025-01-01T00:00Z", "dropped", "gate", name="Example Shop")]})["cves"]["CVE-2099-0008"]))
check("the page is small: no block without content", (max(len(page(c, r)) for c, r in H.items()) < 3000, "<section" in P3, P3.count("<section")), (True, True, 1))
check("a drop leaves the index after a year, an open lead never", [ch.in_index(H[c], d) for c, d in (
    ("CVE-2099-20003", "2027-12-20"), ("CVE-2099-20003", "2027-12-25"), ("CVE-2099-20002", "2030-01-01"))], [True, False, True])
_ix = ch.index_row("CVE-2099-20003", H["CVE-2099-20003"], _leads["CVE-2099-20003"])
check("a row of the index", (_ix["title"], _ix["last_covered"], _ix["cve_facts"]), ("D-Link DIR-868L", "2026-12-24", {"cvss": "9.8"}))
check("without facts the row claims none", ch.index_row("CVE-2099-20005", H["CVE-2099-20005"])["cve_facts"], {"cvss": None})
check("the state cell of the index", (text(ch.state_cell(H["CVE-2099-20003"])), text(ch.state_cell(H["CVE-2099-20001"])), text(ch.state_cell(H2["CVE-2099-0009"]))),
      ("Dropped Below the inclusion bar: A home router, end of life. No constituency exposure", "Open lead dropped before, back 2026-12-22", "Named in an entry"))
check("the fact row", ch.fact_row(H2["CVE-2099-20003"])[0::2], ("Triage", "ok"))

# Review R9: X1 (an absence is no statement), X5 (each drop its own reason), X8 (a later drop is no withdrawal).
_kev = ch.kev_block({"kev": {"read_at": "2026-12-26T10:52:00Z", "listed": {"CVE-2099-20003": "2021-11-03", "CVE-2099-20005": "2025-05-19", "CVE-2099-0009": "2022-01-02", "x": "2022-01-02", "CVE-2099-0001": "<b>"}}})
check("the KEV block is read, what is no id or no day is left out", (_kev["read_at"][:10], sorted(_kev["listed"])), ("2026-12-26", ["CVE-2099-0009", "CVE-2099-20003", "CVE-2099-20005"]))
check("without a block nobody has looked", [ch.kev_block(x) for x in (None, {}, {"status": "unreadable"}, {"kev": None}, {"kev": {"listed": []}})], [{"read_at": None, "listed": {}}] * 5)
_none = {"kev": False, "exploited": False}
_all = {**H, **H2}
_said = [text(ch.exploited(c, _all.get(c), kev=_kev, stated=st, short=sh)[0]) for c in _kev["listed"] for st in (None, _none) for sh in (True, False)]
check("no CVE of the stored list prints a no", [x for x in _said if re.search(r"\b[Nn]o(t|ne)\b", x) or not x.startswith("Yes, CISA KEV since 20")], [])
check("the day is marked as computed, with the day of the read", text(ch.exploited("CVE-2099-0009", None, kev=_kev)[0]), "Yes, CISA KEV since 2022-01-02 computed from the catalogue, read 2026-12-26")
_no = ch.kev_block(None)
check("what the entries say stays theirs", [ch.exploited("CVE-2099-0001", None, kev=_no, stated=s)[0] for s in ({"kev": True, "exploited": True}, {"kev": False, "exploited": True}, _none)],
      ["Yes, CISA KEV", "Yes", "None confirmed by the entry's sources"])
check("without an entry nobody has assessed it, and the catalogue is one click away", ch.exploited("CVE-2099-0001", None, kev=_kev),
      (f'<a href="{ch.KEV_URL}" target="_blank" rel="noopener noreferrer">Not assessed here</a>', ""))
_cells = [text(ch.state_cell(history({"CVE-2099-0031": [ev("2026-12-02T04:00Z", "dropped", w, n)]})["cves"]["CVE-2099-0031"])) for w, n in (
    ("borderline", "patch cycle. Reopen on exploitation"), ("borderline", ""), ("scope", "word " * 60))]
check("a row of the index gives its own reason", _cells[:2], ["Dropped Borderline: patch cycle. Reopen on exploitation", "Dropped judged borderline and left out"])
check("cut at a word", (len(_cells[2]) < 125, _cells[2].endswith("word ...")), (True, True))
check("the state stands above a report that was left out later", (_b21.index("tst--entry") < _b21.index("tl--covered"), "Published entry since 2026-11-01" in text(_b21)), (True, True))
check("a dropped lead reads as dropped on the stream page too", "Dropped did not meet the inclusion bar" in text(cs.render_body(cs.build(
    STATE, None, entries=[], site_url=SITE, cve_pages=set(), product_url=lambda k: "", mask=build.mask_secrets), prefix="", site_url=SITE)))
_pub = "".join([_b21, P3, B, *ch.STATE_WORDS.values(), *ch.WHAT_WORDS.values(), *ch.WHY_WORDS.values()])
check("nothing calls an entry reviewed", re.search(r"reviewed entry", _pub, re.I), None)

print("== words of outside records ==")
_key = "ghp_" + "a1B2" * 9
_odd = history({"CVE-2099-0004": [ev("2026-12-01T00:00Z", "dropped", "gate", f"<script>x</script> \u2014 [doc](https://a.example/x) `code` CODE7 {_key}", name=f"<b>{_key}")]})
_oh = page("CVE-2099-0004", _odd["cves"]["CVE-2099-0004"])
check("nothing of a note is markup", ("<script" in _oh, "<b>[" in _oh, "\u2014" in _oh, "&lt;script&gt;" in _oh, "doc code" in _oh), (False, False, False, True, True))
check("no string in the shape of a key leaves", (_key in json.dumps(_odd), _key in _oh, "[removed]" in _oh), (False, False, True))
check("a renderer placeholder is broken up", re.search(r"CODE\d", _oh), None)
_unknown = history({"CVE-2099-0004": [ev("2026-12-01T00:00Z", "re-scored", "new-word", "n")]})["cves"]["CVE-2099-0004"]
check("a word this site does not know still shows", (_unknown["state"], "Re scored new-word: n" in text(block(_unknown)).replace("New-word", "new-word")), ("named", True))

print("== the stream page ==")
KW = {"entries": [entry("2026-12-24/example-gateway-9-0-7", ["CVE-2099-10001"], "2026-12-24T04:30:00Z")], "site_url": SITE,
      "cve_pages": set(STORED), "product_url": lambda k: f"entities/{k}/", "mask": build.mask_secrets}


def stream(state: object, adv: object = None) -> tuple[dict, str]:
    p = cs.build(state, adv, **KW)
    return p, cs.render_body(p, prefix="../", site_url=SITE)


S, SH = stream(STATE, ADV)
ST = text(SH)
check("the reads add up by day, newest first", [(d["day"], d["reads"], d["read"], d["met"], d["leads"], d["unknown"]) for d in S["days"]],
      [("2026-12-26", 2, 1000, 1, 1, 1), ("2026-12-25", 1, 774, 0, 0, 2), ("2026-12-24", 1, 1021, 3, 1, 1)])
check("the table shows them", "2026-12-26 2 reads 1,000 1 1 1" in ST)
check("a number leads to its rows", 'href="#d-2026-12-26"' in SH and 'id="d-2026-12-26"' in SH and 'href="#u-2026-12-25"' in SH and 'id="u-2026-12-25"' in SH)
_gap = dict(STATE, reads=[r for r in STATE["reads"] if r["at"][:10] != "2026-12-25"] + [{"at": "2026-12-01T00:00:00Z", "by": "old", "read": 7, "met": 0, "leads": 0, "unknown": 0}])
_gp, _gh = stream(_gap)
check("a day without a read stands as one, and the table ends after 14", (len(_gp["days"]), [d["reads"] for d in _gp["days"][:3]], "no read, the next one covers this day" in _gh, len(_gp["reads"])),
      (14, [2, 0, 1], True, 4))
check("the older days are folded, none is lost", (_gh.count('<th scope="row">'), "10 earlier days" in _gh), (14, True))
check("critical flaws at unknown vendors stand by day with their ids", all(w in ST for w in (
    "Critical flaws at unknown vendors 4", "Example CVE-2099-10009", "Example Shop CVE-2099-10010, CVE-2099-10011", "1 flaw, id not kept")))
check("without a page here the id opens the public record", 'href="https://www.cve.org/CVERecord?id=CVE-2099-10009"' in SH)
check("a lead of the watch says so and is open", ("Found between two fires on 2026-12-26 10:17 UTC" in ST, "Open lead waits for the next fire" in ST), (True, True))
check("a returned lead carries the old drop, its reason and its history", all(w in ST for w in (
    "Came back: now exploited. Dropped on 2026-12-18, judged borderline and left out: hosted instances")) and "entities/CVE-2099-20001/#triage-history" in SH)
check("a dropped lead says why in the fire's words", "did not meet the inclusion bar: A home router, end of life" in ST)
check("the counts tell open from dropped", all(w in ST for w in ("0 with a published entry", "2 open", "1 dropped")))
check("an advisory with a text links it, one that waits says what was tried", all(w in ST for w in (
    "Published entry Headline of example-gateway-9-0-7", "No text yet No page to cite was found on 2026-12-26: the vendor's advisory page answers 404")))
check("one that was not written yet is no failure", "one of the next fires" in stream(STATE, [dict(ADV[1], wait=None)])[1])
check("the rule of an advisory stands in words", "Rule exposed, CVSS above 9" in ST)
check("standard names pass through to the data file", (S["leads"][0]["cpe"], S["leads"][0]["purl"], S["leads"][0]["vendor_cpe"], S["advisories"][0]["cves"][0]["vex_status"]),
      (["cpe:2.3:a:apache:tomcat"], ["pkg:maven/org.apache.tomcat/tomcat"], "apache", "known_affected"))
_old = copy.deepcopy(STATE)
_new_keys = ("cpe", "purl", "vendor_cpe", "found_at", "returned", "history")
_old["leads"] = [{k: v for k, v in x.items() if k not in _new_keys} for x in _old["leads"]]
del _old["reads"]
_op, _oh2 = stream(_old)
check("a state file from before these fields still gives every key", (all(set(_new_keys) <= set(x) for x in _op["leads"]), set(_op) == set(S), _op["days"], "Public CVE records" in _oh2),
      (True, True, [], False))
for _what, _html in (("stream", SH), ("history", "".join(page(c, r) for c, r in H.items())), ("block", B)):
    for _bad in ("not affected", "not exploited", "safe", "secure", "no vulnerability"):
        check(f"the {_what} never says {_bad!r}", bool(re.search(rf"\b{_bad}\b", text(_html), re.I)), False)
    check(f"the {_what} has balanced markup", [t for t in ("section", "article", "ol", "li", "p", "div", "details", "table", "tr", "span", "a", "b")
                                              if len(re.findall(rf"<{t}[ >]", _html)) != _html.count(f"</{t}>")], [])

print("== leads on the landing page ==")


def land(state: object) -> str:
    return ch.render_landing(ch.landing(cs.build(state, None, **KW)), prefix="", site_url=SITE)


LH = land(STATE)
check("open leads only, exploited first", re.findall(r'<h3 class="row-t">(?:<a [^>]*>)?([^<]+)', LH), ["ServiceNow Now Platform", "Apache Tomcat"])
check("marked as computed and not reviewed, with a way to all", all(w in text(LH) for w in ("Leads, not reviewed 2 open", "Computed from public records", "All leads")) and 'href="stream/"' in LH)
_many = dict(STATE, leads=[dict(STATE["leads"][0], id=f"L{i}", cves=[dict(STATE["leads"][0]["cves"][0], id=f"CVE-2099-3000{i}")]) for i in range(8)])
check("at most five rows, the rest is counted", (land(_many).count("<article"), "3 more open, 2 CVEs waiting without a row." in text(land(_many))), (5, True))
_none = dict(STATE, leads=[], carried_over={"count": 0, "ids": []})
_quiet = dict(_none, last_read="2026-12-26T03:56:05Z", reads=STATE["reads"][1:])
check("a read without a lead is one line with its number", text(land(_quiet)),
      "Leads, not reviewed The last read at 2026-12-26 03:56 UTC took 812 changed records and raised no lead. All leads")
check("without a record of the reads it claims no number", text(land(dict(_none, last_read="2026-12-26T03:56:05Z", reads=[]))),
      "Leads, not reviewed The last read was at 2026-12-26 03:56 UTC. No lead is open. All leads")
_done = dict(STATE, leads=[dict(STATE["leads"][0], disposition="dropped:gate")], carried_over={"count": 0, "ids": []})
check("decided leads are no open ones", "raised 1 lead, now decided. All leads" in text(land(_done)))
check("an unread source never looks quiet", ("leads can be missing" in land(dict(_none, status="source-unread")), "raised no lead" in land(dict(_none, status="source-unread"))), (True, False))
check("nothing read yet, and a damaged file", ("No fire has read" in land(None), "could not be read by this build" in land({"status": "unreadable"})), (True, True))

print("== standard names and rule advisories ==")
_names = cs.standard_names({"products": [
    {"key": "a", "registry": "product:x", "cpe": ["cpe:2.3:o:v:x_1"]}, {"key": "b", "registry": "product:x", "cpe": ["cpe:2.3:o:v:x_1", "cpe:2.3:o:v:x_2"], "purl": ["pkg:npm/x"]},
    {"key": "c", "cpe": ["cpe:2.3:a:v:y"]}, {"key": "d", "registry": "product:z"}, "x"]})
check("several editions share one product page", _names, {"product:x": {"cpe": ["cpe:2.3:o:v:x_1", "cpe:2.3:o:v:x_2"], "purl": ["pkg:npm/x"]}})
check("the line of a product page", text(cs.names_html(_names["product:x"], ["X <1>"])),
      "Also known as: X &lt;1&gt;. CPE cpe:2.3:o:v:x_1, cpe:2.3:o:v:x_2 . Package URL pkg:npm/x")
check("aliases alone, and no name at all", (text(cs.names_html(None, ["X", "Y"])), cs.names_html(None), cs.standard_names(None)), ("Also known as: X, Y", "", {}))
_adm = cs.rule_advisory_html({"rule_advisory": {"ids": ["adv-1"], "component": "Example <Gateway>", "rule": "advisory: exposed + cvss > 9"}}, prefix="../../../")
check("an entry says that a rule admitted it, not triage", text(_adm), "Admitted by a rule of the profile for Example &lt;Gateway&gt;, not by triage: exposed, CVSS above 9 . Computed advisories")
check("every other entry says nothing", [cs.rule_advisory_html(x, prefix="") for x in ({}, {"rule_advisory": None})], ["", ""])

print(f"\n{N - len(FAILED)} of {N} checks passed")
sys.exit(1 if FAILED else 0)

"""The triage history of a CVE: which fire raised it, dropped it and why, what
brought it back, and which published entry covers it.

Reads state/cve_history.jsonl (written by `tools/vuln.py stream-close`, `watch`
and `history`) and, in an organization's own instance, the file of the same
shape under state/vuln/. What the entries say themselves (published, updated,
corrected) is derived here and stored nowhere, so it cannot drift.

  load                 the files -> {CVE id: [stored events]} and whether all of it could be read
  build                stored and derived events -> data/cve-history.json, one state for each CVE
  index_row            a CVE that no entry holds, for the search index
  kev_block, exploited the KEV dates of state/cve_stream.json, and the one answer to "Exploited"
  chip_html, fact_row, render_block, render_page_body
                       the pieces of a CVE page
  short_reason         why a CVE was dropped, for its row on /vulnerabilities/
  landing, render_landing
                       the open leads at the foot of the brief

The page repeats what a rule computed or a fire decided. It never says that a
product is unaffected or that a flaw is unused: a drop is a decision about
publishing, and a quiet record is no all-clear.

Pure functions, no import from build.py (like cve_stream.py).
"""

from __future__ import annotations

import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Callable

import content_model
import cve_stream
import reader_view
from cve_stream import DROP_WORDS, SCORER_WORDS, _e, _stamp, rule_words

ROWS_OPEN = 5          # rows of a timeline before the fold
CHANGES_OPEN = 3       # updates and corrections of entries in a timeline. The entries show them all
LANDING_ROWS = 5       # open leads on the landing page
INDEX_DAYS = 365       # a CVE with a history alone leaves the search index after this, never the data files
NOTE_CHARS = 420       # of a note on the page. data/cve-history.json keeps all of it
CELL_CHARS = 90        # of a note in a row of /vulnerabilities/
KEV_URL = "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"

STATES = ("entry", "lead", "dropped", "named")  # the first that holds, the order `vuln.py history <CVE>` uses too
STATE_WORDS = {"entry": "Published entry", "lead": "Open lead", "dropped": "Dropped", "named": "Named in an entry"}
WHAT_WORDS = {
    "lead": "New lead", "admitted": "Admitted by a rule", "dropped": "Dropped", "returned": "Back as a lead", "exploited": "Exploited",
    "published": "Entry published", "added": "Added to an entry",
    "updated": "Entry updated", "corrected": "Entry corrected", "covered": "New report not added",
}
WHY_WORDS = {
    "borderline": "judged borderline and left out", "exploited": "exploited", "public-exploit": "a public exploit is known",
    "critical": "a score that a rule asks for", "score": "a score that a rule asks for", "rule": "what a rule asks for",
    "kev": "listed in CISA KEV", "cisa": "CISA says active", "euvd": "ENISA's EUVD says exploited", "msrc": "Microsoft says exploited",
    **{k: v for k, v in DROP_WORDS.items() if k != "carried"},
}
CELL_WORDS = {"borderline": "Borderline", "gate": "Below the inclusion bar", "scope": "Outside the scope", "no-detail": "No further source",
              "duplicate": "Same finding as another lead"}  # before the note in a row. Without a note WHY_WORDS stands
STORED = ("lead", "admitted", "dropped", "returned", "exploited")  # what the pipeline writes. The rest is derived here
_IN_ENTRY = re.compile(r"The entry (\S+) came from this lead")  # the note of a "not-in-entry" drop
_ORDER = {"lead": 0, "returned": 0, "admitted": 0, "exploited": 1, "dropped": 2, "published": 3, "added": 3, "covered": 4}  # of events of one minute
_CVE = re.compile(r"CVE-\d{4}-\d{4,}")
_ID = re.compile(r"CVE-\d{4}-\d{4,}|GHSA(?:-[0-9a-z]{4}){3}")  # GitHub's id stands for an advisory without a CVE

COMMENT = (
    "The triage history of every CVE this site knows, keyed by id under cves "
    "(a GHSA id is an advisory of GitHub without a CVE). "
    "state is the first that holds: entry (a published entry carries it in its "
    "cves[]) | lead (raised from public records, open, not reviewed) | dropped "
    "(a fire decided not to publish it, reason says why) | named (an entry only "
    "names it). since is the time of the event that set the state. came_back is "
    "the time a dropped CVE became a lead or an entry, null when it never did. "
    "events[] are oldest first. what: lead | admitted (a rule with the action entry took it, "
    "an entry follows without triage) | dropped | returned | exploited "
    "(stored by the pipeline) | published | added | updated | corrected "
    "(derived from the entries, entry and url say which) | covered (a fire left "
    "a report out while the published entry in entry and url held the CVE: no drop "
    "of the CVE, it changes neither state nor came_back). why of dropped: gate | "
    "scope | no-detail | duplicate | borderline | not-in-entry (the entry of its "
    "lead does not name this CVE, entry and url say which) | rule-no-longer-met. "
    "rule is the name of the rule behind an event, null when none is on record. name is the product "
    "or subject, null when it was not kept. facts is what the public record "
    "said at that moment, null when it was not kept. status is incomplete when a "
    "part of the state file could not be read. A drop is a decision about "
    "publishing, not about risk, and a CVE that is missing here is no all-clear."
)


# === DATA ==============================================================

def load(*paths: Path) -> tuple[dict[str, list[dict[str, Any]]], bool]:
    """The stored events of all files by CVE id, oldest first, and False when a
    line or a file could not be read. That is announced and never fails a build."""
    out: dict[str, dict[tuple[str, str, str], dict[str, Any]]] = {}
    ok = True
    for path in paths:
        if not path.is_file():
            continue
        bad = 0
        try:
            if path.stat().st_size > cve_stream.MAX_BYTES:
                raise ValueError("file too large")
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, ValueError) as exc:
            print(f"warning: {path.name} not loaded ({exc}); the triage history is incomplete", file=sys.stderr)
            ok = False
            continue
        for line in lines:
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                cid, events = row["id"], row["events"]
                if not _ID.fullmatch(cid) or not isinstance(events, list):
                    raise ValueError
            except (ValueError, KeyError, TypeError):
                bad += 1
                continue
            for ev in events:
                if isinstance(ev, dict) and ev.get("at") and ev.get("what"):
                    out.setdefault(cid, {}).setdefault((str(ev["at"]), str(ev.get("run") or ""), str(ev["what"])), ev)
                else:
                    bad += 1
        if bad:
            print(f"warning: {path.name}: {bad} lines or events not readable; the triage history is incomplete", file=sys.stderr)
            ok = False
    return {cid: _sorted(list(evs.values())) for cid, evs in out.items()}, ok


def carried_ids(state: Any) -> set[str]:
    """The ids of state/cve_stream.json that wait for a fire: carried leads,
    leads nobody has decided and due findings without an entry."""
    if not isinstance(state, dict):
        return set()
    over = state.get("carried_over")
    ids = over.get("ids") if isinstance(over, dict) else None
    out = {i for i in ids if isinstance(i, str)} if isinstance(ids, list) else set()
    out |= {str(c.get("id")) for x in cve_stream._dicts(state.get("leads")) if cve_stream._is_open(x) for c in cve_stream._dicts(x.get("cves"))}
    out |= {str(c) for d in cve_stream.open_due(state) for c in d["cves"]}
    return {i for i in out if _ID.fullmatch(i)}


def _sorted(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(events, key=lambda ev: (str(ev["at"])[:16], _ORDER.get(str(ev["what"]), 4)))


def _event(at: Any, run: Any, what: str, *, why: Any = None, note: Any = "", facts: Any = None,
           entry: str | None = None, url: str | None = None, name: Any = None, rule: Any = None) -> dict[str, Any]:
    return {"at": str(at or ""), "run": str(run or "") or None, "what": what, "why": str(why) if why else None,
            "note": " ".join(str(note or "").split()), "facts": facts if isinstance(facts, dict) else None,
            "entry": entry, "url": url, "name": str(name) if name else None, "rule": str(rule) if rule else None}


def _entry_events(cid: str, e: dict[str, Any], first_seen: str, site_url: str) -> list[dict[str, Any]]:
    """What one entry says about the CVE: published with it, or given it by a
    later record, and each update and correction that concerns it."""
    where = {"entry": e["id"], "url": f"{site_url}entries/{e['id']}/"}
    head = str(e.get("headline") or e.get("title") or e["id"])
    born = str(e.get("discovered_at") or "")
    recs = [r for r in e.get("updates") or [] if isinstance(r, dict) and r.get("at")]
    # An entry that got the CVE later did not cover it on its first day. The
    # store's CVE index knows the day, the changelog the record.
    given = next((r for r in recs if "cves" in (r.get("fields") or []) and str(r["at"])[:10] >= first_seen), None) \
        if first_seen > born[:10] else None
    out = [_event(given["at"], given.get("run_id"), "added", note=head, **where) if given
           else _event(born, e.get("run_id"), "published", note=head, **where)]
    others = {str(c.get("id")) for c in e.get("cves") or [] if isinstance(c, dict)} - {cid}
    for r in reader_view.visible_updates(e):
        what = {"update": "updated", "correction": "corrected"}.get(str(r.get("type") or "update"))
        if not what or r is given or (given and str(r.get("at") or "") < str(given["at"])):
            continue
        ch = reader_view.change_of(r)
        named = set(_CVE.findall(f"{r.get('summary') or ''} {ch['line']}"))
        if cid not in named and named & others:
            continue  # the record is about another flaw of the same entry
        out.append(_event(r.get("at"), r.get("run_id"), what, why=ch["label"] if ch["label"] in {*reader_view.CHANGE_LABEL.values(), *reader_view.CORRECTED_LABEL.values()} else None, note=ch["line"], **where))
    return out


def state_of(events: list[dict[str, Any]], *, carried: bool = False) -> tuple[str, dict[str, Any] | None]:
    """The state and the event that set it. `exploited` changes no state: it is
    written only where an entry says so already."""
    entry = next((ev for ev in events if ev["what"] in ("published", "added")), None)
    if entry:
        return "entry", entry
    last = next((ev for ev in reversed(events) if ev["what"] in ("lead", "returned", "admitted", "dropped")), None)
    if carried or last and last["what"] != "dropped":
        return "lead", last if last and last["what"] != "dropped" else None
    return ("dropped", last) if last else ("named", None)


def _came_back(events: list[dict[str, Any]], state: str) -> str | None:
    came, dropped = None, False
    for ev in events:
        if ev["what"] == "dropped":
            dropped = True
        elif ev["what"] in ("lead", "returned", "admitted", "published", "added"):
            if dropped:
                came, dropped = ev["at"], False
            if ev["what"] in ("published", "added"):
                break  # what a later fire left out of a covered CVE is no return
    return came if state in ("lead", "entry") else None


def _covered(ev: dict[str, Any], held: list[dict[str, Any]], first_seen: str) -> dict[str, Any]:
    """A stored drop is a drop of the CVE only while no published entry holds it.
    With one, earlier or of the same fire, the fire left out a report about it
    and the entry stands. `held` are the published and added events, and no
    entry held the CVE before `first_seen`."""
    if ev["what"] != "dropped" or ev["at"][:10] < first_seen:
        return ev
    by = next((h for h in reversed(held) if h["at"][:16] <= ev["at"][:16]), None) \
        or next((h for h in held if h["run"] and h["run"] == ev["run"]), None)
    return dict(ev, what="covered", entry=by["entry"], url=by["url"]) if by else ev


def build(stored: dict[str, list[dict[str, Any]]], *, entries: list[dict[str, Any]], first_seen: dict[str, str],
          named: set[str], carried: set[str], site_url: str, mask: Callable[[str], str], ok: bool = True) -> dict[str, Any]:
    """data/cve-history.json. `first_seen` is the day of each CVE of
    state/cves_seen.json, `named` every CVE an entry only names, `carried` the
    CVEs of the stream that wait for a fire. `mask` as in cve_stream.build."""
    citing: dict[str, list[dict[str, Any]]] = {}
    here = {e["id"]: e["id"] for e in entries}
    here |= {m: e["id"] for e in entries for r in e.get("updates") or [] for m in content_model.merged_ids(r) if m not in here}

    def said(ev: dict[str, Any]) -> dict[str, Any]:
        """A stored event. The entry its note names is linked when this site has it."""
        hit = _IN_ENTRY.match(str(ev.get("note") or "")) if ev.get("why") == "not-in-entry" else None
        eid = here.get(hit[1]) if hit else None
        return _event(ev["at"], ev.get("run"), str(ev["what"]), why=ev.get("why"), note=ev.get("note"), facts=ev.get("facts"),
                      name=ev.get("name"), rule=ev.get("rule"), entry=eid, url=f"{site_url}entries/{eid}/" if eid else None)

    for e in entries:
        for cid in {str(c["id"]) for c in e.get("cves") or [] if isinstance(c, dict) and c.get("id")}:
            citing.setdefault(cid, []).append(e)
    out: dict[str, Any] = {}
    for cid in sorted({*citing, *first_seen, *named, *stored, *carried}):
        events: list[dict[str, Any]] = []
        # Only the first entry can be the one that got the CVE later: the index knows one day.
        for i, e in enumerate(sorted(citing.get(cid, []), key=lambda x: (str(x.get("discovered_at") or ""), x["id"]))):
            events += _entry_events(cid, e, str(first_seen.get(cid) or "") if i == 0 else "", site_url)
        held = _sorted([ev for ev in events if ev["what"] in ("published", "added")])
        mine = [_covered(said(ev), held, str(first_seen.get(cid) or "")) for ev in stored.get(cid, [])]
        if held:  # the subject of a line about a left out report is not the name of the flaw
            mine = [dict(ev, name=None) if ev["what"] in ("dropped", "covered") else ev for ev in mine]
        events = _sorted(events + mine)
        state, by = state_of(events, carried=cid in carried)
        out[cid] = {"state": state, "since": by["at"] if by else None,
                    "reason": WHY_WORDS.get(by["why"], by["why"]) if by and state == "dropped" else None,
                    "came_back": _came_back(events, state), "events": events}
    return cve_stream._masked({"_comment": COMMENT, "status": "ok" if ok else "incomplete", "cves": out}, mask)


def in_index(rec: dict[str, Any], today: str) -> bool:
    """Whether a CVE that no entry holds or names still stands in the search
    index: an open lead always, a dropped one for a year after its last event."""
    if rec["state"] != "dropped":
        return True
    try:
        oldest = (date.fromisoformat(today[:10]) - timedelta(days=INDEX_DAYS)).isoformat()
    except ValueError:
        return True
    return max((str(ev["at"]) for ev in rec["events"]), default="")[:10] >= oldest


def index_row(cid: str, rec: dict[str, Any], lead: dict[str, Any] | None = None) -> dict[str, Any]:
    """A CVE that no entry holds, in the shape of the CVE records build.py puts
    into the search index."""
    return {"id": cid, "key": cid, "type": "cve", "title": _cut(name_of(rec, lead), 160), "history_only": True,
            "last_covered": max((str(ev["at"]) for ev in rec["events"]), default="")[:10]}


# === THE STATE OF A CVE ================================================

def is_due(rec: dict[str, Any]) -> bool:
    """Whether a rule admitted the CVE and its entry is not written yet."""
    return rec["state"] == "lead" and any(ev["what"] == "admitted" for ev in rec["events"][-1:])


def chip_html(rec: dict[str, Any]) -> str:
    state = rec["state"]
    return f'<span class="b tst tst--{state}">{cve_stream.STATUS_WORDS["due"] if is_due(rec) else STATE_WORDS[state]}</span>'


def short_reason(rec: dict[str, Any]) -> str:
    """Why a CVE was dropped, in one short line. Its page has the whole note."""
    by = state_of(rec.get("events") or [])[1] if rec["state"] == "dropped" else None
    if by and by["note"] and by["why"] in CELL_WORDS:
        return f"{CELL_WORDS[by['why']]}: {_cut(_note(by), CELL_CHARS)}"
    words = str(rec.get("reason") or "")
    return words[:1].upper() + words[1:]


def fact_row(rec: dict[str, Any]) -> tuple[str, str, str]:
    """The row "Triage" of a CVE page's fact strip."""
    since = f' <span class="muted tst-d">since {_e(rec["since"][:10])}</span>' if rec.get("since") else ""
    return ("Triage", _e(cve_stream.STATUS_WORDS["due"] if is_due(rec) else STATE_WORDS[rec["state"]]) + since, "ok" if rec["state"] == "entry" else "")


# === THE TIMELINE ======================================================

def _plain(text: Any) -> str:
    """A note as plain words: run records write links and code marks."""
    return re.sub(r"[`*]+", "", re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", str(text or "")))


def _cut(text: str, limit: int = NOTE_CHARS) -> str:
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0].rstrip(" ,;:.") + " ..."


def _note(ev: dict[str, Any]) -> str:
    """The note of an event. Many a run record puts its whole reason in brackets."""
    return re.sub(r"^\(([^()]*)\)\.?$", r"\1", _plain(ev.get("note")))


def _facts_line(facts: dict[str, Any] | None) -> str:
    """What the public record said then, each value with the one who says it."""
    f = facts or {}
    bits = []
    if f.get("score") is not None:
        by = str(f.get("by") or "")
        bits.append(f"CVSS {f['score']}" + (f" by {SCORER_WORDS.get(by, by)}" if by else ""))
    elif f:
        bits.append("no score yet")
    if f.get("kev"):
        bits.append(f"in CISA KEV since {f['kev']}")
    if isinstance(f.get("exploited"), list) and f["exploited"]:  # who else said so. KEV and CISA stand beside it
        bits.append(f"exploited, says {cve_stream.and_list([cve_stream.SAYS_WORDS.get(str(w), str(w)) for w in f['exploited']])}")
    # CISA's own terms, so that nobody reads "none" as a statement of this site.
    cisa = [f"{label} {f[k]}" for k, label in (("cisa", "exploitation"), ("auto", "automatable"), ("impact", "impact")) if f.get(k)]
    if cisa:
        bits.append(f"CISA's assessment: {', '.join(cisa)}")
    elif f:
        bits.append("not yet assessed by CISA")
    return "".join(f"<span>{_e(b)}</span>" for b in bits)


def _why(ev: dict[str, Any]) -> str:
    """Reason and note of an event as one sentence."""
    why, note = str(ev.get("why") or ""), _cut(_note(ev))
    words = ("" if ev["what"] in ("updated", "corrected", "published", "added") and not why else
             "" if ev["what"] == "exploited" and note else  # its note names the source and the day
             WHY_WORDS.get(why) or rule_words(why))
    if words and ev.get("rule"):
        words += f", rule {ev['rule']}"
    words = words[:1].upper() + words[1:]
    return ": ".join(x for x in (words, note) if x)


def _row(ev: dict[str, Any], *, prefix: str, site_url: str, run_url: Callable[[str], str]) -> str:
    what, run = ev["what"], str(ev.get("run") or "")
    text = _e(_why(ev))
    if what == "covered":
        note = _e(_why(dict(ev, why="")))
        text = f'<a href="{_e(prefix + str(ev["url"]).removeprefix(site_url))}">The published entry stands</a>' + (f": {note}" if note else "")
    elif ev.get("url") and what in ("published", "added", "dropped"):
        # A drop with an entry is a CVE its lead's entry does not name: the reason alone says all of the note.
        text = _e(_why(dict(ev, note=""))) if what == "dropped" else text
        text = f'<a href="{_e(prefix + str(ev["url"]).removeprefix(site_url))}">{text}</a>'
    facts = _facts_line(ev.get("facts")) if what in ("dropped", "returned", "admitted") else ""
    if facts:
        text += f'<span class="fx-line"><span>The record then</span>{facts}</span>'
    if run.endswith("-watch"):
        where = '<span class="muted">between fires</span>'
    else:
        path = run_url(run) if run else ""
        where = f'<a href="{_e(prefix + path)}" aria-label="run {_e(run)}">run</a>' if path else ""
    label = WHAT_WORDS.get(what, what.replace("-", " ").capitalize())
    return (f'<li class="tl tl--{_e(what)}"><time datetime="{_e(ev["at"])}">{_e(ev["at"][:10])}</time>'
            f'<b>{_e(label)}</b><div>{text}</div><span class="tl-w">{where}</span></li>')


def render_block(rec: dict[str, Any], *, prefix: str, site_url: str, run_url: Callable[[str], str]) -> str:
    """The section "Triage history" of a CVE page, newest first. `run_url`
    gives a run's page or "". A CVE can have fifty changes of its entries, which
    would hide the decisions: the newest stand here, and each that says exploited."""
    rows, changes = [], 0
    for ev in reversed(rec["events"]):
        if ev["what"] in ("updated", "corrected") and ev["why"] != reader_view.CHANGE_LABEL["exploited"]:
            changes += 1
            if changes > CHANGES_OPEN:
                continue
        rows.append(_row(ev, prefix=prefix, site_url=site_url, run_url=run_url))
    more = cve_stream.plural(changes - CHANGES_OPEN, "earlier change") if changes > CHANGES_OPEN else ""
    n = f' <span class="esec-n">{len(rows)}</span>' if len(rows) > 1 else ""
    head = f'<section class="esec" id="triage-history"><h2 class="esec-h">Triage history{n}</h2>'
    if not rows:
        return head + '<p class="muted">No triage decision of its own is on record. The CVE is on file because an entry names it.</p></section>'
    first, rest = (rows, []) if len(rows) - ROWS_OPEN < 3 else (rows[:ROWS_OPEN], rows[ROWS_OPEN:])
    stored = any(ev["what"] in STORED for ev in rec["events"])
    # Rows about reports that were left out can stand on top. The state goes before them.
    now = f'<p class="tst-now">{chip_html(rec)} since {_e(rec["since"][:10])}</p>' if rec["state"] == "entry" and rec.get("since") else ""
    return (head + now + f'<ol class="tls">{"".join(first)}</ol>'
            + (f'<details class="fold"><summary>{len(rest)} earlier</summary><ol class="tls">{"".join(rest)}</ol></details>' if rest else "")
            + (f'<p class="st-why">{more} of its entries: <a href="#findings">findings</a></p>' if more else "")
            + ('<p class="st-why">Leads are computed from public records. Agents decide what is dropped and what is published. '
               "A drop is a decision about publishing, not an all-clear.</p>" if stored else "") + "</section>")


def name_of(rec: dict[str, Any], lead: dict[str, Any] | None = None) -> str:
    """The product or subject of a CVE that no entry holds: its newest event
    with a name, else the lead of the stream."""
    name = next((ev["name"] for ev in reversed(rec["events"]) if ev.get("name")), None)
    return _plain(name) if name else cve_stream.lead_name(lead) if lead else ""


def _known(rec: dict[str, Any]) -> dict[str, Any]:
    """What the public record said last, {} when no event kept it."""
    return next((ev["facts"] for ev in reversed(rec["events"]) if ev.get("facts")), {})


def kev_block(state: Any) -> dict[str, Any]:
    """The KEV listings of the CVEs on file, from state/cve_stream.json
    (tools/vuln.py writes them). `read_at` is None when nobody has looked."""
    kev = state.get("kev") if isinstance(state, dict) else None
    listed = kev.get("listed") if isinstance(kev, dict) else None
    if not isinstance(listed, dict):
        return {"read_at": None, "listed": {}}
    return {"read_at": str(kev.get("read_at") or "") or None,
            "listed": {c: d for c, d in listed.items() if _CVE.fullmatch(c) and re.fullmatch(r"\d{4}-\d\d-\d\d", str(d))}}


def exploited(cid: str, rec: dict[str, Any] | None, *, kev: dict[str, Any], stated: dict[str, Any] | None = None,
              row: dict[str, Any] | None = None) -> tuple[str, str]:
    """The one answer to "Exploited" on the page of a CVE, as HTML and class.
    `stated` is what the entries with the CVE in their cves[] say
    (build.cve_facts), None when no entry has it. `row` is the CVE's row
    (state/cves/). A silent record is never a "no": it says who has not said
    anything."""
    events = (rec or {}).get("events") or []
    known = next((ev for ev in reversed(events) if ev.get("facts")), None)
    f = known["facts"] if known else {}
    day, read = kev["listed"].get(cid), kev["read_at"]
    if not day and f.get("kev"):
        day, read = str(f["kev"]), known["at"]
    if day:
        of = f"computed from the catalogue, read {_e(str(read)[:10])}" if read else "computed from the catalogue"
        return f'Yes, CISA KEV since {_e(day)} <span class="muted tst-of">{of}</span>', "bad"
    if stated and (stated.get("kev") or stated.get("exploited")):
        return "Yes, CISA KEV" if stated.get("kev") else "Yes", "bad"
    said = [str(w) for w in ((row or {}).get("exploited") or {}).get("by") or []] or (["cisa"] if f.get("cisa") == "active" else []) + [str(w) for w in f.get("exploited") or []]
    if said:
        return f"Yes, says {_e(cve_stream.and_list([cve_stream.SAYS_WORDS.get(w, w) for w in said]))}", "bad"
    told = next((ev for ev in reversed(events) if ev["what"] == "exploited" or ev["why"] == "exploited"), None)
    if told:
        return f"Yes, on file since {_e(told['at'][:10])}", "bad"
    if stated is not None:
        return "None confirmed by the entry's sources", ""
    poc = f", CISA knew a public exploit on {_e(known['at'][:10])}" if f.get("cisa") == "poc" else ""
    return f'<a href="{KEV_URL}" target="_blank" rel="noopener noreferrer">Not assessed here</a>{poc}', ""


def render_page_body(cid: str, rec: dict[str, Any], *, prefix: str, site_url: str, run_url: Callable[[str], str],
                     lead: dict[str, Any] | None = None, kev: dict[str, Any] | None = None, row: dict[str, Any] | None = None) -> str:
    """The whole body of the page of a CVE that has a history and no entry. It
    leaves out every block that would be empty, because there are thousands.
    `row` is the CVE's row (state/cves/), None for one from before the rows."""
    row = row or {}
    known = _known(rec)
    name = name_of(rec, lead) or (cve_stream.lead_name(row) if row.get("product") else "")
    title = next((str(c.get("title") or "") for c in (lead or {}).get("cves") or [] if c.get("id") == cid), "") or str(row.get("title") or "")
    said, bad = exploited(cid, rec, kev=kev or kev_block(None), row=row)
    facts = [fact_row(rec), ("Exploited", said, bad)]
    if row.get("score"):
        n, _, whose = cve_stream.score_words(row["score"], cid).partition(" ")
        facts.append(("CVSS", f'{_e(n)} <span class="muted">{_e(whose)}</span>', ""))
    elif known.get("score") is not None:
        by = str(known.get("by") or "")
        facts.append(("CVSS", _e(str(known["score"])) + (f' <span class="muted">by {_e(SCORER_WORDS.get(by, by))}</span>' if by else ""), ""))
    if row.get("poc"):
        facts.append(("Public exploit", _e("Named by " + cve_stream.and_list([cve_stream.POC_WORDS.get(w, w) for w in row["poc"]])), ""))
    if row.get("no_action"):
        facts.append(("Customer action", "None required, says Microsoft", ""))
    strip = "".join(f'<div class="{("fs fs--" + cls) if cls else "fs"}"><dt>{label}</dt><dd>{value}</dd></div>' for label, value, cls in facts)
    close = {"dropped": "No entry covers this CVE. A new fact, such as exploitation, brings it back as a lead.",
             "lead": "No entry covers this CVE yet. A fire researches it next."}.get(rec["state"], "")
    if is_due(rec):
        close = "No entry covers this CVE yet. A rule admitted it, so one will be published."
    refs = " · ".join(f'<a href="{_e(u)}" target="_blank" rel="noopener noreferrer">{label}</a>' for label, u in cve_stream.records_of(cid, row))
    return (f'<div class="ent-head"><h1>{cid}</h1></div>\n'
            + (f'<p class="subtitle">{_e(_cut(name, 160))}' + (f": <q>{_e(_cut(title, 200))}</q>" if title else "") + "</p>\n" if name else "")
            + f'<dl class="fstrip">{strip}</dl>\n'
            + render_block(rec, prefix=prefix, site_url=site_url, run_url=run_url)
            + f'\n<p class="muted">{close} Elsewhere: {refs}</p>')


# === LEADS ON THE LANDING PAGE =========================================

def landing(stream: dict[str, Any]) -> dict[str, Any]:
    """The open leads of data/cve-stream.json, exploited first, then those that
    came back, then by score and age."""
    def key(x: dict[str, Any]) -> tuple:
        top = max((float((c.get("cvss") or {}).get("score") or 0) for c in x["cves"]), default=0.0)
        return (not any(c.get("exploited") for c in x["cves"]), not x.get("returned"), -top, str(x.get("run_id") or ""), str(x.get("id")))
    leads = sorted((x for x in stream["leads"] if x["outcome"]["open"]), key=key)
    shown = {c["id"] for x in leads for c in x["cves"]}
    reads = stream.get("reads") or []
    last = max(reads, key=lambda r: str(r.get("at") or ""), default=None)
    mine = [x for x in stream["leads"] if last and x.get("run_id") == last.get("by")]
    return {"open": len(leads), "leads": leads[:LANDING_ROWS], "status": stream["status"], "last_read": stream["last_read"], "read": last,
            "waiting": len({str(i) for i in stream["carried_over"].get("ids") or []} - shown),
            "reviewed": sum(x["outcome"]["reviewed"] for x in mine), "decided": len(mine)}


def _last_read(d: dict[str, Any]) -> str:
    """One sentence about the last read, for a day without an open lead."""
    if d["status"] == "not-read":
        return "No fire has read the public CVE records yet."
    if d["status"] == "unreadable":
        return "The state file of the vulnerability stream could not be read by this build."
    at, r = _e(_stamp(d["last_read"])), d["read"]
    if d["status"] != "ok":
        return f"A source of the vulnerability stream could not be read at the last try, so leads can be missing. The last good read was at {at}." if at \
            else "A source of the vulnerability stream could not be read, so leads can be missing."
    head = f"The last read at {at} took " + cve_stream.plural(int(r["read"]), "changed record") if r and r.get("read") is not None \
        else f"The last read was at {at}"
    if not r:
        return f"{head}. No lead is open."  # a state file from before the reads were kept
    n = int(r.get("leads") or 0)
    if not n:
        return f"{head} and raised no lead."
    done = f"{d['reviewed']} with a published entry" if d["reviewed"] else ""
    return f"{head} and raised {cve_stream.plural(n, 'lead')}, now decided{f' ({done})' if done else ''}."


def render_landing(d: dict[str, Any], *, prefix: str, site_url: str) -> str:
    """The block "Leads, not reviewed" below the feed."""
    def href(url: Any) -> str:
        return prefix + str(url or "").removeprefix(site_url)

    every = f'<a href="{prefix}vulnerabilities/?status=lead">All leads</a>'
    count = f' <span class="tier-n">{d["open"]} open</span>' if d["leads"] else ""
    head = f'<section class="tier--run leads" id="leads" data-panel="findings"><h2 class="tier-h">Leads, not reviewed{count}</h2>'
    if not d["leads"]:
        wait = f' {cve_stream.plural(d["waiting"], "CVE")} of earlier leads {"waits" if d["waiting"] == 1 else "wait"} for the next fire.' if d["waiting"] else ""
        return f'{head}<p class="leads-l">{_last_read(d)}{wait} {every}</p></section>'
    rows = "".join(cve_stream.short_row(x, href) for x in d["leads"])
    rest = d["open"] - len(d["leads"])
    more = [f"{rest} more open"] if rest else []
    if d["waiting"]:
        more.append(f"{cve_stream.plural(d['waiting'], 'CVE')} waiting without a row")
    warn = f" {_last_read(d)}" if d["status"] != "ok" else ""
    return (f'{head}<p class="leads-l">Computed from public records. A fire researches each one before anything is published.{warn}</p>{rows}'
            f'<p class="leads-l">{_e(", ".join(more)) + ". " if more else ""}{every}</p></section>')

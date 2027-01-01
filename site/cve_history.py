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
  decision_html, render_block, render_page_body
                       what was decided about a CVE, on its page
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

import components
import content_model
import cve_stream
import reader_view
from cve_stream import DROP_WORDS, SCORER_WORDS, _e, plain, rule_words

CHANGES_OPEN = 3       # updates and corrections of entries in a timeline. The entries show them all
LANDING_ROWS = 5       # open leads on the landing page
INDEX_DAYS = 365       # a CVE with a history alone leaves the search index after this, never the data files
NOTE_CHARS = 420       # of a note on the page. data/cve-history.json keeps all of it
KEV_URL = "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"

# The first that holds, the order `vuln.py history <CVE>` uses too.
STATE_WORDS = {"entry": cve_stream.STATUS_WORDS["entry"], "lead": cve_stream.STATUS_WORDS["lead"], "dropped": cve_stream.STATUS_WORDS["dropped"], "named": "Named in a finding",
               "weaker": "Public status weaker"}  # the last: no finding and no decision, a source took back what it said
WHAT_WORDS = {
    "lead": "New lead", "admitted": "Admitted by a rule", "dropped": "Dropped", "returned": "Back as a lead", "exploited": "Exploited",
    "weaker": "Public status weaker",
    "published": "Published", "added": "Added to a finding",
    "updated": "Updated", "corrected": "Corrected", "covered": "New report not added",
}
WHY_WORDS = {
    "exploited": "exploited", "public-exploit": "a public exploit is known",
    "critical": "a score that a rule asks for", "score": "a score that a rule asks for", "rule": "what a rule asks for",
    "kev": "listed in CISA KEV", "cisa": "CISA says active", "euvd": "ENISA's EUVD says exploited", "msrc": "Microsoft says exploited",
    # of a `weaker` event, the words of tools/vuln_history.py
    "kev-removed": "CISA KEV no longer lists it", "cisa-not-active": "CISA's assessment no longer says that it is exploited", "no-public-exploit": "no source names a public exploit any more",
    **{k: v for k, v in DROP_WORDS.items() if k != "carried"},
}
_IN_ENTRY = re.compile(r"The entry (\S+) came from this lead")  # the note of a "not-in-entry" drop
_ORDER = {"lead": 0, "returned": 0, "admitted": 0, "exploited": 1, "weaker": 1, "dropped": 2, "published": 3, "added": 3, "covered": 4}  # of events of one minute
_CVE = re.compile(r"CVE-\d{4}-\d{4,}")
_ID = re.compile(r"CVE-\d{4}-\d{4,}|GHSA(?:-[0-9a-z]{4}){3}")  # GitHub's id stands for an advisory without a CVE

COMMENT = (
    "The triage history of every CVE this site knows, keyed by id under cves "
    "(a GHSA id is an advisory of GitHub without a CVE). "
    "state is the first that holds: entry (a published entry carries it in its "
    "cves[]) | lead (raised from public records, open, not reviewed) | dropped "
    "(a fire decided not to publish it, reason says why) | named (an entry only "
    "names it) | weaker (no entry holds or names it, no rule raised it and nothing "
    "was decided about it: a public source took back what it said, reason says "
    "what and since says when). since is the time of the event that set the state. came_back is "
    "the time a dropped CVE became a lead or an entry, null when it never did. "
    "events[] are oldest first. what: lead | admitted (a rule with the action entry took it, "
    "an entry follows without triage) | dropped | returned | exploited | weaker "
    "(a public source took back what it said: the catalogue of exploited flaws no "
    "longer lists the CVE, an assessment no longer says exploited, or no source "
    "names a public exploit any more. It is written for any CVE on file, decides "
    "nothing and changes the state of no CVE that has another one) "
    "(stored by the pipeline) | published | added | updated | corrected "
    "(derived from the entries, entry and url say which) | covered (a fire left "
    "a report out while the published entry in entry and url held the CVE: no drop "
    "of the CVE, it changes neither state nor came_back). why of dropped: gate | "
    "scope | no-detail | duplicate | borderline | not-in-entry (the entry of its "
    "lead does not name this CVE, entry and url say which) | rule-no-longer-met. "
    "why of weaker: kev-removed | cisa-not-active | no-public-exploit. "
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
                row = content_model.without_unseen(json.loads(line))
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


def state_of(events: list[dict[str, Any]], *, carried: bool = False, named: bool = False) -> tuple[str, dict[str, Any] | None]:
    """The state and the event that set it. `exploited` changes no state: it is
    written only where an entry says so already. `weaker` changes none either,
    and it is written for any CVE on file: a CVE with nothing else, which no
    entry names (`named`), is in a state of its own that claims no finding and
    no decision."""
    entry = next((ev for ev in events if ev["what"] in ("published", "added")), None)
    if entry:
        return "entry", entry
    last = next((ev for ev in reversed(events) if ev["what"] in ("lead", "returned", "admitted", "dropped")), None)
    if carried or last and last["what"] != "dropped":
        return "lead", last if last and last["what"] != "dropped" else None
    if last:
        return "dropped", last
    less = None if named else next((ev for ev in reversed(events) if ev["what"] == "weaker"), None)
    return ("weaker", less) if less else ("named", None)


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
        state, by = state_of(events, carried=cid in carried, named=cid in named)
        out[cid] = {"state": state, "since": by["at"] if by else None,
                    "reason": WHY_WORDS.get(by["why"], by["why"]) if by and state in ("dropped", "weaker") else None,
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


def index_row(cid: str, rec: dict[str, Any], lead: dict[str, Any] | None = None, row: dict[str, Any] | None = None) -> dict[str, Any]:
    """A CVE that no entry holds, in the shape of the CVE records build.py puts
    into the search index."""
    return {"id": cid, "key": cid, "type": "cve", "title": _cut(name_of(rec, lead, row), 160), "history_only": True,
            "last_covered": max((str(ev["at"]) for ev in rec["events"]), default="")[:10]}


# === THE STATE OF A CVE ================================================

def is_due(rec: dict[str, Any]) -> bool:
    """Whether a rule admitted the CVE and its entry is not written yet."""
    return rec["state"] == "lead" and any(ev["what"] == "admitted" for ev in rec["events"][-1:])


def short_reason(rec: dict[str, Any]) -> str:
    """Why a CVE was dropped, in one short line for a reader. Its page has the note of the agent."""
    words = str(rec.get("reason") or "")
    return words[:1].upper() + words[1:]


# === WHAT WAS DECIDED ==================================================

def _plain(text: Any) -> str:
    """A note as plain words: run records write links and code marks."""
    return re.sub(r"[`*]+", "", re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", str(text or "")))


def _cut(text: str, limit: int = NOTE_CHARS) -> str:
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0].rstrip(" ,;:.") + " ..."


def _note(ev: dict[str, Any]) -> str:
    """The note of an event. Many a run record puts its whole reason in brackets."""
    return re.sub(r"^\(([^()]*)\)\.?$", r"\1", _plain(ev.get("note")))


def _facts_line(facts: dict[str, Any] | None) -> str:
    """What the public record said then, each value with the one who says it, "" without one."""
    f = facts or {}
    bits = []
    if f.get("score") is not None:
        by = str(f.get("by") or "")
        bits.append(f"CVSS {f['score']}" + (f" by {SCORER_WORDS.get(by, by)}" if by else ""))
    elif f:
        bits.append("no score yet")
    if f.get("kev"):
        bits.append(f"in CISA KEV since {components.date_words(f['kev'])}")
    if isinstance(f.get("exploited"), list) and f["exploited"]:  # who else said so. KEV and CISA stand beside it
        bits.append(f"exploited, says {cve_stream.and_list([cve_stream.SAYS_WORDS.get(str(w), str(w)) for w in f['exploited']])}")
    # CISA's own terms, so that nobody reads "none" as a statement of this site.
    cisa = [f"{label} {f[k]}" for k, label in (("cisa", "exploitation"), ("auto", "automatable"), ("impact", "impact")) if f.get(k)]
    if cisa:
        bits.append(f"CISA's assessment: {', '.join(cisa)}")
    elif f:
        bits.append("not yet assessed by CISA")
    return f"The public record then: {', '.join(bits)}." if bits else ""


def _why(ev: dict[str, Any]) -> str:
    """Reason and note of an event as one sentence."""
    why, note = str(ev.get("why") or ""), _cut(_note(ev))
    words = ("" if ev["what"] in ("updated", "corrected", "published", "added") and not why else
             "" if ev["what"] == "exploited" and note else  # its note names the source and the day
             WHY_WORDS.get(why) or rule_words(why))
    if words and ev.get("rule"):
        words += f", {cve_stream.rule_text(ev['rule'])}"
    words = words[:1].upper() + words[1:]
    return ": ".join(x for x in (words, note) if x)


def run_words(run_id: str) -> str:
    """The time of a run as every page prints it, from its id, never the time of one of its findings."""
    m = re.match(r"(\d{4}-\d\d-\d\d)T(\d\d)(\d\d)Z", run_id)
    return components.date_words(f"{m[1]}T{m[2]}:{m[3]}:00Z", clock=True) if m else run_id


def _notes(ev: dict[str, Any], *, prefix: str, run_url: Callable[[str], str]) -> list[str]:
    """What the public record said at a decision, and the run that made it."""
    out, run = [_e(_facts_line(ev.get("facts")))] if ev["what"] in ("dropped", "returned", "admitted") else [], str(ev.get("run") or "")
    if run.endswith("-watch"):
        out.append("Found between two runs.")
    elif path := run_url(run) if run else "":
        out.append(f'<a href="{_e(prefix + path)}">Run of {_e(run_words(run))} UTC</a>.')
    return [x for x in out if x]


def _row(ev: dict[str, Any], *, prefix: str, site_url: str, run_url: Callable[[str], str]) -> str:
    """One event as a record: day, kind, reason, and below it the finding, what the record said then, and the run."""
    what = ev["what"]
    line, note = _why(ev), []
    if ev.get("url") and what in ("published", "added", "dropped", "covered"):
        # A drop with an entry is a CVE its lead's entry does not name: the reason alone says all of the note.
        name = line if what in ("published", "added") else "The published finding stands" if what == "covered" else "See the published finding"
        line = _why(dict(ev, note="")) if what == "dropped" else _why(dict(ev, why="")) if what == "covered" else ""
        note.append(f'<a href="{_e(prefix + str(ev["url"]).removeprefix(site_url))}">{_e(name)}</a>.')
    note += _notes(ev, prefix=prefix, run_url=run_url)
    return components.record(ev["at"], WHAT_WORDS.get(what, what.replace("-", " ").capitalize()), plain(line + "." if line and line[-1] not in ".!?\u2026" else line), note_html=" ".join(x for x in note if x))


def decision_html(rec: dict[str, Any]) -> str:
    """What was decided about a CVE in one or two sentences, in the words of this site."""
    day = components.time_tag(str(rec.get("since") or "")[:10])
    state, word = rec["state"], f"<b>{STATE_WORDS[rec['state']]}</b>"
    if is_due(rec):
        return f'<b>{cve_stream.STATUS_WORDS["due"]}</b> since {day}. A rule admitted it, so a finding will be published.'
    if state == "lead":
        return word + (f" since {day}" if day else "") + ". An agent researches it next."
    if state == "named":
        return word + ". Nothing was decided about the CVE itself."
    if state == "weaker":
        why = str(rec.get("reason") or "")
        return word + (f" since {day}" if day else "") + (f": {_e(why)}" if why else "") + ". No rule raised the CVE and nothing was decided about it. This is no all-clear."
    if state == "entry":
        back = f" It was dropped before and came back on {components.time_tag(str(rec['came_back'])[:10])}." if rec.get("came_back") else ""
        return f"{word} on {day}.{back}"
    last = next((ev for ev in reversed(rec["events"]) if ev["what"] == "dropped"), None)
    why = (WHY_WORDS.get(str(last.get("why") or "")) or rule_words(str(last.get("why") or ""))) if last else ""
    return f"{word} on {day}." + (f" {_e(why[:1].upper() + why[1:])}." if why else "") + " This is a decision about publishing, not an all-clear."


def render_block(rec: dict[str, Any], *, prefix: str, site_url: str, run_url: Callable[[str], str], more_html: str = "") -> str:
    """The part "What was decided" of a CVE page: the state in a sentence, and
    every event behind one line, newest first. `run_url` gives a run's page or
    "". A CVE can have fifty changes of its findings, which would hide the
    decisions: the newest stand here, and each that says exploited.
    `more_html` follows the sentence."""
    rows, changes = [], 0
    for ev in reversed(rec["events"]):
        if ev["what"] in ("updated", "corrected") and ev["why"] != reader_view.CHANGE_LABEL["exploited"]:
            changes += 1
            if changes > CHANGES_OPEN:
                continue
        rows.append(_row(ev, prefix=prefix, site_url=site_url, run_url=run_url))
    more = f'<p class="small">{cve_stream.plural(changes - CHANGES_OPEN, "earlier change")} of its <a href="#findings">findings</a> not listed.</p>' if changes > CHANGES_OPEN else ""
    body = f"<p>{decision_html(rec)}</p>{more_html}"
    if len(rec["events"]) == 1 and rec["events"][0]["what"] in ("dropped", "lead", "published"):  # the sentence says it already
        only = rec["events"][0]
        body += f'<p class="small muted">{" ".join(_notes(only, prefix=prefix, run_url=run_url))}</p>'
        if only["what"] == "dropped" and _note(only) and not only.get("url"):  # with an entry the reason says all of it
            body += components.closed_block("Note of the agent that decided, in its own words", components.quotes([([_e(_cut(_note(only)))], "Written for the pipeline, not reviewed by a person.")]))
    elif rows:
        whose = '<p class="small">What stands behind a colon is the note of the agent that decided, in its own words.</p>' if any(_note(ev) for ev in rec["events"]) else ""
        body += components.closed_block(f"History, {cve_stream.plural(len(rows), 'event')}", whose + "".join(rows) + more)
    return components.section("What was decided", body, id="triage-history")


def subject_name(words: str, products: dict[str, Any]) -> str:
    """The product in the words that a run wrote in front of a CVE id, which
    can also hold who was attacked or who reported it: "Bangladesh GeoServer"
    is GeoServer. Words that end with a product of the registry lose what
    stands before it, except in "a plugin for Joomla", which is no Joomla. A
    product nobody knows keeps its words. `products` is
    `content_model.product_alias_index`. tools/vuln_history.py stores names by it."""
    text = re.sub(r"(?:\s+|^)(?:(?:KEV )?ransomware flag|on|it)$", "", " ".join(str(words or "").split()))
    parts = text.split(" ")
    fold = content_model._fold_product_label
    if fold(text) in products or re.search(r" (?:for|and) ", text):
        return text
    return next((" ".join(parts[i:]) for i in range(1, len(parts)) if fold(" ".join(parts[i:])) in products), text)


# Names of the products in the registry, filled by build.py (`content_model.product_alias_index`).
PRODUCTS: dict[str, Any] = {}


def name_of(rec: dict[str, Any], lead: dict[str, Any] | None = None, row: dict[str, Any] | None = None) -> str:
    """The product of a CVE that no entry holds: as its public record names it
    (`row`, else the lead of the stream), else as its newest event does."""
    for record in (row, lead):
        if record and record.get("product"):
            return cve_stream.lead_name(record)
    name = next((ev["name"] for ev in reversed(rec["events"]) if ev.get("name")), None)
    return subject_name(_plain(name), PRODUCTS) if name else cve_stream.lead_name(lead) if lead else ""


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
        of = f' <span class="muted">(catalogue read {components.time_tag(str(read)[:10])})</span>' if read else ""
        return f"Yes, in CISA KEV since {components.time_tag(day)}{of}", "crit"
    if stated and (stated.get("kev") or stated.get("exploited")):
        return "Yes, in CISA KEV" if stated.get("kev") else "Yes", "crit"
    said = [str(w) for w in ((row or {}).get("exploited") or {}).get("by") or []] or (["cisa"] if f.get("cisa") == "active" else []) + [str(w) for w in f.get("exploited") or []]
    if said:
        return f"Yes, says {_e(cve_stream.and_list([cve_stream.SAYS_WORDS.get(w, w) for w in said]))}", "crit"
    told = next((ev for ev in reversed(events) if ev["what"] == "exploited" or ev["why"] == "exploited"), None)
    if told:
        return f"Yes, on file since {components.time_tag(told['at'][:10])}", "crit"
    if stated is not None:
        return "No report in our findings", ""
    poc = f" CISA knew a public exploit on {components.time_tag(known['at'][:10])}." if f.get("cisa") == "poc" else ""
    return f'No report on file. <a href="{KEV_URL}" target="_blank" rel="noopener noreferrer">Check CISA KEV</a>.{poc}', ""


def record_html(cid: str, row: dict[str, Any]) -> str:
    """The public records of a CVE: who says what of it, and the links."""
    links = ", ".join(f'<a href="{_e(u)}" target="_blank" rel="noopener noreferrer">{label}</a>' for label, u in cve_stream.records_of(cid, row))
    said = cve_stream.record_line(dict(row, id=cid, ref=""))
    return f"{said} {links}".strip()


def render_page_body(cid: str, rec: dict[str, Any], *, prefix: str, site_url: str, run_url: Callable[[str], str],
                     lead: dict[str, Any] | None = None, kev: dict[str, Any] | None = None, row: dict[str, Any] | None = None,
                     named: list[tuple[str, str]] = ()) -> str:
    """The whole body of the page of a CVE that has a history and no finding
    of its own. `row` is the CVE's row (state/cves/), None for one from before
    the rows. `named` are findings that name it in passing: (address, title)."""
    row = row or {}
    known = _known(rec)
    name = name_of(rec, lead, row)
    title = next((str(c.get("title") or "") for c in (lead or {}).get("cves") or [] if c.get("id") == cid), "") or str(row.get("title") or "")
    said, bad = exploited(cid, rec, kev=kev or kev_block(None), row=row)
    facts = [("Exploited", said, bad)]
    if row.get("score"):
        n, _, whose = cve_stream.score_words(row["score"], cid).partition(" ")
        facts.append(("CVSS", f'{_e(n)} <span class="muted">{_e(whose)}</span>', ""))
    elif known.get("score") is not None:
        by = str(known.get("by") or "")
        facts.append(("CVSS", _e(str(known["score"])) + (f' <span class="muted">by {_e(SCORER_WORDS.get(by, by))}</span>' if by else ""), ""))
    if row.get("poc"):
        facts.append(("Public exploit", _e("Named by " + cve_stream.and_list([cve_stream.POC_WORDS.get(w, w) for w in row["poc"]])), ""))
    if row.get("no_action"):
        facts.append(("Fix", "No action for customers, says Microsoft", ""))
    state = cve_stream.STATUS_WORDS["due"] if is_due(rec) else STATE_WORDS[rec["state"]]
    seen = "".join(f'<li><a href="{_e(u)}">{_e(t)}</a></li>' for u, t in named)
    return (components.finding_head(plain(f"{cid} {_cut(name, 160)}".strip()), margin=[state, components.time_tag(str(rec.get("since") or "")[:10])])
            + components.section("Facts", (f"<p>{_e(_cut(title, 200))}</p>" if title else "") + components.facts_block(facts))
            + render_block(rec, prefix=prefix, site_url=site_url, run_url=run_url)
            + (components.section("Named in", f'<ul class="names">{seen}</ul>') if seen else "")
            + components.section("Public record", f"<p>{record_html(cid, row)}</p>"))


# === LEADS ON THE LANDING PAGE =========================================

def landing(stream: dict[str, Any]) -> dict[str, Any]:
    """The open leads (`cve_stream.build`), exploited first, then those that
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
    """One sentence about the last read: whether leads can be missing."""
    if d["status"] == "not-read":
        return "No run has read the public CVE records yet."
    if d["status"] == "unreadable":
        return "This list could not be read, so leads can be missing."
    at = components.time_tag(d["last_read"], year=False, clock=True)
    if d["status"] != "ok":
        return "A source of this list could not be read at the last try, so leads can be missing." + (f" The last good read was {at} UTC." if at else "")
    return f"The public CVE records were last read {at} UTC."


def render_landing(d: dict[str, Any], *, prefix: str, site_url: str) -> str:
    """The part "Leads, not reviewed" below the findings of the live page: a
    CVE that a rule picked, before an agent has looked at it."""
    def href(url: Any) -> str:
        return prefix + str(url or "").removeprefix(site_url)

    every = f'<a href="{prefix}vulnerabilities/?status=lead">All leads</a>'
    if not d["leads"]:
        wait = f' {cve_stream.plural(d["waiting"], "CVE")} of earlier leads {"waits" if d["waiting"] == 1 else "wait"} for the next run.' if d["waiting"] else ""
        return components.section("Leads", f'<p class="muted">No open lead. {_last_read(d)}{wait} {every}</p>', id="leads")
    rows = "".join(cve_stream.short_row(x, href) for x in d["leads"])
    rest = d["open"] - len(d["leads"])
    more = [f"{rest} more open"] if rest else []
    if d["waiting"]:
        more.append(f"{cve_stream.plural(d['waiting'], 'CVE')} waiting for a public record")
    warn = f" {_last_read(d)}" if d["status"] != "ok" else ""
    return components.section("Leads", f'<p class="muted">New CVEs that a rule picked from public records. An agent researches each one before it becomes a finding.{warn}</p>'
                              f'<div>{rows}</div><p class="muted">{_e(", ".join(more)) + ". " if more else ""}{every}</p>',
                              id="leads", note="Not reviewed", count=f'{d["open"]} open')

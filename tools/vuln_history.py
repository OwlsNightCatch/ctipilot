#!/usr/bin/env python3
"""The triage history of a CVE: which fire raised it, dropped it and why, and what brought it back.

    state/cve_history.jsonl        one CVE a line, its events oldest first. The key of an event is `run` and `what`
    state/vuln/cve_history.jsonl   the same for leads of the profile's products, only in an organization's own instance

    lead        a rule raised it for the first time                       exploited, public-exploit, critical, rule
    dropped     a fire decided not to publish it                          gate, scope, no-detail, duplicate, borderline, not-in-entry, rule-no-longer-met
    returned    a dropped CVE met a new fact, and a rule raises it         exploited, public-exploit, critical
    admitted    an `entry` rule took it, so an entry follows without triage   exploited, score, rule
    exploited   an entry covers it already, and now somebody exploits it  kev, cisa
    weaker      a source took back what it said, so the row says less       kev-removed, cisa-not-active, no-public-exploit

The last word is `why`, the reason from the facts: `critical` and `score` say that a rule asked for a score, `rule` that none
of the other words fits. `rule` beside it is the name of the rule in config/vulnerability-rules.yaml. Events from before
the rules had names have no such key.

`settle()` writes what one fire did, from its stream file, its run record and the entries. Called twice it
changes nothing. The events of another run are never touched. What an entry says itself (published, updated,
corrected) is stored nowhere: site/cve_history.py derives it, and `timeline()` here uses that same code.
A drop is a decision about publishing and not about risk. `weaker` decides nothing either: it is written for any CVE with a
row, so a line can hold that event alone. Commands: tools/vuln.py. Guide: docs/vulnerability-layer.md.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "site")]
import vuln_engine as ve  # noqa: E402
import vuln_sources as vs  # noqa: E402
from merge_state import id_order  # noqa: E402

PUBLIC, ESTATE = "state/cve_history.jsonl", "state/vuln/cve_history.jsonl"
DECIDES = ("lead", "returned", "admitted", "dropped")  # `exploited` and `weaker` change no state
ORDER = {"lead": 0, "returned": 0, "admitted": 0, "exploited": 1, "weaker": 1, "dropped": 2}
WEAKER = ("kev-removed", "cisa-not-active", "no-public-exploit")  # the strongest first: one event names one reason, its note the others
NOTE, SHOWN = 400, 5        # characters of a note, earlier events on a lead that came back
LATE_DAYS = 7               # a listing can reach the KEV catalogue some days after its own date
DROP = re.compile(r"\bborderline-drop:\s*")
GHSA = re.compile(r"GHSA(?:-[0-9a-z]{4}){3}")  # an advisory of GitHub without a CVE id
RUN = re.compile(r"\d{4}-\d{2}-\d{2}T\d{4}Z-intel")


class Damaged(RuntimeError):
    """A history or state file that cannot be read. It is kept as it is."""


def minute(text: str) -> str:
    return str(text)[:16] + "Z"


def run_minute(run_id: str) -> str:
    """"2026-12-26T0355Z-intel" as "2026-12-26T03:55Z"."""
    return f"{run_id[:13]}:{run_id[13:15]}Z"


# --- the file ----------------------------------------------------------------

def load(path: Path) -> dict[str, list[dict]]:
    """{CVE id: [events]}. A line that cannot be read stops the caller, or the next write would lose it."""
    out: dict[str, list[dict]] = {}
    try:
        lines = path.read_text(encoding="utf-8").split("\n") if path.exists() else []
        for n, text in enumerate(lines, 1):
            if text.strip():
                row = json.loads(text)
                if not (vs.CVE_ID.fullmatch(row["id"]) or GHSA.fullmatch(row["id"])) or not all(isinstance(e, dict) and e["at"] and e["run"] and e["what"] in ORDER for e in row["events"]):
                    raise ValueError(f"line {n} has another shape")
                out.setdefault(row["id"], []).extend(row["events"])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise Damaged(f"{path.name} cannot be read ({exc}). It is kept as it is. Restore it from git, or after a merge: python3 tools/merge_state.py resolve") from None
    return {c: in_order(events) for c, events in out.items()}


def in_order(events: list[dict]) -> list[dict]:
    return sorted(events, key=lambda e: (e["at"], ORDER[e["what"]], e["run"]))


_number = id_order  # by year and number, the advisories without a CVE id last


def text_of(history: dict[str, list[dict]]) -> str:
    return "".join(json.dumps({"id": c, "events": history[c]}, ensure_ascii=False, separators=(",", ":")) + "\n" for c in sorted(history, key=_number) if history[c])


def write(path: Path, history: dict[str, list[dict]]) -> bool:
    """Whether the file changed."""
    text = text_of({c: vs.safe(events, NOTE) for c, events in history.items()})
    if (path.read_text(encoding="utf-8") if path.exists() else "") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)
    return True


def decided(events) -> list[dict]:
    """The events without `weaker`. A CVE that has only that kind was never raised or dropped: whoever asks "does the history
    know this flaw" asks for these."""
    return [e for e in events or () if e["what"] != "weaker"]


def last(events: list[dict]) -> dict | None:
    """The event that sets the state."""
    return next((e for e in reversed(events) if e["what"] in DECIDES), None)


def dropped(history: dict[str, list[dict]], held) -> dict[str, dict]:
    """{CVE id: its last drop} of every CVE that was dropped last and that no entry holds."""
    return {c: e for c, events in history.items() if c not in held and (e := last(events)) and e["what"] == "dropped"}


# --- facts, and what brings a CVE back ---------------------------------------

def facts(rec: dict, listed: str = "", scored: bool = False, by=()) -> dict:
    """What the public record said at that moment. `scored`: a rule that asks for a score raised it. `by`: who said exploited.
    Only a word that `cisa` and `kev` do not hold gets a key of its own."""
    score, ssvc = ve.score(rec) or {}, rec.get("ssvc") or {}
    return {"score": score.get("score"), "by": score.get("by"), "cisa": ssvc.get("exploitation") or None, "auto": ssvc.get("automatable") or None,
            "impact": ssvc.get("impact") or None, "kev": listed or rec.get("kev") or None, "scored": bool(scored),
            **({"exploited": more} if (more := [w for w in by if w not in ("kev", "cisa")]) else {})}


def news(was: dict, listed: str, active: str, public: bool, severe: bool) -> str:
    """Why a dropped CVE comes back, or "". `was` is its drop, `active` the day since when somebody says exploited.
    A drop without facts was written from an old run record: there only an exploitation that is not older counts. `severe`: a
    rule that asks for a score raises the flaw now and did not with the score at the drop (`vuln_rules.Judge.new_score`)."""
    had, day = was.get("facts"), was["at"][:10]
    if had is None:
        return "exploited" if active and active[:10] >= day else ""
    knew = bool(had.get("kev") or had.get("exploited")) or had.get("cisa") == "active"
    if knew:
        return ""
    if active and (not listed or listed >= (datetime.fromisoformat(day) - timedelta(days=LATE_DAYS)).strftime("%Y-%m-%d")):
        return "exploited"
    if active:
        return ""  # listed long before the drop: the fire knew, its facts did not
    return "public-exploit" if public and had.get("cisa") != "poc" else "critical" if severe else ""


def earlier(events: list[dict]) -> list[dict]:
    """For a lead that came back: the last drop first, then what was before it."""
    at = max((i for i, e in enumerate(events) if e["what"] == "dropped"), default=-1)
    return list(reversed(events[:at + 1]))[:SHOWN]


# --- what a run record says --------------------------------------------------

def _plain(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\(\S+?\)(?=[\s).,;:]|$)", r"\1", text)
    return " ".join(re.sub(r"[`*]+", "", text).split())


def _word(text: str) -> str:
    """The last part of a list, as a name. "" when there is none."""
    text = re.sub(r"^(?:and|plus|the|an?|S\d+(?:[-.]\d+)?)\s+", "", re.split(r"[,;:]\s", text + " ")[-1].strip(" ,;:/(+&"))
    text = re.sub(r"(?:\s+|^)(?:CVEs?|and|with|as|in|for|of)$", "", text.strip(" ,;:/(+&)"))
    text = text.rpartition(") and ")[2] if text.count(")") > text.count("(") else text
    if len(text) < 3 or not re.search(r"[A-Za-z]{2}", text) or re.match(r"[\d.]+ [a-z]+\b", text) or text[0].islower() and text.count(" ") > 1:
        return ""  # a version, a count ("51 more"), or words of a sentence
    return text if len(text) <= 90 else text[:90].rsplit(" ", 1)[0]


def _names(subject: str) -> dict[str, str]:
    """{CVE id: what the line calls the product}: the words right before the id, or before the bracket it stands
    in. An id without words of its own belongs to the name before it."""
    out: dict[str, str] = {}
    name, at, ids = "", 0, list(vs.CVE_ID.finditer(subject))
    for m in ids:
        gap = subject[at:m.start()]
        while (flat := re.sub(r"\([^()]*\)", "", gap)) != gap:
            gap = flat
        outer, bracket, inner = gap.rpartition("(")
        name = _word(inner) or (_word(outer) if bracket else "") or name
        out.setdefault(m[0], name)
        at = m.end()
    if ids and not out[ids[0][0]]:  # the line starts with the id: the words after it
        first = _word(re.split(r"[,;(]|CVE-", subject[ids[0].end():])[0])
        out = {c: n or first for c, n in out.items()}
    return out


def _outside(text: str) -> str:
    """The text with everything inside brackets blanked, at the same length. A bracket nobody closed hides nothing."""
    out, at = list(text), []
    for i, ch in enumerate(text):
        if ch == "(":
            at.append(i)
        elif ch == ")" and at:
            start = at.pop()
            out[start:i + 1] = "\0" * (i + 1 - start)
    return "".join(out)


ID = r"CVE-\d{4}-\d{4,}"
MORE = re.compile(rf"(?:\s*(?:,|/|&|\band\b|\bor\b)\s*(?:{ID}|-?\d{{4,}}))*")  # "CVE-1 and CVE-2", "CVE-1 / 8066"


def _own(part: str, start: int, end: int, alone: bool) -> str:
    """What a line without a common reason says about the one id at `start`: the bracket behind it, which ids in a row
    share. `alone`: the line names no other CVE, so the rest of its part counts as well. Never what follows another id."""
    end = MORE.match(part, end).end()
    flat = _outside(part)
    if flat[start] == "\0":  # the id stands in a bracket
        close = next((i for i in range(end, len(part)) if part[i] == ")" and part.count("(", end, i) <= part.count(")", end, i)), len(part))
        return part[end:close].strip(" ,;:") if alone or part[end:end + 1] in (";", ":") else ""
    if hit := re.match(rf"[^,;()]*?\((?!S\d+\))", part[end:]):
        if not re.search(ID, hit[0]):
            open_at = end + hit.end()
            return part[open_at:open_at + (flat[open_at:] + "x").index(next((c for c in flat[open_at:] if c != "\0"), "x"))].removesuffix(")").strip()
    return part[end:].strip(" ,;:)") if alone and start else ""


DASH = r"\s[\u2014\u2013-]\s"


def _pairs(item: str) -> list[str]:
    """"A CVE-1 — reason; B CVE-2 — reason. C CVE-3 — reason" as three lines. A new pair starts behind a full stop or a
    semicolon when a CVE or advisory id and then a dash follow in the same sentence. All outside brackets."""
    flat = _outside(item)
    first = re.search(DASH, flat)
    at = [0]
    for m in re.finditer(r"[.;]\s+(?=\S)", flat):
        head = re.match(rf"(?:(?![.;]\s).)*?{DASH}", flat[m.end():])
        if not first or m.start() < first.start() or not head:
            continue
        named = item[m.end():m.end() + head.end()]
        if re.search(r"\b[A-Z]{2,}(?:-\w+)*-20\d\d-\d", head[0]) or re.search(rf"\({ID}", named):  # an id deep in a bracket describes something else
            at.append(m.end())
    return [item[a:b].strip() for a, b in zip(at, [*at[1:], len(item)])]


def _reason(text: str, ids: set[str]) -> str:
    """The reason behind the dash, up to a sentence that goes on with a list of other products: "SAP Patch Day (16
    notes), NGINX CVE-3 (needs a login)"."""
    flat = _outside(text)
    for m in re.finditer(r"\.\s+(?=[A-Z])", flat):
        rest = re.match(r"(?:(?!\.\s).)*", flat[m.end():])[0]
        if any(c[1] not in ids for c in re.finditer(rf"({ID})(?=\s*\0)", rest)):
            return text[:m.start() + 1]
    return text


def drop_lines(record: str) -> list[dict]:
    """The `borderline-drop:` lines of a run record: {cves, names, notes, named_later}. Only the subject counts, the
    part before the first dash or colon outside brackets: a CVE that the reason names is often another product's.
    `notes` has the reason of each CVE. The reason after the dash belongs to every id of the last subject. A subject
    that a semicolon separates from it, and a line without a dash, has only what stands right behind the id."""
    out = []
    for text in record.splitlines():
        for item in (x for whole in DROP.split(text)[1:] for x in _pairs(_plain(whole))):
            cut = re.search(rf"{DASH}|:\s", _outside(item))
            subject = item[:cut.start()] if cut else item
            ends = [m.start() for m in re.finditer(r";\s", _outside(subject))]
            parts = [subject[a:b] for a, b in zip([0, *(e + 1 for e in ends)], [*ends, len(subject)])]
            ids = set(vs.CVE_ID.findall(subject))
            notes: dict[str, str] = {}
            for n, part in enumerate(parts):
                for m in vs.CVE_ID.finditer(part):
                    said = _reason(item[cut.end():], ids).rstrip(" ;,") if cut and n == len(parts) - 1 else _own(part, m.start(), m.end(), len(ids) == 1)
                    notes[m[0]] = notes.get(m[0]) or said[:NOTE]
            out.append({"cves": list(notes), "names": _names(subject), "notes": notes, "named_later": not notes and bool(vs.CVE_ID.search(item))})
    return out


def namer(out: Path):
    """What to store as the name of a flaw that no public record named to this fire. The line of the run record can say
    more than the product: "Bangladesh GeoServer" is GeoServer (`subject_name` in site/cve_history.py, which the pages use too)."""
    import content_model as cm
    import cve_history as page
    products = cm.product_alias_index(cm.load_registry(out / "entities" / "registry.yaml"))
    return lambda words: page.subject_name(words, products)


# --- the events of one run ---------------------------------------------------

def called(lead: dict) -> str:
    vendor, product = str(lead["vendor"] or ""), str(lead["product"] or "?")
    return product if not vendor or product.lower().startswith(vendor.lower()) else f"{vendor} {product}"


def weaker(was: dict | None, now: dict | None) -> list[str]:
    """The reasons of WEAKER that hold between the row on file and the row that replaces it. CISA took its listing back, CISA's
    assessment no longer says `active`, or no source names a public exploit any more. The last is no loss when somebody
    new says exploited in the same change: CISA's word then moved from "a public exploit" to "exploited"."""
    by = lambda r: set(((r or {}).get("exploited") or {}).get("by") or ())  # noqa: E731
    if not was or not now:
        return []
    lost = by(was) - by(now)
    quiet = bool(was.get("poc")) and not now.get("poc") and not by(now) - by(was)
    return [w for w, yes in zip(WEAKER, ("kev" in lost, "cisa" in lost, quiet)) if yes]


WEAKER_WORDS = {"kev-removed": "CISA KEV no longer lists it", "cisa-not-active": "CISA's assessment no longer says that it is exploited",
                "no-public-exploit": "no source names a public exploit any more"}


def _event(at: str, run: str, what: str, why: str, note: str, had: dict | None, name: str, rule: str = "") -> dict:
    return {"at": at, "run": run, "what": what, "why": why, "note": note, "facts": had, **({"name": name} if name else {}), **({"rule": rule} if rule else {})}


def why_back(why: str, cve: dict) -> str:
    """The new fact of a lead as one short sentence."""
    hit = cve.get("exploited") or {"by": [], "since": None}
    if why == "exploited" or hit["by"]:
        who = next((said for w, said in (("cisa", "CISA says active, assessed"), ("euvd", "ENISA's EUVD says exploited since"), ("msrc", "Microsoft says exploited, read")) if w in hit["by"]), "CISA says active, assessed")
        return f"CISA KEV since {hit['since']}" if "kev" in hit["by"] else f"{who} {hit['since']}" if hit["since"] else who.rpartition(" ")[0].rstrip(",")
    return "CISA knows a public exploit" if why == "public-exploit" else f"CVSS {(cve.get('cvss') or {}).get('score')}"


def stream_events(run_id: str, doc: dict, origin: str, held: dict, history: dict, now: str) -> dict[str, list[dict]]:
    """What the leads of one read did, by CVE id."""
    out, begin = {}, minute(doc["computed_at"])
    for lead in doc["leads"]:
        if lead["origin"] != origin:
            continue
        disposition, said = str(lead["disposition"] or ""), called(lead)
        for c in lead["cves"]:
            past = [e for e in history.get(c["id"], []) if e["run"] != run_id and e["at"] <= begin]
            before, had, mine = last(past), (doc.get("facts") or {}).get(c["id"]), []
            hit = c.get("exploited") or {"by": []}
            raised = "exploited" if hit["by"] else lead.get("why") or "critical" if lead["origin"] == "stream" else lead["rule"]
            if disposition.startswith("covered:"):
                by = next((w for w in ("kev", "cisa", "euvd", "msrc") if w in hit["by"]), "")
                if decided(past) and by and not any(e["what"] == "exploited" or e["why"] == "exploited" for e in past):
                    mine.append(_event(begin, run_id, "exploited", by, why_back("exploited", c), had, said))
            elif not before or before["what"] in ("dropped", "admitted"):  # admitted: the finding ended and a rule still wants a look
                back = bool(before) and bool(lead.get("returned"))
                mine.append(_event(begin, run_id, "returned" if back else "lead", lead["returned"] if back else raised, why_back(lead["returned"], c) if back else "", had, said, lead["rule"]))
            kind, _, what = disposition.partition(":")
            if kind == "dropped" and what != "carried":
                mine.append(_event(now, run_id, "dropped", what, lead.get("note") or "", had, said))
            elif kind in ("entry", "update") and c["id"] not in held:
                mine.append(_event(now, run_id, "dropped", "not-in-entry", f"The entry {what} came from this lead and does not name this CVE", had, said))
            if mine:
                out.setdefault(c["id"], []).extend(mine)
    for x in doc.get("ended") or [] if origin == "stream" else ():  # a lead that waited and that no rule raises any more
        before = last([e for e in history.get(x["cve"], []) if e["run"] != run_id and e["at"] <= begin])
        if x["cve"] not in held and (before or {}).get("what") != "dropped":
            out.setdefault(x["cve"], []).append(_event(now, run_id, "dropped", x["why"], x["note"], (doc.get("facts") or {}).get(x["cve"]), x["name"], x["rule"]))
    for due in [*(doc.get("due") or []), *(doc.get("due_carried") or [])] if origin == "stream" else ():
        for cve, mine in _due_events(run_id, doc, due, held, history, begin, now):
            out.setdefault(cve, []).extend(mine)
    for x in doc.get("weaker") or [] if origin == "stream" else ():  # whatever was decided about the flaw, and also when nothing was
        if x.get("why") in WEAKER:
            out.setdefault(x["cve"], []).append(_event(begin, run_id, "weaker", x["why"], x.get("note") or "", x.get("facts"), x.get("name") or ""))
    return out


def _due_events(run_id: str, doc: dict, due: dict, held: dict, history: dict, begin: str, now: str):
    """What an `entry` rule and the fire did with each CVE of one due finding. One that turned into a lead has the lead's events."""
    kind, _, what = str(due["disposition"] or "").partition(":")
    leads = {c["id"] for x in doc["leads"] if x["origin"] == "stream" for c in x["cves"]}
    for c in due["cves"] if kind != "mismatch" else ():
        past = [e for e in history.get(c, []) if e["run"] != run_id and e["at"] <= begin]
        said, had, mine = due["facts"].get(c) or {}, (doc.get("facts") or {}).get(c), []
        hit, before = said.get("exploited") or {"by": []}, last(past) or {}
        name, rule = said.get("name") or called(due), said.get("rule") or due["rule"]
        if kind == "covered":
            by = next((w for w in ("kev", "cisa", "euvd", "msrc") if w in hit["by"]), "")
            if decided(past) and by and not any(e["what"] == "exploited" or e["why"] == "exploited" for e in past):
                mine.append(_event(begin, run_id, "exploited", by, why_back("exploited", {"exploited": hit}), had, name))
        elif before.get("what") != "admitted" or hit["by"] and before["why"] != "exploited":
            mine.append(_event(begin, run_id, "admitted", "exploited" if hit["by"] else "score" if (had or {}).get("scored") else "rule", "", had, name, rule))
        if kind == "rule-no-longer-met":
            if c not in leads:
                mine.append(_event(now, run_id, "dropped", kind, due.get("note") or "", had, name, rule))
        elif kind in ("scope", "withdrawn"):
            mine.append(_event(now, run_id, "dropped", "scope" if kind == "scope" else "no-detail", due.get("note") or "", had, name))
        elif kind in ("entry", "update") and c not in held:
            mine.append(_event(now, run_id, "dropped", "not-in-entry", f"The entry {what} came from this lead and does not name this CVE", had, name))
        if mine:
            yield c, mine


def settle(history: dict[str, list[dict]], run_id: str, new: dict[str, list[dict]], borderline: bool) -> int:
    """Puts the events of one run into `history` and returns how many are new or changed. `borderline`
    says which half of the run's events `new` holds: the other half stays. An event that was there keeps its time."""
    count = 0
    for cve in sorted({*new, *(c for c, events in history.items() if any(e["run"] == run_id for e in events))}):
        events = history.get(cve, [])
        half = [e for e in events if e["run"] == run_id and (e["why"] == "borderline") == borderline]
        rest = [e for e in events if e not in half]
        had, mine = {e["what"]: e for e in half}, []
        for e in new.get(cve, []):
            if any(x["run"] == run_id and x["what"] == e["what"] for x in rest):
                continue  # one drop in one run: the reason of the stream names more than a line of the notes
            old = had.get(e["what"])
            mine.append({**e, "at": old["at"], "facts": e["facts"] or old["facts"]} if old and old["why"] == e["why"] else e)
        count += sum(e not in half for e in mine) + sum(e["what"] not in {x["what"] for x in mine} for e in half)
        if mine or rest:
            history[cve] = in_order([*rest, *mine])
        else:
            history.pop(cve, None)
    return count


def _json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    except ValueError as exc:
        raise Damaged(f"{path} cannot be read ({exc})") from None


def fire_leads(path: Path) -> dict | None:
    """work/<run-id>/cve-stream.json, None without one. A file of another shape is refused in words, not with a traceback."""
    doc = _json(path)
    if doc is None and not path.exists():
        return None
    row = lambda x, *keys: isinstance(x, dict) and all(k in x for k in keys)  # noqa: E731
    good = row(doc, "computed_at", "status", "sources", "cursor", "holes", "leads", "carried_over") and isinstance(doc["leads"], list) and isinstance(doc["computed_at"], str) \
        and all(isinstance(doc[k], dict) for k in ("sources", "cursor")) and isinstance(doc["holes"], list) and row(doc["carried_over"], "count", "ids", "since") \
        and all(isinstance(doc.get(k) or [], list) and all(row(x, "id", "cves", "facts", "rule", "disposition") and isinstance(x["cves"], list) and x["cves"] and isinstance(x["facts"], dict)
                for x in doc.get(k) or []) for k in ("due", "due_carried")) \
        and all(row(x, "id", "cves", "disposition", "origin", "rule", "carried_from") and isinstance(x["id"], str) and isinstance(x.get("store"), dict)
                and isinstance(x["cves"], list) and x["cves"] and all(row(c, "id") for c in x["cves"]) for x in doc["leads"])
    if not good:
        raise Damaged(f"{path} is not the file that `vuln.py stream` writes. Write it anew: python3 tools/vuln.py stream {path.parent.name} --again")
    return doc


def of_run(run_id: str, out: Path, held: dict, now: str, records=None, only: str = "") -> dict[str, int]:
    """Writes what one fire did. `held` maps a CVE to the entries that hold it. `records(ids)` gives
    {id: (facts, name)} for the borderline drops, whose records no lead has read. `only="stream"` leaves the notes out."""
    doc, counts = fire_leads(out / "work" / run_id / "cve-stream.json"), Counter()
    record = out / "runs" / run_id[:10] / f"{run_id}.md"
    notes = record.read_text(encoding="utf-8") if record.is_file() and only != "stream" else ""
    ended = re.search(r'^completed: "?(\d{4}-\d{2}-\d{2}T\d{2}:\d{2})', notes, re.M)
    now = ended[1] + "Z" if ended else now
    for origin, name in (("stream", PUBLIC), ("estate", ESTATE)):
        path = out / name
        history = load(path)
        if doc and (origin == "stream" or any(x["origin"] == origin for x in doc["leads"]) or path.exists()):
            counts[origin] += settle(history, run_id, stream_events(run_id, doc, origin, held, history, now), False)
        if origin == "stream" and notes:
            lines = [x for x in drop_lines(notes) if x["cves"]]
            known = {c: [e for e in history.get(c, []) if e["run"] == run_id and e["why"] == "borderline"] for x in lines for c in x["cves"]}
            ask = sorted(c for c, events in known.items() if not any(e["facts"] for e in events))
            read = records(ask) if ask and records else {}
            new: dict[str, list[dict]] = {}
            named = namer(out)
            for x in lines:
                for c in x["cves"]:
                    old = next(iter(known[c]), {})
                    had, called = read.get(c) or (old.get("facts"), old.get("name"))
                    new.setdefault(c, [_event(now, run_id, "dropped", "borderline", x["notes"][c], had, called or named(x["names"].get(c, "")))])
            counts["borderline"] += settle(history, run_id, new, True)
        write(path, history) if history or path.exists() else None
    return counts


# --- one CVE -----------------------------------------------------------------

def timeline(cve: str, out: Path, entries: list[dict]) -> str:
    """The same state and the same events as the site's page, because the site's code computes them."""
    import cve_history as page
    stored = {}
    for name in (PUBLIC, ESTATE):
        for c, events in load(out / name).items():
            stored.setdefault(c, []).extend(events if c == cve else [])
    first = next((str(r.get("first_seen") or "") for r in (_json(ROOT / "state" / "cves_seen.json") or {}).get("cves") or [] if r.get("id") == cve), "")
    named = {cve} if any(cve in f"{e.get('title')} {e.get('headline')} {e.get('body')}" for e in entries) else set()
    carried = set(((_json(out / "state" / "cve_stream.json") or {}).get("carried_over") or {}).get("ids") or []) & {cve}
    rec = page.build({c: v for c, v in stored.items() if v}, entries=[e for e in entries if any(isinstance(c, dict) and c.get("id") == cve for c in e.get("cves") or [])],
                     first_seen={cve: first} if first else {}, named=named, carried=carried, site_url="", mask=lambda t: t)["cves"].get(cve)
    if not rec:
        return f"{cve}: no entry names it and no fire raised or dropped it as a lead. That is no all-clear."
    name = next((e["name"] for e in reversed(rec["events"]) if e.get("name")), "")
    lines = [f"{cve}{'  ' + name if name else ''}: {page.STATE_WORDS[rec['state']]}" + (f" since {rec['since'][:10]}" if rec["since"] else "")
             + (f", {rec['reason']}" if rec["reason"] else "") + (f". Dropped before, back {rec['came_back'][:10]}" if rec["came_back"] else "")]
    for e in rec["events"]:
        had = e["facts"] or {}
        then = [f"CVSS {had['score']} by {had['by']}" if had.get("score") is not None else "no score", f"KEV since {had['kev']}" if had.get("kev") else "", f"CISA: {had['cisa']}" if had.get("cisa") else "not assessed by CISA"] if had else []
        why = page.WHY_WORDS.get(e["why"], e["why"]) if e["why"] else ""
        lines.append(f"  {e['at'][:16]}  {page.WHAT_WORDS.get(e['what'], e['what'])}: " + ". ".join(x for x in (why, e["note"]) if x)
                     + (f" [{', '.join(x for x in then if x)}]" if then else "") + f"  ({e['entry'] or e['run']})")
    if rec["state"] == "weaker":  # only a source that took something back: no finding names it and no rule raised it
        return "\n".join([*lines, "No rule raised it and nothing was decided about it. A weaker public status is no all-clear."])
    return "\n".join([*lines, "A drop is a decision about publishing, not about risk."])

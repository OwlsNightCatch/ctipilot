"""The records of the organization's threat model: intelligence requirements,
events and scenarios, one markdown file each under `threat-model/`.

The operator contract is `threat-model/README.md`, the data model
docs/pipeline.md § Threat model. `tools/threat_model.py` is the command line.

Two rules shape this module. An operator's record is the operator's: a tool or
an agent only ever appends to its `evidence`, `answers` and `changes`, and
`append` proves that on every write. And what a date decides (an event is
over, a request has lost its value) is computed on reading, so no reader waits
for a fire to have run.
"""
from __future__ import annotations

import re
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for _p in ("site", "tools"):
    sys.path.insert(0, str(ROOT / _p))
import cadence  # noqa: E402
import content_model as cm  # noqa: E402

DIR = ROOT / "threat-model"
FOLDERS = {"pir": "requirements", "rfi": "requirements", "event": "events", "scenario": "scenarios"}
ID_RE = {"pir": re.compile(r"PIR-\d{3}"), "rfi": re.compile(r"RFI-\d{4}-\d{3}"),
         "event": re.compile(r"EVT-\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*"), "scenario": re.compile(r"SCN-[a-z0-9]+(?:-[a-z0-9]+)*")}
PREFIX = {"PIR": "pir", "RFI": "rfi", "EVT": "event", "SCN": "scenario"}
STATUS = {"pir": ("active", "retired"), "rfi": ("open", "answered", "closed", "expired"),
          "event": ("upcoming", "running", "past", "cancelled"), "scenario": ("active", "retired")}
PRIORITIES = ("high", "medium", "low")
DOMAINS = ("S1", "S2", "S3", "S4")
OUTCOMES = ("answered", "partial", "nothing-found")
APPEND_ONLY = ("evidence", "answers", "changes")
COMMON = {"id", "type", "title", "status", "origin", "created_at", "created_by", "review_by", "priority",
          "sources", "changes"}
LEGACY = {"publish"}  # ignored, like the legacy `tlp` key: no record is withheld
FIELDS = {"pir": {"question", "elements", "domain", "every_days", "search_terms"},
          "rfi": {"requester", "question", "ltiov", "elements", "domain", "every_days", "search_terms", "answers"},
          "event": {"starts", "ends", "lead_days", "why", "hypotheses", "watch_terms", "regions", "domain", "actions", "evidence"},
          "scenario": {"actors", "actor_class", "motive", "vectors", "techniques", "tags", "product_classes", "services",
                       "suppliers", "impact", "actions", "evidence"}}
REQUIRED = {"pir": ("question",), "rfi": ("question", "ltiov"), "event": ("starts", "ends", "why"), "scenario": ("impact",)}
LISTS = ("elements", "search_terms", "answers", "hypotheses", "watch_terms", "regions", "actions", "evidence", "actors",
         "vectors", "techniques", "tags", "product_classes", "services", "suppliers", "sources", "changes")
LEAD_DAYS, MAX_ACTIONS, MAX_TERMS = 14, 3, 6
EVERY_DAYS = {"pir": 7, "rfi": 1, "event": 1}   # a question is due again after this many days
REVIEW_DAYS = {"event": 7, "scenario": 90}      # an agent record's default review: after the event's end, or from now

URL_RE = re.compile(r"https?://\S+")
IOC_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b|\b[0-9a-f]{32,}\b|\[\.\]|\bhxxps?\b", re.I)
RUN_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{4}Z-(intel|audit)$")


class Refused(Exception):
    """A write the model does not allow, with the reason."""


# ── reading ─────────────────────────────────────────────────────────────────

_COMMENT_RE = re.compile(r"""^((?:[^"'#]|"(?:[^"\\]|\\.)*"|'[^']*'|(?<=\S)['#])*?)\s+#.*$""")


def _plain(fm: str) -> str:
    """The frontmatter without comments behind a value. People write them, and
    the store's YAML reader takes none. A block of folded text keeps its `#`."""
    out, block = [], None
    for line in fm.split("\n"):
        indent = len(line) - len(line.lstrip(" "))
        if block is not None and (not line.strip() or indent > block):
            out.append(line)
            continue
        block = None
        m = _COMMENT_RE.match(line)
        line = m.group(1) if m and line.strip()[:1] != "#" else line
        if re.search(r":\s*[>|]-?$", line):
            block = indent
        out.append(line)
    return "\n".join(out)


def parse(text: str, path: Path | None = None) -> dict:
    """The record with its defaults filled in. `_text` keeps the file's own
    text, `_given` the keys it states."""
    fm, body = cm.split_frontmatter(text)
    doc = cm.parse_yaml_subset(_plain(fm))
    if not isinstance(doc, dict):
        raise ValueError("the frontmatter is no mapping")
    doc = {k: v for k, v in doc.items() if k not in LEGACY}
    rtype = doc.get("type") or PREFIX.get(str(doc.get("id") or "").split("-")[0], "")
    rec = {"status": (STATUS.get(rtype) or ("",))[0], "origin": "operator", "priority": "medium", **doc,
           "type": rtype, "body": body.strip(), "_text": text, "_given": set(doc), "_path": path}
    for key in LISTS:
        if key in COMMON | FIELDS.get(rtype, set()) and rec.get(key) is None:
            rec[key] = []
    return rec


def load(root: Path | None = None) -> tuple[list, list]:
    """(records in a fixed order, problems of files that do not parse)."""
    root = DIR if root is None else root
    records, problems = [], []
    for folder in dict.fromkeys(FOLDERS.values()):
        for path in sorted((root / folder).glob("*.md")):
            try:
                records.append(parse(path.read_text(encoding="utf-8"), path))
            except Exception as exc:  # noqa: BLE001 (one broken file never hides the others)
                problems.append(f"{folder}/{path.name}: does not parse ({type(exc).__name__}: {str(exc)[:160]})")
    return records, problems


def moment(value, end: bool = False) -> datetime | None:
    """A date or a UTC timestamp. A date means its start, or its last second."""
    text = str(value or "")
    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
            return datetime.combine(date.fromisoformat(text), time(23, 59, 59) if end else time(), timezone.utc)
    except ValueError:
        return None
    return cm.parse_ts(text)


def lead_start(rec: dict) -> datetime:
    days = rec.get("lead_days")
    return moment(rec["starts"]) - timedelta(days=LEAD_DAYS if days is None else int(days))


def state(rec: dict, now: datetime) -> str:
    """The record's status on a day. The file's own status counts where its
    owner ended the record, dates and answers decide the rest."""
    status = rec["status"]
    if rec["type"] == "event" and status != "cancelled":
        return "upcoming" if now < moment(rec["starts"]) else "running" if now <= moment(rec["ends"], end=True) else "past"
    if rec["type"] == "rfi" and status == "open":
        if any(a.get("outcome") == "answered" for a in rec["answers"]):
            return "answered"
        return "expired" if now > moment(rec["ltiov"], end=True) else "open"
    return status


def live(rec: dict, now: datetime) -> bool:
    """Collected against and shown to a fire: an open or active requirement, an
    active scenario, an event from the start of its lead window to its end."""
    if rec["type"] == "event":
        return state(rec, now) in ("upcoming", "running") and now >= lead_start(rec)
    return state(rec, now) in ("open", "active")


def readable(records: list) -> list:
    """The records without an error, for readers that must not fail on one."""
    return [r for r in records if not [p for p in problems_of(r) if not p.startswith("warning: ")]]


# ── validation ──────────────────────────────────────────────────────────────

def _words(rec: dict) -> str:
    """Every free text of a record without its URLs."""
    def walk(value):
        if isinstance(value, dict):
            return " ".join(walk(v) for v in value.values())
        if isinstance(value, (list, tuple)):
            return " ".join(walk(v) for v in value)
        return str(value) if isinstance(value, str) else ""
    return URL_RE.sub(" ", walk({k: v for k, v in rec.items() if not k.startswith("_")}))


def unknown(rec: dict) -> list[str]:
    return sorted(rec["_given"] - COMMON - FIELDS.get(rec["type"], set()))


def problems_of(rec: dict, ctx: dict | None = None, now: datetime | None = None) -> list[str]:
    """What is wrong with one record. A line that opens with "warning: " asks
    for attention and breaks nothing. `ctx` (`context()`) adds the checks
    against the store, the registry, ATT&CK and the taxonomy."""
    out: list[str] = []
    rtype, rid = rec["type"], str(rec.get("id") or "")
    if rtype not in FOLDERS:
        return [f"type {rtype!r} is none of {', '.join(FOLDERS)}"]
    if not ID_RE[rtype].fullmatch(rid):
        out.append(f"id {rid!r} does not have the form {ID_RE[rtype].pattern}")
    if rec["_path"] and (rec["_path"].stem != rid or rec["_path"].parent.name != FOLDERS[rtype]):
        out.append(f"the file must be {FOLDERS[rtype]}/{rid}.md")
    if unknown(rec):
        out.append(f"unknown field(s) {', '.join(unknown(rec))}")
    for key in ("title", "created_at", *REQUIRED[rtype]):
        if not rec.get(key):
            out.append(f"{key} is missing")
    for key, allowed in (("status", STATUS[rtype]), ("origin", ("operator", "agent")), ("priority", PRIORITIES),
                         ("domain", (None, *DOMAINS))):
        if key in rec and rec[key] not in allowed:
            out.append(f"{key} {rec[key]!r} is none of {', '.join(str(a) for a in allowed if a is not None)}")
    for key in ("created_at", "review_by", "ltiov", "starts", "ends"):
        if rec.get(key) and moment(rec[key]) is None:
            out.append(f"{key} {rec[key]!r} is no date (YYYY-MM-DD) or UTC timestamp")
    for key in LISTS:
        if key in rec and not isinstance(rec[key], list):
            out.append(f"{key} is no list")
    for key in ("lead_days", "every_days"):
        if rec.get(key) is not None and not (isinstance(rec[key], int) and 0 <= rec[key] <= 365):
            out.append(f"{key} is no number of days")
    if out:
        return out
    if rtype == "event" and moment(rec["ends"], end=True) < moment(rec["starts"]):
        out.append("ends lies before starts")
    if len(rec.get("actions") or []) > MAX_ACTIONS:
        out.append(f"more than {MAX_ACTIONS} actions: keep what a team starts now")
    if len(rec.get("watch_terms") or []) > MAX_TERMS:
        out.append(f"more than {MAX_TERMS} watch terms")
    for i, el in enumerate(rec.get("elements") or [], 1):
        if not isinstance(el, dict) or not el.get("question"):
            out.append(f"element {i} has no question")
        elif el.get("domain") not in (None, *DOMAINS) or set(el) - {"question", "domain", "every_days"}:
            out.append(f"element {i} takes question, domain ({', '.join(DOMAINS)}) and every_days")
    if rtype == "scenario" and not rec["actors"] and not (_how(rec) and rec["product_classes"]) and not rec["tags"]:
        out.append("names no actor key, no vector or technique with a product class, and no tag: "
                   "nothing could ever match it")
    for i, a in enumerate(rec.get("answers") or [], 1):
        out += [("warning: " if p.startswith("warning: ") else "") + f"answer {i}: {p.removeprefix('warning: ')}"
                for p in answer_problems(a, ctx)]
    for c in rec["changes"]:
        if not isinstance(c, dict) or not all(c.get(k) for k in ("at", "by", "summary")):
            out.append("a changes record needs at, by and summary")
    if rec["origin"] == "agent":
        if not RUN_RE.match(str(rec.get("created_by") or "")):
            out.append("an agent record names the run that wrote it in created_by")
        if rtype in ("pir", "rfi"):
            out.append("requirements are the operator's to set")
        elif rtype == "scenario" and not rec["evidence"]:
            out.append("an agent's scenario names at least one entry in evidence")
        elif rtype == "event" and not any(isinstance(s, dict) and str(s.get("url") or "").startswith("http")
                                          for s in rec["sources"]):
            out.append("an agent's event names the page that states it in sources[]")
    if IOC_RE.search(_words(rec)):
        out.append("carries an indicator (an address, a hash): describe the behavior instead")
    if ctx:
        out += _references(rec, ctx)
    if now and rec.get("review_by") and moment(rec["review_by"], end=True) < now \
            and state(rec, now) not in ("retired", "closed", "past", "cancelled", "expired", "answered"):
        out.append(f"warning: review_by {rec['review_by']} has passed")
    if rtype in ("pir", "scenario") and not rec.get("review_by"):
        out.append("warning: no review_by, so nobody is reminded to check it")
    return out


def _how(rec: dict) -> list:
    return list(rec.get("vectors") or []) + list(rec.get("techniques") or [])


def folded(entries: list) -> dict:
    """{removed entry id: the entry that took it in}. tools/fold_entries.py
    deletes a duplicate and names it in the survivor's `merged_from`. A record
    may still name the old id, because its lists only grow."""
    into = {old: e["id"] for e in entries for u in e.get("updates") or [] for old in cm.merged_ids(u)}
    stands = {e["id"] for e in entries}
    return {old: new for old, new in into.items() if old not in stands}


def standing(ids: list, gone: dict) -> list:
    """Entry ids as they stand now: a folded one is its survivor, once."""
    return list(dict.fromkeys(gone.get(i, i) for i in ids or []))


def resolved(rec: dict, gone: dict) -> dict:
    """The record for a reader: its cases and answers name entries that stand.
    The file and `_text` keep what was written."""
    out = dict(rec)
    if rec.get("evidence"):
        out["evidence"] = standing(rec["evidence"], gone)
    if rec.get("answers"):
        out["answers"] = [{**a, "entries": standing(a["entries"], gone)} if isinstance(a, dict) and a.get("entries") else a
                          for a in rec["answers"]]
    return out


def context() -> dict:
    """What a record may point at."""
    import threat_landscape as tl
    entries = cm.collect_entries()
    taxonomy = cm.parse_taxonomy()
    return {"entries": {e["id"]: e for e in entries}, "folded": folded(entries), "registry": cm.load_registry(),
            "classes": tl.load_classes(), "techniques": (cm.load_attack_dataset() or {}).get("techniques") or {},
            "tags": set(taxonomy.get("themes") or [])}


def _references(rec: dict, ctx: dict) -> list[str]:
    out = []
    for key, known, what in (("evidence", ctx["entries"], "entry"), ("actors", ctx["registry"], "registry key"),
                             ("product_classes", ctx["classes"], "class of site/product_classes.yaml"),
                             ("vectors", ctx["techniques"], "ATT&CK technique"),
                             ("techniques", ctx["techniques"], "ATT&CK technique"), ("tags", ctx["tags"], "theme tag")):
        gone = ctx.get("folded") or {} if key == "evidence" else {}
        bad = [str(v) for v in rec.get(key) or [] if gone.get(v, v) not in known]
        if bad:
            out.append(f"{key}: no such {what}: {', '.join(bad)}")
    return out


def answer_problems(a: dict, ctx: dict | None = None) -> list[str]:
    """An answer says only what the entries it names say. A finding that never
    became an entry is a lead: a title and a URL. An answer whose entry was
    folded or changed after it was given cannot be rewritten, so a fact the
    entry no longer states is a warning there."""
    if not isinstance(a, dict) or a.get("outcome") not in OUTCOMES or not a.get("at") or not a.get("by"):
        return [f"needs at, by and an outcome ({', '.join(OUTCOMES)})"]
    out, entries = [], a.get("entries") or []
    if a["outcome"] != "nothing-found" and not (entries and a.get("summary")):
        out.append(f"outcome {a['outcome']} needs the entries that carry it and a summary")
    if a["outcome"] == "nothing-found":
        if entries or a.get("summary"):
            out.append("nothing-found states only what was searched, and leads")
        if not a.get("searched"):
            out.append("nothing-found says what was searched")
    for lead in a.get("leads") or []:
        if not isinstance(lead, dict) or set(lead) != {"title", "url"} or not str(lead["url"]).startswith("http"):
            out.append("a lead is a title and a URL, no claim")
    if ctx:
        gone = ctx.get("folded") or {}
        moved = any(e in gone for e in entries)
        entries = standing(entries, gone)
        missing = [e for e in entries if e not in ctx["entries"]]
        if missing:
            return out + [f"no such entry: {', '.join(missing)}"]
        text = " ".join(_words(ctx["entries"][e]) + " " + str(ctx["entries"][e].get("body") or "") for e in entries).lower()
        facts = re.findall(r"CVE-\d{4}-\d{4,}|\d[\d.,'’]*\d", URL_RE.sub(" ", str(a.get("summary") or "")), re.I)
        loose = [f for f in dict.fromkeys(facts) if f.lower() not in text]
        moved = moved or any(str(u.get("at") or "") > str(a["at"]) for e in entries
                                        for u in ctx["entries"][e].get("updates") or [])
        if loose and moved:
            out.append(f"warning: the summary states {', '.join(loose)}, which its entries no longer say. They changed since "
                       "the answer: append a new one if the difference matters")
        elif loose:
            out.append(f"the summary states {', '.join(loose)}, which none of its entries says")
    return out


# ── writing ─────────────────────────────────────────────────────────────────

def _block(lines: list, key: str) -> tuple[int, int] | None:
    """[start, end) of a top-level key's lines in the frontmatter lines."""
    start = next((i for i, ln in enumerate(lines) if re.match(rf"{re.escape(key)}:(\s|$)", ln)), None)
    if start is None:
        return None
    end = start + 1
    while end < len(lines) and (not lines[end].strip() or lines[end][0] in " \t-#"):
        end += 1
    while end > start + 1 and (not lines[end - 1].strip() or lines[end - 1].startswith("#")):
        end -= 1                             # a comment or a gap belongs to the next key
    return start, end


def append(text: str, additions: dict) -> str:
    """The record's text with items added at the end of its `evidence`,
    `answers` or `changes` lists. Every other byte stays, comments included."""
    if set(additions) - set(APPEND_ONLY):
        raise Refused(f"only {', '.join(APPEND_ONLY)} can be appended to")
    head, fm, tail = re.match(r"(\A---\n)(.*?)(\n---[ \t]*(?:\n|\Z).*)\Z", text, re.S).groups()
    lines = fm.split("\n")
    for key, items in additions.items():
        if not items:
            continue
        new = cm.dump_yaml_subset({key: list(items)}).rstrip("\n").split("\n")[1:]
        at = _block(lines, key)
        if at is None:
            lines += [f"{key}:"] + new
            continue
        start, end = at
        first = lines[start].partition(":")[2].partition(" #")[0].strip()
        if first and end == start + 1:       # `key: []` or a list on one line
            old = cm.parse_yaml_subset(_plain(lines[start])).get(key) or []
            note = lines[start].partition(" #")[2]
            lines[start:end] = [f"{key}:" + (f"  #{note}" if note else "")] + (
                cm.dump_yaml_subset({key: old}).rstrip("\n").split("\n")[1:] if old else []) + new
            continue
        item = next((ln for ln in lines[start + 1:end] if ln.lstrip().startswith("- ")), "  - ")
        indent = len(item) - len(item.lstrip())
        lines[end:end] = [" " * (indent - 2) + ln for ln in new]
    out = head + "\n".join(lines) + tail
    why = tampered(text, out)
    if why:
        raise Refused(f"the append would have changed the record ({why}): write its lists in block form")
    return out


def tampered(before: str, after: str | None) -> str | None:
    """What a tool or an agent changed in a record beyond what it may, or None."""
    old = parse(before)
    if after is None:
        return f"{old['id']} was deleted"
    new = parse(after)
    changed = []
    for key in sorted((old["_given"] | new["_given"])):
        a, b = old.get(key), new.get(key)
        if key in APPEND_ONLY:
            if (b or [])[: len(a or [])] != (a or []):
                changed.append(f"{key} lost or changed an item")
        elif a != b and old["origin"] == "operator":
            changed.append(f"{key} changed")
        elif a != b and key in ("id", "type", "origin", "created_at", "created_by"):
            changed.append(f"{key} changed")
    if old["origin"] == "operator" and old["body"] != new["body"]:
        changed.append("the text changed")
    if not changed and before != after and len(new["changes"]) <= len(old["changes"]):
        changed.append("a change without a changes[] record")
    return ", ".join(changed) or None


def stamp(now: datetime) -> str:
    return now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def change(now: datetime, by: str, summary: str) -> dict:
    return {"at": stamp(now), "by": by, "summary": " ".join(summary.split())}


def set_field(text: str, key: str, value: str) -> str:
    """An agent record's text with another status or review date. An
    operator's is never set."""
    if parse(text)["origin"] != "agent":
        raise Refused(f"the {key} of an operator record is the operator's")
    return re.sub(rf"^{key}:.*$", f"{key}: {value}", text, count=1, flags=re.M)


ORDER = ("id", "type", "title", "status", "priority", "origin", "created_at", "created_by", "review_by",
         "starts", "ends", "lead_days", "regions", "domain", "why", "hypotheses", "watch_terms", "actor_class", "actors",
         "motive", "vectors", "techniques", "tags", "product_classes", "services", "suppliers", "impact", "actions",
         "sources", "evidence", "changes")


def compose(rec: dict) -> str:
    """A whole agent record as text, its fields in a fixed order."""
    keep = {k: rec[k] for k in ORDER if k in rec and rec[k] not in (None, [], "")}
    return cm.compose_frontmatter_doc({**keep, "changes": rec["changes"]}, rec.get("body") or "")


# ── the rows of a scenario, and what an entry matches ───────────────────────

def scenario_match(rec: dict, entry: dict, keys: dict, techniques: dict, home: str = "") -> list[str]:
    """Which parts of a scenario an entry shows, [] when it is no case of it.
    A named actor is enough. Otherwise a vector or technique must match together
    with a product class. Theme tags match home-region incidents alone."""
    actor = set(rec["actors"]) & set(keys["entities"])
    if actor:
        return sorted(actor)
    how = {cm.resolve_technique_id(techniques, t) for t in _how(rec)}
    seen = set(keys["technique"]) | set(keys["vector"])
    hit = {t for t in how if t in seen or any(s.split(".")[0] == t for s in seen)}
    what = set(rec["product_classes"]) & set(keys["product_class"])
    if hit and what:
        return sorted(hit) + sorted(what)
    tags = set(rec["tags"]) & set(entry.get("tags") or [])
    if tags and entry.get("kind") == "incident" and home in (entry.get("regions") or []):
        return sorted(tags)
    return []


def term_re(terms: list) -> re.Pattern | None:
    words = [re.escape(str(t).strip()) for t in terms or [] if str(t).strip()]
    return re.compile(r"(?<![\w-])(?:" + "|".join(words) + r")(?![\w-])", re.I) if words else None


def term_hits(rec: dict, entries: list, limit: int = 5) -> list[str]:
    """The newest entries whose title, summary or products name a search term."""
    rx = term_re(rec.get("search_terms") or rec.get("watch_terms"))
    if rx is None:
        return []
    hits = [e for e in entries if rx.search(" · ".join([str(e.get("title") or ""), str(e.get("summary") or ""),
                                                       *map(str, e.get("affected_products") or []),
                                                       *(str(c.get("id") or "") for c in e.get("cves") or [] if isinstance(c, dict))]))]
    return [e["id"] for e in sorted(hits, key=lambda e: (str(e.get("updated_at") or e.get("discovered_at")), e["id"]),
                                    reverse=True)[:limit]]


def answering(rec: dict, entries: list) -> list[str]:
    """The entries that answer a requirement: those that name it in
    `requirements`, and those its answers name."""
    named = [i for a in rec.get("answers") or [] for i in a.get("entries") or []]
    return standing([e["id"] for e in entries if rec["id"] in (e.get("requirements") or [])] + named, folded(entries))


# ── what a fire collects ────────────────────────────────────────────────────

_ROUTES = (("S1", r"cve|vulnerab|patch|exploit|zero-?day|advisor|version|kev|firmware|appliance"),
           ("S4", r"incident|breach|victim|extort|ransom|supplier|outage|leak|disclos|compromised"),
           ("S2", r"authorit|national|canton|federal|regulat|law|vote|election|summit|neighbou?r|region|public sector|bacs|ncsc"),
           ("S3", r"actor|group|campaign|malware|technique|tool|cluster|research|phishing|lure|tradecraft|infrastructure"))


def route(question: str) -> str:
    """The research domain a question belongs to when its record names none:
    the one whose words it uses most, S3 when it uses none."""
    score = {d: len(re.findall(rf"\b(?:{rx})\w*", question, re.I)) for d, rx in _ROUTES}
    best = max(score.values())
    return next(d for d, _ in _ROUTES if score[d] == best) if best else "S3"


def questions(rec: dict) -> list[dict]:
    """[{key, question, domain, every_days}] of a requirement: its elements, or
    its one question."""
    every = EVERY_DAYS[rec["type"]] if rec.get("every_days") is None else rec["every_days"]
    rows = rec.get("elements") or [{"question": rec["question"]}]
    return [{"key": f"{rec['id']}#{i}" if rec.get("elements") else rec["id"], "question": " ".join(str(r["question"]).split()),
             "domain": r.get("domain") or rec.get("domain") or route(str(r["question"])),
             "every_days": every if r.get("every_days") is None else r["every_days"]} for i, r in enumerate(rows, 1)]


# The organization's own surface as standing watch duties. A service changes
# slowly and names no product, so its question comes once a week.
SURFACE_DAYS = {"ORG-products": 1, "ORG-suppliers": 1, "ORG-services": 7}
_LEVEL = {"high": 0, "medium": 1, "low": 2}


def _first(rows: list) -> list:
    """The most critical first, what faces the internet before the rest."""
    return sorted(rows or [], key=lambda r: (_LEVEL.get(r.get("criticality"), 1), r.get("exposure") != "internet-facing",
                                             str(r.get("name") or r.get("class") or "").lower()))


def _product(c: dict) -> str:
    """The product, with its vendor where the name does not say it."""
    name, vendor = str(c.get("name") or ""), str(c.get("vendor") or "")
    return name if not vendor or cm.slugify(vendor) in cm.slugify(name) else f"{name} ({vendor})"


def surface_questions(surface: dict | None) -> list[dict]:
    """One watch duty each for the configured products, suppliers and services.
    A class without a product starts no sweep, the digest names it."""
    surface = surface or {}
    products = _first([c for c in surface.get("components") or [] if c.get("name")])
    suppliers, services = _first(surface.get("suppliers")), _first(surface.get("services"))
    vendors = list(dict.fromkeys(str(c["vendor"]) for c in products if c.get("vendor")))
    out = []
    if products:
        out.append(("ORG-products", "S1", products,
                    "which advisory, new exploited-vulnerability listing, exploitation report or end-of-support notice names a product we "
                    f"run: {', '.join(_product(c) for c in products)}?"))
    if suppliers or vendors:
        out.append(("ORG-suppliers", "S4", suppliers or products,
                    "which breach, attack, extortion claim or customer notice names "
                    + " or ".join(x for x in (
                        "a supplier we depend on: " + ", ".join(
                            s["name"] + (f" ({s['relationship']})" if s.get("relationship") else "") for s in suppliers) if suppliers else "",
                        "the maker of a product we run: " + ", ".join(vendors) if vendors else "") if x) + "?"))
    if services:
        out.append(("ORG-services", "S4", services,
                    "which comparable organization had a service like ours attacked, and how did the attackers get in: "
                    f"{', '.join(s['name'] for s in services)}?"))
    return [{"key": key, "id": key, "type": "org", "domain": domain, "every_days": SURFACE_DAYS[key],
             "priority": rows[0].get("criticality") or "medium", "question": question} for key, domain, rows, question in out]


def tasks(records: list, now: datetime, asked: dict | None = None, surface: dict | None = None) -> list[dict]:
    """The questions this fire's research domains get, the urgent first: every
    question of an open request and of an active requirement that is due, and
    every event inside its lead window. `asked` maps a key to the time a fire
    last carried it. A question is due by elapsed time, so a fire after a gap
    asks what the missed ones would have, and looks back to `since`. The
    organization's `surface` adds its own duties by the same clock."""
    asked, out = asked or {}, []

    def add(row, **more):
        last = cm.parse_ts(asked.get(row["key"]))
        # the pipeline's clock: a day's question is due REREAD_HOURS after the last fire that carried it
        if cadence.due(last, now, 24 * row["every_days"] - (24 - cadence.REREAD_HOURS)):
            out.append({**more, "since": asked.get(row["key"]), **row})
    for row in surface_questions(surface):
        add(row, until=None, background="")
    for rec in records:
        if rec["type"] == "scenario" or not live(rec, now):
            continue
        if rec["type"] == "event":
            hyp = " ".join(f"({i}) {' '.join(str(h).split())}" for i, h in enumerate(rec["hypotheses"], 1))
            rows = [{"key": rec["id"], "domain": rec.get("domain") or "S2", "every_days": EVERY_DAYS["event"],
                     "question": f"{rec['title']}: what did an authority, a researcher or a victim publish about threats around it?"
                                 + (f" Test: {hyp}" if hyp else "")}]
        else:
            rows = questions(rec)
        for row in rows:
            add(row, id=rec["id"], type=rec["type"], priority=rec["priority"], until=rec.get("ltiov") or rec.get("ends"),
                background=" ".join(rec["body"].split())[:300] if rec["type"] == "rfi" else "")
    rank = {"rfi": 0, "org": 1, "event": 2, "pir": 3}
    return sorted(out, key=lambda t: (PRIORITIES.index(t["priority"]), rank[t["type"]], str(t["until"] or "9999"), t["key"]))


def task_line(task: dict) -> str:
    until = {"rfi": "needed by", "event": "until"}.get(task["type"])
    return (f"- **{task['id']}** ({task['priority']}" + (f", {until} {str(task['until'])[:10]}" if until else "")
            + (f", last asked {task['since'][:10]}, look back to it" if task["since"] else ", not asked before") + f"): {task['question']}"
            + (f" Background: {task['background']}" if task["background"] else ""))


def watch_terms(records: list, now: datetime, limit: int = 6) -> list[dict]:
    """The terms the headline watch adds for the events in their lead window,
    the next event first, at most three each."""
    out = []
    for rec in sorted((r for r in records if r["type"] == "event" and live(r, now)), key=lambda r: (str(r["starts"]), r["id"])):
        out += [{"name": str(t), "event": rec["id"]} for t in rec["watch_terms"][:3]]
    return out[:limit]


_LEGAL_FORM = re.compile(r"[ ,]+(?:AG|SA|GmbH|S[àa]rl|S\.?A\.?S|S\.?r\.?l\.?|S\.?p\.?A\.?|SE|KG|Ltd\.?|Limited|LLC|Inc\.?|Corp\.?|PLC|B\.?V\.?|N\.?V\.?|AB|AS|A/S|Oy)$", re.I)
SUPPLIER_TERMS = 10
SUPPLIER_ALWAYS = 5  # the critical suppliers' share of them


def supplier_terms(surface: dict | None, searched: dict | None = None) -> list[dict]:
    """The supplier names one fire's headline watch searches, as the press
    writes them (without the legal form). The highly critical ones come first,
    the other places go to the names no fire has searched for longest."""
    searched, rows = searched or {}, {}
    for s in _first((surface or {}).get("suppliers")):
        full = " ".join(str(s.get("name") or "").split())
        name = _LEGAL_FORM.sub("", full) or full
        if name:
            rows.setdefault(name.lower(), {"name": name, "supplier": full, "high": s.get("criticality") == "high",
                                           "searched": searched.get(name.lower())})
    waiting = sorted(rows.values(), key=lambda r: str(r["searched"] or ""))
    first = [r for r in waiting if r["high"]][:SUPPLIER_ALWAYS]
    return first + [r for r in waiting if r not in first][: SUPPLIER_TERMS - len(first)]


# ── the text a fire reads ───────────────────────────────────────────────────

def _cut(text: str, n: int) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[: n - 1].rstrip(" ,.") + "…"


def surface_digest(surface: dict | None) -> str:
    """Everything the organization says it runs, "" when it says nothing."""
    surface = surface or {}

    def line(label, rows, show):
        shown = [show(r) + (f" [{_cut(r['notes'], 80)}]" if r.get("notes") else "") for r in _first(rows)]
        return [f"- {label}: {'; '.join(shown)}"] if shown else []

    def facts(*parts):
        return f" ({', '.join(str(p) for p in parts if p)})" if any(parts) else ""
    parts = surface.get("components") or []
    deps = lambda s: s["depends_on"].split(",") if isinstance(s.get("depends_on"), str) else s.get("depends_on") or []  # noqa: E731
    out = (line("Products", [c for c in parts if c.get("name")], lambda c: str(c["name"]) + facts(
               "" if _product(c) == c["name"] else c["vendor"], c.get("class"), c.get("exposure"), c.get("criticality")))
           + line("Product classes, no product named", [c for c in parts if not c.get("name")],
                  lambda c: str(c.get("class")) + facts(c.get("exposure"), c.get("criticality")))
           + line("Suppliers", surface.get("suppliers"), lambda s: str(s["name"]) + facts(s.get("relationship"), s.get("criticality")))
           + line("Services", surface.get("services"), lambda s: str(s["name"]) + facts(
               s.get("criticality"), "needs " + " and ".join(d.strip() for d in deps(s)) if deps(s) else "")))
    head = "**What the organization runs**" + (f" (reviewed {surface['reviewed']})" if surface.get("reviewed") else "")
    return "\n".join([head, *out]) + "\n" if out else ""


def digest(records: list, now: datetime, entries: list | None = None) -> str:
    """Requirements, events and scenarios that count today, a line each. ""
    when there are none. With the store's `entries`, a request nobody answered
    yet names the ones that carry its search terms."""
    out: list[str] = []

    def in_store(rec):
        hits = term_hits(rec, entries or [], 3)
        return f" In the store: {', '.join(hits)}" if hits else ""
    mine = lambda rtype: sorted((r for r in records if r["type"] == rtype and live(r, now)),  # noqa: E731
                                key=lambda r: (PRIORITIES.index(r["priority"]), str(r.get("ltiov") or r.get("starts") or ""), r["id"]))
    rfis, pirs, events, scenarios = (mine(k) for k in ("rfi", "pir", "event", "scenario"))
    if rfis or pirs:
        out.append("**What the organization asks**")
        out += [f"- {r['id']} ({r['priority']}, needed by {str(r['ltiov'])[:10]}"
                + (", partly answered" if any(a["outcome"] == "partial" for a in r["answers"]) else "")
                + f"): {_cut(r['question'], 220)}" + ("" if r["answers"] else in_store(r)) for r in rfis]
        out += [f"- {r['id']} ({r['priority']}, standing): {_cut(r['question'], 160)}" for r in pirs]
    if events:
        out.append("**Events**")
        for r in events:
            when = (f"runs until {str(r['ends'])[:10]}" if state(r, now) == "running"
                    else f"{str(r['starts'])[:10]}, in {(moment(r['starts']) - now).days + 1} days")
            out.append(f"- {r['id']} ({r['priority']}, {when}): {_cut(r['title'], 80)}. {_cut(r['why'], 160)}"
                       + (f" Actions: {' · '.join(_cut(a, 140) for a in r['actions'])}" if r["actions"] else ""))
    if scenarios:
        out.append("**Scenarios** (an entry that shows one is evidence for it)")
        for r in scenarios:
            who = ", ".join(x for x in [r.get("actor_class") or "", *r["actors"]] if x)
            what = ", ".join([*r["product_classes"], *r["services"], *r["suppliers"]])
            out.append(f"- {r['id']} ({r['priority']}, {len(r['evidence'])} case(s)): {_cut(r['title'], 110)}"
                       + (f" · who: {_cut(who, 80)}" if who else "") + (f" · how: {', '.join((_how(r) + r['tags'])[:4])}" if _how(r) + r["tags"] else "")
                       + (f" · what: {_cut(what, 80)}" if what else ""))
    return "\n".join(out) + "\n" if out else ""

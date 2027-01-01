"""How an entry reads: the logic behind the landing feed and the entry page.

Pure functions over one entry, no HTML page and no import from build.py:

  change_of / feed_state   does an update return the entry to the feed
  split_analysis           main analysis -> narrative, labelled lines, depth
  as_bullets, cut          a labelled line as a list, cut at its word budget
  detection_runs / _items  the Detection part as data, read by the gate's parser
  fence_line               what the first line of a fence says of its block
  cite_numbers             "(Publisher, date)" links as small source numbers
  first_sentence, fix_state, attacker_needs

Nothing here changes an entry file. Entries from before the word budget
(v4.159) go through the same functions, so nothing may depend on a bound.
"""
from __future__ import annotations

import html
import functools
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import content_model

sys.path.append(str(Path(__file__).resolve().parents[1] / "tools"))
import word_budget as wb  # noqa: E402

words = wb.reader_words

# === UPDATE STATE ======================================================

# Reader words for `updates[].change.kind`.
CHANGE_LABEL = {
    "exploited": "Now exploited", "priority": "Priority changed", "fix": "Fix changed",
    "withdrawn": "Fix withdrawn", "action": "Tasks changed", "affected": "Scope changed", "check": "New check",
}
# The same for a correction that returns its entry: the reader must see that
# the earlier text was wrong, not that the threat moved.
CORRECTED_LABEL = {
    "exploited": "Exploitation corrected", "priority": "Priority corrected", "fix": "Fix corrected",
    "withdrawn": "Withdrawn fix corrected", "action": "Tasks corrected", "affected": "Scope corrected", "check": "Check corrected",
}
_QUIET_LABEL = {"update": "Detail", "correction": "Correction", "improvement": "Improvement"}
LINE_WORDS = wb.CHANGE_LINE   # a line taken from a record's summary, as long as a written one
_ACTION_FIELDS = {"actions", "immediate_action"}
# What the summary of an older record must report, clause by clause, for a
# moved `cves` to return the entry: exploitation, a released fix, a proof of
# concept made public. A clause that negates it does not count.
_EXPLOIT_RE = re.compile(r"\b(KEV|exploited|exploitation|exploit attempts|in the wild)\b", re.I)
_FIX_RE = re.compile(
    r"\b(?:fixed (?:[\w.-]+ ){0,2}(?:builds?|versions?|releases?|kernels?|packages?|firmware)"
    r"|(?:fix|fixes|patch|patches|hotfix) (?:is|are) (?:now )?(?:out|available|released)"
    r"|(?:releases?|released|ships?|shipped|issues?|issued|publishe[sd]|added) (?:[\w.-]+ ){0,3}(?:fix|fixes|patch|patches|hotfix)"
    r"|fixes CVE-[\d-]+|fixed in|with fixes for)\b", re.I)
_POC_RE = re.compile(
    r"\bpublic (?:proof[- ]of[- ]concept|PoC|exploit)\b.{0,60}\b(?:available|exists?|surfaced|published|released)\b"
    r"|\b(?:published|released) (?:[\w.-]+ ){0,3}(?:proof[- ]of[- ]concept|PoC)\b", re.I)
_NOT_RE = re.compile(r"\b(?:no|not|nor|neither|never|none|without|unconfirmed)\b", re.I)
_NO_FIX_RE = re.compile(_NOT_RE.pattern[:-3] + r"|only|re-?dates?|planned|expected|determined|remain\w*)\b", re.I)
_NOT_AFTER_RE = re.compile(r"\W*(?:\w+ ){0,3}(?:is|was|are|were|has|have|remains?)(?: been)? (?:still )?(?:not|unconfirmed)\b", re.I)
_CLAUSE_SPLIT_RE = re.compile(r"[;:]\s|,\s|\s(?:and|but|while|although|though|whereas)\s|(?<=[.!?])\s+(?=[A-Z])")
_REASONS = (("", _EXPLOIT_RE, _NOT_RE), ("fix", _FIX_RE, _NO_FIX_RE), ("", _POC_RE, _NOT_RE))

# {run id: prompt version tuple}, set once per build. A record of a fire from
# v4.159 on says itself whether it returns the entry (`change`). An older one
# has no such field, so its state is derived. A run without a version is old.
_RUN_VERSIONS: dict[str, tuple[int, ...]] = {}


def set_run_versions(runs: list[dict[str, Any]]) -> None:
    _RUN_VERSIONS.clear()
    for r in runs or []:
        nums = re.findall(r"\d+", str(r.get("prompt_version") or ""))
        if r.get("run_id") and nums:
            _RUN_VERSIONS[str(r["run_id"])] = tuple(int(n) for n in nums[:2])


def visible_updates(entry: dict[str, Any]) -> list[dict[str, Any]]:
    return [r for r in (entry.get("updates") or [])
            if isinstance(r, dict) and not r.get("internal")]


def _reports(text: str, what: re.Pattern[str], unless: re.Pattern[str]) -> bool:
    """True when one clause of the text says it and does not negate it."""
    for clause in _CLAUSE_SPLIT_RE.split(text):
        m = what.search(clause)
        if m and not unless.search(clause[:m.start()]) and not _NOT_AFTER_RE.match(clause[m.end():]):
            return True
    return False


def _reason_line(summary: str, what: re.Pattern[str], unless: re.Pattern[str]) -> str:
    """The derived line of a record that returned for what its summary says:
    the sentence that says it, or its clause when the cut would drop it."""
    for s in wb.split_sentences(wb.plain_prose(summary)):
        if not _reports(s, what, unless):
            continue
        line = first_sentence(s)
        if _reports(line, what, unless):
            return line
        for part in re.split(r"; |, (?:and|but|while|so) ", s)[1:]:
            # A part that opens like a sentence of its own.
            if re.match(r"[A-Z\d]|(?:the|a|an|its|public)\b", part) and _VERB_RE.search(part) and _reports(clip(part, LINE_WORDS), what, unless):
                return clip(part[:1].upper() + part[1:], LINE_WORDS)
        # Else its subject, then the clause: "The bulletin… with fixes for X."
        verb = _VERB_RE.search(s)
        head = s[:verb.start()].split() if verb else []
        for m in re.finditer(r"[,;] (?:and )?(?=with |the |a |[A-Z])", s):
            tail = s[m.end():]
            if 0 < len(head) <= 8 and _reports(re.split(r", |; ", tail)[0], what, unless):
                return " ".join(head).rstrip(",;:") + "… " + clip(tail, LINE_WORDS - len(head))
        return line
    return first_sentence(summary)


def _derived_kind(rec: dict[str, Any]) -> tuple[str, str] | None:
    """`(kind, line)` for what an old update record moved, None for added
    detail. "priority" and "action" are read from its `fields`. A moved
    `cves` counts when the summary reports exploitation, a released fix
    ("fix") or a public proof of concept. The kind is "" for the other two,
    because the text alone cannot prove which way the fact moved."""
    summary = str(rec.get("summary") or "")
    top = {re.split(r"[.\[]", str(f), maxsplit=1)[0] for f in rec.get("fields") or []}
    if "priority" in top:
        return "priority", first_sentence(summary)
    if top & _ACTION_FIELDS:
        return "action", first_sentence(summary)
    if "cves" in top:
        for kind, what, unless in _REASONS:
            if _reports(wb.plain_prose(summary), what, unless):
                return kind, _reason_line(summary, what, unless)
    return None


def _moves_tasks(rec: dict[str, Any]) -> bool:
    """A correction a team must see, although one without a change line does
    not return the entry."""
    top = {re.split(r"[.\[]", str(f), maxsplit=1)[0] for f in rec.get("fields") or []}
    return str(rec.get("type")) == "correction" and bool(top & (_ACTION_FIELDS | {"priority"}))


def feed_updates(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """The records a feed reads: every update, and the corrections that moved
    the tasks or the priority or that return the entry."""
    return [r for r in visible_updates(entry)
            if str(r.get("type") or "update") == "update" or _moves_tasks(r) or content_model.returning_correction(r)]


def later_correction(entry: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]] | None:
    """`(record, change)` of the correction the page shows beside the update
    it leads with (`latest_change` with `corrections=False`): the newest one
    after that update, and one that returned the entry before a smaller one.
    Without such an update a smaller one counts only when it moved the tasks
    or the priority."""
    hit = latest_change(entry, corrections=False)
    after = [r for r in reversed(visible_updates(entry)) if str(r.get("type")) == "correction"
             and not (hit and str(r.get("at") or "") <= str(hit[0].get("at") or ""))]
    rec = next(filter(content_model.returning_correction, after), None) or next(
        (r for r in after if hit or _moves_tasks(r)), None)
    return (rec, change_of(rec)) if rec else None


def change_of(rec: dict[str, Any]) -> dict[str, Any]:
    """`{kind, label, line, returns, derived}` for one changelog record.
    `returns` is True when the record brings the entry back to the feed."""
    rtype = str(rec.get("type") or "update")
    block = rec.get("change")
    if rtype in ("update", "correction") and isinstance(block, dict) and str(block.get("line") or "").strip():
        kind = str(block.get("kind") or "")
        label = CHANGE_LABEL.get(kind, "Update") if rtype == "update" else CORRECTED_LABEL.get(kind, "Correction")
        return {"kind": kind or None, "label": label,
                "line": wb.plain_prose(str(block["line"])), "returns": True, "derived": False}
    found = None
    if rtype == "update" and _RUN_VERSIONS.get(str(rec.get("run_id") or ""), (0,)) < wb.SINCE:
        found = _derived_kind(rec)
    if found is None:
        return {"kind": None, "label": _QUIET_LABEL.get(rtype, "Detail"),
                "line": first_sentence(str(rec.get("summary") or "")), "returns": False, "derived": True}
    kind, line = found
    # The text of an old record cannot prove what a reader must do differently,
    # so only a moved priority, which the record itself names, gets its word.
    return {"kind": kind or None, "label": CHANGE_LABEL[kind] if kind == "priority" else "Update", "line": line,
            "returns": True, "derived": True}


def latest_change(entry: dict[str, Any], *, corrections: bool = True) -> tuple[dict[str, Any], dict[str, Any]] | None:
    """`(record, change)` of the newest record that returns the entry, an
    update or a correction. `corrections=False` reads the updates only."""
    for rec in reversed(visible_updates(entry)):
        if not corrections and str(rec.get("type")) == "correction":
            continue
        ch = change_of(rec)
        if ch["returns"]:
            return rec, ch
    return None


def feed_at(entry: dict[str, Any]) -> str:
    """The moment that orders the entry in a feed: published, or last returned."""
    hit = latest_change(entry)
    return max(str(entry.get("discovered_at") or ""), str(hit[0].get("at") or "") if hit else "")


def feed_state(entry: dict[str, Any], since: datetime, until: datetime
               ) -> tuple[str, dict[str, Any] | None, dict[str, Any] | None] | None:
    """`(state, record, change)` for one window, None outside it. "new": first
    published inside it (with the newest returning change, if one followed).
    "changed": a returning record falls in it. "quiet": only smaller updates."""
    def inside(ts: Any) -> bool:
        t = content_model.parse_ts(ts)
        return bool(t and since <= t <= until)
    hits = [(r, change_of(r)) for r in feed_updates(entry) if inside(r.get("at"))]
    hot = [x for x in hits if x[1]["returns"]]
    if inside(entry.get("discovered_at")):
        return ("new", *(hot[-1] if hot else (None, None)))
    if hot:
        return ("changed", *hot[-1])
    return ("quiet", *hits[-1]) if hits else None


# === WORDS =============================================================

# Where a clause starts: the words before it can stand alone.
_CLAUSE = {"so", "while", "which", "but", "where", "because", "although", "whereas", "when"}
# A cut before one of these leaves a phrase out. A cut after one of _OPEN
# leaves the words before it hanging.
_JOINT = _CLAUSE | {"and", "or", "in", "on", "at", "with", "for", "from", "by", "through", "via", "including", "against",
                    "under", "across", "using", "during", "before", "after",
                    "until", "since", "without"}
_OPEN = _JOINT | {"to", "of", "that", "than", "as", "if", "into", "the", "a", "an", "its", "their", "no", "not", "is", "are",
                  "was", "were", "be", "been", "has", "have", "had", "can", "may", "will", "says", "said"}
_VERB_RE = re.compile(r"\b(?:is|are|was|were|has|have|had|can|may|will|could|does|did|says?|said|gives?|gave|finds?|found|puts?|sees?|"
                      r"saw|cuts?|shows?|lists?|adds?|fix(?:es)?|names?|dates?|warns?|asks?|states?|reports?|confirms?|publish(?:es)?|"
                      r"releases?|extends?|chains?|describes?|carry|carries|marks?|moves?|reads?|runs?|ships?|needs?|uses?|affects?|"
                      r"lets?|allows?|starts?|closes?|raises?|removes?|[a-z]{2,}ed)\b")
_LEAD_RE = re.compile(
    r"^(?P<who>[^,:;]{2,60}?) (?:has )?(?:revised|updated|amended) (?:its|the|both|advisory|[A-Z][\w-]*\d)(?:(?! to (?!revision|version|\d))[^:;]){0,110}?"
    r"(?:: (?P<colon>)| and (?:now )?(?=says\b|lists\b|states\b|confirms\b|names\b))")


def _news(sentence: str) -> str:
    """The sentence without its "X revised its advisory on D:" opening. The
    source stays in front. The record behind the line keeps the date."""
    m = _LEAD_RE.match(sentence)
    if not m:
        return sentence
    return m.group("who") + (": " if m.group("colon") is not None else " now ") + sentence[m.end():]


def clip(text: str, limit: int) -> str:
    """At most `limit` words, "…" where words are left out. The cut stands at
    the end of a clause, else of a phrase, and never inside brackets, quotes,
    a name or a number. A clause end wins over a phrase up to 8 words longer."""
    w = text.split()
    if len(w) <= limit:
        return text
    cut = _cut_at(w, limit, True) or _cut_at(w, limit, False)
    if not cut:         # no clause in reach: at least not after a joining word or inside a name
        cut = next((i for i in range(limit, limit // 2, -1) if w[i - 1].lower() not in _OPEN
                    and not (re.search(r"[A-Z\d]", w[i - 1]) and re.search(r"[A-Z\d]", w[i]))), limit)
    return " ".join(w[:cut]).rstrip(",;:. ") + "…"


def _cut_at(w: list[str], limit: int, need_verb: bool) -> int:
    best, cut, depth, quoted = 0, 0, 0, False
    main: list[str] = []            # the words outside side clauses
    part, inner, colon = 0, False, -9    # where the running clause starts in `main`, in a side clause, last colon
    has_verb = lambda ws: not need_verb or _VERB_RE.search(" ".join(ws))  # noqa: E731
    for i in range(1, limit + 1):       # a cut at i keeps w[:i]
        last, nxt = w[i - 1], w[i]
        after = w[i + 1] if i + 1 < len(w) else ""
        depth += last.count("(") - last.count(")")
        quoted ^= last.count('"') % 2 == 1
        bare, low, mark = last.lower().strip(",;:"), nxt.lower().strip(",;:"), last[-1]
        if best and bare in ("statement", "statements"):
            break       # "so the earlier statements that it is not exploited ..." cut short would say the opposite
        if bare in _CLAUSE:
            inner = True
        if not inner:
            main.append(last)
        if depth or quoted:
            continue
        closes, inner = inner and mark in ",;:", inner and mark not in ",;:"
        if bare in ("and", "says", "that") and not inner:
            part = len(main)
        colon = i if mark == ":" else colon
        # "N-able confirmed" waits for its object, "is fixed" does not.
        waits = bare != "fix" and _VERB_RE.fullmatch(bare) and not (bare.endswith("ed") and (
            mark in ",;:" or re.search(r"\b(?:is|are|was|were|be|been)\b", " ".join(main[part:]))))
        if (bare in _OPEN or waits or inner or (closes and best) or not has_verb(main)
                or (low in ("after", "before") and re.fullmatch(r"(?:hour|day|week|month)s?", bare))):
            continue
        # Two capitals or numbers around the joint are one name or one list.
        caps = mark not in "),;:" and re.search(r"[A-Z\d]" if low in ("and", "or") else r"[A-Z]", last)
        name = (caps or low == "for") and re.search(r"[A-Z\d]|^(?:earlier|later|older|newer|above|below|lower|higher)\b", after)
        name = name or (low in ("and", "or") and mark != ")" and i > 1 and w[i - 2][-1] == ",")      # "A, B and C" is one list
        whole = not part or has_verb(main[part:])       # "X is out and Y," has no verb for Y
        if (low in _CLAUSE and whole) or mark == ";":
            score = i + 8
        elif mark == ",":
            if i - colon < 6 or (w[i - 2].lower() in ("a", "an") and "-" in nxt):   # "an unattributed, AI-assisted"
                continue
            in_list = nxt[-1] == "," or after.lower() in ("and", "or")              # "LDAP, RADIUS and"
            score = i - 6 if in_list else i + 4 if whole else i - 4
        elif mark == ":":
            score = i + 1
        elif low in _JOINT and not name and (whole or len(main) - part > 3):
            score = i
        else:
            continue
        if score >= best:
            best, cut = score, i
    return cut


# How the first store marked a second text about one finding:
# "**UPDATE (originally covered 2026-05-20):** Microsoft ...".
_OLD_MARK_RE = re.compile(r"(?:\*\*)?UPDATE \((?=[^\n]{0,80}originally covered)(?:[^()\n]|\([^()\n]*\))*\)\s*:?(?:\*\*)?:?[ \t]*")


def without_old_mark(entry: dict[str, Any]) -> dict[str, Any]:
    """The entry as a page shows it, without that mark. The file keeps it."""
    def clean(v: Any) -> Any:
        return _OLD_MARK_RE.sub("", v) if isinstance(v, str) else v
    recs = [{**r, "summary": clean(r.get("summary"))} if isinstance(r, dict) else r for r in entry.get("updates") or []]
    return {**entry, "body": clean(entry.get("body")), "summary": clean(entry.get("summary")), **({"updates": recs} if recs else {}),
            **({"evidence": [{**q, "quote": clean(q.get("quote"))} if isinstance(q, dict) else q for q in entry["evidence"]]} if entry.get("evidence") else {})}


def first_sentence(text: str, limit: int = LINE_WORDS) -> str:
    sents = wb.split_sentences(wb.plain_prose(_OLD_MARK_RE.sub("", text or "")))
    if not sents:
        return ""
    return clip(sents[0] if len(sents[0].split()) <= limit else _news(sents[0]), limit)


_SPAN_RE = re.compile(r"`[^`]*`|\[[^\]\n]*\]\((?:[^()\s]|\([^()\s]*\))+\)|\*\*[^*\n]+\*\*")


def _mask(md: str) -> str:
    """The text with code, links, bold and bracketed parts blanked, same
    length, so a mark found in it is a mark of the sentence itself."""
    t = list(_SPAN_RE.sub(lambda m: "x" * len(m.group(0)), md))
    depth = 0
    for i, c in enumerate(t):
        if c == "(":
            depth += 1
        if depth and c != "\n":
            t[i] = "x"
        if c == ")" and depth:
            depth -= 1
    return "".join(t) if not depth else _SPAN_RE.sub(lambda m: "x" * len(m.group(0)), md)


_END_RE = re.compile(r"[.!?][\"'”]?\s+(?=\S)")


def md_sentences(md: str) -> list[str]:
    """Markdown prose cut after each sentence. Joined, it is the input again."""
    mask, out, start = _mask(md), [], 0
    for m in _END_RE.finditer(mask):
        nxt = md[m.end()]
        if (nxt.islower() or wb._ABBREV_RE.search(md[start:m.start() + 1])):
            continue
        out.append(md[start:m.end()])
        start = m.end()
    return out + ([md[start:]] if md[start:].strip() else [])


# === THE MAIN ANALYSIS =================================================

LABEL_RE = re.compile(
    r"\*\*\s*(?P<label>(?:Defender\s+(?:takeaway|note|action)|Exposure|Triage|Detection|Hunt(?:ing)?)"
    r"\b[^*\n]{0,90}?)\s*[:.]?\s*\*\*\s*[:.]?\s*", re.I)
_LIST_RE = re.compile(r"\s*(?:[-*]|\d+[.)])\s+\S")
_PLAIN_LABEL = {"defender", "takeaway", "note", "action", "exposure", "triage", "detection", "hunt",
                "hunting", "and", "hardening", "concepts", "no", "iocs", "rule", "code", "telemetry",
                "class", "first"}
_HEAD_RE = re.compile(r"(#+)\s+\S")


def _kind(label: str) -> str:
    low = label.strip().lower()
    return next((k for p, k in (("defender", "takeaway"), ("exposure", "exposure"), ("triage", "triage"))
                 if low.startswith(p)), "detection")


def _without_code(block: str) -> str:
    """`block` with every line of a fence blanked, each character in its place,
    so that a search for labels sees no code and its positions hold."""
    held = wb.fences(block) if "```" in block else ()
    if not held:
        return block
    inside = {i for f in held for i in range(f.start, f.end + 1)}
    return "\n".join(" " * len(ln) if i in inside else ln for i, ln in enumerate(block.split("\n")))


def labelled_runs(md: str) -> tuple[str, list[dict[str, str]]]:
    """(the text without its labelled lines, `[{kind, md}]` in order). A run
    goes to the end of its paragraph and takes the list below it. No word is
    lost: a label that says more than its name stays in front of its text.
    Code is read as the gate reads it (`word_budget.labelled`, docs/adr/0083):
    an empty line inside a fence ends no paragraph, a fence that hangs on
    a list item belongs to the run, also where an empty line cut it off, and
    what stands inside a fence is code: no line of it is a label."""
    keep: list[str] = []
    runs: list[dict[str, str]] = []
    in_list = False
    for block in wb.paragraphs((md or "").strip()):
        if in_list and (_LIST_RE.match(block) or wb._HANGING_FENCE_RE.match(block)):
            runs[-1]["md"] = (runs[-1]["md"] + "\n\n" + block.strip("\n")).strip()
            continue
        hits = list(LABEL_RE.finditer(_without_code(block)))
        in_list = bool(hits)
        head = block[:hits[0].start()] if hits else block
        if head.strip():
            keep.append(head.rstrip())
        for i, m in enumerate(hits):
            text = block[m.end():hits[i + 1].start() if i + 1 < len(hits) else len(block)].strip()
            # The line followed its label mid-sentence. Alone, it opens one.
            text = text[:1].upper() + text[1:]
            label = m.group("label").strip()
            if set(re.findall(r"[a-z]+", label.lower())) - _PLAIN_LABEL:
                text = f"**{label}:** {text}"
            runs.append({"kind": _kind(label), "md": text})
    # A heading whose text moved to the labelled lines goes with it.
    out = []
    for i, b in enumerate(keep):
        h = _HEAD_RE.match(b)
        nxt = _HEAD_RE.match(keep[i + 1]) if i + 1 < len(keep) else None
        bare = h and "\n" not in b.strip()
        if not (bare and (i + 1 == len(keep) or (nxt and len(nxt.group(1)) <= len(h.group(1))))):
            out.append(b)
    return "\n\n".join(out), [r for r in runs if r["md"]]


LINES = ("exposure", "detection", "triage", "takeaway")


def split_analysis(entry: dict[str, Any]) -> dict[str, Any]:
    """`{narrative, depth, exposure, detection, triage, takeaway}`, all
    Markdown, "" where the entry has none. The Depth part is the gate's
    (`word_budget.split_depth`): only a deep dive has one. A labelled line
    below `## Depth` is a labelled line all the same, as the gate reads it
    (`word_budget.detection_items`) and as every export does
    (`labelled_runs` of the whole main analysis): it goes to its part, with
    its code, and the Depth part keeps the rest."""
    main, _sections = content_model.split_update_sections(entry.get("body") or "")
    above, below = wb.split_depth(entry, main)
    narrative, runs = labelled_runs(above)
    depth, late = labelled_runs(below) if below else ("", [])
    out: dict[str, Any] = {"narrative": narrative, "depth": depth}
    for k in LINES:
        out[k] = "\n\n".join(r["md"] for r in runs + late if r["kind"] == k)
    return out


def as_bullets(md: str) -> str:
    """Each sentence that lists three or more parts between semicolons, as a
    list. Everything around it stays prose. The words do not change."""
    out: list[str] = []
    for block in re.split(r"\n\s*\n", md or ""):
        if _LIST_RE.match(block) or ";" not in block or "\n|" in block:
            out.append(block)
            continue
        prose = ""
        for s in md_sentences(block):
            mask = _mask(s)
            cuts = [i for i, c in enumerate(mask) if c == ";"]
            if len(cuts) < 2:
                prose += s
                continue
            colon = mask.rfind(": ", 0, cuts[0])
            lead = s[:colon + 1] if colon >= 0 else ""
            edges = [colon + 1 if colon >= 0 else 0] + cuts + [len(s)]
            items = [s[a:b].strip(" ;\n") for a, b in zip(edges, edges[1:])]
            if (prose + lead).strip():
                out.append((prose + lead).strip())
            out.append("\n".join("- " + " ".join(re.sub(r"^and\s+", "", i).split()) for i in items if i))
            prose = ""
        if prose.strip():
            out.append(prose.strip())
    return "\n\n".join(out)


FOLD_MIN = 60            # a fold for fewer words costs more than it saves


# A clean-up or evidence step never waits behind a fold.
_KEEP_RE = re.compile(r"\b(?:delet(?:e|es|ing)|rotat(?:e|es|ing)|restor(?:e|es|ing)|preserv(?:e|es|ing)|evidence)\b", re.I)


def cut(md: str, bound: int) -> tuple[str, str]:
    """(what stays open, what folds): whole sentences and list items up to
    `bound` words, at least one, and on to the last one that names a clean-up
    or evidence step. The text stays whole when less than FOLD_MIN words
    would fold."""
    if words(md) <= bound:
        return md, ""
    head, rest = _cut(md, bound)
    while _KEEP_RE.search(rest):
        # The next piece of the text joins the open part, whatever it says.
        bound = max(bound + 5, words(head) + 5)
        if words(md) <= bound:
            return md, ""
        head, rest = _cut(md, bound)
    return (head, rest) if words(rest) >= FOLD_MIN else (md, "")


def fold_label(rest: str, limit: int = 8) -> str:
    """The first words of what a fold hides, so the reader can decide."""
    w = re.sub(r"\s*\((?:https?:[^)]*|[^()]*\d{4}-\d\d-\d\d)\)", "", re.sub(r"^\s*(?:[-*]|\d+[.)])\s+", "", wb.plain_prose(rest))).split()
    text = " ".join(w[:limit]).rstrip(",;:.")
    return text + ("…" if len(w) > limit else "")


def _cut(md: str, bound: int) -> tuple[str, str]:
    head: list[str] = []
    blocks = re.split(r"\n\s*\n", md)
    n = 0
    for i, block in enumerate(blocks):
        is_list = bool(_LIST_RE.match(block))
        parts = re.split(r"\n(?=\s*(?:[-*]|\d+[.)])\s+\S)", block) if is_list else md_sentences(block)
        for j, p in enumerate(parts):
            if head and n + words(p) > bound or (j and n + words(p) > bound):
                glue = "\n" if is_list else ""
                if j:
                    head.append(glue.join(parts[:j]).rstrip())
                rest = [glue.join(parts[j:])] + blocks[i + 1:]
                # A lead that only introduces the folded list goes with it.
                if not j and len(head) > 1 and head[-1].rstrip().endswith(":"):
                    rest.insert(0, head.pop())
                return "\n\n".join(head), "\n\n".join(rest)
            n += words(p)
        head.append(block)
    return md, ""


# === DETECTION ITEMS ===================================================

def detection_runs(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """The Detection part of an entry in the list form, one record per
    Detection line of its main analysis: `{lead, items}`. An entry has one
    such line. Where it has two (the gate warns), each keeps its own lead and
    its own items, in order, so no page and no file shows the text of one and
    the items of both. `lead` is what the line says above its list, or the
    whole line where it has no list. `items` is `[{telemetry, text, code}]`,
    read by the parser the gate uses (`word_budget.detection_items`), so the
    site and the gate cannot read one entry in two ways. `telemetry` is the
    slug of `telemetry_classes` in site/taxonomy.yaml the item opens with, or
    None where it opens with none (only an older entry that gained code has
    such an item: the gate holds every new one to a class). `text` is the
    sign as Markdown on one line with its citation. `code` stands only on an
    item with a fenced block: `{format, origin, license, text}`, `license`
    only where the block was taken from a source.

    [] for an entry whose first fire ran before the list form
    (`wb.ITEMS_SINCE`) and that holds no code, so an older Detection text, a
    list too, stays the text it is on every page and in every file."""
    listed = _RUN_VERSIONS.get(str(entry.get("run_id") or ""), (0,)) >= wb.ITEMS_SINCE
    return _detection_runs(entry.get("body") or "", listed)


@functools.lru_cache(maxsize=8192)
def _detection_runs(body: str, listed: bool) -> list[dict[str, Any]]:
    """`detection_runs` of a body. Every page, card and file of an entry asks, so it is read once. Nobody changes the result."""
    main = content_model.split_update_sections(body)[0]
    runs: list[dict[str, Any]] = []
    for md in (r["md"] for r in labelled_runs(main)[1] if r["kind"] == "detection"):
        items: list[dict[str, Any]] = []
        for i in wb.detection_items("**Detection:** " + md):
            rec: dict[str, Any] = {"telemetry": i["class"], "text": i["sign"]}
            code = i["code"]
            if code:
                taken = code["origin"] == "source" and code["license"]
                rec["code"] = {"format": code["format"], "origin": code["origin"],
                               **({"license": code["license"]} if taken else {}), "text": code["text"]}
            items.append(rec)
        runs.append({"lead": detection_lead(md) if items else md, "items": items})
    found = [i for r in runs for i in r["items"]]
    return runs if found and (listed or any("code" in i for i in found)) else []


def detection_items(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """The Detection list of an entry in the list form as data, in order:
    the items of `detection_runs`. [] for an older entry without code."""
    return [i for r in detection_runs(entry) for i in r["items"]]


def detection_text(entry: dict[str, Any], first: str) -> str:
    """The Detection text every export carries. For an entry in the list form
    it is the whole Detection part, as its page shows it and as its items say
    it. An older entry keeps the text it always had (`first`, its first
    Detection line), so nothing on file moves."""
    if not detection_runs(entry):
        return first
    return split_analysis(entry)["detection"]


@functools.lru_cache(maxsize=512)
def fence_line(info: str) -> tuple[str, str, str] | None:
    """(format, origin, license) that the opening line of a fence states for
    its block, or None where it states none the gate accepts. Read by the
    gate's own parser from one item with such a fence under it, so the rule
    of the fence line stands in one place (`tools/word_budget.py`)."""
    if "\n" in info or "```" in info:
        return None
    probe = f"**Detection:**\n\n- x\n  ```{info}\n  x\n  ```"
    found = wb.detection_items(probe)
    if wb.detection_defects(probe) or len(found) != 1 or not found[0]["code"]:
        return None
    code = found[0]["code"]
    return code["format"], code["origin"], (code["license"] or "") if code["origin"] == "source" else ""


def detection_lead(md: str) -> str:
    """What a Detection text says above its list: the period to search, or ""."""
    m = wb.LIST_ITEM_RE.search(md or "")
    return (md[:m.start()] if m else md or "").strip()


def open_items(lead: str, items: list[str], bound: int) -> int:
    """How many items of a Detection list stay open, by the rules of `cut`:
    whole items up to `bound` words with the lead, at least one, on to the
    last one that names a clean-up or evidence step, and all of them when
    less than FOLD_MIN words would fold. `items` is the prose of each item.
    Code is no part of it, so no cut counts or splits code."""
    n, keep = words(lead), 0
    for text in items:
        if keep and n + words(text) > bound:
            break
        n, keep = n + words(text), keep + 1
    keep = max([keep] + [i + 1 for i, text in enumerate(items) if _KEEP_RE.search(text)])
    return keep if sum(map(words, items[keep:])) >= FOLD_MIN else len(items)


# === FACTS =============================================================

def cve_records(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """The entry's CVE records, the one its title names first in front: the
    page, the row and the strip then lead with the CVE the finding is about."""
    recs = [c for c in entry.get("cves") or [] if isinstance(c, dict) and c.get("id")]
    text = f"{entry.get('title') or ''} {entry.get('headline') or ''}"
    at = {id(c): text.find(str(c["id"])) for c in recs}
    named = [c for c in recs if at[id(c)] >= 0]
    lead = min(named, key=lambda c: at[id(c)]) if named else next((c for c in recs if is_exploited(c)), None)
    return sorted(recs, key=lambda c: c is not lead)


def is_exploited(cve: dict[str, Any]) -> bool:
    """The CVE's own record reports exploitation (`exploited`, `cisa-kev`)."""
    status = cve.get("status") or []
    return bool({"exploited", "cisa-kev"} & {str(s) for s in (status if isinstance(status, list) else [status])})


def fix_state(entry: dict[str, Any]) -> tuple[str, str]:
    """(words, ok | bad | "") for the fix over all CVEs of the entry. It is
    never "fix available" while an exploited CVE has no fix on record."""
    per = [{str(s) for s in c.get("status") or []} for c in entry.get("cves") or [] if isinstance(c, dict)]
    per = per or [{str(t) for t in entry.get("tags") or []}]
    fixed = sum("patch-available" in s for s in per)
    none = sum("patch-available" not in s and "no-patch" in s for s in per)
    soft = sum("patch-available" not in s and "no-patch" not in s and "mitigation-only" in s for s in per)
    open_ = any("patch-available" not in s and s & {"exploited", "cisa-kev"} for s in per)
    if fixed and (none or soft or open_):
        return "fix for some", "bad"
    if fixed:
        return "fix available", "ok"
    if none:
        return "no fix yet", "bad"
    return ("mitigation only", "bad") if soft else ("", "")


# Numbers that are no version: links, record and advisory ids, dates.
_NO_VERSION_RE = re.compile(r"\]\([^)]*\)|https?://\S+|\b[A-Z]{2,}(?:-[A-Z]+)*-\d[\w-]*|\b\d{4}-\d\d-\d\d\b")
_VERSION_RE = re.compile(
    r"\d+\.\d+|\bKB\d{4,}"
    r"|\b(?:versions?|releases?|builds?|firmware|(?:hot|bug)?fix|patch(?: level)?|updates?|service pack|HF|SP|CU|U|R|v)[ -]?\d"
    r"|\b(?:chrome|firefox|edge|safari|ios|ipados|macos|android|exchange|sharepoint|server|java|jdk) (?:to )?\d", re.I)

# A release named by its date: "the 2026-09-05 patch level", "the May update".
_DATED_RELEASE_RE = re.compile(
    r"\b(?:\d{4}-\d\d-\d\d|(?:January|February|March|April|May|June|July|August|September|October|November|December)(?: \d{4})?)"
    r"(?: [\w-]+){0,3}? (?:[Uu]pdates?|[Pp]atch(?:es)?|[Rr]eleases?)\b"
    r"|\b(?:[Uu]pdates?|[Pp]atch(?:es)?|[Rr]eleases?) (?:of|from) (?:\d{4}-\d\d-\d\d|(?:\d\d? )?[A-Z][a-z]+ \d{4})")


def names_version(text: str) -> bool:
    """Whether a task names a product version of any kind. It errs towards
    yes: the strip then shows the state of the fix without a version."""
    return bool(_DATED_RELEASE_RE.search(text) or _VERSION_RE.search(_NO_VERSION_RE.sub(" ", text)))


_AUTH = {"pre-auth": "no login", "post-auth": "a login", "admin-required": "admin rights",
         "default-config": "the default setup"}
_VECTOR = {"zero-click": "no user action", "user-interaction": "a user action",
           "local": "local access", "physical": "physical access"}


def attacker_needs(cve: dict[str, Any]) -> str:
    """What the attacker needs for this CVE, in reader words."""
    s = ", ".join(x for x in (_AUTH.get(str(cve.get("auth"))), _VECTOR.get(str(cve.get("vector")))) if x)
    return s[:1].upper() + s[1:]


# === CITATIONS =========================================================

_A = r'<a [^>]*href="https?://[^>]*>[^<]*</a>'
_CITE_RE = re.compile(r"\s*\((?P<links>(?:[a-z ,;:]{0,24}" + _A + r"[;, ]*(?:and )?)+)\)")
_OWN_ATTRS_RE = re.compile(r'\s*\b(?:class|title)="[^"]*"')
_A_RE = re.compile(r'<a (?P<attrs>[^>]*?href="(?P<u>https?://[^"]*)"[^>]*)>(?P<t>[^<]*)</a>')


def cite_numbers(text: str, entry: dict[str, Any]) -> str:
    """`(<a>PaperCut, 2026-12-24</a>)` as a small number, the source's place
    in the entry's source list. The name stays in the title and in the
    accessible name. A bracket that says more than its links stays as it is,
    and so does one that links a page outside the source list."""
    idx: dict[str, int] = {}
    for i, s in enumerate(entry.get("sources") or [], 1):
        if isinstance(s, dict) and s.get("url"):
            idx.setdefault(html.escape(str(s["url"]), quote=True), i)

    def group(m: re.Match[str]) -> str:
        links = m.group("links")
        rest = _A_RE.sub("", links)
        if re.sub(r"\b(?:and|via|per|see|source|sources)\b|[ ,;:]", "", rest):
            return m.group(0)
        marks = []
        for a in _A_RE.finditer(links):
            n = idx.get(a.group("u"))
            if not n:
                return m.group(0)
            t = named(a)
            marks.append(f'<a class="cite" {_OWN_ATTRS_RE.sub("", a.group("attrs")).strip()} title="{t}" aria-label="Source {n}: {t}">{n}</a>')
        return '<span class="cites">' + "".join(marks) + "</span>"

    def named(a: re.Match[str]) -> str:
        # The renderer shortens a source named twice in a row to "ibid." and
        # keeps its name in the title. A reader gets the name.
        said = re.search(r'title="([^"]*)"', a.group("attrs"))
        return said.group(1) if a.group("t") == "ibid." and said else a.group("t")
    return _A_RE.sub(lambda a: a.group(0) if a.group("t") != "ibid." else f'<a {_OWN_ATTRS_RE.sub("", a.group("attrs")).strip()}>{named(a)}</a>',
                     _CITE_RE.sub(group, text))

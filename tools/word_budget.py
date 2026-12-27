#!/usr/bin/env python3
"""The word budget of an entry: one table and one counting function (v4.159).

The operator asked for entries cut to the essentials. Until v4.158 the bounds
stood in three tools with different numbers and counted the citation anchors,
so a tight bound would have pushed out sources. Here a citation costs nothing:
`reader_words` counts what a reader reads.

    import word_budget as wb
    wb.reader_words(text)      # words without citations, link targets, bold and list marks
    wb.parts(entry)            # every part of an entry as (name, words, bound)
    wb.over(entry)             # [(class, message, inside the margin)] for every part above its bound

The bound is the number to write to. Up to MARGIN times it a part may hold a
fact that must not be cut: the gate prints a note there and WARNs above it, on entries
first published from v4.159 on
(`check_run.py` `word-budget`), and `entry_record.py outline` prints every part
against its bound. No published entry is shortened to meet a bound (operator
decision of 2026-12-27). The numbers are the second reader's of the 2026-12-25
platform review (ten entries rewritten, docs/adr/0043). Stdlib only, and no
import from the site build, so the site may use it too.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
import content_model as cm  # noqa: E402

SINCE = (4, 159)                       # prompt version of the fire that first published the entry
MAIN = {"routine": 100, "notable": 220, "high": 280, "critical": 280}
LABELS = {"Exposure": 80, "Detection": 110, "Triage": 80, "Defender takeaway": 40}
SUMMARY, SUMMARY_FIRST, SECTION, ACTION, IMMEDIATE, NOTE, SENTENCE, DEPTH = 45, 30, 80, 60, 45, 35, 40, 600
CHANGE_LINE = 25
MARGIN = 1.25                          # above the bound: room for never-cut facts only, a note and no WARN
TRIM_FACTOR = 1.5                      # runs v4.159 to v4.164 only: above it the audit could shorten (docs/adr/0043). No entry is shortened since
LABEL_WORDS = 12                       # a citation label: publisher and date
LIST_FROM = 40                         # a Detection line above this is a list
# An attack in several stages, or an incident where every tenant must act, has
# telemetry per stage. The mechanical signal is the Detection line itself: a
# threat or incident with one list item for each of at least STAGES_FROM stages.
STAGES_FROM, STAGES_EXTRA, STAGED_KINDS = 4, 80, ("threat", "incident")

_ANY_LINK_RE = re.compile(r"\[([^\]\n]*)\]\((?:[^()\s]|\([^()\s]*\))+\)")
_CITE_LABEL_RE = re.compile(r",\s*\d{4}(?:-\d{2}){0,2}\s*$")
_SENT_END_RE = re.compile(r"[.!?][\"')\]\u201d]?\s+(?=[A-Z0-9\"'(\u201c])")
_ABBREV_RE = re.compile(r"(?:\b(?:e\.g|i\.e|etc|vs|cf|approx|incl|Inc|Ltd|Corp|Co|No|Nr|Dr|Mr|Ms|St|Jan|Feb|Mar|Apr|"
                        r"Jun|Jul|Aug|Sept?|Oct|Nov|Dec|U\.S|U\.K)|\b[A-Z])\.$")
LIST_ITEM_RE = re.compile(r"^[ \t]*(?:[-*]|\d+[.)])[ \t]+", re.M)
_LABEL_RE = re.compile(r"\*\*(Exposure|Detection|Triage|Defender takeaway):\*\*[ \t]*")
_DEPTH_RE = re.compile(r"^##[ \t]+Depth[ \t]*$", re.M)


def plain_prose(text: str) -> str:
    """Section Markdown as one line of plain text: citations dropped, other
    links reduced to their label, bold and code marks removed."""
    t = _ANY_LINK_RE.sub(lambda m: "" if _CITE_LABEL_RE.search(m.group(1)) else m.group(1), text or "")
    t = re.sub(r"\(\s*(?:(?:[;,]|and\b)\s*)*\)", "", t)
    t = " ".join(t.replace("**", "").replace("`", "").split())
    return re.sub(r"\s+([.,;:])(?=\s|$)", r"\1", t)


def reader_words(text: object) -> int:
    """The words a reader reads: citations, link targets and marks not counted."""
    return sum(1 for w in plain_prose(str(text or "")).split() if re.search(r"\w", w))


def split_sentences(plain: str) -> list[str]:
    """The sentences of one line of plain prose. An abbreviation ends none."""
    out, start = [], 0
    for m in _SENT_END_RE.finditer(plain):
        if not _ABBREV_RE.search(plain[start:m.start() + 1]):
            out.append(plain[start:m.end()].strip())
            start = m.end()
    if plain[start:].strip():
        out.append(plain[start:].strip())
    return out


def sentences(text: str) -> list[str]:
    """Every sentence of a Markdown text. A list item stands alone, a table row,
    a heading and a code fence are none."""
    out: list[str] = []
    for para in re.split(r"\n\s*\n", text or ""):
        if para.lstrip().startswith(("#", "|", "```")):
            continue
        cuts = [0] + [m.start() for m in LIST_ITEM_RE.finditer(para) if m.start()] + [len(para)]
        for a, b in zip(cuts, cuts[1:]):
            piece = LIST_ITEM_RE.sub("", para[a:b], count=1)
            out += split_sentences(plain_prose(_LABEL_RE.sub("", piece, count=1)))
    return out


def labelled(main: str) -> list[tuple[str, str]]:
    """(label, its text) for each labelled line of a main analysis. List
    paragraphs directly below a labelled line belong to it."""
    out: list[tuple[str, str]] = []
    open_label = False
    for para in re.split(r"\n\s*\n", main or ""):
        m = _LABEL_RE.match(para.strip())
        if m:
            out.append((m.group(1), para.strip()[m.end():]))
        elif open_label and LIST_ITEM_RE.match(para):
            out[-1] = (out[-1][0], out[-1][1] + "\n\n" + para)
        open_label = bool(m) or (open_label and bool(LIST_ITEM_RE.match(para)))
    return out


def split_depth(entry: dict, main: str) -> tuple[str, str]:
    """(main analysis, `## Depth` part). Only a deep dive has a Depth part."""
    m = _DEPTH_RE.search(main) if entry.get("deep_dive") else None
    return (main[:m.start()].rstrip(), main[m.end():].strip()) if m else (main, "")


def staged(entry: dict, main: str) -> bool:
    items = sum(len(LIST_ITEM_RE.findall(t)) for label, t in labelled(main) if label == "Detection")
    return str(entry.get("kind")) in STAGED_KINDS and items >= STAGES_FROM


def main_bound(entry: dict, main: str) -> int:
    return MAIN.get(str(entry.get("priority")), MAIN["notable"]) + (STAGES_EXTRA if staged(entry, main) else 0)


class Part(NamedTuple):
    name: str     # as printed: `main analysis`, `Detection`, `actions[0]`, `section <at>`
    cls: str      # what the measurements group by
    words: int
    bound: int


def main_count(entry: dict) -> list[int]:
    """[words, bound] of the main analysis, the Depth part left out."""
    main = split_depth(entry, cm.split_update_sections(entry.get("body") or "")[0])[0]
    return [reader_words(main), main_bound(entry, main)]


def parts(entry: dict) -> list[Part]:
    """Every part of an entry against its bound, in reading order."""
    whole, sections = cm.split_update_sections(entry.get("body") or "")
    main, depth = split_depth(entry, whole)
    summary = plain_prose(str(entry.get("summary") or ""))
    out = [Part("summary", "summary", reader_words(summary), SUMMARY)]
    first = split_sentences(summary)[:1]
    if first:
        out.append(Part("summary, first sentence", "summary-first", reader_words(first[0]), SUMMARY_FIRST))
    ia = entry.get("immediate_action")
    if isinstance(ia, dict) and ia.get("action"):
        out.append(Part("immediate_action", "immediate_action", reader_words(ia["action"]), IMMEDIATE))
    for i, a in enumerate(entry.get("actions") or []):
        out.append(Part(f"actions[{i}]", "action", reader_words(a), ACTION))
    out.append(Part("main analysis", "main", reader_words(main), main_bound(entry, main)))
    extra = STAGES_EXTRA if staged(entry, main) else 0
    for label, text in labelled(main):
        out.append(Part(label, label.lower().replace("defender ", ""), reader_words(text),
                        LABELS[label] + (extra if label == "Detection" else 0)))
    if depth:
        out.append(Part("Depth", "depth", reader_words(depth), DEPTH))
    for s in sections:
        out.append(Part(f"section {s['at']}", "section", reader_words(s["body"]), SECTION))
    if entry.get("sourcing_note"):
        out.append(Part("sourcing_note", "sourcing_note", reader_words(entry["sourcing_note"]), NOTE))
    return out


def margin(bound: int) -> int:
    """The most words a part may run to before the gate WARNs."""
    return int(bound * MARGIN)


def over(entry: dict, touched=None) -> list[tuple[str, str, bool]]:
    """[(class, message, inside the margin)] for every part above its bound, a
    Detection line that should be a list, and sentences above SENTENCE words.
    `touched(name)` limits
    it to the parts a fire wrote (`main analysis` stands for the labelled lines
    and the Depth part too)."""
    whole, sections = cm.split_update_sections(entry.get("body") or "")
    main = split_depth(entry, whole)[0]

    def mine(name: str) -> bool:
        key = "summary" if name.startswith("summary") else \
            "main analysis" if name in LABELS or name == "Depth" else name
        return touched is None or touched(key)

    out = [(p.cls, f"{p.name} is {p.words} words (bound {p.bound})", p.words <= margin(p.bound))
           for p in parts(entry) if p.words > p.bound and mine(p.name)]
    if mine("main analysis"):
        for label, text in labelled(main):
            n = reader_words(text)
            if label == "Detection" and n > LIST_FROM and len(LIST_ITEM_RE.findall(text)) < 2:
                out.append(("detection-list", f"Detection is {n} words in one paragraph: above {LIST_FROM} "
                                              "it is a list, one telemetry class or stage per item",
                            n <= margin(LIST_FROM)))
        late = [label for label, _ in labelled(split_depth(entry, whole)[1])]
        if late:
            out.append(("label-after-depth", f"{', '.join(late)} stands below `## Depth`, where no bound counts it: "
                                             "move the labelled lines above it", False))
    texts = [("main analysis", whole), ("summary", str(entry.get("summary") or ""))]
    texts += [(f"section {s['at']}", s["body"]) for s in sections]
    for name, text in texts:
        if not mine(name):
            continue
        hidden = [m[1] for m in _ANY_LINK_RE.finditer(text) if _CITE_LABEL_RE.search(m[1])
                  and len(m[1].split()) > LABEL_WORDS + 1]
        if hidden:
            out.append(("citation-label", f"{name} has a citation label of {len(hidden[0].split()) - 1} words, which "
                                          f"nothing counts (\"{' '.join(hidden[0].split()[:6])} …\"): a label is the "
                                          "publisher and the date", False))
        long = [s for s in sentences(text) if reader_words(s) > SENTENCE]
        if long:
            worst = max(long, key=reader_words)
            out.append(("sentence", f"{name} has {len(long)} sentence(s) or list item(s) over {SENTENCE} words, "
                                    f"the longest {reader_words(worst)}: \"{' '.join(worst.split()[:9])} …\"",
                        reader_words(worst) <= margin(SENTENCE)))
    return out

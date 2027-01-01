#!/usr/bin/env python3
"""The word budget of an entry: one table and one counting function.

The operator asked for entries cut to the essentials. A citation costs nothing, or a tight
bound would push out sources:
`reader_words` counts what a reader reads.

    import word_budget as wb
    wb.reader_words(text)      # words without citations, link targets, bold and list marks
    wb.parts(entry)            # every part of an entry as (name, words, bound)
    wb.over(entry)             # [(class, message, inside the margin)] for every part above its bound
    wb.detection_items(main)   # the Detection part as data: [{class, sign, code}], code outside every count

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

import functools
import re
import sys
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
import content_model as cm  # noqa: E402

SINCE = (4, 159)                       # prompt version of the fire that first published the entry
ITEMS_SINCE = (4, 171)                 # the same for the Detection list of `<Class>: <sign>` items (docs/adr/0083)
MAIN = {"routine": 100, "notable": 220, "high": 280, "critical": 280}
LABELS = {"Exposure": 80, "Detection": 110, "Triage": 80, "Defender takeaway": 40}
SUMMARY, SUMMARY_FIRST, SECTION, ACTION, IMMEDIATE, NOTE, SENTENCE, DEPTH = 45, 30, 80, 60, 45, 35, 40, 600
CHANGE_LINE = 25
MARGIN = 1.25                          # above the bound: room for never-cut facts only, a note and no WARN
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
# Detection code (docs/adr/0083): a fenced block that hangs on its Detection item.
# The fence line says what the block is: `<format> derived`, written from behaviour
# a cited source states, or `<format> source license=<id>`, taken over from the
# page its item cites.
ORIGINS = ("derived", "source")
# What a fence line may not give as the license of code taken over: a word that
# says the page states none, or one that grants nothing. Then the page is linked.
NO_LICENSE = frozenset({"", "unknown", "none", "no", "unclear", "unstated", "unspecified", "na", "n/a", "tbd", "todo",
                        "id", "license", "proprietary", "all-rights-reserved", "copyright", "unlicensed", "x", "xxx"})
_ITEM_CLASS_RE = re.compile(r"\*{0,2}([A-Za-z][A-Za-z /-]{1,40}?)\*{0,2}:\*{0,2}[ \t]+(?=\S)")
_HANGING_FENCE_RE = re.compile(r"[ \t]+```")


class Fence(NamedTuple):
    start: int               # line of the opening mark, counted from 0
    end: int                 # line of the closing mark, or the last line of a fence that never closes
    indent: int
    info: str                # the words after the opening mark
    lines: tuple[str, ...]   # the code as written, between the marks
    closed: bool


def fences(text: str) -> list[Fence]:
    """Every fenced block of a Markdown text. A line that opens with the mark
    opens or closes a fence, as the site's renderer reads it."""
    if "```" not in (text or ""):
        return []
    lines, out, i = text.split("\n"), [], 0
    while i < len(lines):
        if not lines[i].lstrip().startswith("```"):
            i += 1
            continue
        j = i + 1
        while j < len(lines) and not lines[j].lstrip().startswith("```"):
            j += 1
        out.append(Fence(i, min(j, len(lines) - 1), len(lines[i]) - len(lines[i].lstrip()),
                         lines[i].lstrip()[3:].strip(), tuple(lines[i + 1:j]), j < len(lines)))
        i = j + 1
    return out


def strip_code(text: str) -> str:
    """A Markdown text without its fenced blocks. Code is no prose: no bound
    counts it, and no sentence or list item is read out of it."""
    held = fences(text)
    if not held:
        return text or ""
    drop = {i for f in held for i in range(f.start, f.end + 1)}
    return "\n".join(ln for i, ln in enumerate(text.split("\n")) if i not in drop)


def paragraphs(text: str) -> list[str]:
    """The paragraphs of a Markdown text. An empty line inside a fence ends none."""
    held = fences(text)
    if not held:
        return re.split(r"\n\s*\n", text or "")
    inside = {i for f in held for i in range(f.start, f.end + 1)}
    masked = "\n".join("\x00" if i in inside and not ln.strip() else ln for i, ln in enumerate(text.split("\n")))
    return [p.replace("\x00", "") for p in re.split(r"\n\s*\n", masked)]


def plain_prose(text: str) -> str:
    """Section Markdown as one line of plain text: fenced code and citations
    dropped, other links reduced to their label, bold and code marks removed."""
    t = _ANY_LINK_RE.sub(lambda m: "" if _CITE_LABEL_RE.search(m.group(1)) else m.group(1), strip_code(text or ""))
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
    for para in re.split(r"\n\s*\n", strip_code(text or "")):
        if para.lstrip().startswith(("#", "|", "```")):
            continue
        cuts = [0] + [m.start() for m in LIST_ITEM_RE.finditer(para) if m.start()] + [len(para)]
        for a, b in zip(cuts, cuts[1:]):
            piece = LIST_ITEM_RE.sub("", para[a:b], count=1)
            out += split_sentences(plain_prose(_LABEL_RE.sub("", piece, count=1)))
    return out


def labelled(main: str) -> list[tuple[str, str]]:
    """(label, its text) for each labelled line of a main analysis. List
    paragraphs directly below a labelled line belong to it, and so does the
    code that hangs on a list item, also where an empty line cut it off."""
    out: list[tuple[str, str]] = []
    open_label = False
    for para in paragraphs(main or ""):
        m = _LABEL_RE.match(para.strip())
        below = open_label and bool(LIST_ITEM_RE.match(para) or _HANGING_FENCE_RE.match(para))
        if m:
            out.append((m.group(1), para.strip()[m.end():]))
        elif below:
            out[-1] = (out[-1][0], out[-1][1] + "\n\n" + para)
        open_label = bool(m) or below
    return out


@functools.cache
def telemetry_classes() -> frozenset[str]:
    """The classes a Detection item may open with (`telemetry_classes` of site/taxonomy.yaml)."""
    return frozenset(cm.parse_taxonomy().get("telemetry_classes", ()))


def _scan_detection(main: str) -> tuple[list[dict], list[str]]:
    """(the items of the Detection part, what is wrong with the code of the main analysis)."""
    items: list[dict] = []
    defects: list[str] = []
    hung: list[tuple] = []
    for label, text in labelled(main or ""):
        if label != "Detection":
            continue
        lines = text.split("\n")
        at = {i: f for f in fences(text) for i in range(f.start, f.end + 1)}
        item = None
        for i, line in enumerate(lines):
            f = at.get(i)
            if f is not None:
                if i != f.start or item is None:
                    continue
                name = f"the code block under \"{' '.join(item['words'])[:50]}\""
                hung.append((f.info, f.lines))
                if item["code"] is not None:
                    defects.append(f"{name} is the second of its item: one block per item at most, so give the second "
                                   "sign an item of its own")
                    continue
                words = f.info.split()
                fine = (len(words) == 2 and words[1] == "derived") or (
                    len(words) == 3 and words[1] == "source" and re.fullmatch(r"license=[\w.+/-]+", words[2]))
                fine = bool(fine) and re.fullmatch(r"[A-Za-z][\w.+-]*", words[0]) is not None
                item["code"] = {"format": words[0].lower() if words else "", "origin": words[1] if len(words) > 1 else "",
                                "license": next((w[8:] for w in words[2:] if w.startswith("license=") and w[8:]), None),
                                "text": "\n".join(ln[f.indent:] if not ln[:f.indent].strip() else ln.lstrip()
                                                  for ln in f.lines)}
                if not fine:
                    defects.append(f"{name} opens with \"```{f.info}\": the fence line reads three backticks and then "
                                   "`<format> derived` for code written from behaviour its item cites, or `<format> "
                                   "source license=<id>` for code taken over from the page its item cites")
                elif item["code"]["origin"] == "source" and item["code"]["license"].lower().strip(".-_/") in NO_LICENSE:
                    defects.append(f"{name} names `license={item['code']['license']}`, which is no license: link "
                                   "the page, do not copy. Take the block out, or write the rule yourself from the "
                                   "behaviour the page states and mark it `derived`")
                if not f.closed:
                    defects.append(f"{name} never closes: end it with a line of three backticks at the indent of its "
                                   "opening line")
                if i and not lines[i - 1].strip():
                    defects.append(f"an empty line stands before {name}: Markdown ends the item there. Put the fence on "
                                   "the line directly below its item, indented two spaces")
                elif f.indent <= item["indent"]:
                    defects.append(f"{name} is not indented into its item: indent the fence and every line of the code "
                                   "two spaces deeper than the item's dash")
                if any(not ln.strip() for ln in f.lines):
                    defects.append(f"{name} holds an empty line: Markdown ends the item there. Take the empty line out")
                elif any(ln[:f.indent].strip() for ln in f.lines):
                    defects.append(f"a line of {name} is indented less than its fence: indent every line of the code "
                                   "as deep as the fence line")
                continue
            m = LIST_ITEM_RE.match(line)
            if m:
                item = {"indent": len(line) - len(line.lstrip()), "words": line[m.end():].split(), "code": None}
                items.append(item)
            elif item is not None and line.strip():
                item["words"] += line.split()
    loose = []
    for f in fences(main or ""):
        if (f.info, f.lines) in hung:
            hung.remove((f.info, f.lines))
        else:
            loose.append(f)
    if loose:
        defects.append(f"{len(loose)} code block(s) stand outside a Detection item (the first opens with "
                       f"\"```{loose[0].info}\"): code stands only under an item of the `**Detection:**` list, on the "
                       "line directly below it and indented two spaces. Everything else is prose")
    out = []
    for item in items:
        text = " ".join(item["words"])
        m = _ITEM_CLASS_RE.match(text)
        known = m is not None and cm.slugify(m.group(1)) in telemetry_classes()
        out.append({"class": cm.slugify(m.group(1)) if known else None, "sign": text[m.end():] if known else text,
                    "code": item["code"]})
    return out, defects


def detection_items(main: str) -> list[dict]:
    """The Detection part of a main analysis as data, one record per list item:
    `{class, sign, code}`. `class` is the value of `telemetry_classes` in
    site/taxonomy.yaml the item opens with, or None. `sign` is the rest of the
    item on one line, as Markdown with its citation. `code` is None or `{format,
    origin, license, text}` from the fenced block that hangs on the item. A
    Detection part without a list has no item."""
    return _scan_detection(main)[0]


def detection_defects(main: str) -> list[str]:
    """What is wrong with the place or the fence line of the code in a main
    analysis, each with its fix. Empty when every block hangs on a Detection item."""
    return _scan_detection(main)[1]


def split_depth(entry: dict, main: str) -> tuple[str, str]:
    """(main analysis, `## Depth` part). Only a deep dive has a Depth part."""
    m = _DEPTH_RE.search(main) if entry.get("deep_dive") else None
    return (main[:m.start()].rstrip(), main[m.end():].strip()) if m else (main, "")


def staged(entry: dict, main: str) -> bool:
    items = sum(len(LIST_ITEM_RE.findall(strip_code(t))) for label, t in labelled(main) if label == "Detection")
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
            if label == "Detection" and n > LIST_FROM and len(LIST_ITEM_RE.findall(strip_code(text))) < 2:
                out.append(("detection-list", f"Detection is {n} words in one paragraph: above {LIST_FROM} "
                                              "it is a list, one telemetry class per item",
                            n <= margin(LIST_FROM)))
        late = [label for label, _ in labelled(split_depth(entry, whole)[1])]
        if late:
            out.append(("label-after-depth", f"{', '.join(late)} stands below `## Depth`, where no bound counts it: "
                                             "move the labelled lines above it", False))
    texts = [("main analysis", strip_code(whole)), ("summary", str(entry.get("summary") or ""))]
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

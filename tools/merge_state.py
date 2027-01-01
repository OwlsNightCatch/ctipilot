#!/usr/bin/env python3
"""Structured three-way merge for the pipeline's shared state files.

Every fire, every audit and every interactive session edits the same handful
of shared files, and two of them racing is normal (an audit overlapping the
morning intel fire, an operator session merging mid-run). Git's line merge
conflicts on these files whenever both sides appended near each other, and
the historical fallback, `git checkout --ours` / `--theirs` on the whole
file, silently discarded the other side's work: the CVE records a concurrent
fire added, the entities it registered (leaving its entries pointing at keys
that no longer exist), the source-recipe fixes it made. This tool replaces
that fallback with a merge that understands the records inside each file.

    python3 tools/merge_state.py resolve          # after a conflicted `git merge`
    python3 tools/merge_state.py merge <path> <base> <ours> <theirs> [-o OUT]
    python3 tools/merge_state.py --selftest

`resolve` walks the index's conflicted paths, merges every path it knows
from the three index stages (:1 base, :2 ours, :3 theirs), writes the result
and `git add`s it. It exits 0 when every conflicted path is now resolved and
1 when any path remains (an unknown path, or a known path whose merge could
not be proven sound), printing the leftovers, so a caller can abort loudly
instead of guessing.

Record semantics (keys are permanent, lists are append-mostly):

- state/cves_seen.json   union by CVE `id`; first_seen = min, last_seen = max,
                         a text field changed on one side wins; a record one
                         side removed stays removed unless the other side
                         changed it.
- sources/sources.json   per-source, per-field three-way merge by `id`;
                         `notes` (append-only) keeps both sides' appended
                         text; dates take the later value.
- state/source_health.json  regenerated wholesale by its tool: the newer
                         snapshot (by `last_updated`) wins, histories are
                         unioned by `fetched_at` up to `history_cap`.
- entities/registry.yaml block-level merge by entity `key`; both sides'
                         new entities survive; an entity edited on both sides
                         is line-merged, and if that conflicts the edit
                         with more aliases/relations wins and the loss is
                         reported. The result must parse and validate.
- state/coverage_backlog.md  row-level merge; a row struck on either side is
                         struck; an open row edited on both sides keeps the
                         longer (notes are appended, never rewritten).
- state/legacy_review.json  union by entry id; `reviewed` beats any other status
                         (a review is never undone by a merge), so two
                         sessions that marked different entries both keep
                         their marks. `answered` and `verdicts`: the later
                         audit's row by entry
- state/watch_snapshots.json  the later run's snapshot of each page
- state/audit_results.json  union by audit, and of its two facts. A claim no pass
                         had read leaves when one side saw it read
- state/claim_readings.json union by claim and by run, cut again at the newest
                            run that did not read the claim ok. The page hashes
                            by page and run. A claim that left the store on one
                            side stays out
- state/threat_memory.json  the later time of each name and question. A question
                            that a side saw asked is no longer only printed
- threat-model/**/*.md      one record per file: the frontmatter is merged key
                         by key with its comments. `evidence`, `answers` and
                         `changes` only grow, so both sides' new items stay.
                         An operator's own field changed on both sides is the
                         side's without a fire's rows, else it is left to the
                         operator. A record the operator took over on one side
                         is theirs whole. On an agent's record a change no fire
                         recorded is a person's and stands, and of two fires'
                         changes the later one. Each dropped text is printed. A
                         record its owner deleted stays deleted unless a person
                         edited it on the other side.
- state/cve_stream.json     the side with the higher `version`, then with the later
                            `last_read`. Each source keeps its later good read and
                            its cursor. Leads and due findings of both sides by run
                            and id, a disposition beats none. What waits for a fire
                            waits on until either side decided it, and `reads` keeps
                            both sides' rows
- state/cve_history.jsonl   union by CVE id, and of its events by run and kind
- state/cves/**/*.jsonl     union by id. The later `mod` gives the text and the score,
                            on one day the side that moved from the base. A title
                            that only the earlier side changed stays. What the
                            sources marked (`src`, `exploited`, `poc`) adds up, the
                            first rule stays, `gone` and `same_as` stay once set
- state/cve_facts/**/*.jsonl  union by id, and a line is one unit. A line that only
                            one side changed is that side's. Of two changed lines the
                            longer one stays, so that both orders give the same bytes
- state/threat_model.json   snapshots by run, pins by kind and key.

Stdlib only: this runs inside the routine container and on a bare GitHub
runner (`.github/workflows/auto-merge-claude.yml`).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))

THREAT_RECORD_RE = re.compile(r"threat-model/(?:requirements|events|scenarios)/[^/]+\.md")
CVE_ROWS_RE = re.compile(r"state/cves/(?:\d{4}/\d{4}-\d\d-\d\d|older/\d{4}-\d\d)\.jsonl")
CVE_FACTS_RE = re.compile(r"state/cve_facts/(?:\d{4}/\d{4}-\d\d-\d\d|older/\d{4}-\d\d)\.jsonl")

_MISSING = object()


class MergeError(RuntimeError):
    """A merge that cannot be proven sound; the caller must not guess."""


# ---------------------------------------------------------------------------
# JSON helpers
# ---------------------------------------------------------------------------

def _json_style(text: str) -> dict:
    """Infer the dump flags from a live file (the canonical format has
    flipped before, so it is read, never remembered)."""
    lines = text.splitlines()
    indent = 1
    for ln in lines[1:]:
        stripped = ln.lstrip(" ")
        if stripped:
            indent = (len(ln) - len(stripped)) or None
            break
    ensure_ascii = not any(ord(ch) > 127 for ch in text)
    # Key order is preserved, never re-sorted: the merged records keep ours'
    # field order (new fields from theirs append), so an untouched record
    # dumps byte-identical and the diff shows only what the merge changed.
    return {
        "indent": indent,
        "ensure_ascii": ensure_ascii,
        "trailing_newline": text.endswith("\n"),
    }


def _json_dump(obj, style: dict) -> str:
    out = json.dumps(obj, indent=style["indent"], ensure_ascii=style["ensure_ascii"])
    return out + ("\n" if style["trailing_newline"] else "")


def _load_json(text: str | None, label: str):
    if text is None or not text.strip():
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise MergeError(f"{label}: not valid JSON ({exc})") from exc


def _pick3(base, ours, theirs, prefer="ours"):
    """Scalar three-way pick: the side that moved wins; both moved → prefer."""
    if ours == theirs:
        return ours
    if ours == base:
        return theirs
    if theirs == base:
        return ours
    return ours if prefer == "ours" else theirs


def _merge_append_only_text(base: str, ours: str, theirs: str) -> str:
    """`notes`-style append-only strings: keep both sides' appended tails."""
    base = base or ""
    ours = ours or ""
    theirs = theirs or ""
    if ours == theirs:
        return ours
    if ours.startswith(theirs):
        return ours
    if theirs.startswith(ours):
        return theirs
    if ours.startswith(base) and theirs.startswith(base):
        tail_o = ours[len(base):]
        tail_t = theirs[len(base):]
        return base + tail_o + tail_t
    # One side rewrote history (should not happen for append-only text):
    # keep ours and append whatever of theirs is not already in it.
    return ours if theirs in ours else ours + " | " + theirs


_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")


def _later(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if isinstance(a, str) and isinstance(b, str) and _DATE_RE.match(a) and _DATE_RE.match(b):
        return max(a, b)
    return a


def _earlier(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if isinstance(a, str) and isinstance(b, str) and _DATE_RE.match(a) and _DATE_RE.match(b):
        return min(a, b)
    return a


def _merge_records_by_id(base_list, ours_list, theirs_list, merge_record, id_key="id",
                         keep_sorted=False):
    """Three-way merge of two lists of dict records keyed by `id_key`."""
    base_map = {r.get(id_key): r for r in (base_list or []) if isinstance(r, dict)}
    ours_map = {r.get(id_key): r for r in (ours_list or []) if isinstance(r, dict)}
    theirs_map = {r.get(id_key): r for r in (theirs_list or []) if isinstance(r, dict)}
    result_ids: list = []
    for rid in [r.get(id_key) for r in (ours_list or []) if isinstance(r, dict)]:
        if rid in theirs_map:
            result_ids.append(rid)
        elif rid in base_map:
            # theirs deleted it: stays deleted unless ours changed it
            if ours_map[rid] != base_map[rid]:
                result_ids.append(rid)
        else:
            result_ids.append(rid)  # ours added it
    seen = set(result_ids)
    for rid in [r.get(id_key) for r in (theirs_list or []) if isinstance(r, dict)]:
        if rid in seen:
            continue
        if rid in base_map:
            # ours deleted it: stays deleted unless theirs changed it
            if theirs_map[rid] != base_map[rid]:
                result_ids.append(rid)
                seen.add(rid)
        else:
            result_ids.append(rid)
            seen.add(rid)
    merged = []
    for rid in result_ids:
        o = ours_map.get(rid)
        t = theirs_map.get(rid)
        b = base_map.get(rid)
        if o is None:
            merged.append(t)
        elif t is None:
            merged.append(o)
        else:
            merged.append(merge_record(b or {}, o, t))
    if keep_sorted:
        merged.sort(key=lambda r: str(r.get(id_key)))
    return merged


def _merge_dict_fields(base: dict, ours: dict, theirs: dict, field_rules: dict) -> dict:
    out = {}
    keys = list(ours.keys()) + [k for k in theirs.keys() if k not in ours]
    for k in keys:
        b = base.get(k, _MISSING)
        o = ours.get(k, _MISSING)
        t = theirs.get(k, _MISSING)
        if o is _MISSING:
            if b is not _MISSING and t == b:
                continue  # ours deleted an unchanged field
            out[k] = t
            continue
        if t is _MISSING:
            if b is not _MISSING and o == b:
                continue  # theirs deleted an unchanged field
            out[k] = o
            continue
        rule = field_rules.get(k)
        b_val = None if b is _MISSING else b
        if o == t:
            out[k] = o
        elif rule == "append_text":
            out[k] = _merge_append_only_text(b_val, o, t)
        elif rule == "later":
            out[k] = _later(o, t)
        elif rule == "earlier":
            out[k] = _earlier(o, t)
        else:
            out[k] = _pick3(b_val, o, t)
    return out


# ---------------------------------------------------------------------------
# Per-file mergers
# ---------------------------------------------------------------------------

def merge_cves_seen(base_text, ours_text, theirs_text) -> str:
    base = _load_json(base_text, "cves_seen base") or {}
    ours = _load_json(ours_text, "cves_seen ours")
    theirs = _load_json(theirs_text, "cves_seen theirs")
    if ours is None or theirs is None:
        raise MergeError("cves_seen: one side is missing or empty")
    rules = {"first_seen": "earlier", "last_seen": "later"}

    def merge_record(b, o, t):
        rec = _merge_dict_fields(b, o, t, rules)
        # A text field both sides changed: the fresher sighting wins.
        for field in ("title", "primary_source_url"):
            bo, oo, to = b.get(field), o.get(field), t.get(field)
            if oo != to and oo != bo and to != bo:
                rec[field] = to if (t.get("last_seen") or "") > (o.get("last_seen") or "") else oo
        return rec

    ours_ids = [r.get("id") for r in ours.get("cves", [])]
    keep_sorted = ours_ids == sorted(ours_ids)
    merged = dict(_merge_dict_fields(base, ours, theirs, {"last_updated": "later"}))
    merged["cves"] = _merge_records_by_id(base.get("cves"), ours.get("cves"), theirs.get("cves"),
                                          merge_record, keep_sorted=keep_sorted)
    return _json_dump(merged, _json_style(ours_text))


def merge_sources(base_text, ours_text, theirs_text) -> str:
    base = _load_json(base_text, "sources base") or {}
    ours = _load_json(ours_text, "sources ours")
    theirs = _load_json(theirs_text, "sources theirs")
    if ours is None or theirs is None:
        raise MergeError("sources: one side is missing or empty")
    rules = {"notes": "append_text", "last_successful_fetch": "later", "added": "earlier"}

    def merge_record(b, o, t):
        return _merge_dict_fields(b, o, t, rules)

    ours_ids = [r.get("id") for r in ours.get("sources", [])]
    keep_sorted = ours_ids == sorted(ours_ids)
    merged = dict(_merge_dict_fields(base, ours, theirs, {"last_updated": "later"}))
    merged["sources"] = _merge_records_by_id(base.get("sources"), ours.get("sources"),
                                             theirs.get("sources"), merge_record,
                                             keep_sorted=keep_sorted)
    return _json_dump(merged, _json_style(ours_text))


def merge_source_health(base_text, ours_text, theirs_text) -> str:
    ours = _load_json(ours_text, "source_health ours")
    theirs = _load_json(theirs_text, "source_health theirs")
    if ours is None or theirs is None:
        raise MergeError("source_health: one side is missing or empty")
    newer, older = (theirs, ours) if (theirs.get("last_updated") or "") > (ours.get("last_updated") or "") else (ours, theirs)
    merged = dict(newer)
    runs = {}
    for snap in (older.get("runs") or []) + (newer.get("runs") or []):
        if isinstance(snap, dict) and snap.get("fetched_at"):
            runs[snap["fetched_at"]] = snap
    cap = newer.get("history_cap") or older.get("history_cap") or 12
    merged["runs"] = [runs[k] for k in sorted(runs)][-int(cap):]
    # The tool's own one-record-per-line form (history rows compacted
    # to counts + flagged ids), so a merge never re-expands the file.
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import source_health  # noqa: PLC0415
    except Exception:  # noqa: BLE001
        return _json_dump(merged, _json_style(ours_text))
    merged["runs"] = [source_health._compact_run(r) for r in merged["runs"]]
    if older.get("last_full_sweep") or newer.get("last_full_sweep"):
        merged["last_full_sweep"] = max(str(older.get("last_full_sweep") or ""),
                                        str(newer.get("last_full_sweep") or ""))
    return source_health.dump_state(merged)


# --- registry (block-level) --------------------------------------------------

_KEY_LINE = re.compile(r'^  - key:\s*"?([^"\s]+)"?\s*$')


def _registry_items(text: str) -> list:
    """Split the registry into ordered items: (item_key, text).

    Entity blocks are keyed `E:<key>`; every other run of lines (header,
    comments, blank separators) is keyed by its text plus an occurrence
    counter so identical separators stay distinct."""
    lines = text.splitlines(keepends=True)
    items: list = []
    buf: list = []
    cur_key = None
    other_counts: dict = {}

    def flush():
        nonlocal buf, cur_key
        if not buf:
            return
        chunk = "".join(buf)
        if cur_key:
            items.append(("E:" + cur_key, chunk))
        else:
            n = other_counts.get(chunk, 0)
            other_counts[chunk] = n + 1
            items.append((f"O:{n}:{chunk}", chunk))
        buf = []
        cur_key = None

    for ln in lines:
        m = _KEY_LINE.match(ln.rstrip("\n"))
        if m:
            flush()
            cur_key = m.group(1)
            buf.append(ln)
            continue
        if cur_key and (ln.startswith("    ") ):
            buf.append(ln)
            continue
        if cur_key:
            flush()
        buf.append(ln)
        # comment / blank / header lines accumulate into one "other" item
        # until the next entity block starts
    flush()
    # merge consecutive "other" items produced line by line into one item
    merged: list = []
    for key, chunk in items:
        if key.startswith("O:") and merged and merged[-1][0].startswith("O:"):
            prev_key, prev_chunk = merged.pop()
            joined = prev_chunk + chunk
            merged.append(("O:" + joined, joined))
        else:
            merged.append((key, chunk))
    # re-key "other" items with occurrence counters after joining
    out: list = []
    counts: dict = {}
    for key, chunk in merged:
        if key.startswith("O:"):
            n = counts.get(chunk, 0)
            counts[chunk] = n + 1
            out.append((f"O:{n}:{chunk}", chunk))
        else:
            out.append((key, chunk))
    return out


def _git_merge_file(base: str, ours: str, theirs: str) -> tuple[str, bool]:
    with tempfile.TemporaryDirectory() as td:
        paths = []
        for name, content in (("ours", ours), ("base", base), ("theirs", theirs)):
            p = Path(td) / name
            p.write_text(content, encoding="utf-8")
            paths.append(str(p))
        proc = subprocess.run(["git", "merge-file", "-p", *paths], capture_output=True, text=True)
        return proc.stdout, proc.returncode == 0


def _entity_weight(block: str) -> int:
    return block.count("\n")


def merge_registry(base_text, ours_text, theirs_text, report: list | None = None) -> str:
    report = report if report is not None else []
    base_items = _registry_items(base_text or "")
    ours_items = _registry_items(ours_text)
    theirs_items = _registry_items(theirs_text)
    base_map = dict(base_items)
    ours_map = dict(ours_items)
    theirs_map = dict(theirs_items)

    result: list = []  # list of keys in order
    for key, _ in ours_items:
        if key in theirs_map:
            result.append(key)
        elif key in base_map:
            if ours_map[key] != base_map[key]:
                result.append(key)  # theirs deleted, ours edited: keep
        else:
            result.append(key)
    present = set(result)
    theirs_order = [k for k, _ in theirs_items]
    for idx, key in enumerate(theirs_order):
        if key in present:
            continue
        if key in base_map and theirs_map[key] == base_map[key]:
            continue  # ours deleted it and theirs never touched it
        # insert after the nearest preceding theirs item already in result
        insert_at = None
        for prev in reversed(theirs_order[:idx]):
            if prev in present:
                insert_at = result.index(prev) + 1
                break
        if insert_at is None:
            insert_at = len(result)
        # Both sides appending after the same anchor: ours' additions first.
        while (insert_at < len(result) and result[insert_at] not in base_map
               and result[insert_at] not in theirs_map):
            insert_at += 1
        result.insert(insert_at, key)
        present.add(key)

    chunks = []
    for key in result:
        o = ours_map.get(key)
        t = theirs_map.get(key)
        b = base_map.get(key)
        if o is None:
            chunks.append(t)
            continue
        if t is None or o == t or t == b:
            chunks.append(o)
            continue
        if o == b:
            chunks.append(t)
            continue
        merged, clean = _git_merge_file(b or "", o, t)
        if clean:
            chunks.append(merged)
            continue
        keep, lose, side = (t, o, "theirs") if _entity_weight(t) > _entity_weight(o) else (o, t, "ours")
        report.append(f"registry: {key[2:]} edited on both sides with conflicting lines; kept {side}'s block")
        chunks.append(keep)
    text = "".join(chunks)
    _validate_registry_text(text)
    return text


def _validate_registry_text(text: str) -> None:
    try:
        import content_model  # type: ignore
    except Exception:  # noqa: BLE001 — validation needs the shared parser
        return
    try:
        doc = content_model.parse_yaml_subset(text)
    except Exception as exc:  # noqa: BLE001
        raise MergeError(f"registry: merged document does not parse ({exc})") from exc
    ents = (doc or {}).get("entities") or []
    keys = [e.get("key") for e in ents if isinstance(e, dict)]
    dupes = {k for k in keys if keys.count(k) > 1}
    if dupes:
        raise MergeError(f"registry: merged document repeats keys {sorted(dupes)[:5]}")
    registry = {e["key"]: e for e in ents if isinstance(e, dict) and e.get("key")}
    errors = [e for e in content_model.validate_registry(registry) if "collid" in e.lower() or "tombstone" in e.lower()]
    if errors:
        raise MergeError("registry: merged document fails validation: " + "; ".join(errors[:3]))


# --- coverage backlog (row-level) --------------------------------------------

def _backlog_parse(text: str):
    """→ (preamble_lines, open_header_lines, open_rows, struck_header_lines, struck_rows, tail_lines)."""
    lines = (text or "").splitlines(keepends=True)
    sections = {"pre": [], "open_hdr": [], "open": [], "struck_hdr": [], "struck": [], "tail": []}
    state = "pre"
    for ln in lines:
        s = ln.strip()
        is_row = s.startswith("| 20")
        if s.startswith("## Open"):
            state = "open_hdr"
        elif s.startswith("## Struck"):
            state = "struck_hdr"
        elif state == "open_hdr" and is_row:
            state = "open"
        elif state == "struck_hdr" and is_row:
            state = "struck"
        elif state == "struck" and not is_row:
            state = "tail"
        sections[state].append(ln)
    return sections


def _row_key(row: str) -> str:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    title = ""
    for c in cells[1:4]:
        m = re.search(r"\*\*(.+?)\*\*", c)
        if m:
            title = m.group(1)
            break
    if not title and len(cells) > 1:
        title = cells[1][:120]
    return re.sub(r"\W+", " ", title).strip().lower()[:160]


def merge_backlog(base_text, ours_text, theirs_text) -> str:
    b = _backlog_parse(base_text or "")
    o = _backlog_parse(ours_text)
    t = _backlog_parse(theirs_text)

    def rows(sec):
        return [r for r in sec if r.strip().startswith("| 20")]

    struck: dict = {}
    for r in rows(o["struck"]) + rows(t["struck"]):
        struck.setdefault(_row_key(r), r)
    base_open = {_row_key(r): r for r in rows(b["open"])}
    o_open = {_row_key(r): r for r in rows(o["open"])}
    t_open = {_row_key(r): r for r in rows(t["open"])}
    open_keys = [k for k in o_open] + [k for k in t_open if k not in o_open]
    open_rows = []
    for k in open_keys:
        if k in struck:
            continue
        ov, tv, bv = o_open.get(k), t_open.get(k), base_open.get(k)
        if ov is None:
            if bv is not None and tv == bv:
                continue  # ours removed an untouched row
            open_rows.append(tv)
        elif tv is None:
            if bv is not None and ov == bv:
                continue  # theirs removed an untouched row
            open_rows.append(ov)
        elif ov == tv or tv == bv:
            open_rows.append(ov)
        elif ov == bv:
            open_rows.append(tv)
        else:
            open_rows.append(ov if len(ov) >= len(tv) else tv)
    struck_rows = list(struck.values())
    o_struck_keys = [_row_key(r) for r in rows(o["struck"])]
    struck_rows.sort(key=lambda r: (o_struck_keys.index(_row_key(r)) if _row_key(r) in o_struck_keys else len(o_struck_keys)))
    open_trailer = [ln for ln in o["open"] if not ln.strip().startswith("| 20")]
    out = "".join(o["pre"]) + "".join(o["open_hdr"]) + "".join(open_rows) + "".join(open_trailer)
    out += "".join(o["struck_hdr"]) + "".join(struck_rows) + "".join(o["tail"])
    return out


def merge_legacy_review(base_text, ours_text, theirs_text) -> str:
    """What audits have read of older entries: entry id -> {status, run_id}.
    Two sessions mark different entries; a review recorded on
    either side survives, and an entry both sides reviewed keeps ours."""
    base = _load_json(base_text, "legacy_review base") or {}
    ours = _load_json(ours_text, "legacy_review ours")
    theirs = _load_json(theirs_text, "legacy_review theirs")
    if not isinstance(ours, dict) or not isinstance(theirs, dict):
        raise MergeError("legacy_review: a side is not a JSON object")
    style = _json_style(ours_text)
    out = {}
    for k in list(ours.keys()) + [k for k in theirs.keys() if k not in ours]:
        if k == "entries":
            continue
        out[k] = _pick3(base.get(k), ours.get(k), theirs.get(k))
    b_e = base.get("entries") or {}
    o_e = ours.get("entries") or {}
    t_e = theirs.get("entries") or {}
    merged = {}
    for eid in list(o_e.keys()) + [k for k in t_e.keys() if k not in o_e]:
        o, t, b = o_e.get(eid), t_e.get(eid), b_e.get(eid)
        if o is None or t is None:
            if (o is None and b is not None and t == b) or (t is None and b is not None and o == b):
                continue  # one side removed an unchanged record
            merged[eid] = o if o is not None else t
            continue
        if o == t:
            merged[eid] = o
        elif (o.get("status") == "reviewed") != (t.get("status") == "reviewed"):
            merged[eid] = o if o.get("status") == "reviewed" else t
        else:
            merged[eid] = _pick3(b, o, t)
    out["entries"] = merged
    for key in ("answered", "verdicts"):  # {entry id: a text that begins with the audit's run id}
        if key in ours or key in theirs:
            out[key] = dict(sorted(_later_rows(ours.get(key) or {}, theirs.get(key) or {}, lambda v: v[:16]).items()))
    order = list(ours.keys()) + [k for k in theirs.keys() if k not in ours]
    return _json_dump({k: out[k] for k in order if k in out}, style)


# ---------------------------------------------------------------------------
# threat-model/**
# ---------------------------------------------------------------------------

_FIRE_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{4}Z-(?:intel|audit)")


def _threat_records():
    if str(ROOT / "tools") not in sys.path:
        sys.path.insert(0, str(ROOT / "tools"))
    import threat_records  # noqa: PLC0415 (only a threat model conflict needs it)
    return threat_records


def _record_parts(text: str) -> tuple[list, dict]:
    """(keys in order, {key: its lines}) of a record. A comment belongs to the
    key under it, the ones behind the last key to "", the text to "text"."""
    m = re.match(r"\A---\n(.*?)\n---[ \t]*(?:\n|\Z)(.*)\Z", text, re.S)
    if not m:
        raise MergeError("no frontmatter")
    parts: dict[str, str] = {}
    key, wait = "", []
    for line in m.group(1).split("\n"):
        top = re.match(r"([A-Za-z_][\w-]*):", line)
        if top:
            key = top.group(1)
            parts[key] = "\n".join([*wait, line])
            wait = []
        elif key and line[:1] in (" ", "\t", "-"):
            parts[key] += "\n" + "\n".join([*wait, line])
            wait = []
        else:
            wait.append(line)
    if wait:
        parts[""] = "\n".join(wait)
    return [k for k in parts if k], {**parts, "text": m.group(2)}


def _rows_since(rec: dict, base: dict | None) -> list:
    """The answers and change lines a side added."""
    have = [x for k in ("answers", "changes") for x in (base or {}).get(k) or []]
    return [x for k in ("answers", "changes") for x in rec.get(k) or [] if isinstance(x, dict) and x not in have]


def _by_a_fire(key: str, rows: list) -> bool:
    """Whether a side's new change lines name this field as a fire's change.
    `threat_model.py` writes one for every field it moves, so what no line
    names is a person's edit of the file."""
    name = "body" if key == "text" else key
    for row in rows:
        by, said = str(row.get("by") or ""), str(row.get("summary") or "")
        if not _FIRE_RE.fullmatch(by):
            continue
        revised = re.match(r"Revised ([a-z_, ]+):", said)
        if revised and name in revised.group(1).split(", ") or name == "status" and re.match(r"(?:Now|Status) \w+", said) \
                or name == "review_by" and said.startswith("Confirmed, next review by"):
            return True
    return False


def merge_threat_record(base_text, ours_text, theirs_text, report: list | None = None) -> str:
    tr = _threat_records()
    report = report if report is not None else []
    try:
        ours, theirs = tr.parse(ours_text), tr.parse(theirs_text)
        base = tr.parse(base_text) if base_text else None
    except Exception as exc:  # noqa: BLE001 (any unreadable side goes to a person)
        raise MergeError(f"a side does not parse ({exc})") from exc
    rid = ours.get("id")
    if ours_text == theirs_text:
        return ours_text
    if base is None:
        # both sides created the id: a person's record, or the older one, stands
        if ours["origin"] == theirs["origin"] == "operator":
            raise MergeError(f"{rid} was created twice by a person")
        first = lambda r: (r["origin"] != "operator", min((str(c.get("at")) for c in r["changes"]), default=""), r["_text"])  # noqa: E731
        kept, other = sorted((ours, theirs), key=first)
        report.append(f"{rid} was created twice: kept the one of {kept.get('created_by')}, dropped the text of "
                      f"{other.get('created_by')} (\"{other.get('title')}\")")
        return kept["_text"]
    new = {"ours": _rows_since(ours, base), "theirs": _rows_since(theirs, base)}
    fired = {side: any(_FIRE_RE.fullmatch(str(x.get("by") or "")) for x in rows) for side, rows in new.items()}
    last = {side: max((str(x.get("at") or "") for x in rows), default="") for side, rows in new.items()}
    (keys, o), (_, b), (more, t) = _record_parts(ours_text), _record_parts(base_text), _record_parts(theirs_text)
    owner = {side: rec["origin"] == "operator" for side, rec in (("ours", ours), ("theirs", theirs))}
    taken = next((side for side in owner if base["origin"] != "operator" and owner[side] and not owner["ours" if side == "theirs" else "theirs"]), None)
    owned = base["origin"] == "operator" or owner["ours"] and owner["theirs"]
    out, lists = {}, []
    for key in dict.fromkeys([*keys, *more, "", "text"]):
        mine, was, other = o.get(key), b.get(key), t.get(key)
        if taken and key not in tr.APPEND_ONLY:
            # the operator took the record over: what they left in it stands whole
            out[key], lost = (mine, other) if taken == "ours" else (other, mine)
            if lost not in (out[key], was):
                report.append(f"{rid}: the operator took it over, the fire's change of {key or 'a comment'} is dropped: "
                              f"{(lost or '(removed)').strip()[:160]!r}")
        elif mine == other or other == was:
            out[key] = mine
        elif mine == was:
            out[key] = other
        elif key in tr.APPEND_ONLY:
            out[key] = mine
            lists.append(key)
        elif owned:
            if fired["ours"] == fired["theirs"]:
                raise MergeError(f"{rid} is an operator's record and both sides changed {key or 'a comment'}: "
                                 f"{(mine or '(removed)').strip()[:120]!r} against {(other or '(removed)').strip()[:120]!r}")
            out[key] = other if fired["ours"] else mine
            report.append(f"{rid}: {key or 'a comment'} is the operator's, the change on the fire's side is dropped")
        else:
            agent = {side: bool(key) and _by_a_fire(key, rows) for side, rows in new.items()}
            if not agent["ours"] and not agent["theirs"]:
                raise MergeError(f"{rid}: both sides changed {key or 'a comment'} by hand: "
                                 f"{(mine or '(removed)').strip()[:120]!r} against {(other or '(removed)').strip()[:120]!r}")
            first = last["ours"] >= last["theirs"] if agent["ours"] and agent["theirs"] else not agent["ours"]
            out[key], lost = (mine, other) if first else (other, mine)
            report.append(f"{rid}: both sides changed {key}, {'the later change' if all(agent.values()) else 'the edit by hand'} stands, "
                          f"dropped: {(lost or '(removed)').strip()[:160]!r}")
    fm = [out[k] for k in dict.fromkeys([*keys, *more]) if out.get(k) is not None]
    if out.get(""):
        fm.append(out[""])
    text = "---\n" + "\n".join(fm) + "\n---\n" + (out["text"] or "")
    additions = {}
    for key in lists:
        was = base.get(key) or []
        for side in (ours, theirs):
            if (side.get(key) or [])[:len(was)] != was:
                raise MergeError(f"{rid}: {key} only grows, and a side changed or removed an item of it")
        have = list(ours.get(key) or [])
        # both sides may note the same end of an event, which is one line
        said = {str(c.get("summary")) for c in have[len(was):] if key == "changes" and re.fullmatch(r"Now \w+ by its date\.", str(c.get("summary")))}
        additions[key] = [x for x in (theirs.get(key) or [])[len(was):] if x not in have and not (key == "changes" and str(x.get("summary")) in said)]
    try:
        if any(additions.values()):
            text = tr.append(text, additions)
        merged = tr.parse(text)
        lost = [c for side in (ours_text, theirs_text) for c in tr._comments(side)
                if c not in tr._comments(text) and c not in tr._comments(base_text)]
    except Exception as exc:  # noqa: BLE001
        raise MergeError(f"{rid}: the merged record does not hold ({exc})") from exc
    if lost:  # only a person writes a comment
        raise MergeError(f"{rid}: a comment would be lost: {lost[0][:120]!r}")
    for key in tr.APPEND_ONLY:
        for side in (ours, theirs):
            gone = [x for x in side.get(key) or [] if x not in (merged.get(key) or []) and not (
                key == "changes" and str(x.get("summary")) in {str(c.get("summary")) for c in merged[key]})]
            if gone:
                raise MergeError(f"{rid}: {key} would lose an item")
    return text


def _threat_deletion_stands(base: str | None, kept: str) -> bool:
    """A record one side deleted stays deleted when the other holds a fire's
    work alone: a fire deletes none, so its owner did."""
    tr = _threat_records()
    try:
        if not base:
            return False
        old, new = tr.parse(base), tr.parse(kept)
        if old["origin"] == "operator":
            return tr.tampered(base, kept) is None
        (_, b), (_, k), rows = _record_parts(base), _record_parts(kept), _rows_since(new, old)
        return new["origin"] == "agent" and all(b.get(x) == k.get(x) or x in tr.APPEND_ONLY or _by_a_fire(x, rows) for x in {*b, *k})
    except Exception:  # noqa: BLE001
        return False


def merge_threat_state(base_text, ours_text, theirs_text) -> str:
    base = _load_json(base_text, "base") if base_text else {}
    ours, theirs = _load_json(ours_text, "ours"), _load_json(theirs_text, "theirs")
    later = lambda b, o, t: o if o == t or t == b else t if o == b else max(o, t, key=lambda r: str(r.get("run_id")))  # noqa: E731

    def rows(doc, name, ids):
        return [{**r, "_id": tuple(str(r.get(k)) for k in ids)} for r in (doc or {}).get(name) or []]

    out = {"schema": 1}
    for name, ids in (("snapshots", ("run_id",)), ("pins", ("kind", "key"))):
        merged = _merge_records_by_id(rows(base, name, ids), rows(ours, name, ids), rows(theirs, name, ids), later, id_key="_id")
        out[name] = [{k: v for k, v in r.items() if k != "_id"} for r in merged]
    out["snapshots"].sort(key=lambda s: (str(s.get("as_of")), str(s.get("run_id"))))
    out["pins"].sort(key=lambda p: (str(p.get("kind")), str(p.get("key"))))
    return json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def _later_rows(ours: dict, theirs: dict, at) -> dict:
    """Both sides' rows, and of one key the row whose `at` is later."""
    return {k: ours[k] if k not in theirs or k in ours and at(ours[k]) >= at(theirs[k]) else theirs[k]
            for k in {**ours, **theirs}}


def _saved_sides(ours_text, theirs_text, *names: str) -> tuple[dict, dict]:
    out = []
    for text, side in ((ours_text, "ours"), (theirs_text, "theirs")):
        doc = _load_json(text, side)
        if not isinstance(doc, dict) or not all(isinstance(doc.get(n, {}), dict) for n in names):
            raise MergeError(f"{side} is no saved state of tools/work_state.py")
        out.append({"schema": 1, **{n: {} for n in names}, **doc})
    return out[0], out[1]


def merge_watch_snapshots(base_text, ours_text, theirs_text) -> str:
    ours, theirs = _saved_sides(ours_text, theirs_text, "pages")
    return _dump_saved({**ours, "pages": _later_rows(ours["pages"], theirs["pages"], lambda r: str(r.get("run_id")))})


def merge_audit_results(base_text, ours_text, theirs_text) -> str:
    ours, theirs = _saved_sides(ours_text, theirs_text, "audits", "unread")
    a, b = ours["audits"], theirs["audits"]
    base = (_load_json(base_text, "base") or {}).get("unread") or {}
    left, right, unread = ours["unread"], theirs["unread"], {}
    for run in {**left, **right}:
        if run in left and run in right:  # a claim that one side dropped was read there
            x, y, was = set(left[run]), set(right[run]), set(base.get(run) or [])
            unread[run] = sorted((x & y) | ((x ^ y) - was))
        else:
            unread[run] = left.get(run, right.get(run))
    return _dump_saved({**ours, "audits": {run: {**b.get(run, {}), **a.get(run, {})} for run in {**a, **b}}, "unread": unread})


def merge_claim_readings(base_text, ours_text, theirs_text) -> str:
    cut_readings = _work_state().cut_readings
    base = (_load_json(base_text, "base") or {}).get("claims") or {}
    ours, theirs = _saved_sides(ours_text, theirs_text, "claims", "pages")
    a, b, claims = ours["claims"], theirs["claims"], {}
    for cid in {**a, **b}:
        if cid in base and (cid not in a or cid not in b):
            continue  # its text left the store on that side
        rows = {r[0]: r for r in b.get(cid, [])}
        rows.update({r[0]: r for r in a.get(cid, []) if len(rows.get(r[0], [r, r])) > 1})  # a reading that was not ok stands
        claims[cid] = cut_readings(list(rows.values()))
    pages = {u: {**theirs["pages"].get(u, {}), **ours["pages"].get(u, {})} for u in {**ours["pages"], **theirs["pages"]}}
    return _dump_saved({**ours, "claims": claims, "pages": pages})


def merge_threat_memory(base_text, ours_text, theirs_text) -> str:
    names = ("asked", "names", "printed")
    ours, theirs = _saved_sides(ours_text, theirs_text, *names)
    out = {n: _later_rows(ours[n], theirs[n], str) for n in names}
    out["printed"] = {k: at for k, at in out["printed"].items() if at > out["asked"].get(k, "")}
    return _dump_saved({**ours, **out})


def _dump_saved(doc: dict) -> str:
    return _work_state().dump(doc)


def _work_state():
    if str(ROOT / "tools") not in sys.path:
        sys.path.insert(0, str(ROOT / "tools"))
    import work_state  # noqa: PLC0415
    return work_state


def join_reads(*lists) -> list:
    """The rows of `reads[]` by time and reader, the newest first."""
    rows = {(r["at"], r["by"]): r for part in lists for r in part or []}
    return [rows[k] for k in sorted(rows, reverse=True)]


def _lead_ids(lead: dict) -> set:
    """The CVE ids of a lead, whose `cves` are records, or of a due finding, whose `cves` are ids."""
    return {c.get("id") if isinstance(c, dict) else c for c in lead.get("cves") or []}


DUE_OPEN = (None, "", "wait", "carried", "dropped:carried")  # a due finding with one of these comes back in the next fire


def join_findings(finding: dict, more: dict) -> dict:
    """Two parts of one due finding, for example of two reads on one day. The id and the first day stay."""
    hot = lambda x: any((f or {}).get("exploited") for f in x["facts"].values())  # noqa: E731
    ids = sorted({*finding["cves"], *more["cves"]}, key=id_order)
    seen = {json.dumps(e, sort_keys=True): e for e in [*finding["history"], *more["history"]]}
    whys = list(dict.fromkeys(w for w in (finding.get("why"), more.get("why")) if w))
    names = list(dict.fromkeys([*str(finding.get("product") or "").split(", "), *str(more.get("product") or "").split(", ")]))
    return {**finding, "cves": ids, "facts": {**finding["facts"], **more["facts"]}, "refs": list(dict.fromkeys([*finding["refs"], *more["refs"]]))[:20],
            "product": ", ".join(n for n in names[:4] if n), "history": list(seen.values()), "why": ". ".join(whys) or None, "rule": more["rule"] if hot(more) and not hot(finding) else finding["rule"]}


def join_open(findings: list[dict]) -> list[dict]:
    """Open due findings, where those that share a CVE or the id are one: one flaw is never due under two ids. The oldest gives the
    id and the first day, the newest read the facts, and a reason to wait stays."""
    run, groups = lambda d: str(d.get("run_id") or d.get("first_day") or ""), []  # noqa: E731
    for d in findings:
        mine = [g for g in groups if any(x["id"] == d["id"] or _lead_ids(x) & _lead_ids(d) for x in g)]
        groups = [g for g in groups if not any(g is x for x in mine)] + [[*(x for g in mine for x in g), d]]
    out = []
    for g in groups:
        new, *rest = sorted(g, key=run, reverse=True)
        one = dict(new)
        for d in rest:
            if not _lead_ids(d) <= _lead_ids(one):
                one = join_findings(d, one)
        if rest:
            days, first = [x["first_day"] for x in g if x.get("first_day")], min(reversed(g), key=lambda d: (str(d.get("first_day") or run(d)[:10]), run(d)))
            wait = next((x["wait"] for x in (new, *rest) if x.get("wait")), None)
            one.update({"id": first["id"], "disposition": new.get("disposition") if _lead_ids(one) == _lead_ids(new) else None}, **({"run_id": new["run_id"]} if "run_id" in new else {}),
                       **({"first_day": min(days)} if days else {}), **({"wait": wait} if wait or "wait" in new else {}),
                       **({"carried": max(int(x.get("carried") or 0) for x in g)} if any("carried" in x for x in g) else {}))
        out.append(one)
    return out


def join_due(newer: list | None, older: list | None) -> list:
    """The due findings of two sides, by run and id, the newest run first. A decision beats none. An open copy goes
    when the other side decided all its CVEs and this side did not know. Of the open ones, those that share a CVE become
    one (`join_open`), without what the other side decided about a part of it."""
    done, final, waits = {}, {0: {}, 1: {}}, []
    for n, side in enumerate((older, newer)):
        for d in side or []:
            if not isinstance(d, dict) or not d.get("id"):
                raise MergeError("cve_stream: a due finding without an id")
            key = (str(d.get("run_id") or d.get("first_day") or ""), str(d["id"]))
            if d.get("disposition") not in DUE_OPEN:
                final[n][key] = done[key] = d
            else:
                waits.append((n, key, d))
    kept = []
    for n, key, d in reversed(waits):  # the newer side first, so that its copy counts where the run is the same
        if key in done:
            continue
        news = {c for k, x in final[1 - n].items() if k not in final[n] for c in _lead_ids(x)}
        ids = _lead_ids(d)
        if ids and ids <= news:
            continue
        if ids & news and any(m != n and (x["id"] == d["id"] or ids & _lead_ids(x)) for m, _, x in waits):
            d = {**d, "cves": [c for c in d["cves"] if c not in news], **({"facts": {c: f for c, f in d["facts"].items() if c not in news}} if "facts" in d else {})}
        kept.append(d)
    kept = [dict(d) for d in done.values()] + join_open(kept)
    kept.sort(key=lambda d: str(d["id"]))
    return sorted(kept, key=lambda d: str(d.get("run_id") or d.get("first_day") or ""), reverse=True)


def join_kev(a: dict | None, b: dict | None) -> dict:
    """The `kev` block of two sides: the newer read of the catalogue wins, and a CVE that only the store of the other
    side names keeps its date."""
    old, new = sorted((a or {}, b or {}), key=lambda x: str(x.get("read_at") or ""))
    listed = {**(old.get("listed") or {}), **(new.get("listed") or {})}
    return {"read_at": new.get("read_at"), "listed": {c: listed[c] for c in sorted(listed, key=lambda c: tuple(int(x) for x in c.split("-")[1:3]))}}


LIST_CURSOR = ("from", "commit", "commit_date")  # where the read of the CVE list stands, beside its time


def join_sources(newer: dict, older: dict) -> tuple[dict, dict]:
    """`sources` and `cursor` of two sides, source by source: the later good read with its cursor, and what the later
    attempt said. A cloud fire cannot read GitHub, so its later read of the CVE list must not take the watch's away."""
    def tried(side: dict, name: str) -> tuple:
        said = side["sources"][name]
        at = said.get("read_at") if said.get("ok") else max([side.get("last_read") or "", *(r.get("at") or "" for r in side.get("reads") or [])])
        return str(at or ""), bool(said.get("ok"))

    sides = [{**side, "sources": side.get("sources") or {}, "cursor": side.get("cursor") or {}} for side in (newer, older)]
    sources, cursor = {}, {**sides[1]["cursor"], **sides[0]["cursor"]}
    if unread := {c: x for side in reversed(sides) for c, x in (side["cursor"].get("unread") or {}).items()}:
        cursor["unread"] = unread  # a record that either side could not read is asked for again
    for name in dict.fromkeys((*sides[0]["sources"], *sides[1]["sources"])):
        have = [side for side in sides if isinstance(side["sources"].get(name), dict)]
        if not have:
            continue
        good = max(have, key=lambda side: str(side["sources"][name].get("read_at") or ""))
        read_at = good["sources"][name].get("read_at")
        said = max(have, key=lambda side: tried(side, name))["sources"][name]
        sources[name] = {**{k: v for k, v in said.items() if k != "unread_since" or not read_at}, "read_at": read_at}
        if read_at:
            cursor.update({k: good["cursor"][k] for k in (name, *(LIST_CURSOR if name == "cve-list" else ())) if k in good["cursor"]})
    return sources, cursor


def merge_cve_stream(base_text, ours_text, theirs_text) -> str:
    """state/cve_stream.json, written by a fire's `vuln.py stream-close` and by `vuln.py watch`. The side that read
    the CVE list later says what was read and not seen, unless it has an older `version`: such a side wrote no rows
    for what it read, so the cursor of the other one stands and the next fire reads it again.
    With one version, each source keeps its later good read (`join_sources`). The leads of both sides stay, by run and
    lead id, and one with a disposition wins over the same one without. A CVE that waits for a fire on one side waits on, unless the
    other side decided it and this one did not know. The base holds nothing the two sides do not."""
    ours = _load_json(ours_text, "cve_stream ours")
    theirs = _load_json(theirs_text, "cve_stream theirs")
    if not isinstance(ours, dict) or not isinstance(theirs, dict):
        raise MergeError("cve_stream: one side is missing or empty")
    age = lambda side: (int(side.get("version") or 1), str(side.get("last_read") or ""))  # noqa: E731
    newer, older = (theirs, ours) if age(theirs) > age(ours) else (ours, theirs)
    leads: dict = {}
    final = lambda lead: lead.get("disposition") not in (None, "", "dropped:carried")  # noqa: E731
    decided: dict = {id(older): {}, id(newer): {}}
    for side in (older, newer):
        for lead in side.get("leads") or []:
            if not isinstance(lead, dict) or not lead.get("run_id") or not lead.get("id"):
                raise MergeError("cve_stream: a lead without a run_id or an id")
            key = (str(lead["run_id"]), str(lead["id"]))
            if final(lead):
                decided[id(side)][key] = lead
            if key not in leads or lead.get("disposition") or not leads[key].get("disposition"):
                leads[key] = lead
    waits, since, settled = set(), {}, set()
    for side, other in ((older, newer), (newer, older)):
        carry = side.get("carried_over") if isinstance(side.get("carried_over"), dict) else {}
        news = {c for key, lead in decided[id(other)].items() if key not in decided[id(side)] for c in _lead_ids(lead)}
        ids = set(carry.get("ids") or [])
        settled |= ids & news
        waits |= ids - news
        since.update(carry.get("since") or {})
    waits -= settled
    open_ones = sorted((k for k, lead in leads.items() if not final(lead)), reverse=True)
    seen: set = set()
    for key in open_ones:  # the newest open copy of a lead is enough
        ids = _lead_ids(leads[key])
        if ids and ids <= settled | seen:
            del leads[key]
        seen |= ids
    order = sorted(leads, key=lambda k: k[1])
    order.sort(key=lambda k: k[0], reverse=True)  # the newest run first, as `stream-close` writes them
    out = {**newer, "leads": [leads[k] for k in order]}
    if waits != set((newer.get("carried_over") or {}).get("ids") or []):  # leads are counted in the file, ids here: nobody knows the groups of the other side
        out["carried_over"] = {"count": len(waits), "ids": sorted(waits), "since": {c: since[c] for c in sorted(waits) if c in since}}
    if age(newer)[0] == age(older)[0]:
        out.update({k: v for k, v in zip(("sources", "cursor"), join_sources(newer, older)) if k in ours or k in theirs})
    out.pop("unknown_vendors", None)  # until version 1: every flaw is a row now
    if "due" in ours or "due" in theirs:
        out["due"] = join_due(newer.get("due"), older.get("due"))
    for key, join in (("reads", join_reads), ("kev", join_kev)):
        if older.get(key) or newer.get(key):
            out[key] = join(older.get(key), newer.get(key))
    return _json_dump(out, _json_style(ours_text))


HISTORY_ORDER = {"lead": 0, "returned": 0, "admitted": 0, "exploited": 1, "weaker": 1, "dropped": 2}
CVE_RE = re.compile(r"CVE-(\d{4})-(\d+)")


def id_order(name: str) -> tuple:
    """CVE ids by year and number, then the advisories of GitHub without a CVE id."""
    m = CVE_RE.fullmatch(name)
    return (0, int(m[1]), int(m[2]), "") if m else (1, 0, 0, name)


def merge_cve_history(base_text, ours_text, theirs_text) -> str:
    """state/cve_history.jsonl: one CVE a line. Events only ever get added, so the union of both sides is the
    whole truth. Two sides with the same run and kind hold the same event, the copy with facts stays. A watch and a
    fire that raised the same flaw with no drop between them leave the fire's event. Two `weaker` events in a row are
    two facts (a listing taken back, then an exploit tag): they are one only with the same reason on the same day."""
    out: dict = {}
    for side, text in (("ours", ours_text), ("theirs", theirs_text)):
        for n, line in enumerate((text or "").split("\n"), 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                for e in row["events"]:
                    key = (str(e["run"]), str(e["what"]))
                    HISTORY_ORDER[e["what"]], e["at"]  # another shape stops the merge here
                    had = out.setdefault(row["id"], {}).get(key)
                    if had is None or not had.get("facts") and e.get("facts"):
                        out[row["id"]][key] = e
            except (ValueError, KeyError, TypeError, AttributeError) as exc:
                raise MergeError(f"cve_history {side}: line {n} cannot be read ({exc})") from exc
    order = lambda e: (e["at"], HISTORY_ORDER[e["what"]], e["run"])  # noqa: E731
    for events in out.values():  # a fire and a watch that did not know of each other both raised the flaw: once is enough
        row = sorted(events.items(), key=lambda x: order(x[1]))
        for (k1, a), (k2, b) in zip(row, row[1:]):
            watch = [k for k in (k1, k2) if k[0].endswith("-watch")]
            same = a["what"] != "weaker" or (a.get("why"), str(a["at"])[:10]) == (b.get("why"), str(b["at"])[:10])
            if a["what"] == b["what"] != "dropped" and len(watch) == 1 and same:
                events.pop(watch[0], None)
    rows = ({"id": c, "events": sorted(out[c].values(), key=order)} for c in sorted(out, key=id_order))
    return "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows)


# --- state/cves/: one row a CVE ----------------------------------------------

ROW_KEYS = ("id", "pub", "seen", "mod", "vendor", "product", "more", "title", "score", "way", "exploited", "poc", "auto", "impact",
            "ref", "src", "known", "rule", "rule_at", "same_as", "gone", "no_action")  # the order they are written in
ROW_MARKS = {"src": ("cve", "kev", "epss", "euvd", "msrc", "github"), "poc": ("cisa", "cna", "ref"), "by": ("kev", "cisa", "euvd", "msrc"), "ghsa": ()}
ROW_UNITS = (("vendor", "product", "more", "known"), ("score", "way"))  # what belongs together moves together
ROW_JOINED = ("id", "mod", "seen", "src", "poc", "ghsa", "exploited", "rule", "rule_at", "same_as", "gone", "no_action")


def _joined(name: str, *lists) -> list:
    words, known = {w for part in lists for w in part or ()}, ROW_MARKS[name]
    return [w for w in known if w in words] + sorted(words - set(known))


def in_shape(row: dict) -> dict:
    return {k: row[k] for k in dict.fromkeys((*ROW_KEYS, *sorted(row))) if row.get(k) not in (None, [], {})}


def join_row(base: dict | None, a: dict, b: dict) -> dict:
    """One row out of two, the same whichever side is ours."""
    row, was = {"id": a["id"]}, base or {}
    mods = str(a.get("mod") or ""), str(b.get("mod") or "")
    row["mod"] = max(mods) or None
    text = [k for k in dict.fromkeys((*ROW_KEYS, *sorted({*a, *b}))) if k not in ROW_JOINED]
    units = [*ROW_UNITS] + [(k,) for k in text if not any(k in u for u in ROW_UNITS)]
    for unit in units:
        x, y, z = ({k: side[k] for k in unit if side.get(k) is not None} for side in (a, b, was))
        if mods[0] != mods[1]:
            pick, other = (x, y) if mods[0] > mods[1] else (y, x)
        elif base is not None and z in (x, y):  # one day, and one side did not move
            pick, other = (y, x) if x == z else (x, y)
        else:
            pick, other = sorted((x, y), key=lambda v: (bool(v), json.dumps(v, sort_keys=True)), reverse=True)
        if unit == ("title",) and base is not None and pick == z:
            pick = other  # the later record did not touch the words, the other side made them again (`vuln.py titles`)
        if "score" in unit and not pick.get("score") and (other.get("score") or [None])[-1] == "euvd":
            pick = other  # a mark of EUVD, not a word of the record's author
        row.update(pick)
    for key in ("src", "poc", "ghsa"):
        row[key] = _joined(key, a.get(key), b.get(key))
    hits = [side["exploited"] for side in (a, b) if side.get("exploited")]
    if hits:
        since = [h["since"] for h in hits if h.get("since")]
        row["exploited"] = {**{k: v for h in sorted(hits, key=lambda h: json.dumps(h, sort_keys=True)) for k, v in h.items()},
                            "by": _joined("by", *(h.get("by") for h in hits)), **({"since": min(since)} if since else {})}
    for key in ("seen", "gone", "same_as"):
        row[key] = min((side[key] for side in (a, b) if side.get(key)), default=None)
    # Microsoft's word that nobody has to act: one side is enough, unless the newer side took it back
    newer = [side for side, mod in ((a, mods[0]), (b, mods[1])) if mod == max(mods)]
    taken_back = was.get("no_action") and any(not side.get("no_action") for side in newer)
    row["no_action"] = True if (a.get("no_action") or b.get("no_action")) and not taken_back else None
    # the name of the rule it met first. When both say the same day, the first name by the alphabet, so that both orders give the same bytes
    met = min(((str(side.get("rule_at") or "9999"), str(side["rule"])) for side in (a, b) if side.get("rule")), default=None)
    if met:
        row.update(rule=met[1], rule_at=None if met[0] == "9999" else met[0])
    return in_shape(row)


def _rows(text: str | None, side: str) -> dict:
    out: dict = {}
    for n, line in enumerate((text or "").split("\n"), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            hit = row.get("exploited") or {}
            if not re.fullmatch(r"CVE-\d{4}-\d+|GHSA(?:-\w+)+", row["id"]) \
                    or not all(isinstance(x or [], list) for x in (row.get("src"), row.get("poc"), hit.get("by"), row.get("score"))):
                raise ValueError("another shape")
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            raise MergeError(f"cve rows {side}: line {n} cannot be read ({exc})") from exc
        out[row["id"]] = join_row(None, out[row["id"]], row) if row["id"] in out else row
    return out


def merge_cve_rows(base_text, ours_text, theirs_text) -> str:
    """One file under state/cves/. No side ever removes a row, so the union of the ids is the whole truth."""
    base, ours, theirs = _rows(base_text, "base"), _rows(ours_text, "ours"), _rows(theirs_text, "theirs")
    rows = (join_row(base.get(i), ours[i], theirs[i]) if i in ours and i in theirs else in_shape(ours.get(i) or theirs[i])
            for i in sorted({*ours, *theirs}, key=id_order))
    return "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows)


# --- state/cve_facts/: the facts of a CVE, one line each ------------------------

FACT_KEYS = ("id", "cvss", "kev", "links", "affected", "cut", "unstated")  # the order they are written in


def facts_shape(line: dict) -> dict:
    """The keys of a facts line in their order, without those that have no value. What stands inside a key stays as it is."""
    return {k: line[k] for k in dict.fromkeys((*FACT_KEYS, *sorted(line))) if line.get(k) not in (None, "", [], {})}


def facts_line(line: dict) -> str:
    """One line of a file under state/cve_facts/, as the writer and a merge both write it."""
    return json.dumps(facts_shape(line), ensure_ascii=False, separators=(",", ":")) + "\n"


def _fact_lines(text: str | None, side: str, report: list | None = None) -> dict:
    """The lines of one side by id. A line that cannot be read is left out and reported, as the writer of the store leaves
    it out: the facts never hold up a merge, and so never a row or a publish. Its row is then owed a line, which
    `python3 tools/vuln.py check` names until a read writes it again."""
    out, bad = {}, []
    for n, raw in enumerate((text or "").split("\n"), 1):
        if not raw.strip():
            continue
        try:
            line = json.loads(raw)
            if not re.fullmatch(r"CVE-\d{4}-\d+|GHSA(?:-\w+)+", line["id"]):
                raise ValueError("another shape")
        except (ValueError, KeyError, TypeError, RecursionError):
            bad.append(n)
            continue
        out[line["id"]] = facts_line(line)
    if bad and report is not None:
        report.append(f"cve facts {side}: {len(bad)} line{'' if len(bad) == 1 else 's'} that cannot be read left out (line {bad[0]}{' and others' if len(bad) > 1 else ''}). "
                      "The rows stay, and `python3 tools/vuln.py check` names a row that is owed a line")
    return out


def merge_cve_facts(base_text, ours_text, theirs_text, report: list | None = None) -> str:
    """One file under state/cve_facts/. A line is one unit: the facts of one record belong together, and no key of it is
    joined with the other side's. No side ever removes a line, so the union of the ids is the whole truth. A line that one
    side left as the base has it is the other side's. Of two lines that both changed, the longer one stays and then the
    later one by the alphabet: a record mostly gains statements, and both orders must give the same bytes. So a line can
    keep a statement that its author took back, when one side read the record before that and the other after: a line has
    no date to decide by. The next read that makes the row again makes the line again from the record."""
    base, ours, theirs = _fact_lines(base_text, "base"), _fact_lines(ours_text, "ours", report), _fact_lines(theirs_text, "theirs", report)

    def pick(i: str) -> str:
        a, b = ours.get(i), theirs.get(i)
        if a is None or b is None or a == b:
            return a or b
        if base.get(i) in (a, b):
            return b if base[i] == a else a
        return max(a, b, key=lambda x: (len(x.encode("utf-8")), x))
    return "".join(pick(i) for i in sorted({*ours, *theirs}, key=id_order))


MERGERS = {
    "state/cve_stream.json": merge_cve_stream,
    "state/cve_history.jsonl": merge_cve_history,
    "state/threat_model.json": merge_threat_state,
    "state/cves_seen.json": merge_cves_seen,
    "sources/sources.json": merge_sources,
    "state/source_health.json": merge_source_health,
    "entities/registry.yaml": merge_registry,
    "state/coverage_backlog.md": merge_backlog,
    "state/legacy_review.json": merge_legacy_review,
    "state/watch_snapshots.json": merge_watch_snapshots,
    "state/audit_results.json": merge_audit_results,
    "state/claim_readings.json": merge_claim_readings,
    "state/threat_memory.json": merge_threat_memory,
}


def mergeable(path: str) -> bool:
    return path in MERGERS or bool(THREAT_RECORD_RE.fullmatch(path) or CVE_ROWS_RE.fullmatch(path) or CVE_FACTS_RE.fullmatch(path))


def merge_path(path: str, base: str | None, ours: str, theirs: str, report: list) -> str:
    if THREAT_RECORD_RE.fullmatch(path):
        return merge_threat_record(base, ours, theirs, report)
    if CVE_ROWS_RE.fullmatch(path):
        return merge_cve_rows(base, ours, theirs)
    if CVE_FACTS_RE.fullmatch(path):
        return merge_cve_facts(base, ours, theirs, report)
    fn = MERGERS.get(path)
    if fn is None:
        raise MergeError(f"{path}: no structured merger for this path")
    if fn is merge_registry:
        return fn(base, ours, theirs, report)
    return fn(base, ours, theirs)


# ---------------------------------------------------------------------------
# git integration
# ---------------------------------------------------------------------------

def _git(*args, check=True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True, check=check)


def _stage(path: str, n: int) -> str | None:
    proc = _git("show", f":{n}:{path}", check=False)
    return proc.stdout if proc.returncode == 0 else None


def cmd_resolve() -> int:
    conflicted = [p for p in _git("diff", "--name-only", "--diff-filter=U").stdout.splitlines() if p]
    if not conflicted:
        if not any(_git("rev-parse", "-q", "--verify", ref, check=False).returncode == 0
                   for ref in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REBASE_HEAD", "REVERT_HEAD")):
            # `git merge` can refuse to start (a changed file it would overwrite). A 0 here
            # sent the caller on to `git commit`, and the merge that never ran read as done.
            print("merge_state: no conflicted paths and no merge in progress: read what `git merge` said")
            return 1
        print("merge_state: no conflicted paths")
        return 0
    unresolved = []
    for path in conflicted:
        if not mergeable(path):
            unresolved.append(path)
            continue
        base, ours, theirs = _stage(path, 1), _stage(path, 2), _stage(path, 3)
        if (ours is None) != (theirs is None) and THREAT_RECORD_RE.fullmatch(path) and _threat_deletion_stands(base, ours or theirs):
            _git("rm", "-q", "-f", "--", path)
            print(f"merge_state: NOTE {path} was deleted by its owner and only added to on the other side: it stays deleted")
            continue
        if ours is None or theirs is None:
            unresolved.append(path)
            print(f"merge_state: {path}: a side is missing (added/deleted conflict); left unresolved")
            continue
        report: list = []
        try:
            merged = merge_path(path, base, ours, theirs, report)
        except MergeError as exc:
            unresolved.append(path)
            print(f"merge_state: {path}: {exc}; left unresolved")
            continue
        (ROOT / path).write_text(merged, encoding="utf-8")
        _git("add", "--", path)
        for line in report:
            print(f"merge_state: NOTE {line}")
        print(f"merge_state: {path}: merged structurally")
    if unresolved:
        print("merge_state: unresolved paths:")
        for p in unresolved:
            print(f"  {p}")
        return 1
    return 0


def cmd_merge(path: str, base: str, ours: str, theirs: str, out: str | None) -> int:
    read = lambda p: Path(p).read_text(encoding="utf-8") if p and os.path.exists(p) else None  # noqa: E731
    report: list = []
    try:
        merged = merge_path(path, read(base), read(ours), read(theirs), report)
    except MergeError as exc:
        print(f"merge_state: {exc}", file=sys.stderr)
        return 1
    for line in report:
        print(f"merge_state: NOTE {line}", file=sys.stderr)
    if out:
        Path(out).write_text(merged, encoding="utf-8")
    else:
        sys.stdout.write(merged)
    return 0


# ---------------------------------------------------------------------------
# self-test
# ---------------------------------------------------------------------------

def _selftest_resolve(path: str, base: str | None, ours: str, theirs: str) -> str:
    """A real conflict on `path` in a repository of its own, resolved by `cmd_resolve`. Returns the file as it is staged, or what went
    wrong. Without a `base` both sides make the file, as two reads of one day do."""
    global ROOT
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(name, None)
    before, here = ROOT, os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        def git(*args):
            return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false", *args], cwd=d, env=env, capture_output=True, text=True)

        def put(text: str, message: str):
            (Path(d) / path).parent.mkdir(parents=True, exist_ok=True)
            (Path(d) / path).write_text(text, encoding="utf-8")
            git("add", "-A")
            return git("commit", "-qm", message)
        if git("init", "-q", "-b", "main").returncode or git("commit", "-q", "--allow-empty", "-m", "first").returncode or base is not None and put(base, "base").returncode:
            return "git could not make the repository"
        git("checkout", "-q", "-b", "side")
        put(theirs, "theirs")
        git("checkout", "-q", "main")
        put(ours, "ours")
        if git("merge", "--no-edit", "side").returncode == 0:
            return "git merged the file without a conflict"
        saved = dict(os.environ)
        try:
            ROOT = Path(d)
            os.chdir(d)
            os.environ.clear()
            os.environ.update(env)
            with open(os.devnull, "w") as quiet:
                out, sys.stdout = sys.stdout, quiet
                try:
                    code = cmd_resolve()
                finally:
                    sys.stdout = out
        finally:
            ROOT = before
            os.chdir(here)
            os.environ.clear()
            os.environ.update(saved)
        staged = git("show", f":0:{path}")
        return staged.stdout if code == 0 and staged.returncode == 0 else f"resolve ended with {code}: {staged.stderr}"


def _selftest() -> int:
    failures = []

    def check(cond, msg):
        if not cond:
            failures.append(msg)

    # cve_stream: two fires, or a fire that disposed of the leads another branch still shows open
    lead = lambda run, n, done: {"run_id": run, "id": n, "disposition": done}  # noqa: E731
    one = {"version": 1, "last_read": "2026-12-26T04:00:00Z", "status": "ok", "holes": ["a"], "sources": {"kev": {"ok": False, "read_at": None}}, "carried_over": {"count": 1, "ids": ["CVE-2099-10009"]},
           "unknown_vendors": [], "leads": [lead("2026-12-26T0355Z-intel", "L01", None), lead("2026-12-26T0355Z-intel", "L02", None), lead("2026-12-25T0355Z-intel", "L01", "dropped:gate")]}
    two = {**one, "last_read": "2026-12-27T04:00:00Z", "holes": ["b"], "sources": {"kev": {"ok": True, "read_at": "2026-12-27T04:00:00Z"}}, "carried_over": {"count": 0, "ids": []}, "unknown_vendors": [{"day": "2026-12-27", "vendor": "X", "count": 1}],
           "leads": [lead("2026-12-27T0355Z-intel", "L01", None), lead("2026-12-26T0355Z-intel", "L01", "entry:2026-12-26/a")]}
    d2 = lambda x: json.dumps(x, indent=1) + "\n"  # noqa: E731
    for a, b in ((one, two), (two, one)):
        got = json.loads(merge_cve_stream(None, d2(a), d2(b)))
        check([(r["run_id"][:10], r["id"], r["disposition"]) for r in got["leads"]]
              == [("2026-12-27", "L01", None), ("2026-12-26", "L01", "entry:2026-12-26/a"), ("2026-12-26", "L02", None), ("2026-12-25", "L01", "dropped:gate")]
              and {k: v for k, v in got.items() if k not in ("leads", "carried_over")} == {k: v for k, v in two.items() if k not in ("leads", "carried_over", "unknown_vendors")}
              and got["carried_over"]["ids"] == ["CVE-2099-10009"],
              "cve_stream: the later read gives the scalars, the leads of both sides stay, a disposition wins")
    for broken in ("", "[]", d2({"leads": [{"id": "L01"}], "last_read": ""})):
        try:
            merge_cve_stream(None, d2(one), broken)
            check(False, "cve_stream: a broken side must not merge")
        except MergeError:
            check(True, "cve_stream: a broken side is refused")

    # a fire decided what a watch raised from the same cursor: nothing decided waits, nothing open is lost
    cve = lambda run, n, done, *ids: {**lead(run, n, done), "cves": [{"id": c} for c in ids]}  # noqa: E731
    fire = {**one, "last_read": "2026-12-26T09:00:00Z", "carried_over": {"count": 1, "ids": ["CVE-2099-3"], "since": {"CVE-2099-3": "2026-12-26T0855Z-intel"}},
            "reads": [{"at": "2026-12-26T09:00:00Z", "by": "f", "read": 1}], "unknown_vendors": [{"day": "2026-12-26", "vendor": "X", "count": 1, "cves": ["CVE-2099-8"]}],
            "leads": [cve("2026-12-26T0855Z-intel", "L01", "dropped:gate", "CVE-2099-1"), cve("2026-12-26T0855Z-intel", "L02", "dropped:carried", "CVE-2099-3")]}
    look = {**one, "last_read": "2026-12-26T10:17:00Z", "carried_over": {"count": 2, "ids": ["CVE-2099-1", "CVE-2099-2"], "since": {"CVE-2099-1": "2026-12-26T1017Z-watch", "CVE-2099-2": "2026-12-26T1017Z-watch"}},
            "reads": [{"at": "2026-12-26T10:17:00Z", "by": "w", "read": 2}], "unknown_vendors": [{"day": "2026-12-26", "vendor": "X", "count": 2, "cves": ["CVE-2099-8", "CVE-2099-9"]}],
            "leads": [cve("2026-12-26T1017Z-watch", "W01", None, "CVE-2099-1"), cve("2026-12-26T1017Z-watch", "W02", None, "CVE-2099-2")]}
    for a, b in ((fire, look), (look, fire)):
        got = json.loads(merge_cve_stream(None, d2(a), d2(b)))
        check(got["carried_over"] == {"count": 2, "ids": ["CVE-2099-2", "CVE-2099-3"], "since": {"CVE-2099-2": "2026-12-26T1017Z-watch", "CVE-2099-3": "2026-12-26T0855Z-intel"}},
              f"cve_stream: a decided CVE waits no longer: {got['carried_over']}")
        check([x["id"] for x in got["leads"]] == ["W02", "L01", "L02"] and [r["by"] for r in got["reads"]] == ["w", "f"] and "unknown_vendors" not in got, f"cve_stream: {got['leads']}")
    k1, k2 = {"read_at": "2026-12-26T04:00:00Z", "listed": {"CVE-2099-10": "2026-12-01", "CVE-2099-9": "2026-12-02"}}, {"read_at": "2026-12-26T09:00:00Z", "listed": {"CVE-2099-9": "2026-12-03", "CVE-2098-1": "2026-12-04"}}
    for x, y in ((k1, k2), (k2, k1)):  # the later stream read has the older or the newer catalogue
        got = json.loads(merge_cve_stream(None, d2({**fire, "kev": x}), d2({**look, "kev": y})))["kev"]
        check(got == {"read_at": k2["read_at"], "listed": {"CVE-2098-1": "2026-12-04", "CVE-2099-9": "2026-12-03", "CVE-2099-10": "2026-12-01"}} and list(got["listed"]) == ["CVE-2098-1", "CVE-2099-9", "CVE-2099-10"], f"cve_stream: kev: {got}")
    check(json.loads(merge_cve_stream(None, d2({**fire, "kev": k1}), d2(look)))["kev"]["read_at"] == k1["read_at"], "cve_stream: a kev block of one side stays")
    # a flaw that both sides know as dropped came back on one side: it waits
    again = {**fire, "last_read": "2026-12-26T12:00:00Z", "carried_over": {"count": 1, "ids": ["CVE-2099-1"], "since": {}}}
    check(json.loads(merge_cve_stream(None, d2(fire), d2(again)))["carried_over"]["ids"] == ["CVE-2099-1", "CVE-2099-3"], "cve_stream: a flaw that came back stays")

    # cve_history: the union, whichever side is ours, and the copy with facts
    ev = lambda at, run, what, had=None: {"at": at, "run": run, "what": what, "why": "gate", "note": "", "facts": had}  # noqa: E731
    text = lambda rows: "".join(json.dumps({"id": c, "events": e}) + "\n" for c, e in rows.items())  # noqa: E731
    h1 = text({"CVE-2099-10": [ev("2026-12-25T04:00Z", "a", "lead"), ev("2026-12-25T05:00Z", "a", "dropped")], "CVE-2099-9": [ev("2026-12-25T05:00Z", "a", "dropped", {"kev": None})]})
    h2 = text({"CVE-2099-10": [ev("2026-12-26T04:00Z", "b", "returned")], "CVE-2099-9": [ev("2026-12-25T05:00Z", "a", "dropped")]})
    m1 = merge_cve_history(None, h1, h2)
    check(m1 == merge_cve_history(h1, h2, h1) and [json.loads(x)["id"] for x in m1.splitlines()] == ["CVE-2099-9", "CVE-2099-10"], f"cve_history: order and sides: {m1}")
    check([e["what"] for e in json.loads(m1.splitlines()[1])["events"]] == ["lead", "dropped", "returned"] and json.loads(m1.splitlines()[0])["events"][0]["facts"] == {"kev": None}, f"cve_history: events: {m1}")
    for fire_at in ("2026-12-26T04:00Z", "2026-12-26T03:40Z", "2026-12-26T05:10Z"):  # the same minute, before, after
        w = [ev("2026-12-20T05:00Z", "a", "dropped"), ev("2026-12-26T04:00Z", "2026-12-26T0400Z-watch", "returned")]
        f = [w[0], ev(fire_at, "b", "returned"), ev("2026-12-26T06:00Z", "b", "dropped")]
        both = [merge_cve_history(None, text({"CVE-2099-1": x}), text({"CVE-2099-1": y})) for x, y in ((w, f), (f, w))]
        check(both[0] == both[1] and [(e["run"], e["what"]) for e in json.loads(both[0])["events"]] == [("a", "dropped"), ("b", "returned"), ("b", "dropped")], f"cve_history: one return, not two: {both[0]}")
    late = [ev("2026-12-26T06:00Z", "b", "lead"), ev("2026-12-26T07:00Z", "b", "dropped"), ev("2026-12-27T04:00Z", "2026-12-27T0400Z-watch", "returned")]
    check(len(json.loads(merge_cve_history(None, text({"CVE-2099-1": late}), text({"CVE-2099-1": late[:2]})))["events"]) == 3, "cve_history: a watch after a drop stays")
    try:
        merge_cve_history(None, h1, "{half")
        check(False, "cve_history: a broken side must not merge")
    except MergeError:
        check(True, "cve_history: a broken side is refused")

    # cve_history: a status that became weaker is an event like the others, and a watch and a fire that both saw it leave one
    wk = lambda run: {**ev("2026-12-26T04:00Z", run, "weaker"), "why": "kev-removed"}  # noqa: E731
    both = [merge_cve_history(None, text({"CVE-2099-1": x}), text({"CVE-2099-1": y})) for x, y in (([wk("2026-12-26T0400Z-watch")], [wk("b")]), ([wk("b")], [wk("2026-12-26T0400Z-watch")]))]
    check(both[0] == both[1] and [(e["run"], e["what"], e["why"]) for e in json.loads(both[0])["events"]] == [("b", "weaker", "kev-removed")], f"cve_history: weaker: {both[0]}")
    two = [{**ev("2026-12-25T12:00Z", "2026-12-25T1200Z-watch", "weaker"), "why": "kev-removed"}, {**ev("2026-12-28T03:55Z", "2026-12-28T0355Z-intel", "weaker"), "why": "no-public-exploit"}]
    for name, pair in (("another reason on another day", two), ("another reason on the same day", [two[0], {**two[1], "at": "2026-12-25T13:00Z"}]),
                       ("the same reason on another day", [two[0], {**two[1], "why": "kev-removed"}])):
        whole, sides = text({"CVE-2099-1": pair}), [text({"CVE-2099-1": [x]}) for x in pair]
        got = [merge_cve_history(*x) for x in ((whole, whole, whole), (None, *sides), (None, *sides[::-1]), (sides[0], whole, sides[0]), (sides[1], sides[1], whole))]
        check(len(set(got)) == 1 and [(e["run"], e["why"]) for e in json.loads(got[0])["events"]] == [(e["run"], e["why"]) for e in pair], f"cve_history: two weaker events, {name}, are two facts: {got[0]}")
    try:
        merge_cve_history(None, h1, text({"CVE-2099-1": [ev("2026-12-26T04:00Z", "b", "no-such-kind")]}))
        check(False, "cve_history: an unknown kind of event must not merge")
    except MergeError:
        pass

    # cve_facts: the union by id, a line is one unit, and the same bytes whichever side is ours
    fl = lambda i, **k: facts_line({"id": i, **k})  # noqa: E731
    sc = lambda n: [{"score": n, "version": "3.1", "by": "cna"}]  # noqa: E731
    fpath = "state/cve_facts/2026/2026-12-30.jsonl"
    f0 = fl("CVE-2099-9", unstated=["cvss", "affected"]) + fl("CVE-2099-10", cvss=sc(5.0), unstated=["affected"])
    fa = fl("CVE-2099-9", cvss=sc(7.5), unstated=["affected"]) + fl("CVE-2099-10", cvss=sc(5.0), unstated=["affected"]) + fl("CVE-2099-11", unstated=["cvss", "affected"])
    fb = fl("CVE-2098-1", unstated=["cvss", "affected"]) + fl("CVE-2099-9", cvss=sc(7.5), kev={"added": "2026-12-20", "due": "2027-01-10"}, unstated=["affected"]) + fl("CVE-2099-10", cvss=sc(9.8), unstated=["affected"])
    fm = merge_path(fpath, f0, fa, fb, [])
    got = {json.loads(x)["id"]: json.loads(x) for x in fm.splitlines()}
    check(fm == merge_path(fpath, f0, fb, fa, []) and merge_path(fpath, None, fa, fb, []) == merge_path(fpath, None, fb, fa, []), f"cve_facts: both directions, with a base and without: {fm}")
    check(list(got) == ["CVE-2098-1", "CVE-2099-9", "CVE-2099-10", "CVE-2099-11"], f"cve_facts: the union in the order of the ids: {list(got)}")
    check(got["CVE-2099-10"]["cvss"][0]["score"] == 9.8, "cve_facts: a line that one side left alone is the other side's")
    check(got["CVE-2099-9"] == json.loads(fb.splitlines()[1]), "cve_facts: of two changed lines one stays whole, the longer one")
    check(merge_path(fpath, fa, fa, fa, []) == fa and list(json.loads(fa.splitlines()[0])) == ["id", "cvss", "unstated"], "cve_facts: the same bytes, the keys in their order")
    check(mergeable(fpath) and mergeable("state/cve_facts/older/2024-03.jsonl") and not mergeable("state/cve_facts/2026/notes.jsonl"), "cve_facts: the paths")
    for torn in ("{half\n", '{"id":"no id"}\n', "<<<<<<< ours\n", '{"id":"CVE-2099-9","cvss":\n'):  # a line nobody can read costs that line and never the merge
        said, back = [], []
        one, other = merge_path(fpath, f0, fa, fb + torn, said), merge_path(fpath, f0, fb + torn, fa, back)
        check(one == other == fm and len(said) == len(back) == 1 and "1 line that cannot be read left out" in said[0], f"cve_facts: a damaged line is left out and reported, both directions: {said}")
    said = []
    check(merge_path(fpath, f0, fa, fb.replace('{"id":"CVE-2099-10",', '{"id":"CVE-2099-10" oops', 1), said) == fm.replace('"score":9.8', '"score":5.0') and said, "cve_facts: the line of the other side stands where one side's is damaged")
    check(merge_path(fpath, "{half", "{half", fa, []) == fa and merge_path(fpath, None, "\x00\x01", "{", []) == "", "cve_facts: a side with nothing to read gives the other side's lines")
    check(_selftest_resolve(fpath, f0, fa, fb) == fm, "cve_facts: `resolve` merges a conflicted file of the store and stages it")
    check(_selftest_resolve(fpath, f0, fb, fa) == fm, "cve_facts: `resolve` gives the same bytes with the sides exchanged")
    check(_selftest_resolve(fpath, None, fa, fb) == merge_path(fpath, None, fa, fb, []), "cve_facts: `resolve` merges a file that both sides made")

    # cves_seen: both sides add different CVEs, one bumps last_seen.
    base = {"cves": [{"id": "CVE-1", "first_seen": "2026-01-01", "last_seen": "2026-01-01", "title": "a", "primary_source_url": "u"}],
            "last_updated": "2026-01-01", "schema_version": 1}
    ours = json.loads(json.dumps(base))
    ours["cves"].append({"id": "CVE-2", "first_seen": "2026-01-02", "last_seen": "2026-01-02", "title": "b", "primary_source_url": "u2"})
    ours["cves"][0]["last_seen"] = "2026-01-03"
    theirs = json.loads(json.dumps(base))
    theirs["cves"].append({"id": "CVE-3", "first_seen": "2026-01-02", "last_seen": "2026-01-02", "title": "c", "primary_source_url": "u3"})
    theirs["cves"][0]["title"] = "a-better"
    d = lambda o: json.dumps(o, indent=1, sort_keys=True) + "\n"  # noqa: E731
    merged = json.loads(merge_cves_seen(d(base), d(ours), d(theirs)))
    ids = [c["id"] for c in merged["cves"]]
    check(ids == ["CVE-1", "CVE-2", "CVE-3"], f"cves union/sort: {ids}")
    check(merged["cves"][0]["last_seen"] == "2026-01-03", "cves last_seen max")
    check(merged["cves"][0]["title"] == "a-better", "cves one-sided title change")
    # removal on one side, untouched on the other → removed
    ours2 = json.loads(json.dumps(base)); ours2["cves"] = []
    merged2 = json.loads(merge_cves_seen(d(base), d(ours2), d(base)))
    check(merged2["cves"] == [], "cves one-sided removal")

    # sources: notes appended on both sides, date max, field changed on one side.
    sb = {"sources": [{"id": "s1", "notes": "n0", "last_successful_fetch": "2026-01-01", "url": "https://a"}], "last_updated": "x"}
    so = json.loads(json.dumps(sb)); so["sources"][0]["notes"] = "n0 | ours note"; so["sources"][0]["last_successful_fetch"] = "2026-01-05"
    st = json.loads(json.dumps(sb)); st["sources"][0]["notes"] = "n0 | theirs note"; st["sources"][0]["url"] = "https://b"
    st["sources"].append({"id": "s2", "notes": "", "url": "https://c"})
    ms = json.loads(merge_sources(d(sb), d(so), d(st)))
    s1 = ms["sources"][0]
    check(s1["notes"] == "n0 | ours note | theirs note", f"sources notes: {s1['notes']!r}")
    check(s1["last_successful_fetch"] == "2026-01-05", "sources date max")
    check(s1["url"] == "https://b", "sources one-sided url change")
    check([s["id"] for s in ms["sources"]] == ["s1", "s2"], "sources union")

    # registry: both sides add a different entity at the end; one side edits one.
    reg_base = 'schema: 1\nentities:\n  - key: "actor:a"\n    type: actor\n    name: "A"\n    aliases: []\n    first_seen: 2026-01-01\n'
    reg_ours = reg_base + '  - key: "actor:b"\n    type: actor\n    name: "B"\n    aliases: []\n    first_seen: 2026-01-02\n'
    reg_theirs = reg_base.replace('aliases: []', 'aliases: ["A1"]') + '  - key: "actor:c"\n    type: actor\n    name: "C"\n    aliases: []\n    first_seen: 2026-01-02\n'
    notes: list = []
    mr = merge_registry(reg_base, reg_ours, reg_theirs, notes)
    check('actor:b' in mr and 'actor:c' in mr, "registry union of new entities")
    check('aliases: ["A1"]' in mr, "registry one-sided edit kept")
    check(mr.index('actor:a') < mr.index('actor:b') < mr.index('actor:c'), "registry order")

    # backlog: ours strikes a row, theirs appends a note to another row and adds a row.
    hdr = "<!-- c -->\n\n## Open\n\n| Surfaced | By run | Item | Why | Primary | Event |\n|---|---|---|---|---|---|\n"
    r1 = "| 2026-01-01 | r1 | **Item one** | why | src | 2026-01-01 |\n"
    r2 = "| 2026-01-02 | r2 | **Item two** | why | src | 2026-01-02 |\n"
    r3 = "| 2026-01-03 | r3 | **Item three** | why | src | 2026-01-03 |\n"
    sh = "\n## Struck\n\n| Surfaced | Item | Resolution |\n|---|---|---|\n"
    s1r = "| 2026-01-01 | **Item one** | published as x |\n"
    bb = hdr + r1 + r2 + sh
    bo = hdr + r2 + sh + s1r
    bt = hdr + r1 + r2.replace("why", "why **note**") + r3 + sh
    mb = merge_backlog(bb, bo, bt)
    check("Item one** | why | src" not in mb.split("## Struck")[0], "backlog struck row leaves Open")
    check("why **note**" in mb and "Item three" in mb, "backlog note + new row kept")
    check(mb.count("Item one") == 1, "backlog struck row once")

    # legacy_review: two waves mark different entries; one entry reviewed on one side only.
    lb = {"schema": 1, "entries": {"a": {"status": "unaudited", "run_id": None},
                                   "b": {"status": "unaudited", "run_id": None},
                                   "c": {"status": "pending", "run_id": None}}}
    lo = json.loads(json.dumps(lb)); lo["entries"]["a"] = {"status": "reviewed", "run_id": "w03"}
    lt = json.loads(json.dumps(lb)); lt["entries"]["b"] = {"status": "reviewed", "run_id": "w04"}
    lt["entries"]["d"] = {"status": "unaudited", "run_id": None}
    ml = json.loads(merge_legacy_review(d(lb), d(lo), d(lt)))["entries"]
    check(ml["a"]["status"] == "reviewed" and ml["b"]["status"] == "reviewed", "legacy both reviews kept")
    check(ml["c"]["status"] == "pending" and "d" in ml, "legacy untouched and added rows kept")
    lt2 = json.loads(json.dumps(lo)); lt2["entries"]["a"] = {"status": "unaudited", "run_id": None}
    ml2 = json.loads(merge_legacy_review(d(lb), d(lo), d(lt2)))["entries"]
    check(ml2["a"]["status"] == "reviewed", "legacy reviewed beats an open row")

    # a threat model record: two fires append, one side also corrects a comment
    rec = ("---\nid: EVT-2026-op\ntype: event\ntitle: \"Vote\"\nstatus: upcoming\npriority: medium\norigin: operator\n"
           "created_at: 2026-12-01\ncreated_by: operator\nreview_by: 2027-03-01\nstarts: 2026-12-10\nends: 2026-12-12   # last day\n"
           "# keep this short\nwhy: \"A vote.\"\nevidence: []\nchanges: []\n---\nText.\n")
    row = lambda at, by, s: f"\n  - at: \"2026-12-25T{at}:00Z\"\n    by: 2026-12-25T{by}\n    summary: \"{s}\""  # noqa: E731
    past = "Now past by its date."
    grow = lambda t, ev, *rows: t.replace("evidence: []", "evidence:" + "".join(f"\n  - {e}" for e in ev) if ev else "evidence: []").replace(  # noqa: E731
        "changes: []", "changes:" + "".join(rows))
    path = "threat-model/events/EVT-2026-op.md"
    a = grow(rec, [], row("04:00", "0355Z-intel", past))
    c = grow(rec, ["2026-12-20/x"], row("14:00", "1400Z-audit", past), row("14:05", "1400Z-audit", "Evidence: 2026-12-20/x."))
    m3 = merge_path(path, rec, a, c, [])
    check(m3.count(past) == 1 and "- 2026-12-20/x" in m3 and "Evidence: 2026-12-20/x." in m3, f"record union: {m3}")
    check("# last day" in m3 and "# keep this short\nwhy:" in m3 and m3.endswith("---\nText.\n"), f"record comments: {m3}")
    check(merge_path(path, rec, a, a, []) == a and merge_path(path, rec, a, rec, []) == a, "one-sided record change")

    def fails(*sides):
        try:
            return merge_path(path, *sides, []) and ""
        except MergeError as exc:
            return str(exc)
    edit = rec.replace('"A vote."', '"A national vote."   # said the council')
    m4 = merge_path(path, rec, a, edit, [])
    check('why: "A national vote."   # said the council' in m4 and past in m4, f"operator edit beside a fire: {m4}")
    notes: list = []
    m5 = merge_path(path, rec, grow(rec.replace('"A vote."', '"A fire wrote this."'), [], row("04:00", "0355Z-intel", past)), edit, notes)
    check("A national vote." in m5 and past in m5 and "dropped" in " ".join(notes), f"the operator's side wins: {m5} {notes}")
    why = fails(rec, rec.replace('"A vote."', '"Ours."'), rec.replace('"A vote."', '"Theirs."'))
    check("why" in why and "Ours." in why and "Theirs." in why, f"two operator edits are reported: {why}")
    check("only grows" in fails(a, a.replace(past, "Changed."), grow(rec, [], row("04:00", "0355Z-intel", past), row("05:00", "1400Z-audit", "More."))),
          "a changed list item is reported")
    # an agent's record: the later change stands, the other is named
    ag = rec.replace("origin: operator", "origin: agent").replace("created_by: operator", "created_by: 2026-12-01T0355Z-intel")
    notes = []
    one = grow(ag.replace('"A vote."', '"First."'), [], row("04:00", "0355Z-intel", "Revised why: One."))
    m6 = merge_path(path, ag, one, grow(ag.replace('"A vote."', '"Second."'), [], row("14:00", "1400Z-audit", "Revised why: Two.")), notes)
    check('"Second."' in m6 and "One." in m6 and "Two." in m6 and "First." in " ".join(notes), f"agent record: {m6} {notes}")
    # a person's edit never loses to a fire's: taken over, edited by hand, or with an unrelated fire's row beside it
    over = ag.replace("origin: agent", "origin: operator").replace('"A vote."', '"The operator says."')
    for sides in ((over, one), (one, over)):
        notes = []
        m7 = merge_path(path, ag, *sides, notes)
        check("origin: operator" in m7 and "The operator says." in m7 and "First." not in m7 and "Revised why" in m7 and "First." in " ".join(notes),
              f"a takeover beside a fire's revision: {m7} {notes}")
    retitled = grow(ag.replace('"Vote"', '"Fire title"'), [], row("04:00", "0355Z-intel", "Revised title: x."))
    check('title: "Vote"' in merge_path(path, ag, over, retitled, []), "the operator took over the whole record")
    hand = ag.replace('"A vote."', '"By hand."')
    for sides in ((hand, one), (one, hand), (grow(hand, [], row("20:00", "1400Z-audit", "Now past by its date.")), one)):
        notes = []
        m8 = merge_path(path, ag, *sides, notes)
        check("By hand." in m8 and "First." in " ".join(notes), f"an edit by hand of an agent's record: {m8} {notes}")
    why = fails(ag, hand, ag.replace('"A vote."', '"Another hand."'))
    check("By hand." in why and "Another hand." in why, f"two edits by hand: {why}")
    why = fails(ag, over, over.replace("The operator says.", "Another operator."))
    check("The operator says." in why and "Another operator." in why, f"two takeovers: {why}")
    check(_threat_deletion_stands(ag, one) and not _threat_deletion_stands(ag, over) and not _threat_deletion_stands(ag, hand), "a deleted agent record")
    notes = []
    check(merge_path(path, None, a.replace("origin: operator", "origin: agent"), rec, notes) == rec and notes, "a person's record beats an agent's")
    check("created twice" in fails(None, rec, edit), "two operator records with one id")
    check(_threat_deletion_stands(rec, a) and not _threat_deletion_stands(rec, edit), "a deleted record")
    snap = lambda run: {"as_of": run[:10], "run_id": run, "entries": 1}  # noqa: E731
    pin = lambda key, run: {"kind": "vector", "key": key, "run_id": run, "until": "2027-01-01"}  # noqa: E731
    st = lambda s, p: json.dumps({"schema": 1, "snapshots": s, "pins": p})  # noqa: E731
    r1, r2, r3 = "2026-12-01T1T-audit", "2026-12-08T1T-audit", "2026-12-15T1T-audit"
    got = json.loads(merge_threat_state(st([snap(r1)], [pin("T1", r1), pin("T2", r1)]), st([snap(r1), snap(r3)], [pin("T1", r3), pin("T2", r1)]),
                                        st([snap(r1), snap(r2)], [pin("T1", r2), pin("T3", r2)])))
    check([s["run_id"] for s in got["snapshots"]] == [r1, r2, r3], f"snapshots: {got}")
    check([(p["key"], p["run_id"]) for p in got["pins"]] == [("T1", r3), ("T3", r2)], f"pins: {got}")
    check([s["run_id"] for s in json.loads(merge_threat_state(None, st([snap(r1)], []), st([snap(r2)], [])))["snapshots"]] == [r1, r2], "no base")

    if failures:
        for f in failures:
            print("SELFTEST FAIL:", f)
        return 1
    print("merge_state selftest: all checks passed")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--selftest", action="store_true")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("resolve", help="merge every conflicted known path in the git index")
    m = sub.add_parser("merge", help="merge three versions of one known path")
    m.add_argument("path", help="one of " + ", ".join(sorted(MERGERS)) + ", a record under threat-model/ or a file under state/cves/ or state/cve_facts/")
    m.add_argument("base")
    m.add_argument("ours")
    m.add_argument("theirs")
    m.add_argument("-o", "--out")
    args = p.parse_args(argv)
    if args.selftest:
        return _selftest()
    if args.cmd == "resolve":
        return cmd_resolve()
    if args.cmd == "merge":
        return cmd_merge(args.path, args.base, args.ours, args.theirs, args.out)
    p.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())

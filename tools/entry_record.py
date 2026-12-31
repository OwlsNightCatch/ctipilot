#!/usr/bin/env python3
"""Append, amend or check one fire's changelog record on a published entry.

A finding has one entry for its whole life, and every change to it is a dated
`updates[]` record (docs/pipeline.md § Entry lifecycle). Writing that record by
hand is where fires slip: an `at` that is not strictly later than the previous
record, an `updated_at` moved by a correction, a section heading one second off
its record, a second record from the same fire, a `fields` list that misses a
changed key. The 2026-10-18 audit wrote two run-local helpers for this
(`add_record.py`, `resum.py`); this is their tested, run-agnostic successor.

    # append this fire's record (and, unless internal, its body section)
    python3 tools/entry_record.py add <entry-id> <update|correction|improvement> \\
        --run-id <run-id> --fields cves,body --section-file sec.md          # a reader-facing record
    python3 tools/entry_record.py add <entry-id> <type> \\
        --run-id <run-id> --fields tags --summary-file s.txt --internal     # a metadata-only record

    # an update that changes what a reader does returns the entry to the feed with
    # a change line. Edit the entry first: the tool reads its diff against
    # HEAD, requires a line when a flaw is newly exploited, the priority rises, a
    # fix appears or an action is new, and refuses a kind the diff does not show
    python3 tools/entry_record.py add <entry-id> update --run-id <run-id> \\
        --fields cves,body --section-file sec.md --change-kind fix --change-line "<at most 25 words>"

    # an entry first published more than 30 days ago returns with an update only when
    # newly exploited (`exploited`), raised (`priority`), both of which need the line,
    # or when a fix it named was withdrawn or reissued (`withdrawn`). Any other
    # update of it is written without a line. An advisory that a rule of the
    # organization added keeps its `action` line at any age

    # a correction that changes a task or the priority of a critical or high entry
    # returns the entry too while the entry is at most 30 days old, so it
    # needs the same line. Any other correction takes none. `updated_at` stays, only
    # an update moves it
    python3 tools/entry_record.py add <entry-id> correction --run-id <run-id> \\
        --fields immediate_action,body --section-file sec.md --change-kind action --change-line "<what was wrong, what to do instead>"

    # replace the summary / fields / change line of THIS fire's own record before it is published
    python3 tools/entry_record.py amend <entry-id> --run-id <run-id> \\
        [--summary-file s.txt] [--fields cves,body | --add-fields tags] \\
        [--change-kind K|none] [--change-line L]                            # none given: re-derive the summary

    # several entries in one call: exact replacements and this fire's record on
    # each, all validated before any write and all restored when one fails; `fields`
    # is written from the diff against the fire's start, as the gate's `changelog-fields` reads it
    python3 tools/entry_record.py apply --run-id <run-id> --file work/<run-id>/records/batch.txt [--check]

    # the fields this fire changed against a base (default HEAD), as `fields` must name them
    python3 tools/entry_record.py diff <entry-id> --run-id <run-id> [--base <ref>]

    # the path of a NEW entry: slug cut at a word boundary, `-2` on a same-day clash
    python3 tools/entry_record.py path "<title>" --date <YYYY-MM-DD> [--current <its present path>]

    # the entry's map before an update: every part as words/bound (citations not
    # counted, only what is OVER is marked) and the line-numbered paragraphs
    python3 tools/entry_record.py outline <entry-id> [<entry-id>...]

    # record a CISA KEV listing on CVEs the entry already calls exploited:
    # `cisa-kev` added to each one's status, one internal `update` record (or
    # `cves` added to this fire's existing record); CISA's catalogue feed is
    # cited as a source with each listing's title as an evidence quote
    python3 tools/entry_record.py kev-tag <entry-id> <CVE>... --run-id <run-id>

    # an updated entry for review: current state and this fire's changes whole,
    # untouched history (earlier records, evidence, sections) folded to a line
    python3 tools/entry_record.py review <entry-id> --run-id <run-id> [--base <ref>]   # base: the fire's base.sha

The summary of a reader-facing record is its section's first sentence,
so it is written once, and the claim ledger lists it once: record summaries
were 4% of first-pass claims and 19% of them failed. `add` and `apply` derive it
when none is given, `apply` keeps a derived one in step with the section it
rewrites, and `amend` with no option derives it again. A summary you give wins,
and an internal record, which has no section, needs one.

`--summary TEXT` may replace `--summary-file`. The record's `at` is the current
UTC second, waiting out a clash with the previous record (`--at` overrides it,
for tests and same-minute retries). `updated_at` moves only for a non-internal
`update` record. The frontmatter is edited as text, so every other byte of the
file stays as it was, and the result is re-parsed with site/content_model.py.
`add` refuses a second record from the same fire (one record per fire per
entry: use `amend`), and `amend` refuses a record that is already on
origin/main (published records are append-only). Stdlib only.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "site")]
import content_model as cm  # noqa: E402
import word_budget as wb  # noqa: E402
from word_budget import plain_prose  # noqa: E402,F401 (the claim ledger reads it here)

TYPES = ("update", "correction", "improvement")
AT_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
FIELD_RE = re.compile(r"^[a-z_][a-z0-9_]*$")


class RecordError(Exception):
    pass


def fold(text: str, indent: str, width: int = 100) -> list[str]:
    """Word-wrap a summary into folded-scalar lines (`summary: >`)."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(indent + cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    if cur:
        lines.append(indent + cur)
    return lines


def entry_path(root: Path, entry_id: str) -> Path:
    eid = entry_id.removeprefix("entries/").removesuffix(".md")
    path = root / "entries" / f"{eid}.md"
    if not path.is_file():
        raise RecordError(f"no entry file {path}")
    return path


def parse_fields(raw: str | None) -> list[str]:
    fields = [f.strip() for f in (raw or "").split(",") if f.strip()]
    bad = [f for f in fields if not FIELD_RE.match(f)]
    if bad:
        raise RecordError(f"not a field name: {bad}")
    return list(dict.fromkeys(fields))


def read_summary(args) -> str | None:
    if getattr(args, "summary", None):
        text = args.summary
    elif getattr(args, "summary_file", None):
        text = Path(args.summary_file).read_text(encoding="utf-8")
    else:
        return None
    text = " ".join(text.split())
    if not text:
        raise RecordError("the summary is empty")
    return text


def read_change(args, partial: bool = False) -> dict | None:
    got = {k: v for k, v in (("kind", args.change_kind), ("line", args.change_line)) if v}
    if got and not partial and len(got) < 2:
        raise RecordError("a change line needs both --change-kind and --change-line")
    return got or None


def section_summary(section: str) -> str:
    """The first sentence of a section's first prose paragraph, as plain text."""
    for para in re.split(r"\n\s*\n", (section or "").strip()):
        if para.lstrip().startswith(("#", "|", "```")):
            continue
        got = wb.split_sentences(plain_prose(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", para)))
        if got:
            return got[0]
    raise RecordError("the section has no sentence to take the summary from: give --summary-file")


def _own_section(text: str, at: str) -> str:
    """The body of the section headed with a record's timestamp, or ''."""
    _, sections = cm.split_update_sections(cm.split_frontmatter(text)[1])
    return next((s["body"] for s in sections if str(s["at"]) == at), "")


def _split(text: str) -> tuple[list[str], str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise RecordError("no frontmatter block")
    return m.group(1).split("\n"), text[m.end():]


def _record_spans(lines: list[str]) -> tuple[int, list[tuple[int, int]]]:
    """Index of the `updates:` line and the [start, end) line span of each record."""
    idx = next((i for i, ln in enumerate(lines) if re.match(r"^updates:", ln)), None)
    if idx is None:
        raise RecordError("frontmatter has no `updates:` key")
    spans, start, i = [], None, idx + 1
    while i < len(lines) and (lines[i].startswith("  ") or lines[i] == ""):
        if lines[i].startswith("  - "):
            if start is not None:
                spans.append((start, i))
            start = i
        i += 1
    if start is not None:
        spans.append((start, i))
    return idx, spans


_FM_KEY_RE = re.compile(r"^([a-z_]+):")


def _migrate_legacy(lines: list[str]) -> list[str]:
    """Bring a pre-changelog entry (about 500 old ones carry no
    `updates:` or `updated_at:` key and keep the retired `update_of: null`)
    to the current key set, in the canonical order: `updated_at` after
    `discovered_at`, `updates` after the `actions` block. The 2026-12-02
    20:49Z fire had to hand-edit the Veeam entry before `add` took it."""
    lines = [ln for ln in lines if ln.strip() != "update_of: null"]
    keys = [(i, m.group(1)) for i, ln in enumerate(lines) if (m := _FM_KEY_RE.match(ln))]
    names = [k for _, k in keys]
    if "updated_at" not in names and "discovered_at" in names:
        i = next(i for i, k in keys if k == "discovered_at")
        lines.insert(i + 1, "updated_at: null")
        keys = [(i, m.group(1)) for i, ln in enumerate(lines) if (m := _FM_KEY_RE.match(ln))]
    if "updates" not in names:
        after = [i for i, k in keys if k == "actions"]
        if after:
            pos = next((j for j, _ in keys if j > after[0]), len(lines))
        else:
            pos = next((j for j, k in keys if k == "migrated_from"), len(lines))
        lines.insert(pos, "updates: []")
    return lines


def _next_at(entry: dict, at: str | None) -> str:
    last = max([str(u.get("at")) for u in entry.get("updates") or []]
               + [str(entry.get("discovered_at"))])
    if at:
        if not AT_RE.match(at):
            raise RecordError(f"--at must be YYYY-MM-DDTHH:MM:SSZ, got {at!r}")
        if at <= last:
            raise RecordError(f"--at {at} is not later than the entry's last stamp {last}")
        return at
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    while now <= last:  # a record in this very second: wait it out (bounded by the clock)
        time.sleep(1)
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return now


def _change_lines(change: dict) -> list[str]:
    return ["    change:", f"      kind: {change['kind']}",
            f"      line: {cm._dump_scalar(' '.join(str(change['line']).split()))}"]


def record_problems(root: Path, entry_id: str, run_id: str, text: str | None = None,
                    rec: dict | None = None, corrections: bool = True, aged_updates: bool = True) -> list[str]:
    """`change_problems` of this fire's record on an entry, its diff taken
    against HEAD. Form only where HEAD has no copy to compare with, or already
    holds this fire's record (its diff is part of a commit). `text` and
    `rec` judge a planned state that is not written yet. `corrections` is False
    for a record of a run before v4.163, whose corrections never returned.
    `aged_updates` is False for a record of a run before v4.165, whose updates
    returned an entry of any age."""
    path = entry_path(root, entry_id)
    now = _entry_of(path.read_text(encoding="utf-8") if text is None else text)
    if rec is None:
        rec = next((u for u in reversed(now.get("updates") or []) if str(u.get("run_id")) == run_id), None)
    if rec is None:
        return []
    returnable = corrections and str(rec.get("type")) == "correction" and not rec.get("internal")
    late = _past_return(now, rec) if returnable else ""
    aged = aged_updates and str(rec.get("type")) == "update" and not rec.get("internal") \
        and _older(now, rec, UPDATE_RETURN_DAYS)
    kind = rec["change"].get("kind") if isinstance(rec.get("change"), dict) else None
    show = subprocess.run(["git", "show", f"HEAD:{path.relative_to(root).as_posix()}"], capture_output=True,
                          text=True, cwd=root, timeout=15)
    before = _entry_of(show.stdout) if show.returncode == 0 else None
    if before is None or any(str(u.get("run_id")) == run_id for u in before.get("updates") or []):
        if rec.get("change") is None:
            return []
        if str(rec.get("type")) == "correction" and not (
                returnable and set(rec.get("fields") or []) & {"priority", *TASK_FIELDS}):
            return [_NO_LINE_HERE]
        if aged and kind in CHANGE_KINDS and kind not in OLD_ENTRY_KINDS and not (
                kind == "action" and "rule_advisory" in (rec.get("fields") or [])):
            return [_quiet_when_old(now, rec, [])]
        return [late] if late else change_form(rec["change"])
    returning = correction_moves(before, now) if returnable else []
    if late and returning:
        if rec.get("change") is not None:
            return [late]
        returning = []
    need, may = change_moves(before, now, home_region(root))
    if aged:
        need, may = returning_moves(need, may, advised=_new_advisory(before, now))
        if kind in CHANGE_KINDS and kind not in may and kind not in OLD_ENTRY_KINDS:
            return [_quiet_when_old(now, rec, may)]
    out = change_problems(rec, need, may, returning)
    stale = [str(c.get("id")) for c in now.get("cves") or [] if isinstance(c, dict)
             and str(c.get("id")) in first_fixes(before, now)
             and "no-patch" in (c.get("status") or []) and "patch-available" not in (c.get("status") or [])]
    if out and stale and not isinstance(out[0], Soft):
        out[0] += (f". {', '.join(stale)} still says `no-patch`: correct its status, `fixed` names a version")
    if aged and not out and rec.get("change") is None and "withdrawn" in may:
        return [Soft("`fixed` of a CVE that had a fix has changed and the update is quiet: was a fix withdrawn or "
                     "reissued, so that a reader who installed it must act again? Then give --change-kind withdrawn "
                     "and a --change-line. A new version alone stays quiet on an entry this old")]
    moved = [] if aged else target_moves(before, now)
    if not out and moved and str(rec.get("type")) == "update" and rec.get("change") is None:
        out = [Soft(f"a version a task or `fixed` names has moved and the update is quiet: if a reader who already "
                    f"acted must act again, give --change-kind {moved[0]} and a --change-line")]
    return out


def _refusals(entry_id: str, problems: list[str]) -> list[str]:
    """The problems a record is refused for. The others are printed."""
    for p in problems:
        if isinstance(p, Soft):
            print(f"NOTE {entry_id}: {p}", file=sys.stderr)
    return [p for p in problems if not isinstance(p, Soft)]


def _refuse_bad_change(root: Path, path: Path, original: str, entry_id: str, run_id: str) -> None:
    problems = _refusals(entry_id, record_problems(root, entry_id, run_id)) + _backfill(root, entry_id)
    if problems:
        path.write_text(original, encoding="utf-8")
        raise RecordError(f"{entry_id}: " + "; ".join(problems))


def add(root: Path, entry_id: str, rtype: str, run_id: str, fields: list[str], summary: str | None,
        section: str | None, internal: bool, at: str | None = None, change: dict | None = None,
        check_change: bool = True) -> str:
    if rtype not in TYPES:
        raise RecordError(f"type must be one of {TYPES}")
    if not run_id:
        raise RecordError("--run-id is required")
    if internal and section:
        raise RecordError("an internal record carries no section")
    if not internal and not (section or "").strip():
        raise RecordError("a non-internal record needs its section (--section-file)")
    if summary is None:
        if internal:
            raise RecordError("an internal record has no section to take its summary from: give --summary-file")
        summary = section_summary(section)
    path = entry_path(root, entry_id)
    entry = cm.load_entry(path, root=root)
    if str(entry.get("run_id")) == run_id:
        raise RecordError("this fire created the entry: edit it directly, it needs no record")
    if any(str(u.get("run_id")) == run_id for u in entry.get("updates") or []):
        raise RecordError(f"{entry['id']} already carries a record from {run_id}: one record per "
                          "fire per entry, use `amend`")
    at = _next_at(entry, at)
    original = path.read_text(encoding="utf-8")
    lines, body = _split(original)
    lines = _migrate_legacy(lines)
    rec = [f'  - at: "{at}"', f"    run_id: {run_id}", f"    type: {rtype}"]
    if internal:
        rec.append("    internal: true")
    if change:
        rec += _change_lines(change)
    rec.append("    summary: >")
    rec += fold(summary, "      ")
    rec.append(f"    fields: [{', '.join(fields)}]")
    idx, spans = _record_spans(lines)
    if lines[idx].strip() == "updates: []":
        lines[idx] = "updates:"
        insert_at = idx + 1
    else:
        insert_at = spans[-1][1] if spans else idx + 1
        while insert_at > idx + 1 and lines[insert_at - 1] == "":
            insert_at -= 1
    lines[insert_at:insert_at] = rec
    if rtype == "update" and not internal:
        hit = [i for i, ln in enumerate(lines) if ln.startswith("updated_at:")]
        if hit:
            lines[hit[0]] = f'updated_at: "{at}"'
        else:
            lines.insert(idx, f'updated_at: "{at}"')
    if not internal:
        heading = cm.update_section_heading(rtype, at)
        body = body.rstrip("\n") + f"\n\n{heading}\n\n{section.strip()}\n"
    _write(path, root, "\n".join(lines), body, at)
    if check_change:
        _refuse_bad_change(root, path, original, entry_id, run_id)
    return at


def amend(root: Path, entry_id: str, run_id: str, summary: str | None,
          fields: list[str] | None, add_fields: list[str] | None, check_published: bool = True,
          change: dict | None = None, check_change: bool = True) -> str:
    """`change` replaces the record's change line. One of its keys may stand
    alone (the other stays), and `{"kind": "none"}` removes the block."""
    path = entry_path(root, entry_id)
    derive = summary is None and fields is None and not add_fields and not change
    if check_published and _published(root, path, run_id):
        raise RecordError(f"the {run_id} record on {entry_id} is already on origin/main: published "
                          "records are append-only, write a record for a new fire instead")
    entry = cm.load_entry(path, root=root)
    recs = [u for u in entry.get("updates") or [] if str(u.get("run_id")) == run_id]
    if not recs:
        raise RecordError(f"{entry['id']} carries no record from {run_id}")
    at = str(recs[-1].get("at"))
    if derive:
        section = _own_section(path.read_text(encoding="utf-8"), at)
        if not section:
            raise RecordError("nothing to amend: the record has no section to take its summary from, give "
                              "--summary(-file), --fields or --add-fields")
        summary = section_summary(section)
    original = path.read_text(encoding="utf-8")
    lines, body = _split(original)
    _, spans = _record_spans(lines)
    span = next(((s, e) for s, e in spans if lines[s].strip() == f'- at: "{at}"'), None)
    if span is None:
        raise RecordError(f"record at {at} not found in the frontmatter text")
    s, e = span
    block = lines[s:e]
    while block and block[-1] == "":
        block.pop()
    tail = lines[s + len(block):e]
    if summary is not None:
        i = next((k for k, ln in enumerate(block) if re.match(r"^    summary:", ln)), None)
        if i is None:
            raise RecordError("record has no summary key")
        j = i + 1
        if block[i].rstrip().endswith((">", "|", ">-", "|-")):
            while j < len(block) and block[j].startswith("      "):
                j += 1
        block[i:j] = ["    summary: >"] + fold(summary, "      ")
    if fields is not None or add_fields:
        old = [str(f) for f in (recs[-1].get("fields") or [])]
        new = fields if fields is not None else old + [f for f in add_fields if f not in old]
        i = next((k for k, ln in enumerate(block) if re.match(r"^    fields:", ln)), None)
        j = i + 1 if i is not None else None
        if i is not None:
            while j < len(block) and block[j].startswith("      - "):
                j += 1
            block[i:j] = [f"    fields: [{', '.join(new)}]"]
        else:
            block.append(f"    fields: [{', '.join(new)}]")
    if change:
        i = next((k for k, ln in enumerate(block) if re.match(r"^    change:", ln)), None)
        if i is not None:
            j = i + 1
            while j < len(block) and block[j].startswith("      "):
                j += 1
            del block[i:j]
        if change.get("kind") != "none":
            new = {**(recs[-1].get("change") or {}), **change}
            if set(new) != {"kind", "line"}:
                raise RecordError("a change line needs both --change-kind and --change-line")
            i = next(k for k, ln in enumerate(block) if re.match(r"^    summary:", ln))
            block[i:i] = _change_lines(new)
    lines[s:e] = block + tail
    _write(path, root, "\n".join(lines), body, at)
    if check_change:
        _refuse_bad_change(root, path, original, entry_id, run_id)
    return at


def _tag_status(lines: list[str], cve: str) -> bool:
    """Add `cisa-kev` to one CVE's `status` in the frontmatter lines, in
    place. True when the line changed, False when the tag was already there."""
    top = next((i for i, ln in enumerate(lines) if re.match(r"^cves:", ln)), None)
    if top is None:
        raise RecordError("frontmatter has no `cves:` key")
    i = top + 1
    item = None
    while i < len(lines) and (lines[i].startswith("  ") or lines[i] == ""):
        m = re.match(r'^  - id:\s*"?([A-Za-z0-9-]+)"?\s*$', lines[i])
        if m and m.group(1).upper() == cve.upper():
            item = i
            break
        i += 1
    if item is None:
        raise RecordError(f"{cve} is not in the entry's cves[]")
    j = item + 1
    while j < len(lines) and lines[j].startswith("    "):
        m = re.match(r"^(    status:\s*)\[(.*)\]\s*$", lines[j])
        if m:
            vals = [v.strip().strip('"') for v in m.group(2).split(",") if v.strip()]
            if "cisa-kev" in vals:
                return False
            lines[j] = f"{m.group(1)}[{', '.join(vals + ['cisa-kev'])}]"
            return True
        if re.match(r"^    status:\s*$", lines[j]):
            k = j + 1
            vals = []
            while k < len(lines) and re.match(r"^      - ", lines[k]):
                vals.append(lines[k].split("- ", 1)[1].strip().strip('"'))
                k += 1
            if "cisa-kev" in vals:
                return False
            lines.insert(k, "      - cisa-kev")
            return True
        j += 1
    raise RecordError(f"{cve} has no `status` in the entry's cves[]")


KEV_FEED = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
KEV_PUBLISHER = "CISA Known Exploited Vulnerabilities catalogue"


def _cite_kev(lines: list[str], tagged: list[str], listing: dict) -> bool:
    """Cite CISA's catalogue feed for the tags just written (2026-12-13 audit):
    one `sources[]` record dated the latest listing and one evidence quote per
    CVE, the catalogue's own `vulnerabilityName`. The audit added the feed to
    20 of its 21 KEV-tagged entries, whose tags rested on no page naming it. An entry that already
    cites the feed, or a listing without the tagged CVEs, is left as it is."""
    rows = {c: listing.get(c) or {} for c in tagged}
    if any(KEV_FEED in x for x in lines) or not all(r.get("vulnerabilityName") for r in rows.values()):
        return False
    if "closed_sources: []" not in lines and not any(x.startswith("closed_sources:") for x in lines):
        return False
    date = max(str(r.get("dateAdded") or "") for r in rows.values())
    i = next(k for k, x in enumerate(lines) if x.startswith("closed_sources:"))
    lines[i:i] = [f'  - url: "{KEV_FEED}"', f'    publisher: "{KEV_PUBLISHER}"',
                  f'    date: "{date}"', "    role: corroborating"]
    ev = []
    for c in tagged:
        name = str(rows[c]["vulnerabilityName"]).replace('"', "'")
        ev += [f'  - quote: "{name}"', f'    publisher: "{KEV_PUBLISHER}"', f'    source_url: "{KEV_FEED}"']
    if "evidence: []" in lines:
        k = lines.index("evidence: []")
        lines[k:k + 1] = ["evidence:"] + ev
    else:
        k = lines.index("evidence:") + 1
        while k < len(lines) and (lines[k].startswith(" ") or not lines[k].strip()):
            k += 1
        lines[k:k] = ev
    return True


# --- the change line (docs/adr/0042) --------------------------------
# Updates took 61% of the live feed (201 positions in 30 days) and 45% of them
# changed nothing a defender does. An update returns its entry to the feed only
# with a change line. The entry's own diff decides which records must carry one
# (`required`) and which kinds a record may claim (`allowed`). A correction
# returns on one condition of its own (docs/adr/0060, `correction_moves`),
# and an update of an entry older than 30 days on three (`returning_moves`).
CHANGE_KINDS = cm.CHANGE_KINDS
_EXPLOITED = {"exploited", "cisa-kev"}
_PRIORITY_RANK = {"critical": 0, "high": 1, "notable": 2, "routine": 3}
CHANGE_WORDS_MOVED = 5   # words of a labelled line that must differ for `affected` and `check`


def home_region(root: Path = ROOT) -> str:
    """The profile's home region, "" when the profile cannot be read."""
    try:
        doc = cm.parse_yaml_subset((root / "config" / "org-profile.yaml").read_text(encoding="utf-8")) or {}
        return str((doc.get("organization") or {}).get("home_region") or "")
    except Exception:  # noqa: BLE001
        return ""


def _entry_of(text: str) -> dict:
    fm, body = cm.split_frontmatter(text)
    return {**(cm.parse_yaml_subset(fm) or {}), "body": body}


# An action whose words no old action shares to this part is another action. Below
# ACTION_SWAPPED the update must say so. Over the 201 labelled updates of the
# 2026-12-25 review every action below 0.5 was worth a return, and from 0.45 on
# they are old actions with a wider scope, so 0.4 asks only for new tasks.
ACTION_NEW, ACTION_SWAPPED = 0.6, 0.4
_NO_FIX_RE = re.compile(r"\bno (?:fix|fixed|patch|update|version|release)\w*|\bnot (?:yet )?(?:named|available|fixed|released|stated)"
                        r"|\b(?:no|not)\b(?:\W+[\w-]+){0,4}?\W+(?:fix\w*|patch\w*|update|version|release\w*)|\bnot obtainable\b"
                        r"|\bpending\b|\bunfixed\b|\bnone\b|\bn/a\b", re.I)
_VERSION_RE = re.compile(r"\bv?(\d+(?:\.\d+)+(?:[-_]?\w+)*)|\b(KB\d{6,})", re.I)


class Soft(str):
    """A line to think about: tool and gate print it as a NOTE. It counts as no
    warning and refuses nothing, since a rightful correction cannot remove it."""


def _shared(new: str, olds: list[str]) -> float:
    """The largest part of a new action's words that one old action holds."""
    def words(t: str) -> set[str]:
        return {w.strip(".-") for w in re.findall(r"[a-z0-9.\-]{2,}", str(t).lower())} - {""}
    mine = words(new)
    return max((len(mine & words(o)) / max(1, len(mine)) for o in olds), default=0.0)


def _names_fix(value: object) -> bool:
    """Whether `cves[].fixed` names a release: a number that is no date and no
    "no confirmed fix", "none yet" or "pending" before it. A branch that stands
    before its own "no fix" ("9.x: no fix yet") is no release."""
    text = re.sub(r"\d{4}-\d\d-\d\d", "", str(value or ""))
    text = re.sub(r"^\W*v?\d[\w.]*\s*:\s*(?=no\b|not\b|none\b)", "", text, flags=re.I)
    m = re.search(r"\d", text)
    return bool(m) and not _NO_FIX_RE.search(text[:m.start()])


def _versions(text: object) -> set[str]:
    """The version numbers and KB ids a text names."""
    return {(a or b).lower() for a, b in _VERSION_RE.findall(str(text or ""))}


def target_moves(before: dict, after: dict) -> list[str]:
    """Kinds whose target moved (R6 N1): a task names another version than the
    old task closest to it, or a fix the entry named is withdrawn or replaced.
    Whoever patched to the old one must act again, so the diff supports a
    change line at every priority. A few are no news, so it is not required."""
    def said(e: dict) -> list[str]:
        ia = e.get("immediate_action") or {}
        return [str(a) for a in e.get("actions") or []] + ([f"{ia.get('title') or ''} {ia.get('action') or ''}"] if ia else [])

    out, olds = [], said(before)
    for new in (a for a in said(after) if a not in olds) if olds else ():
        old = max(olds, key=lambda o: _shared(new, [o]))
        if _versions(new) - _versions(old) and _versions(old) - _versions(new):
            out = ["action"]
    now = {str(c.get("id")): c for c in after.get("cves") or [] if isinstance(c, dict)}
    for c in before.get("cves") or []:
        new = now.get(str(c.get("id"))) if isinstance(c, dict) else None
        if new and (_names_fix(c.get("fixed")) and (not _names_fix(new.get("fixed"))
                                                    or _versions(c["fixed"]) - _versions(new["fixed"]))
                    or "patch-available" in (c.get("status") or []) and "no-patch" in (new.get("status") or [])
                    and "no-patch" not in (c.get("status") or [])):
            return ["fix", *out]
    tags_b, tags_a = before.get("tags") or [], after.get("tags") or []
    if "patch-available" in tags_b and "patch-available" not in tags_a and "no-patch" in tags_a:
        return ["fix", *out]
    return out


def first_fixes(before: dict, after: dict) -> list[str]:
    """CVEs of the entry whose `fixed` named no version and does now."""
    old = {str(c.get("id")): c for c in before.get("cves") or [] if isinstance(c, dict)}
    return [cid for c in after.get("cves") or [] if isinstance(c, dict)
            for cid in [str(c.get("id"))] if cid in old
            and _names_fix(c.get("fixed")) and not _names_fix(old[cid].get("fixed"))]


def withdrawn_fixes(before: dict, after: dict) -> list[str]:
    """CVEs that had a fix whose `fixed` text changed or that lost
    `patch-available`: the diff a line of kind `withdrawn` can stand on. It
    cannot tell a withdrawn fix from a newer version, and Cisco reissued one
    under the same number (2026-11-04), so the composer declares the kind and
    the verifier reads the claim."""
    now = {str(c.get("id")): c for c in after.get("cves") or [] if isinstance(c, dict)}
    out = []
    for c in before.get("cves") or []:
        new = now.get(str(c.get("id"))) if isinstance(c, dict) else None
        if new and (_names_fix(c.get("fixed")) and str(c["fixed"]).split() != str(new.get("fixed") or "").split()
                    or "patch-available" in (c.get("status") or []) and "patch-available" not in (new.get("status") or [])):
            out.append(str(c.get("id")))
    return out


def change_moves(before: dict, after: dict, home: str = "") -> tuple[list[str], list[str]]:
    """(kinds a reader-facing update needs a change line for, kinds its diff
    supports), strongest first. Needed on four moves: a CVE newly exploited, the
    priority raised, a fix where none was, a new action or immediate action. A
    KEV listing on a CVE the entry already calls exploited is none of them, nor
    is the first id of a flaw its tag already calls exploited. A notable or routine
    entry supports only those four, a moved target (`target_moves`) and a withdrawn
    fix (`withdrawn_fixes`), or every kind its diff shows when it touches the home
    region. The entry's age is judged apart (`returning_moves`)."""
    def status(e: dict) -> dict[str, set]:
        return {str(c.get("id")): set(c.get("status") if isinstance(c.get("status"), list) else [c.get("status")])
                for c in e.get("cves") or [] if isinstance(c, dict)}

    def col(e: dict, key: str) -> dict:
        return {str(c.get("id")): c.get(key) or None for c in e.get("cves") or [] if isinstance(c, dict)}

    def label(e: dict, name: str) -> set[str]:
        main, _ = cm.split_update_sections(e.get("body") or "")
        text = " ".join(t for n, t in wb.labelled(main) if n == name)
        code = " ".join(ln for f in wb.fences(text) for ln in f.lines)  # no bound counts it, a reader still gets it
        return set(re.findall(r"[a-z0-9.\-]{2,}", f"{plain_prose(text)} {code}".lower()))

    sb, sa = status(before), status(after)
    gained = set(after.get("tags") or []) - set(before.get("tags") or [])
    lost = set(before.get("tags") or []) - set(after.get("tags") or [])
    was_fixed = any("patch-available" in st for st in sb.values())
    ia_b, ia_a = before.get("immediate_action") or {}, after.get("immediate_action") or {}
    acts_b, acts_a = before.get("actions") or [], after.get("actions") or []
    need, may, always = set(), set(), set()
    # PaperCut and SEPPmail: the tag stood for a flaw without an id. Beside ids the
    # entry has, a new exploited id is a second flaw (Drupal, 2026-11-26) and news.
    unnamed = "actively-exploited" in (before.get("tags") or []) and not sb
    if any(st & _EXPLOITED and not sb.get(c, set()) & _EXPLOITED and not unnamed
           for c, st in sa.items()) or (
            "actively-exploited" in gained and not any(st & _EXPLOITED for st in sb.values())):
        need.add("exploited")
    if _PRIORITY_RANK.get(str(after.get("priority")), 9) < _PRIORITY_RANK.get(str(before.get("priority")), 9):
        need.add("priority")
    if any(c in sb and "patch-available" in st and (
            "patch-available" not in sb[c] or (sb[c] - st) & {"no-patch", "mitigation-only"})
           for c, st in sa.items()) or (not was_fixed and "patch-available" in (after.get("tags") or [])
                                        and ("patch-available" in gained or "no-patch" in lost)) \
            or first_fixes(before, after):
        need.add("fix")
    said = lambda ia: f"{ia.get('title') or ''} {ia.get('action') or ''}"  # noqa: E731
    shares = [_shared(a, acts_b) for a in acts_a if a not in acts_b]
    shares += [_shared(said(ia_a), [said(ia_b)] if ia_b else [])] if ia_a and ia_a != ia_b else []
    if min(shares, default=1) < ACTION_NEW:
        always.add("action")
        if min(shares) < ACTION_SWAPPED or len(acts_a) > len(acts_b):
            need.add("action")
    if col(before, "fixed") != col(after, "fixed") or "patch-available" in gained or "no-patch" in lost:
        may.add("fix")
    if acts_a != acts_b or ia_a != ia_b:
        may.add("action")
    touched_home = bool(home) and home in (after.get("regions") or [])
    if col(before, "affected") != col(after, "affected") or (
            set(before.get("affected_products") or []) != set(after.get("affected_products") or [])) or (
            touched_home and home not in (before.get("regions") or [])) or (
            len(label(before, "Exposure") ^ label(after, "Exposure")) >= CHANGE_WORDS_MOVED):
        may.add("affected")
    if any(len(label(before, n) ^ label(after, n)) >= CHANGE_WORDS_MOVED for n in ("Detection", "Triage")):
        may.add("check")
    if str(after.get("priority")) not in ("critical", "high") and not touched_home:
        may = set()
    may |= always | set(target_moves(before, after)) | ({"withdrawn"} if withdrawn_fixes(before, after) else set())
    order = CHANGE_KINDS.index
    return sorted(need, key=order), sorted(need | may, key=order)


TASK_FIELDS = ("actions", "immediate_action")
_RETURN_PRIORITIES = {"critical", "high"}
_NO_LINE_HERE = ("a change line stands only on a reader-facing `update` record, or on a `correction` that changes a task "
                 "or the priority of a critical or high entry: no other record returns an entry to the feed")
# A review day re-rates old entries by the dozen. Replayed since 2026-10-01, 59 of
# the 80 corrections that would have returned an entry fell on two such days, so
# the operator set a limit (2026-12-26). The gate judges with this module too.
CORRECTION_RETURN_DAYS = 30
# An update has a limit too (operator, 2026-12-27). In the 60 days
# before, 51 updates returned an entry older than this, and 19 of them would now.
UPDATE_RETURN_DAYS = 30
OLD_ENTRY_KINDS = ("exploited", "priority", "withdrawn")


def _older(entry: dict, rec: dict, days: int) -> bool:
    """Whether the entry is older than this at the record. The age runs from its
    `discovered_at` to the record's `at`, the limit included. No date is old."""
    first, at = (cm.parse_ts(str(x)) for x in (entry.get("discovered_at"), rec.get("at")))
    return not (first and at and at - first <= timedelta(days=days))


def _new_advisory(before: dict, after: dict) -> bool:
    """Whether the record adds an advisory a rule of the organization made (docs/adr/0072)."""
    old, new = ({str(i) for i in (e.get("rule_advisory") or {}).get("ids") or []} for e in (before, after))
    return bool(new - old)


def returning_moves(need: list[str], may: list[str], advised: bool = False) -> tuple[list[str], list[str]]:
    """`change_moves` of an update on an entry older than UPDATE_RETURN_DAYS: it
    returns when newly exploited or raised, which needs the line, or when its fix
    was withdrawn. An advisory the organization's own rule added (`advised`)
    keeps its `action` line at any age."""
    kept = OLD_ENTRY_KINDS + (("action",) if advised else ())
    return [k for k in need if k in OLD_ENTRY_KINDS], [k for k in may if k in kept]


def _quiet_when_old(entry: dict, rec: dict, supported: list[str]) -> str:
    return (f"the entry was first published {entry.get('discovered_at')}, more than {UPDATE_RETURN_DAYS} days before "
            f"this update ({rec.get('at')}): an entry that old returns to the feed only when newly exploited "
            "(`exploited`), raised in priority (`priority`) or when its fix was withdrawn or reissued (`withdrawn`). "
            + (f"This record's diff supports {', '.join(supported)}. " if supported else "")
            + "Otherwise leave the change line out (`amend --change-kind none` removes one): the record is still "
            "written, quietly, and shows on the entry and on the changes page")


def _past_return(entry: dict, rec: dict) -> str:
    """Why a correction may not return its entry for its age, or ''."""
    if not _older(entry, rec, CORRECTION_RETURN_DAYS):
        return ""
    return (f"the entry was first published {entry.get('discovered_at')}, more than {CORRECTION_RETURN_DAYS} days before "
            f"this correction ({rec.get('at')}): a correction of an entry that old does not return it to the feed. "
            "Leave the change line out (`amend --change-kind none` removes one)")


def correction_moves(before: dict, after: dict) -> list[str]:
    """Kinds for which a reader-facing correction returns its entry to the feed: it changed the
    priority or a task, and the entry is critical or
    high before or after. Its age is judged apart (`_past_return`). Whoever acted on the wrong task has to learn of it. The
    diff is read and not the record's `fields`, which the gate holds to the same
    diff, so a field named without a change asks for nothing."""
    if not {str(before.get("priority")), str(after.get("priority"))} & _RETURN_PRIORITIES:
        return []
    out = ["priority"] if before.get("priority") != after.get("priority") else []
    return out + (["action"] if any((before.get(f) or None) != (after.get(f) or None) for f in TASK_FIELDS) else [])


def change_problems(rec: dict, required: list[str], allowed: list[str], returning: list[str] | None = None) -> list[str]:
    """What is wrong with one record's `change` block, given what its entry's
    diff requires and supports. `returning` holds the kinds of a correction that
    returns its entry (`correction_moves`). The tool refuses on any, the gate
    FAILs."""
    change = rec.get("change")
    facing = str(rec.get("type")) == "update" and not rec.get("internal")
    if returning and not rec.get("internal"):
        if change is None:
            return [f"the correction changes {' and '.join('the priority' if k == 'priority' else 'a task' for k in returning)} "
                    f"of a critical or high entry and carries no change line: a reader who acted on the wrong one must "
                    f"see it. Give --change-kind {returning[0]} --change-line \"what was wrong and what to do instead\" "
                    f"(at most {wb.CHANGE_LINE} words)"]
        facing, allowed = True, sorted({*allowed, *returning}, key=CHANGE_KINDS.index)
    if change is None:
        if facing and required:
            return [f"the record moves {', '.join(required)} and carries no change line: a reader who already "
                    f"worked this entry must see it. Give --change-kind {required[0]} --change-line \"what changed "
                    f"and what to do differently\" (at most {wb.CHANGE_LINE} words)"]
        if required and rec.get("internal"):
            return [f"an internal record moves {', '.join(required)}, and no reader would learn of it: write it as an "
                    "`update` with its section and a change line"]
        if required:
            return [Soft(f"a {rec.get('type')} moves {', '.join(required)} and stays off the feed: if the world "
                         "changed and not the entry, this is an update")]
        return []
    if not facing:
        return [_NO_LINE_HERE]
    out = change_form(change)
    kind = change.get("kind") if isinstance(change, dict) else None
    if kind in CHANGE_KINDS and kind not in allowed:
        out.append(f"change kind `{kind}` is not in this record's diff, which supports "
                   + (", ".join(allowed) if allowed else "none: the update is quiet") +
                   ". Edit the entry first (the decision stands in the actions, a labelled line or cves[]), "
                   "or leave the line out")
    return out


def change_form(change: object) -> list[str]:
    """What is wrong with the form of a `change` block."""
    if not isinstance(change, dict) or set(change) != {"kind", "line"}:
        return ["`change` holds exactly `kind` and `line`"]
    out = []
    if change["kind"] not in CHANGE_KINDS:
        out.append(f"change kind {change['kind']!r} is not one of {', '.join(CHANGE_KINDS)}")
    line = str(change["line"] or "").strip()
    if not line:
        out.append("the change line is empty")
    if re.search(r"\]\(|https?://|\*\*|`", line):
        out.append("the change line is plain text: no link, citation or Markdown")
    n = wb.reader_words(line)
    if n > wb.CHANGE_LINE:
        out.append(f"the change line is {n} words (bound {wb.CHANGE_LINE})")
    return out


# 2026-12-13: text a KEV listing makes stale. On 2026-12-11 two kev-tagged
# entries kept a sourcing_note saying Fortinet was "the only source" for
# the exploitation and that the catalogue did not list the flaw, and each
# cost a verifier finding (F9). The tool now names such a sentence.
_KEV_STALE_RE = re.compile(
    r"not (?:yet )?(?:in|on|listed (?:in|on|by)) (?:CISA'?s? )?(?:KEV|Known Exploited)"
    r"|(?:KEV|KEV catalogu?e|CISA'?s? catalogu?e|the catalogu?e) (?:does|did|had|has) not (?:yet )?"
    r"(?:list|include|carry|listed|included|added)"
    r"|\b(?:the )?(?:only|sole|single) (?:source|first-hand source|report)\b", re.IGNORECASE)


def _kev_stale_text(entry: dict) -> list[str]:
    """Sentences of the entry's current reader text a new KEV listing may contradict."""
    main, _ = cm.split_update_sections(entry.get("body") or "")
    out = []
    for field in ("headline", "summary", "sourcing_note", "body"):
        val = main if field == "body" else entry.get(field)
        if not isinstance(val, str):
            continue
        flat = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", " ".join(val.split()))
        for sent in re.split(r"(?<=[.!?])\s+", flat):
            if _KEV_STALE_RE.search(sent):
                out.append(f"{field}: \"{sent[:160]}\"")
    return out


def kev_tag(root: Path, entry_id: str, run_id: str, cves: list[str], at: str | None = None,
            listing: dict | None = None) -> str:
    """Record a KEV listing on CVEs the entry already calls exploited.

    PD-13 calls the tag bookkeeping, and without it
    data/cves.json says kev false for a listed CVE. The change has
    nothing to tell the reader: one internal `update` record, or `cves` added
    to the record this fire already wrote. A legacy (migrated) entry is
    refused (operator directive 2026-12-04: legacy entries stay labelled
    only), and a fire's own new entry is tagged without a record."""
    if not run_id:
        raise RecordError("--run-id is required")
    path = entry_path(root, entry_id)
    entry = cm.load_entry(path, root=root)
    if entry.get("migrated_from"):
        raise RecordError(f"{entry['id']} is a legacy (migrated) entry: it stays as it is")
    original = path.read_text(encoding="utf-8")
    lines, body = _split(original)
    tagged = [c.upper() for c in cves if _tag_status(lines, c)]
    if not tagged:
        return f"{entry['id']}: {', '.join(c.upper() for c in cves)} already carry cisa-kev, no record"
    cited = _cite_kev(lines, tagged, {str(k).upper(): v for k, v in (listing or {}).items()})
    fields = ["cves", "evidence", "sources"] if cited else ["cves"]
    note = "" if cited or any(KEV_FEED in x for x in lines) else \
        " (no catalogue row to cite: cite a page that names the listing)"
    stale = _kev_stale_text(entry)
    if stale:
        note += ("\n  the listing may contradict: " + "; ".join(stale) +
                 "\n  rewrite what it makes untrue, then `entry_record.py amend " + entry["id"] +
                 " --run-id " + run_id + " --add-fields <field>` (body changes need a section)")
    path.write_text(f"---\n" + "\n".join(lines) + f"\n---\n{body}", encoding="utf-8")
    try:
        if str(entry.get("run_id")) == run_id:
            cm.load_entry(path, root=root)
            return f"{entry['id']}: cisa-kev added to {', '.join(tagged)} (this fire's own entry, no record){note}"
        if any(str(u.get("run_id")) == run_id for u in entry.get("updates") or []):
            got = amend(root, entry_id, run_id, None, None, fields, check_change=False)
            note += "".join(f"\n  {p}" for p in record_problems(root, entry_id, run_id))
            return (f"{entry['id']}: cisa-kev added to {', '.join(tagged)}, "
                    f"`{', '.join(fields)}` in this fire's record at {got}{note}")
        summary = (f"CISA lists {', '.join(tagged)} in its Known Exploited Vulnerabilities catalog, "
                   "which the CVE status now records.")
        got = add(root, entry_id, "update", run_id, fields, summary, None, True, at)
        return f"{entry['id']}: cisa-kev added to {', '.join(tagged)}, internal update at {got}{note}"
    except Exception:
        path.write_text(original, encoding="utf-8")
        raise


def _kev_listing() -> dict:
    """The catalogue's rows by CVE id, through the bridge fetcher; {} when it
    cannot be read (the tag is still written, and the output says to cite)."""
    try:
        sys.path.insert(0, str(ROOT / "tools"))
        import fetch_source  # noqa: E402
        rows = fetch_source.cisa_kev().get("vulnerabilities") or []
    except Exception:  # noqa: BLE001
        return {}
    return {str(r.get("cveID", "")).upper(): r for r in rows}


def _fields_between(before_text: str, after_text: str, run_id: str) -> list[str]:
    """The keys a record must name for the change from one text of an entry to
    another: changed top-level frontmatter keys (bar the changelog's own) plus
    `body` when the main analysis or an earlier section changed. Sections of
    this fire's own records are left out on both sides."""
    fm_b, body_b = cm.split_frontmatter(before_text)
    fm_a, body_a = cm.split_frontmatter(after_text)
    before, after = cm.parse_yaml_subset(fm_b), cm.parse_yaml_subset(fm_a)
    changed = {k for k in set(before) | set(after)
               if k not in ("updates", "updated_at") and before.get(k) != after.get(k)}
    own = {str(u.get("at")) for d in (before, after) for u in d.get("updates") or []
           if str(u.get("run_id")) == run_id}
    main_a, secs_a = cm.split_update_sections(body_a)
    main_b, secs_b = cm.split_update_sections(body_b)
    kept = [main_a.strip()] + [f"{x.get('at')}\n{(x.get('body') or '').strip()}"
                               for x in secs_a if str(x.get("at")) not in own]
    prior = [main_b.strip()] + [f"{x.get('at')}\n{(x.get('body') or '').strip()}"
                                for x in secs_b if str(x.get("at")) not in own]
    if kept != prior:
        changed.add("body")
    return sorted(changed)


def changed_fields(root: Path, entry_id: str, run_id: str, base: str = "HEAD") -> list[str]:
    """The keys `fields` must name: changed top-level frontmatter keys (bar the
    changelog's own) plus `body` when the analysis or an earlier section changed,
    the same rule as check_run.py `changelog-fields`."""
    path = entry_path(root, entry_id)
    rel = path.relative_to(root).as_posix()
    show = subprocess.run(["git", "show", f"{base}:{rel}"], capture_output=True, text=True,
                          cwd=root, timeout=15)
    if show.returncode != 0:
        raise RecordError(f"cannot read {rel} at {base}: {show.stderr.strip()}")
    return _fields_between(show.stdout, path.read_text(encoding="utf-8"), run_id)


def _published(root: Path, path: Path, run_id: str) -> bool:
    rel = path.relative_to(root).as_posix()
    try:
        import compose_prompts  # noqa: PLC0415
        main = compose_prompts.deployment(root / "config" / "org-profile.yaml")["main_branch"]
        show = subprocess.run(["git", "show", f"origin/{main}:{rel}"], capture_output=True,
                              text=True, cwd=root, timeout=15)
    except Exception:
        return False
    return show.returncode == 0 and re.search(rf"^    run_id: {re.escape(run_id)}$",
                                              show.stdout, re.M) is not None


def _write(path: Path, root: Path, fm: str, body: str, at: str) -> None:
    original = path.read_text(encoding="utf-8")
    path.write_text(f"---\n{fm}\n---\n{body}", encoding="utf-8")
    try:
        e = cm.load_entry(path, root=root)
        assert any(str(u.get("at")) == at for u in e.get("updates") or []), "record not re-read"
        heads = [str(x.get("at")) for x in cm.split_update_sections(e["body"])[1]]
        recs = [str(u.get("at")) for u in e["updates"] if not u.get("internal")]
        assert heads == recs, f"sections {heads} do not pair with records {recs}"
    except Exception as exc:
        path.write_text(original, encoding="utf-8")
        raise RecordError(f"the result did not re-parse, file left unchanged: {exc}") from exc


def new_entry_path(root: Path, title: str, date: str, current: str | None = None) -> str:
    """entries/<date>/<slug>.md for a new entry, `-2`, `-3` … on a same-day clash.

    `current` is the file of an unpublished entry being retitled: it is no
    clash with itself, so an unchanged slug keeps its path."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise RecordError(f"--date must be YYYY-MM-DD, got {date!r}")
    base = cm.entry_slug(title)
    if not base:
        raise RecordError("the title has no letters or digits to make a slug from")
    own = None
    if current:
        own = "entries/" + current.removeprefix("entries/").removesuffix(".md") + ".md"
    slug, n = base, 1
    while (root / "entries" / date / f"{slug}.md").exists() and f"entries/{date}/{slug}.md" != own:
        n += 1
        suffix = f"-{n}"
        slug = cm.entry_slug(title, cm.ENTRY_SLUG_MAX - len(suffix)) + suffix
    return f"entries/{date}/{slug}.md"


HEADLINE_MAX, TITLE_MAX = 120, 160
# the gate count for entries from before the word budget (citation anchors included), kept for the
# entries of those fires and the audit figures written in it
MAIN_WORDS, DEEP_DIVE_WORDS = 550, 1100
_LINK_TEXT_RE = re.compile(r"\[([^\]\n]*)\]\((?:https?://)[^)\s]*\)")


def _words(text: str) -> int:
    """Words with the citation anchors, check_run.py `_main_words`."""
    return len(re.sub(r"\s+", " ", _LINK_TEXT_RE.sub(r"\1", text)).split())


def _part(p: wb.Part) -> str:
    top = wb.margin(p.bound)
    mark = "" if p.words <= p.bound else f" OVER by {p.words - p.bound}" + (
        f", inside the margin to {top}" if p.words <= top else f", past the margin to {top}: the gate WARNs")
    return f"{p.name} {p.words}/{p.bound}{mark}"


def bound_line(text: str, before: str | None = None) -> str:
    """The main analysis and the newest section against their bounds, and every
    other part that is over, printed after every write so a cut is made in the
    same call. `before` adds the main analysis's words before the edit."""
    parts = wb.parts(_entry_of(text))
    main = next(p for p in parts if p.name == "main analysis")
    was = wb.main_count(_entry_of(before))[0] if before is not None else main.words
    out = [_part(main) if was == main.words else f"main analysis {was} to {_part(main).removeprefix('main analysis ')}"]
    out += [_part(p) for p in [p for p in parts if p.cls == "section"][-1:]]
    out += [_part(p) for p in parts if p.words > p.bound and p.cls not in ("main", "section")]
    return "words " + ", ".join(out)


def _first_fire_version(root: Path, fm: dict) -> tuple[int, int]:
    """The prompt version of the fire that first published the entry, (0, 0) when its run record is gone or says none."""
    rid = str(fm.get("run_id") or "")
    record = root / "runs" / rid[:10] / f"{rid}.md"
    try:
        said = cm.parse_yaml_subset(cm.split_frontmatter(record.read_text(encoding="utf-8"))[0]).get("prompt_version")
    except (OSError, ValueError):
        return (0, 0)
    m = re.match(r"v?(\d+)\.(\d+)", str(said or "").strip())
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


# The prompt version that gave a cves[] row its versions as data (`affected_ranges`, `fixed_versions`,
# `ranges_complete`). The gate's `STRUCTURED_VERSIONS_FROM` is the same number, held in step by a test.
RANGES_SINCE = (4, 172)


def ranges_backfill(root: Path, entry_id: str, text: str | None = None) -> str:
    """Why the entry may not carry structured versions, or "". A fire adds or
    changes them on an entry that has them (at HEAD) or that was first
    published from RANGES_SINCE on. An older entry never gets them: nothing is
    backfilled, and its `affected` and `fixed` texts carry the versions."""
    path = entry_path(root, entry_id)
    now = _entry_of(path.read_text(encoding="utf-8") if text is None else text)
    if not any(cm.has_range_keys(c) for c in now.get("cves") or []) or _first_fire_version(root, now) >= RANGES_SINCE:
        return ""
    show = subprocess.run(["git", "show", f"HEAD:{path.relative_to(root).as_posix()}"], capture_output=True,
                          text=True, cwd=root, timeout=15)
    if show.returncode == 0 and any(cm.has_range_keys(c) for c in _entry_of(show.stdout).get("cves") or []):
        return ""
    return ("`affected_ranges`, `fixed_versions` and `ranges_complete` stand on entries first published with them. "
            "This entry is older: take the keys out, `affected` and `fixed` carry its versions")


def _backfill(root: Path, entry_id: str, text: str | None = None) -> list[str]:
    why = ranges_backfill(root, entry_id, text)
    return [why] if why else []


def _ranges_line(root: Path, fm: dict) -> str:
    """One line of the outline on the structured versions of the rows, for an
    entry that has them or owes them. An older entry gets none."""
    rows = [c for c in fm.get("cves") or [] if isinstance(c, dict)]
    if not rows or not (any(cm.has_range_keys(c) for c in rows) or _first_fire_version(root, fm) >= RANGES_SINCE):
        return ""

    def said(c: dict) -> str:
        if "ranges_complete" not in c:
            return "NO ranges_complete"
        n, f = len(c.get("affected_ranges") or []), len(c.get("fixed_versions") or [])
        return f"{n} range(s), {f} fixed, {'complete' if c.get('ranges_complete') is True else 'not complete'}"
    return "Structured versions (keep them in step with `affected` and `fixed`): " + " · ".join(
        f"{c.get('id')} {said(c)}" for c in rows)


def outline(root: Path, entry_id: str) -> str:
    """A map of the entry for an update: read only the paragraph you change
    (`Read` with offset and limit). Every part stands against its bound, in
    words without citations."""
    path = entry_path(root, entry_id)
    text = path.read_text(encoding="utf-8")
    fm_text, body = cm.split_frontmatter(text)
    fm = cm.parse_yaml_subset(fm_text)
    lines = text.splitlines()
    body_start = next(i for i, ln in enumerate(lines) if i > 0 and ln == "---") + 1
    entry = {**fm, "body": body}
    parts = wb.parts(entry)
    old = [p for p in parts if p.cls == "section"][:-1]
    marks = [m for c, m, _ in wb.over(entry, lambda n: not n.startswith("section")) 
             if c in ("sentence", "detection-list", "label-after-depth", "citation-label")]
    title, head = str(fm.get("title") or ""), str(fm.get("headline") or "")
    whole = cm.split_update_sections(body)[0]
    items = wb.detection_items(whole)
    # Only an entry of a fire on the list form owes a class. An older list is left as it is.
    listed = _first_fire_version(root, fm) >= wb.ITEMS_SINCE
    if items and (listed or any(i["code"] for i in items)):
        marks.append("Detection items: " + " · ".join(
            (i["class"] or ("NO CLASS" if listed else "older item"))
            + (f" [{i['code']['format']} {i['code']['origin']}, {len(i['code']['text'].splitlines())} lines, no word counted]"
               if i["code"] else "") for i in items))
    marks += wb.detection_defects(whole)
    if line := _ranges_line(root, fm):
        marks.append(line)
    ups = [u for u in fm.get("updates") or [] if isinstance(u, dict)]
    out = [f"{path.relative_to(root).as_posix()}  {fm.get('kind')}/{fm.get('priority')}"
           + ("  deep dive" if fm.get("deep_dive") else ""),
           f"title {len(title)}/{TITLE_MAX} chars · headline {len(head)}/{HEADLINE_MAX} chars",
           f"words/bound, citations not counted (margin {wb.MARGIN} times the bound, for never-cut facts only): " + " · ".join(_part(p) for p in parts if p not in old),
           *[f"  {m}" for m in marks],
           f"changelog: {len(ups)} record(s)" + (f", last {ups[-1].get('type')} {ups[-1].get('at')} "
                                                 f"by {ups[-1].get('run_id')}" if ups else ""),
           "frontmatter: " + ", ".join(k for k in fm if k != "updates"),
           f"body from line {body_start + 1} (paragraph: first line, words, opening):"]
    para_start, buf = None, []

    def flush():
        if buf:
            joined = " ".join(buf)
            out.append(f"  L{para_start:<4} {wb.reader_words(chr(10).join(buf)):>4}w  {joined[:90]}")

    fenced = False
    for i in range(body_start, len(lines)):
        ln = lines[i].strip()
        if ln.startswith("```") or fenced:  # detection code: part of its item, no word, no heading, no end of paragraph
            fenced = not fenced if ln.startswith("```") else fenced
            buf.append(ln)
            para_start = i + 1 if para_start is None else para_start
            continue
        if not ln:
            flush()
            buf, para_start = [], None
            continue
        if ln.startswith("#"):
            flush()
            buf, para_start = [], None
            out.append(f"  L{i + 1:<4}        {ln[:100]}")
            continue
        if para_start is None:
            para_start = i + 1
        buf.append(ln)
    flush()
    return "\n".join(out)


COLLAPSE_KEYS = ("updates", "evidence", "sources")  # Sources[] too
_TOP_KEY_RE = re.compile(r"^[A-Za-z_][\w-]*:")


def _numbered(lines: list[str], start: int, end: int) -> list[str]:
    return [f"{i + 1:>5}  {lines[i]}" for i in range(start, end)]


def _list_items(lines: list[str], start: int, end: int) -> list[tuple[int, int]]:
    """The (first, end) line ranges of a top-level YAML block list's items."""
    heads = [i for i in range(start, end) if lines[i].startswith("  - ") or lines[i] == "  -"]
    return [(h, heads[k + 1] if k + 1 < len(heads) else end) for k, h in enumerate(heads)]


def _fm_blocks(lines: list[str], fm_end: int) -> list[tuple[str, int, int]]:
    keys = [i for i in range(1, fm_end) if _TOP_KEY_RE.match(lines[i])]
    return [(lines[i].split(":", 1)[0], i, keys[k + 1] if k + 1 < len(keys) else fm_end)
            for k, i in enumerate(keys)]


def _items_text(lines: list[str], start: int, end: int) -> set[str]:
    return {"\n".join(lines[a:b]).strip() for a, b in _list_items(lines, start, end)}


def _record_line(text: str) -> str:
    """One `updates[]` record as `<at> <type>[ internal]: <summary>` on one line."""
    try:
        rec = cm.parse_yaml_subset("r:\n" + text + "\n").get("r") or [{}]
        rec = rec[0] if isinstance(rec, list) and rec else {}
    except Exception:  # noqa: BLE001
        rec = {}
    if not isinstance(rec, dict) or not rec.get("at"):
        return " ".join(text.split())[:300]
    return (f"{rec.get('at')} {rec.get('type')}{' internal' if rec.get('internal') else ''}: "
            + " ".join(str(rec.get("summary") or "").split()))


def review_base(root: Path, run_id: str) -> str:
    """The commit a fire started from (`work/<run-id>/base.sha`, both routines
    write it in Phase 0), else HEAD."""
    f = root / "work" / run_id / "base.sha"
    try:
        sha = f.read_text(encoding="utf-8").strip()
    except OSError:
        return "HEAD"
    return sha if re.fullmatch(r"[0-9a-f]{7,40}", sha) else "HEAD"


def fire_ref(root: Path, run_id: str) -> str:
    """The commit this fire's changes to an entry are measured against, so that
    a commit in the middle of a run hides none of them: its start (`review_base`)
    or, when a merge moved it past that, the point where the branch meets
    origin/main. The rule of check_run.py `_fire_refs`. HEAD without either."""
    def git(*a: str) -> str | None:
        got = subprocess.run(["git", *a], capture_output=True, text=True, cwd=root, timeout=15)
        return got.stdout.strip() if got.returncode == 0 else None
    base = review_base(root, run_id)
    if base == "HEAD" or git("rev-parse", "--verify", "-q", f"{base}^{{commit}}") is None:
        return "HEAD"
    main = git("merge-base", "HEAD", "origin/main")
    return main if main and git("merge-base", "--is-ancestor", base, main) is not None else base


_DIFF_SEG_RE = re.compile(r"(\[-.*?-\]|\{\+.*?\+\})", re.S)
DIFF_CONTEXT_WORDS = 10
DIFF_LONG_ADD_WORDS = 40


def _compact_diff_line(line: str, ctx: int = DIFF_CONTEXT_WORDS, long_add: int = DIFF_LONG_ADD_WORDS) -> str:
    """One word-diff line with its unchanged words trimmed to `ctx` on each
    side of a change, and a long addition shortened to its ends. A
    paragraph is one line, so a one-word fix printed the whole paragraph a
    second time under the view that already shows it: the diff was 26 % of
    the 128 review files of 2026-12-04 to 12-07. Removed text stays whole,
    because the view shows only the current state."""
    parts = [s for s in _DIFF_SEG_RE.split(line) if s]
    if not any(_DIFF_SEG_RE.fullmatch(s) for s in parts):
        return line
    out: list[str] = []
    for k, seg in enumerate(parts):
        if seg.startswith("{+") and seg.endswith("+}"):
            words = seg[2:-2].split()
            if len(words) > long_add:
                seg = ("{+" + " ".join(words[:12]) + f" … ({len(words)} words, whole in the current state "
                       "above) … " + " ".join(words[-12:]) + "+}")
            out.append(seg)
            continue
        if seg.startswith("[-") and seg.endswith("-]"):
            out.append(seg)
            continue
        words = seg.split()
        lead, trail = seg[:len(seg) - len(seg.lstrip())], seg[len(seg.rstrip()):]
        first, last = k == 0, k == len(parts) - 1
        if first and len(words) > ctx:
            seg = "… " + " ".join(words[-ctx:]) + trail
        elif last and len(words) > ctx:
            seg = lead + " ".join(words[:ctx]) + " …"
        elif not first and not last and len(words) > 2 * ctx:
            seg = lead + " ".join(words[:ctx]) + " … " + " ".join(words[-ctx:]) + trail
        out.append(seg)
    return "".join(out)


def review_diff(root: Path, entry_id: str, base: str = "HEAD") -> str:
    """What the fire changed in the entry, word by word (the verifiers
    ran this `git diff` as a call of its own after every review), each change
    with ten words of context."""
    rel = entry_path(root, entry_id).relative_to(root).as_posix()
    proc = subprocess.run(["git", "diff", "-U0", "--word-diff=plain", base, "--", rel],
                          capture_output=True, text=True, cwd=root, timeout=30)
    body = [ln if ln.startswith("@@") else _compact_diff_line(ln) for ln in proc.stdout.splitlines()
            if not ln.startswith(("diff --git", "index ", "--- ", "+++ "))]
    head = (f"## This fire's changes, word by word (git diff -U0 --word-diff=plain {base}: "
            "removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to "
            f"{DIFF_CONTEXT_WORDS} on each side of a change, an addition over {DIFF_LONG_ADD_WORDS} words "
            "shortened to its ends: the view above holds the current text whole)")
    if proc.returncode != 0:
        return head + "\n\n(no diff: " + (proc.stderr.strip().splitlines() or ["git failed"])[-1] + ")\n"
    return head + "\n\n" + ("\n".join(body) if body else "(no change against the base)") + "\n"


def review(root: Path, entry_id: str, run_id: str, base: str = "HEAD") -> str:
    """An updated entry as a reviewer needs it: the current state whole
    (every frontmatter key, the main analysis, the newest section) and what
    changed since `base`, with the history the run did not touch collapsed to
    one line each: earlier `updates[]` records, `evidence[]` records already at
    `base`, and earlier sections identical to `base`. Lines carry their file
    numbers, so a collapsed part is one `Read` with offset away."""
    path = entry_path(root, entry_id)
    rel = path.relative_to(root).as_posix()
    lines = path.read_text(encoding="utf-8").splitlines()
    show = subprocess.run(["git", "show", f"{base}:{rel}"], capture_output=True, text=True,
                          cwd=root, timeout=15)
    if show.returncode != 0:
        return "\n".join([f"# review {rel}: not at {base} (a new entry), shown whole"]
                         + _numbered(lines, 0, len(lines)))
    blines = show.stdout.splitlines()
    fm_end = next(i for i, ln in enumerate(lines) if i > 0 and ln == "---")
    bfm_end = next(i for i, ln in enumerate(blines) if i > 0 and ln == "---")
    bblocks = {k: (a, b) for k, a, b in _fm_blocks(blines, bfm_end)}
    out, notes = [], []
    out += _numbered(lines, 0, 1)
    for key, a, b in _fm_blocks(lines, fm_end):
        items = _list_items(lines, a + 1, b) if key in COLLAPSE_KEYS else []
        if not items:
            out += _numbered(lines, a, b)
            continue
        old = _items_text(blines, *bblocks[key]) if key in bblocks else set()
        out += _numbered(lines, a, items[0][0])
        hidden: list[tuple[int, int]] = []
        collapsed = 0
        for x, y in items:
            text = "\n".join(lines[x:y]).strip()
            own = key == "updates" and re.search(rf"^\s*run_id:\s*\"?{re.escape(run_id)}\"?\s*$",
                                                 text, re.M)
            if text in old and not own:
                collapsed += 1
                if key == "updates":
                    # The entry's history in brief: what each earlier record said it changed.
                    out.append(f"{x + 1:>5}  … {_record_line(chr(10).join(lines[x:y]))}")
                    continue
                hidden.append((x, y))
                continue
            if hidden:
                out.append(f"        … {len(hidden)} {key} record(s) unchanged since {base}, "
                           f"lines {hidden[0][0] + 1}-{hidden[-1][1]}")
                hidden = []
            out += _numbered(lines, x, y)
        if hidden:
            out.append(f"        … {len(hidden)} {key} record(s) unchanged since {base}, "
                       f"lines {hidden[0][0] + 1}-{hidden[-1][1]}")
        notes.append(f"{key} {collapsed}/{len(items)}")
    out += _numbered(lines, fm_end, fm_end + 1)

    def sections(ls: list[str], start: int) -> list[tuple[str, int, int]]:
        heads = [i for i in range(start, len(ls)) if cm.UPDATE_HEADING_RE.match(ls[i])]
        return [(ls[h], h, heads[k + 1] if k + 1 < len(heads) else len(ls)) for k, h in enumerate(heads)]

    secs = sections(lines, fm_end + 1)
    bsecs = {h: "\n".join(blines[a:b]).strip() for h, a, b in sections(blines, bfm_end + 1)}
    out += _numbered(lines, fm_end + 1, secs[0][1] if secs else len(lines))
    folded = 0
    for k, (head, a, b) in enumerate(secs):
        text = "\n".join(lines[a:b]).strip()
        if k < len(secs) - 1 and bsecs.get(head) == text:
            folded += 1
            words = wb.reader_words("\n".join(lines[a + 1:b]))
            out.append(f"{a + 1:>5}  {head}   … unchanged since {base}, {words} words, lines {a + 1}-{b}")
            continue
        out += _numbered(lines, a, b)
    notes.append(f"sections {folded}/{len(secs)}")
    head = (f"# review {rel} against {base} for {run_id}: current state and every change whole; "
            f"collapsed: {', '.join(notes)} (Read the file at those lines for any of them)")
    return "\n".join([head] + out)


# ---------------------------------------------------------------------------
# apply: one fire's edits and records on several entries from one batch file
# ---------------------------------------------------------------------------

_BATCH_ENTRY_RE = re.compile(r"^=== entry (\S+)\s*$")
_BATCH_PART_RE = re.compile(r"^--- (replace|with|summary|section)\s*$")
_BATCH_KEYS = ("type", "fields", "internal", "summary", "change-kind", "change-line")


def parse_batch(text: str) -> list[dict]:
    """Read an `apply` batch file into one dict per entry block:

        === entry <entry-id>
        type: correction            (add: the record type, amend: optional)
        internal: true              (optional)
        fields: cves, body          (optional: the tool writes what the diff says)
        change-kind: fix            (an update that returns the entry to the feed, or a
                                     correction of a task or the priority, critical and high,
                                     entry at most 30 days old)
        change-line: <what changed and what to do differently, at most 25 words>
        --- replace
        <exact text in the entry, any number of lines>
        --- with
        <its replacement, empty to delete>
        --- summary
        <the record summary, an internal record only: a reader-facing one takes
         its section's first sentence when this part is left out>
        --- section
        <the section body, for a reader-facing record: on an entry this
         fire already recorded, it replaces that record's section whole>

    Text parts run to the next marker line, blank lines at their ends dropped."""
    blocks: list[dict] = []
    cur: dict | None = None
    part: str | None = None
    buf: list[str] = []

    def close_part():
        nonlocal part, buf
        if cur is None or part is None:
            part, buf = None, []
            return
        body = "\n".join(buf).strip("\n")
        if part == "replace":
            cur["edits"].append([body, None, cur["_line"]])
        elif part == "with":
            if not cur["edits"] or cur["edits"][-1][1] is not None:
                raise RecordError(f"{cur['entry']}: `--- with` without a `--- replace` before it")
            cur["edits"][-1][1] = body
        else:
            if cur.get(part) is not None:
                raise RecordError(f"{cur['entry']}: a second `--- {part}`")
            cur[part] = body
        part, buf = None, []

    for n, line in enumerate(text.split("\n"), 1):
        m = _BATCH_ENTRY_RE.match(line)
        p = _BATCH_PART_RE.match(line)
        if m or p:
            close_part()
        if m:
            cur = {"entry": m.group(1), "type": None, "fields": None, "internal": False,
                   "summary": None, "section": None, "change": {}, "edits": [], "_line": n}
            blocks.append(cur)
            continue
        if p:
            if cur is None:
                raise RecordError(f"line {n}: `--- {p.group(1)}` before any `=== entry <id>` line")
            part, buf = p.group(1), []
            cur["_line"] = n
            continue
        if part is not None:
            buf.append(line)
            continue
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if cur is None:
            raise RecordError(f"line {n}: text before any `=== entry <id>` line")
        k, sep, v = line.partition(":")
        k, v = k.strip(), v.strip()
        if not sep or k not in _BATCH_KEYS:
            raise RecordError(f"line {n}: {cur['entry']}: expected one of {', '.join(_BATCH_KEYS)} "
                              f"or a `--- replace|with|summary|section` line, got {line.strip()[:60]!r}")
        if k == "type":
            cur["type"] = v
        elif k == "fields":
            cur["fields"] = parse_fields(v.strip("[]"))
        elif k == "internal":
            cur["internal"] = v.lower() in ("true", "yes", "1")
        elif k.startswith("change-"):
            cur["change"][k.removeprefix("change-")] = v
        else:
            cur["summary"] = v
    close_part()
    for b in blocks:
        for old, new, line in b["edits"]:
            if new is None:
                raise RecordError(f"{b['entry']}: the `--- replace` at line {line} has no `--- with`")
            if not old.strip():
                raise RecordError(f"{b['entry']}: an empty `--- replace` at line {line}")
        if b["summary"] is not None:
            b["summary"] = " ".join(b["summary"].split()) or None
        if b["section"] is not None:
            b["section"] = b["section"].strip() or None
    ids = [b["entry"].removeprefix("entries/").removesuffix(".md") for b in blocks]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        raise RecordError(f"one block per entry: {', '.join(dup)} has more than one")
    if not blocks:
        raise RecordError("the batch file has no `=== entry <id>` block")
    return blocks


def _ws_pattern(old: str) -> re.Pattern:
    """`old` with each run of spaces and line breaks matching any such run that
    keeps a paragraph break a paragraph break (a folded summary re-wrapped, a
    sentence quoted across a line end)."""
    parts = re.split(r"(\s+)", old.strip())
    out = []
    for i, tok in enumerate(parts):
        if i % 2:
            out.append(r"[ \t]*\n[ \t]*\n\s*" if tok.count("\n") >= 2 else r"(?:[ \t]+\n?[ \t]*|\n[ \t]*)")
        else:
            out.append(re.escape(tok))
    return re.compile("".join(out))


def _replace_once(text: str, old: str, new: str, where: str) -> tuple[str, str | None]:
    n = text.count(old)
    if n > 1:
        raise RecordError(f"{where}: the text occurs {n} times: add surrounding words so it is unique "
                          f"({old[:70]!r})")
    note = None
    if n == 1:
        s = text.index(old)
        e = s + len(old)
    else:
        hits = list(_ws_pattern(old).finditer(text))
        if len(hits) != 1:
            head = " ".join(old.split())[:70]
            raise RecordError(f"{where}: the text is not in the entry{'' if not hits else f' (or occurs {len(hits)} times across line breaks)'}"
                              f": copy it exactly from `outline` or the file ({head!r})")
        s, e = hits[0].span()
        note = "matched across line breaks"
    out = text[:s] + new + text[e:]
    if new == "":
        i, j = s, s
        while i > 0 and out[i - 1] in " \t\n":
            i -= 1
        while j < len(out) and out[j] in " \t\n":
            j += 1
        gap = out[i:j]
        if i > 0 and j < len(out):
            sep = "\n\n" if gap.count("\n") >= 2 else ("\n" if "\n" in gap else " ")
        else:
            sep = gap
        out = out[:i] + sep + out[j:]
    return out, note


def _plan_block(root: Path, b: dict, run_id: str, check_published: bool) -> dict:
    eid = b["entry"].removeprefix("entries/").removesuffix(".md")
    path = entry_path(root, eid)
    original = path.read_text(encoding="utf-8")
    entry = cm.load_entry(path, root=root)
    text, notes = original, []
    for k, (old, new, line) in enumerate(b["edits"], 1):
        text, note = _replace_once(text, old, new, f"{eid} replace #{k} (batch line {line})")
        if note:
            notes.append(f"replace #{k} {note}")
    recs = [u for u in entry.get("updates") or [] if str(u.get("run_id")) == run_id]
    if str(entry.get("run_id")) == run_id:
        mode = "own"
        if not b["edits"]:
            raise RecordError(f"{eid}: this fire created the entry and the block has no replacement")
        if b["summary"] or b["section"] or b["type"]:
            notes.append("this fire created the entry: no record, its summary and section are not used")
    elif recs:
        mode = "amend"
        rec = recs[-1]
        if b["type"] and b["type"] != str(rec.get("type")):
            raise RecordError(f"{eid}: this fire's record is a {rec.get('type')}, the block says {b['type']}: "
                              "one record per fire per entry, keep its type")
        if bool(b["internal"]) and not rec.get("internal"):
            raise RecordError(f"{eid}: this fire's record is reader-facing, the block says internal")
        if b["section"] and rec.get("internal"):
            raise RecordError(f"{eid}: this fire's record is internal and carries no section")
        if b["section"]:
            # A verifier fix that rewrites this
            # fire's section whole was scripted as replacements; the section
            # under this record's own heading is replaced instead
            heading = cm.update_section_heading(str(rec.get("type")), str(rec.get("at")))
            at = text.find("\n" + heading + "\n")
            if at < 0:
                raise RecordError(f"{eid}: no section headed {heading!r} for this fire's record")
            start = at + len(heading) + 2
            nxt = text.find("\n## ", start)
            end = len(text) if nxt < 0 else nxt + 1
            text = text[:start] + "\n" + b["section"].strip() + "\n" + ("\n" if nxt >= 0 else "") + text[end:]
            notes.append("this fire's section replaced whole")
        if b["summary"] is None and not rec.get("internal"):
            # a summary taken from the section follows it, a hand-written one
            # stays unless the section is given whole
            was, now = _own_section(original, str(rec.get("at"))), _own_section(text, str(rec.get("at")))
            old = " ".join(str(rec.get("summary") or "").split())
            if now and now != was and (b["section"] or (was and old == section_summary(was))) \
                    and section_summary(now) != old:
                b["summary"] = section_summary(now)
                notes.append("summary taken from the section")
        if check_published and _published(root, path, run_id):
            raise RecordError(f"{eid}: the {run_id} record is already on origin/main: published records "
                              "are append-only")
        if not b["edits"] and b["summary"] is None and b["fields"] is None and not b["section"] \
                and not b["change"]:
            raise RecordError(f"{eid}: nothing to change")
    else:
        mode = "add"
        if b["type"] not in TYPES:
            raise RecordError(f"{eid}: a new record needs `type:` one of {', '.join(TYPES)}")
        if not b["summary"] and (b["internal"] or not b["section"]):
            raise RecordError(f"{eid}: a new record needs its `--- section`, or `internal: true` with a "
                              "`--- summary`")
        if b["change"] and set(b["change"]) != {"kind", "line"}:
            raise RecordError(f"{eid}: a change line needs both `change-kind:` and `change-line:`")
        if b["internal"] and b["section"]:
            raise RecordError(f"{eid}: an internal record carries no section")
        if not b["internal"] and not b["section"]:
            raise RecordError(f"{eid}: a reader-facing record needs its `--- section` (or `internal: true`)")
    if text != original:
        cm.parse_yaml_subset(cm.split_frontmatter(text)[0])  # a broken frontmatter fails here, before any write
    at = None
    if mode != "own":
        # the moment judged here is the one written, a correction's return depends on it
        at = str(recs[-1].get("at")) if mode == "amend" else _next_at(entry, None)
        rec = recs[-1] if mode == "amend" else {"type": b["type"], "internal": b["internal"], "at": at}
        change = {**(rec.get("change") or {}), **b["change"]}
        if change.get("kind") == "none":
            change = {}
        problems = _refusals(eid, record_problems(root, eid, run_id, text, {**rec, "change": change or None}))
        problems += _backfill(root, eid, text)
        if problems:
            raise RecordError(f"{eid}: " + "; ".join(problems))
    return {"id": eid, "path": path, "original": original, "text": text, "mode": mode,
            "block": b, "notes": notes, "at": at, "internal": bool(b["internal"]) or bool(recs and recs[-1].get("internal"))}


def _final_fields(root: Path, plan: dict, run_id: str, declared: list[str] | None) -> tuple[list[str], str | None]:
    """The `fields` the gate will hold the record to: the diff against the
    commit the fire started from (`changelog-fields`), else the declared and
    local changes; `body` for a reader-facing record whose only change is its
    section."""
    try:
        fields = changed_fields(root, plan["id"], run_id, fire_ref(root, run_id))
        source = "HEAD"
    except Exception:
        local = _fields_between(plan["original"], plan["path"].read_text(encoding="utf-8"), run_id)
        fields = sorted(set(local) | set(declared or []))
        source = "local"
    if not plan["internal"] and "body" not in fields:
        fields.append("body")
    note = None
    if declared is not None and set(declared) != set(fields) and source == "HEAD":
        note = f"declared [{', '.join(declared)}], the diff says [{', '.join(fields)}]: wrote the diff's"
    return fields, note


def apply_batch(root: Path, run_id: str, text: str, check_only: bool = False,
                check_published: bool = True) -> list[str]:
    """Validate every block, then write every entry, restoring all of them when
    one write fails. Returns one line per entry."""
    if not run_id:
        raise RecordError("--run-id is required")
    plans = [_plan_block(root, b, run_id, check_published) for b in parse_batch(text)]
    out: list[str] = []
    if check_only:
        for p in plans:
            what = {"own": "own entry, no record", "amend": "amend this fire's record",
                    "add": f"add {'an internal' if p['internal'] else 'an' if str(p['block']['type'])[:1] in 'aeiou' else 'a'} "
                           f"{p['block']['type']} record"}[p["mode"]]
            out.append(f"{p['id']}: {what}, {len(p['block']['edits'])} replacement(s)"
                       + "".join(f"; {n}" for n in p["notes"]) + f"; {bound_line(p['text'], p['original'])}")
        return out
    done: list[dict] = []
    try:
        for p in plans:
            b = p["block"]
            done.append(p)
            if p["text"] != p["original"]:
                p["path"].write_text(p["text"], encoding="utf-8")
            if p["mode"] == "own":
                cm.load_entry(p["path"], root=root)
                out.append(f"{p['id']}: own entry, {len(b['edits'])} replacement(s), no record"
                           + "".join(f"; {n}" for n in p["notes"]) + f"; {bound_line(p['text'], p['original'])}")
                continue
            if p["mode"] == "add":
                provisional = b["fields"] or _fields_between(p["original"], p["text"], run_id) or ["body"]
                at = add(root, p["id"], b["type"], run_id, provisional, b["summary"], b["section"],
                         p["internal"], at=p["at"], change=b["change"] or None, check_change=False)
                verb = f"{b['type']}{' (internal)' if p['internal'] else ''} at {at}"
            else:
                at = amend(root, p["id"], run_id, b["summary"], None, None, check_published=False,
                           change=b["change"] or None, check_change=False) \
                    if b["summary"] is not None or b["change"] else None
                verb = "this fire's record amended"
            fields, note = _final_fields(root, p, run_id, b["fields"])
            cur = [u for u in cm.load_entry(p["path"], root=root).get("updates") or []
                   if str(u.get("run_id")) == run_id][-1]
            if [str(f) for f in cur.get("fields") or []] != fields:
                amend(root, p["id"], run_id, None, fields, None, check_published=False, check_change=False)
            if note:
                p["notes"].append(note)
            out.append(f"{p['id']}: {verb}, {len(b['edits'])} replacement(s), fields [{', '.join(fields)}]"
                       + "".join(f"; {n}" for n in p["notes"])
                       + f"; {bound_line(p['path'].read_text(encoding='utf-8'), p['original'])}")
    except Exception as exc:
        for p in done:
            p["path"].write_text(p["original"], encoding="utf-8")
        if isinstance(exc, RecordError):
            raise RecordError(f"{exc} (every entry of the batch restored, nothing written)") from exc
        raise RecordError(f"{type(exc).__name__}: {exc} (every entry of the batch restored, nothing written)") from exc
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="append this fire's record")
    a.add_argument("entry")
    a.add_argument("type", choices=TYPES)
    a.add_argument("--run-id", required=True)
    a.add_argument("--fields", required=True, help="comma-separated, e.g. cves,body")
    a.add_argument("--summary")
    a.add_argument("--summary-file")
    a.add_argument("--section-file")
    a.add_argument("--internal", action="store_true")
    a.add_argument("--at")
    a.add_argument("--change-kind", choices=CHANGE_KINDS, help="what returns the entry to the feed. On an entry older "
                   "than 30 days only exploited, priority (raised) or withdrawn (a fix withdrawn or reissued)")
    a.add_argument("--change-line", help="what changed and what the reader does differently, at most 25 words")
    m = sub.add_parser("amend", help="replace this fire's own unpublished record's summary/fields")
    m.add_argument("entry")
    m.add_argument("--run-id", required=True)
    m.add_argument("--summary")
    m.add_argument("--summary-file")
    g = m.add_mutually_exclusive_group()
    g.add_argument("--fields")
    g.add_argument("--add-fields")
    m.add_argument("--change-kind", choices=CHANGE_KINDS + ("none",), help="`none` removes the change line")
    m.add_argument("--change-line")
    d = sub.add_parser("diff", help="the fields this fire changed against a base")
    d.add_argument("entry")
    d.add_argument("--run-id", required=True)
    d.add_argument("--base", default="HEAD")
    o = sub.add_parser("outline", help="every part against its word bound and a line-numbered paragraph map (several entries "
                                       "in one call)")
    o.add_argument("entry", nargs="+")
    rv = sub.add_parser("review", help="an updated entry's current state and changes, history collapsed")
    rv.add_argument("entry")
    rv.add_argument("--run-id", required=True)
    rv.add_argument("--base", default=None, help="default: work/<run-id>/base.sha, else HEAD")
    rv.add_argument("--diff", action="store_true",
                    help="append this fire's word diff against the base (removed [-...-], added {+...+})")
    rv.add_argument("--out", help="write the view to this file and print one line (a verifier Reads it whole)")
    kt = sub.add_parser("kev-tag", help="add cisa-kev to CVEs the entry already calls exploited, "
                                        "with one internal record")
    kt.add_argument("entry")
    kt.add_argument("cves", nargs="+")
    kt.add_argument("--run-id", required=True)
    kt.add_argument("--at")
    ap_ = sub.add_parser("apply", help="one batch file of replacements and records over several entries, "
                                       "all or nothing")
    ap_.add_argument("--run-id", required=True)
    ap_.add_argument("--file", required=True, help="the batch file (format: `parse_batch`)")
    ap_.add_argument("--check", action="store_true", help="validate and print the plan, write nothing")
    pth = sub.add_parser("path", help="the entries/<date>/<slug>.md path of a new entry")
    pth.add_argument("title")
    pth.add_argument("--date", required=True, help="discovered_at's UTC date, YYYY-MM-DD")
    pth.add_argument("--current", help="a retitled unpublished entry's present path: not a clash with itself")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    try:
        if args.cmd == "path":
            print(new_entry_path(root, args.title, args.date, args.current))
            return 0
        if args.cmd == "kev-tag":
            print(kev_tag(root, args.entry, args.run_id, args.cves, args.at, _kev_listing()))
            return 0
        if args.cmd == "apply":
            lines = apply_batch(root, args.run_id, Path(args.file).read_text(encoding="utf-8"), args.check)
            print("\n".join(lines))
            if not args.check:
                print(f"next: python3 tools/check_run.py {args.run_id} --fast")
            return 0
        if args.cmd == "outline":
            print("\n\n".join(outline(root, e) for e in args.entry))
            return 0
        if args.cmd == "review":
            base = args.base or review_base(root, args.run_id)
            text = review(root, args.entry, args.run_id, base)
            if args.diff:
                text = text.rstrip("\n") + "\n\n" + review_diff(root, args.entry, base)
            if args.out:
                out = Path(args.out)
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(text, encoding="utf-8")
                print(f"{args.entry}: wrote {args.out} ({len(text.splitlines())} lines, {len(text)} characters): "
                      "Read it whole, once")
            else:
                print(text)
            return 0
        if args.cmd == "add":
            summary = read_summary(args)  # None: taken from the section
            section = (Path(args.section_file).read_text(encoding="utf-8")
                       if args.section_file else None)
            at = add(root, args.entry, args.type, args.run_id, parse_fields(args.fields),
                     summary, section, args.internal, args.at, change=read_change(args))
            print(f"{args.entry}: {args.type}{' (internal)' if args.internal else ''} at {at}; "
                  f"{bound_line(entry_path(root, args.entry).read_text(encoding='utf-8'))}")
        elif args.cmd == "amend":
            at = amend(root, args.entry, args.run_id, read_summary(args),
                       parse_fields(args.fields) if args.fields else None,
                       parse_fields(args.add_fields) if args.add_fields else None,
                       change=read_change(args, partial=True))
            print(f"{args.entry}: record at {at} amended; "
                  f"{bound_line(entry_path(root, args.entry).read_text(encoding='utf-8'))}")
        else:
            print(",".join(changed_fields(root, args.entry, args.run_id, args.base)))
    except RecordError as exc:
        print(f"entry_record: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

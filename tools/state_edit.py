#!/usr/bin/env python3
"""Edit state/cves_seen.json and sources/sources.json in their own format (v4.26).

Both files are `json.dumps(indent=1, ensure_ascii=True)` plus a trailing
newline, in insertion order. A fire that re-dumps either file any other way
(indent 2, raw UTF-8, sorted keys) produces a 10-20k-line diff that hides its
real change and costs every later reader; the 2026-11-28 and 2026-12-02 fires
both did, and restored the minimal diff by hand. This tool is the one writer
the prompts name: every command loads the file, changes only the records it
names, and writes it back byte-identical everywhere else (the style is read
from the file, never assumed).

  cve <CVE-ID> --title T --source URL [--date YYYY-MM-DD] [--replace]
        add the record, or bump `last_seen`. An existing title or source is
        kept unless --replace says the new one is better information (v4.31:
        a bump that passed --title silently overwrote a curated title).
        Prints `added` or `bumped`.
  cve-remove <CVE-ID>            drop an id that turned out invalid
  source <id> --set key=value [--set ...] [--note TEXT] [--date YYYY-MM-DD]
        set fields on one record (values parse as JSON when they can:
        numbers, null, lists; otherwise strings); --note appends
        " | <date> <TEXT>" to the append-only `notes`.
  source-add --file record.json  append a new (candidate) record; the id must
        be new and the record carries publisher/url/category/status/tier
        (`source-add --shape` prints the shape, counters default to 0).
  promote --run-id <run-id> [--dry-run]
        flip every candidate cited by published entries from 3 or more
        distinct runs (run_summary's `promotion_due`) to `active`, each with
        a dated note (v4.64: fires read the list and left it, 20min-ch sat
        at six contributing runs). `publish_run.py close` runs it.
  check                          verify both files are in canonical form

Stdlib only. `last_updated` moves to today on every write.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CVES = ROOT / "state" / "cves_seen.json"
SOURCES = ROOT / "sources" / "sources.json"
CVE_RE = re.compile(r"^CVE-\d{4}-\d{4,7}$")


def _today() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _style(text: str) -> dict:
    indent = 1
    for ln in text.splitlines()[1:]:
        stripped = ln.lstrip(" ")
        if stripped:
            indent = (len(ln) - len(stripped)) or None
            break
    return {"indent": indent, "ensure_ascii": not any(ord(c) > 127 for c in text),
            "newline": text.endswith("\n")}


def load(path: Path) -> tuple[dict, dict]:
    text = path.read_text(encoding="utf-8")
    return json.loads(text), _style(text)


def dump(path: Path, data: dict, style: dict) -> None:
    out = json.dumps(data, indent=style["indent"], ensure_ascii=style["ensure_ascii"])
    path.write_text(out + ("\n" if style["newline"] else ""), encoding="utf-8")


def _parse_value(raw: str):
    try:
        return json.loads(raw)
    except ValueError:
        return raw


# ---------------------------------------------------------------------------

# A stored title that states the CVE has no fix (see cmd_cve).
_NO_FIX_RE = re.compile(r"\b(?:not fixed|unfixed|no fix(?:ed release)?|no patch|unpatched|left open)\b",
                        re.IGNORECASE)


# The CVE index shows a title's first 180 characters (site/build.py
# CVE_INDEX_TITLE_CHARS): 297 of 1,810 stored titles ran past it on
# 2026-12-07, the longest a whole finding of 795.
TITLE_CHARS = 180


def cmd_cve(args) -> int:
    cid = args.cve_id.strip().upper()
    if not CVE_RE.match(cid):
        print(f"state_edit: {cid!r} is not a CVE id", file=sys.stderr)
        return 2
    if args.title and len(args.title) > TITLE_CHARS:
        print(f"note {cid}: the title is {len(args.title)} characters and the CVE index shows "
              f"{TITLE_CHARS}. A title is one line, product, flaw class and fix state, the rest "
              "belongs to the entry")
    data, style = load(CVES)
    date = args.date or _today()
    for rec in data["cves"]:
        if rec.get("id") == cid:
            changed = []
            if rec.get("last_seen") != date and date > str(rec.get("last_seen") or ""):
                rec["last_seen"] = date
                changed.append("last_seen")
            kept = []
            for key, new in (("title", args.title), ("primary_source_url", args.source)):
                if not new or new == rec.get(key):
                    continue
                if rec.get(key) and not args.replace:
                    kept.append(f"{key} {rec.get(key)!r}")
                    continue
                rec[key] = new
                changed.append(key)
            for k in kept:
                print(f"kept {cid} {k} (pass --replace when the new value is better information)")
            # The title is the CVE page's description on the site, so a title
            # that still says "not fixed" after a fix shipped misleads every
            # reader (CVE-2026-115560 kept its October "not fixed" title after
            # the November entry recorded the fix, site review 2026-12-06).
            stale = _NO_FIX_RE.search(str(rec.get("title") or ""))
            if stale and not (args.replace and args.title):
                print(f"check {cid}: its title says {stale.group(0)!r}. If this fire records a fix, "
                      "re-run with --title \"<current state>\" --replace")
            if changed:
                data["last_updated"] = _today()
                dump(CVES, data, style)
            print(f"bumped {cid}: {', '.join(changed) or 'no change'}")
            return 0
    if not (args.title and args.source):
        print(f"state_edit: {cid} is new — --title and --source are required", file=sys.stderr)
        return 2
    # field order of the existing records (alphabetical today)
    data["cves"].append({"first_seen": date, "id": cid, "last_seen": date,
                         "primary_source_url": args.source, "title": args.title})
    data["last_updated"] = _today()
    dump(CVES, data, style)
    print(f"added {cid}")
    return 0


def cmd_cve_remove(args) -> int:
    data, style = load(CVES)
    before = len(data["cves"])
    data["cves"] = [r for r in data["cves"] if r.get("id") != args.cve_id.strip().upper()]
    if len(data["cves"]) == before:
        print(f"state_edit: {args.cve_id} not in cves_seen.json", file=sys.stderr)
        return 1
    data["last_updated"] = _today()
    dump(CVES, data, style)
    print(f"removed {args.cve_id}")
    return 0


def cmd_source(args) -> int:
    data, style = load(SOURCES)
    rec = next((s for s in data["sources"] if s.get("id") == args.source_id), None)
    if rec is None:
        print(f"state_edit: no sources.json record {args.source_id!r}", file=sys.stderr)
        return 2
    changed = []
    for item in args.set or []:
        if "=" not in item:
            print(f"state_edit: --set wants key=value, got {item!r}", file=sys.stderr)
            return 2
        key, raw = item.split("=", 1)
        key = key.strip()
        if key in ("id", "notes"):
            print(f"state_edit: {key} is not settable (ids are permanent; notes are append-only, "
                  "use --note)", file=sys.stderr)
            return 2
        value = _parse_value(raw)
        errors = vocab_errors({key: value}, data, [key])
        if errors:
            print("state_edit: " + "; ".join(errors), file=sys.stderr)
            return 2
        if rec.get(key) != value:
            rec[key] = value
            changed.append(key)
    if args.note:
        sep = " | " if rec.get("notes") else ""
        rec["notes"] = f"{rec.get('notes') or ''}{sep}{args.date or _today()} {args.note.strip()}"
        changed.append("notes")
    if changed:
        data["last_updated"] = _today()
        dump(SOURCES, data, style)
    print(f"{args.source_id}: {', '.join(changed) or 'no change'}")
    return 0


def cmd_promote(args) -> int:
    sys.path.insert(0, str(ROOT / "tools"))
    sys.path.insert(0, str(ROOT / "site"))
    import run_summary  # noqa: PLC0415 — it reads the entry store through content_model
    data, style = load(SOURCES)
    due = run_summary._promotion_due(data["sources"], args.after)
    if not due:
        print("promote: no candidate is due")
        return 0
    by_id = {s.get("id"): s for s in data["sources"]}
    done, changes = [], []
    for d in due:
        rec = by_id.get(d["id"])
        if not rec or rec.get("status") != "candidate":
            continue
        done.append(f"{d['id']} ({d['contributing_runs']} runs)")
        changes.append({"id": d["id"], "change": (
            f"promoted candidate to active at close: cited by published entries from "
            f"{d['contributing_runs']} distinct runs")})
        if args.dry_run:
            continue
        rec["status"] = "active"
        sep = " | " if rec.get("notes") else ""
        rec["notes"] = (f"{rec.get('notes') or ''}{sep}{_today()} ({args.run_id}): promoted candidate to "
                        f"active, cited by published entries from {d['contributing_runs']} distinct runs "
                        f"(latest {d['last_run_id']}; sources.promotion_due)")
    if done and not args.dry_run:
        data["last_updated"] = _today()
        dump(SOURCES, data, style)
        if args.record:
            _record_changes(args.run_id, changes)
    print(("promote (dry run): would promote " if args.dry_run else "promote: promoted ")
          + (", ".join(done) or "nothing"))
    return 0


def _record_changes(run_id: str, changes: list[dict]) -> None:
    """v4.87: `publish_run close` promotes after the fire wrote its record
    keys, so the promotion goes into `sources_changed[]` here, appended once."""
    sys.path.insert(0, str(ROOT / "tools"))
    import run_record  # noqa: PLC0415
    if not run_record.record_path(run_id).is_file():
        return
    have = list(run_record.load_record(run_id).get("sources_changed") or [])
    seen = {(c.get("id"), "promoted" in str(c.get("change") or "")) for c in have if isinstance(c, dict)}
    new = [c for c in changes if (c["id"], True) not in seen]
    if new:
        run_record.set_keys(run_id, {"sources_changed": have + new})


REQUIRED = ("id", "publisher", "url", "category", "status", "tier", "fetch_method", "reliability")
# v4.122 (2026-12-13 retro R6): source-add took `fetch_method: extract` for two
# candidates and the gate then FAILed sources-schema. Each field's vocabulary is
# the top-level map of the same name in sources.json (keys starting "_" are notes).
VOCAB = {"fetch_method": "fetch_methods", "tier": "tiers", "status": "statuses",
         "reliability": "reliability_codes", "category": "categories"}


def vocab_errors(rec: dict, data: dict, keys=None) -> list[str]:
    """Each controlled field of a source record outside its sources.json vocabulary,
    named with the allowed values."""
    out = []
    for key in keys or VOCAB:
        if key not in rec or key not in VOCAB:
            continue
        top = data.get(VOCAB[key])
        allowed = [k for k in (top.keys() if isinstance(top, dict) else top or []) if not str(k).startswith("_")]
        if not allowed:
            continue
        values = rec[key] if isinstance(rec[key], list) else [rec[key]]
        bad = [v for v in values if v not in allowed]
        if bad:
            out.append(f"{key} {', '.join(map(str, bad))} is not in the vocabulary ({', '.join(map(str, allowed))})")
    return out


# A candidate record's shape (v4.66): the 2026-12-04 03:55Z fire read earlier
# records in two calls to learn it. The counters and last_successful_fetch
# default when left out.
SOURCE_SHAPE = {
    "id": "publisher-short-id", "publisher": "Publisher (host)", "category": ["vendor-psirt"],
    "language": ["en"], "url": "https://example.org/security/", "rss_url": "https://example.org/feed",
    "fetch_method": "rss", "reliability": "B", "tier": "standard", "status": "candidate",
    "notes": "Added <run-id>: why it is worth reading, and how it reads (feed, extract, reader)."}
COUNTER_DEFAULTS = {"consecutive_fetch_failures": 0, "consecutive_failures": 0,
                    "consecutive_quiet_periods": 0}


def cmd_source_add(args) -> int:
    if args.shape:
        print(json.dumps(SOURCE_SHAPE, indent=1, ensure_ascii=False))
        data, _ = load(SOURCES)
        for key, top in VOCAB.items():
            vals = data.get(top)
            vals = [k for k in (vals.keys() if isinstance(vals, dict) else vals or []) if not str(k).startswith("_")]
            print(f"# {key}: {', '.join(map(str, vals))}")
        return 0
    if not args.file:
        print("state_edit: give --file record.json (the shape: source-add --shape)", file=sys.stderr)
        return 2
    data, style = load(SOURCES)
    rec = json.loads(Path(args.file).read_text(encoding="utf-8"))
    rec.setdefault("last_successful_fetch", _today())
    for key, value in COUNTER_DEFAULTS.items():
        rec.setdefault(key, value)
    missing = [k for k in REQUIRED if k not in rec]
    if missing:
        print(f"state_edit: new record lacks {missing} (the shape: source-add --shape)", file=sys.stderr)
        return 2
    if "name" in rec:
        print("state_edit: the canonical field is `publisher`, never `name`", file=sys.stderr)
        return 2
    if not isinstance(rec.get("category"), list):
        print("state_edit: `category` is always a list", file=sys.stderr)
        return 2
    if any(s.get("id") == rec["id"] for s in data["sources"]):
        print(f"state_edit: id {rec['id']!r} exists — use `source {rec['id']} --set`", file=sys.stderr)
        return 2
    errors = vocab_errors(rec, data)
    if errors:
        print("state_edit: " + "; ".join(errors), file=sys.stderr)
        return 2
    data["sources"].append(rec)
    data["last_updated"] = _today()
    dump(SOURCES, data, style)
    print(f"added source {rec['id']} ({rec['status']})")
    return 0


def cmd_check(_args) -> int:
    bad = 0
    for path in (CVES, SOURCES):
        text = path.read_text(encoding="utf-8")
        data = json.loads(text)
        canon = json.dumps(data, indent=1, ensure_ascii=True) + "\n"
        if text != canon:
            bad += 1
            print(f"{path.relative_to(ROOT)}: NOT canonical (indent=1, ASCII escapes, trailing "
                  "newline) — restore it with `git checkout` and redo the edit through this tool")
        else:
            print(f"{path.relative_to(ROOT)}: canonical")
    return 1 if bad else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("cve")
    p.add_argument("cve_id")
    p.add_argument("--title")
    p.add_argument("--source")
    p.add_argument("--date")
    p.add_argument("--replace", action="store_true",
                   help="replace an existing title/source with the given one")
    p = sub.add_parser("cve-remove")
    p.add_argument("cve_id")
    p = sub.add_parser("source")
    p.add_argument("source_id")
    p.add_argument("--set", action="append")
    p.add_argument("--note")
    p.add_argument("--date")
    p = sub.add_parser("source-add")
    p.add_argument("--file")
    p.add_argument("--shape", action="store_true", help="print a candidate record's shape and exit")
    p = sub.add_parser("promote")
    p.add_argument("--run-id", required=True)
    p.add_argument("--after", type=int, default=3, help="contributing runs that earn promotion")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--record", action="store_true",
                   help="also append each promotion to the run record's sources_changed[]")
    sub.add_parser("check")
    args = ap.parse_args(argv)
    return {"cve": cmd_cve, "cve-remove": cmd_cve_remove, "source": cmd_source,
            "source-add": cmd_source_add, "promote": cmd_promote, "check": cmd_check}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())

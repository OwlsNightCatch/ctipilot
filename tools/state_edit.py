#!/usr/bin/env python3
"""Edit state/cves_seen.json and sources/sources.json in their own format.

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
        kept unless --replace says the new one is better information (a bump that passed --title
        silently overwrote a curated title).
        Prints `added` or `bumped`. --source is the http(s) URL of the page,
        anything else is refused: the site and the STIX export link it.
  cve-remove <CVE-ID>            drop an id that turned out invalid
  source <id> --set key=value [--set ...] [--note TEXT] [--date YYYY-MM-DD]
        set fields on one record (values parse as JSON when they can:
        numbers, null, lists; otherwise strings); --note appends
        " | <date> <TEXT>" to the append-only `notes`.
  source-add --file record.json  append a new (candidate) record; the id must
        be new and the record carries publisher/url/category/status/tier
        (`source-add --shape` prints the shape, counters default to 0).
  promote --run-id <run-id> [--dry-run]
        flip every candidate cited by published entries from runs on 3 or
        more distinct days (run_summary's `promotion_due`) to `active`, each with
        a dated note (fires read the list and left it, 20min-ch sat
        at six contributing runs). `publish_run.py close` runs it.
  ledger <run-id> [--dry-run]    the fire's source bookkeeping from its research
        agents' `source_ledger` rows (2026-12-14 retro R4: every fire wrote a
        loop of its own, 51 to 177 records a fire). A row with items returned:
        `last_successful_fetch` today, failure and quiet counters reset. A row
        answered with none: `last_successful_fetch` today, failure counters
        reset, `consecutive_quiet_periods` +1. A row whose source is in a
        `fetch_failures` list and returned nothing: `consecutive_fetch_failures`
        +1. A row not attempted, or attempted through a search engine only, is
        left alone. Counters count from the fire's base commit, so a second
        call changes nothing, and a counter the fire set by hand is kept.
        A period is a day: a source that already answered quiet, or failed, in
        an earlier fire of the same day moves no counter again, so the
        lifecycle's "3 quiet periods" means three days at any cadence.
  check                          verify both files are in canonical form and
        every CVE record's source is a URL

Stdlib only, except `ledger`, which reads the findings YAML. `last_updated` moves
to today on every write.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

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


def title_chars() -> int:
    """How much of a CVE's title the CVE index shows. The site owns the number
    (`CVE_TITLE_CHARS` in site/content_model.py), so the note cannot drift from
    the page: the longest stored title was a whole finding of 795 characters."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "site"))
    import content_model  # noqa: PLC0415
    return content_model.CVE_TITLE_CHARS


def is_url(value) -> bool:
    """An http or https URL with a host. Two rows held an entry id until
    2026-12-26, and the STIX export was invalid for as long."""
    text = str(value or "")
    try:
        parts = urlsplit(text)
        return parts.scheme in ("http", "https") and bool(parts.hostname) and not re.search(r"\s", text)
    except ValueError:
        return False


def cmd_cve(args) -> int:
    cid = args.cve_id.strip().upper()
    if not CVE_RE.match(cid):
        print(f"state_edit: {cid!r} is not a CVE id", file=sys.stderr)
        return 2
    if args.source is not None and not is_url(args.source):
        print(f"state_edit: --source {args.source!r} is no http(s) URL. Pass the address of the page that "
              "states the flaw, the primary's sources[].url in the entry's frontmatter, never an entry id. "
              "Nothing was written", file=sys.stderr)
        return 2
    if args.title and len(args.title) > title_chars():
        print(f"note {cid}: the title is {len(args.title)} characters and the CVE index shows "
              f"{title_chars()}. A title is one line, product, flaw class and fix state, the rest "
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
    """`publish_run close` promotes after the fire wrote its record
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
# Each field's vocabulary is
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


# A candidate record's shape: the 2026-12-04 03:55Z fire read earlier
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


# A ledger row read through a search engine only fetched nothing of the
# source's own (the 2026-12-14 fire left prodaft alone for that reason).
_SEARCH_ONLY = re.compile(r"^\s*(?:web ?search|news-search|google news)\b[^+]*$", re.I)


def _ledger(run_id: str) -> tuple[dict, set]:
    """Every findings file's source_ledger rows merged by id, and the ids its
    fetch_failures name."""
    import yaml  # the research agents' findings files are YAML (findings_close.py reads them the same way)
    rows: dict[str, dict] = {}
    failed: set[str] = set()
    for path in sorted((ROOT / "work" / run_id).glob("findings.*.yaml")):
        try:
            doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as exc:
            raise SystemExit(f"state_edit: {path.name} does not parse ({exc}), fix it with findings_close.py first")
        for f in doc.get("fetch_failures") or []:
            if isinstance(f, dict) and f.get("id"):
                failed.add(str(f["id"]))
        for r in doc.get("source_ledger") or []:
            if not isinstance(r, dict) or not r.get("id"):
                continue
            agg = rows.setdefault(str(r["id"]), {"attempted": False, "returned": 0, "fetched": False})
            if r.get("attempted") is True:
                agg["attempted"] = True
                if not _SEARCH_ONLY.search(str(r.get("transport") or "")):
                    agg["fetched"] = True
            try:
                agg["returned"] += int(r.get("returned") or 0)
            except (TypeError, ValueError):
                pass
    return rows, failed


def _base_sources(run_id: str) -> dict:
    """sources.json as the fire found it: its base commit, else HEAD."""
    import subprocess
    base = ROOT / "work" / run_id / "base.sha"
    rev = base.read_text(encoding="utf-8").strip() if base.exists() else "HEAD"
    out = subprocess.run(["git", "show", f"{rev}:sources/sources.json"], cwd=ROOT,
                         capture_output=True, text=True)
    if out.returncode:
        return {}
    return {s.get("id"): s for s in json.loads(out.stdout).get("sources") or []}


def _counted_today(run_id: str) -> tuple[set, set]:
    """(quiet ids, failed ids) of the earlier intel fires of the run's day."""
    quiet: set[str] = set()
    down: set[str] = set()
    for d in sorted((ROOT / "work").glob(f"{run_id[:10]}T*-intel")):
        if d.name >= run_id:
            continue
        try:
            rows, failed = _ledger(d.name)
        except SystemExit:  # an earlier fire's broken file is not this fire's to fix
            continue
        for sid, row in rows.items():
            if row["attempted"] and not row["returned"]:
                if sid in failed:
                    down.add(sid)
                elif row["fetched"]:
                    quiet.add(sid)
    return quiet, down


def cmd_ledger(args) -> int:
    run_id = args.run_id
    if not re.match(r"^\d{4}-\d{2}-\d{2}T\d{4}Z", run_id):
        print(f"state_edit: {run_id!r} is not a run id", file=sys.stderr)
        return 2
    if not (ROOT / "work" / run_id).is_dir():
        print(f"state_edit: no work/{run_id}/", file=sys.stderr)
        return 2
    day = run_id[:10]
    rows, failed = _ledger(run_id)
    if not rows:
        print(f"state_edit: no source_ledger rows under work/{run_id}/findings.*.yaml", file=sys.stderr)
        return 2
    data, style = load(SOURCES)
    base = _base_sources(run_id)
    by_id = {s.get("id"): s for s in data["sources"]}
    groups: dict[str, list[str]] = {k: [] for k in ("used", "quiet", "failed", "left", "kept", "unknown", "same_day")}
    quiet_today, down_today = _counted_today(run_id)

    def count(rec: dict, old: dict, key: str, done: set) -> None:
        if rec["id"] in done:
            groups["same_day"].append(rec["id"])
            return
        start = int(old.get(key) or 0)
        now = int(rec.get(key) or 0)
        if now not in (start, start + 1):
            groups["kept"].append(f"{rec['id']}.{key}={now}")
            return
        rec[key] = start + 1

    changed = 0
    for sid, row in rows.items():
        rec = by_id.get(sid)
        if rec is None:
            groups["unknown"].append(sid)
            continue
        before = json.dumps(rec, sort_keys=True)
        old = base.get(sid) or rec
        if not row["attempted"]:
            groups["left"].append(sid)
            continue
        if row["returned"] > 0:
            groups["used"].append(sid)
            rec["last_successful_fetch"] = day
            for key in ("consecutive_fetch_failures", "consecutive_failures", "consecutive_quiet_periods"):
                if key in rec or key != "consecutive_failures":
                    rec[key] = 0
        elif sid in failed:
            groups["failed"].append(sid)
            count(rec, old, "consecutive_fetch_failures", down_today)
        elif not row["fetched"]:
            groups["left"].append(sid)
            continue
        else:
            groups["quiet"].append(sid)
            rec["last_successful_fetch"] = day
            for key in ("consecutive_fetch_failures", "consecutive_failures"):
                if key in rec or key != "consecutive_failures":
                    rec[key] = 0
            count(rec, old, "consecutive_quiet_periods", quiet_today)
        changed += json.dumps(rec, sort_keys=True) != before
    if changed and not args.dry_run:
        data["last_updated"] = _today()
        dump(SOURCES, data, style)
    print(f"ledger {run_id}: {len(groups['used'])} used, {len(groups['quiet'])} quiet, "
          f"{len(groups['failed'])} failed, {len(groups['left'])} left alone (not attempted or search only), "
          f"{changed} record(s) {'would change' if args.dry_run else 'changed'}")
    for key, label in (("failed", "consecutive_fetch_failures +1"), ("left", "left alone"),
                       ("kept", "hand-set counter kept"), ("same_day", "counted by an earlier fire today"), ("unknown", "no sources.json record (skipped)")):
        if groups[key]:
            print(f"  {label}: {', '.join(groups[key])}")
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
        for rec in data["cves"] if path == CVES else []:
            if not is_url(rec.get("primary_source_url")):
                bad += 1
                print(f"{rec.get('id')}: primary_source_url {rec.get('primary_source_url')!r} is no URL. Fix it with "
                      f"`state_edit.py cve {rec.get('id')} --source <primary URL> --replace --date {rec.get('last_seen')}`")
    sys.path.insert(0, str(ROOT / "tools"))
    import work_state  # noqa: PLC0415
    for rel in work_state.FILES:
        path = ROOT / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        if text != work_state.dump(json.loads(text)):
            bad += 1
            print(f"{rel}: NOT canonical. Restore it with `git checkout`, `python3 tools/prune_work.py --save` writes it")
        else:
            print(f"{rel}: canonical")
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
    p.add_argument("--after", type=int, default=3, help="distinct days with a contributing run that earn promotion")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--record", action="store_true",
                   help="also append each promotion to the run record's sources_changed[]")
    p = sub.add_parser("ledger")
    p.add_argument("run_id")
    p.add_argument("--dry-run", action="store_true")
    sub.add_parser("check")
    args = ap.parse_args(argv)
    return {"cve": cmd_cve, "cve-remove": cmd_cve_remove, "source": cmd_source,
            "source-add": cmd_source_add, "promote": cmd_promote, "ledger": cmd_ledger,
            "check": cmd_check}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())

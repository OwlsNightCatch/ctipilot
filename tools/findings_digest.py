#!/usr/bin/env python3
"""Triage view of a fire's research findings, then the full rows only where needed.

    python3 tools/findings_digest.py <run-id> [--domains S1,S3]
    python3 tools/findings_digest.py <run-id> --items S1#1,S3#2

The main agent used to Read every `work/<run-id>/findings.S*.yaml` whole: 152 K
characters on the 2026-12-02 16:11Z fire, about 40 % of it the `claims:` rows,
evidence and notes of items the triage then dropped, and a quarter of the rest
the per-record `source_ledger`, which `run_record.py subagent` already reads.
Every character stays in the context and is re-read on every later turn.

The default view is what Phase 2 triages on: per domain the ledger's open
records (the slice-completion check), the coverage gaps and candidate
sources, and per item its title, novelty, verification and confidence, CVEs,
entities, products, primary source, nexus, borderline reason and summary.
`--items` prints the named items whole (claims, evidence, extended notes, all
sources, the domain's `cve_table` rows for their CVEs): the claim table the
composer builds from, for the items that will publish.

Item ids are `<domain>#<n>`, 1-based in file order. Stdlib plus PyYAML.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
HEADER_KEYS = {"domain", "run_id", "model", "model_id", "started_at", "ended_at", "duration_seconds",
               "self_telemetry", "items", "source_ledger", "retro", "cve_table", "coverage_gaps",
               "candidate_sources", "fetch_failures", "surface_sweep"}
WIDTH = 10 ** 6


def _files(run_id: str, domains: set[str] | None) -> list[tuple[str, Path]]:
    out = []
    for path in sorted((ROOT / "work" / run_id).glob("findings.*.yaml")):
        name = path.name[len("findings."):-len(".yaml")]
        if domains and name not in domains:
            continue
        out.append((name, path))
    return out


def _load(path: Path) -> tuple[dict | None, str | None]:
    try:
        text = path.read_text(encoding="utf-8")
        doc = yaml.safe_load(text)
    except (OSError, yaml.YAMLError) as exc:
        return None, f"{type(exc).__name__}: {str(exc)[:200]}"
    if not isinstance(doc, dict):
        return None, "not a mapping"
    versions_as_text(doc, text)
    return doc, None


def _as_written(typed, written):
    """`written` (the same node, every scalar as text) where `typed` is a
    scalar YAML read as a number, a date or a truth value."""
    if isinstance(typed, list) and isinstance(written, list) and len(typed) == len(written):
        return [_as_written(t, w) for t, w in zip(typed, written)]
    if isinstance(typed, (str, dict, list)) or typed is None or not isinstance(written, str):
        return typed
    return written


def versions_as_text(doc: dict, text: str) -> None:
    """Hand the versions of every `cve_table` row on as the worker wrote them.
    YAML reads a bare `5.10` as the number 5.1 and a bare `2026-12-05` as a
    date, and a digest that prints those would give the main agent a version no
    page states. `findings_close.py --check` refuses such a row, but a digest is
    also read of a file that never closed."""
    tables = [doc.get("cve_table")] + [it.get("cve_table") for it in doc.get("items") or [] if isinstance(it, dict)]
    if not any(isinstance(t, list) and t for t in tables):
        return
    try:
        raw = yaml.load(text, Loader=yaml.BaseLoader)  # noqa: S506 (BaseLoader builds text only)
    except yaml.YAMLError:
        return
    raw_items = [it for it in (raw.get("items") or []) if isinstance(it, dict)] if isinstance(raw, dict) else []
    raw_tables = [raw.get("cve_table") if isinstance(raw, dict) else None] + [it.get("cve_table") for it in raw_items]
    if len(raw_tables) != len(tables):
        return
    for typed, written in zip(tables, raw_tables):
        if not (isinstance(typed, list) and isinstance(written, list) and len(typed) == len(written)):
            continue
        for row, src in zip(typed, written):
            if not (isinstance(row, dict) and isinstance(src, dict)):
                continue
            for key in ("affected", "fixed", "fixed_versions"):
                if key in row and key in src:
                    row[key] = _as_written(row[key], src[key])
            ranges, src_ranges = row.get("affected_ranges"), src.get("affected_ranges")
            if isinstance(ranges, list) and isinstance(src_ranges, list) and len(ranges) == len(src_ranges):
                for r, w in zip(ranges, src_ranges):
                    if isinstance(r, dict) and isinstance(w, dict):
                        for key in ("introduced", "fixed", "last_affected"):
                            if key in r and key in w:
                                r[key] = _as_written(r[key], w[key])


def _one(v) -> str:
    if isinstance(v, (dict, list)):
        return yaml.safe_dump(v, default_flow_style=True, allow_unicode=True, width=WIDTH).strip()
    return " ".join(str(v).split())


# The triage view shows a summary's head. Research summaries run to a
# median of 1,600 characters (163 items, 2026-12-01 to 12-04) and were 50 K of
# the 2026-12-04 digest's 94 K, re-read on each of the main agent's ~150 later
# calls. Triage decides on the title, flags, ids, primary, nexus, borderline
# reason and the summary's opening facts. `--items` prints the item whole,
# summary included, for a contested item and for the will-publish set.
SUMMARY_HEAD = 600


def _head(text: str, limit: int = SUMMARY_HEAD) -> str:
    if len(text) <= limit:
        return text
    cut = text.rfind(" ", 0, limit)
    cut = cut if cut > limit // 2 else limit
    return f"{text[:cut].rstrip(' ,;:')} … (+{len(text) - cut} chars in --items)"


def _list(v) -> str:
    if not v:
        return ""
    return ", ".join(str(x) for x in v) if isinstance(v, list) else str(v)


def _primary(it: dict) -> str:
    srcs = [s for s in it.get("sources") or [] if isinstance(s, dict)]
    if not srcs:
        return "no sources"
    p = next((s for s in srcs if s.get("role") == "primary"), srcs[0])
    more = f" · +{len(srcs) - 1} more" if len(srcs) > 1 else ""
    # an S5 closed-source record names its provider and drop file instead
    return (f"{p.get('publisher') or p.get('provider') or '?'}, {p.get('date') or '?'} "
            f"<{p.get('url') or p.get('file') or '?'}>{' closed-source' if p.get('closed_source') else ''}{more}")


def cited_pages(run_id: str, root: Path | None = None) -> dict[str, set[str]]:
    """Every page an entry's `sources[]` holds, with the entries that cite it.
    A page three or more entries cite is a list (the KEV catalogue, a vendor's
    advisory index) and says nothing about one finding. This fire's own entries
    are left out."""
    from coverage_lookup import _norm_url
    found: dict[str, set[str]] = {}
    for path in ((root or ROOT) / "entries").glob("*/*.md"):
        head = path.read_text(encoding="utf-8").split("\n---", 1)[0]
        if re.search(rf"^run_id: *[\"']?{re.escape(run_id)}\b", head, re.M):
            continue
        for url in re.findall(r"^\s+- url: *[\"']?([^\"'\s]+)", head, re.M):
            found.setdefault(_norm_url(url), set()).add(f"{path.parent.name}/{path.stem}")
    return {url: ids for url, ids in found.items() if len(ids) <= 2}


def stored_lines(it: dict, pages: dict[str, set[str]]) -> list[str]:
    """An item marked `new` that cites a page an entry already rests on. The
    CVE index cannot see it when the ids came later: Xen Orchestra's flaws of
    2026-12-02 were judged a second time on 12-22 and dropped as unpublished."""
    from coverage_lookup import _norm_url
    if str(it.get("novelty") or "new") != "new":
        return []
    hits: dict[str, str] = {}
    for src in it.get("sources") or []:
        url = src.get("url") if isinstance(src, dict) else None
        for eid in sorted(pages.get(_norm_url(url), ())) if url else ():
            hits.setdefault(eid, url)
    return [f"   STORE: {eid} already cites {url}: read it, then record there what is new or missing (a CVE id too)"
            for eid, url in hits.items()]


def digest_item(ref: str, it: dict, pages: dict[str, set[str]] | None = None) -> list[str]:
    flags = [str(it.get("novelty") or "new"),
             "/".join(str(x) for x in (it.get("verification"), it.get("confidence")) if x)]
    for k in ("borderline", "lookback", "late"):
        if it.get(k):
            flags.append(k)
    if it.get("surface_match"):  # the names of the attack surface that brought it in
        flags.append("attack surface " + _list(it["surface_match"]))
    if it.get("requirements"):  # the threat model records it answers
        flags.append("answers " + _list(it["requirements"]))
    out = [f"{ref} [{' | '.join(f for f in flags if f)}] {' '.join(str(it.get('title') or '').split())}"]
    ids = " · ".join(f"{label} {_list(it.get(k))}" for k, label in
                     (("cves", "CVEs"), ("entity_keys", "entities"), ("affected_products", "products"),
                      ("techniques", "ATT&CK")) if it.get(k))
    if it.get("new_entities"):
        ids += (" · " if ids else "") + "new entities " + ", ".join(
            str(e.get("key")) for e in it["new_entities"] if isinstance(e, dict))
    if ids:
        out.append(f"   {ids}")
    out.append(f"   primary: {_primary(it)}")
    nexus = " · ".join(f"{k}: {_one(it[k])}" for k in ("region_nexus", "primary_sector_nexus", "sector")
                       if it.get(k))
    if nexus:
        out.append(f"   {nexus}")
    out += stored_lines(it, pages or {})
    if it.get("borderline_reason"):
        out.append(f"   borderline: {_one(it['borderline_reason'])}")
    if it.get("summary"):
        out.append(f"   summary: {_head(_one(it['summary']))}")
    rows = len(it.get("claims") or [])
    ev = len(it.get("evidence") or [])
    out.append(f"   full record: {rows} claim row(s), {ev} evidence quote(s)"
               + (", extended notes" if it.get("extended_notes") else "")
               + f" (findings_digest.py <run-id> --items {ref})")
    return out


def _claim_module():
    import importlib.util  # noqa: PLC0415
    spec = importlib.util.spec_from_file_location("claim_for_digest", Path(__file__).resolve().parent / "claim.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# A story is accounted for when a decision names it: an item, a drop or check
# section, a ledger note or a coverage gap. A candidate-source `why` or a retro
# line can mention a story without deciding anything about it.
UNDECIDED_KEYS = {"candidate_sources", "retro", "self_telemetry"}


def unaccounted_claims(run_id: str, agent: str, doc: dict) -> list[str]:
    """Live claims of this agent that nothing in its findings names.
    The 2026-12-02 20:49Z S1 claimed a pre-auth telnetd disclosure, read it,
    and returned with no item, no drop row and no release: the lead was lost
    without a decision. A claim counts as named by any of its CVE ids, URLs or
    key, or by most of its title's content words."""
    cl = _claim_module()
    rows = [c for c in cl.read_claims(ROOT / "work" / run_id / "claimed.tsv") if c["agent"] == agent]
    if not rows:
        return []
    body = yaml.safe_dump({k: v for k, v in doc.items() if k not in UNDECIDED_KEYS},
                          allow_unicode=True, width=WIDTH).lower()
    flat = re.sub(r"https?://(www\.)?", "", body)
    words = {w.lower() for w in cl.WORD_RE.findall(body)}
    out = []
    for c in rows:
        ids = cl.identifiers(c["key"], c["title"])
        named = (any(x.lower() in body for x in ids["cves"]) or any(u in flat for u in ids["urls"])
                 or (ids["key"] and ids["key"] in body))
        if not named and ids["words"]:
            shared = ids["words"] & words
            named = len(shared) >= min(3, len(ids["words"])) and len(shared) / len(ids["words"]) >= 0.6
        if not named:
            out.append(f"claimed but undecided: {c['key']} | {c['title']} (no item, drop row or ledger "
                       "note names it: decide it in triage, the agent read it and returned without a verdict)")
    return out


def _slice_without_row(run_id: str, name: str, have: set[str]) -> list[str]:
    """The ids of the agent's slice records its ledger has no row for (the
    slice twin `slice.<name>.json`; none for S5, a DR helper or a re-sweep
    without one)."""
    path = ROOT / "work" / run_id / f"slice.{name}.json"
    try:
        recs = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return [str(r.get("id")) for r in recs if isinstance(r, dict) and r.get("id") and str(r.get("id")) not in have]


def digest(run_id: str, domains: set[str] | None = None) -> str:
    out = [f"# Findings digest — {run_id} (triage view; `--items S1#1,…` prints an item whole)"]
    pages = cited_pages(run_id)
    for name, path in _files(run_id, domains):
        doc, err = _load(path)
        if doc is None:
            out += ["", f"## {name}: {path.name} unreadable ({err}): Read it directly"]
            continue
        items = [i for i in doc.get("items") or [] if isinstance(i, dict)]
        ledger = [r for r in doc.get("source_ledger") or [] if isinstance(r, dict)]
        open_rows = [r for r in ledger if not r.get("attempted") and not str(r.get("note") or "").strip()]
        skipped = [r for r in ledger if not r.get("attempted") and str(r.get("note") or "").strip()]
        head = (f"## {name} · {len(items)} item(s) · ledger {sum(1 for r in ledger if r.get('attempted'))}"
                f"/{len(ledger)} attempted")
        if skipped:
            head += f" · {len(skipped)} not attempted with a reason"
        if open_rows:
            head += " · OPEN (no reason): " + ", ".join(str(r.get("id")) for r in open_rows)
        # A slice record with no ledger row at all is open work too
        no_row = _slice_without_row(run_id, name, {str(r.get("id")) for r in ledger})
        if no_row:
            head += f" · OPEN (no ledger row, {len(no_row)}): " + ", ".join(no_row[:12]) + (
                " …" if len(no_row) > 12 else "")
        out += ["", head]
        for i, it in enumerate(items, 1):
            out += digest_item(f"{name}#{i}", it, pages)
        for r in skipped:
            out.append(f"not attempted: {r.get('id')}: {_one(r.get('note'))}")
        for key in ("coverage_gaps", "candidate_sources", "fetch_failures"):
            for row in doc.get(key) or []:
                out.append(f"{key}: {_one(row)}")
        if doc.get("surface_sweep"):
            out.append(f"surface_sweep: {_one(doc['surface_sweep'])}")
        out += unaccounted_claims(run_id, name, doc)
        for key, val in doc.items():
            if key in HEADER_KEYS or val in (None, [], {}, ""):
                continue
            # Domain-specific sections (dropped_leads, drops, backlog_checks, …)
            # carry decisions the run record reports: shown one row a line.
            rows = val if isinstance(val, list) else [val]
            for row in rows:
                out.append(f"{key}: {_one(row)}")
    return "\n".join(out) + "\n"


_REF_RE = re.compile(r"^([A-Za-z0-9]+)#(\d+)$")


def full_items(run_id: str, refs: list[str]) -> str:
    docs: dict[str, dict] = {}
    out = []
    for ref in refs:
        m = _REF_RE.match(ref.strip())
        if not m:
            out.append(f"# {ref}: not an item id (use S1#2)")
            continue
        name, n = m.group(1), int(m.group(2))
        if name not in docs:
            path = ROOT / "work" / run_id / f"findings.{name}.yaml"
            doc, err = _load(path) if path.is_file() else (None, "no such file")
            docs[name] = doc or {"_error": err}
        doc = docs[name]
        items = [i for i in doc.get("items") or [] if isinstance(i, dict)]
        if not 1 <= n <= len(items):
            out.append(f"# {ref}: {doc.get('_error') or f'{name} has {len(items)} item(s)'}")
            continue
        it = items[n - 1]
        out.append(f"# {ref}")
        out.append(yaml.safe_dump(it, allow_unicode=True, sort_keys=False, width=110).rstrip())
        cves = set(it.get("cves") or [])
        rows = [r for r in doc.get("cve_table") or [] if isinstance(r, dict) and r.get("cve") in cves]
        if rows:
            out.append(f"# {ref} cve_table rows")
            out.append(yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=110).rstrip())
        out.append("")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("run_id")
    p.add_argument("--domains", default="", help="comma list, e.g. S1,S3 (default: every findings file)")
    p.add_argument("--items", default="", help="comma list of item ids to print whole, e.g. S1#1,S3#2")
    a = p.parse_args(argv)
    if not (ROOT / "work" / a.run_id).is_dir():
        print(f"findings_digest: no work/{a.run_id}/", file=sys.stderr)
        return 2
    if a.items:
        sys.stdout.write(full_items(a.run_id, [x for x in a.items.split(",") if x.strip()]))
    else:
        doms = {x.strip() for x in a.domains.split(",") if x.strip()} or None
        sys.stdout.write(digest(a.run_id, doms))
    return 0


if __name__ == "__main__":
    sys.exit(main())

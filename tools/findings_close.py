#!/usr/bin/env python3
"""Close a research agent's sweep in one call.

    python3 tools/findings_close.py <run-id> <name> [--check]

<name> is the agent's domain id (S1, S2, G1, DR1, ...). The tool reads, under
work/<run-id>/:

  findings.<name>.yaml   the agent's findings (items, source_ledger, retro, ...)
  slice.<name>.json      the slice records each needing a ledger row (if any)
  <name>.started_at      the agent's first stamp
  quote-bodies/          the fire's body cache

It checks that the findings file parses and carries `items`, `source_ledger`
and `retro`, that every item has a source (only an item of S6 or S7 on a computed advisory,
or of S8 or S9 on a due finding, may say instead what was tried), that every slice record has a ledger row, that a row resting on
the planner's probe has one in `probe.json` (or a good read of the CVE stream), that every id an item names in
`requirements` is a record of the threat model, and that every
`claims:` passage and `evidence` quote is on the cached body of the page it
names (the gate's letters-and-digits comparison, so whitespace, quotes and
markup never matter, while a changed, dropped or spliced word does). A page
with no cached body (a `WebFetch` read) is listed for a check by hand, never
a gap. On a gap it prints each one and exits 1 without writing anything: fix
the file and run it again. Otherwise it stamps <name>.ended_at, writes
started_at, ended_at and duration_seconds into the findings file, appends the
close to <name>.progress and prints the compact return, which the agent
returns verbatim. `--check` prints the same result and writes nothing.

The gate trusts every URL the fire's body cache holds, so url-liveness rows
are needed only for cited pages with no cached body (a `WebFetch` read, or a
structured recipe that caches none). The return block's `Liveness:` line lists
each such source or quoted page that has no row yet.

Why: on the 2026-12-02 20:49Z fire each research agent closed in 3 to 5 calls
at 140K to 223K context (a hand-written quote-check script, liveness appends
for cached pages, a YAML load, a typo fix, the ended_at stamp), 12 to 20 per
cent of its cache reads.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

_NAME_RE = re.compile(r"^(?:S\d|G\d|DR\d+)$")
_MIN_SKELETON = 12


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _skeleton(text: str) -> str:
    import check_run  # the gate's own comparison form
    return check_run._quote_skeleton(text)


# The cache file's mode goes to the gate's reader as is: `url` may hold the
# reader's markdown and `jina` its header, which `_page_text` handles.
_MODES = {"html": "html", "url": "url", "extract": "extract", "jina": "jina", "pdf": "pdf"}


def _texts(work: Path, url: str) -> list[str]:
    """Every cached body of a URL (any mode, its trailing-slash
    twin included), each reduced to prose the way the gate's page checks
    reduce it (raw HTML stripped, markdown link targets folded, a challenge
    page or an image-only PDF dropped)."""
    import check_run
    import fetch_source
    out = []
    for u in dict.fromkeys([url, url.rstrip("/"), url.rstrip("/") + "/"]):
        key = fetch_source.body_cache_path(u, "x", work.name).name[:-len(".x.txt")]
        for path in sorted((work / "quote-bodies").glob(f"{key}.*.txt")):
            mode = _MODES.get(path.name.split(".")[-2], "extract")
            text = check_run._page_text(path.read_text(encoding="utf-8", errors="replace"), mode)
            if text:
                out.append(text)
    return out


def _bodies(work: Path, url: str) -> list[str]:
    return [_skeleton(t) for t in _texts(work, url)]


# The four claim kinds a responder acts on, each with the wording that
# marks such a passage on a page. 56 of 74 first-pass findings on a missing
# responder fact quoted a passage no findings file carried. A sentence that
# says there is none (no workarounds) is no passage.
RESPONDER_KINDS = {
    "detection": r"(?:review|check|search|inspect|examine|monitor|analy[sz]e|audit)\b[^.\n]{0,60}\b(?:logs|log files?)\b"
                 r"|log entr(?:y|ies)\b|event ids? \d{2,}|hunting (?:quer|guidance)|detection (?:guidance|opportunit)",
    "post-compromise-check": r"(?:signs?|indications?) of (?:compromise|exploitation|intrusion)|evidence of (?:compromise|intrusion)"
                             r"|(?:rotate|reset|revoke)\b[^.\n]{0,50}\b(?:credentials?|secrets?|keys|passwords?|tokens?)"
                             r"|assume (?:\w+ ){0,3}compromise",
    "interim-mitigation": r"\bworkarounds?\b|temporary (?:mitigation|fix|measure)"
                          r"|(?:cannot|can't|can not|unable to) (?:\w+ ){0,3}(?:patch|update|upgrade)\b(?! itself)"
                          r"|until (?:\w+ ){0,3}(?:patch|update|upgrade|fix)",
    "exposure": r"(?:only|not) (?:affected|vulnerable|exploitable|impacted) (?:if|when|unless)"
                r"|(?:affected|vulnerable|exploitable|impacted) (?:only )?(?:if|when)\b"
                r"|(?:to )?(?:determine|verify|check) (?:if|whether) (?:\w+ ){0,6}(?:affected|vulnerable|enabled|exposed|configured)",
}
_KIND_RES = {k: re.compile(p, re.I) for k, p in RESPONDER_KINDS.items()}
_NONE_RE = re.compile(r"\b(?:no|not any|without|none)\b[^.]{0,40}(?:workaround|mitigation|sign|evidence|indicat)", re.I)


def missing_kinds(work: Path, items: list[dict]) -> list[str]:
    """One line for each will-publish item with no claim row of the four
    responder kinds although a cached page it cites carries such a passage."""
    out = []
    for i, it in enumerate(items, 1):
        claims = [c for c in it.get("claims") or [] if isinstance(c, dict)]
        if it.get("borderline") is True or any(str(c.get("kind")) in RESPONDER_KINDS for c in claims):
            continue
        urls = [str(s.get("url") or "") if isinstance(s, dict) else str(s or "") for s in it.get("sources") or []]
        urls += [str(c.get("source_url") or "") for c in claims]
        hits: dict[str, str] = {}
        for url in dict.fromkeys(u for u in urls if u.startswith("http")):
            for text in _texts(work, url):
                for sent in re.split(r"(?<=[.!?])\s+|\n+", text):
                    if _NONE_RE.search(sent) or len(sent.split()) < 5:
                        continue
                    for kind, rx in _KIND_RES.items():
                        if kind not in hits and (m := rx.search(sent)):
                            at = max(0, m.start() - 60)
                            hits[kind] = f"{kind}: \"{' '.join(sent[at:at + 160].split())}\" ({url})"
        if hits:
            out.append(f"item {i} ({str(it.get('title') or '')[:60]}): " + " · ".join(hits.values()))
    return out


def _on_page(skel: str, bodies: list[str], url: str) -> bool:
    if any(skel in b for b in bodies):
        return True
    if url.lower().split("?")[0].endswith(".pdf"):  # digit glyphs some PDF fonts lose
        nodigit = "".join(c for c in skel if not c.isdigit())
        return any(nodigit in "".join(c for c in b if not c.isdigit()) for b in bodies)
    return False


def _quotes(items: list[dict]) -> list[tuple[str, str, str]]:
    """(where, url, text) for every claims passage and evidence quote."""
    out = []
    for i, it in enumerate(items, 1):
        title = str(it.get("title") or "")[:60]
        for k, c in enumerate(it.get("claims") or [], 1):
            if isinstance(c, dict) and c.get("passage"):
                out.append((f"item {i} ({title}) claim {k}", str(c.get("source_url") or ""), str(c["passage"])))
        for k, ev in enumerate(it.get("evidence") or [], 1):
            if isinstance(ev, dict) and (ev.get("original") or ev.get("quote")):
                out.append((f"item {i} ({title}) evidence {k}", str(ev.get("source_url") or ev.get("url") or ""),
                            str(ev.get("original") or ev.get("quote"))))
        for k, ps in enumerate(it.get("product_summaries") or [], 1):
            if isinstance(ps, dict) and ps.get("passage"):
                out.append((f"item {i} ({title}) product summary {k}", str(ps.get("source_url") or ""), str(ps["passage"])))
    return out


PRODUCT_SUMMARY_WORDS = 35   # the gate's bound (`check_run.PRODUCT_SUMMARY_WORDS`)


def product_summary_problems(items: list[dict]) -> list[str]:
    """What a product is, as the worker returns it: `{product, text,
    source_url, passage}`, the text within the bound, and a passage of the
    vendor's page it rests on (checked on the cached page like a claim's)."""
    out = []
    for i, it in enumerate(items, 1):
        rows = it.get("product_summaries") or []
        for k, ps in enumerate(rows if isinstance(rows, list) else [rows], 1):
            where = f"item {i} ({str(it.get('title') or '')[:60]}) product summary {k}"
            if not isinstance(ps, dict):
                out.append(f"{where}: a mapping of product, text, source_url and passage")
                continue
            gone = [f for f in ("product", "text", "source_url", "passage") if not str(ps.get(f) or "").strip()]
            if gone:
                out.append(f"{where}: no {', '.join(gone)}. Leave the row out when no page of the vendor says what the "
                           "product is")
            n = len(str(ps.get("text") or "").split())
            if n > PRODUCT_SUMMARY_WORDS:
                out.append(f"{where}: {n} words, at most {PRODUCT_SUMMARY_WORDS}")
    return out


def version_problems(doc: dict, items: list[dict]) -> list[str]:
    """The structured versions of every `cve_table` row, by the entry's own
    shape check (`content_model.range_defects`, so the worker reads the words
    the gate would say later). A version without quotes fails here: this file
    is read as YAML, a bare `5.10` arrives as the number 5.1, and what the main
    agent then writes into the entry is a quoted "5.1" that no check can tell
    from a real one."""
    if str(TOOLS.parent / "site") not in sys.path:
        sys.path.insert(0, str(TOOLS.parent / "site"))
    import content_model as cm  # noqa: PLC0415
    rows = [(r, None, f"cve_table row {n}") for n, r in enumerate(doc.get("cve_table") or [], 1)]
    for i, it in enumerate(items, 1):
        rows += [(r, it, f"item {i} ({str(it.get('title') or '')[:60]}) cve_table row {n}")
                 for n, r in enumerate(it.get("cve_table") or [], 1)]
    out = []
    for row, item, where in rows:
        if not isinstance(row, dict) or not cm.has_range_keys(row):
            continue
        cve = str(row.get("cve") or row.get("id") or "")
        # the names a range may carry: those of the item the row belongs to, of the items that name its CVE,
        # of every item where none does, and the row's own `product`
        mine = [item] if item else [it for it in items if cve and cve in [str(c) for c in it.get("cves") or []]] or items
        names = [p for it in mine for p in it.get("affected_products") or [] if isinstance(p, str)]
        names += [row["product"]] if isinstance(row.get("product"), str) else []
        out += [f"{where} ({cve}): {why}" for why in cm.range_defects(row, names)]
    return out


# A ledger row that names no other read rests on the planner's probe alone.
_OTHER_READ_RE = re.compile(r"\b(?:extract|web ?fetch|web ?search|bridge|sitemap|recipe|structured|jina|reader|"
                            r"feed|url|csaf|(?:listing|page|list|release\w*) read|read (?:directly|with|through|via))\b", re.I)
_ON_PROBE_RE = re.compile(r"^probe\s*(?:\([^)]*\))?$", re.I)


def read_by_stream(work: Path) -> set[str]:
    """The source records whose source this fire's CVE stream read (`plan_sweep.STREAM_SOURCES`)."""
    import plan_sweep  # noqa: PLC0415
    try:
        states = json.loads((work / "cve-stream.json").read_text(encoding="utf-8")).get("sources") or {}
        return {sid for sid, name in plan_sweep.STREAM_SOURCES.items() if (states.get(name) or {}).get("ok") is True}
    except (OSError, ValueError, AttributeError):
        return set()


def unread_probes(plan: dict | None, ledger: list[dict], streamed: set[str] = frozenset()) -> list[str]:
    """Attempted ledger rows that rest on a probe nobody made, or one that
    failed. Behind such a row of 2026-12-10 (`ccb-belgium`, "probe quiet") sat
    a warning the store carried two days later."""
    probes = (plan or {}).get("probes")
    if not isinstance(probes, dict) or not probes:
        return []
    out = []
    for r in ledger:
        sid, transport, note = str(r.get("id")), str(r.get("transport") or "").strip(), str(r.get("note") or "")
        claims = _ON_PROBE_RE.match(transport) or (re.search(r"\bprobe (?:was |is )?quiet\b", note, re.I)
                                                   and not _OTHER_READ_RE.search(transport))
        if r.get("attempted") is not True or not claims or _OTHER_READ_RE.search(note):
            continue
        state = (probes.get(sid) or {}).get("state")
        if (state and state != "failed") or sid in streamed:
            continue
        out.append(f"source_ledger: the row for {sid} rests on the planner's probe, and "
                   + ("that probe failed" if state else "the planner made none")
                   + ": read the source and name the transport, or set `attempted: false` with the reason")
    return out


def unknown_requirements(items: list[dict]) -> list[str]:
    """Items whose `requirements` name no record under `threat-model/`."""
    if not any(it.get("requirements") for it in items):
        return []
    import threat_records  # noqa: PLC0415
    known, out = {str(r.get("id")) for r in threat_records.load()[0]}, []
    for i, it in enumerate(items, 1):
        ids = it.get("requirements") or []
        bad = [str(x) for x in ids if str(x) not in known] if isinstance(ids, list) else [f"{ids!r}, which is no list"]
        if bad:
            out.append(f"item {i} ({str(it.get('title') or '')[:60]}): requirements names no record of threat-model/: "
                       + ", ".join(bad))
    return out


def _slices(work: Path, name: str) -> list[Path]:
    """The slice twins the agent answers for: its own (S1 to S4), else the
    ones its brief names (an audit re-sweep: G2 takes slice.S2 and slice.S4)."""
    own = work / f"slice.{name}.json"
    if own.is_file():
        return [own]
    brief = work / f"spawn.{name}.md"
    names = re.findall(r"slice\.(S\d)\.md", brief.read_text(encoding="utf-8")) if brief.is_file() else []
    return [p for p in (work / f"slice.{n}.json" for n in dict.fromkeys(names)) if p.is_file()]


_NO_PAGE_RE = re.compile(r"\W*((?:adv|due)-[0-9a-f]{8})\b")
# what may close without a page to cite: the kind of id, the fire's file that holds it, and its list
UNSOURCED = {"S6": ("adv-", "advisories.json", "advisories"), "S7": ("adv-", "advisories.json", "advisories"),
             "S8": ("due-", "cve-stream.json", "due"), "S9": ("due-", "cve-stream.json", "due")}


def unsourced_advisories(work: Path, name: str, items: list[dict]) -> dict[int, str]:
    """{item number: id} of the items an agent returns without a source on purpose: a computed advisory (S6, S7) or a
    due finding of the CVE stream (S8, S9) for which no page can be cited. The title starts with an id of the fire's
    file, and the item says in `tried`, `summary`, `extended_notes` or `discovery_trace` what was tried."""
    if name not in UNSOURCED:
        return {}
    kind, file, rows = UNSOURCED[name]
    try:
        known = {a["id"] for a in json.loads((work / file).read_text(encoding="utf-8"))[rows]}
    except (OSError, ValueError, KeyError, TypeError):
        known = None  # the main agent's file, no reason to hold the agent back
    out = {}
    for i, it in enumerate(items, 1):
        m = _NO_PAGE_RE.match(str(it.get("title") or ""))
        told = any(len(str(it.get(k) or "").split()) >= 3 for k in ("tried", "summary", "extended_notes", "discovery_trace"))
        if m and m[1].startswith(kind) and told and not it.get("sources") and not it.get("claims") and not it.get("evidence") and (known is None or m[1] in known):
            out[i] = m[1]
    return out


def check(work: Path, name: str) -> tuple[list[str], dict]:
    problems: list[str] = []
    path = work / f"findings.{name}.yaml"
    if not path.is_file():
        return [f"{path.name}: missing (write it first, an empty items list when nothing was kept)"], {}
    import yaml
    try:
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        return [f"{path.name}: does not parse as YAML ({' '.join(str(exc).split())[:240]})"], {}
    if not isinstance(doc, dict):
        return [f"{path.name}: the top level is not a mapping"], {}
    items = doc.get("items")
    if not isinstance(items, list):
        problems.append("items: missing (a list, [] when nothing was kept)")
        items = []
    items = [it for it in items if isinstance(it, dict)]
    ledger = [r for r in doc.get("source_ledger") or [] if isinstance(r, dict)]
    if not isinstance(doc.get("retro"), dict):
        problems.append("retro: missing (friction, cost, suggestion: one or two lines each)")
    unsourced = unsourced_advisories(work, name, items)
    for i, it in enumerate(items, 1):
        if not it.get("sources") and i not in unsourced:
            problems.append(f"item {i} ({str(it.get('title') or '')[:60]}): no sources"
                            + (f". Without a page to cite, the title starts with the id from {UNSOURCED[name][1]}, `summary` says what was tried, "
                               "and the item has no claims" if name in UNSOURCED else ""))
    slice_ids: list[str] = []
    for sj in _slices(work, name):
        try:
            slice_ids += [str(r.get("id")) for r in json.loads(sj.read_text(encoding="utf-8")) if isinstance(r, dict)]
        except ValueError:
            continue
    slice_ids = list(dict.fromkeys(slice_ids))
    have = {str(r.get("id")) for r in ledger}
    for sid in [s for s in slice_ids if s not in have]:
        problems.append(f"source_ledger: no row for slice record {sid}")
    plan = work / "probe.json"
    try:
        problems += unread_probes(json.loads(plan.read_text(encoding="utf-8")) if plan.is_file() else None, ledger, read_by_stream(work))
    except ValueError:
        pass  # a broken plan is the planner's finding
    problems += unknown_requirements(items)
    problems += product_summary_problems(items)
    problems += version_problems(doc, items)
    found, by_hand = 0, []
    for where, url, text in _quotes(items):
        skel = _skeleton(text)
        if len(skel) < _MIN_SKELETON:
            continue
        if not url:
            problems.append(f"{where}: no source_url")
            continue
        if url.startswith("http"):
            bodies = _bodies(work, url)
        else:  # a closed-source drop file (S5 intake): compared as plain text
            local = (ROOT / url).resolve()
            ok_path = local.is_file() and ROOT.resolve() in local.parents
            bodies = [_skeleton(local.read_text(encoding="utf-8", errors="replace"))] if ok_path else []
        if not bodies:
            by_hand.append(url)
            continue
        if _on_page(skel, bodies, url):
            found += 1
        else:
            short = " ".join(text.split())
            problems.append(f"{where}: not on the cached page {url}: \"{short[:140]}\"")
    # A cited page with no cached body and no liveness row (a WebFetch read
    # that no claim quotes, or a recipe that leaves no body) is one the gate
    # re-fetches live and may fail: list it for a liveness row.
    live = set()
    ledger_tsv = work / "url-liveness.tsv"
    if ledger_tsv.is_file():
        live = {ln.split("\t", 1)[0].strip() for ln in ledger_tsv.read_text(encoding="utf-8").splitlines() if ln.strip()}
    for it in items:
        for src in it.get("sources") or []:
            url = str(src.get("url") or "") if isinstance(src, dict) else str(src or "")
            if url.startswith("http") and url not in live and url not in by_hand and not _bodies(work, url):
                by_hand.append(url)
    return problems, {"missing_kinds": missing_kinds(work, items), "doc": doc, "items": items, "unsourced": list(unsourced.values()), "ledger": ledger, "slice_ids": slice_ids,
                      "found": found, "by_hand": sorted(set(by_hand)),
                      "no_row": sorted({u for u in by_hand if u.startswith("http") and u not in live})}


def _stamp_yaml(path: Path, fields: dict[str, str]) -> None:
    """Set top-level scalar lines in place (after run_id when absent),
    keeping the rest of the file as the agent wrote it."""
    lines = path.read_text(encoding="utf-8").splitlines()
    heads = ("domain:", "run_id:", "started_at:", "ended_at:", "duration_seconds:")
    for key, value in fields.items():
        at = next((i for i, ln in enumerate(lines) if ln.startswith(f"{key}:")), None)
        if at is not None:
            lines[at] = f"{key}: {value}"
        else:
            after = max([i for i, ln in enumerate(lines) if ln.startswith(heads)] + [-1])
            lines.insert(after + 1, f"{key}: {value}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _duration(start: str, end: str) -> str:
    try:
        a = datetime.strptime(start, "%Y-%m-%dT%H:%M:%SZ")
        b = datetime.strptime(end, "%Y-%m-%dT%H:%M:%SZ")
        return str(int((b - a).total_seconds()))
    except ValueError:
        return "unknown"


def report(run_id: str, name: str, d: dict, started: str, ended: str) -> list[str]:
    doc, items, ledger = d["doc"], d["items"], d["ledger"]
    model, mid = str(doc.get("model") or "").strip(), str(doc.get("model_id") or "").strip()
    model_line = f"**Model:** {model or 'unknown'}" + (f" (`{mid}`)" if mid else "")
    tel = doc.get("self_telemetry") if isinstance(doc.get("self_telemetry"), dict) else {}
    tel_line = " · ".join(f"{k}={tel.get(k, 'unknown')}" for k in ("webfetch_calls", "websearch_calls", "bridge_fetches"))
    rows = [r for r in ledger if not d["slice_ids"] or str(r.get("id")) in d["slice_ids"]]
    attempted = [r for r in rows if r.get("attempted") is True]
    not_att = [str(r.get("id")) for r in rows if r.get("attempted") is not True]
    total = len(d["slice_ids"]) or len(rows)
    extra = len(ledger) - len(rows)
    out = [model_line,
           f"**Timestamps:** started_at={started} · ended_at={ended} · duration_seconds={_duration(started, ended)}",
           f"**Self-telemetry:** {tel_line}",
           f"**Findings:** {len(items)} items written to work/{run_id}/findings.{name}.yaml",
           f"**Source ledger:** {len(attempted)} of {total} slice records attempted"
           + (f" (not attempted: {', '.join(not_att)})" if not_att else "")
           + (f", plus {extra} row(s) for records outside the slice" if extra else ""),
           f"**Candidate sources:** {len(doc.get('candidate_sources') or []) or 'none'}",
           f"**Coverage gaps:** {len(doc.get('coverage_gaps') or []) or 'none'}"]
    if d.get("unsourced"):
        how = f"due {run_id} <id> wait" if d["unsourced"][0].startswith("due-") else f"advisory-wait {run_id} <id>"
        out.append(f"**No page to cite:** {', '.join(d['unsourced'])}. No entry this fire: `vuln.py {how} \"<what was tried>\"`")
    ws = doc.get("surface_sweep")
    if isinstance(ws, dict) and ws.get("duty") not in (None, "none"):
        checked = ws.get("products_checked", 0) or 0
        checked = (checked or 0) + (ws.get("suppliers_checked", 0) or 0)
        out.append(f"**Attack surface sweep:** duty={ws.get('duty')} · checked={checked} · hits={ws.get('hits', 0)}")
    out.append(f"**Quotes:** {d['found']} on cached pages"
               + (f", {len(d['by_hand'])} page(s) with no cached body checked by hand: {', '.join(d['by_hand'][:6])}"
                  + (" …" if len(d["by_hand"]) > 6 else "") if d["by_hand"] else ""))
    if d.get("missing_kinds"):
        out.append(f"**Responder facts (warning):** {len(d['missing_kinds'])} item(s) with no `detection`, `exposure`, "
                   "`post-compromise-check` or `interim-mitigation` row while a cited page seems to state one. "
                   "Read the passage and add the row where it holds:")
        out += [f"  - {line}" for line in d["missing_kinds"]]
    if d.get("no_row"):
        out.append(f"**Liveness:** {len(d['no_row'])} cited page(s) with no cached body and no url-liveness.tsv row: "
                   + ", ".join(d["no_row"][:6]) + (" …" if len(d["no_row"]) > 6 else ""))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_id")
    ap.add_argument("name", help="the agent's domain id: S1, S2, G1, DR1, ...")
    ap.add_argument("--check", action="store_true", help="check and print, write nothing")
    args = ap.parse_args(argv)
    if not _NAME_RE.match(args.name):
        print(f"findings_close: name {args.name!r} is not S<n>, G<n> or DR<n>", file=sys.stderr)
        return 2
    work = ROOT / "work" / args.run_id
    problems, d = check(work, args.name)
    if problems:
        print(f"findings_close {args.name}: {len(problems)} gap(s), nothing written. Fix them and run it again:")
        for p in problems:
            print(f"  - {p}")
        return 1
    sp = work / f"{args.name}.started_at"
    stamps = sp.read_text(encoding="utf-8").split() if sp.is_file() else []
    # A continuation re-stamps <name>.started_at, while the findings file keeps
    # the first spawn's start from its first close: the earliest one stands.
    prior = d["doc"].get("started_at") if d["doc"].get("ended_at") else None  # stamped by a close
    if hasattr(prior, "strftime"):
        prior = prior.strftime("%Y-%m-%dT%H:%M:%SZ")
    stamps += [str(prior)] if prior else []
    stamps = [x for x in stamps if re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", x)]
    started = min(stamps) if stamps else "unknown"
    ended = _now()
    if not args.check:
        (work / f"{args.name}.ended_at").write_text(ended + "\n", encoding="utf-8")
        _stamp_yaml(work / f"findings.{args.name}.yaml",
                    {"started_at": started, "ended_at": ended, "duration_seconds": _duration(started, ended)})
        with (work / f"{args.name}.progress").open("a", encoding="utf-8") as fh:
            fh.write(f"{ended} close {len(d['items'])} items\n")
    print("\n".join(report(args.run_id, args.name, d, started, ended)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

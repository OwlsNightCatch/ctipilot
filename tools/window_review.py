#!/usr/bin/env python3
"""tools/window_review.py: the quality audit's Phase 3 window metrics in one
print (v4.100).

Why this exists
---------------
Phase 3 of `prompts/quality-audit.md` asks for counts over the audit window:
the priority mix and the `high` share (items 5 and 12), the `actions[]`
distribution against the do-now bar, the classification codes, the
`techniques[]` density of behaviour kinds, the changelog discipline of
entries that took several records (item 5), run records whose publish
amendment never landed (item 2), source content verdicts and essential
sources no window entry cites (item 3), backlog rows past their expiry
(item 12) and entries sharing a CVE with no link between them (item 13).
The 2026-12-06 audit's Opus main agent derived them by hand: 114 grep, 66
sed and 15 ls calls of its 536, each re-reading a context of about 190K
tokens, and v4.82 found counts in its report typed from memory. This tool
prints them from the files, the same way every week, so the agent spends its
calls on judging them.

It prints facts and lists, never verdicts: a `high` share above a quarter is
the prompt's alarm, and the agent decides what each listed entry needs.

Usage
-----
    python3 tools/window_review.py --since 2026-11-29T14:06Z [--now ISO] [--out F]

Tests: python3 tools/test_window_review.py
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "tools"))
import content_model as cm  # noqa: E402

BEHAVIOUR_KINDS = ("threat", "incident", "vulnerability")
PRIORITIES = ("critical", "high", "notable", "routine")
HIGH_ALARM = 0.25          # quality-audit.md Phase 3 item 12
MANY_ACTIONS = 3
MANY_RECORDS = 3
PUBLISHED = ("ok", "main-only")
LIST_CAP = 25
_LINK_TEXT_RE = re.compile(r"\[([^\]\n]*)\]\((?:https?://)[^)\s]*\)")


def main_words(body: str) -> int:
    """The main analysis's words as the gate counts them (check_run.py `_main_words`)."""
    main, _ = cm.split_update_sections(body or "")
    return len(re.sub(r"\s+", " ", _LINK_TEXT_RE.sub(r"\1", main)).split())


def _ts(value) -> datetime | None:
    return cm.parse_ts(value) if value else None


def parse_since(text: str) -> datetime:
    text = text.strip()
    for fmt in ("%Y-%m-%dT%H:%MZ", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    raise SystemExit(f"window_review: --since wants YYYY-MM-DD or YYYY-MM-DDTHH:MMZ, got {text!r}")


def _host(url: str) -> str:
    return re.sub(r"^www\.", "", urlsplit(str(url or "")).netloc.lower())


def window_records(entry: dict, since: datetime, until: datetime) -> list[dict]:
    out = []
    for r in entry.get("updates") or []:
        at = _ts(r.get("at")) if isinstance(r, dict) else None
        if at is not None and since <= at < until:
            out.append(r)
    return out


def _cap(ids: list[str]) -> str:
    shown = ", ".join(ids[:LIST_CAP])
    return shown + (f", and {len(ids) - LIST_CAP} more" if len(ids) > LIST_CAP else "")


def review(entries: list, runs: list, sources: list, health: dict, backlog: list,
           since: datetime, until: datetime) -> dict:
    new = [e for e in entries if (t := _ts(e.get("discovered_at"))) and since <= t < until]
    touched = {e["id"]: window_records(e, since, until) for e in entries}
    touched = {k: v for k, v in touched.items() if v}
    active_ids = {e["id"] for e in new} | set(touched)
    by_id = {e["id"]: e for e in entries}

    prio = Counter(str(e.get("priority") or "unset") for e in new)
    n_new = len(new)
    acts = {e["id"]: len(e.get("actions") or []) for e in new}
    codes = Counter(cm.classification_code(e) or "none" for e in new)
    beh = [e for e in new if e.get("kind") in BEHAVIOUR_KINDS]
    tech = {e["id"]: len(e.get("techniques") or []) for e in beh}

    rec_types = Counter()
    many = []
    for eid, recs in touched.items():
        for r in recs:
            rec_types["internal" if r.get("internal") else str(r.get("type"))] += 1
        visible = [r for r in recs if not r.get("internal")]
        if len(visible) >= MANY_RECORDS:
            many.append((eid, Counter(str(r.get("type")) for r in visible)))

    unpublished = []
    for r in runs:
        st = _ts(r.get("started"))
        if st is None or not (since <= st < until) or r.get("stood_down"):
            continue
        if str(r.get("publish_status") or "") not in PUBLISHED:
            unpublished.append((r.get("run_id"), r.get("publish_status") or "missing"))

    weak = sorted((sid, v.get("content_verdict"), v.get("class"), v.get("newest_item"))
                  for sid, v in (health or {}).items()
                  if v.get("status") != "demoted"
                  and (v.get("content_verdict") not in ("relevant", None)
                       or str(v.get("class") or "").endswith("error")))
    cited_hosts = {_host(s.get("url")) for e in entries if e["id"] in active_ids
                   for s in e.get("sources") or [] if isinstance(s, dict)}
    essential_uncited = sorted(s["id"] for s in sources
                               if s.get("tier") == "essential" and s.get("status") == "active"
                               and not ({_host(s.get("url")), _host(s.get("rss_url"))} - {""}) & cited_hosts)

    today = until.strftime("%Y-%m-%d")
    expired = [b for b in backlog if b.get("held_until") and b["held_until"] < today]
    unconditioned = [b for b in backlog if not b.get("held_until")]

    by_cve: dict = {}
    for e in entries:
        for c in e.get("cves") or []:
            cid = str(c.get("id") if isinstance(c, dict) else c or "").upper()
            if cid.startswith("CVE-"):
                by_cve.setdefault(cid, []).append(e["id"])
    pairs = []
    seen_pairs = set()
    for cid, ids in sorted(by_cve.items()):
        ids = sorted(set(ids))
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                if a not in active_ids and b not in active_ids:
                    continue
                ea, eb = by_id[a], by_id[b]
                linked = (b in (ea.get("references") or []) or a in (eb.get("references") or [])
                          or ea.get("update_of") == b or eb.get("update_of") == a)
                if linked or (a, b) in seen_pairs:
                    continue
                seen_pairs.add((a, b))
                pairs.append((cid, a, b))

    over = []
    store_over = 0
    for e in entries:
        bound = 1100 if e.get("deep_dive") else 550
        words = main_words(e.get("body") or "")
        if words > bound and not str(e.get("migrated_from") or "").startswith("briefs/"):
            store_over += 1
            if e["id"] in active_ids:
                over.append((e["id"], words, bound))

    return {"since": since, "until": until, "new": n_new, "touched": len(touched),
            "records": dict(rec_types), "priority": dict(prio),
            "high_share": (prio.get("high", 0) / n_new) if n_new else 0.0,
            "critical": sorted(e["id"] for e in new if e.get("priority") == "critical"),
            "actions": acts, "codes": dict(codes),
            "no_rating": sorted(e["id"] for e in new if not cm.classification_code(e)),
            "techniques": tech, "many_records": sorted(many),
            "unpublished": unpublished, "weak_sources": weak,
            "essential_uncited": essential_uncited,
            "backlog_expired": expired, "backlog_unconditioned": unconditioned,
            "cve_pairs": pairs, "over_bound": sorted(over), "store_over_bound": store_over}


def render(d: dict) -> str:
    n = d["new"]
    out = [f"# Window review {d['since']:%Y-%m-%dT%H:%MZ} to {d['until']:%Y-%m-%dT%H:%MZ} "
           "(tools/window_review.py, v4.100)",
           f"{n} new entries, {d['touched']} entries took a changelog record in the window ("
           + (", ".join(f"{k} {v}" for k, v in sorted(d["records"].items())) or "none") + ")", ""]

    out.append("## Priority (items 5, 12)")
    out.append(" · ".join(f"{p} {d['priority'].get(p, 0)}" for p in PRIORITIES)
               + (f" · unset {d['priority']['unset']}" if d["priority"].get("unset") else "")
               + f"; high share {d['high_share']:.0%}"
               + (" (above a quarter: re-grade every `high` against the bar, item 12)"
                  if d["high_share"] > HIGH_ALARM else ""))
    if d["critical"]:
        out.append(f"critical: {_cap(d['critical'])}")
    out.append("")

    acts = d["actions"]
    dist = Counter(min(v, MANY_ACTIONS) for v in acts.values())
    out.append("## actions[] (item 5)")
    out.append(f"empty {dist.get(0, 0)}" + (f" ({dist.get(0, 0) / n:.0%})" if n else "")
               + f" · one {dist.get(1, 0)} · two {dist.get(2, 0)} · {MANY_ACTIONS} or more {dist.get(MANY_ACTIONS, 0)}")
    heavy = sorted(k for k, v in acts.items() if v >= MANY_ACTIONS)
    if heavy:
        out.append(f"{MANY_ACTIONS} or more: {_cap([f'{k} ({acts[k]})' for k in heavy])}")
    out.append("")

    out.append("## Classification (item 5)")
    out.append(" · ".join(f"{k} {v}" for k, v in sorted(d["codes"].items(), key=lambda kv: (-kv[1], kv[0]))))
    if d["no_rating"]:
        out.append(f"no rating: {_cap(d['no_rating'])}")
    out.append("")

    tech = d["techniques"]
    out.append("## techniques[] of behaviour kinds (item 5)")
    if tech:
        out.append(f"{len(tech)} entries, {sum(tech.values()) / len(tech):.1f} ids each on average")
        for label, test in (("none", lambda v: v == 0), ("one", lambda v: v == 1)):
            ids = sorted(k for k, v in tech.items() if test(v))
            if ids:
                out.append(f"{label}: {_cap(ids)}")
    else:
        out.append("no new behaviour-kind entry")
    out.append("")

    out.append(f"## Entries with {MANY_RECORDS} or more reader-facing records in the window (item 5, changelog discipline)")
    out.extend([f"- {eid}: " + ", ".join(f"{k} {v}" for k, v in sorted(c.items()))
                for eid, c in d["many_records"]] or ["none"])
    out.append("")

    out.append("## Publish follow-through (item 2)")
    out.extend([f"- {rid}: publish_status {st}" for rid, st in d["unpublished"]]
               or ["every run record of the window carries ok or main-only"])
    out.append("")

    out.append("## Source health (item 3)")
    out.extend([f"- {sid}: {verdict or '?'}, {cls or '?'}, newest item {newest or 'unknown'}"
                for sid, verdict, cls, newest in d["weak_sources"]]
               or ["every non-demoted source reads relevant"])
    if d["essential_uncited"]:
        out.append(f"essential active sources no window entry cites (spot-check the recipe): "
                   f"{_cap(d['essential_uncited'])}")
    out.append("")

    out.append("## Backlog (item 12)")
    rows = ([f"- past expiry {b['held_until']}: {b['item']}" for b in d["backlog_expired"]]
            + [f"- no expiry or condition: {b['item']}" for b in d["backlog_unconditioned"]])
    out.extend(rows or ["no open row past its expiry"])
    out.append("")

    out.append("## Main analyses over their bound (an internal `improvement` that only cuts sentences shortens one, v4.101)")
    out.extend([f"- {eid}: {w} words (bound {b})" for eid, w, b in d["over_bound"][:LIST_CAP]]
               or ["no entry active in the window"])
    if len(d["over_bound"]) > LIST_CAP:
        out.append(f"- and {len(d['over_bound']) - LIST_CAP} more")
    out.append(f"store-wide, legacy entries left out: {d['store_over_bound']}")
    out.append("")

    out.append("## Entries sharing a CVE with no link between them (item 13)")
    out.extend([f"- {cid}: {a} · {b}" for cid, a, b in d["cve_pairs"][:LIST_CAP]] or ["none"])
    if len(d["cve_pairs"]) > LIST_CAP:
        out.append(f"- and {len(d['cve_pairs']) - LIST_CAP} more pairs")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--since", required=True, help="window start, YYYY-MM-DD or YYYY-MM-DDTHH:MMZ")
    ap.add_argument("--now", help="window end (default: now), same forms")
    ap.add_argument("--out", help="also write the digest to this file")
    args = ap.parse_args(argv)
    since = parse_since(args.since)
    until = parse_since(args.now) if args.now else datetime.now(timezone.utc).replace(second=0, microsecond=0)
    if until <= since:
        until = since + timedelta(days=7)
    import run_record as rr
    try:
        health = json.loads((ROOT / "state" / "source_health.json").read_text(encoding="utf-8")).get("latest") or {}
    except (OSError, ValueError):
        health = {}
    sources = json.loads((ROOT / "sources" / "sources.json").read_text(encoding="utf-8"))["sources"]
    text = render(review(cm.collect_entries(), cm.collect_runs(), sources, health,
                         rr.backlog_open(), since, until))
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

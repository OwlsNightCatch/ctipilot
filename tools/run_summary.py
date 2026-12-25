#!/usr/bin/env python3
"""Emit a compact state digest for the pipeline main agent (v3).

The main agent must not load the full state files or scan `entries/` /
`runs/` wholesale into its context. This script distils exactly what
Phase 0 needs into one small JSON:

    {
      "today": "2026-07-03",
      "now": "2026-07-03T14:02:11Z",
      "cves": {                        # from state/cves_seen.json
        "count": 190,
        "ids": ["CVE-2026-0300", ...],
        "recent": [{"id", "first_seen", "last_seen", "title"}]   # last N days
      },
      "sources": {                     # from sources/sources.json
        "active_count": 78,
        "active_ids": [...], "demoted_ids": [...], "candidate_ids": [...],
        # Candidates that have met the promotion rule (cited by published
        # entries from runs on >= promote_after distinct days). A stateless
        # per-fire agent cannot count prior runs itself, so the digest does.
        "promotion_due": [{"id", "contributing_runs", "last_run_id"}]
      },
      "runs": {                        # from runs/** (content_model)
        "count": 71,
        "last_run": {"run_id", "kind", "date", "started", "completed", "publish_status"},
        "last_intel_run": {...same keys...},   # the previous non-stood-down INTEL fire: the PD-7 gap anchor
        "fetch_gaps_in_window": [{"id", "runs_failing", "last_status"}],  # registered ids only
        "unregistered_failure_ids": [...]       # fetch_failures ids naming no source record
      },
      "backlog_open": [{"surfaced", "by_run", "item", "held_until"}],   # state/coverage_backlog.md

      "window24h": {                   # budget snapshot from entries/**
        "operational_total": 5,          # operational entries first published in the last 24 h
        "entries_by_kind": {"threat": 2, "vulnerability": 2, "research": 1},
        "entries_updated": 1,            # entries that received an updates[] changelog record in the last 24 h
        "updates": 1,                    # alias of entries_updated (kept for the prompt's older wording)
        "deep_dives_today": 1,         # deep_dive entries with today's folder date
        "critical_count": 0,           # priority: critical in last 24 h
        "high_count": 2
      }
    }

Usage:
    python3 tools/run_summary.py [--out PATH] [--recent-days N] \
        [--gap-runs N] [--gap-window N] [--now ISO8601Z]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "tools"))
import cadence  # noqa: E402
import content_model as cm  # noqa: E402

# cti-run.md Phase 6: the fetch_failures id of a failed page no record covers
# (a press article), so the digest never asks a fire to fix it.
UNREGISTERED_ID = "unregistered"


def _unregistered_ids(failure_ids, known_ids: set) -> list:
    """fetch_failures ids naming no sources.json record, the sentinel left out."""
    return sorted(sid for sid in failure_ids if sid not in known_ids and sid != UNREGISTERED_ID)


def _load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None


def _host(url: str) -> str:
    """Normalised host of a URL: lowercase, no leading `www.`, no port."""
    if not url:
        return ""
    rest = url.split("//", 1)[-1]
    host = rest.split("/", 1)[0].split("@")[-1].split(":", 1)[0].lower()
    return host[4:] if host.startswith("www.") else host


def _promotion_due(srcs: list, promote_after: int) -> list:
    """Candidates that have earned promotion to `active`.

    The source lifecycle promotes `candidate` → `active` after contributing
    runs on N distinct days, but a fire has no memory of earlier fires, so nothing was ever
    counting — the 2026-07-26 audit found 11 candidates long past the bar,
    one of them cited by 11 distinct runs. A contributing run is a distinct
    `run_id` among the published entries whose frontmatter `sources[]` cites
    the candidate's host (or a subdomain of it, and on a shared host such as
    github.com only the candidate's own account: content_model.cites_source).
    """
    cand_urls: dict[str, str] = {}
    for s in srcs:
        if s.get("status") != "candidate" or not s.get("id"):
            continue
        url = s.get("url") if _host(s.get("url") or "") else s.get("rss_url")
        if _host(url or ""):
            cand_urls[s["id"]] = url
    if not cand_urls:
        return []
    # A run id's day, not the run id, earns a step: four fires in one day that
    # follow the same story are one contribution, whatever the cadence.
    runs_by_cand: dict[str, set] = {cid: set() for cid in cand_urls}
    for e in cm.collect_entries():
        rid = e.get("run_id")
        if not rid:
            continue
        urls = [rec.get("url") or "" for rec in (e.get("sources") or [])
                if isinstance(rec, dict) and rec.get("url")]
        for cid, curl in cand_urls.items():
            if any(cm.cites_source(u, curl) for u in urls):
                runs_by_cand[cid].add(rid)
    return [
        {"id": cid, "contributing_runs": len(rids), "contributing_days": len({x[:10] for x in rids}),
         "last_run_id": max(rids)}
        for cid, rids in sorted(runs_by_cand.items(),
                                key=lambda kv: (-len(kv[1]), kv[0]))
        if len({x[:10] for x in rids}) >= promote_after
    ]


def _recent_attempts(runs: list, attempt_runs: int) -> dict:
    """Source ids the last `attempt_runs` INTEL fires already handed to a
    sub-agent, as {"runs": [run_id, ...], "ids": [source_id, ...]}.

    The staleness rotation (tools/plan_sweep.py, cti-run.md Phase 0 step 10) ranks
    standard-tier sources oldest-`last_successful_fetch` first, and that field
    moves only when a source is fetched AND used. A source swept every fire
    that yields nothing publishable therefore keeps its stale date, stays
    pinned to the head of a stable ranking, and is re-selected indefinitely
    while everything below it starves. Over 2026-09-13 to 09-20 six
    consecutive fires drew an almost identical S3 slice and four research
    publishers that published in-window were allocated to no fire at all; the
    audit recovered six publishable items from them. This list is what the
    rotation subtracts so the ranking can actually advance.

    Audit records are excluded: the audit's own re-sweeps are not the
    rotation's work and must not suppress a source for the next intel fire.
    """
    ids: set = set()
    used: list = []
    for run in reversed(runs):
        if run.get("kind") != "intel":
            continue
        if len(used) >= attempt_runs:
            break
        used.append(run.get("run_id"))
        for sa in (run.get("sub_agents") or {}).values():
            if not isinstance(sa, dict):
                continue
            ids.update(_attempted_ids(sa))
    return {"runs": list(reversed(used)), "ids": sorted(ids)}


def _attempted_ids(sa: dict) -> list:
    """`sources_attempted` as a list of ids, tolerating the older shapes.

    Early run records recorded this as a COUNT (int) and a few as a
    comma-separated string; both carry no ids and contribute nothing here.
    Reading them without this guard raises, which is how a latent crash sat in
    `_recent_attempts` until the rotation ranking walked the whole history.
    """
    v = sa.get("sources_attempted")
    if isinstance(v, list):
        return [x for x in v if isinstance(x, str) and x]
    if isinstance(v, str):
        return [x.strip() for x in v.split(",") if x.strip()]
    return []


def _last_attempted_at(runs: list, include_failed: bool = False) -> dict:
    """{source_id: `started` timestamp of the latest INTEL fire that handed it
    to a sub-agent}. Timestamp precision is what the per-source lookback needs:
    a date alone cannot tell a 26 h revisit from a 47 h one. `include_failed`
    counts a failed fetch too: the last try, not the last read."""
    out: dict = {}
    for run in runs:
        if run.get("kind") != "intel":
            continue
        at = str(run.get("started") or run.get("date") or "")
        if not at:
            continue
        # A fetch that failed outright with no alternate coverage read
        # nothing, so it must not advance the cursor: otherwise the next
        # sweep's lookback anchors at the failed attempt and everything the
        # source published before it is never read (keycloak: succeeded
        # 09-13, failed 09-21, next lookback anchored at 09-21).
        failed = {str(f.get("id")) for f in (run.get("fetch_failures") or [])
                  if isinstance(f, dict) and f.get("id") and f.get("covered_anyway") is not True}
        ids = [sid for sa in (run.get("sub_agents") or {}).values() if isinstance(sa, dict)
               for sid in _attempted_ids(sa)]
        # v4.87: a record the probe read as quiet was swept by that read, so its
        # cursor moves too (the planner left it out of every slice).
        probe = run.get("probe") if isinstance(run.get("probe"), dict) else {}
        ids += [str(x) for x in probe.get("quiet") or [] if x]
        for sid in ids:
            if sid in failed and not include_failed:
                continue
            if at > out.get(sid, ""):
                out[sid] = at
    return out


LOOKBACK_CAP_HOURS = 168   # a source no fire ever read
LOOKBACK_MAX_HOURS = 720   # a source last read long ago (blocked for weeks, a long pause)


def _lookback_hours(now: datetime, last_at: str, lsf: str) -> int:
    """Hours a rotational source's next sweep must look back so nothing it
    published since its previous sweep falls between two windows.

    The fire's `window_hours` covers the last ~26 h, so a standard-tier source
    revisited every two or three days would otherwise surface only the posts
    of its final day, and everything before that is never seen by any fire
    (the 2026-09-27 audit recovered 18 research items of exactly this shape).
    Returns hours since the latest of (last attempt, last successful fetch)
    plus a 2 h overlap, at most LOOKBACK_MAX_HOURS. A source never swept gets
    LOOKBACK_CAP_HOURS. The fire takes `max(window_hours, this)` per slice
    record. The seven-day cap that held for every source cut the oldest days
    off a record last swept before a pause: three days before a six-day gap is
    nine days back.
    """
    anchor = None
    for raw in (last_at, lsf):
        if not raw:
            continue
        try:
            ts = datetime.strptime(raw[:19], "%Y-%m-%dT%H:%M:%S") if "T" in raw \
                else datetime.strptime(raw[:10], "%Y-%m-%d")
        except ValueError:
            continue
        ts = ts.replace(tzinfo=now.tzinfo)
        if anchor is None or ts > anchor:
            anchor = ts
    if anchor is None:
        return LOOKBACK_CAP_HOURS
    hours = int((now - anchor).total_seconds() // 3600) + 2
    return max(0, min(LOOKBACK_MAX_HOURS, hours))


def lookbacks(srcs: list, runs: list, now: datetime, window_hours: int) -> dict:
    """{source id: hours back this fire reads it} for every active and
    candidate source: the window, or everything since the last fire that read
    it where that is longer. Essential records too: they are in every slice,
    but a slice is no read, and one that failed for two fires owes the third
    everything since its last good read."""
    at = _last_attempted_at(runs)
    out = {}
    for s in srcs:
        sid = s.get("id")
        if not sid or s.get("status") not in ("active", "candidate"):
            continue
        lsf = s.get("last_successful_fetch") or ""
        if s.get("tier") == "essential" and not at.get(sid):
            out[sid] = window_hours   # no fire on record tried it: nothing to anchor on
            continue
        # an essential record's cursor is the last fire that read it: every
        # fire tries it, and a hand edit of the date field is no read
        own = _lookback_hours(now, at.get(sid, ""), "" if s.get("tier") == "essential" else lsf)
        out[sid] = max(window_hours, own)
    return out


def _rotation(srcs: list, runs: list, now: datetime | None = None) -> list:
    """Standard/candidate sources ranked oldest-rotation-cursor first.

    The cursor is `max(last_successful_fetch, last_attempted)`. Ranking on
    `last_successful_fetch` alone does not work, because that field moves only
    when a source is fetched AND used (cti-run.md Phase 5): a source swept
    every fire that yields nothing publishable keeps its stale date forever and
    stays pinned to the head of a ranking that never advances. v4.11 worked
    around that by subtracting the last two fires' attempts, which stopped
    consecutive fires from repeating each other but left the ranking itself
    stable — so the slice cycled with period 3 and everything below the first
    three slices was never reached. Measured over 2026-09-21 to 09-27: mean
    lag-3 slice overlap 82-92 % across all four domains, and 64 of 115
    research sources allocated to no fire at all.

    Counting an ATTEMPT as advancing the cursor makes the ranking a true
    round-robin over the whole pool while `last_successful_fetch` stays what it
    always was, a content-health signal. Essential-tier records are omitted:
    they are attempted every fire by rule and are not part of the rotation.
    """
    last_att_at = _last_attempted_at(runs)
    last_try = _last_attempted_at(runs, include_failed=True)
    now = now or datetime.now(timezone.utc)
    rows = []
    for s in srcs:
        sid = s.get("id")
        if not sid or s.get("status") not in ("active", "candidate"):
            continue
        if s.get("tier") == "essential":
            continue
        lsf = s.get("last_successful_fetch") or ""
        la_at = last_att_at.get(sid, "")
        la = la_at[:10]
        rows.append({
            "id": sid,
            "category": list(s.get("category") or []),
            "tier": s.get("tier"),
            "status": s.get("status"),
            "last_successful_fetch": lsf or None,
            "last_attempted": la or None,
            # the timestamp: with several fires a day a date ties every record
            # swept today, and the id order then picks the same ten each time
            "rotation_key": max(lsf, la_at) or None,
            # tried less than a day's rest ago: the next try waits, so more
            # fires a day do not mean more rotation reads
            "due": cadence.due(cm.parse_ts(last_try.get(sid)), now),
            "lookback_hours": _lookback_hours(now, la_at, lsf),
        })
    rows.sort(key=lambda r: (r["rotation_key"] or "0000-00-00", r["id"]))
    return rows


def pd7_window(now: datetime, last_intel: dict | None) -> dict:
    """PD-7's three numbers from the previous intel fire's `started` (v4.87:
    the prompt used `$WINDOW_HOURS` without saying where it came from), from
    the shared clock, tools/cadence.py."""
    return cadence.window(now, last_intel)


def build_summary(now: datetime, recent_days: int, gap_runs: int,
                  gap_window: int, promote_after: int = 3,
                  attempt_runs: int = 2) -> dict:
    today = now.strftime("%Y-%m-%d")
    out: dict = {"today": today, "now": now.strftime("%Y-%m-%dT%H:%M:%SZ")}

    # --- CVEs -------------------------------------------------------------
    cves_doc = _load_json(ROOT / "state" / "cves_seen.json") or {}
    cves = cves_doc.get("cves") or []
    cutoff = (now - timedelta(days=recent_days)).strftime("%Y-%m-%d")
    out["cves"] = {
        "count": len(cves),
        "ids": sorted({c.get("id") for c in cves if c.get("id")}),
        "recent": [
            {k: c.get(k) for k in ("id", "first_seen", "last_seen", "title")}
            for c in cves if (c.get("last_seen") or "") >= cutoff
        ],
    }

    # --- Sources ----------------------------------------------------------
    src_doc = _load_json(ROOT / "sources" / "sources.json") or {}
    srcs = src_doc.get("sources") or []
    by_status = {"active": [], "demoted": [], "candidate": []}
    for s in srcs:
        by_status.setdefault(s.get("status", ""), []).append(s.get("id"))
    out["sources"] = {
        "active_count": len(by_status["active"]),
        "active_ids": sorted(i for i in by_status["active"] if i),
        "demoted_ids": sorted(i for i in by_status["demoted"] if i),
        "candidate_ids": sorted(i for i in by_status["candidate"] if i),
        "promotion_due": _promotion_due(srcs, promote_after),
    }

    # --- Runs (runs/** via content_model) ----------------------------------
    runs = cm.collect_runs()
    last = runs[-1] if runs else None
    # The intel window anchors on the previous INTEL fire that actually swept
    # (PD-7): anchoring on the weekly audit shrank every following fire's
    # window by the audit's offset (gap 15 h instead of 24 h each Monday) and
    # hid real outages from the gap > 24 h backfill trigger.
    # A same-minute retry's own record (started at or after `now`) is no anchor.
    intel_runs = [r for r in runs if r.get("kind") == "intel" and not r.get("stood_down")
                  and str(r.get("started") or "") < out["now"]]
    last_intel = intel_runs[-1] if intel_runs else None
    out["window"] = pd7_window(now, last_intel)
    gap_counter: dict = {}
    for run in runs[-gap_window:]:
        for f in run.get("fetch_failures") or []:
            if not isinstance(f, dict) or not f.get("id"):
                continue
            rec = gap_counter.setdefault(f["id"], {"runs_failing": 0, "last_status": None})
            rec["runs_failing"] += 1
            rec["last_status"] = f.get("status_code", f.get("code", f.get("status")))
    known_ids = {s.get("id") for s in srcs}
    out["runs"] = {
        "count": len(runs),
        "last_run": (
            {k: last.get(k) for k in ("run_id", "kind", "date", "started",
                                      "completed", "publish_status")}
            if last else None
        ),
        "last_intel_run": (
            {k: last_intel.get(k) for k in ("run_id", "kind", "date", "started",
                                            "completed", "publish_status")}
            if last_intel else None
        ),
        "fetch_gaps_in_window": [
            {"id": sid, **rec}
            for sid, rec in sorted(gap_counter.items())
            if rec["runs_failing"] >= gap_runs and sid in known_ids
        ],
        # v4.26: fetch_failures ids that name no sources.json record
        # (baselland-ch, f5-k-articles, juniper-support-portal circulated as
        # rotation priorities for a week). Listed so they can be fixed, never
        # allocated.
        "unregistered_failure_ids": _unregistered_ids(gap_counter, known_ids),
        "recent_attempts": _recent_attempts(runs, attempt_runs),
    }
    # Needs `runs`, so it is filled in after the run collection above.
    out["sources"]["rotation"] = _rotation(srcs, runs, now)

    # --- Open coverage-backlog rows (v4.26) ----------------------------------
    # Listed explicitly: the 2026-11-29 audit's Phase 0 grep missed the one
    # open row and its report said the backlog had none.
    try:
        sys.path.insert(0, str(ROOT / "tools"))
        import run_record  # noqa: PLC0415
        out["backlog_open"] = run_record.backlog_open()
    except Exception as exc:  # noqa: BLE001
        out["backlog_open"] = [{"error": str(exc)}]

    # --- The last intel fire's borderline drops (v4.100) ---------------------
    # Phase 1 brief item 6 hands a research agent a drop of the last fire worth
    # re-checking, while the coverage brief that lists the drops is read only
    # in Phase 2 (v4.92), so the state brief carries their subjects.
    out["runs"]["last_intel_drops"] = []
    if last_intel:
        try:
            import coverage_lookup  # noqa: PLC0415
            out["runs"]["last_intel_drops"] = [
                coverage_lookup._drop_subject(m.group(1))
                for m in coverage_lookup.DROP_RE.finditer(str(last_intel.get("body") or ""))]
        except Exception as exc:  # noqa: BLE001
            out["runs"]["last_intel_drops"] = [f"(unreadable: {exc})"]

    # --- 24 h budget snapshot (entries/**) ----------------------------------
    since = now - timedelta(hours=24)
    by_kind: dict = {}
    updates = deep_dives_today = critical = high = operational = 0
    for e in cm.collect_entries():
        if e.get("deep_dive") and e.get("date") == today:
            deep_dives_today += 1
        # v4.0 entry lifecycle: an entry counts as UPDATED in the window when
        # any of its changelog records was made inside it (regardless of
        # when the entry was first published).
        if any(isinstance(u, dict)
               and (uts := cm.parse_ts(u.get("at"))) is not None
               and since <= uts <= now + timedelta(minutes=5)
               for u in (e.get("updates") or [])):
            updates += 1
        ts = cm.parse_ts(e.get("discovered_at"))
        if ts is None or ts < since or ts > now + timedelta(minutes=5):
            continue
        operational += 1
        by_kind[e.get("kind", "?")] = by_kind.get(e.get("kind", "?"), 0) + 1
        if e.get("priority") == "critical":
            critical += 1
        elif e.get("priority") == "high":
            high += 1
    out["window24h"] = {
        "operational_total": operational,
        "entries_by_kind": by_kind,
        "entries_updated": updates,
        "updates": updates,
        "deep_dives_today": deep_dives_today,
        "critical_count": critical,
        "high_count": high,
    }
    return out


SCOPE_DUE_DAYS = 30  # a rule whose review_by is this close is listed as due


def scope_line() -> list[str]:
    """One line on the profile's scope_exclusions (active, due for review,
    expired) and attack_surface, none while both are empty or
    tools/scope_rules.py cannot read the profile. The gate prints no composer
    warning, so this line is where a fire sees an ageing rule."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import compose_prompts  # noqa: PLC0415
        import scope_rules  # noqa: PLC0415
        rules = scope_rules.load_rules()
        expired = len(scope_rules._all_rules()) - len(rules)
        surface = scope_rules.load_attack_surface() or {}
        today = datetime.now(timezone.utc).date()
        due = [r for r in rules if (date.fromisoformat(str(r["review_by"])) - today).days <= SCOPE_DUE_DAYS]
        reviewed = surface.get("reviewed")
        stale = not reviewed or (today - date.fromisoformat(str(reviewed))).days > compose_prompts.SURFACE_REVIEW_DAYS
    except Exception:  # noqa: BLE001 (a broken profile is compose_prompts --check's finding)
        return []
    configured = any(surface.get(k) for k in ("components", "suppliers", "services"))
    if not rules and not expired and not configured:
        return []
    line = f"- organization scope: {len(rules)} active exclusion rule(s)"
    if due:
        line += f", {len(due)} due for review ({', '.join(str(r['id']) + ' by ' + str(r['review_by']) for r in due)})"
    line += f", {expired} expired" + (" (excludes nothing until the organization renews it)" if expired else "")
    line += ", attack_surface " + ("not configured" if not configured else
                                   "configured, due for review" if stale else "configured")
    return [line]


def brief(summary: dict) -> str:
    """The digest the main agent reads (v4.26): what Phase 0 decides on,
    without the 1,700 CVE ids, the source-id lists and the rotation table
    (tools read those from the full JSON; `coverage_lookup.py check` answers a
    CVE question, `plan_sweep.py` builds the slices)."""
    r, src, w = summary["runs"], summary["sources"], summary["window24h"]
    lines = [f"# State digest {summary['now']}", ""]
    li, lr = r.get("last_intel_run") or {}, r.get("last_run") or {}
    lines.append(f"- last intel run: {li.get('run_id')} started {li.get('started')} "
                 f"(publish_status {li.get('publish_status')})")
    wd = summary.get("window") or {}
    if wd:
        lines.append(f"- window (PD-7): gap_hours {wd['gap_hours']} from "
                     f"{wd.get('anchor') or 'no anchor (24 h)'}, window_hours {wd['window_hours']}, "
                     f"developing_window_hours {wd['developing_window_hours']}"
                     + (" (gap over 24 h: outage backfill)" if wd["gap_hours"] > 24 else ""))
    if lr.get("run_id") != li.get("run_id"):
        lines.append(f"- last run of any kind: {lr.get('run_id')} ({lr.get('kind')}, "
                     f"publish_status {lr.get('publish_status')})")
    lines.append(f"- store: {summary['cves']['count']} CVEs in cves_seen "
                 f"({len(summary['cves']['recent'])} seen in the last 14 days); sources "
                 f"{src['active_count']} active, {len(src['candidate_ids'])} candidate, "
                 f"{len(src['demoted_ids'])} demoted")
    pd = src.get("promotion_due") or []
    lines += scope_line()
    lines.append("- promotion due: " + (", ".join(f"{p['id']} ({p['contributing_runs']} runs on {p['contributing_days']} days)"
                                                for p in pd) or "none"))
    gaps = r.get("fetch_gaps_in_window") or []
    lines.append("- fetch gaps (failing in ≥2 recent runs): " + (", ".join(
        f"{g['id']} ×{g['runs_failing']} ({g['last_status']})" for g in gaps) or "none"))
    if r.get("unregistered_failure_ids"):
        lines.append("- fetch_failures ids naming no source record (fix, never allocate): "
                     + ", ".join(r["unregistered_failure_ids"]))
    lines.append(f"- last 24 h: {w['operational_total']} new entries {w['entries_by_kind']}, "
                 f"{w['entries_updated']} updated, critical {w['critical_count']}, high "
                 f"{w['high_count']}, deep dives today {w['deep_dives_today']}")
    drops = r.get("last_intel_drops") or []
    lines.append(f"- borderline drops of the last intel fire: {len(drops)}"
                 + (" (reasons: `coverage_lookup.py check` on the subject, or the coverage brief in Phase 2)"
                    if drops else ""))
    for d in drops:
        lines.append(f"  - {d}")
    bl = summary.get("backlog_open") or []
    lines.append(f"- open backlog rows: {len(bl)}")
    for row in bl:
        lines.append(f"  - {row.get('surfaced')} ({row.get('by_run')}): {row.get('item')} "
                     f"— held until {row.get('held_until') or 'no expiry'}")
    return "\n".join(lines) + "\n"


def _clip(text, limit: int) -> str:
    s = " ".join(str(text or "").split())
    return s if len(s) <= limit else s[:limit - 1].rstrip() + "…"


def verification_outcome(run: dict) -> str | None:
    """How a fire's Phase 5.7 loop ended, or None for a confirmed CLEAN
    (two consecutive CLEAN verdicts) or a record with no loop. Anything else
    published text no second cold pass agreed with (v4.32)."""
    ver = run.get("verification") if isinstance(run.get("verification"), dict) else {}
    iters = [i for i in (ver.get("iterations") or []) if isinstance(i, dict)] \
        if isinstance(ver.get("iterations"), list) else []
    if not iters:
        return None
    n = len(iters)
    final = iters[-1]
    cut = str(ver.get("budget_cut") or "").strip()
    waived = str(ver.get("confirmation_waived") or "").strip()
    if final.get("verdict") != "CLEAN":
        resid = run.get("verification_residual_count")
        why = (f"budget cut: {_clip(cut, 80)}" if cut else
               "early exit, the fix-check's own findings" if final.get("role") == "fix-check"
               else "early exit or cap")
        return f"NEEDS_FIXES at iteration {n}, residual {resid if resid is not None else '?'} ({why})"
    if final.get("role") == "fix-check" and n >= 2 and iters[-2].get("verdict") != "CLEAN":
        return FIX_CHECKED
    if n < 2 or iters[-2].get("verdict") != "CLEAN":
        return f"unconfirmed CLEAN at iteration {n}" + (f" (waived: {_clip(waived, 80)})" if waived else "")
    return None


FIX_CHECKED = "early exit, fixes re-read by a CLEAN fix-check"


def _since_key(since: str) -> str:
    """A `--…-since` bound as a comparable key: a day stays a day, a
    timestamp (`2026-12-06T14:06Z`, seconds optional) becomes
    `YYYY-MM-DDTHH:MM:SSZ` (v4.87: an audit's window starts at the last
    audit's minute, and a day bound counted that day's earlier fire too)."""
    m = re.fullmatch(r"(\d{4}-\d\d-\d\d)T(\d\d):(\d\d)(?::(\d\d))?Z?", since.strip())
    return f"{m[1]}T{m[2]}:{m[3]}:{m[4] or '00'}Z" if m else since.strip()[:10]


def _before(started, since: str) -> bool:
    key = _since_key(since)
    st = str(started or "")
    if len(key) == 10:
        return st[:10] < key
    m = re.match(r"(\d{4}-\d\d-\d\d)T(\d\d):(\d\d)(?::(\d\d))?", st)
    return (f"{m[1]}T{m[2]}:{m[3]}:{m[4] or '00'}Z" if m else st[:10]) < key


def unconfirmed_fires(since: str, runs: list | None = None, entries: list | None = None,
                      fix_checked: bool = False) -> list:
    """Fires started on or after `since` (YYYY-MM-DD) that published or
    updated entries without a confirmed CLEAN: their entries, and the final
    iteration's findings with the fixes applied after it, which no verifier
    re-read. Stood-down fires and fires that touched no entry are skipped, and
    a fire whose CLEAN fix-check re-read its fixes unless `fix_checked`."""
    runs = cm.collect_runs() if runs is None else runs
    entries = cm.collect_entries() if entries is None else entries
    by_run: dict = {}
    for e in entries:
        if e.get("run_id"):
            by_run.setdefault(e["run_id"], []).append(e["id"])
    out = []
    for r in runs:
        if _before(r.get("started"), since) or r.get("stood_down"):
            continue
        outcome = verification_outcome(r)
        if outcome is None or (outcome == FIX_CHECKED and not fix_checked):
            # v4.60: a CLEAN fix-check re-read every fix, so no fix is unread
            continue
        rid = r.get("run_id")
        published = sorted(by_run.get(rid, []))
        updated = sorted(set(r.get("updated_entry_ids") or []) - set(published))
        if not published and not updated:
            continue
        final = r["verification"]["iterations"][-1]
        leads = []
        for f in final.get("findings") or []:
            if not isinstance(f, dict):
                continue
            leads.append({"entry": f.get("entry") or "(run record)", "code": f.get("code"),
                          "finding": _clip(f.get("summary"), 220),
                          "applied": _clip(f.get("remediation_applied"), 160) or None})
        out.append({"run_id": rid, "kind": r.get("kind"), "outcome": outcome,
                    "published": published, "updated": updated, "leads": leads})
    return out


def attach_unread(rows: list, unread=None) -> list:
    """Each fire with the claims it changed that no pass has read since (v4.158,
    `claim_ledger.unread_fixes`). A fire whose CLEAN fix-check covered every fix
    has none and leaves the list. One that edited text after it stays."""
    if unread is None:
        import claim_ledger  # noqa: PLC0415 (tools/ is the script's directory)
        unread = claim_ledger.unread_fixes
    got = unread([(r["run_id"], r["published"] + r["updated"]) for r in rows])
    return [dict(r, unread=got.get(r["run_id"])) for r in rows
            if r["outcome"] != FIX_CHECKED or got.get(r["run_id"])]


def loop_outcomes(since: str, runs: list | None = None) -> dict:
    """Totals over every non-stood-down fire since `since` with a verifier
    loop: how the loops ended and how many iterations they took."""
    runs = cm.collect_runs() if runs is None else runs
    out = {"fires": 0, "confirmed": 0, "fix_checked": 0, "needs_fixes_final": 0,
           "unconfirmed_clean": 0, "iterations": 0}
    for r in runs:
        if _before(r.get("started"), since) or r.get("stood_down"):
            continue
        ver = r.get("verification") if isinstance(r.get("verification"), dict) else {}
        iters = [i for i in (ver.get("iterations") or []) if isinstance(i, dict)] \
            if isinstance(ver.get("iterations"), list) else []
        if not iters:
            continue
        out["fires"] += 1
        out["iterations"] += len(iters)
        outcome = verification_outcome(r)
        key = ("confirmed" if outcome is None else
               "fix_checked" if outcome == FIX_CHECKED else
               "needs_fixes_final" if outcome.startswith("NEEDS_FIXES") else "unconfirmed_clean")
        out[key] += 1
    return out


def render_unconfirmed(rows: list, since: str, totals: dict | None = None) -> str:
    lines = [f"# Fires since {since} that published without a confirmed CLEAN: {len(rows)}"]
    if totals and totals["fires"]:
        lines.append(f"Loop outcomes: {totals['fires']} fire(s) with a verifier loop, "
                     f"{totals['confirmed']} confirmed CLEAN, "
                     + (f"{totals['fix_checked']} early exit(s) with a CLEAN fix-check, "
                        if totals.get("fix_checked") else "")
                     + f"{totals['needs_fixes_final']} ended on "
                     f"NEEDS_FIXES, {totals['unconfirmed_clean']} on an unconfirmed CLEAN, "
                     f"{totals['iterations'] / totals['fires']:.1f} iterations per fire.")
    if not rows:
        lines.append("none")
    for row in rows:
        lines += ["", f"## {row['run_id']} ({row['kind']}): {row['outcome']}"]
        for eid in row["published"]:
            lines.append(f"- published {eid}")
        for eid in row["updated"]:
            lines.append(f"- updated {eid}")
        if row["leads"] and row["outcome"] != FIX_CHECKED:
            lines.append("- final-iteration findings (fix applied after the last pass, never re-read):")
            for ld in row["leads"]:
                tail = f" | applied: {ld['applied']}" if ld["applied"] else " | no fix applied"
                lines.append(f"  - {ld['entry']} {ld['code']}: {ld['finding']}{tail}")
        if "unread" in row and row["unread"] is None:
            lines.append("- claims no pass has read: not known, the fire's base commit is not in this clone "
                         "(`git fetch --deepen 100 origin main`, then run this again)")
        elif row.get("unread"):
            lines.append(f"- claims this fire changed that no pass has read since: {len(row['unread'])}")
            for c in row["unread"]:
                lines.append(f"  - {c['entry']} {c['surface']} [{c['claim_id']}]: {_clip(c['text'], 160)}")
    return "\n".join(lines) + "\n"


LONG_UNSWEPT_HOURS = 30   # PD-7's catch-up class starts here: more than a missed hour or two


def _utc(raw) -> datetime | None:
    raw = str(raw or "").strip()
    for fmt in ("%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%MZ", "%Y-%m-%d"):
        try:
            return datetime.strptime(raw, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def sweep_gaps(since: datetime, now: datetime, runs: list | None = None) -> dict:
    """What of [since, now] the intel fires swept (v4.120). Each intel fire
    that did not stand down swept [started - window_hours, started]. The rest
    is unswept: the tail after the last fire, which the next fire's window
    covers, and any stretch with no fire at all (the schedule paused, a fire
    failed before its record). The audit's re-sweep finds an item dated there
    because no fire looked, not because a fire missed it."""
    runs = cm.collect_runs() if runs is None else runs
    spans, fires = [], []
    for r in runs:
        if r.get("kind") != "intel" or r.get("stood_down"):
            continue
        at = _utc(r.get("started"))
        try:
            hours = float(r.get("window_hours") or 24)
        except (TypeError, ValueError):
            hours = 24.0
        if at is None or at <= since - timedelta(hours=hours) or at > now:
            continue
        spans.append((at - timedelta(hours=hours), at))
        if at >= since:
            fires.append(str(r.get("run_id")))
    spans.sort()
    unswept, edge = [], since
    for lo, hi in spans:
        if lo > edge:
            unswept.append((edge, lo))
        edge = max(edge, hi)
    if edge < now:
        unswept.append((edge, now))
    rows = []
    for lo, hi in unswept:
        hours = round((hi - lo).total_seconds() / 3600, 1)
        rows.append({"from": lo.strftime("%Y-%m-%dT%H:%MZ"), "to": hi.strftime("%Y-%m-%dT%H:%MZ"),
                     "hours": hours, "tail": hi == now, "long": hours > LONG_UNSWEPT_HOURS})
    return {"since": since.strftime("%Y-%m-%dT%H:%MZ"), "now": now.strftime("%Y-%m-%dT%H:%MZ"),
            "fires": fires, "unswept": rows}


def render_sweep_gaps(doc: dict) -> str:
    lines = [f"# intel fires {doc['since']} to {doc['now']}: {len(doc['fires'])}"
             + (f" ({doc['fires'][0]} to {doc['fires'][-1]})" if doc["fires"] else "")]
    if not doc["unswept"]:
        lines.append("unswept: none, every hour of the window lies inside a fire's window")
    for u in doc["unswept"]:
        why = ("after the last intel fire, the next fire's window covers it" if u["tail"]
               else "no intel fire swept it")
        lines.append(f"unswept: {u['from']} to {u['to']} ({u['hours']:g} h, {why})"
                     + (" LONG" if u["long"] else ""))
    return "\n".join(lines) + "\n"


def over_budget(since: str, entries: list | None = None) -> list:
    """[(entry id, priority, parts, main analysis)] of the critical and high entries
    published or updated since then with a part over 1.5 times its bound of
    `word_budget.py`, critical before high, then the longest analysis relative to
    its bound first. Changelog sections stay as
    written, so they are not listed (v4.159, docs/adr/0043)."""
    import word_budget as wb
    out = []
    for e in cm.collect_entries() if entries is None else entries:
        stamps = [e.get("discovered_at")] + [u.get("at") for u in e.get("updates") or [] if isinstance(u, dict)]
        if e.get("priority") not in ("critical", "high") or all(_before(t, since) for t in stamps):
            continue
        parts = [p for p in wb.parts(e) if p.cls != "section" and p.words > wb.TRIM_FACTOR * p.bound]
        if parts:
            out.append((e["id"], e["priority"], parts, wb.main_count(e)))
    return sorted(out, key=lambda row: (row[1] != "critical", -row[3][0] / row[3][1]))


def render_over_budget(rows: list, since: str, limit: int = 0) -> str:
    import word_budget as wb
    shown = rows[:limit] if limit else rows
    lines = [f"# critical and high entries active since {since} with a part over {wb.TRIM_FACTOR} times its bound: "
             f"{len(rows)}, showing {len(shown)} (words without citations/bound, tools/word_budget.py)"]
    for eid, priority, parts, main in shown:
        lines.append(f"{eid} [{priority}] main analysis {main[0]}/{main[1]}. Over: "
                     + ", ".join(f"{p.name} {p.words}/{p.bound}" for p in parts))
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", help="write JSON here instead of stdout")
    ap.add_argument("--recent-days", type=int, default=14)
    ap.add_argument("--gap-runs", type=int, default=2)
    ap.add_argument("--gap-window", type=int, default=7)
    ap.add_argument("--promote-after", type=int, default=3,
                    help="distinct days with a contributing run after which a candidate source is "
                         "listed under sources.promotion_due (default 3)")
    ap.add_argument("--attempt-runs", type=int, default=2,
                    help="how many previous INTEL fires' sources_attempted lists feed "
                         "runs.recent_attempts, the anti-starvation exclusion set the "
                         "rotation subtracts (default 2)")
    ap.add_argument("--recent-attempts", action="store_true",
                    help="print only the recent-attempts source ids, one per line, and exit")
    ap.add_argument("--rotation", metavar="CATEGORY", nargs="?", const="",
                    help="print the rotation ranking (oldest cursor first) and exit; "
                         "give a category (research, vulns, breaches, ch-eu, ...) to "
                         "restrict it to that domain's pool")
    ap.add_argument("--rotation-top", type=int, default=20,
                    help="how many rotation rows --rotation prints (default 20; 0 = all)")
    ap.add_argument("--now", help="override 'now' (UTC ISO 8601 Z) for testing")
    ap.add_argument("--unconfirmed-since", metavar="YYYY-MM-DD[THH:MMZ]",
                    help="print the fires since that date that published or updated entries "
                         "without a confirmed CLEAN (early exit, cap, waiver, budget cut), "
                         "with their entries and final-iteration findings, and exit (v4.32, "
                         "the quality audit's truth-pass leads)")
    ap.add_argument("--over-budget-since", metavar="YYYY-MM-DD[THH:MMZ]",
                    help="print the critical and high entries published or updated since then with a "
                         "part over 1.5 times its word bound, with the numbers, and exit (v4.159, "
                         "what the audit trims), critical first, then the longest relative to its bound")
    ap.add_argument("--limit", type=int, default=10,
                    help="how many entries --over-budget-since prints (default 10, the audit's cap; 0 = all)")
    ap.add_argument("--sweep-gaps", metavar="YYYY-MM-DDTHH:MMZ",
                    help="print the intel fires since then and every stretch to --now that no "
                         "fire's window swept, LONG past 30 h, and exit (v4.120, the audit's "
                         "re-sweep disposition)")
    ap.add_argument("--brief", metavar="PATH",
                    help="also write the compact markdown digest the main agent reads "
                         "(v4.26; the full JSON stays the tools' input)")
    args = ap.parse_args()
    if args.unconfirmed_since:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T\d\d:\d\d(:\d\d)?Z?)?", args.unconfirmed_since):
            ap.error("--unconfirmed-since takes YYYY-MM-DD or YYYY-MM-DDTHH:MMZ (the audit window's start)")
        runs = cm.collect_runs()
        sys.stdout.write(render_unconfirmed(attach_unread(unconfirmed_fires(args.unconfirmed_since, runs=runs,
                                                                             fix_checked=True)),
                                            args.unconfirmed_since,
                                            loop_outcomes(args.unconfirmed_since, runs=runs)))
        return 0

    if args.over_budget_since:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T\d\d:\d\d(:\d\d)?Z?)?", args.over_budget_since):
            ap.error("--over-budget-since takes YYYY-MM-DD or YYYY-MM-DDTHH:MMZ (the audit window's start)")
        sys.stdout.write(render_over_budget(over_budget(args.over_budget_since), args.over_budget_since,
                                            args.limit))
        return 0

    if args.sweep_gaps:
        since = _utc(args.sweep_gaps)
        if since is None:
            ap.error("--sweep-gaps takes YYYY-MM-DDTHH:MMZ (the audit window's start)")
        until = _utc(args.now) if args.now else datetime.now(timezone.utc)
        if until is None:
            ap.error("--now takes YYYY-MM-DDTHH:MM:SSZ")
        sys.stdout.write(render_sweep_gaps(sweep_gaps(since, until)))
        return 0

    # "now" is the Phase 0 network-verified start when the caller passes it
    # (--now "$STARTED") or when --out names the run's work directory; the
    # container clock has been days wrong before (2026-08-24).
    now = None
    if args.now:
        now = datetime.strptime(args.now, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    elif args.out:
        m = re.search(r"(\d{4}-\d{2}-\d{2})T(\d{2})(\d{2})Z-(?:intel|audit)", str(args.out))
        if m:
            now = datetime.strptime(f"{m.group(1)}T{m.group(2)}:{m.group(3)}:00Z",
                                    "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    if now is None:
        now = datetime.now(timezone.utc)
    summary = build_summary(now, args.recent_days, args.gap_runs,
                            args.gap_window, args.promote_after, args.attempt_runs)
    if args.rotation is not None:
        rows = summary["sources"]["rotation"]
        if args.rotation:
            rows = [r for r in rows if args.rotation in (r.get("category") or [])]
        limit = len(rows) if args.rotation_top in (0, None) else args.rotation_top
        print(f"# rotation ranking (oldest cursor first) — {len(rows)} source(s)"
              f"{f' in category {args.rotation}' if args.rotation else ''}, showing {min(limit, len(rows))}")
        print(f"# {'id':<28} {'cursor':<17} {'last_success':<13} {'last_attempted':<15} lookback_h  due")
        for r in rows[:limit]:
            print(f"{r['id']:<30} {str(r['rotation_key'] or '-')[:16]:<17} "
                  f"{str(r['last_successful_fetch'] or '-'):<13} {str(r['last_attempted'] or '-'):<15} "
                  f"{r['lookback_hours']:<10}  {'yes' if r['due'] else 'no'}")
        return 0
    if args.recent_attempts:
        ra = summary['runs']['recent_attempts']
        print(f"# attempted by {len(ra['runs'])} previous intel fire(s): {', '.join(ra['runs']) or 'none'}")
        for sid in ra['ids']:
            print(sid)
        return 0
    if args.brief:
        Path(args.brief).parent.mkdir(parents=True, exist_ok=True)
        text = brief(summary)
        Path(args.brief).write_text(text, encoding="utf-8")
        print(f"run_summary: wrote {args.brief} ({len(text)} bytes)")
    payload = json.dumps(summary, indent=1, ensure_ascii=False) + "\n"
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(payload, encoding="utf-8")
        print(f"run_summary: wrote {args.out} ({len(payload)} bytes)")
    else:
        sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

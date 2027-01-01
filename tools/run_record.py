#!/usr/bin/env python3
"""Run-record plumbing: the facts, counters, clock and blocks a fire used to
hand-write.

Hand-maintained run records cost every fire dozens of main-agent turns and
produced a whole verifier finding class: six of the 28 findings of the
2026-11-29 audit's verification loop were wrong statements about the run
itself (a count, "no open backlog row" while one was open, a record called
internal that was not), and the 2026-12-02 fire spent two iterations on
"five vs six changelog records" and a missing `entities_added` key. Every one
of those values is on disk. This tool computes them.

  init <run-id> --started T --model M --model-id ID [--window-hours N --gap-hours G]
                            Phase 1: writes the run-record skeleton (every
                            frontmatter key in its place, `prompt_version`
                            from the prompt banner, the notes heading). An
                            intel fire's window and gap come from the last
                            sweep on record (tools/cadence.py), an audit
                            names its own.
                            Refuses an existing record unless --force.
  facts <run-id>            the checkable facts of the fire, from disk and git:
                            new entries, changelog records by type (internal
                            count), updated ids, registry keys added, cves_seen
                            adds/bumps, source-record changes, KEV-window
                            dispositions owed, OPEN backlog rows with their
                            hold dates, probe and ledger stats, and (audits)
                            G-sweep and truth-pass counts. Prints the
                            "- Facts (generated): …" lines the notes paste
                            verbatim; writes work/<run-id>/facts.json.
                            `check_run.py` re-computes the generated line and
                            WARNs when the record's copy has drifted.
  fill <run-id>             writes entries_published, entries_updated,
                            updated_entry_ids, entities_added and the
                            `probe:` block into the run record from disk
                            (an audit: truth_entries_read and
                            truth_entries_factual_error too),
                            and refreshes the notes' facts line if pasted
                            (run it after every remediation).
  restamp <run-id> [--now]  completed = now, duration_seconds = completed −
                            started (Phase 6, and after any late edit).
  subagent <run-id> <name> --model-line L --timestamps-line T [--telemetry T]
                            [--tokens N] [--tool-uses N] [--items N]
                            writes sub_agents.<name>; sources_attempted /
                            sources_used come from the agent's findings
                            ledger restricted to its slice.
  verification ingest <run-id> <N> --role R --model-line L [--tokens N]
                            [--telemetry T] [--remediation FILE]
                            merges the iteration's verifier files (one or
                            several shards) into work/<run-id>/iter<N>.record.json
  publish <run-id> [--status S --note N]
                            Phase 7: polls origin/main for the record and the
                            site for the run id (10 min), then amends
                            publish_status / publish_checked_at / publish_note.
  notify <run-id> [--owed ID] [--sent ID] [--withheld ID REASON] [--failed ID REASON]
                            Phase 7: what became of each notification, one row
                            per entry id in publish_notifications, and one per
                            message about a broken pipeline (ID `pipeline`).
                            A fire calls it through `publish_run.py <run-id> notified`,
                            which also commits and pushes the record.
  verification render <run-id> [--waived TEXT] [--budget-cut TEXT]
                            renders every iter<N>.record.json into the run
                            record: verification_iterations,
                            verification_residual_count and `verification:`.

On a local runner the launcher exports the harness and the models it started
(`CTIPILOT_HARNESS`, `CTIPILOT_MODEL_NAME` / `_ID`, `CTIPILOT_SUBAGENT_MODEL_NAME`
/ `_ID`). They go into `harness`, `model` and `model_id` whatever an agent typed.
The cloud routine sets none of them, and its records carry no `harness`.

Every write edits the run record's frontmatter in place (one top-level key or
one sub_agents child at a time); the body is never touched. Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "tools"))
import cadence  # noqa: E402
import content_model as cm  # noqa: E402

WORK = ROOT / "work"
TRUTH_CODES = {"F1", "F2", "F3", "F4", "F13", "F14", "F15"}
ADVISORY_CODES = {"F11"}
FACTS_PREFIX = "- Facts (generated):"


# ---------------------------------------------------------------------------
# run record I/O
# ---------------------------------------------------------------------------

def record_path(run_id: str) -> Path:
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T", run_id)
    if not m:
        raise SystemExit(f"run_record: {run_id!r} is not a run id")
    return ROOT / "runs" / m.group(1) / f"{run_id}.md"


def _split(text: str) -> tuple[list[str], str]:
    if not text.startswith("---\n"):
        raise SystemExit("run_record: the run record has no frontmatter")
    end = text.find("\n---", 4)
    if end < 0:
        raise SystemExit("run_record: unterminated frontmatter")
    return text[4:end + 1].splitlines(), text[end + 1:]


def _key_span(lines: list[str], key: str, indent: int = 0, start: int = 0,
              stop: int | None = None) -> tuple[int, int] | None:
    stop = len(lines) if stop is None else stop
    pat = re.compile(rf"^{' ' * indent}{re.escape(key)}:(\s|$)")
    for i in range(start, stop):
        if pat.match(lines[i]):
            j = i + 1
            while j < stop and (not lines[j].strip() or
                                len(lines[j]) - len(lines[j].lstrip(" ")) > indent or
                                (indent == 0 and lines[j].startswith("- "))):
                j += 1
            return i, j
    return None


def _dump_key(key: str, value, indent: int = 0) -> list[str]:
    text = cm.dump_yaml_subset({key: value}).rstrip("\n")
    return [(" " * indent) + ln if ln else ln for ln in text.splitlines()]


def set_keys(run_id: str, values: dict, after: str | None = None) -> None:
    """Replace (or append) top-level frontmatter keys."""
    path = record_path(run_id)
    lines, body = _split(path.read_text(encoding="utf-8"))
    for key, value in values.items():
        new = _dump_key(key, value)
        span = _key_span(lines, key)
        if span:
            lines[span[0]:span[1]] = new
        else:
            anchor = _key_span(lines, after) if after else None
            at = anchor[1] if anchor else len(lines)
            lines[at:at] = new
    path.write_text("---\n" + "\n".join(lines) + "\n" + body, encoding="utf-8")


def set_subagent(run_id: str, name: str, block: dict) -> None:
    path = record_path(run_id)
    lines, body = _split(path.read_text(encoding="utf-8"))
    span = _key_span(lines, "sub_agents")
    new_child = _dump_key(name, block, indent=2)
    if not span:
        lines += ["sub_agents:"] + new_child
    else:
        s, e = span
        if lines[s].strip() != "sub_agents:":
            lines[s] = "sub_agents:"  # an inline `{}` placeholder
        child = _key_span(lines, name, indent=2, start=s + 1, stop=e)
        if child:
            lines[child[0]:child[1]] = new_child
        else:
            lines[e:e] = new_child
    path.write_text("---\n" + "\n".join(lines) + "\n" + body, encoding="utf-8")


def load_record(run_id: str) -> dict:
    return cm.load_run_record(record_path(run_id))


def load_yaml(path: Path):
    """The repo's YAML subset first, full YAML for sub-agent files that wrap
    long scalars. Raises when neither reads the file."""
    text = path.read_text(encoding="utf-8")
    try:
        return cm.parse_yaml_subset(text)
    except Exception:  # noqa: BLE001
        import yaml  # noqa: PLC0415 (the site build loads this module and installs nothing)
        return yaml.safe_load(text)


# ---------------------------------------------------------------------------
# facts
# ---------------------------------------------------------------------------

_BASE = {"rev": "HEAD"}


def base_rev(run_id: str) -> str:
    """The commit the run started from: work/<run-id>/base.sha (written in
    Phase 0 by intel fires and audits alike), else HEAD. Diffing against the
    base keeps the facts stable after the run's own commit."""
    path = WORK / run_id / "base.sha"
    try:
        sha = path.read_text(encoding="utf-8").strip()
    except OSError:
        return "HEAD"
    return sha if re.fullmatch(r"[0-9a-f]{7,40}", sha) else "HEAD"


def _git_show(rel: str) -> str | None:
    p = subprocess.run(["git", "show", f"{_BASE['rev']}:{rel}"], cwd=ROOT,
                       capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else None


def _run_entries(run_id: str) -> tuple[list[dict], list[dict], list[dict]]:
    new, updated, records = [], [], []
    for e in cm.collect_entries():
        if str(e.get("run_id") or "") == run_id:
            new.append(e)
        recs = [r for r in (e.get("updates") or [])
                if isinstance(r, dict) and str(r.get("run_id") or "") == run_id]
        if recs:
            if str(e.get("run_id") or "") != run_id:
                updated.append(e)
            records += [dict(r, entry=e["id"]) for r in recs]
    return new, updated, records


def registry_added() -> list[str]:
    now = set(cm.load_registry().keys())
    old_text = _git_show("entities/registry.yaml")
    if old_text is None:
        return []
    old = set(re.findall(r'^\s*-\s*key:\s*"?([^"\n]+)"?\s*$', old_text, re.M))
    return sorted(now - old)


def cves_seen_delta() -> tuple[list[str], list[str]]:
    try:
        cur = {c["id"]: c for c in json.loads((ROOT / "state" / "cves_seen.json")
                                              .read_text(encoding="utf-8"))["cves"]}
    except (OSError, ValueError, KeyError):
        return [], []
    old_text = _git_show("state/cves_seen.json")
    old = {c["id"]: c for c in json.loads(old_text)["cves"]} if old_text else {}
    added = sorted(set(cur) - set(old))
    bumped = sorted(k for k in set(cur) & set(old) if cur[k].get("last_seen") != old[k].get("last_seen"))
    return added, bumped


def sources_delta() -> dict:
    try:
        cur = {s["id"]: s for s in json.loads((ROOT / "sources" / "sources.json")
                                              .read_text(encoding="utf-8"))["sources"]}
    except (OSError, ValueError, KeyError):
        return {}
    old_text = _git_show("sources/sources.json")
    old = {s["id"]: s for s in json.loads(old_text)["sources"]} if old_text else {}
    return {
        "added": sorted(set(cur) - set(old)),
        "status_changed": sorted(f"{k} {old[k].get('status')}→{cur[k].get('status')}"
                                 for k in set(cur) & set(old)
                                 if cur[k].get("status") != old[k].get("status")),
        "last_successful_fetch_moved": sorted(k for k in set(cur) & set(old)
                                              if cur[k].get("last_successful_fetch")
                                              != old[k].get("last_successful_fetch")),
    }


def backlog_open() -> list[dict]:
    path = ROOT / "state" / "coverage_backlog.md"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return []
    m = re.search(r"^## Open\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    rows = []
    for line in (m.group(1) if m else "").splitlines():
        if not line.startswith("|") or line.startswith("|---") or line.startswith("| Surfaced"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        item = re.sub(r"\*\*", "", cells[2])
        expiry = re.search(r"expiry (\d{4}-\d{2}-\d{2})", item)
        short = item if len(item) <= 200 else item[:200].rsplit(" ", 1)[0] + "…"
        rows.append({"surfaced": cells[0], "by_run": cells[1],
                     "item": short,
                     "held_until": expiry.group(1) if expiry else None})
    return rows


def kev_window(run_id: str) -> dict:
    path = WORK / run_id / "kev-window.txt"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return {}
    out = {}
    m = re.search(r"KEV additions since \S+: (\d+) \((\d+) not covered", text)
    if m:
        out["additions"], out["not_covered"] = int(m.group(1)), int(m.group(2))
    for state in ("COVERED-STALE", "MENTION-ONLY", "NOT COVERED", "RANSOMWARE"):
        n = len(re.findall(rf"^\s*{re.escape(state)}\b", text, re.M))
        if n:
            key = state.lower().replace(" ", "_").replace("-", "_")
            # NOT COVERED rows get their own key: "not_covered" is the header's total.
            out["not_covered_rows" if key == "not_covered" else key] = n
    return out


_KEV_ROW_RE = re.compile(r"^\s*(COVERED-STALE|MENTION-ONLY|NOT COVERED)\s+\S+\s+(CVE-\d{4}-\d+)\s+(.*)$", re.M)


def _kev_store() -> dict:
    """{cve: carrying record} for every CVE an entry's cves[] carries, read the
    way kev_window_diff reads it (a record is stale until it says exploited)."""
    import kev_window_diff  # noqa: PLC0415 (loads every entry, only at close)
    return kev_window_diff._store_cve_ids()[0]


def kev_left_open(run_id: str, store=None) -> list[str]:
    """The Phase 0 rows short of COVERED that the fire left open: no entry's
    cves[] now carries the CVE as exploited, and no `borderline-drop` line of
    the run record names the CVE or its product (2026-12-16: the fire covered
    both of its rows, a new ONLYOFFICE entry and the vCenter update, and the
    facts line still read "2 not covered")."""
    try:
        text = (WORK / run_id / "kev-window.txt").read_text(encoding="utf-8")
    except OSError:
        return []
    rows = _KEV_ROW_RE.findall(text)
    if not rows:
        return []
    store = _kev_store() if store is None else store
    try:
        record = record_path(run_id).read_text(encoding="utf-8")
    except OSError:
        record = ""
    drops = [ln.lower() for ln in record.splitlines() if "borderline-drop" in ln]
    left = []
    for _state, cve, product in rows:
        cov = store.get(cve)
        if cov and not cov.get("stale"):
            continue
        name = re.sub(r"\s{2,}.*$", "", product).strip().lower()
        if any(cve.lower() in d or (name and name in d) for d in drops):
            continue
        left.append(cve)
    return sorted(set(left))


def _kev_window_ended(run_id: str, store=None) -> dict:
    """The KEV window facts with the window's end, the fire's start (2026-12-13).

    Phase 0 counts the additions up to the fire's start (`--now "$STARTED"`).
    On 2026-12-10 three verifier passes re-ran the diff hours later, found
    more additions and called the facts line stale: CISA's later additions
    belong to the next fire's window. The end on the line says so. Rows the
    Phase 0 diff left short of COVERED are re-read against the store and the
    run record at close, so the line says how many the fire left open."""
    out = kev_window(run_id)
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T(\d{2})(\d{2})Z", run_id)
    if out and m:
        out["to"] = f"{m.group(1)}T{m.group(2)}:{m.group(3)}Z"
    if out.get("not_covered"):
        out["left_open"] = kev_left_open(run_id, store)
    return out


def _yaml_items(path: Path) -> list:
    try:
        doc = load_yaml(path)
    except Exception:  # noqa: BLE001
        return []
    if isinstance(doc, dict):
        for k in ("items", "findings", "candidates"):
            if isinstance(doc.get(k), list):
                return doc[k]
    return doc if isinstance(doc, list) else []


def stream_counts(run_id: str) -> dict | None:
    """What the fire read of the CVE stream and what became of it, also at zero. None without a stream file, or
    with one from before the file kept its count."""
    try:
        doc = json.loads((WORK / run_id / "cve-stream.json").read_text(encoding="utf-8"))
        if not isinstance(doc.get("reads"), list):
            return None
        out = {"read": sum(r["read"] for r in doc["reads"]), "unread": not doc["reads"], "leads": len(doc["leads"]),
               "dropped": sum(str(x.get("disposition") or "").startswith("dropped:") and x["disposition"] != "dropped:carried" for x in doc["leads"])}
        if isinstance(doc.get("due"), list):
            words = [str(x.get("disposition") or "open").partition(":")[0] for x in doc["due"]]
            words = ["with an entry" if w in ("entry", "update") else w for w in words]
            out["due"] = {w: words.count(w) for w in sorted(set(words), key=lambda w: (w != "with an entry", w))}
            out["due_carried"] = len(doc.get("due_carried") or [])
        return out
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def provider_reads(run_id: str) -> list[dict] | None:
    """Each intel provider of the profile (`intel_providers`, docs/adr/0086) and whether this fire read it, from the
    lines its agents wrote to work/<run-id>/providers/calls.tsv: provider id, agent, `answered`, `empty`, `failed` or
    `skipped`, the query, and the file written or the reason. A provider is read when one call got an answer, an
    empty one included. Otherwise the last reason on file stands for it. None while the profile names no provider,
    so the facts line of such a fire is what it was."""
    try:
        import compose_prompts  # noqa: PLC0415
        providers = compose_prompts.load_intel_providers(ROOT / "config" / "org-profile.yaml")
    except Exception:  # noqa: BLE001 (a profile that does not load is the finding of `compose_prompts.py --check`)
        return None
    if not providers:
        return None
    rows: dict = {}
    try:
        text = (WORK / run_id / "providers" / "calls.tsv").read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    for ln in text.splitlines():
        cols = [c.strip() for c in ln.split("\t")]
        if len(cols) >= 3:
            rows.setdefault(cols[0], []).append(cols)
    out = []
    for p in providers:
        mine = rows.get(p["id"], [])
        read = any(c[2] in ("answered", "empty") for c in mine)
        reason = next((c[4] for c in reversed(mine) if len(c) > 4 and c[4] and c[2] not in ("answered", "empty")), "")
        reason = re.sub(r"\s+", " ", reason)[:80] or ("no reason on file" if mine else "no agent asked it")
        out.append({"id": p["id"], "read": read, "calls": sum(c[2] != "skipped" for c in mine),  # a skipped one was never called
                    "max_calls": p["max_calls"], **({} if read else {"reason": reason})})
    return out


def swept_quietly(run_id: str, plan_doc: dict) -> list[str]:
    """The sources a read of the tools swept, so that no agent has to: the feeds the planner found quiet, and the
    records whose source the CVE stream read. A fire without a lead or a due finding spawns no S8, and nobody else
    answers for those."""
    from findings_close import read_by_stream  # noqa: PLC0415
    return sorted({sid for d in (plan_doc.get("plan") or {}).values() for sid in d.get("quiet") or []} | read_by_stream(WORK / run_id))


def facts(run_id: str) -> dict:
    _BASE["rev"] = base_rev(run_id)
    new, updated, records = _run_entries(run_id)
    by_type: dict = {}
    internal = 0
    for r in records:
        by_type[r.get("type")] = by_type.get(r.get("type"), 0) + 1
        internal += bool(r.get("internal"))
    added, bumped = cves_seen_delta()
    out = {
        "run_id": run_id,
        "new_entries": [{"id": e["id"], "kind": e.get("kind"), "priority": e.get("priority")}
                        for e in sorted(new, key=lambda x: x["id"])],
        "updated_entry_ids": sorted(e["id"] for e in updated),
        "records": {"total": len(records), "by_type": by_type, "internal": internal},
        "entities_added": registry_added(),
        "cves_seen": {"added": added, "last_seen_bumped": len(bumped)},
        "sources": sources_delta(),
        "kev_window": _kev_window_ended(run_id),
        "backlog_open": backlog_open(),
    }
    probe = WORK / run_id / "probe.json"
    if probe.is_file():
        doc = json.loads(probe.read_text(encoding="utf-8"))
        states: dict = {}
        for p in doc.get("probes", {}).values():
            states[p["state"]] = states.get(p["state"], 0) + 1
        out["probe"] = states
        # The record's probe block counts slice records left out as quiet
        # and new ITEMS, the states above count SOURCES. The facts line names
        # both, so the two never read as a contradiction (23:29Z verifier note).
        plan = doc.get("plan") or {}
        out["probe_plan"] = {"left_out": len({sid for d in plan.values() for sid in d.get("quiet") or []}),
                             "new_items": sum(len(d.get("new") or []) for d in plan.values())}
    if stream := stream_counts(run_id):
        out["cve_stream"] = stream
    if providers := provider_reads(run_id):
        out["intel_providers"] = providers
    gs = {}
    for f in sorted((WORK / run_id).glob("findings.G*.yaml")):
        items = [i for i in _yaml_items(f) if isinstance(i, dict)]
        gs[f.name.split(".")[1]] = {"items": len(items),
                                     "borderline": sum(bool(i.get("borderline")) for i in items)}
    if gs:
        out["resweep_items"] = gs
    tv, leads = truth_pass_counts(run_id)
    if tv:
        out["truth_pass_verdicts"] = tv
        out["truth_entries"] = {"read": sum(tv.values()), "factual_error": tv.get("factual-error", 0)}
    if leads:
        out["leads_6a"] = leads
    return out


def truth_pass_counts(run_id: str) -> tuple[dict, dict]:
    """An audit's truth-pass verdicts per entry, and the outcomes of the
    step 6a leads (fixes applied after a fire's last verifier pass:
    held, failed, new-defect), from work/<run-id>/truth-T*.yaml. A row's
    `final_verdict` wins over its `verdict`: the audit re-reads the passage of
    a finding and can decline it, and only a confirmed error may count."""
    tv: dict = {}
    leads: dict = {}
    for f in sorted((WORK / run_id).glob("truth-T*.yaml")):
        if f.name.count(".") != 1:  # truth-TA.yaml only, not .claims/.ledger
            continue
        try:
            doc = load_yaml(f)
        except Exception:  # noqa: BLE001
            continue
        # A list of rows, {entries: [rows]} or {entries: {id: row}}
        # (a list-shaped file crashed facts, fill and the gate's run-facts).
        rows = doc.get("entries") if isinstance(doc, dict) else doc
        if isinstance(rows, dict):
            rows = [{"entry": k, **v} if isinstance(v, dict) else {"entry": k, "verdict": v}
                    for k, v in rows.items()]
        for e in rows if isinstance(rows, list) else []:
            if not isinstance(e, dict):
                continue
            v = str(e.get("final_verdict") or e.get("verdict") or "unknown")
            tv[v] = tv.get(v, 0) + 1
            for row in e.get("leads_6a") or []:
                if isinstance(row, dict):
                    o = str(row.get("outcome") or "unknown")
                    leads[o] = leads.get(o, 0) + 1
    return tv, leads


def facts_line(f: dict) -> str:
    kinds = ", ".join(f"{e['kind']}/{e['priority']}" for e in f["new_entries"]) or "none"
    rec = f["records"]
    types = ", ".join(f"{k} {v}" for k, v in sorted(rec["by_type"].items(), key=lambda kv: str(kv[0])))
    parts = [
        f"{len(f['new_entries'])} new entr{'y' if len(f['new_entries']) == 1 else 'ies'} ({kinds})",
        f"{rec['total']} changelog record{'s' if rec['total'] != 1 else ''} on "
        f"{len(f['updated_entry_ids'])} existing entr{'y' if len(f['updated_entry_ids']) == 1 else 'ies'}"
        + (f" ({types}; {rec['internal']} internal)" if rec["total"] else ""),
        f"{len(f['entities_added'])} registry key{'s' if len(f['entities_added']) != 1 else ''} added",
        f"cves_seen +{len(f['cves_seen']['added'])} new, {f['cves_seen']['last_seen_bumped']} bumped",
    ]
    kev = f.get("kev_window") or {}
    if kev:
        # The header's "not covered" counts every row short of COVERED, so the
        # line names the split (retro 2026-12-10#R3): a MENTION-ONLY row is a
        # different decision from a NOT COVERED one.
        split = [f"{kev[k]} {label}" for k, label in (("not_covered_rows", "unmentioned"),
                 ("mention_only", "mention-only"), ("covered_stale", "stale")) if kev.get(k)]
        left = kev.get("left_open")
        parts.append(f"KEV window {kev.get('additions', 0)} addition(s), {kev.get('not_covered', 0)} not covered"
                     + (" at the fire's start" if left is not None else "")
                     + (f" ({', '.join(split)})" if split else "")
                     + ("" if left is None else
                        f", {len(left)} left open" + (f" ({', '.join(left)})" if left else ""))
                     + (f", {kev['ransomware']} ransomware flag(s) no covered entry mentions"
                        if kev.get("ransomware") else "")
                     + (f", window ending {kev['to']}" if kev.get("to") else ""))
    bl = f.get("backlog_open") or []
    def _short(text: str, n: int = 60) -> str:
        text = re.split(r"\s+\(|,", text)[0].strip()
        return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + "…"
    parts.append(f"{len(bl)} open backlog row{'s' if len(bl) != 1 else ''}"
                 + (" (" + "; ".join(f"{_short(r['item'])} held to {r['held_until'] or 'no expiry'}"
                                     for r in bl) + ")" if bl else ""))
    if f.get("probe"):
        pp = f.get("probe_plan") or {}
        def _state(k: str, v: int) -> str:
            if k == "quiet" and "left_out" in pp:
                return f"quiet {v} ({pp['left_out']} left out of the slices)"
            if k == "new" and "new_items" in pp:
                return f"new {v} ({pp['new_items']} items)"
            return f"{k} {v}"
        parts.append(f"probe of {sum(f['probe'].values())} sources: "
                     + ", ".join(_state(k, v) for k, v in sorted(f["probe"].items())))
    if (cs := f.get("cve_stream")) is not None:
        parts.append(("CVE stream: not read" if cs["unread"] else f"CVE stream: read {cs['read']} records")
                     + f", {cs['leads']} lead{'s' if cs['leads'] != 1 else ''}, {cs['dropped']} dropped")
        if (due := cs.get("due")) is not None:
            n = sum(due.values())
            parts[-1] += f", {n} due finding{'s' if n != 1 else ''}" + (f" ({', '.join(f'{v} {k}' for k, v in due.items())})" if due else "") + (
                f", {cs['due_carried']} more for the next fire" if cs.get("due_carried") else "")
    if f.get("intel_providers"):
        parts.append("intel providers: " + ", ".join(
            f"{p['id']} " + (f"read ({p['calls']} of {p['max_calls']} calls{', over its limit' if p['calls'] > p['max_calls'] else ''})"
                             if p["read"] else f"not read ({p['reason']})") for p in f["intel_providers"]))
    if f.get("resweep_items"):
        parts.append("re-sweep items " + ", ".join(
            f"{k} {v['items']} ({v['borderline']} borderline)" for k, v in f["resweep_items"].items()))
    if f.get("truth_pass_verdicts"):
        tv = f["truth_pass_verdicts"]
        parts.append(f"truth passes {sum(tv.values())} entries ("
                     + ", ".join(f"{k} {v}" for k, v in sorted(tv.items())) + ")")
    if f.get("leads_6a"):
        ld = f["leads_6a"]
        parts.append(f"fixes after a last verifier pass {sum(ld.values())} ("
                     + ", ".join(f"{k} {v}" for k, v in sorted(ld.items())) + ")")
    return f"{FACTS_PREFIX} " + " · ".join(parts) + "."


def budget_tokens(run_id: str) -> dict:
    """{name: subagent_tokens} from an audit's work/<run-id>/budget.tsv."""
    path = WORK / run_id / "budget.tsv"
    out: dict = {}
    if not path.is_file():
        return out
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        cols = ln.split("\t")
        if len(cols) >= 4 and cols[3].strip().isdigit():
            out[cols[2].strip()] = int(cols[3])
    return out


def report_counts(run_id: str, f: dict) -> dict:
    """The audit report's countable statements beyond the facts line:
    the 2026-12-06 audit typed four of them from memory (the page-check WARN
    total, two re-sweep item counts, a main-analysis word count) and its run
    record's sub-agent tokens disagreed with budget.tsv, which cost a post-fix
    verifier pass. Kept out of the facts line because page-checks.txt is not
    committed and a later update moves an entry's word count, so a pasted
    line would drift from disk in a later container."""
    out: dict = {}
    pc = WORK / run_id / "page-checks.txt"
    if pc.is_file():
        text = pc.read_text(encoding="utf-8", errors="replace")
        out["page_checks"] = {k: len(re.findall(rf"^\s*{k}\b", text, re.MULTILINE))
                              for k in ("WARN", "FAIL")}
    tokens = budget_tokens(run_id)
    if tokens:
        out["subagent_tokens"] = tokens
    nov: dict = {}
    for g in sorted((WORK / run_id).glob("findings.G*.yaml")):
        counts: dict = {}
        for i in _yaml_items(g):
            if isinstance(i, dict):
                n = str(i.get("novelty") or "unstated")
                n = "update-of" if n.startswith("update-of") else n
                counts[n] = counts.get(n, 0) + 1
        nov[g.name.split(".")[1]] = counts
    if nov:
        out["resweep_novelty"] = nov
    words: dict = {}
    import word_budget as wb
    for eid in f.get("updated_entry_ids") or []:
        path = ROOT / "entries" / f"{eid}.md"
        if not path.is_file():
            continue
        fm_text, body = cm.split_frontmatter(path.read_text(encoding="utf-8"))
        words[eid] = wb.main_count({**cm.parse_yaml_subset(fm_text), "body": body})
    if words:
        out["main_analysis_words"] = words
    return out


def report_count_lines(rc: dict) -> list[str]:
    lines = []
    if "page_checks" in rc:
        pc = rc["page_checks"]
        lines.append(f"# page-checks.txt: {pc['WARN']} WARN, {pc['FAIL']} FAIL")
    if rc.get("subagent_tokens"):
        t = rc["subagent_tokens"]
        lines.append(f"# sub-agent tokens (budget.tsv, {len(t)} spawns, total {sum(t.values())}): "
                     + ", ".join(f"{k} {v}" for k, v in t.items()))
    if rc.get("resweep_novelty"):
        lines.append("# re-sweep items by novelty: " + "; ".join(
            f"{g} {sum(c.values())} (" + ", ".join(f"{k} {v}" for k, v in sorted(c.items())) + ")"
            for g, c in rc["resweep_novelty"].items()))
    if rc.get("main_analysis_words"):
        lines.append("# main analysis words of the updated entries: " + ", ".join(
            f"{eid.split('/', 1)[-1][:48]} {w}/{lim} words" for eid, (w, lim) in rc["main_analysis_words"].items()))
    return lines


def cmd_facts(args) -> int:
    f = facts(args.run_id)
    rc = report_counts(args.run_id, f) if args.run_id.endswith("-audit") else {}
    (WORK / args.run_id).mkdir(parents=True, exist_ok=True)
    (WORK / args.run_id / "facts.json").write_text(
        json.dumps({**f, **({"report_counts": rc} if rc else {})}, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    print(facts_line(f))
    if f["backlog_open"]:
        print("# open backlog rows (every one leaves this fire published, struck, or held with its condition):")
        for r in f["backlog_open"]:
            print(f"#   {r['surfaced']} {r['by_run']}: {r['item']} — held until {r['held_until']}")
    for ln in report_count_lines(rc):
        print(ln)
    return 0


# ---------------------------------------------------------------------------
# fill / restamp
# ---------------------------------------------------------------------------

def cmd_fill(args) -> int:
    f = facts(args.run_id)
    rec = load_record(args.run_id)
    values = {
        "entries_published": len(f["new_entries"]),
        "entries_updated": len(f["updated_entry_ids"]),
        "updated_entry_ids": f["updated_entry_ids"],
        "entities_added": sorted(set(rec.get("entities_added") or []) | set(f["entities_added"]))
        if args.merge_entities else f["entities_added"],
    }
    if args.run_id.endswith("-audit") and (te := f.get("truth_entries")):
        # Two numbers a tool can sum (run_summary.py --error-rate-since). Until
        # 2026-12-26 they stood only in the prose of each audit report.
        values["truth_entries_read"] = te["read"]
        values["truth_entries_factual_error"] = te["factual_error"]
        odd = sorted(set(f["truth_pass_verdicts"]) - {"clean", "imprecision", "factual-error"})
        if odd:
            print(f"fill: truth pass verdicts outside clean, imprecision and factual-error: {', '.join(odd)}. "
                  "They count as read and not as an error, fix the rows", file=sys.stderr)
    probe = WORK / args.run_id / "probe.json"
    if probe.is_file():
        doc = json.loads(probe.read_text(encoding="utf-8"))
        plan = doc.get("plan") or {}
        values["probe"] = {"probed": doc.get("probed", 0), "quiet": swept_quietly(args.run_id, doc),
                           "new": sum(len(d.get("new") or []) for d in plan.values()),
                           "failed": sorted(sid for sid, p in (doc.get("probes") or {}).items()
                                            if p.get("state") in ("failed", "stale-feed"))}
    set_keys(args.run_id, values, after="deep_dive")
    refreshed = refresh_facts_line(args.run_id)
    print(f"fill: {', '.join(f'{k}={v if not isinstance(v, (list, dict)) else len(v)}' for k, v in values.items())}"
          + ("; the notes' facts line refreshed" if refreshed else ""))
    return 0


def refresh_facts_line(run_id: str) -> bool:
    """Replace the notes' `- Facts (generated):` line with a fresh one.

    A remediation that adds, retypes or drops a record or a registry key left
    the pasted line stale, and the next verifier pass reported it as a false
    statement: 6 of the 19 normal-confidence F4 findings of iterations 2 and
    later from 2026-11-20 to 12-02 were the run record's own notes or lists
    gone stale after a fix. A record without the line gets it as the
    first line under the notes heading `init` writes, so the agent never
    pastes it (the 20:49Z fire spent two of its costliest calls re-printing
    and regex-pasting it). A record without that heading is left alone."""
    path = record_path(run_id)
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    at = next((i for i, ln in enumerate(lines) if ln.strip().startswith(FACTS_PREFIX)), None)
    if at is None:
        head = next((i for i, ln in enumerate(lines) if ln.strip() == NOTES_HEADING), None)
        if head is None:
            return False
        add = ["", facts_line(facts(run_id))]
        if head + 1 < len(lines) and lines[head + 1].strip():
            add.append("")
        lines[head + 1:head + 1] = add
        path.write_text("\n".join(lines), encoding="utf-8")
        return True
    fresh = facts_line(facts(run_id))
    report = _refresh_report_facts(run_id, fresh)
    if lines[at].strip() == fresh:
        return report
    indent = lines[at][:len(lines[at]) - len(lines[at].lstrip())]
    lines[at] = indent + fresh
    path.write_text("\n".join(lines), encoding="utf-8")
    return True


def _refresh_report_facts(run_id: str, fresh: str) -> bool:
    """An audit's report carries the same pasted line (quality-audit.md Phase 5),
    and every fix after the paste left it stale: the 2026-12-13 audit spent
    calls after each verifier pass re-syncing the report's counts. `fill`
    refreshes the report's line with the record's. A report without
    the line is left alone (the audit pastes it into the header once)."""
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T\d{4}Z-audit$", run_id)
    if not m:
        return False
    report = ROOT / "docs" / "audits" / f"{m.group(1)}-quality-audit.md"
    if not report.is_file():
        return False
    lines = report.read_text(encoding="utf-8").split("\n")
    at = next((i for i, ln in enumerate(lines) if ln.strip().startswith(FACTS_PREFIX)), None)
    if at is None or lines[at].strip() == fresh:
        return False
    indent = lines[at][:len(lines[at]) - len(lines[at].lstrip())]
    lines[at] = indent + fresh
    report.write_text("\n".join(lines), encoding="utf-8")
    return True


def banner_version(kind: str) -> str:
    """`v4.44` from the banner of the prompt the fire runs."""
    prompt = ROOT / "prompts" / ("quality-audit.md" if kind == "audit" else "cti-run.md")
    try:
        m = re.search(r"\*\*Prompt version:\*\*\s*(v\d+\.\d+)", prompt.read_text(encoding="utf-8"))
    except OSError:
        m = None
    return m.group(1) if m else "unknown"


def _num(x: float):
    return int(x) if float(x).is_integer() else round(float(x), 1)


NOTES_HEADING = "## Verification & coverage notes"
SKELETON_BODY = f"""
{NOTES_HEADING}

"""


def launcher_model(sub_agent: bool = False) -> tuple[str, str] | None:
    """(name, id) of the model the launcher of a local run configured, None
    where it set none, as in the cloud routine. A sub-agent without a pair of
    its own runs on the main agent's model. A name without an id leaves the id
    unknown: it is never filled from what an agent said about itself."""
    for prefix in (*(["CTIPILOT_SUBAGENT_MODEL"] if sub_agent else []), "CTIPILOT_MODEL"):
        name, mid = (" ".join(os.environ.get(f"{prefix}_{k}", "").split()) for k in ("NAME", "ID"))
        if name or mid:
            return name or mid, mid or "unknown"
    return None


def true_model(typed: tuple[str | None, str | None], sub_agent: bool = False) -> tuple[str, str]:
    """The model for the record: the launcher's where it set one, else what the
    agent typed. A local model asked for its name may say anything, also
    "Claude". A typed id that differs is printed and not recorded: the
    agent's own words stay in its files under work/<run-id>/."""
    known = launcher_model(sub_agent)
    if known is None:
        return typed
    name, mid = (str(x or "").strip() for x in typed)
    said = mid if mid not in ("", "unknown") else name
    if said not in ("", "unknown", *known):
        print(f"model: {known[0]} ({known[1]}), as the launcher configured it. The agent wrote {said[:80]!r}")
    return known


def cmd_init(args) -> int:
    path = record_path(args.run_id)
    if path.exists() and not args.force:
        print(f"init: {path.relative_to(ROOT)} exists (re-run with --force to start over)", file=sys.stderr)
        return 2
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T\d{4}Z-([a-z]+)$", args.run_id)
    if not m:
        print(f"init: {args.run_id!r} is not a run id (YYYY-MM-DDTHHMMZ-kind)", file=sys.stderr)
        return 2
    if _parse_iso(args.started) is None:
        print(f"init: --started {args.started!r} is not UTC ISO 8601 (YYYY-MM-DDTHH:MM:SSZ)", file=sys.stderr)
        return 2
    kind = m.group(2)
    window, gap = args.window_hours, args.gap_hours
    if kind == "intel":
        now = _parse_iso(args.started)
        try:
            own = cadence.window(now, cadence.last_sweep(now, root=ROOT))
        except Exception as exc:  # noqa: BLE001 (the mandatory record never waits for the window)
            own = {"window_hours": 26, "gap_hours": 24, "anchor": "unknown"}
            print(f"init: WARNING the last sweep could not be read ({type(exc).__name__}: {exc}): 26 h window and 24 h "
                  "gap assumed where none is given. Check runs/ and re-run with --force and both hours", file=sys.stderr)
        window = own["window_hours"] if window is None else window
        gap = own["gap_hours"] if gap is None else gap
        if window < own["gap_hours"]:
            print(f"init: WARNING window {window:g} h is shorter than the {own['gap_hours']} h since the last sweep "
                  f"({own['anchor']}): what was published before it is in front of no fire", file=sys.stderr)
    elif window is None or gap is None:
        print(f"init: a {kind} run names its --window-hours and --gap-hours", file=sys.stderr)
        return 2
    model, model_id = true_model((args.model, args.model_id))
    harness = " ".join(os.environ.get("CTIPILOT_HARNESS", "").split())
    fm = {"schema": 1, "run_id": args.run_id, "kind": kind, "date": m.group(1),
          "started": args.started, **({"harness": harness} if harness else {}),
          "model": model, "model_id": model_id,
          "prompt_version": args.prompt_version or banner_version(kind),
          "window_hours": _num(window), "gap_hours": _num(gap),
          "entries_published": 0, "entries_updated": 0, "updated_entry_ids": [],
          "deep_dive": None, "sub_agents": {}, "fetch_failures": [], "bridge_uses": [],
          "sources_changed": [], "entities_added": [], "entries_dropped_by_verification": 0,
          "publish_status": "pending", "publish_checked_at": None, "publish_note": None}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("---\n" + cm.dump_yaml_subset(fm) + "---\n" + SKELETON_BODY, encoding="utf-8")
    stamp = WORK / args.run_id / "main.started_at"
    stamp.parent.mkdir(parents=True, exist_ok=True)
    if not stamp.exists():
        stamp.write_text(args.started + "\n", encoding="utf-8")
    print(f"init: wrote {path.relative_to(ROOT)} ({kind}, {fm['prompt_version']}, window {fm['window_hours']} h, "
          f"gap {fm['gap_hours']} h). The tools fill the counters, probe, sub_agents, clock, verification and "
          "publish keys. You write deep_dive, fetch_failures, sources_changed "
          "(run_record.py keys --file, shape: --shape) and the notes.")
    return 0


# The keys only the fire knows. The 2026-12-04 03:55Z main agent spent
# eight calls at 405-420 K context looking up their shapes in earlier records
# and in sources.json before it wrote them by hand.
HAND_KEYS = ("deep_dive", "entries_dropped_by_verification", "fetch_failures", "bridge_uses",
             "sources_changed")
FAILURE_KEYS = ("id", "url_tried", "fetch_method", "status_code", "error_class",
                "attempted_methods", "mitigation_applied", "covered_anyway")
LIST_KEYS = {"fetch_failures": FAILURE_KEYS, "bridge_uses": ("id", "method", "outcome"),
             "sources_changed": ("id", "change")}
KEYS_SHAPE = """\
# run_record.py keys <run-id> --file <this file>: the record keys only the fire knows.
# A key given replaces the record's value, a key left out keeps it. Lists are whole.
deep_dive: null                      # or the deep-dive entry id
# entries_dropped_by_verification: 1 # only when the verifier loop dropped one
fetch_failures:                      # real, unrecovered failures only, else []
  - id: unregistered                 # a sources.json id, or unregistered
    url_tried: https://example.org/advisory/1
    fetch_method: bridge:extract
    status_code: 403                 # null when nothing answered
    error_class: transport-403
    attempted_methods: [bridge:url, bridge:extract, jina]
    mitigation_applied: the same statement read through another outlet
    covered_anyway: false
sources_changed:                     # every sources.json edit this fire made, else []
  - id: example-source
    change: "candidate added (reliability A, rss): why it is worth reading"
"""


def _source_ids() -> set:
    """Every sources.json id, or an empty set when the file is unreadable (no check then)."""
    try:
        doc = json.loads((ROOT / "sources" / "sources.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    return {s.get("id") for s in doc.get("sources") or [] if isinstance(s, dict)}


def cmd_keys(args) -> int:
    if args.shape:
        print(KEYS_SHAPE, end="")
        return 0
    if not args.file or not args.run_id:
        print("keys: give <run-id> --file F (the shape: run_record.py keys --shape)", file=sys.stderr)
        return 2
    try:
        values = load_yaml(Path(args.file))
    except Exception as exc:  # noqa: BLE001
        print(f"keys: {args.file} does not parse: {exc}", file=sys.stderr)
        return 2
    dups = cm.duplicate_keys(Path(args.file).read_text(encoding="utf-8"))
    if dups:
        # A row missing its "- id:" line folds two rows into one and keeps the
        # second value only (2026-12-06: a censys-advisories note was lost so).
        for line, key in dups:
            print(f"keys: {args.file} line {line} repeats {key!r} inside one mapping "
                  "(a list row missing its '- id:' line?): every parser keeps only the last value",
                  file=sys.stderr)
        return 2
    if not isinstance(values, dict) or not values:
        print(f"keys: {args.file} holds no keys (the shape: run_record.py keys --shape)", file=sys.stderr)
        return 2
    problems = [f"{k!r} is not a key you write (the tools fill every other key)"
                for k in values if k not in HAND_KEYS]
    dd = values.get("deep_dive")
    if "deep_dive" in values and dd is not None and not (ROOT / "entries" / f"{dd}.md").exists():
        problems.append(f"deep_dive {dd!r} names no entry file")
    if "entries_dropped_by_verification" in values and not (
            isinstance(values["entries_dropped_by_verification"], int)
            and values["entries_dropped_by_verification"] >= 0):
        problems.append("entries_dropped_by_verification is a count (0 or more)")
    for key, need in LIST_KEYS.items():
        if key not in values:
            continue
        rows = values[key]
        if rows is None:
            rows = values[key] = []
        if not isinstance(rows, list):
            problems.append(f"{key} is a list ([] when none)")
            continue
        for i, row in enumerate(rows):
            missing = [k for k in need if not isinstance(row, dict) or k not in row]
            if missing:
                problems.append(f"{key}[{i}] lacks {', '.join(missing)}")
            # An unquoted comma inside a flow map ({id: x, change: a, b})
            # splits the value and leaves its tail behind as a junk key.
            extra = [k for k, v in (row.items() if isinstance(row, dict) else ())
                     if k not in need and (v is None or not re.fullmatch(r"[A-Za-z_]+", str(k)))]
            if extra:
                problems.append(f"{key}[{i}] carries {', '.join(repr(k) for k in extra)}, no key of this "
                                "list: a value cut at an unquoted comma? Write block style or quote the value")
    known = _source_ids()
    for i, row in enumerate(values.get("fetch_failures") or []):
        if not isinstance(row, dict):
            continue
        # The digest counts these rows as fetch gaps, so a recovered read or a
        # loose id would send the next fires after a source that works
        # (2026-12-04: a press article read through two other outlets was listed).
        if row.get("covered_anyway") is not False:
            problems.append(f"fetch_failures[{i}] covered_anyway is {row.get('covered_anyway')!r}: a read "
                            "recovered elsewhere is no fetch failure, drop the row (name the workaround in "
                            "the notes)")
        if known and row.get("id") not in known and row.get("id") != "unregistered":
            problems.append(f"fetch_failures[{i}] id {row.get('id')!r} names no sources.json record: "
                            "the record's id, or unregistered for a page no record covers")
    if problems:
        for msg in problems:
            print(f"keys: {msg}", file=sys.stderr)
        print("keys: nothing written (the shape: run_record.py keys --shape)", file=sys.stderr)
        return 2
    set_keys(args.run_id, {k: values[k] for k in HAND_KEYS if k in values})
    summary = ", ".join(f"{k} {len(v)}" if isinstance(v, list) else f"{k} {v}"
                        for k, v in ((k, values[k]) for k in HAND_KEYS if k in values))
    print(f"keys: wrote {summary} to {record_path(args.run_id).relative_to(ROOT)}")
    return 0


def _parse_iso(s) -> datetime | None:
    try:
        return datetime.strptime(str(s).strip().strip("'\""), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def cmd_restamp(args) -> int:
    rec = load_record(args.run_id)
    started = _parse_iso(rec.get("started"))
    stamp = WORK / args.run_id / "main.started_at"
    if started is None and stamp.is_file():
        started = _parse_iso(stamp.read_text(encoding="utf-8"))
    now = _parse_iso(args.now) if args.now else datetime.now(timezone.utc).replace(microsecond=0)
    if started is None or now is None:
        print("restamp: cannot parse started / now", file=sys.stderr)
        return 2
    set_keys(args.run_id, {"completed": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
                           "duration_seconds": int((now - started).total_seconds())})
    print(f"restamp: completed {now:%Y-%m-%dT%H:%M:%SZ}, duration {int((now - started).total_seconds())} s")
    return 0


# ---------------------------------------------------------------------------
# sub-agents
# ---------------------------------------------------------------------------

_HARNESS_MODEL_RE = re.compile(r"model named\s+(.+?)\.\s+The exact model ID is\s+`?([\w.:\[\]-]+?)`?\.?\s*$")


def parse_model_line(line: str | None) -> tuple[str, str]:
    if not line:
        return "unknown", "unknown"
    m = re.search(r"\*\*Model:\*\*\s*(.+?)\s*\(`?([^`)]+?)`?(\s*—[^)]*)?\)", line)
    if m:
        return m.group(1).strip(), (m.group(2) + (m.group(3) or "")).strip()
    # The harness sentence copied whole ("You are powered by the model
    # named X. The exact model ID is Y."), as the 2026-12-03 03:56Z first
    # verifier wrote it, left the run record's model a sentence and its id unknown.
    m = _HARNESS_MODEL_RE.search(line.replace("**Model:**", "").strip())
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return line.replace("**Model:**", "").strip() or "unknown", "unknown"


def model_line(text: str | None) -> str:
    """A sub-agent's `**Model:**` line, the harness sentence rewritten to
    `Name (`id`)`, every other form kept as written."""
    body = str(text or "").replace("**Model:**", "", 1).strip()
    m = _HARNESS_MODEL_RE.search(body)
    return f"**Model:** {m.group(1).strip()} (`{m.group(2).strip()}`)" if m else f"**Model:** {body or 'unknown'}"


def parse_timestamps(line: str | None) -> dict:
    out = {}
    for key in ("started_at", "ended_at", "duration_seconds"):
        m = re.search(rf"{key}=([^\s·]+)", line or "")
        if m and m.group(1) not in ("…", "unknown"):
            out[key] = int(m.group(1)) if key == "duration_seconds" and m.group(1).isdigit() else m.group(1)
    if "duration_seconds" not in out and "started_at" in out and "ended_at" in out:
        a, b = _parse_iso(out["started_at"]), _parse_iso(out["ended_at"])
        if a and b:
            out["duration_seconds"] = int((b - a).total_seconds())
    return out


def _measured_rows(run_id: str, name: str) -> list[dict]:
    """The usage rows of a sub-agent's own transcripts: `name` is the agent
    (S1) or an iteration's prefix (verify.iter2, its shards too)."""
    try:
        import session_usage  # noqa: PLC0415: optional at this point
        doc = session_usage.collect(run_id)
    except Exception:  # noqa: BLE001: telemetry never blocks a record
        return []
    return [a for a in (doc or {}).get("agents") or []
            if a.get("name") == name or str(a.get("name") or "").startswith(name + ".s")]


def measured(run_id: str, name: str) -> tuple:
    """(final context, tool telemetry) from a sub-agent's transcripts, each
    None where none is found. The context stands in for a missing `--tokens`
    (the task notification that carries the total arrives after the
    wait returns, so the 2026-12-03 03:56Z fire ingested its fix-check
    twice), and the counted WebFetch, WebSearch and fetch_source.py calls
    replace the agent's own estimate, shards summed."""
    rows = _measured_rows(run_id, name)
    peaks = [int(a.get("peak") or 0) for a in rows if a.get("peak")]
    teles = [a["telemetry"] for a in rows if isinstance(a.get("telemetry"), dict)]
    tele = {k: sum(int(x.get(k) or 0) for x in teles) for k in teles[0]} if teles else None
    return (sum(peaks) if peaks else None), tele


def parse_telemetry(text: str | None) -> dict:
    return {k: int(v) for k, v in re.findall(r"(\w+)=(\d+)", text or "")}


def _ledger(run_id: str, name: str) -> list[dict]:
    path = WORK / run_id / f"findings.{name}.yaml"
    try:
        doc = load_yaml(path)
    except Exception:  # noqa: BLE001
        return []
    rows = doc.get("source_ledger") if isinstance(doc, dict) else None
    return [r for r in rows or [] if isinstance(r, dict)]


def cmd_subagent(args) -> int:
    model, model_id = true_model(parse_model_line(args.model_line), sub_agent=True)
    ts = parse_timestamps(args.timestamps_line)
    for key, fname in (("started_at", f"{args.name}.started_at"), ("ended_at", f"{args.name}.ended_at")):
        if key not in ts and (WORK / args.run_id / fname).is_file():
            ts[key] = (WORK / args.run_id / fname).read_text(encoding="utf-8").strip()
    if "duration_seconds" not in ts and "started_at" in ts and "ended_at" in ts:
        a, b = _parse_iso(ts["started_at"]), _parse_iso(ts["ended_at"])
        ts["duration_seconds"] = int((b - a).total_seconds()) if a and b else None
    rows = _ledger(args.run_id, args.name)
    slice_path = WORK / args.run_id / f"slice.{args.name}.json"
    slice_ids = ({r["id"] for r in json.loads(slice_path.read_text(encoding="utf-8"))}
                 if slice_path.is_file() else None)
    attempted = [r["id"] for r in rows if r.get("attempted") is True
                 and (slice_ids is None or r.get("id") in slice_ids)]
    used = [r["id"] for r in rows if isinstance(r.get("returned"), int) and r["returned"] > 0]
    block = {"model": model, "model_id": model_id,
             "started_at": ts.get("started_at"), "ended_at": ts.get("ended_at"),
             "duration_seconds": ts.get("duration_seconds"),
             "sources_attempted": attempted, "sources_used": used,
             "items_returned": args.items, "returned": True}
    peak, counted = measured(args.run_id, args.name)
    tele = counted or parse_telemetry(args.telemetry)
    if tele:
        block["telemetry"] = tele
    # an audit logs each spawn's tokens in budget.tsv: the record takes that
    # number, so the two never disagree (2026-12-06 audit, R1)
    tokens = (args.tokens if args.tokens is not None
              else budget_tokens(args.run_id).get(args.name, peak))
    if tokens is not None:
        block["subagent_tokens"] = tokens
    if args.tool_uses is not None:
        block["tool_uses"] = args.tool_uses
    prior = (load_record(args.run_id).get("sub_agents") or {}).get(args.name)
    if isinstance(prior, dict):
        # keep what the record already holds unless this call measured it
        block = {**prior, **{k: v for k, v in block.items() if v not in (None, [], "unknown")}}
    set_subagent(args.run_id, args.name, block)
    print(f"sub_agents.{args.name}: {model} · {len(attempted)} attempted · {len(used)} used"
          + (f" · {tokens} tokens" if tokens is not None else ""))
    return 0


# ---------------------------------------------------------------------------
# verification
# ---------------------------------------------------------------------------

def _shard_files(run_id: str, n: int, suffix: str) -> list[Path]:
    work = WORK / run_id
    shards = sorted(work.glob(f"verification.iter{n}.s*.{suffix}"))
    single = work / f"verification.iter{n}.{suffix}"
    return shards or ([single] if single.is_file() else [])


def _findings(run_id: str, n: int) -> list[dict]:
    out = []
    for path in _shard_files(run_id, n, "findings.yaml"):
        try:
            doc = load_yaml(path)
        except Exception as exc:  # noqa: BLE001
            raise SystemExit(f"verification ingest: {path} does not parse: {exc}")
        items = doc if isinstance(doc, list) else (doc or {}).get("findings") or []
        out += [f for f in items if isinstance(f, dict)]
    return out


def is_low_confidence(f: dict) -> bool:
    if str(f.get("confidence") or "").strip().lower() == "low":
        return True
    return any("(low confidence)" in str(f.get(k) or "").lower()[:40]
               for k in ("item", "summary", "category"))


def is_pre_existing(f: dict) -> bool:
    """Audit fires: a defect in text this fire did not change is reported as
    `(pre-existing)` and goes to the next audit's carry-forward (quality-audit.md
    Phases 5.5-7); it counts toward neither truth nor editorial."""
    return any("(pre-existing)" in str(f.get(k) or "").lower()[:40]
               for k in ("item", "summary", "category"))


def classify(f: dict) -> str:
    """A `(low confidence)` finding is advisory whatever its code — it
    never holds the verdict at NEEDS_FIXES and never drives an iteration. The
    main agent still decides each one against the cited passage. An audit's
    `(pre-existing)` finding is advisory too, except an F4 (a pre-existing
    fact no source supports is fixed in the same fire)."""
    code = str(f.get("code") or "").upper()
    if is_low_confidence(f):
        return "advisory"
    if is_pre_existing(f) and code != "F4":
        return "advisory"
    if code in ADVISORY_CODES:
        return "advisory"
    return "truth" if code in TRUTH_CODES else "editorial"


VERIFIER_CAP = 8
# A finding on the run record's notes is fixed by deleting the clause or
# cutting it to the decision, and never on its own selects rule 3 or 4. A missed
# story (F10) still drives: it changes what the fire publishes.
NOTE_DRIVING_CODES = {"F10"}


def on_run_record(f: dict, run_id: str) -> bool:
    where = str(f.get("entry") or f.get("item") or "").strip().lower()
    return bool(where) and (run_id.lower() in where
                            or where.startswith(("runs/", "run record", "run-record")))


def next_step(run_id: str, n: int, role: str, findings: list[dict],
              prev_verdict: str | None, cap: int = VERIFIER_CAP) -> str:
    """The Phase 5.7 decision rule this pass selects (cti-run.md § Decision
    rules), so the fire applies it rather than re-deriving it from the counts.
    Rules 3 to 5 count the findings on entries: on 2026-12-12 two F4
    findings on run-record notes, with every entry clean, held rule 5 off at
    iteration 3 and the loop ran to the cap."""
    counted = [f for f in findings if classify(f) != "advisory"]
    notes = [f for f in counted if on_run_record(f, run_id)
             and str(f.get("code") or "").upper() not in NOTE_DRIVING_CODES]
    driving = [f for f in counted if not any(f is g for g in notes)]
    fix_notes = (f"; fix the {len(notes)} finding(s) on the run record's notes by deleting the clause "
                 "or cutting it to the decision, never by restating more" if notes else "")
    post = f"remediate, then `claim_ledger.py --iteration {n + 1} --role post-fix`"
    check = f"remediate, then `claim_ledger.py --iteration {n + 1} --role fix-check`"
    if not counted:
        if role == "fix-check":
            return "rule 5: the early exit's fixes read clean, publish (Phase 6)"
        if prev_verdict == "CLEAN":
            return "rule 1: confirmed CLEAN, publish (Phase 6)"
        if n >= cap:
            return 'rule 2 at the cap: publish with `verification render --waived "single CLEAN at iteration cap"`'
        return f"rule 2: unconfirmed CLEAN, next `claim_ledger.py --iteration {n + 1} --role confirmation`"
    if role == "fix-check":
        return ("rule 5: resolve each finding by narrowing or removing its clause, or moving its citation "
                "to the page that states it, never by new prose, then publish with the residuals logged")
    if n >= cap:
        return "rule 6: apply what you can and publish fail-open with the residuals"
    if not driving:
        return (f"rule 5: every counted finding is on the run record's notes, no entry finding{fix_notes}; "
                f"then `claim_ledger.py --iteration {n + 1} --role fix-check`, which prints when no claim "
                "changed and nothing is left to re-read")
    codes = {str(f.get("code") or "").upper() for f in driving}
    if codes & {"F1", "F4"}:
        return (f"rule 3: {', '.join(sorted(codes & {'F1', 'F4'}))} on an entry, {post}{fix_notes}")
    if len(driving) >= 3:
        return f"rule 4: {len(driving)} counted findings on entries, {post}{fix_notes}"
    return f"rule 5: {len(driving)} counted finding(s) on entries, no F1 or F4, {check}{fix_notes}"


def _headers(run_id: str, n: int) -> list[dict]:
    """The verifier's own header lines (`**Model:**`, `**Timestamps:**`) of
    each shard report, taken verbatim — never estimated."""
    out = []
    for path in _shard_files(run_id, n, "md"):
        head = path.read_text(encoding="utf-8").splitlines()[:6]
        model = next((ln for ln in head if ln.startswith("**Model:**")), None)
        stamps = next((ln for ln in head if ln.startswith("**Timestamps:**")), None)
        out.append({"model_line": model, **parse_timestamps(stamps)})
    return out


def _stamps(run_id: str, n: int) -> tuple[str | None, str | None]:
    """Earliest start and latest end over the iteration's shards: the
    verifier's header lines first, the checkpoint files as fallback."""
    work = WORK / run_id
    heads = _headers(run_id, n)
    starts = [h["started_at"] for h in heads if h.get("started_at")]
    ends = [h["ended_at"] for h in heads if h.get("ended_at")]
    if not starts:
        starts = [p.read_text(encoding="utf-8").strip() for p in
                  sorted(work.glob(f"verify.iter{n}.started_at")) + sorted(work.glob(f"verify.iter{n}.s*.started_at"))]
    if not ends:
        ends = [p.read_text(encoding="utf-8").strip() for p in
                sorted(work.glob(f"verify.iter{n}.ended_at")) + sorted(work.glob(f"verify.iter{n}.s*.ended_at"))]
    return (min(starts) if starts else None), (max(ends) if ends else None)


def _claim_ids(paths: list[Path]) -> set[str]:
    ids: set[str] = set()
    for p in paths:
        ids |= set(re.findall(r"""["']?claim_id["']?\s*:\s*["']?([0-9a-f]{10})""",
                              p.read_text(encoding="utf-8")))
    return ids


def _remediations(path: str | Path | None) -> dict:
    """work/<run-id>/remediation.iter<N>.txt, one line per finding:
    `<finding no> | <applied|declined|partial> | <class or -> | <text>`
    (the class column feeds the next pass's class sweep, claim_ledger.py;
    a three-column line without it is accepted)."""
    out = {}
    if not path or not Path(path).is_file():
        return out
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        parts = [p.strip() for p in line.split("|", 3)]
        if len(parts) == 4 and parts[0].isdigit():
            out[int(parts[0])] = (parts[1], parts[3])
        elif len(parts) == 3 and parts[0].isdigit():
            out[int(parts[0])] = (parts[1], parts[2])
    return out


def repeated_notes(rem: dict) -> str | None:
    """A decision log that says nothing: more than a third of a
    pass's remediation notes are one identical sentence. On 2026-12-24 it was
    80 of 84, so neither the confirm-before-reverse rule nor the next pass's
    brief could read what each fix did."""
    notes = Counter(" ".join(text.lower().split()) for _, text in rem.values())
    note, n = notes.most_common(1)[0] if notes else ("", 0)
    if n < 4 or 3 * n <= len(rem):
        return None
    return (f"{n} of {len(rem)} remediation notes are identical ({note[:80]!r}): write what each fix "
            "changed and the passage it rests on, the next pass and the audit read these lines")


def cmd_ingest(args) -> int:
    run_id, n = args.run_id, args.iteration
    findings = _findings(run_id, n)
    rem = _remediations(args.remediation or (WORK / run_id / f"remediation.iter{n}.txt"))
    counts = {"truth": 0, "editorial": 0, "advisory": 0}
    rows = []
    for i, f in enumerate(findings, 1):
        counts[classify(f)] += 1
        label = str(f.get("item") or f.get("summary") or "").strip()
        if is_low_confidence(f) and "(low confidence)" not in label.lower():
            label = "(low confidence) " + label
        row = {"code": f.get("code"), "summary": label}
        if f.get("entry") or f.get("item"):
            row["entry"] = f.get("entry") or f.get("item")
        if i in rem:
            outcome, text = rem[i]
            row["remediation_applied"] = text if outcome.lower() == "applied" \
                else f"{outcome.capitalize()}: {text}"
        rows.append(row)
    scope_files = sorted((WORK / run_id).glob(f"scope.iter{n}.s*.yaml"))
    scope = _claim_ids(scope_files or [p for p in [WORK / run_id / f"scope.iter{n}.yaml",
                                                   WORK / run_id / f"claims.iter{n}.yaml"] if p.is_file()][:1])
    answered = _claim_ids(_shard_files(run_id, n, "claims.yaml"))
    started, ended = _stamps(run_id, n)
    a, b = _parse_iso(started), _parse_iso(ended)
    heads = _headers(run_id, n)
    model, model_id = true_model(parse_model_line(args.model_line or next(
        (h["model_line"] for h in heads if h.get("model_line")), None)), sub_agent=True)
    record = {
        "n": n, "role": args.role, "model": model, "model_id": model_id,
        "subagent_type": "cti-verification",
        "shards": max(1, len(_shard_files(run_id, n, "findings.yaml"))),
        "started_at": started, "ended_at": ended,
        "duration_seconds": int((b - a).total_seconds()) if a and b else None,
        "verdict": "NEEDS_FIXES" if counts["truth"] + counts["editorial"] else "CLEAN",
        **counts,
        "claims_in_scope": len(scope), "claims_checked": len(scope & answered) if scope else len(answered),
        "complete": not (scope - answered) if scope else True,
        "findings": rows,
    }
    peak, counted = measured(run_id, f"verify.iter{n}")
    tokens = args.tokens if args.tokens is not None else peak
    if tokens is not None:
        record["subagent_tokens"] = tokens
    tele = {**parse_telemetry(args.telemetry), **(counted or {})}
    if tele:
        record["telemetry"] = tele
    out = WORK / run_id / f"iter{n}.record.json"
    out.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if msg := repeated_notes(rem):
        print("WARN: " + msg)
    missing = len(scope - answered) if scope else 0
    print(f"iteration {n} ({args.role}): {record['verdict']} truth={counts['truth']} "
          f"editorial={counts['editorial']} advisory={counts['advisory']} · claims "
          f"{record['claims_checked']}/{record['claims_in_scope']}"
          + (f" · {missing} unanswered — the pass is incomplete" if missing else "")
          + f" → {out.relative_to(ROOT)}")
    if missing:
        print("next: the pass is incomplete: touch its brief and spawn a fresh verifier on that same "
              "brief as the same iteration")
        return 1
    prev = WORK / run_id / f"iter{n - 1}.record.json"
    prev_verdict = None
    if n > 1 and prev.is_file():
        try:
            prev_verdict = json.loads(prev.read_text(encoding="utf-8")).get("verdict")
        except ValueError:
            prev_verdict = None
    print("next: " + next_step(run_id, n, args.role, findings, prev_verdict))
    return 0


def cmd_render(args) -> int:
    run_id = args.run_id
    recs = []
    for p in sorted((WORK / run_id).glob("iter*.record.json"),
                    key=lambda p: int(re.search(r"iter(\d+)", p.name).group(1))):
        recs.append(json.loads(p.read_text(encoding="utf-8")))
    if not recs:
        print("render: no work/<run-id>/iter<N>.record.json", file=sys.stderr)
        return 2
    rec = load_record(run_id)
    ver = rec.get("verification") if isinstance(rec.get("verification"), dict) else {}
    keep = {k: v for k, v in ver.items() if k not in ("iterations",)}
    if args.waived is not None:
        keep["confirmation_waived"] = args.waived or None
    keep.setdefault("confirmation_waived", None)
    if getattr(args, "budget_cut", None) is not None:
        # An audit's spent verifier budget (claims) ends its loop (quality-audit.md
        # § Budget, item 4), recorded here instead of typed into the block.
        keep["budget_cut"] = args.budget_cut or None
    iters = []
    for r in recs:
        it = {k: r.get(k) for k in ("n", "role", "model", "model_id", "subagent_type", "shards",
                                     "started_at", "ended_at", "duration_seconds", "verdict",
                                     "truth", "editorial", "advisory", "claims_in_scope",
                                     "claims_checked", "complete", "subagent_tokens")
              if r.get(k) is not None}
        it["findings"] = [{k: v for k, v in f.items() if v is not None} for f in r.get("findings") or []]
        iters.append(it)
    final = recs[-1]
    residual = 0 if final["verdict"] == "CLEAN" else final["truth"] + final["editorial"]
    set_keys(run_id, {"verification_iterations": len(recs), "verification_residual_count": residual})
    set_keys(run_id, {"verification": {**keep, "iterations": iters}})
    print(f"render: {len(recs)} iteration(s), final {final['verdict']}, residual {residual}")
    return 0


# ---------------------------------------------------------------------------
# publish (Phase 7)
# ---------------------------------------------------------------------------

POLL_STEP = 20  # seconds between two looks


def _poll_main(rel: str, deadline: float, interval: int, main: str = "main") -> bool:
    import time  # noqa: PLC0415
    import gitconf  # noqa: PLC0415
    from publish_run import NET_MAX, net  # noqa: PLC0415
    g = gitconf.resolve(ROOT)  # the remote a push goes to holds what is published
    while True:
        net(ROOT, "fetch", "--quiet", *g.fetch_args(main, push=True), limit=min(NET_MAX, max(5, deadline - time.time())))
        if subprocess.run(["git", "cat-file", "-e", f"{g.name(main, push=True)}:{rel}"], cwd=ROOT,
                          capture_output=True).returncode == 0:
            return True
        if time.time() + interval > deadline:
            return False
        time.sleep(interval)


def _poll_site(site: str, run_id: str, deadline: float, interval: int) -> bool:
    import time  # noqa: PLC0415
    url = site.rstrip("/") + "/data/briefbook.json"
    while True:
        p = subprocess.run(["curl", "-fsS", "--max-time", "15", url], capture_output=True, text=True)
        if p.returncode == 0 and run_id in p.stdout:
            return True
        if time.time() + interval > deadline:
            return False
        time.sleep(interval)


def cmd_publish(args) -> int:
    """Phase 7: poll main for the run record, then the site for the run id,
    and amend publish_status / publish_checked_at / publish_note in place.
    The commit and push of the amendment stay in the prompt's shell block."""
    import time  # noqa: PLC0415
    run_id = args.run_id
    rel = str(record_path(run_id).relative_to(ROOT))
    status, note = args.status, args.note
    if status is None:
        deadline = time.time() + args.deadline_seconds
        sys.path.insert(0, str(ROOT / "tools"))
        import compose_prompts  # noqa: PLC0415
        import gitconf  # noqa: PLC0415
        dep = compose_prompts.deployment()
        g = gitconf.resolve(ROOT, dep)
        site, main, confirm = dep["site_url"], g.main_branch, dep["confirm"]
        there, later = g.name(push=True), g.publish == "merge"
        if confirm == "none":
            status, note = "ok", "branch pushed, nothing polled (deployment.confirm: none)"
        elif not _poll_main(rel, time.time() + POLL_STEP if later else deadline, POLL_STEP, main):
            if later:
                # Nobody merges while the session runs, so a poll would only wait out its
                # deadline. One look, nothing written: the record says `pending` since `init`.
                print(f"publish: pending (run record not on {there}: the launcher merges this branch after the session "
                      "and records the status then, deployment.publish: merge). Nothing was polled or written")
                return 0
            status, note = "pending", f"run record not on {there} at the poll deadline"
        elif confirm == "main":
            status, note = "ok", f"run record on {there}, no site poll (deployment.confirm: main)"
        elif _poll_site(site, run_id, deadline, POLL_STEP):
            status, note = "ok", f"run record on {there} and run id in the live briefbook.json"
        else:
            status, note = "main-only", f"run record on {there}; site rebuild not confirmed by the deadline"
        if status != "ok" and args.provisional:
            # The merge queue alone took 8 minutes on 2026-12-02, so a
            # first poll that misses is not yet a verdict. Nothing is written.
            print(f"publish: not yet {status} ({note}): call again once, the next call is final")
            return 3
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    set_keys(run_id, {"publish_status": status, "publish_checked_at": now, "publish_note": note})
    print(f"publish: {status} ({note})")
    return 0


PIPELINE = "pipeline"   # stands for a message about a broken pipeline, which has no entry


def cmd_notify(args) -> int:
    """Phase 7: one row per notification in `publish_notifications`. The policy
    (docs/adr/0014) says when to send, and until 2026-12-26 nothing said whether
    a fire did. `owed` is what `publish_run.py live` found to send. It never
    replaces a row, so a repeated poll cannot hide an outcome. An outcome
    replaces the row of its entry. Two messages about the pipeline are two
    events, so each keeps its own row."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    told = [(eid, {"outcome": "sent"}) for eid in args.sent]
    told += [(eid, {"outcome": how, "reason": " ".join(why.split())[:300]})
             for how in ("withheld", "failed") for eid, why in getattr(args, how)]
    names = [eid for eid, _ in told]
    problems = [f"{eid!r} is given twice" for eid in sorted({n for n in names if n != PIPELINE and names.count(n) > 1})]
    problems += [f"{eid!r} is no entry id and not `{PIPELINE}`" for eid in sorted({*names, *args.owed})
                 if eid != PIPELINE and not (re.fullmatch(r"\d{4}-\d{2}-\d{2}/[a-z0-9-]+", eid)
                                             and (ROOT / "entries" / f"{eid}.md").is_file())]
    problems += [f"{eid}: {row['outcome']} needs a reason" for eid, row in told if row.get("reason") == ""]
    if not told and not args.owed:
        problems.append("give at least one --sent ID, --withheld ID REASON or --failed ID REASON")
    if problems:
        print("\n".join(f"notify: {p}" for p in problems) + "\nnotify: nothing written", file=sys.stderr)
        return 2
    rows = [r for r in load_record(args.run_id).get("publish_notifications") or [] if isinstance(r, dict)]
    for eid, row in [(eid, {"outcome": "owed"}) for eid in args.owed] + told:
        old = next((i for i, r in enumerate(rows) if r.get("about") == eid
                    and (eid != PIPELINE or r.get("outcome") == "owed")), len(rows))
        if row["outcome"] != "owed" or old == len(rows):
            rows[old:old + 1] = [{"about": eid, **row, "at": now}]
    set_keys(args.run_id, {"publish_notifications": rows}, after="publish_note")
    print("notify: " + ", ".join(f"{r.get('about')} {r.get('outcome')}" for r in rows))
    return 0


# ---------------------------------------------------------------------------

def notification_options(p: argparse.ArgumentParser) -> None:
    """The outcome options, shared with `publish_run.py notified`."""
    p.add_argument("--sent", action="append", default=[], metavar="ID",
                   help=f"the entry id, or `{PIPELINE}` for a broken-pipeline message (each one gets its row), repeatable")
    for how in ("withheld", "failed"):
        p.add_argument(f"--{how}", action="append", nargs=2, default=[], metavar=("ID", "REASON"),
                       help="the same with the reason, repeatable")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init", help="write the run-record skeleton (Phase 1)")
    p.add_argument("run_id")
    p.add_argument("--started", required=True, help="UTC ISO 8601 Z, the fire's verified start")
    p.add_argument("--window-hours", type=float, help="default for an intel run: from the last sweep on record")
    p.add_argument("--gap-hours", type=float, help="default for an intel run: from the last sweep on record")
    typed = launcher_model() is None  # a local run needs neither: the launcher named the model
    p.add_argument("--model", required=typed, help="the friendly name your system prompt states, e.g. 'Sonnet 5.5'")
    p.add_argument("--model-id", required=typed, help="the exact model id your system prompt states")
    p.add_argument("--prompt-version", help="default: the prompt banner")
    p.add_argument("--force", action="store_true")
    p = sub.add_parser("facts")
    p.add_argument("run_id")
    p = sub.add_parser("fill")
    p.add_argument("run_id")
    p.add_argument("--merge-entities", action="store_true",
                   help="keep entities_added keys already on the record (registry keys the gate "
                        "cannot see as new, e.g. a product upserted by an earlier step)")
    p = sub.add_parser("keys", help="write the keys only the fire knows from a YAML file")
    p.add_argument("run_id", nargs="?")
    p.add_argument("--file", help="YAML with any of: " + ", ".join(HAND_KEYS))
    p.add_argument("--shape", action="store_true", help="print the file's shape and exit")
    p = sub.add_parser("restamp")
    p.add_argument("run_id")
    p.add_argument("--now", help="UTC ISO 8601 Z (default: the container clock)")
    p = sub.add_parser("subagent")
    p.add_argument("run_id")
    p.add_argument("name")
    p.add_argument("--model-line")
    p.add_argument("--timestamps-line")
    p.add_argument("--telemetry")
    p.add_argument("--tokens", type=int)
    p.add_argument("--tool-uses", type=int)
    p.add_argument("--items", type=int, default=0)
    p = sub.add_parser("publish")
    p.add_argument("run_id")
    p.add_argument("--status", choices=["ok", "main-only", "pending"],
                   help="amend without polling (default: poll main, then the site)")
    p.add_argument("--note")
    p.add_argument("--deadline-seconds", type=int, default=600)
    p.add_argument("--provisional", action="store_true",
                   help="a first poll: exit 3 and write nothing unless the status is ok")
    p = sub.add_parser("notify", help="record what became of each notification (Phase 7)")
    p.add_argument("run_id")
    notification_options(p)
    p.add_argument("--owed", action="append", default=[], metavar="ID",
                   help="a finding `publish_run.py live` printed a text for")
    v = sub.add_parser("verification")
    vs = v.add_subparsers(dest="vcmd", required=True)
    p = vs.add_parser("ingest")
    p.add_argument("run_id")
    p.add_argument("iteration", type=int)
    p.add_argument("--role", required=True, choices=["first", "post-fix", "confirmation", "fix-check", "rescope"])
    p.add_argument("--model-line")
    p.add_argument("--tokens", type=int)
    p.add_argument("--telemetry")
    p.add_argument("--remediation", help="default work/<run-id>/remediation.iter<N>.txt: "
                   "`<finding no> | applied|declined|partial | <class or -> | <text>` lines")
    p = vs.add_parser("render")
    p.add_argument("run_id")
    p.add_argument("--waived", help="set verification.confirmation_waived (empty string clears)")
    p.add_argument("--budget-cut", dest="budget_cut",
                   help="set verification.budget_cut: an audit's spent verifier claim budget ended the loop "
                        "(empty string clears)")
    args = ap.parse_args(argv)
    # 2026-12-18 retro R3: an unset shell variable passed an empty run id, and
    # `verification ingest` printed a 0/0 iteration line and wrote
    # work/iter3.record.json outside any run folder. No subcommand reads or
    # writes for a run id that is empty or names no run.
    rid = getattr(args, "run_id", None)
    if rid is not None or args.cmd != "keys":
        rid = (rid or "").strip()
        if not rid or "/" in rid or rid.startswith("."):
            print(f"{args.cmd}: {rid!r} is not a run id (an unset variable?)", file=sys.stderr)
            return 2
        if args.cmd != "init" and not (WORK / rid).is_dir() and not record_path(rid).is_file():
            print(f"{args.cmd}: no run {rid!r} (neither work/{rid}/ nor its run record exists)",
                  file=sys.stderr)
            return 2
    if args.cmd == "verification":
        return cmd_ingest(args) if args.vcmd == "ingest" else cmd_render(args)
    return {"init": cmd_init, "facts": cmd_facts, "fill": cmd_fill, "restamp": cmd_restamp,
            "subagent": cmd_subagent, "publish": cmd_publish, "keys": cmd_keys, "notify": cmd_notify}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())

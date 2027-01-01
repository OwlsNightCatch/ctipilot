#!/usr/bin/env python3
"""Run retrospectives: one committed feedback record per fire, read by the audit.

    python3 tools/retro.py template <run-id>              # write retros/<date>/<run-id>.md (facts generated)
    python3 tools/retro.py refresh <run-id>               # regenerate the facts block in place
    python3 tools/retro.py check [<run-id>…] [--all]      # shape, sections, suggestions, facts drift
    python3 tools/retro.py digest [--since YYYY-MM-DD] [--status open|deferred|all] [--prompt]
    python3 tools/retro.py dispose <run-id> <R-id>… --status adopted|rejected|deferred|duplicate --by <id> --note "…" [--ref X]
    python3 tools/retro.py usage <run-id> --file <report.txt>   # attach the operator's usage report

Every intel fire and every audit ends with a retrospective (`cti-run.md`
Phase 6 step 0): the agent that ran the fire says what went well,
what broke, what it would have liked to know, what it is unsure about, what
cost the most and what took long, and turns each improvement it can support
with evidence into a structured suggestion. Research and verifier sub-agents
add a short `retro:` block to their output and `template` folds those in.

The facts block is generated from the run record and the run's work
directory (durations, per-agent tokens, gate runs, probe counts), so the
numbers a retro argues from are never typed. The prose and the suggestions
are the agent's own.

A retro is never disposed of in place. The quality audit (and any operator
session) decides each suggestion with `dispose`, which appends to
`retros/dispositions/<by>.yaml`, a file per deciding run, so two writers
never touch one file. The latest decision per suggestion wins. `digest`
lists what is still open across retros, groups recurring targets and, with
`--prompt`, prints a ready brief for an improvement agent.

Stdlib only (PyYAML is used when installed, for sub-agent files only).
Exit 0 ok, 1 check errors, 2 usage error.
"""
from __future__ import annotations

import argparse
import json
import re
import signal
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "tools"))
import content_model as cm  # noqa: E402
from run_record import load_yaml as _load_yaml  # noqa: E402

RUN_ID_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})T\d{4}Z-[a-z0-9-]+$")
SUGGESTION_ID_RE = re.compile(r"^R\d{1,3}$")
BY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,80}$")

AREAS = ("research", "sources", "triage", "composition", "verification", "gate", "state",
         "publish", "tooling", "prompt", "cost", "content", "other")
EFFECTS = ("tokens", "time", "quality", "recall", "reliability")
CONFIDENCE = ("high", "medium", "low")
STATUSES = ("adopted", "rejected", "deferred", "duplicate")
SUGGESTION_KEYS = ("id", "area", "target", "problem", "evidence", "proposal", "effect", "confidence")
SUGGESTION_OPTIONAL = ("from",)

# The operator's standing questions, in order. Each is a required `##` section.
SECTIONS = (
    "What went well",
    "What needs improvement",
    "What I would have liked to know from the start",
    "What would make the setup better",
    "What I am unsure about",
    "What cost the most tokens and resources",
    "What took long",
    "How to run it cheaper at the same or better quality",
)
SUBAGENT_SECTION = "Sub-agent notes (generated)"
PLACEHOLDER = "TODO"


def _now(precise: bool = False) -> str:
    # Decisions carry microseconds: two made in one second must still order.
    fmt = "%Y-%m-%dT%H:%M:%S.%fZ" if precise else "%Y-%m-%dT%H:%M:%SZ"
    return datetime.now(timezone.utc).strftime(fmt)


def _date_of(run_id: str) -> str:
    m = RUN_ID_RE.match(run_id)
    if not m:
        raise SystemExit(f"retro: {run_id!r} is not a run id (YYYY-MM-DDTHHMMZ-kind)")
    return m.group(1)


def retro_path(run_id: str, root: Path | None = None) -> Path:
    return (root or ROOT) / "retros" / _date_of(run_id) / f"{run_id}.md"


# ---------------------------------------------------------------------------
# facts
# ---------------------------------------------------------------------------


def _run_record(run_id: str, root: Path) -> dict | None:
    path = root / "runs" / _date_of(run_id) / f"{run_id}.md"
    return cm.load_run_record(path, root=root) if path.is_file() else None


def _minutes(seconds) -> float | None:
    try:
        return round(float(seconds) / 60, 1)
    except (TypeError, ValueError):
        return None


def facts(run_id: str, root: Path | None = None) -> dict:
    """Numbers a retro argues from, read from the run record and work dir."""
    root = root or ROOT
    run = _run_record(run_id, root) or {}
    work = root / "work" / run_id
    out: dict = {}
    for key in ("window_hours", "gap_hours", "entries_published",
                "entries_updated", "verification_iterations", "verification_residual_count"):
        if run.get(key) is not None:
            out[key] = run[key]
    if run.get("duration_seconds") is not None:
        out["duration_minutes"] = _minutes(run["duration_seconds"])
    agents = []
    sub = run.get("sub_agents") or {}
    rows = sub.items() if isinstance(sub, dict) else [(s.get("name") or s.get("id"), s)
                                                       for s in sub if isinstance(s, dict)]
    for name, s in rows:
        if not isinstance(s, dict):
            continue
        tele = s.get("telemetry") or {}
        row = {"name": str(name), "minutes": _minutes(s.get("duration_seconds")),
               "tokens": s.get("subagent_tokens"), "tool_uses": s.get("tool_uses"),
               "items": s.get("items_returned"), "web_searches": tele.get("websearch_calls")}
        agents.append({k: v for k, v in row.items() if v is not None})
    for it in ((run.get("verification") or {}).get("iterations") or []):
        if not isinstance(it, dict):
            continue
        row = {"name": f"verify.iter{it.get('n')}", "role": it.get("role"),
               "minutes": _minutes(it.get("duration_seconds")), "tokens": it.get("subagent_tokens"),
               "verdict": it.get("verdict"), "claims": it.get("claims_in_scope"),
               "shards": it.get("shards")}
        agents.append({k: v for k, v in row.items() if v is not None})
    if agents:
        out["agents"] = agents
        toks = [a["tokens"] for a in agents if isinstance(a.get("tokens"), int)]
        if toks:
            out["subagent_tokens_total"] = sum(toks)
    gate_log = work / "gate.log"
    if gate_log.is_file():
        out["gate_runs"] = sum(1 for ln in gate_log.read_text(encoding="utf-8", errors="replace").splitlines()
                               if ln.startswith("=== check_run.py"))
    probe = run.get("probe")
    if isinstance(probe, dict):
        out["probe"] = {k: (len(v) if isinstance(v, list) else v)
                        for k, v in probe.items() if k in ("probed", "new", "quiet", "failed")}
    leads = work / "revisions.json"  # the revision watch (tools/revision_watch.py)
    if leads.is_file():
        try:
            doc = json.loads(leads.read_text(encoding="utf-8"))
            out["revision_watch"] = {"pages": doc.get("pages", 0),
                                     "changed": len(doc.get("changed") or []),
                                     "seeded": len(doc.get("seeded") or []),
                                     "unreadable": len(doc.get("unreadable") or [])}
        except ValueError:
            pass
    usage = work / "usage.json"  # measured token use (tools/session_usage.py, written by close)
    if usage.is_file():
        try:
            if str(Path(__file__).resolve().parent) not in sys.path:
                sys.path.insert(0, str(Path(__file__).resolve().parent))
            import session_usage  # noqa: PLC0415
            out["usage"] = session_usage.facts_view(json.loads(usage.read_text(encoding="utf-8")))
        except (ValueError, KeyError, TypeError):
            pass
    return out


def subagent_notes(run_id: str, root: Path | None = None) -> list[str]:
    """`retro:` blocks of findings/truth files and `## Retro` sections of verifier reports."""
    work = (root or ROOT) / "work" / run_id
    notes: list[str] = []
    if not work.is_dir():
        return notes
    for path in sorted(list(work.glob("findings.*.yaml")) + list(work.glob("truth-*.yaml"))):
        try:
            doc = _load_yaml(path)
        except Exception:  # noqa: BLE001 — a broken sub-agent file is the gate's business
            continue
        block = doc.get("retro") if isinstance(doc, dict) else None
        if not block:
            continue
        name = path.stem.replace("findings.", "")
        if isinstance(block, dict):
            parts = [f"{k}: {' '.join(str(v).split())}" for k, v in block.items() if v]
        elif isinstance(block, list):
            parts = [" ".join(str(v).split()) for v in block if v]
        else:
            parts = [" ".join(str(block).split())]
        notes.append(f"- **{name}**: " + " · ".join(parts))
    for path in sorted(work.glob("verification.*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"^## Retro\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if m and m.group(1).strip():
            name = path.stem.replace("verification.", "verify.")
            notes.append(f"- **{name}**: " + " ".join(m.group(1).split()))
    return notes


# ---------------------------------------------------------------------------
# document
# ---------------------------------------------------------------------------


def _body_sections(body: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for m in re.finditer(r"^## (.+?)\s*\n(.*?)(?=^## |\Z)", body, re.M | re.S):
        out[m.group(1).strip()] = m.group(2).strip()
    return out


def render(run_id: str, fm: dict, sections: dict[str, str], notes: list[str]) -> str:
    body = [f"# Retrospective: {run_id}", ""]
    for title in SECTIONS:
        body += [f"## {title}", "", sections.get(title) or PLACEHOLDER, ""]
    if notes:
        body += [f"## {SUBAGENT_SECTION}", "", *notes, ""]
    return cm.compose_frontmatter_doc(fm, "\n".join(body))


def load(path: Path) -> tuple[dict, str]:
    fm_text, body = cm.split_frontmatter(path.read_text(encoding="utf-8"))
    fm = cm.parse_yaml_subset(fm_text)
    if not isinstance(fm, dict):
        raise ValueError("frontmatter is not a mapping")
    return fm, body


def _splice(path: Path, block: dict, under: str | None = None) -> None:
    """Write one generated frontmatter block into a retro and leave every other
    line as the agent wrote it (a dump of the whole frontmatter reflows the
    suggestions). A top-level block of the same name is replaced. With `under`,
    the block goes to the end of that top-level mapping."""
    lines = path.read_text(encoding="utf-8").split("\n")
    end = lines.index("---", 1)

    def span(key: str) -> tuple[int, int] | None:
        start = next((i for i in range(1, end) if lines[i].startswith(f"{key}:")), None)
        if start is None:
            return None
        stop = start + 1
        while stop < end and (not lines[stop] or lines[stop][0] in " -"):
            stop += 1
        return start, stop

    if under:
        at = span(under)
        if at is None:
            raise ValueError(f"no `{under}:` block in {path.name}")
        new = cm.dump_yaml_subset({under: block}).strip("\n").split("\n")[1:]
        lines[at[1]:at[1]] = new
    else:
        new = cm.dump_yaml_subset(block).strip("\n").split("\n")
        start, stop = span(next(iter(block))) or (end, end)
        lines[start:stop] = new
    path.write_text("\n".join(lines), encoding="utf-8")


def add_measured_usage(path: Path, run_id: str) -> bool:
    """Add `facts.usage` to a retro written before `close` measured the fire.
    The 2026-12-26 fire wrote its template nine seconds too early, so its cost
    stayed in work/ and the digest had no line for it. Answers and every other
    fact stay as they are."""
    fm, _ = load(path)
    have = fm.get("facts")
    if not isinstance(have, dict) or have.get("usage"):
        return False
    usage = facts(run_id).get("usage")
    if not usage:
        return False
    _splice(path, {"usage": usage}, under="facts")
    return True


def cmd_template(args) -> int:
    path = retro_path(args.run_id)
    if path.exists() and not args.force:
        if add_measured_usage(path, args.run_id):
            print(f"retro: {path.relative_to(ROOT)} was written before the usage was measured: "
                  "facts.usage added, the rest untouched", file=sys.stderr)
        print(f"retro: {path.relative_to(ROOT)} exists (use `refresh` for the facts, --force to start over)",
              file=sys.stderr)
        return 2
    run = _run_record(args.run_id, ROOT)
    if run is None:
        print(f"retro: no run record for {args.run_id}: write the retro after Phase 6 step 0", file=sys.stderr)
        return 2
    fm = {"retro_of": args.run_id, "run_kind": run.get("kind"),
          "prompt_version": run.get("prompt_version"), "written_at": _now(),
          "facts": facts(args.run_id), "suggestions": []}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(args.run_id, fm, {}, subagent_notes(args.run_id)), encoding="utf-8")
    print(f"retro: wrote {path.relative_to(ROOT)}. Replace every {PLACEHOLDER} with your answer "
          f"(\"None.\" is an answer), add suggestions[], then `retro.py check {args.run_id}`.")
    return 0


def cmd_refresh(args) -> int:
    path = retro_path(args.run_id)
    if not path.is_file():
        print(f"retro: {path.relative_to(ROOT)} missing (run `template` first)", file=sys.stderr)
        return 2
    fm, body = load(path)
    fm["facts"] = facts(args.run_id)
    path.write_text(cm.compose_frontmatter_doc(fm, body), encoding="utf-8")
    print(f"retro: facts refreshed in {path.relative_to(ROOT)}")
    return 0


# ---------------------------------------------------------------------------
# check
# ---------------------------------------------------------------------------


def check_file(path: Path, root: Path | None = None) -> tuple[list[str], list[str]]:
    """(errors, drift). Errors are shape defects, drift is a facts block that
    no longer matches the run record (the gate WARNs it)."""
    root = root or ROOT
    errors: list[str] = []
    try:
        fm, body = load(path)
    except Exception as exc:  # noqa: BLE001
        return [f"unparseable: {exc}"], []
    run_id = str(fm.get("retro_of") or "")
    if run_id != path.stem:
        errors.append(f"retro_of {run_id!r} does not match the file name {path.stem!r}")
    for key in ("run_kind", "prompt_version", "written_at", "facts"):
        if fm.get(key) in (None, ""):
            errors.append(f"frontmatter misses `{key}`")
    sections = _body_sections(body)
    for title in SECTIONS:
        text = sections.get(title)
        if text is None:
            errors.append(f"section `## {title}` missing")
        elif not text or text == PLACEHOLDER or re.search(rf"\b{PLACEHOLDER}\b", text):
            errors.append(f"section `## {title}` is unanswered ({PLACEHOLDER} left)")
    if re.search(r"(?m)^suggestions:|^\s*- id: R\d+\s*$", body):
        # The 2026-12-04 03:55Z retro appended its five suggestions
        # below the body and left `suggestions: []` in the frontmatter, so
        # digest and dispose saw none and the check passed it
        errors.append("suggestions written in the body: put them in the frontmatter's `suggestions:` "
                      "list (replace `suggestions: []`), the only place digest and dispose read")
    sugg = fm.get("suggestions")
    if sugg is None:
        errors.append("frontmatter misses `suggestions` (an empty list is an answer)")
        sugg = []
    if not isinstance(sugg, list):
        errors.append("`suggestions` is not a list")
        sugg = []
    seen: set[str] = set()
    for i, s in enumerate(sugg):
        where = f"suggestions[{i}]"
        if not isinstance(s, dict):
            errors.append(f"{where} is not a mapping")
            continue
        sid = str(s.get("id") or "")
        where = f"suggestion {sid or i}"
        if not SUGGESTION_ID_RE.match(sid):
            errors.append(f"{where}: id must be R<n>")
        elif sid in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(sid)
        for key in SUGGESTION_KEYS[1:]:
            if not str(s.get(key) or "").strip():
                errors.append(f"{where}: `{key}` empty")
        unknown = set(s) - set(SUGGESTION_KEYS) - set(SUGGESTION_OPTIONAL)
        if unknown:
            errors.append(f"{where}: unknown key(s) {', '.join(sorted(unknown))}")
        if s.get("area") and s["area"] not in AREAS:
            errors.append(f"{where}: area {s['area']!r} not in {', '.join(AREAS)}")
        eff = s.get("effect")
        effs = eff if isinstance(eff, list) else [x.strip() for x in str(eff or "").split(",") if x.strip()]
        bad = [e for e in effs if e not in EFFECTS]
        if bad:
            errors.append(f"{where}: effect {', '.join(bad)} not in {', '.join(EFFECTS)}")
        if s.get("confidence") and s["confidence"] not in CONFIDENCE:
            errors.append(f"{where}: confidence {s['confidence']!r} not in {', '.join(CONFIDENCE)}")
    drift: list[str] = []
    if RUN_ID_RE.match(run_id) and (root / "runs" / _date_of(run_id) / f"{run_id}.md").is_file():
        fresh = facts(run_id, root)
        have = fm.get("facts") or {}
        # gate_runs counts gate invocations, and the gate that checks the
        # facts adds one itself, so it never matches after the final gate
        # (every published fire re-checked later warned on it, 2026-12-02).
        moved = sorted(k for k in set(fresh) | set(have)
                       if k not in SELF_COUNTING and fresh.get(k) != have.get(k))
        if fresh.get("usage") and not have.get("usage"):
            moved.append("usage")  # a later measurement is no drift, a missing one is
        if moved:
            drift.append(f"facts differ from disk on {', '.join(moved)}: `python3 tools/retro.py refresh {run_id}`")
    return errors, drift


SELF_COUNTING = {"gate_runs", "usage"}  # usage is the snapshot close took, the fire goes on after it


def all_retros(root: Path | None = None, since: str | None = None) -> list[Path]:
    base = (root or ROOT) / "retros"
    if not base.is_dir():
        return []
    out = []
    for day in sorted(p for p in base.iterdir() if p.is_dir() and re.match(r"^\d{4}-\d{2}-\d{2}$", p.name)):
        if since and day.name < since:
            continue
        out += sorted(day.glob("*.md"))
    return out


def cmd_check(args) -> int:
    paths = all_retros() if args.all or not args.run_ids else [retro_path(r) for r in args.run_ids]
    n_err = 0
    for path in paths:
        rel = path.relative_to(ROOT)
        if not path.is_file():
            print(f"FAIL {rel}: missing")
            n_err += 1
            continue
        errors, drift = check_file(path)
        for e in errors:
            print(f"FAIL {rel}: {e}")
        for d in drift:
            print(f"WARN {rel}: {d}")
        if not errors and not drift:
            print(f"ok   {rel}")
        n_err += len(errors)
    return 1 if n_err else 0


# ---------------------------------------------------------------------------
# dispositions and digest
# ---------------------------------------------------------------------------


def dispositions(root: Path | None = None) -> dict[tuple[str, str], dict]:
    """Latest decision per (retro run id, suggestion id), across every file."""
    base = (root or ROOT) / "retros" / "dispositions"
    latest: dict[tuple[str, str], dict] = {}
    if not base.is_dir():
        return latest
    for path in sorted(base.glob("*.yaml")):
        doc = _load_yaml(path) or {}
        for d in (doc.get("dispositions") or []) if isinstance(doc, dict) else []:
            if not isinstance(d, dict):
                continue
            key = (str(d.get("retro")), str(d.get("id")))
            if key not in latest or str(d.get("at") or "") >= str(latest[key].get("at") or ""):
                latest[key] = d
    return latest


def suggestions(root: Path | None = None, since: str | None = None) -> list[dict]:
    """Every suggestion with its retro id, date and current decision."""
    decided = dispositions(root)
    out = []
    for path in all_retros(root, since):
        try:
            fm, _ = load(path)
        except Exception:  # noqa: BLE001
            continue
        for s in fm.get("suggestions") or []:
            if isinstance(s, dict) and s.get("id"):
                row = dict(s)
                row["retro"] = path.stem
                row["date"] = path.parent.name
                row["decision"] = decided.get((path.stem, str(s["id"])))
                out.append(row)
    return out


def open_since(rows: list[dict], older_than_days: int, today: datetime | None = None) -> list[dict]:
    """Undecided suggestions whose retro is older than the given age."""
    today = today or datetime.now(timezone.utc)
    cutoff = (today - timedelta(days=older_than_days)).strftime("%Y-%m-%d")
    return [r for r in rows if r["decision"] is None and r["date"] < cutoff]


DEFERRED_MAX_DAYS = 14


def deferral(d: dict, today: datetime | None = None) -> str:
    """How long ago a suggestion was deferred, and whether a decision is due.
    18 of the 25 deferrals open on 2026-12-25 had outlived a whole audit
    window, and six were already settled by a release."""
    try:
        at = datetime.fromisoformat(str(d.get("at"))[:10]).replace(tzinfo=timezone.utc)
    except ValueError:
        return "deferred, date unknown: DECISION DUE"
    age = ((today or datetime.now(timezone.utc)) - at).days
    return f"deferred {age} day(s) ago" + (": DECISION DUE" if age > DEFERRED_MAX_DAYS else "")


def _line(r: dict) -> str:
    eff = r.get("effect")
    eff = ", ".join(eff) if isinstance(eff, list) else eff
    src = f" from {r['from']}" if r.get("from") else ""
    return (f"- [{r['retro']}#{r['id']}] {r.get('area')} · {r.get('target')} ({eff}, "
            f"{r.get('confidence')} confidence{src})\n"
            f"  problem: {' '.join(str(r.get('problem')).split())}\n"
            f"  evidence: {' '.join(str(r.get('evidence')).split())}\n"
            f"  proposal: {' '.join(str(r.get('proposal')).split())}")


def _unsure(since: str | None) -> list[str]:
    out = []
    for path in all_retros(since=since):
        try:
            _, body = load(path)
        except Exception:  # noqa: BLE001
            continue
        text = _body_sections(body).get("What I am unsure about") or ""
        if text and text.strip().rstrip(".").lower() != "none":
            out.append(f"### {path.stem}\n\n{text.strip()}")
    return out


PROMPT_HEAD = """You are working in the ctipilot repo, an autonomous CTI pipeline. Read CLAUDE.md first.
Work on a feature branch (claude/<adjective>-<name>-<id> unless the deployment names another prefix) and never push to the main branch. Any edit to
prompts/ or .claude/agents/ ships a banner bump and a prompts/CHANGELOG.md entry in the same
commit (.claude/rules/prompt-editing.md). Do not weaken any hard invariant in CLAUDE.md.

Below are the open suggestions from the pipeline's run retrospectives (retros/), each written by
the agent that ran a fire. Treat every one as a claim: check it against the artefacts it cites
(work/<run-id>/, runs/, entries/) before acting, because a retro can misremember its own run.
Decide each one and record the decision with
`python3 tools/retro.py dispose <run-id> <R-id> --status adopted|rejected|deferred|duplicate --by <your run or session id> --note "<why, with evidence>" [--ref <version or commit>]`.
Adopted means shipped in your commit. Rejected and deferred carry the evidence or the condition.
Suggestions that name the same target across several retros are the strongest signal.
"""


def verifier_load(run_id: str, root: Path | None = None) -> dict | None:
    """The verifier passes of one fire from its committed work/ files: the
    number of iterations and the first pass's findings split the way the run
    record's verification block splits them (truth / editorial / advisory,
    run_record.classify). A busy fire's cost follows the iteration count,
    and that follows the first pass's defects
    (docs/measurements/2026-12-06-cost-review.md), so the digest prints the
    two next to the cost. None when the fire left no verifier files."""
    work = (root or ROOT) / "work" / run_id
    if not work.is_dir():
        return None
    iters = {int(m.group(1)) for f in work.glob("verification.iter*")
             if (m := re.match(r"verification\.iter(\d+)\b", f.name))}
    if not iters:
        return None
    from run_record import classify  # noqa: PLC0415 (only the digest needs it)
    counts = {"truth": 0, "editorial": 0, "advisory": 0}
    first = sorted(work.glob("verification.iter1.s*.findings.yaml")) or \
        [f for f in [work / "verification.iter1.findings.yaml"] if f.is_file()]
    for path in first:
        try:
            doc = _load_yaml(path)
        except Exception:  # noqa: BLE001 (a broken file is the gate's job, not the digest's)
            continue
        items = doc if isinstance(doc, list) else (doc or {}).get("findings") or []
        for f in items:
            if isinstance(f, dict):
                counts[classify(f)] += 1
    return {"iterations": max(iters), **counts}


def first_pass_claims(run_id: str, root: Path | None = None) -> int:
    """How many claims the fire's first verifier pass had in scope (its
    scope.iter1*.yaml shards), 0 when none is on disk."""
    ids: set[str] = set()
    for path in ((root or ROOT) / "work" / run_id).glob("scope.iter1*.yaml"):
        ids |= set(re.findall(r"""^\s*-\s*claim_id:\s*["']?([0-9a-f]{10})""",
                              path.read_text(encoding="utf-8"), re.M))
    return len(ids)


# an agent whose context passed this without a compaction ran outside the
# 400K autoCompactWindow of .claude/settings.json (agents peak near 300K under it)
COMPACT_WINDOW_ALERT = 450_000


def cost_lines(since: str | None = None, root: Path | None = None) -> list[str]:
    """One line per retro whose facts carry measured usage or that has
    the operator's usage report, oldest first, with the operator's billed
    figure beside the estimate and the fire's verifier load (verifier_load)
    when it has one."""
    out = []
    for path in all_retros(root, since):
        try:
            fm, _ = load(path)
        except ValueError:
            continue
        u = (fm.get("facts") or {}).get("usage")
        billed = ((fm.get("usage") or {}).get("operator") or {}).get("cost_usd")
        if not isinstance(u, dict):
            if billed is not None:
                out.append(f"- {path.stem} ({fm.get('run_kind')}, {fm.get('prompt_version')}): "
                           f"not measured, operator's report ${billed:.2f}")
            continue
        agents = [a for a in u.get("by_agent") or [] if isinstance(a, dict)]
        main = next((a for a in agents if a.get("name") == "main"), {})
        top = max((a for a in agents if a.get("name") != "main"),
                  key=lambda a: a.get("cost_usd_est") or 0, default=None)
        cost = u.get("cost_usd_est")
        report = ""
        if billed:
            report = f" operator's report ${billed:.2f}"
            if isinstance(cost, (int, float)):
                gap = round(100 * (billed - cost) / billed)
                report += (f" (estimate {abs(gap)}% {'lower' if gap > 0 else 'higher'})" if gap
                           else " (estimate within 1%)")
            report += ","
        line = (f"- {path.stem} ({fm.get('run_kind')}, {fm.get('prompt_version')}): "
                f"{'not priced' if cost is None else f'${cost} est'},{report} {u.get('calls')} calls, "
                f"{(u.get('cache_read_tokens') or 0) / 1e6:.1f}M cache reads, "
                f"main {main.get('calls', '?')} calls peaking at {(main.get('peak') or 0) // 1000}K")
        if top and top.get("cost_usd_est") is not None:
            line += f", costliest sub-agent {top.get('name')} ${top.get('cost_usd_est')}"
        # A fire's total follows its window, so the line carries the cost
        # per entry it wrote or updated. The 2026-12-13 03:56Z fire cost $23
        # against $63 to $74 the three days before, yet $4.61 an entry against
        # $3.44 to $4.49: five entries touched against 14 to 20.
        facts = fm.get("facts") or {}
        try:
            n_new, n_upd = int(facts.get("entries_published") or 0), int(facts.get("entries_updated") or 0)
        except (TypeError, ValueError):
            n_new = n_upd = 0
        if isinstance(cost, (int, float)) and n_new + n_upd:
            line += (f", {n_new} new + {n_upd} updated entries, "
                     f"${cost / (n_new + n_upd):.2f} an entry")
            # an entry carries 10 to 21 claims, so the claim is the steadier unit
            if n_claims := first_pass_claims(path.stem, root):
                line += f", ${cost / n_claims:.2f} a first-pass claim ({n_claims})"
        elif isinstance(cost, (int, float)):
            line += ", no entry written or updated"
        vl = verifier_load(path.stem, root)
        if vl:
            line += (f", verifier {vl['iterations']} iteration(s) after a first pass of "
                     f"{vl['truth']} truth + {vl['editorial']} editorial finding(s)"
                     f" ({vl['advisory']} advisory)")
        if u.get("compactions"):
            line += f", {u['compactions']} compaction(s)"
        over = [a for a in agents if (a.get("peak") or 0) > COMPACT_WINDOW_ALERT]
        if over and not u.get("compactions"):
            # The 2026-12-23 fire ran on a model the settings named no
            # window for, and its main agent ran to 755K uncompacted ($15)
            line += (f", {', '.join(a.get('name', '?') for a in over)} past {COMPACT_WINDOW_ALERT // 1000}K "
                     "uncompacted: does `.claude/settings.json` modelSettings name the fire's model?")
        if main.get("heaviest"):
            line += f", main's heaviest read: {main['heaviest'][:90]}"
        out.append(line)
    return out


def cmd_digest(args) -> int:
    rows = suggestions(since=args.since)
    if args.status == "open":
        rows = [r for r in rows if r["decision"] is None]
    elif args.status == "deferred":
        rows = [r for r in rows if r["decision"] and r["decision"].get("status") == "deferred"]
    if args.area:
        rows = [r for r in rows if r.get("area") == args.area]
    by_target: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_target[str(r.get("target") or "?").split()[0]].append(r)
    if args.prompt:
        print(PROMPT_HEAD)
    print(f"## Suggestions ({args.status}, {len(rows)} across {len({r['retro'] for r in rows})} retro(s)"
          + (f", since {args.since}" if args.since else "") + ")\n")
    ages = [deferral(r["decision"]) for r in rows if (r["decision"] or {}).get("status") == "deferred"]
    if args.status == "deferred" and ages:
        print(f"{sum('DUE' in a for a in ages)} of {len(ages)} deferred more than {DEFERRED_MAX_DAYS} days ago: "
              "decide each again (adopted, rejected, duplicate, or deferred with a new condition).\n")
    for target, group in sorted(by_target.items(), key=lambda kv: (-len({r['retro'] for r in kv[1]}), kv[0])):
        n = len({r["retro"] for r in group})
        print(f"### {target}" + (f" (named by {n} retros)" if n > 1 else ""))
        for r in sorted(group, key=lambda r: (r["date"], r["retro"], r["id"])):
            print(_line(r))
            d = r.get("decision")
            if d:
                print(f"  decision: {d.get('status')} by {d.get('by')} {d.get('at')}"
                      + (f" ref {d['ref']}" if d.get("ref") else "") + f": {d.get('note')}")
                if d.get("status") == "deferred":
                    print(f"  {deferral(d)}")
        print()
    costs = cost_lines(args.since)
    if costs:
        print("## Measured cost per fire (`facts.usage`, estimated USD)\n")
        print("\n".join(costs) + "\n")
    if args.prompt:
        unsure = _unsure(args.since)
        if unsure:
            print("## Open questions the fires were unsure about\n")
            print("\n\n".join(unsure))
    return 0


def cmd_dispose(args) -> int:
    if not BY_RE.match(args.by):
        print("retro: --by must be a run id or a session label ([A-Za-z0-9._-])", file=sys.stderr)
        return 2
    path = retro_path(args.run_id)
    if not path.is_file():
        print(f"retro: {path.relative_to(ROOT)} missing", file=sys.stderr)
        return 2
    fm, _ = load(path)
    known = {str(s.get("id")) for s in fm.get("suggestions") or [] if isinstance(s, dict)}
    unknown = [i for i in args.ids if i not in known]
    if unknown:
        print(f"retro: {args.run_id} has no suggestion {', '.join(unknown)}", file=sys.stderr)
        return 2
    if args.status == "adopted" and not args.ref:
        print("retro: an adopted suggestion names what shipped it (--ref <version or commit>)", file=sys.stderr)
        return 2
    if args.status == "duplicate" and not args.ref:
        print("retro: a duplicate names the suggestion it repeats (--ref <run-id>#R<n>)", file=sys.stderr)
        return 2
    out = ROOT / "retros" / "dispositions" / f"{args.by}.yaml"
    doc = (_load_yaml(out) or {}) if out.is_file() else {}
    rows = list(doc.get("dispositions") or [])
    at = _now(precise=True)
    for sid in args.ids:
        row = {"retro": args.run_id, "id": sid, "status": args.status, "at": at, "by": args.by,
               "note": " ".join(args.note.split())}
        if args.ref:
            row["ref"] = args.ref
        rows.append(row)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(cm.dump_yaml_subset({"dispositions": rows}), encoding="utf-8")
    print(f"retro: {args.status} {', '.join(args.ids)} of {args.run_id} in {out.relative_to(ROOT)}")
    return 0


# ---------------------------------------------------------------------------
# operator usage report
# ---------------------------------------------------------------------------

_NUM = r"([\d.]+)\s*([KMB]?)"


def _num(value: str, unit: str) -> int:
    return int(round(float(value) * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[unit.upper()]))


def parse_usage(text: str) -> dict:
    """Numbers from a pasted Claude Code usage report. Tolerant: what it does
    not find it leaves out."""
    out: dict = {}
    # "Cost: $25.52" until early December, "Estimated cost: $25.46" since
    m = re.search(r"\bcost:?\s*\$\s*(\d[\d,]*(?:\.\d+)?)", text, re.I)
    if m:
        out["cost_usd"] = float(m.group(1).replace(",", ""))
    m = re.search(r"\bAPI:?\s*(?:(\d+)h\s*)?(\d+)m\b", text)
    if m:
        out["api_minutes"] = int(m.group(1) or 0) * 60 + int(m.group(2))
    m = re.search(r"\bWall(?:/Active)?:?\s*(?:(\d+)h\s*)?(\d+)m\b", text)
    if m:
        out["wall_minutes"] = int(m.group(1) or 0) * 60 + int(m.group(2))
    m = re.search(r"(\d+)\s+web searches|web searches:?\s*(\d+)", text, re.I)
    if m:
        out["web_searches"] = int(m.group(1) or m.group(2))
    models = {}
    for m in re.finditer(rf"([A-Z][A-Za-z]+ [\d.]+):\s*{_NUM} in\s*/\s*{_NUM} out\s*/\s*{_NUM} cache read"
                         rf"\s*/\s*{_NUM} cache write", text):
        models[m.group(1)] = {"in": _num(m.group(2), m.group(3)), "out": _num(m.group(4), m.group(5)),
                              "cache_read": _num(m.group(6), m.group(7)),
                              "cache_write": _num(m.group(8), m.group(9))}
    if models:
        out["models"] = models
    shares = {}
    for m in re.finditer(r"([A-Za-z][\w.-]*(?: [A-Za-z][\w.-]*)?)\s+(\d{1,3})%", text):
        label = m.group(1).strip()
        if label.lower().split()[0] in ("session", "weekly", "plan", "cache", "hit"):
            continue
        shares[label] = int(m.group(2))
    if shares:
        out["shares_percent"] = shares
    return out


def cmd_usage(args) -> int:
    path = retro_path(args.run_id)
    if not path.is_file():
        print(f"retro: {path.relative_to(ROOT)} missing", file=sys.stderr)
        return 2
    text = Path(args.file).read_text(encoding="utf-8")
    parsed = parse_usage(text)
    if not parsed:
        print("retro: no usage numbers found in the report", file=sys.stderr)
        return 2
    fm, _ = load(path)
    usage = fm.get("usage") if isinstance(fm.get("usage"), dict) else {}
    usage["operator"] = {"added_at": _now(), **parsed}
    _splice(path, {"usage": usage})
    print(f"retro: operator usage added to {path.relative_to(ROOT)}: "
          + ", ".join(f"{k}={v}" for k, v in parsed.items() if not isinstance(v, dict)))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("template", help="write the retro skeleton with generated facts")
    p.add_argument("run_id")
    p.add_argument("--force", action="store_true", help="overwrite an existing retro")
    p = sub.add_parser("refresh", help="regenerate the facts block in place")
    p.add_argument("run_id")
    p = sub.add_parser("check", help="validate retros (default: all)")
    p.add_argument("run_ids", nargs="*")
    p.add_argument("--all", action="store_true")
    p = sub.add_parser("digest", help="suggestions across retros, grouped by target")
    p.add_argument("--since", help="YYYY-MM-DD: retros on or after this date")
    p.add_argument("--status", choices=("open", "deferred", "all"), default="open")
    p.add_argument("--area", choices=AREAS)
    p.add_argument("--prompt", action="store_true", help="print a brief for an improvement agent")
    p = sub.add_parser("dispose", help="record a decision on suggestions")
    p.add_argument("run_id")
    p.add_argument("ids", nargs="+", metavar="R-id")
    p.add_argument("--status", choices=STATUSES, required=True)
    p.add_argument("--by", required=True, help="the deciding run id or session label")
    p.add_argument("--note", required=True)
    p.add_argument("--ref", help="version or commit that shipped it, or <run-id>#R<n> it duplicates")
    p = sub.add_parser("usage", help="attach the operator's pasted usage report")
    p.add_argument("run_id")
    p.add_argument("--file", required=True)
    args = ap.parse_args(argv)
    return {"template": cmd_template, "refresh": cmd_refresh, "check": cmd_check, "digest": cmd_digest,
            "dispose": cmd_dispose, "usage": cmd_usage}[args.cmd](args)


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # `| head` ends the output quietly
    sys.exit(main())

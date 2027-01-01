#!/usr/bin/env python3
"""Close a verifier pass in one call.

    python3 tools/verify_close.py <run-id> <tag>

<tag> is the pass's name as its brief gives it (iter1, iter2.s1, ...). The
tool reads, under work/<run-id>/:

  scope.<tag>.yaml                  the claims the pass answers for
  verification.<tag>.claims.yaml    one verdict row per claim (the verifier)
  verification.<tag>.findings.yaml  the findings, [] on CLEAN (the verifier)
  verification.<tag>.notes.yaml     model, deltas, coverage, retro, telemetry (the verifier)
  verify.<tag>.started_at           the pass's first stamp

It checks that every claim in scope has a verdict row with a known verdict,
that every F verdict has a finding naming its claim_id, and that every finding
has a known code, an entry (or item) and a summary. On a gap it prints each
one and exits 1 without writing anything: fix the files and run it again.
Otherwise it stamps verify.<tag>.ended_at, renders verification.<tag>.md (the
header lines `run_record.py verification ingest` reads, the findings under
their category headings, the verdict and counts by ingest's own rules, the
findings block and the retro) and prints the return block, which the verifier
returns verbatim.

Why: the 2026-12-02 20:49Z fire's verifiers wrote their outputs in 3 to 5
calls each at 125-197K context (19 calls and 2.9M tokens across the fire),
checked their row coverage by hand and counted their own verdicts.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

import run_record as rr  # noqa: E402

VERDICTS = {"ok", "unreadable", "F1", "F3", "F4", "F5", "F13", "F14"}
# A rating or action claim carries its own editorial codes, so a
# priority, classification or action-item finding names a row that says so
# instead of one marked ok (the 2026-12-07 verifier had no code for its F16).
RATING_VERDICTS = {"F12", "F16", "F17"}
ACTION_VERDICTS = {"F18"}


def _allowed(surface: str) -> set[str]:
    if surface == "rating":
        return VERDICTS | RATING_VERDICTS
    if surface.startswith("actions[") or surface == "immediate_action":
        return VERDICTS | ACTION_VERDICTS
    return VERDICTS
HEADINGS = {
    "F1": "Broken / unreachable URLs", "F2": "Generic URLs", "F3": "Citation does not support the claim",
    "F4": "Unsupported / hallucinated facts", "F5": "Claims missing inline citation",
    "F6": "Strengthen primary source", "F7": "Drop", "F8": "Needs more research",
    "F9": "Surface contradiction", "F10": "Missed angles", "F11": "Editorial / less-is-more flags",
    "F12": "Single-source item without its flag", "F13": "Analytical link as fact",
    "F14": "Quantifier without source", "F15": "Name collision unflagged",
    "F16": "Org-triage or priority miscalibration", "F17": "Classification missing or inconsistent",
    "F18": "Action-item discipline",
}
_TAG_RE = re.compile(r"^iter\d+(?:\.s\d+)?$")


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _load(path: Path, what: str, problems: list[str]):
    if not path.is_file():
        problems.append(f"{path.name}: missing ({what})")
        return None
    try:
        return rr.load_yaml(path)
    except Exception as exc:  # noqa: BLE001
        problems.append(f"{path.name}: does not parse as YAML ({' '.join(str(exc).split())[:160]})")
        return None


def _scope(path: Path) -> tuple[list[str], dict, dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    head = dict(re.findall(r"^# (\w+): (.*)$", text, re.M))
    ids = re.findall(r"^  - claim_id: \"?([0-9a-f]{10})\"?\s*$", text, re.M)
    surfaces = {m.group(1): m.group(2).strip().strip('"')
                for m in re.finditer(r"^  - claim_id: \"?([0-9a-f]{10})\"?\s*\n(?:    (?!surface:).*\n)*?"
                                     r"    surface: (.*)$", text, re.M)}
    return ids, head, surfaces


def _ids(value) -> list[str]:
    if isinstance(value, list):
        return [str(v).strip() for v in value]
    return [x for x in re.split(r"[\s,]+", str(value or "")) if x]


def _one_line(value) -> str:
    return " ".join(str(value).split())


def check(work: Path, tag: str) -> tuple[list[str], dict]:
    problems: list[str] = []
    scope_path = work / f"scope.{tag}.yaml"
    if not scope_path.is_file():
        return [f"scope.{tag}.yaml: missing (the tag names the pass: iter1, iter2.s1, ...)"], {}
    scope_ids, head, surfaces = _scope(scope_path)
    claims = _load(work / f"verification.{tag}.claims.yaml", "one verdict row per claim", problems)
    findings = _load(work / f"verification.{tag}.findings.yaml", "the findings, [] on CLEAN", problems)
    notes = _load(work / f"verification.{tag}.notes.yaml", "model, coverage, retro, telemetry", problems)
    if problems:
        return problems, {}
    rows = claims.get("claims") if isinstance(claims, dict) else claims
    rows = [r for r in rows or [] if isinstance(r, dict)]
    items = findings if isinstance(findings, list) else (findings or {}).get("findings") if isinstance(findings, dict) else None
    if items is None:
        problems.append(f"verification.{tag}.findings.yaml: a YAML list of findings, or [] on CLEAN")
        items = []
    items = [f for f in items if isinstance(f, dict)]
    notes = notes if isinstance(notes, dict) else {}

    # An unquoted all-digit id (one in about a hundred) loads as a YAML int,
    # and one with a leading zero as an octal: map each loaded form back to
    # the scope id it was written as.
    loaded_as: dict[str, str] = {}
    for c in scope_ids:
        if c.isdigit():
            forms = {str(int(c)), str(float(c)), f"{float(c):g}"}
            if c.startswith("0") and set(c) <= set("01234567"):
                forms.add(str(int(c, 8)))
            for form in forms:
                loaded_as.setdefault(form, c)

    def _norm(value) -> str:
        v = str(value if value is not None else "").strip()
        return loaded_as.get(v, v)

    for r in rows:
        if r.get("claim_id") is not None:
            r["claim_id"] = _norm(r.get("claim_id"))
    for f in items:
        if isinstance(f.get("claim_id"), list):
            f["claim_id"] = [_norm(x) for x in f["claim_id"]]
        elif f.get("claim_id") is not None:
            f["claim_id"] = _norm(f["claim_id"]) if not isinstance(f["claim_id"], str) else \
                ", ".join(_norm(x) for x in re.split(r"[\s,]+", f["claim_id"]) if x)

    verdict_of: dict[str, str] = {}
    for r in rows:
        cid = str(r.get("claim_id") or "").strip()
        v = str(r.get("verdict") or "").strip()
        if cid in verdict_of:
            problems.append(f"claim {cid}: two verdict rows")
        allowed = _allowed(surfaces.get(cid, ""))
        if v not in allowed:
            problems.append(f"claim {cid or '?'}: verdict {v or '(none)'} is not one of "
                            f"{', '.join(sorted(allowed))} (its surface: {surfaces.get(cid) or '?'})")
        verdict_of[cid] = v
    missing = [c for c in scope_ids if c not in verdict_of]
    for cid in missing[:40]:
        problems.append(f"claim {cid}: in scope, no verdict row")
    if len(missing) > 40:
        problems.append(f"... {len(missing) - 40} more claims in scope without a verdict row")
    extra = [c for c in verdict_of if c not in set(scope_ids)]
    for cid in extra[:10]:
        problems.append(f"claim {cid}: a verdict row for a claim outside scope.{tag}.yaml (a typo in the id?)")
    named = {cid for f in items for cid in _ids(f.get("claim_id"))}
    for cid, v in verdict_of.items():
        if v.startswith("F") and cid not in named:
            problems.append(f"claim {cid}: verdict {v} but no finding names claim_id {cid}")
    for i, f in enumerate(items, 1):
        code = str(f.get("code") or "").upper()
        if code not in HEADINGS:
            problems.append(f"finding {i}: code {f.get('code')!r} is not F1-F18")
        if not (f.get("entry") or f.get("item")):
            problems.append(f"finding {i}: no entry (or item for the run record)")
        if not str(f.get("summary") or "").strip():
            problems.append(f"finding {i}: no summary")
    import claim_ledger  # noqa: PLC0415, row hygiene
    problems += [f"verification.{tag}.claims.yaml: {h}" for h in claim_ledger.row_hygiene(rows, surfaces)]
    model = _one_line(notes.get("model") or "")
    if not model and rr.launcher_model(sub_agent=True) is None:
        problems.append(f"verification.{tag}.notes.yaml: model missing (the line your system prompt gives)")
    if not str(notes.get("coverage") or "").strip():
        problems.append(f"verification.{tag}.notes.yaml: coverage missing (\"no missed angle found\" or the F10 count)")
    return problems, {"scope_ids": scope_ids, "head": head, "rows": rows, "verdict_of": verdict_of,
                      "findings": items, "notes": notes}


def _lines(value) -> list[str]:
    if value in (None, "", []):
        return []
    if isinstance(value, list):
        return [_one_line(v) for v in value if str(v).strip()]
    return [ln.rstrip() for ln in str(value).strip().splitlines() if ln.strip()]


def render(run_id: str, tag: str, d: dict, started: str, ended: str, findings_text: str) -> tuple[str, list[str]]:
    notes, items = d["notes"], d["findings"]
    model = rr.model_line(_one_line(notes.get("model") or ""))
    stamps = rr.parse_timestamps(f"started_at={started} ended_at={ended}")
    dur = stamps.get("duration_seconds", "unknown")
    counts = {"truth": 0, "editorial": 0, "advisory": 0}
    for f in items:
        counts[rr.classify(f)] += 1
    verdict = "CLEAN" if not counts["truth"] and not counts["editorial"] else "NEEDS_FIXES"
    full = verdict if verdict == "CLEAN" else (
        f"NEEDS_FIXES (truth: {counts['truth']}, editorial: {counts['editorial']}, advisory: {counts['advisory']})")
    tally: dict[str, int] = {}
    for v in d["verdict_of"].values():
        tally[v] = tally.get(v, 0) + 1
    role = d["head"].get("role", "?")
    out = [model, f"**Timestamps:** started_at={started} · ended_at={ended} · duration_seconds={dur}", "",
           f"## Verification report: {run_id} ({tag}, role {role})", ""]
    deltas = _lines(notes.get("deltas"))
    if deltas:
        out += ["### Deltas", ""] + [f"- {x.lstrip('- ')}" for x in deltas] + [""]
    numbered = list(enumerate(items, 1))
    for code in HEADINGS:
        group = [(i, f) for i, f in numbered if str(f.get("code") or "").upper() == code]
        if not group:
            continue
        out += [f"### {code} {HEADINGS[code]}", ""]
        for i, f in group:
            where = f.get("entry") or f.get("item")
            bits = [f"#{i}", str(where)]
            if f.get("claim_id"):
                bits.append(f"claim {', '.join(_ids(f.get('claim_id')))}")
            if f.get("url_or_quote"):
                bits.append(f"\"{_one_line(f['url_or_quote'])}\"")
            out.append(" · ".join(bits))
            out.append(f"  {_one_line(f.get('summary'))}")
            for k, v in f.items():
                if k in ("code", "category", "entry", "item", "claim_id", "url_or_quote", "summary") \
                        or v in (None, "", [], {}):
                    continue
                out.append(f"  {k}: {_one_line(v)}")
            out.append("")
    out += ["### Verdict", "", full, "",
            f"Coverage: {_one_line(notes.get('coverage'))}",
            f"Claims: {len(d['scope_ids'])} in scope, {len(d['verdict_of'])} with a verdict row ("
            + ", ".join(f"{k} {v}" for k, v in sorted(tally.items())) + ")", "",
            "### Findings summary (machine-readable)", "", "```yaml", findings_text.strip() or "[]", "```", "",
            "## Retro", ""]
    out += _lines(notes.get("retro"))[:3] or ["none"]
    telemetry = _one_line(notes.get("telemetry") or "")
    telemetry = (telemetry + " " if telemetry else "") + \
        f"claims_in_scope={len(d['scope_ids'])} claims_checked={len(d['verdict_of'])}"
    block = [model, f"**Timestamps:** started_at={started} · ended_at={ended} · duration_seconds={dur}",
             f"**Verdict:** {verdict}",
             f"**Counts:** truth={counts['truth']} editorial={counts['editorial']} advisory={counts['advisory']}",
             f"**Report:** work/{run_id}/verification.{tag}.md",
             f"**Findings summary path:** work/{run_id}/verification.{tag}.findings.yaml",
             f"**Self-telemetry:** {telemetry}"]
    return "\n".join(out).rstrip() + "\n", block


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_id")
    ap.add_argument("tag", help="the pass's name from its brief: iter1, iter2.s1, ...")
    args = ap.parse_args(argv)
    if not _TAG_RE.match(args.tag):
        print(f"verify_close: tag {args.tag!r} is not iterN or iterN.sK", file=sys.stderr)
        return 2
    work = ROOT / "work" / args.run_id
    problems, d = check(work, args.tag)
    if problems:
        print(f"verify_close {args.tag}: {len(problems)} gap(s), nothing written. Fix them and run it again:")
        for p in problems:
            print(f"  - {p}")
        return 1
    started_path = work / f"verify.{args.tag}.started_at"
    started = started_path.read_text(encoding="utf-8").strip() if started_path.is_file() else "unknown"
    ended = _now()
    (work / f"verify.{args.tag}.ended_at").write_text(ended + "\n", encoding="utf-8")
    findings_text = (work / f"verification.{args.tag}.findings.yaml").read_text(encoding="utf-8")
    report, block = render(args.run_id, args.tag, d, started, ended, findings_text)
    (work / f"verification.{args.tag}.md").write_text(report, encoding="utf-8")
    print("\n".join(block))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

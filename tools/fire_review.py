#!/usr/bin/env python3
"""What each intel fire's verifier loop says about the platform (v4.156).

The quality audit's Phase 3 item 16 reads this once per audit. Until
2026-12-25 a daily review session read the same signals by hand after every
fire, and its fixes (most of v4.87 to v4.154) came from three of them:

- the first pass's defect classes (`remediation.iter1.txt`), which name the
  composer rule, tool lint or research brief to strengthen,
- the yield of the advisory lists `claim_ledger.py --role` prints before the
  spawn (`hedges.iter1.txt`, `unplaced.iter1.txt`): flags, flags the first
  pass then found, and first-pass findings of the list's own class it missed,
- findings the main agent declined because the gate demanded the opposite
  (on 2026-12-25 the dedup warning forced two unrelated `references[]`).

    python3 tools/fire_review.py --since 2026-12-20 [--out work/<run-id>/fire-review.md]

Stdlib only, read-only. A fire before v4.154 has no committed advisory lists
and says so.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import claim_ledger as cl  # noqa: E402

TRUTH = {"F1", "F2", "F3", "F4", "F13", "F14", "F15"}
CID = re.compile(r"\b[0-9a-f]{10}\b")
GATE_WORDS = re.compile(r"\b(gate|check_run|dedup|re-raises|warning returns|the check)\b|references\[\]", re.I)
# the remediation class a list's flags belong to
LIST_CLASS = {"hedges": {"modality"}, "unplaced": {"count", "version", "date"}}


def fires(since: str, root: Path = ROOT) -> list[str]:
    """The intel fires since a date whose verifier loop wrote its first remediation."""
    return sorted(p.name for p in (root / "work").glob("*-intel")
                  if p.name[:10] >= since and (p / "remediation.iter1.txt").is_file())


def _claims(f: dict) -> set[str]:
    return set(CID.findall(str(f.get("claim_id") or f.get("claim_ids") or "")))


def review(run_id: str, root: Path = ROOT) -> dict:
    work = root / "work" / run_id
    first = cl.prior_findings(work, 1)
    rem: dict[int, list[str]] = {}
    for line in (work / "remediation.iter1.txt").read_text(encoding="utf-8").splitlines():
        parts = [x.strip() for x in line.split("|", 3)]
        if len(parts) >= 3 and parts[0].isdigit():
            rem[int(parts[0])] = parts
    classes: Counter = Counter()
    by_claim: dict[str, set[str]] = {}
    declined_gate: list[str] = []
    truth = editorial = 0
    for f in first:
        row = rem.get(f["_n"], ["", "", "-", ""])
        klass = row[2] if len(row) > 2 and row[2] not in ("", "-") else "editorial" \
            if str(f.get("code")) not in TRUTH else "unclassed"
        classes[klass] += 1
        if str(f.get("code")) in TRUTH:
            truth += 1
        else:
            editorial += 1
        for c in _claims(f):
            by_claim.setdefault(c, set()).add(klass)
        note = row[3] if len(row) > 3 else ""
        if len(row) > 1 and row[1] == "declined" and GATE_WORDS.search(note):
            declined_gate.append(f"#{f['_n']} {f.get('entry', '')}: {note[:160]}")
    lists = {}
    for name, own in LIST_CLASS.items():
        path = work / f"{name}.iter1.txt"
        if not path.is_file():
            lists[name] = None
            continue
        flagged = [ln.split()[0] for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        hits = [c for c in flagged if c in by_claim]
        own_hits = [c for c in flagged if by_claim.get(c, set()) & own]
        missed = sorted(c for c, ks in by_claim.items() if ks & own and c not in flagged)
        lists[name] = {"flags": len(flagged), "found": len(hits), "own": len(own_hits), "missed": len(missed)}
    iters = sorted({int(m.group(1)) for p in work.glob("verification.iter*.findings.yaml")
                    if (m := re.match(r"verification\.iter(\d+)", p.name))})
    return {"run": run_id, "iterations": len(iters), "first": len(first), "truth": truth,
            "editorial": editorial, "classes": classes, "lists": lists, "declined_gate": declined_gate}


def render(rows: list[dict]) -> str:
    out = ["# Fire review (tools/fire_review.py)", ""]
    total: Counter = Counter()
    agg = {k: Counter() for k in LIST_CLASS}
    for r in rows:
        total.update(r["classes"])
        top = ", ".join(f"{k} {v}" for k, v in r["classes"].most_common(5))
        out.append(f"- {r['run']}: {r['iterations']} verifier iteration(s), first pass {r['first']} "
                   f"({r['truth']} truth, {r['editorial']} editorial): {top}")
        for name, s in r["lists"].items():
            if s is None:
                out.append(f"  - {name}: no committed list (before v4.154)")
                continue
            agg[name].update(s)
            out.append(f"  - {name}: {s['flags']} flag(s), {s['found']} with a first-pass finding, "
                       f"{s['own']} of its own class, {s['missed']} own-class finding(s) it missed")
        for d in r["declined_gate"]:
            out.append(f"  - declined for the gate: {d}")
    out += ["", "## Window", "",
            "First-pass classes: " + (", ".join(f"{k} {v}" for k, v in total.most_common()) or "none")]
    for name, s in agg.items():
        if s["flags"] or s["missed"]:
            out.append(f"{name}: {s['flags']} flag(s), {s['own']} own-class hit(s), {s['missed']} missed "
                       "(narrow a list whose hits stay under a third, widen one that misses most)")
    gate = sum(len(r["declined_gate"]) for r in rows)
    out.append(f"Findings declined for the gate: {gate}"
               + (" (each is a gate rule to fix or a finding the verifier got wrong)" if gate else ""))
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--since", required=True, help="first fire date, YYYY-MM-DD")
    ap.add_argument("--out", help="also write the review to this file")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.since):
        ap.error("--since takes YYYY-MM-DD")
    rows = [review(r) for r in fires(a.since)]
    text = render(rows) if rows else f"fire_review: no intel fire with a verifier loop since {a.since}\n"
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())

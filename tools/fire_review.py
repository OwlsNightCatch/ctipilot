#!/usr/bin/env python3
"""What each intel fire's verifier loop says about the platform (v4.156).

The quality audit's Phase 3 item 16 reads this once per audit. Until
2026-12-25 a daily review session read the same signals by hand after every
fire, and its fixes (most of v4.87 to v4.154) came from three of them:

- the first pass's defect classes (`remediation.iter1.txt`), which name the
  composer rule, tool lint or research brief to strengthen,
- the first pass's truth-defect rate on the restating fields (title, headline,
  summary, immediate action, actions, labelled lines) beside the other claims
  (`claims.iter1.yaml`). It judges the restating sheet (`claim_ledger.py
  --sheet`), a trial from v4.157: after five fires the sheet stays only if
  that rate is at or below the other claims' rate over the same fires,
- the yield of the advisory lists `claim_ledger.py --role` prints before the
  spawn (`unplaced.iter1.txt`, on fires before v4.157 `hedges.iter1.txt` too): flags, flags the first
  pass then found, and first-pass findings of the list's own class it missed,
- the yield of the later passes by the reason a claim was in scope and by how
  many earlier passes had read it `ok` (`scope.iterN*.yaml`), which says which
  re-reads still find something,
- findings the main agent declined because the gate demanded the opposite
  (on 2026-12-25 the dedup warning forced two unrelated `references[]`),
- two outcome numbers over the new critical and high entries of the window:
  the hours from the first published timestamp of the newest CVE record to
  `discovered_at`, and the entries an earlier fire had dropped first
  (`borderline-drop:` lines naming one of their CVEs). The hours are a floor: a
  vendor can publish before the CVE record, and an incident has no record. The
  figure from `event_date` stands beside it for one release. That field holds a
  day, so it moves in steps of 24 hours and decides nothing about cadence,
- the word budget: how many new entries (first published by a fire of v4.159 or
  later) stand above a bound inside the margin of 1.25, and how many past it.
  The margin is for facts that are never cut. A share that grows from audit to
  audit means the margin became the target, as the old 550 words did. So does a
  growing share within 10% below the bound of the main analysis,
- the updates of the window that returned an entry to the feed, with their
  change lines, and the quiet ones with their summaries (docs/adr/0042): was a
  returned one worth the reader's second look, should a quiet one have returned?
  A correction that returned its entry is listed with them (docs/adr/0060),

    python3 tools/fire_review.py --since 2026-12-20 [--out work/<run-id>/fire-review.md]

Advisory findings (F11, low confidence, pre-existing) are counted on their own
and reach no other count but the last. A fire left out of the review is named with the
reason.

Read-only. The CVE timestamps are the only thing read from the network: one GET
per CVE to the public CVE API, at most CVE_CALLS per review, about 0.2 s each,
nothing but the CVE id in the request. `--no-cve-records` leaves them out. The
vulnerability layer's own copy of the CVE list is no source for them: it is not
committed, so a fresh container has none, and its trimmed record keeps the day
only. A fire before v4.154 has no committed advisory lists
and says so.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import claim_ledger as cl  # noqa: E402
import word_budget as wb  # noqa: E402

TRUTH = {"F1", "F2", "F3", "F4", "F13", "F14", "F15"}
CID = re.compile(r"\b[0-9a-f]{10}\b")
GATE_WORDS = re.compile(r"\b(gate|check_run|dedup|re-raises|warning returns|the check)\b|references\[\]", re.I)
# the remediation class a list's flags belong to
LIST_CLASS = {"hedges": {"modality"}, "unplaced": {"count", "version", "date"}}


def first_pass_gap(work: Path) -> str:
    """Why a fire has no complete first verifier pass, empty when it has one:
    every shard of its scope left the report `verify_close.py` writes. A
    stalled shard would otherwise read as claims without a defect."""
    scopes = [*work.glob("scope.iter1.yaml"), *work.glob("scope.iter1.s*.yaml")]
    reports = [f"verification{p.name[len('scope'):-len('.yaml')]}.md" for p in sorted(scopes)]
    missing = [r for r in reports if not (work / r).is_file()]
    if not any(work.glob("verification.iter1.*")):
        return "no verifier pass"
    if missing or not any([*work.glob("verification.iter1.md"), *work.glob("verification.iter1.s*.md")]):
        return "first pass unfinished: no " + (", ".join(missing) or "verification.iter1.md")
    return ""


def fires(since: str, root: Path = ROOT) -> list[str]:
    """The intel fires since a date with a complete first verifier pass. A
    clean one leaves no remediation.iter1.txt and counts like any other."""
    return sorted(p.name for p in (root / "work").glob("*-intel")
                  if p.name[:10] >= since and not first_pass_gap(p))


def omitted(since: str, root: Path = ROOT) -> list[tuple[str, str]]:
    """The window's intel fires `fires` leaves out, each with the reason."""
    out = []
    for p in sorted((root / "work").glob("*-intel")):
        if p.name[:10] >= since and (why := first_pass_gap(p)):
            out.append((p.name, why))
    return out


_SCOPE_CID = re.compile(r"""^\s*(?:-\s*)?claim_id:\s*["']?([0-9a-f]{10})""", re.M)
_SCOPE_WHY = re.compile(r"""^\s*why:\s*["']?([a-z-]+)""", re.M)


def scope_yield(work: Path) -> dict[tuple[str, str, str], Counter]:
    """(pass, scope reason, earlier ok reads) -> claims read and counted
    findings, over every pass after the first. A finding counts once, on the
    first claim id it names. A whole-scope pass (confirmation, fix-check) has
    no per-claim reason, so its role stands in."""
    out: dict[tuple[str, str, str], Counter] = {}
    ns = sorted({int(m.group(1)) for p in work.glob("scope.iter*.yaml")
                 if (m := re.match(r"scope\.iter(\d+)", p.name))})
    for n in ns[1:] if ns[:1] == [1] else ns:
        truth, editorial = set(), set()
        for f in cl.prior_findings(work, n):
            ids = CID.findall(str(f.get("claim_id") or f.get("claim_ids") or ""))
            if ids and not cl._advisory_finding(f):
                (truth if str(f.get("code")) in TRUTH else editorial).add(ids[0])
        read = cl._ok_readings(work, n)
        seen: set[str] = set()
        for path in sorted(work.glob(f"scope.iter{n}.yaml")) + sorted(work.glob(f"scope.iter{n}.s*.yaml")):
            text = path.read_text(encoding="utf-8")
            m = re.search(r"^# role: ([a-z-]+)", text, re.M)
            role = m.group(1) if m else "?"
            hits = list(_SCOPE_CID.finditer(text))
            for i, h in enumerate(hits):
                cid = h.group(1)
                if cid in seen:
                    continue
                seen.add(cid)
                w = _SCOPE_WHY.search(text, h.end(), hits[i + 1].start() if i + 1 < len(hits) else len(text))
                why = w.group(1) if role == "post-fix" and w else f"{role} pass"
                c = out.setdefault(("pass 2" if n == 2 else "pass 3+", why,
                                    ("0", "1", "2+")[min(read.get(cid, 0), 2)]), Counter())
                c["claims"] += 1
                c["truth"] += cid in truth
                c["editorial"] += cid in editorial and cid not in truth
    return out


TRIAL_FIRES = 5      # fires with the sheet before its exit rule applies
# the 12 fires of 2026-12-14 to 12-25, before the sheet
TRIAL_BASELINE = "13.5% against 8.5% before the sheet"
_ROW = re.compile(r"""^  - claim_id: "?([0-9a-f]{10})"?\n    entry: (.*)\n    surface: (.*)\n(?:    kind: .*\n)?    text: (.*)$""", re.M)


def restating_rate(work: Path) -> Counter:
    """(group, "claims" | "truth") -> count over the first pass, the group a
    restating field as the sheet lays it out, or "other". A truth finding
    counts once, on the first claim id it names, as in scope_yield."""
    path = work / "claims.iter1.yaml"
    out: Counter = Counter()
    if not path.is_file():
        return out
    rows = [{"claim_id": m[1], "entry": m[2], "surface": m[3].strip().strip('"'), "text": m[4].strip().strip('"')}
            for m in _ROW.finditer(path.read_text(encoding="utf-8"))]
    fields = cl._sheet_fields(rows)
    group = {r["claim_id"]: "actions" if fields.get(i, "").startswith("actions[")
             # on the sheet, but outside the baseline the trial is judged by
             else "other" if fields.get(i, "").startswith("registry ") else fields.get(i, "other")
             for i, r in enumerate(rows)}
    for g in group.values():
        out[g, "claims"] += 1
    for f in cl.prior_findings(work, 1):
        ids = CID.findall(str(f.get("claim_id") or f.get("claim_ids") or ""))
        if ids and ids[0] in group and str(f.get("code")) in TRUTH and not cl._advisory_finding(f):
            out[group[ids[0]], "truth"] += 1
    return out


def _rates(c: Counter) -> tuple[tuple[int, int], tuple[int, int]]:
    """((truth, claims) on restating fields, the same on every other claim)."""
    def total(what: str, other: bool) -> int:
        return sum(n for (g, w), n in c.items() if w == what and (g == "other") == other)
    return (total("truth", False), total("claims", False)), (total("truth", True), total("claims", True))


def _rate(pair: tuple[int, int]) -> str:
    t, n = pair
    return f"{t} of {n} claims ({100 * t / n:.1f}%)" if n else "no claims"


def with_sheet(run_id: str, root: Path = ROOT) -> bool:
    """The fire ran under a prompt that orders the sheet (v4.157), or left one."""
    if (root / "work" / run_id / "sheet.md").is_file():
        return True
    import check_run  # noqa: PLC0415
    rec = root / "runs" / run_id[:10] / f"{run_id}.md"
    m = re.search(r"^prompt_version:\s*[\"']?(\S+?)[\"']?\s*$", rec.read_text(encoding="utf-8"), re.M) if rec.is_file() else None
    v = check_run._prompt_version_tuple(m.group(1)) if m else None
    return v is not None and v >= check_run.REVIEW_2026_12_25_FROM


def _claims(f: dict) -> set[str]:
    return set(CID.findall(str(f.get("claim_id") or f.get("claim_ids") or "")))


def review(run_id: str, root: Path = ROOT) -> dict:
    work = root / "work" / run_id
    first = cl.prior_findings(work, 1)
    rem: dict[int, list[str]] = {}
    path = work / "remediation.iter1.txt"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        parts = [x.strip() for x in line.split("|", 3)]
        if len(parts) >= 3 and parts[0].isdigit():
            rem[int(parts[0])] = parts
    classes: Counter = Counter()
    by_claim: dict[str, set[str]] = {}
    declined_gate: list[str] = []
    truth = editorial = advisory = 0
    for f in first:
        row = rem.get(f["_n"], ["", "", "-", ""])
        note = row[3] if len(row) > 3 else ""
        # an advisory finding too: the gate can force what the verifier only advises against
        if len(row) > 1 and row[1] == "declined" and GATE_WORDS.search(note):
            declined_gate.append(f"#{f['_n']} {f.get('entry', '')}: {note[:160]}")
        if cl._advisory_finding(f):
            advisory += 1
            continue
        klass = row[2] if len(row) > 2 and row[2] not in ("", "-") else "editorial" \
            if str(f.get("code")) not in TRUTH else "unclassed"
        classes[klass] += 1
        if str(f.get("code")) in TRUTH:
            truth += 1
        else:
            editorial += 1
        for c in _claims(f):
            by_claim.setdefault(c, set()).add(klass)
    lists = {}
    for name, own in LIST_CLASS.items():
        path = work / f"{name}.iter1.txt"
        if not path.is_file():
            if name != "hedges":  # retired in v4.157, read where a past fire left it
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
            "editorial": editorial, "advisory": advisory, "yield": scope_yield(work), "classes": classes,
            "restating": restating_rate(work), "sheet": with_sheet(run_id, root),
            "lists": lists, "declined_gate": declined_gate}


def _moment(value) -> datetime | None:
    try:
        at = datetime.fromisoformat(str(value or "").replace("Z", "+00:00"))
    except ValueError:
        return None
    return at if at.tzinfo else at.replace(tzinfo=timezone.utc)


CVE_CALLS = 150     # requests per review: the 44 entries of 2026-11-27 to 12-26 carry 104 CVEs
CVE_FAILS = 3       # transport failures in a row before the API counts as down
LATE_HOURS = 168    # a record older than a week: the news was something else, mostly exploitation


class CveDates:
    """{CVE id: first published timestamp} from the public CVE API. An empty
    value means the API has no such record, a missing id was not read."""

    def __init__(self, fetch=None, limit: int = CVE_CALLS):
        self.fetch, self.limit, self.calls, self.seconds = fetch, limit, 0, 0.0

    def __call__(self, ids) -> dict[str, str]:
        import fetch_source as fs  # noqa: PLC0415 (heavy, and not needed offline)
        fetch, out, failed, t0 = self.fetch or fs.fetch, {}, 0, time.monotonic()
        for cve in ids:
            if self.calls >= self.limit or failed >= CVE_FAILS:
                break
            self.calls += 1
            try:
                code, body, _ = fetch(fs.CVE_API + cve, accept="application/json")
                if code == 200:
                    out[cve] = str(json.loads(body)["cveMetadata"].get("datePublished") or "")
                elif code == 404:
                    out[cve] = ""
                failed = 0 if code in (200, 404) else failed + 1
            except (RuntimeError, OSError, ValueError, KeyError, TypeError, AttributeError):
                failed += 1
        self.seconds += time.monotonic() - t0
        return out


def _day_only(stamp: str) -> bool:
    """A date without a time, or midnight to the millisecond, which is a date
    somebody converted."""
    return len(stamp) <= 10 or bool(re.match(r".{10}T00:00:00(?:\.0+)?(?:Z|[+-]00:?00)?$", stamp))


def cve_latency(entries: list[dict], published) -> dict:
    """Hours from the newest CVE record of an entry to `discovered_at`. The
    newest, because an older CVE beside it is background. What cannot be given
    in hours is counted by its reason and stays out of the median."""
    ids = {e["id"]: list(dict.fromkeys(str(c.get("id")).upper() for c in e.get("cves") or []
                                       if isinstance(c, dict) and c.get("id"))) for e in entries}
    said = published(list(dict.fromkeys(c for row in ids.values() for c in row)))
    out = {"hours": [], "no_cve": 0, "no_record": 0, "day_only": 0, "early": 0, "over": 0, "unread": 0,
           "calls": getattr(published, "calls", None), "seconds": getattr(published, "seconds", None)}
    for e in entries:
        found, row = _moment(e.get("discovered_at")), ids[e["id"]]
        stamps = [(at, said[c]) for c in row if (at := _moment(said.get(c)))]
        if not row:
            out["no_cve"] += 1
        elif any(c not in said for c in row):
            out["unread"] += 1
        elif not stamps or not found:
            out["no_record"] += 1
        else:
            at, stamp = max(stamps)
            hours = round((found - at).total_seconds() / 3600, 1)
            if _day_only(stamp):
                out["day_only"] += 1
            elif hours < 0:
                out["early"] += 1
            elif hours > LATE_HOURS:
                out["over"] += 1
            else:
                out["hours"].append((hours, e["id"]))
    out["hours"].sort(reverse=True)
    out["median_hours"] = statistics.median(h for h, _ in out["hours"]) if out["hours"] else None
    return out


def outcomes(since: str, root: Path = ROOT, published=None) -> dict:
    """Latency and "dropped first" over the critical and high entries filed
    since a date, by any run. `published` reads the CVE records (CveDates).
    Without it that figure is not measured."""
    entries = [cl.cm.load_entry(p, root) for day in sorted((root / "entries").glob("*-*-*")) if day.name >= since
               for p in sorted(day.glob("*.md"))]
    entries = [e for e in entries if e.get("priority") in ("critical", "high")]
    hours, dropped = [], []
    for e in entries:
        event, found = _moment(e.get("event_date")), _moment(e.get("discovered_at"))
        if event and found:
            hours.append((round((found - event).total_seconds() / 3600, 1), e["id"]))
    drops = []
    for p in sorted((root / "runs").glob("*/*-intel.md"), reverse=True) if entries else []:
        for m in re.finditer(r"\bborderline-drop:\s*(.+)", p.read_text(encoding="utf-8", errors="replace")):
            named = {c.upper() for c in re.findall(r"CVE-\d{4}-\d{4,}", m.group(1), re.I)}
            if named:
                drops.append((p.stem, named, m.group(1)))
    for e in entries:
        cves = {str(c.get("id")).upper() for c in e.get("cves") or [] if isinstance(c, dict)}
        for run, named, text in drops:
            if run < str(e.get("run_id") or "") and cves & named:
                reason = text.split(" \u2014 ", 1)[-1].strip()
                dropped.append((e["id"], sorted(cves & named)[0], run, reason[:160]))
                break  # the newest of them: a later drop repeats the earlier one
    return {"entries": len(entries), "dated": len(hours),
            "median_hours": statistics.median(h for h, _ in hours) if hours else None,
            "slowest": sorted(hours, reverse=True)[:3], "dropped": dropped,
            "cve": cve_latency(entries, published) if published and entries else None}


def _versions(since: str, root: Path) -> dict[str, tuple[int, int]]:
    """The prompt version of every run recorded since a date."""
    out: dict[str, tuple[int, int]] = {}
    for p in (root / "runs").glob("*/*.md"):
        m = re.search(r"^prompt_version:\s*[\"']?v?(\d+)\.(\d+)", p.read_text(encoding="utf-8", errors="replace"), re.M) \
            if p.parent.name >= since else None
        if m:
            out[p.stem] = (int(m[1]), int(m[2]))
    return out


def updates(since: str, root: Path = ROOT) -> list[tuple]:
    """[(type, kind or "", entry, priority, change line or summary)] of the
    reader-facing updates by fires under the change line rule since a date, and of
    the corrections that returned their entry (v4.163), returned ones first. A
    quiet correction is the normal case and stays out."""
    versions, out = _versions(since, root), []
    if not any(v >= wb.SINCE for v in versions.values()):
        return out
    for p in sorted((root / "entries").glob("*/*.md")):
        e = cl.cm.load_entry(p, root)
        for u in e.get("updates") or []:
            if versions.get(str(u.get("run_id")), (0, 0)) < wb.SINCE or u.get("internal"):
                continue
            c, rtype = u.get("change") or {}, str(u.get("type"))
            if rtype != "update" and not (rtype == "correction" and c):
                continue
            out.append((rtype, str(c.get("kind") or ""), e["id"], str(e.get("priority")),
                        " ".join(str(c.get("line") or u.get("summary") or "").split())[:220]))
    return sorted(out, key=lambda r: (not r[1], r[2]))


def render_updates(rows: list[tuple]) -> str:
    out = ["", "## Updates and the feed", ""]
    if not rows:
        return "\n".join(out + ["No update of a fire under the change line rule (v4.159) in the window"]) + "\n"
    back = sum(bool(r[1]) for r in rows)
    wrong = sum(r[0] == "correction" for r in rows)
    out.append(f"{back} returned to the feed" + (f", {wrong} of them corrections" if wrong else "") + f", {len(rows) - back} quiet")
    out += [f"- {f'returned [{rtype}, {kind}]' if kind else 'quiet'} {eid} ({prio}): {text}" for rtype, kind, eid, prio, text in rows]
    return "\n".join(out) + "\n"


def budget(since: str, root: Path = ROOT) -> dict:
    """Where the entries first published since a date by fires under the word
    budget stand now: within, inside the margin, past it. An entry counts by its
    worst part, and its main analysis on its own too."""
    versions = _versions(since, root)
    out = {"entries": 0, "margin": [], "past": [], "main_margin": 0, "main_past": 0, "main_near": 0, "staged": 0,
           "parts": Counter()}
    for day in sorted((root / "entries").glob("*-*-*")):
        for p in sorted(day.glob("*.md")) if day.name >= since else []:
            e = cl.cm.load_entry(p, root)
            if versions.get(str(e.get("run_id")), (0, 0)) < wb.SINCE:
                continue
            over = wb.over(e)
            out["entries"] += 1
            if over:
                out["margin" if all(inside for *_, inside in over) else "past"].append(e["id"])
            words, bound = wb.main_count(e)
            out["main_near"] += 0.9 * bound <= words <= bound
            out["staged"] += wb.staged(e, wb.split_depth(e, cl.cm.split_update_sections(e.get("body") or "")[0])[0])
            out["main_margin"] += any(c == "main" and inside for c, _, inside in over)
            out["main_past"] += any(c == "main" and not inside for c, _, inside in over)
            out["parts"].update({c for c, _, inside in over if inside})
    return out


def render_budget(b: dict) -> str:
    n = b["entries"]
    out = ["", "## Word budget", ""]
    if not n:
        return "\n".join(out + ["No new entry of a fire under the budget (v4.159) in the window"]) + "\n"

    def share(k: int) -> str:
        return f"{k} of {n} ({100 * k / n:.0f}%)"
    out.append(f"New entries above a bound and inside the margin of {wb.MARGIN}: {share(len(b['margin']))}, past the "
               f"margin: {share(len(b['past']))}. Main analysis alone: {share(b['main_margin'])} inside the margin, "
               f"{share(b['main_past'])} past it, within 10% below it: {share(b['main_near'])}")
    out.append(f"The stage allowance ({wb.STAGES_EXTRA} words for {wb.STAGES_FROM} Detection items or more): "
               f"{share(b['staged'])}")
    if b["parts"]:
        out.append("Parts inside the margin, by entries: " + ", ".join(f"{c} {k}" for c, k in b["parts"].most_common()))
    return "\n".join(out) + "\n"


def render_cve_latency(c: dict | None, entries: int) -> str:
    if c is None:
        return "Latency from CVE records: not measured (--no-cve-records)"
    n = len(c["hours"])
    head = (f"Latency: median {c['median_hours']:.1f} h from the CVE record's first published timestamp to discovered_at "
            f"over {n} of {entries} new critical and high entries. Slowest: "
            + ", ".join(f"{e} ({h:.0f} h)" for h, e in c["hours"][:3])) if n else \
        f"Latency: none of {entries} new critical and high entries has a CVE record that gives hours"
    left = [f"{c[k]} {why}" for k, why in (
        ("no_cve", "without a CVE"), ("no_record", "whose CVEs have no public record"),
        ("day_only", "with a day but no time in the record"), ("early", "on the site before the record"),
        ("over", f"more than {LATE_HOURS} h after it"), ("unread", "with a record not read (API down or call limit)")) if c[k]]
    return (head + (". Left out: " + ", ".join(left) if left else "")
            + (f". Cost: {c['calls']} calls to the CVE API in {c['seconds']:.0f} s" if c["calls"] is not None else ""))


def render_outcomes(o: dict) -> str:
    out = ["", "## Outcomes", ""]
    if not o["entries"]:
        return "\n".join(out + ["Latency and first drops: no new critical or high entry in the window"]) + "\n"
    out.append(render_cve_latency(o.get("cve"), o["entries"]))
    out.append(f"Latency, day precision (the old figure, steps of 24 h, printed for one release): median "
               f"{o['median_hours']:.1f} h from event_date to discovered_at over {o['dated']} of "
               f"{o['entries']} new critical and high entries. Slowest: "
               + ", ".join(f"{e} ({h:.0f} h)" for h, e in o["slowest"]) if o["dated"]
               else f"Latency, day precision: none of {o['entries']} new critical and high entries has an event_date")
    out.append(f"Dropped first: {len(o['dropped'])} of {o['entries']} were dropped by an earlier fire first, by CVE"
               + (":" if o["dropped"] else ""))
    out += [f"- {eid} ({cve}): {run} dropped it for: {why}" for eid, cve, run, why in o["dropped"]]
    return "\n".join(out) + "\n"


def render(rows: list[dict], left_out: list[tuple[str, str]] | None = None) -> str:
    out = ["# Fire review (tools/fire_review.py)", ""]
    total: Counter = Counter()
    agg = {k: Counter() for k in LIST_CLASS}
    for r in rows:
        total.update(r["classes"])
        top = ", ".join(f"{k} {v}" for k, v in r["classes"].most_common(5))
        out.append(f"- {r['run']}: {r['iterations']} verifier iteration(s), first pass {r['first']} "
                   f"({r['truth']} truth, {r['editorial']} editorial, {r['advisory']} advisory): {top}")
        mine, other = _rates(r["restating"])
        out.append(f"  - restating fields, first-pass truth defects: {_rate(mine)}, other claims {_rate(other)}"
                   + (", sheet trial" if r["sheet"] else ""))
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
    window, trial = Counter(), Counter()
    for r in rows:
        window.update(r["restating"])
        if r["sheet"]:
            trial.update(r["restating"])
    out.append(f"Restating fields, first-pass truth defects: {_rate(_rates(window)[0])}, other claims "
               f"{_rate(_rates(window)[1])}. By field: "
               + (", ".join(f"{g} {window[g, 'truth']}/{n}" for (g, w), n in window.most_common()
                            if w == "claims" and g != "other") or "none"))
    n_trial = sum(1 for r in rows if r["sheet"])
    if n_trial:
        (t, n), (ot, on) = _rates(trial)
        verdict = (f"{TRIAL_FIRES - n_trial} more fire(s) before the exit rule applies" if n_trial < TRIAL_FIRES
                   else "no verdict, one side has no claims" if not n or not on
                   else "at or below the other claims: keep the sheet" if t * on <= ot * n
                   else "above the other claims: take the sheet out of the prompt")
        out.append(f"Sheet trial: {n_trial} fire(s), restating fields {_rate((t, n))}, other claims "
                   f"{_rate((ot, on))} (baseline {TRIAL_BASELINE}): {verdict}")
    for name, s in agg.items():
        if s["flags"] or s["missed"]:
            out.append(f"{name}: {s['flags']} flag(s), {s['own']} own-class hit(s), {s['missed']} missed "
                       "(narrow a list whose hits stay under a third, widen one that misses most)")
    table: dict[tuple[str, str, str], Counter] = {}
    for r in rows:
        for k, c in r["yield"].items():
            table.setdefault(k, Counter()).update(c)
    if table:
        out += ["", "## Later passes: yield by scope reason", "",
                "| Pass | In scope because | Earlier ok reads | Claims | Truth | Editorial | Truth rate |",
                "|---|---|---|---|---|---|---|"]
        out += [f"| {k[0]} | {k[1]} | {k[2]} | {c['claims']} | {c['truth']} | {c['editorial']} "
                f"| {100 * c['truth'] / c['claims']:.1f}% |" for k, c in sorted(table.items())]
        out.append("")
    gate = sum(len(r["declined_gate"]) for r in rows)
    out.append(f"Findings declined for the gate: {gate}"
               + (" (each is a gate rule to fix or a finding the verifier got wrong)" if gate else ""))
    if left_out:
        out.append(f"Left out: {len(left_out)} fire(s) in the window: "
                   + ", ".join(f"{rid} ({why})" for rid, why in left_out))
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--since", required=True, help="first fire date, YYYY-MM-DD")
    ap.add_argument("--out", help="also write the review to this file")
    ap.add_argument("--no-cve-records", action="store_true",
                    help=f"do not ask the public CVE API for the timestamps (at most {CVE_CALLS} calls)")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.since):
        ap.error("--since takes YYYY-MM-DD")
    rows, left_out = [review(r) for r in fires(a.since)], omitted(a.since)
    text = render(rows, left_out) if rows or left_out else \
        f"fire_review: no intel fire since {a.since}\n"
    text += render_outcomes(outcomes(a.since, published=None if a.no_cve_records else CveDates())) + render_updates(updates(a.since)) + render_budget(budget(a.since))
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())

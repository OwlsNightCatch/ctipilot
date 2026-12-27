#!/usr/bin/env python3
"""tools/kev_window_diff.py — every CISA KEV addition in the window, and which
of them the store has never covered.

Why this exists
---------------
CISA KEV is the pipeline's single highest-value vulnerability source: a listing
is jurisdiction-agnostic confirmation that a flaw is exploited in the wild
(`prompts/cti-run.md` PD-13), which is the fact that most often forces an
out-of-band response for the constituency. Sweeping it has always been a
research sub-agent's job, and a sub-agent returns what it *noticed* — so a KEV
addition can be silently skipped without ever producing a borderline-drop line,
and nothing downstream can tell the difference between "considered and dropped"
and "never seen".

The 2026-08-30 quality audit found exactly that: the 2026-08-28 catch-up fire
fetched the KEV feed and surfaced four in-window additions while
CVE-2026-21962 (Oracle HTTP Server / WebLogic Proxy Plug-in, CVSS 10.0, KEV
2026-08-24, exploited since January) and CVE-2026-60004 (Gitea, CVSS 9.8, KEV
2026-08-25, confirmed exploited) went unmentioned in every artefact of the run.

This tool makes the sweep mechanical instead of attentional. It is deliberately
dumb: it lists what is in the window and says which ids the store has never
recorded. Judgement stays with the agent — an uncovered row may well be out of
scope (PD-11), and saying so in the run record is a valid disposition. What is
no longer possible is not knowing the row existed.

Usage
-----
    python3 tools/kev_window_diff.py --since 2026-08-24
    python3 tools/kev_window_diff.py --window-hours 26          # gap-derived
    python3 tools/kev_window_diff.py --since 2026-08-24 --json  # machine-readable
    python3 tools/kev_window_diff.py --since 2026-08-24 --kev-file kev.json
    python3 tools/kev_window_diff.py --window-hours 26 --run-id "$RUN_ID"
        # ^ the shape a fire should use: also writes work/<run-id>/kev-window.txt,
        #   so the forensic artefact exists without depending on a shell redirect.

Coverage is an entry's `cves[]` record. Four states: COVERED (an entry
carries the CVE and already says exploited / cisa-kev), COVERED-STALE (an
entry carries it but does not yet say exploited: the listing is the PD-13
exploitation-status change, an `update` record), MENTION-ONLY (only
`state/cves_seen.json` knows it, from a body mention), NOT COVERED.

Exit codes: 0 always when the feed was read (uncovered rows are information,
not a gate failure); 2 when the KEV feed could not be fetched or parsed.

Stdlib only, like every other tool in this directory. The feed itself is read
through `tools/fetch_source.py cisa-kev` because cisa.gov 403s the routine UA.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "tools"))

import cadence  # noqa: E402
import content_model as cm  # noqa: E402

KEV_FILE = "kev-window.txt"
KEV_MIN_ROWS = 1500  # the catalog held 1867 rows on 2026-12-27

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.I)


def _fetch_kev(kev_file: Path | None) -> dict:
    if kev_file is not None:
        return json.loads(kev_file.read_text(encoding="utf-8"))
    proc = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "fetch_source.py"), "cisa-kev"],
        capture_output=True, text=True, timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"fetch_source.py cisa-kev exited {proc.returncode}: "
                           f"{proc.stderr.strip()[:400]}")
    return json.loads(proc.stdout)


RANSOMWARE_DAYS = 365  # a listing older than this before the window is background, not news

# v4.26: an entry whose text says a CVE is not on KEV, while the catalog lists
# it and nothing in the entry reports the addition. The 2026-11-28 fire
# classed CISA's Drupal listing as bookkeeping; the entry's 2026-11-26 section
# still said "not on the list" and only verifier iteration 7 caught it.
_NOT_KEV_RE = re.compile(
    r"\bnot (?:yet )?(?:on|in|listed (?:on|in)|added to) (?:CISA'?s? )?(?:the )?"
    r"(?:KEV|Known Exploited|list\b|catalog)|\b(?:absent from|missing from) (?:CISA'?s? )?(?:the )?KEV"
    r"|\bKEV (?:does not|doesn't) list|\bno KEV (?:listing|entry)", re.I)
_KEV_ADDED_RE = re.compile(
    r"\b(?:added|listed|lists|adds|addition)\b[^.]{0,60}\b(?:KEV|Known Exploited)"
    r"|\bKEV\b[^.]{0,40}\b(?:added|lists|listed|since|flags|marks)\b", re.I)
# v4.121: a "not on KEV" sentence that names other CVE ids and not this one is
# about another flaw. The 2026-12-13 audit's KEV-CONTRADICTED row on the
# NemesIIS entry came from Previdian's "not in CISA's catalogue" about the
# separate IIS2Bleed CVE, in an entry whose summary reports the listing.
_SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z\[(*])")


def says_not_kev(text: str, cve: str) -> bool:
    """True when `text` says `cve` is not on KEV and nowhere reports a listing.

    A negative sentence counts for `cve` when it names `cve` or no CVE id at
    all; one that names only other ids is about those flaws."""
    cve = cve.upper()
    hit = False
    for sent in _SENT_SPLIT_RE.split(text):
        if not _NOT_KEV_RE.search(sent):
            continue
        ids = {m.upper() for m in CVE_RE.findall(sent)}
        if ids and cve not in ids:
            continue
        hit = True
        break
    return hit and not _KEV_ADDED_RE.search(_NOT_KEV_RE.sub(" ", text))


def _store_cve_ids() -> tuple[dict[str, dict], set[str]]:
    """({cve: {"entry": id, "exploited": bool}} for every CVE an entry's
    `cves[]` carries, {cve ids only in state/cves_seen.json}).

    Coverage means an entry's `cves[]` record, never the flat index alone:
    the index also holds CVEs an entry body merely mentions (history,
    comparisons), and 71 KEV CVEs were reported "covered" that way in the
    2026-09-29 tooling review while no entry told the reader they were
    exploited. `stale` lists every carrying entry whose record does not yet
    say `exploited` or `cisa-kev`: for each, the listing is the PD-13
    exploitation-status change that ships as an `update` record (an entry
    whose summary still says "no known exploitation" misleads its reader even
    when a later entry covers the exploitation).
    """
    covered: dict[str, dict] = {}
    entries_dir = ROOT / "entries"
    if entries_dir.is_dir():
        for day in sorted(entries_dir.iterdir()):
            if not day.is_dir() or not cm.DATE_RE.match(day.name):
                continue
            for path in sorted(day.glob("*.md")):
                try:
                    entry = cm.load_entry(path, root=ROOT)
                except Exception:  # noqa: BLE001 — a parse error is not this tool's finding
                    continue
                data = entry.data if hasattr(entry, "data") else entry
                text_all = " ".join(str(data.get(k) or "") for k in ("summary", "body"))
                says_ransomware = ("ransomware" in (data.get("tags") or [])
                                   or "ransomware" in str(data.get("summary") or "").lower()
                                   or "ransomware" in str(data.get("body") or "").lower())
                for rec in (data.get("cves") or []):
                    cid = str((rec or {}).get("id") or "").upper()
                    if not cid:
                        continue
                    status = set((rec or {}).get("status") or [])
                    eid = data.get("id", str(path))
                    cur = covered.setdefault(cid, {"entry": eid, "stale": [], "entries": [],
                                                   "ransomware": False, "says_not_kev": [],
                                                   "untagged": [], "tagged": []})
                    if says_not_kev(text_all, cid):
                        cur["says_not_kev"].append(eid)
                    cur["entry"] = eid  # newest carrying entry
                    cur["entries"].append(eid)
                    cur["ransomware"] = cur["ransomware"] or says_ransomware
                    if "cisa-kev" in status:
                        cur["tagged"].append(eid)
                    if not status & {"exploited", "cisa-kev"}:
                        cur["stale"].append(eid)
                    elif "cisa-kev" not in status and not data.get("migrated_from"):
                        # v4.88: exploited but not tagged, so data/cves.json
                        # says kev false for a listed CVE. Legacy (migrated)
                        # entries stay as they are (operator, 2026-12-04).
                        cur["untagged"].append(eid)
    index_only: set[str] = set()
    index = ROOT / "state" / "cves_seen.json"
    if index.is_file():
        data = json.loads(index.read_text(encoding="utf-8"))
        for rec in data.get("cves", []):
            cid = str(rec.get("id") or "").upper()
            if cid and cid not in covered:
                index_only.add(cid)
    return covered, index_only


def kev_untagged(vulns: list, covered_map: dict) -> list[dict]:
    """Every KEV-listed CVE whose carrying entry says exploited but not
    `cisa-kev`, store-wide (v4.88). `data/cves.json` documents `kev` as "a
    CVE on the CISA KEV list", and on 2026-12-06 sixteen listed CVEs read
    false there because the listing came after an entry that already called
    the flaw exploited: PD-13 called the tag bookkeeping and no fire wrote
    it. Each row is one internal record on each entry."""
    rows = []
    for v in vulns:
        cid = str(v.get("cveID") or "").upper()
        cov = covered_map.get(cid)
        if cov and cov.get("untagged"):
            rows.append({"cve": cid, "date_added": v.get("dateAdded"),
                         "entries": sorted(set(cov["untagged"]))})
    rows.sort(key=lambda r: (str(r["date_added"]), r["cve"]))
    return rows


def kev_removed(vulns: list, covered_map: dict) -> list[dict]:
    """Every CVE an entry marks `cisa-kev` that the catalog no longer holds,
    store-wide (2026-12-27 audit). CISA took PingIDM's CVE-2026-80325 and
    CVE-2026-80326 out on 2026-12-17 and the entry kept saying listed for nine
    days, because every other check starts from the rows the catalog has. A
    short catalog is a bad read and removes nothing."""
    if len(vulns) < KEV_MIN_ROWS:
        return []
    listed = {str(v.get("cveID") or "").upper() for v in vulns}
    return [{"cve": cid, "entries": sorted(set(cov["tagged"]))}
            for cid, cov in sorted(covered_map.items()) if cov.get("tagged") and cid not in listed]


def _now_from_args(args: argparse.Namespace) -> datetime:
    """The Phase 0 network-verified start (--now, else the run id), never the
    container clock when either is given: the clock has been days wrong."""
    if args.now:
        return datetime.strptime(args.now, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T(\d{2})(\d{2})Z-", str(args.run_id or ""))
    if m:
        return datetime.strptime(f"{m.group(1)}T{m.group(2)}:{m.group(3)}:00Z",
                                 "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return datetime.now(timezone.utc)


def _since_from_args(args: argparse.Namespace) -> date:
    if args.since:
        # KEV `dateAdded` is a calendar date, so a window-start timestamp (the
        # audit passes its `AUDIT_START`, e.g. 2026-10-18T13:07:08Z) counts from
        # its UTC date; through 2026-10-25 a timestamp crashed fromisoformat.
        return date.fromisoformat(str(args.since)[:10])
    now, run_id = _now_from_args(args), str(args.run_id or "")
    hours = args.window_hours
    if hours is None:
        hours = cadence.window(now, cadence.last_sweep(now, root=ROOT))["window_hours"]
    since = (now - timedelta(hours=hours)).date()
    if run_id.endswith("-intel"):
        # A fire whose KEV read failed wrote no kev-window.txt, and its own
        # start still closed the window: this one goes back to the last good read.
        last = cadence.last_good(run_id, now, lambda d: (d / KEV_FILE).is_file(), root=ROOT)
        if last is not None:
            since = min(since, last.date())
    return since


def main() -> int:
    p = argparse.ArgumentParser(
        description="List CISA KEV additions inside a window and flag the ones "
                    "the content store has never covered.")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--since", metavar="YYYY-MM-DD[THH:MM:SSZ]",
                   help="earliest KEV dateAdded to report (inclusive)")
    g.add_argument("--window-hours", type=float, metavar="N",
                   help="derive --since from now minus N hours (default: the hours since the last sweep, "
                        "and with an intel --run-id never later than the last fire's good KEV read)")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    p.add_argument("--kev-file", type=Path,
                   help="read the KEV catalog from a local JSON file instead of fetching")
    p.add_argument("--now", metavar="YYYY-MM-DDTHH:MM:SSZ",
                   help="the run's verified start (Phase 0 STARTED); default: derived "
                        "from --run-id, else the container clock")
    p.add_argument("--store-untagged", action="store_true",
                   help="also list, store-wide, every KEV-listed CVE whose carrying entry says "
                        "exploited but not cisa-kev (the audit's sweep, v4.88)")
    p.add_argument("--force", action="store_true",
                   help="replace an existing work/<run-id>/kev-window.txt")
    p.add_argument("--run-id", metavar="RUN_ID",
                   help="also persist this report to work/<RUN_ID>/kev-window.txt "
                        "(the forensic artefact the run record's KEV note refers to)")
    args = p.parse_args()

    since = _since_from_args(args)

    try:
        kev = _fetch_kev(args.kev_file)
    except Exception as e:  # noqa: BLE001
        print(f"FATAL: could not read the CISA KEV catalog — {e}", file=sys.stderr)
        return 2

    vulns = kev.get("vulnerabilities")
    if not isinstance(vulns, list):
        print("FATAL: KEV payload has no `vulnerabilities` list", file=sys.stderr)
        return 2

    covered_map, index_only = _store_cve_ids()

    rows = []
    for v in vulns:
        added = str(v.get("dateAdded") or "")
        if not added or added < since.isoformat():
            continue
        cid = str(v.get("cveID") or "").upper()
        cov = covered_map.get(cid)
        state = ("covered" if cov and not cov["stale"] else
                 "stale" if cov else
                 "mentioned" if cid in index_only else "uncovered")
        rows.append({
            "cve": cid,
            "date_added": added,
            "vendor": v.get("vendorProject"),
            "product": v.get("product"),
            "name": v.get("vulnerabilityName"),
            "ransomware": v.get("knownRansomwareCampaignUse"),
            "state": state,
            "covered": state == "covered",
            "covered_by": (", ".join(cov["stale"]) if cov and cov["stale"] else cov["entry"]) if cov else None,
            **({"untagged": sorted(set(cov["untagged"]))} if cov and cov.get("untagged") else {}),
        })
    rows.sort(key=lambda r: (r["date_added"], r["cve"]))
    uncovered = [r for r in rows if r["state"] != "covered"]

    # CISA flips `knownRansomwareCampaignUse` from Unknown to Known without a
    # date, long after the listing (CVE-2026-63077, TeamCity: Unknown on the
    # 2026-09-18 catalog, Known by 2026-09-30, found by hand in the 2026-09-30
    # audit). Any covered CVE listed in the last RANSOMWARE_DAYS whose KEV record
    # says Known while no carrying entry mentions ransomware is a development
    # the reader has not been told about. Store-wide, not windowed, because
    # the flip carries no date.
    known_since = (since - timedelta(days=RANSOMWARE_DAYS)).isoformat()
    ransomware_rows = []
    for v in vulns:
        cid = str(v.get("cveID") or "").upper()
        cov = covered_map.get(cid)
        if (str(v.get("knownRansomwareCampaignUse") or "").lower() == "known" and cov
                and not cov["ransomware"] and str(v.get("dateAdded") or "") >= known_since):
            ransomware_rows.append({"cve": cid, "date_added": v.get("dateAdded"),
                                    "vendor": v.get("vendorProject"), "product": v.get("product"),
                                    "entries": sorted(set(cov["entries"]))})
    ransomware_rows.sort(key=lambda r: (str(r["date_added"]), r["cve"]))

    contradicted = []
    for v in vulns:
        cid = str(v.get("cveID") or "").upper()
        cov = covered_map.get(cid)
        if cov and cov.get("says_not_kev"):
            contradicted.append({"cve": cid, "date_added": v.get("dateAdded"),
                                 "entries": sorted(set(cov["says_not_kev"]))})
    contradicted.sort(key=lambda r: (str(r["date_added"]), r["cve"]))

    untagged = kev_untagged(vulns, covered_map) if args.store_untagged else []
    removed = kev_removed(vulns, covered_map)

    if args.json:
        payload = json.dumps({"since": since.isoformat(), "total_in_window": len(rows),
                              "uncovered": len(uncovered), "rows": rows,
                              "ransomware_unreflected": ransomware_rows,
                              "kev_contradicted": contradicted,
                              "kev_removed": removed,
                              **({"kev_untagged": untagged} if args.store_untagged else {})}, indent=2)
        print(payload)
        _persist(args.run_id, payload, args.force)
        return 0

    out = [f"CISA KEV additions since {since.isoformat()}: {len(rows)} "
           f"({len(uncovered)} not covered by the store)", ""]
    if not rows:
        out.append("  none — the window carries no KEV additions")
    for r in rows:
        mark = {"covered": "COVERED      ", "stale": "COVERED-STALE",
                "mentioned": "MENTION-ONLY ", "uncovered": "NOT COVERED  "}[r["state"]]
        out.append(f"  {mark} {r['date_added']}  {r['cve']:18s} {r['vendor']} {r['product']}")
        out.append(f"                {r['name']}")
        if r["state"] == "covered":
            out.append(f"                already in: {r['covered_by']}")
            if r.get("untagged"):
                out.append(f"                `cisa-kev` missing on: {', '.join(r['untagged'])}: one internal "
                           "record on each adding it (PD-13)")
        elif r["state"] == "stale":
            out.append(f"                carried by {r['covered_by']}, whose cves[] record does not "
                       "yet say exploited: the KEV listing is an exploitation-status change (PD-13), "
                       "an `update` record on that entry")
        elif r["state"] == "mentioned":
            out.append("                only mentioned in an entry body (state/cves_seen.json); no "
                       "entry covers it as a finding")
    if uncovered:
        out += ["", "Every NOT COVERED, MENTION-ONLY and COVERED-STALE row needs a disposition "
                    "in this run: a new entry, an `update` changelog record on the entry that "
                    "already covers the finding (for COVERED-STALE: the record that moves its "
                    "cves[].status to exploited), or an explicit `borderline-drop:` line in the "
                    "run record saying why it is out of scope (PD-11). Silence is not a disposition."]
    if ransomware_rows:
        out += ["", f"RANSOMWARE-UNREFLECTED: {len(ransomware_rows)} covered CVE(s) whose KEV record "
                    "marks known ransomware campaign use while no carrying entry mentions ransomware"]
        for r in ransomware_rows:
            out.append(f"  RANSOMWARE    {r['date_added']}  {r['cve']:18s} {r['vendor']} {r['product']}")
            out.append(f"                carried by {', '.join(r['entries'])}")
        out += ["", "Each RANSOMWARE row is a development on a covered finding: an `update` record on "
                    "the entry (the ransomware flag, cited to the KEV catalog, and what it changes for "
                    "the reader), or an explicit `borderline-drop:` line saying why it does not matter "
                    "(for example, the CVE is historical background in an actor entry)."]
    if contradicted:
        out += ["", f"KEV-CONTRADICTED: {len(contradicted)} KEV-listed CVE(s) carried by an entry whose "
                    "text says the flaw is not on KEV and never reports the listing"]
        for r in contradicted:
            out.append(f"  KEV-CONTRADICTED {r['date_added']}  {r['cve']:18s} in {', '.join(r['entries'])}")
        out += ["", "Each KEV-CONTRADICTED row is a stale statement a reader acts on: an `update` "
                    "record on the entry citing the catalog listing (the stale sentence fixed where "
                    "it stands, declared in the record), or a `borderline-drop:` line when the "
                    "sentence is historically dated and already superseded in the entry."]
    if removed:
        out += ["", f"KEV-REMOVED: {len(removed)} CVE(s) an entry marks `cisa-kev` that the catalog no longer holds"]
        for r in removed:
            out.append(f"  KEV-REMOVED  {r['cve']:18s} in {', '.join(r['entries'])}")
        out += ["", "Each KEV-REMOVED row is an `update` record on the entry: take `cisa-kev` out of the status, and "
                    "say what CISA states about the removal. Whether the flaw still counts as exploited follows the "
                    "entry's other sources, and the priority is judged again (PD-13)."]
    if args.store_untagged:
        out += ["", f"KEV-UNTAGGED (store-wide): {len(untagged)} KEV-listed CVE(s) whose carrying entry "
                    "says exploited but not `cisa-kev`" + ("" if untagged else ": none")]
        for r in untagged:
            out.append(f"  KEV-UNTAGGED  {r['date_added']}  {r['cve']:18s} in {', '.join(r['entries'])}")
        if untagged:
            out += ["", "Each KEV-UNTAGGED row is bookkeeping: `cisa-kev` added to that CVE's status "
                        "through one internal record per entry (`update --internal --fields cves`, no "
                        "section, no re-float). Legacy (migrated) entries are left out."]
    report = "\n".join(out)
    print(report)
    _persist(args.run_id, report, args.force)
    return 0


def _persist(run_id: str | None, report: str, force: bool = False) -> None:
    """Write the report to work/<run-id>/kev-window.txt.

    The artefact requirement in `prompts/cti-run.md` Phase 0 step 8 (step 6b before v4.26) was purely
    attentional through v4.9 — it asked the fire to `tee` the output — and two
    consecutive audit windows (2026-08-30 → 09-06 and 09-06 → 09-13) found that
    not one fire of fourteen ever wrote the file, even while most discharged the
    KEV duty correctly in prose. A duty that depends on remembering a shell
    redirect is a duty that decays; running the tool now discharges it.
    """
    if not run_id:
        return
    dest = ROOT / "work" / run_id / KEV_FILE
    if dest.is_file() and not force:
        # v4.26: the main agent writes it in Phase 0; a research sub-agent that
        # re-runs the tool (2026-12-02 S1) must not replace the run's artefact.
        print(f"\n[kev-window] {dest.relative_to(ROOT)} exists — not overwritten "
              "(the Phase 0 artefact; --force replaces it)", file=sys.stderr)
        return
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(report + "\n", encoding="utf-8")
        print(f"\n[kev-window] persisted to {dest.relative_to(ROOT)}", file=sys.stderr)
    except OSError as e:  # noqa: BLE001 — never fail the sweep over the artefact
        print(f"[kev-window] could not persist artefact: {e}", file=sys.stderr)


if __name__ == "__main__":
    raise SystemExit(main())

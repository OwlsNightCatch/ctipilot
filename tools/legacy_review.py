#!/usr/bin/env python3
"""Legacy re-verification queue: the v2-brief entries no audit has checked (v4.19).

Why this exists. 478 of the store's 966 entries (May to July 2026) were
migrated from the v2 daily briefs by a one-shot migration, before claim
verification, inline citations and the entry lifecycle existed. The weekly
quality audit re-verifies only its trailing window, so before 2026-09-30 only 3
of those entries had ever received a record from an audit. When the 2026-09-30 audit
did look, it found claims no source makes: a state attribution a national
authority never published (ABW water plants), victims attributed to the wrong
exploitation wave and five CVEs marked exploited where the vendor reported one
(Ivanti EPMM), invented kernel package versions, a regulator review that never
opened (Eurail), statistics absent from the cited report (Dragos), plus 24
legacy "UPDATE" entries that were never folded into the finding they update.

The queue makes the backlog finite and visible. Each audit takes the next
batch (oldest first), re-verifies every entry against fetched primaries,
fixes what is wrong through the entry's changelog (a correction, or a fold of
a duplicate with tools/fold_entries.py), and marks the batch done.

    python3 tools/legacy_review.py --init            # (re)build the queue from the store, keeping statuses
    python3 tools/legacy_review.py --next 20         # the next pending batch, oldest first
    python3 tools/legacy_review.py --done <run-id> <entry-id> [...]   # mark reviewed
    python3 tools/legacy_review.py --stats           # pending / reviewed counts

The second queue (v4.158, `--unaudited` with any mode): the high and critical
entries of July to September 2026 that no audit has read claim by claim. The
audits of those months gave most of them one verdict per entry, before the
claim ledger existed (2026-10-18), and later audits still found source misreads
in entries of that time. The weekly audit takes 30 into its truth passes until
the queue is empty (operator decision of 2026-12-27, 15 before):

    python3 tools/legacy_review.py --unaudited --init       # add the entries, drop the ones an audit has read since
    python3 tools/legacy_review.py --unaudited --next 30    # entry files: critical first, then no audit verdict at all, then most used
    python3 tools/legacy_review.py --unaudited --done <run-id> [<entry-id> ...]
                                                            # mark reviewed what the run's truth passes answered in full
    python3 tools/legacy_review.py --unaudited --stats

State: state/legacy_review.json, {"entries": {id: {"status": "pending"|"reviewed"|"folded",
"run_id": …}}, "answered": {id: the last audit that answered its whole claim ledger},
"verdicts": {id: "<audit> <its verdict on the entry>"}}. The last two outlive the
audits' folders under work/, which keep 14 days (v4.167). An entry that no longer exists (folded into its survivor) is
marked "folded" by --init. A row of the second queue starts as "unaudited", so
the site's "not re-verified" label and the legacy counts leave it alone. Stdlib only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "tools"))
import content_model as cm  # noqa: E402
import work_state  # noqa: E402

STATE = ROOT / "state" / "legacy_review.json"


def _load() -> dict:
    if STATE.is_file():
        return json.loads(STATE.read_text(encoding="utf-8"))
    return {"schema": 1, "description": "", "entries": {}}


def _save(d: dict) -> None:
    for key in ("entries", "answered", "verdicts"):
        if key in d:
            d[key] = dict(sorted(d[key].items()))
    STATE.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def _legacy_ids() -> tuple[set[str], dict[str, set[str]]]:
    ids: set[str] = set()
    audited: dict[str, set[str]] = {}
    for e in cm.collect_entries():
        if str(e.get("migrated_from") or "").startswith("briefs/"):
            ids.add(e["id"])
            audited[e["id"]] = {str(r.get("run_id")) for r in (e.get("updates") or [])
                                if isinstance(r, dict) and "audit" in str(r.get("run_id") or "")}
    return ids, audited


UNAUDITED_WINDOW = ("2026-07-01", "2026-09-30")   # later entries met claim-by-claim audits from the start
_PRIORITY = {"critical": 0, "high": 1}


def _audit_records(e: dict) -> list[str]:
    return [str(r.get("run_id")) for r in e.get("updates") or []
            if isinstance(r, dict) and str(r.get("run_id") or "").endswith("-audit")]


def _answered(work: Path) -> tuple[set[str], set[str]]:
    """(entries whose every ledger claim a run's truth passes gave a verdict row,
    entries with a claim left open). A ledger names an entry above its claims
    (v4.94) or on each claim."""
    done, partly = set(), set()
    for ledger in sorted(work.glob("truth-*.ledger.yaml")):
        rows_file = ledger.with_name(ledger.name.replace(".ledger.", ".claims."))
        rows = set(re.findall(r"\b[0-9a-f]{10}\b", rows_file.read_text(encoding="utf-8"))) if rows_file.is_file() else set()
        claims: dict[str, set[str]] = {}
        eid = cid = ""
        for line in ledger.read_text(encoding="utf-8").split("\npages:")[0].splitlines():
            if m := re.match(r"""  - claim_id: ["']?([0-9a-f]{10})""", line):
                cid = m.group(1)
                if eid:
                    claims[eid].add(cid)
            elif m := re.match(r"  # entry: (\S+)", line):
                eid = m.group(1)
                claims.setdefault(eid, set())
            elif not eid and (m := re.match(r"    entry: (\S+)", line)):
                claims.setdefault(m.group(1), set()).add(cid)
        for name, ids in claims.items():
            (done if ids and ids <= rows else partly).add(name)
    return done - partly, partly


def _newest(*sides: dict[str, str]) -> dict[str, str]:
    """The value of the later audit per entry. Every value begins with its run id."""
    out: dict[str, str] = {}
    for side in sides:
        for eid, value in side.items():
            if value[:16] >= out.get(eid, "")[:16]:
                out[eid] = value
    return out


def fold_work(folders: list[Path]) -> tuple[dict, dict]:
    """(state/legacy_review.json, the same with what these audits answered and
    how they judged each entry of the second queue's months)."""
    old = _load()
    audits = sorted(f for f in folders if f.name.endswith("-audit"))
    ids = {e["id"] for e in cm.collect_entries() if UNAUDITED_WINDOW[0] <= e["id"][:10] <= UNAUDITED_WINDOW[1]
           and not e.get("migrated_from")}
    return old, {**old, "answered": _newest(old.get("answered") or {},
                                            {k: v for k, v in _folder_answers(audits).items() if k in ids}),
                 "verdicts": _newest(old.get("verdicts") or {}, _folder_verdicts(audits, ids))}


def save_work(folders: list[Path]) -> bool:
    old, new = fold_work(folders)
    if new == old:
        return False
    _save(new)
    return True


def _folder_answers(audits: list[Path]) -> dict[str, str]:
    return {eid: work.name for work in audits for eid in _answered(work)[0]}


def _claim_audits() -> dict[str, str]:
    """entry id -> the last audit whose truth pass answered its claim ledger."""
    return _newest(_load().get("answered") or {}, _folder_answers(sorted((ROOT / "work").glob("*-audit"))))


def _entry_verdicts(ids: set[str]) -> dict[str, str]:
    """entry id -> "<day> <verdict>" of the last audit that judged it as a whole."""
    got = _newest({k: v for k, v in (_load().get("verdicts") or {}).items() if k in ids},
                  _folder_verdicts(sorted((ROOT / "work").glob("*-audit")), ids))
    return {eid: f"{v[:10]} {v.split(' ', 1)[1]}" for eid, v in got.items()}


def _folder_verdicts(audits: list[Path], ids: set[str]) -> dict[str, str]:
    """entry id -> "<run id> <verdict>" of the last of these audits that judged it."""
    out: dict[str, str] = {}
    for f in (f for work in audits for f in sorted(work.glob("truth-*.yaml"))):
        if f.name.count(".") != 1:
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        for eid in ids:
            at = text.find(eid)
            if at >= 0:
                m = re.search(r"""verdict["']?\s*:\s*["']?([\w-]+)""", text[at:at + 1500])
                out[eid] = f"{f.parent.name} {m.group(1) if m else 'read'}"
    return out


def _uses(entries: list[dict]) -> dict[str, int]:
    """entry id -> newer entries that reference it or share a CVE or an entity
    key with it: the fires that compose them read it as covered ground."""
    keys = {e["id"]: {str(k) for k in e.get("entities") or []}
            | {str(c.get("id")) for c in e.get("cves") or [] if isinstance(c, dict)} for e in entries}
    refs = {e["id"]: {str(r.get("id") if isinstance(r, dict) else r) for r in e.get("references") or []}
            for e in entries}
    return {a: sum(1 for b in keys if b[:10] > a[:10] and (a in refs[b] or keys[a] & keys[b])) for a in keys}


def unaudited(d: dict, entries: list[dict]) -> list[str]:
    """The ids of the second queue that are still open, whatever their row says."""
    seen = _claim_audits()
    return [e["id"] for e in entries
            if UNAUDITED_WINDOW[0] <= e["id"][:10] <= UNAUDITED_WINDOW[1] and e.get("priority") in _PRIORITY
            and not e.get("migrated_from") and not _audit_records(e) and e["id"] not in seen
            and (d["entries"].get(e["id"]) or {}).get("status", "unaudited") == "unaudited"]


def _main_unaudited(a, d: dict) -> int:
    entries = list(cm.collect_entries())
    rows = d["entries"]
    if a.done:
        run_id, *eids = a.done
        done, partly = _answered(ROOT / "work" / run_id)
        mine = {eid for eid, r in rows.items() if r.get("status") == "unaudited"}
        eids = eids or sorted(mine & done)
        bad = [eid for eid in eids if eid not in mine or eid not in done]
        for eid in bad:
            print(f"not marked: {eid}: " + ("not open in the queue" if eid not in mine else
                                            "claims without a verdict row" if eid in partly else
                                            f"in no truth ledger of {run_id}"), file=sys.stderr)
        for eid in set(eids) - set(bad):
            rows[eid] = {"status": "reviewed", "run_id": run_id}
        d.update({k: v for k, v in fold_work([ROOT / "work" / run_id])[1].items() if k in ("answered", "verdicts")})
        _save(d)
        print(f"marked reviewed: {len(set(eids) - set(bad))}")
    open_ids = unaudited(d, entries)
    if a.init:
        for eid in open_ids:
            rows.setdefault(eid, {"status": "unaudited", "run_id": None})
        by_id = {e["id"]: e for e in entries}
        claims = _claim_audits()
        for eid, r in rows.items():
            if r.get("status") != "unaudited" or eid in open_ids:
                continue
            if eid not in by_id:
                r["status"] = "folded"
            elif run := claims.get(eid) or (_audit_records(by_id[eid]) or [None])[-1]:
                r.update(status="reviewed", run_id=run)
        _save(d)
    verdicts = _entry_verdicts(set(open_ids))
    if a.next:
        prio, uses = {e["id"]: e.get("priority") for e in entries}, _uses(entries)
        order = sorted(open_ids, key=lambda i: (_PRIORITY[prio[i]], i in verdicts, -uses[i], i))
        for eid in order[:a.next]:
            print(f"entries/{eid}.md  # {prio[eid]}, {uses[eid]} newer entries build on it, "
                  + (f"last audit verdict {verdicts[eid]}" if eid in verdicts else "no audit verdict"))
        return 0
    print(f"unaudited July to September high and critical: {len(open_ids)} open, "
          f"{len(open_ids) - len(verdicts)} of them without any audit verdict")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--init", action="store_true")
    g.add_argument("--next", type=int, metavar="N")
    g.add_argument("--done", nargs="+", metavar="RUN_ID ENTRY_ID")
    g.add_argument("--stats", action="store_true")
    ap.add_argument("--unaudited", action="store_true",
                    help="work on the second queue: high and critical entries of July to September 2026 "
                         "that no audit has read claim by claim")
    a = ap.parse_args(argv)
    d = _load()
    d["description"] = ("Re-verification queue for entries migrated from the v2 daily briefs "
                        "(tools/legacy_review.py; prompts/quality-audit.md Phase 1).")
    if a.unaudited:
        return _main_unaudited(a, d)
    if a.init:
        ids, audited = _legacy_ids()
        for eid in ids:
            d["entries"].setdefault(eid, {"status": "pending", "run_id": None})
        for eid, rec in d["entries"].items():
            if eid not in ids and rec.get("status") == "pending":
                rec["status"] = "folded"
        _save(d)
    elif a.next:
        ids, _ = _legacy_ids()
        pending = sorted(eid for eid, r in d["entries"].items() if r.get("status") == "pending" and eid in ids)
        for eid in pending[:a.next]:
            print(eid)
        return 0
    elif a.done:
        run_id, *eids = a.done
        for eid in eids:
            d["entries"][eid] = {"status": "reviewed", "run_id": run_id}
        _save(d)
    counts: dict[str, int] = {}
    for r in d["entries"].values():
        counts[r.get("status") or "?"] = counts.get(r.get("status") or "?", 0) + 1
    print("legacy review:", ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

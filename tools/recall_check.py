#!/usr/bin/env python3
"""tools/recall_check.py: does the store carry what two European authorities rate high?

The audit judges completeness with its own sweeps, so it shares their blind
spots. This check asks someone else. NCSC-NL labels every advisory with
likelihood and impact, and `[H/H]` is its highest class. CERT-EU publishes an
advisory only for a flaw it finds critical or high. For each such advisory of
a date range the tool says whether an entry covers it, and at which priority.

    python3 tools/recall_check.py --since 2026-12-11
    python3 tools/recall_check.py --since 2026-12-11 --until 2026-12-18 --json

An advisory is in the range when it was issued or revised in it.

States
------
- COVERED  an entry's `cves[]` carries at least one of the advisory's CVEs.
- BY NAME  the advisory gives no CVE id (or could not be read), and an entry
           active since 14 days before the range is about its product.
- ABSENT   no entry carries any of its CVEs. The row adds what is known: an
           entry that names a CVE in its text, a recent entry on the same
           product, or the drop line of an earlier fire.
- UNREAD   the advisory could not be read. No verdict, never an ABSENT.

The closing list holds the ABSENT rows, the covered ones whose entry is below
`high`, and the covered ones whose worst CVE (CVSS 9.0 or more) no entry
carries. A label is a lead for the auditor, never a target: a product outside
the constituency may stay absent.

The tool writes nothing. A source that cannot be read is reported as an error
and gives no verdict. Exit 0 when both sources were listed, 2 when one was not.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import signal
import sys
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coverage_lookup  # noqa: E402
import fetch_source as fs  # noqa: E402
import lookup  # noqa: E402

NCSC_NL_CHANGES = "https://advisories.ncsc.nl/csaf/v2/changes.csv"
NCSC_NL_PAGE = "https://advisories.ncsc.nl/advisory?id="
RATING_RE = re.compile(r"\[([HML])/([HML])\]")
NAME_DAYS = 14
WORST = 9.0
RANK = {"critical": 0, "high": 1, "notable": 2, "routine": 3}
# words an advisory title adds to the product's own name
FILLER = {"series", "product", "products", "producten", "software", "devices", "webservers", "networks"}


def _subject(title: str) -> str:
    """What an advisory title is about, its Dutch connecting words in English."""
    tail = " ".join(re.split(r"\b(?:in|affecting)\s+", title, maxsplit=1)[-1].split())
    return tail.replace(" en ", " and ").replace(" door ", " by ")


def products_of(title: str) -> list[str]:
    """The product names in an advisory title, "… verholpen in A en B" (NCSC-NL)
    or "Critical Vulnerability in A and B" (CERT-EU)."""
    tail = re.sub(r"\([^)]*\)|-producten\b", " ", _subject(title))
    out = []
    for part in re.split(r",|\s(?:and|&|by)\s", tail):
        name = " ".join(w for w in part.split() if w.lower() not in FILLER)
        if name:
            out.append(name)
    return out


# ---------------------------------------------------------------------------
# the two sources: each returns (advisories, errors, notes, listed)
# ---------------------------------------------------------------------------

def _csaf_rating(doc: dict) -> str:
    """NCSC-NL's class from its CSAF: the notes `Kans` (likelihood) and `Schade` (impact)."""
    notes = {n.get("title"): str(n.get("text") or "") for n in doc["document"].get("notes") or []}
    return "/".join((notes.get(k) or "?")[:1].upper() for k in ("Kans", "Schade"))


def _csaf_scores(doc: dict) -> dict[str, float]:
    out = {}
    for v in doc.get("vulnerabilities") or []:
        if v.get("cve"):
            out[v["cve"].upper()] = max(
                [float(body.get("baseScore") or 0) for s in v.get("scores") or []
                 for body in s.values() if isinstance(body, dict)] or [0.0])
    return out


def ncsc_nl(since: str, until: str) -> tuple[list, list, list, bool]:
    """The `[H/H]` advisories. The change list reaches back years and gives no
    class, the feed gives the class for its newest 25. The CSAF file settles
    the rest."""
    errors, notes = [], []
    feed, changed = {}, {}
    try:
        for it in fs.ncsc_nl_recent(100)["items"]:
            if it.get("id"):
                m = RATING_RE.search(it["title"])
                feed[it["id"]] = {"rating": "/".join(m.groups()) if m else "", "title": it["title"],
                                  "date": parsedate_to_datetime(it["published"]).date().isoformat()}
    except Exception as exc:  # noqa: BLE001  (any failure is reported, none is a verdict)
        errors.append(f"feed not read ({exc})")
    try:
        for path, stamp in csv.reader(io.StringIO(fs.fetch_text(NCSC_NL_CHANGES))):
            changed[Path(path).stem.upper()] = stamp[:10]
    except Exception as exc:  # noqa: BLE001
        errors.append(f"change list not read ({exc})")
        if feed:
            reach = min(v["date"] for v in feed.values())
            changed = {k: v["date"] for k, v in feed.items()}
            if since < reach:
                notes.append(f"the feed reaches back to {reach} only, nothing older was checked")
    if not changed:
        return [], errors or ["the listing was empty"], notes, False
    out = []
    for aid, day in sorted(changed.items(), key=lambda kv: kv[1], reverse=True):
        listed = feed.get(aid) or {}
        if day < since or (listed.get("rating") or "H/H") != "H/H":
            continue
        title = re.sub(r"^.*\]\s*", "", listed.get("title") or "") or aid
        row = {"source": "ncsc-nl", "id": aid, "date": day, "title": _subject(title), "products": products_of(title),
               "url": NCSC_NL_PAGE + aid, "cves": {}, "read": False}
        try:
            doc = fs.ncsc_nl_csaf(aid)
            title = doc["document"]["title"]
            days = sorted(r["date"][:10] for r in doc["document"]["tracking"]["revision_history"])
            rating, scores = _csaf_rating(doc), _csaf_scores(doc)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{aid} not read ({exc})")
            if listed and day <= until:
                out.append(row)
            continue
        inside = [d for d in days if since <= d <= until]
        if rating == "H/H" and inside:
            out.append({**row, "date": inside[-1], "read": True, "cves": scores,
                        "title": _subject(title), "products": products_of(title)})
    return out, errors, notes, True


def cert_eu(since: str, until: str) -> tuple[list, list, list, bool]:
    try:
        items = fs.cert_eu_recent(100)["items"]
        dated = [(parsedate_to_datetime(it["published"]).date().isoformat(), it) for it in items]
    except Exception as exc:  # noqa: BLE001
        return [], [f"feed not read ({exc})"], [], False
    if not dated:
        return [], ["the feed was empty"], [], False
    out, errors, notes = [], [], []
    reach = min(d for d, _ in dated)
    if since < reach:
        notes.append(f"the feed reaches back to {reach} only, nothing older was checked")
    for day, it in dated:
        if not since <= day <= until:
            continue
        aid, _, title = it["title"].partition(": ")
        row = {"source": "cert-eu", "id": f"CERT-EU {aid}", "date": day, "title": title or it["title"],
               "products": products_of(title or it["title"]), "url": it["link"], "cves": {}, "read": True}
        try:
            text = fs.fetch_json(it["link"].rstrip("/") + "/json")["content_markdown"]
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{aid} not read ({exc})")
            text, row["read"] = it.get("summary") or "", False
        row["cves"] = {c.upper(): 0.0 for c in lookup.CVE_RE.findall(text)}
        out.append(row)
    return out, errors, notes, True


SOURCES = {"ncsc-nl": ("NCSC-NL [H/H]", ncsc_nl), "cert-eu": ("CERT-EU", cert_eu)}


# ---------------------------------------------------------------------------
# the store's side
# ---------------------------------------------------------------------------

def judge(row: dict, store: lookup.Store, since: str, drops: list) -> dict:
    """The advisory with its state, its entry and what an auditor should look at."""
    names, cves = row["products"], row["cves"]

    def about(e: dict) -> bool:
        return any(store.match_name(e, n) for n in names)

    def brief(e: dict) -> dict:
        return {"id": e["id"], "priority": e.get("priority"), "published": str(e.get("discovered_at"))[:10]}

    def rank(e: dict) -> int:
        return RANK.get(str(e.get("priority")), 9)

    carried: dict[str, set] = {}
    for e in store.entries:
        got = {str(c.get("id") or "").upper() for c in e.get("cves") or [] if isinstance(c, dict)} & set(cves)
        if got:
            carried[e["id"]] = got
    by_id = {e["id"]: e for e in store.entries}
    out = {**row, "cves": len(cves), "cves_carried": len(set().union(*carried.values())) if carried else 0,
           "entry": None, "why": []}
    near = (date.fromisoformat(since) - timedelta(days=NAME_DAYS)).isoformat()

    def active(e: dict) -> str:
        return lookup.cm.entry_activity_ts(e) or ""

    recent = [e for e in store.entries if active(e) >= near and about(e)]
    if carried:
        # An entry about the product beats one that only shares a bundled
        # component's CVE, and a recent one beats an old one.
        best = max((by_id[i] for i in carried), key=lambda e: (
            about(e), active(e) >= near, -rank(e), len(carried[e["id"]]), active(e)))
        out.update(state="COVERED", entry=brief(best))
        if not about(best) and 2 * len(carried[best["id"]]) < len(cves):
            out["why"].append("the entry shares some CVEs and does not name the product")
        worst = max(cves, key=cves.get)
        if cves[worst] >= WORST and not any(worst in got for got in carried.values()):
            named = [e["id"] for e in store.entries if store.match_cve(e, [worst])]
            out["why"].append(f"its worst CVE, {worst} ({cves[worst]}), is " + (
                f"named only in the text of {named[-1]}" if named else "in no entry"))
    elif recent and not cves:
        out.update(state="BY NAME", entry=brief(min(recent, key=rank)))
    elif not row["read"]:
        out["state"] = "UNREAD"
    else:
        out["state"] = "ABSENT"
        named = [e["id"] for e in store.entries if store.match_cve(e, list(cves)) == "text"]
        if named:
            out["why"].append("a CVE is named only in the text of " + ", ".join(named[:3]))
        if recent:
            out["why"].append("recent entries on the product: " + ", ".join(e["id"] for e in recent[-3:]))
        for rid, text in drops:
            if any(c in text.upper() for c in cves) or any(lookup._part(n, text) for n in names):
                out["why"].append(f"dropped by {rid}: {coverage_lookup._clip(text, 240)}")
                break
        if not out["why"]:
            out["why"].append("no trace in the store or in a drop line")
    if out["entry"] and rank(out["entry"]) > RANK["high"]:
        out["why"].insert(0, f"rated {out['entry']['priority'] or 'nothing'} here")
    return out


def check(since: str, until: str, store: lookup.Store | None = None, drops: list | None = None) -> dict:
    store = store or lookup.Store()
    if drops is None:
        span = (date.fromisoformat(until) - date.fromisoformat(since)).days + NAME_DAYS
        drops = coverage_lookup.recent_drops(until, span)
    doc = {"since": since, "until": until, "sources": {}, "advisories": []}
    for sid, (label, read) in SOURCES.items():
        rows, errors, notes, listed = read(since, until)
        doc["sources"][sid] = {"label": label, "listed": listed, "advisories": len(rows),
                               "errors": errors, "notes": notes}
        doc["advisories"] += [judge(r, store, since, drops) for r in rows]
    doc["look_at"] = [r["id"] for r in doc["advisories"] if r["why"]]
    return doc


def render(doc: dict) -> str:
    out = [f"Recall check {doc['since']} to {doc['until']}. A label is a lead, never a target."]
    for sid, src in doc["sources"].items():
        rows = [r for r in doc["advisories"] if r["source"] == sid]
        out.append("")
        if not src["listed"]:
            out.append(f"{src['label']}: NOT READ, no verdict from this source")
        else:
            states = [r["state"] for r in rows]
            out.append(f"{src['label']}: {len(rows)} advisor{'y' if len(rows) == 1 else 'ies'}" + (" (" + ", ".join(
                f"{states.count(s)} {s.lower()}" for s in dict.fromkeys(states)) + ")" if rows else ""))
        out += [f"  ERROR {e}" for e in src["errors"]] + [f"  NOTE {n}" for n in src["notes"]]
        for r in rows:
            e = r["entry"]
            out.append(f"  {r['state']:8} {r['id']}  {r['date']}  {r['title']}")
            if e:
                share = f"{r['cves_carried']} of {r['cves']} CVEs, " if r["cves"] else ""
                out.append(f"           {share}{e['priority']}, published {e['published']}: {e['id']}")
    out += ["", "Rated high there, absent or lower here:"]
    picked = [r for r in doc["advisories"] if r["why"]]
    out += [f"  {r['id']} {r['title']}: {'. '.join(r['why'])}. {r['url']}" for r in picked]
    if not picked:
        read = [src["label"] for src in doc["sources"].values() if src["listed"]]
        out.append(f"  none among {' and '.join(read)}" if read else "  unknown, no source was read")
    unread = [r["id"] for r in doc["advisories"] if r["state"] == "UNREAD"]
    if unread:
        out.append("No verdict, not read: " + ", ".join(unread))
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Compare the store with the high-rated advisories of NCSC-NL and CERT-EU.")
    ap.add_argument("--since", required=True, type=date.fromisoformat, metavar="YYYY-MM-DD")
    ap.add_argument("--until", type=date.fromisoformat, metavar="YYYY-MM-DD", help="last day, default today (UTC)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    until = args.until or datetime.now(timezone.utc).date()
    if until < args.since:
        ap.error("--until is before --since")
    doc = check(args.since.isoformat(), until.isoformat())
    print(json.dumps(doc, indent=1, ensure_ascii=False) if args.json else render(doc))
    return 0 if all(s["listed"] for s in doc["sources"].values()) else 2


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # `| head` ends the output quietly
    sys.exit(main())

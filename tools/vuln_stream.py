#!/usr/bin/env python3
"""The CVE stream: new and changed CVE records as leads for a fire, with or without a filled profile.

    read()     what changed in the CVE list and in KEV since the last read, and which of it meets a rule
    stream()   the leads of one fire, work/<run-id>/cve-stream.json
    drop()     the reason why a lead is no finding
    close()    entries of this fire and of the store against the leads, then state/cve_stream.json
    review()   leads against entries over several fires, reads only

A lead is one vendor, product, day and rule. It is no entry and no admission: research and the inclusion
gate decide (ADR 0028). A source that cannot be read makes the stream shorter and says so. It never
stops the fire. Commands: tools/vuln.py. Guide: docs/vulnerability-layer.md.
"""
from __future__ import annotations

import contextlib
import json
import re
import signal
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "site")]
import cadence  # noqa: E402
import content_model as cm  # noqa: E402
import coverage_lookup  # noqa: E402
import vuln_engine as ve  # noqa: E402
import vuln_names as vn  # noqa: E402
import vuln_rules as vr  # noqa: E402
import vuln_sources as vs  # noqa: E402

CAP = 15           # leads without an entry in one fire, the rest is carried over
KEEP_DAYS = 14     # what the state file remembers, and the longest window read from the CVE list
LIST_MAX, KEV_MAX, EPSS_MAX = 240, 90, 60  # seconds for each source, all retries included. After that the fire goes on without it
EXPLOITED = "exploited"
SCORE = "cvss >= 9.0 + network + no-privileges + no-user + automatable + total + known-vendor"
REASONS = ("gate", "scope", "no-detail", "duplicate", "carried")
NO_CVE = "This stream cannot see a flaw without a CVE id, or one whose record is not public yet"
# Browsers and phones update themselves and would fill the stream. Only the score rule leaves them out.
_MOBILE = ((r"google", r"chrome|chromium|android|pixel"), (r"android|open handset alliance", r""), (r"mozilla.*", r""), (r"apple", r"ios\b|ipados|iphone|watchos|safari|visionos|tvos"),
           (r"microsoft", r"microsoft edge|edge \(chromium"), (r"samsung mobile|mediatek|unisoc|qualcomm|opera.*|brave.*|xiaomi|oppo|vivo|honor", r""), (r"samsung", r"android|galaxy|exynos"),
           (r"huawei", r"harmonyos|emui"))


class Overdue(Exception):
    """The time for reading is used up. No SourceError, or the reader would start again."""


@contextlib.contextmanager
def at_most(seconds: int):
    def ring(*_):
        raise Overdue(f"not done within {seconds} seconds")
    before = signal.signal(signal.SIGALRM, ring)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, before)


def _stamp(when: datetime) -> str:
    return when.strftime("%Y-%m-%dT%H:%M:%SZ")


def _json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _write(path: Path, doc):
    """Writes `doc` as `vs.safe` leaves it, and returns that."""
    doc = vs.safe(doc)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tmp.replace(path)
    return doc


# --- which vendors count, and the two rules ----------------------------------

class Known:
    """The vendors the store or the KEV catalogue names, computed anew each time."""

    def __init__(self, names: vn.Names, kev: dict[str, dict], entries: list[dict]):
        self.names = names
        self.kev = {vn.vendor_words(part) for r in kev.values() for part in (r["vendor"], *re.split(r" and |[()]", r["vendor"]))} - vn.NOBODY
        self.store = {vn.vendor_words(p) for e in entries for p in e.get("affected_products") or []}
        self.first = {" ".join(p.split()[:n]) for p in self.store for n in range(1, 5)}
        self._seen: dict[tuple, bool] = {}

    def __call__(self, vendor, product) -> bool:
        key = (vendor, product)
        if key not in self._seen:
            say = self.names.spellings(vendor) - vn.NOBODY
            what = vn.vendor_words(product)
            self._seen[key] = bool(say & self.kev or say & self.first or what not in vn.NOBODY and (what in self.store or not say and what in self.first))
        return self._seen[key]


def mobile(vendor, product) -> bool:
    v, p = vn.vendor_words(vendor), ve.fold(product)
    return any(re.fullmatch(a, v) and re.search(b, p) for a, b in _MOBILE)


def exploited(rec: dict, listed: str) -> str:
    """The day since when somebody says exploited, or ""."""
    ssvc = rec.get("ssvc") or {}
    return listed or rec.get("kev") or (ssvc.get("at") or rec["published"] or rec.get("updated") or "" if ssvc.get("exploitation") == "active" else "")


def scored(rec: dict) -> bool:
    """The score rule without its vendor part. CISA's own word is needed, a vector does not stand in for it."""
    score, ssvc = ve.score(rec), rec.get("ssvc") or {}
    return bool(score and score["score"] >= 9.0 and all(ve.vector_flags(score["vector"]).values())
                and ssvc.get("automatable") == "yes" and ssvc.get("impact") == "total")


def _names(rec: dict, row: dict | None) -> list[tuple[str, str]]:
    """(vendor, product) of a record, the ones without a name left out, else the KEV catalogue's."""
    out = [(str(a.get("vendor") or ""), str(a.get("product") or a.get("packageName") or "")) for a in rec["affected"]]
    clean = lambda t: vs.plain(re.sub(r"[<>`]+", " ", t), 120)  # noqa: E731, shown to agents and on the site
    out = [(clean(v), clean(p)) for v, p in out]
    out = [(v if vn.vendor_words(v) not in vn.NOBODY else "", p) for v, p in out if vn.vendor_words(p) not in vn.NOBODY]
    return list(dict.fromkeys(out)) or ([(clean(row["vendor"]), clean(row["product"]))] if row else [])


# --- reading -----------------------------------------------------------------

class Net:
    def __init__(self, cache: Path):
        self.cve_list = vs.CveList(cache / "stream")
        self.kev, self.epss = vs.read_kev_rows, vs.read_epss


def read(net, names: vn.Names, entries: list[dict], state: dict, start: datetime, now: datetime) -> dict:
    """What the sources hold since the last read. `hits` maps a CVE to {rec, rule, day, listed}.
    The place in the CVE list moves on only when KEV was read too: without the catalogue nobody knows
    every vendor, so the same stretch is judged again. `raised` stops the leads that were there already."""
    cur, raised = state.get("cursor") or {}, {}
    since = cur.get("from") or _stamp(start)  # where the first read began, until a source was read once
    for lead in state.get("leads") or []:
        if lead.get("disposition") not in (None, "dropped:carried"):  # an open lead of a fire that broke off comes again
            for c in lead["cves"]:
                raised.setdefault(c["id"], set()).add("exploited" if c.get("exploited") else "score")
    carried = {c: (state["carried_over"].get("since") or {}).get(c) for c in (state.get("carried_over") or {}).get("ids") or []}
    out = {"hits": {}, "sources": {}, "holes": [], "said": [], "unknown": Counter(), "nameless": [], "carried": carried, "gone": [], "cursor": {**cur, "from": since},
           "window": {"from": cur.get("commit_date") or since, "to": _stamp(now)}, "epss": {}}

    def failed(name: str, exc: Exception, means: str) -> None:
        out["sources"][name] = {"read_at": cur.get(name) or None, "ok": False, "error": str(exc)[:200] or type(exc).__name__}
        out["holes"].append(f"{name} could not be read ({str(exc)[:120] or type(exc).__name__}): {means}")

    kev: dict[str, dict] = {}
    kev_from = str(cur.get("kev") or since)[:10]
    late = (datetime.fromisoformat(kev_from) - timedelta(days=7)).strftime("%Y-%m-%d")  # a listing that reached the catalogue after its date
    try:
        with at_most(KEV_MAX):
            kev = net.kev()
        out["sources"]["kev"] = {"read_at": _stamp(now), "ok": True}
        out["cursor"]["kev"] = _stamp(now)
    except Exception as exc:  # noqa: BLE001, a source never stops a fire
        failed("kev", exc, "flaws that only the catalogue calls exploited and critical flaws at vendors that only it names are missing. The next read goes back to the last good one")
    catalogue = out["sources"]["kev"]["ok"]
    known, listed = Known(names, kev, entries), {c: r["added"] for c, r in kev.items()}
    fresh = {c for c, day in listed.items() if day >= kev_from}

    def judge(rec: dict | None, was=None) -> None:
        if rec is None or rec["state"] != "PUBLISHED":
            return
        cve, active, had = rec["cve"], exploited(rec, listed.get(rec["cve"], "")), raised.get(rec["cve"], set())
        rows = _names(rec, kev.get(cve))
        mine = next(((v, p) for v, p in rows if known(v, p)), None)
        rule, day = "", ""
        if active:
            on_list = listed.get(cve) or rec.get("kev")
            new = on_list >= kev_from or on_list >= late and was is not None and not exploited(was, "") if on_list else not (was and exploited(was, ""))
            if cve in carried or new and "exploited" not in had:
                rule, day = EXPLOITED, active
        elif scored(rec) and not rows and not had and not (was and scored(was)):
            out["nameless"].append(cve)
        elif scored(rec) and rows and not any(mobile(*r) for r in rows):
            new = not had and not (was and scored(was))
            if new and not mine and catalogue:
                out["unknown"][rows[0][0] or rows[0][1]] += 1
            if mine and (new or cve in carried):
                rule, day = SCORE, max(rec["published"], (rec["ssvc"] or {}).get("at") or "")
        if rule:
            out["hits"][cve] = {"rec": rec, "rule": rule, "day": day, "listed": listed.get(cve) or "", "name": mine or (rows or [("", "")])[0]}

    lists = net.cve_list
    try:
        with at_most(LIST_MAX):
            lists.refresh()
            oldest = _stamp(now - timedelta(days=KEEP_DAYS))[:10]
            day = min(str(cur.get("commit_date") or since)[:10], _stamp(now)[:10])
            if day < oldest:
                out["holes"].append(f"The CVE list was not read between {day} and {oldest}. Of that time only the KEV listings are here")
                base, out["window"]["from"] = lists.state_of(oldest), oldest + "T00:00:00Z"
            else:
                base = lists.base(cur["commit"], day) if cur.get("commit") else lists.state_of(day)
            blobs = lists.changed(base)
            extra = [c for c in fresh | set(carried) if c not in blobs]
            blobs.update(lists.blobs(extra) if extra else {})
            recs, unread, waiting = {}, [], 0
            for cve, rec in lists.records(blobs):
                if rec is None:
                    unread.append(cve)
                    continue
                if exploited(rec, listed.get(cve, "")) or scored(rec):
                    recs[cve] = rec
                elif rec["state"] == "PUBLISHED" and not (rec["ssvc"] or {}).get("automatable") and (s := ve.score(rec)) and s["score"] >= 9.0 \
                        and all(ve.vector_flags(s["vector"]).values()) and any(known(*n) for n in _names(rec, None)) and not any(mobile(*n) for n in _names(rec, None)):
                    waiting += 1
            if len(unread) > max(20, len(blobs) // 2):
                raise vs.SourceError(f"{len(unread)} of {len(blobs)} changed records could not be read")
            before = dict(lists.records(lists.blobs(sorted(recs), at=base))) if recs else {}
            for cve, rec in recs.items():
                judge(rec, before.get(cve))
        out["sources"]["cve-list"] = {"read_at": _stamp(now), "ok": True}
        if catalogue:
            out["cursor"].update({"cve-list": _stamp(now), "commit": lists.commit, "commit_date": _utc(lists.date)})
        out["window"]["to"] = _utc(lists.date)
        out["read"] = len(blobs)
        out["gone"] = sorted(c for c in carried if c not in out["hits"]) if catalogue else []
        if unread:
            out["holes"].append(f"{len(unread)} changed records could not be read: {', '.join(unread[:5])}")
        if waiting:
            out["holes"].append(f"{waiting} flaws of CVSS 9.0 or more at known vendors wait for CISA's assessment. They become leads when it comes and says so")
        if out["gone"]:
            out["holes"].append(f"Carried over earlier and no longer under a rule: {', '.join(out['gone'])}")
    except Exception as exc:  # noqa: BLE001
        failed("cve-list", exc, "new flaws are missing, only KEV listings are here. The next read goes back to the last good one")
        out["hits"] = {}
        for cve in sorted(fresh):  # the catalogue alone still names the exploited
            if "exploited" not in raised.get(cve, ()):
                row = kev[cve]
                out["hits"][cve] = {"rec": {"cve": cve, "title": vs.plain(row["title"], 160), "published": "", "affected": []}, "rule": EXPLOITED, "day": row["added"],
                                    "listed": row["added"], "name": _names({"affected": []}, row)[0]}
    with contextlib.suppress(Exception):
        lists.tidy()
    try:
        with at_most(EPSS_MAX):
            _, scores = net.epss()
        out["epss"], out["sources"]["epss"] = scores, {"read_at": _stamp(now), "ok": True}
    except Exception as exc:  # noqa: BLE001
        failed("epss", exc, "the leads have no EPSS value. No rule needs it")
    if out["nameless"]:
        out["holes"].append(f"{len(out['nameless'])} critical flaws whose record names no product are no leads: {', '.join(sorted(out['nameless'])[:8])}")
    if out["unknown"]:
        out["said"].append(f"{sum(out['unknown'].values())} critical flaws at {len(out['unknown'])} vendors that neither the store nor KEV names are no leads: "
                            + ", ".join(f"{v} ({n})" for v, n in out["unknown"].most_common(8)))
    return out


def _utc(text: str) -> str:
    return _stamp(datetime.fromisoformat(text).astimezone(timezone.utc))


# --- leads -------------------------------------------------------------------

def family(vendor: str, product: str) -> str:
    """"Windows Server 2022" and "Windows Server 2019" are one lead: the name ends before its first number,
    unless nothing but the vendor would be left ("DIR-823X", "Microsoft 365 Apps")."""
    words = vn.vendor_words(product).split()
    head = " ".join(words[:next((i for i, w in enumerate(words) if re.search(r"\d", w)), len(words))])
    return head if head and head != vn.vendor_words(vendor) else " ".join(words)


def make_leads(got: dict, names: vn.Names) -> list[dict]:
    groups: dict[tuple, list] = {}
    for cve, h in sorted(got["hits"].items()):
        vendor, product = h["name"]
        groups.setdefault((names.vendor_id(vendor) or vn.vendor_words(vendor), family(vendor, product) or vendor or cve, h["day"], h["rule"]), []).append((cve, h))
    out = []
    for (_, _, day, rule), hits in groups.items():
        vendor, product = hits[0][1]["name"]
        cves = [{**vr.flaw(c, {**h["rec"], "kev": h["listed"] or h["rec"].get("kev")}), "epss": got["epss"].get(c)} for c, h in hits]
        since = sorted(filter(None, (got["carried"].get(c) for c, _ in hits)))
        vid = names.vendor_id(vendor)
        out.append({"id": "", "origin": "stream", "rule": rule, "vendor": names.vendors[vid]["name"] if vid else vendor or None, "vendor_id": vid,
                    "product": product or None, "product_id": names.product_id(vendor, product), "day": day, "cves": cves,
                    "store": {"entry": None, "says_exploited": None, "seen_in": []}, "also_kev_window": False,
                    "carried_from": since[0] if since else None, "disposition": None, "note": ""})
    return out


def estate_leads(rows: list[dict], estate, facts: dict, names: vn.Names, leads: list[dict], mem: dict, now: datetime, epss: dict) -> list[dict]:
    """The rows of the profile's products that a rule sends to an agent, once each. A CVE the stream already
    raised gets the estate's answer on its lead and no second one."""
    since, out = (now - timedelta(days=KEEP_DAYS)).strftime("%Y-%m-%d"), {}
    raised, carried = mem.get("raised") or {}, mem.get("carried") or {}
    on = {c["id"]: lead for lead in leads for c in lead["cves"]}
    for r in rows:
        if r["outcome"] not in ("analyse", "advisory"):
            continue
        say = {"component": r["component"], "answer": r["answer"], "reason": r["reason"], "fix": r["fix"], "rule": r["rule"], "cve": r["cve"]}
        if r["cve"] in on:
            on[r["cve"]].setdefault("estate", []).append(say)
            continue
        if r["outcome"] != "analyse" or r["old_question"] or r["cve"] in raised or r["known_since"] < since and r["cve"] not in carried:
            continue
        rule, f = estate.rules[r["product"]], facts[r["cve"], r["product"]]
        lead = out.setdefault((r["product"], r["known_since"], r["rule"]), {
            "id": "", "origin": "estate", "rule": r["rule"], "vendor": (names.vendors.get(rule.get("vendor")) or {}).get("name") or vs.plain(f["affected"][0].get("vendor"), 120),
            "vendor_id": rule.get("vendor") or None, "product": rule["name"], "product_id": rule.get("registry") or None, "day": r["known_since"], "cves": [],
            "store": {"entry": None, "says_exploited": None, "seen_in": []}, "also_kev_window": False, "carried_from": None, "disposition": None, "note": "", "estate": []})
        if r["cve"] not in [c["id"] for c in lead["cves"]]:
            lead["cves"].append({**vr.flaw(r["cve"], f, r["severity"]), "epss": epss.get(r["cve"])})
        lead["estate"].append(say)
        lead["carried_from"] = lead["carried_from"] or carried.get(r["cve"])
    return list(out.values())


_TEXT = {".md", ".yaml", ".json", ".tsv", ".txt"}


def seen_in(run_id: str, now: datetime, root: Path = ROOT, days: int = KEEP_DAYS) -> dict[str, list[str]]:
    """{CVE id: [earlier intel fires that name it in a working file or in their run record]}, the newest first."""
    out: dict[str, list[str]] = {}
    for _, d in cadence.earlier_fires(run_id, now, root=root, hours=days * 24):
        files = [f for f in d.iterdir() if f.suffix in _TEXT and f.name != "cve-stream.json" and not f.name.startswith("kev")]
        ids = set()
        for f in [*files, root / "runs" / d.name[:10] / f"{d.name}.md"]:
            with contextlib.suppress(OSError):
                ids.update(vs.CVE_ID.findall(f.read_text(encoding="utf-8", errors="replace")))
        for c in ids:
            out.setdefault(c, []).append(d.name)
    return out


def status_change(lead: dict, entries: dict) -> bool:
    """An exploited flaw whose entries do not say so yet. That is work, although the store holds the CVE."""
    return any(c["exploited"] and entries.get(c["id"]) and not any(x for _, x in entries[c["id"]]) for c in lead["cves"])


def place(leads: list[dict], entries: dict, seen: dict, kev_text: str | None, window_from: str) -> None:
    """What the store and the earlier fires hold on each lead. All CVEs in entries: covered, nothing to do."""
    for lead in leads:
        ids = [c["id"] for c in lead["cves"]]
        have = {c: entries[c] for c in ids if entries.get(c)}
        if have:
            lead["store"].update(entry=max(e for rows in have.values() for e, _ in rows),
                                 says_exploited=not status_change(lead, entries) and any(x for rows in have.values() for _, x in rows))
        lead["store"]["seen_in"] = sorted({r for c in ids for r in seen.get(c, ())}, reverse=True)[:5]
        lead["also_kev_window"] = any((c in kev_text) if kev_text is not None else "kev" in (x["exploited"] or {"by": []})["by"] and x["exploited"]["since"] >= window_from
                                      for c, x in zip(ids, lead["cves"]))
        if len(have) == len(ids) and not status_change(lead, entries):
            lead["disposition"] = f"covered:{lead['store']['entry']}"


def order(lead: dict) -> tuple:
    hot = any(c["exploited"] for c in lead["cves"])
    return (not hot, lead["origin"] != "estate", not lead["product_id"], lead["carried_from"] or "9999", lead["day"], -max((c["cvss"] or {"score": 0})["score"] for c in lead["cves"]),
            str(lead["vendor"]).lower(), str(lead["product"]).lower())


def called(lead: dict) -> str:
    vendor, product = str(lead["vendor"] or ""), str(lead["product"] or "?")
    return product if not vendor or product.lower().startswith(vendor.lower()) else f"{vendor} {product}"


def show_lead(lead: dict) -> str:
    cves, store = lead["cves"], lead["store"]
    top = max((c["cvss"]["score"] for c in cves if c["cvss"]), default=None)
    since = min((c["exploited"]["since"] or "?" for c in cves if c["exploited"]), default="")
    kev = [c["exploited"]["since"] for c in cves if "kev" in (c["exploited"] or {"by": []})["by"]]
    who = f"in CISA KEV since {min(kev)}" if kev else f"CISA says active, assessed {since}" if since != "?" else "an entry says so"  # neither is the day of the first attack
    bits = [f"exploited, {who}" if since else "critical, automatable, full control" if lead["rule"] == SCORE else lead["rule"],
            f"CVSS {top}" if top else "no score yet",
            f"entry {store['entry']}{' does not say exploited' if since and not store['says_exploited'] else ''}" if store["entry"] else "no entry"]
    bits += [f"named in {len(store['seen_in'])} earlier fires, last {store['seen_in'][0]}"] if store["seen_in"] else []
    bits += ["also in kev-window"] if lead["also_kev_window"] else []
    bits += [f"carried since {lead['carried_from']}"] if lead["carried_from"] else []
    bits += [f"runs here: {', '.join(sorted({e['component'] + ' ' + ve.WORDS[e['answer']] for e in lead['estate']}))}"] if lead.get("estate") else []
    ids = ", ".join(c["id"] for c in cves[:4]) + (f" and {len(cves) - 4} more" if len(cves) > 4 else "")
    title = re.sub(r"\s+", " ", cves[0]["title"])[:110]
    return f"{lead['id']}  {called(lead)}: {ids} · {' · '.join(bits)}{' · ' + lead['disposition'] if lead['disposition'] else ''} · {title}"


def path_of(root: Path, run_id: str) -> Path:
    return root / "work" / run_id / "cve-stream.json"


def stream(run_id: str, out: Path, net, names: vn.Names, entry_rows: list[dict], entry_cves: dict, now: datetime, estate=None, again: bool = False, root: Path = ROOT, say=print) -> int:
    """The leads of this fire. `estate` is None or a function that gives (rows, estate, facts, holes). Always 0."""
    target = path_of(out, run_id)
    old = _json(target, {})
    if old.get("leads") is not None and old.get("status") == "ok" and not again:
        return listing(old, say, "Read earlier in this fire, nothing was read again. ")
    state = _json(out / "state" / "cve_stream.json", {})
    state = state if isinstance(state, dict) else {}
    started = cadence.run_time(run_id) or now
    window = cadence.window(started, cadence.last_sweep(started, root=root))
    start = started - timedelta(hours=window["window_hours"])
    try:
        got = read(net, names, entry_rows, state, start, now)
        leads = make_leads(got, names)
    except Exception as exc:  # noqa: BLE001, a damaged state file or an unforeseen record must not stop a fire
        got = {"sources": {k: {"read_at": None, "ok": False, "error": f"{type(exc).__name__}: {exc}"[:200]} for k in ("cve-list", "kev", "epss")}, "epss": {}, "cursor": {"from": _stamp(start), **(state.get("cursor") or {})},
               "holes": [f"The stream could not be computed ({type(exc).__name__}: {str(exc)[:120]})"], "said": [], "unknown": Counter(), "window": {"from": _stamp(start), "to": _stamp(now)}, "carried": {}}
        leads = []
    ok = all(got["sources"].get(k, {}).get("ok") for k in ("cve-list", "kev"))
    said = got["said"]  # sentences for the fire. The state file has a field for each of these numbers
    holes, own, mem = got["holes"], [], _json(out / "state" / "vuln" / "stream.json", {})
    if estate:
        try:
            rows, est, facts, more = estate()
            own += more
            leads += estate_leads(rows, est, facts, names, leads, mem, now, got["epss"])
        except Exception as exc:  # noqa: BLE001
            own.append(f"The products of the profile were not compared ({type(exc).__name__}: {str(exc)[:160]})")
    kev_file = out / "work" / run_id / "kev-window.txt"
    kev_text = kev_file.read_text(encoding="utf-8") if kev_file.is_file() else None
    place(leads, entry_cves, seen_in(run_id, started, root), kev_text, _stamp(start)[:10])
    was = {frozenset(c["id"] for c in lead["cves"]): lead for lead in old.get("leads") or []}
    for lead in leads:
        past = was.get(frozenset(c["id"] for c in lead["cves"])) or {}
        if past.get("disposition"):
            lead.update(disposition=past["disposition"], note=past.get("note", ""))
    leads.sort(key=order)
    todo = [x for x in leads if not x["disposition"]]
    rest = todo[CAP:]
    shown = todo[:CAP] + [x for x in leads if x["disposition"]]
    for lead in shown:  # a second try after an unread source keeps the numbers somebody may work with already
        lead["id"] = (was.get(frozenset(c["id"] for c in lead["cves"])) or {}).get("id") or ""
    free = max((int(x["id"][1:]) for x in was.values() if re.fullmatch(r"L\d+", str(x.get("id")))), default=0)
    for i, lead in enumerate((x for x in shown if not x["id"]), free + 1):
        lead["id"] = f"L{i:02d}"
    later = [x for x in rest if x["origin"] == "stream"]
    # what waited is still waiting while a source is unread
    kept = [c for c in got["carried"] if not ok and c not in {c["id"] for x in leads for c in x["cves"]}]
    first = {c["id"]: x["carried_from"] or run_id for x in later for c in x["cves"]} | {c: got["carried"][c] or run_id for c in kept}
    came = sum(bool(x["carried_from"]) for x in leads if x["origin"] == "stream")
    count = len(later) + (max(1, int((state.get("carried_over") or {}).get("count") or 0) - came) if kept else 0)
    if count:
        said.append(f"{count} leads carried over to the next fire: {', '.join(list(first)[:12])}{' and more' if len(first) > 12 else ''}")
    if len(rest) > len(later):
        own.append(f"{len(rest) - len(later)} leads on the products of the profile carried over to the next fire")
    holes.append(NO_CVE)
    doc = {"computed_at": _stamp(now), "window": got["window"], "status": "ok" if ok else "source-unread", "sources": got["sources"], "rules": [EXPLOITED, SCORE], "cap": CAP,
           "leads": shown, "carried_over": {"count": count, "ids": list(first), "since": first}, "holes": [*said, *holes], "said_in_fields": said, "cursor": got["cursor"],
           "unknown_vendors": [{"day": _stamp(now)[:10], "vendor": v, "count": n} for v, n in sorted(got["unknown"].items(), key=lambda x: (-x[1], x[0]))]}
    if estate:
        doc["estate_holes"] = own
        doc["carried_estate"] = {c["id"]: x["carried_from"] or run_id for x in rest if x["origin"] == "estate" for c in x["cves"]}
    return listing(_write(target, doc), say)


def listing(doc: dict, say=print, head: str = "") -> int:
    leads, todo = doc["leads"], [x for x in doc["leads"] if not x["disposition"]]
    bad = [f"{k}: {v.get('error')}" for k, v in doc["sources"].items() if not v["ok"]]
    say(f"{head}CVE stream, {doc['status']}. Window {doc['window']['from']} to {doc['window']['to']}. {len(leads)} leads, {len(todo)} without a disposition, "
        f"{doc['carried_over']['count']} carried over.{' NOT READ: ' + '. '.join(bad) + '.' if bad else ''}")
    for lead in leads:
        say(show_lead(lead))
    for h in [*doc["holes"], *(doc.get("estate_holes") or [])]:
        say(f"  note: {h}")
    return 0


# --- dispositions ------------------------------------------------------------

def store_rows(entry_rows: list[dict]) -> dict[str, list[tuple[str, bool]]]:
    """{CVE id: [(entry id, whether the entry says exploited)]}."""
    out: dict[str, list] = {}
    for e in entry_rows:
        for c in e.get("cves") or []:
            if isinstance(c, dict) and c.get("id"):
                out.setdefault(c["id"], []).append((e["id"], "exploited" in (c.get("status") or [])))
    return out


def drop(run_id: str, out: Path, lead_id: str, reason: str, note: str, say=print) -> int:
    doc = _json(path_of(out, run_id), None)
    if not doc:
        say(f"work/{run_id}/cve-stream.json does not exist or cannot be read. Run `vuln.py stream {run_id}` first")
        return 2
    lead = next((x for x in doc["leads"] if x["id"].lower() == lead_id.lower()), None)
    if not lead or reason not in REASONS or not note.strip():
        say(f"{lead_id} is no lead of this fire" if not lead else f"the reason is one of {', '.join(REASONS)}, and a line says why")
        return 2
    lead.update(disposition=f"dropped:{reason}", note=vs.plain(" ".join(note.split()), 300))
    _write(path_of(out, run_id), doc)
    say(f"{lead['id']} {called(lead)}: dropped:{reason}. {sum(not x['disposition'] for x in doc['leads'])} leads still without a disposition")
    return 0


def close(run_id: str, out: Path, entry_rows: list[dict], say=print) -> int:
    """`entry` and `update` from this fire's records, `covered` when the store holds every CVE of the lead."""
    doc = _json(path_of(out, run_id), None)
    if not doc:
        say(f"No work/{run_id}/cve-stream.json: this fire read no stream, nothing to close")
        return 0
    new, changed, held = {}, {}, {}
    said = store_rows(entry_rows)
    for e in entry_rows:
        ids = [c["id"] for c in e.get("cves") or [] if isinstance(c, dict) and c.get("id")]
        for c in ids:
            held.setdefault(c, []).append(e["id"])
            if e.get("run_id") == run_id:
                new[c] = e["id"]
            elif any(isinstance(u, dict) and u.get("run_id") == run_id and u.get("internal") is not True for u in e.get("updates") or []):
                changed[c] = e["id"]
    for lead in doc["leads"]:
        ids = [c["id"] for c in lead["cves"]]
        if str(lead["disposition"]).startswith(("entry:", "update:")):
            lead["disposition"] = None  # a verifier may have dropped the entry since the last call
        entry, update = (next((m[c] for c in ids if c in m), None) for m in (new, changed))
        if entry or update:
            lead["disposition"] = f"entry:{entry}" if entry else f"update:{update}"
        elif not lead["disposition"] and all(c in held for c in ids) and not status_change(lead, said):
            lead["disposition"] = f"covered:{max(held[ids[0]])}"
        if any(c in held for c in ids):
            lead["store"]["entry"] = max(e for c in ids for e in held.get(c, ()))
    _write(path_of(out, run_id), doc)
    _remember(run_id, out, doc)
    count = Counter((x["disposition"] or "open").split(":")[0] for x in doc["leads"])
    left = [x for x in doc["leads"] if not x["disposition"]]
    say(f"{len(doc['leads'])} leads: " + (", ".join(f"{k} {n}" for k, n in sorted(count.items())) or "none"))
    for lead in left:
        part = [] if status_change(lead, said) else [c["id"] for c in lead["cves"] if c["id"] in held]
        say(f"NO DISPOSITION {show_lead(lead)}{' · an entry holds only ' + ', '.join(part) if part else ''}")
    if left:
        say(f"Research them, or: python3 tools/vuln.py stream-drop {run_id} <lead-id> {'|'.join(REASONS)} \"<one line>\"")
    return 1 if left else 0


def _remember(run_id: str, out: Path, doc: dict) -> None:
    path = out / "state" / "cve_stream.json"
    old = _json(path, {})
    old = old if isinstance(old, dict) else {}
    oldest = (datetime.fromisoformat(doc["computed_at"]) - timedelta(days=KEEP_DAYS)).strftime("%Y-%m-%d")
    mine = [{**{k: v for k, v in x.items() if k != "estate"}, "run_id": run_id} for x in doc["leads"] if x["origin"] == "stream"]
    here = {c["id"] for x in mine for c in x["cves"]}
    past = [x for x in old.get("leads") or [] if x["run_id"] != run_id and x["run_id"][:10] >= oldest
            and not (x["disposition"] in (None, "dropped:carried") and here.issuperset(c["id"] for c in x["cves"]))]
    waiting = [x for x in mine if x["disposition"] in (None, "dropped:carried")]
    carry = doc["carried_over"]
    since = {**carry["since"], **{c["id"]: x["carried_from"] or run_id for x in waiting for c in x["cves"]}}
    left = [c for c in carry["ids"] if c not in here]
    unknown = [r for r in old.get("unknown_vendors") or [] if r["day"] >= oldest and r["day"] != doc["computed_at"][:10]]
    estate_waiting = doc.get("carried_estate")
    _write(path, {"version": 1, "last_read": doc["computed_at"] if doc["status"] == "ok" else old.get("last_read"), "status": doc["status"], "leads": [*mine, *past],
                  "carried_over": {"count": (carry["count"] if left else 0) + len(waiting), "ids": sorted({*left, *(c["id"] for x in waiting for c in x["cves"])}),
                                   "since": since},
                  "sources": doc["sources"], "holes": [h for h in doc["holes"] if h not in doc.get("said_in_fields", ())], "unknown_vendors": [*doc["unknown_vendors"], *unknown], "cursor": doc["cursor"]})
    if estate_waiting is not None:
        mem = out / "state" / "vuln" / "stream.json"
        had = _json(mem, {})
        own = [{**x, "run_id": run_id} for x in doc["leads"] if x["origin"] == "estate"]
        back = {c["id"]: x["carried_from"] or run_id for x in own if x["disposition"] in (None, "dropped:carried") for c in x["cves"]}
        raised = {**(had.get("raised") or {}), **{c["id"]: run_id for x in own for c in x["cves"] if c["id"] not in back},
                  **{e["cve"]: run_id for x in doc["leads"] if x["origin"] == "stream" and x["disposition"] not in (None, "dropped:carried") for e in x.get("estate") or []}}
        _write(mem, {"version": 1, "raised": raised, "carried": {**estate_waiting, **back},
                     "leads": [*own, *(x for x in had.get("leads") or [] if x["run_id"] != run_id and x["run_id"][:10] >= oldest)]})


# --- the audit's view --------------------------------------------------------

def review(since: str, out: Path, say=print) -> int:
    """Leads against entries, from the committed files of the fires. Reads only."""
    count, drops, times, rows, fires, unread = Counter(), Counter(), Counter(), [], 0, []
    for f in sorted((out / "work").glob("*/cve-stream.json")):
        doc = _json(f, None)
        if f.parent.name[:10] < since or not isinstance(doc, dict):
            continue
        fires += 1
        unread += [f.parent.name] if doc["status"] != "ok" else []
        for x in doc["leads"]:
            kind, _, what = (x["disposition"] or "open").partition(":")
            count[kind] += 1
            if kind in ("dropped", "open"):
                drops[what] += kind == "dropped"
                rows.append((f.parent.name, x))
            if what == "carried" or x["carried_from"]:
                times.update(c["id"] for c in x["cves"])
        times.update(doc["carried_over"]["ids"])
    say(f"{fires} fires with a stream since {since}, {sum(count.values())} leads: " + (", ".join(f"{k} {n}" for k, n in count.most_common()) or "none"))
    say("Dropped by reason: " + (", ".join(f"{k} {n}" for k, n in drops.most_common() if n) or "none"))
    more = sorted(c for c, n in times.items() if n > 1)
    say(f"Carried more than once: {len(more)}{' (' + ', '.join(more[:20]) + ')' if more else ''}")
    if unread:
        say(f"A source was not read in: {', '.join(unread)}")
    for run, x in rows:
        say(f"{run}  {show_lead(x)}{' · ' + x['note'] if x.get('note') else ''}")
    return 0

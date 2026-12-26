#!/usr/bin/env python3
"""The vendors' own lists behind the computed vulnerability layer. Each is read only when the profile names
its product, by the `list` line of that product in config/product-names.yaml: `reader | name in the file`.

    redhat-oval   Red Hat's OVAL file of one release: every flaw of its packages with erratum or state
    atlassian     Atlassian's vulnerability transparency list: every version as affected or fixed
    paloalto      Palo Alto Networks' advisories, for the flaws whose CVE record does not name PAN-OS

A CVE record of an open source part names that part and not the product that ships it. The vendor's list
does. `attach()` folds what a list says into the stored facts, and tools/vuln_engine.py answers from it.

Every read is bounded in time, size and shape, and fails closed: SourceError, the old statements stay and
nothing is cleared. A list that shrank to half, or whose own time stamp is old, counts as not read.
A request holds the address of a public file and nothing of the profile: no version, no name of a component.
Red Hat's security data is published under CC BY 4.0. Guide: docs/vulnerability-layer.md.
"""
from __future__ import annotations

import bz2
import contextlib
import gzip
import html
import io
import json
import re
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

import vuln_engine as ve
import vuln_sources as vs

OVAL_URL = "https://security.access.redhat.com/data/oval/v2/"
ATLASSIAN_URL = "https://api.atlassian.com/vuln-transparency/v1/products"
PALOALTO_URL = "https://security.paloaltonetworks.com/json/"
READERS = {"redhat-oval": r"RHEL\d+/rhel-\d+", "atlassian": r"[A-Za-z][A-Za-z ]{2,60}", "paloalto": r"[A-Za-z][A-Za-z -]{2,60}"}
OVAL_MAX, OVAL_BYTES = 240, 3 << 30   # seconds for one file with its reading, and its size unpacked (0.8 GB today)
OVAL_OLD_DAYS = 4                     # Red Hat builds the file every day
PAGES_MAX, PAGES_SECONDS = 60, 120    # advisory pages in one update
SERIOUS = ve.SERIOUS
OPEN_STATES = ("Affected", "Fix deferred", "Will not fix", "Out of support scope")
UNAFFECTED = b"Unaffected components for"


def reader_of(rule: dict) -> tuple[str, str]:
    """("redhat-oval", "RHEL9/rhel-9") of a product with a list, else two empty strings."""
    kind, _, name = str(rule.get("list") or "").partition(" | ")
    return (kind, name) if kind in READERS and re.fullmatch(READERS[kind], name) else ("", "")


# --- Red Hat -----------------------------------------------------------------

_CVE = re.compile(rb"<cve ([^>]*)>(CVE-\d{4}-\d{4,})</cve>")
_TITLE = re.compile(rb"<title>(.*?)</title>", re.S)
_STATE = re.compile(rb'<resolution state="([^"]*)">(.*?)</resolution>', re.S)
_PART = re.compile(rb"<component>([^<]*)</component>")
_FIXED = re.compile(rb'comment="([^" ]+) is earlier than ')
_SOURCE = re.compile(r"RH\w+-\d{4}:\d+: (?:new packages: )?([\w.+-]+)")


def _definitions(body: bytes, deadline: float):
    """Every `<definition>` of a packed OVAL file as bytes, in pieces: the whole tree would need 1.5 GB.
    No XML parser touches the file, so an entity in it stays text."""
    unpack, rest, size, ended = bz2.BZ2Decompressor(), b"", 0, False
    for at in range(0, len(body), 1 << 16):
        try:
            data = unpack.decompress(body[at:at + (1 << 16)])
        except (OSError, EOFError, ValueError) as exc:
            raise vs.SourceError(f"Red Hat OVAL: {exc}") from None
        size += len(data)
        if size > OVAL_BYTES or time.monotonic() > deadline:
            raise vs.SourceError("Red Hat OVAL: too large or too slow")
        rest += data
        ended = b"</definitions>" in rest
        parts = rest.split(b"</definition>")
        rest = parts.pop()
        yield from parts
        if ended or unpack.eof:
            break
    if not ended:
        raise vs.SourceError("Red Hat OVAL: the file ends before its last definition")


def parse_oval(body: bytes, limit: int = OVAL_MAX) -> dict:
    """{stamp, definitions, rows: {CVE id: statement}}. A statement has the fields of `vs.redhat_statement` and
    `impact`, `score`, `fix_states` and, when a flaw is open in one package and fixed in another, `also`.
    "Unaffected components for" is no finding: it clears a CVE only when no other definition names it."""
    stamp, count, raw = "", 0, {}
    text = lambda b: vs.plain(html.unescape(b.decode("utf-8", "replace")), 200)  # noqa: E731
    for d in _definitions(body, time.monotonic() + limit):
        if not stamp and (m := re.search(rb"<oval:timestamp>([\dT:-]{19})", d)):
            stamp = m[1].decode()
        title, cves = _TITLE.search(d), _CVE.findall(d)
        if not title or b"<definition " not in d:
            continue
        count += 1
        clean, patch = title[1].startswith(UNAFFECTED), b'class="patch"' in d
        states = [(text(s), sorted({text(p) for p in _PART.findall(inner)})) for s, inner in _STATE.findall(d)] if not patch and not clean else []
        if patch:
            issued = re.search(rb'<issued date="([\d-]{10})"', d)
            source = _SOURCE.match(text(title[1]))
            advisory = re.match(r"RH\w+-\d{4}:\d+", text(title[1]))
            erratum = (issued[1].decode() if issued else "9999-12-31", advisory[0] if advisory else "", sorted({text(p) for p in _FIXED.findall(d)} | ({source[1]} if source else set())))
        for attrs, cve in cves:
            row = raw.setdefault(cve.decode(), {"open": [], "ask": [], "fixed": [], "clean": False, "impact": "", "score": None})
            said = dict(re.findall(r'(\w+)="([^"]*)"', attrs.decode("utf-8", "replace")))
            impact = said.get("impact", "").lower()
            if impact in ("low", "moderate", *SERIOUS):
                row["impact"] = max(row["impact"], impact, key=("", "low", "moderate", *SERIOUS).index)
            m = re.fullmatch(r"(\d+(?:\.\d+)?)/([A-Za-z0-9.:/]{1,200})", said.get("cvss3", ""))
            if m and 0 <= float(m[1]) <= 10:
                row["score"] = [float(m[1]), m[2]]
            if clean:
                row["clean"] = True
            elif patch:
                row["fixed"].append(erratum)
            for state, parts in states:  # a word nobody knows counts as open
                row["ask" if state == "Under investigation" else "open"].append((state, parts))
    if not stamp or not count:
        raise vs.SourceError("Red Hat OVAL: no time stamp or no definition in the file")
    return {"stamp": stamp, "definitions": count, "rows": {c: _said(r) for c, r in sorted(raw.items())}}


def _said(r: dict) -> dict:
    names = lambda rows: sorted({p for *_, parts in rows for p in parts})  # noqa: E731
    fixed = vs.newest_errata(r["fixed"])
    out = {"state": "none", "packages": [], "last": "", "advisory": "", "impact": r["impact"], "score": r["score"], "fix_states": sorted({s for s, _ in r["open"] + r["ask"]})}
    if r["open"]:
        out.update(state="open", packages=names(r["open"]))
    elif r["ask"]:
        out.update(state="investigating", packages=names(r["ask"]))
    elif fixed:
        out.update(state="fixed", **fixed)
    elif r["clean"]:
        out.update(state="not-affected")
    if fixed and out["state"] != "fixed":
        out["also"] = fixed
    return out


def _kept_file(name: str, cache: Path) -> Path:
    return cache / f"oval-{name.partition('/')[0].lower()}.json.gz"


def kept_oval(name: str, cache: Path) -> dict:
    """What the last good read of a release said, {} when there is no copy on this machine."""
    with contextlib.suppress(OSError, EOFError, ValueError):
        return json.loads(gzip.decompress(_kept_file(name, cache).read_bytes()))
    return {}


def read_oval(name: str, cache: Path, now: datetime, before: int = 0, url: str = OVAL_URL, limit: int = OVAL_MAX) -> dict:
    """The file of one release (`RHEL9/rhel-9`), from the copy of the last read when it did not change.
    `before`: how many definitions the last read had."""
    end, kept, had = time.monotonic() + limit, _kept_file(name, cache), kept_oval(name, cache)
    status, said, body = vs.fetch(f"{url}{name}-including-unpatched.oval.xml.bz2", limit, {"If-Modified-Since": had["modified"]} if had.get("modified") else None)
    if status == 304 and had.get("rows"):
        got = had
    elif status == 200:
        got = {**parse_oval(body, max(1, int(end - time.monotonic()))), "modified": said.get("last-modified", "")}
    else:
        raise vs.SourceError(f"Red Hat OVAL: HTTP {status}")
    age = now - datetime.fromisoformat(got["stamp"]).replace(tzinfo=timezone.utc)
    if age > timedelta(days=OVAL_OLD_DAYS):
        raise vs.SourceError(f"Red Hat OVAL: the file is of {got['stamp'][:10]}, older than {OVAL_OLD_DAYS} days")
    if got["definitions"] * 2 < before:
        raise vs.SourceError(f"Red Hat OVAL: only {got['definitions']} definitions, the last read had {before}")
    if status == 200:
        cache.mkdir(parents=True, exist_ok=True)
        tmp = kept.with_suffix(".tmp")
        tmp.write_bytes(gzip.compress(json.dumps(got, ensure_ascii=False).encode(), 1))
        tmp.replace(kept)
    return got


def oval_wanted(said: dict, through: str, packages, exploited: bool) -> str:
    """"" when a row that no CVE record ties to the release is kept, else why it is only counted."""
    if said["state"] in ("none", "not-affected"):
        return "none"
    hot = exploited or said["impact"] in SERIOUS or ve.named_package(said, packages)
    fixed = said if said["state"] == "fixed" else said.get("also")
    if exploited or fixed and through and fixed["last"] >= through or hot and (said["state"] != "fixed" or not through):
        return ""
    return (said["fix_states"] or ["fixed, no patched_through stated" if not through else "fixed before the last full update"])[0]


def no_row(cve: str, product: str, got: dict, through: str, packages) -> str:
    """Why a CVE has no row for a release, in the words of the copy of Red Hat's file. One sentence, never a guess."""
    if not got.get("rows"):
        return f"cannot tell why. Red Hat's file for {product} is not on this machine, the update reads it"
    file, said = f"Red Hat's file of {str(got.get('stamp'))[:10]}", got["rows"].get(cve)
    if not said or said["state"] == "none":
        return f"neither the CVE record nor {file} ties this flaw to it. Silence is no statement"
    if said["state"] == "not-affected":
        return f"{file} calls its packages unaffected"
    if not oval_wanted(said, through, packages, False):
        return f"cannot tell why. By {file} a row is due. The CVE record was withdrawn or not readable, or the profile changed since the last update"
    rated = f"rated {said['impact']} by Red Hat" if said.get("impact") else "without a rating by Red Hat"
    if said["state"] == "fixed" and through:
        return f"{file} says fixed in {ve._errata(said)}, before the last full update of {through}. Only an exploited flaw, or one whose own record names the product, keeps a row then"
    if said["state"] == "fixed":
        return f"{file} says fixed in {ve._errata(said)}, {rated}, and the profile states no `patched_through`. It is counted under what `show` does not see"
    return f"{file} says \"{', '.join(said['fix_states'])}\" for {ve._some(said['packages'])}, {rated}. " \
           "Such a flaw is counted and gets a row only when somebody exploits it, when it is important or critical, or when the profile names the package"


# --- Atlassian ---------------------------------------------------------------

def read_atlassian(name: str, url: str = ATLASSIAN_URL) -> dict:
    """{CVE id: {affected: [versions], fixed: [versions], since, page}} of one product. The file has no
    ETag and no date, so every read takes it whole (264 KB packed)."""
    try:
        status, said, body = vs.fetch(url, headers={"Accept-Encoding": "gzip"})
        if said.get("content-encoding") == "gzip":
            body = gzip.GzipFile(fileobj=io.BytesIO(body)).read(vs.BYTES_MAX + 1)
        if status != 200 or len(body) > vs.BYTES_MAX:
            raise vs.SourceError(f"Atlassian: HTTP {status}, {len(body)} bytes")
        doc = json.loads(body)
        versions, about = doc["products"][name]["versions"], doc.get("cve_metadata") or {}
        out: dict[str, dict] = {}
        for version, rows in versions.items():
            for cve, word in ((c, w) for r in rows for c, w in r.items()):
                if ve._numbers(version) and vs.CVE_ID.fullmatch(cve) and word in ("AFFECTED", "FIXED"):
                    out.setdefault(cve, {"affected": [], "fixed": []})[word.lower()].append(version)
    except (OSError, EOFError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise vs.SourceError(f"Atlassian: the list has no {name} or another shape ({type(exc).__name__})") from None
    if len(out) < 20:
        raise vs.SourceError(f"Atlassian: only {len(out)} flaws for {name}")
    for cve, row in out.items():
        meta = about.get(cve) or {}
        page = str(meta.get("atl_tracking_url") or "")
        row.update(affected=sorted(set(row["affected"]), key=ve._numbers), fixed=sorted(set(row["fixed"]), key=ve._numbers), since=vs._day(meta.get("cve_publish_date")),
                   page=page if re.fullmatch(r"https://[a-z.]*atlassian\.com/[\w/.-]{1,200}", page) else "")
    return out


# --- Palo Alto Networks ------------------------------------------------------

def _ranges(row: dict) -> dict:
    """Two short forms of the vendor's pages, written out as its CVE records write them: "12.2" as the start of a
    range is 12.2.0, and a start with `changes` and no end reaches to the first fix."""
    out = []
    for v in row.get("versions") or []:
        v = dict(v)
        first = min((c["at"] for c in v.get("changes") or [] if c.get("status") == "unaffected" and ve.parse("panos", str(c.get("at")))), key=lambda t: ve.parse("panos", t), default="")
        if v.get("status") == "affected" and first and not v.get("lessThan") and not v.get("lessThanOrEqual"):
            v["lessThan"] = first
        if v.get("lessThan") and re.fullmatch(r"\d+\.\d+", str(v.get("version"))):
            v["version"] += ".0"
        out.append(v)
    return {**row, "versions": out}


def read_paloalto(name: str, known: set[str], pages: dict[str, str], start: str, url: str = PALOALTO_URL) -> tuple[dict[str, dict], dict[str, str]]:
    """({CVE id: row}, {advisory id: its `updated`}). `known`: CVEs whose record names the product already.
    `pages`: what was read before, so a page is read again only when the vendor changed it."""
    end, out, seen = time.monotonic() + PAGES_SECONDS, {}, dict(pages)
    try:
        listed = json.loads(vs.get(f"{url}?limit=200"))
        rows = [(str(r["ID"]), str(r.get("updated") or ""), vs._day(r.get("date"))) for r in listed if name in (r.get("product") or [])]
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        raise vs.SourceError(f"Palo Alto Networks: the list has another shape ({type(exc).__name__})") from None
    if len(listed) < 20:
        raise vs.SourceError(f"Palo Alto Networks: only {len(listed)} advisories")
    due = [(i, changed, day) for i, changed, day in rows if re.fullmatch(r"(CVE|PAN-SA)-\d{4}-\d{4,}", i) and i not in known and pages.get(i) != changed and max(day, changed[:10]) >= start]
    for i, changed, day in due[:PAGES_MAX]:
        if time.monotonic() > end:
            raise vs.SourceError("Palo Alto Networks: too slow")
        try:
            raw = json.loads(vs.get(f"{url}{i}", 30))
            rec, cna = vs.trim(raw), raw["containers"]["cna"]
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            raise vs.SourceError(f"Palo Alto Networks: {i} has another shape ({type(exc).__name__})") from None
        mine = [{**_ranges(a), "at": f"{i}, affected[{n}]"} for n, a in enumerate(rec["affected"]) if a.get("product") == name]
        bulletin = not mine or not any(re.search(r"\d", f"{v.get('version')}{v.get('lessThan')}") for a in mine for v in a.get("versions") or [] if v.get("status") != "unknown") \
            and not all(a.get("defaultStatus") == "unaffected" and all(v.get("status") == "unaffected" for v in a.get("versions") or [{}]) for a in mine)
        for cve in {i} if i.startswith("CVE-") else set(vs.CVE_ID.findall(json.dumps(cna))) - known:
            out[cve] = {"affected": [] if bulletin else mine, "bulletin": bulletin, "since": day, "page": f"{url.removesuffix('json/')}{i}", "id": i,
                        "attacked": not bulletin and any(isinstance(v, dict) and v.get("exploitMaturity") == "ATTACKED" for m in cna.get("metrics") or [] for v in m.values()),
                        "scores": [[r[0], r[1], "vendor"] for r in rec["cvss"]] if not bulletin else [],
                        "texts": {k: rec[k] for k in vs.TEXT_FIELDS if rec.get(k)}}
        seen[i] = changed
    return out, seen


# --- into the facts ----------------------------------------------------------

def _few(said: dict, packages) -> dict:
    """A kernel erratum names 60 packages. Twelve and the ones of the profile are enough for an answer."""
    ours = {ve.fold(p) for p in packages or ()}
    kept = [*(p for p in said["packages"] if ve.fold(p) in ours), *(p for p in said["packages"] if ve.fold(p) not in ours)][:12 + len(ours)]
    return {**said, "packages": kept, **({"older": {p: v for p, v in said["older"].items() if p in kept}} if said.get("older") else {})}


def fold_in(fact: dict, kind: str, row: dict, read: str, packages=()) -> None:
    """What the vendor's list says about one CVE, into the fact of the product."""
    record = [r for r in fact.get("cvss") or [] if (r[2] if len(r) > 2 else "") != "vendor"]
    if kind == "redhat-oval":
        fact["statement"] = {**_few({k: v for k, v in row.items() if k != "score"}, packages), "read": read, "source": "oval", **({"also": _few(row["also"], packages)} if row.get("also") else {})}
        fact["cvss"] = ([[*row["score"], "vendor"]] if row.get("score") else []) + record
        fixed = row if row["state"] == "fixed" else row.get("also") or {}
        fact["vendor_page"] = f"https://access.redhat.com/errata/{fixed['advisory']}" if fixed.get("advisory") else f"https://access.redhat.com/security/cve/{fact['cve']}"
    elif kind == "atlassian":
        fact["list"] = {"affected": row["affected"], "fixed": row["fixed"], "read": read}
        fact.update({k: row[v] for k, v in (("vendor_page", "page"), ("vendor_since", "since")) if row[v]})
    else:
        fact.update(affected=row["affected"], vendor_page=row["page"], vendor_since=row["since"], bulletin=row["bulletin"], vendor_exploited=row["attacked"], cvss=row["scores"] + record)
        for k in vs.TEXT_FIELDS:  # the page is about the product, the CVE record about a part of it
            fact.pop(k, None)
        fact.update(row["texts"])
    if fact["match"] == "vendor-list" and fact.get("vendor_page"):
        fact["ref"] = fact["vendor_page"]


def attach(key: str, rule: dict, components: list[dict], facts: dict, records, active: set[str], start: str, kev: dict[str, str], cur: dict, cache: Path, now: datetime, net) -> dict:
    """Reads the list of one product and folds it into `facts`. `records(ids)` gives CVE records, `active` the
    CVEs CISA calls exploited among those just read. Returns what the cursor remembers of it.
    Raises SourceError before it changes a fact."""
    kind, name = reader_of(rule)
    read, had = now.strftime("%Y-%m-%d"), dict(cur or {})
    mine = {c: f for (c, k), f in facts.items() if k == key}
    named = {c for c, f in mine.items() if f["match"] == "name"}
    listed = lambda c: kev.get(c) or (mine.get(c) or {}).get("kev") or ""  # noqa: E731
    hot = lambda c: bool(listed(c)) or c in active or ((mine.get(c) or {}).get("ssvc") or {}).get("exploitation") == "active"  # noqa: E731
    left, keep_old, packages = Counter(), set(), sorted({p for c in components for p in c.get("packages") or []})
    if kind == "redhat-oval":
        got = net.oval(name, cache, now, int(had.get("definitions") or 0))
        through = min((c.get("patched_through") or "" for c in components), default="")
        rows, wanted = got["rows"], set()
        for c, said in rows.items():
            why = oval_wanted(said, through, packages, hot(c))
            if not why:
                wanted.add(c)
            elif why != "none" and c not in named:
                left[why] += 1
        out = {"definitions": got["definitions"], "stamp": got["stamp"], "left_out": dict(left.most_common())}
        blank = {"state": "none", "packages": [], "last": "", "advisory": "", "impact": "", "score": None, "fix_states": []}
    elif kind == "atlassian":
        rows = net.atlassian(name)
        wanted, out, blank = set(rows), {"flaws": len(rows)}, None
    else:
        rows, seen = net.paloalto(name, named, had.get("pages") or {}, start)
        wanted, out, blank = set(rows), {"pages": seen}, None
        again = {i for i in seen if seen[i] != (had.get("pages") or {}).get(i)}  # read just now, the others stand as they were
        keep_old = {c for c, f in mine.items() if f.get("vendor_page", "").rpartition("/")[2] not in again}
    for c in [c for c, f in mine.items() if f["match"] == "vendor-list" and c not in wanted | keep_old]:
        del facts[c, key]
    news = sorted(c for c in wanted if (mine.get(c) or {}).get("match") not in ("name", "vendor-list"))
    for cve, rec in records(news) if news else ():
        if rec is None or rec["state"] != "PUBLISHED":
            continue
        on = rec["kev"] or kev.get(cve) or ""
        since = max(rec["published"], on, rows[cve].get("since") or "", rows[cve].get("last") or "", (rows[cve].get("also") or {}).get("last") or "")
        if since < start:
            continue
        facts[cve, key] = {"cve": cve, "product": key, "match": "vendor-list", "affected": [], "kev": on, **{k: rec.get(k) for k in ("published", "updated", "assigner", "title", "ssvc", "cvss", "ref")}}
    for (cve, k), f in facts.items():
        if k != key or f["match"] not in ("name", "vendor-list"):
            continue
        if cve in rows and (kind != "paloalto" or f["match"] == "vendor-list"):
            fold_in(f, kind, rows[cve], read, packages)
        elif blank:
            fold_in(f, kind, blank, read)
        elif kind == "atlassian":
            f.pop("list", None)
    return {**out, "read": read}

#!/usr/bin/env python3
"""The facts of a CVE that another project can match against an inventory, one line each, beside the rows.

    state/cve_facts/<YYYY>/<YYYY-MM-DD>.jsonl   the file with the name of the row's file under state/cves/
    state/cve_facts/older/<YYYY-MM>.jsonl

    build()     the line of one flaw, from its record, the marks of the other sources and the KEV catalogue
    changed()   the lines a read has to write: of a row that is new on file, of a row that has a line already, and of a
                row that is owed one
    Since       the first day of the store, read from the store itself: the earliest `seen` of a row that has a line
    owed()      the rows from that day on that have no line, and the lines that do not hold the score of their row
    line_of()   the line of one CVE id, for whoever shows it. None says nothing: a row from before the store has no line
    pick(), write(), check(), readback()   the files. `root` is always the folder state/cve_facts

A line holds only what a source states, as the source writes it: every score with its vector, the listing of the KEV
catalogue, the addresses a source gives behind a claim, and the products with their ranges. Nothing is computed from a
vector, no version is compared with another, and no name is converted. `unstated` names what is not on the line because
nobody stated it where this code reads: `cvss` when no source that was read gives a score, `affected` when the author's
part of the record names no product or the record was not read. So a missing key is never read as "none". A list that
was cut says how much it left out (`cut` on the line, `cpe_cut`, `ranges_cut` and `versions_cut` on a product). The row is the judgement of the platform's rules about the
same flaw, and it never waits for a line: a facts file that cannot be written costs its lines and no row.

No network and no clock. Decision: docs/adr/0084. The keys, normative: docs/pipeline.md. Guide: docs/vulnerability-layer.md.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "site")]
import vuln_names as vn  # noqa: E402
import vuln_rows as vw  # noqa: E402
import vuln_sources as vs  # noqa: E402
from merge_state import FACT_KEYS, facts_line, facts_shape, id_order  # noqa: E402, so that a merge and a write give the same bytes

FOLDER = "state/cve_facts"
FILE_MAX = 16 << 20  # bytes of one file. The largest day of the measurement has 5 MiB
KEYS = FACT_KEYS
PRODUCT_KEYS = ("vendor", "product", "vendor_id", "product_id", "cpe", "cpe_cut", "package", "purl", "collection", "default", "ranges", "ranges_cut", "versions", "versions_cut", "fixed_versions",
                "ranges_complete")
CUT_KEYS = {"cpe_cut": "cpe", "ranges_cut": "ranges", "versions_cut": "versions"}  # the count of what a cut left out, and the list it stands beside
SCORE_KEYS, KEV_KEYS, LINK_KEYS = ("score", "version", "severity", "vector", "by"), ("added", "due", "ransomware"), ("kev", "ref")
RANGE_KEYS = ("scheme", "introduced", "fixed", "last_affected")
UNSTATED = ("cvss", "affected")
_NAME = re.compile(r"(?:\d{4}/\d{4}-\d\d-\d\d|older/\d{4}-\d\d)\.jsonl")
_UNKNOWN = object()  # the catalogue was not asked: the listing on the line stays
_SEEN = re.compile(r'\{"id":"[^"]+","pub":"[^"]*","seen":"(\d{4}-\d\d-\d\d)"')  # a row as tools/vuln_rows.py writes it


def root_of(store: Path) -> Path:
    """The folder of the facts beside the folder of the rows."""
    return store.with_name(Path(FOLDER).name)


# --- one line ------------------------------------------------------------------

def _ordered(doc: dict, keys: tuple) -> dict:
    return {k: doc[k] for k in keys if doc.get(k) not in (None, "", [], {})}


def _guarded(line: dict) -> dict:
    """`line` as it may stand in a file that git keeps, in the shape of the store. A version that the guard masked, because it
    has the shape of a key, is no version any more: its product is not complete."""
    out = vs.safe(line, 400)
    for was, p in zip(line.get("affected") or [], out.get("affected") or []):
        if any(was.get(k) != p.get(k) for k in ("ranges", "versions", "fixed_versions")):
            p["ranges_complete"] = False
    return facts_shape(out)


def _listing(listing: dict | None) -> dict | None:
    """One listing of the KEV catalogue as a line keeps it. Its days are text from outside: one that is no day is left out."""
    return _ordered({**listing, **{k: vs._day(listing.get(k)) for k in ("added", "due")}}, KEV_KEYS) if listing else None


def _scores(rec: dict, marks: list[dict], old: dict, read: bool) -> list[dict]:
    """Every score a source states: those of the record in its order, then those of the marks. A record that was not read
    now keeps the scores of the line on file, and what EUVD said in an earlier read stays until EUVD says something else."""
    new = [{"score": float(m["score"][0]), "version": m["score"][1], "vector": m.get("vector") or "", "by": m["score"][2]} for m in marks if m.get("score")]
    again = any(s["by"] == "euvd" for s in new)
    base = list((rec.get("stated") or {}).get("cvss") or []) if read else [s for s in old.get("cvss") or [] if not (again and s.get("by") == "euvd")]
    if read and not again:
        base += [s for s in old.get("cvss") or [] if s.get("by") == "euvd"]
    own = any(s.get("by") == "cna" for s in base)
    out = {}
    for s in [*base, *(s for s in new if not (own and s["by"] == "cna"))]:  # the feed of a vendor repeats the score of its own record
        s = _ordered(s, SCORE_KEYS)
        if "score" in s:
            out.setdefault(json.dumps(s, sort_keys=True), s)
    return list(out.values())


def _products(rec: dict, names: vn.Names | None) -> list[dict]:
    """The products of a record with the ids of the naming table, each id only where the table knows exactly one. A product
    that names nothing (no vendor, no product, no CPE name, no package) is left out."""
    out, ids = [], {}
    for p in (rec.get("stated") or {}).get("affected") or []:
        p = {**p, **{k: "" for k in ("vendor", "product") if vn.vendor_words(p.get(k)) in vn.NOBODY}}
        if not any(p.get(k) for k in ("vendor", "product", "cpe", "package", "purl")):
            continue
        key = (p.get("vendor"), p.get("product"))
        if names and key not in ids:
            ids[key] = (names.vendor_id(key[0]) if key[0] else None, names.product_id(key[0], key[1]) if key[1] else None)
        vendor_id, product_id = ids.get(key) or (None, None)
        out.append({**_ordered({**p, "vendor_id": vendor_id, "product_id": product_id}, PRODUCT_KEYS[:-1]), "ranges_complete": bool(p.get("ranges_complete"))})
    return out


def build(rec: dict, marks: list[dict], names: vn.Names | None = None, old: dict | None = None, listing=_UNKNOWN) -> dict | None:
    """The line of one flaw. `rec` is what `vuln_sources.trim` makes of its record, or {"cve": id} when the record was not
    read now: then what the record said on the line on file `old` stays. `marks` are those of the other sources. `listing`
    is the row of the KEV catalogue for this flaw, None when the catalogue was read and does not list it, and left out
    when nobody read the catalogue. A record that is withdrawn changes only the listing on the line. None when the record
    was read and `trim` could not tell what it states: no line is better than one that says "nothing stated"."""
    old, read = old or {}, "state" in rec
    if read and rec["state"] != "PUBLISHED" and old:
        return old if listing is _UNKNOWN else with_listing(old, listing)
    if read and not isinstance(rec.get("stated"), dict):
        return None
    stated = rec.get("stated") or {}
    if listing is _UNKNOWN:  # the record carries CISA's own copy of the day, and a read without the catalogue has no more
        kev = old.get("kev") or _listing({"added": rec.get("kev")})
    else:
        kev = _listing(listing)
    behind = ([stated["kev_ref"]] if stated.get("kev_ref") else []) if read else (old.get("links") or {}).get("kev") or []
    links = {"kev": behind if kev else [], "ref": list(stated.get("exploit") or []) if read else (old.get("links") or {}).get("ref") or []}
    affected = _products(rec, names) if read else old.get("affected") or []
    cvss = _scores(rec, marks, old, read)
    line = {"id": rec["cve"], "cvss": cvss, "kev": kev, "links": _ordered(links, LINK_KEYS), "affected": affected, "cut": (stated.get("cut") if read else old.get("cut")) or None,
            "unstated": [k for k, v in zip(UNSTATED, (cvss, affected)) if not v]}
    return _guarded(line)


def with_listing(line: dict, listing: dict | None) -> dict:
    """`line` with the listing of the KEV catalogue as it stands today, for a flaw whose record nobody read now. CISA changes
    a due date or the word about ransomware without a new listing, and takes a listing back."""
    kev = _listing(listing)
    links = {**(line.get("links") or {}), **({} if kev else {"kev": []})}
    return _guarded({**line, "kev": kev, "links": _ordered(links, LINK_KEYS)})


class Since:
    """The first day of the store: the earliest `seen` of a row that has a line, "" while there is no line. No day in the code
    says it, the store does, so both sides of a merge find the same day in the merged files. A read feeds it while the rows
    and then the lines pass by (`row`, `line`), so it costs no second reading of a file."""

    def __init__(self) -> None:
        self.seen, self.day = {}, ""

    def row(self, i: str, text: str) -> None:
        if m := _SEEN.match(text):
            self.seen[i] = m[1]

    def line(self, i: str) -> None:
        day = self.seen.get(i)
        if day and (not self.day or day < self.day):
            self.day = day


def changed(built: dict[str, dict], now: dict[str, dict], written: dict[str, dict], on_file: dict[str, dict], have: dict[str, tuple[str, dict]], catalogue: dict | None,
            since: str = "", heard=()) -> dict[str, tuple[str, dict]]:
    """{id: (file, line)} of the lines a read writes. `built` are the lines of the rows `now` that this read made, `written`
    the rows whose line in the row files changes, `on_file` the rows that were on file, `have` the lines on file with their
    file. A row that is new on file gets its line. A row with a line gets it again when a fact differs. A row from before
    the store has no line and gets none here: there is no day in this code that decides it. `since` is the first day of the
    store (`Since`): a row first seen on or after it that has no line is owed one, because its line could not be made or
    written, or code from before the store made the row. It gets the line in the read that reads its record again, `heard`
    names those rows: a line made without the record would say "not stated" of what the record states. `catalogue` is
    the KEV catalogue when it was read: a line whose record nobody read still learns what the catalogue says now."""
    out = {}
    for i, line in built.items():
        if i in have:
            if line != have[i][1]:
                out[i] = (have[i][0], line)
        elif i in written and i not in on_file or since and i in heard and i in on_file and (now[i].get("seen") or "") >= since and not now[i].get("gone"):
            out[i] = (vw.path_of(now[i]), line)
    for i, (name, line) in have.items() if catalogue is not None else ():
        if i not in built and (new := with_listing(line, catalogue.get(i))) != line:
            out[i] = (name, new)
    return out


# --- the files -----------------------------------------------------------------

def files(root: Path) -> list[Path]:
    return sorted(p for p in root.glob("*/*.jsonl")) if root.is_dir() else []


def owed(root: Path, rows: dict[str, dict]) -> tuple[str, list[str], list[str]]:
    """(the first day of the store, the rows first seen on or after it that have no line, the lines that do not hold the score
    of their row). `rows` are all rows on file. The second list is what a read still owes: each of them gets its line when
    its record is read again. The third is a line that a read made and could not write: it is written when the row is
    made again. A withdrawn row is owed nothing."""
    have = pick(root)[0]
    day = min((rows[i]["seen"] for i in have if i in rows and rows[i].get("seen")), default="")
    without = [i for i, r in rows.items() if day and (r.get("seen") or "") >= day and i not in have and not r.get("gone")]
    says = lambda line, s: any((x.get("score"), x.get("by")) == (s[0], s[2]) for x in line.get("cvss") or [])  # noqa: E731
    stale = [i for i, (_, line) in have.items() if i in rows and not rows[i].get("gone") and len(s := rows[i].get("score") or []) == 3 and not says(line, s)]
    return day, sorted(without, key=id_order), sorted(stale, key=id_order)


def _valid(line) -> bool:
    return isinstance(line, dict) and bool(vw.ID.fullmatch(str(line.get("id")))) and all(isinstance(line.get(k) or [], list) for k in ("cvss", "affected", "unstated")) \
        and all(isinstance(x, dict) for k in ("cvss", "affected") for x in line.get(k) or []) and all(isinstance(line.get(k) or {}, dict) for k in ("kev", "links"))


def _read(path: Path, say: list[str], want=None) -> dict[str, dict]:
    """The lines of one file. What cannot be read goes into `say` and costs that line, or that file when it is above the mark."""
    out, name = {}, f"{path.parent.name}/{path.name}"
    try:
        if path.stat().st_size > FILE_MAX:
            raise ValueError(f"larger than {FILE_MAX >> 20} MiB")
        data = path.read_bytes()
    except (OSError, ValueError) as exc:
        say.append(f"{name} could not be read ({exc})")
        return out
    for n, part in enumerate(data.split(b"\n"), 1):
        raw = part.decode("utf-8", errors="replace")
        if not raw.strip() or want and (m := vw._LINE_ID.match(raw)) and not want(m[1], raw):
            continue
        try:
            line = json.loads(part.decode("utf-8"))
            if not _valid(line):
                raise ValueError("another shape")
        except (ValueError, TypeError, RecursionError) as exc:
            say.append(f"{name} line {n} could not be read ({type(exc).__name__})")
            continue
        out[line["id"]] = line
    return out


def pick(root: Path, want=None) -> tuple[dict[str, tuple[str, dict]], list[str]]:
    """({id: (file, line)}, what could not be read) of the lines for which `want(id, text)` is true, all without it. Never
    raises: a damaged line costs that line."""
    out, say = {}, []
    for path in files(root):
        name = f"{path.parent.name}/{path.name}"
        out.update({i: (name, line) for i, line in _read(path, say, want).items()})
    return out, say


def line_of(root: Path, cve: str, row: dict | None = None) -> dict | None:
    """The facts line of one CVE id, None when there is none. With its row only the one file is opened that can hold it."""
    if row and row.get("pub"):
        path = root / vw.path_of(row)
        return _read(path, [], lambda i, _text: i == cve).get(cve) if path.is_file() else None
    hit = pick(root, lambda i, _text: i == cve)[0].get(cve)
    return hit[1] if hit else None


def write(root: Path, lines: dict[str, tuple[str, dict]]) -> tuple[list[str], list[str]]:
    """(the files whose bytes changed, what was not written and why). Never raises, and nothing here is asked before a row
    is written: a file that would pass FILE_MAX stays as it is, and the lines of that day are missing."""
    by_file: dict[str, dict] = {}
    for i, (name, line) in lines.items():
        if _NAME.fullmatch(name) and _valid(line) and line["id"] == i:
            by_file.setdefault(name, {})[i] = line
    done, notes = [], []
    for name, mine in sorted(by_file.items()):
        path, lost = root / name, []
        try:
            have = _read(path, lost) if path.exists() else {}
            if lost and not have and path.stat().st_size:
                raise ValueError(lost[0])  # nothing of the file could be read: it is kept as it is
            text = "".join(facts_line({**have, **mine}[i]) for i in sorted({*have, *mine}, key=id_order)).encode("utf-8")
            if len(text) > FILE_MAX:
                raise ValueError(f"it would have {len(text)} bytes, more than the {FILE_MAX >> 20} MiB of one file")
            if (path.read_bytes() if path.exists() else b"") == text:
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(text)
            tmp.replace(path)
            done.append(name)
            notes += [f"{FOLDER}/{x}. That line was left out, the file was written with the others" for x in lost[:3]]
        except (OSError, ValueError) as exc:
            notes.append(f"{FOLDER}/{name} was not written ({exc}). {len(mine)} facts lines are missing, no row is")
    return done, notes


def carried(lines: dict[str, tuple[str, dict]]) -> str:
    """The lines as a fire keeps them between its read and its close, beside the rows in work/<run-id>/cve-rows.jsonl."""
    return "".join(json.dumps({"facts": name, "line": line}, ensure_ascii=False, separators=(",", ":")) + "\n" for name, line in lines.values())


def uncarried(items: list[dict]) -> tuple[list[dict], dict[str, tuple[str, dict]]]:
    """(rows, lines) of what `carried` and the rows wrote into one file."""
    rows = [x for x in items if "facts" not in x]
    return rows, {x["line"]["id"]: (x["facts"], x["line"]) for x in items if "facts" in x and _valid(x.get("line")) and isinstance(x["facts"], str)}


# --- one line in words -----------------------------------------------------------

SHOWN = 8  # products of one line that `say` prints


def _range(r: dict) -> str:
    end = f"to before {r['fixed']}" if r.get("fixed") else f"through {r['last_affected']}" if r.get("last_affected") else "and later"
    return f"from {r.get('introduced')} {end}" + (f" ({r['scheme']})" if r.get("scheme") else "")


def say(line: dict | None, name: str = "") -> list[str]:
    """A facts line for a reader of `vuln.py status`. Without a line it says so: a row without a line says nothing."""
    if not line:
        return ["Facts: no line. The row is older than the facts, or its line could not be written (python3 tools/vuln.py check names those). That says nothing about scores or products"]
    out = [f"Facts{' in ' + FOLDER + '/' + name if name else ''}:"]
    for s in line.get("cvss") or []:
        out.append("  Score " + ", ".join(str(x) for x in (s.get("score"), f"CVSS {s['version']}" if s.get("version") else "", s.get("severity"), f"by {s.get('by')}", s.get("vector")) if x not in (None, "")))
    if kev := line.get("kev"):
        out.append("  CISA KEV: " + ", ".join(f"{k} {kev[k]}" for k in KEV_KEYS if kev.get(k)))
    for k, word in (("kev", "The listing"), ("ref", "Tagged as an exploit")):
        if urls := (line.get("links") or {}).get(k):
            out.append(f"  {word}: {' '.join(urls)}")
    products = line.get("affected") or []
    for p in products[:SHOWN]:
        ids = [p[k] for k in ("vendor_id", "product_id") if p.get(k)]
        bits = [f"ranges {'; '.join(_range(r) for r in p['ranges'])}" if p.get("ranges") else "", f"versions {', '.join(p['versions'])}" if p.get("versions") else "",
                f"fixed in {', '.join(p['fixed_versions'])}" if p.get("fixed_versions") else "", f"the rest is {p['default']}" if p.get("default") else "",
                f"package {p['package']}" if p.get("package") else "", p.get("purl") or "", f"{len(p['cpe'])} CPE names, the first {p['cpe'][0]}" if p.get("cpe") else "",
                *(f"the record has {p[k]} more {word} than the line keeps" for k, word in (("cpe_cut", "CPE names"), ("ranges_cut", "ranges"), ("versions_cut", "single versions")) if p.get(k)),
                "every stated range is here" if p.get("ranges_complete") else "the record says more about versions than these ranges hold"]
        out.append(f"  {' '.join(x for x in (p.get('vendor'), p.get('product')) if x) or 'a product without a name'}{' (' + ', '.join(ids) + ')' if ids else ''}: {'. '.join(b for b in bits if b)}")
    more = len(products) - SHOWN
    out += [f"  and {more} more products on the line"] if more > 0 else []
    out += [f"  The record names {line['cut']} more products than the line keeps"] if line.get("cut") else []
    out += ["  No source that was read gives a score"] if "cvss" in (line.get("unstated") or ()) else []
    out += ["  No product: the author's part of the record names none, or the record was not read. Another party's part of the record is not read for products"] if "affected" in (line.get("unstated") or ()) else []
    return out


# --- what is wrong with them -----------------------------------------------------

def _shape(line: dict) -> list[str]:
    """What a line holds that the writer never writes."""
    out = [f"unknown keys: {', '.join(sorted(extra))}"] if (extra := set(line) - set(KEYS)) else []
    out += [f"neither `{k}` nor `{k}` in `unstated`" for k in UNSTATED if not line.get(k) and k not in (line.get("unstated") or [])]
    out += [f"`{k}` and `{k}` in `unstated`" for k in UNSTATED if line.get(k) and k in (line.get("unstated") or [])]
    for p in line.get("affected") or []:
        if extra := set(p) - set(PRODUCT_KEYS):
            out.append(f"a product with unknown keys: {', '.join(sorted(extra))}")
        if not isinstance(p.get("ranges_complete"), bool):
            out.append("a product without `ranges_complete`")
        for k, of in CUT_KEYS.items():
            if k in p and not (isinstance(p[k], int) and not isinstance(p[k], bool) and p[k] > 0 and isinstance(p.get(of), list) and len(p[of]) == 50):
                out.append(f"a product whose `{k}` is no count beside a list of 50")
        if p.get("ranges_complete") and (p.get("ranges_cut") or p.get("versions_cut")):
            out.append("a product with a cut list of versions and `ranges_complete`")
    return out


def check(root: Path, rows_root: Path) -> list[str]:
    """What is wrong with the files: a name that is none (a stray `.tmp` of a write that broke off among them), a file above
    the mark, a line nobody can read, a line that the writer would not write so, a line in the wrong order or twice, and a
    line without a row in the file of the same name. What a read still owes is no fault of a file: `owed`."""
    out = [f"{p.relative_to(root).as_posix()}: no file of the store has this name" for p in sorted(root.rglob("*")) if p.is_file() and not (len(p.relative_to(root).parts) == 2 and p.suffix == ".jsonl")] if root.is_dir() else []
    for path in files(root):
        name, say = f"{path.parent.name}/{path.name}", []
        if not _NAME.fullmatch(name):
            out.append(f"{name}: no file of the store has this name")
            continue
        lines = _read(path, say)
        out += say
        if say and not lines:
            continue
        for i, line in lines.items():
            out += [f"{name}: {i} has {x}" for x in _shape(line)]
        text = path.read_text(encoding="utf-8", errors="replace").split("\n")
        ids = [m[1] for raw in text if (m := vw._LINE_ID.match(raw))]
        if ids != sorted(set(ids), key=id_order):
            out.append(f"{name}: not in the order of the ids, or one stands twice")
        rows = rows_root / name
        there = {m[1] for raw in rows.read_text(encoding="utf-8", errors="replace").split("\n") if (m := vw._LINE_ID.match(raw))} if rows.is_file() else set()
        if lone := sorted(set(lines) - there, key=id_order):
            out.append(f"{name}: {len(lone)} lines without a row in {vw.FOLDER}/{name}: {', '.join(lone[:5])}{' and more' if len(lone) > 5 else ''}")
    return [f"{FOLDER}/{x}" for x in out]


def readback(root: Path) -> tuple[int, int, list[str]]:
    """(lines, files, what is wrong): every line read back and written again must give the bytes on file. A line that fails
    was written by other code or by hand, and a merge would change it."""
    count, wrong, paths = 0, [], files(root)
    for path in paths:
        name, say = f"{path.parent.name}/{path.name}", []
        lines = _read(path, say)
        wrong += say
        try:
            raw = {m[1]: text for text in path.read_text(encoding="utf-8", errors="replace").split("\n") if (m := vw._LINE_ID.match(text))}
        except OSError:
            continue
        for i, line in lines.items():
            count += 1
            if facts_line(line) != raw.get(i, "") + "\n":
                wrong.append(f"{name}: {i} is not written as the writer writes it")
    return count, len(paths), [f"{FOLDER}/{x}" for x in wrong]


def counts(root: Path) -> tuple[int, int]:
    """(lines, files), counted by the start of each line."""
    paths = files(root)
    return sum(bool(vw._LINE_ID.match(raw)) for p in paths for raw in p.read_text(encoding="utf-8", errors="replace").split("\n")), len(paths)

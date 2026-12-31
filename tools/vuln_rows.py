#!/usr/bin/env python3
"""One row for every CVE: what the public records say about it, and nothing else.

    state/cves/<YYYY>/<YYYY-MM-DD>.jsonl   the CVEs published on that day, from FIRST_DAY on
    state/cves/older/<YYYY-MM>.jsonl       older ones that changed since, by month of publication

    build()    a row from a record of the CVE list and the marks of the other sources
    starts()   the rule that a row meets now and did not meet before
    group()    rows that an `entry` rule took as due findings, one for each entry to write
    status()   entry, lead, dropped or tracked, computed from the row, the history and the entries
    load(), pick(), write(), check()   the files. `root` is always the folder state/cves

What a matcher of another project needs of a flaw (every score, the products with their ranges) stands beside the rows
in state/cve_facts/, written by tools/vuln_facts.py. A row never waits for it.

What the platform decided stands in state/cve_history.jsonl, what it published in entries/. A row repeats neither,
so a decision rewrites no row. No network and no clock. The rules: config/vulnerability-rules.yaml, asked by
`vuln_rules.Judge`. The columns, normative: docs/pipeline.md. Guide: docs/vulnerability-layer.md.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "site")]
import vuln_engine as ve  # noqa: E402
import vuln_history as vh  # noqa: E402
import vuln_known as vk  # noqa: E402
import vuln_names as vn  # noqa: E402
import vuln_rules as vr  # noqa: E402
import vuln_sources as vs  # noqa: E402
from merge_state import ROW_KEYS, id_order, in_shape, join_row  # noqa: E402, so that a merge and a write give the same bytes

FOLDER = "state/cves"
FIRST_DAY = "2026-11-27"  # the first day with a file of its own. It never moves, or a row would stand in two files
FILE_MAX = 4 << 20        # bytes of one file. The largest day has 958 KB
TITLE_MAX = 120
KEYS = ROW_KEYS
SOURCES, SAYS = ("cve", "kev", "epss", "euvd", "msrc", "github"), ("kev", "cisa", "euvd", "msrc")
ID = re.compile(r"CVE-\d{4}-\d{4,}|GHSA(?:-[0-9a-z]{4}){3}")
_LINE_ID = re.compile(r'\{"id":"([^"]+)"')


# --- one row -----------------------------------------------------------------

def _clean(text, limit: int) -> str:
    """A name. It is compared with other names, so it gets no "…" where it is cut. A title goes through `vuln_sources.headline`."""
    return vs.plain(" ".join(re.sub(r"[<>`]+", " ", vs.plain(text, 4000)).split()), limit).strip()


def names_of(rec: dict) -> list[tuple[str, str]]:
    """(vendor, product) of everything a record names, without a vendor that is only "n/a" and without nameless products."""
    out = [(_clean(a.get("vendor"), 60), _clean(a.get("product") or a.get("packageName"), 80)) for a in rec.get("affected") or []]
    return list(dict.fromkeys((v if vn.vendor_words(v) not in vn.NOBODY else "", p) for v, p in out if vn.vendor_words(p) not in vn.NOBODY))


def _scores(rec: dict, marks: list[dict], old: dict, read: bool) -> tuple[list | None, str]:
    """([number, version, by], way) of the one score that counts (vuln_engine.score)."""
    import vuln_feeds as vf  # the site reads rows as well and needs no source for that
    rows = [[*r[:3], ve.version_of(r[1]), vf.way(r[1])] for r in rec.get("cvss") or []]
    own = any(r[2] == "cna" for r in rows)
    rows += [[m["score"][0], "", m["score"][2], m["score"][1], m.get("way") or ""] for m in marks if m.get("score") and not (own and m["score"][2] == "cna")]
    if had := old.get("score"):  # a record read now says all it has to say. EUVD's word came in another read and stays
        rows += [[had[0], "", had[2], had[1], old.get("way") or ""]] if not read or had[2] == "euvd" else []
    best = ve.score({"cvss": rows})
    if not best:
        return None, ""
    way = next(r[4] for r in rows if (float(r[0]), r[2], r[3]) == (best["score"], best["by"], best["version"]) and str(r[1] or "") == best["vector"])
    return [best["score"], best["version"], best["by"]], way


def _exploited(rec: dict, marks: list[dict], old: dict, read: bool, today: str) -> dict | None:
    """{by, since}: everybody who says so, and the first day anybody gives. The day of the read when nobody gives one."""
    ssvc, said = rec.get("ssvc") or {}, {}
    if rec.get("kev"):
        said["kev"] = rec["kev"]
    if ssvc.get("exploitation") == "active":
        said["cisa"] = ssvc.get("at") or rec.get("published") or ""
    for m in marks:
        for who in m.get("exploited") or []:
            said[who] = min(filter(None, (said.get(who), m.get("since"))), default="")
    had = old.get("exploited") or {}
    kept = [w for w in had.get("by") or [] if w in said or not (w == "cisa" and read)]
    by = {*said, *kept}
    days = [d for d in (*said.values(), had.get("since") if kept else "") if d]
    return {"by": [w for w in SAYS if w in by], "since": min(days, default=today)} if by else None


def build(rec: dict, marks: list[dict], today: str, known: vk.Known, old: dict | None = None) -> dict | None:
    """The row of one flaw. `rec` is what `vuln_sources.trim` makes of its record, or {"cve": id} when the record was not
    read now. `marks` are those of the other sources (tools/vuln_feeds.py), the KEV catalogue's in the same form. `old` is the row
    on file: what a source said in an earlier read stays. None for a withdrawn flaw that has no row yet."""
    old, i = old or {}, rec["cve"]
    advisory, read = i.startswith("GHSA-"), "state" in rec
    gone = next((m["gone"] for m in marks if m.get("gone")), "") if advisory else (rec.get("updated") or today) if read and rec["state"] != "PUBLISHED" else ""
    if gone:  # the record is empty now. What it said stays on the row
        return in_shape({**old, "gone": old.get("gone") or gone, "mod": max(rec.get("updated") or "", old.get("mod") or "")}) if old else None
    first = lambda key: next((m[key] for m in marks if m.get(key)), None)  # noqa: E731
    names = names_of(rec)
    if not names and old.get("product") and not read:
        named = {k: old.get(k) for k in ("vendor", "product", "more")}
    else:
        names = names or list(dict.fromkeys((_clean(m.get("vendor"), 60), _clean(m.get("product"), 80)) for m in marks if m.get("product")))
        vendor, product = (None if advisory else known.pick(names)) or next(iter(names), ("", ""))
        named = {"vendor": vendor, "product": product, "more": max(0, len(names) - 1) or None}
    hit = None if advisory else known.match(named["vendor"], named["product"])
    score, way = _scores(rec, marks, old, read)
    ssvc = rec.get("ssvc") or {}
    poc = {*(rec.get("poc") or ()), *(w for m in marks for w in m.get("poc") or ()), *(() if read else old.get("poc") or ())}
    src = {*(old.get("src") or ()), *(["cve"] if read else []), *(m["src"] for m in marks)}
    changed = max((m.get("mod") or "" for m in marks), default="") if advisory or not read and not old else ""
    published = old.get("pub") or rec.get("published") or min((m["pub"] for m in marks if m.get("pub")), default="") or rec.get("updated") or today
    row = {
        "id": i, "pub": published, "seen": old.get("seen") or today, "mod": max(rec.get("updated") or "", old.get("mod") or "", changed), **named,
        "title": vs.headline((rec.get("title") if read else old.get("title")) or first("title") or old.get("title"), TITLE_MAX),
        "score": score, "way": way, "exploited": _exploited(rec, marks, old, read, today), "poc": [w for w in ("cisa", "cna", "ref") if w in poc],
        "auto": ssvc.get("automatable") if read else old.get("auto"), "impact": ssvc.get("impact") if read else old.get("impact"),
        "ref": str(rec.get("ref") or (old.get("ref") if not read else "") or first("ref") or old.get("ref") or "")[:200],
        "src": [w for w in SOURCES if w in src], "known": hit[0] if hit else None,
        "no_action": (True if any(m.get("no_action") for m in marks) else None) if any(m["src"] == "msrc" for m in marks) else old.get("no_action"),
        **{k: old.get(k) for k in ("rule", "rule_at", "same_as")},
    }
    return in_shape(vs.safe({k: v for k, v in row.items() if v not in (None, "", [], {})}))


def same(a: dict | None, b: dict | None) -> bool:
    """Whether two rows say the same. A new day of change alone is a re-export of the record."""
    rest = lambda r: {k: v for k, v in (r or {}).items() if k not in ("seen", "mod")}  # noqa: E731
    return rest(a) == rest(b)


def starts(row: dict, was: dict | None, judge: vr.Judge) -> tuple[str, str] | None:
    """(action, name of the rule) that the row meets now and did not meet when it was `was`, else None. Both are judged by the
    same rules on the same day, so an edit of the rules is no news. It starts a second time when a stronger action holds
    now, for example an entry after a lead, and when somebody exploits a flaw that nobody exploited before."""
    now, before = judge.raises(row), judge.raises(was)
    if not now or not before:
        return now
    fresh = vr.exploited(row) and not vr.exploited(was)
    return now if fresh or vr.rank(now[0]) < vr.rank(before[0]) else None


def relist(row: dict, products: vk.Known) -> dict:
    """The row as the list reads it today, so that an edit of the list never looks like news about an old flaw."""
    hit = None if row["id"].startswith("GHSA-") else products.match(row.get("vendor"), row.get("product"))
    return {**{k: v for k, v in row.items() if k != "known"}, **({"known": hit[0]} if hit else {})}


# --- due findings --------------------------------------------------------------

def called(row: dict) -> str:
    return vh.called({"vendor": row.get("vendor"), "product": row.get("product")})


def _advisory(row: dict) -> str:
    """The address of an advisory that covers several flaws, else "". An address with one CVE id, or a bare host, is none."""
    ref = str(row.get("ref") or "")
    return "" if len(set(ID.findall(ref))) == 1 or not re.match(r"https?://[^/]+/[^/]", ref) else ref


def _family(vendor, product, family, day, products: vk.Known) -> tuple:
    """One vendor, one family, one day is one finding. A vendor that the list names with `*` has many unrelated
    products, so there the product's own name counts as well."""
    term = (products.match(vendor, product) or ("", ""))[1]
    return products.vendor(vendor, product), family, day, vk.words(product) if term == "*" else ""


def group(rows: list[dict], history: dict[str, list[dict]], products: vk.Known | None = None, epss: dict | None = None) -> list[dict]:
    """The due findings of rows that started to meet an `entry` rule, which `rule` of each row names: one for each entry to write. Rows of one advisory
    belong together, and so do the rows of one vendor and product family on one day."""
    products, epss = products or vk.shipped(), epss or {}
    parent: dict = {}

    def root(x):
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    for r in rows:
        keys = [("family", *_family(r.get("vendor"), r.get("product"), r.get("known"), r.get("rule_at"), products))]
        for key in keys + ([("ref", _advisory(r))] if _advisory(r) else []):
            parent[root(r["id"])] = root(key)
    groups: dict = {}
    for r in sorted(rows, key=lambda r: id_order(r["id"])):
        groups.setdefault(root(r["id"]), []).append(r)
    return [_due(g, history, products, epss) for g in groups.values()]


def _due(rows: list[dict], history: dict, products: vk.Known, epss: dict) -> dict:
    top = next((r for r in rows if vr.exploited(r)), max(rows, key=lambda r: (r.get("score") or [0])[0]))
    terms = Counter(t if t != "*" else str(r.get("product")) for r in rows if (t := (products.match(r.get("vendor"), r.get("product")) or ("", ""))[1]))
    return {"id": due_id(rows[0]["id"]), "rule": top.get("rule"),
            "family": top.get("known"), "vendor": top.get("vendor"), "product": ", ".join(t for t, _ in terms.most_common(4)) or top.get("product"),
            "cves": [r["id"] for r in rows], "facts": {r["id"]: {**facts(r, epss), "rule": r.get("rule")} for r in rows}, "refs": list(dict.fromkeys(r["ref"] for r in rows if r.get("ref")))[:20],
            "why": None, "covered_by": [], "history": [{"cve": r["id"], **e} for r in rows if any(e["what"] == "dropped" for e in history.get(r["id"], [])) for e in vh.earlier(history[r["id"]])],
            "first_day": top.get("rule_at"), "carried": 0, "wait": None, "disposition": None}


def due_id(name: str) -> str:
    return "due-" + hashlib.sha256(name.encode()).hexdigest()[:8]


def facts(row: dict, epss: dict) -> dict:
    return {"score": row.get("score"), "way": row.get("way"), "exploited": row.get("exploited"), "poc": row.get("poc") or [], "epss": epss.get(row["id"]),
            "name": called(row), "more": row.get("more"), "title": row.get("title") or "", "pub": row.get("pub")}


def hot(finding: dict) -> bool:
    """Whether somebody exploits a flaw of a due finding."""
    return any((f or {}).get("exploited") for f in finding["facts"].values())


def key_of(finding: dict, products: vk.Known) -> tuple:
    """What two findings share when one entry holds both, as `group` sees it."""
    return _family(finding.get("vendor"), str(finding.get("product")).split(", ")[0], finding.get("family"), finding.get("first_day"), products)


# --- the status ----------------------------------------------------------------

def status(row: dict, events: list[dict], held, open_ids) -> tuple[str, str | None]:
    """(entry | lead | dropped | tracked, the name of the rule that raised it last or None). `events` are those of the history, `held` has every
    id in `cves[]` of an entry, `open_ids` every id that waits for a fire in state/cve_stream.json."""
    last = vh.last(events or []) or {}
    rule = next((e["rule"] for e in reversed(events or []) if e.get("rule")), None) or row.get("rule")  # an event from before the rules had names holds none
    if row["id"] in held:
        return "entry", rule
    if row["id"] in open_ids or last.get("what") in ("lead", "returned", "admitted"):
        return "lead", rule
    return ("dropped", rule) if last.get("what") == "dropped" else ("tracked", rule)


# --- the files -----------------------------------------------------------------

def path_of(row: dict) -> str:
    """The file of a row below state/cves. It follows from the day of publication alone, so nobody needs an index."""
    return f"{row['pub'][:4]}/{row['pub']}.jsonl" if row["pub"] >= FIRST_DAY else f"older/{row['pub'][:7]}.jsonl"


def files(root: Path, since: str | None = None) -> list[Path]:
    """`since` leaves out the files of earlier days. Those of older CVEs always count."""
    return sorted(p for p in root.glob("*/*.jsonl") if p.parent.name == "older" or not since or p.stem >= since) if root.is_dir() else []


def _read(path: Path, say: list[str], want=None, whole: bool = False) -> dict[str, dict]:
    """The rows of one file. What cannot be read goes into `say`. With `whole` a file that gives no row at all raises
    `Damaged`: the caller wants to replace it, and one damaged byte or line must never cost the others."""
    out, name = {}, f"{path.parent.name}/{path.name}"
    try:
        if path.stat().st_size > FILE_MAX:
            raise ValueError(f"larger than {FILE_MAX >> 20} MB")
        data = path.read_bytes()
    except (OSError, ValueError) as exc:
        if whole:
            raise _damaged(name, exc) from None
        say.append(f"{name} could not be read ({exc})")
        return out
    text, torn = data.decode("utf-8", errors="replace"), set()
    if "\ufffd" in text:
        torn = {n for n, raw in enumerate(data.split(b"\n"), 1) if raw.decode("utf-8", errors="ignore").encode("utf-8") != raw}
    lines = text.split("\n")
    for n, text in enumerate(lines, 1):
        if not text.strip() or want and (m := _LINE_ID.match(text)) and not want(m[1], text):
            continue
        try:
            row = json.loads(text)
            if not ID.fullmatch(row["id"]) or not re.fullmatch(r"\d{4}-\d\d-\d\d", row["pub"]) or not isinstance(row.get("exploited") or {}, dict) or not isinstance(row.get("score") or [], list):
                raise ValueError("another shape")
        except (ValueError, KeyError, TypeError) as exc:
            say.append(f"{name} line {n} could not be read ({type(exc).__name__})")
            continue
        if n in torn:
            say.append(f"{name} line {n} holds a byte that is no UTF-8. The row was read without it")
        out[row["id"]] = join_row(None, out[row["id"]], row) if row["id"] in out else row
    if whole and data.strip() and not out:
        raise _damaged(name, "no line of it is a row")
    return out


def _damaged(name: str, why) -> vh.Damaged:
    return vh.Damaged(f"{FOLDER}/{name} could not be read ({why}). It is kept as it is. Restore it: git checkout HEAD -- {FOLDER}/{name}")


def load(root: Path, since: str | None = None) -> tuple[dict[str, dict], list[str]]:
    """(rows by id, what could not be read). Never raises: a damaged line costs its own row."""
    return pick(root, None, since)


def pick(root: Path, want=None, since: str | None = None) -> tuple[dict[str, dict], list[str]]:
    """As `load`, only the rows for which `want(id, line)` is true. The others are not even parsed."""
    out, say = {}, []
    for path in files(root, since):
        for i, row in _read(path, say, want).items():
            out[i] = join_row(None, out[i], row) if i in out else row
    return out, say


def write(root: Path, rows: list[dict]) -> list[str]:
    """Puts rows into their files and returns the files whose bytes changed, relative to `root`. A row on file whose
    record is newer stays. All files are read before the first is written, so `Damaged` means that nothing changed."""
    by_file: dict[str, list[dict]] = {}
    for r in rows:
        by_file.setdefault(path_of(r), []).append(r)
    todo = []
    for name, mine in sorted(by_file.items()):
        path, lost = root / name, []
        have = _read(path, lost, whole=True) if path.exists() else {}
        if lost:
            print(f"{FOLDER}/{name}: {len(lost)} damaged lines, the first: {lost[0]}. What could be read stays. `vuln.py seed --resume` reads a missing row again", file=sys.stderr)
        for r in mine:
            if str((have.get(r["id"]) or {}).get("mod") or "") <= str(r.get("mod") or ""):
                have[r["id"]] = r
        text = "".join(line(have[i]) for i in sorted(have, key=id_order)).encode("utf-8")
        if (path.read_bytes() if path.exists() else b"") != text:
            todo.append((name, path, text))
    for _, path, text in todo:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(text)
        tmp.replace(path)
    return [name for name, *_ in todo]


def readable(root: Path, rows: list[dict]) -> None:
    """Raises `Damaged` when `write` would refuse one of the files of `rows`. For whoever writes something else beside the
    rows first (the facts, tools/vuln_facts.py): a refused row file must move nothing."""
    for name in sorted({path_of(r) for r in rows}):
        if (root / name).exists():
            _read(root / name, [], whole=True)


def line(row: dict) -> str:
    return json.dumps(in_shape(row), ensure_ascii=False, separators=(",", ":")) + "\n"


def check(root: Path) -> list[str]:
    """What is wrong with the files: a line nobody can read, an unknown key, a row in the wrong file or in two, a file out of order."""
    out, seen = [], {}
    for path in files(root):
        name = f"{path.parent.name}/{path.name}"
        for i, row in _read(path, out).items():
            if extra := set(row) - set(KEYS):
                out.append(f"{name}: {i} has unknown keys: {', '.join(sorted(extra))}")
            if path_of(row) != name:
                out.append(f"{name}: {i} was published on {row['pub']} and belongs into {path_of(row)}")
            if seen.setdefault(i, name) != name:
                out.append(f"{name}: {i} stands in {seen[i]} as well")
        ids = [m[1] for text in path.read_text(encoding="utf-8", errors="replace").split("\n") if (m := _LINE_ID.match(text))]
        if ids != sorted(set(ids), key=id_order):
            out.append(f"{name}: not in the order of the ids, or one stands twice")
    return [f"{FOLDER}/{x}" for x in out]

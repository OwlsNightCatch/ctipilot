#!/usr/bin/env python3
"""tools/lookup.py: ask the entry store one question from a shell.

Built for a triage agent or an analyst who holds one alert: a CVE id, a
product, an actor or tool name, an ATT&CK technique or a plain word. It prints
the matching entries' triage fields, newest activity first, a few hundred
tokens each. The site's JSON files answer the same question at 80,000 tokens
and more.

    python3 tools/lookup.py CVE-2026-125351
    python3 tools/lookup.py Mitel MiCollab
    python3 tools/lookup.py "Mustang Panda" --limit 3
    python3 tools/lookup.py T1190 --since 2026-12-01
    python3 tools/lookup.py "device code" --as text --json

The words of a query are one name. Several CVE ids or technique ids are a
list, and an entry that carries any of them matches.

How a query is read (`--as` forces one reading)
-----------------------------------------------
- cve        an entry's `cves[]` carries the id. With none, entries whose text
             names it.
- technique  the entry maps the id or one of its sub-techniques, or the
             technique's exact ATT&CK name was given.
- name       an entity name, alias or registry key, an affected product or the
             title carries the name. `exact` in the output means the whole
             label equals the query, `part` means a longer label contains it.
- text       every word stands somewhere in the entry. Used when no name
             matches, otherwise only counted.

It reads `entries/`, `entities/registry.yaml`, the ATT&CK pin and the queue of
unverified legacy entries. It needs no per-run index, writes nothing and prints
only what an entry carries. No match is not proof that a thing is harmless.
Exit 0 when the store was read, with or without a match.
"""
from __future__ import annotations

import argparse
import functools
import json
import re
import signal
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
import build  # noqa: E402  (the site's own reading of guidance lines and exploitation)
import content_model as cm  # noqa: E402

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,}", re.I)
TID_RE = re.compile(r"T\d{4}(?:\.\d{3})?", re.I)
LINES = (("exposure", "Exposure"), ("detection", "Detection"),
         ("triage", "Triage"), ("takeaway", "Defender takeaway"))
CVE_GROUPS = 4   # text output only, --json carries every CVE
CVES_PER_GROUP = 5
VERSIONS_CHARS = 160
PRODUCTS = 8


@functools.lru_cache(maxsize=None)
def words(text) -> list[str]:
    """Lower-case words, split where letters meet digits, so `SMA1000`,
    `SMA 1000` and `sma-1000` are one name and `APT4` is not in `APT42`."""
    return re.findall(r"[^\W\d_]+|\d+", str(text or "").lower())


def plain(md) -> str:
    """Markdown text with each link cut to its label, on one line."""
    s = re.sub(r"\[([^\]]*)\]\([^)\s]*\)", r"\1", str(md or ""))
    return " ".join(s.split())


def _clip(text: str, n: int = VERSIONS_CHARS) -> str:
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0].rstrip(",;") + " … (--json)"


def _part(query: str, label) -> bool:
    """Every word of the query stands in the label. The pieces of one word
    (`SMA1000`) must stand side by side."""
    text = " " + " ".join(words(label)) + " "
    parts = [" ".join(words(w)) for w in re.findall(r"[^\W_]+", query)]
    return bool(parts) and all(f" {p} " in text for p in parts)


class Store:
    """The entries with what a lookup needs beside them. Every part can be
    handed in, so a test or another tool runs it on its own data."""

    def __init__(self, entries=None, registry=None, attack=None, legacy=None):
        self.entries = cm.collect_entries() if entries is None else entries
        self.registry = cm.load_registry() if registry is None else registry
        if attack is None:
            attack = (cm.load_attack_dataset() or {}).get("techniques") or {}
        self.attack = attack
        self.legacy = (build.load_legacy_pending(ROOT / "state" / "legacy_review.json")
                       if legacy is None else legacy)
        self._products = cm.product_alias_index(self.registry)
        self._merged: dict[str, list] = {}
        for key, ent in self.registry.items():
            if isinstance(ent, dict) and ent.get("merged_into"):
                self._merged.setdefault(cm.resolve_entity_key(self.registry, key), []).append(key)

    def key_labels(self, key: str) -> list[str]:
        """Every spelling of one registry record, tombstones merged into it included."""
        canon = cm.resolve_entity_key(self.registry, key)
        out = []
        for k in [canon] + self._merged.get(canon, []):
            ent = self.registry.get(k) or {}
            out += [k, k.split(":", 1)[-1], ent.get("name")] + list(ent.get("aliases") or [])
        return [x for x in out if isinstance(x, str) and x]

    def labels(self, e: dict) -> list[tuple[str, str]]:
        """(what it names, label) for everything an entry is about."""
        out = []
        for key in e.get("entities") or []:
            out += [(key, x) for x in self.key_labels(str(key))]
        for raw in e.get("affected_products") or []:
            out.append((str(raw), str(raw)))
            key = cm.product_key(raw, self._products)
            if key in self.registry:
                out += [(str(raw), x) for x in self.key_labels(key)]
        out.append(("title", e.get("title") or ""))
        return out

    def match_name(self, e: dict, name: str) -> tuple[str, str] | None:
        """("exact" or "part", what matched), None when the entry is not about it."""
        q = words(name)
        part = None
        for what, label in self.labels(e):
            if q and q == words(label) and what != "title":
                return "exact", what
            if part is None and _part(name, label):
                part = ("part", what)
        return part

    def match_text(self, e: dict, text: str) -> bool:
        return _part(text, " ".join(str(e.get(k) or "") for k in ("title", "headline", "summary", "body")))

    def match_cve(self, e: dict, cves: list[str]) -> str | None:
        """`cves` when a cves[] record carries one, `text` when only the text names one."""
        wanted = {c.upper() for c in cves}
        if wanted & {str(c.get("id") or "").upper() for c in e.get("cves") or [] if isinstance(c, dict)}:
            return "cves"
        text = " ".join(str(e.get(k) or "") for k in ("title", "headline", "summary", "body"))
        return "text" if wanted & {c.upper() for c in CVE_RE.findall(text)} else None

    def technique_ids(self, query: str) -> list[str]:
        """Technique ids in a query, else the id of an exact technique name."""
        ids = [t.upper() for t in TID_RE.findall(query)]
        if not ids:
            q = words(query)
            ids = [t for t, rec in self.attack.items()
                   if isinstance(rec, dict) and q and words(rec.get("name")) == q
                   and not rec.get("revoked_by") and not rec.get("deprecated")]
        return [cm.resolve_technique_id(self.attack, t) for t in ids]

    def match_technique(self, e: dict, ids: list[str]) -> list[str]:
        have = cm.entry_technique_ids(e, self.attack or None)
        return [t for t in have if any(t == i or t.startswith(i + ".") for i in ids)]


def kind_of(query: str) -> str:
    if CVE_RE.search(query):
        return "cve"
    if TID_RE.fullmatch(query.split()[0]) and all(TID_RE.fullmatch(w) for w in query.split()):
        return "technique"
    return "name"


def search(store: Store, query: str, kind: str = "auto", since: str = "") -> dict:
    """{kind, hits: [(entry, matched)], also: str}, hits newest activity first."""
    pool = [e for e in store.entries if (cm.entry_activity_ts(e) or "") >= since]
    if kind == "auto":
        kind = kind_of(query)
        if kind == "name" and not any(store.match_name(e, query) for e in pool):
            kind = "technique" if store.technique_ids(query) else "text"
    hits, also = [], ""
    if kind == "cve":
        cves = CVE_RE.findall(query)
        found = [(e, store.match_cve(e, cves)) for e in pool]
        hits = [(e, "carries the CVE") for e, m in found if m == "cves"]
        named = [(e, "only its text names the CVE") for e, m in found if m == "text"]
        if not hits:
            hits = named
        elif named:
            also = f"{len(named)} more only name it in their text"
    elif kind == "technique":
        ids = store.technique_ids(query)
        for e in pool:
            got = store.match_technique(e, ids)
            if got:
                hits.append((e, "maps " + ", ".join(got)))
    elif kind == "name":
        text_only = 0
        for e in pool:
            m = store.match_name(e, query)
            if m:
                hits.append((e, f"{m[0]}: {m[1]}"))
            elif store.match_text(e, query):
                text_only += 1
        if text_only:
            also = f"{text_only} more only carry the words in their text (--as text)"
    else:
        hits = [(e, "text") for e in pool if store.match_text(e, query)]
    hits.sort(key=lambda h: (cm.entry_activity_ts(h[0]) or "", h[0]["id"]), reverse=True)
    return {"kind": kind, "hits": hits, "also": also}


def record(store: Store, e: dict, matched: str) -> dict:
    """The triage fields of one entry, all of them the entry's own."""
    ins = build.entry_insights(e)
    cves = [{"id": c.get("id"), "cvss": c.get("cvss"), "cvss_version": cm.cvss_version(c),
             **{k: c.get(k) for k in ("status", "affected", "fixed")},
             # the versions as data, only where the row has them: a row without the keys says nothing
             **{k: c[k] for k in cm.RANGE_ROW_KEYS if k in c}}
            for c in e.get("cves") or [] if isinstance(c, dict)]
    out = {
        "id": e["id"], "url_path": build.entry_url_path(e), "title": plain(e.get("title")),
        "priority": e.get("priority"), "kind": e.get("kind"), "matched": matched,
        "first_published": e.get("discovered_at"), "last_activity": cm.entry_activity_ts(e),
        "exploited": build._entry_exploited(e),
        "cisa_kev": [c["id"] for c in cves if "cisa-kev" in (c.get("status") or [])],
        "rating": cm.classification_code(e) or None, "verification": e.get("verification"),
        "legacy_unverified": e["id"] in store.legacy,
        "cves": cves, "affected_products": e.get("affected_products") or [],
        "techniques": cm.entry_technique_ids(e, store.attack or None),
    }
    for key, _ in LINES:
        out[key] = plain(ins.get(key)) or None
    upd = ins.get("update_takeaway")
    out["latest_update_takeaway"] = {"at": upd["at"], "text": plain(upd["md"])} if upd else None
    # an entry without any labelled line still has to say what it is about
    out["summary"] = None if any(out[k] for k, _ in LINES) else plain(e.get("summary")) or None
    return out


def _cve_lines(cves: list, asked: list[str]) -> list[str]:
    """CVEs that share status and versions on one line, the asked ones first."""
    groups: dict[tuple, list] = {}
    asked = [a.upper() for a in asked]
    for c in sorted(cves, key=lambda c: str(c["id"]).upper() not in asked):
        key = (", ".join(c.get("status") or []), str(c.get("affected") or ""), str(c.get("fixed") or ""))
        score = f"CVSS {c['cvss_version']}: {c['cvss']}" if c.get("cvss_version") else c.get("cvss")
        groups.setdefault(key, []).append(f"{c['id']}" + (f" ({score})" if score else ""))
    out = []
    for (status, affected, fixed), ids in list(groups.items())[:CVE_GROUPS]:
        more = f" +{len(ids) - CVES_PER_GROUP} more" if len(ids) > CVES_PER_GROUP else ""
        bits = [", ".join(ids[:CVES_PER_GROUP]) + more, status,
                f"affected {_clip(affected)}" if affected else "", f"fixed {_clip(fixed)}" if fixed else ""]
        out.append("  " + " | ".join(b for b in bits if b))
    if len(groups) > CVE_GROUPS:
        left = sum(len(v) for v in list(groups.values())[CVE_GROUPS:])
        out.append(f"  +{left} more CVEs (--json)")
    return out


def render(rec: dict, asked: list[str] = ()) -> str:
    expl = "yes" if rec["exploited"] else "not reported"
    if rec["cisa_kev"]:
        expl += " (CISA KEV)"
    out = [f"[{str(rec['priority'] or 'unrated').upper()}] {rec['title']}",
           f"  {rec['url_path']}  ({rec['matched']})",
           "  " + " | ".join(x for x in (
               f"exploited: {expl}" if rec["cves"] or rec["exploited"] else "", f"rating {rec['rating']}" if rec["rating"] else "",
               str(rec["verification"] or ""), f"published {str(rec['first_published'])[:10]}",
               f"active {str(rec['last_activity'])[:10]}"
               if str(rec["last_activity"])[:10] != str(rec["first_published"])[:10] else "") if x)]
    if rec["legacy_unverified"]:
        out.append("  Legacy entry, not re-verified: check its sources before acting on it")
    out += _cve_lines(rec["cves"], list(asked))
    if rec["affected_products"]:
        names = [str(x) for x in rec["affected_products"]]
        out.append("  Products: " + ", ".join(names[:PRODUCTS])
                   + (f" +{len(names) - PRODUCTS} more (--json)" if len(names) > PRODUCTS else ""))
    if rec["techniques"]:
        out.append("  ATT&CK: " + ", ".join(rec["techniques"]))
    if rec["summary"]:
        out.append("  Summary: " + rec["summary"])
    out += [f"  {label}: {rec[key]}" for key, label in LINES if rec[key]]
    upd = rec["latest_update_takeaway"]
    if upd:
        out.append(f"  Update {upd['at'][:10]}: {upd['text']}")
    return "\n".join(out)


def _date(value: str) -> str:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise argparse.ArgumentTypeError("use YYYY-MM-DD")
    return value


def _limit(value: str) -> int:
    n = int(value)
    if n < 0:
        raise argparse.ArgumentTypeError("0 prints all, no negative numbers")
    return n


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Look up entries by CVE, product, entity, ATT&CK technique or word.")
    ap.add_argument("query", nargs="+", help="a CVE id, a technique id, a name or words")
    ap.add_argument("--as", dest="kind", default="auto", choices=("auto", "cve", "technique", "name", "text"))
    ap.add_argument("--since", type=_date, default=None, help="only entries active on or after this day")
    ap.add_argument("--limit", type=_limit, default=5, help="entries to print (default 5, 0 prints all)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    query = " ".join(args.query).strip()
    if not words(query):
        ap.error("the query holds no word")
    if args.kind == "cve" and not CVE_RE.search(query):
        ap.error("--as cve needs a CVE id")
    store = Store()
    if args.kind == "technique" and not store.technique_ids(query):
        ap.error("--as technique needs a technique id or its exact ATT&CK name")
    res = search(store, query, args.kind, args.since or "")
    total = len(res["hits"])
    shown = res["hits"][:args.limit] if args.limit else res["hits"]
    recs = [record(store, e, matched) for e, matched in shown]
    if args.json:
        print(json.dumps({"query": query, "matched_as": res["kind"], "total": total, "shown": len(recs),
                          "also": res["also"] or None, "entries": recs}, indent=1, ensure_ascii=False))
        return 0
    if not total:
        print(f"No entry matches {query!r} ({res['kind']}). That is not proof that it is harmless or unaffected.")
        return 0
    print(f"{query}: {total} matching entr{'y' if total == 1 else 'ies'} ({res['kind']}), {len(recs)} shown, "
          "newest activity first" + (f". {res['also']}" if res["also"] else ""))
    for rec in recs:
        print("\n" + render(rec, CVE_RE.findall(query)))
    return 0


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # `| head` ends the output quietly
    sys.exit(main())

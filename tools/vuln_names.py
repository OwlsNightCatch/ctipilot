#!/usr/bin/env python3
"""One id for a product and one for a vendor, from any spelling.

    python3 tools/vuln.py name "<free text>"

The product id is its key in the entity registry (`product:<slug>`). The naming table
(config/product-names.yaml) adds what CVE records write for it, the edition below it, and the
vendor ids (`vendor:<slug>`). A name that fits two products is ambiguous and gets no id. A name
nobody knows gets none either: nothing here invents one.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "site")]
import content_model as cm  # noqa: E402
import vuln_engine as ve  # noqa: E402

NOBODY = {"", "n/a", "n a", "na", "unknown", "unspecified", "none", "various", "multiple"}
_LEGAL = {"inc", "incorporated", "ltd", "limited", "llc", "gmbh", "ag", "co", "corp", "corporation", "se", "sa", "bv", "plc", "kk"}
# Names for other tools, never matched here. A CPE of the 2.3 form without a version, a package URL without one.
CPE = re.compile(r"cpe:2\.3:[aoh]:(?:[a-z0-9._~-]|\\[^\w\s])+:(?:[a-z0-9._~-]|\\[^\w\s])+")
CPE_VENDOR = re.compile(r"(?:[a-z0-9._~-]|\\[^\w\s])+")
PURL = re.compile(r"pkg:[a-z][a-z0-9.+-]*(?:/[\w.~%+-]+)+")
fold = cm._fold_product_label


def vendor_words(name) -> str:
    """A vendor's name without case, punctuation and legal form: "TP-Link Systems Inc." is "tp link systems"."""
    words = re.sub(r"[^\w]+", " ", str(name or "").lower().replace("_", " ")).split()
    while len(words) > 1 and words[-1] in _LEGAL:
        words.pop()
    return " ".join(words)


class Names:
    def __init__(self, table: dict[str, dict], vendors: list[dict], registry: dict):
        self.table = table
        self.vendors = {v["key"]: v for v in vendors}
        self._vendor = {vendor_words(n): v["key"] for v in vendors for n in (v["name"], *(v.get("aliases") or []))}
        self.registry = registry
        self.index = cm.product_alias_index(registry)
        self._bare: dict[str, set[str]] = {}  # a registry name without its first word: "NetScaler" of "Citrix NetScaler"
        for key, r in registry.items():
            if isinstance(r, dict) and r.get("type") == "product" and " " in str(r.get("name")):
                self._bare.setdefault(fold(str(r["name"]).split(" ", 1)[1]), set()).add(cm.resolve_entity_key(registry, key))
        self._editions: dict[str, set[str]] = {}
        for key, r in table.items():
            for n in {key, r.get("name"), *(r.get("aliases") or []), *(p for line in r["cve"] for p in (line.split(" | ")[1].rstrip("* "), " ".join(line.split(" | ")[:2]).rstrip("* ")))}:
                self._editions.setdefault(fold(n), set()).add(key)

    # --- vendors

    def vendor_id(self, name) -> str | None:
        return self._vendor.get(vendor_words(name))

    def spellings(self, name) -> set[str]:
        """Every known spelling of this vendor, as `vendor_words`."""
        v = self.vendors.get(self.vendor_id(name) or "")
        return {vendor_words(name)} | ({vendor_words(n) for n in (v["name"], *(v.get("aliases") or []))} if v else set())

    def leading_vendor(self, text) -> str | None:
        """The vendor a product name starts with."""
        words = vendor_words(text).split()
        return next((self._vendor[" ".join(words[:n])] for n in range(min(4, len(words)), 0, -1) if " ".join(words[:n]) in self._vendor), None)

    # --- products

    def edition(self, vendor, product) -> str | None:
        """The row of the naming table that a record's own two strings name."""
        name = (ve.fold(vendor), ve.fold(product))
        return next((k for k, r in self.table.items() if any(ve._is(name, ve.pair(p)) for p in r["cve"])), None)

    def _known(self, label) -> str | None:
        """A registry record, also for a name with a release at its end. Never an invented key."""
        for text in (str(label or ""), cm.product_display_name(label)):
            if fold(text) in self.index:
                return self.index[fold(text)]
        return None

    def product_id(self, vendor, product) -> str | None:
        """The id for the vendor and product string of a CVE record or of the KEV catalogue."""
        if vendor_words(product) in NOBODY:
            return None
        edition = self.edition(vendor, product)
        if edition:
            return self.table[edition].get("registry") or None
        names = [str(vendor or "")]
        vid = self.vendor_id(vendor)
        if vid:
            names += [self.vendors[vid]["name"], *(self.vendors[vid].get("aliases") or [])]
        for n in names:
            hit = self._known(f"{n} {product}")
            if hit:
                return hit
        hit = self._known(product)  # the product alone counts only when its own record is this vendor's
        slugs = tuple(cm.slugify(vendor_words(n)) for n in names if vendor_words(n) not in NOBODY)
        return hit if hit and (not slugs or hit.partition(":")[2].startswith(slugs)) else None

    def resolve(self, text: str) -> dict:
        """{product_id, edition, vendor_id, candidates}. `candidates` holds what an ambiguous name could mean."""
        text = " ".join(str(text).split())
        out = {"product_id": None, "edition": None, "vendor_id": None, "candidates": []}
        if " | " in text:
            vendor, product = text.split(" | ")[:2]
            return {**out, "product_id": self.product_id(vendor, product), "edition": self.edition(vendor, product), "vendor_id": self.vendor_id(vendor)}
        if text in self.registry and text.startswith("product:"):
            key = cm.resolve_entity_key(self.registry, text)
            return {**out, "product_id": key, "vendor_id": self._vendor_of(key)}
        if text in self.vendors:
            return {**out, "vendor_id": text}
        editions = self._editions.get(fold(text), set())
        ids = {self.table[k].get("registry") for k in editions} - {None}
        known = self._known(text)
        if known:
            ids.add(known)
        if not ids:
            ids = self._bare.get(fold(text)) or self._bare.get(fold(cm.product_display_name(text))) or set()
        if len(ids) > 1:
            return {**out, "candidates": sorted(ids)}
        vid = self.vendor_id(text) or self.leading_vendor(text)
        if not ids and vid and not self.vendor_id(text):  # "Palo Alto PAN-OS": the vendor in another spelling
            words = text.split()
            rest = next((" ".join(words[n:]) for n in range(len(words) - 1, 0, -1) if self.vendor_id(" ".join(words[:n])) == vid), "")
            ids = {self.product_id(self.vendors[vid]["name"], rest)} - {None} if rest else ids
        if not ids:
            return {**out, "vendor_id": vid}
        key = next(iter(ids))
        return {**out, "product_id": key, "edition": next(iter(editions)) if len(editions) == 1 else None, "vendor_id": self._vendor_of(key)}

    def standard(self, vendor, product) -> dict:
        """{vendor_cpe, cpe, purl} of a record's two strings, as the naming table has them, else null and empty."""
        edition = self.edition(vendor, product)
        if not edition and (key := self.product_id(vendor, product)):  # the one edition of that product, never one of several
            of = [k for k, r in self.table.items() if r.get("registry") == key]
            edition = of[0] if len(of) == 1 else None
        row = self.table.get(edition or "") or {}
        return {"vendor_cpe": (self.vendors.get(self.vendor_id(vendor) or row.get("vendor") or "") or {}).get("cpe"),
                "cpe": list(row.get("cpe") or []), "purl": list(row.get("purl") or [])}

    def _vendor_of(self, product_id: str) -> str | None:
        row = next((r for r in self.table.values() if r.get("registry") == product_id and r.get("vendor")), None)
        return row["vendor"] if row else self.leading_vendor((self.registry.get(product_id) or {}).get("name") or "")


def problems(table: dict[str, dict], vendors: list[dict], registry: dict, instance: bool = False) -> list[str]:
    """An `instance` builds a registry of its own, so there a product nobody wrote about yet is no mistake."""
    out, seen, spelled = [], set(), {}
    for v in vendors:
        key = str(v.get("key"))
        if not re.fullmatch(r"vendor:[a-z0-9][a-z0-9-]*", key) or not v.get("name") or set(v) - {"key", "name", "aliases", "cpe"}:
            out.append(f"product-names.yaml: vendor {key}: needs `key: \"vendor:<slug>\"` and `name`, and may have `aliases` and `cpe`")
            continue
        if key in seen:
            out.append(f"product-names.yaml: vendor {key} stands twice")
        seen.add(key)
        if v.get("cpe") is not None and not CPE_VENDOR.fullmatch(str(v["cpe"])):
            out.append(f"product-names.yaml: vendor {key}: cpe {v['cpe']!r} is no vendor part of a CPE name")
        for n in (v["name"], *(v.get("aliases") or [])):
            if spelled.setdefault(vendor_words(n), key) != key:
                out.append(f"product-names.yaml: {n!r} names {key} and {spelled[vendor_words(n)]}")
    for key, r in table.items():
        out += [f"product-names.yaml: {key}: {c!r} is no CPE 2.3 name without a version (cpe:2.3:a:vendor:product)" for c in r.get("cpe") or [] if not CPE.fullmatch(c)]
        out += [f"product-names.yaml: {key}: {u!r} is no package URL without a version (pkg:maven/group/name)" for u in r.get("purl") or [] if not PURL.fullmatch(u)]
        rec = registry.get(r.get("registry"))
        if not (instance and rec is None) and (not isinstance(rec, dict) or rec.get("type") != "product" or rec.get("merged_into")):
            out.append(f"product-names.yaml: {key}: registry {r.get('registry')!r} is no live product of entities/registry.yaml")
        if r.get("vendor") not in seen:
            out.append(f"product-names.yaml: {key}: vendor {r.get('vendor')!r} is no key of `vendors`")
    return out


def say(names: Names, text: str) -> str:
    r = names.resolve(text)
    label = lambda k: f"{k} ({(names.registry.get(k) or names.vendors.get(k) or {}).get('name', '')})"  # noqa: E731
    if r["candidates"]:
        return f"{text}: ambiguous, could be " + ", ".join(map(label, r["candidates"])) + ". Write the vendor in front, or the version"
    lines = [f"product  {label(r['product_id'])}" if r["product_id"] else "product  no id: neither the registry nor the naming table knows it"]
    lines += [f"edition  {r['edition']} (the `product` key of the profile)"] if r["edition"] else []
    # One edition is meant, or the product has only one. Several editions have several CPE names.
    rows = [names.table[r["edition"]]] if r["edition"] else [x for x in names.table.values() if r["product_id"] and x.get("registry") == r["product_id"]]
    for word in ("cpe", "purl"):
        said = list(dict.fromkeys(x for row in rows for x in row.get(word) or []))
        lines += [f"{word:<8} {', '.join(said)}"] if said else []
    part = (names.vendors.get(r["vendor_id"]) or {}).get("cpe")
    return "\n".join([text, *("  " + x for x in lines), "  vendor   " + (label(r["vendor_id"]) if r["vendor_id"] else "no id") + (f", CPE vendor {part}" if part else "")])

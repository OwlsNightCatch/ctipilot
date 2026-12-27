#!/usr/bin/env python3
"""The list of well-known products: named groups, and which of them a product is in.

    Known.groups(vendor, product)   every group of the product
    Known.match(vendor, product)    the first group that is not `vendor-run`, for the page and for grouping findings
    Known.pick(affected)            the product that names the row of a record with several

The list (config/well-known-products.yaml) says which products are in wide use anywhere. It is not what an organization
runs, so nothing that decides about the organization may read it. It says nothing about what happens with a flaw: that
stands in config/vulnerability-rules.yaml, which tools/vuln_rules.py reads and asks. Pure functions, no network, no clock.
Guide: docs/vulnerability-layer.md.
"""
from __future__ import annotations

import functools
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts as cp  # noqa: E402
import vuln_names as vn  # noqa: E402
import vuln_rules as vr  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
LIST, NAMES = ROOT / "config" / "well-known-products.yaml", ROOT / "config" / "product-names.yaml"
VENDOR_RUN = "vendor-run"  # the one group with a meaning of its own: nobody but the vendor can patch it, so `known-product` is false
KEYS = {"key", "name", "products"}


# --- the list ----------------------------------------------------------------

def words(text) -> str:
    """"PAN-OS" and "pan_os" are "pan os"."""
    return " ".join(re.sub(r"[\W_]+", " ", str(text or "").lower()).split())


def vendors() -> list[dict]:
    return cp.parse_yaml_subset(NAMES.read_text(encoding="utf-8"), source=NAMES.name).get("vendors") or []


class Known:
    """The list, ready to be asked. `all` are the groups as the file holds them, `families` those without `vendor-run`."""

    VENDOR_RUN = VENDOR_RUN

    def __init__(self, groups: list[dict], names: vn.Names):
        self.all, self.names = groups, names
        self.keys = [g["key"] for g in groups]
        self.families = [g for g in groups if g["key"] != VENDOR_RUN]
        self.vendor_run = [line for g in groups if g["key"] == VENDOR_RUN for line in g["products"]]
        found: dict[str, dict[str, tuple[str, list]]] = {}  # vendor -> {words of a term: (term as written, its groups)}
        for g in groups:
            for line in g["products"]:
                vendor, products = split(line)
                for p in products:
                    found.setdefault(self._id(vendor), {}).setdefault("*" if p == "*" else words(p), (p, []))[1].append(g["key"])
        self._terms = {v: sorted(((w, p, tuple(of)) for w, (p, of) in terms.items()), key=lambda t: -len(t[0])) for v, terms in found.items()}  # the longest first
        self._seen: dict[tuple, tuple | None] = {}
        listed = {split(line)[0] for g in self.families for line in g["products"]}
        self._leads = {words(s): self._id(v) for v in sorted(listed) for s in names.spellings(v)}

    def _id(self, name) -> str:
        return self.names.vendor_id(name) or vn.vendor_words(name)

    def vendor(self, vendor, product="") -> str:
        """One name for a vendor in every spelling, to group by. For a record without a vendor the one its product's name starts with, or ""."""
        if vn.vendor_words(vendor) not in vn.NOBODY:
            return self._id(vendor)
        name = words(product) + " "
        return next((v for s, v in self._leads.items() if name.startswith(s + " ")), "")

    def _find(self, vendor, product) -> tuple | None:
        """(words, term as written, groups) of the longest term the product's name starts with, word by word, or None."""
        key = (str(vendor or ""), str(product or ""))
        if key not in self._seen:
            self._seen[key] = self._read(*key)
        return self._seen[key]

    def _read(self, vendor: str, product: str) -> tuple | None:
        name, whose = words(product), self.vendor(vendor, product)
        terms = self._terms.get(whose)
        if not terms or name in vn.NOBODY:
            return None
        said = [name[len(s) + 1:] for s, v in self._leads.items() if v == whose and name.startswith(s + " ")]
        if not said or vn.vendor_words(vendor) not in vn.NOBODY:  # "NetScaler" is a spelling of Citrix and the name of its product. "n/a | WordPress Gallery Plugin" is not WordPress
            said.append(name)
        return next((t for t in terms if t[1] == "*" or any(f"{s} ".startswith(t[0] + " ") for s in said)), None)

    def groups(self, vendor, product) -> tuple[str, ...]:
        """Every group of the product, in the order of the file."""
        hit = self._find(vendor, product)
        return hit[2] if hit else ()

    def match(self, vendor, product) -> tuple[str, str] | None:
        """(first group, term), or None for a product that is on no list or that only its vendor runs. PostgreSQL and older VMware
        records write "n/a" as the vendor: then the product's name has to start with one."""
        hit = self._find(vendor, product)
        return (hit[2][0], hit[1]) if hit and VENDOR_RUN not in hit[2] else None

    def pick(self, affected: list[tuple]) -> tuple | None:
        """The (vendor, product) of a record that its row has to name. The order of the groups in the file decides: the product
        whose last group stands highest, then the first of the record. One Office flaw names Microsoft 365 Apps, which also
        stands under `self-updating` near the end, before SharePoint Server. The row names the server. None when none is listed."""
        listed = [(max(map(self.keys.index, groups)), a) for a in affected if (groups := self.groups(*a))]
        return min(listed, key=lambda x: x[0])[1] if listed else None


def split(line) -> tuple[str, list[str]]:
    """"Apple | macos, ios" -> the vendor and the products. ("", []) for another form."""
    vendor, _, products = str(line).partition(" | ")
    named = [p.strip() for p in products.split(",")]
    if not vn.vendor_words(vendor) or " | " in products or not all(p == "*" or words(p) for p in named):
        return "", []
    return vendor, named


def problems(doc: dict, names: vn.Names) -> list[str]:
    """What is wrong with the list, one line each."""
    groups, out, keys, terms = doc.get("groups"), [], set(), {}
    if doc.get("schema") not in (1, "1"):
        out.append("`schema` is not 1")
    if not isinstance(groups, list) or not groups:
        return out + ["`groups` is empty"]
    for i, g in enumerate(groups):
        if not isinstance(g, dict):
            out.append(f"group {i + 1} is no mapping")
            continue
        at = f"group {g.get('key') or i + 1}"
        if set(g) != KEYS:
            out.append(f"{at}: needs exactly the keys {', '.join(sorted(KEYS))}, has {', '.join(sorted(map(str, g)))}")
        if not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", str(g.get("key") or "")):
            out.append(f"{at}: `key` is no slug")
        if g.get("key") in keys:
            out.append(f"{at} stands twice")
        keys.add(g.get("key"))
        if not isinstance(g.get("products"), list) or not g["products"]:
            out.append(f"{at}: no list of products")
            continue
        for line in g["products"]:
            vendor, products = split(line)
            if not vendor:
                out.append(f'{at}: {line!r} is not "<vendor> | <product>, <product>"')
            for p in products:
                term = (names.vendor_id(vendor) or vn.vendor_words(vendor), "*" if p == "*" else words(p))
                had = terms.setdefault(term, [])
                if at in had or had and f"group {VENDOR_RUN}" in (at, *had):
                    out.append(f"{at}: {vendor} {p!r} stands in {had[0]} already")
                had.append(at)
    return out


def load_list(path: Path = LIST) -> Known:
    """The list, or a ValueError that names everything wrong with it. A damaged list is never an empty one."""
    names = vn.Names({}, vendors(), {})
    try:
        doc = cp.parse_yaml_subset(Path(path).read_text(encoding="utf-8"), source=Path(path).name)
    except cp.ProfileError as exc:
        raise ValueError(str(exc)) from None
    if wrong := problems(doc, names):
        raise ValueError(f"{Path(path).name}: " + "; ".join(wrong))
    return Known(doc["groups"], names)


@functools.cache
def shipped() -> Known:
    return load_list()


# --- the rules that go with the list -------------------------------------------

@functools.cache
def shipped_rules() -> vr.Rules:
    """config/vulnerability-rules.yaml, with every group it names checked against the list. A ValueError when it cannot be read."""
    return vr.load_rules(vr.RULES, shipped().keys)

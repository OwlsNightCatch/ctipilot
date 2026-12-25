"""The organization threat map: what the entry store says presses on this
constituency, derived on demand (docs/pipeline.md § Threat map).

Pure functions, stdlib only, no wall clock and no network, so the site build,
the planner and `tools/threat_map.py` compute the same map from the same store.

Four rankings: `actor` (actors, campaigns, malware and tools), `technique`,
`vector` (techniques of ATT&CK's initial-access tactic, plus user execution)
and `product_class` (`site/product_classes.yaml`). An entry votes once, at its
latest dated fact. The weight is its priority, halved every half-life, and
shared by the keys the entry names in that ranking, so one busy story cannot
take a list. `here` counts the entries of the home region, `here_sector` those
of the home region and the organization's sector. They are shown, never
multiplied in.

The map raises, it never excludes. No function here removes, hides or lowers
an item, and nothing may use a rank or an absence to do so.
"""
from __future__ import annotations

import math
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import content_model as cm

SCHEMA = 1
CLASSES_PATH = Path(__file__).resolve().parent / "product_classes.yaml"
PROFILE_PATH = cm.ROOT / "config" / "org-profile.yaml"

KINDS = ("actor", "technique", "vector", "product_class")
ACTOR_TYPES = ("actor", "campaign", "malware", "tool")
SKIP_KINDS = ("policy", "annual-report")
PRIORITY_WEIGHT = {"critical": 4, "high": 3, "notable": 2, "routine": 1}
HALF_LIFE_DAYS = {"actor": 60, "technique": 90, "vector": 90, "product_class": 45}
MAX_AGE_DAYS = 365
MIN_ENTRIES = {"actor": 2}   # one report is a new name, not a ranking
TREND_DAYS = 28
TREND_MOVE = 3
NEW_DAYS = 14
PATTERN_DAYS = 90
EVIDENCE = 5
EXPORT = {"actor": 25, "technique": 40, "vector": 12, "product_class": 25}
TOP = {"actor": 15, "technique": 20, "vector": 4, "product_class": 8}  # "on the map" for the review
MAX_PINS = 5
MAX_PIN_DAYS = 90

NAMED_FACTOR, CLASS_FACTOR = 2.0, 1.5


# ── configuration ───────────────────────────────────────────────────────────

def load_classes(path: Path = CLASSES_PATH) -> dict:
    """{class id: {"name", "match"}} from site/product_classes.yaml."""
    doc = cm.parse_yaml_subset(path.read_text(encoding="utf-8"))
    return dict((doc or {}).get("classes") or {})


def org_lens(path: Path = PROFILE_PATH) -> dict:
    """The home region and sectors the `here` counts use, from the profile."""
    org = (cm.parse_yaml_subset(path.read_text(encoding="utf-8")) or {}).get("organization") or {}
    return {"home_region": str(org.get("home_region") or ""),
            "sectors": [s for s in [org.get("sector")] + list(org.get("additional_sectors") or []) if s]}


def published_surface(surface: dict | None) -> dict:
    """The attack surface a published page may use: all of it when the
    organization set `publish: true`, otherwise nothing. Ranks computed with a
    withheld surface would give it away, so the site builds its map from this."""
    return surface if isinstance(surface, dict) and surface.get("publish") is True else {}


# ── product classes ─────────────────────────────────────────────────────────

_COMPILED: dict = {}


def _terms(classes: dict) -> list:
    """(term length, class, regex), longest first, file order on a tie."""
    sig = tuple((cid, tuple((rec or {}).get("match") or [])) for cid, rec in classes.items())
    if sig not in _COMPILED:
        rows = []
        for cid, terms in sig:
            for term in terms:
                lit = str(term).strip("*")
                rows.append((len(lit), cid, re.compile(
                    ("" if str(term).startswith("*") else r"(?:^|-)") + re.escape(lit)
                    + ("" if str(term).endswith("*") else r"(?:$|-)"))))
        rows.sort(key=lambda r: -r[0])
        _COMPILED.clear()
        _COMPILED[sig] = rows
    return _COMPILED[sig]


def product_class(product: str, classes: dict) -> str | None:
    """The class of a product key or product name, or None."""
    rows, slug = _terms(classes), cm.slugify(str(product or "").split("product:", 1)[-1])
    return next((cid for _, cid, rx in rows if rx.search(slug)), None) if slug else None


# ── the organization's own surface ──────────────────────────────────────────

def _has_words(needle: str, slug: str) -> bool:
    return bool(needle) and f"-{needle}-" in f"-{slug}-"


def _class_list(value) -> list:
    return [c.strip() for c in value.split(",")] if isinstance(value, str) else [str(c) for c in value or []]


def surface_index(surface: dict | None) -> dict:
    """The configured surface as lookups: `names` [(slug, label)] of named
    components and suppliers, `classes` {class id: (factor, label)}."""
    surface = surface if isinstance(surface, dict) else {}
    names, classes = [], {}

    def add_class(cid, factor, label):
        if cid and factor > classes.get(cid, (0, ""))[0]:
            classes[cid] = (factor, label)

    for c in surface.get("components") or []:
        name, cid = str(c.get("name") or ""), str(c.get("class") or "")
        if name:
            names.append((cm.slugify(name), name))
        add_class(cid, NAMED_FACTOR if c.get("exposure") == "internet-facing" else CLASS_FACTOR, name or cid)
    for s in surface.get("suppliers") or []:
        if s.get("name"):
            names.append((cm.slugify(str(s["name"])), str(s["name"])))
    for s in surface.get("services") or []:
        for cid in _class_list(s.get("depends_on")):
            add_class(cid, CLASS_FACTOR, str(s.get("name") or cid))
    return {"names": names, "classes": classes,
            "count": sum(len(surface.get(k) or []) for k in ("components", "suppliers", "services"))}


def surface_factor(index: dict, slug: str, cid: str | None) -> tuple:
    """(factor from 1 to 2, the label that matched or None). Never below 1."""
    for name, label in index["names"]:
        if _has_words(name, slug):
            return NAMED_FACTOR, label
    return index["classes"].get(cid) or (1.0, None)


# ── the map ─────────────────────────────────────────────────────────────────

def facts(entry: dict) -> list:
    """The dates on which the entry gained a fact: its discovery and each
    reader-facing `update`. A correction or an internal record renews nothing."""
    out = [cm.parse_ts(entry.get("discovered_at"))]
    out += [cm.parse_ts(u.get("at")) for u in entry.get("updates") or []
            if u.get("type") == "update" and not u.get("internal")]
    return sorted(t for t in out if t)


def as_of_default(entries: list) -> datetime:
    """The latest dated fact in the store: the same store gives the same map."""
    return max((facts(e)[-1] for e in entries if facts(e)), default=datetime(1970, 1, 1, tzinfo=timezone.utc))


def keys_of(entry: dict, registry: dict, alias_index: dict, classes: dict, techniques: dict,
            class_of: dict | None = None) -> dict:
    """{kind: sorted keys} the entry votes for, plus its product keys with
    their class. `class_of` remembers classes across the entries of a build."""
    class_of = {} if class_of is None else class_of
    actors = {cm.resolve_entity_key(registry, k) for k in entry.get("entities") or []}
    tech = {cm.resolve_technique_id(techniques, t) for t in entry.get("techniques") or []}
    vec = {t.split(".")[0] for t in tech
           if "initial-access" in ((techniques.get(t) or {}).get("tactics") or []) or t.split(".")[0] == "T1204"}
    products = cm.entry_product_keys(entry, alias_index)
    for p in products:
        if p not in class_of:
            class_of[p] = product_class(p, classes)
    by_product = {p: class_of[p] for p in products}
    return {"actor": sorted(k for k in actors if k.split(":", 1)[0] in ACTOR_TYPES),
            "entities": sorted(actors),
            "technique": sorted(tech), "vector": sorted(vec),
            "product_class": sorted({c for c in by_product.values() if c}), "products": by_product}


def _day(t: datetime) -> str:
    return t.strftime("%Y-%m-%d")


def _stamp(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _score(votes: list, as_of: datetime, surface: dict) -> dict:
    """{kind: {key: row}} with every key ranked. Rows keep their evidence as
    (weight, entry id), the heaviest first."""
    table: dict = {k: {} for k in KINDS}
    for v in votes:
        seen = [t for t in v["facts"] if t <= as_of]
        if not seen:
            continue
        age = (as_of - seen[-1]).total_seconds() / 86400
        if age > MAX_AGE_DAYS:
            continue
        hits = {p: surface_factor(surface, p.split(":", 1)[-1], c) for p, c in v["keys"]["products"].items()}
        named = [surface_factor({"names": surface["names"], "classes": {}}, k.split(":", 1)[-1], None)
                 for k in v["keys"]["entities"]]
        best = max([1.0] + [f for f, _ in list(hits.values()) + named])
        labels = sorted({lab for f, lab in list(hits.values()) + named if lab})
        for kind in KINDS:
            keys = v["keys"][kind]
            for key in keys:
                factor, matched = best, labels
                if kind == "product_class":
                    mine = [hits[p] for p, c in v["keys"]["products"].items() if c == key]
                    factor = max([1.0] + [f for f, _ in mine])
                    matched = sorted({lab for _, lab in mine if lab})
                w = (v["priority"] * factor * 0.5 ** (age / HALF_LIFE_DAYS[kind]) / math.sqrt(len(keys)))
                r = table[kind].setdefault(key, {"weight": 0.0, "entries": 0, "here": 0, "here_sector": 0,
                                                 "first": seen[0], "last": seen[-1], "votes": [],
                                                 "surface": set(), "vectors": {}, "no_vector": 0})
                r["weight"] += w
                r["entries"] += 1
                r["here"] += v["here"]
                r["here_sector"] += v["here_sector"]
                r["first"], r["last"] = min(r["first"], seen[0]), max(r["last"], seen[-1])
                r["votes"].append((round(w, 9), v["id"]))
                r["surface"].update(matched)
                r["no_vector"] += not v["keys"]["vector"]
                for x in v["keys"]["vector"]:
                    r["vectors"][x] = r["vectors"].get(x, 0) + 1
    for rows in table.values():
        for r in rows.values():
            r["weight"] = round(r["weight"], 9)
            r["votes"].sort(key=lambda t: (-t[0], t[1]))
    return table


def _order(rows: dict, kind: str) -> list:
    least = MIN_ENTRIES.get(kind, 1)
    return sorted((k for k, r in rows.items() if r["entries"] >= least), key=lambda k: (-rows[k]["weight"], k))


def key_name(kind: str, key: str, registry: dict, classes: dict, techniques: dict) -> str:
    if kind == "actor":
        return " ".join(str((registry.get(key) or {}).get("name") or key).split())
    if kind == "product_class":
        return str((classes.get(key) or {}).get("name") or key)
    rec = techniques.get(key) or {}
    parent = techniques.get(rec.get("parent") or "") or {}
    return (f"{parent['name']}: " if parent.get("name") else "") + str(rec.get("name") or key)


def build(entries: list, registry: dict, *, as_of: datetime | None = None, classes: dict | None = None,
          techniques: dict | None = None, surface: dict | None = None, lens: dict | None = None,
          pins: list | None = None) -> dict:
    """The whole map as of a moment (default: the store's latest dated fact).

    `rows[<kind>]` ranks every key. `new_names` lists the actors, campaigns,
    malware and tools with one entry so far. `watch` is the flat list
    `watch_names` chooses from. `export()` cuts the document to its published
    size."""
    as_of = (as_of or as_of_default(entries)).astimezone(timezone.utc)
    classes = load_classes() if classes is None else classes
    techniques = (cm.load_attack_dataset() or {}).get("techniques") or {} if techniques is None else techniques
    lens = org_lens() if lens is None else lens
    index = surface_index(surface)
    aliases = cm.product_alias_index(registry)
    home, sectors = lens.get("home_region") or "", set(lens.get("sectors") or [])
    votes, class_of = [], {}
    for e in sorted(entries, key=lambda e: e["id"]):
        if e.get("kind") in SKIP_KINDS or not facts(e) or facts(e)[0] > as_of:
            continue
        here = bool(home) and home in (e.get("regions") or [])
        votes.append({"id": e["id"], "facts": facts(e), "priority": PRIORITY_WEIGHT.get(e.get("priority"), 1),
                      "here": here, "here_sector": here and bool(sectors & set(e.get("sectors") or [])),
                      "kind": e.get("kind"), "tags": e.get("tags") or [],
                      "keys": keys_of(e, registry, aliases, classes, techniques, class_of)})
    now = _score(votes, as_of, index)
    then = _score(votes, as_of - timedelta(days=TREND_DAYS), index)
    name = lambda kind, key: key_name(kind, key, registry, classes, techniques)  # noqa: E731
    rows: dict = {}
    for kind in KINDS:
        order, before = _order(now[kind], kind), _order(then[kind], kind)
        old = {k: i for i, k in enumerate(before, 1)}
        top = now[kind][order[0]]["weight"] if order else 1.0
        rows[kind] = []
        for rank, key in enumerate(order, 1):
            r = now[kind][key]
            was = old.get(key)
            row = {"key": key, "name": name(kind, key), "rank": rank, "weight": round(r["weight"] / top, 3),
                   "entries": r["entries"], "here": r["here"], "here_sector": r["here_sector"],
                   "first_seen": _day(r["first"]), "last_seen": _day(r["last"]),
                   "trend": "new" if was is None else "rising" if was - rank >= TREND_MOVE
                   else "falling" if rank - was >= TREND_MOVE else "steady",
                   "rank_before": was}
            if kind != "vector":
                row["vectors"] = sorted(r["vectors"], key=lambda k: (-r["vectors"][k], k))[:3]
                row["no_vector"] = r["no_vector"]
            row["surface"] = sorted(r["surface"])[:3]
            row["evidence"] = [i for _, i in r["votes"][:EVIDENCE]]
            rows[kind].append(row)
    ranked = {r["key"]: r for r in rows["actor"]}
    watch = []
    for key in sorted(now["actor"], key=lambda k: (-now["actor"][k]["weight"], k)):
        r = now["actor"][key]
        watch.append({"key": key, "name": name("actor", key), "type": key.split(":", 1)[0],
                      "entries": r["entries"], "here": r["here"], "first_seen": _day(r["first"]),
                      "last_seen": _day(r["last"]), "new": as_of - r["first"] <= timedelta(days=NEW_DAYS),
                      "rising": (ranked.get(key) or {}).get("trend") in ("new", "rising")
                      and as_of - r["last"] <= timedelta(days=NEW_DAYS), "lead": r["votes"][0][1]})
    return {
        "schema": SCHEMA, "as_of": _stamp(as_of),
        "entries": len([v for v in votes if (as_of - max(t for t in v["facts"] if t <= as_of)).days <= MAX_AGE_DAYS]),
        "home_region": home, "sectors": sorted(sectors),
        "surface": {"configured": index["count"] > 0, "items": index["count"],
                    "reviewed": str((surface or {}).get("reviewed") or "") if index["count"] else ""},
        "rows": rows,
        "new_names": [w for w in watch if w["entries"] == 1 and w["new"]],
        "watch": watch,
        "patterns": _patterns(votes, as_of),
        "pins": [{**p, "name": name(p["kind"], p["key"])} for p in active_pins(pins or [], _day(as_of))],
    }


def _patterns(votes: list, as_of: datetime) -> dict:
    """What the home region's and sector's incidents of the last 90 days have
    in common. An incident that states no access vector is counted as such."""
    since = as_of - timedelta(days=PATTERN_DAYS)
    mine = [v for v in votes if v["kind"] == "incident" and v["here_sector"] and since < v["facts"][0] <= as_of]
    pick = lambda test: [v["id"] for v in mine if test(v)]  # noqa: E731
    ids = {"incidents": pick(lambda v: True), "supplier": pick(lambda v: "supply-chain" in v["tags"]),
           "extortion": pick(lambda v: "ransomware" in v["tags"] or {"T1486", "T1657"} & set(v["keys"]["technique"])),
           "no_vector": pick(lambda v: not v["keys"]["vector"])}
    return {"window_days": PATTERN_DAYS, **{k: len(v) for k, v in ids.items()}, "evidence": ids}


def export(doc: dict, limits: dict = EXPORT) -> dict:
    """The document a page or a SOC tool reads: the top rows of each ranking.
    The full lists stay a rebuild away."""
    out = {k: v for k, v in doc.items() if k not in ("watch", "rows", "new_names")}
    out["rows"] = {k: rows[: limits[k]] for k, rows in doc["rows"].items()}
    out["ranked"] = {k: len(rows) for k, rows in doc["rows"].items()}
    out["new_names"] = [{k: w[k] for k in ("key", "name", "here", "first_seen")} | {"evidence": [w["lead"]]}
                        for w in _one_per_entry(doc["new_names"])[:10]]
    return out


def _one_per_entry(names: list) -> list:
    out, used = [], set()
    for w in names:
        if w["lead"] not in used:
            used.add(w["lead"])
            out.append(w)
    return out


# ── the pins and the snapshot (written by the weekly audit alone) ───────────

def active_pins(pins: list, day: str) -> list:
    """Pins set by `day` and not yet expired on it, in a fixed order."""
    return sorted((p for p in pins if str(p.get("since") or "") <= day <= str(p.get("until") or "")),
                  key=lambda p: (p["kind"], p["key"]))[:MAX_PINS]


def snapshot_row(doc: dict, run_id: str) -> dict:
    """What an audit freezes: the ranked keys and nothing that can be rebuilt."""
    return {"run_id": run_id, "as_of": doc["as_of"], "entries": doc["entries"],
            "top": {k: [r["key"] for r in rows[: EXPORT[k]]] for k, rows in doc["rows"].items()}}


# ── readers ─────────────────────────────────────────────────────────────────

def _short(name: str) -> str:
    """The first part of a class label or a parent technique's name."""
    return name.split(":")[0]


def digest(doc: dict) -> str:
    """The compact text a fire reads, about 250 tokens."""
    home = str(doc["home_region"] or "the home region").replace("-", " ").title()
    count = lambda r: f"{_short(r['name'])}" + (f" ({r['here']})" if r["here"] else "")  # noqa: E731
    line = lambda kind, n: ", ".join(count(r) for r in doc["rows"][kind][:n]) or "nothing yet"  # noqa: E731
    p = doc["patterns"]
    head = [r for r in doc["rows"]["actor"][:8]]
    shown = {r["key"] for r in head}
    fresh = [w["name"] for w in _one_per_entry([w for w in doc["watch"] if w["key"] not in shown
                                                and (w["new"] or w["rising"])])[:5]]
    out = [f"**Threat map** as of {doc['as_of'][:10]}, from {doc['entries']} entries (in brackets: how many hit "
           f"{home}). It raises a match and never excludes: absence is no reason to drop, shorten or lower an item.",
           f"- Access: {line('vector', 5)}",
           f"- Actors and tools: {line('actor', 8)}",
           f"- New or rising: {', '.join(fresh) or 'none'}",
           f"- Technology: {line('product_class', 7)}",
           f"- {home}, public incidents in {p['window_days']} days: {p['incidents']} in our sector, "
           f"{p['supplier']} through a supplier, {p['no_vector']} state no access vector."]
    if doc["pins"]:
        out.append("- Pinned by the audit: " + ", ".join(f"{x['name']} (until {x['until']})" for x in doc["pins"]))
    out.append("- Built from the constituency alone: no attack surface is configured." if not doc["surface"]["configured"]
               else f"- Raised by the organization's own attack surface ({doc['surface']['items']} items"
               + (f", reviewed {doc['surface']['reviewed']}" if doc["surface"]["reviewed"] else "") + ").")
    return "\n".join(out) + "\n"


def searchable(name: str) -> bool:
    """A headline can carry it: two words at most, no punctuation of a title."""
    return bool(name) and len(name.split()) <= 2 and len(name) <= 24 and not re.search(r"[()\[\]:,]", name)


def watch_names(doc: dict, searched: dict | None = None, *, top: int = 5, fresh: int = 3, rotating: int = 2) -> list:
    """The names the headline watch searches: `top` from the map (the audit's
    pinned names first), `fresh` new or rising ones (the heaviest new names,
    and one by rotation) and `rotating` actors with a home-region entry. A
    rotation takes the longest unsearched name. One name per entry, so one story never takes several slots. `searched` maps a
    lower-case name to the last day a fire searched it. A short list is topped
    up from the map."""
    searched = searched or {}
    pinned = {p["key"] for p in doc["pins"] if p["kind"] == "actor"}
    pool = [w for w in doc["watch"] if searchable(w["name"])]
    out: list = []
    used: set = set()

    def take(rows, n, why):
        for w in rows:
            if n <= 0:
                return
            if w["lead"] in used or w["name"].lower() in {o["name"].lower() for o in out}:
                continue
            used.add(w["lead"])
            out.append({"name": w["name"], "key": w["key"], "why": why, "entry": w["lead"],
                        "searched": searched.get(w["name"].lower())})
            n -= 1

    waiting = lambda rows: sorted(rows, key=lambda w: searched.get(w["name"].lower()) or "")  # noqa: E731
    ranked = [w for w in pool if w["entries"] >= MIN_ENTRIES["actor"]]
    take([w for w in pool if w["key"] in pinned] + ranked, top, "map")
    # a fresh story breaks news for days, so the heaviest new names stay on
    # while the last slot goes round the others
    take([w for w in pool if w["new"]], fresh - 1, "new or rising")
    take(waiting(w for w in pool if w["new"] or w["rising"]), top + fresh - len(out), "new or rising")
    take(waiting(w for w in pool if w["here"] and w["type"] == "actor"), rotating, "home, rotating")
    take(ranked, top + fresh + rotating - len(out), "map")
    return out

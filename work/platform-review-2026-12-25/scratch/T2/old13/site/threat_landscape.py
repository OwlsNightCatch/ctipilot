"""The landscape of the organization's threat model: what the entry store says
presses on this constituency, derived on demand (docs/pipeline.md § Threat model).

Pure functions, stdlib only, no wall clock and no network, so the site build,
the planner and `tools/threat_model.py` compute the same landscape from the
same store. The records an operator or an agent writes (requirements, events,
scenarios) live in `tools/threat_records.py`.

Three rankings that generalize lead: `exposure` (an access vector against a
product class), `sector_technique` (a technique in entries of the
organization's own sectors) and `incident` (what home-region incidents have in
common). Four rankings of single keys stand behind them: `vector`,
`product_class`, `technique` and `actor` (actors, campaigns, malware, tools).

An entry votes once per ranking, at its latest dated fact. The vote is its
priority, raised by the organization's region, sector and attack surface,
halved every half-life, and shared by the keys the entry names there, so one
busy story cannot take a list and a row without new evidence fades by elapsed
time. Every row carries its entry ids and a confidence.

The model raises, it never excludes. No function here removes, hides or lowers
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

KINDS = ("actor", "technique", "vector", "product_class")   # single keys: what a pin may name
PATTERNS = ("exposure", "sector_technique", "incident")       # rows that generalize
ROW_KINDS = PATTERNS + KINDS
ACTOR_TYPES = ("actor", "campaign", "malware", "tool")
SKIP_KINDS = ("policy", "annual-report")
PRIORITY_WEIGHT = {"critical": 4, "high": 3, "notable": 2, "routine": 1}
HALF_LIFE_DAYS = {"actor": 60, "technique": 90, "vector": 90, "product_class": 45,
                  "exposure": 60, "sector_technique": 90, "incident": 90}
MAX_AGE_DAYS = 365
MIN_ENTRIES = {"actor": 2}   # one report is a new name, not a ranking
TREND_DAYS = 28
TREND_MOVE = 3
NEW_DAYS = 14
PATTERN_DAYS = 90
EVIDENCE = 5
EXPORT = {"actor": 25, "technique": 40, "vector": 12, "product_class": 25,
          "exposure": 25, "sector_technique": 20, "incident": 12}
TOP = {"actor": 15, "technique": 20, "vector": 4, "product_class": 8,      # the rows the review
       "exposure": 16, "sector_technique": 8, "incident": 5}               # holds the model to
# The exploit of a public-facing application is on most entries. Alone it says
# nothing about where to look, so it never counts as a match on its own.
COMMON_VECTOR = "T1190"
# The theme tags of an incident that say how it came about or what it was for.
# "data-breach" is on nearly every one and says neither.
INCIDENT_TAGS = {"ransomware": "Ransomware or extortion", "supply-chain": "Through a supplier",
                 "phishing": "Phishing before or after it", "ddos": "Denial of service",
                 "identity": "Accounts and identity", "cloud": "Cloud service", "ot-ics": "Operational technology",
                 "ai-abuse": "AI agents or AI tools", "insider-threat": "Insider", "hacktivism": "Hacktivism",
                 "wiper": "Destruction", "infostealer": "Infostealer", "espionage": "Espionage",
                 "mobile": "Mobile devices", "botnet": "Botnet"}
MAX_PINS = 5
MAX_PIN_DAYS = 90

NAMED_FACTOR, CLASS_FACTOR = 2.0, 1.5     # the attack surface: a named or exposed component, a class
HOME_FACTOR, SECTOR_FACTOR = 2.0, 1.5     # the constituency: the home region, the organization's sectors
# (entries, of them this many with a fact in the last so many days). Six
# four-week windows to 2026-12-25: of the exposure rows with high, medium and
# low confidence 91, 78 and 73 % were hit again within four weeks, of the actor
# rows 55, 32 and 16 %.
CONFIDENCE = (("high", 5, 2, 30), ("medium", 3, 1, 90))


# ── configuration ───────────────────────────────────────────────────────────

def load_classes(path: Path = CLASSES_PATH) -> dict:
    """{class id: {"name", "match"}} from site/product_classes.yaml."""
    doc = cm.parse_yaml_subset(path.read_text(encoding="utf-8"))
    return dict((doc or {}).get("classes") or {})


def org_lens(path: Path = PROFILE_PATH) -> dict:
    """The home region and sectors that weight a vote, from the profile."""
    org = (cm.parse_yaml_subset(path.read_text(encoding="utf-8")) or {}).get("organization") or {}
    return {"home_region": str(org.get("home_region") or ""),
            "sectors": [s for s in [org.get("sector")] + list(org.get("additional_sectors") or []) if s]}


def published_surface(surface: dict | None) -> dict:
    """The attack surface a published page may use: all of it when the
    organization set `publish: true`, otherwise nothing. Ranks computed with a
    withheld surface would give it away, so the site builds its model from this."""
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


# ── the landscape ─────────────────────────────────────────────────────────────────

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


def pattern_keys(entry: dict, keys: dict, home: str, sectors: set) -> dict:
    """The rows that generalize: an access vector at a product class, a
    technique in one of the organization's sectors, and what an incident in the
    home region was about."""
    mine = sorted(sectors & set(entry.get("sectors") or []))
    here = bool(home) and home in (entry.get("regions") or [])
    return {"exposure": [f"{v}@{c}" for v in keys["vector"] for c in keys["product_class"]],
            "sector_technique": [f"{t}@{s}" for t in keys["technique"] if t != COMMON_VECTOR for s in mine],
            "incident": sorted(set(entry.get("tags") or []) & set(INCIDENT_TAGS))
            if here and entry.get("kind") == "incident" else []}


def confidence(ages: list) -> str:
    """high, medium or low, from how many entries carry a row and how many of
    them gained a fact lately. `ages` in days."""
    return next((name for name, least, recent, days in CONFIDENCE
                 if len(ages) >= least and sum(a <= days for a in ages) >= recent), "low")


def _day(t: datetime) -> str:
    return t.strftime("%Y-%m-%d")


def _stamp(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _score(votes: list, as_of: datetime, surface: dict) -> dict:
    """{kind: {key: row}} with every key ranked. Rows keep their evidence as
    (weight, entry id), the heaviest first."""
    table: dict = {k: {} for k in ROW_KINDS}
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
        relevance = (HOME_FACTOR if v["here"] else 1.0) * (SECTOR_FACTOR if v["in_sector"] else 1.0)
        for kind in ROW_KINDS:
            keys = v["keys"][kind]
            for key in keys:
                factor, matched = best, labels
                if kind in ("product_class", "exposure"):
                    cid = key.split("@")[-1]
                    mine = [hits[p] for p, c in v["keys"]["products"].items() if c == cid]
                    factor = max([1.0] + [f for f, _ in mine])
                    matched = sorted({lab for _, lab in mine if lab})
                w = (v["priority"] * relevance * factor * 0.5 ** (age / HALF_LIFE_DAYS[kind]) / math.sqrt(len(keys)))
                r = table[kind].setdefault(key, {"weight": 0.0, "entries": 0, "here": 0, "here_sector": 0,
                                                 "first": seen[0], "last": seen[-1], "votes": [], "ages": [],
                                                 "surface": set(), "vectors": {}, "no_vector": 0})
                r["weight"] += w
                r["entries"] += 1
                r["here"] += v["here"]
                r["here_sector"] += v["here_sector"]
                r["first"], r["last"] = min(r["first"], seen[0]), max(r["last"], seen[-1])
                r["votes"].append((round(w, 9), v["id"]))
                r["ages"].append(age)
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
    if kind == "exposure":
        vector, _, cid = key.partition("@")
        return f"{key_name('product_class', cid, registry, classes, techniques)}: " \
               f"{key_name('vector', vector, registry, classes, techniques)}"
    if kind == "sector_technique":
        tid, _, sector = key.partition("@")
        return f"{key_name('technique', tid, registry, classes, techniques)} ({sector.replace('-', ' ')})"
    if kind == "incident":
        return INCIDENT_TAGS.get(key, key)
    if kind == "product_class":
        return str((classes.get(key) or {}).get("name") or key)
    rec = techniques.get(key) or {}
    parent = techniques.get(rec.get("parent") or "") or {}
    return (f"{parent['name']}: " if parent.get("name") else "") + str(rec.get("name") or key)


def build(entries: list, registry: dict, *, as_of: datetime | None = None, classes: dict | None = None,
          techniques: dict | None = None, surface: dict | None = None, lens: dict | None = None,
          pins: list | None = None) -> dict:
    """The whole landscape as of a moment (default: the store's latest dated fact).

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
        in_sector = bool(sectors & set(e.get("sectors") or []))
        keys = keys_of(e, registry, aliases, classes, techniques, class_of)
        votes.append({"id": e["id"], "facts": facts(e), "priority": PRIORITY_WEIGHT.get(e.get("priority"), 1),
                      "here": here, "in_sector": in_sector, "here_sector": here and in_sector,
                      "kind": e.get("kind"), "tags": e.get("tags") or [],
                      "keys": {**keys, **pattern_keys(e, keys, home, sectors)}})
    now = _score(votes, as_of, index)
    then = _score(votes, as_of - timedelta(days=TREND_DAYS), index)
    name = lambda kind, key: key_name(kind, key, registry, classes, techniques)  # noqa: E731
    rows: dict = {}
    for kind in ROW_KINDS:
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
                   "rank_before": was, "confidence": confidence(r["ages"])}
            if kind not in ("vector", "exposure"):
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


# ── the measure ─────────────────────────────────────────────────────────────

MEASURED = PATTERNS + ("actor",)


def tops(doc: dict) -> dict:
    """{ranking: the keys of its top rows}: what the landscape says on a day."""
    return {k: {r["key"] for r in rows[: TOP[k]]} for k, rows in doc["rows"].items()}


def is_target(entry: dict, home: str) -> bool:
    """What the model has to have carried: a critical or high entry, or an
    incident in the home region."""
    return entry.get("priority") in ("critical", "high") or (
        entry.get("kind") == "incident" and bool(home) and home in (entry.get("regions") or []))


def carried_by(keys: dict, top: dict, kinds: tuple = MEASURED) -> list:
    """The rankings whose top rows name what the entry (its `keys`) reports."""
    return [k for k in kinds if (set(keys.get(k) or []) - {COMMON_VECTOR}) & set(top.get(k) or ())]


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


def _exposures(doc: dict, common: int, others: int) -> str:
    """The top exposure rows folded by vector: `common` of the vector most
    entries share, then `others` of the rest, which it would crowd out."""
    vectors = {r["key"]: r["name"] for r in doc["rows"]["vector"]}
    groups: dict = {}
    rows = [r for r in doc["rows"]["exposure"] if r["confidence"] != "low"]
    first = [r for r in rows if r["key"].startswith(COMMON_VECTOR + "@")][:common]
    for r in first + [r for r in rows if not r["key"].startswith(COMMON_VECTOR + "@")][:others]:
        groups.setdefault(r["key"].split("@")[0], []).append(
            _short(r["name"]) + (f" ({r['here']})" if r["here"] else ""))
    return ". ".join(f"{vectors.get(v, v)} at {', '.join(names)}" for v, names in groups.items()) or "nothing yet"


def digest(doc: dict) -> str:
    """The landscape as a fire reads it, about 300 tokens."""
    home = str(doc["home_region"] or "the home region").replace("-", " ").title()
    n = lambda count: f" ({count})" if count else ""  # noqa: E731
    p = doc["patterns"]
    head = doc["rows"]["actor"][:5]
    shown = {r["key"] for r in head}
    fresh = [w["name"] for w in _one_per_entry([w for w in doc["watch"] if w["key"] not in shown
                                                and (w["new"] or w["rising"])])[:5]]
    techniques = ", ".join(r["name"].rsplit(" (", 1)[0] for r in doc["rows"]["sector_technique"][:6])
    about = ", ".join(f"{r['name'][0].lower() + r['name'][1:] if r['name'][:2] != 'AI' else r['name']}{n(r['here'])}"
                      for r in doc["rows"]["incident"][:5] if r["confidence"] != "low")
    out = [f"**Landscape** as of {doc['as_of'][:10]}, ranked from {doc['entries']} entries (in brackets: how many hit {home}).",
           f"- Exposures: {_exposures(doc, 7, 5)}",
           f"- Techniques in our sector: {techniques or 'nothing yet'}",
           f"- Incidents in {home}: {about or 'no pattern yet'}. In {p['window_days']} days {p['incidents']} in our "
           f"sector, {p['no_vector']} of them state no access vector.",
           f"- Names, weak evidence: {', '.join(r['name'] + n(r['here']) for r in head) or 'none'}. "
           f"New or rising: {', '.join(fresh) or 'none'}"]
    if doc["pins"]:
        out.append("- Pinned by the audit: " + ", ".join(f"{x['name']} (until {x['until']})" for x in doc["pins"]))
    out.append("- Weighted by home region and sector alone: no attack surface is configured." if not doc["surface"]["configured"]
               else f"- Weighted by home region, sector and the organization's own attack surface ({doc['surface']['items']} items"
               + (f", reviewed {doc['surface']['reviewed']}" if doc["surface"]["reviewed"] else "") + ").")
    return "\n".join(out) + "\n"


def searchable(name: str) -> bool:
    """A headline can carry it: two words at most, no punctuation of a title."""
    return bool(name) and len(name.split()) <= 2 and len(name) <= 24 and not re.search(r"[()\[\]:,]", name)


def watch_names(doc: dict, searched: dict | None = None, *, top: int = 5, fresh: int = 3, rotating: int = 2) -> list:
    """The names the headline watch searches: `top` from the ranking (the audit's
    pinned names first), `fresh` new or rising ones (the heaviest new names,
    and one by rotation) and `rotating` actors with a home-region entry. A
    rotation takes the longest unsearched name. One name per entry, so one story never takes several slots. `searched` maps a
    lower-case name to the last day a fire searched it. A short list is topped
    up from the ranking."""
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
    take([w for w in pool if w["key"] in pinned] + ranked, top, "ranked")
    # a fresh story breaks news for days, so the heaviest new names stay on
    # while the last slot goes round the others
    take([w for w in pool if w["new"]], fresh - 1, "new or rising")
    take(waiting(w for w in pool if w["new"] or w["rising"]), top + fresh - len(out), "new or rising")
    take(waiting(w for w in pool if w["here"] and w["type"] == "actor"), rotating, "home, rotating")
    take(ranked, top + fresh + rotating - len(out), "ranked")
    return out

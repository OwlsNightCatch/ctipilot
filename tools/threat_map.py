#!/usr/bin/env python3
"""The organization threat map: read it, and let the weekly audit review it.

    python3 tools/threat_map.py build [--as-of YYYY-MM-DD] [--json]
    python3 tools/threat_map.py digest [--run <run-id>]      # with --run also work/<run-id>/threat-map.md
    python3 tools/threat_map.py names [--run <run-id>]       # what the headline watch searches, and why
    python3 tools/threat_map.py review [--since YYYY-MM-DD]  # last snapshot against what then hit, watch yield
    python3 tools/threat_map.py pin <kind> <key> --reason "<why, with a URL or entry id>" \\
                                    --until YYYY-MM-DD --run-id <audit-run-id>
    python3 tools/threat_map.py unpin <kind> <key> --run-id <audit-run-id>
    python3 tools/threat_map.py snapshot --run-id <audit-run-id>

The map is derived from the entry store on every call (`site/threat_map_model.py`,
docs/pipeline.md § Threat map). The only file kept is `state/threat_map.json`,
the audits' dated snapshots and at most five expiring pins, and only an audit
writes it. The map raises an item and never excludes one.

`<kind>` is actor (any actor, campaign, malware or tool key), technique, vector
or product_class. Nothing here scans or contacts the organization. The
organization's side comes from `attack_surface` in config/org-profile.yaml.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "site"))
import content_model as cm  # noqa: E402
import threat_map_model as tm  # noqa: E402

STATE = ROOT / "state" / "threat_map.json"
WORK = ROOT / "work"
KEEP_SNAPSHOTS = 26          # half a year: anything older is a rebuild away
SEARCH_MEMORY_DAYS = 21
REVIEW_DAYS = 7
KEV_GAP_DAYS = 3             # vendor-product-days that make a class worth a line
_AUDIT_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{4}Z-audit$")
_CITED_RE = re.compile(r"https?://\S+|\b(\d{4}-\d{2}-\d{2}/[a-z0-9][a-z0-9-]+)")
# a pin's reason is prose about a threat, never an indicator
_IOC_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b|\b[0-9a-f]{32,}\b|\[\.\]|\bhxxps?\b", re.I)


# ── inputs ──────────────────────────────────────────────────────────────────

# site/build.py imports `attack_surface`, `load_state` and `period` for
# /threat-map/. Their names, arguments and return shapes are an interface.
def attack_surface() -> dict:
    """The profile's own surface, {} when it is absent or unreadable. The map
    then says it is built from the constituency alone."""
    try:
        import scope_rules
        return scope_rules.load_attack_surface() or {}
    except (Exception, SystemExit) as exc:  # noqa: BLE001 (a profile error never costs a fire its map)
        if not isinstance(exc, ImportError):
            print(f"threat_map: attack surface not read ({type(exc).__name__}: {exc})", file=sys.stderr)
        return {}


def load_state() -> dict:
    if not STATE.is_file():
        return {"schema": 1, "snapshots": [], "pins": []}
    return json.loads(STATE.read_text(encoding="utf-8"))


def dump_state(doc: dict) -> str:
    """One canonical text for one content: sorted keys, sorted records."""
    return json.dumps({"schema": 1,
                       "snapshots": sorted(doc["snapshots"], key=lambda s: (s["as_of"], s["run_id"])),
                       "pins": sorted(doc["pins"], key=lambda p: (p["kind"], p["key"]))},
                      indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def write_state(doc: dict) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(dump_state(doc), encoding="utf-8")


class Store:
    """The inputs of a build, read once per command."""

    def __init__(self):
        self.entries = cm.collect_entries()
        self.registry = cm.load_registry()
        self.classes = tm.load_classes()
        self.techniques = (cm.load_attack_dataset() or {}).get("techniques") or {}
        self.lens = tm.org_lens()
        self.surface = attack_surface()
        self.pins = load_state()["pins"]

    def build(self, as_of: datetime | None = None) -> dict:
        return tm.build(self.entries, self.registry, as_of=as_of, classes=self.classes, techniques=self.techniques,
                        surface=self.surface, lens=self.lens, pins=self.pins)


def current(as_of: datetime | None = None) -> dict:
    """The full map (what `plan_sweep.py` calls)."""
    return Store().build(as_of)


def moment(value: str | None) -> datetime | None:
    """A day means its last second, a full timestamp means itself."""
    if not value:
        return None
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        value += "T23:59:59Z"
    when = cm.parse_ts(value)
    if when is None:
        raise SystemExit(f"threat_map: {value!r} is no date (YYYY-MM-DD) or UTC timestamp")
    return when


def run_time(run_id: str) -> datetime | None:
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T(\d{2})(\d{2})Z-", str(run_id or ""))
    return cm.parse_ts(f"{m.group(1)}T{m.group(2)}:{m.group(3)}:00Z") if m else None


def searched_names(run_id: str, days: int = SEARCH_MEMORY_DAYS) -> dict:
    """{lower-case name: when a fire last searched it}, from the `probe.json`
    of the intel fires and audits before this run."""
    now = run_time(run_id) or datetime.now(timezone.utc)
    out: dict = {}
    for path in sorted(WORK.glob("*/probe.json")):
        when = run_time(path.parent.name)
        if (when is None or not path.parent.name.endswith(("-intel", "-audit")) or when >= now
                or now - when > timedelta(days=days)):
            continue
        try:
            watch = json.loads(path.read_text(encoding="utf-8")).get("threat_watch") or {}
        except (OSError, ValueError):
            continue
        if watch.get("error"):
            continue  # the search failed: nobody read a headline
        for name in watch.get("names") or []:
            out[str(name).lower()] = when.strftime("%Y-%m-%dT%H:%M:%SZ")
    return out


# ── build, digest, names ────────────────────────────────────────────────────

LABEL = {"vector": "Access vectors", "actor": "Actors, campaigns, malware and tools",
         "technique": "Techniques", "product_class": "Technology"}


def render(doc: dict) -> str:
    out = [f"# Threat map as of {doc['as_of']}: {doc['entries']} entries, "
           + ("raised by the organization's own attack surface" if doc["surface"]["configured"]
              else "built from the constituency alone (no attack surface is configured)"),
           "Raises an item, never excludes one. `here` counts entries of the home region, `+sector` those that "
           "are also in the organization's sector."]
    for kind in ("vector", "actor", "product_class", "technique"):
        out += ["", f"## {LABEL[kind]}"]
        for r in doc["rows"][kind][: tm.TOP[kind] if kind != "vector" else 12]:
            access = "" if kind == "vector" else (
                " · access " + (", ".join(r["vectors"]) if r["vectors"] else "no access vector mapped")
                + (f" ({r['no_vector']} of {r['entries']} map none)" if r["vectors"] and r["no_vector"] else ""))
            out.append(f"{r['rank']:>2}. {r['name']} [{r['key']}] {r['weight']:.2f} · {r['entries']} entries, "
                       f"{r['here']} here, {r['here_sector']} +sector · {r['trend']} · last {r['last_seen']}{access}"
                       + (f" · ours: {', '.join(r['surface'])}" if r["surface"] else "")
                       + f" · {'; '.join(r['evidence'][:2])}")
    p = doc["patterns"]
    out += ["", f"## Incidents here in our sector, last {p['window_days']} days",
            f"{p['incidents']} incidents: {p['supplier']} through a supplier, {p['extortion']} with extortion, "
            f"{p['no_vector']} state no access vector."]
    if doc["pins"]:
        out += ["", "## Pinned by the audit"] + [f"- {x['name']} [{x['key']}] until {x['until']}: {x['reason']}"
                                                 for x in doc["pins"]]
    return "\n".join(out) + "\n"


def write_digest(run_id: str, doc: dict) -> Path:
    path = WORK / run_id / "threat-map.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(tm.digest(doc), encoding="utf-8")
    return path


def cmd_build(args) -> int:
    doc = current(moment(args.as_of))
    sys.stdout.write(json.dumps(tm.export(doc), indent=1, ensure_ascii=False) + "\n" if args.json else render(doc))
    return 0


def cmd_digest(args) -> int:
    doc = current(run_time(args.run) if args.run else None)
    sys.stdout.write(tm.digest(doc))
    if args.run:
        write_digest(args.run, doc)
    return 0


def cmd_names(args) -> int:
    run = args.run or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%MZ-intel")
    for w in tm.watch_names(current(run_time(run)), searched_names(run)):
        print(f"{w['name']} · {w['why']} · {w['key']} · {w['entry']} · "
              + (f"last searched {w['searched'][:10]}" if w["searched"] else "not searched recently"))
    return 0


# ── review ──────────────────────────────────────────────────────────────────

def fetch_kev(kev_file: str | None) -> list:
    import kev_window_diff
    return kev_window_diff._fetch_kev(Path(kev_file) if kev_file else None).get("vulnerabilities") or []


def kev_classes(rows: list, since: datetime, until: datetime, classes: dict) -> tuple:
    """(Counter of vendor-product-days by class, the products no class matches)."""
    days = {(v.get("vendorProject"), v.get("product"), v.get("dateAdded")) for v in rows
            if since.strftime("%Y-%m-%d") < str(v.get("dateAdded") or "") <= until.strftime("%Y-%m-%d")}
    count: Counter = Counter()
    loose = set()
    for vendor, product, _ in days:
        cid = tm.product_class(f"{vendor} {product}", classes)
        count[cid] += 1
        if cid is None:
            loose.add(f"{vendor} {product}")
    return count, sorted(loose)


def period(store: Store, tops: dict, since: datetime, until: datetime) -> dict:
    """What the entries first published in (since, until] name, against the
    top lists `tops` {kind: keys} that stood before them. T1190 is left out:
    it is on most entries and would make every list look right."""
    aliases = cm.product_alias_index(store.registry)
    out = {"off": {k: [0, 0] for k in tm.KINDS}, "misses": [], "entries": 0, "no_vector": [], "loose": {}}
    home = store.lens["home_region"]
    for e in sorted(store.entries, key=lambda e: e["id"]):
        at = cm.parse_ts(e.get("discovered_at"))
        if e.get("kind") in tm.SKIP_KINDS or not at or not since < at <= until:
            continue
        out["entries"] += 1
        keys = tm.keys_of(e, store.registry, aliases, store.classes, store.techniques)
        here = bool(home) and home in (e.get("regions") or [])
        off = {}
        for kind in tm.KINDS:
            mine = [k for k in keys[kind] if not (kind == "technique" and k == "T1190")]
            if mine:
                out["off"][kind][1] += 1
                if not set(mine) & set(tops[kind]):
                    out["off"][kind][0] += 1
                    off[kind] = mine
        if here and e.get("kind") == "incident" and not keys["vector"]:
            out["no_vector"].append(e["id"])
        for product, cid in keys["products"].items():
            if cid is None:
                out["loose"].setdefault(product.split(":", 1)[-1], e["id"])
        if off and (here or e.get("priority") in ("critical", "high")):
            out["misses"].append({"id": e["id"], "priority": e.get("priority"), "here": here, "off": off})
    return out


def _moves(kind: str, before: list, now: dict, name) -> str:
    """Rows of the top list that rose, fell, entered or left it."""
    n = tm.TOP[kind]
    old = {k: i for i, k in enumerate(before, 1)}
    new = {r["key"]: r["rank"] for r in now["rows"][kind]}
    rose, fell = [], []
    for key in [r["key"] for r in now["rows"][kind][:n]] + before[:n]:
        a, b = old.get(key), new.get(key)
        text = f"{name(key)} {a or 'off'}→{b or 'off'}"
        if (b or 999) <= n and ((a or 999) > n or a - b >= tm.TREND_MOVE):
            rose += [text] if text not in rose else []
        elif (a or 999) <= n and ((b or 999) > n or b - a >= tm.TREND_MOVE):
            fell += [text] if text not in fell else []
    return f"rose: {', '.join(rose) or 'none'} · fell: {', '.join(fell) or 'none'}"


_HEADLINE_RE = re.compile(r"^(?:\d{4}-\d\d-\d\d \d\d:\d\dZ|\?) \| .*? \| (\S+) \| (.+)$", re.M)
_WATCH_RE = re.compile(r"(?:press|headline|threat)[ -]watch", re.I)
_WATCH_FIRST_RE = re.compile(r"\s*(?:first seen at:\s*)?(?:the |planner's )*(?:active-threat )?(?:press|headline|threat)[ -]watch", re.I)


def _bare(url: str) -> str:
    return re.sub(r"^https?://(?:www\.)?", "", str(url or "")).split("?")[0].split("#")[0].rstrip("/").lower()


def _sources(doc: dict) -> set:
    return {_bare(s.get("url")) for s in doc.get("sources") or [] if isinstance(s, dict) and s.get("url")}


def watch_yield(entries: list, since: datetime, until: datetime) -> list:
    """Per fire in (since, until] that ran the headline watch: the names, the
    headlines printed, `led` (S3 items whose `discovery_trace` opens with the
    watch), `records` (entries that fire wrote which cite a page of a led item)
    and `also` (items another route found first that a headline matches, by
    URL or by publisher and name). `missing` says which file is not there."""
    import run_record  # here, so that the site build does not load it
    out = []
    for path in sorted(WORK.glob("*/probe.json")):
        run, when = path.parent.name, run_time(path.parent.name)
        if when is None or not run.endswith(("-intel", "-audit")) or not since < when <= until:
            continue
        row = {"run": run, "names": [], "headlines": 0, "led": [], "borderline": 0, "records": [], "also": [], "missing": ""}
        try:
            row["names"] = (json.loads(path.read_text(encoding="utf-8")).get("threat_watch") or {}).get("names") or []
            section = (path.parent / "slice.S3.md").read_text(encoding="utf-8").partition("\n## Active-threat press watch")
        except (OSError, ValueError):
            section = ("", "", "")
        if not row["names"]:
            continue  # this fire ran no watch
        if not section[1]:
            out.append({**row, "missing": "no watch section in slice.S3.md"})
            continue
        lines = _HEADLINE_RE.findall(section[2].split("\n## ")[0])
        row["headlines"] = len(lines)
        items, files = [], sorted([*path.parent.glob("findings.S3*.yaml"), *path.parent.glob("findings.G3*.yaml")])
        try:
            for f in files:
                got = (run_record.load_yaml(f) or {}).get("items") or []
                if not isinstance(got, list):
                    raise ValueError("items is no list")
                items += [i for i in got if isinstance(i, dict)]
        except Exception as exc:  # noqa: BLE001  (either YAML reader's error)
            row["missing"] = f"{f.name} does not parse ({type(exc).__name__})"
        if not files:
            row["missing"] = "no S3 findings file"
        if row["missing"]:
            out.append(row)
            continue
        for item in items:
            trace, title, pages = str(item.get("discovery_trace") or ""), str(item.get("title") or ""), _sources(item)
            if _WATCH_FIRST_RE.match(trace):
                row["led"].append(title)
                row["borderline"] += bool(item.get("borderline"))
                row["records"] += [e["id"] for e in entries if e["id"] not in row["records"] and pages & _sources(e)
                                   and run in [e.get("run_id"), *(u.get("run_id") for u in e.get("updates") or [])]]
                continue
            hosts, topic = {p.split("/")[0] for p in pages}, title.lower()
            if _WATCH_RE.search(trace) or any(
                    ("http" in text and _bare(re.split(r" → (?=https?://)", text)[-1].split(" ")[0]) in pages)
                    or (host.lower() in hosts and any(n.lower() in topic and n.lower() in text.lower() for n in row["names"]))
                    for host, text in lines):
                row["also"].append(title)
        out.append(row)
    return out


def yield_lines(rows: list) -> list:
    if not rows:
        return ["no fire in the period ran the watch"]
    counted = [r for r in rows if not r["missing"]]
    out = [f"{len(rows)} fires, {sum(len(r['names']) for r in rows)} names searched, {sum(r['headlines'] for r in rows)} headlines. "
           f"{sum(r['headlines'] for r in counted)} headlines led to {sum(len(r['led']) for r in counted)} findings item(s) and "
           f"{sum(len(r['records']) for r in counted)} entry record(s)"
           + (f", {len(rows) - len(counted)} fire(s) not counted" if len(counted) < len(rows) else "") + "."]
    for r in rows:
        line = f"- {r['run']}: {len(r['names'])} names, {r['headlines']} headlines, "
        if r["missing"]:
            out.append(line + f"outcome unknown: {r['missing']}")
            continue
        line += f"{len(r['led'])} item(s)" + (f" ({r['borderline']} borderline)" if r["borderline"] else "")
        line += f", {len(r['records'])} entry record(s)"
        if r["led"]:
            line += f": {'; '.join(t[:90] for t in r['led'])}" + (f" → {', '.join(r['records'])}" if r["records"] else "")
        out.append(line + (f". Found first by another route: {'; '.join(t[:90] for t in r['also'])}" if r["also"] else ""))
    out.append("An item counts when its `discovery_trace` opens with the watch, so the number is the research agent's own "
               "statement. An item the watch and a source found together counts for the source when the trace names the "
               "source first. A headline that was drilled and dropped leaves no countable trace.")
    return out


def cmd_review(args) -> int:
    store, state = Store(), load_state()
    now = store.build(moment(args.as_of))
    until = cm.parse_ts(now["as_of"])
    snaps = [s for s in state["snapshots"] if cm.parse_ts(s["as_of"]) < until]
    since = moment(args.since) or (cm.parse_ts(snaps[-1]["as_of"]) if snaps else until - timedelta(days=REVIEW_DAYS))
    # the last snapshot taken by the start of the period, else the map rebuilt as of then
    old = next((s for s in reversed(snaps) if cm.parse_ts(s["as_of"]) <= since), None)
    if old:
        lists, origin = old["top"], f"the snapshot of {old['run_id']}"
    else:
        lists = tm.snapshot_row(store.build(since), "")["top"]
        origin = f"the map rebuilt as of {since:%Y-%m-%d} (no snapshot that old)"
    name = lambda kind: lambda key: tm.key_name(kind, key, store.registry, store.classes, store.techniques)  # noqa: E731
    tops = {k: lists[k][: tm.TOP[k]] for k in tm.KINDS}
    got = period(store, tops, since, until)
    span = until - since
    prior_tops = {k: v[: tm.TOP[k]] for k, v in tm.snapshot_row(store.build(since - span), "")["top"].items()}
    before = period(store, prior_tops, since - span, since)
    pct = lambda pair: f"{pair[0]}/{pair[1]}" + (f" ({100 * pair[0] / pair[1]:.0f} %)" if pair[1] else "")  # noqa: E731
    out = [f"# Threat map review: {since:%Y-%m-%d} to {until:%Y-%m-%d}, {got['entries']} new entries against {origin}",
           "", "## Off the map (entries that name something and nothing of it in the top list)"]
    for kind in tm.KINDS:
        out.append(f"- {kind}, top {tm.TOP[kind]}: {pct(got['off'][kind])}, the period before {pct(before['off'][kind])}")
    out.append("An actor share near three quarters is normal: the map remembers, it does not predict. A share that "
               "falls two reviews in a row while KEV and home incidents do not means the map is steering research.")
    out += ["", "## Headline watch yield"] + yield_lines(watch_yield(store.entries, since, until))
    out += ["", f"## Misses: {len(got['misses'])} high, critical or home entries off a top list"]
    for m in got["misses"]:
        out.append(f"- {m['id']} ({m['priority']}{', here' if m['here'] else ''}): " + "; ".join(
            f"{k} {', '.join(name(k)(x) for x in keys[:3])}{' …' if len(keys) > 3 else ''}" for k, keys in m["off"].items()))
    if got["no_vector"]:
        out.append(f"- no access vector stated by {len(got['no_vector'])} home incident(s): {', '.join(got['no_vector'])}")
    out += ["", f"## Moves since {origin}"] + [f"- {k}: {_moves(k, lists[k], now, name(k))}" for k in tm.KINDS]
    stale = [f"{r['name']} (last {r['last_seen']})" for k in ("actor", "product_class") for r in now["rows"][k][: tm.TOP[k]]
             if until - cm.parse_ts(r["last_seen"] + "T00:00:00Z") > timedelta(days=tm.TREND_DAYS)]
    out.append(f"- in a top list with no new fact in {tm.TREND_DAYS} days: {', '.join(stale) or 'none'}")
    out += ["", "## CISA KEV against the map (vendor-product-days, a US-driven check and no target)"]
    kev_from = min(since, until - timedelta(days=60))
    try:
        count, loose = kev_classes(fetch_kev(args.kev_file), kev_from, until, store.classes)
        rank = {r["key"]: r["rank"] for r in now["rows"]["product_class"]}
        out.append(f"{sum(count.values())} additions since {kev_from:%Y-%m-%d}: " + ", ".join(
            f"{c} {n} (rank {rank.get(c, '-')})" for c, n in sorted(count.items(), key=lambda t: (-t[1], str(t[0]))) if c))
        gaps = [f"{c} {n}" for c, n in sorted(count.items(), key=lambda t: (-t[1], str(t[0])))
                if c and n >= KEV_GAP_DAYS and rank.get(c, 99) > tm.TOP["product_class"]]
        out.append(f"- outside the top {tm.TOP['product_class']} with {KEV_GAP_DAYS} or more: {', '.join(gaps) or 'none'}")
        if loose:
            out.append(f"- no class matches: {', '.join(loose)}")
    except (RuntimeError, OSError, ValueError, subprocess.SubprocessError) as exc:
        out.append(f"KEV not read ({str(exc)[:160]}): this check did not run.")
    if got["loose"]:
        out += ["", "## Products without a class (add a term to site/product_classes.yaml, or leave a one-off alone)"]
        by_entry = defaultdict(list)
        for product, eid in got["loose"].items():
            by_entry[eid].append(product)
        out += [f"- {', '.join(ps)} ({eid})" for eid, ps in sorted(by_entry.items())]
    day = f"{until:%Y-%m-%d}"
    out += ["", "## Pins"] + ([f"- {p['kind']} {name(p['kind'])(p['key'])}: "
                               f"{'active until' if p['until'] >= day else 'EXPIRED on'} {p['until']}, {p['reason']}"
                               for p in state["pins"]] or ["none"])
    print("\n".join(out))
    return 0


# ── the audit's writes ──────────────────────────────────────────────────────

def _refuse(why: str) -> int:
    print(f"threat_map: refused, {why}", file=sys.stderr)
    return 1


def _audit(run_id: str) -> str | None:
    return None if _AUDIT_RE.match(run_id or "") else f"only an audit writes state/threat_map.json, {run_id!r} is none"


def pin_problem(kind: str, key: str, reason: str, until: str, run_id: str, *, registry: dict, classes: dict,
                techniques: dict, entry_ids: set, pins: list) -> str | None:
    """Why this pin is refused, or None."""
    day = run_id[:10]
    known = {"actor": key.split(":", 1)[0] in tm.ACTOR_TYPES and key in registry,
             "product_class": key in classes, "technique": key in techniques,
             "vector": key in techniques and "." not in key
             and ("initial-access" in (techniques[key].get("tactics") or []) or key == "T1204")}[kind]
    if not known:
        return f"{key!r} is no known {kind} key"
    cited = _CITED_RE.search(reason)
    if not cited or (cited.group(1) and cited.group(1) not in entry_ids):
        return "the reason must cite a URL or an existing entry id"
    if _IOC_RE.search(reason):
        return "the reason carries an indicator"
    try:
        end = date.fromisoformat(until)
    except ValueError:
        return f"--until {until!r} is no date (YYYY-MM-DD)"
    if not 0 < (end - date.fromisoformat(day)).days <= tm.MAX_PIN_DAYS:
        return f"--until must fall 1 to {tm.MAX_PIN_DAYS} days after the audit"
    others = [p for p in pins if (p["kind"], p["key"]) != (kind, key) and p["until"] >= day]
    if len(others) >= tm.MAX_PINS:
        return f"{tm.MAX_PINS} pins are active: unpin one first ({', '.join(p['key'] for p in others)})"
    return None


def cmd_pin(args) -> int:
    registry = cm.load_registry()
    key = cm.resolve_entity_key(registry, args.key) if args.kind == "actor" else args.key
    state = load_state()
    problem = _audit(args.run_id) or pin_problem(
        args.kind, key, args.reason, args.until, args.run_id, registry=registry, classes=tm.load_classes(),
        techniques=(cm.load_attack_dataset() or {}).get("techniques") or {},
        entry_ids={e["id"] for e in cm.collect_entries()}, pins=state["pins"])
    if problem:
        return _refuse(problem)
    state["pins"] = [p for p in state["pins"] if (p["kind"], p["key"]) != (args.kind, key)]
    state["pins"].append({"kind": args.kind, "key": key, "reason": " ".join(args.reason.split()),
                          "since": args.run_id[:10], "until": args.until, "run_id": args.run_id})
    write_state(state)
    print(f"pinned {args.kind} {key} until {args.until}")
    return 0


def cmd_unpin(args) -> int:
    state = load_state()
    keep = [p for p in state["pins"] if (p["kind"], p["key"]) != (args.kind, args.key)]
    problem = _audit(args.run_id) or (None if len(keep) < len(state["pins"]) else f"no pin {args.kind} {args.key}")
    if problem:
        return _refuse(problem)
    write_state({**state, "pins": keep})
    print(f"unpinned {args.kind} {args.key}")
    return 0


def cmd_snapshot(args) -> int:
    problem = _audit(args.run_id)
    if problem:
        return _refuse(problem)
    doc, state = current(), load_state()
    row = tm.snapshot_row(doc, args.run_id)
    rows = [s for s in state["snapshots"] if s["run_id"] != args.run_id] + [row]
    rows.sort(key=lambda s: (s["as_of"], s["run_id"]))
    # an expired pin has been reviewed by now: the review runs before the snapshot
    pins = [p for p in state["pins"] if p["until"] >= args.run_id[:10]]
    write_state({"snapshots": rows[-KEEP_SNAPSHOTS:], "pins": pins})
    print(f"snapshot {args.run_id}: map as of {row['as_of']} from {row['entries']} entries, "
          f"{len(rows[-KEEP_SNAPSHOTS:])} kept, {len(pins)} pin(s), {len(state['pins']) - len(pins)} expired and removed")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("build", help="the whole map")
    p.add_argument("--as-of", help="rebuild it as of a day (YYYY-MM-DD) or UTC timestamp")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("digest", help="the compact text a fire reads")
    p.add_argument("--run", metavar="RUN_ID", help="also write work/<run-id>/threat-map.md")
    p = sub.add_parser("names", help="the headline watch's names and why each is searched")
    p.add_argument("--run", metavar="RUN_ID", help="as that fire would choose them")
    p = sub.add_parser("review", help="the last snapshot against what then hit")
    p.add_argument("--since", help="start of the period (default: the last snapshot, else seven days)")
    p.add_argument("--as-of", help="end of the period (default: the store's latest fact)")
    p.add_argument("--kev-file", help="read the KEV catalogue from this file")
    p = sub.add_parser("snapshot", help="freeze the map's top lists (audit only)")
    p.add_argument("--run-id", required=True)
    for cmd, text in (("pin", "expect a threat the store does not show yet (audit only)"),
                      ("unpin", "remove a pin (audit only)")):
        p = sub.add_parser(cmd, help=text)
        p.add_argument("kind", choices=tm.KINDS)
        p.add_argument("key")
        if cmd == "pin":
            p.add_argument("--reason", required=True, help="why, citing a URL or an entry id")
            p.add_argument("--until", required=True, help=f"YYYY-MM-DD, at most {tm.MAX_PIN_DAYS} days ahead")
        p.add_argument("--run-id", required=True)
    args = ap.parse_args(argv)
    return globals()[f"cmd_{args.cmd}"](args)


if __name__ == "__main__":
    sys.exit(main())

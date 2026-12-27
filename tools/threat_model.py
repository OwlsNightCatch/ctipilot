#!/usr/bin/env python3
"""The organization's threat model: what threatens it, what it wants to know,
what is coming up.

Read (every fire, any session):

    python3 tools/threat_model.py digest [--run <run-id>]     # with --run also work/<run-id>/threat-model.md
    python3 tools/threat_model.py tasks <run-id>              # the questions each research domain gets
    python3 tools/threat_model.py match --run <run-id> | <entry-id>...   # what these entries answer or show
    python3 tools/threat_model.py check [--since-ref HEAD]    # every record, and that no operator record was changed
    python3 tools/threat_model.py build [--as-of YYYY-MM-DD] [--json]    # the landscape
    python3 tools/threat_model.py names [--run <run-id>]      # what the headline watch searches, and why
    python3 tools/threat_model.py hit-rate [--weeks N] [--as-of YYYY-MM-DD]

Write (a fire or an audit, `--run-id` names it):

    python3 tools/threat_model.py sweep --run-id <run-id>     # what the date ended
    python3 tools/threat_model.py add --file F --run-id <run-id> [--distinct "<why>"]    # an event or a scenario
    python3 tools/threat_model.py revise <id> --file F --why "<...>" --run-id <run-id>   # an agent's record
    python3 tools/threat_model.py evidence <id> <entry-id>... --run-id <run-id> [--why "<...>"]
    python3 tools/threat_model.py answer <rfi-id> --outcome answered|partial|nothing-found --run-id <run-id>
            [--summary "<...>"] [--entries <id>...] [--searched "<...>"] [--lead "<title> | <url>"]...
    python3 tools/threat_model.py status <id> cancelled|retired|active --why "<...>" --run-id <run-id>

Audit only:

    python3 tools/threat_model.py review [--since YYYY-MM-DD]
    python3 tools/threat_model.py confirm <id> --review-by YYYY-MM-DD --why "<...>" --run-id <audit-run-id>
    python3 tools/threat_model.py pin <kind> <key> --reason "<why, with a URL or entry id>" \\
                                    --until YYYY-MM-DD --run-id <audit-run-id>
    python3 tools/threat_model.py unpin <kind> <key> --run-id <audit-run-id>
    python3 tools/threat_model.py snapshot --run-id <audit-run-id>

The model has five parts: the organization (config/org-profile.yaml), its
requirements, events and scenarios (`threat-model/`, tools/threat_records.py),
and the landscape, derived from the entry store on every call
(site/threat_landscape.py). `state/threat_model.json` keeps the audits' dated
snapshots and at most five expiring pins. `state/threat_memory.json` keeps when
a fire last searched a name and asked a question, which outlives the fire's
folder under work/ (v4.167).

The model ranks, explains and directs collection. It never admits an item by
itself and never excludes or lowers one. Nothing here scans or contacts the
organization. No agent command changes what an operator wrote: it appends
evidence, answers and change records.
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
import cadence  # noqa: E402
import content_model as cm  # noqa: E402
import threat_landscape as tm  # noqa: E402
import threat_records as tr  # noqa: E402
import work_state  # noqa: E402

STATE = ROOT / "state" / "threat_model.json"
WORK = ROOT / "work"
KEEP_SNAPSHOTS = 26          # half a year: anything older is a rebuild away
SEARCH_MEMORY_DAYS = 21
ASKED_MEMORY_DAYS = 100
REPEAT_DAYS = 7               # a request keeps one "nothing found" a week
REVIEW_DAYS = 7
KEV_GAP_DAYS = 3             # vendor-product-days that make a class worth a line
_AUDIT_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{4}Z-audit$")
_CITED_RE = re.compile(r"https?://\S+|\b(\d{4}-\d{2}-\d{2}/[a-z0-9][a-z0-9-]+)")


# ── inputs ──────────────────────────────────────────────────────────────────

# site/build.py imports `attack_surface`, `load_state` and `period` for
# /threat-model/. Their names, arguments and return shapes are an interface.
def attack_surface() -> dict:
    """The profile's own surface, {} when it is absent or unreadable. The model
    then says it is weighted by the constituency alone."""
    try:
        import scope_rules
        return scope_rules.load_attack_surface() or {}
    except (Exception, SystemExit) as exc:  # noqa: BLE001 (a profile error never costs a fire its model)
        if not isinstance(exc, ImportError):
            print(f"threat_model: attack surface not read ({type(exc).__name__}: {exc})", file=sys.stderr)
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
    """The full landscape (what `plan_sweep.py` calls)."""
    return Store().build(as_of)


def moment(value: str | None) -> datetime | None:
    """A day means its last second, a full timestamp means itself."""
    if not value:
        return None
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        value += "T23:59:59Z"
    when = cm.parse_ts(value)
    if when is None:
        raise SystemExit(f"threat_model: {value!r} is no date (YYYY-MM-DD) or UTC timestamp")
    return when


run_time = cadence.run_time


def _earlier_probes(run_id: str, days: int) -> list:
    """(when, probe.json, work folder) of the intel fires before this run, oldest first. The
    memory grows by the length of a gap, so a pause forgets nothing."""
    now = run_time(run_id) or datetime.now(timezone.utc)
    out = []
    for when, folder in cadence.earlier_fires(run_id, now, root=WORK.parent,
                                              hours=24 * cadence.stretch_days(days, now, root=WORK.parent)):
        try:
            out.append((when, json.loads((folder / "probe.json").read_text(encoding="utf-8")), folder))
        except (OSError, ValueError):
            continue
    return out[::-1]


def _since(now: datetime, days: int) -> str:
    return tr.stamp(now - timedelta(days=cadence.stretch_days(days, now, root=WORK.parent)))


def _remembered(name: str, now: datetime, days: int) -> dict:
    """The rows `name` of state/threat_memory.json of the last `days` before `now`, stretched like the folders."""
    since = _since(now, days)
    doc = work_state.load(WORK.parent / work_state.MEMORY, "asked", "names", "printed")
    return {k: at for k, at in doc[name].items() if since <= at < tr.stamp(now)}


def fold_work(folders: list, now: datetime | None = None) -> tuple:
    """(state/threat_memory.json, the same with what these fires searched and
    asked). A row leaves once no fire would look back to it."""
    now = now or datetime.now(timezone.utc)
    old = work_state.load(WORK.parent / work_state.MEMORY, "asked", "names", "printed")
    probes = []
    for folder in sorted(folders):
        if folder.name.endswith("-intel") and (when := run_time(folder.name)):
            try:
                probes.append((when, json.loads((folder / "probe.json").read_text(encoding="utf-8")), folder))
            except (OSError, ValueError):
                continue
    asked, printed = {}, {}
    if any(doc.get("threat_tasks") for _, doc, _ in probes):
        recs = records()
        asked, printed = _task_rows(probes, tr.tasks(recs, now, None, attack_surface()), recs)
    new = {}
    for name, rows, days in (("asked", asked, ASKED_MEMORY_DAYS), ("names", _name_rows(probes), SEARCH_MEMORY_DAYS),
                             ("printed", printed, ASKED_MEMORY_DAYS)):
        since = _since(now, days)
        new[name] = {k: at for k, at in _latest(old[name], rows).items() if at >= since}
    new["printed"] = {k: at for k, at in new["printed"].items() if at > new["asked"].get(k, "")}
    return old, {**old, **new}


def save_work(folders: list, now: datetime | None = None) -> bool:
    return work_state.write(WORK.parent / work_state.MEMORY, work_state.dump(fold_work(folders, now)[1]))


def _latest(*sides: dict) -> dict:
    out: dict = {}
    for side in sides:
        for k, at in side.items():
            out[k] = max(at, out.get(k, ""))
    return out


def searched_names(run_id: str, days: int = SEARCH_MEMORY_DAYS) -> dict:
    """{lower-case name: when a fire last searched it}."""
    return _latest(_remembered("names", run_time(run_id) or datetime.now(timezone.utc), days),
                   _name_rows(_earlier_probes(run_id, days)))


def _name_rows(probes: list) -> dict:
    """{lower-case name: when it was last searched} from these fires, oldest first."""
    out: dict = {}
    for when, doc, _ in probes:
        for watch in (doc.get("threat_watch") or {}, doc.get("supplier_watch") or {}):
            if watch.get("error"):
                continue  # the search failed: nobody read a headline
            for name in watch.get("names") or []:
                out[str(name).lower()] = tr.stamp(when)
    return out


def _searched(folder: Path, task: dict, rec: dict | None) -> bool:
    """Whether a fire left a trace that it took up a question. Its domain's
    findings file names the record's id (an item's `requirements`, a ledger
    note), or the fire wrote an answer or evidence into the record."""
    if any(c.get("by") == folder.name and str(c.get("summary") or "").startswith(("Answer:", "Evidence:"))
           for c in (rec or {}).get("changes") or []):
        return True
    named = re.compile(rf"(?<![\w-]){re.escape(task['id'])}(?![\w-])(?!\W*not searched)", re.I)
    for path in folder.glob(f"findings.{task['domain']}*.yaml"):
        try:
            if named.search(path.read_text(encoding="utf-8")):
                return True
        except (OSError, ValueError):
            continue
    return False


def task_memory(run_id: str, rows: list, recs: list, days: int = ASKED_MEMORY_DAYS) -> tuple:
    """({task key: when a fire last asked it}, {task key: when a slice last
    carried it with no trace of a search since}). The planner writes
    `threat_tasks` before an agent starts, so that list alone says printed. A
    question an agent skipped would otherwise rest for its whole interval."""
    now, keys = run_time(run_id) or datetime.now(timezone.utc), {t["key"] for t in rows}
    asked, printed = _task_rows(_earlier_probes(run_id, days), rows, recs)
    asked = _latest({k: at for k, at in _remembered("asked", now, days).items() if k in keys}, asked)
    printed = _latest({k: at for k, at in _remembered("printed", now, days).items() if k in keys}, printed)
    return asked, {k: at for k, at in printed.items() if at > asked.get(k, "")}


def _task_rows(probes: list, rows: list, recs: list) -> tuple:
    """`task_memory` over these fires alone, oldest first."""
    tasks, by_id = {t["key"]: t for t in rows}, {r["id"]: r for r in recs}
    asked, printed = {}, {}
    for when, doc, folder in reversed(probes):  # newest first: one trace settles a question
        for key in doc.get("threat_tasks") or []:
            if key in tasks and key not in asked:
                if _searched(folder, tasks[key], by_id.get(tasks[key]["id"])):
                    asked[key] = tr.stamp(when)
                else:
                    printed.setdefault(key, tr.stamp(when))
    return asked, printed


def records() -> list:
    """The records a reader can use. A broken one costs a fire that record, a
    line on stderr and an error in `check`, never the model."""
    recs, problems = tr.load()
    good = tr.readable(recs)
    for line in problems + [f"{r['_path'].name}: not valid, see `check`" for r in recs if r not in good]:
        print(f"threat_model: {line}", file=sys.stderr)
    named = any(r.get("actors") for r in good)
    if not named and not any(r.get("evidence") or r.get("answers") for r in good):
        return good
    gone, registry = tr.folded(cm.collect_entries()), cm.load_registry() if named else None
    return [tr.resolved(r, gone, registry) for r in good]


def fire_tasks(run_id: str, recs: list | None = None) -> list:
    """The collection tasks of a fire, each tagged with its research domain.
    `printed` is the last fire that carried the question and left no trace of a
    search. The question is due again as if that fire had not run."""
    recs, now, surface = records() if recs is None else recs, run_time(run_id) or datetime.now(timezone.utc), attack_surface()
    asked, printed = task_memory(run_id, tr.tasks(recs, now, None, surface), recs)
    return [{**t, "printed": printed.get(t["key"])} for t in tr.tasks(recs, now, asked, surface)]


# ── build, digest, names ────────────────────────────────────────────────────

LABEL = {"exposure": "Exposures (access vector at a product class)", "sector_technique": "Techniques in our sectors",
         "incident": "Incidents in the home region", "vector": "Access vectors", "product_class": "Technology",
         "technique": "Techniques", "actor": "Actors, campaigns, malware and tools"}
RULE = ("The model ranks, explains and directs collection. A match is an argument you may cite, it admits nothing by itself. "
        "Absence or a low rank is no reason to drop, shorten or lower an item.")


def _as_of(doc: dict) -> str:
    """The date of a landscape. Without entries it is a placeholder, so none is named."""
    return f" as of {doc['as_of']}" if doc["entries"] else ""


def render(doc: dict) -> str:
    out = [f"# Landscape{_as_of(doc)}: {doc['entries']} entries, weighted by home region and sector"
           + (" and the organization's own attack surface" if doc["surface"]["configured"]
              else " (no attack surface is configured)"),
           "`here` counts entries of the home region, `+sector` those that are also in the organization's sector."]
    for kind in tm.ROW_KINDS:
        out += ["", f"## {LABEL[kind]}"]
        for r in doc["rows"][kind][: tm.TOP[kind] if kind != "vector" else 12]:
            access = "" if "vectors" not in r else (
                " · access " + (", ".join(r["vectors"]) if r["vectors"] else "no access vector mapped")
                + (f" ({r['no_vector']} of {r['entries']} map none)" if r["vectors"] and r["no_vector"] else ""))
            out.append(f"{r['rank']:>2}. {r['name']} [{r['key']}] {r['weight']:.2f} · confidence {r['confidence']} · "
                       f"{r['entries']} entries, {r['here']} here, {r['here_sector']} +sector · {r['trend']} · "
                       f"last {r['last_seen']}{access}" + (f" · ours: {', '.join(r['surface'])}" if r["surface"] else "")
                       + f" · {'; '.join(r['evidence'][:2])}")
    p = doc["patterns"]
    out += ["", f"## Incidents here in our sector, last {p['window_days']} days",
            f"{p['incidents']} incidents: {p['supplier']} through a supplier, {p['extortion']} with extortion, "
            f"{p['no_vector']} state no access vector."]
    if doc["pins"]:
        out += ["", "## Pinned by the audit"] + [f"- {x['name']} [{x['key']}] until {x['until']}: {x['reason']}"
                                                 for x in doc["pins"]]
    return "\n".join(out) + "\n"


def digest_text(doc: dict, recs: list, now: datetime, surface: dict | None = None) -> str:
    """What a fire reads: the rule, what the organization runs, the records that
    count today, the landscape."""
    asking = any(r["type"] == "rfi" and tr.live(r, now) for r in recs)
    mine = tr.digest(recs, now, cm.collect_entries() if asking else None)
    return f"# Threat model\n{RULE}\n" + tr.surface_digest(attack_surface() if surface is None else surface) + (mine or "No requirement, event or scenario is active.\n") + tm.digest(doc)


def write_digest(run_id: str, doc: dict, recs: list | None = None) -> Path:
    """The fire's digest. The same call saves what the fires before this one searched and asked."""
    path = WORK / run_id / "threat-model.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(digest_text(doc, records() if recs is None else recs,
                                run_time(run_id) or cm.parse_ts(doc["as_of"])), encoding="utf-8")
    save_work(work_state.run_folders(WORK.parent, run_id), run_time(run_id))
    return path


def cmd_build(args) -> int:
    doc = current(moment(args.as_of))
    sys.stdout.write(json.dumps(tm.export(doc), indent=1, ensure_ascii=False) + "\n" if args.json else render(doc))
    return 0


def cmd_digest(args) -> int:
    doc = current(run_time(args.run) if args.run else None)
    recs = records()
    sys.stdout.write(digest_text(doc, recs, run_time(args.run) if args.run else datetime.now(timezone.utc)))
    if args.run:
        write_digest(args.run, doc, recs)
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
    kinds = [k for k in tm.ROW_KINDS if k in tops]
    out = {"off": {k: [0, 0] for k in kinds}, "entries": 0, "no_vector": [], "loose": {}}
    home = store.lens["home_region"]
    for e in sorted(store.entries, key=lambda e: e["id"]):
        at = cm.parse_ts(e.get("discovered_at"))
        if e.get("kind") in tm.SKIP_KINDS or not at or not since < at <= until:
            continue
        out["entries"] += 1
        keys = tm.keys_of(e, store.registry, aliases, store.classes, store.techniques)
        keys |= tm.pattern_keys(e, keys, home, set(store.lens["sectors"]))
        here = bool(home) and home in (e.get("regions") or [])
        for kind in kinds:
            mine = set(keys[kind]) - {tm.COMMON_VECTOR}
            if mine:
                out["off"][kind][1] += 1
                out["off"][kind][0] += not mine & set(tops[kind])
        if here and e.get("kind") == "incident" and not keys["vector"]:
            out["no_vector"].append(e["id"])
        for product, cid in keys["products"].items():
            if cid is None:
                out["loose"].setdefault(product.split(":", 1)[-1], e["id"])
    return out


HIT_WEEKS = 4


def hit_rate(store: Store, until: datetime, weeks: int = HIT_WEEKS, scenarios: list | None = None) -> list:
    """Week by week: of the critical and high entries and the home-region
    incidents first published in it (the targets), how many the model carried
    on the day the week began. Carried means that a top row of a pattern
    ranking or an actor row names it, or a scenario active that day matches
    it. The public-facing exploit alone never counts. `others` is the same
    share of all other entries: when it rises as fast, the lists got longer and
    not better."""
    aliases, class_of, rows = cm.product_alias_index(store.registry), {}, []
    home, sectors = store.lens["home_region"], set(store.lens["sectors"])
    scenarios = [r for r in (records() if scenarios is None else scenarios) if r["type"] == "scenario"]
    for i in range(weeks, 0, -1):
        start, end = until - timedelta(days=7 * i), until - timedelta(days=7 * (i - 1))
        top = tm.tops(store.build(start))
        active = [r for r in scenarios if r["status"] == "active" and tr.moment(r["created_at"]) <= start]
        row = {"since": f"{start:%Y-%m-%d}", "targets": 0, "carried": 0, "by": Counter(), "others": 0, "others_carried": 0,
               "silent": [], "missed": []}
        for e in store.entries:
            at = cm.parse_ts(e.get("discovered_at"))
            if e.get("kind") in tm.SKIP_KINDS or not at or not start < at <= end:
                continue
            keys = tm.keys_of(e, store.registry, aliases, store.classes, store.techniques, class_of)
            keys |= tm.pattern_keys(e, keys, home, sectors)
            by = tm.carried_by(keys, top) + ["scenario"] * any(
                tr.scenario_match(r, e, keys, store.techniques, home) for r in active)
            if not tm.is_target(e, home):
                row["others"] += 1
                row["others_carried"] += bool(by)
                continue
            row["targets"] += 1
            row["carried"] += bool(by)
            row["by"].update(by)
            if not by:
                named = any(keys[k] for k in ("vector", "product_class", "actor"))
                row["missed" if named else "silent"].append(e["id"])
        rows.append(row)
    return rows


def _pct(n: int, total: int) -> str:
    return f"{n}/{total}" + (f" ({100 * n / total:.0f} %)" if total else "")


def hit_lines(rows: list, misses: bool = True) -> list:
    add = lambda key: sum(r[key] for r in rows)  # noqa: E731
    by: Counter = Counter()
    for r in rows:
        by.update(r["by"])
    silent, missed = ([i for r in rows for i in r[k]] for k in ("silent", "missed"))
    out = [f"Carried on the day each week began: {_pct(add('carried'), add('targets'))} of the critical and high entries and "
           f"home incidents, {_pct(add('others_carried'), add('others'))} of all other entries.",
           "- by week: " + ", ".join(f"{r['since']} {r['carried']}/{r['targets']}" for r in rows),
           "- by what: " + (", ".join(f"{k.replace('_', ' ')} {n}" for k, n in by.most_common()) or "nothing"),
           f"- {len(silent)} of the rest name no vector, product or actor, so no row could carry them"]
    if misses:
        out.append(f"- missed although they name one ({len(missed)}): {', '.join(missed) or 'none'}")
    return out


def cmd_hit_rate(args) -> int:
    store = Store()
    print("\n".join(hit_lines(hit_rate(store, moment(args.as_of) or tm.as_of_default(store.entries), args.weeks))))
    return 0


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


def _records_due(store: Store, now: datetime, since: datetime | None = None) -> list:
    """What only an audit decides: agent records nobody confirmed, records past
    their review, scenarios without a new case, open requests near their end,
    and the answers given since the last review."""
    recs, broken = tr.load()
    entries, gone = {e["id"]: e for e in store.entries}, tr.folded(store.entries)
    out = [f"- broken: {p}" for p in broken]
    for r in recs:
        bad = tr.problems_of(r, now=now)
        out += [f"- {r['id']}: {p.removeprefix('warning: ')}" for p in bad]
        said = tr.current_answer(r) if not any(not p.startswith("warning: ") for p in bad) else None
        if said and since and tr.moment(said["at"]) > since:
            out.append(f"- {r['id']}: {said['outcome']} since {said['at'][:10]} by {said['by']}: \"{said['summary']}\". Read it against "
                       f"{', '.join(said['entries'])}")
        if any(not p.startswith("warning: ") for p in bad) or tr.state(r, now) not in ("active", "open", "upcoming", "running"):
            continue
        if r["origin"] == "agent" and not any(_AUDIT_RE.match(str(c["by"])) for c in r["changes"]):
            out.append(f"- {r['id']}: written by {r['created_by']}, no audit has confirmed it")
        if r["type"] == "scenario":
            days = [max(tm.facts(entries[i])) for i in tr.standing(r["evidence"], gone) if i in entries]
            if not days or now - max(days) > timedelta(days=tm.PATTERN_DAYS):
                out.append(f"- {r['id']}: no entry of the last {tm.PATTERN_DAYS} days shows it")
        if r["type"] == "rfi" and tr.moment(r["ltiov"], end=True) - now < timedelta(days=7):
            out.append(f"- {r['id']}: needed by {str(r['ltiov'])[:10]}, {len(r['answers'])} answer(s)")
    return out or ["none"]


def cmd_review(args) -> int:
    store, state = Store(), load_state()
    now = store.build(moment(args.as_of))
    until = cm.parse_ts(now["as_of"])
    snaps = [s for s in state["snapshots"] if cm.parse_ts(s["as_of"]) < until]
    since = moment(args.since) or (cm.parse_ts(snaps[-1]["as_of"]) if snaps else until - timedelta(days=REVIEW_DAYS))
    # the last snapshot taken by the start of the period, else the landscape rebuilt as of then
    old = next((s for s in reversed(snaps) if cm.parse_ts(s["as_of"]) <= since), None)
    if old:
        lists, origin = old["top"], f"the snapshot of {old['run_id']}"
    else:
        lists = tm.snapshot_row(store.build(since), "")["top"]
        origin = f"the landscape rebuilt as of {since:%Y-%m-%d} (no snapshot that old)"
    name = lambda kind: lambda key: tm.key_name(kind, key, store.registry, store.classes, store.techniques)  # noqa: E731
    tops = {k: v[: tm.TOP[k]] for k, v in lists.items()}
    got = period(store, tops, since, until)
    span = until - since
    prior_tops = {k: sorted(v) for k, v in tm.tops(store.build(since - span)).items()}
    before = period(store, prior_tops, since - span, since)
    out = [f"# Threat model review: {since:%Y-%m-%d} to {until:%Y-%m-%d}, {got['entries']} new entries against {origin}",
           "", f"## Hit rate, the last {HIT_WEEKS} weeks"] + hit_lines(hit_rate(store, until))
    earlier = hit_rate(store, until - timedelta(days=7 * HIT_WEEKS))
    out.append(f"- the {HIT_WEEKS} weeks before: {_pct(sum(r['carried'] for r in earlier), sum(r['targets'] for r in earlier))}, "
               f"others {_pct(sum(r['others_carried'] for r in earlier), sum(r['others'] for r in earlier))}")
    out += ["", "## Records to check"] + _records_due(store, until, since)
    out += ["", "## Off the lists (new entries that name something and nothing of it in the top rows)"]
    for kind in got["off"]:
        out.append(f"- {LABEL[kind]}, top {tm.TOP[kind]}: {_pct(*got['off'][kind])}, the period before "
                   f"{_pct(*before['off'].get(kind, (0, 0)))}")
    out.append("An actor share near three quarters is normal: names do not repeat, exposures do. A share that falls two "
               "reviews in a row while KEV and home incidents do not means the model is steering research.")
    out += ["", "## Headline watch yield"] + yield_lines(watch_yield(store.entries, since, until))
    if got["no_vector"]:
        out.append(f"\nNo access vector stated by {len(got['no_vector'])} home incident(s): {', '.join(got['no_vector'])}")
    out += ["", f"## Moves since {origin}"] + [f"- {LABEL[k]}: {_moves(k, lists[k], now, name(k))}" for k in tm.ROW_KINDS if k in lists]
    stale = [f"{r['name']} (last {r['last_seen']})" for k in ("exposure", "actor") for r in now["rows"][k][: tm.TOP[k]]
             if until - cm.parse_ts(r["last_seen"] + "T00:00:00Z") > timedelta(days=tm.TREND_DAYS)]
    out.append(f"- in a top list with no new fact in {tm.TREND_DAYS} days: {', '.join(stale) or 'none'}")
    out += ["", "## CISA KEV against the product classes (vendor-product-days, a US-driven check and no target)"]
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
    print(f"threat_model: refused, {why}", file=sys.stderr)
    return 1


def _audit(run_id: str) -> str | None:
    return None if _AUDIT_RE.match(run_id or "") else f"only an audit writes state/threat_model.json, {run_id!r} is none"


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
    if tr.indicator(reason):  # prose about a threat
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
    print(f"snapshot {args.run_id}: landscape{_as_of(row)} from {row['entries']} entries, "
          f"{len(rows[-KEEP_SNAPSHOTS:])} kept, {len(pins)} pin(s), {len(state['pins']) - len(pins)} expired and removed")
    return 0


# ── the records: what agents write ──────────────────────────────────────────

def _now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def _find(rid: str) -> dict:
    recs, _ = tr.load()
    rec = next((r for r in recs if r.get("id") == rid), None)
    if rec is None:
        raise tr.Refused(f"no record {rid}")
    return rec


def _run_of(args) -> str:
    if not tr.RUN_RE.match(args.run_id or ""):
        raise tr.Refused(f"--run-id {args.run_id!r} is no intel fire's and no audit's")
    return args.run_id


def _cited(why: str, entry_ids) -> bool:
    m = _CITED_RE.search(why or "")
    return bool(m) and (not m.group(1) or m.group(1) in entry_ids)


def _valid(text: str, ctx: dict, now: datetime, path: Path | None = None) -> list:
    """The warnings of a record about to be written. An error refuses it."""
    found = tr.problems_of(tr.parse(text, path), ctx, now)
    errors = [p for p in found if not p.startswith("warning: ")]
    if errors:
        raise tr.Refused("; ".join(errors))
    return found


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _keys(entry: dict, ctx: dict, aliases: dict) -> dict:
    return tm.keys_of(entry, ctx["registry"], aliases, ctx["classes"], ctx["techniques"])


def _shows(rec: dict, entry: dict, ctx: dict, aliases: dict, home: str) -> list:
    """What an entry has of a scenario, or the watch term of an event it names."""
    if rec["type"] == "scenario":
        return tr.scenario_match(tr.resolved(rec, {}, ctx["registry"]), entry, _keys(entry, ctx, aliases), ctx["techniques"], home)
    return ["names it"] if tr.term_hits(rec, [entry]) else []


def _quote_problem(source: dict, run_id: str) -> str | None:
    """An event's dates come from a page this fire read: its quote stands there."""
    import findings_close as fc
    quote, url = str(source.get("quote") or ""), str(source.get("url") or "")
    if len(fc._skeleton(quote)) < 12:
        return f"{url}: add the verbatim passage that states the event and its dates as `quote`"
    bodies = fc._bodies(WORK / run_id, url)
    if not bodies:
        print(f"note: {url} is not in this fire's cache, so its quote was not compared")
        return None
    return None if fc._on_page(fc._skeleton(quote), bodies, url) else f"{url}: the page does not carry the quote"


def _twin(new: dict, recs: list, now: datetime) -> dict | None:
    """A live record that already says this: an event on the same days that
    shares a term or most title words, a scenario with the same matchers."""
    words = lambda r: {w for w in cm.slugify(r["title"]).split("-") if len(w) > 3}  # noqa: E731
    for r in recs:
        if r["type"] != new["type"] or tr.state(r, now) in ("retired", "past", "cancelled"):
            continue
        if r["type"] == "event":
            apart = tr.moment(r["ends"], end=True) < tr.moment(new["starts"]) or tr.moment(new["ends"], end=True) < tr.moment(r["starts"])
            terms = {str(x).lower() for x in r["watch_terms"]} & {str(x).lower() for x in new["watch_terms"]}
            shared = words(r) & words(new)
            if not apart and (terms or len(shared) * 2 >= max(1, min(len(words(r)), len(words(new))))):
                return r
        elif all(set(new[k]) <= set(r[k]) for k in ("actors", "vectors", "techniques", "product_classes", "tags")):
            return r
    return None


def cmd_add(args) -> int:
    run, now, ctx = _run_of(args), _now(), tr.context()
    rec = tr.parse(Path(args.file).read_text(encoding="utf-8"))
    if rec["type"] in ("pir", "rfi"):
        raise tr.Refused("requirements are the operator's to set: propose one in the retrospective instead")
    if rec["type"] not in tr.FOLDERS or not rec.get("title"):
        raise tr.Refused("the file needs `type: event` or `type: scenario` and a title")
    if tr.unknown(rec):
        raise tr.Refused(f"unknown field(s) {', '.join(tr.unknown(rec))}")
    slug = cm.slugify(str(rec["title"]))[:48].rstrip("-")
    if not rec.get("id"):
        rec["id"] = f"SCN-{slug}" if rec["type"] == "scenario" else f"EVT-{str(rec.get('starts') or '')[:4]}-{slug}"
    if not rec.get("review_by"):
        base = tr.moment(rec.get("ends")) if rec["type"] == "event" else now
        rec["review_by"] = f"{(base or now) + timedelta(days=tr.REVIEW_DAYS[rec['type']]):%Y-%m-%d}"
    rec["evidence"] = tr.standing(rec.get("evidence"), ctx["folded"])
    rec.update(origin="agent", created_by=run, created_at=f"{now:%Y-%m-%d}", status=tr.STATUS[rec["type"]][0],
               changes=[tr.change(now, run, "Created from the sources it cites.")])
    path = tr.DIR / tr.FOLDERS[rec["type"]] / f"{rec['id']}.md"
    text = tr.compose(rec)
    notes = _valid(text, ctx, now, path)
    if path.exists():
        raise tr.Refused(f"{rec['id']} exists: append evidence to it, or revise it")
    aliases, home = cm.product_alias_index(ctx["registry"]), tm.org_lens()["home_region"]
    if rec["type"] == "event":
        if tr.moment(rec["ends"], end=True) < now:
            raise tr.Refused("the event is over")
        for problem in filter(None, (_quote_problem(s, run) for s in rec["sources"])):
            raise tr.Refused(problem)
    else:
        for eid in rec["evidence"]:
            if not _shows(rec, ctx["entries"][eid], ctx, aliases, home):
                raise tr.Refused(f"{eid} does not show this scenario: it names none of its actors, and no vector or "
                                 "technique together with a product class")
    twin = _twin(rec, tr.readable(tr.load()[0]), now)
    if twin and not args.distinct:
        raise tr.Refused(f"{twin['id']} covers it ({twin['title']}): append to that one, or say with --distinct what differs")
    _write(path, text)
    print("\n".join([f"added {path.relative_to(tr.DIR.parent)}", *notes]))
    return 0


def cmd_revise(args) -> int:
    run, now, rec, ctx = _run_of(args), _now(), _find(args.id), tr.context()
    if rec["origin"] != "agent":
        raise tr.Refused(f"{args.id} is an operator's record: append evidence or an answer, or propose the change to the operator")
    if not _cited(args.why, ctx["entries"]):
        raise tr.Refused("--why must cite a URL or an existing entry id")
    new = tr.parse(Path(args.file).read_text(encoding="utf-8"))
    fixed = new["_given"] & {"id", "type", "origin", "created_at", "created_by", "status", *tr.APPEND_ONLY} - {
        k for k in ("id", "type") if new.get(k) == rec[k]}
    if fixed:
        raise tr.Refused(f"revise does not take {', '.join(sorted(fixed))}")
    if tr.unknown({**new, "type": rec["type"]}):
        raise tr.Refused(f"unknown field(s) {', '.join(tr.unknown({**new, 'type': rec['type']}))}")
    out = {**rec, **{k: new[k] for k in new["_given"]}, "body": new["body"] or rec["body"]}
    # named, so a merge can tell this change from a person's edit of the file
    moved = [k for k in [*tr.ORDER, "body"] if out.get(k) != rec.get(k)]
    if not moved:
        raise tr.Refused(f"nothing changes in {args.id}")
    out["changes"] = rec["changes"] + [tr.change(now, run, f"Revised {', '.join(moved)}: {args.why}")]
    text = tr.compose(out)
    notes = _valid(text, ctx, now, rec["_path"])
    if tr.tampered(rec["_text"], text):
        raise tr.Refused(tr.tampered(rec["_text"], text))
    _write(rec["_path"], text)
    print("\n".join([f"revised {args.id}", *notes]))
    return 0


def cmd_evidence(args) -> int:
    run, now, rec, ctx = _run_of(args), _now(), _find(args.id), tr.context()
    if rec["type"] not in ("event", "scenario"):
        raise tr.Refused(f"{args.id} takes no evidence: tag the entry with `requirements: [{args.id}]`"
                         + (" and write an answer" if rec["type"] == "rfi" else ""))
    have = tr.standing(rec["evidence"], ctx["folded"])
    ids = [i for i in tr.standing(args.entries, ctx["folded"]) if i not in have]
    unknown = [i for i in ids if i not in ctx["entries"]]
    if unknown:
        raise tr.Refused(f"no such entry: {', '.join(unknown)}")
    if not ids:
        print(f"{args.id}: nothing new")
        return 0
    aliases, home = cm.product_alias_index(ctx["registry"]), tm.org_lens()["home_region"]
    shown = {i: _shows(rec, ctx["entries"][i], ctx, aliases, home) for i in ids}
    loose = [i for i, what in shown.items() if not what]
    if loose and not args.why:
        raise tr.Refused(f"{', '.join(loose)} matches nothing the record names: say with --why how it shows it")
    note = "; ".join(f"{i} shows {', '.join(what)}" if what else i for i, what in shown.items())
    text = tr.append(rec["_text"], {"evidence": ids, "changes": [
        tr.change(now, run, f"Evidence: {note}." + (f" {args.why}" if args.why else ""))]})
    _valid(text, ctx, now, rec["_path"])
    _write(rec["_path"], text)
    print(f"{args.id}: {len(ids)} entr{'y' if len(ids) == 1 else 'ies'} added, {len(have) + len(ids)} in all")
    return 0


def cmd_answer(args) -> int:
    run, now, rec, ctx = _run_of(args), _now(), _find(args.id), tr.context()
    args.entries = tr.standing(args.entries, ctx["folded"])
    if rec["type"] != "rfi" or tr.state(rec, now) == "closed":
        raise tr.Refused(f"{args.id} is no open request" + (f" ({tr.state(rec, now)})" if rec["type"] == "rfi" else ""))
    stands = tr.current_answer(rec)
    if tr.state(rec, now) == "answered" and not args.why:
        raise tr.Refused(f"{args.id} is answered ({stands['at'][:10]}): correct that answer with --why and what is wrong with it")
    # a new statement takes the place of the one that stands, "nothing-found" only when it withdraws it
    replaced = stands["at"] if stands and (args.outcome != "nothing-found" or args.why) else None
    if replaced and replaced >= tr.stamp(now):
        raise tr.Refused("the answer it corrects is not a second old: run it again")
    last = rec["answers"][-1] if rec["answers"] else {}
    leads = [dict(zip(("title", "url"), (p.strip() for p in lead.rsplit("|", 1)))) for lead in args.lead]
    if not replaced and args.outcome == last.get("outcome") == "nothing-found" and tr.state(rec, now) == "open" and not leads \
            and now - tr.moment(last["at"]) < timedelta(days=REPEAT_DAYS):
        print(f"{args.id}: already says nothing-found ({last['at'][:10]}), nothing written")
        return 0
    answer = {"at": tr.stamp(now), "by": run, "outcome": args.outcome} | ({"supersedes": replaced} if replaced else {})
    answer |= {k: v for k, v in (("summary", " ".join((args.summary or "").split())), ("entries", list(dict.fromkeys(args.entries))),
                                 ("searched", " ".join((args.searched or "").split())), ("leads", leads)) if v}
    problems = tr.answer_problems(answer, ctx)
    if problems:
        raise tr.Refused("; ".join(problems))
    text = tr.append(rec["_text"], {"answers": [answer], "changes": [tr.change(
        now, run, f"Answer: {args.outcome}" + (f" from {len(args.entries)} entr{'y' if len(args.entries) == 1 else 'ies'}"
                                               if args.entries else "") + (f", replaces the one of {replaced}" if replaced else "") + "."
        + (f" {args.why}" if args.why else ""))]})
    _valid(text, ctx, now, rec["_path"])
    _write(rec["_path"], text)
    print(f"{args.id}: {args.outcome} recorded")
    untagged = [i for i in args.entries if ctx["entries"][i].get("run_id") == run
                and args.id not in (ctx["entries"][i].get("requirements") or [])]
    if untagged:
        print(f"add `requirements: [{args.id}]` to this fire's own {', '.join(untagged)}")
    return 0


def cmd_status(args) -> int:
    run, now, rec = _run_of(args), _now(), _find(args.id)
    if args.status not in tr.STATUS[rec["type"]] or (rec["type"] == "event" and args.status != "cancelled"):
        raise tr.Refused(f"an agent sets no {args.status!r} on a {rec['type']}")
    if args.status != "cancelled" and not _AUDIT_RE.match(run):
        raise tr.Refused("only an audit retires a record or brings one back")
    ids = {e["id"] for e in cm.collect_entries()}
    if not _cited(args.why, ids):
        raise tr.Refused("--why must cite a URL or an existing entry id")
    text = tr.append(tr.set_field(rec["_text"], "status", args.status),
                     {"changes": [tr.change(now, run, f"Status {args.status}: {args.why}")]})
    _write(rec["_path"], text)
    print(f"{args.id}: {args.status}")
    return 0


def cmd_confirm(args) -> int:
    run, now, rec = _run_of(args), _now(), _find(args.id)
    if not _AUDIT_RE.match(run):
        raise tr.Refused("only an audit confirms a record")
    until = tr.moment(args.review_by, end=True)
    if until is None or not now < until <= now + timedelta(days=366):
        raise tr.Refused(f"--review-by {args.review_by!r} must be a day in the coming year")
    text = tr.append(tr.set_field(rec["_text"], "review_by", args.review_by),
                     {"changes": [tr.change(now, run, f"Confirmed, next review by {args.review_by}: {args.why}")]})
    _write(rec["_path"], text)
    print(f"{args.id}: confirmed until {args.review_by}")
    return 0


def cmd_sweep(args) -> int:
    """What a date decided, written down once per record. Readers compute the
    state themselves, so a missed sweep changes nothing they see."""
    run, now = _run_of(args), _now()
    recs, broken = tr.load()
    out = [f"broken: {p}" for p in broken]
    for rec in recs:
        found = tr.problems_of(rec, now=now)
        errors = [p for p in found if not p.startswith("warning: ")]
        if errors:
            out.append(f"broken: {rec['_path'].name}: {'; '.join(errors)}")
            continue
        out += [f"{rec['id']}: {p.removeprefix('warning: ')}" for p in found if "has passed" in p]
        new = tr.state(rec, now)
        if new == rec["status"]:
            continue
        line = f"Now {new} by its date."
        if rec["origin"] == "agent":
            text = tr.append(tr.set_field(rec["_text"], "status", new), {"changes": [tr.change(now, run, line)]})
        elif new in ("past", "expired") and not any(c["summary"] == line for c in rec["changes"]):
            text = tr.append(rec["_text"], {"changes": [tr.change(now, run, line)]})
        else:
            continue
        _write(rec["_path"], text)
        out.append(f"{rec['id']}: {new}" + (", with no answer: record what was searched with `answer --outcome nothing-found`"
                                            if new == "expired" and not rec["answers"] else ""))
    print("\n".join(out) or f"{len(recs)} record(s), nothing to write")
    return 0


def _git(*argv) -> str | None:
    got = subprocess.run(["git", "-C", str(tr.DIR.parent), *argv], capture_output=True, text=True, check=False)
    return got.stdout if got.returncode == 0 else None


def record_problems(since_ref: str | None = None, ctx: dict | None = None, now: datetime | None = None) -> tuple:
    """(errors, warnings) over every record, what the gate and `check` print.
    With `since_ref` also what changed against that commit and may not."""
    recs, errors = tr.load()
    warnings, seen = [], {}
    ctx = tr.context() if ctx is None and recs else ctx
    for rec in recs:
        for p in tr.problems_of(rec, ctx, now or _now()):
            (warnings if p.startswith("warning: ") else errors).append(f"{rec['_path'].name}: {p.removeprefix('warning: ')}")
        if rec.get("id") in seen:
            errors.append(f"{rec['_path'].name}: id {rec['id']} is taken by {seen[rec['id']]}")
        seen[rec.get("id")] = rec["_path"].name
    if since_ref:
        listed = _git("ls-tree", "-r", "--name-only", since_ref, "--", tr.DIR.name)
        if listed is None:
            return errors + [f"{since_ref} is not readable, so no record was compared with it"], warnings
        for name in listed.splitlines():
            if name.count("/") != 2 or not name.endswith(".md"):
                continue
            path = tr.DIR.parent / name
            old, new = _git("show", f"{since_ref}:{name}"), path.read_text(encoding="utf-8") if path.is_file() else None
            try:
                why = None if old == new else tr.tampered(old, new)
            except ValueError:
                continue                    # a file that never parsed is reported above
            if why:
                errors.append(f"{path.name}: {why}")
    return errors, warnings


def cmd_check(args) -> int:
    errors, warnings = record_problems(args.since_ref)
    for line in errors:
        print(f"FAIL {line}")
    for line in warnings:
        print(f"WARN {line}")
    print(f"{len(tr.load()[0])} record(s), {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


TASK_NOTE = ("The organization's own questions for this domain, asked before anything else. Your sweep answers most of them: "
             "match what you read against them, then run one or two targeted searches for each that is still open. An item that "
             "answers one names it (`requirements: [<id>]`) and still stands on its own facts. A finding too thin for an item "
             "goes into your ledger notes as a lead, title and URL. A question asked for the first time may look back 30 days, and what "
             "lies before the window is a lead and no item. Every question leaves its id in your findings file: in an item's "
             "`requirements`, in the note of its lead, or as `<id>: nothing found, searched <what>`. One you did not get to is "
             "`<id>: not searched, <why>`. A question without a trace counts as printed, not as asked, and the next fire carries it again.")


ORG_NOTE = ("An `ORG-` line is your attack surface duty, with every name the organization configured: one batched check of what you already "
            "read against the list, then targeted searches for the names it did not touch, never one fetch a name. Read public "
            "reporting only: never contact or probe a system of the organization or of a supplier. Report the duty in "
            "`surface_sweep`, its `note` naming each `ORG-` id you worked. An item that ships because of a name carries `surface_match: [{}]` and no `requirements`.")


def task_section(domain: str, rows: list) -> str:
    """The section a slice carries, "" when its domain has no question."""
    mine = [t for t in rows if t["domain"] == domain]
    org = [ORG_NOTE.format('"product:<name>"' if domain == "S1" else '"supplier:<name>"')] if any(t["type"] == "org" for t in mine) else []
    return "\n".join(["## Threat model tasks", TASK_NOTE, *org, *(tr.task_line(t) for t in mine)]) + "\n" if mine else ""


def cmd_tasks(args) -> int:
    recs = records()
    rows = fire_tasks(args.run_id, recs)
    if not rows:
        print("no question is due")
        return 0
    entries = cm.collect_entries()
    for domain in tr.DOMAINS:
        mine = [t for t in rows if t["domain"] == domain]
        if mine:
            print("\n".join([f"{domain}:", *(tr.task_line(t) for t in mine)]))
    for t in rows:
        if t["printed"]:
            print(f"{t['key']}: printed {t['printed'][:10]} with no trace of a search in that fire's findings, so it is due again")
    for rec in recs:
        hits = tr.term_hits(rec, entries) if rec["type"] == "rfi" and rec["id"] in {t["id"] for t in rows} else []
        if hits:
            print(f"{rec['id']}: the store names its search terms in {', '.join(hits)}")
    return 0


def cmd_match(args) -> int:
    ctx, now = tr.context(), _now()
    ids = tr.standing(args.entries, ctx["folded"]) or [
        i for i, e in ctx["entries"].items() if args.run and args.run in [e.get("run_id"), *(u.get("run_id") for u in e.get("updates") or [])]]
    unknown = [i for i in ids if i not in ctx["entries"]]
    if unknown:
        raise tr.Refused(f"no such entry: {', '.join(unknown)}")
    aliases, home = cm.product_alias_index(ctx["registry"]), tm.org_lens()["home_region"]
    recs, lines = [r for r in records() if tr.live(r, now)], []
    for eid in sorted(ids):
        entry = ctx["entries"][eid]
        for rec in recs:
            shown = _shows(rec, entry, ctx, aliases, home)
            if not shown:
                continue
            if rec["type"] in ("pir", "rfi"):
                have, todo = rec["id"] in (entry.get("requirements") or []), f"`requirements: [{rec['id']}]` if it answers it"
            else:
                have, todo = eid in rec["evidence"], f"`evidence {rec['id']} {eid}` if it shows it"
            lines.append(f"{eid} → {rec['id']} ({', '.join(shown)}): " + ("recorded" if have else todo))
    print("\n".join(lines) or f"{len(ids)} entries, none matches a live record")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("build", help="the whole landscape")
    p.add_argument("--as-of", help="rebuild it as of a day (YYYY-MM-DD) or UTC timestamp")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("digest", help="the compact text a fire reads")
    p.add_argument("--run", metavar="RUN_ID", help="also write work/<run-id>/threat-model.md")
    p = sub.add_parser("names", help="the headline watch's names and why each is searched")
    p.add_argument("--run", metavar="RUN_ID", help="as that fire would choose them")
    p = sub.add_parser("review", help="the last snapshot against what then hit")
    p.add_argument("--since", help="start of the period (default: the last snapshot, else seven days)")
    p.add_argument("--as-of", help="end of the period (default: the store's latest fact)")
    p.add_argument("--kev-file", help="read the KEV catalogue from this file")
    p = sub.add_parser("snapshot", help="freeze the landscape's top lists (audit only)")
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
    p = sub.add_parser("hit-rate", help="what the model carried before it hit, week by week")
    p.add_argument("--weeks", type=int, default=HIT_WEEKS)
    p.add_argument("--as-of", help="end of the last week (default: the store's latest fact)")
    p = sub.add_parser("tasks", help="the questions each research domain of a fire gets")
    p.add_argument("run_id")
    p = sub.add_parser("match", help="which live records an entry answers or shows")
    p.add_argument("entries", nargs="*", metavar="ENTRY_ID")
    p.add_argument("--run", metavar="RUN_ID", help="every entry that run wrote or updated")
    p = sub.add_parser("check", help="validate every record")
    p.add_argument("--since-ref", help="also: no operator record was changed against this commit")
    p = sub.add_parser("sweep", help="write down what a date ended")
    p.add_argument("--run-id", required=True)
    p = sub.add_parser("add", help="add an event or a scenario from a file")
    p.add_argument("--file", required=True)
    p.add_argument("--distinct", help="why it is not the live record it resembles")
    p.add_argument("--run-id", required=True)
    p = sub.add_parser("revise", help="replace fields of an agent's record from a file")
    p.add_argument("id")
    p.add_argument("--file", required=True)
    p.add_argument("--why", required=True, help="what changed, citing a URL or an entry id")
    p.add_argument("--run-id", required=True)
    p = sub.add_parser("evidence", help="append entries to an event or a scenario")
    p.add_argument("id")
    p.add_argument("entries", nargs="+", metavar="ENTRY_ID")
    p.add_argument("--why", help="how an entry shows it that matches nothing the record names")
    p.add_argument("--run-id", required=True)
    p = sub.add_parser("answer", help="answer a request for information from entries")
    p.add_argument("id")
    p.add_argument("--outcome", choices=tr.OUTCOMES, required=True)
    p.add_argument("--summary", help="what the entries say, nothing more")
    p.add_argument("--entries", nargs="*", default=[], metavar="ENTRY_ID")
    p.add_argument("--searched", help="what was searched")
    p.add_argument("--why", help="what was wrong with the answer this one replaces")
    p.add_argument("--lead", action="append", default=[], metavar="'TITLE | URL'", help="a finding that became no entry")
    p.add_argument("--run-id", required=True)
    p = sub.add_parser("status", help="cancel an agent's event, retire a scenario (audit)")
    p.add_argument("id")
    p.add_argument("status")
    p.add_argument("--why", required=True, help="citing a URL or an entry id")
    p.add_argument("--run-id", required=True)
    p = sub.add_parser("confirm", help="keep an agent's record (audit only)")
    p.add_argument("id")
    p.add_argument("--review-by", required=True)
    p.add_argument("--why", required=True)
    p.add_argument("--run-id", required=True)
    args = ap.parse_args(argv)
    try:
        return globals()["cmd_" + args.cmd.replace("-", "_")](args)
    except tr.Refused as exc:
        return _refuse(str(exc))


if __name__ == "__main__":
    sys.exit(main())

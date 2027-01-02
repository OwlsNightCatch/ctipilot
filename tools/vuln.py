#!/usr/bin/env python3
"""The computed vulnerability layer: which public CVEs concern the products the organization runs.

    python3 tools/vuln.py update [--since DATE|all] [--no-vendor]  read what changed, compute, write state/vuln/
    python3 tools/vuln.py show [--all] [--json]             urgent rows, updates, questions, what it cannot see
    python3 tools/vuln.py explain <CVE> [product]           why this answer, with the evidence
    python3 tools/vuln.py check                             profile, naming table, rules, list of products and state are valid
    python3 tools/vuln.py rules                             the rules of config/vulnerability-rules.yaml as read, every word and every action
    python3 tools/vuln.py readback                          every tested rule against every stored record, at every fix, and every facts line against its own bytes
    python3 tools/vuln.py name "<free text>"                the one id of a product and its vendor, or ambiguous

    python3 tools/vuln.py stream <run-id> [--again]         six sources, a row for every CVE, the due findings and leads of a fire, also with an empty profile
    python3 tools/vuln.py due <run-id> <due-id> covered|wait|mismatch "<one line>"   why a due finding gets no entry in this fire
    python3 tools/vuln.py stream-drop <run-id> <lead-id> <reason> "<one line>"   why a lead is no finding
    python3 tools/vuln.py stream-close <run-id>             entries against both, writes state, history and rows, 1 if one is open
    python3 tools/vuln.py stream --review --since DATE      due findings and leads against entries, for the audit, reads only
    python3 tools/vuln.py watch [--paths]                   between two fires: what is new waits for the next one. --paths: the files it may write
    python3 tools/vuln.py status <CVE|GHSA>                 its row, its facts line, its status, the rule that raised it, the rule it meets now and what was decided, reads only
    python3 tools/vuln.py seed --days N [--resume]          the rows of the last weeks, once, without leads and findings
    python3 tools/vuln.py titles                            the titles of the rows on file again, from the CVE list as the last read saw it, nothing else
    python3 tools/vuln.py replay --days N [--end DATE] [--rules FILE] [--list FILE]   what the rules would have raised, writes nothing into the store

    python3 tools/vuln.py history <CVE>                     which fire raised or dropped it, why, and what brought it back, reads only
    python3 tools/vuln.py history <run-id>                  what this fire dropped, into state/cve_history.jsonl. `publish_run.py push` calls it
    python3 tools/vuln.py advisories <run-id>               the advisories a rule made, for the agent that writes them
    python3 tools/vuln.py advisory-wait <run-id> <id> "<what was tried>"   no page can be cited: no entry in this fire

The answers: `affected`, `fixed-installed` (a comparison with the record found the fix in place, and the record
does not say whether the vendor asks for more), `not-affected` (the vendor or a person says so), `cannot-tell`.
Computed from public records without a model, and not reviewed. It is no entry and no feed.
Products, versions and exposure come from `attack_surface` in config/org-profile.yaml, never
from a scan. Without a product there only the commands of the second block, `history`, `name`, `rules` and `check` have something to do.
`show`, `explain`, `check`, `rules`, `readback`, `status`, `history <CVE>` and `name` read only and use no network. Guide:
docs/vulnerability-layer.md. Answers: tools/vuln_engine.py. The rules stand in config/vulnerability-rules.yaml, their reader, the words and
the actions in tools/vuln_rules.py. Stream and watch: tools/vuln_stream.py. Rows: tools/vuln_rows.py. Facts beside the rows (state/cve_facts/): tools/vuln_facts.py. The list of well-known products: tools/vuln_known.py. History: tools/vuln_history.py. Sources: tools/vuln_sources.py, the vendors' lists
tools/vuln_vendor.py. Ids: tools/vuln_names.py with config/product-names.yaml.

For a trial VULN_ROOT names another folder for all that is written (work/, state/, .cache/), and VULN_PROFILE another profile.

Exit codes: 0 done, 1 the CVE list could not be read, `check` or `readback` found a problem or a lead or due finding has no
disposition, 2 usage, an invalid profile, another update is running, or a state file that cannot be read, which is
then kept as it is. `stream`, `watch` and `advisories` end with 0 whatever a source does.
"""
from __future__ import annotations

import argparse
import contextlib
import fcntl
import functools
import hashlib
import json
import os
import re
import sys
import time
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "site")]
import compose_prompts as cp  # noqa: E402
import vuln_engine as ve  # noqa: E402
import vuln_facts as vfa  # noqa: E402
import vuln_history as vh  # noqa: E402
import vuln_known as vk  # noqa: E402
import vuln_names as vn  # noqa: E402
import vuln_rows as vw  # noqa: E402
import vuln_rules as vr  # noqa: E402
import vuln_sources as vs  # noqa: E402
import vuln_stream as vt  # noqa: E402
import vuln_vendor as vv  # noqa: E402

OUT = Path(os.environ.get("VULN_ROOT") or ROOT)
TABLE, STATE, CACHE = ROOT / "config" / "product-names.yaml", OUT / "state" / "vuln", OUT / ".cache" / "vuln"
ALL = "1999-01-01"     # "from the first CVE record"
REPLAY_DAYS = 90       # the longest time a replay or a seed goes back
RULES = 4              # a higher number makes the next update read every record again
LOOKBACK = "all"       # how far back the first update of a product reads: "all" or days. Measured in docs/vulnerability-layer.md
WHOLE_DAYS = 400       # a longer look back takes the whole list in one transfer, which costs less than record by record
ESTATE_MAX = 300       # seconds a fire waits for the products of the profile. Red Hat's file alone takes about 30 to 60
STALE_HOURS = 48       # an older read of the CVE list clears nothing
TABLE_LISTS = ("cve", "parts", "other", "assigners", "corrected", "more_than_update", "aliases", "opencve", "cpe", "purl")
TABLE_KEYS = {"key", "name", "registry", "vendor", "bundles", "like", "scheme", "branch", "overlap", "default_affected", "redhat",
              "example", "note", "tested", "by_vendor", "list", *TABLE_LISTS}
OLD_FLAW = 365         # an exploited flaw published and listed by CISA longer ago is counted, not listed, unless a third party wrote its record
OLD_QUESTION = 365     # an open question about a flaw known for longer is shown as one line per product
NOTHING = ("No product is configured: no component of `attack_surface` in config/org-profile.yaml names a `product` or "
           "`names`. The vulnerability layer computes nothing. How to fill it: docs/vulnerability-layer.md")
HEAD = "Computed from public records, not reviewed."


class LayerError(RuntimeError):
    """Stops the command with exit 2."""


# --- the naming table and the profile ----------------------------------------

def load_table(path: Path = TABLE) -> dict[str, dict]:
    rows = cp.parse_yaml_subset(path.read_text(encoding="utf-8"), source=path.name).get("products") or []
    return {r.get("key") or f"row {i}": {**{k: [] for k in TABLE_LISTS}, **r} for i, r in enumerate(rows)}


def load_vendors(path: Path = TABLE) -> list[dict]:
    return cp.parse_yaml_subset(path.read_text(encoding="utf-8"), source=path.name).get("vendors") or []


def load_names(table: dict[str, dict]) -> vn.Names:
    import content_model as cm
    return vn.Names(table, load_vendors(), cm.load_registry())


def table_problems(table: dict[str, dict]) -> list[str]:
    out, seen = [], {}
    for key, r in table.items():
        def bad(text: str) -> None:
            out.append(f"product-names.yaml: {key}: {text}")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,79}", key):
            bad("`key` must be a slug")
        for k in set(r) - TABLE_KEYS:
            bad(f"unknown key {k!r}")
        if r.get("scheme") not in ve.SCHEMES:
            bad(f"scheme {r.get('scheme')!r} not in {list(ve.SCHEMES)}")
            continue
        if not re.fullmatch(r"[0-4]", str(r.get("branch") or "")):
            bad("`branch` must be 0 to 4")
        if not r["cve"] or not r["assigners"] or not r.get("name"):
            bad("needs `name`, `cve` and `assigners`")
        for line in r["cve"] + r["parts"] + r["other"]:
            if len(line.split(" | ")) != 3 or not vs.CVE_ID.fullmatch(line.split(" | ")[2]):
                bad(f'{line!r}: write "Vendor | Product | CVE that shows it"')
        for line in r["cve"]:
            if seen.setdefault(line.rsplit(" | ", 1)[0].lower(), key) != key:
                bad(f"{line!r} also names {seen[line.rsplit(' | ', 1)[0].lower()]}")
        for line in r["corrected"]:
            cve, fix, url = (line.split(" | ") + ["", ""])[:3]
            if not vs.CVE_ID.fullmatch(cve) or ve.parse(r["scheme"], fix) is None or not url.startswith("https://"):
                bad(f'{line!r}: write "CVE | fixed version | the vendor\'s advisory"')
        for line in r["more_than_update"]:
            cve, what, url = (line.split(" | ") + ["", ""])[:3]
            if not vs.CVE_ID.fullmatch(cve) or len(what) < 20 or not url.startswith("https://"):
                bad(f'{line!r}: write "CVE | what the vendor asks for besides the update | the vendor\'s advisory"')
        if r.get("list") and not vv.reader_of(r)[0]:
            bad(f"`list` {r['list']!r}: write \"reader | name in the file\", readers: {', '.join(vv.READERS)}")
        if r.get("by_vendor", "") not in ("", "no"):
            bad("`by_vendor` is \"no\" or absent")
        try:
            re.compile(r.get("like") or "")
        except re.error as exc:
            bad(f"`like` is no pattern: {exc}")
        if r.get("tested") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["tested"]):
            bad("`tested` must be a date or empty")
        if r.get("example") not in ve.SELF_MANAGED and not readable(r["scheme"], r.get("example") or ""):
            bad(f"its own example {r.get('example')!r} is not readable as {r['scheme']}")
    return out


def name_problems(table: dict[str, dict]) -> list[str]:
    """The table by itself, and its ids against the entity registry."""
    names = load_names(table)
    return table_problems(table) + vn.problems(table, list(names.vendors.values()), names.registry, (ROOT / "config" / "instance.yaml").is_file())


def readable(scheme: str, version: str) -> bool:
    if scheme in ("list", "words", "rpm"):
        return bool(version.strip())
    plain = re.sub(r"\s*hot-?patch$", "", version, flags=re.I)
    return ve.parse(scheme, plain) is not None or bool(ve._HOTFIX.search(version))


class Estate:
    """The products of the profile, each with its naming rule."""

    def __init__(self, profile: dict, table: dict[str, dict]):
        surface = profile["attack_surface"]
        self.policy = profile["vulnerability_layer"]
        self.rules: dict[str, dict] = {}
        self.components: list[dict] = []
        self.unnamed, self.unknown = [], []
        for c in self.policy.get("components") or surface["components"]:
            c = {"versions": [], **c}
            if c.get("names"):
                c["key"] = "own:" + re.sub(r"[^a-z0-9]+", "-", c["name"].lower()).strip("-")
                self.rules[c["key"]] = {**{k: [] for k in TABLE_LISTS}, **c["names"], "name": c["name"], "tested": ""}
            elif c.get("product") in table:
                c["key"] = c["product"]
                self.rules[c["key"]] = table[c["product"]]
            else:
                (self.unknown if c.get("product") else self.unnamed).append(c)
                continue
            self.components.append(c)

    def managed(self, key: str) -> bool:
        """Every component of this product updates itself or is hosted: only exploited flaws count."""
        return all(c["versions"] and c["versions"][0] in ve.SELF_MANAGED for c in self.components if c["key"] == key)

    def fingerprints(self) -> dict[str, str]:
        """What decides which records concern a product. A change means reading the window again."""
        part = lambda k, r: json.dumps([RULES, r["cve"], r["parts"], r["other"], r.get("like"), r["assigners"], self.managed(k), *([r["list"]] if r.get("list") else [])])  # noqa: E731
        return {k: hashlib.sha256(part(k, r).encode()).hexdigest()[:12] for k, r in sorted(self.rules.items())}


def load_estate() -> Estate:
    try:
        path = os.environ.get("VULN_PROFILE")
        return Estate(cp.load_surface(Path(path), layer=True) if path else cp.load_surface(layer=True), load_table())
    except cp.ProfileError as exc:
        raise LayerError(f"the profile is not valid: {exc}") from None


# --- state -------------------------------------------------------------------

class State:
    """state/vuln/: what the records said (`facts`), what followed from it (`answers`), how far
    was read (`cursor`). An answer can be computed again from the facts at any time."""

    def __init__(self, folder: Path = STATE):
        self.dir = folder
        try:
            self.cursor = json.loads((folder / "cursor.json").read_text(encoding="utf-8")) if (folder / "cursor.json").exists() else {}
            self.facts = {(f["cve"], f["product"]): f for f in self._lines("facts")}
            self.answers = {(a["cve"], a["component"]): a for a in self._lines("answers")}
            # product -> name nobody's rule matches -> [CVEs, the newest read, the exploited]
            self.names = json.loads((folder / "names.json").read_text(encoding="utf-8")) if (folder / "names.json").exists() else {}
        except (ValueError, KeyError, TypeError) as exc:
            raise LayerError(f"{folder} is damaged ({exc}). It holds only computed data: delete the folder and run the update") from None

    def _lines(self, name: str) -> list[dict]:
        f = self.dir / f"{name}.jsonl"
        return [json.loads(ln) for ln in f.read_text(encoding="utf-8").split("\n") if ln] if f.exists() else []

    def write(self) -> None:
        self.dir.mkdir(parents=True, exist_ok=True)
        dump = functools.partial(json.dumps, ensure_ascii=False, sort_keys=True)
        texts = {f"{n}.jsonl": "".join(dump(rows[k]) + "\n" for k in sorted(rows)) for n, rows in (("facts", self.facts), ("answers", self.answers))}
        for n, text in texts.items():
            if vs.carries_a_key(text):  # rare, so the rows are looked at one by one only then
                texts[n] = "".join(dump(vs.safe(json.loads(ln), 10 ** 6)) + "\n" for ln in text.split("\n") if ln)
        texts["names.json"] = dump(vs.safe(self.names, 10 ** 6), indent=1) + "\n"
        texts["cursor.json"] = dump(self.cursor, indent=1) + "\n"  # last: it says the others are complete
        for name, text in texts.items():
            tmp = self.dir / f"{name}.tmp"
            tmp.write_text(text, encoding="utf-8")
            tmp.replace(self.dir / name)


# --- update ------------------------------------------------------------------

class Net:
    """The outside world. A test hands in its own."""

    def __init__(self, cache: Path = CACHE):
        self.cve_list = vs.CveList(cache)
        self.kev, self.epss, self.redhat = vs.read_kev, vs.read_epss, vs.read_redhat
        self.oval, self.atlassian, self.paloalto = vv.read_oval, vv.read_atlassian, vv.read_paloalto


def _rows(rows: list[dict]) -> list[dict]:
    """The matched rows without what the engine does not read, each once."""
    out: dict[str, dict] = {}
    for r in rows:
        r = {k: v for k, v in r.items() if k != "platforms"}
        out.setdefault(json.dumps({k: v for k, v in r.items() if k != "at"}, sort_keys=True), r)
    return list(out.values())


_COMMON = set("""a and apache appliance center cisco core data edition enterprise for gateway hat microsoft oss red secure security server
software subscription system the version with""".split())


def _words(text, telling: bool = True) -> set[str]:
    return {w for w in re.findall(r"[a-z][a-z0-9-]+|\d+", ve.fold(text)) if not telling or w not in _COMMON and not re.fullmatch(r"\d{1,2}|\d{4,}", w)}


def _likeness(rule: dict, name: str) -> float:
    a, b = _words(rule.get("name"), False), _words(name.partition(" | ")[2], False)
    return len(a & b) / len(a | b)


def _related(rule: dict, name: str) -> bool:
    """Whether a name shares a telling word with the product: "Jira Server" does with Jira Software Data Center."""
    return bool(_words(rule.get("name")) & _words(name))


def _count_name(names: dict, name: str, cve: str, exploited: bool) -> None:
    row = names.setdefault(name, [0, "", []])
    row[0], row[1] = row[0] + 1, max(row[1], cve)
    if exploited and cve not in row[2]:
        row[2] = sorted([*row[2], cve])[-20:]


def read_records(estate: Estate, facts: dict, records, start: dict[str, str], kev: dict[str, str], others: dict | None = None, new=None, active: set | None = None) -> dict:
    """Folds records into `facts`, for each product those published from its `start` on. Returns
    the counts a reader has to know. `others` collects what the product's own assigner wrote about
    that no name rule matches, from the records in `new[product]`, or from all without that key. `active` collects the CVEs that CISA calls exploited."""
    count = {"records": 0, "nameless": 0, "unread": []}
    others, new = {} if others is None else others, new or {}
    authors = {k: {ve.fold(a) for a in r["assigners"]} for k, r in estate.rules.items()}
    first = min(start.values())

    @functools.lru_cache(maxsize=None)
    def interested(vendor, product) -> frozenset:
        probe = {"affected": [{"vendor": vendor, "product": product}]}
        fold = (ve.fold(vendor), ve.fold(product))
        return frozenset(k for k, r in estate.rules.items()
                         if ve.matches(probe, r) or any(ve._is(fold, ve.pair(p)) for p in r["parts"]))
    for cve, rec in records:
        mine = [(cve, p) for p in estate.rules if (cve, p) in facts]
        if rec is None:
            count["unread"].append(cve)
            for k in mine:
                facts[k]["unread"] = True
            continue
        count["records"] += 1
        if active is not None and (rec["ssvc"] or {}).get("exploitation") == "active":
            active.add(cve)
        found, nameless = {}, True
        if rec["state"] == "PUBLISHED":
            names = {(a.get("vendor"), a.get("product")) for a in rec["affected"]}
            nameless = all(ve.fold(p) in ("", "n/a", "unknown", "unspecified") for _, p in names)
            count["nameless"] += nameless and rec["published"] >= first
            keys = set(estate.rules) if nameless else {k for n in names for k in interested(*n)}
            found = {k: m for k in keys if (m := ve.matches(rec, estate.rules[k]))}
        for k in mine:  # withdrawn, or the author took the name out
            if k[1] not in found and facts[k]["match"] == "vendor-list" and rec["state"] == "PUBLISHED":
                f = facts[k]  # the vendor's list ties this CVE to the product, whatever the record names
                f.pop("unread", None)
                f.update({n: rec.get(n) for n in ("updated", "assigner", "title", "ssvc")}, kev=rec["kev"] or kev.get(cve) or "", cvss=[r for r in f["cvss"] if r[2:] == ["vendor"]] + rec["cvss"])
            elif k[1] not in found:
                del facts[k]
        listed = rec["kev"] or kev.get(cve) or ""
        for key, by in authors.items() if rec["state"] == "PUBLISHED" and not nameless else ():
            if key in found or ve.fold(rec["assigner"]) not in by or cve not in new.get(key, (cve,)) or rec["published"] < start[key] and listed < start[key]:
                continue
            known = [ve.pair(p) for p in estate.rules[key]["other"]]
            said = {f"{a.get('vendor')} | {a.get('product')}" for a in rec["affected"]
                    if not any(ve._is((ve.fold(a.get("vendor")), ve.fold(a.get("product"))), p) for p in known)}
            near = {n for n in said if _related(estate.rules[key], n)}
            for name in near or ({""} if said else ()):  # "" counts the CVEs that name something else entirely
                _count_name(others.setdefault(key, {}), name, cve, bool(listed) or (rec["ssvc"] or {}).get("exploitation") == "active")
        for key, (kind, rows, beside) in found.items():
            old = facts.get((cve, key))
            if old is None and rec["published"] < start[key] and listed < start[key]:
                continue
            if estate.managed(key) and not listed and (rec["ssvc"] or {}).get("exploitation") != "active":
                continue
            fact = {"cve": cve, "product": key, "match": kind, "affected": _rows(rows), "kev": listed,
                    **({"beside": [dict(t) for t in sorted({tuple(b.items()) for b in beside}, key=str)]} if beside else {}),
                    **{k: rec.get(k) for k in ("published", "updated", "assigner", "title", "ssvc", "cvss", "ref")},
                    **{k: rec[k] for k in vs.TEXT_FIELDS if rec.get(k)}}
            for k in ("list", "vendor_exploited"):
                if old and old.get(k):
                    fact[k] = old[k]
            if old and old.get("statement", {}).get("source") == "oval":
                fact["statement"] = old["statement"]  # read again below with the whole file
            elif old and old.get("statement"):
                fact["statement"] = {**old["statement"], "read": "" if old["updated"] != rec["updated"] else old["statement"]["read"]}
            facts[cve, key] = fact
    return count


def _statement_due(fact: dict, today: date) -> bool:
    """Red Hat's word is asked again daily while something is open, else weekly."""
    s = fact.get("statement")
    read = ve._day((s or {}).get("read"))
    return read is None or s["state"] == "unread" or (today - read).days >= (7 if s["state"] in ("fixed", "not-affected") else 1)


def vendor_source(rule: dict) -> str:
    """The name of a vendor's list among the sources of the cursor, one for each file."""
    kind, name = vv.reader_of(rule)
    return f"{kind} {name.partition('/')[0]}" if kind == "redhat-oval" else kind


def first_day(now: datetime, lookback: str | int = "") -> str:
    lookback = lookback or LOOKBACK
    return ALL if lookback == "all" else (now - timedelta(days=lookback)).strftime("%Y-%m-%d") if isinstance(lookback, int) else lookback


def update(estate: Estate, state: State, net, now: datetime, since: str = "", vendor: bool = True, entries=None, say=print) -> int:
    own_rules(estate)  # before minutes of reading that nobody could use
    cur, stamp, code = state.cursor, now.strftime("%Y-%m-%dT%H:%MZ"), 0
    prints, had = estate.fingerprints(), cur.get("from") or {}
    start = {k: min(had.get(k) or first_day(now, since), first_day(now, since) if since else "9999") for k in prints}
    # New products, products whose names changed, and an earlier start read their whole window.
    late = [k for k, v in prints.items() if cur.get("rules", {}).get(k) != v or start[k] != had.get(k)]
    floor = min((start[k] for k in late), default="")
    lists_of = {vendor_source(r) for r in estate.rules.values() if vv.reader_of(r)[0]}
    sources = {k: dict(cur.get("sources", {}).get(k) or {"read": "", "error": ""}) for k in ("cve-list", "kev", "epss", *sorted(lists_of))}

    kev: dict[str, str] = {}
    kev_since = str(sources["kev"].get("read") or "")[:10]  # a listing that came while the catalogue was down
    try:
        kev = net.kev()
        sources["kev"] = {"read": stamp, "error": ""}
    except vs.SourceError as exc:
        sources["kev"]["error"] = str(exc)[:200]

    facts = {k: dict(f) for k, f in state.facts.items() if k[1] in prints}
    names = {k: json.loads(json.dumps(v)) for k, v in state.names.items() if k in prints and k not in late}
    last, lists = str(cur.get("commit_date") or "")[:10], net.cve_list
    whole = bool(floor) and floor < first_day(now, WHOLE_DAYS)
    try:
        if floor:
            say(f"Reading {'the whole CVE list once' if whole else f'the CVE records since {floor} once'} for {len(late)} products. This takes some minutes")
        lists.refresh(whole)
        if whole:
            blobs = lists.all()
        else:
            blobs = lists.changed(lists.state_of(floor), added=True) if floor else {}
            blobs.update(lists.changed(lists.base(cur["commit"], last)) if cur.get("commit") else {})
        added = set(lists.changed(lists.base(cur["commit"], last), added=True)) if cur.get("commit") and len(late) < len(prints) else set()
        extra = [c for c, day in kev.items() if day >= min(floor or last, kev_since or "9999")] + list(cur.get("unread") or [])
        extra = sorted({c for c in extra if c not in blobs})
        blobs.update(lists.blobs(extra) if extra else {})
        active: set[str] = set()
        got = read_records(estate, facts, lists.records(blobs), start, kev, names, {k: added for k in prints if k not in late}, active)
        if len(got["unread"]) > max(20, got["records"]):  # a few broken files are a hole, most of them are an outage
            raise vs.SourceError(f"{len(got['unread'])} of {len(blobs)} changed records could not be read")
        sources["cve-list"] = {"read": stamp, "error": ""}
        cur = {"from": start, "commit": lists.commit, "commit_date": lists.date, "rules": prints, "unread": sorted(got["unread"]),
               "nameless": got["nameless"] + (0 if floor else cur.get("nameless", 0))}
        cur["vendor"] = dict(state.cursor.get("vendor") or {})
        for key in (k for k, r in estate.rules.items() if vendor and vv.reader_of(r)[0]):
            source = vendor_source(estate.rules[key])
            try:
                cur["vendor"][key] = vv.attach(key, estate.rules[key], [c for c in estate.components if c["key"] == key], facts, lambda ids: lists.records(lists.blobs(ids)), active, start[key], kev,
                                               {} if key in late else cur["vendor"].get(key) or {}, CACHE / "vendor", now, net)
                sources[source] = {"read": stamp, "error": ""}
            except vs.SourceError as exc:  # the old statements stay, and they clear nothing once they are old
                sources[source]["error"] = str(exc)[:200]
        cur["vendor"] = {k: v for k, v in cur["vendor"].items() if k in prints}
        lists.tidy()
        state.facts, state.names = facts, names
        say(f"CVE list: {len(blobs)} records read, {len(got['unread'])} not readable, "
            f"{len(facts)} rows kept for {len(prints)} products")
    except vs.SourceError as exc:
        sources["cve-list"]["error"], code = str(exc)[:200], 1
        say(f"The CVE list could not be read, nothing new was computed: {exc}")

    for f in state.facts.values():  # a listing is never taken back because the catalogue is down
        f["kev"] = kev.get(f["cve"]) or f.get("kev") or ("" if kev else None)
    if vendor:
        for key, rule in estate.rules.items():
            due = sorted(c for (c, k), f in state.facts.items() if k == key and rule.get("redhat") and vv.reader_of(rule)[0] != "redhat-oval" and f["match"] == "name" and _statement_due(f, now.date()))
            for cve, said in (net.redhat(due, rule["redhat"]) if due else {}).items():
                old = state.facts[cve, key].get("statement")
                if said["state"] == "unread" and old and old["state"] in ("open", "investigating"):
                    said = old  # bad news stays until the vendor takes it back
                state.facts[cve, key]["statement"] = said
        silent = sum((f.get("statement") or {}).get("state") == "unread" for f in state.facts.values())
        if silent:
            say(f"Red Hat did not answer for {silent} CVEs, those rows stay open")
    try:
        day, scores = net.epss()
        ids = {c for c, _ in state.facts}
        sources["epss"] = {"read": stamp, "error": "", "date": day}
        state.dir.mkdir(parents=True, exist_ok=True)
        CACHE.mkdir(parents=True, exist_ok=True)
        (CACHE / "epss.json").write_text(json.dumps({"date": day, "scores": {c: s for c, s in scores.items() if c in ids}}), encoding="utf-8")
    except vs.SourceError as exc:
        sources["epss"]["error"] = str(exc)[:200]
    state.cursor = {"schema": 1, **cur, "sources": sources, "tried": stamp}

    changed = 0
    before, state.answers = state.answers, {}
    for r in compute(estate, state, now, entries):
        row = {k: r[k] for k in ("cve", "component", "product", "answer", "vex_status", "reason", "fix", "class", "deadline")}
        old = before.get((r["cve"], r["component"])) or {}
        same = all(old.get(k) == row[k] for k in ("answer", "fix", "class"))
        changed += not same
        state.answers[r["cve"], r["component"]] = {**row, "since": old["since"] if same else stamp[:10]}
    state.write()
    advise(estate, state, now, entries)
    for name, s in sources.items():
        if s["error"] and name != "cve-list":
            say(f"{name} could not be read: {s['error']}")
    say(f"{len(state.answers)} answers, {changed} new or changed. See them: python3 tools/vuln.py show")
    return code


# --- the answers -------------------------------------------------------------

def store_entries() -> dict[str, list[tuple[str, bool]]]:
    """{CVE id: [(entry id, whether the entry says exploited)]} of the published entries."""
    import content_model as cm
    out = defaultdict(list)
    for e in cm.collect_entries():
        for c in e.get("cves") or []:
            if isinstance(c, dict) and c.get("id"):
                out[c["id"]].append((e["id"], "exploited" in (c.get("status") or [])))
    return out


def list_error(state: State, now: datetime) -> str:
    """Why the CVE list cannot clear anything now, or ""."""
    s = state.cursor.get("sources", {}).get("cve-list") or {}
    if s.get("error"):
        return f"the last read failed ({s['error']})"
    if not s.get("read"):
        return "it was never read"
    hours = (now - datetime.strptime(s["read"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc)).total_seconds() / 3600
    return f"the last read is {hours:.0f} hours old" if hours > STALE_HOURS else ""


def own_rules(estate: Estate) -> list[dict]:
    """The rules about products of `attack_surface`. A file that cannot be read stops the command: there are no other rules."""
    try:
        return vr.effective(estate.policy)
    except (ValueError, OSError) as exc:
        raise LayerError(str(exc)) from None


def compute(estate: Estate, state: State, now: datetime, entries=None) -> list[dict]:
    """Every row, from the stored facts, the rules and the profile as they stand now."""
    entries, ok, out = entries or {}, not list_error(state, now), []
    rules, epss = own_rules(estate), _epss()["scores"]
    for c in estate.components:
        for (cve, key), f in state.facts.items():
            if key != c["key"]:
                continue
            covered = entries.get(cve) or []
            r = ve.evaluate(f, c, estate.rules[key], now.date(), answers=estate.policy["answers"], policy=estate.policy,
                            sources_ok=ok, entry_exploited=any(x for _, x in covered))
            known = max(f["published"], f.get("kev") or "", f.get("vendor_since") or "")
            r["outcome"], r["rule"] = vr.decide(r, vr.facts_of(r, f, c, estate.rules[key], now.date(), epss), rules)
            if r["outcome"] in ("advisory", "analyse") and r["answer"] in vr.OPEN:
                r["class"] = "urgent"
            out.append({**r, "title": f["title"], "published": f["published"], "entries": [e for e, _ in covered],
                        "known_since": max(known, (f.get("statement") or {}).get("last") or "") if r["reason"] == "errata-installed" else known,
                        "old_question": r["answer"] == "cannot-tell" and known < (now - timedelta(days=OLD_QUESTION)).strftime("%Y-%m-%d")})
    return sorted(out, key=lambda r: (r["component"], r["cve"]))


def target(r: dict) -> str:
    """The update that closes a row. Errata of a distribution come with one full update."""
    if r["reason"] == "erratum-after-patch-date":
        return "a full update"
    return r["fix"] or "no fix named"


def _highest(group: list[dict], fixes: list[str], estate: Estate, state: State, today: date) -> str:
    """The fix that closes every row of one configured version. With hotfixes a higher release can lack a fix
    a lower one has (11.1.16-h2 and 11.1.13-h19), so there the target is asked against every record."""
    c = next(c for c in estate.components if c["name"] == group[0]["component"])
    rule = estate.rules[c["key"]]
    order = lambda text: (ve._pad(ve.parse(rule["scheme"], text.removeprefix("after ")), (0,) * 6)[0], text.startswith("after "))  # noqa: E731
    best = max(fixes, key=order)
    for _ in range(20 if rule["scheme"] == "panos" else 0):
        still = [ve.compute(state.facts[r["cve"], r["product"]], {**c, "versions": [best]}, rule, today) for r in group]
        higher = [g[3] for g in still if g[0] == "affected" and g[3] and order(g[3]) > order(best)]
        if not higher:
            break
        best = max(higher, key=order)
    return best


def tasks(rows: list[dict], estate: Estate, state: State, today: date) -> list[dict]:
    """Affected rows that no rule ignores as updates to install, one for each configured version (and branch of the fix), to
    the highest fix. A component with two versions gets the update of each."""
    groups = defaultdict(list)
    for r in rows:
        if r["answer"] != "affected" or r["outcome"] == "ignore":
            continue
        rule = estate.rules[r["product"]]
        for v in [v for v in r["versions"] if v["answer"] == "affected"] or [{"version": "", "reason": r["reason"], "fix": r["fix"]}]:
            to = target(v)
            at = ve.parse(rule["scheme"], to.removeprefix("after ")) if v["fix"] == to else None
            groups[r["component"], v["version"], ("branch", at[:int(rule["branch"])]) if at else to, v["reason"] == "no-fix-if-installed"].append((r, v["fix"]))
    out = []
    for (c, version, t, if_installed), g in groups.items():
        of = [r for r, _ in g]
        out.append({"component": c, "version": version, "target": _highest(of, [f for _, f in g], estate, state, today) if isinstance(t, tuple) else t,
                    "if_installed": if_installed, "cves": [r["cve"] for r in of],
                    "more_than_update": [r["cve"] for r in of if ve.more_than_update(r["cve"], estate.rules[r["product"]])[0]],
                    "urgent": sum(r["class"] == "urgent" for r in of), "exploited": sum(r["severity"]["exploited"] is True for r in of),
                    "deadline": min((r["deadline"] for r in of), key=ve.DEADLINES.index)})
    return sorted(out, key=lambda t: (-t["urgent"], ve.DEADLINES.index(t["deadline"]), -len(t["cves"]), t["component"], t["version"], t["target"]))


def kept_advisories(where: Path | None = None) -> list[dict]:
    """state/vuln/advisories.json, [] without one. A damaged file is never the same as no advisories."""
    path = (where or STATE) / "advisories.json"
    if not path.exists():
        return []
    rows = vt._json(path, None)
    if not isinstance(rows, list) or not all(isinstance(a, dict) and isinstance(a.get("id"), str) and isinstance(a.get("computed_at"), str) and isinstance(a.get("wait"), dict | None)
                                             and {"component", "version", "update"} <= set(a) and isinstance(a.get("cves"), list)
                                             and all(isinstance(c, dict) and isinstance(c.get("id"), str) and "exploited" in c for c in a["cves"]) for a in rows):
        raise LayerError("state/vuln/advisories.json is damaged, so nobody knows which advisories there are. This is not the same as none. Compute it anew: python3 tools/vuln.py update")
    return rows


def goal(a: dict) -> str:
    """The update of an advisory in words. "No fix named" would be false when a record names one in its text."""
    return a["update"] or ("no fix in the version ranges, the record's own text on it is quoted in the advisory" if any(c.get("solutions") for c in a["cves"]) else "no fix named")


def advise(estate: Estate, state: State, now: datetime, entries, write: bool = True) -> list[dict]:
    """The computed advisories of now, one for each component and update. `update` writes them for the site and the fire.
    A text that waits for a source keeps its note as long as the advisory has the same id."""
    rows = compute(estate, state, now, entries)
    out = vr.advisories(rows, tasks(rows, estate, state, now.date()), estate, state.facts, now.strftime("%Y-%m-%dT%H:%MZ"))
    kept = []
    try:
        kept = kept_advisories(state.dir)
    except LayerError:  # this call repairs it
        print("vuln: state/vuln/advisories.json was damaged and is computed anew. What an earlier fire noted on a waiting advisory is gone", file=sys.stderr)
    had = {a["id"]: a for a in kept}
    names = vn.Names(estate.rules, load_vendors(), {})
    for a in out:
        rule = estate.rules[next(c["key"] for c in estate.components if c["name"] == a["component"])]
        a.update(vendor_cpe=(names.vendors.get(rule.get("vendor") or "") or {}).get("cpe"), cpe=list(rule.get("cpe") or []), purl=list(rule.get("purl") or []),
                 **{k: had[a["id"]].get(k) for k in ("entry", "wait") if a["id"] in had})
    if write:
        vt._write(state.dir / "advisories.json", out)
    return out


def left_over(estate: Estate) -> str:
    """What to say when state/vuln/ still has advisories of products the profile no longer names, else ""."""
    names = {c["name"] for c in estate.components}
    try:
        old = [a for a in kept_advisories() if a["component"] not in names]
    except LayerError as exc:
        return str(exc) if names else "state/vuln/ still holds a damaged advisories.json of an earlier profile"
    if not old:
        return ""
    return f"state/vuln/ still holds {len(old)} advisories of products the profile no longer names ({some(sorted({a['component'] for a in old}), 5)}). They are not current and are not listed." \
        + ("" if names else " The folder holds only computed data and can go: git rm -r state/vuln")


def product_ids():
    """A function from an affected product's name to its id in the registry, each name looked up once."""
    names = load_names(load_table())
    return functools.lru_cache(None)(lambda label: names.resolve(label)["product_id"])


def advisories_command(run_id: str, entries: list[dict], say=print, estate: Estate | None = None) -> int:
    """work/<run-id>/advisories.json: every advisory of the layer with where its text goes. Nothing is computed again.
    `estate`: only the products it names now count."""
    if estate and (text := left_over(estate)):
        say(text)
    kept = [] if estate and not estate.components else [a for a in kept_advisories() if not estate or a["component"] in {c["name"] for c in estate.components}]
    if not kept:
        say("no advisories")
        return 0
    rows = vr.placed(kept, entries, {a["id"]: a["wait"] for a in kept if a.get("wait")}, product_ids())
    vt._write(OUT / "work" / run_id / "advisories.json", {"computed_at": max(a["computed_at"] for a in rows), "advisories": rows})
    for a in rows:
        ids = [c["id"] for c in a["cves"]]
        say(line(f"{a['id']}  {a['state']}  {a['component']} {a['version'] or ''} -> {goal(a)}: {some(ids, 6)}"
                 + (f"  entry {a['entry']}" if a["entry"] else "")
                 + (f"  held by {', '.join(sorted(set(a['held_by'].values())))}" if a["held_by"] and not a["entry"] else "") + (f"  references {', '.join(a['references'])}" if a["references"] and not a["entry"] else "") + (f"  waits since {a['wait']['run']}: {a['wait']['tried']}" if a["wait"] else ""), 400))
    return 0


def advisory_wait(run_id: str, adv: str, tried: str, now: datetime, say=print) -> int:
    work, kept = OUT / "work" / run_id / "advisories.json", kept_advisories()
    doc = vt._json(work, None) if work.exists() else {"advisories": []}
    if not isinstance(doc, dict) or not isinstance(doc.get("advisories"), list) or not all(isinstance(a, dict) and a.get("id") for a in doc["advisories"]):
        raise LayerError(f"work/{run_id}/advisories.json is damaged. Write it anew: python3 tools/vuln.py advisories {run_id}")
    mine = [a for a in doc["advisories"] if a["id"] == adv]
    if not mine or not tried.strip():
        say(f"{adv} is no advisory of this fire. `vuln.py advisories {run_id}` lists them" if tried.strip() else "one line must say what was tried")
        return 2
    wait = {"run": run_id, "at": now.strftime("%Y-%m-%dT%H:%MZ"), "tried": vs.plain(" ".join(tried.split()), 300)}
    for a in [*mine, *(a for a in kept if a["id"] == adv)]:
        a["wait"] = wait
    mine[0]["state"] = "waiting"
    vt._write(work, doc)
    vt._write(STATE / "advisories.json", kept)
    say(f"{adv} waits. The next fire lists it again")
    return 0


def link_advisories(entries: list[dict], estate: Estate | None = None) -> None:
    """The entry that carries the text of each advisory, into state/vuln/advisories.json for the site. Advisories of
    products that `estate` no longer names leave the file: the site would show them as current."""
    kept = kept_advisories()
    if estate and (text := left_over(estate)):
        print(f"{text} Taken out of state/vuln/advisories.json")
        kept = [a for a in kept if a["component"] in {c["name"] for c in estate.components}]
        vt._write(STATE / "advisories.json", kept)
    if kept:
        rows = {a["id"]: a for a in vr.placed(kept, entries, {})}
        vt._write(STATE / "advisories.json", [{**a, "entry": rows[a["id"]]["entry"], **({"wait": None} if rows[a["id"]]["state"] == "written" else {})} for a in kept])


def to_confirm(rows: list[dict], estate: Estate, today: date) -> list[dict]:
    """Exploited flaws that only a comparison cleared, by product, the newest first. `older`: the vendor
    itself wrote the record, and its publication and the KEV listing are both more than a year old (for a Linux
    package the last erratum as well). A new fix for an old flaw is not seen: no field of the record states it."""
    groups, limit = defaultdict(lambda: ([], [])), (today - timedelta(days=OLD_FLAW)).isoformat()
    for r in sorted((r for r in rows if r["confirm"]), key=lambda r: (r["published"], r["cve"]), reverse=True):
        groups[r["component"]][r["known_since"] <= limit and estate.rules[r["product"]].get("by_vendor") != "no"].append(r["cve"])
    return [{"component": c, "cves": new, "older": old} for c, (new, old) in sorted(groups.items())]


def questions(rows: list[dict]) -> list[dict]:
    groups = defaultdict(list)
    for r in rows:
        if r["class"] == "question" and not r["old_question"] and r["outcome"] != "ignore" and r["reason"] not in ("name-unconfirmed", *ve.SELF_MANAGED.values()):
            groups[r["component"], r["reason"]].append(r)
    return [{"component": c, "reason": w, "means": ve.REASONS[w][1], "cves": [r["cve"] for r in g]}
            for (c, w), g in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0]))]


def older_questions(rows: list[dict]) -> list[dict]:
    """Open questions about flaws known for more than a year, one row per product. The exploited come first."""
    groups = defaultdict(list)
    for r in rows:
        if r["old_question"]:
            groups[r["component"]].append(r)
    out = [{"component": c, "cves": [r["cve"] for r in g], "exploited": [r["cve"] for r in g if r["severity"]["exploited"]],
            "more_than_update": [r["cve"] for r in g if r["reason"] == "more-than-update"],
            "reasons": dict(Counter(r["reason"] for r in g).most_common())} for c, g in groups.items()]
    return sorted(out, key=lambda q: (-len(q["exploited"]), -len(q["cves"]), q["component"]))


def computed_from(estate: Estate, state: State, key: str) -> str:
    """The day the computed CVE records of a product start, ALL, or "" before its first update."""
    if state.cursor.get("rules", {}).get(key) != estate.fingerprints()[key]:
        return ""
    return state.cursor["from"][key]


def vendor_hole(name: str, s: dict) -> list[str]:
    if s.get("read") and not s.get("error"):
        return []
    return [f"The vendor's own list for {name} could not be read, last good read {s.get('read') or 'never'}: flaws that only it ties to the product may be missing"
            + (f" ({s['error']})" if s.get("error") else "")]


def vendor_holes(estate: Estate, state: State) -> list[str]:
    kept = state.cursor.get("sources") or {}
    return [h for c in {c["key"]: c for c in estate.components if vv.reader_of(estate.rules[c["key"]])[0]}.values()
            for h in vendor_hole(c["name"], kept.get(vendor_source(estate.rules[c["key"]])) or {})]


def holes(estate: Estate, state: State, rows: list[dict], now: datetime) -> list[str]:
    """What the layer knows it does not see. Shown every time, never only on request."""
    cur, out = state.cursor, []
    error = list_error(state, now)
    if error:
        out.append(f"THE CVE LIST: {error}. New flaws are missing and no row is cleared. Run the update")
    for name, what in (("kev", "exploitation known to CISA may be missing"), ("epss", "no EPSS scores")):
        s = cur.get("sources", {}).get(name) or {}
        if s.get("error"):
            out.append(f"{name.upper()} could not be read, last good read {s.get('read') or 'never'}: {what}")
    for c in {c["key"]: c for c in estate.components if vv.reader_of(estate.rules[c["key"]])[0]}.values():
        s, had = cur.get("sources", {}).get(vendor_source(estate.rules[c["key"]])) or {}, (cur.get("vendor") or {}).get(c["key"]) or {}
        out += vendor_hole(c["name"], s)
        if had.get("left_out"):
            out.append(f"{c['name']}: flaws that only Red Hat's file names and that stand in no list here, by its state: "
                       + ", ".join(f"{w} {n}" for w, n in had["left_out"].items()) + ". They are rated low or moderate, or the last full update has the fix")
    since = defaultdict(list)
    for c in estate.components:
        since[computed_from(estate, state, c["key"])].append(c["name"])
    for day, names in sorted(since.items()):
        if day == "":
            out.append(f"Not computed yet, added or renamed after the last update: {', '.join(names)}")
        elif day != ALL:
            out.append(f"Computed from {day}, older CVE records not computed: {', '.join(names)}. Read them with: update --since all")
    if estate.unknown:
        out.append("Product key not in config/product-names.yaml, not monitored: " + ", ".join(f"{c['name']} ({c['product']})" for c in estate.unknown))
    if estate.unnamed:
        out.append(f"{len(estate.unnamed)} components without a product key, not monitored: "
                   + ", ".join(c.get("name") or f"class {c['class']}" for c in estate.unnamed[:12]))
    missing = [c["name"] for c in estate.components if not c["versions"] and estate.rules[c["key"]]["scheme"] != "rpm"]
    if missing:
        out.append(f"No version stated, nothing can be decided: {', '.join(missing)}")
    old = [f"{c['name']} ({c['version_as_of']})" for c in estate.components
           if c.get("version_as_of") and c["version_as_of"] < (now.date() - timedelta(days=ve.NOTE_DAYS)).isoformat()]
    if old:
        out.append(f"Version checked more than {ve.NOTE_DAYS} days ago: {', '.join(old)}")
    managed = [c["name"] for c in estate.components if c["versions"] and c["versions"][0] in ve.SELF_MANAGED]
    if managed:
        out.append(f"Updated by themselves or by a provider, only exploited flaws are shown: {', '.join(managed)}")
    untested = sorted({c["name"] for c in estate.components if not estate.rules[c["key"]].get("tested") and c["name"] not in managed})
    if untested:
        out.append(f"No tested version rule, so a version that looks fixed stays a question (rule-untested): {', '.join(untested)}")
    form = Counter(r["component"] for r in rows if r["reason"] in
                   ("version-form", "single-versions", "list-without-ranges", "range-broken", "scheme-changed", "ranges-overlap", "bound-short"))
    if form:
        out.append("CVEs whose record has no usable range: " + ", ".join(f"{c} {n}" for c, n in form.most_common()))
    like = defaultdict(Counter)
    for r in rows:
        if r["reason"] == "name-unconfirmed":
            like[r["component"]][r["detail"]] += 1
    for c, seen in sorted(like.items()):
        out.append(f"Name not confirmed, is this {c}? {seen.total()} CVEs under {len(seen)} names, most often "
                   + ", ".join(f"{name} ({n})" for name, n in seen.most_common(3)))
    for c in {c["key"]: c for c in estate.components}.values():
        seen = {n: v for n, v in (state.names.get(c["key"]) or {}).items() if n}
        if seen:
            order = sorted(seen.items(), key=lambda kv: (-_likeness(estate.rules[c["key"]], kv[0]), -len(kv[1][2]), -kv[1][0], kv[0]))
            hot = {x for _, v in order for x in v[2]}
            out.append(f"No name rule for {len(seen)} names by the author of {c['name']}'s records ({', '.join(estate.rules[c['key']]['assigners'])}), is one of them yours? "
                       + (f"{len(hot)} exploited CVEs among them. " if hot else "") + ", ".join(f"{n} ({v[0]}, newest {v[1]})" for n, v in order[:4]))
    if cur.get("unread"):
        out.append(f"{len(cur['unread'])} changed records could not be read, tried again next time: {', '.join(cur['unread'][:5])}")
    if cur.get("nameless"):
        out.append(f"{cur['nameless']} of the records read name no product at all. They count only when their text names yours")
    bundles = {estate.rules[c["key"]]["bundles"]: c["name"] for c in estate.components if estate.rules[c["key"]].get("bundles")}
    if bundles:
        out.append("Only flaws whose record names the product, and these ship other software: " + ", ".join(f"{name} ({what})" for what, name in bundles.items()))
    bare = Counter("score" if not ve.score(state.facts[r["cve"], r["product"]]) else "cisa" for r in rows if r["answer"] in vr.OPEN and not r["old_question"]
                   and (not ve.score(state.facts[r["cve"], r["product"]]) or r["severity"]["basis"] != "cisa"))
    if bare["score"]:
        out.append(f"No score yet for {bare['score']} open rows: no rule with cvss takes them")
    if bare["cisa"]:
        out.append(f"CISA has not assessed {bare['cisa']} open rows: automatable and full control come from the vector, a proof of concept is unknown")
    ignored = sum(r["outcome"] == "ignore" and r["answer"] in vr.OPEN for r in rows)
    if ignored:
        out.append(f"Set aside by an ignore rule: {ignored} rows")
    out.append("Never seen here: flaws without a CVE id, products missing from the profile, parts inside products. The entries cover some of them")
    return out


# --- output ------------------------------------------------------------------

def line(text: str, width: int = 220) -> str:
    text = re.sub(r"[\x00-\x1f\x7f-\x9f]+", " ", text)
    return text if len(text) <= width else text[:width - 1] + "…"


def _epss() -> dict:
    with contextlib.suppress(OSError, ValueError):
        return json.loads((CACHE / "epss.json").read_text(encoding="utf-8"))
    return {"date": "", "scores": {}}


def some(cves: list[str], n: int = 4) -> str:
    return ", ".join(cves[:n]) + (f" and {len(cves) - n} more" if len(cves) > n else "")


def show(estate: Estate, state: State, now: datetime, entries, all_: bool = False, as_json: bool = False) -> str:
    rows = compute(estate, state, now, entries)
    urgent = sorted((r for r in rows if r["class"] == "urgent" and not r["old_question"]), key=lambda r: (not r["severity"]["exploited"], ve.DEADLINES.index(r["deadline"]), r["cve"]))
    todo, ask, older, dark = tasks(rows, estate, state, now.date()), questions(rows), older_questions(rows), holes(estate, state, rows, now)
    advice = vr.advisories(rows, tasks(rows, estate, state, now.date()), estate, state.facts, now.strftime("%Y-%m-%dT%H:%MZ"))
    analyse = [r for r in rows if r["outcome"] == "analyse" and not r["old_question"]]
    confirm, by = to_confirm(rows, estate, now.date()), {a: [r for r in rows if r["answer"] == a] for a in ve.CLEARED}
    src, count = state.cursor.get("sources", {}), Counter(r["answer"] for r in rows)
    if as_json:
        return json.dumps({"note": f"{HEAD} {ve.FIXED_NOTE}.", "sources": src, "counts": count, "advisories": advice,
                           "analyse": [{k: r[k] for k in ("cve", "component", "answer", "reason", "fix", "rule", "title", "entries", "known_since")} for r in analyse], "urgent": urgent,
                           "confirm": [{**q, "older": q["older"] if all_ else len(q["older"])} for q in confirm], "updates": todo, "questions": ask, "older_questions": older, "not_seen": dark,
                           **({a.replace("-", "_"): by[a] for a in ve.CLEARED if by[a]} if all_ else {})}, ensure_ascii=False, indent=1)
    epss, maybe = _epss(), sum(r["reason"] in ("no-fix-if-installed", "erratum-after-patch-date") for r in rows)
    out = [f"{HEAD} CVE list read {src.get('cve-list', {}).get('read') or 'never'}. "
           f"{len(rows)} rows: {count['affected']} affected{f', {maybe} of them only if a package is installed' if maybe else ''}, "
           f"{count['fixed-installed']} with the fixed version installed, by the record, "
           + (f"{count['not-affected']} not affected, by the vendor's statement or a person's answer, " if count["not-affected"] else "") + f"{count['cannot-tell']} open. {ve.FIXED_NOTE}."]
    out.append(f"\nCOMPUTED ADVISORIES ({len(advice)}, {sum(len(a['cves']) for a in advice)} CVEs)")
    for a in advice:
        hot = sum(1 for c in a["cves"] if c["exploited"])
        out.append(line(f"  {a['component']} {a['version'] or ''} -> {goal(a)}{', only where the package is installed' if a['if_installed'] else ''}: "
                        f"{some([c['id'] for c in a['cves']], 6)}. {f'{hot} exploited. ' if hot else ''}Rule: {a['rule']}. Entries that hold one: {', '.join(sorted({c['entry'] for c in a['cves'] if c['entry']})) or 'none'}", 400))
    out.append(f"\nFOR AN AGENT TO ANALYSE ({len(analyse)})")
    out += [line(f"  {r['cve']}  {r['component']}: {ve.WORDS[r['answer']]}, {ve.REASONS[r['reason']][1]}. Rule: {r['rule']}. Entry: {', '.join(r['entries']) or 'none'}", 320) for r in analyse]
    out.append(f"\nURGENT ({len(urgent)})")
    for r in urgent:
        why = ", ".join(r["severity"]["exploited_by"]) or "exposed, automatable, full control"
        each = [f"{v['fix']} for {v['version']}" for v in r["versions"] if v["fix"] and v["answer"] == "affected"] if len(r["versions"]) > 1 else []
        fix = f" Fix: {', '.join(each) or r['fix']}." if each or r["fix"] else ""
        score = f" EPSS {epss['scores'][r['cve']]:.2f} ({epss['date']})." if r["cve"] in epss["scores"] else ""
        out.append(line(f"  {r['cve']}  {r['component']}: {ve.WORDS[r['answer']]}, {ve.REASONS[r['reason']][1]}.{fix}"
                        f" {why}.{' Due: ' + r['deadline'] + '.' if r['deadline'] else ''}{score}", 320))
        out.append(line(f"      {r['title']}"))
        out.append("      Entry: " + (", ".join(r["entries"]) or "none yet"))
    out.append(f"\nEXPLOITED, FIXED VERSION INSTALLED: CONFIRM ONCE WITH THE VENDOR ({sum(len(q['cves']) for q in confirm)}, and {sum(len(q['older']) for q in confirm)} older)")
    if confirm:
        out.append(f"  {ve.FIXED_NOTE}. Its advisory does")
    for q in confirm:
        out += [line(f"  {q['component']}: {', '.join(q['cves'])}", 99999)] if q["cves"] else []
        out += [line(f"  {q['component']}: {len(q['older'])} known for more than a year{': ' + ', '.join(q['older']) if all_ else ', `show --all` lists them'}", 99999)] if q["older"] else []
    out.append(f"\nUPDATES ({len(todo)}, {len({c for t in todo for c in t['cves']})} CVEs)")
    for t in todo:
        several = sum(len(c["versions"]) > 1 for c in estate.components if c["name"] == t["component"])
        extra = [f"the vendor asks for more than the update: {', '.join(t['more_than_update'])}"] if t["more_than_update"] else []
        told = sum("solutions" in state.facts[c, next(x["key"] for x in estate.components if x["name"] == t["component"])] for c in t["cves"]) if t["target"] == "no fix named" else 0
        extra += [f"{told} with a text on the fix in the record, `explain` quotes it"] if told else []
        extra += [f"{t[k]} {k}" for k in ("urgent", "exploited") if t[k]] + ([f"due {t['deadline']}"] if t["deadline"] else [])
        out.append(line(f"  {t['component']}{' ' + t['version'] if several else ''} -> {t['target']}{', only where the package is installed' if t['if_installed'] else ''}: "
                        f"{'concerns' if t['target'] == 'no fix named' or t['if_installed'] else 'holds the fix for'} {len(t['cves'])} CVEs ({some(t['cves'], 3)}). {', '.join(extra)}", 400))
    out.append(f"\nQUESTIONS ({len(ask)}, {sum(len(q['cves']) for q in ask)} CVEs)")
    out += [line(f"  {q['component']}: {len(q['cves'])} CVEs, {q['means']} ({q['reason']}). "
                 + some(q["cves"], len(q["cves"]) if q["reason"] == "more-than-update" else 3), 99999 if q["reason"] == "more-than-update" else 320) for q in ask]
    out.append(f"\nOLDER QUESTIONS ({sum(len(q['cves']) for q in older)} CVEs known for more than a year, {sum(len(q['exploited']) for q in older)} of them exploited)")
    out += [line(f"  {q['component']}: {len(q['cves'])} open, {len(q['exploited'])} exploited"
                 f"{' (' + some(q['exploited'], 99 if all_ else 4) + ')' if q['exploited'] else ''}. "
                 + ", ".join(f"{w} {n}" for w, n in list(q["reasons"].items())[:4]), 4000 if all_ else 320)
            + (f". The vendor asks for more than the update: {', '.join(q['more_than_update'])}" if q["more_than_update"] else "") for q in older]
    if all_:
        for a, title in (("fixed-installed", f"FIXED VERSION INSTALLED, BY THE RECORD ({len(by['fixed-installed'])}). {ve.FIXED_NOTE}"),
                         ("not-affected", f"NOT AFFECTED, BY THE VENDOR'S STATEMENT OR A PERSON'S ANSWER ({len(by['not-affected'])})")):
            if by[a]:
                out += [f"\n{title}", *(line(f"  {r['cve']}  {r['component']}: {r['detail']} ({r['reason']}). {r['evidence']}") for r in by[a])]
    out.append("\nWHAT THIS LIST DOES NOT SEE")
    out += [line(f"  - {h}", 400) for h in dark]
    return "\n".join(out)


def why_no_row(estate: Estate, state: State, cve: str, product: str) -> list[str]:
    """What is known about a CVE without a row. Nothing of its record is stored, so most reasons cannot be told."""
    own, out, rest = [c for c in estate.components if not product or ve.fold(product) in (ve.fold(c["name"]), c["key"])], [], []
    if not own:
        return [f"{product} is no monitored component of the profile"]
    for key, cs in {c["key"]: [x for x in own if x["key"] == c["key"]] for c in own}.items():
        name, rule, day = ", ".join(c["name"] for c in cs), estate.rules[key], computed_from(estate, state, key)
        kind, release = vv.reader_of(rule)
        if not day:
            out.append(f"{name}: not computed yet, or its names changed. Run the update")
        elif kind == "redhat-oval":
            every = [c for c in estate.components if c["key"] == key]  # as `vv.attach` reads them
            out.append(f"{name}: " + vv.no_row(cve, rule["name"], vv.kept_oval(release, CACHE / "vendor"), min((c.get("patched_through") or "" for c in every), default=""),
                                               sorted({p for c in every for p in c.get("packages") or []})))
        elif day != ALL:
            out.append(f"{name}: computed from {day}. An older CVE record has no row, and whether this is one is not stored")
        else:
            rest.append(name + (" (updates itself, only exploited flaws get a row)" if estate.managed(key) else ""))
    return out + ([f"{some(rest, 4)}: cannot tell why. The layer stores nothing of a CVE without a row. Its record says which products it names"] if rest else [])


def explain(estate: Estate, state: State, now: datetime, entries, cve: str, product: str = "") -> str:
    rows = [r for r in compute(estate, state, now, entries) if r["cve"] == cve
            and (not product or ve.fold(product) in (ve.fold(r["component"]), r["product"]))]
    record = f"https://www.cve.org/CVERecord?id={cve}"
    if not rows:
        return "\n".join([f"{cve}: no row{f' for {product}' if product else ''}. That is no all-clear.",
                          *(line(f"  {w}", 600) for w in why_no_row(estate, state, cve, product)), f"Record: {record}"])
    epss, out = _epss(), [HEAD]
    for r in rows:
        f, s = state.facts[cve, r["product"]], r["severity"]
        out += [f"\n{cve}  {r['component']}: {ve.WORDS[r['answer']].upper()}", line(f"  {r['title']}"),
                line(f"  Reason: {r['reason']}, {ve.REASONS[r['reason']][1]}", 400), line(f"  Detail: {r['detail'] or 'none'}", 400), f"  Evidence: {r['evidence']}"]
        if len(r["versions"]) > 1:
            out += [line(f"  Version {v['version']}: {ve.WORDS[v['answer']]} ({v['reason']}), {v['detail']}{', fix ' + v['fix'] if v['fix'] else ''}", 400) for v in r["versions"]]
        if r.get("computed"):
            out.append(f"  Without that answer: {r['computed']}")
        if r["fix"]:
            out.append(f"  Fix: {r['fix']}")
        comp = next(c for c in estate.components if c["name"] == r["component"])
        for row in f["affected"][:3]:
            said = [f"{e.get('status')} {e.get('version')}" + (f" to before {e['lessThan']}" if e.get("lessThan") else f" through {e['lessThanOrEqual']}" if e.get("lessThanOrEqual") else "")
                    for e in row.get("versions") or []]
            out.append(line(f"  {'The vendor' if f['match'] == 'vendor-list' else 'The record'} says ({row['at']}, {row.get('product')}): {'; '.join(said[:8]) or 'no version'}"
                            f"{f' and {len(said) - 8} more' if len(said) > 8 else ''}, everything else {row.get('defaultStatus') or 'not stated'}", 600))
            later = _own_changes(row, comp, estate.rules[r["product"]])
            if later:
                out.append(line(f"  In our branch it goes on: {'; '.join(later)}", 600))
        for k in vs.TEXT_FIELDS:
            if f.get(k):
                out.append(line(f"  {'The vendor' if f['match'] == 'vendor-list' else 'The record'}, in its own words under \"{k}\": \"{f[k]}\"", vs.TEXT_MAX + 100))
        if f.get("list"):
            out.append(line(f"  The vendor's list says: {len(f['list']['affected'])} versions affected, fixed in {', '.join(f['list']['fixed'][-8:]) or 'none'}", 400))
        if f.get("beside"):
            out.append(line("  The same record also names: " + "; ".join(f"{b['vendor']} | {b['product']}" for b in f["beside"]), 400))
        if r["confirm"]:
            out.append("  Confirm once: somebody exploits it, and only a comparison with the record found the fix installed. Read the vendor's advisory")
        if f.get("statement"):
            out.append(line(f"  Red Hat says: {json.dumps(f['statement'], ensure_ascii=False)}", 400))
        out.append(f"  Exploited: {', '.join(s['exploited_by']) or ('not known, KEV was not readable' if s['exploited'] is None else 'no source says so')}. "
                   f"Automatable: {'yes' if s['automatable'] else 'no'}, full control: {'yes' if s['total'] else 'no'} ({s['basis']})."
                   + (f" EPSS {epss['scores'][cve]:.2f} ({epss['date']})." if cve in epss["scores"] else ""))
        out.append(f"  Outcome: {r['outcome'] or 'no rule takes it, so it stays in the lists'}{' (' + r['rule'] + ')' if r['rule'] else ''}")
        out.append(f"  Class: {r['class']}{', due ' + r['deadline'] + ' (CISA BOD 26-04, binding for US agencies only)' if r['deadline'] else ''}")
        out += [line(f"  Note: {n}") for n in r["notes"]]
        out.append("  Entry: " + (", ".join(r["entries"]) or "none"))
    out.append(f"\nRecord: {record}")
    if estate.policy["opencve_url"]:
        out.append(f"OpenCVE: {estate.policy['opencve_url']}/cve/{cve}")
    return "\n".join(out)


def _own_changes(row: dict, component: dict, rule: dict) -> list[str]:
    """The `changes` of a row that concern a branch we run. Newer PAN-OS records put the fixes there."""
    depth, scheme = int(rule["branch"]), rule["scheme"]
    ours = {v[:depth] for text in component["versions"] if (v := ve.parse(scheme, text))}
    seen = {str(c.get("at")): (at, c.get("status")) for e in row.get("versions") or [] for c in e.get("changes") or []
            if (at := ve.parse(scheme, str(c.get("at"))) or ()) is not None and (not at or at[:depth] in ours)}
    return [f"{text} {status}" for text, (_, status) in sorted(seen.items(), key=lambda kv: kv[1][0])]


def _near(text: str) -> list[str]:
    """A version, the ones next to it, the next release, and a build of it."""
    out = [text]
    for m in list(re.finditer(r"\d+", text))[-2:]:
        out += [text[:m.start()] + str(int(m[0]) + d).zfill(len(m[0])) + text[m.end():] for d in (-1, 1) if int(m[0]) + d >= 0]
    m = re.fullmatch(r"(\d+\.\d+\.\d+)-h\d+", text)
    out += [m[1], f"{m[1].rpartition('.')[0]}.{int(m[1].rpartition('.')[2]) + 1}-h1"] if m else [text + "-h1", text + ".1"]
    m = re.fullmatch(r"(.*U\d+)([a-z]?)", text)
    return out + ([m[1] + chr(ord(m[2] or "`") + d) for d in (-1, 1) if "a" <= chr(ord(m[2] or "`") + d) <= "z"] + [m[1]] if m else [])


def readback(estate: Estate, state: State, today: date) -> tuple[int, int, list[str]]:
    """(versions tried, read as fixed, contradictions). Every tested rule against every stored record, for
    every version next to a bound or change of the record and for the ones we run. The engine's own
    answer, before the second reader could take it back."""
    tried, cleared, wrong, stated = 0, 0, [], today.isoformat()
    for c in {c["key"]: c for c in estate.components}.values():
        rule = estate.rules[c["key"]]
        if not rule.get("tested") or rule["scheme"] in ("rpm", "list", "words"):
            continue
        for (cve, key), f in state.facts.items():
            if key != c["key"] or f["match"] != "name":
                continue
            bounds = {t.strip() for row in f["affected"] for e in row.get("versions") or []
                      for t in (*str(e.get("lessThan") or e.get("lessThanOrEqual") or "").split(","), str(e.get("version") or ""), *(str(x.get("at")) for x in e.get("changes") or []))}
            probes = {v for t in bounds if ve.parse(rule["scheme"], t) for v in _near(t)} | {v for v in c["versions"] if v not in ve.SELF_MANAGED}
            for v in sorted(p for p in probes if ve.parse(rule["scheme"], p)):
                tried += 1
                got = ve.compute(f, {**c, "versions": [v], "version_as_of": stated}, rule, today)
                if got[1] in ve.COMPARED:
                    cleared += 1
                    against = ve.second_reader(f, v, rule)
                    if against:
                        wrong.append(f"{cve} {rule['name']} {v}: {got[2]}, but {against}")
    return tried, cleared, wrong


def unknown_ids(rules: list[dict], names: vn.Names, table: dict) -> list[str]:
    """The vendors and products a rule names that no table has. Such a rule never holds, and nobody would notice."""
    known = {"product": {*names.registry, *(r.get("registry") for r in table.values())}, "vendor": set(names.vendors)}
    return [f"the rule {r['name']!r} names {value!r}, which is no {word} id. Find it with: python3 tools/vuln.py name \"<name>\""
            for r in rules for word, _, value, _ in r["terms"] if word in known and value not in known[word]]


def check(estate: Estate, table: dict, state: State, now: datetime, entries) -> tuple[list[str], list[str]]:
    """(problems, remarks)."""
    problems, remarks, rules = name_problems(table), [], None
    try:
        rules = vr.effective(estate.policy)
        remarks += [f"rule about the attack surface: {r['name']}: {r['text']}" for r in rules]
        problems += unknown_ids([cp.layer_rule(x) for x in estate.policy.get("rules") or []], load_names(table), table)
    except (ValueError, OSError):
        pass  # `stream_problems` says what is wrong with the file
    for c in estate.unknown:
        problems.append(f"{c['name']}: product {c['product']!r} is not in config/product-names.yaml")
    names = {c["name"] for c in estate.components}
    problems += [f"the answer to {a['cve']} names {a['component']!r}, which is no monitored component" for a in estate.policy["answers"] if a["component"] not in names]
    for c in estate.components:
        rule = estate.rules[c["key"]]
        for v in c["versions"]:
            if ve._EDITION.search(v):
                problems.append(f"{c['name']}: version {v!r}: FIPS and NDcPP builds have fixes of their own and are not covered. Leave the version out, then every flaw is a question")
            elif v not in ve.SELF_MANAGED and not readable(rule["scheme"], v):
                problems.append(f"{c['name']}: version {v!r} is not readable. Write it like {rule.get('example') or '1.2.3'!r}")
        for k in ("version_as_of", "patched_through"):
            if c.get(k, "") > now.date().isoformat():
                problems.append(f"{c['name']}: {k} {c[k]} lies in the future")
        day = computed_from(estate, state, c["key"])
        facts = ["not computed yet: run the update" if not day else "every CVE record computed" if day == ALL
                 else f"computed from {day}, older CVE records not computed"]
        if not c["versions"] and rule["scheme"] != "rpm":
            facts.append("no version stated")
        if not rule.get("tested") and (c["versions"] or [""])[0] not in ve.SELF_MANAGED:
            facts.append("no tested version rule")
        remarks.append(f"{c['name']}: {', '.join(facts)}")
        if rule["scheme"] == "rpm" and rule.get("redhat") and not c.get("patched_through"):
            remarks.append(f"{c['name']}: no `patched_through`, so no erratum can count as installed")
        if rule["opencve"] and estate.policy["opencve_url"]:
            remarks.append(f"{c['name']}: names in OpenCVE: {', '.join(rule['opencve'])}")
    rows = compute(estate, state, now, entries) if state.facts and rules is not None else []
    moved = sum(1 for r in rows if (state.answers.get((r["cve"], r["component"])) or {}).get("answer") != r["answer"])
    if moved:
        remarks.append(f"{moved} answers differ from the last update, because the profile, the clock or the store moved. Run the update")
    problems += [f"{r['cve']} for {r['component']}: {r['detail']}. The rule of this product reads the record wrongly: empty its `tested`" for r in rows if r["reason"] == "readers-disagree"]
    remarks += [f"{q['component']}: exploited, fixed version installed by the record, confirm once with the vendor: {some(q['cves'], 6) or 'no recent one'}"
                + (f", and {len(q['older'])} older" if q["older"] else "") for q in to_confirm(rows, estate, now.date())]
    remarks += [f"{c.get('name') or 'class ' + c['class']}: no product key and no `names`, not monitored" for c in estate.unnamed]
    return problems, remarks


# --- the stream --------------------------------------------------------------

def estate_rows(estate: Estate, now: datetime, end: float | None = None):
    """What the stream needs of the profile's products: read what changed for them, then every row with its
    outcome. The first read of a product takes minutes, so a fire never starts it."""
    more, state = [], State()
    if not state.cursor or set(estate.fingerprints()) - {k for k, v in estate.fingerprints().items() if state.cursor.get("rules", {}).get(k) == v}:
        more.append("Not every product of the profile was read yet. Run once outside a fire: python3 tools/vuln.py update")
    if state.cursor and not more:
        try:
            with vt.at_most(ESTATE_MAX, end), alone(), contextlib.redirect_stdout(sys.stderr):
                update(estate, state, Net(), now, entries=store_entries())
        except Exception as exc:  # noqa: BLE001, the rows of the last read stay
            more.append(f"The products of the profile were not read again ({str(exc)[:160]}), the rows are of {state.cursor.get('tried', 'an unknown time')}")
            state = State()
        if list_error(state, now):
            more.append(f"The products of the profile: {list_error(state, now)}")
        more += vendor_holes(estate, state)
    return compute(estate, state, now, store_entries()), estate, state.facts, more


def stream_command(a, now: datetime) -> int:
    import cadence
    import content_model as cm
    if a.cmd == "stream" and a.review:
        if a.run_id or not (ve._day(a.since) and len(a.since) == 10):
            raise LayerError("stream --review --since YYYY-MM-DD, without a run id")
        return vt.review(a.since, OUT)
    if not cadence.run_time(a.run_id or ""):
        raise LayerError(f"{a.run_id!r} is no run id (YYYY-MM-DDTHHMMZ-intel)")
    if a.cmd == "stream-drop":
        return vt.drop(a.run_id, OUT, a.lead, a.reason, a.note)
    if a.cmd == "stream-close":
        entries = cm.collect_entries()
        try:
            link_advisories(entries, load_estate())
        except (LayerError, OSError, ValueError, KeyError, TypeError) as exc:  # the leads are closed whatever the advisories look like
            print(f"The advisories were not linked with their entries: {str(exc) or type(exc).__name__}")
        return vt.close(a.run_id, OUT, entries)
    if a.cmd == "due":
        return vt.settle(a.run_id, OUT, a.due, a.word, a.note, cm.collect_entries(), load_names(load_table()), now)
    end = time.monotonic() + vt.TOTAL_MAX
    try:
        estate = load_estate()
        source = (lambda: estate_rows(estate, now, end)) if estate.components else None
    except LayerError as exc:  # a mistake in the profile costs its own rows, not the global stream
        text = str(exc)

        def source():
            raise LayerError(text)
    entries = cm.collect_entries()
    return vt.stream(a.run_id, OUT, vt.Net(CACHE), load_names(load_table()), entries, vt.store_rows(entries), now, source, a.again, end=end, scope=exclusions())


def exclusions() -> list[dict]:
    """The scope exclusions of the profile. None when they cannot be read: then a due finding stays, and the fire judges it."""
    import scope_rules
    try:
        return scope_rules.load_rules()
    except Exception as exc:  # noqa: BLE001
        print(f"The scope exclusions of the profile could not be read ({str(exc)[:160]}), so none counts")
        return []


def status_command(what: str) -> int:
    """One flaw: its row, its status and the rule behind it, and what was decided. From files, without network."""
    import content_model as cm
    i = what.strip()
    i = i.upper() if i.upper().startswith("CVE-") else "GHSA" + i.lower()[4:]
    if not vw.ID.fullmatch(i):
        raise LayerError(f"{what!r} is no CVE id and no GHSA id")
    rows, bad = vw.pick(OUT / vw.FOLDER, lambda x, text: x == i or f'"same_as":"{i}"' in text)
    state, history, held = vt._state(OUT / "state" / "cve_stream.json"), vh.load(OUT / vh.PUBLIC), vt.store_rows(cm.collect_entries())
    waits = {c for d in state.get("due") or [] if vt.is_open(d) for c in d["cves"]} | set((state.get("carried_over") or {}).get("ids") or [])
    row = rows.get(i)
    word, rule = vw.status(row or {"id": i}, history.get(i, []), held, waits)
    out = [f"{i}: {word if row or word != 'tracked' else 'no row'}{', raised by the rule ' + rule if rule else ''}" + (f". Entry: {', '.join(e for e, _ in held[i])}" if held.get(i) else "")]
    if row:
        hit, more = row.get("exploited"), f" and {row['more']} more products" if row.get("more") else ""
        out += [f"  {vw.called(row)}{more}: {row.get('title') or 'no title'}", f"  Score: {vt.scored_by(row.get('score'))}{', way ' + row['way'] if row.get('way') else ''}",
                f"  Exploited: {vt.who_says(hit) + ' (said by ' + ', '.join(hit['by']) + ')' if hit else 'no source says so'}. Public exploit: {', '.join(row.get('poc') or []) or 'none known'}",
                f"  Published {row['pub']}, changed {row.get('mod') or 'never'}, first read {row['seen']}. Sources: {', '.join(row['src'])}. Group: {', '.join(vk.shipped().groups(row.get('vendor'), row.get('product'))) or 'none'}" + (f". Withdrawn {row['gone']}" if row.get("gone") else ""),
                f"  {rule_now(row, any(e['what'] == 'dropped' for e in history.get(i, [])))}",
                *([f"  Advisory: {row['ref']}"] if row.get("ref") else []), *([f"  The same flaw as {row['same_as']}"] if row.get("same_as") else [])]
        out += [f"  {x}" for x in vfa.say(vfa.line_of(OUT / vfa.FOLDER, i, row), vw.path_of(row))]
    for alias in sorted(set(rows) - {i}):
        out.append(f"  Also under {alias}")
    for x in sorted({i, *rows}):
        out += [f"  {e['at'][:16]}  {e['what']} ({e['why']}) by {e['run']}{': ' + e['note'] if e.get('note') else ''}" for e in history.get(x, [])]
    out += [f"  note: {b}" for b in bad] + ([] if row else ["  No row is no all-clear. Rows start with the seed, and an older flaw gets one when its record changes"])
    print("\n".join(line(x, 500) for x in out))
    return 0


def rule_now(row: dict, dropped: bool) -> str:
    """The rule that decides about a row today, as `status` says it."""
    try:
        judge = vr.Judge(vk.shipped_rules(), vk.shipped(), datetime.now(timezone.utc).date(), _epss()["scores"], load_names(load_table()))
    except (ValueError, OSError) as exc:
        return f"Today no rule can be asked: {exc}"
    if got := judge.won(row):
        return f"Today the rule {got['name']} decides: {got['then']}, because {vr.in_words(got)}"
    back = judge.won(row, returned=True) if dropped else None
    return "Today no rule holds for it" + (f". With a new fact it comes back by the rule {back['name']}: {back['then']}" if back else "")


def drop_question(rules: vr.Rules) -> str:
    if rules.drop_cvss is None:
        return f"`{vr.DROP_CVSS}` is not set under `limits`, so tools/check_run.py questions no dropped flaw by its score."
    return f"tools/check_run.py questions a flaw of CVSS {rules.drop_cvss} or higher that a fire dropped on a general phrase."


def rules_text(rules: vr.Rules) -> str:
    """What `vuln.py rules` prints, and what docs/vulnerability-rules.md repeats: the rules as read, the words and the actions."""
    out = [f"One fire is given {rules.due_cap} due findings and {rules.lead_cap} leads, the rest waits for the next one.", drop_question(rules), ""]
    for kind, title in (("cve", "RULES about every CVE"), ("surface", "RULES about the products of attack_surface")):
        out += [f"{title}, the strongest action wins, then the first in the file"]
        out += [f"  {r['name']} (line {r['line']})\n    when  {r['when']}\n    that  {vr.in_words(r)}\n    then  {r['then']}" for r in rules.all if r["asked"] == kind] or ["  none"]
        out += [""]
    says = lambda w, x: x.says.format("..." if x.denies else "N or higher" if w in ("cvss", "epss") else "at most N")  # noqa: E731
    out += ["WORDS, joined with ` + `, each also with `not ` in front. A word whose value nobody knows does not hold, and neither does `not ` with it"]
    for asked, title in (("any", "about every CVE and about a product of attack_surface"), ("cve", "about every CVE only"), ("surface", "about a product of attack_surface only")):
        out += [f"  {title}", *(f"    {vr.spelled(w):<24}{says(w, x)}" for w, x in vr.WORDS.items() if x.asked == asked)]
        out += [f"    {w:<24}{x}" for w, x in vr.ANSWERS.items()] if asked == "surface" else []
    out += ["", "ACTIONS, the strongest first", *(f"  {k:<8}{x.does}" for k, x in vr.ACTIONS.items())]
    return "\n".join(out)


def retitle(out: Path, lists: vs.CveList, say=print) -> int:
    """The titles of the rows on file, made again from their records as the last read saw them. For a change of how a title is cleaned: a
    row is rewritten only when its record changes, so most would keep the old one. Every other word of a row stays, and
    a record that is newer than its row is left to the next read. A second run writes no byte."""
    store = out / vw.FOLDER
    rows, bad = vw.load(store)
    cur = vt._state(out / "state" / "cve_stream.json").get("cursor") or {}
    if not rows or not cur.get("commit"):
        raise LayerError("no rows on file, or no read of the CVE list on record")
    mine = [i for i, r in rows.items() if "cve" in (r.get("src") or []) and vs.CVE_ID.fullmatch(i) and not r.get("gone")]
    if not lists.dir.exists():
        lists.refresh()
    blobs = lists.blobs(mine, lists.base(cur["commit"], str(cur.get("commit_date") or "")[:10]))
    todo, new = dict(blobs), {}
    for local in (True, False):  # what the copy of the seed holds already is not fetched again
        lists.whole, left = local, {}
        for cve, rec in lists.records(todo) if todo else ():
            if rec is None:
                left[cve] = todo[cve]
            elif rec["state"] == "PUBLISHED" and rec["title"] and rec["updated"] <= str(rows[cve].get("mod") or ""):
                title = vs.safe(vs.headline(rec["title"], vw.TITLE_MAX))
                if title != rows[cve].get("title"):
                    new[cve] = title
        todo = left
    lists.whole = False
    signs = lambda t: len(re.findall("[<>]", t or ""))  # noqa: E731
    back = sum(signs(t) > signs(rows[c].get("title")) for c, t in new.items())
    end = sum(t.endswith("…") and not str(rows[c].get("title") or "").endswith("…") for c, t in new.items())
    files = vw.write(store, [{**rows[c], "title": t} for c, t in new.items()])
    say(f"{len(new)} titles changed in {len(files)} files: {back} got a sign back, {end} a clean end. {len(blobs)} records read, {len(rows) - len(blobs)} rows "
        f"without a record in the list as it was then, {len(todo)} records could not be read")
    for x in bad:
        say(f"  note: {x}")
    return 0


def rows_command(a, now: datetime) -> int:
    """`seed`, `titles` and `replay`. They read many days of the CVE list, so they have a copy of it of their own."""
    import content_model as cm
    net = vt.Net(CACHE)
    net.cve_list = vs.CveList(CACHE / "days")
    if a.cmd == "titles":
        try:
            with alone():
                return retitle(OUT, net.cve_list)
        except (ValueError, OSError, vs.SourceError) as exc:
            raise LayerError(str(exc)) from None
    if not 1 <= a.days <= REPLAY_DAYS:
        raise LayerError(f"--days {a.days}: 1 to {REPLAY_DAYS}")
    try:
        if a.cmd == "seed":
            with alone():
                return vt.seed(OUT, net, vr.Judge(vk.shipped_rules(), vk.shipped(), now.date(), names=load_names(load_table())), now, a.days, a.resume)
        end = a.end or now.strftime("%Y-%m-%d")
        if not ve._day(end) or len(end) != 10 or end > now.strftime("%Y-%m-%d"):
            raise LayerError(f"--end {end!r}: a day as YYYY-MM-DD up to today")
        known, table = vk.load_list(Path(a.list)) if a.list else vk.shipped(), load_table()
        rules, names = vr.load_rules(Path(a.rules) if a.rules else vr.RULES, known.keys), load_names(table)
        if wrong := unknown_ids(rules.all, names, table):
            raise LayerError("; ".join(wrong))
        vt.replay(net, known, rules, cm.collect_entries(), names, a.days, end, CACHE / "replay")
        return 0
    except (ValueError, OSError, vs.SourceError) as exc:
        raise LayerError(str(exc)) from None


def stream_problems() -> list[str]:
    """The rules, the list of well-known products, the rows, the files beside them and a source that nobody reads. For `check`, whatever the profile holds."""
    out, groups = [], None
    try:
        groups = vk.load_list().keys
    except (ValueError, OSError) as exc:
        out.append(str(exc))
    try:
        table = load_table()
        out += unknown_ids(vr.load_rules(groups=groups).all, load_names(table), table)
    except (ValueError, OSError) as exc:
        out.append(str(exc))
    out += vw.check(OUT / vw.FOLDER) + vfa.check(OUT / vfa.FOLDER, OUT / vw.FOLDER)
    out += [f"{x}. Read back: python3 tools/vuln.py readback" for x in vfa.readback(OUT / vfa.FOLDER)[2][:20] if "could not be read" not in x]
    for read in (lambda: vt.unread(vt._state(OUT / "state" / "cve_stream.json")), lambda: vh.load(OUT / vh.PUBLIC) and []):
        try:
            out += read()
        except vh.Damaged as exc:
            out.append(str(exc))
    return out


def facts_readback() -> int:
    """The second half of `readback`, whatever the profile holds: every facts line read back and written again gives the bytes on file."""
    lines, held, wrong = vfa.readback(OUT / vfa.FOLDER)
    print("\n".join([*(f"NOT AS WRITTEN {w}" for w in wrong[:200]), f"The facts: {lines} lines in {held} file{'' if held == 1 else 's'} of {vfa.FOLDER} read back, {len(wrong)} not as the writer writes them"]))
    return 1 if wrong else 0


def stream_remarks() -> list[str]:
    """What `check` looked at, so that silence about the stream never reads as a check that did not run."""
    rows, paths = vw.load(OUT / vw.FOLDER)[0], vw.files(OUT / vw.FOLDER)
    days = [p.stem for p in paths if p.parent.name != "older"]
    out = [f"The rows: {len(rows)} rows in {len(paths)} file{'' if len(paths) == 1 else 's'}, from {min(days)} on" if days else "The rows: none yet. They start with: python3 tools/vuln.py seed"]
    lines, held = vfa.counts(OUT / vfa.FOLDER)
    day, without, stale = vfa.owed(OUT / vfa.FOLDER, rows)
    out.append(f"The facts: {lines} lines in {held} file{'' if held == 1 else 's'} of {vfa.FOLDER}, for rows first seen from {day or 'an unknown day'} on. A row without a line says nothing" if lines
               else f"The facts: no line yet in {vfa.FOLDER}. The next read writes one for each row that is new, and a row without a line says nothing")
    some = lambda ids: f"{', '.join(ids[:10])}{f' and {len(ids) - 10} more' if len(ids) > 10 else ''}"  # noqa: E731
    if without:
        out.append(f"The facts: {len(without)} row{'' if len(without) == 1 else 's'} first seen from {day} on {'has' if len(without) == 1 else 'have'} no line, it could not be made or written: {some(without)}. "
                   "Each gets its line in the read that reads its record again. Until then it says nothing about scores or products")
        if early := sum(rows[i].get("seen") == day for i in without):  # a row holds the day it was first seen and no hour
            out[-1] += f". {early} of them {'was' if early == 1 else 'were'} first seen on {day} itself, the day the facts began: a read of that day from before the facts were kept writes a row without a line, so these need not be failures"
    if stale:
        out.append(f"The facts: {len(stale)} line{'' if len(stale) == 1 else 's'} {'does' if len(stale) == 1 else 'do'} not hold the score of {'its' if len(stale) == 1 else 'their'} row, a newer line could not be written: {some(stale)}. "
                   "Each is written in the read that reads its record again")
    with contextlib.suppress(ValueError, OSError):  # `stream_problems` names a damaged file
        rules, known = vr.load_rules(), vk.load_list()
        count = Counter(r["then"] for r in rules.all)
        out.append(f"The rules: {len(rules.all)} in config/{vr.RULES.name}, {', '.join(f'{count[k]} with {k}' for k in vr.ACTIONS)}. See them: python3 tools/vuln.py rules")
        out.append(drop_question(rules))
        lines, run = [vk.split(x) for f in known.families for x in f["products"]], sum(len(vk.split(x)[1]) for x in known.vendor_run)
        out.append(f"The list of well-known products: {len(known.families)} groups, {sum(len(x[1]) for x in lines)} product names of {len({known.vendor(x[0]) for x in lines})} vendors, {run} names of services that are vendor run")
    return out


def watch_command(paths: bool, now: datetime) -> int:
    """Between two fires. Also the products of the profile, when it names some and they were read once."""
    import content_model as cm
    if paths:
        print("\n".join(p for p in ("state/cve_stream.json", vh.PUBLIC, vw.FOLDER, vfa.FOLDER, "state/vuln") if (OUT / p).exists()))
        return 0
    entries = cm.collect_entries()
    if not vt.watch(OUT, vt.Net(CACHE), load_names(load_table()), entries, vt.store_rows(entries), now, scope=exclusions()):
        return 0
    try:
        estate = load_estate()
        if estate.components:
            state = State()
            if not state.cursor:
                print("The products of the profile were not read yet. Run once: python3 tools/vuln.py update")
                return 0
            with alone():
                update(estate, state, Net(), now, entries=store_entries())
            link_advisories(entries, estate)
    except Exception as exc:  # noqa: BLE001, the leads are written, and the rows of the last read stay
        print(f"The products of the profile were not read again: {str(exc)[:200]}")
    return 0


def record_facts(ids: list[str]) -> dict[str, tuple[dict, str]]:
    """{CVE id: (what its record says now, its product)} of flaws a fire dropped without a lead. A source that
    cannot be read leaves them without: they come back on exploitation alone."""
    out, net = {}, vt.Net(CACHE)
    try:
        judge = vr.Judge(vk.shipped_rules(), vk.shipped(), datetime.now(timezone.utc).date(), names=load_names(load_table()))
        with vt.at_most(30):
            if not net.cve_list.dir.exists():
                net.cve_list.refresh()
            for cve, rec in net.cve_list.records(net.cve_list.blobs(ids)):
                if rec:
                    row = vw.build(rec, [], rec["updated"] or rec["published"], judge.products) or {}
                    out[cve] = vh.facts(rec, "", bool(row) and judge.by_score(row)), vw.called(row) if row.get("product") else ""
    except Exception as exc:  # noqa: BLE001, a history without facts is still a history
        print(f"The records of {len(ids) - len(out)} dropped CVEs were not read ({str(exc)[:120] or type(exc).__name__})")
    return out


def history_command(a, now: datetime) -> int:
    import cadence
    import content_model as cm
    what, entries = a.what.strip(), cm.collect_entries()
    if vs.CVE_ID.fullmatch(what.upper()):
        print("\n".join(line(x, 360) for x in vh.timeline(what.upper(), OUT, entries).split("\n")))
        return 0
    if not cadence.run_time(what):
        raise LayerError(f"{what!r} is no CVE id and no run id (YYYY-MM-DDTHHMMZ-intel)")
    n = vh.of_run(what, OUT, vt.store_rows(entries), now.strftime("%Y-%m-%dT%H:%MZ"), record_facts)
    print(f"History of {what}: {n['stream'] + n['estate']} events of its leads and {n['borderline']} drops of its notes are new or changed")
    return 0


# --- command line ------------------------------------------------------------

@contextlib.contextmanager
def alone():
    CACHE.mkdir(parents=True, exist_ok=True)
    with open(CACHE / "lock", "w") as fh:
        try:
            fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise LayerError("another update is running") from None
        yield


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog="Guide: docs/vulnerability-layer.md")
    sub = p.add_subparsers(dest="cmd", required=True)
    u = sub.add_parser("update", help="read what changed, compute, write state/vuln/")
    u.add_argument("--since", default="", metavar="DATE", help="also compute older CVE records, back to YYYY-MM-DD or `all`")
    u.add_argument("--no-vendor", action="store_true", help="ask no vendor by CVE id: a package then stays open")
    s = sub.add_parser("show", help="urgent rows, updates, questions, what the list cannot see")
    s.add_argument("--all", action="store_true", help="also every cleared row with its proof, and the older ones to confirm")
    s.add_argument("--json", action="store_true")
    e = sub.add_parser("explain", help="why this answer, with the evidence")
    e.add_argument("cve")
    e.add_argument("product", nargs="?", default="", help="the component's name or its product key")
    sub.add_parser("check", help="profile, naming table, rules, list of products and state are valid")
    sub.add_parser("readback", help="every tested rule against every stored record, at every fix: 1 when the record contradicts an answer")
    n = sub.add_parser("name", help="the one id of a product and of its vendor, from any spelling")
    n.add_argument("text")
    t = sub.add_parser("stream", help="the due findings and leads of a fire", description=f"The due findings and leads of a fire. All reads of one call together get "
                       f"{vt.TOTAL_MAX} seconds, the products of the profile included. A source that is not done by then is a note, and the next fire goes on from the last good read.")
    t.add_argument("run_id", nargs="?", default="")
    t.add_argument("--again", action="store_true", help="read the sources again and keep the dispositions")
    t.add_argument("--review", action="store_true", help="leads against entries over several fires, reads only")
    t.add_argument("--since", default="", metavar="YYYY-MM-DD", help="with --review: the first day")
    d = sub.add_parser("stream-drop", help="why a lead is no finding of this fire")
    d.add_argument("run_id")
    d.add_argument("lead", help="L01")
    d.add_argument("reason", choices=vt.REASONS)
    d.add_argument("note", help="one line")
    c = sub.add_parser("stream-close", help="match due findings and leads with entries, write state, history and rows, 1 if one is open")
    c.add_argument("run_id")
    d = sub.add_parser("due", help="why a due finding gets no entry in this fire")
    d.add_argument("run_id")
    d.add_argument("due", help="due-1a2b3c4d")
    d.add_argument("word", choices=vt.WORDS, help="covered: an entry has every CVE of it. wait: no page can be cited. mismatch: the record is about another product")
    d.add_argument("note", help="one line")
    q = sub.add_parser("status", help="one CVE or GHSA id: its row, its status, the rule that raised it, the rule it meets now, what was decided")
    q.add_argument("what", metavar="CVE|GHSA")
    z = sub.add_parser("seed", help="write the rows of the last weeks once, without leads and findings")
    z.add_argument("--days", type=int, default=30)
    z.add_argument("--resume", action="store_true", help="rows exist: add only the missing ones")
    sub.add_parser("titles", help="make the titles of the rows on file again from the CVE list, and change nothing else")
    y = sub.add_parser("replay", help="what the rules would have raised day by day, writes nothing into the store")
    y.add_argument("--days", type=int, default=30)
    y.add_argument("--end", default="", metavar="YYYY-MM-DD", help="the day after the last one, today by default")
    y.add_argument("--list", default="", metavar="FILE", help="another list than config/well-known-products.yaml")
    y.add_argument("--rules", default="", metavar="FILE", help="other rules than config/vulnerability-rules.yaml")
    sub.add_parser("rules", help="the rules as read, every word of a query and every action")
    w = sub.add_parser("watch", help="between two fires: read the stream, what it finds waits for the next fire")
    w.add_argument("--paths", action="store_true", help="only print the files it may write")
    h = sub.add_parser("history", help="who raised or dropped a CVE and why, or write what one fire dropped")
    h.add_argument("what", metavar="CVE|run-id")
    v = sub.add_parser("advisories", help="the advisories a rule made, for the agent that writes them")
    v.add_argument("run_id")
    x = sub.add_parser("advisory-wait", help="no page can be cited for this advisory: no entry in this fire")
    x.add_argument("run_id")
    x.add_argument("advisory", help="adv-1a2b3c4d")
    x.add_argument("tried", help="one line: what was tried")
    a = p.parse_args(argv)
    now = datetime.now(timezone.utc)
    try:
        if a.cmd == "watch":
            return watch_command(a.paths, now)
        if a.cmd == "history":
            return history_command(a, now)
        if a.cmd in ("advisories", "advisory-wait"):
            import cadence
            import content_model as cm
            if not cadence.run_time(a.run_id):
                raise LayerError(f"{a.run_id!r} is no run id (YYYY-MM-DDTHHMMZ-intel)")
            return advisories_command(a.run_id, cm.collect_entries(), estate=load_estate()) if a.cmd == "advisories" else advisory_wait(a.run_id, a.advisory, a.tried, now)
        if a.cmd == "rules":
            try:
                print(rules_text(vk.shipped_rules()))
            except (ValueError, OSError) as exc:
                raise LayerError(str(exc)) from None
            return 0
        if a.cmd == "status":
            return status_command(a.what)
        if a.cmd in ("seed", "titles", "replay"):
            return rows_command(a, now)
        if a.cmd.startswith("stream") or a.cmd == "due":
            return stream_command(a, now)
        table = load_table()
        if a.cmd == "name":
            print(vn.say(load_names(table), a.text))
            return 0
        estate = load_estate()
        if not estate.components and a.cmd == "show" and a.json:
            print(json.dumps({"note": f"{NOTHING} {left_over(estate)}".strip(), "sources": {}, "counts": {}, **{k: [] for k in ("advisories", "analyse", "urgent", "confirm", "updates", "questions", "older_questions", "not_seen")}}))
            return 0
        if not estate.components:
            print("\n".join(x for x in (NOTHING, left_over(estate)) if x))
            if a.cmd == "readback":
                return facts_readback()
            problems = name_problems(table) + [f"{c['name']}: product {c['product']!r} is not in config/product-names.yaml" for c in estate.unknown] + (stream_problems() if a.cmd == "check" else [])
            print("\n".join(problems or ([f"The naming table is valid: {len(table)} products.", *stream_remarks()] if a.cmd == "check" else [])), end="\n" if problems or a.cmd == "check" else "")
            return 1 if a.cmd == "check" and problems else 0
        if a.cmd == "explain" and not vs.CVE_ID.fullmatch(a.cve.upper()):
            raise LayerError(f"{a.cve!r} is no CVE id")
        if a.cmd == "update" and a.since not in ("", "all") and not (ve._day(a.since) and len(a.since) == 10 and ALL <= a.since <= now.strftime("%Y-%m-%d")):
            raise LayerError(f"--since {a.since!r}: a day as YYYY-MM-DD up to today, or `all`")
        state = State()
        if a.cmd == "update":
            with alone():
                return update(estate, state, Net(), now, a.since, not a.no_vendor, store_entries())
        if a.cmd == "check":
            problems, remarks = check(estate, table, state, now, store_entries())
            problems, remarks = problems + stream_problems(), remarks + stream_remarks()
            print("\n".join([f"PROBLEM {x}" for x in problems] + [f"note    {x}" for x in remarks]
                            + [f"{len(problems)} problems, {len(estate.components)} products, {len(state.facts)} stored rows"]))
            return 1 if problems else 0
        if not state.cursor:
            print(f"{len(estate.components)} products are configured and nothing was read yet. Run: python3 tools/vuln.py update")
            return facts_readback() if a.cmd == "readback" else 0
        if a.cmd == "readback":
            tried, cleared, wrong = readback(estate, state, now.date())
            print("\n".join([*(f"CONTRADICTION {w}" for w in wrong[:200]), f"{tried} versions tried, {cleared} read as fixed by a tested rule, {len(wrong)} contradicted by the record"]))
            return 1 if facts_readback() or wrong else 0
        print(show(estate, state, now, store_entries(), a.all, a.json) if a.cmd == "show"
              else explain(estate, state, now, store_entries(), a.cve.upper(), a.product))
        return 0
    except (LayerError, vh.Damaged) as exc:
        print(f"vuln: {exc}", file=sys.stderr)
        return 2
    except BrokenPipeError:  # `| head`: what had to be written is written
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The rules of the vulnerability layer with their three outcomes, and the computed advisories.

    advisory   a computed advisory, no agent: `advisories()`
    analyse    a lead for the fire's agents
    ignore     leaves the lists, stays in the counts

One line each in `vulnerability_layer.rules[]`, read by `compose_prompts.layer_rule`, defaults in
`compose_prompts.LAYER_RULES_DEFAULT`. The strongest outcome wins. A word whose value nobody knows
is neither true nor false, so the rule does not fire, and `not` in front does not change that.
Pure functions, no network, no clock, no model. Guide: docs/vulnerability-layer.md.
"""
from __future__ import annotations

import hashlib
import json
import operator
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts as cp  # noqa: E402
import vuln_engine as ve  # noqa: E402
import vuln_sources as vs  # noqa: E402

OPEN = ("affected", "cannot-tell")
_COMPARE = {">=": operator.ge, "<=": operator.le, ">": operator.gt, "<": operator.lt}


def effective(policy: dict) -> list[dict]:
    """The rules that count. `urgent` of step one without `rules` becomes two rules a line."""
    lines = policy.get("rules") or [f"{o} + {u}" for u in policy.get("urgent") or [] for o in ("advisory: affected", "analyse: open")]
    return [cp.layer_rule(line) for line in lines or cp.LAYER_RULES_DEFAULT]


def facts_of(row: dict, fact: dict, component: dict, rule: dict, today: date, epss: dict) -> dict:
    """Every word of a rule with its value, None where nobody knows."""
    sev, ssvc = row["severity"], fact.get("ssvc") or {}
    score = ve.score(fact)
    known, held = ve._day(fact.get("published")), sev["basis"] == "held"  # rated low by the product's vendor: nobody states these words for the product
    return {"exploited": sev["exploited"], "kev": None if fact.get("kev") is None else sev["kev"],
            "poc": ssvc["exploitation"] in ("poc", "active") if ssvc.get("exploitation") and not held else None,
            "automatable": None if held or sev["basis"] == "none" else sev["automatable"], "total": None if held or sev["basis"] == "none" else sev["total"],
            "cvss": score["score"] if score else None, **(ve.vector_flags(score["vector"]) if score else dict.fromkeys(("network", "no-privileges", "no-user"))),
            "epss": epss.get(row["cve"]), "age": (today - known).days if known else None,
            "exposed": component.get("exposure") == "internet-facing", "high-criticality": component.get("criticality") == "high",
            "self-updating": bool(component.get("versions")) and component["versions"][0] in ve.SELF_MANAGED,
            "product": rule.get("registry") or None, "vendor": rule.get("vendor") or None}


def holds(terms: list, facts: dict) -> bool:
    for word, compare, value, negated in terms:
        have = facts[word]
        if compare == "none":
            got = have is None
        elif have is None:
            return False
        else:
            got = _COMPARE[compare](have, value) if compare in _COMPARE else have == value
        if got == negated:
            return False
    return True


def decide(row: dict, facts: dict, rules: list[dict]) -> tuple[str, str]:
    """(outcome, the text of the rule) of one row, or two empty strings. An advisory says that the version is
    affected, so a row that cannot tell goes to analyse instead. An `ignore` needs the word that nobody
    exploits the flaw: exploited or not readable is never hidden. Without an answer word it takes any row."""
    best, rank = ("", ""), 9.0
    for r in rules:
        want, outcome, mine = r["answer"], r["outcome"], float(cp.LAYER_OUTCOMES.index(r["outcome"]))
        if not holds(r["terms"], facts):
            continue
        if outcome == "ignore":
            if facts["exploited"] is not False or want and row["answer"] != want and not (want == "open" and row["answer"] in OPEN):
                continue
        elif outcome == "advisory":
            if row["answer"] not in OPEN:
                continue
            if row["answer"] != "affected":
                outcome, mine = "analyse", 1.5  # a rule written for `analyse` names the reason better
        elif row["answer"] != (want or "affected") and not (want == "open" and row["answer"] in OPEN):
            continue
        if mine < rank:
            best, rank = (outcome, r["text"]), mine
    return best


def flaw(cve: str, fact: dict, severity: dict | None = None) -> dict:
    """What public records say about one CVE, in the shape the stream file and the advisories share."""
    ssvc = fact.get("ssvc") or {}
    by = [w for w, yes in (("kev", fact.get("kev")), ("cisa", ssvc.get("exploitation") == "active"), ("vendor", fact.get("vendor_exploited")), ("entry", severity and "entry" in severity["exploited_by"])) if yes]
    since = fact.get("kev") or (ssvc.get("at") if "cisa" in by else "") or (fact.get("vendor_since") if "vendor" in by else "") or None
    return {"id": cve, "title": fact.get("title") or "", "published": fact.get("published") or None, "cvss": ve.score(fact),
            "exploited": {"by": by, "since": since} if by else None,
            "automatable": {"yes": True, "no": False}.get(ssvc.get("automatable")), "impact": ssvc.get("impact") or None}


# --- computed advisories -----------------------------------------------------

QUOTE_MAX = 450  # characters of a record's own text in one sentence


def quoted(text: str, version: str, depth: int) -> str:
    """A record's own words, short enough for one sentence. Of a long list with a line for each branch only the lines that name ours."""
    if len(text) > QUOTE_MAX:
        ours = re.compile(r"(?<![\d.])" + r"\.".join(re.findall(r"\d+", version)[:depth]) + r"(?!\d)") if depth and re.search(r"\d", version) else None
        lines = [t for t in text.split(" / ") if ours and ours.search(t)]
        text = "… " + " … ".join(lines) + " …" if lines else text
    text = text.replace('"', "'")
    return text if len(text) <= QUOTE_MAX else text[:QUOTE_MAX - 1].rstrip() + "…"


def own_words(cves: list[tuple[str, dict]], version: str, depth: int) -> list[str]:
    """What the records say in words about the fix and a workaround, marked as their words. `cves`: (whose text it is,
    the CVE). Those with the same text share a sentence."""
    out = []
    for field in ("solutions", "workarounds"):
        same: dict[tuple, list[str]] = {}
        for who, c in cves:
            if c.get(field):
                same.setdefault((who, quoted(c[field], version, depth)), []).append(c["id"])
        out += [f'{", ".join(ids)}: {who} says under "{field}", in its own words: "{text}"' for (who, text), ids in same.items()]
    return out


def _whose(r: dict) -> str:
    return "the vendor's advisory" if r.get("match") == "vendor-list" else "the CVE record"


def _sentences(r: dict, one: dict, version: str, component: dict, product: str) -> list[str]:
    """Only what a field of a record states. Nothing here may say not affected, not exploited or safe in the platform's own words."""
    cve, by, out = r["cve"], component.get("patched_through"), []
    if r["reason"] == "answered-by-person":
        out.append(f"{cve}: a person of the organization answered that {component['name']} is affected.")
    elif r["reason"] == "erratum-after-patch-date":
        when = f"not older than the last full update of {by}" if by else "and nobody stated the day of the last full update"
        out.append(f"{cve}: Red Hat lists a fix for {product}, {when}: {one['detail']}. It concerns you if the package is installed.")
    elif r["reason"] == "no-fix-if-installed":
        out.append(f"{cve}: Red Hat lists {product} as affected and names no fix for the open package: {one['detail']}. It concerns you if the package is installed.")
    elif r["reason"] == "vendor-list":
        out.append(f"{cve}: the vendor's list names version {version} of {product} as affected.")
        out.append(f"{cve}: the list names {one['fixed']} as fixed." if one["fixed"] else f"{cve}: the list names no fixed version above {version}.")
    else:
        what = _whose(r)
        out.append(f"{cve}: {what} lists version {version} of {product} as affected.")
        last = re.fullmatch(r"after (.+)", one["fixed"] or "")
        told = "What it says about the fix is quoted below." if one.get("solutions") else ""  # then "names no fixed version" could be false
        out.append(f"{cve}: the record names {one['fixed']} as the fixed version for the branch of {version}." if one["fixed"] and not last
                   else f"{cve}: the record lists versions through {last[1]} as affected" + (f". {told}" if told else f" and names no fixed version for the branch of {version}.") if last
                   else f"{cve}: the version ranges of the record end without a fix for the branch of {version}. {told}" if told
                   else f"{cve}: the record names no fixed version for the branch of {version}.")
    hit = one["exploited"] or {"by": []}
    if "kev" in hit["by"]:
        out.append(f"{cve}: CISA lists the flaw as exploited, in its KEV catalogue since {hit['since']}.")
    elif "cisa" in hit["by"]:
        out.append(f"{cve}: CISA's assessment of {hit['since']} calls the exploitation active.")
    elif "vendor" in hit["by"]:
        out.append(f"{cve}: the vendor's advisory calls the flaw attacked.")
    elif "entry" in hit["by"]:
        out.append(f"{cve}: the published entry {one['entry']} reports exploitation.")
    return out


def advisories(rows: list[dict], updates: list[dict], estate, facts: dict, stamp: str) -> list[dict]:
    """One computed advisory for each update that closes a row with the outcome `advisory`. `updates` is `vuln.tasks()`.
    `placed()` says which entry carries its text."""
    of, out = {(r["component"], r["cve"]): r for r in rows if r["outcome"] == "advisory"}, []
    order = [r["text"] for r in effective(estate.policy)]
    for t in updates:
        mine = sorted((of[t["component"], c] for c in t["cves"] if (t["component"], c) in of), key=lambda r: (not r["severity"]["exploited"], r["cve"]))
        if not mine:
            continue
        component = next(c for c in estate.components if c["name"] == t["component"])
        rule = estate.rules[component["key"]]
        version = t["version"] or ", ".join(component["versions"])
        update = None if t["target"] == "no fix named" else t["target"]
        cves, said = [], []
        for r in mine:
            f = facts[r["cve"], r["product"]]
            own = next((v for v in r["versions"] if v["version"] == t["version"]), r)
            one = {**flaw(r["cve"], f, r["severity"]), "answer": r["answer"], "vex_status": r["vex_status"], "reason": own["reason"], "detail": own["detail"], "evidence": r["evidence"],
                   "fixed": own["fix"], "vendor_url": f.get("ref") or None, "entry": r["entries"][-1] if r["entries"] else None,
                   **{k: f[k] for k in vs.TEXT_FIELDS if f.get(k)}}
            cves.append(one)
            said += _sentences({**r, "reason": own["reason"]}, one, version, component, rule["name"])
        said += own_words([(_whose(r), c) for r, c in zip(mine, cves)], version, int(rule["branch"]))
        entries = [c["entry"] for c in cves if c["entry"]]
        won = min((r["rule"] for r in mine), key=lambda x: order.index(x) if x in order else 99)
        more = [c["id"] for c in cves if ve.more_than_update(c["id"], rule)[0]]
        said += [f"{c}: the vendor asks for more than the update, see {ve.more_than_update(c, rule)[1]}" for c in more]
        said += [f"{ve.FIXED_NOTE}."] if len(more) < len(cves) else []
        said += [f"A published entry exists: {e}." for e in dict.fromkeys(entries)] or ["No published entry exists."]
        out.append({"id": "adv-" + hashlib.sha256(f"{t['component']}|{t['version']}|{update}|{t['if_installed']}".encode()).hexdigest()[:8],
                    "component": t["component"], "vendor_id": rule.get("vendor") or None, "product_id": rule.get("registry") or None,
                    "version": version or None, "version_as_of": component.get("version_as_of") or component.get("patched_through"),
                    "update": update, "if_installed": t["if_installed"] or t["target"] == "a full update", "cves": cves,
                    "rule": won, "priority": priority(won, cves), "sentences": said, "entry": None, "wait": None, "computed_at": stamp})
    return sorted(out, key=lambda a: (not any(c["exploited"] for c in a["cves"]), -len(a["cves"]), a["component"], str(a["update"])))


def priority(rule: str, cves: list[dict]) -> str:
    """`high` when somebody exploits one of the flaws, or the rule asks for exposed and a score of 9 or more."""
    terms = {w: (compare, value, negated) for w, compare, value, negated in cp.layer_rule(rule)["terms"]}
    compare, value, negated = terms.get("cvss", ("", 0, True))
    exposed = terms.get("exposed", ("", None, True))[2] is False
    return "high" if any(c["exploited"] for c in cves) or exposed and not negated and compare in (">=", ">", "=") and float(value) >= 9 else "notable"


def placed(advisories: list[dict], entries: list[dict], waits: dict[str, dict], product_id=lambda label: None) -> list[dict]:
    """The advisories with what the store holds on each: {state, entry, held_by, references, wait}. `entries` are the
    published entries, `waits` the notes of `advisory-wait` by id, `product_id` gives the id of an affected product's
    name. `held_by` has only entries about the advisory's own product: one flaw of PHP stands in the entry of a printer
    and in that of a firewall. `references` are the other entries on its CVEs, for a new entry to link. Nothing here judges."""
    of, own, named, by_id = {}, {}, {}, {e["id"]: e for e in entries}
    wanted = {c["id"] for a in advisories for c in a["cves"]}
    for e in entries if wanted else ():
        for c in e.get("cves") or []:
            if isinstance(c, dict) and c.get("id"):
                of.setdefault(c["id"], []).append(e["id"])
        for c in wanted & set(vs.CVE_ID.findall(json.dumps(e, ensure_ascii=False, default=str))):
            named.setdefault(c, []).append(e["id"])
        block = e.get("rule_advisory")
        if isinstance(block, dict):
            for i in block.get("ids") or []:
                own[str(i)] = e["id"]
    blocks = {e["id"]: e["rule_advisory"] for e in entries if isinstance(e.get("rule_advisory"), dict)}

    def about(a: dict, entry_id: str) -> bool:
        e, block = by_id[entry_id], blocks.get(entry_id) or {}
        labels = [str(p) for p in e.get("affected_products") or []]
        return block.get("component") == a["component"] or ve.fold(a["component"]) in map(ve.fold, labels) or \
            bool(a.get("product_id")) and a["product_id"] in (block.get("product_id"), *map(product_id, labels))

    out = []
    for a in advisories:
        ids, held = [c["id"] for c in a["cves"]], {}
        for c in ids:  # an entry with the CVE in `cves[]` before one that only names it, then the newest
            if mine := [e for e in named.get(c, ()) if about(a, e)]:
                held[c] = max(mine, key=lambda e: (e in of.get(c, ()), e))
        others = {e for c in ids for e in of.get(c) or ([max(named[c])] if c in named and c not in held else [])} - set(held.values())
        other = next((e for c in ids for e in sorted(of.get(c, ()), reverse=True) if e in blocks and blocks[e].get("component") == a["component"]), None)
        entry, wait = own.get(a["id"]) or other, waits.get(a["id"])
        state = "written" if a["id"] in own else "waiting" if wait else "changed" if other else "new"
        out.append({**a, "state": state, "entry": entry, "held_by": held, "references": sorted(others), "wait": None if state == "written" else wait})
    return sorted(out, key=lambda a: (not any(c["exploited"] for c in a["cves"]), a["priority"] != "high"))


def load(rows: list[dict]) -> str:
    n = Counter(r["outcome"] for r in rows)
    return f"{n['advisory']} rows for an advisory, {n['analyse']} to analyse, {n['ignore']} set aside by an ignore rule"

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
import operator
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts as cp  # noqa: E402
import vuln_engine as ve  # noqa: E402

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
    known = ve._day(fact.get("published"))
    return {"exploited": sev["exploited"], "kev": None if fact.get("kev") is None else sev["kev"],
            "poc": ssvc["exploitation"] in ("poc", "active") if ssvc.get("exploitation") else None,
            "automatable": None if sev["basis"] == "none" else sev["automatable"], "total": None if sev["basis"] == "none" else sev["total"],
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
    by = [w for w, yes in (("kev", fact.get("kev")), ("cisa", ssvc.get("exploitation") == "active"), ("entry", severity and "entry" in severity["exploited_by"])) if yes]
    since = fact.get("kev") or (ssvc.get("at") if "cisa" in by else "") or None
    return {"id": cve, "title": fact.get("title") or "", "published": fact.get("published") or None, "cvss": ve.score(fact),
            "exploited": {"by": by, "since": since} if by else None,
            "automatable": {"yes": True, "no": False}.get(ssvc.get("automatable")), "impact": ssvc.get("impact") or None}


# --- computed advisories -----------------------------------------------------

def _sentences(r: dict, one: dict, version: str, component: dict, product: str) -> list[str]:
    """Only what a field of a record states. Nothing here may say not affected, not exploited or safe."""
    cve, by, out = r["cve"], component.get("patched_through") or "the stated date", []
    if r["reason"] == "answered-by-person":
        out.append(f"{cve}: a person of the organization answered that {component['name']} is affected.")
    elif r["reason"] == "erratum-after-patch-date":
        out.append(f"{cve}: Red Hat lists a fix for {product} that is not older than the last full update of {by}. It concerns you if the package is installed.")
    elif r["reason"] == "no-fix-if-installed":
        out.append(f"{cve}: Red Hat lists {product} as affected and names no fix. It concerns you if the package is installed.")
    else:
        out.append(f"{cve}: the CVE record lists version {version} of {product} as affected.")
        last = re.fullmatch(r"after (.+)", one["fixed"] or "")
        out.append(f"{cve}: the record lists versions through {last[1]} as affected and names no fixed version for the branch of {version}." if last
                   else f"{cve}: the record names {one['fixed']} as the fixed version for the branch of {version}." if one["fixed"]
                   else f"{cve}: the record names no fixed version for the branch of {version}.")
    hit = one["exploited"] or {"by": []}
    if "kev" in hit["by"]:
        out.append(f"{cve}: CISA lists the flaw as exploited, in its KEV catalogue since {hit['since']}.")
    elif "cisa" in hit["by"]:
        out.append(f"{cve}: CISA's assessment of {hit['since']} calls the exploitation active.")
    elif "entry" in hit["by"]:
        out.append(f"{cve}: the reviewed entry {one['entry']} reports exploitation.")
    return out


def advisories(rows: list[dict], updates: list[dict], estate, facts: dict, stamp: str) -> list[dict]:
    """One computed advisory for each update that closes a row with the outcome `advisory`. `updates` is `vuln.tasks()`."""
    of, out = {(r["component"], r["cve"]): r for r in rows if r["outcome"] == "advisory"}, []
    order = [r["text"] for r in effective(estate.policy)]
    for t in updates:
        mine = [of[t["component"], c] for c in t["cves"] if (t["component"], c) in of]
        if not mine:
            continue
        component = next(c for c in estate.components if c["name"] == t["component"])
        rule = estate.rules[component["key"]]
        version = t["version"] or ", ".join(component["versions"])
        update = None if t["target"] == "no fix named" else t["target"]
        cves, said = [], []
        for r in sorted(mine, key=lambda r: (not r["severity"]["exploited"], r["cve"])):
            f = facts[r["cve"], r["product"]]
            own = next((v for v in r["versions"] if v["version"] == t["version"]), r)
            one = {**flaw(r["cve"], f, r["severity"]), "answer": r["answer"], "reason": own["reason"], "detail": own["detail"], "evidence": r["evidence"],
                   "fixed": own["fix"], "vendor_url": f.get("ref") or None, "entry": r["entries"][-1] if r["entries"] else None}
            cves.append(one)
            said += _sentences({**r, "reason": own["reason"]}, one, version, component, rule["name"])
        entries = [c["entry"] for c in cves if c["entry"]]
        more = [c["id"] for c in cves if ve.more_than_update(c["id"], rule)[0]]
        said += [f"{c}: the vendor asks for more than the update, see {ve.more_than_update(c, rule)[1]}" for c in more]
        said += ["The record does not say whether the vendor asks for more than the update."] if len(more) < len(cves) else []
        said += [f"A reviewed entry exists: {e}." for e in dict.fromkeys(entries)] or ["No reviewed entry exists."]
        out.append({"id": "adv-" + hashlib.sha256(f"{t['component']}|{t['version']}|{update}|{t['if_installed']}".encode()).hexdigest()[:8],
                    "component": t["component"], "vendor_id": rule.get("vendor") or None, "product_id": rule.get("registry") or None,
                    "version": version or None, "version_as_of": component.get("version_as_of") or component.get("patched_through"),
                    "update": update, "if_installed": t["if_installed"] or t["target"] == "a full update", "cves": cves,
                    "rule": min((r["rule"] for r in mine), key=lambda x: order.index(x) if x in order else 99), "sentences": said,
                    "entry": entries[0] if entries else None, "computed_at": stamp})
    return sorted(out, key=lambda a: (not any(c["exploited"] for c in a["cves"]), -len(a["cves"]), a["component"], str(a["update"])))


def load(rows: list[dict]) -> str:
    n = Counter(r["outcome"] for r in rows)
    return f"{n['advisory']} rows for an advisory, {n['analyse']} to analyse, {n['ignore']} set aside by an ignore rule"

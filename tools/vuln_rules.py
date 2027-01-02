#!/usr/bin/env python3
"""The vulnerability rules: the words of a query, the actions, the reader of the file, and the computed advisories.

    config/vulnerability-rules.yaml   every rule: a name, a query (`when`) and an action (`then`)
    WORDS      what a query can ask, how each word is read from a row, and what it says in plain words
    ACTIONS    what a rule can lead to, the strongest first, and the function that carries it out
    Judge      asks the rules about the row of a CVE. The strongest action of all rules that hold wins
    decide()   asks the rules about a product of `attack_surface`: `entry` is a computed advisory, `lead` a lead

No rule, no threshold and no product stands in this file or in another script. A missing or damaged file of rules
makes no entry and no lead, and `vuln.py check` says so. A word whose value nobody knows is neither true nor false, so
the rule does not hold, and `not` in front does not change that. A new word is one row in WORDS and its spelling in
compose_prompts, a new action one row in ACTIONS and one function. No network, no clock, no model.
Guide: docs/vulnerability-layer.md.
"""
from __future__ import annotations

import functools
import hashlib
import json
import operator
import re
import sys
from collections import Counter
from collections.abc import Callable
from datetime import date
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts as cp  # noqa: E402
import vuln_engine as ve  # noqa: E402
import vuln_sources as vs  # noqa: E402

RULES = Path(__file__).resolve().parents[1] / "config" / "vulnerability-rules.yaml"
LIMITS = ("due_per_fire", "leads_per_fire")
DROP_CVSS = "questioned_drop_cvss"  # a limit that may be missing: then the gate questions no drop by its score
OPEN = ("affected", "cannot-tell")
_COMPARE = {">=": operator.ge, "<=": operator.le, ">": operator.gt, "<": operator.lt}
_TURNED = {">=": "<", "<": ">=", "<=": ">", ">": "<="}


# --- the words of a query ------------------------------------------------------

def exploited(row: dict) -> bool:
    """Somebody reports exploitation: kev, cisa, euvd or msrc."""
    return bool((row.get("exploited") or {}).get("by"))


def _way(at: int) -> Callable:
    """One of the three letters of `way`: how the attack comes in, whether it needs a login, whether it needs a user."""
    return lambda row, judge: None if (letter := (row.get("way") or "---")[at:at + 1]) in ("-", "") else letter == "N"


def _since(day, today: date) -> int | None:
    then = ve._day(day)
    return (today - then).days if then else None


class Word(NamedTuple):
    asked: str           # "cve": about any CVE. "surface": about a product of `attack_surface`. "any": both
    says: str            # in plain words, for a flag what it says when true
    denies: str          # the same with `not ` in front, "" for a word that takes a number
    row: Callable | None  # (row, judge) -> its value for the row of a CVE, None when nobody knows


WORDS = {
    "cvss": Word("any", "its CVSS score is {}", "", lambda row, judge: (row.get("score") or [None])[0]),
    "epss": Word("any", "its EPSS value is {}", "", lambda row, judge: judge.epss.get(row["id"])),
    "age": Word("any", "it was published {} days ago", "", lambda row, judge: _since(row.get("pub"), judge.today)),
    "exploited-age": Word("any", "exploitation was first reported {} days ago", "", lambda row, judge: _since((row.get("exploited") or {}).get("since"), judge.today)),
    "exploited": Word("any", "somebody reports exploitation", "nobody reports exploitation", lambda row, judge: exploited(row)),
    "kev": Word("any", "CISA lists it in KEV", "CISA does not list it in KEV", lambda row, judge: "kev" in ((row.get("exploited") or {}).get("by") or ())),
    "poc": Word("any", "a public exploit is known", "no public exploit is known", lambda row, judge: bool(row.get("poc"))),
    "network": Word("any", "the attack works over the network", "the attack does not work over the network", _way(0)),
    "no-privileges": Word("any", "the attack needs no login", "the attack needs a login", _way(1)),
    "no-user": Word("any", "no user has to act", "a user has to act", _way(2)),
    "automatable": Word("any", "the attack can be automated", "the attack cannot be automated", lambda row, judge: {"yes": True, "no": False}.get(row.get("auto"))),
    "total": Word("any", "the attack gives full control", "the attack does not give full control", lambda row, judge: {"total": True, "partial": False}.get(row.get("impact"))),
    "vendor": Word("any", "the vendor is {}", "the vendor is not {}", lambda row, judge: judge.vendor(row)),
    "product": Word("any", "the product is {}", "the product is not {}", lambda row, judge: judge.product(row)),
    "known-product": Word("cve", "the product is on the list of well-known products", "the product is not on the list of well-known products", lambda row, judge: judge.known(row)),
    "group": Word("cve", "the product is in the group {}", "the product is not in the group {}", lambda row, judge: judge.groups(row)),
    "no-action": Word("cve", "Microsoft says that customers have nothing to do", "Microsoft does not say that customers have nothing to do", lambda row, judge: bool(row.get("no_action"))),
    "returned": Word("cve", "a fire dropped it before and a new fact about it came up", "it is no dropped flaw with a new fact", lambda row, judge: judge.returned),
    "surface": Word("surface", "it names a product of the organization's attack surface", "it names no product of the organization's attack surface", None),
    "exposed": Word("surface", "the product faces the internet", "the product does not face the internet", None),
    "high-criticality": Word("surface", "the organization marks the product as highly critical", "the organization does not mark the product as highly critical", None),
    "self-updating": Word("surface", "the product updates itself or is hosted", "the product does not update itself", None),
}
ANSWERS = {  # what the layer computed for the installed version. A rule about the attack surface without one of them means `affected`, with `surface` it means `open`
    "affected": "the installed version is affected", "cannot-tell": "nobody can tell whether the installed version is affected",
    "open": "the installed version is affected or nobody can tell", "fixed-installed": "the fixed version is installed", "not-affected": "the installed version is not affected",
}
_NUMBER = {">=": "{} or higher", "<=": "{} or lower", ">": "above {}", "<": "below {}"}
_DAYS = {">=": "at least {}", "<=": "at most {}", ">": "more than {}", "<": "less than {}"}


def plain(term: tuple) -> str:
    """One word of a query in plain words, for the site and the documentation."""
    word, compare, value, negated = term
    says = WORDS[word]
    if compare == "none":
        return "it has a CVSS score" if negated else "it has no CVSS score"
    if compare in _COMPARE:
        shape = (_DAYS if word.endswith("age") else _NUMBER)[_TURNED[compare] if negated else compare]
        return says.says.format(shape.format(f"{value:.1f}" if word == "cvss" else f"{value:g}"))
    return (says.denies if negated else says.says).format(str(value).partition(":")[2] or value)


def spelled(word: str) -> str:
    """How a word is written in a query, for the table of words."""
    return f"{word} {'<=' if word.endswith('age') else '>='} N" if word in cp.RULE_NUMBERS else f"{word} = <{'key' if word == 'group' else 'slug'}>" if word in ("group", "vendor", "product") else word


def in_words(rule: dict) -> str:
    """The whole query in plain words."""
    answer = rule["answer"] or ("affected" if rule["asked"] == "surface" and rule["then"] != "ignore" else "")
    bits = [*([ANSWERS[answer]] if answer else []), *map(plain, rule["terms"])]
    return ", ".join(bits[:-1]) + " and " + bits[-1] if len(bits) > 1 else bits[0]


# --- the actions ---------------------------------------------------------------

class Action(NamedTuple):
    does: str             # in plain words
    cve: str | None       # the function of tools/vuln_stream.py that carries it out for a CVE, None: nothing to do
    surface: str | None   # the word of the layer for the same on a product of `attack_surface`, None: such a rule cannot have it


ACTIONS = {  # the strongest first
    "entry": Action("The next fire publishes an entry without triage: an agent researches and writes it, and it is verified like every entry", "raise_entry", "advisory"),
    "ignore": Action("It becomes no lead, whatever `lead` rule holds as well. An `entry` rule is stronger, and an exploited flaw is never ignored", None, "ignore"),
    "lead": Action("The next fire's research agent looks at it, and the relevance gate decides whether it becomes an entry", "raise_lead", "analyse"),
}


def rank(then: str) -> int:
    """0 is the strongest action."""
    return list(ACTIONS).index(then)


# --- the file --------------------------------------------------------------------

class Rules:
    """The file, read. `all` has each rule as {name, when, then, answer, terms, asked, line}, in the order of the file."""

    def __init__(self, rules: list[dict], limits: dict[str, int | float]):
        self.all, self.due_cap, self.lead_cap = rules, limits["due_per_fire"], limits["leads_per_fire"]
        self.drop_cvss = limits.get(DROP_CVSS)  # tools/check_run.py asks about a drop from this score on, None: never
        self.cve, self.surface = ([r for r in rules if r["asked"] == x] for x in ("cve", "surface"))
        self._by_name = {r["name"]: r for r in rules}
        self._ranked = sorted(self.cve, key=lambda r: rank(r["then"]))  # sorted() keeps the order of the file within one action

    def get(self, name) -> dict | None:
        return self._by_name.get(str(name))


def _where(text: str) -> list[dict[str, int]]:
    """The line of each key of each rule, in the order of the list below `rules:`."""
    out, inside = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if re.match(r"\S", line) and not line.startswith("#"):
            inside = line.startswith("rules:")
        elif inside and (m := re.match(r"\s+(- +)?([\w-]+):", line)):
            if m[1] or not out:
                out.append({"": n})
            out[-1][m[2]] = n
    return out


def load_rules(path: Path | None = None, groups=None) -> Rules:
    """The rules, or a ValueError that names everything wrong with the file and its line. There are no rules to fall back to.
    `path` is `RULES` when none is given. `groups` are the keys a rule may name, None leaves them unchecked."""
    path = Path(path or RULES)
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise ValueError(f"{path.name} could not be read ({type(exc).__name__}), so no rule makes an entry or a lead") from None
    try:
        doc = cp.parse_yaml_subset(text, source=path.name)
    except cp.ProfileError as exc:
        raise ValueError(f"{exc}, so no rule makes an entry or a lead") from None
    where, out, rules, names = _where(text), [], [], {}
    out += [f"unknown key {k!r}" for k in doc if k not in ("schema", "limits", "rules")]
    if doc.get("schema") not in (1, "1"):
        out.append("`schema` is not 1")
    given, limits = doc.get("limits"), {}
    given = given if isinstance(given, dict) else {}
    out += [f"limits: unknown key {k!r}" for k in given if k not in (*LIMITS, DROP_CVSS)]
    for k in LIMITS:
        if re.fullmatch(r"[1-9]\d{0,3}", str(given.get(k) or "")):
            limits[k] = int(given[k])
        else:
            out.append(f"limits: `{k}` is {given.get(k)!r}, not a whole number from 1 to 9999")
    if DROP_CVSS in given:
        if re.fullmatch(r"10(\.0)?|\d(\.\d)?", str(given[DROP_CVSS])):
            limits[DROP_CVSS] = float(given[DROP_CVSS])
        else:
            out.append(f"limits: `{DROP_CVSS}` is {given[DROP_CVSS]!r}, not a score from 0 to 10 with one digit after the point")
    listed = doc.get("rules")
    if not isinstance(listed, list) or not listed:
        out.append("`rules` is empty, so no rule makes an entry or a lead")
        listed = []
    for i, r in enumerate(listed):
        at = where[i] if i < len(where) else {}
        first = at.get("", "?")
        if not isinstance(r, dict):
            out.append(f"line {first}: a rule has a `name`, a `when` and a `then`")
            continue
        name = str(r.get("name") or "").strip()
        said = f"rule {name!r}" if name else f"rule {i + 1}"
        out += [f"line {at.get(k, first)}: {said}: unknown key {k!r}" for k in r if k not in ("name", "when", "then")]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 80:
            out.append(f"line {at.get('name', first)}: {said}: " + ("`name` is not made of small letters, digits and single hyphens, 80 at most" if name else "has no `name`"))
        elif name in names:
            out.append(f"line {at.get('name', first)}: {said} stands in line {names[name]} already")
        names.setdefault(name, at.get("name", first))
        then = str(r.get("then") or "").strip()
        if then not in ACTIONS:
            out.append(f"line {at.get('then', first)}: {said}: `then` is {then!r}, not one of {', '.join(ACTIONS)}")
        try:
            got = cp.rule_terms(str(r.get("when") or ""))
        except ValueError as exc:
            out.append(f"line {at.get('when', first)}: {said}: {exc}")
            continue
        for word, _, value, _ in got["terms"]:
            if word == "group" and groups is not None and value not in groups:
                out.append(f"line {at.get('when', first)}: {said}: {value!r} is no group of the list of well-known products. Groups: {', '.join(groups)}")
        if got["asked"] == "surface" and then in ACTIONS:
            if not ACTIONS[then].surface:
                out.append(f"line {at.get('then', first)}: {said}: `{then}` cannot be carried out for a product of attack_surface")
            elif then == "entry" and got["answer"] not in ("", "affected", "open"):
                out.append(f"line {at.get('when', first)}: {said}: an entry says that the version is affected, so {got['answer']!r} cannot have one")
        rules.append({"name": name, "when": got["text"], "then": then, "answer": got["answer"], "terms": got["terms"], "asked": got["asked"], "line": first})
    if out:
        raise ValueError(f"{path.name}: " + "; ".join(out))
    return Rules(rules, limits)


@functools.cache
def shipped() -> Rules:
    return load_rules()


def described(rules: Rules) -> list[dict]:
    """Each rule for a reader: its name, the query as written, the same in plain words, its action, and what it is asked about."""
    return [{"name": r["name"], "when": r["when"], "words": in_words(r), "then": r["then"], "asked": r["asked"]} for r in rules.all]


def text_of(rules: Rules, then: str) -> str:
    """The rules about any CVE with one action as a sentence or more, for the site."""
    mine = [r for r in rules.cve if r["then"] == then]
    what = {"entry": "gets an entry without triage", "lead": "becomes a lead"}.get(then, f"gets the action {then}")
    if not mine:
        return f"No rule is set by which a flaw {what}."
    return f"A flaw {what} when one of these rules holds. " + " ".join(f"{r['name']}: {in_words(r)}." for r in mine)


# --- asked about the row of a CVE --------------------------------------------------

class _Facts(dict):
    """The value of each word for one row, read when a rule asks for it."""

    def __init__(self, row: dict, judge: "Judge"):
        super().__init__()
        self.row, self.judge = row, judge

    def __missing__(self, word: str):
        read = WORDS[word].row
        self[word] = value = read(self.row, self.judge) if read else None
        return value


class Judge:
    """The rules, asked on one day. `products` is the list of well-known products as its own module reads it, `epss` {CVE id: value},
    `names` finds the id of a product (tools/vuln_names.py). A rule is asked when something of a flaw changed, and at each read
    while a finding or a lead waits. Another day alone raises nothing. An EPSS value that reaches the bar of a rule raises a flaw
    once, while no rule ever raised it (`by_value`, `needs`, and the read in tools/vuln_stream.py)."""

    def __init__(self, rules: Rules, products, today: date | str, epss: dict | None = None, names=None):
        self.rules, self.products, self.epss, self.names, self.returned = rules, products, epss or {}, names, False
        self.today = ve._day(today) if isinstance(today, str) else today

    def groups(self, row: dict) -> tuple | None:
        if not row.get("product") and not row.get("vendor"):
            return None
        return () if str(row["id"]).startswith("GHSA-") else self.products.groups(row.get("vendor"), row.get("product"))

    def known(self, row: dict) -> bool | None:
        groups = self.groups(row)
        return None if groups is None else bool(groups) and self.products.VENDOR_RUN not in groups

    def vendor(self, row: dict) -> str | None:
        name = self.products.vendor(row.get("vendor"), row.get("product"))
        return None if not name else name if name.startswith("vendor:") else "vendor:" + name.replace(" ", "-")

    def product(self, row: dict) -> str | None:
        """The product's id, "" for a named product without one: that is another product than any id of a rule."""
        return (self.names.product_id(row.get("vendor") or "", row["product"]) or "") if self.names and row.get("product") else None

    def _facts(self, row: dict) -> _Facts:
        return _Facts(row, self)

    def won(self, row: dict | None, returned: bool = False, then: str | None = None) -> dict | None:
        """The rule that decides: the strongest action first, then the first in the file. An `ignore` rule that holds is stronger than
        every `lead` rule, and it is not asked about an exploited flaw. `then` asks only the rules with that action. `returned`: a fire dropped the flaw and a new fact came up. None for a withdrawn record."""
        if not row or row.get("gone"):
            return None
        self.returned, facts = returned, self._facts(row)
        return next((r for r in self.rules._ranked if (then is None or r["then"] == then) and holds(r["terms"], facts)
                     and not (r["then"] == "ignore" and exploited(row))), None)

    def raises(self, row: dict | None, returned: bool = False) -> tuple[str, str] | None:
        """(action, name of the rule) of a flaw that something has to be done about, or None."""
        rule = self.won(row, returned)
        return (rule["then"], rule["name"]) if rule and ACTIONS[rule["then"]].cve else None

    def lacks_only(self, row: dict | None, word: str) -> bool:
        """Whether no rule raises the flaw and one would but for its words `word`. While the value of that word could not be read,
        nobody knows whether the rule holds, so a lead or a finding that waits is kept and not ended."""
        if not row or row.get("gone") or self.won(row):
            return False
        self.returned, facts = False, self._facts(row)
        return any(ACTIONS[r["then"]].cve and any(t[0] == word for t in r["terms"]) and all(t[0] == word or holds([t], facts) for t in r["terms"])
                   for r in self.rules.cve)

    def by_value(self) -> set[str]:
        """The flaws whose EPSS value meets the `epss` word of a rule that raises a flaw. Only for these can a new value alone
        have brought a flaw under a rule, so only these rows are asked again without a change of their record."""
        terms = [[t] for r in self.rules.cve if ACTIONS[r["then"]].cve for t in r["terms"] if t[0] == "epss"]
        return {c for c, v in self.epss.items() if any(holds(t, {"epss": v}) for t in terms)} if terms else set()

    def needs(self, row: dict | None, word: str) -> bool:
        """Whether the rule that raises the flaw asks for `word`: without that value the flaw would not be raised as it is now."""
        won = self.won(row)
        return bool(won) and ACTIONS[won["then"]].cve and any(t[0] == word for t in won["terms"])

    def then_of(self, name) -> str:
        """The action of a rule by its name, "" for a name that the file does not have."""
        return (self.rules.get(name) or {}).get("then", "")

    def reason(self, name: str, row: dict) -> str:
        """Why a rule raised the flaw, in the words of the history (tools/vuln_history.py)."""
        words = {(t[0], t[1] in _COMPARE) for t in (self.rules.get(name) or {}).get("terms", ()) if not t[3]}
        return "exploited" if exploited(row) else "public-exploit" if ("poc", False) in words else "critical" if ("cvss", True) in words else "rule"

    def misses(self, name: str, row: dict) -> list[str]:
        """The words of a rule that do not hold for the row, as written in the file."""
        self.returned, facts = False, self._facts(row)
        rule = self.rules.get(name)
        texts = rule["when"].split(" + ") if rule else []
        return [t for t, term in zip(texts, rule["terms"] if rule else ()) if not holds([term], facts)]

    def by_score(self, row: dict) -> bool:
        """Whether a rule that asks for a score raises the flaw. A `lead` rule does not while an `ignore` rule holds."""
        if row.get("gone"):
            return False
        won = self.won(row)
        facts = self._facts(row)
        if not won or not ACTIONS[won["then"]].cve:
            return False
        return any(ACTIONS[r["then"]].cve and any(t[0] == "cvss" and t[1] in _COMPARE for t in r["terms"]) and holds(r["terms"], facts) for r in self.rules.cve)

    def new_score(self, row: dict, was) -> bool:
        """Whether a rule that asks for a score raises the flaw now and did not with the score `was`, a number or None."""
        return self.by_score(row) and not self.by_score({**{k: v for k, v in row.items() if k != "score"}, **({"score": [was, "", ""]} if was is not None else {})})


# --- asked about a product of the attack surface -------------------------------------

def effective(policy: dict, rules: Rules | None = None) -> list[dict]:
    """The rules about products of `attack_surface`: those of the file, then those an old profile still holds. `urgent` of step one
    without `rules` becomes two rules a line. In the words of the layer: `entry` is `advisory`, `lead` is `analyse`."""
    lines = policy.get("rules") or [f"{o} + {u}" for u in policy.get("urgent") or [] for o in ("advisory: affected", "analyse: open")]
    return [{"name": r["name"], "text": r["when"], "outcome": ACTIONS[r["then"]].surface, "answer": r["answer"], "terms": r["terms"]} for r in (rules or shipped()).surface] \
        + [cp.layer_rule(line) for line in lines]


def facts_of(row: dict, fact: dict, component: dict, rule: dict, today: date, epss: dict) -> dict:
    """Every word of a rule with its value, None where nobody knows."""
    sev, ssvc = row["severity"], fact.get("ssvc") or {}
    score = ve.score(fact)
    known, held = ve._day(fact.get("published")), sev["basis"] == "held"  # rated low by the product's vendor: nobody states these words for the product
    return {"exploited": sev["exploited"], "kev": None if fact.get("kev") is None else sev["kev"],
            "poc": ssvc["exploitation"] in ("poc", "active") if ssvc.get("exploitation") and not held else None,
            "automatable": None if held or sev["basis"] == "none" else sev["automatable"], "total": None if held or sev["basis"] == "none" else sev["total"],
            "cvss": score["score"] if score else None, **(ve.vector_flags(score["vector"]) if score else dict.fromkeys(("network", "no-privileges", "no-user"))),
            "epss": epss.get(row["cve"]), "age": (today - known).days if known else None, "exploited-age": _since((flaw(row["cve"], fact, sev)["exploited"] or {}).get("since"), today),
            "surface": True, "exposed": component.get("exposure") == "internet-facing", "high-criticality": component.get("criticality") == "high",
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
            got = _COMPARE[compare](have, value) if compare in _COMPARE else value in have if isinstance(have, tuple) else have == value
        if got == negated:
            return False
    return True


def decide(row: dict, facts: dict, rules: list[dict]) -> tuple[str, str]:
    """(outcome, the name of the rule) of one row, or two empty strings. The order is that of ACTIONS. An advisory says that the version is
    affected, so where nobody can tell its rule makes an analyse instead, and that one keeps the place before `ignore`: only an `ignore`
    that takes `cannot-tell` by its own word (`cannot-tell`, `open`, `surface`) is meant for it and stops it. An `ignore` needs the word
    that nobody exploits the flaw: exploited or not readable is never hidden. Without an answer word it takes any row."""
    order = [a.surface for a in ACTIONS.values() if a.surface]
    unsure = row["answer"] == "cannot-tell" and any(r["outcome"] == "advisory" and holds(r["terms"], facts) for r in rules)  # an entry rule holds, and nobody can tell the version
    best, rank = ("", ""), float(len(order))
    for r in rules:
        want, outcome, mine = r["answer"], r["outcome"], float(order.index(r["outcome"]))
        if not holds(r["terms"], facts):
            continue
        if outcome == "ignore":
            if facts["exploited"] is not False or want and row["answer"] != want and not (want == "open" and row["answer"] in OPEN) or unsure and not want:
                continue
        elif outcome == "advisory":
            if row["answer"] not in OPEN:
                continue
            if row["answer"] != "affected":
                outcome, mine = "analyse", order.index("analyse") + 0.5  # a rule written for a lead names the reason better
        elif row["answer"] != (want or "affected") and not (want == "open" and row["answer"] in OPEN):
            continue
        if mine < rank:
            best, rank = (outcome, r["name"]), mine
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


def advisories(rows: list[dict], updates: list[dict], estate, facts: dict, stamp: str, rules: Rules | None = None) -> list[dict]:
    """One computed advisory for each update that closes a row with the outcome `advisory`. `updates` is `vuln.tasks()`.
    `placed()` says which entry carries its text."""
    of, out = {(r["component"], r["cve"]): r for r in rows if r["outcome"] == "advisory"}, []
    order = [r["name"] for r in effective(estate.policy, rules)]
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
                    "rule": won, "sentences": said, "entry": None, "wait": None, "computed_at": stamp})
    return sorted(out, key=lambda a: (not any(c["exploited"] for c in a["cves"]), -len(a["cves"]), a["component"], str(a["update"])))


def placed(advisories: list[dict], entries: list[dict], waits: dict[str, dict], product_id=lambda label: None) -> list[dict]:
    """The advisories with what the store holds on each: {state, entry, held_by, references, wait}. `entries` are the
    published entries, `waits` the notes of `advisory-wait` by id, `product_id` gives the id of an affected product's
    name. `held_by` has only entries about the advisory's own product: one flaw of PHP stands in the entry of a printer
    and in that of a firewall. `references` are the other entries on its CVEs, for a new entry to link. Exploited ones first, then
    the highest score. Nothing here judges, and nothing sets a priority: the agent that writes the entry does."""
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
    return sorted(out, key=lambda a: (not any(c["exploited"] for c in a["cves"]), -max(((c.get("cvss") or {}).get("score") or 0 for c in a["cves"]), default=0)))


def load(rows: list[dict]) -> str:
    n = Counter(r["outcome"] for r in rows)
    return f"{n['advisory']} rows for an advisory, {n['analyse']} to analyse, {n['ignore']} set aside by an ignore rule"

#!/usr/bin/env python3
"""The rules of the computed vulnerability layer. Pure functions, no network, no clock, no model.

    matches(record, rule)                       which rows of a CVE record name the product
    evaluate(fact, component, rule, today, ...) affected | fixed-installed | not-affected | cannot-tell,
                                                with the reason, the evidence, the fix and the class

`tools/vuln.py` is the command. Design and limits: docs/vulnerability-layer.md. The naming
table with the version scheme of each product: config/product-names.yaml.

A comparison of versions never says "not affected". It says `fixed-installed`: the version is at
or above the fix the record names, under a rule marked tested for the product, in a record of the
author the naming table trusts for it. Whether the vendor asks for more than the update stands in
no record (`FIXED_NOTE`). `not-affected` needs the vendor's statement or a person's answer. Any
doubt ends in `cannot-tell` with the reason, and a second reader that shares no code with this
one (tools/vuln_readback.py) has to agree.
"""
from __future__ import annotations

import re
from datetime import date

import vuln_readback as rb

ANSWERS = ("affected", "cannot-tell", "fixed-installed", "not-affected")  # the worst first: several rows, the worst counts
WORDS = {"affected": "affected", "cannot-tell": "cannot tell", "fixed-installed": "fixed version installed, by the record", "not-affected": "not affected"}
# The same answers in the words of CSAF, for other tools. "Fixed" says less there than FIXED_NOTE does here.
# CSAF has no word for "cannot tell": `under_investigation` promises that somebody looks into it and will publish the result.
VEX = {"affected": "known_affected", "fixed-installed": "fixed", "not-affected": "known_not_affected"}
FIXED_NOTE = "A comparison of versions does not say whether the vendor asks for more than the update"

# reason -> (the answer it belongs to, what it means and what settles it)
REASONS = {
    "version-listed": ("affected", "the record lists this version"),
    "in-range": ("affected", "the version lies below the fix of its own branch"),
    "no-fix-in-branch": ("affected", "the version is in the range, and the ranges of the record name no fix in its own branch"),
    "open-range": ("affected", "the version is in a range without an end: the ranges of the record name no fix for this branch"),
    "erratum-after-patch-date": ("affected", "if the package is installed: its erratum is not older than the last full update, or nobody stated that day"),
    "no-fix-if-installed": ("affected", "if the package is installed: the vendor has no fix yet for the package that is open"),
    "fixed-in-branch": ("fixed-installed", "at or above the fix the record names for its own branch"),
    "vendor-range": ("fixed-installed", "inside a range the record calls unaffected"),
    "vendor-says-so": ("not-affected", "the vendor states this product as not affected"),
    "errata-installed": ("fixed-installed", "every erratum is older than the last full update"),
    "vendor-list": (None, "the vendor's own list of affected and fixed versions says so"),
    "vendor-list-silent": ("cannot-tell", "the vendor's list names the flaw and not this version: its advisory settles it"),
    "vendor-list-contradicts": ("cannot-tell", "the vendor's list calls the version affected and an older one of the branch fixed: its advisory settles it"),
    "vendor-bulletin": ("cannot-tell", "a bulletin of the vendor names the flaw and gives no versions as data: read it"),
    "answered-by-person": (None, "a person of the organization answered this"),
    "version-missing": ("cannot-tell", "the profile states no version: add it"),
    "more-than-update": ("cannot-tell", "the vendor asks for more than the update: check that it is done"),
    "record-outdated": ("cannot-tell", "the vendor corrected the fix in its advisory and not in the CVE record: update to the corrected version"),
    "version-old": ("cannot-tell", "the version in the profile is too old to rely on: check it and renew its date"),
    "updates-itself": ("cannot-tell", "the product updates itself: check that the update arrived"),
    "hosted-service": ("cannot-tell", "a cloud service without a version: the provider's notice settles it"),
    "patch-date-missing": ("cannot-tell", "the profile states no `patched_through` date: add it"),
    "package-needed": ("cannot-tell", "it depends on an installed package: check whether it is there"),
    "package-not-listed": ("cannot-tell", "the package is not in the profile's `packages`: check whether it is installed"),
    "bundled-part": ("cannot-tell", "the flaw is in a part shipped with the product: check the part's own version"),
    "branch-not-listed": ("cannot-tell", "the record does not name this branch: the vendor's advisory settles it"),
    "open-elsewhere": ("cannot-tell", "the record calls our branch unaffected and leaves the range of an older branch without an end: the vendor's advisory settles it"),
    "single-versions": ("cannot-tell", "the record names single versions without an end: the vendor's advisory settles it"),
    "list-without-ranges": ("cannot-tell", "the record is a list of versions and ours is not in it: the vendor's advisory or checker settles it"),
    "version-form": ("cannot-tell", "a version is written in a form the rule cannot read: the vendor's advisory settles it"),
    "bound-short": ("cannot-tell", "the record names the release and not the build we run: the vendor's advisory names the fixed build"),
    "fix-later": ("cannot-tell", "the record names a later fix in our branch, or calls a fixed version affected again: the vendor's advisory settles it"),
    "readers-disagree": ("cannot-tell", "it looks fixed, but a second reading of the record contradicts it: the vendor's advisory settles it"),
    "scheme-changed": ("cannot-tell", "the vendor changed its version numbers (26.4 and 2026.4): compare by hand"),
    "range-broken": ("cannot-tell", "the record states a range that ends before it starts"),
    "ranges-overlap": ("cannot-tell", "one range says fixed and another still covers this version: the vendor's advisory settles it"),
    "below-range": ("cannot-tell", "older than every version the record names: the vendor's advisory settles it"),
    "hotpatch-build": ("cannot-tell", "a hotpatched build is lower than the build of the same update: check the update history"),
    "hotfix-build": ("cannot-tell", "a hotfix build has no place in the version order: the vendor's advisory settles it"),
    "default-affected": ("cannot-tell", "the record calls every version it does not name affected"),
    "not-vendor-record": ("cannot-tell", "it looks fixed, but this record has another author than the naming table trusts: the vendor's advisory settles it"),
    "rule-untested": ("cannot-tell", "it looks fixed, but no test covers this product's version rule yet: the vendor's advisory settles it"),
    "name-unconfirmed": ("cannot-tell", "the record names something similar: is it this product?"),
    "vendor-investigates": ("cannot-tell", "the vendor is still looking into it"),
    "no-statement": ("cannot-tell", "the vendor has no statement for this product"),
    "source-unread": ("cannot-tell", "a source could not be read or its answer is too old: run the update again"),
}
SCHEMES = ("dotted", "panos", "netscaler", "vsphere", "esx", "milestone", "plus", "list", "words", "rpm")
SERIOUS = ("important", "critical")  # Red Hat's own rating of a flaw in its product
SELF_MANAGED = {"automatic": "updates-itself", "hosted": "hosted-service"}
CLEARED = ("fixed-installed", "not-affected")  # both have to pass `_guard`
STATEMENT_DAYS = 7    # an older vendor statement supports neither
# A record that only cannot be read speaks neither for nor against what the vendor's list says.
SILENT = ("rule-untested", "single-versions", "list-without-ranges", "branch-not-listed", "version-form", "vendor-list-silent")
COMPARED = ("fixed-in-branch", "vendor-range")  # `fixed-installed` by comparing versions with a record
NOTE_DAYS, OLD_DAYS = 60, 180  # an older version is named, then no longer supports `fixed-installed`

BRANCH_END = 10**9
_OPEN = {"", "*", "0", "0.0", "0.0.0", "unspecified", "n/a"}
_ALL = {"all", "all versions", "*"}
_HOTPATCH = re.compile(r"hot-?patch", re.I)
_HOTFIX = re.compile(r"hot-?fix|\bE?HF\d*\b|\bENG\b", re.I)
_EDITION = re.compile(r"\bFIPS\b|\bNDcPP\b", re.I)


# --- names -------------------------------------------------------------------

def fold(text) -> str:
    return re.sub(r"\s+", " ", str(text or "").strip().lower())


def pair(line: str) -> tuple[str, str]:
    """'Vendor | Product' or 'Vendor | Product | CVE-…' -> the two folded names."""
    parts = [fold(p) for p in line.split(" | ")]
    return parts[0], parts[1]


def _is(name: tuple[str, str], pattern: tuple[str, str]) -> bool:
    if name[0] != pattern[0]:
        return False
    return name[1].startswith(pattern[1][:-1]) if pattern[1].endswith("*") else name[1] == pattern[1]


def _similar(rule: dict, text: str) -> bool:
    if rule.get("like"):
        return re.search(rule["like"], text) is not None
    names = {pair(n)[1].rstrip("*").strip() for n in rule["cve"]}
    return any(n and re.search(r"(?<!\w)" + re.escape(n) + r"(?!\w)", text) for n in names)


# What a vendor adds to the name of a platform without meaning another one. "Windows Server 2022, 23H2 Edition" is another one.
_SAME_PLATFORM = re.compile(r"( for (x64|x86|arm64|32-bit|64-bit)(-based)? systems)?( \(server core installation\))?")
_IN_NAME = re.compile(r"(.*\D) (\d+(?:\.\d+)*)(?:\.\*)?")  # "red hat build of keycloak 26.4"


def _on(platform: str, names: set[str]) -> bool:
    """Whether a platform of a record is one of `names`, whole or with an ending of `_SAME_PLATFORM`."""
    return any(platform.startswith(n) and _SAME_PLATFORM.fullmatch(platform[len(n):]) for n in names)


def _other_branch(name: tuple[str, str], ok: list[tuple[str, str]]) -> bool:
    """The product, with another branch than ours in its name: "… Keycloak 26.6.8" when the rule names 26.4.
    A whole number in our own name ("Windows Server 2019") is another product and no branch."""
    said = _IN_NAME.fullmatch(name[1])
    return said is not None and any(v == name[0] and (m := _IN_NAME.fullmatch(p)) and "." in m[2] and m[1] == said[1] for v, p in ok)


def matches(record: dict, rule: dict) -> tuple[str, list[dict], list[dict]] | None:
    """(kind, rows, beside) or None. Kinds: `name` the vendor's exact strings, `part` something the
    product ships, `branch` only another branch of a product that has the branch in its name, `like`
    only a similar name, `text` a record without a product name whose text mentions the product.
    The last three never decide, they are shown. `beside`: parts and similar names in the same
    record. They keep a named row from being cleared."""
    ok, part, other = ([pair(n) for n in rule.get(k) or []] for k in ("cve", "parts", "other"))
    own = {p for _, p in ok}
    hit, parts, branch, like, nameless = [], [], [], [], True
    for i, row in enumerate(record["affected"]):
        name = (fold(row.get("vendor")), fold(row.get("product")))
        nameless &= name[1] in ("", "n/a", "unknown", "unspecified")
        row = {**row, "at": f"affected[{i}]"}
        if any(_is(name, p) for p in ok):
            hit.append(row)
        elif any(_is(name, p) for p in part) and any(_on(fold(x), own) for x in row.get("platforms") or []):
            parts.append(row)
        elif any(_is(name, p) for p in other):
            continue
        elif _other_branch(name, ok):
            branch.append(row)
        elif _similar(rule, name[1]) or _similar(rule, " ".join(name)):
            like.append(row)
    for kind, rows in (("name", hit), ("part", parts), ("branch", branch), ("like", like)):
        if rows:
            seen = [("part", r) for r in parts if kind != "part"] + [("like", r) for r in like if kind != "like"]
            return kind, rows, [{"kind": k, "vendor": r.get("vendor"), "product": r.get("product")} for k, r in seen]
    if nameless and _similar(rule, fold(record.get("title")) + " " + fold(record.get("text"))):
        return "text", [], []
    return None


# --- versions ----------------------------------------------------------------

def _numbers(s: str) -> tuple | None:
    return tuple(int(x) for x in s.split(".")) if re.fullmatch(r"\d+(\.\d+)*", s) else None


def parse(scheme: str, text: str) -> tuple | None:
    """A version as a comparable tuple, None in a form this scheme does not cover."""
    s = (text or "").strip()
    m = re.fullmatch(r"(\d+(?:\.\d+)*)\.\*", s)
    if m:  # "7.4.*" as an upper bound: the whole branch
        return _numbers(m[1]) + (BRANCH_END,)
    if scheme == "panos":
        m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)(?:-h(\d+))?", s)
        return m and (int(m[1]), int(m[2]), int(m[3]), int(m[4] or 0))
    if scheme == "netscaler":
        m = re.fullmatch(r"(\d+)\.(\d+)-(\d+)\.(\d+)", s)
        return m and tuple(int(x) for x in m.groups())
    if scheme == "vsphere":  # the update letter counts: 8.0 U3m comes before 8.0 U3n
        m = re.fullmatch(r"(\d+)\.(\d+)(?: ?U(\d+)([a-z]?))?", s)
        if m and int(m[1]) <= 8:
            return (int(m[1]), int(m[2]), int(m[3] or 0), ord(m[4]) - 96 if m[4] else 0)
        m = re.fullmatch(r"(\d+)\.(\d+)(?:\.(\d+))?(?:\.(\d+))?", s)
        return m and int(m[1]) > 8 and tuple(int(x or 0) for x in m.groups()) or None
    if scheme == "esx":  # one build number per branch decides, whatever the update is called
        m = re.fullmatch(r"ESXi(\d)(\d)U\d+[a-z]*-(\d+)", s) or re.fullmatch(r"ESXi-?(\d+)\.(\d+)[\d.]*-(\d+)", s)
        if m:
            return tuple(int(x) for x in m.groups())
        m = re.fullmatch(r"(\d+)\.(\d+)", s)
        return m and (int(m[1]), int(m[2]), 0)
    if scheme == "milestone":  # 10.1.0-M1 and 10.1.0-RC1 come before 10.1.0
        m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)(?:[-.]?(M|RC)(\d+))?", s)
        return m and (int(m[1]), int(m[2]), int(m[3]), {None: 9, "RC": 1, "M": 0}[m[4]], int(m[5] or 0))
    if scheme == "plus":  # 12.2.8+security-04 comes after 12.2.8
        m = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)(?:\+security-(\d+))?", s)
        return m and (int(m[1]), int(m[2]), int(m[3]), int(m[4] or 0))
    return _numbers(s)


def _pad(a: tuple, b: tuple) -> tuple[tuple, tuple]:
    n = max(len(a), len(b))
    return a + (0,) * (n - len(a)), b + (0,) * (n - len(b))


def lt(a: tuple, b: tuple) -> bool:
    a, b = _pad(a, b)
    return a < b


def le(a: tuple, b: tuple) -> bool:
    a, b = _pad(a, b)
    return a <= b


def _upper(scheme: str, text: str) -> tuple | None:
    """A bound. PAN-OS records sometimes give all fixes of a branch in one field."""
    if scheme == "panos" and "," in text:
        all_ = [parse(scheme, p) for p in text.split(",")]
        return None if None in all_ else max(all_)
    return parse(scheme, text)


def _years(a: tuple, b: tuple | None) -> bool:
    """One is counted in years (2026.4) and the other is not (26.4)."""
    return bool(a and b and a[0] and b[0]) and (a[0] > 1900) != (b[0] > 1900)


def _short(text: str, ours: str) -> bool:
    """`text` is only the beginning of our version: "through 10.1" may mean all of 10.1, and
    "before 12.3.2" does not say which build of 12.3.2 has the fix. "12.3.2.0" says no more."""
    text, ours = ("".join(t.lower().split()) for t in (text, ours))
    if text.count(".") > 2:
        text = re.sub(r"(\.0+)+$", "", text)
    return ours.startswith(text) and len(ours) > len(text) and not ours[len(text)].isdigit()


class _Range:
    """One affected or unaffected range of a record, both bounds readable."""

    def __init__(self, lo, hi, closed, entry):
        self.lo, self.hi, self.closed = lo, hi, closed
        self.status, self.changes = entry.get("status"), entry.get("changes") or []
        self.lo_text = entry.get("version") or "0"
        self.hi_text = entry.get("lessThan") or entry.get("lessThanOrEqual") or "*"

    def holds(self, v) -> bool:
        return le(self.lo, v) and (self.hi is None or (le(v, self.hi) if self.closed else lt(v, self.hi)))

    def ended(self, v) -> bool:
        return self.hi is not None and not (le(v, self.hi) if self.closed else lt(v, self.hi))

    @property
    def fix(self) -> str | None:
        return None if self.hi is None or self.hi[-1] == BRANCH_END else ("after " if self.closed else "") + self.hi_text

    def __str__(self) -> str:
        return f"{self.lo_text} {'through' if self.closed else 'to before'} {self.hi_text}"


# --- what a record states, compared with nothing --------------------------------
# For state/cve_facts/ (tools/vuln_facts.py): the ranges of a product as a matcher of another project may take them. No scheme of the
# naming table is asked and no two versions are compared, so nothing here can say that a range is broken or that a version is fixed.

STATED_MAX = 50  # the ranges, the single versions and the fixed versions that are kept of one product
_STATED = re.compile(r"[0-9A-Za-z][0-9A-Za-z._+:~-]{0,79}", re.A)  # one version: no space, no sign of comparison, no quote
_WILD = re.compile(r"(?:^|[._-])[xX*](?:[._-]|$)")                  # "9.0.x", "7.4.*": a branch, not a version
_SCHEME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,39}", re.A)
# Two versions in one text, which many authors write for a range: "3.1.9-3.6.3", "V2.0~V3.1.1". Either the text starts with a
# digit (after an optional "v") and a part behind a hyphen or a tilde starts so again, or a dotted number stands on both sides of
# one. It errs to one side only: a revision ("2.0-1"), a build ("15.5.1-055") and a date with hyphens count as two versions as
# well, because nothing here can tell them from a range. A pre-release ("1.0-beta"), a build behind a plus and a name in front
# of a version ("Fuji-16.9.5") are one version. A text that ends with a sign is taken with them: "2.2+" reads as 2.2 and later.
# Space, comma, a sign of comparison and "*" never reach it: `_STATED` refuses them.
SPAN = re.compile(r"\A[vV]?\d.*[-~][vV]?\d|\d\.\d.*[-~].*\d\.\d|[-+~:._]\Z", re.A)


def stated_version(text) -> str:
    """A version as its record writes it, "" when it is none a matcher can take: empty, words ("before 1.2", "all"), a wildcard, or
    longer than 80 characters. The text is from outside, so only letters, digits and `._+:~-` pass, with a digit among them."""
    s = text.strip() if isinstance(text, str) else ""
    return s if _STATED.fullmatch(s) and re.search(r"\d", s, re.A) and not _WILD.search(s) else ""


def spans(text: str) -> bool:
    """Whether a version text that `stated_version` passes may hold two versions (SPAN). Such an item of `versions` stays as its
    record writes it, nothing is split, and its product is never complete: a matcher that compares it as text would find no
    version between the two."""
    return bool(SPAN.search(text))


def stated_entry(entry) -> dict | None:
    """One entry of `versions[]` in plain words, None when it says nothing about what is affected (an `unaffected` entry).
    {"range": {scheme, introduced, fixed | last_affected}} for a range with a stated start, {"version": "1.2.3"} for one exact
    version, and `fixed` with the versions the entry names as fixed. `unclear` says that the entry states more than that, or
    something else: another shape, the status `unknown`, a version in words, a single version whose text may hold two (`spans`), a
    scheme that is no word, or `changes[]`. An entry
    with `changes[]` keeps the range of its own bounds, and it is clear only when the one change repeats the fix (`unaffected`
    at the version the range ends before). An open end (`*`) gives a range with `introduced` alone, and a start that means
    "from the first version" gives "0"."""
    if not isinstance(entry, dict):
        return {"unclear": True}
    status = entry.get("status")
    if status == "unaffected":
        return None
    low, less, through, kind, steps = (entry.get(k) for k in ("version", "lessThan", "lessThanOrEqual", "versionType", "changes"))
    changes = steps if isinstance(steps, list) else []
    fixed = [v for c in changes if isinstance(c, dict) and c.get("status") == "unaffected" and (v := stated_version(c.get("at")))]
    if status != "affected" or less and through:
        return {"unclear": True, "fixed": fixed}
    scheme = kind if isinstance(kind, str) and _SCHEME.fullmatch(kind) else None
    again = len(changes) == 1 and isinstance(changes[0], dict) and changes[0].get("status") == "unaffected" and through is None \
        and isinstance(less, str) and isinstance(changes[0].get("at"), str) and changes[0]["at"].strip() == less.strip()
    more = {"unclear": True} if steps and not again or kind not in (None, "") and scheme is None else {}
    first = "0" if fold(low) in _OPEN else stated_version(low)
    if less is None and through is None:
        more = {"unclear": True} if more or spans(first) else {}
        return {"version": first, **more, **({"fixed": fixed} if fixed else {})} if first and first != "0" else {"unclear": True, "fixed": fixed}
    end = less if through is None else through
    end = end.strip() if isinstance(end, str) else ""  # a number is no version: 1.10 would arrive as 1.1
    last = "" if end == "*" else stated_version(end)
    if not first or end != "*" and not last:
        return {"unclear": True, "fixed": fixed}
    name = "fixed" if through is None else "last_affected"
    return {"range": {**({"scheme": scheme} if scheme else {}), "introduced": first, **({name: last} if last else {})},
            "fixed": list(dict.fromkeys([*([last] if last and through is None else []), *fixed])), **more}


def stated(row: dict) -> dict:
    """{ranges, versions, fixed_versions, ranges_complete, ranges_cut, versions_cut} of one `affected` row of a record.
    `ranges_complete` says that every statement of the row about what is affected stands in `ranges` and `versions`. It never
    says that everything else is safe. It is false when the row has no `versions[]`, when its `defaultStatus` is `affected`, when
    an entry is unclear (`stated_entry`, a single version that may be a range in one text among them), and when a list was cut at STATED_MAX. `ranges_cut` and `versions_cut` count what the
    cut left out, and stand only where it did."""
    entries = row.get("versions") if isinstance(row.get("versions"), list) else []
    ranges, versions, fixed, whole = {}, {}, {}, bool(entries) and row.get("defaultStatus") != "affected"
    for e in entries:
        got = stated_entry(e)
        if got is None:
            continue
        whole = whole and not got.get("unclear")
        fixed.update(dict.fromkeys(got.get("fixed") or ()))
        if "range" in got:
            ranges.setdefault(tuple(got["range"].items()), got["range"])
        elif "version" in got:
            versions.setdefault(got["version"])
    whole = whole and max(len(ranges), len(versions), len(fixed)) <= STATED_MAX
    cut = {k: n - STATED_MAX for k, n in (("ranges_cut", len(ranges)), ("versions_cut", len(versions))) if n > STATED_MAX}
    return {"ranges": list(ranges.values())[:STATED_MAX], "versions": list(versions)[:STATED_MAX], "fixed_versions": list(fixed)[:STATED_MAX], "ranges_complete": whole, **cut}


def _by_version(row: dict, ours: str, rule: dict) -> tuple:
    """(answer, reason, detail, fix) of one row for one installed version. What clears it
    here still has to pass `evaluate`."""
    scheme, depth, entries = rule["scheme"], int(rule["branch"]), row.get("versions") or []
    branch = lambda t: _pad(t, (0,) * depth)[0][:depth]  # noqa: E731
    exact = [e for e in entries if fold(e.get("version")) == fold(ours) and not e.get("lessThan") and not e.get("lessThanOrEqual")]
    if any(e.get("status") == "affected" for e in exact):
        return "affected", "version-listed", ours, None
    if entries and all(e.get("status") == "unaffected" and fold(e.get("version")) in _ALL and not any(e.get(k) for k in ("changes", "lessThan", "lessThanOrEqual")) for e in entries):
        return "not-affected", "vendor-says-so", "all versions unaffected", None
    if scheme in ("list", "words"):
        return "cannot-tell", "list-without-ranges", f"{len(entries)} versions listed", None
    if scheme != "panos" and _HOTFIX.search(ours):
        return "cannot-tell", "hotfix-build", ours, None
    v = parse(scheme, ours)
    if v is None or v[-1] == BRANCH_END:
        return "cannot-tell", "version-form", f"our version {ours!r}", None

    # What cannot be read stays as a doubt: (reason, detail, whether it concerns our branch or may).
    ranges, doubts, named = [], [], []  # named: (branch, status) of every row with an end, also one whose end cannot be read
    for e in entries:
        lo_text, closed = str(e.get("version") or ""), "lessThanOrEqual" in e
        hi_text = e.get("lessThan") or e.get("lessThanOrEqual")
        if _EDITION.search(f"{lo_text} {hi_text or ''}"):
            continue  # another edition, stated as such
        x = re.fullmatch(r"(\d+(?:\.\d+)*)((?:\.x)+)", lo_text)
        lo = (0,) if fold(lo_text) in _OPEN else parse(scheme, x[1] if x else lo_text) or (_numbers(x[1]) if x else None)
        if not hi_text and x and lo is not None:  # "9.0.x.x" alone is that whole branch
            ranges.append(_Range(_numbers(x[1]), _numbers(x[1]) + (BRANCH_END,), True, {**e, "lessThanOrEqual": lo_text}))
            named.append((branch(lo), e.get("status")))
            continue
        ours_or_open = lo is None or lo == (0,) or not depth or branch(lo) == branch(v)
        if not hi_text:
            doubts.append(("single-versions", lo_text[:40] or "no version stated", ours_or_open))
            continue
        named += [(branch(lo), e.get("status"))] if lo else []
        hi = None if hi_text == "*" else _upper(scheme, hi_text)
        if hi_text != "*" and hi is None:
            if lo is None or le(lo, v):  # a range that starts above us cannot concern us
                doubts.append(("hotfix-build" if _HOTFIX.search(hi_text) else "version-form", hi_text[:40], ours_or_open))
            continue
        if lo is None:
            if hi and (lt(hi, v) if closed else le(hi, v)) and not _years(v, hi):
                continue  # the start is unreadable, but the range ends below our version
            doubts.append(("version-form", lo_text[:40], True))
        elif _years(v, hi) or _years(lo, hi) or _years(v, lo):
            doubts.append(("scheme-changed", f"{lo_text} to {hi_text}", True))
        elif hi and not lt(lo, hi) and not (closed and le(lo, hi)):
            doubts.append(("range-broken", f"{lo_text} to {hi_text}", True))
        elif scheme != "panos" and _short(hi_text, ours) or closed and (_short(hi_text, ours) or scheme == "esx" and hi and hi[-1] == 0):
            doubts.append(("bound-short", f"{lo_text} through {hi_text}, ours is {ours}", True))
        else:
            ranges.append(_Range(lo, hi, closed, e))

    affected = [r for r in ranges if r.status == "affected"]
    own = [r for r in affected if r.hi and branch(r.hi) == branch(v)]
    # Only an unreadable statement about our own branch, or one that may be, stands in the way.
    blocking = next((d for d in doubts if d[2]), None) if own and depth else next(iter(doubts), None)
    inside = [r for r in affected if r.holds(v)]

    if own and scheme == "panos" and not any(r.closed or r.hi[-1] == BRANCH_END for r in own):
        return _by_hotfix(own, v, ours, blocking, [r for r in inside if r not in own])
    if own:  # the vendor states an end for our branch: that range decides
        covering = [r for r in own if r.holds(v)]
        if covering:
            ended = [r for r in own if r.ended(v)]
            if ended:
                return "cannot-tell", "ranges-overlap", f"{ended[0]} and {covering[0]}", None
            r = max(covering, key=lambda r: _pad(r.hi, (0,) * 6)[0])
            if r.fix is None:
                return "affected", "no-fix-in-branch", f"all of {r.hi_text}", None
            return "affected", "in-range", str(r), r.fix
        if blocking:
            return "cannot-tell", *blocking[:2], None
        if all(lt(v, r.lo) for r in own):
            return "cannot-tell", "below-range", f"{ours} lies below {own[0].lo_text}", None
        if inside and rule.get("overlap") != "own-branch":
            return "cannot-tell", "ranges-overlap", f"{own[0]} and {inside[0]}", None
        for r in own:
            for c in r.changes:
                at = parse(scheme, c.get("at"))
                if at is None or branch(at) == branch(v) and (lt(v, at) or c.get("status") != "unaffected"):
                    return "cannot-tell", "fix-later", f"{c.get('at')} is {c.get('status')}"[:60], r.fix
        if depth == 2 and all(min(len(r.lo), len(r.hi), len(v)) > 2 and 0 < r.lo[2] == r.hi[2] < v[2] for r in own):
            # "8.0 U2 to before 8.0 U2e" is about one release line and says nothing about 8.0 U3
            return "cannot-tell", "branch-not-listed", f"named: {own[0]}, nothing for our release", None
        r = max((r for r in own if r.ended(v)), key=lambda r: _pad(r.hi, (0,) * 6)[0])
        return "fixed-installed", "fixed-in-branch", f"{ours} {'>' if r.closed else '>='} {r.hi_text}", r.fix

    # F5 writes one row a branch, and "13.1.0 to *" says that 13.1 gets no fix. It says nothing about 17.5.
    elsewhere = [r for r in inside if _only_its_branch(r, v, branch, depth, named)]
    inside = [r for r in inside if r not in elsewhere]
    if inside:
        ends = [r for r in affected if not depth and r.ended(v)]
        if ends:
            return "cannot-tell", "ranges-overlap", f"{ends[0]} and {inside[0]}", None
        r = min(inside, key=lambda r: (r.hi is None, r.hi or ()))
        if r.changes and scheme != "panos":  # an open range whose fixes are hotfix builds (F5)
            at = [_numbers(re.sub(r"^[A-Za-z-]+|-[A-Za-z]+$", "", str(c.get("at") or ""))) for c in r.changes]
            if None in at or not all(lt(v, a) for a in at) or any(c.get("status") != "unaffected" for c in r.changes):
                return "cannot-tell", "hotfix-build", ", ".join(str(c.get("at")) for c in r.changes)[:80], None
            return "affected", "open-range", str(r), "hotfix " + min(zip(at, r.changes), key=lambda p: p[0])[1]["at"]
        if r.fix is None:
            return "affected", "open-range" if r.hi is None else "no-fix-in-branch", str(r), None
        return "affected", "no-fix-in-branch", str(r), r.fix
    if blocking:
        return "cannot-tell", *blocking[:2], None
    # An open range that starts in an older branch ("13.4.42 to *") was written before ours existed.
    good = next((r for r in ranges if r.status == "unaffected" and not r.changes and r.holds(v)
                 and (r.lo == (0,) or not depth or branch(r.lo) == branch(v))), None)
    if good and elsewhere:  # two readings of one record, and the false one could be the all-clear
        return "cannot-tell", "open-elsewhere", f"unaffected {good}, affected {elsewhere[0]}", None
    if good:
        return "fixed-installed", "vendor-range", str(good), None
    ends = ", ".join(str(r) if r in elsewhere else r.hi_text for r in affected)[:80]
    return "cannot-tell", "branch-not-listed", f"named: {ends or 'nothing for our branch'}", None


def _only_its_branch(r: _Range, v: tuple, branch, depth: int, named: list[tuple]) -> bool:
    """Whether an affected range without an end is about its own branch and not about ours: the same row names a
    higher branch. When the next one it names is unaffected and lies above us, the range reaches to there."""
    if r.hi is not None or not depth or len(r.lo) < depth or not any(r.lo) or branch(r.lo) == branch(v):
        return False
    after = sorted((b, status != "unaffected") for b, status in named if b > branch(r.lo))
    return bool(after) and (after[0][1] or after[0][0] <= branch(v))


def _by_hotfix(own: list[_Range], v: tuple, ours: str, blocking, elsewhere: list[_Range]) -> tuple:
    """PAN-OS: every maintenance release has a fix of its own, 11.1.13-h7 and 11.1.10-h27 for one
    flaw. `lessThan` is only one of them, often the lowest, the others stand in `changes`."""
    fixes, again = {}, []  # fix -> (text, where its range starts)
    for r in own:
        for text, status in [(t.strip(), "unaffected") for t in r.hi_text.split(",")] + [(str(c.get("at")), c.get("status")) for c in r.changes]:
            at = parse("panos", text)
            if at is None:
                return "cannot-tell", "version-form", text[:40], None
            if at[:2] == v[:2] and status == "unaffected":
                fixes[at] = (text, min(r.lo, fixes[at][1]) if at in fixes else r.lo)
            elif at[:2] == v[:2]:
                again.append(at)
    start = min(r.lo for r in own)
    if lt(v, start):
        return "cannot-tell", "below-range", f"{ours} lies below {own[0].lo_text}", None
    same, above, top = sorted(f for f in fixes if f[:3] == v[:3]), sorted(f for f in fixes if f > v), max(fixes)
    if any(a <= v and not any(a < f <= v for f in fixes) for a in again):
        return "affected", "in-range", "affected again after an earlier fix", fixes[above[0]][0] if above else None
    if same and v < same[0] or not same and above:
        fix, lo = fixes[same[-1] if same else above[0]]
        if lt(v, lo):
            return "cannot-tell", "below-range", f"the record begins at another release than {ours}, its next fix is {fix}", fix
        return "affected", "in-range", f"fixed in {fix}", fix
    text = fixes[same[-1] if same else top][0]
    if not same and all(0 < r.lo[2] == top[2] for r in own):
        return "cannot-tell", "branch-not-listed", f"named: {own[0]}, nothing for our release", None
    if blocking:
        return "cannot-tell", *blocking[:2], None
    if same and v < same[-1] or again and max(again) > v:
        return "cannot-tell", "fix-later", f"{ours} has one fix, the record names another change after it", text
    repaired = lambda r: any(at and at[:3] == v[:3] and at <= v for at in (parse("panos", c.get("at")) for c in r.changes if c.get("status") == "unaffected"))  # noqa: E731
    over = elsewhere + [r for r in own if r.holds(v) and not repaired(r)]
    if over:
        return "cannot-tell", "ranges-overlap", f"fixed in {text} and {over[0]}", None
    if _short(text, ours):
        return "cannot-tell", "bound-short", f"to before {text}, ours is {ours}", text
    return "fixed-installed", "fixed-in-branch", f"{ours} >= {text}", text


# --- distributions -----------------------------------------------------------

def _some(packages: list[str]) -> str:
    return ", ".join(packages[:4])[:80] + (" and more" if len(packages) > 4 else "")


def _errata(said: dict) -> str:
    """"kernel (RHSA-2026:1 of 2026-12-16), perf (RHSA-2026:2 of 2026-11-02)": each package under its own erratum."""
    by: dict[tuple, list] = {}
    for p in said["packages"]:
        by.setdefault(tuple((said.get("older") or {}).get(p) or (said["last"], said.get("advisory") or "")), []).append(p)
    told = [f"{_some(names)} ({advisory or 'erratum'} of {day})" for (day, advisory), names in sorted(by.items(), reverse=True)]
    return ", ".join(told[:3]) + (" and older errata" if len(told) > 3 else "")


def _by_package(fact: dict, component: dict, rule: dict, today: date) -> tuple:
    """A Linux distribution or a build made of packages: the vendor's statement and dates decide."""
    rows, statement = fact["affected"], fact.get("statement")
    package = ", ".join(sorted({r.get("packageName") or "?" for r in rows}))[:80]
    if statement and statement.get("state") == "unread":
        return "cannot-tell", "source-unread", statement.get("error") or "the vendor's statement", None
    if not statement or statement["state"] == "none":
        # A row such as "… Keycloak 26.4.17: unaffected" says where the fix is, not that 26.4.16 is safe.
        releases = [pair(n) for n in rule["cve"] if pair(n)[1].endswith("*")]
        fixed = {fold(r["product"]).split()[-1] for r in rows if any(_is((fold(r.get("vendor")), fold(r.get("product"))), p) for p in releases)}
        if not fixed and all(r.get("defaultStatus") == "unaffected" and not r.get("versions") for r in rows):
            return "not-affected", "vendor-says-so", f"package {package}", None
        if statement and not any(r.get("defaultStatus") == "affected" for r in rows):
            return "cannot-tell", "no-statement", package, None
        return "cannot-tell", "package-needed", package, ", ".join(sorted(fixed)) or None
    package = ", ".join(statement["packages"])[:80] or package
    listed, also = component.get("packages") or [], statement.get("also")
    ours = lambda said: bool({fold(p) for p in listed} & {fold(p) for p in said["packages"]})  # noqa: E731
    through = component.get("patched_through") or ""
    still = f"{'under investigation' if statement['state'] == 'investigating' else 'open'} in {_some(statement['packages'])}"
    if also and ours(also) and not ours(statement):  # open in one package, fixed in ours
        statement = {**statement, "older": {}, **also, "state": "fixed"}
    elif also and (not listed or ours(also)) and (not through or also["last"] >= through):  # nobody said which of them we run
        return "affected", "erratum-after-patch-date", f"fixed in {_errata(also)}, {still}", f"errata of {also['last']}"
    elif also:
        still += f", fixed in {_errata(also)}"
    if listed and not {fold(p) for p in listed} & {fold(p) for p in statement["packages"]} and statement["state"] in ("open", "fixed"):
        return "cannot-tell", "package-not-listed", package, None
    if statement["state"] == "investigating":
        return "cannot-tell", "vendor-investigates", still, None
    if statement["state"] == "open":
        return "affected", "no-fix-if-installed", still, None
    read = _day(statement.get("read"))
    fresh = read is not None and 0 <= (today - read).days <= STATEMENT_DAYS
    stale = ("cannot-tell", "source-unread", f"the vendor's statement, last read {statement.get('read') or 'before the record changed'}", None)
    if statement["state"] == "not-affected":
        return ("not-affected", "vendor-says-so", package, None) if fresh else stale
    last, told = statement["last"], f"fixed in {_errata(statement)}"
    if not through:
        return "cannot-tell", "patch-date-missing", told, None
    if last < through:  # an erratum of the same day may have come after the update
        return ("fixed-installed", "errata-installed", told, None) if fresh else stale
    return "affected", "erratum-after-patch-date", told, f"errata of {last}"


# --- the answer --------------------------------------------------------------

def _by_list(said: dict, ours: str, rule: dict) -> tuple:
    """(answer, reason, detail, fix) from a vendor's list that calls single versions affected or fixed. A version
    the list does not name is never cleared by that: Atlassian says the list can miss one."""
    v, depth = _numbers(ours.strip()), int(rule["branch"])
    if v is None:
        return "cannot-tell", "version-form", f"our version {ours!r}", None
    fixed = sorted((n, t) for t in said["fixed"] if (n := _numbers(t)))
    own = [(n, t) for n, t in fixed if n[:depth] == v[:depth]]
    below = [t for n, t in own if le(n, v)]
    if ours.strip() in said["affected"]:
        if below:
            return "cannot-tell", "vendor-list-contradicts", f"{ours} is listed as affected and {below[0]} as fixed", None
        above = [t for n, t in own if lt(v, n)] or [t for n, t in fixed if lt(v, n)]
        return "affected", "vendor-list", f"{ours} is listed as affected", above[0] if above else None
    if below:
        return "fixed-installed", "vendor-list", f"{below[0]} is listed as fixed", below[0]
    return "cannot-tell", "vendor-list-silent", f"{ours} is not in the list", next((t for n, t in own if lt(v, n)), None)


def _settled(record: tuple | None, vendor: tuple) -> tuple:
    """The record and the vendor's list on one version. When they disagree the worse answer stands."""
    if record is None or record[1] in SILENT and vendor[1] != "vendor-list-silent":
        return vendor
    return vendor if ANSWERS.index(vendor[0]) <= ANSWERS.index(record[0]) and vendor[1] != "vendor-list-silent" else record


def _day(text) -> date | None:
    try:
        return date.fromisoformat(str(text or "")[:10])
    except ValueError:
        return None


def _guard(got: tuple, fact: dict, component: dict, rule: dict, today: date, sources_ok: bool) -> tuple:
    """Everything a cleared row must pass before anybody sees it."""
    if got[0] not in CLEARED:
        return got
    looks = f"{got[2]} ({got[1]})"
    if not sources_ok:
        return "cannot-tell", "source-unread", "the CVE list, so a change to this record may be missing", None
    if got[1] == "errata-installed" or rule["scheme"] == "rpm" and (fact.get("statement") or {}).get("state") == "not-affected":
        return got  # the vendor's own security data, whoever wrote the CVE record
    if fact["match"] != "vendor-list" and fact.get("assigner") not in rule["assigners"] or got[1] == "vendor-says-so" and rule.get("by_vendor") == "no":
        return "cannot-tell", "not-vendor-record", f"{looks}, written by {fact.get('assigner')}", got[3]
    if got[1] in COMPARED:
        if not rule.get("tested"):
            return "cannot-tell", "rule-untested", looks, got[3]
        if rule.get("default_affected") != "ok" and any(r.get("defaultStatus") == "affected" for r in fact["affected"]):
            return "cannot-tell", "default-affected", looks, got[3]
    if got[1] == "vendor-list" and not 0 <= (today - (_day(fact["list"].get("read")) or date.min)).days <= STATEMENT_DAYS:
        return "cannot-tell", "source-unread", f"the vendor's list, last read {fact['list'].get('read') or 'never'}", None
    if got[1] != "vendor-says-so":  # the vendor's word for the whole product needs no version
        stated = _day(component.get("version_as_of"))
        if stated is None or not 0 <= (today - stated).days <= OLD_DAYS:
            return "cannot-tell", "version-old", f"stated on {component.get('version_as_of') or 'no date'}, {looks}", got[3]
    return got


def _advised(cve: str, ours: str, rule: dict) -> str:
    """The fix of our branch that somebody read in the vendor's advisory (`corrected` in the naming table), or ""."""
    fixes = [line.split(" | ")[1] for line in rule.get("corrected") or () if line.startswith(cve + " | ")]
    v = parse(rule["scheme"], ours) if fixes else None
    own = [f for f in fixes if v and parse(rule["scheme"], f)[:int(rule["branch"])] == v[:int(rule["branch"])]]
    return max(own, key=lambda f: parse(rule["scheme"], f)) if own else ""


def _corrected(fact: dict, ours: str, rule: dict, got: tuple) -> tuple:
    """The naming table knows records whose fix the vendor moved later without changing the record."""
    fix = _advised(fact["cve"], ours, rule)
    if not fix:
        return got
    v = parse(rule["scheme"], ours)
    if got[0] in CLEARED and lt(v, parse(rule["scheme"], fix)):
        return "cannot-tell", "record-outdated", f"the record says {got[3]}, the vendor {fix}", fix
    return (*got[:3], fix) if got[3] else got


def _beside(fact: dict, got: tuple) -> tuple:
    """A record that also names a part of the product, or something with a similar name, clears nothing."""
    if got[0] not in CLEARED or not fact.get("beside"):
        return got
    kind = "part" if any(b["kind"] == "part" for b in fact["beside"]) else "like"
    names = sorted({str(b["product"]) if kind == "part" else f"{b['vendor']} | {b['product']}" for b in fact["beside"] if b["kind"] == kind})
    return "cannot-tell", "bundled-part" if kind == "part" else "name-unconfirmed", "; ".join(names)[:120], got[3]


def _worst(results: list[tuple]) -> tuple:
    return min(results, key=lambda r: ANSWERS.index(r[0]))


def more_than_update(cve: str, rule: dict) -> tuple[str, str]:
    """(what the vendor asks for besides the update, its advisory), from the naming table. It is as complete as somebody made it."""
    line = next((x for x in rule.get("more_than_update") or () if x.startswith(cve + " | ")), "")
    return tuple(line.split(" | ")[1:3]) if line else ("", "")


def compute_each(fact: dict, component: dict, rule: dict, today: date, sources_ok: bool = True) -> list[tuple]:
    """[(version, answer, reason, detail, fix)], one for each configured version, without a person's answer."""
    versions = component.get("versions") or []
    one = lambda *got: [(versions[0] if len(versions) == 1 else "", *got)]  # noqa: E731
    if fact.get("unread"):
        return one("cannot-tell", "source-unread", "the changed CVE record", None)
    if fact["match"] in ("like", "text"):
        named = sorted({f"{r.get('vendor')} | {r.get('product')}" for r in fact["affected"]})
        return one("cannot-tell", "name-unconfirmed", "; ".join(named)[:120] or "no product name, the text mentions it", None)
    if fact["match"] == "branch":
        return one("cannot-tell", "branch-not-listed", f"named: {'; '.join(sorted({str(r['product']) for r in fact['affected']}))}"[:120], None)
    if versions and versions[0] in SELF_MANAGED:
        return one("cannot-tell", SELF_MANAGED[versions[0]], "", None)
    if fact["match"] == "part":
        return one("cannot-tell", "bundled-part", ", ".join(sorted({r["product"] for r in fact["affected"]}))[:120], None)
    if fact.get("bulletin"):
        return one("cannot-tell", "vendor-bulletin", fact.get("vendor_page") or "", None)
    asks, page = more_than_update(fact["cve"], rule)
    more = lambda got: ("cannot-tell", "more-than-update", f"{asks} {page}", got[3]) if asks and got[0] == "fixed-installed" else got  # noqa: E731
    if rule["scheme"] == "rpm":
        return one(*more(_beside(fact, _guard(_by_package(fact, component, rule, today), fact, component, rule, today, sources_ok))))
    if not versions:
        return one("cannot-tell", "version-missing", "", None)
    out = []
    for ours in versions:
        if _HOTPATCH.search(ours):
            out.append((ours, "cannot-tell", "hotpatch-build", ours, None))
            continue
        got = _beside(fact, _corrected(fact, ours, rule, _worst([
            _guard(_by_version(row, ours, rule), {**fact, "affected": [row]}, component, rule, today, sources_ok) for row in fact["affected"]]))) if fact["affected"] else None
        if fact.get("list"):
            by_list = _by_list(fact["list"], ours, rule)
            got = _settled(got, _guard(by_list, {**fact, "match": "vendor-list"}, component, rule, today, sources_ok))
        out.append((ours, *more(got)))
    return out


def compute(fact: dict, component: dict, rule: dict, today: date, sources_ok: bool = True) -> tuple:
    """(answer, reason, detail, fix) of the worst configured version, without a person's answer."""
    return _worst([r[1:] for r in compute_each(fact, component, rule, today, sources_ok)])


def second_reader(fact: dict, version: str, rule: dict) -> str:
    """What speaks against clearing one version, read by code of its own."""
    return rb.contradiction(fact["affected"], fact.get("beside") or [], version, int(rule["branch"]),
                            own_only=rule.get("overlap") == "own-branch", hotfixes=rule["scheme"] == "panos")


def _reread(fact: dict, each: list[tuple], rule: dict) -> list[tuple]:
    """Every version a CVE record clears, by its range or by its word for all versions, is read a second time."""
    out = []
    for version, *got in each:
        read = got[1] in COMPARED or got[1] == "vendor-says-so" and rule["scheme"] != "rpm"
        against = second_reader(fact, version, rule) if read else ""
        out.append((version, "cannot-tell", "readers-disagree", f"{got[2]}, but {against}", got[3]) if against else (version, *got))
    return out


# CISA BOD 26-04, table 1: (faces the internet, exploited, automatable, total impact) -> deadline
CISA_TABLE = {
    "YYYT": "3 days, with a check for traces", "YYYP": "3 days", "YYNT": "3 days, with a check for traces", "YYNP": "14 days",
    "YNYT": "3 days", "YNYP": "14 days", "YNNT": "14 days", "YNNP": "60 days",
    "NYYT": "3 days, with a check for traces", "NYYP": "14 days", "NYNT": "14 days", "NYNP": "14 days",
    "NNYT": "60 days", "NNYP": "60 days", "NNNT": "next upgrade", "NNNP": "next upgrade"}
DEADLINES = ("3 days, with a check for traces", "3 days", "14 days", "60 days", "next upgrade", "")
URGENT_WORDS = ("exploited", "kev", "exposed", "automatable", "total", "high-criticality")


CVSS_ORDER = ("4.0", "3.1", "3.0", "2.0")


def version_of(vector) -> str:
    """The CVSS version of a vector, "" when it does not say. Version 2.0 has no prefix."""
    vector = str(vector or "")
    m = re.match(r"CVSS:(\d\.\d)/", vector)
    return m[1] if m else "2.0" if re.search(r"(?:^|[/(])Au:[NSM]", vector) else ""


def score(fact: dict) -> dict | None:
    """The one CVSS score that counts: of the product's vendor when its own list gives one (the record of an open
    source part scores the flaw upstream), else of the record's author, else of CISA, else of ENISA's EUVD, never the highest
    of several. Of several by the same hand the newest version counts. The answer says whose it is and which version.
    A row of `cvss` is [number, vector, by], with the version as a fourth value where the vector is not kept."""
    rows = [(r[0], str(r[1] or ""), r[2] if len(r) > 2 else "cna", r[3] if len(r) > 3 else version_of(r[1])) for r in fact.get("cvss") or [] if isinstance(r[0], (int, float))]
    for who in ("vendor", "cna", "cisa", "euvd"):
        own = [r for r in rows if r[2] == who]
        if own:
            best = min(own, key=lambda r: CVSS_ORDER.index(r[3]) if r[3] in CVSS_ORDER else len(CVSS_ORDER))
            return {"score": float(best[0]), "vector": best[1], "by": who, "version": best[3]}
    return None


def vector_flags(vector: str) -> dict:
    """What a CVSS vector says about the way in. A vector without the field says no."""
    parts = set(vector.split("/"))
    return {"network": "AV:N" in parts, "no-privileges": bool(parts & {"PR:N", "Au:N"}), "no-user": "UI:N" in parts}


def severity(fact: dict, entry_exploited: bool = False, held: bool = False) -> dict:
    """What public records say about the flaw itself. `basis`: `cisa`, or `vector` when CISA has
    not assessed it yet. A missing flag never means no: `exploited` is None when nothing says yes
    and the KEV catalogue could not be read. `held`: the vendor rates the flaw low in its product, so what
    CISA or a vector says about it upstream does not count here (basis `held`)."""
    rows = fact.get("cvss") or []
    rows = [r for r in rows if len(r) > 2 and r[2] == "vendor"] or rows
    ssvc, vectors = fact.get("ssvc") or {}, " ".join(r[1] for r in rows if r[1])
    says = [w for w, yes in (("KEV " + str(fact.get("kev")), fact.get("kev")),
                             ("CISA: active", ssvc.get("exploitation") == "active"), ("vendor: attacked", fact.get("vendor_exploited")), ("entry", entry_exploited)) if yes]
    out = {"exploited": True if says else None if fact.get("kev") is None else False, "exploited_by": says, "kev": bool(fact.get("kev"))}
    if held:
        return {**out, "automatable": False, "total": False, "basis": "held"}
    if ssvc.get("automatable") and ssvc.get("impact"):
        return {**out, "automatable": ssvc["automatable"] == "yes", "total": ssvc["impact"] == "total", "basis": "cisa"}
    if vectors:
        return {**out, "automatable": re.search(r"AV:N/AC:L/(AT:N/)?PR:N/UI:N", vectors) is not None,
                "total": re.search(r"/C:H/I:H/A:H|VC:H/VI:H/VA:H", vectors) is not None, "basis": "vector"}
    return {**out, "automatable": False, "total": False, "basis": "none"}


def priority(answer: str, sev: dict, component: dict, urgent=(), deadline: str = "cisa") -> tuple[str, str]:
    """(class, deadline). Classes: urgent, update (affected), question (cannot-tell), none. `urgent` are the lines of an old
    profile. A row that a rule takes becomes urgent in `vuln.compute`."""
    if answer in CLEARED:
        return "none", ""
    exposed = component.get("exposure") == "internet-facing"
    facts = {"exploited": sev["exploited"] is True, "kev": sev["kev"], "exposed": exposed, "automatable": sev["automatable"],
             "total": sev["total"], "high-criticality": component.get("criticality") == "high"}
    due = "" if deadline == "none" else CISA_TABLE["".join((
        "Y" if exposed else "N", "Y" if facts["exploited"] else "N", "Y" if facts["automatable"] else "N", "T" if facts["total"] else "P"))]
    if any(all(facts[w.strip()] for w in line.split("+")) for line in urgent or ()):
        return "urgent", due
    return ("update" if answer == "affected" else "question"), due


def named_package(said: dict, packages) -> bool:
    """Whether the profile names a package of a Red Hat statement."""
    parts = {fold(p) for p in [*said.get("packages", ()), *(said.get("also") or {}).get("packages", ())]}
    return bool(parts & {fold(p) for p in packages or ()})


def held_back(fact: dict, component: dict) -> bool:
    """A row that only Red Hat's file gives, rated low or moderate there, in no package the profile names."""
    said = fact.get("statement") or {}
    if fact["match"] != "vendor-list" or said.get("source") != "oval" or said.get("impact") in SERIOUS:
        return False
    return not named_package(said, component.get("packages"))


def evaluate(fact: dict, component: dict, rule: dict, today: date, *, answers=(), sources_ok: bool = True,
             policy: dict | None = None, entry_exploited: bool = False) -> dict:
    """One row of the layer: one CVE for one product of the profile."""
    policy = policy or {}
    each = _reread(fact, compute_each(fact, component, rule, today, sources_ok), rule)
    answer, reason, detail, fix = _worst([r[1:] for r in each])
    out = {"cve": fact["cve"], "component": component["name"], "product": component["key"]}
    person = next((a for a in answers if a["cve"] == fact["cve"] and a["component"] == component["name"]
                   and (_day(a["review_by"]) or date.min) >= today), None)
    if person:
        out["computed"] = f"{answer} ({reason})"
        each, answer, reason, detail = [], person["answer"], "answered-by-person", f"{person['date']}, until {person['review_by']}: {person['reason']}"
    sev = severity(fact, entry_exploited, held_back(fact, component))
    cls, due = priority(answer, sev, component, policy.get("urgent"), policy.get("deadline") or "cisa")
    notes = []
    stated = _day(component.get("version_as_of"))
    if component.get("versions") and component["versions"][0] not in SELF_MANAGED and stated and (today - stated).days > NOTE_DAYS:
        notes.append(f"version stated {(today - stated).days} days ago")
    if answer == "affected" and rule.get("note"):
        notes.append(rule["note"])
    if answer == "fixed-installed":
        notes.append(FIXED_NOTE)
    asks, page = more_than_update(fact["cve"], rule)
    if asks and reason != "more-than-update":
        notes.append(f"the vendor asks for more than the update: {asks} {page}")
    if sev["basis"] == "vector" and cls != "none":
        notes.append("automatable and impact read from the vendor's vector, CISA has not assessed it")
    if fact["match"] == "text":
        source = "title and description"
    elif reason in ("no-fix-if-installed", "errata-installed", "erratum-after-patch-date", "vendor-investigates") or \
            reason == "vendor-says-so" and (fact.get("statement") or {}).get("state") == "not-affected":
        source = f"Red Hat security data (CC BY 4.0), read {fact['statement'].get('read', '')}"
    elif reason.startswith("vendor-list"):
        source = f"the vendor's list of versions, read {fact['list'].get('read', '')}" + (f", {fact['vendor_page']}" if fact.get("vendor_page") else "")
    elif fact["match"] == "vendor-list" and fact.get("vendor_page"):
        source = f"the vendor's advisory {fact['vendor_page']}"
    else:
        source = ", ".join(sorted({r["at"] for r in fact["affected"]})) + f", written by {fact.get('assigner')}"
    return {**out, "answer": answer, "vex_status": VEX.get(answer), "reason": reason, "detail": detail, "fix": fix, "class": cls, "deadline": due, "match": fact["match"],
            "evidence": source if source.startswith(("Red Hat", "the vendor")) else f"CVE record {fact['cve']}, {source}", "severity": sev, "notes": notes,
            "versions": [dict(zip(("version", "answer", "reason", "detail", "fix"), r)) for r in each],
            # Somebody exploits it, and only a comparison cleared it: a person reads the advisory once.
            "confirm": answer == "fixed-installed" and sev["exploited"] is True and not all(_advised(fact["cve"], r[0], rule) for r in each)}

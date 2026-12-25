#!/usr/bin/env python3
"""The second reader of the computed vulnerability layer: does the record contradict a cleared version?

    contradiction(rows, beside, version, depth=2, own_only=False, hotfixes=False)  -> "" or what the record says

It shares no code with tools/vuln_engine.py on purpose. The engine orders versions by the scheme
of the product and picks the range that decides. This reader knows no scheme and picks nothing:
it reads every number of every row and says no as soon as one of them speaks against the answer, or when none speaks for it.
`vuln_engine.evaluate` clears nothing that this reader contradicts, `tools/vuln.py check` names
such a row as a problem, and `tools/vuln.py readback` tries it for every version next to a fix.

It cannot see what the record itself leaves out: a setting the vendor asks for besides the update,
or a fix the vendor moved in its advisory only. And it reads the rows the engine hands over.
"""
from __future__ import annotations

import re

_EARLY = re.compile(r"[-.]?(?:m|rc|alpha|beta)\.?(\d+)$")  # 10.1.0-M1 comes before 10.1.0


def numbers(text) -> tuple[int, ...]:
    """Every number in the order written, an update letter as a number: "8.0 U3m" is 8, 0, 3, 13."""
    s, early = str(text or "").strip().lower(), ()
    m = _EARLY.search(s)
    if m and re.match(r"\d+\.\d+\.\d+[-.]?[a-z]", s):
        s, early = s[:m.start()], (-1, int(m[1]))
    out = [int(d) if d else ord(c) - 96 for d, c in re.findall(r"(\d+)|(?<=\d)([a-z])(?![a-z0-9])", s)]
    return tuple(out) + early


def _less(a: tuple, b: tuple) -> bool:
    n = max(len(a), len(b))
    return a + (0,) * (n - len(a)) < b + (0,) * (n - len(b))


def _release_of(bound: tuple, ours: tuple) -> bool:
    """The bound is only the beginning of our version. "12.3.2.0" says no more than "12.3.2"."""
    while len(bound) > 3 and bound[-1] == 0:
        bound = bound[:-1]
    return 0 < len(bound) < len(ours) and ours[:len(bound)] == bound


def contradiction(rows: list[dict], beside: list[dict], version: str, depth: int = 2, own_only: bool = False, hotfixes: bool = False) -> str:
    """`depth` numbers make a branch. `own_only`: the vendor's ranges overlap and the own branch
    counts. `hotfixes`: every maintenance release (three numbers) can have a fix of its own."""
    v = numbers(version)
    if beside:
        return "the same record names " + ", ".join(sorted({str(b.get("product")) for b in beside}))[:100]
    for row in rows:
        speaks, spoken = not row.get("versions") and row.get("defaultStatus") == "unaffected", ""
        for e in row.get("versions") or []:
            low, ends = numbers(e.get("version")), str(e.get("lessThan") or e.get("lessThanOrEqual") or "")
            if re.search(r"fips|ndcpp", f"{e.get('version')} {ends}", re.I):
                continue
            spoken = spoken or f"{e.get('status')} {e.get('version')}" + (f" to {ends}" if ends else "")
            if e.get("status") == "unaffected":
                high, any_ = numbers(ends), not any(low)
                over = high and ("lessThanOrEqual" in e and not _less(high, v) or _less(v, high)) or not high
                speaks |= bool(over) and (any_ or low == v or bool(ends) and not _less(v, low) and (not depth or low[:depth] == v[:depth]))
                continue
            if not ends:
                if low == v:
                    return f"it lists {e.get('version')}"
                continue
            marks = [(numbers(c.get("at")), c.get("status") == "unaffected", str(c.get("at"))) for c in e.get("changes") or []]
            marks = [m for m in marks if m[0][:depth] == v[:depth]]
            repaired = hotfixes and any(good and at[:3] == v[:3] and not _less(v, at) for at, good, _ in marks)
            speaks |= repaired or any(good and not _less(v, at) and at[2:3] > low[2:3] for at, good, _ in marks)
            for at, good, text in marks:
                if good and _less(v, at) and not repaired:
                    return f"it names a later fix, {text}"
                if not good and not _less(v, at) and not any(g and _less(at, a) and not _less(v, a) for a, g, _ in marks):
                    return f"it calls {text} affected again"
                if good and _release_of(at, v):
                    return f"it names the release {text} and not our build"
            for end in ends.split(","):
                high = numbers(end)
                # "8.0 U2 to before 8.0 U2e" is about one release line. It says nothing about 8.0 U3.
                line = len(low) > 2 < len(high) and low[2] == high[2] > 0 and depth == 2 and v[:2] == high[:2] and v[2:3] > high[2:3]
                speaks |= bool(high) and not _less(v, high) and not line and (not depth or high[:depth] == v[:depth])
                if own_only and high[:depth] != v[:depth]:
                    continue
                if _release_of(high, v):
                    return f"it names the release {end.strip()} and not our build"
                below = not high or _less(v, high) or "lessThanOrEqual" in e and not _less(high, v)
                if below and not _less(v, low) and not repaired:
                    return f"it calls {e.get('version')} to {end.strip()} affected"
        if not speaks:
            return f"nothing in it speaks for our version, it says {spoken or 'nothing about versions'}"
    return ""

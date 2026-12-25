#!/usr/bin/env python3
"""Print one section of a master prompt by its heading (v4.154).

After a compaction the prompt text an agent read at the start is gone, and it
re-reads the section that governs its next step. On 2026-12-25 the intel
fire's main agent compacted six times and its nine Reads of prompts/cti-run.md
were its costliest context additions (about 4.3M tokens re-read by later
calls): a Read over a line range takes more than the section and carries a
line-number prefix on every line. This prints the section alone, from its
heading to the next heading of the same or a higher level.

    python3 tools/prompt_section.py cti-run "Phase 5.7"
    python3 tools/prompt_section.py cti-run "actions[]"
    python3 tools/prompt_section.py quality-audit --list

The prompt is `cti-run`, `quality-audit`, `verification`, `research-missions`
or a path. A heading matches when it starts with the words (after the hashes)
or, failing that, contains them, case-insensitive. Stdlib only.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")


def resolve(name: str) -> Path:
    p = Path(name)
    if p.exists():
        return p
    q = ROOT / "prompts" / (name if name.endswith(".md") else f"{name}.md")
    if q.exists():
        return q
    raise SystemExit(f"prompt_section: no prompt {name!r} (cti-run, quality-audit, verification, "
                     "research-missions or a path)")


def headings(lines: list[str]) -> list[tuple[int, int, str]]:
    """(line index, level, text) of every heading outside a code fence."""
    out, fence = [], False
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith("```"):
            fence = not fence
            continue
        m = None if fence else HEADING.match(ln)
        if m:
            out.append((i, len(m.group(1)), m.group(2)))
    return out


def find(heads: list[tuple[int, int, str]], query: str) -> list[tuple[int, int, str]]:
    q = query.strip().lower()
    # "Phase 5" names "Phase 5: State update", not "Phase 5.5" or "Phase 5.7"
    starts = [h for h in heads if re.match(re.escape(q) + r"(?![\w.])", h[2].lower())]
    return starts or [h for h in heads if q in h[2].lower()]


def section(lines: list[str], heads: list[tuple[int, int, str]], head: tuple[int, int, str]) -> tuple[int, int]:
    start, level = head[0], head[1]
    end = next((i for i, lv, _ in heads if i > start and lv <= level), len(lines))
    return start, end


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("prompt", help="cti-run, quality-audit, verification, research-missions or a path")
    ap.add_argument("heading", nargs="?", help="the heading's first words (or words it contains)")
    ap.add_argument("--list", action="store_true", help="every heading with its line and size")
    a = ap.parse_args(argv)
    path = resolve(a.prompt)
    lines = path.read_text(encoding="utf-8").splitlines()
    heads = headings(lines)
    if a.list or not a.heading:
        for h in heads:
            s, e = section(lines, heads, h)
            size = sum(len(ln) + 1 for ln in lines[s:e])
            print(f"{s + 1:5d}  {size:6d} chars  {'#' * h[1]} {h[2][:110]}")
        return 0
    hits = find(heads, a.heading)
    if not hits:
        print(f"prompt_section: no heading in {path.name} matches {a.heading!r} (--list names them)",
              file=sys.stderr)
        return 1
    s, e = section(lines, heads, hits[0])
    print(f"[{path.name} lines {s + 1}-{e}]")
    print("\n".join(lines[s:e]).rstrip())
    if len(hits) > 1:
        print("\n[also matches: " + " · ".join(f"{h[2][:60]} (line {h[0] + 1})" for h in hits[1:6]) + "]")
    return 0


if __name__ == "__main__":
    sys.exit(main())

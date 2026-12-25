#!/usr/bin/env python3
"""Stdlib tests for tools/prompt_section.py: python3 tools/test_prompt_section.py"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("prompt_section_under_test", _HERE / "prompt_section.py")
ps = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ps)

DOC = """# Title
intro
## Phase 5: State update
five
### Sub of five
sub
## Phase 5.5: Self-check gate
gate
```bash
## not a heading inside a fence
```
## Phase 5.7: Verification loop
### `actions[]`: the do-now bar
bar text
## Phase 6: Commit
six
"""


def run(*args: str) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "p.md"
        p.write_text(DOC, encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ps.main([str(p), *args])
        return rc, buf.getvalue()


def test_phase_prefix_takes_its_own_section_with_its_subsections():
    rc, out = run("Phase 5")
    assert rc == 0 and "five" in out and "Sub of five" in out and "gate" not in out, out


def test_a_fenced_hash_line_is_no_heading():
    rc, out = run("Phase 5.5")
    assert "## not a heading inside a fence" in out and "Verification loop" not in out, out


def test_a_subsection_by_contained_words_ends_at_the_next_phase():
    rc, out = run("actions[]")
    assert rc == 0 and "bar text" in out and "six" not in out, out


def test_list_and_a_miss():
    rc, out = run("--list")
    assert rc == 0 and "Phase 5.7" in out and "not a heading" not in out, out
    rc, _ = run("Phase 9")
    assert rc == 1


def test_the_real_prompts_resolve_by_name():
    assert ps.resolve("cti-run").name == "cti-run.md"
    lines = ps.resolve("cti-run").read_text(encoding="utf-8").splitlines()
    heads = ps.headings(lines)
    hit = ps.find(heads, "Phase 5.7")
    assert hit and hit[0][2].startswith("Phase 5.7"), hit


def main() -> int:
    tests = [(n, f) for n, f in globals().items() if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  ok   {name}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {name}: {exc!r}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Stdlib tests for tools/fire_review.py: python3 tools/test_fire_review.py"""
from __future__ import annotations

import importlib.util
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fire_review_under_test", _HERE / "fire_review.py")
fr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fr)

RUN = "2026-12-26T0355Z-intel"


def _fire(root: Path) -> None:
    work = root / "work" / RUN
    work.mkdir(parents=True)
    (work / "verification.iter1.s1.findings.yaml").write_text(
        "- code: F3\n  claim_id: aaaaaaaaaa\n  entry: e1\n  summary: dropped hedge\n"
        "- code: F11\n  claim_id: bbbbbbbbbb\n  entry: e1\n  summary: builds on link\n"
        "- code: F3\n  claim_id: cccccccccc\n  entry: e2\n  summary: dropped hedge two\n", encoding="utf-8")
    (work / "verification.iter2.findings.yaml").write_text("[]\n", encoding="utf-8")
    (work / "remediation.iter1.txt").write_text(
        "1 | applied | modality | could let\n"
        "2 | declined | - | the gate's dedup check requires it in references[]\n"
        "3 | applied | modality | may\n", encoding="utf-8")
    (work / "hedges.iter1.txt").write_text(
        "aaaaaaaaaa e1 (title): flat\ndddddddddd e2 (summary): flat\n", encoding="utf-8")


def test_review_counts_classes_list_yield_and_gate_declines():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        _fire(root)
        assert fr.fires("2026-12-26", root) == [RUN]
        r = fr.review(RUN, root)
        assert r["iterations"] == 2 and r["first"] == 3 and r["truth"] == 2, r
        assert r["classes"]["modality"] == 2 and r["classes"]["editorial"] == 1, r["classes"]
        assert r["lists"]["hedges"] == {"flags": 2, "found": 1, "own": 1, "missed": 1}, r["lists"]
        assert r["lists"]["unplaced"] is None
        assert len(r["declined_gate"]) == 1 and "#2" in r["declined_gate"][0], r["declined_gate"]
        text = fr.render([r])
        assert "hedges: 2 flag(s), 1 with a first-pass finding, 1 of its own class, 1 own-class" in text, text
        assert "Findings declined for the gate: 1" in text, text


def test_no_fire_in_the_window():
    with tempfile.TemporaryDirectory() as d:
        assert fr.fires("2026-12-26", Path(d)) == [] if (Path(d) / "work").mkdir() is None else False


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

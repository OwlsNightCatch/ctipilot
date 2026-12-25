#!/usr/bin/env python3
"""Offline self-test for `tools/word_budget.py`: python3 tools/test_word_budget.py"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import word_budget as wb  # noqa: E402

CITE = "([Vendor, 2026-12-01](https://v.example/a_(b)); [CISA KEV, 2026-12-02](https://c.example/kev))"


def w(n: int, word: str = "word") -> str:
    return " ".join([word] * n).capitalize()


def par(n: int) -> str:
    """n words in sentences of ten."""
    return ". ".join([w(10)] * (n // 10) + ([w(n % 10)] if n % 10 else [])) + "."


def entry(**kw) -> dict:
    return {"id": "2026-12-26/x", "kind": "vulnerability", "priority": "notable", "summary": "A short one.",
            "body": "Text.\n", **kw}


def names(e: dict, **kw) -> list[str]:
    return [c for c, _, _ in wb.over(e, **kw)]


def test_a_citation_costs_no_word():
    assert wb.reader_words(f"The flaw is fixed {CITE}.") == 4
    assert wb.reader_words("Read [the advisory](https://v.example/a) first") == 4, "a link that is no citation counts"
    assert wb.reader_words("- **Bold** item with `node.exe`") == 4
    assert wb.reader_words("") == wb.reader_words(None) == 0


def test_the_main_bound_follows_the_priority():
    for prio, bound in (("routine", 100), ("notable", 220), ("high", 280), ("critical", 280)):
        at = entry(priority=prio, body=par(bound))
        assert wb.main_count(at) == [bound, bound] and names(at) == [], (prio, wb.over(at))
        assert names(entry(priority=prio, body=at["body"] + "\n\nOne")) == ["main"], prio


def test_every_part_has_its_bound():
    e = entry(summary=f"{w(30)}. {w(15)}.", immediate_action={"title": "t", "action": w(45)}, actions=[w(60)],
              sourcing_note=w(35), body="**Exposure:** " + par(80) + "\n\n**Triage:** " + par(80)
              + "\n\n**Defender takeaway:** " + par(40) + "\n\n## Update — 2026-12-27T04:00:00Z\n\n" + par(80))
    assert names(e) == [], wb.over(e)
    e = entry(summary=f"{w(31)}. {w(15)}.", immediate_action={"title": "t", "action": w(46)}, actions=["ok", w(61)],
              sourcing_note=w(36), body="**Exposure:** " + par(81) + "\n\n**Triage:** " + par(81)
              + "\n\n**Defender takeaway:** " + par(41) + "\n\n## Update — 2026-12-27T04:00:00Z\n\n" + par(81))
    got = names(e)
    for cls in ("summary", "summary-first", "immediate_action", "action", "sourcing_note", "exposure", "triage",
                "takeaway", "section"):
        assert got.count(cls) == 1, (cls, got)
    assert any("actions[1] is 61 words (bound 60)" == m for _, m, _ in wb.over(e)), wb.over(e)


def test_a_detection_line_above_forty_words_is_a_list():
    para = entry(body="**Detection:** " + w(20) + ". " + w(21) + ".")
    assert names(para) == ["detection-list"], wb.over(para)
    for gap in ("\n", "\n\n"):
        listed = entry(body=f"**Detection:** look here:{gap}- {w(25)}.\n- {w(25)}.\n\n**Triage:** none.")
        assert names(listed) == [], wb.over(listed)
        assert [x for x, _ in wb.labelled(listed["body"])] == ["Detection", "Triage"]
        assert next(p for p in wb.parts(listed) if p.name == "Detection").words == 52, wb.parts(listed)


def test_a_staged_attack_gets_eighty_words_more():
    def det(k: int) -> str:
        return "**Detection:**\n" + "\n".join(f"- {w(25)}." for _ in range(k))

    for kind, k, bound in (("threat", 4, 300), ("incident", 5, 300), ("threat", 3, 220), ("vulnerability", 5, 220)):
        e = entry(kind=kind, body=det(k))
        assert wb.main_count(e)[1] == bound, (kind, k)
    assert names(entry(kind="threat", body=det(7))) == []
    assert "detection" in names(entry(kind="vulnerability", body=det(5)))


def test_the_depth_part_counts_apart_and_only_on_a_deep_dive():
    body = par(200) + "\n\n## Depth\n\n" + par(600)
    assert names(entry(deep_dive=True, body=body)) == [], wb.over(entry(deep_dive=True, body=body))
    assert names(entry(deep_dive=True, body=body + " More.")) == ["depth"]
    assert names(entry(body=body)) == ["main"]


def test_the_margin_ends_at_a_quarter_above_the_bound():
    at = lambda n: [(c, inside) for c, _, inside in wb.over(entry(priority="routine", body=par(n)))]
    assert [at(n) for n in (100, 101, 125, 126)] == [[], [("main", True)], [("main", True)], [("main", False)]]
    assert wb.margin(45) == 56 and wb.margin(30) == 37


def test_only_a_threat_or_an_incident_takes_the_stage_allowance():
    body = "Text.\n\n**Detection:** Look:\n- one\n- two\n- three\n- four"
    for kind, extra in (("threat", 80), ("incident", 80), ("vulnerability", 0), ("research", 0), ("policy", 0)):
        assert wb.main_count(entry(kind=kind, body=body))[1] == 220 + extra, kind


def test_text_outside_the_count_is_named():
    late = entry(deep_dive=True, body="Text.\n\n## Depth\n\nMore.\n\n**Triage:** A backup does it too.")
    assert [(c, i) for c, _, i in wb.over(late)] == [("label-after-depth", False)], wb.over(late)
    hidden = entry(body=f"Text ([{w(12)}, 2026-12-01](https://v.example/a)). More ([{w(13)}, 2026-12-01](https://v.example/a)).")
    assert [(c, i) for c, _, i in wb.over(hidden)] == [("citation-label", False)], wb.over(hidden)


def test_long_sentences_are_named_once_per_text():
    e = entry(body=f"{w(41)}. Short. {w(50, 'long')}.\n\n- {w(40)}\n- {w(40)}")
    got = wb.over(e)
    assert [c for c, _, _ in got] == ["sentence"] and "2 sentence(s)" in got[0][1] and "longest 50" in got[0][1], got
    assert wb.split_sentences("Used by e.g. Cisco. And U.S. Agencies too.") == ["Used by e.g. Cisco.", "And U.S. Agencies too."]


def test_only_the_touched_parts_are_judged():
    e = entry(summary=par(50), actions=[w(61)], body=par(230) + "\n\n## Update — 2026-12-27T04:00:00Z\n\n" + w(81))
    assert "main" not in names(e, touched=lambda n: n == "section 2026-12-27T04:00:00Z")
    assert set(names(e, touched=lambda n: n == "section 2026-12-27T04:00:00Z")) == {"section", "sentence"}
    assert set(names(e, touched=lambda n: n.startswith("actions["))) == {"action"}


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ok   {t.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {t.__name__}: {exc!r}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

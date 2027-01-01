#!/usr/bin/env python3
"""Offline self-test for `tools/word_budget.py`: python3 tools/test_word_budget.py"""
from __future__ import annotations

import re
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


RULE = """  ```sigma derived
  title: Web server account starts a shell
  status: experimental
  logsource:
    category: process_creation
  detection:
    selection:
      ParentImage|endswith:
        - '\\w3wp.exe'
        - '\\httpd.exe'
    condition: selection
  ```"""
LISTED = ("How it works.\n\n**Detection:** look back to 20 October 2026:\n\n"
          f"- Web server logs: requests to the template endpoint that carry script tags {CITE}.\n"
          f"- Process creation: shells started by the web server account {CITE}.\n{RULE}\n"
          "- **File system:** new files under the web root.\n- IIS logs: a product where the class should stand.\n\n"
          "**Triage:** deployments write there too.")


def test_code_under_a_detection_item_costs_no_word_and_ends_no_label():
    bare = LISTED.replace(RULE + "\n", "")
    assert wb.strip_code(LISTED) == bare and wb.strip_code(bare) is bare
    assert [x for x, _ in wb.labelled(LISTED)] == ["Detection", "Triage"]
    assert RULE in dict(wb.labelled(LISTED))["Detection"], "the Detection part keeps its code"
    for with_code, without in ((entry(body=LISTED), entry(body=bare)),
                               (entry(kind="threat", body=LISTED), entry(kind="threat", body=bare))):
        assert wb.parts(with_code) == wb.parts(without) and wb.over(with_code) == wb.over(without) == []
        assert wb.main_count(with_code) == wb.main_count(without)
    assert wb.staged(entry(kind="threat"), LISTED), "four items, and no line of the rule is one"
    assert wb.sentences(LISTED) == wb.sentences(bare) and wb.reader_words(RULE) == 0


def test_code_survives_an_empty_line_before_or_inside_it():
    """Both are defects the gate refuses. The reading still keeps the code in the
    Detection part and out of the narrative, so that the message is about the fence."""
    apart = LISTED.replace("account " + CITE + ".\n  ```", "account " + CITE + ".\n\n  ```")
    holed = LISTED.replace("  logsource:", "\n  logsource:")
    for text, word in ((apart, "an empty line stands before"), (holed, "holds an empty line")):
        assert text != LISTED and [x for x, _ in wb.labelled(text)] == ["Detection", "Triage"], text
        assert "condition: selection" in dict(wb.labelled(text))["Detection"]
        assert wb.parts(entry(body=text)) == wb.parts(entry(body=LISTED))
        assert [d for d in wb.detection_defects(text) if word in d] and len(wb.detection_defects(text)) == 1, \
            wb.detection_defects(text)
        assert len(wb.detection_items(text)) == 4 and wb.detection_items(text)[1]["code"]["format"] == "sigma"


def test_the_detection_part_reads_as_items():
    items = wb.detection_items(LISTED)
    assert [i["class"] for i in items] == ["web-server-logs", "process-creation", "file-system", None], items
    assert items[0] == {"class": "web-server-logs", "code": None,
                        "sign": f"requests to the template endpoint that carry script tags {CITE}."}
    assert items[3]["sign"].startswith("IIS logs: a product"), "a class outside the taxonomy is no class"
    code = items[1]["code"]
    assert code["format"] == "sigma" and code["origin"] == "derived" and code["license"] is None
    assert code["text"].splitlines()[0] == "title: Web server account starts a shell"
    assert code["text"] == "\n".join(ln[2:] for ln in RULE.splitlines()[1:-1]), "dedented by the indent of its fence"
    assert "  selection:\n    ParentImage|endswith:\n      - '" in code["text"], code["text"]
    assert wb.detection_defects(LISTED) == []
    taken = LISTED.replace("sigma derived", "commands source license=CC-BY-4.0")
    assert wb.detection_items(taken)[1]["code"]["origin"] == "source"
    assert wb.detection_items(taken)[1]["code"]["license"] == "CC-BY-4.0" and wb.detection_defects(taken) == []
    assert wb.detection_items("**Detection:** one paragraph and no list.") == []
    assert wb.detection_items("No labelled line.") == [] and wb.detection_items("") == []


def test_code_in_the_wrong_place_is_named_with_its_fix():
    def bad(text: str) -> str:
        got = wb.detection_defects(text)
        assert len(got) == 1, got
        return got[0]

    assert "the fence line reads" in bad(LISTED.replace("sigma derived", "sigma"))
    assert "the fence line reads" in bad(LISTED.replace("sigma derived", "sigma source"))
    assert "the fence line reads" in bad(LISTED.replace("sigma derived", "sigma derived tested"))
    assert "second of its item" in bad(LISTED.replace(RULE, RULE + "\n" + RULE))
    assert "never closes" in bad("**Detection:**\n- Registry: a run key.\n  ```commands derived\n  reg query x")
    assert "not indented into its item" in bad(LISTED.replace(RULE, "\n".join(ln[2:] for ln in RULE.splitlines())))
    assert "indented less than its fence" in bad(LISTED.replace("  title:", "title:"))
    for loose in ("Narrative.\n\n```sigma derived\ntitle: x\n```\n\n" + LISTED,
                  LISTED + "\n\n```commands derived\nwhoami\n```",
                  "**Triage:** look.\n\n- one\n  ```commands derived\n  whoami\n  ```",
                  "**Detection:** no list here.\n  ```commands derived\n  whoami\n  ```"):
        assert "outside a Detection item" in "".join(wb.detection_defects(loose)), wb.detection_defects(loose)


def _old_plain_prose(text: str) -> str:
    """`plain_prose` as it stood before code was taken out of the count."""
    t = wb._ANY_LINK_RE.sub(lambda m: "" if wb._CITE_LABEL_RE.search(m.group(1)) else m.group(1), text or "")
    t = re.sub(r"\(\s*(?:(?:[;,]|and\b)\s*)*\)", "", t)
    t = " ".join(t.replace("**", "").replace("`", "").split())
    return re.sub(r"\s+([.,;:])(?=\s|$)", r"\1", t)


def _old_labelled(main: str) -> list[tuple[str, str]]:
    """`labelled` as it stood before a fence could hang on an item."""
    out: list[tuple[str, str]] = []
    open_label = False
    for para in re.split(r"\n\s*\n", main or ""):
        m = wb._LABEL_RE.match(para.strip())
        if m:
            out.append((m.group(1), para.strip()[m.end():]))
        elif open_label and wb.LIST_ITEM_RE.match(para):
            out[-1] = (out[-1][0], out[-1][1] + "\n\n" + para)
        open_label = bool(m) or (open_label and bool(wb.LIST_ITEM_RE.match(para)))
    return out


def test_no_entry_on_file_reads_differently():
    """The store test: for every entry without a fence, each labelled text and
    every word count are what they were before the Detection part became data.
    An entry with a fence is of the new form, and its code is meant to leave the count."""
    cm, root = wb.cm, wb.ROOT / "entries"
    seen = fenced = 0
    for path in sorted(root.glob("*/*.md")):
        fm_text, body = cm.split_frontmatter(path.read_text(encoding="utf-8"))
        if wb.fences(body):
            fenced += 1
            continue
        try:
            e = {**cm.parse_yaml_subset(fm_text), "body": body}
        except cm.YamlSubsetError:
            continue
        seen += 1
        whole, sections = cm.split_update_sections(body)
        main = wb.split_depth(e, whole)[0]
        assert wb.labelled(main) == _old_labelled(main), path
        assert wb.labelled(whole) == _old_labelled(whole), path
        assert wb.detection_defects(whole) == [], path
        texts = [whole, main, str(e.get("summary") or ""), str(e.get("sourcing_note") or "")]
        texts += [s["body"] for s in sections] + [t for _, t in wb.labelled(main)] + [str(a) for a in e.get("actions") or []]
        for text in texts:
            assert wb.plain_prose(text) == _old_plain_prose(text), path
            assert wb.strip_code(text) == text and wb.paragraphs(text) == re.split(r"\n\s*\n", text), path
        for label, text in wb.labelled(main):
            if label == "Detection":
                items = wb.detection_items(main)
                assert len(items) == len(wb.LIST_ITEM_RE.findall(text)) and all(i["code"] is None for i in items), path
    print(f"       {seen} entries read as before, {fenced} of the new form with code")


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

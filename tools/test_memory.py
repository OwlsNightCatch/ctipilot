#!/usr/bin/env python3
"""Offline self-test for `tools/memory.py`, and the gate's check of memory/.

    python3 tools/test_memory.py

The first test runs `check` on the real directory. The others use a fixture
tree and pin each rule: the front block, the two places a note may stand, the
sections, links, the generated index and its size, and the old place.
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import memory  # noqa: E402


def _note(name: str, area: str | None = "pipeline", kind: str = "feedback", desc: str = "Before you verify a claim",
          body: str | None = None, extra: str = "") -> str:
    front = f"name: {name}\ndescription: {desc}\ntype: {kind}\n" + (f"area: {area}\n" if area else "") + extra
    if body is None:
        body = "## Rules\n\n- **Do the thing.** Why: it failed on 2026-11-02.\n" if area else "## Order\n\nKeep it.\n"
    return f"---\n{front}---\n\n# Title of {name}\n\n{body}"


def _fixture(tmp: str) -> Path:
    root = Path(tmp)
    (root / "memory" / "operator").mkdir(parents=True)
    (root / "docs").mkdir()
    (root / "docs" / "page.md").write_text("# Page\n", encoding="utf-8")
    (root / "memory" / "first-lesson.md").write_text(_note("first-lesson"), encoding="utf-8")
    (root / "memory" / "site-rule.md").write_text(_note("site-rule", area="site"), encoding="utf-8")
    (root / "memory" / "operator" / "an-order.md").write_text(_note("an-order", area=None), encoding="utf-8")
    memory.write_index(root)
    return root


def _write(root: Path, rel: str, text: str) -> None:
    path = root / "memory" / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    memory.write_index(root)


def _has(problems: list[str], words: str) -> bool:
    return any(words in p for p in problems)


def test_real_directory_is_clean():
    problems = memory.check(memory.ROOT)
    assert problems == [], "\n".join(problems)


def test_fixture_is_clean_and_index_groups_by_place_and_area():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        assert memory.check(root) == []
        index = (root / "memory" / "MEMORY.md").read_text(encoding="utf-8")
        order = [index.index(x) for x in (memory.OPERATOR_GROUP, "Pipeline and verification:", "Site:")]
        assert order == sorted(order)
        assert "- [Title of an-order](operator/an-order.md): Before you verify a claim" in index
        assert "- [Title of first-lesson](first-lesson.md): Before you verify a claim" in index
        assert "Sources and research" not in index  # an empty group is left out
        assert memory.write_index(root) is False    # a second run changes nothing


def test_front_block_rules():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        _write(root, "no-front.md", "# Title\n\n## Rules\n\n- A.\n")
        _write(root, "wrong-name.md", _note("another-name"))
        _write(root, "long-desc.md", _note("long-desc", desc="x" * 171))
        _write(root, "bad-type.md", _note("bad-type", kind="lesson"))
        _write(root, "no-area.md", _note("no-area", area=None, body="## Rules\n\n- A.\n"))
        _write(root, "Bad_Name.md", _note("Bad_Name"))
        problems = memory.check(root)
        assert _has(problems, "memory/no-front.md: no front block")
        assert _has(problems, "memory/wrong-name.md: `name` is 'another-name'")
        assert _has(problems, "memory/long-desc.md: `description` is one line of at most 170 characters, this one has 171")
        assert _has(problems, "memory/bad-type.md: `type` is 'lesson'")
        assert _has(problems, "memory/no-area.md: `area` is None")
        assert _has(problems, "memory/Bad_Name.md: the file name is lower case words joined by hyphens")


def test_type_under_metadata_counts():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        text = ("---\nname: from-harness\ndescription: When the harness wrote it\narea: operations\n"
                "metadata:\n  type: project\nmodified: 2027-01-02T10:00:00Z\n---\n\n# T\n\n## Facts\n\nA fact.\n")
        _write(root, "from-harness.md", text)
        assert memory.check(root) == []


def test_places_and_file_kinds():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        _write(root, "deep/er/note.md", _note("note"))
        _write(root, "other/side.md", _note("side"))
        (root / "memory" / "data.json").write_text("{}", encoding="utf-8")
        _write(root, "operator/first-lesson.md", _note("first-lesson", area=None))
        problems = memory.check(root)
        assert _has(problems, "memory/deep/er/note.md: a note stands in memory/ or in memory/operator/")
        assert _has(problems, "memory/other/side.md: a note stands in memory/ or in memory/operator/")
        assert _has(problems, "memory/data.json: only notes (.md) stand under memory/")
        assert _has(problems, "the name also stands at memory/first-lesson.md")


def test_sections_and_wording():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        _write(root, "free-heading.md", _note("free-heading", body="## Background\n\nText.\n"))
        _write(root, "no-section.md", _note("no-section", body="Just text.\n"))
        _write(root, "twice.md", _note("twice", body="## Rules\n\n- A.\n\n## Rules\n\n- B.\n"))
        _write(root, "two-titles.md", _note("two-titles", body="## Facts\n\nA.\n\n# Second title\n"))
        _write(root, "dash.md", _note("dash", body="## Facts\n\nOne \u2014 two.\n"))
        _write(root, "fenced.md", _note("fenced", body="## Facts\n\n```bash\n# a comment, no title\n## nor a section\n```\n"))
        problems = memory.check(root)
        assert _has(problems, "memory/free-heading.md: `## Background` is no section of a note")
        assert _has(problems, "memory/no-section.md: no section")
        assert _has(problems, "memory/twice.md: `## Rules` stands twice")
        assert _has(problems, "memory/two-titles.md: the body starts with one `# Title` line")
        assert _has(problems, "memory/dash.md: an em dash")
        assert not _has(problems, "memory/fenced.md")


def test_links_resolve_from_the_note():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        good = "## Recorded elsewhere\n\n- [page](../docs/page.md#part), [site](https://example.org/x), [here](#rules)\n"
        _write(root, "good-link.md", _note("good-link", body=good))
        _write(root, "operator/deep-link.md", _note("deep-link", area=None, body="## Order\n\n[page](../../docs/page.md)\n"))
        _write(root, "dead-link.md", _note("dead-link", body="## Facts\n\n[gone](../docs/gone.md)\n"))
        problems = memory.check(root)
        assert _has(problems, "memory/dead-link.md: links to ../docs/gone.md, which does not exist")
        assert not _has(problems, "good-link.md") and not _has(problems, "deep-link.md")


def test_index_must_match_and_fit():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        index = root / "memory" / "MEMORY.md"
        index.write_text(index.read_text(encoding="utf-8") + "- [by hand](x.md): a line\n", encoding="utf-8")
        assert _has(memory.check(root), "memory/MEMORY.md does not match the notes")
        index.unlink()
        assert _has(memory.check(root), "memory/MEMORY.md is missing")
        for n in range(memory.INDEX_MAX_LINES):
            (root / "memory" / f"note-{n}.md").write_text(_note(f"note-{n}"), encoding="utf-8")
        memory.write_index(root)
        assert _has(memory.check(root), "A harness loads 200 lines or 25000 bytes of it")


def test_old_place_must_be_empty():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        (root / ".claude" / "memory").mkdir(parents=True)
        assert memory.check(root) == []  # the empty folder an old link leaves is no problem
        (root / ".claude" / "memory" / "late.md").write_text("a note\n", encoding="utf-8")
        assert _has(memory.check(root), ".claude/memory/late.md: a note in the old place")


def test_new_writes_the_frame_and_the_index():
    with tempfile.TemporaryDirectory() as tmp:
        root = _fixture(tmp)
        shared = memory.new(root, "feed-trap", "Before you read  a feed\nthat changed", "feedback", "sources", None)
        own = memory.new(root, "budget-order", "Before you plan a long session", "project", None, "The budget")
        assert shared == root / "memory" / "feed-trap.md" and own == root / "memory" / "operator" / "budget-order.md"
        assert "description: Before you read a feed that changed\n" in shared.read_text(encoding="utf-8")
        assert "# The budget\n\n## Order" in own.read_text(encoding="utf-8")
        assert memory.check(root) == []
        index = (root / "memory" / "MEMORY.md").read_text(encoding="utf-8")
        assert "- [Feed trap](feed-trap.md): Before you read a feed that changed" in index
        assert "- [The budget](operator/budget-order.md): Before you plan a long session" in index
        for args, words in ((("feed-trap", "Again", "feedback", "site", None), "exists"),
                            (("Bad Name", "When", "feedback", "site", None), "lower case words"),
                            (("too-long", "x" * 171, "feedback", "site", None), "at most 170 characters"),
                            (("bad-area", "When", "feedback", "nowhere", None), "the area is one of")):
            try:
                memory.new(root, *args)
            except ValueError as exc:
                assert words in str(exc), exc
            else:
                raise AssertionError(f"{args[0]}: no error")


def main() -> int:
    tests = [(name, fn) for name, fn in sorted(globals().items()) if name.startswith("test_") and callable(fn)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {name}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} tests passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Offline self-test for `tools/adr.py`, and the gate's check of docs/adr/ and docs/decisions/.

    python3 tools/test_adr.py

The first two tests run `check` on the real directories. The others use a fixture
directory and pin each rule: numbers without a gap, written sections, a
successor that exists, and a table that matches the records.
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adr  # noqa: E402

DAY = "2026-12-25"


def _record(n: int, title="A decision", status="accepted") -> str:
    body = "\n\n".join(f"## {s}\n\nText of {s}." for s in adr.SECTIONS)
    return (f"# {n:04d}. {title}\n\n- **Status:** {status}\n- **Date:** {DAY}\n"
            f"- **Deciders:** operator\n\n{body}\n")


def _fixture(tmp: str, count=3) -> Path:
    d = Path(tmp)
    (d / adr.TEMPLATE).write_text((adr.ADR_DIR / adr.TEMPLATE).read_text(encoding="utf-8"), encoding="utf-8")
    (d / adr.README).write_text(f"# Records\n\n{adr.START}\n{adr.END}\n\nAfter the table.\n", encoding="utf-8")
    for n in range(1, count + 1):
        (d / f"{n:04d}-a-decision.md").write_text(_record(n), encoding="utf-8")
    adr.write_index(d)
    return d


def _edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, old
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def _one(d: Path, words: str) -> None:
    problems = adr.check(d)
    assert len(problems) == 1 and words in problems[0], problems


def test_the_real_directory_is_clean():
    assert adr.check(adr.ADR_DIR) == []


def test_an_instances_own_directory_is_clean():
    if adr.INSTANCE_DIR.exists():   # downstream only
        assert adr.check(adr.INSTANCE_DIR) == []


def test_another_directory_has_its_own_numbers_and_the_platforms_template():
    platform = (adr.ADR_DIR / adr.README).read_bytes()
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "docs" / "decisions"
        assert adr.main(["check", "--dir", str(d)]) == 1   # nothing there yet
        assert not d.exists()
        assert adr.main(["new", "Our first decision", "--date", DAY, "--dir", str(d)]) == 0
        path = d / "0001-our-first-decision.md"
        assert sorted(p.name for p in d.iterdir()) == [path.name, adr.README]
        assert any("template text" in p for p in adr.check(d))
        path.write_text(_record(1, "Our first decision"), encoding="utf-8")
        assert adr.main(["index", "--dir", str(d)]) == 0
        assert adr.main(["check", "--dir", str(d)]) == 0
        _edit(path, "Text of Links.", "Departs from [0006](../adr/0006-gone.md).")
        _one(d, "../adr/0006-gone.md")
    assert (adr.ADR_DIR / adr.README).read_bytes() == platform


def test_a_clean_fixture_has_no_problem():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        assert adr.check(d) == []
        assert (d / adr.README).read_text(encoding="utf-8").endswith("After the table.\n")
        assert adr.write_index(d) is False


def test_a_gap_and_a_duplicate_number_are_found():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        (d / "0002-a-decision.md").unlink()
        adr.write_index(d)
        _one(d, "0002: missing")
        (d / "0002-a-decision.md").write_text(_record(2), encoding="utf-8")
        (d / "0002-another.md").write_text(_record(2), encoding="utf-8")
        adr.write_index(d)
        _one(d, "two records")


def test_a_missing_or_empty_section_is_found():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        _edit(d / "0001-a-decision.md", "## Reopen when", "## Revisit")
        _edit(d / "0002-a-decision.md", "Text of Links.", "")
        problems = adr.check(d)
        assert len(problems) == 2, problems
        assert "sections are" in problems[0] and "'Links' is empty" in problems[1]


def test_status_date_and_heading_are_checked():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        _edit(d / "0001-a-decision.md", "accepted", "done")
        _edit(d / "0002-a-decision.md", DAY, "25 December")
        _edit(d / "0003-a-decision.md", "# 0003.", "# 0004.")
        adr.write_index(d)
        text = "\n".join(adr.check(d))
        assert "status 'done'" in text and "date '25 December'" in text and "'# 0003. <title>'" in text


def test_a_superseded_record_names_a_later_existing_one():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        for successor, clean in (("0003", True), ("0009", False), ("0001", False), ("0002", False)):
            (d / "0002-a-decision.md").write_text(
                _record(2, status=f"superseded by {successor}"), encoding="utf-8")
            adr.write_index(d)
            if clean:
                assert adr.check(d) == []
            else:
                _one(d, "no later record")


def test_a_stale_table_is_found_and_index_repairs_it():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        _edit(d / "0001-a-decision.md", "accepted", "retired")
        _one(d, "adr.py index")
        assert adr.write_index(d) is True and adr.check(d) == []


def test_a_link_to_a_missing_record_is_found():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        _edit(d / "0001-a-decision.md", "Text of Links.", "[0002](0002-a-decision.md), [0009](0009-gone.md).")
        _one(d, "0009-gone.md")


def test_new_takes_the_next_number_and_supersedes():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        old_text = (d / "0002-a-decision.md").read_text(encoding="utf-8")
        path = adr.new(d, 'Feeds, "read" once \\1', DAY, supersedes="0002")
        assert path.name == "0004-feeds-read-once-1.md"
        rec = adr.parse(path)
        assert (rec["title"], rec["status"], rec["date"]) == ('Feeds, "read" once \\1', "proposed", DAY)
        assert (d / "0002-a-decision.md").read_text(encoding="utf-8") == old_text.replace(
            "**Status:** accepted", "**Status:** superseded by 0004")
        _one(d, "template text")   # an unwritten record does not pass the gate


def test_an_amended_record_stays_in_force_and_names_every_amendment():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        old = d / "0002-a-decision.md"
        was = old.read_text(encoding="utf-8")
        adr.new(d, "First change", DAY, amends="0002")
        adr.new(d, "Second change", DAY, amends="0002")
        assert old.read_text(encoding="utf-8") == was.replace("**Status:** accepted", "**Status:** accepted, amended by 0004, 0005")
        assert not [p for p in adr.check(d) if p.startswith("0002")], adr.check(d)
        adr.new(d, "The end", DAY, supersedes="0002")
        assert adr.parse(old)["status"] == "superseded by 0006"
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        (d / "0002-a-decision.md").write_text(_record(2, status="accepted, amended by 0001"), encoding="utf-8")
        adr.write_index(d)
        _one(d, "amended by 0001, which is no later record")


def test_new_refuses_a_bad_request_and_writes_nothing():
    with tempfile.TemporaryDirectory() as t:
        d = _fixture(t)
        before = sorted(p.name for p in d.iterdir())
        for title, day, old in (("...", DAY, None), ("A", "tomorrow", None), ("A", DAY, "0009")):
            try:
                adr.new(d, title, day, old)
            except ValueError:
                pass
            else:
                raise AssertionError((title, day, old))
        assert sorted(p.name for p in d.iterdir()) == before


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"PASS {t.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {t.__name__}: {exc!r}")
    print(f"{len(tests) - failed} of {len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

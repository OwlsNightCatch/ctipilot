#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/fold_entries.py`.

    python3 tools/test_fold_entries.py

The only tool that removes an entry file. Runs against a temporary store
(entries/ and a registry in a temp directory, the legacy-queue step stubbed),
so nothing in the repository is read or written.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fold_under_test", _HERE / "fold_entries.py")
fe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fe)

RUN = "2026-12-07T0355Z-intel"


def _entry(eid: str, refs: str, updates: str) -> str:
    return (f"---\nid: {eid}\nrun_id: 2026-11-01T0300Z-intel\n{refs}\n{updates}\n---\n\n"
            f"Body of {eid}.\n")


SURVIVOR = _entry("2026-11-01/keep", "references: []",
                  "updates:\n"
                  '  - at: "2026-12-07T04:00:00Z"\n'
                  f"    run_id: {RUN}\n"
                  "    type: improvement\n"
                  "    summary: >\n"
                  "      Carried the duplicate's facts over.\n"
                  "    fields: [body]")
DUP = _entry("2026-11-02/dup", "references: []", "updates: []")
INLINE = _entry("2026-11-03/inline", 'references: ["2026-11-02/dup"]', "updates: []")
BLOCK = _entry("2026-11-04/block",
               'references:\n  - "2026-11-02/dup"\n  - "2026-11-01/keep"', "updates: []")
REGISTRY = ('schema: 1\nentities:\n  - key: "actor:x"\n    type: actor\n    name: "X"\n'
            '    relations:\n      - to: "tool:y"\n        type: uses\n'
            '        source: "2026-11-02/dup"\n')


class Store:
    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        files = {"2026-11-01/keep": SURVIVOR, "2026-11-02/dup": DUP,
                 "2026-11-03/inline": INLINE, "2026-11-04/block": BLOCK}
        for eid, text in files.items():
            p = root / "entries" / f"{eid}.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        (root / "entities").mkdir()
        (root / "entities" / "registry.yaml").write_text(REGISTRY, encoding="utf-8")
        self.saved = (fe.ROOT, fe.ENTRIES, fe.REGISTRY, fe._mark_folded_in_legacy_queue)
        fe.ROOT, fe.ENTRIES = root, root / "entries"
        fe.REGISTRY = root / "entities" / "registry.yaml"
        fe._mark_folded_in_legacy_queue = lambda dups, run_id: None
        self.root = root
        return self

    def read(self, eid: str) -> str:
        return (self.root / "entries" / f"{eid}.md").read_text(encoding="utf-8")

    def __exit__(self, *exc):
        fe.ROOT, fe.ENTRIES, fe.REGISTRY, fe._mark_folded_in_legacy_queue = self.saved
        self.tmp.cleanup()


def _run(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = fe.main(argv)
    return rc, out.getvalue()


def test_dry_run_writes_nothing():
    with Store() as s:
        before = {e: s.read(e) for e in ("2026-11-01/keep", "2026-11-03/inline")}
        rc, out = _run(["--run", RUN, "--into", "2026-11-01/keep", "2026-11-02/dup", "--dry-run"])
        assert rc == 0 and "dry run" in out
        assert all(s.read(e) == t for e, t in before.items())
        assert (s.root / "entries" / "2026-11-02" / "dup.md").is_file()


def test_fold_moves_every_pointer_and_removes_the_duplicate():
    with Store() as s:
        rc, out = _run(["--run", RUN, "--into", "2026-11-01/keep", "2026-11-02/dup"])
        assert rc == 0, out
        assert not (s.root / "entries" / "2026-11-02" / "dup.md").exists()
        keep = s.read("2026-11-01/keep")
        assert "    merged_from: [2026-11-02/dup]" in keep, keep
        inline = s.read("2026-11-03/inline")
        assert 'references: ["2026-11-01/keep"]' in inline, inline
        assert "    internal: true" in inline and f"    run_id: {RUN}" in inline
        assert "    fields: [references]" in inline
        block = s.read("2026-11-04/block")
        assert block.count("2026-11-01/keep") == 1 and "2026-11-02/dup" not in block, block
        reg = fe.REGISTRY.read_text(encoding="utf-8")
        assert 'source: "2026-11-01/keep"' in reg and "2026-11-02/dup" not in reg


def test_a_second_fold_extends_merged_from():
    text = fe._set_merged_from(SURVIVOR, RUN, ["2026-11-02/dup"])
    text = fe._set_merged_from(text, RUN, ["2026-11-02/dup", "2026-11-05/other"])
    assert "    merged_from: [2026-11-02/dup, 2026-11-05/other]" in text, text
    assert text.count("merged_from") == 1


def test_a_fold_carries_what_the_duplicate_had_folded_and_what_it_answers():
    """A went into B, now B goes into C: A's old link and the threat model's
    records still have to find C, and C now answers what B answered."""
    import re
    folded_before = DUP.replace("updates: []", 'requirements: ["RFI-2026-001", PIR-002]\nupdates:\n'
                                '  - at: "2026-11-10T04:00:00Z"\n    run_id: 2026-11-10T0355Z-intel\n    type: improvement\n'
                                "    summary: >\n      Folded.\n    fields: [body]\n    merged_from: [2026-10-30/first, 2026-11-05/stands]\n"
                                '  - at: "2026-11-11T04:00:00Z"\n    run_id: 2026-11-11T0355Z-intel\n    type: improvement\n'
                                "    summary: >\n      Folded.\n    fields: [body]\n    merged_from: 2026-10-31/second")
    for held, want in (("", '["RFI-2026-001", "PIR-002"]'), ("requirements: [PIR-002]\n", '["PIR-002", "RFI-2026-001"]'),
                       ("requirements: []\n", '["RFI-2026-001", "PIR-002"]'),
                       ("requirements:\n  - PIR-001\n", '["PIR-001", "RFI-2026-001", "PIR-002"]')):
        with Store() as s:
            entries = s.root / "entries"
            (entries / "2026-11-02" / "dup.md").write_text(folded_before, encoding="utf-8")
            (entries / "2026-11-05").mkdir()
            (entries / "2026-11-05" / "stands.md").write_text(_entry("2026-11-05/stands", "references: []", "updates: []"), encoding="utf-8")
            (entries / "2026-11-01" / "keep.md").write_text(SURVIVOR.replace("updates:\n", held + "updates:\n", 1), encoding="utf-8")
            rc, out = _run(["--run", RUN, "--into", "2026-11-01/keep", "2026-11-02/dup"])
            keep = s.read("2026-11-01/keep")
            assert rc == 0 and "    merged_from: [2026-11-02/dup, 2026-10-30/first, 2026-10-31/second]" in keep, (out, keep)
            assert re.findall(r"^requirements:.*$", keep, re.M) == [f"requirements: {want}"], keep
            assert "    fields: [body, requirements]" in keep, "the fire's record names the field it changed"
            assert "2026-10-30/first" in out and "RFI-2026-001" in out, out
            entry = fe.cm.load_entry(entries / "2026-11-01" / "keep.md")
            assert entry["requirements"] == fe.cm.parse_yaml_subset(f"x: {want}")["x"], entry
    # nothing new to carry: not a word more, in the file or on the console
    with Store() as s:
        (s.root / "entries" / "2026-11-02" / "dup.md").write_text(DUP.replace("updates: []", "requirements: [PIR-002]\nupdates: []"), encoding="utf-8")
        (s.root / "entries" / "2026-11-01" / "keep.md").write_text(SURVIVOR.replace("updates:\n", "requirements: [PIR-002]\nupdates:\n", 1), encoding="utf-8")
        _, out = _run(["--run", RUN, "--into", "2026-11-01/keep", "2026-11-02/dup"])
        assert "carried" not in out and "    fields: [body]\n" in s.read("2026-11-01/keep"), out


def test_refusals():
    with Store():
        for argv, why in (
            (["--run", "2026-12-08T0355Z-intel", "--into", "2026-11-01/keep", "2026-11-02/dup"],
             "no single record"),
            (["--run", RUN, "--into", "2026-11-01/keep", "2026-11-01/keep"], "cannot be the survivor"),
            (["--run", RUN, "--into", "2026-11-01/keep", "2026-11-09/missing"], "not found"),
        ):
            try:
                _run(argv)
            except SystemExit as exc:
                assert why in str(exc), (why, str(exc))
            else:
                raise AssertionError(f"expected a refusal: {why}")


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

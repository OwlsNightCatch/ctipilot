#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/state_edit.py`.

    python3 tools/test_state_edit.py

Works on temporary copies: an edit changes only the records it names and the
rest of the file stays byte-identical in the repo's serialization
(indent=1, ASCII escapes, trailing newline, insertion order).
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("state_edit_under_test", _HERE / "state_edit.py")
se = importlib.util.module_from_spec(spec)
spec.loader.exec_module(se)

CVES = {"cves": [{"first_seen": "2026-11-01", "id": "CVE-2026-1000", "last_seen": "2026-11-01",
                  "primary_source_url": "https://a.example/x", "title": "Alpha — flaw"}],
        "fields": {}, "last_updated": "2026-11-01", "schema": "s", "schema_version": 1}
SOURCES = {"categories": {}, "last_updated": "2026-11-01", "schema_version": 1,
           "sources": [{"category": ["vulns"], "id": "a-src", "notes": "first", "publisher": "A",
                        "status": "active", "tier": "standard", "url": "https://a.example/"}]}


class Sandbox:
    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        self.cves, self.src = d / "cves_seen.json", d / "sources.json"
        self.cves.write_text(json.dumps(CVES, indent=1) + "\n", encoding="utf-8")
        self.src.write_text(json.dumps(SOURCES, indent=1) + "\n", encoding="utf-8")
        self.saved = (se.CVES, se.SOURCES)
        se.CVES, se.SOURCES = self.cves, self.src
        return self

    def __exit__(self, *exc):
        se.CVES, se.SOURCES = self.saved
        self.tmp.cleanup()


def test_add_and_bump_keep_format():
    with Sandbox() as sb:
        assert se.main(["cve", "CVE-2026-2000", "--title", "Beta ü", "--source",
                        "https://b.example/y", "--date", "2026-12-03"]) == 0
        assert se.main(["cve", "CVE-2026-1000", "--date", "2026-12-03"]) == 0
        text = sb.cves.read_text(encoding="utf-8")
        data = json.loads(text)
        assert text == json.dumps(data, indent=1) + "\n", "not canonical"
        assert data["cves"][0]["last_seen"] == "2026-12-03"
        assert data["cves"][0]["first_seen"] == "2026-11-01"
        assert data["cves"][1]["id"] == "CVE-2026-2000"
        assert "\\u00fc" in text


def test_existing_title_is_kept_without_replace():
    with Sandbox() as sb:
        before = json.loads(sb.cves.read_text(encoding="utf-8"))["cves"][0]["title"]
        assert se.main(["cve", "CVE-2026-1000", "--title", "Other framing", "--date", "2026-12-03"]) == 0
        assert json.loads(sb.cves.read_text(encoding="utf-8"))["cves"][0]["title"] == before
        assert se.main(["cve", "CVE-2026-1000", "--title", "Better", "--replace", "--date", "2026-12-03"]) == 0
        assert json.loads(sb.cves.read_text(encoding="utf-8"))["cves"][0]["title"] == "Better"


def test_a_bump_flags_a_title_that_says_not_fixed():
    # 2026-12-06: the stored title is the CVE page's description, and an
    # October "not fixed" title outlived the November fix.
    import contextlib, io
    with Sandbox() as sb:
        data = json.loads(sb.cves.read_text(encoding="utf-8"))
        data["cves"][0]["title"] = "Alpha: session flaw not fixed by the October releases"
        sb.cves.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert se.main(["cve", "CVE-2026-1000", "--date", "2026-12-03"]) == 0
        assert "says 'not fixed'" in out.getvalue() and "--replace" in out.getvalue(), out.getvalue()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert se.main(["cve", "CVE-2026-1000", "--title", "Alpha: session flaw fixed in 2.0",
                            "--replace", "--date", "2026-12-04"]) == 0
        assert "check CVE" not in out.getvalue(), out.getvalue()


def test_an_over_long_title_gets_a_note():
    import contextlib, io
    with Sandbox():
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert se.main(["cve", "CVE-2026-3001", "--title", "word " * 50, "--source",
                            "https://a.example/advisory", "--date", "2026-12-03"]) == 0
        assert "the CVE index shows 110" in out.getvalue(), out.getvalue()
        build = (Path(se.__file__).resolve().parent.parent / "site/build.py").read_text(encoding="utf-8")
        assert "CVE_INDEX_TITLE_CHARS = content_model.CVE_TITLE_CHARS\n" in build   # the page clips at the number the note names
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert se.main(["cve", "CVE-2026-3002", "--title", "Alpha: auth bypass, fixed in 2.0",
                            "--source", "https://a.example/advisory", "--date", "2026-12-03"]) == 0
        assert "note" not in out.getvalue(), out.getvalue()


def test_new_cve_needs_title_and_source():
    with Sandbox():
        assert se.main(["cve", "CVE-2026-3000"]) == 2
        assert se.main(["cve", "not-a-cve", "--title", "x", "--source", "y"]) == 2


def test_a_source_that_is_no_url_is_refused_and_writes_nothing():
    # 2026-12-22: a fire passed the entry id, twice. The STIX export carried it
    # as a reference URL and failed the OASIS validator for four days.
    import contextlib, io
    with Sandbox() as sb:
        before = sb.cves.read_text(encoding="utf-8")
        for bad in ("2026-12-22/cve-2026-2000-beta", "b.example/y", "ftp://b.example/y", "https://", "https:///y",
                    "https://b.example/a b", "https://[b.example/y"):
            for argv in (["CVE-2026-2000", "--title", "Beta"], ["CVE-2026-1000", "--replace"], ["CVE-2026-1000"]):
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    assert se.main(["cve", *argv, "--source", bad, "--date", "2026-12-03"]) == 2, (bad, argv)
                assert "sources[].url" in err.getvalue() and "http" in err.getvalue(), err.getvalue()
        assert sb.cves.read_text(encoding="utf-8") == before
        assert se.main(["cve", "CVE-2026-1000", "--source", "http://c.example/z?a=1#b", "--replace"]) == 0


def test_check_names_a_stored_source_that_is_no_url():
    import contextlib, io
    with Sandbox() as sb:
        saved, se.ROOT = se.ROOT, Path(sb.tmp.name)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                assert se.main(["check"]) == 0
            data = json.loads(sb.cves.read_text(encoding="utf-8"))
            data["cves"][0]["primary_source_url"] = "2026-12-22/cve-2026-1000-alpha"
            sb.cves.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
            with contextlib.redirect_stdout(out):
                assert se.main(["check"]) == 1
            assert "CVE-2026-1000: primary_source_url" in out.getvalue() and "--replace" in out.getvalue(), out.getvalue()
        finally:
            se.ROOT = saved


def test_bump_never_moves_last_seen_backwards():
    with Sandbox() as sb:
        se.main(["cve", "CVE-2026-1000", "--date", "2026-10-01"])
        assert json.loads(sb.cves.read_text())["cves"][0]["last_seen"] == "2026-11-01"


def test_source_set_and_note_append():
    with Sandbox() as sb:
        assert se.main(["source", "a-src", "--set", "consecutive_quiet_periods=2",
                        "--set", "rss_url=https://a.example/feed", "--note", "feed found",
                        "--date", "2026-12-03"]) == 0
        rec = json.loads(sb.src.read_text())["sources"][0]
        assert rec["consecutive_quiet_periods"] == 2
        assert rec["rss_url"] == "https://a.example/feed"
        assert rec["notes"] == "first | 2026-12-03 feed found"
        assert se.main(["source", "a-src", "--set", "id=b"]) == 2
        assert se.main(["source", "missing", "--set", "x=1"]) == 2


def test_source_add_from_the_shape_defaults_the_counters():
    with Sandbox() as sb:
        rec = dict(se.SOURCE_SHAPE, id="new-src")
        f = Path(sb.tmp.name) / "rec.json"
        f.write_text(json.dumps(rec), encoding="utf-8")
        assert se.main(["source-add", "--file", str(f)]) == 0
        added = [s for s in json.loads(sb.src.read_text())["sources"] if s["id"] == "new-src"][0]
        assert added["consecutive_quiet_periods"] == 0 and added["consecutive_fetch_failures"] == 0
        assert added["last_successful_fetch"] and added["status"] == "candidate", added
        assert se.main(["source-add", "--file", str(f)]) == 2, "an existing id is refused"
        assert se.main(["source-add", "--shape"]) == 0
        assert se.main(["source-add"]) == 2


def test_source_add_refuses_a_fetch_method_outside_the_vocabulary():
    with Sandbox() as sb:
        data = json.loads(sb.src.read_text())
        data["fetch_methods"] = {"rss": "", "bridge": "", "webfetch": ""}
        sb.src.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
        f = Path(sb.tmp.name) / "rec.json"
        f.write_text(json.dumps(dict(se.SOURCE_SHAPE, id="x-src", fetch_method="extract")), encoding="utf-8")
        before = sb.src.read_text()
        assert se.main(["source-add", "--file", str(f)]) == 2
        assert sb.src.read_text() == before, "a refused record writes nothing"
        f.write_text(json.dumps(dict(se.SOURCE_SHAPE, id="x-src", fetch_method="bridge")), encoding="utf-8")
        assert se.main(["source-add", "--file", str(f)]) == 0


def test_a_source_value_outside_its_vocabulary_is_refused():
    # v4.122 (2026-12-13 retro R6): `fetch_method: extract` passed source-add and
    # FAILed the gate's sources-schema afterwards.
    with Sandbox() as sb:
        data = json.loads(sb.src.read_text())
        data.update(fetch_methods={"_ladder": "note", "rss": "", "bridge": "", "webfetch": ""},
                    tiers={"standard": "", "essential": ""}, categories={"vulns": "", "news": ""})
        sb.src.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
        f = Path(sb.tmp.name) / "rec.json"
        bad = dict(se.SOURCE_SHAPE, id="new-src", fetch_method="extract", category=["vulns"])
        f.write_text(json.dumps(bad), encoding="utf-8")
        assert se.main(["source-add", "--file", str(f)]) == 2
        assert se.vocab_errors(bad, data) == ["fetch_method extract is not in the vocabulary (rss, bridge, webfetch)"]
        f.write_text(json.dumps(dict(bad, fetch_method="bridge")), encoding="utf-8")
        assert se.main(["source-add", "--file", str(f)]) == 0
        assert se.main(["source", "a-src", "--set", "fetch_method=_ladder"]) == 2, "a note key is no value"
        assert se.main(["source", "a-src", "--set", 'category=["vulns","press"]']) == 2
        assert se.main(["source", "a-src", "--set", "fetch_method=webfetch"]) == 0


def test_promote_flips_only_due_candidates_with_a_note():
    import types
    src = {**SOURCES, "sources": SOURCES["sources"] + [
        {"category": ["news"], "id": "c-src", "notes": "", "publisher": "C", "status": "candidate",
         "tier": "standard", "url": "https://c.example/"},
        {"category": ["news"], "id": "d-src", "notes": "x", "publisher": "D", "status": "candidate",
         "tier": "standard", "url": "https://d.example/"}]}
    fake = types.ModuleType("run_summary")
    fake._promotion_due = lambda srcs, after: [
        {"id": "c-src", "contributing_runs": 4, "last_run_id": "2026-12-02T2049Z-intel"}]
    saved = sys.modules.get("run_summary")
    sys.modules["run_summary"] = fake
    try:
        with Sandbox() as sb:
            sb.src.write_text(json.dumps(src, indent=1) + "\n", encoding="utf-8")
            before = sb.src.read_text()
            assert se.main(["promote", "--run-id", "2026-12-03T0355Z-intel", "--dry-run"]) == 0
            assert sb.src.read_text() == before
            assert se.main(["promote", "--run-id", "2026-12-03T0355Z-intel"]) == 0
            recs = {r["id"]: r for r in json.loads(sb.src.read_text())["sources"]}
            assert recs["c-src"]["status"] == "active", recs["c-src"]
            assert "promoted candidate to active, cited by published entries from 4 distinct runs" \
                in recs["c-src"]["notes"] and not recs["c-src"]["notes"].startswith(" | ")
            assert recs["d-src"]["status"] == "candidate" and recs["d-src"]["notes"] == "x"
            # a second close promotes nothing more
            assert se.main(["promote", "--run-id", "2026-12-03T0355Z-intel"]) == 0
            assert json.loads(sb.src.read_text())["sources"][1]["notes"].count("promoted") == 1
    finally:
        if saved is not None:
            sys.modules["run_summary"] = saved
        else:
            sys.modules.pop("run_summary", None)


def test_a_close_promotion_lands_in_the_records_sources_changed_once():
    import tempfile
    sys.path.insert(0, str(Path(se.__file__).resolve().parent))
    import run_record  # noqa: PLC0415
    with tempfile.TemporaryDirectory() as d:
        rec = Path(d) / "r.md"
        rec.write_text("---\nrun_id: 2026-12-07T0355Z-intel\nsources_changed:\n"
                       "  - id: a-src\n    change: notes fixed\n---\n\n## Notes\n", encoding="utf-8")
        saved = run_record.record_path
        run_record.record_path = lambda rid: rec
        try:
            ch = [{"id": "c-src", "change": "promoted candidate to active at close: x"}]
            se._record_changes("2026-12-07T0355Z-intel", ch)
            se._record_changes("2026-12-07T0355Z-intel", ch)
            got = run_record.load_record("2026-12-07T0355Z-intel")["sources_changed"]
        finally:
            run_record.record_path = saved
    assert [c["id"] for c in got] == ["a-src", "c-src"], got


def test_ledger_books_the_fires_source_rows_once():
    # 2026-12-14 retro R4: every fire wrote its own loop over the ledgers
    try:
        import yaml  # noqa: F401
    except ImportError:
        return
    srcs = [{"id": i, "publisher": i, "category": ["vulns"], "status": "active", "tier": "standard",
             "url": f"https://{i}.example/", "last_successful_fetch": "2026-12-10",
             "consecutive_fetch_failures": 1, "consecutive_quiet_periods": q}
            for i, q in (("a-src", 1), ("b-src", 2), ("c-src", 0), ("d-src", 4), ("e-src", 3))]
    with Sandbox() as sb:
        sb.src.write_text(json.dumps(dict(SOURCES, sources=srcs), indent=1) + "\n", encoding="utf-8")
        root = Path(sb.tmp.name)
        work = root / "work" / "2026-12-14T0355Z-intel"
        work.mkdir(parents=True)
        (work / "findings.S1.yaml").write_text(
            "fetch_failures:\n  - { id: c-src, error_class: transport-403 }\n"
            "source_ledger:\n"
            "  - { id: a-src, attempted: true, transport: probe, returned: 0 }\n"
            "  - { id: b-src, attempted: true, transport: probe+extract, returned: 1 }\n"
            "  - { id: c-src, attempted: true, transport: extract, returned: 0 }\n"
            "  - { id: d-src, attempted: true, transport: WebSearch, returned: 0 }\n"
            "  - { id: e-src, attempted: false, note: no listing }\n"
            "  - { id: revision-watch, attempted: true, returned: 0 }\n", encoding="utf-8")
        saved = (se.ROOT, se._base_sources)
        se.ROOT, se._base_sources = root, (lambda run_id: {s["id"]: dict(s) for s in srcs})
        try:
            assert se.main(["ledger", "2026-12-14T0355Z-intel"]) == 0
            text = sb.src.read_text(encoding="utf-8")
            assert text == json.dumps(json.loads(text), indent=1) + "\n", "not canonical"
            got = {s["id"]: s for s in json.loads(text)["sources"]}
            assert got["a-src"]["last_successful_fetch"] == "2026-12-14"
            assert got["a-src"]["consecutive_quiet_periods"] == 2 and got["a-src"]["consecutive_fetch_failures"] == 0
            assert got["b-src"]["consecutive_quiet_periods"] == 0 and got["b-src"]["last_successful_fetch"] == "2026-12-14"
            assert got["c-src"]["consecutive_fetch_failures"] == 2 and got["c-src"]["last_successful_fetch"] == "2026-12-10"
            assert got["d-src"] == srcs[3] and got["e-src"] == srcs[4], "search-only and unattempted rows move nothing"
            # a second call counts from the base again: nothing moves twice
            assert se.main(["ledger", "2026-12-14T0355Z-intel"]) == 0
            assert sb.src.read_text(encoding="utf-8") == text
            # a second fire of the day books no second quiet period or failure
            base2 = {s["id"]: dict(s) for s in json.loads(text)["sources"]}
            noon = root / "work" / "2026-12-14T1200Z-intel"
            noon.mkdir()
            (noon / "findings.S1.yaml").write_text(
                "fetch_failures:\n  - { id: c-src, error_class: transport-403 }\n"
                "source_ledger:\n"
                "  - { id: a-src, attempted: true, transport: extract, returned: 0 }\n"
                "  - { id: b-src, attempted: true, transport: extract, returned: 0 }\n"
                "  - { id: c-src, attempted: true, transport: extract, returned: 0 }\n", encoding="utf-8")
            se._base_sources = lambda run_id: base2
            assert se.main(["ledger", "2026-12-14T1200Z-intel"]) == 0
            again = {s["id"]: s for s in json.loads(sb.src.read_text(encoding="utf-8"))["sources"]}
            assert again["a-src"]["consecutive_quiet_periods"] == 2 and again["c-src"]["consecutive_fetch_failures"] == 2
            assert again["b-src"]["consecutive_quiet_periods"] == 1, "used at dawn, quiet at noon: one period"
            sb.src.write_text(text, encoding="utf-8")
            se._base_sources = lambda run_id: {s["id"]: dict(s) for s in srcs}
            # a counter the fire set by hand is kept
            data = json.loads(text)
            data["sources"][0]["consecutive_quiet_periods"] = 0
            sb.src.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
            assert se.main(["ledger", "2026-12-14T0355Z-intel"]) == 0
            assert json.loads(sb.src.read_text(encoding="utf-8"))["sources"][0]["consecutive_quiet_periods"] == 0
        finally:
            se.ROOT, se._base_sources = saved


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

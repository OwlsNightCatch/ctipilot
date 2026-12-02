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


def test_new_cve_needs_title_and_source():
    with Sandbox():
        assert se.main(["cve", "CVE-2026-3000"]) == 2
        assert se.main(["cve", "not-a-cve", "--title", "x", "--source", "y"]) == 2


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

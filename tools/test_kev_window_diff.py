#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/kev_window_diff.py`.

    python3 tools/test_kev_window_diff.py

Pins the v4.26 additions: the negative-KEV phrasing that marks a stale
statement (and the listing statement that clears it), and that the Phase 0
artefact is never replaced by a later re-run without --force.
"""
from __future__ import annotations

import importlib.util
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kev_window_diff_under_test", _HERE / "kev_window_diff.py")
kw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kw)


def _stale(text: str) -> bool:
    return bool(kw._NOT_KEV_RE.search(text)) and not kw._KEV_ADDED_RE.search(kw._NOT_KEV_RE.sub(" ", text))


def test_negative_kev_statements():
    assert _stale("Drupal says it is exploited, but the flaw is not on the list of known exploited vulnerabilities.")
    assert _stale("CVE-2026-1 is not yet listed in KEV.")
    assert _stale("It is absent from CISA's KEV catalog.")
    assert not _stale("CISA added the flaw to KEV on 2026-11-27.")
    assert not _stale("It was not on KEV on 2026-11-26; CISA added it to KEV on 2026-11-27.")
    assert not _stale("Exploitation is confirmed by the vendor.")


def test_persist_never_replaces_the_phase0_artefact():
    with tempfile.TemporaryDirectory() as d:
        saved = kw.ROOT
        kw.ROOT = Path(d)
        try:
            kw._persist("2026-12-03T0355Z-intel", "first")
            kw._persist("2026-12-03T0355Z-intel", "second")
            dest = Path(d) / "work" / "2026-12-03T0355Z-intel" / "kev-window.txt"
            assert dest.read_text() == "first\n"
            kw._persist("2026-12-03T0355Z-intel", "third", force=True)
            assert dest.read_text() == "third\n"
        finally:
            kw.ROOT = saved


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

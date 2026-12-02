#!/usr/bin/env python3
"""Stdlib-only offline self-test for the `extract` ladder's no-trafilatura path.

    python3 tools/test_fetch_source_extract.py

Without trafilatura the ladder used to return the raw HTML of every page,
100 to 400 K characters of markup a research agent then reads in full. It
now falls back to stdlib text (`stdlib-direct`) and says so once on stderr.
"""
from __future__ import annotations

import importlib.util
import io
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fetch_source_extract_under_test", _HERE / "fetch_source.py")
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)

PARA = ("Acme fixed a pre-authentication remote code execution flaw in Gateway 4.2 and says "
        "attackers exploited it against exposed management interfaces before the patch. ")
PAGE = f"""<!doctype html><html><head><title>Acme advisory AS-1</title>
<script>var tracking = "do not keep this";</script><style>.x{{color:red}}</style></head>
<body><header><nav><a href="/">Home</a> Products Support</nav></header>
<main><h1>Advisory AS-1</h1><p>{PARA * 3}</p><ul><li>Gateway 4.2.0 to 4.2.6</li></ul></main>
<footer>Copyright Acme</footer></body></html>"""


def test_stdlib_readable_keeps_main_text_only():
    out = fs.stdlib_readable(PAGE, "https://acme.example/as-1")
    assert out.startswith("---\ntitle: Acme advisory AS-1\nurl: https://acme.example/as-1\n---\n"), out[:120]
    assert "# Advisory AS-1" in out and "- Gateway 4.2.0 to 4.2.6" in out, out
    assert "pre-authentication remote code execution" in out
    for gone in ("tracking", "color:red", "Products Support", "Copyright"):
        assert gone not in out, gone
    assert "<" not in out, "no markup survives"


def test_stdlib_readable_without_main_uses_the_body():
    html = f"<html><body><div><p>{PARA * 3}</p></div><aside>related links</aside></body></html>"
    out = fs.stdlib_readable(html)
    assert "pre-authentication" in out and "related links" not in out, out


def test_extract_page_falls_back_to_stdlib_text_without_trafilatura():
    saved = (fs.fetch, fs._trafilatura, fs._jina_fetch, sys.stderr)
    fs.fetch = lambda url, accept=None: (200, PAGE.encode(), {})
    fs._trafilatura = lambda: None
    fs._jina_fetch = lambda url: (_ for _ in ()).throw(AssertionError("must not spend reader credit"))
    fs._warned_no_trafilatura = False
    err = io.StringIO()
    sys.stderr = err
    try:
        text, method = fs.extract_page("https://acme.example/as-1")
        fs.extract_page("https://acme.example/as-1")
    finally:
        fs.fetch, fs._trafilatura, fs._jina_fetch, sys.stderr = saved
    assert method == "stdlib-direct", method
    assert "<html" not in text.lower() and "Advisory AS-1" in text
    assert err.getvalue().count("trafilatura is not installed") == 1, err.getvalue()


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

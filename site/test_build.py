#!/usr/bin/env python3
"""Stdlib-only smoke tests for site/build.py (v3 pipeline SSG).

Run with: `python3 site/test_build.py` from the repo root. Returns
exit code 0 on pass, 1 on any failure. Used as a gate by
tools/check_run.py and by CI.

Tests cover:
    - Markdown → HTML rendering + URL-scheme allowlist + control-char
      stripping (unchanged security primitives)
    - secret scanner, CDATA safety, XML DTD/entity refusal, path-segment
      safety
    - content_model round-trip (strict-YAML-subset parse/dump, entry
      loader, schema validation)
    - render_brief_sections: section stubs, TL;DR ordering, the
      Immediate-Action callout, § Updates from changelog records, action
      items, run notes
    - the entry lifecycle (v4.0): updates[] ⇔ body-section pairing, activity
      windowing, the live timeline's UPD rows, entry-page revision history,
      per-record feed items, the home Updates card
    - briefbook.json / alerts.json shapes
    - day grouping + section-key routing
    - RSS generation from fixture entries (incl. sector slices)
    - entity appearance matching (registry keys, aliases, CVE ids)
    - umami/CSP consistency + the branding profile contract
"""

import base64
import contextlib
import copy
import hashlib
import html as html_mod
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(__file__).resolve().parent

if (ROOT / "config" / "instance.yaml").is_file():
    # A downstream instance has its own branding (docs/private-deployment.md).
    # The suite tests the build against upstream's names, so it brings them:
    # the defaults plus one feed slice and one cohort.
    _brand = tempfile.NamedTemporaryFile("w", suffix=".yaml", encoding="utf-8")
    _brand.write("""feeds:
  sector_slices:
    - filename: "feed-public-sector.xml"
      title_suffix: "Public sector"
      description: "Items affecting public-sector environments."
      sectors:
        - "public-sector"
trends:
  cohorts:
    - key: "ransomware"
      title: "Ransomware items / week"
      match: "any"
      tags:
        - "ransomware"
""")
    _brand.flush()
    os.environ["BRANDING_YAML"] = _brand.name
os.environ.pop("CTIPILOT_GITHUB_REPO", None)  # a runner's own repository is not what the suite tests

sys.path.insert(0, str(SITE))
import components  # noqa: E402
import build  # noqa: E402
import content_model  # noqa: E402
import cve_history  # noqa: E402
import cve_stream  # noqa: E402
import reader_view  # noqa: E402
from build import (  # noqa: E402
    SECTION_EMPTY_STUB,
    _cdata_safe,
    _safe_url,
    _strip_controls,
    _verification_clean_publish,
    _verification_confirmation,
    _xml_validate,
    annotate_sources,
    build_alerts,
    build_briefbook,
    build_entities,
    build_graph_payload,
    build_items_feed,
    build_sector_feeds,
    compute_related_entities,
    daily_run_dates,
    enhance_brief_item_html,
    entries_by_day,
    entry_activity,
    entry_section_key,
    is_safe_path_segment,
    parse_taxonomy,
    render_brief_sections,
    render_day_page,
    render_days_index_page,
    render_entry_card,
    render_changes_page,
    render_entry_page,
    render_inline,
    render_live_brief_page,
    render_markdown,
    render_ops_page,
    render_run_detail_page,
    render_update_card,
    run_url_path,
    scan_for_secrets,
    select_tldr_entries,
    slugify,
    update_records_in,
)

build.MAIN_BRANCH = "main"  # an organization's profile may name another

FAILURES: list[str] = []


def assert_eq(name: str, got, want) -> None:
    if got == want:
        print(f"  ok  {name}")
    else:
        FAILURES.append(f"{name}: got {got!r}, want {want!r}")
        print(f"  FAIL {name}: got {got!r}, want {want!r}")


def assert_true(name: str, cond) -> None:
    if cond:
        print(f"  ok  {name}")
    else:
        FAILURES.append(f"{name}: condition is false")
        print(f"  FAIL {name}")


def assert_in(name: str, needle: str, hay: str) -> None:
    if needle in hay:
        print(f"  ok  {name}")
    else:
        FAILURES.append(f"{name}: {needle!r} not in {hay[:200]!r}")
        print(f"  FAIL {name}")


def assert_not_in(name: str, needle: str, hay: str) -> None:
    if needle not in hay:
        print(f"  ok  {name}")
    else:
        FAILURES.append(f"{name}: {needle!r} found in {hay[:200]!r}")
        print(f"  FAIL {name}: {needle!r} found")


def assert_match(name: str, pattern: str, hay: str) -> None:
    if re.search(pattern, hay):
        print(f"  ok  {name}")
    else:
        FAILURES.append(f"{name}: pattern {pattern!r} not in {hay[:200]!r}")
        print(f"  FAIL {name}")


# ---------------------------------------------------------------------
# Markdown rendering (unchanged security-relevant primitives)
# ---------------------------------------------------------------------
print("== render_inline ==")
assert_eq("bold renders as strong", render_inline("a **bold** term"),
          "a <strong>bold</strong> term")
assert_eq("italic renders as em", render_inline("a *slanted* term"),
          "a <em>slanted</em> term")
assert_eq("inline code renders as code", render_inline("the `key` is here"),
          "the <code>key</code> is here")

link_html = render_inline("see [the advisory](https://example.com/cve)")
assert_in("link href present", 'href="https://example.com/cve"', link_html)
assert_not_in("link bracket leak", "[the advisory]", link_html)
assert_in("external link target=_blank", 'target="_blank"', link_html)
assert_in("external link rel noopener", 'rel="noopener noreferrer"', link_html)
_rep = render_inline("A ([J, 2026-12-02](https://j.example/a)). B ([J, 2026-12-02](https://j.example/a)). "
                     "C ([J, 2026-12-02](https://j.example/a); [E, 2026-12-01](https://e.example/b)). "
                     "D ([E, 2026-12-01](https://e.example/b)).")
assert_eq("a repeated single-source citation renders as ibid.", _rep.count(">ibid.</a>"), 1)
assert_in("ibid. keeps the full label in its title", 'class="cite-rep" href="https://j.example/a"', _rep)
assert_eq("a citation inside a group and after a group stays whole", _rep.count(">E, 2026-12-01</a>"), 2)
assert_eq("each call starts whole", render_inline("D ([E, 2026-12-01](https://e.example/b)).").count("ibid."), 0)
import build as _b
assert_eq("a high entry is signal", _b.entry_is_signal({"priority": "high"}), True)
assert_eq("a notable entry with an exploited CVE is signal",
          _b.entry_is_signal({"priority": "notable", "cves": [{"id": "CVE-1", "status": ["exploited"]}]}), True)
assert_eq("a notable entry with a public PoC is not signal",
          _b.entry_is_signal({"priority": "notable", "cves": [{"id": "CVE-1", "status": ["poc-public"]}]}), False)
relative_html = render_inline("see [other section](#anchor)")
assert_in("relative link href present", 'href="#anchor"', relative_html)
assert_not_in("relative link no target", 'target="_blank"', relative_html)
code_in_label = render_inline("read [`tools/x.py` docs](https://example.com/x)")
assert_in("code span inside link label", "<code>tools/x.py</code>", code_in_label)
assert_not_in("no placeholder leak", "CODE0", code_in_label)

print("== render_markdown ==")
md_html = render_markdown("# Head\n\npara **b**\n\n- a\n- b\n\n```sh\nhi\n```")
assert_in("heading rendered", "<h1", md_html)
assert_in("list rendered", "<li>a</li>", md_html)
assert_in("fence rendered", "<pre><code", md_html)
assert_not_in("no raw bold survives", "**b**", md_html)

# `heading_base` re-levels an embedded document in reading order: the first
# heading lands on the base and nothing below it can skip a level, however
# the author numbered their hashes.
_hb = render_markdown("## A\n\nx\n\n### A1\n\ny\n\n## B\n", heading_base=3)
assert_eq("heading_base re-levels a well-formed document",
          re.findall(r"<h([1-6])", _hb), ["3", "4", "3"])
_gap = render_markdown("#### First\n\nx\n\n#### Second\n\ny\n\n### Later\n",
                       heading_base=3)
assert_eq("an authoring gap never emits a skipped level",
          re.findall(r"<h([1-6])", _gap), ["3", "3", "3"])
_deep = render_markdown("# T\n\n## S\n\n### D\n", heading_base=5)
assert_eq("re-levelling caps at h6", re.findall(r"<h([1-6])", _deep), ["5", "6", "6"])

print("== enhance_brief_item_html (Defender-takeaway callout) ==")
lead_html = enhance_brief_item_html(
    "<p><strong>Defender takeaway:</strong> patch now.</p>"
)
assert_in("leading label promoted to aside",
          '<aside class="callout callout--takeaway"', lead_html)
assert_in("label badge rendered",
          '<span class="callout__label">Defender takeaway</span>', lead_html)
assert_in("body carried into callout, first letter capitalised", "Patch now.", lead_html)
assert_not_in("no leftover empty paragraph", "<p></p>", lead_html)
mid_html = enhance_brief_item_html(
    "<p>Narrative prose with <strong>bold</strong> inline. "
    "<strong>Defender takeaway:</strong> rotate the keys.</p>"
)
assert_in("mid-paragraph label promoted to aside",
          '<aside class="callout callout--takeaway"', mid_html)
assert_in("preceding prose kept as its own paragraph",
          "<p>Narrative prose with <strong>bold</strong> inline.</p>", mid_html)
assert_in("takeaway body carried into callout, capitalised", "Rotate the keys.", mid_html)
two_para = enhance_brief_item_html(
    "<p>First paragraph, no label.</p>\n"
    "<p><strong>Detection guidance:</strong> watch process trees.</p>"
)
assert_in("label-free paragraph untouched",
          "<p>First paragraph, no label.</p>", two_para)
assert_in("detection label maps to detection class",
          'class="callout callout--detection"', two_para)
assert_eq("idempotent on second pass",
          enhance_brief_item_html(mid_html), mid_html)
plain = "<p>No callout label anywhere in this text.</p>"
assert_eq("paragraph without label passes through", enhance_brief_item_html(plain), plain)

print("== _safe_url ==")
assert_eq("javascript: neutered", _safe_url("javascript:alert(1)"), "#")
assert_eq("data: neutered", _safe_url("data:text/html,<b>x</b>"), "#")
assert_eq("vbscript: neutered", _safe_url("vbscript:x"), "#")
assert_eq("mixed-case scheme neutered", _safe_url("JaVaScRiPt:alert(1)"), "#")
assert_eq("control-char smuggle neutered", _safe_url("java\tscript:alert(1)"), "#")
assert_eq("protocol-relative refused", _safe_url("//evil.example/x"), "#")
assert_eq("backslash lead refused", _safe_url("\\\\evil.example\\x"), "#")
assert_eq("https passes", _safe_url("https://ok.example/a"), "https://ok.example/a")
assert_eq("anchor passes", _safe_url("#frag"), "#frag")
assert_eq("relative passes", _safe_url("briefs/2026-07-03/"), "briefs/2026-07-03/")
evil_link = render_inline("[click](javascript:alert(1))")
assert_in("renderer neuters javascript links", 'href="#"', evil_link)

print("== is_safe_path_segment ==")
assert_eq("plain id ok", is_safe_path_segment("cisa-kev"), True)
assert_eq("cve id ok", is_safe_path_segment("CVE-2026-1234"), True)
assert_eq("typed key ok", is_safe_path_segment("actor:lazarus"), True)
assert_eq("dotdot rejected", is_safe_path_segment("../etc"), False)
assert_eq("slash rejected", is_safe_path_segment("a/b"), False)
assert_eq("leading dot rejected", is_safe_path_segment(".htaccess"), False)
assert_eq("empty rejected", is_safe_path_segment(""), False)
assert_eq("a line break at the end rejected", is_safe_path_segment("abc\n"), False)

_isle = build._escape_json_island(json.dumps({"a": "</script><!--</SCRIPT>"}))
assert_eq("text in a data island cannot end it, and reads back the same", ("</" in _isle, "<!--" in _isle, json.loads(_isle)), (False, False, {"a": "</script><!--</SCRIPT>"}))
with tempfile.TemporaryDirectory() as _td:
    _out, build.OUT = build.OUT, Path(_td)
    try:
        (build.OUT / "a.html").write_text('<p>&lt;p onclick=x()&gt;</p><script type="application/ld+json">{"a": "<p onclick=x()>"}</script>', encoding="utf-8")
        (build.OUT / "b.html").write_text('<p title="" onclick=x()>', encoding="utf-8")
        _errs = [e for e in build.self_check(pages=[], feed_files=[], site_url="https://x.example/")[0] if "active markup" in e]
    finally:
        build.OUT = _out
assert_eq("a page with active markup stops the build, a page with text about it does not", [e.split(":")[0] for e in _errs], ["active markup in b.html"])

print("== slugify ==")
assert_eq("slugify basic", slugify("Hello, World! 42"), "hello-world-42")

print("== _cdata_safe / _xml_validate ==")
assert_eq("cdata break split", _cdata_safe("a]]>b"), "a]]]]><![CDATA[>b")
assert_eq("valid xml passes", _xml_validate("<a><b>x</b></a>"), [])
assert_true("doctype refused",
            _xml_validate('<!DOCTYPE foo [<!ENTITY x "y">]><a>&x;</a>'))
assert_true("entity decl refused", _xml_validate('<!ENTITY x "y"><a/>'))

print("== _strip_controls ==")
assert_eq("nul stripped", _strip_controls("a\x00b"), "ab")
assert_eq("tab/newline kept", _strip_controls("a\tb\nc"), "a\tb\nc")
# Turned text, hidden words, what breaks an XML file, half a character: gone. Letters of any script and emoji stay.
_UNSEEN = "a\u202eb\u2066c\U000e0041d\ufffee\ud83df"
assert_eq("what a reader cannot see is stripped", _strip_controls(_UNSEEN), "abcdef")
assert_eq("in every text and key of a parsed file", content_model.without_unseen({_UNSEEN: [_UNSEEN, 1, None]}), {"abcdef": ["abcdef", 1, None]})
assert_eq("other letters stay", content_model.without_unseen("Zürich שלום 日本 👩‍💻"), "Zürich שלום 日本 👩‍💻")
_MARKS = "\u061c\u200b\u200c\u200d\u200e\u200f\u2028\u2029\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069\ufeff"
assert_eq("a text from a public record loses the marks of direction, the characters without a width and the separators of lines too, in every text and key",
          content_model.without_unseen({"a" + _MARKS: ["Zü" + "".join(c + "x" for c in _MARKS) + "rich שלום", 1, None]}, marks=True), {"a": ["Zü" + "x" * len(_MARKS) + "rich שלום", 1, None]})
assert_eq("a text of the pipeline keeps the ones a name may need", [hex(ord(c)) for c in content_model.without_unseen(_MARKS)], ["0x61c", "0x200b", "0x200c", "0x200d", "0x200e", "0x200f", "0x2028", "0x2029", "0xfeff"])
assert_eq("a record is cleaned in its prose, its quotes and its addresses", build.normalise_entry_text(
    {"title": _UNSEEN, "body": _UNSEEN, "url": _UNSEEN, "sources": [{"quote": _UNSEEN, "url": _UNSEEN}]}),
    {"title": "abcdef", "body": "abcdef", "url": "abcdef", "sources": [{"quote": "abcdef", "url": "abcdef"}]})

print("== what reaches a page as code ==")
assert_eq("a bare address becomes one link, without the mark that ends the sentence", render_inline('see https://a.example/x?a=1&b="2".'),
          'see <a href="https://a.example/x?a=1&amp;b=&quot;2" target="_blank" rel="noopener noreferrer">https://a.example/x?a=1&amp;b=&quot;2</a>&quot;.')
assert_eq("a table marks a right column with a class", re.findall(r"<t[hd](?: [^>]*)?>", render_markdown("| a | b | c |\n|:--|--:|:-:|\n| 1 | 2 | 3 | 4 |\n")),
          ["<th>", '<th class="num">', "<th>", "<td>", '<td class="num">', "<td>", "<td>"])
assert_eq("the self-check names active markup", [build.active_markup(x) for x in (
    '<p onclick="x()">', "<p class=a onclick=x()>", '<p style="top:0">', "<STYLE>", "<iframe src='/'>", '<base href="/">', '<a href="java&#115;cript:x()">',
    "<a href=' javascript:x()'>", '<iframe srcdoc="x">')],
    [["<p onclick>"], ["<p onclick>"], ["<p style>"], ["<style>"], ["<iframe>"], ["<base>"], ["<a href=java&#115;cript:x()>"],
     ["<a href= javascript:x()>"], ["<iframe>", "<iframe srcdoc>"]])
assert_eq("and passes text about it", build.active_markup(
    '<!DOCTYPE html><p title="a > b onclick=x() style=y" data-style="z">&lt;iframe onload=x()&gt; javascript: style="a"</p>'
    '<a href="/?q=javascript:x">x</a><img src="a.svg" alt="" />'), [])

print("== inline styles ==")
_INLINE_STYLE = re.compile(r"""<style\b|<[a-z][^<>]*\sstyle\s*=""", re.I)


def _refuses_inline_style(page: str) -> bool:
    policy = re.search(r'Content-Security-Policy" content="([^"]*)"', page)
    styles = re.search(r"style-src [^;]*", policy.group(1)) if policy else None
    return bool(styles) and "'unsafe-inline'" not in styles.group(0)


assert_eq("the test sees a style attribute and a style element, and no text about one",
          [bool(_INLINE_STYLE.search(x)) for x in ('<p class="a" style="top:0">', "<style>a{}</style>", "<p>a style= in a text</p>", '<p data-style="a">')], [True, True, False, False])
assert_eq("no script writes a style attribute or a style element",
          [p.name for p in sorted((ROOT / "site" / "assets" / "js").glob("*.js"))
           if re.search(r"""setAttribute\(\s*['"]style|createElement\(\s*['"]style|<[a-z][^<>]*\sstyle=|<style\b""", p.read_text(encoding="utf-8"), re.I)], [])

print("== dedash (no em dash reaches a reader) ==")
DASH = "\u2014"
assert_eq("appositive takes a comma",
          build.dedash("the assessment " + DASH + " an archive containing a shortcut file"),
          "the assessment, an archive containing a shortcut file")
assert_eq("independent clause takes a semicolon",
          build.dedash("no fix for v23 and earlier " + DASH + " vendor recommends upgrading"),
          "no fix for v23 and earlier; vendor recommends upgrading")
assert_eq("a leading conjunction stays a comma",
          build.dedash("needs 7.1.5 " + DASH + " so a fleet on 7.1.0 is still exposed"),
          "needs 7.1.5, so a fleet on 7.1.0 is still exposed")
assert_eq("a participle opens an adjunct, not a clause",
          build.dedash("shared the method with BR " + DASH + " suggesting the gap is not operator-specific"),
          "shared the method with BR, suggesting the gap is not operator-specific")
assert_eq("an aside with a bracket of its own stands between commas",
          build.dedash("placing software on the market " + DASH + " suppliers included (also Swiss ones) " + DASH + " should confirm now"),
          "placing software on the market, suppliers included (also Swiss ones), should confirm now")
assert_eq("a paired dash becomes a parenthetical",
          build.dedash("the report " + DASH + " its semi-annual review " + DASH + " landed on 2026-08-24."),
          "the report (its semi-annual review) landed on 2026-08-24.")
assert_eq("a bold term takes a colon",
          build.dedash_markdown("- **Geographic anomalies** " + DASH + " connections from unused ranges."),
          "- **Geographic anomalies**: connections from unused ranges.")
assert_eq("code spans are verbatim (the changelog heading is normative syntax)",
          build.dedash_markdown("the heading `## <Type> " + DASH + " <at>` pairs the section"),
          "the heading `## <Type> " + DASH + " <at>` pairs the section")
assert_eq("a code span spanning two lines does not swallow prose",
          build.dedash_markdown("prompt (`named " + DASH + "\nthe id`) " + DASH + " it is generated per agent"),
          "prompt (`named " + DASH + "\nthe id`); it is generated per agent")
assert_eq("fenced code is verbatim",
          build.dedash_markdown("```\na " + DASH + " b\n```"),
          "```\na " + DASH + " b\n```")
assert_eq("the changelog heading survives normalisation",
          build.dedash_markdown("## Update " + DASH + " 2026-07-05T04:40:12Z"),
          "## Update " + DASH + " 2026-07-05T04:40:12Z")
assert_true("dedash is idempotent",
            build.dedash(build.dedash("a " + DASH + " b is here")) == build.dedash("a " + DASH + " b is here"))
assert_eq("text without a dash is returned untouched",
          build.dedash("nothing to do here"), "nothing to do here")
assert_eq("two dashes with the end of a sentence between them are no pair (D-277)",
          build.dedash("**Fix.** Update to 7.2 " + DASH + " the vendor's own words.** Then reboot " + DASH + " twice."),
          "**Fix.** Update to 7.2, the vendor's own words.** Then reboot, twice.")
assert_eq("newline count is preserved",
          build.dedash_markdown("a " + DASH + " b is here\nc " + DASH + " d").count("\n"), 1)
_e = build.normalise_entry_text(
    {"title": "x " + DASH + " y is here", "url": "https://a/b" + DASH + "c",
     "sources": [{"publisher": "P " + DASH + " Q is here", "url": "https://x" + DASH}]})
assert_eq("entry prose normalised", _e["title"], "x; y is here")
assert_eq("identifiers stay verbatim", _e["url"], "https://a/b" + DASH + "c")
assert_eq("a publisher name inside a skipped container is still prose",
          _e["sources"][0]["publisher"], "P; Q is here")
assert_eq("a url inside a skipped container stays verbatim",
          _e["sources"][0]["url"], "https://x" + DASH)

print("== scan_for_secrets ==")
assert_true("github classic token detected",
            scan_for_secrets("ghp_" + "A" * 40))
assert_true("aws key id detected", scan_for_secrets("AKIA" + "A" * 16))
assert_eq("clean text clean", scan_for_secrets("nothing to see CVE-2026-1234"), [])
# One sample per pattern (built at runtime, never a literal token): every
# label must still be detected through the anchor gate, and a new pattern
# without a sample here fails the count check.
_SECRET_SAMPLES = {
    "AWS access key id": "key AKIA" + "B" * 16 + " end",
    "AWS secret access key (heuristic)": "AWS_Secret_Access_Key = " + "a" * 40,
    "GitHub fine-grained PAT": "github_pat_" + "A" * 22 + "_" + "B" * 59,
    "GitHub classic / OAuth token": "token ghs_" + "A" * 40,
    "Anthropic API key": "sk-ant-api03-" + "A" * 30,
    "OpenAI API key": "(sk-proj-" + "A" * 40 + ")",
    "Slack token": "xoxb-" + "1" * 12,
    "Stripe live key": "rk_live_" + "A" * 24,
    "Google API key": "key=AIza" + "A" * 35,
    "PEM private key block": "-----BEGIN OPENSSH PRIVATE KEY-----",
    "JWT (eyJ. style)": "eyJ" + "a" * 10 + "." + "b" * 10 + "." + "c" * 10,
}
assert_eq("one secret sample per pattern", sorted(_SECRET_SAMPLES), sorted(l for l, _p in build._SECRET_PATTERNS))
assert_eq("every pattern has a scan anchor", sorted(build._SECRET_ANCHORS), sorted(l for l, _p in build._SECRET_PATTERNS))
for _lbl, _smp in _SECRET_SAMPLES.items():
    assert_true(f"secret gate passes the {_lbl} sample",
                _lbl in [l for l, _x in scan_for_secrets("prose before " + _smp + " prose after")])
assert_eq("a word-glued anchor never gates a pattern in", scan_for_secrets("a high-risk-" + "a" * 40 + " finding"), [])


# ---------------------------------------------------------------------
# v3 fixtures
# ---------------------------------------------------------------------
TAXONOMY = parse_taxonomy(SITE / "taxonomy.yaml")
REF_TS = datetime(2026, 7, 3, 12, 0, 0, tzinfo=timezone.utc)


def mk_entry(slug, *, day="2026-07-03", ts="2026-07-03T04:21:09Z",
             kind="vulnerability", priority="notable", **kw):
    e = copy.deepcopy(content_model.ENTRY_DEFAULTS)
    e.update({
        "schema": 1,
        "kind": kind,
        "title": f"Title {slug}",
        "headline": f"Headline {slug}",
        "summary": f"Summary {slug}.",
        "discovered_at": ts,
        "event_date": day,
        "run_id": "2026-07-03T0412Z-intel",
        "priority": priority,
        "tags": ["vulnerabilities"],
        "regions": ["global"],
        "sectors": [],
        "verification": "multi-source",
        "sources": [
            {"url": f"https://example.com/advisory-{slug}", "publisher": "Example PSIRT",
             "date": day, "role": "primary"},
            {"url": f"https://example.org/news-{slug}", "publisher": "Example News",
             "date": day, "role": "corroborating"},
        ],
        "slug": slug,
        "date": day,
        "id": f"{day}/{slug}",
        "path": f"entries/{day}/{slug}.md",
        "body": f"Analysis body of {slug} with **detail** and a "
                f"[reference](https://example.com/ref-{slug}).",
    })
    e.update(kw)
    return e


def mk_run(run_id="2026-07-03T0412Z-intel", **kw):
    r = {
        "schema": 1,
        "run_id": run_id,
        "kind": "intel",
        "date": "2026-07-03",
        "started": "2026-07-03T04:12:03Z",
        "completed": "2026-07-03T04:31:40Z",
        "duration_seconds": 1177,
        "model": "Claude Fable 5",
        "model_id": "claude-fable-5",
        "prompt_version": "v3.0",
        "window_hours": 9,
        "gap_hours": 7,
        "entries_published": 3,
        "entries_updated": 1,
        "sub_agents": {"S1": {"model": "Claude Fable 5", "returned": True,
                              "items_returned": 2}},
        "verification_iterations": 1,
        "verification_residual_count": 0,
        "verification": {"iterations": [{"n": 1, "verdict": "CLEAN",
                                         "truth": 0, "editorial": 0,
                                         "advisory": 0, "findings": []}]},
        "body": "Coverage gaps: none. Attack surface: no hits this run.",
    }
    r.update(kw)
    return r


UPD_AT = "2026-07-03T08:00:00Z"
RUN2_ID = "2026-07-03T0752Z-intel"
E_CRIT = mk_entry(
    "coolify-rce", kind="vulnerability", priority="critical",
    ts="2026-07-03T04:21:09Z",
    immediate_action={"title": "Patch Coolify now",
                      "action": "Upgrade to v4.0.0-beta.469 immediately."},
    evidence=[{"quote": "actively exploited in the wild",
               "publisher": "Example PSIRT"}],
    cves=[{"id": "CVE-2026-34038", "cvss": "9.9", "epss": None, "type": "rce",
           "vector": "zero-click", "auth": "post-auth",
           "status": ["exploited", "patch-available", "cisa-kev"],
           "affected": "≤ v4.0.0-beta.420", "fixed": "v4.0.0-beta.469"}],
    actions=["Patch Coolify to ≥ v4.0.0-beta.469."],
    tags=["vulnerabilities", "rce", "actively-exploited"],
    entities=["tool:foxkit"],
    # v4.0 entry lifecycle: one living entry; the later development is a
    # changelog record + a paired body section, not a second entry.
    updated_at=UPD_AT,
    updates=[{"at": UPD_AT, "run_id": RUN2_ID, "type": "update",
              "summary": "A public PoC has now surfaced and CISA added the CVE to KEV.",
              "fields": ["cves", "body"],
              "merged_from": "2026-07-03/coolify-rce-update"}],
    body="Analysis body of coolify-rce with **detail** and a "
         "[reference](https://example.com/ref-coolify-rce).\n\n"
         "## Update — " + UPD_AT + "\n\n"
         "A public PoC has now surfaced ([Example News, 2026-07-03](https://example.org/news-coolify-rce)).",
)
E_HIGH = mk_entry(
    "fortibleed-campaign", kind="threat", priority="high",
    ts="2026-07-03T03:00:00Z",
    regions=["europe"],
    entities=["actor:testfox"],
)
E_NOTE = mk_entry(
    "quiet-botnet", kind="threat", priority="notable",
    ts="2026-07-03T02:00:00Z",
    body="TestFox infrastructure overlap noted; also tracked as FOXCAT-9.",
)
E_DEEP = mk_entry(
    "deep-dive-edge", kind="research", priority="notable",
    ts="2026-07-03T05:00:00Z",
    deep_dive=True, deep_dive_category="edge-infrastructure",
)
CORR_AT = "2026-07-03T09:30:00Z"
E_OLD = mk_entry(
    "old-item", day="2026-07-01", ts="2026-07-01T10:00:00Z",
    kind="incident", priority="notable", sectors=["public-sector"],
    # A correction dated two days after first publication — it must surface
    # in the 2026-07-03 day page's § Updates while the entry keeps its
    # 2026-07-01 kind-section placement.
    updated_at=CORR_AT,
    updates=[{"at": CORR_AT, "run_id": RUN2_ID, "type": "correction",
              "summary": "Victim count corrected from 12 to 8 hospitals per the regulator's notice.",
              "fields": ["body"]}],
    body="Analysis body of old-item with 8 hospitals affected.\n\n"
         "## Correction — " + CORR_AT + "\n\n"
         "The original stated 12 hospitals; the regulator's notice names 8 "
         "([Example PSIRT, 2026-07-03](https://example.com/advisory-old-item)).",
)
E_POLICY = mk_entry(
    "policy-item", day="2026-06-28", ts="2026-06-28T10:00:00Z",
    kind="policy", priority="high",
)
# Carries the two rail features that need a fixture of their own: a
# `references[]` link (the Builds on group) and `migrated_from` (the
# Record group's Imported from row).
E_BUILDS_ON = mk_entry(
    "builds-on-item", day="2026-06-28", ts="2026-06-28T11:00:00Z",
    kind="research", priority="notable",
    references=["2026-07-01/old-item"],
    migrated_from="briefs/2026-06-28.md",
)
ALL_ENTRIES = sorted(
    [E_CRIT, E_HIGH, E_NOTE, E_DEEP, E_OLD, E_POLICY, E_BUILDS_ON],
    key=lambda e: (e["discovered_at"], e["id"]),
)
RUN = mk_run()
RUN2 = mk_run(run_id=RUN2_ID, started="2026-07-03T07:52:00Z", completed="2026-07-03T08:40:00Z",
              entries_published=0, entries_updated=2,
              updated_entry_ids=[E_CRIT["id"], E_OLD["id"]])

# ---------------------------------------------------------------------
# content_model round-trip + validation
# ---------------------------------------------------------------------
print("== content_model round-trip ==")
fm = {
    "schema": 1, "kind": "vulnerability", "title": "T — x: y (9.9)",
    "summary": "Line one.\nLine two.",
    "tags": ["vulnerabilities", "rce"],
    "cves": [{"id": "CVE-2026-1", "status": ["exploited"]}],
    "updates": [], "deep_dive": False,
}
dumped = content_model.dump_yaml_subset(fm)
assert_eq("yaml subset round-trips", content_model.parse_yaml_subset(dumped), fm)

with tempfile.TemporaryDirectory() as td:
    troot = Path(td)
    day_dir = troot / "entries" / "2026-07-03"
    day_dir.mkdir(parents=True)
    doc_fm = {k: v for k, v in E_CRIT.items()
              if k not in ("slug", "date", "id", "path", "body")}
    (day_dir / "coolify-rce.md").write_text(
        content_model.compose_frontmatter_doc(doc_fm, E_CRIT["body"]),
        encoding="utf-8",
    )
    loaded = content_model.collect_entries(entries_dir=troot / "entries", root=troot)
    assert_eq("loader finds the fixture entry", len(loaded), 1)
    le = loaded[0]
    assert_eq("entry id path-derived", le["id"], "2026-07-03/coolify-rce")
    assert_eq("headline round-trips", le["headline"], E_CRIT["headline"])
    assert_eq("cve record round-trips", le["cves"][0]["id"], "CVE-2026-34038")
    assert_eq("immediate_action round-trips",
              le["immediate_action"]["title"], "Patch Coolify now")
    errs = content_model.validate_entry(le, TAXONOMY)
    assert_eq("fixture entry is schema-valid", errs, [])
    assert_eq("changelog record round-trips", le["updates"][0]["at"], UPD_AT)
    assert_eq("updated_at round-trips", le["updated_at"], UPD_AT)
    bad = dict(le)
    bad["priority"] = "urgent"
    assert_true("bad priority flagged",
                any("priority" in x for x in content_model.validate_entry(bad, TAXONOMY)))

print("== entry lifecycle (content_model) ==")
_main, _secs = content_model.split_update_sections(E_CRIT["body"])
assert_true("main analysis excludes the update section", "## Update" not in _main and "detail" in _main)
assert_eq("one section paired by at", [(sc["type"], sc["at"]) for sc in _secs], [("update", UPD_AT)])
assert_in("section body retained", "A public PoC has now surfaced", _secs[0]["body"])
assert_eq("heading helper matches the parser",
          content_model.update_section_heading("correction", CORR_AT), "## Correction — " + CORR_AT)
assert_eq("activity ts = updated_at when later", content_model.entry_activity_ts(E_CRIT), UPD_AT)
assert_eq("activity ts = discovered_at when never updated",
          content_model.entry_activity_ts(E_HIGH), E_HIGH["discovered_at"])
_since = datetime(2026, 7, 3, 6, 0, 0, tzinfo=timezone.utc)
assert_eq("activity window admits the updated entry",
          sorted(e["id"] for e in content_model.entries_in_window([E_CRIT, E_HIGH, E_OLD], _since, None, activity=True)),
          sorted([E_CRIT["id"], E_OLD["id"]]))
assert_eq("discovered_at window excludes it",
          [e["id"] for e in content_model.entries_in_window([E_CRIT, E_HIGH, E_OLD], _since, None)], [])
_act = entry_activity(E_CRIT)
assert_eq("entry_activity names the updating run", (_act["is_update"], _act["run_id"], _act["at"]),
          (True, RUN2_ID, UPD_AT))
assert_eq("entry_activity of a never-updated entry", entry_activity(E_HIGH)["is_update"], False)
assert_eq("update_records_in by day", [r["type"] for r in update_records_in(E_OLD, None, None, day="2026-07-03")],
          ["correction"])
assert_eq("update_records_in misses another day", update_records_in(E_OLD, None, None, day="2026-07-01"), [])
_bad_pair = dict(E_CRIT)
_bad_pair["body"] = _main  # section removed, record kept
assert_true("record without its section is invalid",
            any("pair 1:1" in x for x in content_model.validate_entry(_bad_pair, TAXONOMY)))
_bad_upd = dict(E_CRIT)
_bad_upd["updated_at"] = None
assert_true("updated_at must mirror the last record",
            any("updated_at" in x for x in content_model.validate_entry(_bad_upd, TAXONOMY)))
_legacy = dict(E_HIGH)
_legacy["update_of"] = "2026-07-01/old-item"
_chg_ok = copy.deepcopy(E_CRIT)
_chg_ok["updates"][0]["change"] = {"kind": "exploited", "line": "CISA lists the flaw as exploited."}
assert_eq("a change line on an update record validates",
          content_model.validate_entry(_chg_ok, TAXONOMY), content_model.validate_entry(E_CRIT, TAXONOMY))
for _bad_chg in ("text", {"kind": "exploited"}, {"kind": "news", "line": "x"},
                 {"kind": "fix", "line": " "}, {"kind": "fix", "line": "x", "extra": 1}):
    _cb = copy.deepcopy(E_CRIT)
    _cb["updates"][0]["change"] = _bad_chg
    assert_true(f"a malformed change block fails: {_bad_chg!r}",
                any(".change" in x for x in content_model.validate_entry(_cb, TAXONOMY)))
_chg_fm = {"updates": [dict(_chg_ok["updates"][0])]}
assert_eq("the change block survives a frontmatter round trip",
          content_model.parse_yaml_subset(content_model.dump_yaml_subset(_chg_fm)), _chg_fm)
assert_true("update_of is retired", any("retired" in x for x in content_model.validate_entry(_legacy, TAXONOMY)))
assert_eq("run record accepts updated_entry_ids",
          [e for e in content_model.validate_run_record(RUN2) if "updated_entry_ids" in e], [])
_bad_run = dict(RUN2); _bad_run["entries_updated"] = 1
assert_true("updated_entry_ids length must match entries_updated",
            any("updated_entry_ids" in e for e in content_model.validate_run_record(_bad_run)))

# ---------------------------------------------------------------------
# render_brief_sections — the canonical assembler
# ---------------------------------------------------------------------
print("== render_brief_sections ==")
day_entries = [E_NOTE, E_HIGH, E_CRIT, E_DEEP]
by_id = {e["id"]: e for e in ALL_ENTRIES}
html = render_brief_sections(day_entries, [RUN, RUN2], prefix="", entries_by_id=by_id,
                             updated_entries=[E_CRIT, E_OLD], updates_day="2026-07-03")

assert_in("TL;DR block renders", 'class="tldr"', html)
assert_in("editorial section header renders", 'class="sect"', html)
assert_in("TL;DR bullet carries strong headline", "<b>Headline coolify-rce.</b>", html)
crit_pos = html.find("Headline coolify-rce")
high_pos = html.find("Headline fortibleed-campaign")
assert_true("TL;DR: critical bullet precedes high", 0 <= crit_pos < high_pos)
_do = build.finding_row(E_CRIT, prefix="")
assert_in("a critical row is titled with its headline", ">Headline coolify-rce</a>", _do)
assert_in("and says what to do now", "<b>Do now.</b> Patch Coolify now</p>", _do)
assert_not_in("no action paragraph on the row", "Upgrade to v4.0.0-beta.469 immediately.", _do)
assert_not_in("a high row has no such line", "Do now", build.finding_row(E_HIGH, prefix=""))
assert_in("finding quotes evidence", "actively exploited in the wild", html)
assert_in("updated badge on the finding", 'class="b upd"', html)
assert_in("updated badge reads 'updated'", ">updated</span>", html)
assert_in("changelog block rendered inside the finding card",
          'class="entry-update entry-update--update"', html)
assert_in("changelog block carries the section body", "A public PoC has now surfaced", html)
assert_in("§ Updates section renders", ">Updates to prior coverage<", html)
assert_in("§ Updates counts both records dated that day", "Updates to prior coverage</span><span class=\"c\">2 items", html)
assert_in("the correction is a compact row, not a card", 'class="finding fix-row fix-row--correction"', html)
assert_not_in("no full card for the correction", 'class="entry-update entry-update--correction"', html)
assert_in("corrections follow the update cards under their own heading",
          'Corrections and improvements<span class="esec-n">1</span>', html)
assert_in("the row carries the record summary",
          "Victim count corrected from 12 to 8 hospitals", html)
assert_in("the row links the living entry's changelog section",
          'href="entries/2026-07-01/old-item/#update-', html)
assert_in("the row names the updating run", 'href="runs/' + RUN2_ID + '/"', html)
assert_in("the row filters like a card", 'data-priority=', html.split('fix-row--correction')[1][:600])
assert_true("the corrected old entry is NOT in a kind section of this day",
            'id="old-item"' not in html)
html_no_upd = render_brief_sections(day_entries, [RUN], prefix="", entries_by_id=by_id)
assert_not_in("no § Updates without records in scope", ">Updates to prior coverage<", html_no_upd)
assert_in("research section renamed", "Research, reports &amp; policy", render_brief_sections(
    [E_DEEP, mk_entry("pol", kind="policy", ts="2026-07-03T06:00:00Z")], [RUN], prefix=""))
assert_in("deep-dive section renders", ">Deep dive<", html)
assert_in("action item present", "Patch Coolify to ≥ v4.0.0-beta.469.", html)
assert_match("a task links the finding it belongs to",
             r'class="task-ref">.*?<a href="entries/2026-07-03/coolify-rce/">Headline coolify-rce</a>', html)
assert_not_in("the notes of a run stay on its own page", "Attack surface: no hits this run.", html)
assert_in("verification badge absent for multi-source", 'data-priority="critical"', html)

card = render_entry_card(E_CRIT, prefix="", entries_by_id=by_id)
assert_in("card keeps data-tags", 'data-tags="vulnerabilities rce actively-exploited"', card)
assert_in("card keeps data-regions", 'data-regions="global"', card)
assert_in("card keeps data-kind", 'data-kind="vulnerability"', card)
assert_in("card links the permalink", 'href="entries/2026-07-03/coolify-rce/"', card)
assert_in("card carries provenance row", 'class="prov"', card)
assert_in("card renders evidence citation", 'class="entry-cite"', card)
assert_in("card citation carries attribution", 'class="entry-cite__attr"', card)
assert_in("cve pill on card", "CVE-2026-34038", card)
build._ENTRY_PRODUCT_KEYS["w-1"] = ["product:acme-gateway", "actor:dup"]
assert_eq("the keys an entry stands under: entities, resolved products, CVE ids, each once",
          build.entry_match_keys({"id": "w-1", "entities": ["actor:dup", "malware:x"],
                                  "cves": [{"id": "CVE-2026-1111"}, {"id": "CVE-2026-1111"}]}),
          ["actor:dup", "malware:x", "product:acme-gateway", "CVE-2026-1111"])
build._ENTRY_PRODUCT_KEYS.clear()
assert_in("card carries data-updated", 'data-updated="' + UPD_AT + '"', card)
assert_in("card renders the changelog block header time", "2026-07-03 08:00 UTC", card)
assert_in("card changelog block links the run", 'href="runs/' + RUN2_ID + '/"', card)
assert_in("card changelog block lists changed fields", '<span class="echip echip--muted">cves</span>', card)
assert_true("card main analysis precedes the changelog block",
            card.find("Analysis body of coolify-rce") < card.find("entry-update--update"))

print("== reader view: update state ==")
reader_view.set_run_versions([mk_run(run_id="old", prompt_version="v4.158"), mk_run(run_id="new", prompt_version="v4.159"),
                              RUN, RUN2])


def _rec(at="2026-07-03T08:00:00Z", *, rid="old", typ="update", summary="First fact. Second fact.", **kw):
    return {"at": at, "run_id": rid, "type": typ, "summary": summary, "fields": ["body"], **kw}


_c = reader_view.change_of(_rec(rid="new", change={"kind": "fix", "line": "Version 9.2 fixes both flaws."}))
assert_eq("a change block returns the entry with its own words",
          (_c["kind"], _c["label"], _c["line"], _c["returns"], _c["derived"]),
          ("fix", "Fix changed", "Version 9.2 fixes both flaws.", True, False))
assert_eq("a record from v4.159 without a change block is quiet, whatever fields it moved",
          reader_view.change_of(_rec(rid="new", fields=["actions", "priority"]))["returns"], False)
_c = reader_view.change_of(_rec(fields=["actions[0]", "body"]))
assert_eq("an older record that moved the tasks returns the entry, its line is the first sentence",
          (_c["kind"], _c["label"], _c["line"], _c["returns"], _c["derived"]),
          ("action", "Update", "First fact.", True, True))
assert_eq("an older record that moved the priority says so before the tasks",
          reader_view.change_of(_rec(fields=["actions", "priority"]))["kind"], "priority")
_c = reader_view.change_of(_rec(fields=["cves"], summary="CISA added the flaw to KEV."))
assert_eq("reported exploitation returns the entry without claiming a kind",
          (_c["kind"], _c["label"], _c["returns"]), (None, "Update", True))
assert_eq("an older record that only added text is quiet",
          (reader_view.change_of(_rec())["returns"], reader_view.change_of(_rec())["label"]), (False, "Detail"))
assert_eq("a correction without a change line never returns an entry, even one that moved the tasks",
          (reader_view.change_of(_rec(typ="correction", fields=["actions"]))["returns"],
           reader_view.change_of(_rec(typ="correction"))["label"]), (False, "Correction"))
# A derived line: at most 25 words, cut at the end of a clause.
for _name, _in, _out in (
    ("a short sentence stays whole", "CISA added the flaw to KEV on 2026-12-16.", "CISA added the flaw to KEV on 2026-12-16."),
    ("what follows from the change goes first",
     "CISA added FortiWeb CVE-2026-142383 to its Known Exploited Vulnerabilities catalogue on 2026-12-16, so the earlier "
     "statements that the flaw was not in KEV and that exploitation was unconfirmed no longer hold.",
     "CISA added FortiWeb CVE-2026-142383 to its Known Exploited Vulnerabilities catalogue on 2026-12-16…"),
    ("the news of a revision stands, not that there was one",
     "Mitel revised MISA-2026-0015 to revision 3.0 on 2026-12-17: the advisory now lists 15 CVEs, confirms active exploitation "
     "of eight of them and releases fixes (MiCollab 10.3 HF1 and MiVB SVI 2).",
     "Mitel: the advisory now lists 15 CVEs, confirms active exploitation of eight of them and releases fixes (MiCollab 10.3 HF1 and MiVB SVI 2)."),
    ("nor after the first half of a name with a number",
     "heise reports that no iOS 26 build for iPhone carries the MobileBackup fix and that every device able to run iOS 26 can run iOS 27, "
     "so an upgrade is open to all.", "heise reports that no iOS 26 build for iPhone carries the MobileBackup fix…"),
    ("a version range stays whole and an outdated statement is not half quoted",
     "The vendor's page now marks every release up to and including 7.17.3 and later ones as affected by the flaw in question, so the earlier "
     "statements that no fix exists no longer hold.",
     "The vendor's page now marks every release up to and including 7.17.3 and later ones as affected by the flaw in question…"),
    ("a side clause does not stand for the main verb",
     "Attacks on CVE-2026-139968, through which an unauthenticated attacker may execute Perl code, were reported on 24 December, so "
     "attacks are now reported on three of the Movable Type flaws.",
     "Attacks on CVE-2026-139968, through which an unauthenticated attacker may execute Perl code, were reported on 24 December…"),
    ("a list is not cut before its last item",
     "Ubuntu now lists fixed kernels for the 20.04 HWE 5.15 line (with Ubuntu Pro), linux-gke and linux-azure-fde on 22.04 and the "
     "generic 16.04 kernel (with Ubuntu Pro and Legacy Support), so those NFS servers can be patched.",
     "Ubuntu now lists fixed kernels for the 20.04 HWE 5.15 line (with Ubuntu Pro)…"),
    ("a comma in brackets makes no list",
     "Debian fixed bookworm's default kernel in 6.1.192-3 (DLA-4942-1, 2026-11-27) and Red Hat released fixed kernels for RHEL 9.6 "
     "Extended Update Support, RHEL 8 and several older extended streams.",
     "Debian fixed bookworm's default kernel in 6.1.192-3 (DLA-4942-1, 2026-11-27) and Red Hat released fixed kernels for RHEL 9.6 Extended Update Support…"),
    ("a workaround keeps its condition",
     "SonicWall revised advisory SNWLID-2026-0014 on 2026-11-09 to add an interim workaround for SAML deployments that cannot upgrade: "
     "disable or delete every active LDAP, RADIUS and TACACS+ authentication server.",
     "SonicWall revised advisory SNWLID-2026-0014 on 2026-11-09 to add an interim workaround for SAML deployments that cannot upgrade…"),
    ("a list is not cut inside a name or a bracket",
     "Schneider Electric's advisory SEVD-2026-341-01, at version 4.0.0 of 2026-12-18, lists Easy Modicon M310, HMISCU, BESS, "
     "EMO-M and HMI tools with a Codesys driver as affected (the earlier one named none of them) and asks owners to update.",
     "Schneider Electric's advisory SEVD-2026-341-01, at version 4.0.0 of 2026-12-18, lists Easy Modicon M310, HMISCU, BESS…"),
):
    assert_eq(_name, reader_view.change_of(_rec(fields=["actions"], summary=_in))["line"], _out)
_real = [reader_view.change_of(r) for p in sorted((ROOT / "entries").glob("2026-1[12]-*/*.md"))
         for r in (content_model.load_entry(p).get("updates") or []) if not r.get("internal")]
assert_eq("no derived line of the store is over 25 words, ends in a bracket or on a joining word",
          [c["line"] for c in _real if c["derived"] and (
              len(c["line"].split()) > 25 or c["line"].count("(") != c["line"].count(")")
              or re.search(r"\b(and|or|of|the|a|an|to|in|on|with|for|from|by|that|its)…$", c["line"]))], [])
assert_eq("a long line is cut at a clause and says so",
          reader_view.clip("one two three four five six seven, eight nine ten eleven", 9), "one two three four five six seven…")

_since, _until = datetime(2026, 7, 2, 12, tzinfo=timezone.utc), datetime(2026, 7, 3, 12, tzinfo=timezone.utc)


def _state(e):
    st = reader_view.feed_state(e, _since, _until)
    return st and st[0]


F_NEW = mk_entry("f-new")
F_NEWUP = mk_entry("f-newup", updates=[_rec(fields=["actions"], summary="The vendor withdrew the patch.")])
F_CHG = mk_entry("f-chg", day="2026-06-20", ts="2026-06-20T04:00:00Z",
                 updates=[_rec("2026-07-03T07:00:00Z", fields=["actions"], summary="A fix is out. Install it."),
                          _rec("2026-07-03T09:00:00Z", summary="A researcher added detail.")])
F_QUIET = mk_entry("f-quiet", day="2026-06-20", ts="2026-06-20T04:00:00Z",
                   updates=[_rec(summary="A researcher added detail.")])
F_CORR = mk_entry("f-corr", day="2026-06-20", ts="2026-06-20T04:00:00Z", updates=[_rec(typ="correction")])
F_INT = mk_entry("f-int", day="2026-06-20", ts="2026-06-20T04:00:00Z",
                 updates=[_rec(internal=True, fields=["actions"])])
F_OLD = mk_entry("f-old", day="2026-06-20", ts="2026-06-20T04:00:00Z",
                 updates=[_rec("2026-06-22T04:00:00Z", fields=["actions"])])
assert_eq("feed states: new, new with a change, changed, quiet, and three that stay out",
          [_state(e) for e in (F_NEW, F_NEWUP, F_CHG, F_QUIET, F_CORR, F_INT, F_OLD)],
          ["new", "new", "changed", "quiet", None, None, None])
# Review R5, S5: a correction that moved the tasks or the priority waits in the closed list, never as a row.
F_CORR_T = mk_entry("f-corr-t", day="2026-06-20", ts="2026-06-20T04:00:00Z",
                    updates=[_rec("2026-07-01T08:00:00Z", fields=["actions"], summary="A fix is out."),
                             _rec(typ="correction", fields=["actions"], summary="The fix is no safe endpoint.")])
assert_eq("a correction that moved the tasks is a smaller update", _state(F_CORR_T), "quiet")
assert_eq("one that moved the priority too", _state(dict(F_CORR_T, updates=[_rec(typ="correction", fields=["priority"])])), "quiet")
assert_eq("the payload carries it", [u["returns"] for u in build.feed_payload(F_CORR_T, prefix="../")["updates"]], [True, False])
assert_eq("and no other correction", build.feed_payload(F_CORR, prefix="../")["updates"], [])
# Contract C3 (v4.163): a correction with a change line returns its entry. `updated_at` stays, the record is enough.
_CLINE = {"kind": "action", "line": "The workaround does not stop the attack. Install 9.2 instead."}
F_BACK = mk_entry("f-back", day="2026-05-01", ts="2026-05-01T04:00:00Z", priority="critical", updated_at=None,
                  actions=["Install 9.2."], updates=[_rec(rid="new", typ="correction", fields=["actions"], change=_CLINE,
                                                          summary="The workaround was wrong. It does not stop the attack.")],
                  body="Main.\n\n## Correction — 2026-07-03T08:00:00Z\n\nThe workaround was wrong.\n")
_back = reader_view.change_of(F_BACK["updates"][0])
assert_eq("C3: a correction with a change line returns the entry and says that it is one",
          (_back["returns"], _back["label"], _back["kind"], _back["line"], _back["derived"]),
          (True, "Tasks corrected", "action", _CLINE["line"], False))
assert_eq("C3: every kind has a word of its own for a correction",
          (set(reader_view.CORRECTED_LABEL), [w for w in reader_view.CORRECTED_LABEL.values() if "corrected" not in w]),
          (set(content_model.CHANGE_KINDS), []))
assert_eq("C3: the entry is back at the time of the record", (_state(F_BACK), reader_view.feed_at(F_BACK)),
          ("changed", "2026-07-03T08:00:00Z"))
assert_eq("C3: its activity is that time too, so every window of the site holds it",
          (content_model.entry_activity_ts(F_BACK), build.entry_activity(F_BACK)["is_update"],
           len(content_model.entries_in_window([F_BACK], _since, _until, activity=True))), ("2026-07-03T08:00:00Z", True, 1))
for _name, _over in (("internal", {"internal": True}), ("of the wrong type", {"type": "improvement"}), ("without a line", {"change": None})):
    _e = dict(F_BACK, updates=[dict(F_BACK["updates"][0], **_over)])
    assert_eq(f"C3: a record {_name} moves nothing", (_state(_e) in (None, "quiet"), content_model.entry_activity_ts(_e)),
              (True, "2026-05-01T04:00:00Z"))
assert_eq("C3: the model takes the record and wants no updated_at for it",
          [p for p in content_model.validate_entry(dict(F_BACK, updates=[dict(F_BACK["updates"][0], run_id=RUN2_ID)]), TAXONOMY) if "updates" in p or "updated_at" in p], [])
assert_in("C3: the feed row says so", '<b>Tasks corrected.</b> The workaround does not stop', build.finding_row(F_BACK, prefix="", rec=F_BACK["updates"][0], change=_back))
_pl = build.feed_payload(F_BACK, prefix="../")["updates"]
assert_eq("C3: brief.js gets the same row", [(u["returns"], "<b>Tasks corrected.</b> The workaround" in u["html"], 'class="row"' in u["html"]) for u in _pl],
          [(True, True, True)])
_bk = build.build_briefbook([F_BACK], [], ref_ts=_until, prefix="../", site_url="https://x.test/")["entries"]
assert_eq("C3: briefbook.json holds it at that time, updated_at still null",
          [(e["activity_at"], e["activity_is_update"], e["updated_at"], e["updates"][0]["change"]) for e in _bk],
          [("2026-07-03T08:00:00Z", True, None, {**_CLINE, "derived": False, "type": "correction"})])
_al = build.build_alerts([F_BACK], ref_ts=_until, site_url="https://x.test/")["alerts"][0]
assert_eq("C3: alerts.json names it as the latest change and as a correction",
          (_al["last_changed_at"], _al["latest_change"]["type"], _al["latest_change"]["line"]),
          ("2026-07-03T08:00:00Z", "correction", _CLINE["line"]))
_ch = build.build_changes([F_BACK], ref_ts=_until, site_url="https://x.test/")["items"][0]
assert_eq("C3: changes.json too", (_ch["type"], _ch["returns"], _ch["kind"], _ch["line"]), ("correction", True, "action", _CLINE["line"]))
_rss = build._update_feed_item(F_BACK, F_BACK["updates"][0], site_url="https://x.test/")
assert_in("C3: the feed item is titled as a correction", "<title>Correction: ", _rss)
# Contract 2.3 (v4.165): `withdrawn`, a fix that was withdrawn or reissued. It has its own words and the color of exploitation.
_WLINE = {"kind": "withdrawn", "line": "Cisco reissued 15.5.5-014. Whoever installed it before must check the build."}
F_WITHDRAWN = mk_entry("f-withdrawn", day="2026-05-01", ts="2026-05-01T04:00:00Z", priority="critical", updated_at="2026-07-03T08:00:00Z",
                       updates=[_rec(rid="new", fields=["cves"], change=_WLINE)])
_wd = reader_view.change_of(F_WITHDRAWN["updates"][0])
assert_eq("withdrawn: the record returns the entry and says what moved",
          (_wd["returns"], _wd["kind"], _wd["label"], _wd["line"], _wd["derived"]), (True, "withdrawn", "Fix withdrawn", _WLINE["line"], False))
assert_eq("withdrawn: every kind has a word of its own for an update", set(reader_view.CHANGE_LABEL), set(content_model.CHANGE_KINDS))
assert_eq("withdrawn: a correction of one says that it is a correction",
          reader_view.change_of(_rec(rid="new", typ="correction", fields=["actions"], change=_WLINE))["label"], "Withdrawn fix corrected")
_row = '<b>Fix withdrawn.</b> Cisco reissued 15.5.5-014.'
assert_in("withdrawn: the feed row and brief.js get the same words", _row, build.feed_payload(F_WITHDRAWN, prefix="../")["updates"][0]["html"])
assert_in("withdrawn: the finding page leads with it and its history names it", '<b>Fix withdrawn.</b>',
          build.render_history(F_WITHDRAWN, prefix="../", base_url="https://x.test/"))
_ch = build.build_changes([F_WITHDRAWN], ref_ts=_until, site_url="https://x.test/")
assert_eq("withdrawn: changes.json names the kind", (_ch["items"][0]["returns"], _ch["items"][0]["kind"]), (True, "withdrawn"))
assert_in("withdrawn: changes.json explains every kind it can carry", " | ".join(content_model.CHANGE_KINDS), " ".join(_ch["_comment"].split()))
# From v4.159 on only the change line returns an entry, at any version since and whatever the record moved or says.
reader_view.set_run_versions([mk_run(run_id="old", prompt_version="v4.158"), mk_run(run_id="new", prompt_version="v4.159"),
                              mk_run(run_id="now", prompt_version="v4.165"), RUN, RUN2])
assert_eq("no return is derived for a record of v4.159 or later without a line",
          [reader_view.change_of(_rec(rid=r, fields=f, summary="CISA added the flaw to KEV. A fix is now available."))["returns"]
           for r in ("new", "now") for f in (["priority"], ["actions"], ["immediate_action"], ["cves"])], [False] * 8)
assert_eq("such a record is a smaller update in the feed", _state(dict(F_WITHDRAWN, updates=[_rec(rid="now", fields=["cves", "priority"])])), "quiet")
assert_eq("a record from before v4.159 keeps the state it had", reader_view.change_of(_rec(fields=["priority"]))["returns"], True)
assert_in("C3: and opens with the change line", "<strong>Tasks corrected:</strong> The workaround does not stop", _rss)
assert_eq("C3: an update leaves the field as it was", build._change_field(_rec(rid="new", change=_CLINE)), {**_CLINE, "derived": False})
_hist3 = cve_history._entry_events("CVE-2026-1", F_BACK, "2026-05-01", "https://x.test/")[-1]
assert_eq("C3: the triage history of a CVE says what was corrected", (_hist3["what"], _hist3["why"]), ("corrected", "Tasks corrected"))

# Review R5, S3 and S6: the reasons an older record returns its entry, read from `cves` and the summary.
for _name, _sum, _want in (
    ("a released fix", "Debian 12's fixed kernel 6.1.195-1 is now released (Debian 13's fix was already out).", (True, "fix")),
    ("fixed builds", "HPE Networking's bulletin reached Revision 2 on 2026-12-15 with fixed builds for ClearPass and AirWave.", (True, "fix")),
    ("new dates for fixed releases", "Cisco's advisory version 1.16 re-dates the NX-OS fixed releases for Nexus 3000 switches.", (False, None)),
    ("a fix that is only planned", "Cisco lists the switches as affected, with no fixed release and a patch planned.", (False, None)),
    ("a public proof of concept", "CSIRT Italia reported on 2026-12-23 that a public proof of concept for CVE-2026-125632 is available.", (True, None)),
    ("no exploitation (CODESYS)", "Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories for CVE-2026-127148 "
     "(2026-12-01 and 2026-12-04), one of them claiming network-only code execution against Linux and Windows runtimes, and still "
     "no in-the-wild exploitation or CISA KEV listing.", (False, None)),
    ("exploitation not observed", "The vendor says exploitation has not been observed.", (False, None)),
    ("a KEV listing beside a negation", "CISA added CVE-2026-1 to KEV on evidence of active exploitation it does not describe.", (True, None)),
):
    _c = reader_view.change_of(_rec(fields=["cves"], summary=_sum))
    assert_eq(f"derived from the text: {_name}", (_c["returns"], _c["kind"]), _want)
assert_eq("a fix in the text without a moved CVE record stays detail",
          reader_view.change_of(_rec(fields=["body"], summary="A fixed kernel is now released."))["returns"], False)
assert_eq("the line says why the entry returned, not what the summary opens with",
          reader_view.change_of(_rec(fields=["cves"], summary=(
              "Palo Alto Networks clarified on 2026-12-10 that SSL decryption is needed for its Threat IDs only for SAML traffic to a "
              "management interface, and CISA added CVE-2026-0342 to its Known Exploited Vulnerabilities catalogue on 2026-12-10.")))["line"],
          "CISA added CVE-2026-0342 to its Known Exploited Vulnerabilities catalogue on 2026-12-10.")
assert_eq("a clause without its own verb does not stand alone",
          reader_view.change_of(_rec(fields=["cves"], summary=(
              "CISA added the 2024 command injection CVE-2026-0001 in the controllers of the same vendor and in two of its older "
              "product lines on 2026-11-24, and the 2025 authentication bypass CVE-2026-0002 to its Known Exploited Vulnerabilities "
              "catalogue on 2026-11-25.")))["line"],
          "CISA… the 2025 authentication bypass CVE-2026-0002 to its Known Exploited Vulnerabilities catalogue on 2026-11-25.")
assert_eq("a reason inside a long list follows the subject",
          reader_view.change_of(_rec(fields=["cves"], summary=(
              "HPE Networking's bulletin HPESBNW05193 lists Central On-Premises, New Central On-Premises, NetEdit, Analytics and Location "
              "Engine, AirWave, ClearPass 6.14.x and SD-WAN Orchestrator 9.7.x as affected, with fixes for AirWave and Orchestrator, a "
              "ClearPass fix expected on 2026-12-01, a hypervisor-level workaround and a flag check.")))["line"],
          "HPE Networking's bulletin HPESBNW05193… with fixes for AirWave and Orchestrator, a ClearPass fix expected on 2026-12-01, a hypervisor-level workaround and a flag check.")
assert_eq("also when a later sentence says it",
          reader_view.change_of(_rec(fields=["cves"], summary="The advisory has a new layout. Attackers exploited the flaw in May."))["line"],
          "Attackers exploited the flaw in May.")
assert_eq("a later quiet update does not hide the one that returned the entry",
          reader_view.feed_state(F_CHG, _since, _until)[1]["at"], "2026-07-03T07:00:00Z")
assert_eq("a new entry carries the change that followed it",
          reader_view.feed_state(F_NEWUP, _since, _until)[2]["line"], "The vendor withdrew the patch.")
assert_eq("feed_at ignores a quiet update", reader_view.feed_at(F_CHG), "2026-07-03T07:00:00Z")

print("== reader view: the analysis in parts ==")
_LAB = ("The story ([Example PSIRT, 2026-07-03](https://example.com/advisory-lab)). More of it.\n\n"
        "**Exposure:** hosts with X on. **Triage:** a login from Y is benign.\n\n"
        "**Detection:** Watch the logs.\n\n- one\n- two\n\n"
        "**Defender takeaway:** Patch today.\n\n## Depth\n\nThe long part.\n\n"
        "## Update — 2026-07-03T08:00:00Z\n\nDelta.")
E_LAB = mk_entry("lab", body=_LAB, updated_at=UPD_AT, updates=[_rec()], deep_dive=True)
_p = reader_view.split_analysis(E_LAB)
assert_eq("two labels in one paragraph are two lines", (_p["exposure"], _p["triage"]),
          ("Hosts with X on.", "A login from Y is benign."))
assert_eq("a list under a label belongs to it", _p["detection"], "Watch the logs.\n\n- one\n- two")
assert_eq("depth is its own part, changelog sections stay out", _p["depth"], "The long part.")
_p_plain = reader_view.split_analysis(dict(E_LAB, deep_dive=False))
assert_eq("only a deep dive has a Depth part, as the gate counts it: elsewhere the heading is a heading of the story",
          (_p_plain["depth"], _p_plain["narrative"].endswith("## Depth\n\nThe long part."), reader_view.wb.split_depth(dict(E_LAB, deep_dive=False), _LAB)[1]), ("", True, ""))
assert_true("the narrative keeps the story only", _p["narrative"].startswith("The story") and "Patch" not in _p["narrative"])
_p = reader_view.split_analysis(E_HIGH)
assert_eq("an entry without labels is all narrative", [_p[k] for k in ("exposure", "detection", "triage", "takeaway", "depth")], [""] * 5)
assert_in("a label that says more than its name keeps its words",
          "**Detection for cloud tenants:** Look.", reader_view.split_analysis(
              mk_entry("x", body="**Detection for cloud tenants:** Look."))["detection"])
assert_eq("a semicolon list becomes bullets, its lead stays",
          reader_view.as_bullets("Check three things: a in logs; b on disk; and c in memory. Then stop."),
          "Check three things:\n\n- a in logs\n- b on disk\n- c in memory.\n\nThen stop.")
assert_eq("one semicolon is prose", reader_view.as_bullets("One thing; another."), "One thing; another.")
_long = " ".join(f"Sentence number {i} has six words." for i in range(20))
_h, _r = reader_view.cut(_long, 40)
assert_true("a cut falls between sentences and loses nothing",
            _h.endswith("words.") and _r.startswith("Sentence") and (_h + " " + _r).split() == _long.split())
assert_eq("a text just over its bound stays whole", reader_view.cut(_long, 110)[1], "")
assert_eq("fix state over all CVEs: ok, some, none, unknown",
          [reader_view.fix_state({"cves": [{"status": s} for s in st]})[0] for st in
           ([["patch-available"]], [["patch-available"], ["no-patch"]], [["no-patch"]], [["exploited"]])],
          ["fix available", "fix for some", "no fix yet", ""])
assert_eq("an exploited CVE without a known fix is never green",
          [reader_view.fix_state({"cves": [{"status": s} for s in st]}) for st in
           ([["patch-available"], ["exploited"]], [["patch-available"], ["cisa-kev", "poc-public"]], [["patch-available"], ["poc-public"]])],
          [("fix for some", "bad"), ("fix for some", "bad"), ("fix available", "ok")])


def _fix_fact(*cves, **kw):
    e = mk_entry("fix-fact", cves=[{"id": f"CVE-2026-{i:05}", "status": s, "fixed": f} for i, (s, f) in enumerate(cves, 1)], **kw)
    return next(((v, c) for k, v, c in build.entry_facts(e, prefix="", registry={}) if k == "Fix"), None)


# Reviews R5 and R6, S1: one version stands in the strip only when it fixes every CVE of the entry
# and no task names a version. Else the state stands alone and links to the details.
_PA, _EX = ["patch-available"], ["exploited", "patch-available"]
_DIFF = ("Available", "ok")
assert_eq("Movable Type: the exploited CVE's older fix is not named",
          _fix_fact((_EX, "9.3.2, 9.0.12, 8.8.8"), (_EX, "9.3.3, 9.0.13, 8.8.9"), (_PA, "9.3.3, 9.0.13, 8.8.9")), _DIFF)
assert_eq("Drupal: nor the first of two installer fixes",
          _fix_fact((_EX, "11.4.13, 11.3.22"), (_PA, "11.4.13, 11.3.22"), (_EX, "11.4.14, 11.3.23")), _DIFF)
assert_eq("Danfoss: nor one of two firmware lines",
          _fix_fact((_EX, "Firmware build 4.2"), (_PA, "Firmware R4.3.1"), (_PA, "Firmware R4.3.1")), _DIFF)
assert_eq("a CVE whose fixed version is not on file differs too", _fix_fact((_EX, "1.2"), (_PA, None)), _DIFF)
assert_eq("one version for all CVEs is named", _fix_fact((_EX, "1.2"), (_PA, "1.2 ")),
          ("Available in 1.2", "ok"))
assert_eq("an exploited CVE without a fix", _fix_fact((_PA, "1.2"), (["exploited"], None)),
          ('<a href="#cves">For 1 of 2</a>', "warn"))
assert_eq("no fix is red", _fix_fact((["exploited", "no-patch"], None)), ("None yet", "crit"))
_SMA = "Hotfix 12.4.3-03526 / 12.5.0-02952"
assert_eq("SonicWall SMA1000: a fix the task calls affected is not named",
          _fix_fact((_EX, _SMA), (_EX, _SMA), actions=[
              "Bring every SMA1000 6210/7210/8200v appliance to 12.4.3-03670 or 12.5.0-03082 or higher now: the earlier hotfixes "
              "12.4.3-03526 and 12.5.0-02952 are themselves affected by CVE-2026-102255."]), _DIFF)
assert_eq("MONAI Label: nor a fix the task goes past, with one CVE",
          _fix_fact((_EX, "0.8.6"), actions=["Upgrade every MONAI Label server to 0.8.10, because 0.8.7 to 0.8.9 fix further critical flaws."]), _DIFF)
assert_eq("a version in the immediate action counts, in its title too",
          [_fix_fact((_EX, "1.2"), actions=["Upgrade now."], immediate_action=ia) for ia in
           ({"title": "Upgrade to 1.3", "action": "Attacks run."}, {"title": "Upgrade now", "action": "Only 1.3 closes it."})], [_DIFF] * 2)
assert_eq("tasks that name no version leave it",
          _fix_fact((_EX, "1.2"), actions=["Upgrade every SMA1000 server within 24 hours, because CVE-2026-00001 is exploited since 2026-12-20."],
                    immediate_action={"title": "Upgrade now", "action": "Attacks run."}), ("Available in 1.2", "ok"))
assert_eq("words without a number are no version", _fix_fact((_EX, "not stated in advisory")), _DIFF)
assert_eq("what names a version",
          [t for t in ("Install 8.0.4", "Install R4.3.1", "Install V13.0.1.R", "Install KB5061234", "Move to version 12", "Install HF1",
                       "Install CU15", "Install SP 2", "Update Chrome to 140", "Install Update 5", "Install build 2562", "Move to Exchange 2019",
                       "Push the 2026-09-05 Pixel security patch level", "Apply the May SharePoint update", "Install the updates of 2026-05-21",
                       "Apply the July 2026 Critical Patch Update")
           if not reader_view.names_version(t)], [])
assert_eq("what does not",
          [t for t in ("Read advisory SNWLID-2026-0017 for CVE-2026-102255", "Look at logs since 2026-12-20", "Rotate keys within 24 hours",
                       "Block TCP port 8443", "Search for event ID 4688", "Since 24 December", "Patch every server that was reachable on 2026-12-20", "You may update later", "See [the note](https://example.org/v1.2/a)",
                       "Patch all 3 servers", "") if reader_view.names_version(t)], [])
assert_eq("S4: an entry without a CVE id shows the state its row shows",
          [next((v for k, v, _c in build.entry_facts(mk_entry("nc", tags=t), prefix="", registry={}) if k == "Fix"), "")
           for t in (["no-patch"], ["patch-available"], [])], ["None yet", "Available", ""])
assert_eq("attacker needs in words", reader_view.attacker_needs({"auth": "pre-auth", "vector": "zero-click"}),
          "No login, no user action")
_cn = reader_view.cite_numbers(render_inline("Fact ([Example News, 2026-07-03](https://example.org/news-lab))."), E_LAB)
assert_in("a citation is its source's number", ">2</a>", _cn)
assert_in("the number names its source to a screen reader", 'aria-label="Source 2: Example News, 2026-07-03"', _cn)
assert_not_in("no space is left before the number", "Fact <span", _cn)
_cn = render_inline("Fact ([Elsewhere](https://other.example/x)).")
assert_eq("a link outside the source list stays a link", reader_view.cite_numbers(_cn, E_LAB), _cn)

print("== live brief: the feed ==")
_rows, _quiet = build.feed_window([F_OLD, F_QUIET, F_CHG, F_NEW, F_NEWUP, F_CORR, E_CRIT, E_HIGH], _since, _until)
assert_eq("order: priority, new before changed, latest first",
          [(x[0]["slug"], x[1]) for x in _rows],
          [("coolify-rce", "new"), ("fortibleed-campaign", "new"), ("f-new", "new"), ("f-newup", "new"), ("f-chg", "changed")])
_t = lambda s, at, reg: mk_entry(s, day="2026-06-20", ts="2026-06-20T04:00:00Z", regions=reg,  # noqa: E731
                                 updates=[_rec(at, fields=["actions"])])
assert_eq("S7: changed rows run by time only, new ones by home region first",
          [x[0]["slug"] for x in build.feed_window(
              [_t("home-old", "2026-07-03T01:00:00Z", ["switzerland"]), _t("away-new", "2026-07-03T05:00:00Z", ["global"]),
               mk_entry("n-away", ts="2026-07-03T06:00:00Z", regions=["global"]), mk_entry("n-home", ts="2026-07-03T02:00:00Z", regions=["switzerland"])],
              _since, _until)[0]], ["n-home", "n-away", "away-new", "home-old"])
assert_eq("smaller updates stand apart", [x[0]["slug"] for x in _quiet], ["f-quiet"])
_feed = "".join(build.quiet_row(e, r, c, prefix="") if st == "quiet" else build.finding_row(e, prefix="", rec=r, change=c) for e, st, r, c in _rows + _quiet)
assert_match("a changed row names the finding first, then the change, then the facts",
             r'>Headline f-chg</a></h3><p class="row-s"><b>Update\.</b> A fix is out\.</p><p class="facts"', _feed)
assert_match("a changed row carries the moment of the change", r'Headline f-chg</a>.*?<time datetime="2026-07-03T07:00:00Z">', _feed)
assert_match("a new row with a change shows it", r'Headline f-newup</a></h3><p class="row-s"><b>', _feed)
assert_match("a smaller update links its record", r'f-quiet/#update-2026-07-03T08:00:00Z">Headline f-quiet</a>', _feed)
assert_not_in("a routine row has no summary", "row-s", build.finding_row(mk_entry("r", priority="routine"), prefix=""))
_two = mk_entry("mix", title="CVE-2026-00002, Example Manager", tags=["vulnerabilities"], cves=[
    {"id": "CVE-2026-00001", "status": ["exploited", "cisa-kev"]}, {"id": "CVE-2026-00002", "status": ["patch-available"]}])
assert_in("a row says how many of its CVEs are exploited", "1 of 2 exploited", build.finding_row(_two, prefix=""))
_ff = {k: v for k, v, _c in build.entry_facts(_two, prefix="", registry={})}
assert_eq("the facts count the exploited CVEs and link the table that names them", _ff["Exploited"], '<a href="#cves">1 of 2</a>, CISA KEV')
assert_match("the table has the exploited CVE first and says of each what its sources say",
             r"CVE-2026-00001</a></td><td[^>]*>Exploited<div class=\"sub\">CISA KEV</div></td>.*CVE-2026-00002</a></td><td[^>]*></td><td[^>]*>Available", build.render_cve_table(_two, prefix=""))
_ffx = lambda *st: {k: v for k, v, _c in build.entry_facts(mk_entry("x", cves=[  # noqa: E731
    {"id": f"CVE-2026-0000{i}", "status": s} for i, s in enumerate(st)]), prefix="", registry={})}["Exploited"]
_nofix = build.render_cve_table(mk_entry("nf", cves=[{"id": "CVE-2026-1", "status": ["exploited"], "fixed": "no official patch"}, {"id": "CVE-2026-2", "status": ["patch-available"], "fixed": "2.1"}]), prefix="")
assert_true("a CVE whose record says that there is no patch is never called fixed", "Available" not in _nofix and "Fixed in no" not in _nofix and "Fix: no official patch" in _nofix and 'class="t ok">Fixed in 2.1' in _nofix)
assert_eq("one state for all CVEs is one word", [_ffx(["cisa-kev"]), _ffx(["exploited"], ["exploited"]), _ffx(["poc-public"]),
                                                 _ffx(["cisa-kev"], ["exploited"])],
          ["Yes, CISA KEV", "Yes", "None reported", "Yes, CISA KEV for 1 of 2"])
assert_eq("a region, a sector and a theme read as a person writes them (D-208)", [build._facet_name(x) for x in (
    "dach", "uk", "russia-cis", "middle-east", "europe", "public-sector", "eu-nexus", "us-nexus", "russia-nexus", "north-korea-nexus", "rce")],
    ["DACH", "UK", "Russia and CIS", "Middle East", "Europe", "Public sector", "EU nexus", "US nexus", "Russia nexus", "North Korea nexus", build._facet_name("rce")])
assert_eq("no name of the vocabulary shows a slug or a half capital", [n for f in ("regions", "sectors", "themes") for v in TAXONOMY.get(f) or []
          if re.search(r"-|\b(?:Cis|Us|Uk|Eu|Ai|Ics) ", (n := build._facet_name(v)) + " ") and "-" not in n[1:2]], [])
assert_in("a finding's anchor on a day page stays", ' id="2026-07-03-f-new"', build.finding_row(F_NEW, prefix="", filterable=True))
_pl = build.feed_payload(F_CHG, prefix="../", since="2026-07-03T08:00:00Z")
assert_eq("the payload starts at its window", [(u["at"], u["returns"]) for u in _pl["updates"]], [("2026-07-03T09:00:00Z", False)])
_pl = build.feed_payload(F_CHG, prefix="../")
assert_true("client and server show the same row: the payload is the server's own markup",
            build.finding_row(F_CHG, prefix="../", rec=F_CHG["updates"][0],
                              change=reader_view.change_of(F_CHG["updates"][0])) == _pl["updates"][0]["html"])
assert_true("brief.js finds the place where it puts the priority and the date it sorts by",
            '<h3 class="row-t">' in _pl["new"] and re.search(r'class="when">[^<]*<time datetime="2026-06-20T', _pl["new"]))
assert_eq("an entry without tasks has no task group", _pl["tasks"], "")
assert_in("a task stands under its finding", '</a></h3><ul class="tasks"><li>Patch Coolify', build.feed_payload(E_CRIT, prefix="../")["tasks"])

print("== products as entities ==")
# `affected_products[]` is authored release-precise; the product entity is
# what folds those releases onto one pivot, without any entry being rewritten.
assert_eq("release year stripped",
          content_model.product_display_name("Microsoft SharePoint Server 2019"),
          "Microsoft SharePoint Server")
assert_eq("edition word stripped",
          content_model.product_display_name("GitLab Community Edition"), "GitLab")
assert_eq("dotted version stripped",
          content_model.product_display_name("Acme Gateway 7.0"), "Acme Gateway")
assert_eq("a bare integer is part of the name, not a version",
          content_model.product_display_name("Microsoft 365"), "Microsoft 365")
assert_eq("vendor-only strings never become entities",
          content_model.product_key("Microsoft"), "")
assert_eq("mechanical key", content_model.product_key("Adobe ColdFusion 2025"),
          "product:adobe-coldfusion")
_preg = {
    "product:microsoft-sharepoint": {
        "type": "product", "name": "Microsoft SharePoint",
        "aliases": ["Microsoft SharePoint Server", "Microsoft SharePoint Server 2019"],
    },
    "product:old-name": {"type": "product", "name": "Old Name", "aliases": [],
                         "merged_into": "product:microsoft-sharepoint"},
}
_pidx = content_model.product_alias_index(_preg)
assert_eq("registry aliases win over the mechanical rule",
          content_model.product_key("Microsoft SharePoint Server 2019", _pidx),
          "product:microsoft-sharepoint")
assert_eq("a tombstoned product resolves to its canonical record",
          content_model.product_key("Old Name", _pidx), "product:microsoft-sharepoint")
assert_eq("two release spellings collapse to one product on an entry",
          content_model.entry_product_keys(
              {"affected_products": ["Microsoft SharePoint Server",
                                     "Microsoft SharePoint Server 2019",
                                     "Microsoft"]}, _pidx),
          ["product:microsoft-sharepoint"])
assert_true("an over-long product string still gets a legal key",
            content_model.ENTITY_KEY_RE.match(
                content_model.product_key("Thermo Fisher Applied Biosystems SeqStudio "
                                          "Genetic Analyzer Data Collection Software")) is not None)
assert_true("product is an entity type", "product" in content_model.ENTITY_TYPES)
assert_eq("a product is a target, never an attacker: only documented-in leaves one",
          sorted(t for t, spec in content_model.RELATION_TYPES.items()
                 if "product" in spec["subjects"] and not spec["symmetric"]),
          ["documented-in"])
assert_eq("affects points at a product",
          content_model.RELATION_TYPES["affects"]["objects"], ("product",))

print("== entry page ==")


def _entry_html(e, runs=None, **kw):
    return render_entry_page(e, **{**dict(
        entries_by_id=by_id, registry={}, runs_by_id=runs or {}, day_pages=set(), site_url="https://x.example/",
        cachebust="t", prefix="../../../", canonical=f'https://x.example/entries/{e["id"]}/'), **kw})


_page = _entry_html
epage = _entry_html(E_CRIT, {RUN["run_id"]: RUN, RUN2_ID: RUN2}, day_pages={"2026-07-03"})
_txt = lambda h: re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]*>", " ", h))).strip()  # noqa: E731
_secs = lambda h: re.findall(r'<section class="sec"[^>]*><div class="name[^"]*"><h2>(.*?)</h2>', h)  # noqa: E731
assert_match("the margin: priority, kind, the day it changed",
             r'<div class="name meta"><p><span class="label">Critical</span></p><p>Vulnerability</p><p><a href="#revision-history">Changed <time [^>]*>3 Jul 2026', epage)
assert_in("the newest change stands under the facts, with the anchor of its record", f'<section class="sec" id="update-{UPD_AT}"', epage)
# Contract 2.7: the feedback links. The template name and the field id are those of .github/ISSUE_TEMPLATE/entry-feedback.yml.
os.environ["CTIPILOT_GITHUB_REPO"] = "acme/brief"
_fb_page = _entry_html(E_CRIT, {RUN["run_id"]: RUN})
_fb = [unescape(u) for u in re.findall(r'href="([^"]*/issues/new[^"]*)"', _fb_page)]
assert_eq("a finding page has its own feedback link and the footer has one", _fb, [
    "https://github.com/acme/brief/issues/new?template=entry-feedback.yml"
    "&title=%5Bentry%5D%202026-07-03%2Fcoolify-rce&entry=2026-07-03%2Fcoolify-rce",
    "https://github.com/acme/brief/issues/new/choose"])
assert_eq("the address opens the form with the entry id and carries nothing else",
          urllib.parse.parse_qs(urllib.parse.urlsplit(_fb[0]).query),
          {"template": ["entry-feedback.yml"], "title": [f'[entry] {E_CRIT["id"]}'], "entry": [E_CRIT["id"]]})
assert_eq("both links open like every link to GitHub and send no referrer",
          len(re.findall(r'href="[^"]*/issues/new[^"]*" target="_blank" rel="noopener noreferrer"', _fb_page)), 2)
assert_eq("an id cannot leave its parameter", build.entry_feedback_url({"id": "2026-07-03/a&b=c#d"}).split("entry=")[-1], "2026-07-03%2Fa%26b%3Dc%23d")
os.environ["CTIPILOT_GITHUB_REPO"] = "none"
_fb_none = _entry_html(E_CRIT, {RUN["run_id"]: RUN})
assert_eq("without a repository there is no feedback link and no address",
          ("issues/new" in _fb_none, "Report a problem" in _fb_none, "Give feedback" in _fb_none, build.entry_feedback_url(E_CRIT)), (False, False, False, ""))
os.environ.pop("CTIPILOT_GITHUB_REPO")
assert_eq("the parts of a finding, in one order for every width", [re.sub(r" <span.*", "", x) for x in _secs(epage)],
          ["Do now", "Facts", "Changed 3 Jul", "What happened", "Affected", "Hand over", "Sources", "Rating", "History", "Record"])
assert_true("the reference part is one block that the phone closes", '<details class="ref" open data-fold><summary>Rating, record</summary>' in epage)
_strip = epage[epage.find('class="strip"'):epage.find("</dl>")]
assert_eq("the facts, in their order, without a product where none is on file", re.findall(r"<dt>([^<]+)</dt>", _strip), ["Exploited", "Fix", "Attacker needs", "CVE", "Rating"])
for _l, _v in (("CVE", "CVE-2026-34038</a>"), ("Exploited", "Yes, CISA KEV"), ("Fix", "Available"), ("Attacker needs", "A login, no user action")):
    assert_match(f"fact: {_l}", rf"<dt>{_l}</dt><dd[^>]*>.*?{_v}", _strip)
assert_in("Do now names the immediate action", '<h2>Do now</h2></div><div class="body"><p><b>Patch Coolify now</b></p><ul class="tasks">', epage)
assert_in("every task stands whole in the box", "Patch Coolify to ≥ v4.0.0-beta.469.</li>", epage)
assert_match("why now waits behind one line", r'<summary>Why now</summary><div class="prose"><p>Upgrade to v4', epage)
assert_in("history is one list under both old anchors", 'id="revision-history"><div class="name"><h2>History <span class="muted">1</span></h2></div><div class="body"><div id="updates">', epage)
assert_eq("an anchor stands once", epage.count(f'id="update-{UPD_AT}"'), 1)
assert_match("a record names its run and the fields it moved", rf'{RUN2_ID}/">{RUN2_ID}</a> changed the CVEs and text', epage)
assert_match("history ends with the publish event", r"<b>Published\.</b></p>", epage)
assert_not_in("nothing stands beside the text", "<aside", epage)
assert_eq("the notice about the AI stands once", epage.count("no human review"), 1)
assert_eq("no citation has an attribute twice", [t for t in re.findall(r"<a [^>]*>", epage) if len(re.findall(r'\sclass="', t)) > 1 or len(re.findall(r'\stitle="', t)) > 1], [])
assert_in("JSON-LD dateModified = updated_at", '"dateModified":"' + UPD_AT + '"', epage)
assert_in("JSON-LD datePublished = discovered_at", '"datePublished":"2026-07-03T04:21:09Z"', epage)
assert_match("the permalink carries the hidden ticket text", r'<textarea data-ticket hidden readonly aria-label="Text for a ticket">\*\*\[', epage)
for _l, _v in (("Versions", "≤ v4.0.0-beta.420"), ("Fixed in", "v4.0.0-beta.469"), ("Flaw", "Remote code execution"), ("Event", "3 Jul 2026"),
               ("Run", RUN["run_id"]), ("Download", "Markdown, STIX 2.1")):
    assert_match(f"no fact of the old side column is lost: {_l}", rf"<dt>{_l}</dt><dd>(?:<[^>]*>)*{re.escape(_v)}", re.sub(r"</a>, <a[^>]*>", ", ", epage))
assert_match("a source keeps its number, role and date", r'>1\. [^<]+</a> <span class="muted">primary, <time datetime="2026-07-03">3 Jul 2026</time></span>', epage)
assert_in("entry advertises its raw markdown twin in the head", 'rel="alternate" type="text/markdown"', epage)
assert_in("entry JSON-LD points at the markdown encoding", '"encodingFormat":"text/markdown"', epage)
assert_eq("evidence quote appears exactly once", epage.count("<blockquote>"), 1)
assert_eq("one h1", epage.count("<h1"), 1)

# Fallbacks: every part is optional, and an entry from before the word
# budget gets the same page.
_hp = _entry_html(E_HIGH)
for _name, _m in (("history", 'id="revision-history"'), ("change", "<h2>Changed"), ("task box", 'class="tasks"'),
                  ("labelled line", "<h2>Detect"), ("CVE table", 'id="cves"')):
    assert_not_in(f"an entry without a {_name} shows no empty one", _m, _hp)
_old = _page(mk_entry("oldmark", summary="UPDATE (originally covered 2026-05-20): Two flaws moved.", body="**UPDATE (originally covered 2026-05-20; see [weekly](/weekly/2026-W21/)):** Two flaws moved.\n\n| A | B |\n|---|--:|\n| 1 | 2 |"))
assert_eq("the mark of the first store does not show, on the page and in the first sentence", ("originally covered" in _old, reader_view.first_sentence("UPDATE (originally covered 2026-05-20): Two flaws moved.")), (False, "Two flaws moved."))
assert_true("a table of the text scrolls in its own box, without an inline style", '<div class="scroll" tabindex="0"' in _old and " style=" not in _old.split("<body")[1] and '<td class="num">2' in _old)
assert_in("a short analysis stands whole", "Analysis body of fortibleed-campaign", _hp)
assert_eq("and is not repeated as a summary", _hp.split("<body")[1].split("<textarea")[0].count("Summary fortibleed"), 0)
assert_match("without a CVE the facts say where and when", r"<dt>Region</dt>.*>Europe</a>.*<dt>Event</dt>", _hp)
assert_not_in("without a CVE the facts have no fix", "<dt>Fix</dt>", _hp)
_lp = _entry_html(mk_entry("legacy", migrated_from="briefs/2026-07-03.md", body="## What\n\n" + "Old prose without labels goes on. " * 40))
assert_match("a long legacy analysis: the summary, then the full text behind a fold",
             r'<p>Summary legacy\.</p></div><details><summary>Full analysis, \d+ words', _lp)
assert_in("a long analysis without a summary stays open", "Old prose without labels",
          _entry_html(mk_entry("nosum", summary="", body="Old prose without labels goes on. " * 40)).split("<h2>What happened")[1].split("<details")[0])
assert_in("only an immediate action still fills the box", '<ul class="tasks"><li>Pull the plug.</li>', _entry_html(mk_entry("ia", immediate_action={"title": "Act", "action": "Pull the plug."})))
_lab = _entry_html(E_LAB)
assert_eq("labelled lines in reading order", [x for x in _secs(_lab) if x in ("Affected", "Detect", "Triage", "Decide")], ["Affected", "Detect", "Triage", "Decide"])
assert_match("depth folds", r"<summary>Technical depth, \d+ words</summary>", _lab)
_big = _entry_html(mk_entry("big", body="Story.\n\n**Defender takeaway:** " + _long))
assert_match("a line past its budget folds the rest and names what it hides", r"<h2>Decide.*<summary>More: Sentence number \d+ has six words", _big)
_h, _r = reader_view.cut(_long.replace("Sentence number 15", "Delete the cache number 15"), 40)
assert_true("a clean-up step never folds", "Delete the cache" in _h and "Delete" not in _r)
_twice = build.render_record(mk_entry("prod-twice", affected_products=["Acme Gateway"], entities=["product:acme-gateway", "tool:x"]), prefix="",
                             registry={"product:acme-gateway": {"key": "product:acme-gateway", "name": "Acme Gateway", "type": "product"}})
assert_eq("a product is named once, and names say what they are", (_twice.count(">Acme Gateway</a>"), "tool:x</a> (tool)" in _twice), (1, True))
_many = mk_entry("fold-x", body="Main.\n\n" + "".join(f"## Update — 2026-10-1{i}T03:00:00Z\n\nDelta {i}.\n\n" for i in range(7)),
                 updated_at="2026-10-16T03:00:00Z",
                 updates=[_rec(f"2026-10-1{i}T03:00:00Z", summary=f"s{i}.") for i in range(7)])
_hist = build.render_history(_many, prefix="")
assert_eq("every record renders once", _hist.count('id="update-'), 7)
assert_true("newest first, the older ones in a fold, anchors kept",
            _hist.index("update-2026-10-16") < _hist.index("4 earlier") < _hist.index("update-2026-10-10"))
assert_not_in("two older rows never fold", "earlier</summary>", build.render_history(dict(_many, updates=_many["updates"][:4]), prefix=""))
_head = lambda e: _entry_html(e).split("<h2>Facts")[1].split("<h2>What happened")[0]  # noqa: E731
assert_match("S5: a correction newer than the shown change stands next to it in the header",
             r'(?s)A fix is out\..*id="update-2026-07-03T08:00:00Z".*<h2>Corrected 3 Jul</h2>.*<b>Correction\.</b> The fix is no safe endpoint\.', _head(F_CORR_T))
_older = dict(F_CORR_T, updates=[_rec("2026-07-01T08:00:00Z", typ="correction", summary="Old slip."),
                                 _rec(fields=["actions"], summary="A fix is out.")])
assert_not_in("an older one stays in the history", "Old slip", _head(_older))
assert_match("C3: the page of a returned entry leads with the correction and links it",
             r'id="update-2026-07-03T08:00:00Z".*<h2>Corrected 3 Jul</h2>.*<b>Tasks corrected\.</b> The workaround', _head(F_BACK))
_both = dict(F_BACK, updates=[_rec("2026-06-30T08:00:00Z", rid="new", change={"kind": "exploited", "line": "Attacks began."}),
                              F_BACK["updates"][0], _rec("2026-07-03T09:00:00Z", rid="new", typ="correction", summary="A typing slip.")])
assert_match("C3: an update before it keeps its line, a smaller correction after it does not take its place",
             r"(?s)<b>Now exploited\.</b> Attacks began\..*<b>Tasks corrected\.</b> The workaround", _head(_both))
assert_not_in("C3: the small one waits in the history", "typing slip", _head(_both))
assert_match("C3: the history names the record and links the one at the top", r'<a href="#update-2026-07-03T08:00:00Z"><time [^>]*>3 Jul 2026</time> <b>Tasks corrected',
             build.render_history(F_BACK, prefix="", shown=["2026-07-03T08:00:00Z"]))
_ups9 = "## Update — 2026-07-03T08:00:00Z\n\nThe hosts were counted again.\n"
_h9 = lambda s, sec=_ups9: build.render_history(mk_entry("s9", body="Body.\n\n" + sec, updated_at=UPD_AT, updates=[_rec(summary=s)]), prefix="")  # noqa: E731
_body9 = lambda h: h.split('class="prose"', 1)[1]  # noqa: E731
assert_in("S9: a number only the summary holds stands above the section", "3,374 impacted servers",
          _body9(_h9("Censys counts 3,374 impacted servers.")))
assert_in("a CVE id too", "CVE-2026-55555", _body9(_h9("The flaw is CVE-2026-55555.")))
assert_not_in("a summary the section covers is not printed twice", "Hosts recounted", _body9(_h9("Hosts recounted.")))
assert_not_in("a quiet update has no part of its own", "<h2>Changed", _entry_html(F_QUIET))
_closed = build.render_sources({"sources": [{"url": "https://e.test/a", "publisher": "A"}],
                                    "closed_sources": [{"title": "Report", "provider": "P", "date": "2026-07-01"}]})
assert_in("a closed source is cited", '“Report”</span> <span class="muted">closed source, P, <time datetime="2026-07-01">1 Jul 2026</time></span>', _closed)
assert_eq("and never linked", _closed.count("<a "), 1)
assert_in("entry with no day page yet links the live brief", "Back to the live brief", _entry_html(E_POLICY))
assert_in("deep-dive badge carries the category",
          "deep dive · edge-infrastructure", build.render_badges(E_DEEP, full=True))
builds_on_page = _entry_html(E_BUILDS_ON)
assert_in("references stand under Related, by title", "<h2>Related</h2>", builds_on_page)
assert_in("builds-on links the referenced entry",
          'href="../../../entries/2026-07-01/old-item/"', builds_on_page)
assert_in("where an old finding came from stands in the record", "<dt>Imported from</dt>", builds_on_page)
assert_in("migration provenance names the source", "briefs/2026-06-28.md", builds_on_page)

print("== landing page (live brief at the site root) ==")


def _landing(entries, **kw):
    return render_live_brief_page(entries, **{**dict(ref_ts=REF_TS, site_url="https://x.example/", cachebust="t",
                                                     prefix="", canonical="https://x.example/"), **kw})


assert_in("S8: a topic of the last seven days has its chip on the 24 hour page", 'data-fv="week-only"',
          _landing([E_CRIT, mk_entry("w7", day="2026-06-29", ts="2026-06-29T04:00:00Z", tags=["week-only"])]))
landing = _landing([E_CRIT, E_HIGH, E_OLD, F_CHG, F_QUIET, F_OLD])
assert_in("landing is canonical at the root", '<link rel="canonical" href="https://x.example/" />', landing)
assert_in("the tab counts the findings", 'Findings <span data-count="findings">3</span>', landing)
assert_eq("one section for each priority, most urgent first", re.findall(r'data-tier="(\w+)"', landing), ["critical", "high", "notable"])
assert_in("a changed finding says what changed", "<b>Update.</b> A fix is out.", landing)
assert_in("smaller updates wait in a closed list", '<details data-quiet><summary>1 smaller update</summary>', landing)
assert_in("the filter starts closed", '<details class="filter js" data-filter><summary>', landing)
assert_eq("no Watch button and no watched mark", re.findall(r"data-watch|\b[Ww]atch(?:ed|ing)?\b", landing.split("</head>")[1]), [])
assert_not_in("a window with the same rows as the next wider one is no choice", '<option value="12"', landing)
for _h, _w in ((24, "Last 24 hours"), (168, "Last 7 days")):
    assert_match(f"window choice {_w}", rf'<option value="{_h}"[^>]*>{_w}</option>', landing)
assert_eq("two tabs", re.findall(r'role="tab"[^>]*data-tab="(\w+)"', landing), ["findings", "tasks"])
assert_in("without a script the tasks stand under the findings",
          'id="action-items"', landing[landing.find('id="brief-timeline"'):])
assert_not_in("and nothing hides them", 'id="action-items" hidden', landing)
assert_eq("one h1", landing.count("<h1"), 1)
assert_in("order control", 'data-order="run"', landing)
assert_in("density control", 'data-view="compact"', landing)
assert_in("tasks point at the hunt page", 'is under <a href="hunt/">Hunt</a>', landing)
assert_in("the page explains itself with the text of the branding", "<p>" + build._escape(build.HOME_LEDE) + "</p>", landing)
_demo, build.DEMO_NOTE = build.DEMO_NOTE, "This is a demo setup. It is an example."
assert_in("a demo setup says so, first sentence in bold", "<p><b>This is a demo setup.</b> It is an example.</p>", build.what_this_is())
_intro, build.HOME_INTRO = build.HOME_INTRO, "Threat news for the port of Example."
assert_eq("the first line says that this is a demo, what it is and for whom, in one sentence (S-005)", build.home_intro(),
          "This is a demo setup: threat news for the port of Example.")
build.HOME_INTRO = f"{build.SITE_NAME} reads the news."
assert_eq("a name keeps its capital letter", build.home_intro(), f"This is a demo setup: {build.SITE_NAME} reads the news.")
build.DEMO_NOTE = ""
build.HOME_INTRO = "Threat news for the port of Example."
assert_eq("an instance without the note says no word of a demo", build.home_intro(), "Threat news for the port of Example.")
build.HOME_INTRO = _intro
assert_in("the first line stands under the title of the live page", build._escape(build.home_intro()), render_live_brief_page([E_HIGH], ref_ts=build.parse_ts("2026-07-04T00:00:00Z"), site_url="https://x.example/", cachebust="t", prefix="", canonical="https://x.example/"))
assert_in("a printed page names the site and its address (S-006)", f'class="paper">{build._escape(build.SITE_NAME)}, https://x.example/', landing)
assert_eq("without the key there are two paragraphs", build.what_this_is().count("<p>"), 2)
build.DEMO_NOTE = _demo
_hero, build.HERO_TITLE = build.HERO_TITLE, "Ours"
assert_in("a fork's own headline still shows", "<p><b>Ours</b> ", build.what_this_is())
build.HERO_TITLE = _hero
assert_true("the description fits a search result and ends with a sentence",
            (lambda d: len(d) <= 155 and d.endswith("."))(re.search(r'name="description" content="([^"]*)"', landing).group(1)))
for _u in ("daily/", "changes/", "entities/", "graph/", "vulnerabilities/", "attack/", "sources/", "trends/", "feeds/", "about/", "hunt/",
           "threat-model/", "ops/"):
    assert_in(f"landing links {_u}", f'href="{_u}"', landing)
assert_in("landing declares the WebSite identity node", '"@type":"WebSite"', landing)
assert_in("landing enumerates the window as a CollectionPage", '"@type":"CollectionPage"', landing)
assert_not_in("landing never links the retired /live/ page", 'href="live/"', landing)
_bf = _landing([F_OLD])
assert_in("an empty window says so, and from when the last one is", "No finding in the last 24 hours. The last one is from 22 Jun.", _bf)
assert_in("and offers a wider one", 'data-window-set="168">Show 7 days</button>', _bf)
assert_in("and shows the no-task note", '<div data-action-empty><p', _bf)

print("== /changes/ and data/changes.json ==")


def _changes(entries):
    return render_changes_page(entries, site_url="https://x.example/", cachebust="t",
                               prefix="../", canonical="https://x.example/changes/")


changes = _changes(ALL_ENTRIES + [F_CHG, F_INT])
assert_in("changes page lists the correction", "Correction: Victim count corrected", changes)
assert_in("changes row deep-links the record", 'href="../entries/2026-07-01/old-item/#update-' + CORR_AT + '"', changes)
assert_match("changes are grouped by UTC day", r'id="d-2026-07-03" data-rows="count"><div class="name stick"><h2>3 July <span class="muted">4 changes', changes)
assert_not_in("D-140: a kind of change has no colour of its own", 'class="ck', changes)
assert_in("D-139: the head says what stands in full", "A finding shown in full came back to the <a", changes)
_LONG = ("Example removed CVE-2026-80325 from its catalog of exploited flaws, finding insufficient evidence to keep it there for the time being, "
         "so it should not be treated as confirmed exploited by anyone who reads this. A second sentence follows.")
_cut = {"at": "2026-07-03T07:30:00Z", "type": "correction", "summary": _LONG}
assert_in("D-268: the build cuts such a line for the brief", "\u2026", reader_view.change_of(_cut)["line"])
_whole = lambda h: re.sub(r'<span class="nb">([^<]*)</span>', r"\1", h)  # noqa: E731
assert_in("D-268: and /changes/ says the whole sentence", _LONG.split(". ")[0] + ".</p>", _whole(_changes([mk_entry("cut", updates=[_cut])])))
assert_in("and so does the closed list of a day", _LONG.split(". ")[0] + ".</p>", _whole(render_day_page(
    "2026-07-03", [], [], site_url="https://x.example/", cachebust="t", prefix="../../", canonical="https://x.example/daily/2026-07-03/",
    updated_entries=[mk_entry("cut", day="2026-07-01", ts="2026-07-01T04:00:00Z", updates=[_cut])])))
assert_eq("a line that a run wrote stays as it is", build._whole_line(_cut, {"line": "Short\u2026 and odd", "derived": False}), "Short\u2026 and odd")
assert_eq("the sentence is the one that the line came from", build._whole_line(
    {"summary": "First one. " + _LONG}, {"line": "Example removed CVE-2026-80325 from\u2026", "derived": True}), _LONG.split(". ")[0] + ".")
assert_eq("D-264: the words on a fold leave out the mark of a list", reader_view.fold_label("- SSH logins from unfamiliar addresses, root in particular"), "SSH logins from unfamiliar addresses, root in particular")
assert_true("what returned a finding stands open, the rest behind a fold",
            changes.index("A fix is out.") < changes.index("2 smaller changes") < changes.index("Victim count corrected"))
assert_not_in("an internal record never shows", "f-int", changes)
_old_days = [mk_entry(f"d{i}", updates=[_rec(f"2026-06-0{i}T01:00:00Z")]) for i in range(1, 10)]
assert_eq("days past the first seven fold, their anchor stays",
          len(re.findall(r'<details id="d-2026-06-0[12]" data-rows><summary>\d June 2026: 1 change', _changes(_old_days))), 2)
assert_in("changes page explains itself when empty", "No finding has changed yet", _changes([E_POLICY]))
_cj = build.build_changes(ALL_ENTRIES + [F_CHG, F_INT], ref_ts=REF_TS, site_url="https://x.example/")
assert_eq("changes.json: newest first, one item per visible record",
          [(i["at"], i["type"], i["returns"], i["kind"]) for i in _cj["items"]],
          [(CORR_AT, "correction", False, None), ("2026-07-03T09:00:00Z", "update", False, None),
           (UPD_AT, "update", True, None), ("2026-07-03T07:00:00Z", "update", True, "action")])
assert_eq("changes.json permalink opens the record", _cj["items"][0]["permalink"],
          "https://x.example/entries/2026-07-01/old-item/#update-" + CORR_AT)
assert_eq("changes.json keeps to its window",
          build.build_changes(ALL_ENTRIES, ref_ts=datetime(2026, 9, 1, tzinfo=timezone.utc), site_url="")["items"], [])

print("== topics, regions and sectors ==")
_facet = lambda f, v, es: build.render_facet_page(f, v, es, site_url="https://x.example/", cachebust="t", prefix="../../", canonical=f"https://x.example/{f}/{v}/")  # noqa: E731
_tp = _facet("tags", "vulnerabilities", [E_CRIT, E_OLD, F_CHG])
_main = lambda t: re.search(r"<main.*</main>", t, re.S).group(0)  # noqa: E731
assert_not_in("D-171: a finding that never changed is not called changed", "changed 2026", _main(_tp).lower())
assert_in("D-210: a row of a topic says the CVE", 'href="../../entities/CVE-2026-34038/">CVE-2026-34038</a> <span class="crit">Exploited</span>', _main(_tp))
assert_match("a changed finding shows its change and that day", r"<b>Update\.</b> A fix is out\.</p>.*?[Cc]hanged <time datetime=\"2026-07-03T09:00:00Z\"", _main(_tp))
assert_in("D-209: the line is a sentence", '<p class="lead">2 findings about this sector, newest first.</p>', _facet("sectors", "public-sector", [E_CRIT, E_OLD]))
assert_in("one finding is one finding", '<p class="lead">1 finding in this region, newest first.</p>', _facet("regions", "dach", [E_CRIT]))
assert_eq("D-076: a topic has another title than the page it is named like", re.search(r"<title>([^<]*)", _tp).group(1), f"Vulnerabilities: findings on this topic · {build.SITE_NAME}")
_many = [mk_entry(f"m{i}", day=f"2026-0{5 + i % 3}-1{i % 9}", ts=f"2026-0{5 + i % 3}-1{i % 9}T04:00:00Z") for i in range(60)]
_mp = _main(_facet("tags", "phishing", _many))
assert_eq("a long topic: the newest as rows, all others behind one line for each month, none lost",
          (_mp.count("<article"), _mp.count("<li data-card"), len(set(re.findall(r"/m(\d+)/", _mp))), len(re.findall(r"<summary>\w+ 2026, \d+ findings?</summary>", _mp))),
          (30, 30, 60, len({e["date"][:7] for e in sorted(_many, key=lambda e: (e["discovered_at"], e["id"]), reverse=True)[30:]})))
_ti = build.render_topics_page({"tags": [("phishing", 3), ("rce", 1)], "regions": [("dach", 2)], "sectors": []},
                               site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/tags/")
assert_eq("the list of topics holds the three parts", re.findall(r'<section class="sec" id="(\w+)">', _ti), ["topics", "regions", "sectors"])
assert_in("each name is a link with its number", '<a href="../tags/phishing/">Phishing</a> <span class="muted num">3</span>', _ti)
assert_in("an empty part says so", "No finding names one yet.", _ti)
print("== links and redirects of a built site ==")
with tempfile.TemporaryDirectory() as _td:
    _o = Path(_td)
    for _name, _text in {
            "index.html": '<h2 id="top">T</h2><a href="a/">a</a><a href="a/#part">p</a><a href="a/#none">n</a><a href="gone/">g</a><a href="https://x.example/a/?q=1">q</a><a href="https://other.example/gone/">o</a>',
            "a/index.html": '<p id="part">x</p><a href="../">up</a><a href="../data/d.json">d</a>',
            "data/d.json": '{"url": "https://x.example/lost/", "text": "https://other.example/"}',
            "feed.xml": "<link>https://x.example/a/</link><guid>https://x.example/away/</guid>",
            "llms.txt": "- [One](https://x.example/none/)\n- [Form](https://x.example/entries/YYYY-MM-DD/slug/)\n"}.items():
        (_o / _name).parent.mkdir(parents=True, exist_ok=True)
        (_o / _name).write_text(_text, encoding="utf-8")
    assert_eq("a link to a page, a part or a file that is not there is named, in a page, a data file, a feed and llms.txt (D31)", sorted(build.dead_links(_o, "https://x.example/")), sorted([
        "index.html -> https://x.example/a/#none", "index.html -> https://x.example/gone/", "data/d.json -> https://x.example/lost/", "feed.xml -> https://x.example/away/", "llms.txt -> https://x.example/none/"]))
    assert_eq("a site without one has no redirect", build.redirects(_o), [])
    (_o / "old.html").write_text('<META HTTP-EQUIV="Refresh" content="0; url=/a/">', encoding="utf-8")
    (_o / "x.js").write_text("location.replace('/a/')", encoding="utf-8")
    assert_eq("a page or a script that sends a reader on is named", build.redirects(_o), ["old.html", "x.js"])

print("== update card ==")
ucard = render_update_card(E_OLD, E_OLD["updates"][0], prefix="")
assert_in("update card is a finding card", 'class="finding entry-card update-card"', ucard)
assert_in("update card carries data-updated", 'data-updated="' + CORR_AT + '"', ucard)
assert_in("update card shows first-published origin", "First published 2026-07-01", ucard)

# single-source badge
ss = mk_entry("single-src", verification="single-source-national-cert",
              sources=[{"url": "https://cert.example/adv", "publisher": "CERT",
                        "date": "2026-07-03", "role": "primary"}])
ss_card = render_entry_card(ss, prefix="")
assert_in("single-source badge rendered", "single-source · national CERT", ss_card)

# ---------------------------------------------------------------------
# grouping + section routing
# ---------------------------------------------------------------------
print("== grouping ==")
days = entries_by_day(ALL_ENTRIES)
assert_eq("day pages: one per entry date", sorted(days),
          ["2026-06-28", "2026-07-01", "2026-07-03"])
assert_eq("2026-07-03 has 4 entries", len(days["2026-07-03"]), 4)
assert_eq("deep dive routes to deep-dive", entry_section_key(E_DEEP), "deep-dive")
assert_eq("policy routes to the research section", entry_section_key(E_POLICY), "research")
assert_eq("research routes to the research section", entry_section_key(E_BUILDS_ON), "research")
assert_eq("updated entry keeps its kind section (updates are derived)",
          entry_section_key(E_CRIT), "trending-vulnerabilities")
picked = select_tldr_entries([E_NOTE, E_HIGH, E_CRIT])
assert_eq("tl;dr picks critical first", picked[0]["id"], E_CRIT["id"])
assert_eq("tl;dr pads with notable to 3", len(picked), 3)

# ---------------------------------------------------------------------
# empty-run visibility — a fire that published nothing must still get a
# day/week page, an archive slot and resolvable links (quiet windows are
# first-class). The page/link universe = content days ∪ days that ran.
# ---------------------------------------------------------------------
print("== empty-run visibility ==")
QUIET_RUN = mk_run(run_id="2026-07-05T0009Z-intel", date="2026-07-05",
                   started="2026-07-05T00:09:00Z", completed="2026-07-05T00:18:00Z",
                   entries_published=0, entries_updated=0)
WEEKLY_RUN = mk_run(run_id="2026-06-28T0800Z-weekly", kind="weekly",
                    date="2026-06-28", entries_published=0)
ALL_RUNS = [RUN, QUIET_RUN, WEEKLY_RUN]
assert_eq("daily_run_dates ignores weekly, keeps daily fires",
          daily_run_dates(ALL_RUNS), {"2026-07-03", "2026-07-05"})
assert_eq("daily_run_dates drops malformed dates",
          daily_run_dates([mk_run(date="not-a-date"), mk_run(date="")]), set())
# The union: 2026-07-05 has no entry but ran, so it joins the page universe.
day_universe = set(entries_by_day(ALL_ENTRIES)) | daily_run_dates(ALL_RUNS)
assert_true("all-quiet day joins the day-page universe", "2026-07-05" in day_universe)

# Archive index lists the quiet day with an explicit "run record only" marker.
archive_days = {d: entries_by_day(ALL_ENTRIES).get(d, []) for d in day_universe}
archive_html = render_days_index_page(archive_days, site_url="https://x.example/",
                                      cachebust="t", prefix="../",
                                      canonical="https://x.example/briefs/")
assert_in("archive lists the quiet day", "daily/2026-07-05/", archive_html)
assert_in("archive marks the quiet day as run-record-only",
          "No new finding", archive_html)
assert_in("archive still counts a content day's new entries", 'data-l="New">4</td>', archive_html)
assert_eq("archive: one section for each month, the newest open, a month before that behind one line",
          (re.findall(r'<section class="sec days" id="(m-[\d-]+)" data-month>', archive_html), archive_html.count("<summary>"),
           "<summary>1 day, 1 finding</summary>" in render_days_index_page(
               {**{f"2026-07-{d:02d}": [E_HIGH] for d in range(1, 16)}, "2026-06-28": [E_HIGH]}, site_url="https://x.example/", cachebust="t",
               prefix="../", canonical="https://x.example/daily/")), (["m-2026-07", "m-2026-06"], 0, True))
_arch = render_days_index_page({"2026-07-03": [mk_entry("long", priority="high", headline="Exchange <b>&</b> " + "one long headline " * 14 + "end"), mk_entry("second")]},
                               site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/daily/")
_arch_main = re.search(r"<main.*</main>", _arch, re.S).group(0)
assert_true("D-136: the archive names one finding for each day, whole and escaped",
            "one long headline end</td>" in _arch_main and "Exchange &lt;b&gt;&amp;&lt;/b&gt;" in _arch_main and "\u2026" not in _arch_main and " \u00b7 " not in _arch_main)
assert_in("the field of the archive finds a day by every headline", "headline second", re.search(r'data-day="([^"]*)"', _arch).group(1))
assert_eq("D-137: no row says only how many CVEs it has", re.findall(r">\d+ CVEs?<", _arch_main), [])
assert_eq("D-138: the archive has one name", [w for w in ("All days", "Archive<") for t in (_arch, quiet_page) if w in t] if "quiet_page" in globals() else [], [])
assert_in("an empty archive says so", "No brief is published yet.", render_days_index_page({}, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/daily/"))

# The quiet day's page renders (0 entries) and surfaces its run-note.
by_id_all = {e["id"]: e for e in ALL_ENTRIES}
quiet_page = render_day_page("2026-07-05", [], [QUIET_RUN],
                             site_url="https://x.example/", cachebust="t",
                             prefix="../../", canonical="https://x.example/briefs/2026-07-05/")
assert_in("quiet day page names the run", "2026-07-05T0009Z-intel", quiet_page)
assert_in("and says what it published", "published no finding", quiet_page)
assert_not_in("a day without a finding has no tabs", 'role="tab"', quiet_page)
assert_in("quiet day page reports zero entries", "No finding was published or changed on this day.", quiet_page)
upd_day_page = render_day_page("2026-07-03", days["2026-07-03"], [RUN, RUN2],
                               site_url="https://x.example/", cachebust="t",
                               prefix="../../", canonical="https://x.example/daily/2026-07-03/",
                               updated_entries=[E_CRIT, E_OLD])
assert_in("D-133: the day page counts every record once, in words", "<p>4 new findings and 1 correction or improvement.", upd_day_page)
assert_in("and the tab counts the rows it shows", 'Findings <span data-count="findings">4</span>', upd_day_page)
assert_eq("which are as many", re.search(r"<main.*</main>", upd_day_page, re.S).group(0).count('<article class="row"'), 4)
assert_match("day page groups by priority like the live brief", r'data-tier="critical" data-rows="count"><div class="name stick"><h2><span class="label">Critical</span>', upd_day_page)
assert_in("day page lists the corrections behind a fold", "<summary>1 correction or improvement</summary>", upd_day_page)
assert_eq("a day in the words of its counts", (build._day_counts(8, 5, 1, 1), build._day_counts(1, 0, 0, 0), build._day_counts(0, 0, 0, 0)),
          ("8 new findings, 5 changed findings, 1 smaller update and 1 correction or improvement", "1 new finding", ""))
_plain = lambda h: re.sub(r' (?:id|data-(?:tags|regions|kind|priority))="[^"]*"', "", h)  # noqa: E731
assert_in("the same finding has the same row on the day page and the live page",
          _plain(build.finding_row(E_HIGH, prefix="../../")), _plain(upd_day_page))
assert_true("D-109: the day stands under Daily in the menu", re.search(r'<a [^>]*aria-current="page">Daily</a>', upd_day_page))
assert_eq("D-008: no list of the day page is held together by dots", [m for m in re.findall(r"<main.*</main>", upd_day_page, re.S) if " \u00b7 " in m], [])
_near = lambda **k: render_day_page("2026-07-03", days["2026-07-03"], [], site_url="https://x.example/", cachebust="t", prefix="../../",  # noqa: E731
                                    canonical="https://x.example/daily/2026-07-03/", **k)
assert_eq("D-134: a day without a next one has no dead arrow", ('rel="next"' in _near(prev_day="2026-07-01"), 'rel="prev" href="../../daily/2026-07-01/">Day before: 1 Jul<' in _near(prev_day="2026-07-01"),
          'rel="next" href="../../daily/2026-07-04/">Day after: 4 Jul<' in _near(next_day="2026-07-04"), "live brief</a>" in _near(next_day="2026-07-04")), (False, True, True, False))
assert_match("the title and the description of a day say what it is", r"<title>Threat brief of 3 July 2026 · [^<]*</title>\n<meta name=\"description\" content=\"3 July 2026: 4 new findings", _near())
assert_in("day page has the Tasks tab", 'data-tab="tasks"', upd_day_page)
assert_in("day rows keep their anchor", 'id="2026-07-03-coolify-rce"', upd_day_page)
assert_not_in("day page repeats no headline list", 'class="tldr"', upd_day_page)

# ---------------------------------------------------------------------
# per-run detail pages + ops run selector
# ---------------------------------------------------------------------
print("== run detail pages ==")
assert_eq("run_url_path builds the permalink", run_url_path(RUN),
          "runs/2026-07-03T0412Z-intel/")

run_page = render_run_detail_page(
    RUN, {}, run_entries=[E_CRIT], day_pages={"2026-07-03"},
    site_url="https://x.example/", cachebust="t", prefix="../../",
    canonical="https://x.example/runs/2026-07-03T0412Z-intel/",
)
assert_in("run page names the run id", "2026-07-03T0412Z-intel", run_page)
assert_in("run page has the telemetry section", 'id="telemetry"', run_page)
assert_in("run page has the notes section", 'id="notes"', run_page)
assert_in("run page renders the record body", "Attack surface: no hits this run.", run_page)
assert_in("the notes of a run without a list of what it left out stand open", '<div class="prose doc">', run_page)
assert_true("run page: what came out, what was left out, then the numbers",
            0 <= run_page.find("/entries/2026-07-03/coolify-rce/") < run_page.find('id="notes"') < run_page.find('id="telemetry"'))
assert_in("run page lists the run's entries",
          'href="../../entries/2026-07-03/coolify-rce/"', run_page)
run2_page = render_run_detail_page(
    RUN2, {}, run_entries=[E_CRIT, E_OLD], day_pages={"2026-07-03"},
    site_url="https://x.example/", cachebust="t", prefix="../../",
    canonical="https://x.example/runs/" + RUN2_ID + "/",
)
assert_in("run page distinguishes updated entries", 'id="changed"', run2_page)
assert_not_in("and shows no empty part for new ones", 'id="new"', run2_page)
assert_in("run page names the update type, bold as every other list (S-051)", '<p class="small"><b>Correction.</b> ', run2_page)
assert_match("run page counts what it changed", r'(?s)<h2>Findings changed</h2>\s*<span[^>]*>2</span>|Findings changed[^0-9]{0,80}2', run2_page)
assert_in("run page links back to ops", 'href="../../ops/"', run_page)
assert_in("run page links the day page", 'href="../../daily/2026-07-03/"', run_page)

# v3.23+ fixtures for the double-CLEAN gate + a first-class audit run.
def _iter(n, verdict, sat, model="M"):
    return {"n": n, "verdict": verdict, "subagent_type": sat, "model": model,
            "truth": 0 if verdict == "CLEAN" else 1, "editorial": 0, "advisory": 0,
            "findings": []}

CONFIRMED_RUN = mk_run(
    run_id="2026-07-14T0410Z-intel", date="2026-07-14", prompt_version="v3.23",
    started="2026-07-14T04:10:00Z", completed="2026-07-14T04:40:00Z",
    publish_status="ok", verification_iterations=2,
    verification={"iterations": [_iter(1, "CLEAN", "cti-verification", "Opus"),
                                 _iter(2, "CLEAN", "cti-verification-alt", "Sonnet")]})
FIXED_CONFIRMED_RUN = mk_run(
    run_id="2026-07-14T1210Z-intel", date="2026-07-14", prompt_version="v3.24",
    started="2026-07-14T12:10:00Z", completed="2026-07-14T12:50:00Z",
    verification_iterations=3,
    verification={"iterations": [_iter(1, "NEEDS_FIXES", "cti-verification"),
                                 _iter(2, "CLEAN", "cti-verification-alt"),
                                 _iter(3, "CLEAN", "cti-verification")]})
WAIVED_RUN = mk_run(
    run_id="2026-07-14T2010Z-intel", date="2026-07-14", prompt_version="v3.23",
    started="2026-07-14T20:10:00Z", completed="2026-07-14T20:30:00Z",
    verification_iterations=1,
    verification={"confirmation_waived": "watchdog overrun",
                  "iterations": [_iter(1, "CLEAN", "cti-verification")]})
AUDIT_RUN = mk_run(
    run_id="2026-07-14T1308Z-audit", kind="audit", date="2026-07-14",
    prompt_version="v3.24",
    started="2026-07-14T13:08:00Z", completed="2026-07-14T13:40:00Z",
    sub_agents={"A1-verify": {"model": "Opus", "returned": True, "items_returned": 3},
                "G1-vulns": {"model": "Sonnet", "returned": True, "items_returned": 1}},
    verification_iterations=2,
    verification={"iterations": [_iter(1, "CLEAN", "cti-verification", "Opus"),
                                 _iter(2, "CLEAN", "cti-verification-alt", "Sonnet")]})

# v4.1: a single Sonnet 5 verifier definition runs every iteration, so a
# same-definition confirming pair is the normal confirmed shape — while the
# same shape on a rotation-era (v3.23–v4.0) record is still "same-model".
SAME_DEF_V41_RUN = mk_run(
    run_id="2026-08-28T0410Z-intel", date="2026-08-28", prompt_version="v4.1",
    started="2026-08-28T04:10:00Z", completed="2026-08-28T04:40:00Z",
    publish_status="ok", verification_iterations=2,
    verification={"iterations": [_iter(1, "CLEAN", "cti-verification", "Claude Sonnet 5"),
                                 _iter(2, "CLEAN", "cti-verification", "Claude Sonnet 5")]})
SAME_DEF_V40_RUN = mk_run(
    run_id="2026-08-27T0410Z-intel", date="2026-08-27", prompt_version="v4.0",
    started="2026-08-27T04:10:00Z", completed="2026-08-27T04:40:00Z",
    publish_status="ok", verification_iterations=2,
    verification={"iterations": [_iter(1, "CLEAN", "cti-verification", "Opus"),
                                 _iter(2, "CLEAN", "cti-verification", "Opus")]})

print("== double-CLEAN classification ==")
assert_eq("confirmed run classified", _verification_confirmation(CONFIRMED_RUN)["status"], "confirmed")
assert_eq("v4.1 same-definition pair is confirmed", _verification_confirmation(SAME_DEF_V41_RUN)["status"], "confirmed")
assert_eq("v4.1 confirmed pair carries the model names", _verification_confirmation(SAME_DEF_V41_RUN)["models"],
          ("Claude Sonnet 5", "Claude Sonnet 5"))
assert_eq("rotation-era same-definition pair still flagged", _verification_confirmation(SAME_DEF_V40_RUN)["status"], "same-model")
assert_eq("fix-then-confirm classified", _verification_confirmation(FIXED_CONFIRMED_RUN)["status"], "confirmed")
assert_eq("waived run classified", _verification_confirmation(WAIVED_RUN)["status"], "waived")
_FIXCHK = dict(CONFIRMED_RUN, prompt_version="v4.60", verification={"iterations": [
    _iter(1, "NEEDS_FIXES", "cti-verification"), dict(_iter(2, "CLEAN", "cti-verification"), role="fix-check")]})
assert_eq("v4.60 CLEAN fix-check after an early exit", _verification_confirmation(_FIXCHK)["status"], "fix-checked")
_POSTFIX = dict(_FIXCHK, verification={"iterations": [
    _iter(1, "NEEDS_FIXES", "cti-verification"), dict(_iter(2, "CLEAN", "cti-verification"), role="post-fix")]})
assert_eq("a CLEAN post-fix alone stays unconfirmed", _verification_confirmation(_POSTFIX)["status"], "single")
assert_eq("pre-gate single CLEAN not gated", _verification_confirmation(RUN)["gated"], False)

ops_page = render_ops_page(
    [RUN, QUIET_RUN, WEEKLY_RUN, CONFIRMED_RUN, FIXED_CONFIRMED_RUN, WAIVED_RUN, AUDIT_RUN],
    [], prefix="../",
    site_url="https://x.example/", cachebust="t",
    canonical="https://x.example/ops/", day_pages={"2026-07-03"},
    entries_by_run={"2026-07-03T0412Z-intel": [E_CRIT]},
)
assert_true("ops: no hidden per-run panels remain", "data-run-panel" not in ops_page)
assert_true("ops: jump-to selector removed", "ops-run-select" not in ops_page)
assert_in("ops: a row of the log is the run id in one piece, linking its page (D-007)",
          '<a class="id" href="../runs/2026-07-03T0412Z-intel/">2026-07-03T0412Z-intel</a>', ops_page)
assert_in("ops: the facts link the run that started last", '<a href="../runs/2026-07-14T2010Z-intel/"><time', ops_page)
for _w in ("Clean twice", "Clean once", "Quality audit", ">Yes<", "1 quality audit", "of the 4 runs since two clean checks are the aim"):
    assert_in(f"ops says {_w!r}", _w, ops_page)
assert_eq("ops: no word of the code is left in it (D-217, D-258)", [w for w in (
    "KPI", "double-CLEAN", "clean ×", "cap-breach", "residual", "telemetry", "sub-agent", "Heat", "Admiralty", "wall-clock", "fires", " · ") if w in ops_page[ops_page.index("<main"):]], [])
assert_eq("ops: every column the text explains is in the table, and none is hidden (D-255)",
          [w for w in ("New", "Updated", "Not read", "Check", "Online", "Took") if f">{w}</th>" not in ops_page], [])
_many = [mk_run(f"2026-0{m}-{d:02d}T0400Z-intel", date=f"2026-0{m}-{d:02d}", started=f"2026-0{m}-{d:02d}T04:00:00Z") for m in (6, 7) for d in range(1, 16)]
_ops_many = render_ops_page(_many, [{}] * 3, prefix="../", site_url="https://x.example/", cachebust="t", canonical="https://x.example/ops/",
                            source_health={"last_updated": "2026-07-15T04:00:00Z", "latest": {"a": {"id": "a", "action": "none"}, "b": {"id": "b", "action": "none"}}})
assert_eq("ops: the log shows 20 runs, then every earlier one by month, without a script (D-257, D-259)",
          (_ops_many[:_ops_many.index("<details")].count('class="id"'), _ops_many.count('class="id"'), "June 2026: 10 earlier runs" in _ops_many, "data-ops-pager" in _ops_many), (20, 30, True, False))
assert_in("ops: the sources of the check and of the list are both named when they differ (D-044)", "The list has 3 today.", _ops_many)
assert_eq("ops: no page promises a schedule (S-010)", re.findall(r"(?i)next one|next run|expected", _ops_many[_ops_many.index("<main"):_ops_many.index("</main>")]), [])
assert_eq("ops: nothing says 0 % for something that happened (D-220)", [build._share(*x) for x in ((7, 1377), (1, 2), (999, 1000), (0, 5), (1, 0))],
          ["under 1 %", "50 %", "over 99 %", "0 %", ""])
assert_eq("a duration in words", [build._took(x) for x in (59, 60, 5820, 713520, None, 0)], ["59 s", "1 min", "1 h 37 min", "198 h 12 min", "", ""])
assert_in("ops: a run without a name for its model is counted as such (D-219)", ">Not stated<", _ops_many + render_ops_page(
    [mk_run("2026-05-06-migrated", date="2026-05-06", model="unknown", model_id=None)], [], prefix="../", site_url="https://x.example/", cachebust="t", canonical="https://x.example/ops/"))
_om = _ops_many[_ops_many.index("<main"):_ops_many.index("</main>")]
assert_eq("ops: every number stands once: no ring, no tiles, no jump bar, no part for the last run (D-041 to D-043, D-221, D-222, D-260, D-261)",
          ([w for w in ("<circle", "donut", "ops-", "Jump to", "Latest run", "style=") if w in _om], _om.count("30 research runs")), ([], 1))
_empty_ops = render_ops_page([], [], prefix="../", site_url="https://x.example/", cachebust="t", canonical="https://x.example/ops/")
assert_in("ops without a run says so", "No run is on record yet.", _empty_ops)

audit_page = render_run_detail_page(
    AUDIT_RUN, {}, run_entries=[], day_pages=set(),
    site_url="https://x.example/", cachebust="t", prefix="../../",
    canonical="https://x.example/runs/2026-07-14T1308Z-audit/",
)
assert_in("audit run page shows the audit kind", "Quality audit of 14 Jul 2026 13:08</h1>", audit_page)
assert_in("run page: how the checks ended", "Clean twice", audit_page)
assert_in("audit run page renders its ad-hoc passes", "A1-verify", audit_page)
assert_true("audit run page has no synthetic S1 slot",
            "No record for this sub-agent" not in audit_page)
assert_eq("audit kind validates in the content model",
          [e for e in content_model.validate_run_record(AUDIT_RUN) if "kind" in e], [])

# {id: record} objects of the data files: their keys are data, not fields.
_DATA_MAPS = re.compile(r"(^|\.)(cves|techniques|relation_types|mentions|by|listed)$|^products$")


def data_shapes(v, path="", out=None):
    """{path of a record type: [key set of each record]} of one parsed file.
    site/data_keys.json lists the keys every record of a type had at v4.158:
    outside readers use them, so a key may be added there and none removed.
    What the file promises and what is optional: `data_key_defects`."""
    out = {} if out is None else out
    if isinstance(v, dict) and _DATA_MAPS.search(path):
        for x in v.values():
            data_shapes(x, path + "{}", out)
    elif isinstance(v, dict):
        out.setdefault(path, []).append(set(v))
        for k, x in v.items():
            data_shapes(x, f"{path}.{k}".lstrip("."), out)
    elif isinstance(v, list):
        for x in v:
            data_shapes(x, path + "[]", out)
    return out


def data_key_defects(want: dict, shapes: dict) -> list[tuple[str, str, str]]:
    """What the records in `shapes` break of site/data_keys.json (`want`), as
    (type, key, what). A key named plainly is promised: every record of its
    type has it. A key named with `?` is optional: a record may have it and
    no record must, so the type below it may be missing from a file. A type
    that names an optional key names all its keys: there a key that is neither
    promised nor optional is a defect. A type without one may gain a key."""
    out: set[tuple[str, str, str]] = set()
    for path, names in want.items():
        must = {k for k in names.split() if not k.endswith("?")}
        may = {k[:-1] for k in names.split() if k.endswith("?")}
        for rec in shapes.get(path, []):
            out |= {(path, k, "promised and missing") for k in must - rec}
            out |= {(path, k, "neither promised nor optional") for k in (rec - must - may if may else ())}
    return sorted(out)


print("== the keys of the data files: promised and optional ==")
_dk_want = {"hunts:items[]": "id detection detection_items?", "hunts:items[].detection_items[]": "telemetry text code?",
            "hunts:items[].detection_items[].code": "format origin text license?", "cves:cves{}": "id"}
_dk_item = {"telemetry", "text"}
for _name, _shapes_in, _defects in (
        ("a record without an optional key keeps the promise", {"hunts:items[]": [{"id", "detection"}]}, []),
        ("a record with it does too, and so do an item with code and one without, a block with a license and one without",
         {"hunts:items[]": [{"id", "detection"}, {"id", "detection", "detection_items"}], "hunts:items[].detection_items[]": [_dk_item, _dk_item | {"code"}],
          "hunts:items[].detection_items[].code": [{"format", "origin", "text"}, {"format", "origin", "text", "license"}]}, []),
        ("a promised key that is gone is a defect", {"hunts:items[]": [{"id", "detection_items"}]}, [("hunts:items[]", "detection", "promised and missing")]),
        ("inside an optional record a promised key is still promised",
         {"hunts:items[].detection_items[]": [{"text", "code"}], "hunts:items[].detection_items[].code": [{"format", "text", "license"}]},
         [("hunts:items[].detection_items[]", "telemetry", "promised and missing"), ("hunts:items[].detection_items[].code", "origin", "promised and missing")]),
        ("a key that is neither promised nor optional is a defect where the type names optional keys",
         {"hunts:items[]": [{"id", "detection", "sigma_file"}], "hunts:items[].detection_items[]": [_dk_item | {"pattern"}]},
         [("hunts:items[]", "sigma_file", "neither promised nor optional"), ("hunts:items[].detection_items[]", "pattern", "neither promised nor optional")]),
        ("a type that names no optional key may gain one, as it always could", {"cves:cves{}": [{"id", "cvss_version"}]}, []),
        ("a type the file does not name is not judged", {"hunts:items[].detection_items[].code.more": [{"x"}]}, [])):
    assert_eq(f"data keys: {_name}", data_key_defects(_dk_want, _shapes_in), _defects)
_dk_file = json.loads((ROOT / "site" / "data_keys.json").read_text(encoding="utf-8"))
assert_eq("site/data_keys.json: the items of a hunt record and their code are optional, so are the structured versions of a CVE row and what a product record may have, and nothing else is",
          {p: v for p, v in _dk_file.items() if "?" in v},
          {"hunts:items[]": _dk_file["hunts:items[]"], "hunts:items[].detection_items[]": "code? telemetry text", "hunts:items[].detection_items[].code": "format license? origin text",
           "entries:entries[].cves[]": "affected affected_ranges? fixed fixed_versions? id ranges_complete?",
           "entries:entries[].cves[].affected_ranges[]": "fixed? introduced last_affected? product product_id scheme?",
           "entries:products{}": "aliases? cpe? merged_into? name purl? summary? summary_source? vendor_id?"})
assert_eq("site/data_keys.json: every data file with an object at the top promises `schema`", [p for p, v in _dk_file.items() if p.endswith(":") and "schema" not in v.split()], [])
assert_in("site/data_keys.json: the hunt record names the items as optional", " detection_items? ", _dk_file["hunts:items[]"])

# ---------------------------------------------------------------------
# briefbook.json / alerts.json shapes
# ---------------------------------------------------------------------
print("== briefbook + alerts ==")
book = build_briefbook(ALL_ENTRIES, [RUN], ref_ts=REF_TS, prefix="../")
assert_eq("briefbook window_days", book["window_days"], 35)
assert_eq("briefbook generated_at", book["generated_at"], "2026-07-03T12:00:00Z")
assert_eq("briefbook carries all fixture entries", len(book["entries"]), len(ALL_ENTRIES))
be = {x["id"]: x for x in book["entries"]}[E_CRIT["id"]]
assert_true("briefbook entries carry product_keys for the watch list", isinstance(be.get("product_keys"), list))
_tl = build.briefbook_timeline(book, {e["id"]: e for e in ALL_ENTRIES})
assert_eq("timeline.json carries every entry of the briefbook", [x["id"] for x in _tl["entries"]], [x["id"] for x in book["entries"]])
assert_eq("timeline.json entries are the briefbook's without the card, plus the feed rows", sorted(_tl["entries"][0]),
          sorted((set(book["entries"][0]) - {"html", "guidance"}) | {"feed"}))
assert_true("briefbook.json itself keeps the card html", "html" in be)
assert_eq("timeline.json carries every run, id and times",
          [(r["run_id"], r["completed"]) for r in _tl["runs"]], [(r["run_id"], r["completed"]) for r in book["runs"]])
assert_eq("a briefbook update says what returned its entry", be["updates"][0]["change"],
          {"kind": None, "line": "A public PoC has now surfaced and CISA added the CVE to KEV.", "derived": True})
for field in ("id", "url", "date", "discovered_at", "kind", "priority",
              "headline", "summary", "title", "tags", "regions", "sectors",
              "entities", "cve_ids", "cve_status", "updated_at", "activity_at",
              "activity_run_id", "activity_is_update", "updates", "update_count",
              "deep_dive", "actions", "surface_hit", "verification",
              "techniques", "classification", "classification_html",
              "org_triage", "org_triage_html", "immediate_action", "html"):
    assert_true(f"briefbook entry field `{field}`", field in be)
assert_eq("no entry of the public example names the attack surface", {x["surface_hit"] for x in book["entries"]}, {False})
assert_match("`surface_hit` shows one label, attack surface", r"<span[^>]*>attack surface</span>",
             build.render_badges({"kind": "threat", "priority": "high", "surface_hit": True}, full=True))
assert_not_in("an entry without the key has no such label", "attack surface",
              build.render_badges({"kind": "threat", "priority": "high"}, full=True))
assert_true("briefbook has no retired update_of/updated_by", "update_of" not in be and "updated_by" not in be)
assert_eq("briefbook cve_ids", be["cve_ids"], ["CVE-2026-34038"])
assert_eq("briefbook cve_status union", be["cve_status"], ["exploited", "patch-available", "cisa-kev"])
assert_eq("briefbook activity is the update", (be["activity_is_update"], be["activity_run_id"], be["activity_at"]),
          (True, RUN2_ID, UPD_AT))
assert_eq("briefbook updates compact shape", be["updates"][0]["type"], "update")
assert_eq("briefbook update_count", be["update_count"], 1)
assert_eq("briefbook ordered by activity (updated entry first)",
          book["entries"][0]["id"], E_OLD["id"])
assert_in("briefbook html carries the changelog block", "entry-update--update", be["html"])
assert_in("briefbook html is the finding card", 'class="finding entry-card"', be["html"])
assert_eq("briefbook IA block", be["immediate_action"]["title"], "Patch Coolify now")
assert_eq("briefbook run count", len(book["runs"]), 1)
br = book["runs"][0]
for field in ("run_id", "url", "date", "kind", "started", "completed",
              "window_hours", "gap_hours", "model", "entries_published", "html"):
    assert_true(f"briefbook run field `{field}`", field in br)
assert_in("briefbook run html rendered", "<p>", br["html"])

alerts = build_alerts(ALL_ENTRIES, ref_ts=REF_TS, site_url="https://x.example/")
assert_true("alerts documents itself", alerts["_comment"].startswith("Notification-hook"))
assert_eq("alerts: only critical|high in window",
          sorted(a["id"] for a in alerts["alerts"]),
          sorted([E_CRIT["id"], E_HIGH["id"], E_POLICY["id"]]))
al = {a["id"]: a for a in alerts["alerts"]}
assert_eq("alerts: critical carries immediate_action",
          al[E_CRIT["id"]]["immediate_action"]["title"], "Patch Coolify now")
assert_eq("alerts: high has null immediate_action",
          al[E_HIGH["id"]]["immediate_action"], None)
assert_true("alerts URLs absolute",
            al[E_CRIT["id"]]["url"].startswith("https://x.example/entries/"))
assert_eq("alerts carry updated_at", al[E_CRIT["id"]]["updated_at"], UPD_AT)
assert_eq("alerts carry compact updates", al[E_CRIT["id"]]["updates"][0]["type"], "update")
assert_eq("alerts: never-updated entry has null updated_at", al[E_HIGH["id"]]["updated_at"], None)
assert_in("alerts comment explains activity re-entry", "updated_at", alerts["_comment"])
_g_entry = dict(E_HIGH, body=("Analysis.\n\n**Exposure:** every exposed appliance.\n\n"
                              "**Detection:** web-server logs for the crafted path.\n\n"
                              "**Defender takeaway:** patch before Monday."))
_g = build_alerts([_g_entry], ref_ts=REF_TS, site_url="https://x.example/")["alerts"][0]["guidance"]
assert_eq("alerts carry the exposure line", _g["exposure"], "Every exposed appliance.")
assert_eq("alerts carry the detection line", _g["detection"], "Web-server logs for the crafted path.")
assert_eq("alerts: no Triage line is null, never invented", _g["triage"], None)
assert_eq("alerts carry the takeaway", _g["takeaway"], "Patch before Monday.")
assert_in("alerts comment documents guidance", "guidance:{exposure", alerts["_comment"])
_g_note = dict(_g_entry, priority="notable")
assert_eq("briefbook carries the labelled lines as fields at every priority",
          build_briefbook([_g_note], [], ref_ts=REF_TS, prefix="../")["entries"][0]["guidance"], _g)
_fi = _b._entry_feed_item(dict(_g_entry, tags=["cisa-kev", "rce"]), site_url="https://x.example/")
assert_in("feed item carries the exposure line", "<strong>Exposure:</strong> Every exposed appliance.", _fi)
assert_in("feed item carries the takeaway", "<strong>Defender takeaway:</strong> Patch before Monday.", _fi)
assert_not_in("feed item invents no Triage line", "Triage:", _fi)
_cats = re.findall(r"<category>(.*?)</category>", _fi)
assert_eq("feed item categories each once", len(_cats), len(set(_cats)))
# On-call filters a feed to the critical findings by category, never by title.
_fu = {"at": "2026-07-03T10:00:00Z", "run_id": "r", "type": "update", "summary": "Now exploited."}
_many_tags = dict(_g_entry, id="2026-07-03/a", priority="critical", tags=[f"tag-{i}" for i in range(30)], updates=[_fu])
assert_eq("a feed item leads with its priority, and no tag list cuts it off", [re.findall(r"<category>(.*?)</category>", x)[0] for x in (
    _b._entry_feed_item(_many_tags, site_url="https://x.example/"), _b._update_feed_item(_many_tags, _fu, site_url="https://x.example/"))],
    ["priority:critical"] * 2)
_sig = _b.build_signal_feed([_many_tags, dict(_g_entry, id="2026-07-03/b", priority="high", updates=[])],
                            site_url="https://x.example/", ref_ts=REF_TS)[1]
_sig_items = _sig.split("<item>")[1:]
assert_eq("the category separates the critical items of the signal feed", (
    len(_sig_items), sum("<category>priority:critical</category>" in i for i in _sig_items)), (3, 2))
assert_in("the title stays the headline", f"<title>{_b._escape(_many_tags['headline'])}</title>", _sig)
_tk = _b.entry_ticket_md(dict(_g_entry, title="CVE-2026-1 Example appliance RCE", headline="Example appliance exploited",
                              priority="high", classification={"reliability": "A", "credibility": 2},
                              cves=[{"id": "CVE-2026-1", "cvss": "9.8", "status": ["exploited"], "fixed": "2.0"}],
                              techniques=["T1190"], actions=["Patch every exposed appliance to 2.0."],
                              sources=[{"url": "https://v.example/a", "publisher": "Vendor PSIRT", "date": "2026-07-01"}]),
                         "https://x.example/")
assert_true("ticket opens with priority and title", _tk.startswith("**[HIGH] CVE-2026-1 Example appliance RCE**\nExample appliance exploited\nhttps://x.example/entries/"))
assert_in("ticket carries the rating", "NATO A2", _tk)
assert_in("ticket carries the CVE line", "- CVE-2026-1 (CVSS 9.8 · exploited · fixed 2.0)", _tk)
assert_in("ticket carries the actions", "**Defender actions:**\n- Patch every exposed appliance to 2.0.", _tk)
assert_in("ticket carries the detection line", "**Detection:** Web-server logs for the crafted path.", _tk)
assert_in("ticket carries the sources", "- [Vendor PSIRT, 2026-07-01](https://v.example/a)", _tk)
assert_not_in("ticket invents no Triage line", "Triage:", _tk)
# A long reading list: the ticket keeps what the page shows open, primary
# sources first, and points at the page for the rest.
_many = [{"url": f"https://p{i}.example/a", "publisher": f"P{i}",
          "role": "primary" if i in (0, 16) else "corroborating"} for i in range(18)]
_tkl = _b.entry_ticket_md(dict(_g_entry, sources=_many), "https://x.example/")
_tk_src = _tkl.split("**Sources:**")[1]
assert_eq("long ticket lists the first sources", _tk_src.count("\n- ["), _b.TICKET_ITEMS)
assert_true("long ticket keeps a late primary source", "(https://p16.example/a)" in _tk_src)
assert_in("long ticket points at the rest", "- 13 more sources (0 primary) on the entry page: https://x.example/entries/", _tkl)
assert_true("long ticket's pointer is the sources anchor", _tkl.rstrip().endswith("#sources"))
_tks = _b.entry_ticket_md(dict(_g_entry, sources=_many[:5], techniques=[f"T10{i}" for i in range(10, 17)],
                               immediate_action={"title": "Patch every host.", "action": "Attacks\n  run."}), "https://x.example/")
assert_not_in("a short source list has no pointer", "more source", _tks)
assert_in("the immediate action is text", "**Immediate action: Patch every host.** Attacks run.\n", _tks)
assert_in("long technique lists point at the page", "T1014 and 2 more on the page", _tks)
assert_not_in("no ticket prints program output", "{'", _tks)
assert_in("an immediate action may be a plain string", "**Immediate action.** Unplug it.",
          _b.entry_ticket_md(dict(_g_entry, immediate_action="Unplug it."), "https://x.example/"))

# ---------------------------------------------------------------------
# feeds from fixture entries
# ---------------------------------------------------------------------
print("== feeds ==")
items_xml, _ts = build_items_feed(ALL_ENTRIES, site_url="https://x.example/", ref_ts=REF_TS)
assert_eq("items feed is valid XML", _xml_validate(items_xml), [])
assert_in("item title = headline", "<title>Headline coolify-rce</title>", items_xml)
assert_in("item description = summary", "Summary coolify-rce.", items_xml)
assert_in("pubDate from discovered_at", "03 Jul 2026 04:21:09", items_xml)
assert_in("category carries cve id", "<category>CVE-2026-34038</category>", items_xml)
assert_in("category carries tag", "<category>vulnerabilities</category>", items_xml)
assert_in("per-record feed item title", "<title>Update: Headline coolify-rce</title>", items_xml)
assert_in("per-record feed item guid", '<guid isPermaLink="false">https://x.example/entries/2026-07-03/coolify-rce/#update-' + UPD_AT + '</guid>', items_xml)
assert_in("per-record item pubDate = record at", "03 Jul 2026 08:00:00", items_xml)
assert_in("correction feed item", "<title>Correction: Headline old-item</title>", items_xml)
assert_eq("items feed = entries + records", items_xml.count("<item>"), len(ALL_ENTRIES) + 2)
_first_title = re.search(r"<item><title>([^<]*)</title>", items_xml).group(1)
assert_eq("newest item first is the latest record", _first_title, "Correction: Headline old-item")
sector_feeds = {f: x for f, x, _t in build_sector_feeds(ALL_ENTRIES,
                                                        site_url="https://x.example/",
                                                        ref_ts=REF_TS)}
assert_true("one sector slice emitted", len(sector_feeds) == 1)
assert_in("public-sector entry lands in its slice",
          "Headline old-item", sector_feeds["feed-public-sector.xml"])
assert_in("public-sector slice carries the correction item",
          "<title>Correction: Headline old-item</title>", sector_feeds["feed-public-sector.xml"])
assert_not_in("sector-less entry stays out of the public-sector slice",
              "Headline coolify-rce", sector_feeds["feed-public-sector.xml"])
for fname, xml in sector_feeds.items():
    errs = _xml_validate(xml)
    if errs:
        FAILURES.append(f"sector feed {fname} invalid XML: {errs}")
        print(f"  FAIL sector feed {fname} XML")
print("  ok  all sector feeds parse as XML")

# ---------------------------------------------------------------------
# entity appearance matching + sources annotation
# ---------------------------------------------------------------------
print("== entities ==")
REGISTRY = {
    "actor:testfox": {
        "key": "actor:testfox", "type": "actor", "name": "TestFox",
        "aliases": ["FOXCAT-9"], "nexus": None,
        "summary": "Fixture actor for tests.", "first_seen": "2026-06-01",
        "relations": [
            {"to": "tool:foxkit", "type": "uses",
             "source": None,  # patched below to a real fixture entry id
             "note": "fixture edge"},
        ],
    },
    "tool:foxkit": {
        "key": "tool:foxkit", "type": "tool", "name": "FoxKit",
        "aliases": [], "nexus": None,
        "summary": "Fixture tool for tests.", "first_seen": "2026-06-01",
    },
}
CVES_SEEN = {"cves": [
    {"id": "CVE-2025-0001", "first_seen": "2026-05-01", "last_seen": "2026-05-02",
     "title": "Historical CVE never re-covered", "primary_source_url": ""},
]}
SOURCES_RAW = {"sources": [
    {"id": "example-psirt", "publisher": "Example PSIRT",
     "url": "https://example.com/", "category": ["vulns"],
     "reliability": "A", "status": "active"},
]}
day_pages = set(days)
REGISTRY["actor:testfox"]["relations"][0]["source"] = E_HIGH["id"]
ents, matched = build_entities(REGISTRY, ALL_ENTRIES, CVES_SEEN, SOURCES_RAW, day_pages)
by_key = {e["key"]: e for e in ents}
fox = by_key["actor:testfox"]
assert_eq("explicit key + alias mention both match",
          sorted(a["entry_id"] for a in fox["appearances"]),
          sorted([E_HIGH["id"], E_NOTE["id"]]))
assert_eq("registry first_seen backfills first_covered", fox["first_covered"], "2026-06-01")
assert_true("cve entity from entry cves[]", "CVE-2026-34038" in by_key)
assert_eq("cve entity appearance count",
          len(by_key["CVE-2026-34038"]["appearances"]), 1)
assert_true("historical cves_seen id becomes an entity", "CVE-2025-0001" in by_key)
assert_eq("historical cve keeps its dates",
          by_key["CVE-2025-0001"]["first_covered"], "2026-05-01")
assert_true("citations resolve to curated source ids",
            any(c.get("source_id") == "example-psirt"
                for c in by_key["CVE-2026-34038"]["citations"]))
co = compute_related_entities(ents, matched)
assert_true("co-occurrence links actor to nothing (no shared entries)",
            fox["related_entities"] == [] or isinstance(fox["related_entities"], list))
foxkit = by_key["tool:foxkit"]
fox_rel = [r for r in fox["relation_rows"] if r["key"] == "tool:foxkit"]
kit_rel = [r for r in foxkit["relation_rows"] if r["key"] == "actor:testfox"]
assert_true("typed relation renders on the subject", fox_rel and fox_rel[0]["label"] == "uses")
assert_true("typed relation renders inversely on the object",
            kit_rel and kit_rel[0]["label"] == "used by")
assert_eq("relation row carries its source entry", fox_rel[0]["source"], E_HIGH["id"])

graph = build_graph_payload(ents, matched, co, generated_at="2026-07-03T00:00:00Z")
g_nodes = {n["id"]: n for n in graph["nodes"]}
assert_true("graph carries entity nodes", "actor:testfox" in g_nodes and "tool:foxkit" in g_nodes)
rel_edges = [e for e in graph["edges"] if e["kind"] == "relation"]
assert_true("graph carries the curated typed edge",
            any(e["source"] == "actor:testfox" and e["target"] == "tool:foxkit"
                and e["type"] == "uses" and e["entry"] == E_HIGH["id"] for e in rel_edges))
cve_edges = [e for e in graph["edges"] if e["kind"] == "cve"]
assert_true("graph derives entity-CVE edges from shared entries",
            any(e["target"] == "CVE-2026-34038" for e in cve_edges))
assert_true("connected CVE becomes a graph node", "CVE-2026-34038" in g_nodes)
assert_true("unconnected historical CVE stays out of the graph",
            "CVE-2025-0001" not in g_nodes)
assert_true("relation vocabulary ships in the payload",
            graph["relation_types"].get("uses", {}).get("inverse") == "used by")

# Derived-edge evidence gate: annual-report roundups reference many
# unrelated entities — they must never create co-occurrence edges.
# Curated relations are unaffected.
E_ROUNDUP_A = mk_entry(
    "annual-roundup-fixture", kind="annual-report", priority="notable",
    ts="2026-07-03T10:00:00Z",
    entities=["actor:testfox", "tool:foxkit"],
)
ents2, matched2 = build_entities(
    REGISTRY, ALL_ENTRIES + [E_ROUNDUP_A],
    CVES_SEEN, SOURCES_RAW, day_pages)
co2 = compute_related_entities(ents2, matched2)
fox2 = {e["key"]: e for e in ents2}["actor:testfox"]
assert_true("annual-report entries create no co-occurrence",
            co2.get("actor:testfox", {}).get("tool:foxkit", 0) == 0
            and not any(r["key"] == "tool:foxkit" for r in fox2["related_entities"]))
build._ENTITY_ELSEWHERE[graph["nodes"][0]["id"]] = "entities/#somewhere"
_gn = build_graph_payload(ents, matched, co, generated_at="2026-07-03T00:00:00Z")["nodes"]
build._ENTITY_ELSEWHERE.clear()
assert_eq("a node of the graph without a page says where its name stands", [n["at"] for n in _gn if "at" in n], ["entities/#somewhere"])
graph2 = build_graph_payload(ents2, matched2, co2, generated_at="2026-07-03T00:00:00Z")
assert_true("no derived graph edge from roundup-only co-occurrence",
            not any(e["kind"] == "co-occurrence"
                    and {e["source"], e["target"]} == {"actor:testfox", "tool:foxkit"}
                    for e in graph2["edges"]))
assert_true("curated typed edge survives the derived-edge gate",
            any(e["kind"] == "relation"
                and {e["source"], e["target"]} == {"actor:testfox", "tool:foxkit"}
                for e in graph2["edges"]))

# Ambiguous labels: an entity named with an ordinary word ("fingerprint")
# or carrying another product's name as an alias ("Falcon") attaches ONLY
# through an explicit entities[] key, never through prose that happens to
# use the word. Its other labels keep phrase-matching.
_AMB_REG = {
    "actor:fingerprint": {
        "key": "actor:fingerprint", "type": "actor", "name": "fingerprint",
        "aliases": [], "ambiguous_labels": ["fingerprint"], "nexus": None,
        "summary": "Fixture actor named with an ordinary word.",
        "first_seen": "2026-06-01",
    },
    "actor:unc9999": {
        "key": "actor:unc9999", "type": "actor", "name": "UNC9999",
        "aliases": ["BlackFixture", "Falcon"], "ambiguous_labels": ["falcon"],
        "nexus": None, "summary": "Fixture actor with a product-name alias.",
        "first_seen": "2026-06-01",
    },
}
_e_tls = mk_entry("tls-fingerprint-fixture",
                  body="The loader mimics a browser TLS fingerprint. Fingerprint "
                       "randomisation defeats JA4 matching.")
_e_keyed = mk_entry("fingerprint-keyed-fixture", entities=["actor:fingerprint"],
                    body="The actor behind the breach calls itself fingerprint.")
_e_falcon = mk_entry("falcon-fixture",
                     body="The driver kills the CrowdStrike Falcon sensor.")
_e_black = mk_entry("blackfixture-fixture",
                    body="BlackFixture ran the vishing wave.")
_amb_ents, _amb_m = build_entities(_AMB_REG, [_e_tls, _e_keyed, _e_falcon, _e_black],
                                   CVES_SEEN, SOURCES_RAW, day_pages)
assert_eq("ambiguous name never phrase-matches, explicit key still attaches",
          [e["id"] for e in _amb_m.get("actor:fingerprint", [])], [_e_keyed["id"]])
assert_eq("ambiguous alias blocked case-insensitively, other alias still matches",
          [e["id"] for e in _amb_m.get("actor:unc9999", [])], [_e_black["id"]])
assert_eq("prose_match_labels drops only the ambiguous labels",
          content_model.prose_match_labels(_AMB_REG["actor:unc9999"]),
          ["UNC9999", "BlackFixture"])
assert_eq("ambiguous_labels that are the record's own labels validate",
          content_model.validate_registry(_AMB_REG), [])
_bad_amb = copy.deepcopy(_AMB_REG)
_bad_amb["actor:unc9999"]["ambiguous_labels"] = ["Pink"]
assert_true("ambiguous_labels naming a foreign label FAILs",
            any("ambiguous_labels value 'Pink'" in err
                for err in content_model.validate_registry(_bad_amb)))
_bad_amb["actor:unc9999"]["ambiguous_labels"] = "Falcon"
assert_true("ambiguous_labels must be a list",
            any("ambiguous_labels must be a list" in err
                for err in content_model.validate_registry(_bad_amb)))

# Subject vs mention: an entry that keys the entity is ABOUT it; one that
# only names it in prose is a mention. Mentions stay on the timeline
# (flagged) but never feed the TTP profile, pivots or action items.
_e_unc_about = mk_entry(
    "unc9999-about-fixture", entities=["actor:unc9999"], techniques=["T1190"],
    actions=["Reset the helpdesk MFA enrolment flow for every account the vishing wave touched."],
    body="UNC9999 exploits the edge appliance.\n\n"
         "**Defender takeaway:** the edge appliance is the entry point, so patch it first.\n\n"
         "**Triage:** a scanner run from the vulnerability-management range is the benign lookalike.\n\n"
         "## Update — 2026-07-04T05:00:00Z\n\n"
         "A second wave.\n\n**Defender takeaway:** the second wave reuses the same access.")
_e_unc_mention = mk_entry(
    "unc9999-mention-fixture", techniques=["T1566"],
    body="A phishing kit unrelated to BlackFixture beyond one shared lure.")
_sm_ents, _sm_m = build_entities(_AMB_REG, [_e_unc_about, _e_unc_mention],
                                 CVES_SEEN, SOURCES_RAW, day_pages)
_unc = {e["key"]: e for e in _sm_ents}["actor:unc9999"]
assert_eq("both the subject and the mention entry attach",
          sorted(e["id"] for e in _sm_m["actor:unc9999"]),
          sorted([_e_unc_about["id"], _e_unc_mention["id"]]))
assert_eq("only the subject entry is a subject",
          _unc["subject_entry_ids"], [_e_unc_about["id"]])
assert_eq("appearance flags the mention",
          {a["entry_id"]: a["mention"] for a in _unc["appearances"]},
          {_e_unc_about["id"]: False, _e_unc_mention["id"]: True})
if build.ATTACK_TECHNIQUES:
    assert_eq("TTP profile comes from subject entries only",
              sorted(_unc["techniques"]), ["T1190"])

# A CVE an entry names in prose without listing it in cves[] gets a mention
# row on its timeline, outside the subject set, the aggregates and the graph.
_e_cve_about = mk_entry("cve-subject-fixture", cves=[{"id": "CVE-2026-1111", "status": ["patch-available"]}],
                        body="The flaw follows CVE-2017-11882 in the same component.")
_e_cve_named = mk_entry("cve-named-fixture", day="2026-07-04", ts="2026-07-04T04:00:00Z",
                        body="A kit chains CVE-2026-1111 with CVE-2026-11112 for access.")
_e_cve_longer = mk_entry("cve-longer-fixture", day="2026-07-05", ts="2026-07-05T04:00:00Z",
                         body="Only CVE-2026-11112 and XCVE-2026-1111 appear here.")
_cm_seen = {"cves": [{"id": "CVE-2017-11882", "title": "Equation Editor", "first_seen": "2026-07-03"}]}
_cm_ents, _cm_m = build_entities({}, [_e_cve_about, _e_cve_named, _e_cve_longer],
                                 _cm_seen, SOURCES_RAW, day_pages)
_cm = {e["key"]: e for e in _cm_ents}
assert_eq("a listed CVE keeps its subject entry only",
          [e["id"] for e in _cm_m["CVE-2026-1111"]], [_e_cve_about["id"]])
assert_eq("the listed CVE's timeline adds the entry that names it as a mention",
          {a["entry_id"]: a["mention"] for a in _cm["CVE-2026-1111"]["appearances"]},
          {_e_cve_about["id"]: False, _e_cve_named["id"]: True})
assert_eq("the listed CVE's entry count stays the subject count", _cm["CVE-2026-1111"]["entry_count"], 1)
assert_eq("a CVE on file only named in prose shows that entry as a mention",
          [(a["entry_id"], a["mention"]) for a in _cm["CVE-2017-11882"]["appearances"]],
          [(_e_cve_about["id"], True)])
assert_eq("a prose-only CVE has no subject entry", _cm["CVE-2017-11882"]["entry_count"], 0)
assert_true("a longer or prefixed id is not a mention",
            _e_cve_longer["id"] not in {a["entry_id"] for a in _cm["CVE-2026-1111"]["appearances"]})

_ins = build.entry_insights(_e_unc_about)
assert_eq("takeaway lifted from the main analysis, capitalised",
          _ins["takeaway"], "The edge appliance is the entry point, so patch it first.")
assert_true("triage lifted from the main analysis",
            _ins["triage"].startswith("A scanner run"))
assert_eq("newest update section's takeaway kept separately",
          (_ins["update_takeaway"] or {}).get("at"), "2026-07-04T05:00:00Z")
assert_eq("labelled list block is carried with its intro",
          reader_view.labelled_runs("**Detection concepts.** Hunt for:\n\n- one\n- two")[1][0]["md"],
          "Hunt for:\n\n- one\n- two")

_unc_page = build.render_entity_page(
    _unc, matching_entries=_sm_m["actor:unc9999"], registry=_AMB_REG,
    site_url="https://x.example/", cachebust="t", prefix="../../",
    canonical="https://x.example/entities/actor%3Aunc9999/")
_unc_main = _unc_page.split("</head>")[-1]
assert_eq("an entity page has one heading for its tasks, whatever its type", _unc_main.count(">Do now</h2>"), 1 if any(build.entry_tasks(e) for e in _sm_m["actor:unc9999"] if e["id"] in _unc["subject_entry_ids"]) else 0)
assert_in("entity page renders the defender takeaway",
          "The edge appliance is the entry point", _unc_main)
assert_in("an entity page with entries is indexable",
          '<meta name="robots" content="index, follow', _unc_page)
_little = {"key": "tool:x", "type": "tool", "title": "X Tool", "summary": "", "subject_entry_ids": ["2026-07-03/coolify-rce"]}
assert_eq("the page of a name that says no more than its one finding is not for a search result, any other word on it is enough",
          [build.says_little(_little | m, [E_CRIT]) for m in ({}, {"summary": "X tool."}, {"subject_entry_ids": []}, {"summary": "Loads other tools."}, {"techniques": {"T1190": ["x"]}},
                                                              {"related_entities": [{"key": "actor:y"}]}, {"type": "cve", "key": "CVE-2026-1"})], [True] * 3 + [False] * 4)
build._LITTLE_TO_SAY.add("entities/tool%3Ax/")
assert_eq("the head of the page and the sitemap ask the same question", (build.for_search("entities/tool%3Ax/"), build.for_search("entities/tool%3Ay/"),
          'content="noindex, follow"' in build.render_entity_page(_little, matching_entries=[E_CRIT], registry={}, site_url="https://x.example/", cachebust="t",
                                                                 prefix="../../", canonical="https://x.example/entities/tool%3Ax/")), (False, True, True))
build._LITTLE_TO_SAY.clear()
assert_in("bold in the note of a rating is bold, and never two stars (D-278)", "<strong>Contradiction:</strong> 8.1 &lt;9.8",
          build.render_rating(dict(E_CRIT, sourcing_note="Scores differ. **Contradiction:** 8.1 <9.8"), prefix=""))
assert_match("an entry that only names the entity waits in the mentions list",
             r'One finding names [^<]+ in passing:</p><ul class="names"><li><a href="', _unc_main)
_PARTS = ["Do now", "Facts", "Fix per finding", "What was decided", "Findings", "Guidance", "Techniques", "Connections", "Sources", "Record"]


def _heads(markup):
    return re.findall(r"<h2[^>]*>([^<]+?)\s*(?:<[^/]|</h2>)", markup[markup.index("<main"):markup.index("</main>")])


assert_eq("every type of page has its parts in one order", _heads(_unc_page), [x for x in _PARTS if x in _heads(_unc_page)])
assert_true("facts, findings, guidance, connections and sources stand on an actor page", {"Facts", "Findings", "Guidance", "Sources"} <= set(_heads(_unc_page)))
_cpage = lambda ent, ents: build.render_entity_page(  # noqa: E731
    ent, matching_entries=ents, registry={}, site_url="https://x.example/", cachebust="t", prefix="../../",
    canonical="https://x.example/entities/x/").split("<!-- Path prefix")[-1]
_c1 = dict({e["key"]: e for e in build_entities({}, [E_CRIT], {"cves": []}, {"sources": []}, set())[0]}["CVE-2026-34038"],
           title="Coolify, " + "a very long description of the flaw " * 14)
_cp = _cpage(_c1, [E_CRIT])
assert_match("a CVE page is headed by its id", r'<h1 class="title"><span class="nb">CVE-2026-34038</span>', _cp)
assert_in("its long description waits in a fold", ">Full description</summary>", _cp)
assert_in("a CVE page leads back to the list", '<nav class="crumbs" aria-label="Breadcrumb"><a href="../../vulnerabilities/">Vulnerabilities</a></nav>', _cp)
assert_match("a CVE page lights Vulnerabilities in the menu", r'<a href="../../vulnerabilities/" aria-current="page">', _cp)
_eo = [_cp.find(x) for x in ('id="do-now"', ">Facts</h2>", 'id="findings"')]
assert_true("a CVE page starts with what to do", -1 not in _eo and _eo == sorted(_eo))
_cp = _cpage(dict(_c1, appearances=[]), [])
for _w in ("No report on file", "No fix on file", "No score on file"):
    assert_in(f"a CVE without a finding still says: {_w}", _w, _cp)
_pr = {"key": "product:acme-gateway", "type": "product", "title": "Acme Gateway", "appearances": []}
_round = mk_entry("round", title="Monthly round-up", affected_products=["Other", "Acme Gateway"], actions=["Patch other."])
_own = mk_entry("own", title="Acme Gateway flaw", affected_products=["Acme Gateway"], actions=["Patch Acme."])
assert_eq("a product page takes tasks only from findings about the product",
          ["Patch other." in build.render_entity_tasks(_pr, [_round, _own], prefix=""),
           "Patch Acme." in build.render_entity_tasks(_pr, [_round, _own], prefix="")], [False, True])
assert_match("guidance names the finding it comes from", r'id="guidance".*From <a href="../../entries/', _unc_main.replace("\n", " "))
_many_e = [mk_entry(f"m{i}", ts=f"2026-07-0{i}T04:00:00Z", entities=["actor:many"]) for i in range(1, 10)]
_mh = build.render_entity_findings({"key": "actor:many", "type": "actor", "title": "Many", "appearances": []},
                                   _many_e, prefix="../../", empty_text="None.")
assert_eq("every finding renders once, the last changed first, the older ones folded",
          (_mh.count("data-entry-id="), _mh.index("Headline m9") < _mh.index("3 older findings") < _mh.index("Headline m3")), (9, True))
assert_eq("each row of an entity page shows its priority and a date with its year", (len(re.findall(r'<h3 class="row-t">(?:<span[^>]*>)?(?:Critical|High|Notable|Routine)', _mh)), len(re.findall(r'<time[^>]*>\d Jul 2026', _mh))), (9, 9))
_chg = mk_entry("chg", ts="2026-07-01T04:00:00Z", updates=[{"at": "2026-07-05T04:00:00Z", "type": "correction", "run_id": "r", "summary": "A word."}])
_efind = lambda e: build.render_entity_findings({"key": "actor:x", "type": "actor", "title": "X", "appearances": []}, [e], prefix="", empty_text="")  # noqa: E731
assert_match("a correction is no news: the date stays the day of the finding (S-004)", r'<span class="when">(?:One source, )?<time[^>]*>1 Jul 2026', _efind(_chg))
assert_match("an update is, and the row says that the date is a change", r'[Cc]hanged <time[^>]*>5 Jul 2026', _efind(dict(_chg, updates=[dict(_chg["updates"][0], type="update")])))
assert_in("an entity without a finding says so", "None.", build.render_entity_findings(
    {"key": "actor:x", "type": "actor", "title": "X", "appearances": []}, [], prefix="", empty_text="None."))
if build.ATTACK_TECHNIQUES:
    assert_match("techniques stand open on an actor page", r'<section[^>]* id="attack"', _unc_main)
assert_not_in("mention entry's technique stays off the page",
              "T1566", _unc_main.split('id="attack"')[0])

print("== entity pages: what stands where, what leads on ==")
_LONG = "Tell the helpdesk " + "and every other team that answers calls " * 12 + "before Friday."
_ea = mk_entry("ea", ts="2026-07-02T04:00:00Z", headline="A gateway is attacked", entities=["actor:many", "product:gate"], tags=["patch-available", "rce"], actions=[_LONG], techniques=["T1190"],
               cves=[{"id": "CVE-2026-71", "status": ["exploited"]}, {"id": "CVE-2026-72", "status": []}], affected_products=["Gate 9"])
_ereg = {"actor:many": {"key": "actor:many", "name": "Many", "type": "actor", "aliases": ["Many", "Lots"], "relations": [{"to": "product:gate", "type": "targets", "source": "2026-07-02/ea", "note": "the edge rests on a claim"}]},
         "product:gate": {"key": "product:gate", "name": "Gate", "type": "product"}, "product:old-gate": {"key": "product:old-gate", "name": "Old Gate", "type": "product", "merged_into": "product:gate"},
         "policy:none": {"key": "policy:none", "name": "No <finding>", "type": "policy", "summary": "A law that no finding is about."}}
_ents, _em = build_entities(_ereg, [_ea], {"cves": []}, {"sources": []}, set())
build.compute_related_entities(_ents, _em)
_ek = {e["key"]: e for e in _ents}
_epg = lambda key, **kw: build.render_entity_page(_ek[key], matching_entries=_em.get(key, []), entries_by_id={_ea["id"]: _ea}, registry=_ereg, site_url="https://x.example/", cachebust="t",  # noqa: E731
                                                  prefix="../../", canonical="https://x.example/entities/x/", **kw)
_ep = _epg("actor:many")
_em_main = _ep[_ep.index("<main"):_ep.index("</main>")]
assert_in("a task stands whole (D-172)", _LONG, _em_main)
assert_true("a connection names the finding that states it, never the note of the registry (D-174, D-176)", ">A gateway is attacked</a>" in _em_main[_em_main.index('id="connections"'):] and "rests on a claim" not in _em_main)
assert_true("topics have their names (D-165)", ">Fix available</a>" in _em_main and ">patch-available<" not in _em_main)
assert_match("the other names leave out the one of the page (D-183)", r"<p>Also known as Lots</p>", _em_main)
assert_true("they stand above the findings, where an analyst looks first", _em_main.index("Also known as") < _em_main.index('id="findings"'))
assert_in("exploited CVEs stand apart", "Exploited CVEs</dt><dd><a", _em_main)
assert_eq("a CVE page says nothing of the other CVEs of its finding (D-037)", ["1 of 2" in _epg(c) for c in ("CVE-2026-71", "CVE-2026-72")], [False, False])
assert_match("a product page describes more than its name (D-075)", r'name="description" content="Gate: 1 finding, 1 exploited CVE. Newest: A gateway is attacked', _epg("product:gate"))
assert_eq("each part has one heading of its own", [k for k in ("actor:many", "product:gate", "CVE-2026-71") if len(set(_heads(_epg(k)))) != len(_heads(_epg(k)))], [])
assert_eq("a record without a finding is linked where it stands (D-080, D-187, D-188)", [build.entity_elsewhere(_ek[k]) for k in ("actor:many", "product:gate", "CVE-2026-71", "product:old-gate", "policy:none")],
          ["", "", "", "entities/product%3Agate/", "entities/#policy:none"])
assert_eq("a CVE that is only named is linked to its row, a dropped one has a page", [build.entity_elsewhere({"key": "CVE-2026-9", "type": "cve", "appearances": [{"mention": True}]}, t) for t in (None, {"state": "named"}, {"state": "dropped"})],
          ["vulnerabilities/?q=CVE-2026-9"] * 2 + [""])
_li = build.render_entities_index_page(_ents, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/entities/")
_lm = _li[_li.index("<main"):_li.index("</main>")]
assert_eq("the list holds the names with a finding, no CVE and no merged record (D-170)", re.findall(r'href="\.\./entities/([^"/]+)/">', _lm.split('id="rest"')[0]), ["actor%3Amany", "product%3Agate"])
assert_match("a name without a finding waits below with its own anchor", r'<li id="policy:none"><b>No &lt;finding&gt;</b>', _lm)
assert_true("a merged record is found by its old name", "product:old-gate" in _lm and "Old Gate" in _lm)
assert_not_in("nothing is called changed that did not change (D-171)", "changed", _lm.lower())
assert_eq("chips are buttons that say whether they are on", (_lm.count('data-filter-chip="entity-type"'), _lm.count('aria-pressed="true"')), (3, 1))
assert_true("app.js finds the table, its field and its count", all(x in _lm for x in ('<table data-filter-table="entities" data-page-size="100"', 'data-filter-input="entities"', 'data-list-count="entities"')))
_SRCX = {"id": "s1", "publisher": "Lab & Co", "url": "https://lab.example/", "reliability": "B", "status": "candidate", "category": ["research"], "language": ["en"], "last_successful_fetch": "2026-07-01",
         "notes": "Independent lab with its own telemetry (added 2026-05-08).. | 2026-07-01 FETCH with the bridge.", "entry_refs": [{"id": "2026-07-02/ea", "title": "A gateway is attacked", "date": "2026-07-02"}], "appearances": ["2026-07-02"]}
_sp1 = build.render_source_page(_SRCX, site_url="https://x.example/", cachebust="t", prefix="../../", canonical="https://x.example/sources/s1/")
_spm = _sp1[_sp1.index("<main"):_sp1.index("</main>")]
assert_true("a source page says what the source is in a sentence with one full stop (D-215)", "<p>Independent lab with its own telemetry.</p>" in _spm and ".." not in re.sub(r'"[^"]*"', "", _spm))
assert_not_in("the notes of the agents stay off it (D-214)", "bridge", _spm)
assert_eq("its number of findings stands once (D-213)", len(re.findall(r"\b1 finding\b", re.sub(r"<[^>]+>", " ", _spm))), 1)
assert_in("it stays out of search engines (D-078)", 'content="noindex, follow"', _sp1)
assert_eq("a sentence about reading the source is no description", [build._source_about({"notes": n}) for n in ("RSS feed answers 403 to curl.", "2026-07-01 audit: fine", "", None)], [""] * 4)
_sl = build.render_source_list_page([_SRCX, dict(_SRCX, id="s2", publisher="Agency", reliability="A", status="active", entry_refs=[], appearances=[])], site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/sources/")
_slm = _sl[_sl.index("<main"):_sl.index("</main>")]
assert_true("a rating is a letter with its words and has no colour (D-211)", ">B, usually reliable</td>" in _slm and "badge" not in _slm)
assert_true("the status is explained where the page links it (D-212)", 'href="#status"' in _slm and 'id="status"' in _slm and build.SOURCE_STATUS["candidate"] in _slm)
assert_eq("a source nobody cited says so", _slm.count(">Never</td>"), 1)
for _what, _m in (("an entity page", _em_main), ("a CVE page", _epg("CVE-2026-71")), ("the entity list", _lm), ("a source", _spm), ("the source list", _slm)):
    assert_eq(f"{_what} has no block inside a span and no inline style (D-116)", re.findall(r"<span[^>]*><(?:div|p|ul|table)\b| style=", _m), [])

src = annotate_sources(SOURCES_RAW, ALL_ENTRIES)["sources"][0]
assert_true("source appearances carry dates", "2026-07-03" in src["appearances"])
assert_true("source entry_refs carry entry ids",
            any(r["id"] == E_CRIT["id"] for r in src["entry_refs"]))

# The CVE record page is never counted as a source, whatever its spelling, and
# is named for what it is wherever the sources are listed (docs/adr/0055).
_REC = "https://www.cve.org/CVERecord?id=CVE-2026-1"
for _u in (_REC, "https://www.cve.org/cverecord?id=CVE-2026-1", "https://www.cve.org/%43VERecord?id=CVE-2026-1",
           "http://cve.org/CVERecord/?id=CVE-2026-1#x", "HTTPS://WWW.CVE.ORG/CVERecord?id=CVE-2026-1&lang=en",
           "https://www.cve.org//CVERecord?id=CVE-2026-1", "https://www.cve.org/#/CVERecord?id=CVE-2026-1"):
    assert_true(f"a CVE record page: {_u}", content_model.is_cve_record(_u))
for _u in ("https://www.cve.org/Media/News/item/1", "https://notcve.org/CVERecord?id=CVE-2026-1", "", None, "https://[bad/",
           "https://v.example/CVERecord?id=CVE-2026-1", "https://nvd.nist.gov/vuln/detail/CVE-2026-1"):
    assert_true(f"no CVE record page: {_u}", not content_model.is_cve_record(_u))
_adv = {"url": "https://example.com/advisory", "publisher": "Acme", "date": "2026-07-02", "role": "primary"}
# The vendor is also the numbering authority here, so both rows carry its name.
_E_REC = mk_entry("rec", body="Text.", verification="", cves=[{"id": "CVE-2026-1", "status": ["patch-available"]}], sources=[
    _adv, {"url": _REC, "publisher": "Acme", "date": "2026-07-03", "role": "corroborating"}])
_MARK = "CVE record, fix data"
_rp = _page(_E_REC)
assert_in("the count of the sources leaves the CVE record out", "<summary>1 source cited, 1 primary</summary>", _rp)
assert_match("and so does the rating", r'href="#rating">[^<]*[Oo]ne source</a>', _rp)
assert_in("the list keeps the link, its number and its mark",
          f'<li><a href="{_REC}" target="_blank" rel="noopener noreferrer">2. Acme</a> '
          f'<span class="muted">{_MARK}, <time datetime="2026-07-03">3 Jul 2026</time></span></li>', _rp)
assert_eq("one source beside the record is no second source", build._verif_meta(_E_REC), ("p-warn", "single-source"))
_rl = build.render_source_line(_E_REC)
assert_in("the card row names the record beside the advisory of the same publisher", f">Acme ({_MARK})</a>", _rl)
assert_in("and keeps the advisory", ">Acme</a>", _rl)
_rb = build_briefbook([_E_REC], [], ref_ts=REF_TS, prefix="../")["entries"][0]
assert_eq("briefbook counts the advisory alone", (_rb["source_count"], _rb["verification_label"]), (1, "single-source"))
assert_eq("and lists the record with a note", _rb["sources_min"],
          [{"publisher": "Acme", "url": _adv["url"]}, {"publisher": "Acme", "url": _REC, "note": _MARK}])
_rt = build.entry_ticket_md(dict(_E_REC, sources=[_E_REC["sources"][1]] + [dict(_adv, url=f"https://p{i}.example/") for i in range(7)]),
                            "https://x.example/").split("**Sources:**")[1]
assert_in("the ticket marks the record", f"]({_REC}) ({_MARK})", _rt)
assert_eq("which takes no source's place", _rt.count("(https://p"), build.TICKET_ITEMS)
assert_in("nor counts among the rest", f"{7 - build.TICKET_ITEMS} more source", _rt)
_rs = annotate_sources({"sources": [{"id": "cve", "publisher": "CVE", "url": "https://www.cve.org/"}]}, [_E_REC])["sources"][0]
assert_eq("a record is no citation of a catalogue source", (_rs["appearances"], _rs["entry_refs"]), ([], []))
_re = {e["key"]: e for e in build_entities({}, [_E_REC], {"cves": [
    {"id": "CVE-2026-1", "primary_source_url": "https://www.cve.org/"}]}, SOURCES_RAW, set())[0]}["CVE-2026-1"]
assert_eq("the CVE page ranks the hosts without it", _re["source_distribution"], {"example.com": 1})
_rc = _cpage(_re, [_E_REC])
assert_in("its cited sources are counted without it", '>1 source and 1 CVE record</summary>', _rc)
_rc_li = next(x for x in _rc[_rc.index('id="sources"'):].split("<li>") if _REC in x)
assert_in("and list it with its mark", _MARK, _rc_li)
assert_not_in("never as primary", "primary", _rc_li)
_gh_prefixes = build._source_prefix_index({"sources": [
    {"id": "gh-research", "url": "https://github.com/acme/research/tree/main/reports"}]})
assert_true("a shared host falls back only on the same owner",
            build._resolve_source_id(_gh_prefixes, "github.com", "github.com/acme/other/")
            == "gh-research")
_cisa_prefixes = build._source_prefix_index({"sources": [
    {"id": "kev", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"},
    {"id": "advisories", "url": "https://www.cisa.gov/news-events/cybersecurity-advisories"},
    {"id": "news", "url": "https://www.cisa.gov/news-events/news"}]})
assert_true("a host fallback picks the source sharing the most path",
            build._resolve_source_id(_cisa_prefixes, "cisa.gov",
                                     "cisa.gov/news-events/alerts/2026/12/01/")
            in ("advisories", "news"))
assert_true("another owner's repository on a shared host is no citation of the source",
            build._resolve_source_id(_gh_prefixes, "github.com", "github.com/php/php-src/") is None)


# ---------------------------------------------------------------------
# Umami / CSP consistency
# ---------------------------------------------------------------------
# The tracker POSTs its pageview beacon to UMAMI_BEACON_HOST/api/send. If the CSP connect-src omits the beacon host
# (or re-lists a retired one), the browser silently blocks every beacon and
# analytics record nothing while the script appears to load fine. This is
# exactly the 2026-06-20 regression — it shipped from the first commit
# because nothing tied the CSP to the loader's real beacon endpoint.
print("== umami CSP ==")
if build.ANALYTICS_ENABLED:
    _snip = build.umami_snippet(pfx="../../", cachebust="abc")
    _want_src = (f'src="../../assets/vendor/{build.UMAMI_SCRIPT_FILE}?v=abc"' if build.UMAMI_SCRIPT_FILE
                 else f'src="{build.UMAMI_SCRIPT_HOST}/script.js"')
    assert_in("snippet loads the script from the configured place", _want_src, _snip)
    if build.UMAMI_SCRIPT_FILE:
        _js = (SITE / "assets" / "vendor" / build.UMAMI_SCRIPT_FILE).read_bytes()
        assert_eq("a self-hosted script carries the hash of the committed file, and names its collector",
                  re.findall(r'integrity="([^"]*)" crossorigin="anonymous" data-host-url="([^"]*)"', _snip),
                  [("sha384-" + base64.b64encode(hashlib.sha384(_js).digest()).decode(), build.UMAMI_BEACON_HOST)])
        assert_true("the file reads that attribute and posts to its /api/send", b'"host-url"' in _js and b"/api/send" in _js)
        assert_eq("it sends with fetch alone, to that one address, and loads no other code",
                  (_js.count(b"fetch("), [w for w in (b"XMLHttpRequest", b"sendBeacon", b"WebSocket", b"eval(", b"Function(",
                                                      b"createElement", b"importScripts", b"document.cookie") if w in _js]), (2, []))
        assert_match("no other host can run code", r"script-src 'self';", build.CSP_META)
        assert_not_in("nor does the CSP name the host the file came from", build.UMAMI_SCRIPT_HOST, build.CSP_META)
        assert_true("its licence ships with it", "MIT License" in (SITE / "assets" / "vendor" / "umami.LICENSE.txt").read_text(encoding="utf-8"))
        try:
            build.vendor_integrity("unpinned.js")
            assert_true("a file without a pinned hash stops the build", False)
        except SystemExit as _exc:
            assert_in("a file without a pinned hash stops the build", "no sha384 line for unpinned.js", str(_exc))
    else:
        assert_in("CSP permits the script host", build.UMAMI_SCRIPT_HOST, build.CSP_META)
    assert_in("CSP connect-src permits the beacon host", build.UMAMI_BEACON_HOST, build.CSP_META)
    assert_match(
        "beacon host is inside connect-src (not some other directive)",
        r"connect-src[^;]*" + re.escape(build.UMAMI_BEACON_HOST),
        build.CSP_META,
    )
else:
    # analytics.provider "none" — the off switch must strip every
    # third-party origin from both the snippet and the CSP.
    assert_eq("analytics off: snippet empty", build.umami_snippet(pfx="", cachebust=""), "")
    assert_not_in("analytics off: no umami host in CSP", "umami", build.CSP_META)
    assert_match(
        "analytics off: connect-src is first-party only",
        r"connect-src 'self';",
        build.CSP_META,
    )


# Everything a page may load, by name. A new source is a decision: it changes this line.
print("== the policy of a page ==")
_policy = dict(x.strip().split(" ", 1) for x in re.search(r'content="([^"]*)"', build.CSP_META)[1].split(";") if " " in x.strip())
# An instance that does not serve the tracker itself allows the host it comes from.
_loader = f" {build.UMAMI_SCRIPT_HOST}" if build.ANALYTICS_ENABLED and not build.UMAMI_SCRIPT_FILE else ""
assert_eq("a page loads its own files, sends to the collector, and nothing else", _policy, {
    "default-src": "'none'", "script-src": "'self'" + _loader,
    "style-src": "'self'", "img-src": "'self' data:", "font-src": "'self'", "manifest-src": "'self'",
    "connect-src": f"'self'{_loader} {build.UMAMI_BEACON_HOST}" if build.ANALYTICS_ENABLED else "'self'",
    "object-src": "'none'", "base-uri": "'none'", "form-action": "'none'"})
assert_true("the policy stands before the first thing a page loads", (lambda p: 0 < p.index("Content-Security-Policy") < min(
    p.index(x) for x in ("<link rel=\"stylesheet", "<script")))(build.base_template(title="t", description="d", body="", cachebust="a", site_url="https://x.example/", canonical="https://x.example/")))
for _name_js in ("app.js", "vulns.js"):
    assert_eq(f"{_name_js} asks for data without the words in the address", [x for x in re.findall(r"fetch\([^;]*", (SITE / "assets" / "js" / _name_js).read_text(encoding="utf-8"))
              if ("search.json" in x or "base + name" in x) and "referrerPolicy: 'strict-origin'" not in x], [])


# What a script may send: one list of names, and only through track.js.
print("== reader events ==")
_scripts = {p.name: p.read_text(encoding="utf-8") for p in (SITE / "assets" / "js").glob("*.js")}
assert_eq("the site's scripts send only events of the list", build.track_problems(_scripts), [])
for _what, _name, _text in (
        ("another name", "app.js", "window.siteEvent('search', {});"),
        ("a name that is no plain string", "app.js", "siteEvent(name, {});"),
        ("a call without a name", "app.js", "siteEvent();"),
        ("a call of the tracker itself", "app.js", "window.umami.track('filter');"),
        ("a longer list in track.js", "track.js", _scripts["track.js"].replace("    'window': {", "    'search': {},\n    'window': {")),
        ("a list in track.js nobody can read", "track.js", "var EVENTS = make();")):
    assert_eq(f"the build stops at {_what}", len(build.track_problems({_name: _text})), 1)
assert_eq("a call as the docs show it passes", build.track_problems({"app.js": "if (window.siteEvent) window.siteEvent('download', { file: 'stix' });"}), [])
_lists = {k: re.findall(r"'([^']+)'", v) for k, v in re.findall(r"\b(priority|kind|window): \[([^\]]*)\]", _scripts["track.js"])}
assert_eq("track.js knows every priority and kind of an entry, and every window of the live page",
          (_lists["priority"], _lists["kind"], [str(h) for h in build.BRIEF_WINDOW_CHOICES if str(h) not in _lists["window"]]),
          (list(content_model.PRIORITIES), list(content_model.KINDS), []))
if shutil.which("node"):
    _tt = subprocess.run(["node", str(SITE / "test_track.js")], capture_output=True, text=True)
    assert_eq("site/test_track.js passes: the gate, the switches, the events", (_tt.returncode, (_tt.stdout + _tt.stderr)[-1500:] if _tt.returncode else ""), (0, ""))
else:
    print("  skip  test_track.js (no node here)")


# ---------------------------------------------------------------------
# Ops dashboard — verification clean-rate
# ---------------------------------------------------------------------
# Regression guard: "clean publish" means the final verifier verdict was
# CLEAN (residual == 0), regardless of how many iterations it took.
print("== ops verification clean-rate ==")
assert_eq(
    "first-pass clean counts (iters=1, resid=0)",
    _verification_clean_publish({"verification_iterations": 1, "verification_residual_count": 0}),
    True,
)
assert_eq(
    "clean-after-remediation counts (iters=4, resid=0)",
    _verification_clean_publish({"verification_iterations": 4, "verification_residual_count": 0}),
    True,
)
def _open_run(n, left=None):
    return mk_run("2026-12-12T0356Z-intel", prompt_version="v4.120", verification_iterations=3, verification_residual_count=left,
                  verification={"iterations": [_iter(n, "NEEDS_FIXES", "cti-verification")]})
assert_eq(
    "a last check with open points says how many, and that it was the last one allowed",
    [build.run_check_words(_open_run(*x)) for x in ((3, 2), (8, 1), ("?", None))],
    [("2 open points", "warn"), ("1 open point after 8 checks", "warn"), ("Open points", "warn")],
)
_days_html = build.render_days_index_page(
    {"2026-11-30": [{"id": "x", "priority": "routine", "headline": "Routine incident headline",
                     "discovered_at": "2026-11-30T04:00:00Z"}],
     "2026-12-06": []},
    site_url="https://example.test/", cachebust="x", prefix="../", canonical="https://example.test/daily/",
    updates_by_day={"2026-12-06": [{"id": "y", "headline": "Updated headline", "updated_at": "2026-12-06T15:00:00Z",
                                    "updates": [{"at": "2026-12-06T15:00:00Z", "type": "update", "summary": "s"}]}]})
assert_eq(
    "the daily archive leads a routine-only day with its finding and counts a day of updates",
    ("Routine incident headline" in _days_html, "No new finding. Changed: Updated headline" in _days_html and 'data-l="Changes">1<' in _days_html,
     "Nothing passed" in _days_html),
    (True, True, False),
)
assert_eq(
    "a long CVE title clips at a word boundary within the index width",
    (len(build._clip_words("word " * 100, build.CVE_INDEX_TITLE_CHARS)) <= build.CVE_INDEX_TITLE_CHARS + 1,
     build._clip_words("a heap overflow in the Base64 decoder", build.CVE_INDEX_TITLE_CHARS)),
    (True, "a heap overflow in the Base64 decoder"),
)
assert_eq(
    "free-text source changes file under a kind, fetch-state bookkeeping apart",
    [build._source_change_kind(t) for t in (
        "last_successful_fetch set to 2026-12-07 and quiet counter reset: its post was used",
        "candidate added (reliability A, rss): a strong publisher",
        "status candidate->active (3rd contributing run)",
        "notes appended: the feed returns oldest first",
        "20 sources were fetched but carried nothing in-window: consecutive_quiet_periods +1",
        "fetch_method -> extract", "rss_url set", "demoted", None)],
    ["fetch-state", "added", "promoted", "notes", "fetch-state", "fetch_method", "url", "demoted", "edit"],
)
_sc_html = build._ops_render_run_sources_changed({"sources_changed": [
    {"id": "src-a", "change": "last_successful_fetch set to 2026-12-07: used"},
    {"id": "src-b", "change": "consecutive_quiet_periods 1 -> 2"},
    {"id": "src-c", "change": "candidate added (reliability B, rss): new PSIRT"}]}, prefix="")
assert_eq(
    "what changed in the list of sources is a table, what was only counted is one line",
    (_sc_html[_sc_html.index("<tbody"):].count("<tr"), "When 2 sources last answered was noted" in _sc_html, ">New<" in _sc_html),
    (1, True, True),
)
assert_eq(
    "cap-breach with residuals does not count (iters=5, resid=2)",
    _verification_clean_publish({"verification_iterations": 5, "verification_residual_count": 2}),
    False,
)
assert_eq(
    "missing residual count treated as clean (iters=3, resid absent)",
    _verification_clean_publish({"verification_iterations": 3}),
    True,
)
assert_eq(
    "unrated run (no verification recorded) does not count",
    _verification_clean_publish({"verification_residual_count": 0}),
    False,
)


# ---------------------------------------------------------------------
# Branding profile (config/branding.yaml → branding_config.py)
# ---------------------------------------------------------------------
# The customization framework's core contract: the SHIPPED config is the
# upstream default (byte-identical site), every theme value is an override
# layer, unknown keys fail loud, and the analytics off switch works. See
# docs/customization.md.
import branding_config  # noqa: E402

print("== branding profile ==")

_shipped = branding_config.load_branding()
# The mirror contract EXCLUDES the deployment-scoped lists (sector_slices,
# cohorts): those live only in the config — no in-code default, no fallback.
_shipped_cmp = copy.deepcopy(_shipped)
_shipped_cmp["feeds"]["sector_slices"] = []
_shipped_cmp["trends"]["cohorts"] = []
# The tracker file is this deployment's choice. Without the key the pages load
# the script from script_host, so an older config builds as before.
_shipped_cmp["analytics"]["umami"]["script_file"] = ""
# "This is a demo setup" is true of this deployment only. A copy without the
# key says nothing of the kind.
_shipped_cmp["site"]["demo_note"] = _shipped_cmp["site"]["intro"] = ""
assert_eq(
    "shipped config/branding.yaml equals upstream DEFAULTS "
    "(byte-identical default site; deployment-scoped lists excluded)",
    _shipped_cmp, branding_config.DEFAULTS,
)
assert_true("shipped sector_slices are config-defined (not mirrored in code)",
            bool(_shipped["feeds"]["sector_slices"]))
assert_true("shipped cohorts are config-defined (not mirrored in code)",
            bool(_shipped["trends"]["cohorts"]))
assert_eq(
    "default theme emits no override CSS",
    branding_config.render_branding_css(_shipped), "",
)
# Missing file → identical defaults (a fork may delete the config).
assert_eq(
    "missing config file falls back to DEFAULTS",
    branding_config.load_branding(Path("/nonexistent/branding.yaml")),
    branding_config.DEFAULTS,
)

with tempfile.TemporaryDirectory() as _td:
    _tmp = Path(_td) / "branding.yaml"

    # Unknown key fails loud (typo protection).
    _tmp.write_text('site:\n  nmae: "typo"\n', encoding="utf-8")
    try:
        branding_config.load_branding(_tmp)
        FAILURES.append("branding: unknown key 'site.nmae' was accepted")
        print("  FAIL branding: unknown key accepted")
    except branding_config.BrandingError:
        print("  ok  unknown key fails loud")

    # Bad analytics provider fails loud.
    _tmp.write_text('analytics:\n  provider: "google"\n', encoding="utf-8")
    try:
        branding_config.load_branding(_tmp)
        FAILURES.append("branding: provider 'google' was accepted")
        print("  FAIL branding: bad provider accepted")
    except branding_config.BrandingError:
        print("  ok  unsupported analytics provider fails loud")

    # The two switches of the tracker are "on" or "off".
    for _key in ("human_signal", "events"):
        _tmp.write_text(f'analytics:\n  {_key}: "yes"\n', encoding="utf-8")
        try:
            branding_config.load_branding(_tmp)
            assert_true(f"analytics.{_key} takes on or off alone", False)
        except branding_config.BrandingError as _exc:
            assert_in(f"analytics.{_key} takes on or off alone", f"analytics.{_key}", str(_exc))

    # The repository on GitHub: the config names it, one variable of our own wins, and no variable of a runner counts.
    for _conf, _set, _want in (("acme/brief", {}, "acme/brief"), ("", {}, ""), ("none", {}, ""), ("acme/brief", {"CTIPILOT_GITHUB_REPO": ""}, "acme/brief"),
                               ("acme/brief", {"CTIPILOT_GITHUB_REPO": "None"}, ""), ("", {"CTIPILOT_GITHUB_REPO": " o/n "}, "o/n"),
                               ("", {"GITHUB_REPO": "o/n", "GITHUB_REPOSITORY": "o/n", "GITHUB_ACTIONS": "true"}, "")):
        _had = {k: os.environ.get(k) for k in _set}
        os.environ.update(_set)
        assert_eq(f"site.github_repo {_conf!r} with {_set or 'no variable'}", branding_config.github_repo({"site": {"github_repo": _conf}}), _want)
        for k, v in _had.items():
            os.environ.pop(k) if v is None else os.environ.update({k: v})
    for _conf in ("https://gitlab.example/a/b", "a/b/c", "a"):
        try:
            branding_config.github_repo({"site": {"github_repo": _conf}})
            assert_true(f"{_conf} is no repository on GitHub", False)
        except branding_config.BrandingError as _exc:
            assert_in(f"{_conf} is no repository on GitHub", "is no <owner>/<name>", str(_exc))

    # The star count is the one call of a build, and has a switch of its own.
    _tmp.write_text('site:\n  github_stars: "no"\n', encoding="utf-8")
    try:
        branding_config.load_branding(_tmp)
        assert_true("site.github_stars takes on or off alone", False)
    except branding_config.BrandingError as _exc:
        assert_in("site.github_stars takes on or off alone", "site.github_stars", str(_exc))
    _asked, _open, _had = [], urllib.request.urlopen, build.BRANDING["site"]["github_stars"]

    class _Stars(io.BytesIO):
        status = 200

    def _count(req, timeout=0):
        _asked.append(req.full_url)
        return _Stars(b'{"stargazers_count": 7, "html_url": "https://github.com/acme/brief"}')
    urllib.request.urlopen = _count
    try:
        for _switch, _repo, _want in (("", "acme/brief", 7), ("on", "acme/brief", 7), ("off", "acme/brief", None), ("", "", None)):
            build.BRANDING["site"]["github_stars"] = _switch
            _asked.clear()
            assert_eq(f"github_stars {_switch!r} with the repository {_repo!r}: the count and the calls",
                      (build.fetch_github_metadata(_repo).get("stars"), _asked), (_want, ["https://api.github.com/repos/acme/brief"] if _want else []))
    finally:
        urllib.request.urlopen, build.BRANDING["site"]["github_stars"] = _open, _had

    # What each switch leaves on a page: the tags, the policy and the footer line.
    _probe = ("import build; print(build.umami_snippet(pfx='', cachebust='x')); print('=='); print(build._FOOTER_PRIVACY); print(build.CSP_META);"
              "h = build.base_template(title='t', description='d', body='', canonical='https://x.example/', site_url='https://x.example/', cachebust='x');"
              "print('=='); print(h.count('track.js'), h.count('data-website-id'), 'about/docs/analytics/' in h)")
    for _what, _yaml, _attr, _line, _count in (
            ("as shipped", "", (False, False), "This site counts page views and some clicks, without cookies", "1 1 True"),
            ("events off", '  events: "off"\n', (False, True), "This site counts page views, without cookies", "1 1 True"),
            ("the signal off", '  human_signal: "off"\n', (True, False), "This site counts page views and some clicks, without cookies", "1 1 True"),
            ("provider none", '  provider: "none"\n', (False, False), "No cookies, no tracking", "0 0 False")):
        _tmp.write_text('site:\n  url: "https://B\u00fcro.example/cti/"\nanalytics:\n' + (_yaml or '  provider: "umami"\n'), encoding="utf-8")
        _out = subprocess.run([sys.executable, "-c", _probe], capture_output=True, text=True, cwd=SITE,
                              env={**os.environ, "BRANDING_YAML": str(_tmp), "SITE_URL": "http://localhost:8099/", "PYTHONIOENCODING": "utf-8"})
        _tags, _foot, _doc = (_out.stdout + _out.stderr).split("==\n") if _out.stdout.count("==\n") == 2 else ("", _out.stderr, "")
        assert_eq(f"analytics, {_what}: the marks on the tag, the footer line, the page",
                  (('data-human-signal="off"' in _tags, 'data-events="off"' in _tags), _foot.split("\n")[0], _doc.strip()), (_attr, _line, _count))
        if _what == "provider none":
            assert_eq("analytics, provider none: no tag, no script, no host", (_tags.strip(), "umami" in _foot), ("", False))
        else:
            assert_in(f"analytics, {_what}: only the host of site.url counts, whatever SITE_URL says",
                      'data-domains="xn--bro-hoa.example" data-auto-track="false"', _tags)

    # A self-hosted tracker is a file of site/assets/vendor/, nothing else.
    for _bad in ("missing.js", "../js/app.js", "HASHES"):
        _tmp.write_text(f'analytics:\n  umami:\n    script_file: "{_bad}"\n', encoding="utf-8")
        try:
            branding_config.load_branding(_tmp)
            assert_true(f"script_file {_bad} fails loud", False)
        except branding_config.BrandingError as _exc:
            assert_in(f"script_file {_bad} fails loud", "script_file", str(_exc))

    # Referenced logo file must exist under site/branding/.
    _tmp.write_text('logo:\n  header_mark: "missing.svg"\n', encoding="utf-8")
    try:
        branding_config.load_branding(_tmp)
        FAILURES.append("branding: missing logo file was accepted")
        print("  FAIL branding: missing logo file accepted")
    except branding_config.BrandingError:
        print("  ok  missing logo file fails loud")

    # A config without script_file loads the script from script_host, as before the key existed.
    _tmp.write_text('analytics:\n  umami:\n    script_host: "https://stats.example"\n    beacon_host: "https://in.example"\n', encoding="utf-8")
    _old = subprocess.run([sys.executable, "-c", "import build; print(build.umami_snippet(pfx='', cachebust='x')); print(build.CSP_META)"],
                          capture_output=True, text=True, cwd=SITE, env={**os.environ, "BRANDING_YAML": str(_tmp)})
    _tag, _, _csp = _old.stdout.partition("\n")
    assert_in("the script that decides when it sends follows it", '<script defer src="assets/js/track.js?v=x"></script>', _csp)
    assert_match("without a local file the tag loads from script_host, with no hash",
                 r'^<script defer src="https://stats\.example/script\.js" data-website-id="[\w-]+" data-exclude-search="true" data-domains="[\w.-]+" data-auto-track="false"></script>$', _tag)
    assert_true("and the CSP allows both hosts", "script-src 'self' https://stats.example;" in _csp
                and re.search(r"connect-src [^;]*https://stats\.example https://in\.example;", _csp) is not None)

    # Partial override: unset keys inherit defaults; theme overrides emit
    # the two light-theme selector shapes site.css uses.
    _tmp.write_text(
        'site:\n'
        '  name: "acme-cti.example"\n'
        'theme:\n'
        '  dark:\n'
        '    accent: "#00b3a4"\n'
        '  light:\n'
        '    accent: "#00776e"\n'
        'analytics:\n'
        '  provider: "none"\n',
        encoding="utf-8",
    )
    _fork = branding_config.load_branding(_tmp)
    assert_eq("override: site.name replaced", _fork["site"]["name"], "acme-cti.example")
    assert_eq(
        "override: unset tagline inherits upstream default",
        # Compare against DEFAULTS rather than a literal: the identity string
        # is config-owned (docs/customization.md), the INHERITANCE is what
        # this test is about.
        _fork["site"]["tagline"], branding_config.DEFAULTS["site"]["tagline"],
    )
    assert_eq("override: analytics off", _fork["analytics"]["provider"], "none")
    _css = branding_config.render_branding_css(_fork)
    assert_in("override css: dark accent in :root", "--accent: #00b3a4;", _css)
    assert_in(
        "override css: light accent under prefers-color-scheme",
        ':root:not([data-theme="dark"])', _css,
    )
    assert_in(
        "override css: light accent under explicit data-theme",
        ':root[data-theme="light"]', _css,
    )

    # Custom trend cohorts / sector slices replace the defaults wholesale;
    # empty lists keep the upstream sets.
    _tmp.write_text(
        'trends:\n'
        '  cohorts:\n'
        '    - key: "apac"\n'
        '      title: "APAC items / week"\n'
        '      regions:\n'
        '        - "apac"\n'
        'feeds:\n'
        '  sector_slices:\n'
        '    - filename: "feed-manufacturing.xml"\n'
        '      title_suffix: "Manufacturing"\n'
        '      description: "Items affecting manufacturing."\n'
        '      sectors:\n'
        '        - "manufacturing"\n',
        encoding="utf-8",
    )
    _fork2 = branding_config.load_branding(_tmp)
    assert_eq(
        "custom cohorts replace defaults",
        branding_config.trend_cohorts(_fork2),
        [{"key": "apac", "title": "APAC items / week", "tags": (),
          "sectors": (), "regions": ("apac",), "match": "any"}],
    )
    assert_eq(
        "custom sector slices render verbatim",
        branding_config.sector_feed_slices(_fork2),
        [("feed-manufacturing.xml", ("manufacturing",), (),
          "Manufacturing", "Items affecting manufacturing.")],
    )
    # No in-code defaults: the shipped config carries the complete sets.
    assert_true("shipped config defines the cohort set",
                len(branding_config.trend_cohorts(_shipped)) > 0)
    assert_true("shipped config defines the sector slices",
                len(branding_config.sector_feed_slices(_shipped)) > 0)

# Module-level consistency in the imported build: snippet present iff
# analytics enabled; branding constants derive from the shipped config.
assert_eq(
    "build: snippet presence matches ANALYTICS_ENABLED",
    bool(build.umami_snippet(pfx="", cachebust="")), build.ANALYTICS_ENABLED,
)
assert_eq("build: SITE_NAME from config", build.SITE_NAME, _shipped["site"]["name"])
# The slice/cohort sets come ONLY from config (no in-code default constant).
assert_eq(
    "build: sector slices come from the config",
    build.SECTOR_FEED_SLICES,
    branding_config.sector_feed_slices(_shipped),
)
assert_eq(
    "build: trend cohorts come from the config",
    build.TREND_COHORTS,
    branding_config.trend_cohorts(_shipped),
)
assert_true("build: no in-code sector-slice default constant",
            not hasattr(build, "_DEFAULT_SECTOR_FEED_SLICES"))
assert_true("build: no in-code trend-cohort default constant",
            not hasattr(build, "_DEFAULT_TREND_COHORTS"))


# ---------------------------------------------------------------------
# NATO Admiralty classification
# ---------------------------------------------------------------------
print("== admiralty classification ==")
# Per-entry classification code rendering.
assert_eq("classification_code B2",
          content_model.classification_code({"classification": {"reliability": "B", "credibility": 2}}),
          "B2")
assert_eq("classification_code empty when absent",
          content_model.classification_code({}), "")
# The scheme (name + code definitions) comes from config/org-profile.yaml —
# the same block the pipeline prompts are composed from — with a NATO
# doctrine fallback, so the badges can never drift from the assessed scheme.
assert_true("classification scheme has a name", bool(build.CLASSIFICATION_SCHEME_NAME))
assert_true("scheme kicker derived from the name",
            build.CLASSIFICATION_KICKER == build.CLASSIFICATION_SCHEME_NAME.split()[0].upper())
assert_true("reliability meanings loaded", "A" in build.ADMIRALTY_RELIABILITY_MEANING)
assert_true("credibility meanings loaded", "2" in build.ADMIRALTY_CREDIBILITY_MEANING)
assert_eq("meaning short-label strips the rationale",
          build._meaning_short("Usually reliable — original research…"), "Usually reliable")
_cm = build.classification_meta({"reliability": "B", "credibility": 2})
assert_eq("classification_meta code", _cm["code"], "B2")
assert_eq("classification_meta tier", _cm["tier"], "high")
assert_true("classification_meta tooltip carries both axes",
            "source reliability B" in _cm["title"] and "information credibility 2" in _cm["title"])
assert_eq("classification_meta none when absent", build.classification_meta(None), None)

# The classification badge rides on EVERY card (live / daily / weekly), not
# just the entry detail — render_badges without full= must carry it.
E_CLS = mk_entry("classified-incident", kind="incident",
                 classification={"reliability": "B", "credibility": 2})
_badges = build.render_badges(E_CLS, prefix="")
assert_in("card badges carry the classification code", ">B2</span>", _badges)
assert_in("classification badge tier-tinted", 'class="b cls cls-high"', _badges)
assert_in("classification badge carries the scheme kicker",
          f'<span class="k">{build.CLASSIFICATION_KICKER}</span>', _badges)
assert_in("classification badge on the finding card",
          'class="b cls cls-high"', render_entry_card(E_CLS, prefix=""))
assert_not_in("no classification badge without a rating",
              "b cls", build.render_badges(mk_entry("unrated"), prefix=""))

# Triage-kind entries (vulnerabilities) surface the org-triage rating with
# the same badge weight instead of the Admiralty code.
E_TRI = mk_entry("triaged-vuln",
                 org_triage={"category": "act-now", "rationale": "Exploited, exposed fleet."})
_tri_badges = build.render_badges(E_TRI, prefix="")
assert_in("org-triage badge on cards", ">act-now</span>", _tri_badges)
assert_in("org-triage rationale on hover", 'title="Exploited, exposed fleet."', _tri_badges)

# Entry-detail assessment block: both axes spelled out + verification +
# confidence, so "how reliable is this?" reads without a legend.
_assess = build.render_rating(E_CLS, prefix="")
assert_in("the rating names the scheme", build.CLASSIFICATION_SCHEME_NAME.split()[0], _assess)
assert_in("it says both parts in words", "Source: usually reliable. Information: probably true.", _assess)
assert_in("it says how sure we are", "Our confidence is high.", _assess)
_assess_tri = build.render_rating(E_TRI, prefix="")
assert_in("an organization's own rating stands there", "<b>act-now</b>. Exploited, exposed fleet.", _assess_tri)

# briefbook.json ships the server-rendered rating badges so brief.js renders
# the identical pill client-side (single badge implementation, no drift).
_book_cls = build_briefbook([E_CLS, E_TRI], [], ref_ts=REF_TS, prefix="../")
_bb = {x["id"]: x for x in _book_cls["entries"]}
assert_eq("briefbook classification code", _bb[E_CLS["id"]]["classification"], "B2")
assert_in("briefbook classification_html is the badge",
          'class="b cls cls-high"', _bb[E_CLS["id"]]["classification_html"])
assert_eq("briefbook org_triage block",
          _bb[E_TRI["id"]]["org_triage"],
          {"category": "act-now", "rationale": "Exploited, exposed fleet."})
assert_in("briefbook org_triage_html is the badge",
          ">act-now</span>", _bb[E_TRI["id"]]["org_triage_html"])
assert_eq("briefbook rating fields null when unrated",
          (_bb[E_TRI["id"]]["classification"], _bb[E_CLS["id"]]["org_triage"]),
          (None, None))

# ---------------------------------------------------------------------
# Ops dashboard — model self-identification canonicalisation
# ---------------------------------------------------------------------
print("== ops model canonicalisation ==")
_cm = build._ops_canonical_model
_ml = build._ops_model_label
# Friendly names — with or without the "Claude"/"Anthropic" prefix.
assert_eq("cm: friendly with prefix", _cm("Claude Opus 4.8"), "Claude Opus 4.8")
assert_eq("cm: anthropic prefix dropped", _cm("Anthropic Claude Opus 4.8"), "Claude Opus 4.8")
assert_eq("cm: context suffix dropped", _cm("Claude Opus 4.8 (1M context)"), "Claude Opus 4.8")
# The reported bug: a sub-agent that reported "Sonnet 5" (no "Claude" prefix)
# used to fold to "unknown"; it must now resolve.
assert_eq("cm: prefix optional", _cm("Sonnet 5"), "Claude Sonnet 5")
# Canonical model ids resolve directly (the id the sub-agents reported).
assert_eq("cm: model-id no minor", _cm("claude-sonnet-5"), "Claude Sonnet 5")
assert_eq("cm: model-id with minor", _cm("claude-opus-4-8"), "Claude Opus 4.8")
assert_eq("cm: model-id date suffix dropped", _cm("claude-haiku-4-5-20251001"), "Claude Haiku 4.5")
assert_eq("cm: new family future-proof", _cm("Claude Fable 5"), "Claude Fable 5")
# Series 5.5 (routines switched 2026-09-29): the point release must survive
# both id and friendly forms, including the context-window suffix on the id.
assert_eq("cm: 5.5 model-id", _cm("claude-sonnet-5-5"), "Claude Sonnet 5.5")
assert_eq("cm: 5.5 model-id with context suffix", _cm("claude-opus-5-5[1m]"), "Claude Opus 5.5")
assert_eq("cm: 5.5 friendly", _cm("Sonnet 5.5"), "Claude Sonnet 5.5")
assert_eq("cm: 5.5 friendly with context", _cm("Opus 5.5 (1M context)"), "Claude Opus 5.5")
# Genuine identification gaps still fold to "unknown" (they surface the gap).
assert_eq("cm: tier-only id is a gap", _cm("opus-tier"), "unknown")
assert_eq("cm: env-var fallback friendly is a gap", _cm("Anthropic Claude (Opus-tier)"), "unknown")
assert_eq("cm: verifier fallback is a gap", _cm("Anthropic Claude (Opus-tier verifier)"), "unknown")
assert_eq("cm: not-determined fallback is a gap",
          _cm("Anthropic Claude (specific model not determined)"), "unknown")
assert_eq("cm: prose is a gap", _cm("manual full-source audit session"), "unknown")
assert_eq("cm: bare Claude is a gap", _cm("Claude 4"), "unknown")
assert_eq("cm: empty is a gap", _cm(""), "unknown")
assert_eq("cm: non-string is a gap", _cm(None), "unknown")
# _ops_model_label — friendly preferred, model_id is the fallback.
assert_eq("ml: friendly wins", _ml("Sonnet 5", "claude-sonnet-5"), "Claude Sonnet 5")
assert_eq("ml: id recovers a vague friendly",
          _ml("Anthropic Claude (Opus-tier)", "claude-opus-4-8"), "Claude Opus 4.8")
assert_eq("ml: both vague → unknown (the env-var gap)",
          _ml("Anthropic Claude (Opus-tier)", "opus-tier"), "unknown")
assert_eq("ml: id alone recovers an empty friendly", _ml("", "claude-sonnet-5"), "Claude Sonnet 5")
assert_eq("ml: friendly alone still works", _ml("Sonnet 5"), "Claude Sonnet 5")
# A model that is not Claude (a local run) keeps its own name. The evidence is
# the id of the record, and the harness that only a local run names.
for _n, _i, _h, _want in (
        ("Qwen3 Coder 30B", "qwen3-coder:30b", "opencode", "Qwen3 Coder 30B"),
        ("GLM 4.6", "glm-4.6", "opencode", "GLM 4.6"),                      # the friendly form of a Claude name
        ("GLM 4.6", "glm-4.6", None, "GLM 4.6"),                            # a local run without the launcher
        ("deepseek-chat", "deepseek-chat", "claude-code", "deepseek-chat"), # an id without a digit
        ("Mistral Large", "unknown", "opencode", "Mistral Large"),          # only the name configured
        ("", "openai/gpt-oss-120b", "opencode", "openai/gpt-oss-120b"),
        ("Claude Sonnet 4", "qwen3-coder:30b", None, "qwen3-coder:30b"),    # what a local model says when asked
        ("Claude Sonnet 4", "qwen3-coder:30b", "opencode", "qwen3-coder:30b"),
        ("Qwen3 8B distill", "someone/claude-distill-qwen3-8b", "opencode", "Qwen3 8B distill"),
        ("Sonnet 5.5", "claude-sonnet-5-5", "claude-code", "Claude Sonnet 5.5"),  # Claude started by the launcher
        ("anthropic/claude-sonnet-5-5", "anthropic/claude-sonnet-5-5", "opencode", "Claude Sonnet 5.5"),
        ("unknown", "unknown", "opencode", "unknown"),
        ("Anthropic Claude (specific model not determined)", "unknown", "opencode", "unknown"),
        ("manual full-source audit session", "unknown", None, "unknown"),
        ("Anthropic Claude (Opus-tier)", "opus-tier", None, "unknown")):
    assert_eq(f"ml: {_n or 'no name'} / {_i} / {_h}", _ml(_n, _i, _h), _want)
assert_eq("ml: a long name is cut and loses its line breaks and code marks",
          _ml("`Qwen3`\n" + "very " * 30, "qwen3:30b", "opencode"), "Qwen3 very very very very very very very very very very…")
_local_run = mk_run(harness="opencode", model="Qwen3 <Coder> 30B", model_id="qwen3-coder:30b",
                    sub_agents={"S1": {"model": "GLM 4.6", "model_id": "glm-4.6", "returned": True, "items_returned": 2}},
                    verification={"iterations": [{"n": 1, "verdict": "CLEAN", "model": "GLM 4.6", "model_id": "glm-4.6"}]})
_local_helpers = build._run_helpers(_local_run)
assert_in("a local run names its model and harness", "<p>The main agent ran on Qwen3 &lt;Coder&gt; 30B in OpenCode.</p>", _local_helpers)
assert_in("and the model of a helper", ">GLM 4.6</td>", _local_helpers)
assert_in("and of a check", ">GLM 4.6</td>", build._run_checks(_local_run, prefix="../../", names={}))
_local_models = build._models_section([_local_run])
assert_in("the table of the models counts them by name", "Qwen3 &lt;Coder&gt; 30B", _local_models)
assert_in("both of them are named", "<p>2 models since the first run.</p>", _local_models)
assert_in("the list of the runs names the model", "Research run, Qwen3 &lt;Coder&gt; 30B, v3.0", build._runs_table([_local_run], prefix="../", caption="x"))
assert_true("no Claude and no gap on any of it", not re.search(r"Claude|Not stated|unknown", _local_helpers + _local_models))
assert_in("a cloud run names no harness", "<p>The main agent ran on Fable 5.</p>", build._run_helpers(mk_run()))

# ---------------------------------------------------------------------
# MITRE ATT&CK mapping — dataset-driven derivation, aggregation, exports
# ---------------------------------------------------------------------
# Runs against the committed pin (attack/enterprise-attack.json). The
# section self-skips when the dataset is absent so a fresh fork without
# the pin still gets a green baseline (check_run.py is what enforces the
# dataset's presence).
print("== ATT&CK mapping ==")
if build.ATTACK_TECHNIQUES:
    _TT = build.ATTACK_TECHNIQUES
    # entry_technique_ids: frontmatter ∪ prose, dataset-filtered.
    _fixture = {"techniques": ["T1190"],
                "body": "Execution via T1059 scripts; junk token T9999 must drop."}
    _got = content_model.entry_technique_ids(_fixture, _TT)
    assert_true("frontmatter + prose union", {"T1190", "T1059"}.issubset(set(_got)))
    assert_true("unknown prose T-token filtered by the pin", "T9999" not in _got)
    assert_true("no dataset → frontmatter only",
                content_model.entry_technique_ids(_fixture, {}) == ["T1190"])
    # revoked_by forwarding (the ATT&CK analogue of registry tombstones).
    _revoked = next((t for t, r in sorted(_TT.items())
                     if r.get("revoked") and r.get("revoked_by")), None)
    if _revoked:
        _fwd = content_model.resolve_technique_id(_TT, _revoked)
        assert_true("revoked id resolves forward to a survivor",
                    _fwd != _revoked and not _TT[_fwd].get("revoked"))
        _got2 = content_model.entry_technique_ids(
            {"techniques": [], "body": f"prose cites {_revoked} here"}, _TT)
        assert_true("prose revoked id lands on the survivor",
                    _fwd in _got2 and _revoked not in _got2)
    # Entity aggregation is evidence-bound: technique -> supporting entry ids.
    _e_hi = dict(E_HIGH)
    _e_hi["techniques"] = ["T1190"]
    _ents_atk, _m_atk = build_entities(REGISTRY, [_e_hi], CVES_SEEN, SOURCES_RAW, day_pages)
    _fox_atk = {e["key"]: e for e in _ents_atk}["actor:testfox"]
    assert_eq("entity aggregates techniques with entry evidence",
              _fox_atk["techniques"].get("T1190"), [_e_hi["id"]])
    # Navigator layer export.
    _layer = build.attack_navigator_layer(_fox_atk)
    assert_true("layer scores the technique by evidence count",
                any(t.get("techniqueID") == "T1190" and t.get("score") == 1
                    for t in _layer["techniques"]))
    assert_eq("layer pins the ATT&CK major version",
              _layer["versions"]["attack"], build.ATTACK_VERSION.split(".")[0])
    assert_eq("layer format version", _layer["versions"]["layer"],
              build.NAVIGATOR_LAYER_VERSION)
    # Entity page section.
    _sec = build.render_entity_attack_section(_fox_atk, prefix="../../")
    assert_in("entity section names the technique", "T1190", _sec)
    assert_in("entity section links the Navigator layer", "attack-layer.json", _sec)
    assert_in("entity section links the overlap matrix",
              "attack/?sel=actor%3Atestfox", _sec)
    assert_in("entity section carries the pinned version", build.ATTACK_VERSION, _sec)
    _two_tac = dict(_fox_atk, techniques={"T1078": ["2026-07-01/a", "2026-07-02/b"]})
    _sec = build.render_entity_attack_section(_two_tac, prefix="../../", by_id={"2026-07-01/a": mk_entry("a", headline="First one"), "2026-07-02/b": mk_entry("b", headline="Second one")})
    assert_eq("a technique of several tactics stands once and names them (D-179), with its findings behind a line",
              (_sec.split("<details", 1)[0].count("T1078</a>"), len(build.ATTACK_TECHNIQUES["T1078"]["tactics"]) > 1, "Persistence" in _sec, "Second one</a>, <a" in _sec), (1, True, True, True))
    assert_not_in("no counts without a meaning (D-166)", "\u00d7", _sec)
    # Matrix page (server-rendered heat + directory + data island).
    _page = build.render_attack_matrix_page(
        _ents_atk, {"T1190": [_e_hi["id"]]},
        site_url="https://example.test/", cachebust="cb",
        prefix="../", canonical="https://example.test/attack/")
    assert_in("matrix renders the covered cell", 'data-tid="T1190"', _page)
    assert_in("matrix renders every tactic column",
              build.ATTACK_TACTICS[-1]["name"], _page)
    assert_in("matrix shows the pinned version", build.ATTACK_VERSION, _page)
    assert_in("matrix embeds the JS config island", 'id="attack-config"', _page)
    assert_in("directory row anchors the technique", 'id="T1190"', _page)
    assert_not_in("matrix without window layers links none", "layer-7d.json", _page)
    # Window layers: the brief's coverage over 7 days, 30 days and the store.
    _w_old = mk_entry("w-old", day="2026-06-01", ts="2026-06-01T04:00:00Z", techniques=["T1059"])
    _w_new = mk_entry("w-new", day="2026-07-08", ts="2026-07-08T04:00:00Z", techniques=["T1190"])
    _wl = build.window_navigator_layers(
        [_w_old, _w_new], build.techniques_by_entry([_w_old, _w_new]),
        ref=datetime(2026, 7, 9, tzinfo=timezone.utc))
    _wl_by = {f: (t, n, l) for f, t, n, l in _wl}
    assert_eq("window layers: 7d, 30d and the store", sorted(_wl_by),
              ["layer-30d.json", "layer-7d.json", "layer-all.json"])
    _scored = lambda l: sorted(t["techniqueID"] for t in l["techniques"] if "score" in t)
    assert_eq("7-day layer keeps only the recent entry's technique",
              _scored(_wl_by["layer-7d.json"][2]), ["T1190"])
    assert_eq("store layer keeps both", _scored(_wl_by["layer-all.json"][2]), ["T1059", "T1190"])
    assert_eq("window layer names its window in the metadata",
              {m["name"]: m["value"] for m in _wl_by["layer-30d.json"][2]["metadata"]}["window"], "30d")
    assert_eq("a window without a technique has an empty layer, because pages name the file",
              [(f, n, layer["techniques"]) for f, _t, n, layer in build.window_navigator_layers([], {}, ref=datetime(2026, 7, 9, tzinfo=timezone.utc))],
              [(f"layer-{label}.json", 0, []) for label, _d, _t in build.ATTACK_WINDOW_LAYERS])
    assert_eq("an entity without a technique still has no layer", build.attack_navigator_layer({"key": "tool:x", "title": "X", "techniques": {}}), None)
    _page_wl = build.render_attack_matrix_page(
        _ents_atk, {"T1190": [_e_hi["id"]]},
        site_url="https://example.test/", cachebust="cb",
        prefix="../", canonical="https://example.test/attack/",
        window_layers=[(f, t, n) for f, t, n, _l in _wl])
    assert_in("matrix links the 7-day layer", 'href="layer-7d.json" download', _page_wl)
    assert_in("matrix links the store layer", ">whole store</a>", _page_wl)
    _page_30 = build.render_attack_matrix_page(
        _ents_atk, {"T1190": [_w_old["id"], _w_new["id"]]},
        site_url="https://example.test/", cachebust="cb", prefix="../", canonical="https://example.test/attack/",
        entries_by_id={e["id"]: e for e in (_w_old, _w_new)}, since="2026-06-09T00:00:00Z")
    assert_match("a cell opens on 30 days and carries both counts",
                 r'class="tech heat-1" href="#T1190" data-tid="T1190" data-n="1" data-all="2"', _page_30)
    assert_match("the evidence is named by headline and date",
                 r'<li><a href="\.\./entries/2026-07-08/w-new/">Headline w-new</a> <span class="muted"><time datetime="2026-07-08">', _page_30)
    assert_eq("each technique has one block, however many tactics it has",
              [t for t in ("T1190", "T1078") if build.render_attack_matrix_page(
                  _ents_atk, {"T1190": [_w_new["id"]], "T1078": [_w_new["id"]]}, site_url="https://example.test/", cachebust="cb",
                  prefix="../", canonical="https://example.test/attack/").count(f'<details id="{t}">') != 1], [])
    assert_eq("a definition is plain text, whatever the dataset escaped",
              build.attack_text("In &lt;code&gt;&lt;user-home&gt;/.ssh&lt;/code&gt; or <code>`x`</code>"), "In <user-home>/.ssh or x")
    _heads = [int(h) for h in re.findall(r"<h([1-6])", _page_30[_page_30.index("<main"):])]
    assert_eq("no heading of the page jumps a level", [(a, b) for a, b in zip(_heads, _heads[1:]) if b > a + 1], [])
    _had, build.ATTACK_TECHNIQUES = build.ATTACK_TECHNIQUES, {}
    assert_in("without the dataset the page says so", "The list of techniques is missing", build.render_attack_matrix_page(
        [], {}, site_url="https://example.test/", cachebust="cb", prefix="../", canonical="https://example.test/attack/"))
    build.ATTACK_TECHNIQUES = _had
    _gn = build.graph_names({"generated_at": "x", "nodes": [{"id": "CVE-1", "label": "CVE-1", "title": "Flaw", "type": "cve"},
                             {"id": "actor:a", "label": "A", "type": "actor"}],
                             "edges": [{"source": "CVE-1", "target": "actor:a", "kind": "cve"}]})
    assert_eq("the graph's search names carry id, label, type and connections", _gn["nodes"],
              [["CVE-1", "CVE-1 Flaw", "cve", 1], ["actor:a", "A", "actor", 1]])
    # Client payload.
    _payload = build.build_attack_data_payload(_ents_atk, generated_at="2026-07-09T00:00:00Z")
    _pl_fox = next(e for e in _payload["entities"] if e["key"] == "actor:testfox")
    assert_eq("payload carries evidence counts", _pl_fox["techniques"], {"T1190": 1})
    assert_true("payload excludes revoked/deprecated techniques",
                all(not _TT[t].get("revoked") and not _TT[t].get("deprecated")
                    for t in _payload["techniques"]))
    assert_eq("payload tactic order matches the pin",
              [t["shortname"] for t in _payload["tactics"]],
              [t["shortname"] for t in build.ATTACK_TACTICS])
    # The entry permalink maps ATT&CK in the rail only: every mapped
    # technique (frontmatter ∪ prose, revoked resolved forward) with its
    # resolved name, pivoting into the site's own matrix, which already
    # carries the definition, the MITRE page and every other mapping entry.
    _e_atk = mk_entry("atk-mapped", kind="incident", techniques=["T1190"],
                      body="Initial access via exploitation. Execution via T1059 scripts.")
    _atk_page = render_entry_page(
        _e_atk, entries_by_id={}, registry={}, runs_by_id={}, day_pages=set(),
        site_url="https://x.example/", cachebust="t", prefix="../../../",
        canonical="https://x.example/entries/2026-07-03/atk-mapped/",
    )
    assert_not_in("no duplicate in-body ATT&CK section", 'id="attack-mapping"', _atk_page)
    assert_in("a technique has its id", ">T1190</a>", _atk_page)
    assert_in("rail chip resolves the technique name",
              build.attack_technique_label("T1190"), _atk_page)
    assert_in("rail chip includes prose-derived ids", ">T1059</a>", _atk_page)
    assert_in("rail chip pivots into the overlap matrix",
              'href="../../../attack/#T1190"', _atk_page)
    assert_in("record group links the entry's STIX bundle",
              'href="stix.json" type="application/json" download', _atk_page)
    assert_in("rail links the entry's Navigator layer",
              '<a href="attack-layer.json" download>Navigator layer</a>', _atk_page)
    _e_layer = build.entry_navigator_layer(_e_atk)
    assert_eq("entry layer scores every mapped technique once",
              sorted((t["techniqueID"], t.get("score")) for t in _e_layer["techniques"]
                     if "score" in t),
              [("T1059", 1), ("T1190", 1)])
    assert_eq("entry layer names the entry in its metadata",
              {m["name"]: m["value"] for m in _e_layer["metadata"]}["entry"], _e_atk["id"])
    assert_in("entry layer description names the entry", _e_atk["id"], _e_layer["description"])
    assert_eq("entry layer pins the ATT&CK major version",
              _e_layer["versions"]["attack"], build.ATTACK_VERSION.split(".")[0])
    assert_eq("an unmapped entry has no layer", build.entry_navigator_layer(mk_entry("no-atk")), None)
    assert_not_in("an unmapped entry has no ATT&CK rail group", "<h2>Techniques</h2>",
                  render_entry_page(
                      mk_entry("no-atk"), entries_by_id={}, registry={}, runs_by_id={},
                      day_pages=set(), site_url="https://x.example/", cachebust="t",
                      prefix="../../../",
                      canonical="https://x.example/entries/2026-07-03/no-atk/"))
else:
    print("  (skipped — attack/enterprise-attack.json not present)")

# ---------------------------------------------------------------------
# STIX 2.1 export (site/stix_model.py)
# ---------------------------------------------------------------------
print("== stix export ==")
import stix_model  # noqa: E402
import uuid  # noqa: E402

_sx_a = {"id": "2026-07-01/a", "discovered_at": "2026-07-01T09:00:00Z",
         "cves": [{"id": "CVE-2026-1", "cvss": "9.8 (CVSS 3.1)", "type": "rce"}]}
_sx_b = {"id": "2026-07-02/b", "discovered_at": "2026-07-02T09:00:00Z",
         "cves": [{"id": "CVE-2026-1", "cvss": "n/a", "type": "rce"}]}
_sx_ctx = {"cves_seen": {}, "entries_by_cve": {"CVE-2026-1": [_sx_a, _sx_b]},
           "anchor_ts": "2026-07-03T00:00:00Z", "cve_ids": {"CVE-2026-1": "vulnerability--x"},
           "identity_id": "identity--x", "ext_def_id": "extension-definition--x",
           "site_url": "https://x/", "publisher_name": "x"}
assert_eq("stix vulnerability: CVSS from the newest scored record, never a later n/a",
          stix_model.cve_vulnerability("CVE-2026-1",
                                       ctx=_sx_ctx)["description"],
          "CVSS: 9.8 (CVSS 3.1) · Type: rce")

# Timestamp conversion — STIX requires millisecond precision.
assert_eq("stix_ts second precision", stix_model.stix_ts("2026-07-03T04:21:09Z"),
          "2026-07-03T04:21:09.000Z")
assert_eq("stix_ts date", stix_model.stix_ts("2026-07-03"),
          "2026-07-03T00:00:00.000Z")
assert_eq("stix_ts fractional passthrough",
          stix_model.stix_ts("2026-08-05T21:33:58.496Z"), "2026-08-05T21:33:58.496Z")
try:
    stix_model.stix_ts("yesterday")
    assert_true("stix_ts rejects garbage", False)
except ValueError:
    assert_true("stix_ts rejects garbage", True)

# Pinned uuid5 vectors — an accidental namespace/seed change must fail loud
# (every published object id would silently change for consumers).
_ns = stix_model.make_namespace("https://ctipilot.ch/")
assert_eq("namespace uuid5 vector", str(_ns), "a9479913-dd84-5607-b3cb-42bbc237046d")
assert_eq("report id uuid5 vector",
          stix_model.sid(_ns, "report", "entry:2026-07-03/coolify-rce"),
          "report--a9d595c9-0cd6-557f-a2bf-7e7a806af882")
assert_eq("configured namespace wins",
          str(stix_model.make_namespace("https://x/", str(_ns))), str(_ns))
try:
    stix_model.make_namespace("https://x/", "nope")
    assert_true("bad configured namespace rejected", False)
except ValueError:
    assert_true("bad configured namespace rejected", True)

# Admiralty credibility → confidence (STIX 2.1 Appendix A normative table).
assert_eq("credibility 1 → 90", stix_model.confidence_from_credibility(1), 90)
assert_eq("credibility 2 → 70", stix_model.confidence_from_credibility("2"), 70)
assert_eq("credibility 6 → unspecified", stix_model.confidence_from_credibility(6), None)
assert_eq("credibility absent → unspecified", stix_model.confidence_from_credibility(None), None)

_STIX_REG = {
    "actor:testers": {
        "key": "actor:testers", "type": "actor", "name": "Testers",
        "aliases": ["TST"], "nexus": "china-nexus", "summary": "Test actor.",
        "first_seen": "2026-07-01",
        "relations": [
            {"to": "malware:testware", "type": "uses",
             "source": "2026-07-03/coolify-rce", "note": "deploys it"},
            {"to": "actor:testers2", "type": "collaborates-with",
             "source": "2026-07-03/coolify-rce"},
        ],
    },
    "actor:testers2": {"key": "actor:testers2", "type": "actor", "name": "Testers II",
                       "aliases": [], "nexus": None, "summary": "Second actor.",
                       "first_seen": "2026-07-02"},
    "malware:testware": {
        "key": "malware:testware", "type": "malware", "name": "Testware",
        "aliases": [], "nexus": None, "summary": "Test malware.",
        "first_seen": "2026-07-01",
        "relations": [{"to": "actor:testers", "type": "attributed-to",
                       "source": "2026-07-03/coolify-rce"}],
    },
    "trend:test-wave": {"key": "trend:test-wave", "type": "trend", "name": "Test wave",
                        "aliases": [], "nexus": None, "summary": "A wave.",
                        "first_seen": "2026-07-01"},
    "actor:old-name": {"key": "actor:old-name", "type": "actor", "name": "Old Name",
                       "aliases": [], "nexus": None, "summary": "Tombstone.",
                       "first_seen": "2026-07-01", "merged_into": "actor:testers"},
}
_e_rich = mk_entry(
    "coolify-rce",
    entities=["actor:old-name", "trend:test-wave"],  # tombstone must remap
    cves=[{"id": "CVE-2026-1111", "cvss": "9.8", "type": "rce", "vector": "zero-click",
           "auth": "pre-auth", "status": ["exploited", "patch-available"],
           "affected": "≤1.0", "fixed": "1.1"}],
    classification={"reliability": "B", "credibility": 2},
    updates=[
        {"at": "2026-07-04T08:00:00Z", "run_id": RUN2_ID, "type": "update",
         "summary": "New detail."},
        {"at": "2026-07-05T08:00:00Z", "run_id": RUN2_ID, "type": "correction",
         "summary": "Fixed a wrong version range."},
        {"at": "2026-07-06T08:00:00Z", "run_id": RUN2_ID, "type": "correction",
         "summary": "Metadata only.", "internal": True},
    ],
)
_e_bare = mk_entry("bare-item", day="2026-07-04", ts="2026-07-04T05:00:00Z",
                   kind="research", sources=[])
_e_bare["classification"] = {"reliability": "F", "credibility": 6}
_compiled = stix_model.compile_stix(
    [_e_rich, _e_bare], _STIX_REG, cves_seen_records=[
        {"id": "CVE-2026-1111", "first_seen": "2026-07-03", "last_seen": "2026-07-05",
         "primary_source_url": "https://example.com/advisory", "title": "Test CVE."},
    ],
    attack_dataset=None, ns=_ns, publisher_name="ctipilot.ch",
    site_url="https://ctipilot.ch/",
    extension_schema_url="https://ctipilot.ch/stix/extension-schema.json", address_of=lambda key: f"entities/{key}/",
)
_objs = _compiled["objects"]
_by_type: dict[str, list] = {}
for _o in _objs.values():
    _by_type.setdefault(_o["type"], []).append(_o)

_rep = _objs[_compiled["report_ids"]["2026-07-03/coolify-rce"]]
assert_eq("report published = discovered_at", _rep["published"], "2026-07-03T04:21:09.000Z")
assert_eq("report modified follows latest changelog record",
          _rep["modified"], "2026-07-06T08:00:00.000Z")
assert_eq("report kind vulnerability → report_types", _rep["report_types"], ["vulnerability"])
assert_eq("report confidence B2 → 70", _rep["confidence"], 70)
assert_true("report permalink is the first external reference",
            _rep["external_references"][0]["url"].endswith("/entries/2026-07-03/coolify-rce/"))
assert_in("report labels carry priority", "critical" if _e_rich["priority"] == "critical"
          else "notable", _rep["labels"])
_ext_payload = next(iter(_rep["extensions"].values()))
assert_eq("extension carries reliability", _ext_payload["reliability"], "B")
assert_eq("extension carries the entry id", _ext_payload["entry_id"], "2026-07-03/coolify-rce")
assert_true("no guidance callback, no guidance keys", "detection" not in _ext_payload)
_g_compiled = stix_model.compile_stix(
    [_e_rich, _e_bare], _STIX_REG, cves_seen_records=[], attack_dataset=None, ns=_ns,
    publisher_name="ctipilot.ch", site_url="https://ctipilot.ch/",
    extension_schema_url="https://ctipilot.ch/stix/extension-schema.json", address_of=lambda key: f"entities/{key}/",
    guidance_of=lambda e: ({"exposure": "Exposed hosts.", "detection": "Web logs.",
                            "triage": None, "takeaway": "Patch."}
                           if e["id"] == "2026-07-03/coolify-rce" else {}))
_g_ext = next(iter(_g_compiled["objects"][_g_compiled["report_ids"]["2026-07-03/coolify-rce"]]
                   ["extensions"].values()))
assert_eq("extension carries the detection line", _g_ext.get("detection"), "Web logs.")
assert_true("an absent triage line stays absent", "triage" not in _g_ext)
_g_schema = stix_model.extension_schema("extension-definition--x")["properties"]
assert_true("extension schema declares the guidance keys",
            all(k in _g_schema for k in stix_model.GUIDANCE_KEYS))
_vuln = _by_type["vulnerability"][0]
assert_eq("one vulnerability per CVE", len(_by_type["vulnerability"]), 1)
assert_eq("vulnerability named by CVE id", _vuln["name"], "CVE-2026-1111")
assert_eq("vulnerability labels = status union", _vuln["labels"],
          ["exploited", "patch-available"])
assert_in("vulnerability referenced by the report", _vuln["id"], _rep["object_refs"])
assert_in("tombstoned entity remapped to canonical",
          _compiled["entity_ids"]["actor:testers"], _rep["object_refs"])
assert_true("tombstone emits no object", "actor:old-name" not in _compiled["entity_ids"])
_rep_bare = _objs[_compiled["report_ids"]["2026-07-04/bare-item"]]
assert_eq("bare report object_refs falls back to identity",
          _rep_bare["object_refs"], [_compiled["anchor_ids"][1]])
assert_true("credibility 6 → confidence omitted", "confidence" not in _rep_bare)

_actor = _objs[_compiled["entity_ids"]["actor:testers"]]
assert_eq("actor → intrusion-set", _actor["type"], "intrusion-set")
assert_eq("actor aliases mapped", _actor["aliases"], ["TST"])
assert_in("nexus becomes a label", "china-nexus", _actor["labels"])
_mal = _objs[_compiled["entity_ids"]["malware:testware"]]
assert_true("malware is_family", _mal["is_family"] is True)
_grp = _objs[_compiled["entity_ids"]["trend:test-wave"]]
assert_eq("trend → grouping", _grp["type"], "grouping")
assert_eq("grouping context", _grp["context"], "unspecified")
assert_eq("grouping refs its citing reports", _grp["object_refs"], [_rep["id"]])

_rels = {(_r["source_ref"], _r["target_ref"]): _r for _r in _by_type["relationship"]}
_uses = _rels[(_actor["id"], _mal["id"])]
assert_eq("uses kept verbatim", _uses["relationship_type"], "uses")
assert_true("kept relation carries no original_type extension", "extensions" not in _uses)
_auth = _rels[(_mal["id"], _actor["id"])]
assert_eq("malware attributed-to actor → authored-by", _auth["relationship_type"], "authored-by")
assert_eq("remapped relation preserves the original type",
          next(iter(_auth["extensions"].values()))["original_type"], "attributed-to")
_collab = _rels[(_actor["id"], _objs[_compiled["entity_ids"]["actor:testers2"]]["id"])]
assert_eq("collaborates-with collapses to related-to",
          _collab["relationship_type"], "related-to")
assert_in("collapsed relation names the curated type in the description",
          "collaborates-with", _collab["description"])

_notes = _by_type.get("note") or []
assert_eq("one note per non-internal correction", len(_notes), 1)
assert_eq("note content is the correction summary",
          _notes[0]["content"], "Fixed a wrong version range.")
assert_eq("note points at the report", _notes[0]["object_refs"], [_rep["id"]])

# Structural lint: every ref resolves inside the compiled corpus.
_dangling = []
for _o in _objs.values():
    for _k in ("object_refs", "object_marking_refs"):
        _dangling += [r for r in _o.get(_k) or [] if r not in _objs]
    for _k in ("created_by_ref", "source_ref", "target_ref"):
        if _o.get(_k) and _o[_k] not in _objs:
            _dangling.append(_o[_k])
assert_eq("no dangling refs in the corpus", _dangling, [])

# Reference closure: seeding the bare report must not drag the rich graph in.
_closure = stix_model.reference_closure(_objs, {_rep_bare["id"]})
assert_true("closure carries the seed + anchors only",
            _closure == {_rep_bare["id"], *_compiled["anchor_ids"][:2]}
            or _rep["id"] not in _closure)
_closure_rich = stix_model.reference_closure(_objs, {_rep["id"], *_compiled["anchor_ids"]})
assert_true("closure pulls the report's vulnerability", _vuln["id"] in _closure_rich)
assert_true("closure drops SROs with an endpoint outside",
            _uses["id"] not in _closure_rich)  # malware is not cited by the report
_closure_pair = stix_model.reference_closure(_objs, {_actor["id"], _mal["id"]})
assert_true("closure adds SROs whose endpoints landed inside",
            _uses["id"] in _closure_pair)

# Bundle: ascending (created, id) order, deterministic serialization.
_bundle = stix_model.make_bundle(_ns, "test", list(_objs.values()))
_order = [(o.get("created") or "", o["id"]) for o in _bundle["objects"]]
assert_eq("bundle sorted ascending by (created, id)", _order, sorted(_order))
# recent.json is the file a platform polls: an entry returns to it when a
# correction returned it to the brief, and when an audit took its caveat away.
with tempfile.TemporaryDirectory() as _td:
    _out0, build.OUT = build.OUT, Path(_td)
    _cleared = mk_entry("s-cleared", day="2026-05-01", ts="2026-05-01T04:00:00Z")
    _rows = [F_BACK, dict(_cleared, legacy_reviewed_at="2026-06-28T09:00:00Z"), dict(_cleared, id="2026-05-01/s-still", slug="s-still", title="Still", legacy_unverified=True)]
    try:
        for _e in _rows:
            (build.OUT / "entries" / _e["date"] / _e["slug"]).mkdir(parents=True, exist_ok=True)
        with contextlib.redirect_stdout(io.StringIO()):
            build.write_stix_outputs(_rows, {}, {"cves": []}, site_url="https://x.test/", ref=datetime(2026, 7, 20, tzinfo=timezone.utc))
        _rec_b = json.loads((build.OUT / "stix" / "recent.json").read_text(encoding="utf-8"))
        _all_b = json.loads((build.OUT / "stix" / "bundle.json").read_text(encoding="utf-8"))
    finally:
        build.OUT = _out0
assert_eq("recent.json holds the returned and the re-verified entry, not the untouched old ones",
          sorted(o["name"] for o in _rec_b["objects"] if o["type"] == "report"), ["Title f-back", "Title s-cleared"])
assert_eq("the caveat is a label in the full bundle", [stix_model.NOT_REVERIFIED in o["labels"] for o in _all_b["objects"]
                                                       if o["type"] == "report" and o["external_references"][0]["url"].endswith("/s-still/")], [True])
_again = stix_model.compile_stix(
    [_e_rich, _e_bare], _STIX_REG, cves_seen_records=[
        {"id": "CVE-2026-1111", "first_seen": "2026-07-03", "last_seen": "2026-07-05",
         "primary_source_url": "https://example.com/advisory", "title": "Test CVE."},
    ],
    attack_dataset=None, ns=_ns, publisher_name="ctipilot.ch",
    site_url="https://ctipilot.ch/",
    extension_schema_url="https://ctipilot.ch/stix/extension-schema.json", address_of=lambda key: f"entities/{key}/",
)
assert_eq("compile → serialize is deterministic",
          stix_model.serialize(stix_model.make_bundle(_ns, "test",
                                                      list(_again["objects"].values()))),
          stix_model.serialize(_bundle))

# Branding: the stix section resolves and validates.
assert_eq("stix_settings falls back to site name",
          branding_config.stix_settings(branding_config.DEFAULTS)["publisher_name"],
          branding_config.DEFAULTS["site"]["name"])

# Source health (2026-09-29): a reachable source whose content fails is floated
# in its own group with the evidence line, and a stale one in another.
_sh = {"last_updated": "2026-09-29T22:00:00Z", "latest": {
    "ok-src": {"id": "ok-src", "status": "active", "fetch_method": "rss", "class": "bridge-ok",
               "action": "none", "content_verdict": "relevant"},
    "shell-src": {"id": "shell-src", "status": "active", "fetch_method": "webfetch", "class": "ok",
                  "action": "needs-content-fix", "action_reason": "the recipe returns a challenge",
                  "content_verdict": "shell", "content_alnum": 333},
    "stale-src": {"id": "stale-src", "status": "active", "fetch_method": "webfetch", "class": "ok",
                  "action": "stale-content", "action_reason": "newest item too old",
                  "content_verdict": "stale", "content_alnum": 9000,
                  "newest_item": "2025-11-07", "newest_item_age_days": 326},
}}
_sh_html = build._ops_render_source_health(_sh)
assert_in("source-health: a page without text", "Answers without usable text", _sh_html)
assert_in("source-health: an old one", "Nothing new for too long", _sh_html)
assert_in("source-health: evidence line", "9,000 characters read, newest report of 7 Nov 2025, 326 days old", _sh_html)
assert_not_in("source-health: healthy source omitted", ">ok-src<", _sh_html)
_sh_ok = {"last_updated": "x", "latest": {"ok-src": _sh["latest"]["ok-src"]}}
assert_in("source-health: all-clear wording", "The last check read 1 source. All of them work.",
          build._ops_render_source_health(_sh_ok))
# v4.18: a webfetch-only source is listed as handled, never floated as a problem.
_sh_wf = {"last_updated": "x", "latest": {
    "ok-src": _sh["latest"]["ok-src"],
    "wf-src": {"id": "wf-src", "status": "active", "fetch_method": "webfetch", "class": "bridge-blocked",
               "action": "none", "content_verdict": "webfetch-only"}}}
_sh_wf_html = build._ops_render_source_health(_sh_wf)
assert_in("source-health: webfetch-only note", "1 source that this check cannot judge", _sh_wf_html)
assert_not_in("source-health: webfetch-only not a problem", "a problem", _sh_wf_html)

# ---------------------------------------------------------------------
# Repo-path links (2026-09-30): a link authored relative to the source file
# (an entry linking a sibling entry, an audit run record linking its report,
# an imported entry linking a retired /briefs/ route) reaches a real page.
# ---------------------------------------------------------------------
_rl = build._remap_repo_link
_saved_universe = (set(build._LINK_ENTRY_IDS), set(build._LINK_RUN_IDS), set(build._LINK_DAY_PAGES))
build._LINK_ENTRY_IDS.clear()
build._LINK_ENTRY_IDS.update({"2026-06-29/mozilla-0din-x", "2026-07-11/friendly-fire"})
build._LINK_RUN_IDS.clear()
build._LINK_RUN_IDS.update({"2026-07-18T1208Z-audit"})
build._LINK_DAY_PAGES.clear()
build._LINK_DAY_PAGES.update({"2026-05-25", "2026-06-29"})
assert_eq("repo-link: sibling entry, relative to the entry",
          _rl("../2026-06-29/mozilla-0din-x.md", "../../../", src_dir="entries/2026-07-11"),
          "../../../entries/2026-06-29/mozilla-0din-x/")
assert_eq("repo-link: unknown entry degrades to its day page",
          _rl("../2026-06-29/gone.md", "", src_dir="entries/2026-07-11"), "daily/2026-06-29/")
assert_eq("repo-link: unknown entry on a day without a page degrades to the archive",
          _rl("../2026-06-30/gone.md", "", src_dir="entries/2026-07-11"), "daily/")
assert_eq("repo-link: retired /briefs/<day>/ route with a day page",
          _rl("/briefs/2026-05-25/", "../../", src_dir="entries/2026-05-29"), "../../daily/2026-05-25/")
assert_eq("repo-link: retired /briefs/<day>/ route without a day page",
          _rl("/briefs/2026-05-26/", "../../", src_dir="entries/2026-05-29"), "../../daily/")
assert_eq("repo-link: retired /weekly/ route",
          _rl("/weekly/2026-W21/", "", src_dir="entries/2026-05-29"), "daily/")
assert_match("repo-link: audit report from a run record goes to GitHub",
             r"^https://github\.com/[^/]+/[^/]+/blob/main/docs/audits/2026-07-18-quality-audit\.md$",
             _rl("../../docs/audits/2026-07-18-quality-audit.md", "../../", src_dir="runs/2026-07-18"))
assert_eq("repo-link: sibling run record",
          _rl("2026-07-18T1208Z-audit.md", "../../", src_dir="runs/2026-07-18"),
          "../../runs/2026-07-18T1208Z-audit/")
assert_eq("repo-link: doc to doc, relative to docs/",
          _rl("pipeline.md#entry-lifecycle", "../../../", src_dir="docs"),
          "../../../about/docs/pipeline/#entry-lifecycle")
assert_eq("repo-link: the lists of documents and prompts are parts of the page About, a record's template is the list of records",
          [_rl(p, "../", src_dir="") for p in ("docs/", "docs/README.md", "prompts/", "docs/measurements/", "docs/adr/README.md", "docs/adr/0000-template.md")],
          ["../about/#docs", "../about/#docs", "../about/#prompts", "../about/#measurements", "../about/docs/adr/", "../about/docs/adr/"])
assert_eq("repo-link: absolute URL untouched",
          _rl("https://example.com/a.md", "", src_dir="entries/2026-07-11"), "https://example.com/a.md")
assert_eq("repo-link: fragment untouched", _rl("#sources", "", src_dir="docs"), "#sources")
_rl_entry = mk_entry("friendly-fire", day="2026-07-11", ts="2026-07-11T04:00:00Z",
                     body="Builds on [0DIN](../2026-06-29/mozilla-0din-x.md) and "
                          "[the brief](/briefs/2026-05-25/).")
_rl_card = render_entry_card(_rl_entry, prefix="../")
assert_in("repo-link: entry card routes a sibling-entry link",
          'href="../entries/2026-06-29/mozilla-0din-x/"', _rl_card)
assert_in("repo-link: entry card routes a retired brief link", 'href="../daily/2026-05-25/"', _rl_card)
_rl_feed = render_entry_card(_rl_entry, prefix="https://site.test/",
                             base_url="https://site.test/entries/2026-07-11/friendly-fire/")
assert_in("repo-link: feed card links absolute",
          'href="https://site.test/entries/2026-06-29/mozilla-0din-x/"', _rl_feed)
_rl_page = render_entry_page(
    _rl_entry, entries_by_id={}, registry={}, runs_by_id={}, day_pages=set(),
    site_url="https://site.test/", cachebust="x", prefix="../../../",
    canonical="https://site.test/entries/2026-07-11/friendly-fire/")
assert_in("repo-link: entry page resolves against the site root",
          'href="https://site.test/entries/2026-06-29/mozilla-0din-x/"', _rl_page)
_rl_run = mk_run("2026-07-18T1208Z-audit", date="2026-07-18", path="runs/2026-07-18/2026-07-18T1208Z-audit.md",
                 body="Report: [audit](../../docs/audits/2026-07-18-quality-audit.md).")
_rl_note = render_run_detail_page(_rl_run, run_entries=[], day_pages=set(), prefix="../../", canonical="https://site.test/runs/2026-07-18T1208Z-audit/", site_url="https://site.test/", cachebust="x")
assert_match("repo-link: the page of a run routes the audit report to GitHub",
             r'href="https://github\.com/[^"]+/blob/main/docs/audits/2026-07-18-quality-audit\.md"', _rl_note)

_feeds_page = build.render_feeds_page(site_url="https://x.example/", cachebust="t", prefix="../",
                                     canonical="https://x.example/feeds/")
assert_in("the feeds page lists the JSON and CSV endpoints", 'id="data"', _feeds_page)
for _ep in ("data/actions.json", "data/alerts.json", "data/hunts.json", "data/cves.csv", "attack/layer-7d.json"):
    assert_in(f"the feeds page links {_ep}", f'href="../{_ep}"', _feeds_page)
assert_in("the feeds page anchors the MISP section", 'id="misp"', _feeds_page)

# Daily feed (2026-09-30): the still-rolling UTC day has no day page yet, so
# it gets no item; completed days keep theirs.
_df_days = {"2026-07-02": [mk_entry("yesterday", day="2026-07-02", ts="2026-07-02T09:00:00Z")],
            "2026-07-03": [mk_entry("today-item", day="2026-07-03", ts="2026-07-03T09:00:00Z")]}
_df_xml, _ = build.build_daily_feed(_df_days, {}, site_url="https://x.example/", ref_ts=REF_TS)
assert_eq("daily feed is valid XML", _xml_validate(_df_xml), [])
assert_in("daily feed carries the completed day", "https://x.example/daily/2026-07-02/", _df_xml)
assert_not_in("daily feed skips the unfinished day", "daily/2026-07-03/", _df_xml)
_df_run = mk_run("2026-07-02T0900Z-intel", date="2026-07-02", body="Run notes body.")
_df_xml2, _ = build.build_daily_feed(_df_days, {"2026-07-02": [_df_run]},
                                     site_url="https://x.example/", ref_ts=REF_TS)
assert_not_in("daily feed leaves the run notes on the page of the run", "Run notes body.", _df_xml2)
assert_in("daily feed names its provenance and says where the notes stand",
          'AI-generated by 1 pipeline run, no human review. What each run checked and left out stands on its own page, linked from the '
          '<a href="https://x.example/daily/2026-07-02/">page of the day</a>.', _df_xml2)

build._LINK_ENTRY_IDS.clear(); build._LINK_ENTRY_IDS.update(_saved_universe[0])
build._LINK_RUN_IDS.clear(); build._LINK_RUN_IDS.update(_saved_universe[1])
build._LINK_DAY_PAGES.clear(); build._LINK_DAY_PAGES.update(_saved_universe[2])

# ---------------------------------------------------------------------
# Change signal + briefbook permalinks (2026-09-30)
# ---------------------------------------------------------------------
print("== change signal (last_changed_at) ==")
_LC_CORR = "2026-07-02T06:00:00Z"
_LC_INT = "2026-07-03T11:00:00Z"
E_LC = mk_entry(
    "lc-item", day="2026-06-20", ts="2026-06-20T10:00:00Z", priority="high",
    # A correction never moves updated_at, but it IS a change a poller must
    # see; an internal record is neither.
    updates=[{"at": _LC_CORR, "run_id": RUN2_ID, "type": "correction",
              "summary": "CVSS corrected.", "fields": ["cves", "body"]},
             {"at": _LC_INT, "run_id": RUN2_ID, "type": "improvement",
              "summary": "metadata", "fields": ["techniques"], "internal": True}],
    body="Body.\n\n## Correction — " + _LC_CORR + "\n\nCVSS corrected.",
)
assert_eq("last_changed_at: a correction moves it", build.entry_last_changed_at(E_LC), _LC_CORR)
assert_eq("last_changed_at: never-changed entry = discovered_at",
          build.entry_last_changed_at(E_HIGH), E_HIGH["discovered_at"])
assert_eq("latest_change_type: new", build.latest_change_type(E_HIGH), "new")
assert_eq("latest_change_type: internal record ignored", build.latest_change_type(E_LC), "correction")
assert_true("_entry_exploited: cisa-kev status counts",
            build._entry_exploited(mk_entry("kev-only", tags=[], cves=[{"id": "CVE-2026-1", "status": ["cisa-kev"]}])))
assert_true("_entry_kev", build._entry_kev(E_CRIT) and not build._entry_kev(E_HIGH))
assert_eq("_cve_min_record", build._cve_min_record(E_CRIT["cves"][0]),
          {"id": "CVE-2026-34038", "cvss": "9.9", "cvss_note": None, "cvss_version": None,
           "status": ["exploited", "patch-available", "cisa-kev"],
           "affected": "≤ v4.0.0-beta.420", "fixed": "v4.0.0-beta.469"})
for _raw, _want in (("9.8", ("9.8", None)),
                    ("9.8 (CVSS 3.1, VulnCheck CNA)", ("9.8", "9.8 (CVSS 3.1, VulnCheck CNA)")),
                    ("10.0 (CVSS 4.0)", ("10.0", "10.0 (CVSS 4.0)")),
                    ("n/a", (None, None)), (None, (None, None)),
                    ("Critical 20/25 (Drupal risk score)", (None, "Critical 20/25 (Drupal risk score)")),
                    ("medium (nginx.org rating)", (None, "medium (nginx.org rating)")),
                    ("75 (vendor)", (None, "75 (vendor)"))):
    assert_eq(f"cvss split: {_raw!r}", (build._cvss_score(_raw), build._cvss_note(_raw)), _want)
assert_in("a rating that is no CVSS score stands under its own name", "<dt>Severity</dt><dd>Critical 20/25 (Drupal risk score)</dd>",
          build._one_cve_facts({"cves": [{"id": "CVE-2026-1", "cvss": "Critical 20/25 (Drupal risk score)"}]}))
assert_not_in("n/a is no rating", "Severity", build._one_cve_facts({"cves": [{"id": "CVE-2026-1", "cvss": "n/a", "type": "rce"}]}))

_book2 = build_briefbook([E_CRIT, E_LC], [RUN], ref_ts=REF_TS, prefix="../",
                         site_url="https://x.example/")
_be2 = {x["id"]: x for x in _book2["entries"]}
assert_eq("briefbook permalink absolute", _be2[E_CRIT["id"]]["permalink"],
          "https://x.example/entries/2026-07-03/coolify-rce/")
assert_eq("briefbook markdown_permalink absolute", _be2[E_CRIT["id"]]["markdown_permalink"],
          "https://x.example/entries/2026-07-03/coolify-rce/index.md")
assert_eq("briefbook last_changed_at", _be2[E_LC["id"]]["last_changed_at"], _LC_CORR)
assert_eq("briefbook runs[].url is the run page", _book2["runs"][0]["url"], "../runs/2026-07-03T0412Z-intel/")

print("== alerts.json change signal ==")
# E_LC: discovered 2026-06-20 (outside the 7-day window), corrected
# 2026-07-02 (inside): it enters on the correction, not on updated_at.
_al2 = build_alerts([E_CRIT, E_HIGH, E_LC, E_NOTE], ref_ts=REF_TS, site_url="https://x.example/")
_al2m = {a["id"]: a for a in _al2["alerts"]}
assert_true("alerts: a correction inside the window brings the entry in", E_LC["id"] in _al2m)
assert_eq("alerts: last_changed_at emitted", _al2m[E_LC["id"]]["last_changed_at"], _LC_CORR)
assert_true("alerts: notable stays out", E_NOTE["id"] not in _al2m)
assert_eq("alerts: sorted by last_changed_at desc", [a["id"] for a in _al2["alerts"]][0], E_CRIT["id"])
_ac = _al2m[E_CRIT["id"]]
for field in ("permalink", "markdown_url", "kind", "actions", "affected_products", "cves",
              "exploited", "kev", "last_changed_at"):
    assert_true(f"alerts field `{field}`", field in _ac)
assert_eq("alerts: markdown_url absolute", _ac["markdown_url"],
          "https://x.example/entries/2026-07-03/coolify-rce/index.md")
assert_eq("alerts: kev flag", (_ac["kev"], _al2m[E_HIGH["id"]]["kev"]), (True, False))
assert_eq("alerts: cves carry fixed", _ac["cves"][0]["fixed"], "v4.0.0-beta.469")
assert_in("alerts comment: alert on a changed last_changed_at", "changed `last_changed_at`", _al2["_comment"])
_al_old = build_alerts([E_LC], ref_ts=datetime(2026, 7, 12, tzinfo=timezone.utc), site_url="https://x.example/")
assert_eq("alerts: a change older than 7 days drops out", _al_old["alerts"], [])

print("== actions.json ==")
E_ACT_NOTE = mk_entry(
    "notable-with-action", ts="2026-07-02T09:00:00Z", priority="notable",
    actions=["Block the vendor's legacy update endpoint at the proxy."],
    affected_products=["Microsoft SharePoint Server 2019", "Unknown Widget 3.1"],
)
E_ACT_OLD = mk_entry("stale-action", day="2026-06-01", ts="2026-06-01T09:00:00Z",
                     priority="critical", actions=["Old task."])
_act = build.build_actions([E_CRIT, E_HIGH, E_ACT_NOTE, E_ACT_OLD, E_LC], ref_ts=REF_TS,
                           site_url="https://x.example/", registry=_preg)
_ids = [it["id"] for it in _act["items"]]
assert_eq("actions: window_days", _act["window_days"], 14)
assert_eq("actions: only entries with a task, in the window, priority-ranked",
          _ids, [E_CRIT["id"], E_ACT_NOTE["id"]])
_ai = {it["id"]: it for it in _act["items"]}
_crit_it = _ai[E_CRIT["id"]]
for field in ("id", "permalink", "markdown_url", "priority", "kind", "headline", "summary",
              "last_changed_at", "change", "immediate_action", "actions", "exploited", "kev",
              "cves", "affected_products", "product_keys", "techniques", "classification",
              "verification"):
    assert_true(f"actions item field `{field}`", field in _crit_it)
assert_eq("actions: change type of an updated entry", _crit_it["change"], "update")
assert_eq("actions: change type of a new entry", _ai[E_ACT_NOTE["id"]]["change"], "new")
assert_eq("actions: immediate_action carried", _crit_it["immediate_action"]["title"], "Patch Coolify now")
assert_eq("actions: exploited + kev", (_crit_it["exploited"], _crit_it["kev"]), (True, True))
assert_eq("actions: product_keys resolve through the registry",
          _ai[E_ACT_NOTE["id"]]["product_keys"], ["product:microsoft-sharepoint"])
assert_eq("actions: affected_products kept verbatim",
          _ai[E_ACT_NOTE["id"]]["affected_products"],
          ["Microsoft SharePoint Server 2019", "Unknown Widget 3.1"])
assert_eq("actions: null immediate_action without one", _ai[E_ACT_NOTE["id"]]["immediate_action"], None)
assert_true("actions: absolute permalink", _crit_it["permalink"].startswith("https://x.example/entries/"))
assert_eq("entry_product_links: unknown product has no key",
          build.entry_product_links(E_ACT_NOTE, _preg)[1], ("Unknown Widget 3.1", ""))

print("== entry page run link ==")
_rp = render_entry_page(
    E_HIGH, entries_by_id={}, registry={}, runs_by_id={RUN["run_id"]: RUN}, day_pages=set(),
    site_url="https://x.example/", cachebust="t", prefix="../../../",
    canonical="https://x.example/entries/2026-07-03/fortibleed-campaign/")
assert_in("Produced by links the run page", 'href="../../../runs/2026-07-03T0412Z-intel/"', _rp)
assert_not_in("Produced by no longer needs the ops script", "ops/#run=", _rp)
_rp2 = render_entry_page(
    E_HIGH, entries_by_id={}, registry={}, runs_by_id={}, day_pages=set(),
    site_url="https://x.example/", cachebust="t", prefix="../../../",
    canonical="https://x.example/entries/2026-07-03/fortibleed-campaign/")
assert_not_in("a run without a record is named, not linked", 'href="../../../runs/2026-07-03T0412Z-intel/"', _rp2)
assert_in("a run without a record is still named", "<dt>Run</dt><dd>2026-07-03T0412Z-intel</dd>", _rp2)

print("== cves.json ==")
E_CVE_OLD = mk_entry(
    "cve-first", day="2026-06-30", ts="2026-06-30T09:00:00Z", priority="notable",
    cves=[{"id": "CVE-2026-34038", "cvss": "9.1", "status": ["patch-available"],
           "affected": "≤ v4.0.0-beta.400", "fixed": ""}],
    affected_products=["Microsoft SharePoint Server"],
)
_cp = build.build_cves_payload([E_CRIT, E_CVE_OLD, E_HIGH], ref_ts=REF_TS, registry=_preg)
_c = _cp["cves"]["CVE-2026-34038"]
assert_eq("cves.json: only CVEs the store analyses", sorted(_cp["cves"]), ["CVE-2026-34038"])
_na = {"discovered_at": "2026-07-02T09:00:00Z", "cves": [{"id": "CVE-2026-34038", "cvss": "n/a"}]}
_old98 = {"discovered_at": "2026-07-01T09:00:00Z", "cves": [{"id": "CVE-2026-34038", "cvss": "9.8 (CVSS 3.1)"}]}
assert_eq("cve_facts: a later n/a never hides an earlier score",
          (build.cve_facts("CVE-2026-34038", [_old98, _na])["cvss"],
           build.cve_facts("CVE-2026-34038", [_old98, _na])["cvss_note"]), ("9.8", "9.8 (CVSS 3.1)"))
assert_eq("cves.json: the score comes from the newest citing entry", _c["cvss"], "9.9")
# Fix and Affected are per finding: the newest entry never speaks for another product.
_PHP = mk_entry("php-flaw", day="2026-06-01", ts="2026-06-01T09:00:00Z", priority="high", headline="PHP flaw exploited",
                cves=[{"id": "CVE-2026-7", "status": ["patch-available"], "affected": "PHP 8.5 before 8.5.12", "fixed": "8.5.12"}],
                affected_products=["PHP"])
_XRX = mk_entry("printer-fix", day="2026-07-02", ts="2026-07-02T09:00:00Z", priority="notable", headline="Printers get the PHP fix",
                cves=[{"id": "CVE-2026-7", "status": ["patch-available"], "affected": "Example AltaPrint on 122 builds", "fixed": "release 123"}],
                affected_products=["Example AltaPrint", "Example Unrelated Suite"])
_SAY = mk_entry("campaign", day="2026-07-03", ts="2026-07-03T09:00:00Z", priority="critical", headline="A campaign uses the flaw",
                cves=[{"id": "CVE-2026-7", "status": ["exploited"]}], affected_products=["Something Else"])
_multi = build.cve_facts("CVE-2026-7", [_PHP, _XRX, _SAY])
assert_eq("cve_facts: one row per finding that states a fix or a version, the highest priority first",
          [(r["entry_id"], r["products"], r["affected"], r["fixed"]) for r in _multi["by_entry"]],
          [(_PHP["id"], ["PHP"], "PHP 8.5 before 8.5.12", "8.5.12"),
           (_XRX["id"], ["Example AltaPrint"], "Example AltaPrint on 122 builds", "release 123")])
assert_eq("cve_facts: where findings differ, each fix names its product", _multi["fixed"],
          "PHP: 8.5.12 | Example AltaPrint: release 123")
assert_eq("cve_facts: one entry reads as before", {k: build.cve_facts("CVE-2026-7", [_PHP])[k] for k in ("affected", "fixed", "by_entry")},
          {"affected": "PHP 8.5 before 8.5.12", "fixed": "8.5.12", "by_entry": []})
assert_eq("cve_facts: an entry that states neither changes nothing", build.cve_facts("CVE-2026-7", [_PHP, _SAY])["by_entry"], [])
_twin = dict(_XRX, cves=[dict(_PHP["cves"][0])])
assert_eq("cve_facts: two findings that say the same need no list",
          (build.cve_facts("CVE-2026-7", [_PHP, _twin])["by_entry"], build.cve_facts("CVE-2026-7", [_PHP, _twin])["fixed"]), ([], "8.5.12"))
_nofix = dict(_XRX, cves=[{"id": "CVE-2026-7", "status": ["no-patch"], "affected": "Example AltaPrint on 122 builds"}])
assert_eq("cve_facts: the fix of one product never stands unnamed when another has none",
          build.cve_facts("CVE-2026-7", [_PHP, _nofix])["fixed"], "PHP: 8.5.12")
_nolabel = dict(_XRX, affected_products=["Vendor Gadget", "Vendor Widget"])
assert_eq("cve_facts: a product the record does not name is not guessed, the finding's title stands in",
          (build.cve_facts("CVE-2026-7", [_PHP, _nolabel])["by_entry"][1]["products"], build.cve_facts("CVE-2026-7", [_PHP, _nolabel])["fixed"]),
          ([], "PHP: 8.5.12 | Printers get the PHP fix: release 123"))
assert_eq("products a row names: vendor names of two words, and no match on a common last word", build._products_named(
    {"affected_products": ["Palo Alto Networks PAN-OS", "Citrix NetScaler ADC", "Microsoft Windows Server", "Example Gateway Suite"]},
    {"affected": "PAN-OS 12.2", "fixed": "NetScaler ADC 14.1 on any server"}), ["Palo Alto Networks PAN-OS", "Citrix NetScaler ADC"])
_same = dict(_XRX, cves=[dict(_XRX["cves"][0], fixed="8.5.12")])
assert_eq("CVE page: a fix the findings share stands in the facts, the versions in the list",
          [v for k, v, _s in build.entity_facts({"key": "CVE-2026-7", "type": "cve"}, [_PHP, _same], prefix="") if k in ("Fix", "Affected")],
          ["8.5.12", '<a href="#by-finding">Listed per finding</a>'])
_mp = build.build_cves_payload([_PHP, _XRX, _SAY], ref_ts=REF_TS, registry=_preg)
assert_eq("cves.json carries the rows", [r["entry_id"] for r in _mp["cves"]["CVE-2026-7"]["by_entry"]], [_PHP["id"], _XRX["id"]])
assert_in("cves.json documents them", "by_entry[]", _mp["_comment"])
_formula = {**_mp, "cves": {**_mp["cves"]}}
_fk = next(iter(_formula["cves"]))
for _cell in ("=1+1", "+1", "-1", "@SUM(A1)", " \t=1+1"):
    _formula["cves"][_fk] = {**_mp["cves"][_fk], "affected": _cell}
    assert_in(f"a spreadsheet does not run {_cell!r}", ",'" + _cell.strip(), build.cves_csv(_formula, site_url="https://x.example/"))
assert_in("cves.csv labels each fix", "PHP: 8.5.12 | Example AltaPrint: release 123", build.cves_csv(_mp, site_url="https://x.example/"))
_cve_ent = {"key": "CVE-2026-7", "type": "cve", "title": "CVE-2026-7", "appearances": [{}, {}, {}]}
_mrows = {label: value for label, value, _s in build.entity_facts(_cve_ent, [_SAY, _XRX, _PHP], prefix="../../")}
assert_eq("CVE page: Fix and Affected point at the list", [_mrows[k] for k in ("Fix", "Affected")],
          ['Fix available, <a href="#by-finding">listed per finding</a>', '<a href="#by-finding">Listed per finding</a>'])
_mh = build.render_cve_by_finding(_multi["by_entry"], prefix="../../")
assert_eq("CVE page: every finding with its product, fix and link", [w for w in (
    'id="by-finding"', f'href="../../entries/{_PHP["id"]}/"', f'href="../../entries/{_XRX["id"]}/"', "PHP 8.5 before 8.5.12", "release 123",
    "Example AltaPrint") if w not in _mh], [])
_todo = dict(_XRX, actions=["Install release 123."])
assert_match("CVE page: the facts link the list, and the list stands after them and the tasks", r'(?s)id="do-now".*href="#by-finding".*id="by-finding".*id="findings"',
             build.render_entity_page(_cve_ent, matching_entries=[_PHP, _todo], entries_by_id={e["id"]: e for e in (_PHP, _todo)}, registry={},
                                      site_url="https://x.example/", cachebust="t", prefix="../../", canonical="https://x.example/entities/CVE-2026-7/"))
assert_eq("CVE page: a CVE with one statement has no list", build.render_cve_by_finding([], prefix="../../"), "")
assert_in("CVE page: a finding without a fix says so", "None stated",
          build.render_cve_by_finding(build.cve_facts("CVE-2026-7", [_PHP, _nofix])["by_entry"], prefix="../../"))
_long = build.render_cve_by_finding([dict(_multi["by_entry"][0], entry_id=f"2026-06-01/e{i}", products=[f"Product {i}"]) for i in range(9)], prefix="../../")
assert_eq("CVE page: a long list folds, and the fold names what it holds",
          (_long.split("<details", 1)[0].count('href="../../entries/'), _long.count('href="../../entries/'),
           "Product 8" in re.search(r'<details[^>]*><summary>(.*?)</summary>', _long).group(1)), (build.CVE_FINDINGS_OPEN, 9, True))
assert_eq("CVE page: one finding shows its fix as before", [v for k, v, _s in build.entity_facts(_cve_ent, [_PHP], prefix="../../") if k in ("Fix", "Affected")],
          ["8.5.12", "PHP 8.5 before 8.5.12"])
# The product of a CVE in the rows of /vulnerabilities/: its own, never the first of the entry.
_PLUG = mk_entry("plugins", headline="Attacks on four plugins", affected_products=["Zeta Uploads", "Alpha Forms", "Podlove Podcast Publisher"], cves=[
    {"id": "CVE-2026-91", "affected": "Podlove Podcast Publisher up to 4.5.1", "fixed": "4.5.2"}, {"id": "CVE-2026-92", "affected": "Alpha Forms before 3.3"},
    {"id": "CVE-2026-93", "affected": "all versions"}, {"id": "CVE-2026-94", "affected": "Zeta Uploads and Alpha Forms before 2"}])
_LIBR = mk_entry("ships-it", headline="A product that ships the library", discovered_at="2026-08-01T04:00:00Z", affected_products=["Shop Cloud", "Shop Hub"], cves=[{"id": "CVE-2026-92", "affected": "Shop Cloud 22"}])
_FOLD = mk_entry("two-names", headline="Two names of one product", affected_products=["Solo Gateway", "Solo ADC"], cves=[{"id": "CVE-2026-97", "affected": "13.1 before 60"}])
_FREG = {"product:solo": {"key": "product:solo", "name": "Solo", "type": "product", "aliases": ["Solo Gateway", "Solo ADC"]}}
_ONEP = mk_entry("one-product", headline="One product", affected_products=["Solo Server"], cves=[{"id": "CVE-2026-95"}])
_BIGP = mk_entry("big", headline="Three named", affected_products=["Aa One", "Bb Two", "Cc Three"], cves=[{"id": "CVE-2026-96", "affected": "Aa One, Bb Two and Cc Three"}])
assert_eq("each CVE of a round-up has its own product, and none when no text names one", [build.cve_product(c, es, {}) for c, es in (
    ("CVE-2026-91", [_PLUG]), ("CVE-2026-92", [_PLUG]), ("CVE-2026-93", [_PLUG]), ("CVE-2026-94", [_PLUG]), ("CVE-2026-95", [_ONEP]), ("CVE-2026-96", [_BIGP]))],
    ["Podlove Podcast Publisher", "Alpha Forms", "", "Zeta Uploads, Alpha Forms", "Solo Server", "Aa One, Bb Two and 1 more"])
assert_eq("the entry about the flaw counts before a later one of a product that ships it", build.cve_product("CVE-2026-92", [_LIBR, _PLUG], {}), "Alpha Forms")
assert_eq("two names of one registered product are one product", build.cve_product("CVE-2026-97", [_FOLD], _FREG, content_model.product_alias_index(_FREG)), "Solo")
# The CVSS version stands beside the score, where the row names it.
_V4 = mk_entry("scored-v4", headline="Scored", cves=[{"id": "CVE-2026-8", "cvss": 9.3, "cvss_version": 4.0, "status": []}])
assert_eq("cvss_version: a string, and only beside a score", [content_model.cvss_version(r) for r in (
    {"cvss": 9.3, "cvss_version": 4.0}, {"cvss": "9.8", "cvss_version": "3.1"}, {"cvss": "9.8"}, {"cvss": "n/a", "cvss_version": "3.1"},
    {"cvss": "9.8", "cvss_version": "vendor"})], ["4.0", "3.1", None, None, None])
assert_in("the table names it", 'data-l="CVSS 4.0">9.3', build.render_cve_table(dict(_V4, cves=_V4["cves"] * 2), prefix=""))
assert_in("fact strip names it", "CVSS 4.0: 9.3", {k: v for k, v, _s in build.entry_facts(_V4, prefix="", registry={})}["CVE"])
assert_in("ticket names it", "CVSS 4.0: 9.3", build.entry_ticket_md(_V4, "https://x.example/"))
_v4p = build.build_cves_payload([_V4], ref_ts=REF_TS, registry={})
assert_eq("the data files carry the version beside a bare score",
          [(r["cvss"], r["cvss_version"]) for r in (build._cve_min_record(_V4["cves"][0]), _v4p["cves"]["CVE-2026-8"])], [("9.3", "4.0")] * 2)
assert_true("cves.csv has it as its last column", build.cves_csv(_v4p, site_url="https://x.example/").splitlines()[1].endswith(",4.0"))
_two = build.cve_facts("CVE-2026-8", [_V4, dict(_V4, cves=[{"id": "CVE-2026-8", "cvss": "9.8"}])])
assert_eq("the version is the one of the score that shows", (_two["cvss"], _two["cvss_version"]), ("9.8", None))
assert_eq("CVE page: the version is in the label", [(k, v) for k, v, _s in build.entity_facts(
    {"key": "CVE-2026-8", "type": "cve"}, [_V4], prefix="") if k.startswith("CVSS")], [("CVSS 4.0", "9.3")])
assert_eq("cves.json: status union across citing records", _c["status_union"],
          ["cisa-kev", "exploited", "patch-available"])
assert_eq("cves.json: exploited + kev", (_c["exploited"], _c["kev"]), (True, True))
assert_eq("cves.json: max priority", _c["max_priority"], "critical")
assert_eq("cves.json: entry ids newest first", _c["entry_ids"], [E_CRIT["id"], E_CVE_OLD["id"]])
assert_eq("cves.json: products from citing entries", _c["products"], ["product:microsoft-sharepoint"])
assert_eq("cves.json: last_changed_at = newest change of any citing entry", _c["last_changed_at"], UPD_AT)
_E_NAMES = mk_entry(
    "cve-names-sibling", day="2026-07-01", ts="2026-07-01T09:00:00Z", priority="notable",
    cves=[{"id": "CVE-2026-34038", "cvss": "9.1", "status": ["patch-available"]}],
    body="The update also fixes CVE-2026-41001 and CVE-2026-34038.",
)
_cpm = build.build_cves_payload([E_CVE_OLD, _E_NAMES], ref_ts=REF_TS, registry=_preg)
assert_eq("cves.json: a CVE an entry only names is a mention, not an analysed row",
          (sorted(_cpm["cves"]), _cpm["mentions"].get("CVE-2026-41001")),
          (["CVE-2026-34038"], [_E_NAMES["id"]]))
assert_not_in("cves.json: a listed CVE named in the text is no mention", "CVE-2026-34038",
              " ".join(_cpm["mentions"]))

print("== data for a matcher: schemas (docs/matching.md) ==")
# The files a matcher reads each have a JSON Schema under site/schemas/. The
# checker below knows the words those schemas use and no other: a schema that
# uses a new word fails here, so that nobody believes a rule is checked that
# the checker passes over. Standard library only (docs/adr/0039).
_SCHEMA_ANNOTATIONS = {"$schema", "$id", "$defs", "title", "description"}
_SCHEMA_RULES = {"$ref", "type", "enum", "const", "pattern", "minimum", "minItems", "maxItems", "required", "properties", "additionalProperties",
                 "propertyNames", "items", "not", "dependentRequired"}
_SCHEMA_TYPES = {"object": dict, "array": list, "string": str, "boolean": bool, "null": type(None)}


def _is_type(v, name: str) -> bool:
    if name in ("integer", "number"):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and (name == "number" or float(v).is_integer())
    return isinstance(v, _SCHEMA_TYPES[name])


def schema_defects(schema: dict, value, root: dict | None = None, at: str = "$", rule: str = "#", seen: dict | None = None) -> list[tuple[str, str]]:
    """What `value` breaks of a JSON Schema, as (place in the value, rule of
    the schema). `seen`, when given, collects which place each part of the
    schema judged: {rule address: [place]}."""
    root = schema if root is None else root
    if unknown := set(schema) - _SCHEMA_ANNOTATIONS - _SCHEMA_RULES:
        raise ValueError(f"{rule}: the checker does not know {sorted(unknown)}")
    if "$ref" in schema:
        if not schema["$ref"].startswith("#/$defs/") or set(schema) - _SCHEMA_ANNOTATIONS - {"$ref"}:
            raise ValueError(f"{rule}: a $ref stands alone and points into $defs")
        return schema_defects(root["$defs"][schema["$ref"][8:]], value, root, at, schema["$ref"], seen)
    if seen is not None:
        seen.setdefault(rule, []).append(at)
    out: list[tuple[str, str]] = []
    if "type" in schema and not any(_is_type(value, t) for t in ([schema["type"]] if isinstance(schema["type"], str) else schema["type"])):
        out.append((at, f"{rule}/type"))
    if "const" in schema and (value != schema["const"] or type(value) is not type(schema["const"])):
        out.append((at, f"{rule}/const"))
    if "enum" in schema and value not in schema["enum"]:
        out.append((at, f"{rule}/enum"))
    if isinstance(value, str) and "pattern" in schema and not re.search(schema["pattern"], value):
        out.append((at, f"{rule}/pattern"))
    if isinstance(value, (int, float)) and not isinstance(value, bool) and "minimum" in schema and value < schema["minimum"]:
        out.append((at, f"{rule}/minimum"))
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            out.append((at, f"{rule}/minItems"))
        if len(value) > schema.get("maxItems", len(value)):
            out.append((at, f"{rule}/maxItems"))
        if "items" in schema:
            for i, x in enumerate(value):
                out += schema_defects(schema["items"], x, root, f"{at}[{i}]", f"{rule}/items", seen)
    if isinstance(value, dict):
        out += [(at, f"{rule}/required/{k}") for k in schema.get("required", []) if k not in value]
        out += [(at, f"{rule}/dependentRequired/{k}/{d}") for k, deps in schema.get("dependentRequired", {}).items() if k in value for d in deps if d not in value]
        for k, x in value.items():
            if "propertyNames" in schema:
                out += schema_defects(schema["propertyNames"], k, root, f"{at}.{k}", f"{rule}/propertyNames", None)
            if k in schema.get("properties", {}):
                out += schema_defects(schema["properties"][k], x, root, f"{at}.{k}", f"{rule}/properties/{k}", seen)
            elif isinstance(schema.get("additionalProperties"), dict):
                out += schema_defects(schema["additionalProperties"], x, root, f"{at}.{k}", f"{rule}/additionalProperties", seen)
    if "not" in schema and not schema_defects(schema["not"], value, root, at, f"{rule}/not"):
        out.append((at, f"{rule}/not"))
    return out


def _schema_parts(schema: dict, root: dict, rule: str = "#"):
    """(rule address, schema) of every part of a schema that judges a value."""
    if "$ref" in schema:
        return
    yield rule, schema
    for k, s in (schema.get("properties") or {}).items():
        yield from _schema_parts(s, root, f"{rule}/properties/{k}")
    for k in ("items", "additionalProperties"):
        if isinstance(schema.get(k), dict):
            yield from _schema_parts(schema[k], root, f"{rule}/{k}")
    if rule == "#":
        for k, s in (schema.get("$defs") or {}).items():
            yield from _schema_parts(s, root, f"#/$defs/{k}")


def _at(doc, place: str):
    """(holder, key) of a place that `schema_defects` names ($.a[0].b)."""
    steps = [int(i) if i else k for k, i in re.findall(r"\.([^.\[\]]+)|\[(\d+)\]", place[1:])]
    for s in steps[:-1]:
        doc = doc[s]
    return doc, steps[-1]


def broken_records(schema: dict, good) -> tuple[list[str], list[str]]:
    """One broken copy of `good` for each rule of `schema`, each checked:
    (rules that no part of `good` reaches, rules whose broken record the
    checker did not refuse). Both empty: every rule refuses a record."""
    seen: dict[str, list[str]] = {}
    assert schema_defects(schema, good, seen=seen) == []
    unreached, passed = [], []
    for rule, part in _schema_parts(schema, schema):
        if rule not in seen:
            unreached.append(rule)
            continue
        place = seen[rule][0]
        types = [part["type"]] if isinstance(part.get("type"), str) else part.get("type") or []
        breaks: list[tuple[str, object]] = []
        if types:
            breaks.append(("type", next(v for v in ([], {}, "x", 1.5, True, None) if not any(_is_type(v, t) for t in types))))
        if "const" in part:
            breaks.append(("const", "another value"))
        if "enum" in part:
            breaks.append(("enum", "no word of the list"))
        if "pattern" in part:
            breaks.append(("pattern", next(v for v in ("", "x y", "!", "0") if not re.search(part["pattern"], v))))
        if "minimum" in part:
            breaks.append(("minimum", part["minimum"] - 1))
        for word, value in breaks:
            bad = copy.deepcopy(good)
            if place == "$":
                bad = value
            else:
                holder, key = _at(bad, place)
                holder[key] = value
            if (place, f"{rule}/{word}") not in schema_defects(schema, bad):
                passed.append(f"{rule}/{word}")
        for word in ("minItems", "maxItems", "required", "propertyNames", "not"):
            if word not in part:
                continue
            for name in part["required"] if word == "required" else [None]:
                bad = copy.deepcopy(good)
                here = bad
                if place != "$":
                    holder, key = _at(bad, place)
                    here = holder[key]
                want = f"{rule}/{word}" + (f"/{name}" if name else "")
                where = place
                if word == "minItems":
                    del here[part["minItems"] - 1:]
                elif word == "maxItems":
                    here.extend([here[0]] * (part["maxItems"] + 1 - len(here)))
                elif word == "required":
                    here.pop(name)
                elif word == "propertyNames":
                    here["No Key!"] = copy.deepcopy(next(iter(here.values())))
                    where = f"{place}.No Key!"
                else:  # not {required: [...]}: the record gets every key that may not stand together
                    for k in part["not"]["required"]:
                        here.setdefault(k, "9.9")
                if not any(p == where and r.startswith(want) for p, r in schema_defects(schema, bad)):
                    passed.append(want)
        for name, deps in part.get("dependentRequired", {}).items():   # the key stays and each key it needs goes, one at a time
            for dep in deps:
                bad = copy.deepcopy(good)
                here = bad if place == "$" else (lambda holder, key: holder[key])(*_at(bad, place))
                if name not in here or dep not in here:
                    unreached.append(f"{rule}/dependentRequired/{name}/{dep}")
                    continue
                here.pop(dep)
                if (place, f"{rule}/dependentRequired/{name}/{dep}") not in schema_defects(schema, bad):
                    passed.append(f"{rule}/dependentRequired/{name}/{dep}")
    return unreached, passed


_sch = {p.name[:-12]: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "site" / "schemas").glob("*.schema.json"))}
assert_eq("site/schemas/ holds one schema for each file a matcher reads", sorted(_sch), ["cves", "entries", "vulns-facts", "vulns-index", "vulns-rows"])
assert_eq("each is a JSON Schema of the 2020-12 draft, says which file it is for, and names no address of its own (the build adds the one of the site)",
          [n for n, s in _sch.items() if s.get("$schema") != "https://json-schema.org/draft/2020-12/schema" or not s.get("title") or not s.get("description") or "$id" in s], [])
_bad_word = None
try:
    schema_defects({"type": "object", "minProperties": 1}, {})
except ValueError as _exc:
    _bad_word = str(_exc)
assert_eq("a schema with a word the checker does not know is refused, so no rule goes unchecked", _bad_word, "#: the checker does not know ['minProperties']")
assert_eq("the checker: a type, a number that is no integer, a truth value that is no number, a missing key, a key that is no id", (
    schema_defects({"type": ["string", "null"]}, None), schema_defects({"type": "integer"}, 1.5), schema_defects({"type": "number"}, True),
    schema_defects({"type": "object", "required": ["a"], "propertyNames": {"pattern": "^[a-z]$"}}, {"B": 1})),
    ([], [("$", "#/type")], [("$", "#/type")], [("$", "#/required/a"), ("$.B", "#/propertyNames/pattern")]))
# One whole record of each file, with every optional key, so that each rule of its schema has something to refuse.
_M_RANGE = {"scheme": "semver", "introduced": "2.0.0", "fixed": "2.4.1"}
_M_LAST = {"introduced": "0", "last_affected": "1.4"}
_M_GOOD = {
    "entries": {"_comment": "c", "schema": 1, "generated_at": "2026-07-04T08:00:00Z", "entries": [{
        "id": "2026-07-03/rowgate-ranges", "headline": "A headline", "kind": "vulnerability", "priority": "high", "legacy_unverified": False,
        "discovered_at": "2026-07-03T04:21:09Z", "updated_at": "2026-07-03T08:00:00Z",
        "last_changed_at": "2026-07-03T08:00:00Z", "permalink": "https://x.example/entries/2026-07-03/rowgate-ranges/",
        "markdown_url": "https://x.example/entries/2026-07-03/rowgate-ranges/index.md",
        "affected_products": [{"name": "Example Rowgate", "product_id": "product:rowgate", "vendor_id": "vendor:example"}],
        "cves": [{"id": "CVE-2099-88004", "affected": "2.0.0 before 2.4.1", "fixed": "2.4.1", "affected_ranges": [{"product": "Example Rowgate", "product_id": "product:rowgate", **_M_RANGE},
                                                                                                                       {"product": "Example Rowgate", "product_id": None, **_M_LAST}],
                  "fixed_versions": ["2.4.1"], "ranges_complete": True}]}],
        "products": {"product:rowgate": {"name": "Example Rowgate", "vendor_id": "vendor:example", "merged_into": "product:rowgate-suite", "aliases": ["Rowgate"],
                                         "cpe": ["cpe:2.3:a:example:rowgate"], "purl": ["pkg:generic/rowgate"], "summary": "A gateway.", "summary_source": "https://vendor.example/rowgate"}}},
    "cves": {"_comment": "c", "schema": 1, "generated_at": "2026-07-04T08:00:00Z", "mentions": {"CVE-2023-34362": ["2026-07-03/rowgate-ranges"]},
             "kev_catalogue": {"read_at": "2026-07-02T04:00:00Z", "listed": {"CVE-2099-88004": "2026-12-02"}},
             "cves": {"CVE-2099-88004": {"cvss": "9.4", "cvss_note": None, "cvss_version": "4.0", "status_union": ["exploited"], "exploited": True, "kev": True, "kev_since": "2026-12-02",
                                         "affected": "2.0.0 before 2.4.1", "fixed": "2.4.1", "products": ["product:rowgate"], "max_priority": "high", "entry_ids": ["2026-07-03/rowgate-ranges"],
                                         "last_changed_at": "2026-07-03T08:00:00Z", "triage": {"state": "entry", "since": "2026-07-03T04:21Z", "came_back": None},
                                         "by_entry": [{"entry_id": "2026-07-03/rowgate-ranges", "title": "T", "priority": "high", "products": ["Example Rowgate"], "affected": "a", "fixed": "f"}]}}},
    "vulns-index": {"_comment": "c", "schema": 1, "built": "2026-12-31T04:00:00Z", "today": "2026-12-31", "days": 90, "rows_since": "2026-11-27", "facts_since": "2026-12-01", "facts_unread": 0,
                    "facts_parts": [{"file": "facts/day/2026-12-01.json", "kind": "day", "pub": "2026-12-01", "lines": 2, "rows_listed": 2, "unread": 0, "bytes": 10, "sha256": "0" * 64, "damaged": False}],
                    "coverage": {"computed": True, "reviewed": False, "sources": ["cve-list"], "rows_from": "2026-11-27", "row_absent": "no statement", "facts_absent": "no statement",
                                 "facts_on_site": "listed", "facts_complete_from": "2026-10-02", "facts_store": "state/cve_facts/", "text": ["Words."]},
                    "status": "ok", "last_read": "2026-12-31T03:56:06Z", "unread_sources": ["github"],
                    "sources": [{"key": "kev", "name": "CISA KEV", "gives": "listings", "read_at": "2026-12-31T03:56:06Z", "ok": True, "missed": False}],
                    "holes": ["A hole."], "rules": {"lead": "l", "entry": "e", "list": []}, "families": [], "vendor_run": [], "totals": {"tracked": 3},
                    "counts": [{"day": "2026-12-01", "tracked": 3}], "words": {},
                    "parts": [{"file": "day/2026-12-01.json", "kind": "day", "day": "2026-12-01", "rows": 3, "bytes": 10, "sha256": "0" * 64, "damaged": False}]},
    "vulns-rows": {"schema": 1, "part": "day/2026-12-01", "rows": [{
        "id": "CVE-2099-88004", "pub": "2026-12-01", "vendor": "Example", "product": "Rowgate", "more": 2, "title": "A row", "score": [9.4, "4.0", "cna"],
        "exploited": {"by": ["kev"], "since": "2026-12-02"}, "poc": ["github"], "no_action": True, "src": ["cve"], "known": "network-edge", "rule": "exploited", "ref": "https://vendor.example/adv",
        "gone": "2026-12-20", "listed": "Rowgate", "status": "entry", "day": "2026-12-02", "what": "entry", "page": True, "also": ["GHSA-aaaa-bbbb-cccc"],
        "entry": ["2026-07-03/rowgate-ranges", "A headline"], "named_in": ["2026-07-03/rowgate-ranges", "A headline"], "fix": ["ok", "2.4.1"], "why": "w", "back": "2026-12-03"}]},
    "vulns-facts": {"schema": 1, "part": "facts/day/2026-12-01", "unread": ["CVE-2099-88008"], "lines": [{
        "id": "CVE-2099-88004", "cvss": [{"score": 9.4, "version": "4.0", "severity": "CRITICAL", "vector": "CVSS:4.0/AV:N", "by": "cna"}],
        "kev": {"added": "2026-12-02", "due": "2026-12-23", "ransomware": "Unknown"}, "links": {"kev": ["https://vendor.example/adv"], "ref": ["https://vendor.example/poc"]},
        "affected": [{"vendor": "Example", "product": "Rowgate", "vendor_id": "vendor:example", "product_id": "product:rowgate", "cpe": ["cpe:2.3:a:example:rowgate:*:*:*:*:*:*:*:*"], "cpe_cut": 2,
                      "package": "rowgate", "purl": "pkg:generic/rowgate", "collection": "https://packages.example/", "default": "unaffected", "ranges": [_M_RANGE, _M_LAST], "ranges_cut": 1,
                      "versions": ["1.9.9"], "versions_cut": 1, "fixed_versions": ["2.4.1"], "ranges_complete": False}],
        "cut": 3, "unstated": ["cvss"]}]},
}
for _n, _s in _sch.items():
    _unreached, _passed = broken_records(_s, _M_GOOD[_n])
    _count = sum(len(p.get("required", [])) + sum(k in p for k in ("type", "const", "enum", "pattern", "minimum", "minItems", "maxItems", "propertyNames", "not"))
                 + sum(len(d) for d in p.get("dependentRequired", {}).values()) for _, p in _schema_parts(_s, _s))
    assert_eq(f"{_n}.schema.json accepts a whole record, and each of its {_count} rules refuses a record that breaks it alone", (_unreached, _passed), ([], []))
assert_eq("a range with both ends, a row with a list where a version stands, and a product id that is no id are refused by name", (
    schema_defects(_sch["vulns-facts"], {"schema": 1, "part": "facts/day/x", "unread": [], "lines": [{"id": "CVE-2099-1", "affected": [{"ranges_complete": True, "ranges": [{"introduced": "1", "fixed": "2", "last_affected": "2"}]}]}]}),
    schema_defects(_sch["entries"], dict(_M_GOOD["entries"], products={"rowgate": {"name": "x"}}))[:1]),
    ([("$.lines[0].affected[0].ranges[0]", "#/$defs/range/not")], [("$.products.rowgate", "#/properties/products/propertyNames/pattern")]))
_m_row = _M_GOOD["entries"]["entries"][0]["cves"][0]
_m_prod = _M_GOOD["vulns-facts"]["lines"][0]["affected"][0]
assert_eq("the three structured keys of a CVE row stand together: a row with one or two of them is refused, a row with none passes", (
    [sorted({r for _, r in schema_defects(_sch["entries"]["$defs"]["cve"], {k: v for k, v in _m_row.items() if k not in gone}, _sch["entries"])})
     for gone in (("fixed_versions", "ranges_complete"), ("affected_ranges",), ("affected_ranges", "fixed_versions", "ranges_complete"))]),
    [["#/dependentRequired/affected_ranges/fixed_versions", "#/dependentRequired/affected_ranges/ranges_complete"],
     ["#/dependentRequired/fixed_versions/affected_ranges", "#/dependentRequired/ranges_complete/affected_ranges"], []])
assert_eq("a default that is none of the three words, and an address behind a claim that is no http or https address, are refused", (
    schema_defects(_sch["vulns-facts"]["$defs"]["product"], dict(_m_prod, default="maybe"), _sch["vulns-facts"]),
    schema_defects(_sch["vulns-facts"]["$defs"]["line"], dict(_M_GOOD["vulns-facts"]["lines"][0], links={"kev": ["javascript:alert(1)"], "ref": ["data:text/html,x"]}), _sch["vulns-facts"])),
    ([("$.default", "#/properties/default/enum")], [("$.links.kev[0]", "#/properties/links/properties/kev/items/pattern"), ("$.links.ref[0]", "#/properties/links/properties/ref/items/pattern")]))
assert_eq("a key that a schema does not name is allowed: a file may gain a key while schema stays 1",
          schema_defects(_sch["entries"], dict(_M_GOOD["entries"], later="x")), [])

print("== data for a matcher: data/entries.json ==")
_M_REG = {
    "product:rowgate": {"type": "product", "name": "Example Rowgate", "aliases": ["Rowgate", " "], "summary": "A gateway\n  for rows.",
                        "summary_source": "https://vendor.example/rowgate?a=1&b=2"},
    "product:rowbridge": {"type": "product", "name": "Example Rowbridge", "aliases": [], "summary": "A bridge.", "summary_source": "javascript:evil()"},
    "product:rowlamp": {"type": "product", "name": "Example Rowlamp", "aliases": []},
    "product:old-rowgate": {"type": "product", "name": "Old Rowgate", "aliases": [], "merged_into": "product:rowgate"},
    "actor:testfox": {"type": "actor", "name": "TestFox", "aliases": [], "summary": "An actor."},
}
E_RANGE = mk_entry(
    "rowgate-ranges", priority="high", affected_products=["Example Rowgate", "Example Rowbridge", "Old Rowgate", "Nobody Knows This 9"],
    cves=[{"id": "CVE-2099-88004", "cvss": "9.4", "vector": "zero-click", "auth": "pre-auth", "status": ["patch-available"], "affected": "2.0.0 before 2.4.1, and the 3 branch before 3.1.2", "fixed": "2.4.1, 3.1.2",
           "affected_ranges": [{"product": "Example Rowgate", "introduced": "2.0.0", "fixed": "2.4.1"},
                               {"product": "Example Rowbridge", "scheme": "semver", "introduced": "0", "last_affected": "1.9"},
                               {"product": "Nobody Knows This 9", "introduced": "5.0"}],
           "fixed_versions": ["2.4.1", "3.1.2"], "ranges_complete": False},
          {"id": "CVE-2099-88005", "cvss": "5.0", "vector": "zero-click", "auth": "post-auth", "status": ["patch-available"], "affected": "", "fixed": ""}])
assert_eq("the fixture entry is valid", content_model.validate_entry(E_RANGE, TAXONOMY), [])
_ei = build.build_entries_index([E_RANGE, E_CRIT, E_CVE_OLD], ref_ts=REF_TS, site_url="https://x.example/", registry=_M_REG,
                                names={"product:rowgate": {"cpe": ["cpe:2.3:a:example:rowgate"], "purl": ["pkg:generic/rowgate"]}}, vendors={"product:rowgate": "vendor:example"})
assert_eq("entries.json: its own keys, schema 1, the build's clock", (sorted(_ei), _ei["schema"], _ei["generated_at"]),
          (["_comment", "entries", "generated_at", "products", "schema"], 1, REF_TS.strftime("%Y-%m-%dT%H:%M:%SZ")))
assert_eq("one record for each entry, in the order of the ids whatever order they come in",
          ([e["id"] for e in _ei["entries"]], build.build_entries_index([E_CVE_OLD, E_CRIT, E_RANGE], ref_ts=REF_TS, site_url="https://x.example/", registry=_M_REG,
           names={"product:rowgate": {"cpe": ["cpe:2.3:a:example:rowgate"], "purl": ["pkg:generic/rowgate"]}}, vendors={"product:rowgate": "vendor:example"}) == _ei),
          (sorted(e["id"] for e in (E_RANGE, E_CRIT, E_CVE_OLD)), True))
_er = next(e for e in _ei["entries"] if e["id"] == E_RANGE["id"])
assert_eq("a record: id, headline, kind, priority, whether nobody re-verified it, the dates, and the two addresses of the finding", {k: v for k, v in _er.items() if k not in ("affected_products", "cves")}, {
    "id": "2026-07-03/rowgate-ranges", "headline": "Headline rowgate-ranges", "kind": "vulnerability", "priority": "high", "legacy_unverified": False, "discovered_at": "2026-07-03T04:21:09Z", "updated_at": None,
    "last_changed_at": "2026-07-03T04:21:09Z", "permalink": "https://x.example/entries/2026-07-03/rowgate-ranges/",
    "markdown_url": "https://x.example/entries/2026-07-03/rowgate-ranges/index.md"})
assert_eq("an entry that the build marks as not re-verified says so, with the key of the other data files, and every other entry says false",
          ([build.entry_index_record(dict(E_RANGE, legacy_unverified=_m_mark), site_url="https://x.example/", registry=_M_REG, prod_aliases=content_model.product_alias_index(_M_REG), vendors={})["legacy_unverified"]
            for _m_mark in (True, False)], {e["legacy_unverified"] for e in _ei["entries"]}), ([True, False], {False}))
assert_eq("an entry with an update names it, and the day of its last change", [(e["updated_at"], e["last_changed_at"]) for e in _ei["entries"] if e["id"] == E_CRIT["id"]],
          [(UPD_AT, build.entry_last_changed_at(E_CRIT))])
assert_eq("each product as the entry writes it, with the ids it resolves to: a folded key leads to the record that took it, an unknown name has null", _er["affected_products"], [
    {"name": "Example Rowgate", "product_id": "product:rowgate", "vendor_id": "vendor:example"},
    {"name": "Example Rowbridge", "product_id": "product:rowbridge", "vendor_id": None},
    {"name": "Old Rowgate", "product_id": "product:rowgate", "vendor_id": "vendor:example"},
    {"name": "Nobody Knows This 9", "product_id": None, "vendor_id": None}])
assert_eq("a cves[] row with the structured keys has them, each range with the id of its product", _er["cves"][0], {
    "id": "CVE-2099-88004", "affected": "2.0.0 before 2.4.1, and the 3 branch before 3.1.2", "fixed": "2.4.1, 3.1.2",
    "affected_ranges": [{"product": "Example Rowgate", "product_id": "product:rowgate", "introduced": "2.0.0", "fixed": "2.4.1"},
                        {"product": "Example Rowbridge", "product_id": "product:rowbridge", "scheme": "semver", "introduced": "0", "last_affected": "1.9"},
                        {"product": "Nobody Knows This 9", "product_id": None, "introduced": "5.0"}],
    "fixed_versions": ["2.4.1", "3.1.2"], "ranges_complete": False})
assert_eq("a row without them has no such key, never an empty list, and a text that the entry does not have is null",
          (_er["cves"][1], [sorted(c) for e in _ei["entries"] if e["id"] != E_RANGE["id"] for c in e["cves"]]),
          ({"id": "CVE-2099-88005", "affected": None, "fixed": None}, [["affected", "fixed", "id"]] * 2))
assert_eq("the products of the registry by key, with what each record has: a summary on one line, its source only as an http or https address, no empty alias",
          _ei["products"], {
              "product:rowgate": {"name": "Example Rowgate", "vendor_id": "vendor:example", "aliases": ["Rowgate"], "cpe": ["cpe:2.3:a:example:rowgate"], "purl": ["pkg:generic/rowgate"],
                                  "summary": "A gateway for rows.", "summary_source": "https://vendor.example/rowgate?a=1&b=2"},
              "product:rowbridge": {"name": "Example Rowbridge", "vendor_id": None, "summary": "A bridge."},
              "product:rowlamp": {"name": "Example Rowlamp", "vendor_id": None},
              "product:old-rowgate": {"name": "Old Rowgate", "merged_into": "product:rowgate"}})
assert_eq("what the builder writes passes its schema", schema_defects(_sch["entries"], json.loads(json.dumps(_ei))), [])
assert_eq("with_schema adds the number and keeps a file's own", (build.with_schema({"a": 1}), build.with_schema({"schema": 7})), ({"schema": 1, "a": 1}, {"schema": 7}))
assert_eq("an address from the store counts only as http or https in one piece", [build._http_address(u) for u in (
    "https://vendor.example/a?b=1", "http://vendor.example/", " https://vendor.example/a ", "javascript:evil()", "//evil.example/", "https://e.example/a b", 'https://e.example/"x', "ftp://e.example/", None, 7)],
    ["https://vendor.example/a?b=1", "http://vendor.example/", "https://vendor.example/a", "", "", "", "", "", "", ""])
# The vendor ids are those of the naming table (tools/vuln_names.py), read from a file as the build reads it.
with tempfile.TemporaryDirectory() as _td:
    _pn = Path(_td) / "product-names.yaml"
    _pn.write_text('vendors:\n  - key: "vendor:example"\n    name: "Example"\n    aliases: ["Example Corp"]\nproducts:\n  - key: "rowlamp"\n    name: "Rowlamp"\n'
                   '    registry: "product:rowlamp"\n    vendor: "vendor:example"\n    cve:\n      - "Example | Rowlamp | CVE"\n', encoding="utf-8")
    _pv = build.load_product_vendors(_pn, _M_REG)
    assert_eq("a product gets the vendor of its row in the naming table, else the vendor its name starts with, and a folded key none",
              (_pv.get("product:rowlamp"), _pv.get("product:rowgate"), "product:old-rowgate" in _pv, "actor:testfox" in _pv), ("vendor:example", "vendor:example", False, False))
    assert_eq("without the file no product has a vendor id, and nothing stops", build.load_product_vendors(Path(_td) / "none.yaml", _M_REG), {})

print("== data for a matcher: the finding page ==")
_M_KW = dict(registry=_M_REG)
_rp = _entry_html(E_RANGE, **_M_KW)
_facts_sec = re.search(r'(?s)<h2>Facts</h2>.*?</section>', _rp)[0]
assert_in("an entry with the structured keys shows them under its facts, behind one line", "<summary>Versions as data, 1 CVE</summary>", _facts_sec)
assert_eq("each range in words, with the product it is for, the fixed versions, and that the ranges are not all in plain words", [w for w in (
    "<p><b>CVE-2099-88004</b></p>", "<div>Example Rowgate: from <code>2.0.0</code> up to, not including, <code>2.4.1</code></div>",
    "<div>Example Rowbridge: from the first version up to and including <code>1.9</code> (version scheme semver)</div>",
    "<div>Nobody Knows This 9: from <code>5.0</code> with no end stated</div>", "<dt>Fixed in</dt><dd><code>2.4.1</code>, <code>3.1.2</code></dd>",
    "<dt>Ranges</dt><dd>Incomplete: the cited pages say more about affected versions than these ranges hold.") if w not in _facts_sec], [])
assert_not_in("the CVE of the entry without the keys has no part there", "CVE-2099-88005</b>", _facts_sec)
_e_full = copy.deepcopy(E_RANGE)
_e_full["cves"] = [dict(E_RANGE["cves"][0], affected_ranges=E_RANGE["cves"][0]["affected_ranges"][:1], ranges_complete=True)]
_e_none = copy.deepcopy(E_RANGE)
_e_none["cves"] = [dict(E_RANGE["cves"][0], affected_ranges=[], ranges_complete=False)]
assert_eq("complete ranges say so, a row with a fixed version and no range says that no range has its start, and one CVE needs no name", (
    [w for w in ("<summary>Versions as data</summary>", f"<dt>Ranges</dt><dd>{build.VERSIONS_COMPLETE}</dd>") if w not in build.render_versions_data(_e_full)],
    [w for w in (f"<dt>Ranges</dt><dd>{build.VERSIONS_NO_RANGE}</dd>", "<dt>Fixed in</dt>") if w not in build.render_versions_data(_e_none)],
    "<dt>Affected</dt>" in build.render_versions_data(_e_none), "CVE-2099-88004</b>" in build.render_versions_data(_e_full)), ([], [], False, False))
assert_in("a product with a summary is described under its name where the finding says what is affected, with the page it rests on as a link",
          '<ul class="names"><li><b><a href="../../../entities/product%3Arowgate/">Example Rowgate</a></b> <span>A gateway for rows.</span> <span class="muted">'
          '<a href="https://vendor.example/rowgate?a=1&amp;b=2" target="_blank" rel="noopener noreferrer">Source</a></span></li>',
          build.render_product_notes(E_RANGE, prefix="../../../", registry=_M_REG))
_pn_html = build.render_product_notes(E_RANGE, prefix="../../../", registry=_M_REG)
assert_eq("a product is described once, a source that is no http address is no link, and a product without a summary is not listed",
          (_pn_html.count("A gateway for rows."), "A bridge." in _pn_html, "javascript" in _pn_html, _pn_html.count(">Source</a>"), "Rowlamp" in _pn_html), (1, True, False, 1, False))
assert_in("the notes stand in the page", "A gateway for rows.", _rp)
# The facts line of a CVE, as the site publishes it: computed, and labelled so.
_M_LINE = copy.deepcopy(_M_GOOD["vulns-facts"]["lines"][0])
_M_LINE["cvss"].append({"score": 8.0, "version": "3.1", "by": "cisa"})
_M_LINE["links"]["ref"] = [f"https://vendor.example/poc/{i}" for i in range(7)]
build._FACTS.clear()
build._FACTS["CVE-2099-88004"] = _M_LINE
_rf = build.render_record_facts(E_RANGE, prefix="../../../")
assert_eq("a CVE with a facts line shows what public records state, under the label of the vulnerabilities page", [w for w in (
    "<summary>Public records, 1 CVE</summary>", f'<p class="small">{cve_stream.FACT_WORDS["label"]} They are not the sources of this finding.</p>', "<p><b>CVE-2099-88004</b></p>",
    "<dt>Score</dt><dd>9.4, CVSS 4.0, CRITICAL, by the record&#39;s author<div><code>CVSS:4.0/AV:N</code></div></dd>", "<dt>Score</dt><dd>8.0, CVSS 3.1, by CISA</dd>",
    "<dt>Score</dt><dd>No source that was read gives a score.</dd>", '<dt>CISA KEV</dt><dd>Listed on <time datetime="2026-12-02"', '<dt>Action due</dt><dd><time datetime="2026-12-23"',
    "<dt>Ransomware use</dt><dd>Unknown, in the catalogue&#39;s word</dd>",
    '<dt>Behind the listing</dt><dd><div><a href="https://vendor.example/adv" target="_blank" rel="noopener noreferrer">https://vendor.example/adv</a></div></dd>',
    '<a href="https://vendor.example/poc/4" target="_blank" rel="noopener noreferrer">', '<div><a href="../../../vulnerabilities/?q=CVE-2099-88004">and 2 more in the record</a></div>',
    '<dt>Products</dt><dd><a href="../../../vulnerabilities/?q=CVE-2099-88004">1 product with the versions of the record</a></dd>') if w not in _rf], [])
assert_not_in("it shows five addresses of a kind and not the sixth", "poc/5", _rf)
assert_in("and it stands under the facts of the page, after the versions of the finding",
          "They are not the sources of this finding.", re.search(r'(?s)<h2>Facts</h2>.*?</section>', _entry_html(E_RANGE, **_M_KW))[0].split("Versions as data")[-1])
build._FACTS["CVE-2099-88004"] = {"id": "CVE-2099-88004", "unstated": ["cvss", "affected"]}
assert_eq("a line that states neither a score nor a product says so in the words of the line", [w for w in (
    "<dt>Score</dt><dd>No source that was read gives a score.</dd>", "<dt>Products</dt><dd>The author&#39;s part of the record names no product, or the record was not read.</dd>")
    if w not in build.render_record_facts(E_RANGE, prefix="")], [])
# Hostile text in every field of a line, of the structured keys and of a product record: it stays text.
_M_EVIL = '"\'><img src=x onerror=evil()></textarea><script>evil()</script>\u2014\x07CODE3'
_M_EVIL_URL = 'https://evil.example/a"onmouseover="evil()'


def _m_poison(x, keep=()):
    if isinstance(x, dict):
        return {k: v if k in keep else _m_poison(v, keep) for k, v in x.items()}
    if isinstance(x, list):
        return [_m_poison(v, keep) for v in x]
    return x if not isinstance(x, str) else "javascript:evil()" if x.startswith("http") and "poc/0" in x else _M_EVIL_URL if x.startswith("http") else x + _M_EVIL


build._FACTS["CVE-2099-88004"] = _m_poison(_M_LINE, keep=("id",))
_e_evil = copy.deepcopy(E_RANGE)
_e_evil["affected_products"] = [p + _M_EVIL for p in E_RANGE["affected_products"]]
_e_evil["cves"][0]["affected_ranges"] = [dict(r, product=r["product"] + _M_EVIL, **({"scheme": r["scheme"] + _M_EVIL} if "scheme" in r else {})) for r in E_RANGE["cves"][0]["affected_ranges"]]
_reg_evil = {k: dict(r, name=r["name"] + _M_EVIL, **({"summary": r["summary"] + _M_EVIL} if "summary" in r else {}),
                     **({"summary_source": _M_EVIL_URL} if k == "product:rowgate" else {})) for k, r in _M_REG.items()}
_reg_evil["product:rowgate"]["aliases"] = [p + _M_EVIL for p in E_RANGE["affected_products"]]


class _Runs(HTMLParser):
    """What a browser would run or load of a text: a tag that is none of the page's own, a handler, a style, an address with a scheme that runs."""
    def __init__(self, text: str):
        super().__init__(convert_charrefs=True)
        self.hits: list[str] = []
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag not in ("details", "summary", "p", "b", "dl", "dt", "dd", "div", "code", "a", "time", "ul", "li", "span"):
            self.hits.append(f"<{tag}>")
        self.hits += [f"{tag} {k}={v}"[:80] for k, v in attrs if k.startswith("on") or k == "style" or not re.fullmatch(r"[a-zA-Z][\w-]*", k)
                      or k in ("href", "src") and re.match(r"\s*(?:javascript|data|vbscript):|//", v or "", re.I)]


_evil_html = (build.render_versions_data(_e_evil) + build.render_record_facts(_e_evil, prefix="../../../") + build.render_product_notes(_e_evil, prefix="../../../", registry=_reg_evil))
assert_eq("the parser of this test sees a tag, a handler and an address that runs", [len(_Runs(x).hits) for x in ("<img src=x>", "<p onclick=x>", '<a href="javascript:x">', "<p>&lt;img&gt;</p>")], [1, 1, 1, 0])
assert_eq("hostile text in every new field is on the page and is text: no tag, no handler, no address that runs, no link to an address in pieces", (
    _evil_html.count("evil()") > 20, _Runs(_evil_html).hits, re.findall(r'href="(?!\.\./\.\./\.\./|https://vendor\.example/)[^"]*"', _evil_html)), (True, [], []))
assert_eq("no control byte, no long dash and no placeholder of the renderer comes through from a public record",
          [w for w in ("\x07", "\u2014", "CODE3") if w in build.render_record_facts(_e_evil, prefix="")], [])
_ei_evil = build.build_entries_index([_e_evil], ref_ts=REF_TS, site_url="https://x.example/", registry=_reg_evil)
assert_eq("in entries.json the same text is data: the file parses to what went in, passes its schema, and an address in pieces is not given as an address", (
    json.loads(json.dumps(_ei_evil, sort_keys=True))["entries"][0]["affected_products"][0]["name"], schema_defects(_sch["entries"], json.loads(json.dumps(_ei_evil))),
    "summary_source" in _ei_evil["products"]["product:rowgate"], _ei_evil["products"]["product:rowgate"]["summary"]),
    ("Example Rowgate" + _M_EVIL, [], False, "A gateway for rows." + _M_EVIL))
for _odd in ({"id": "CVE-2099-88004", "cvss": "9.8", "kev": ["x"], "links": [1], "affected": {"a": 1}, "unstated": "cvss"},
             {"id": "CVE-2099-88004", "cvss": [7, {"score": "high", "by": 3, "vector": ["x"]}], "kev": {"added": 5, "due": None, "ransomware": {}}, "links": {"kev": "x", "ref": [None, 4]}, "affected": [3]}):
    build._FACTS["CVE-2099-88004"] = _odd
    assert_true("a line of another shape than the store writes renders and stops nothing", isinstance(build.render_record_facts(E_RANGE, prefix=""), str))
build._FACTS.clear()
# An entry without the keys, and a CVE without a line: the page is what it was, byte for byte.
assert_eq("an entry without the structured keys, without a facts line and without a described product gets nothing from the three parts",
          (build.render_versions_data(E_CRIT), build.render_record_facts(E_CRIT, prefix="../../../"), build.render_product_notes(E_CRIT, prefix="../../../", registry=_M_REG)), ("", "", ""))
_new_parts = {n: getattr(build, n) for n in ("render_versions_data", "render_record_facts", "render_product_notes")}
_with = [_entry_html(e, **_M_KW) for e in (E_CRIT, E_CVE_OLD, E_HIGH)]
for _n in _new_parts:
    setattr(build, _n, lambda *a, **k: "")
_without = [_entry_html(e, **_M_KW) for e in (E_CRIT, E_CVE_OLD, E_HIGH)]
_range_without = _entry_html(E_RANGE, **_M_KW)
for _n, _f in _new_parts.items():
    setattr(build, _n, _f)
assert_eq("so its page is byte for byte the page without them, and the page of the entry with the keys is not", ([a == b for a, b in zip(_with, _without)], _range_without == _rp), ([True] * 3, False))
assert_eq("facts_of reads the lines of the wanted CVEs from the parts as the site writes them, and passes over a line that does not parse", build.facts_of({
    "facts/day/2026-12-01.json": '{"schema":1,"part":"facts/day/2026-12-01","lines":[{"id":"CVE-2099-88001","cut":2},\n{"id":"CVE-2099-88004","unstated":["cvss"]},\n{"id":"CVE-2099-88006",broken}],"unread":[]}\n',
    "facts/older/2026-06.json": '{"schema":1,"part":"facts/older/2026-06","lines":[],"unread":[]}\n'}, {"CVE-2099-88004", "CVE-2099-88006", "CVE-2099-88007"}),
    {"CVE-2099-88004": {"id": "CVE-2099-88004", "unstated": ["cvss"]}})
_pe = lambda reg: build.render_entity_page(  # noqa: E731
    {"key": "product:rowgate", "type": "product", "title": "Example Rowgate", "summary": "A gateway for rows.", "appearances": []}, matching_entries=[E_RANGE], registry=reg,
    site_url="https://x.example/", cachebust="t", prefix="../../", canonical="https://x.example/entities/x/")
assert_eq("the page of a product names the page its description rests on, and one that is no http address not at all", (
    '<dt>Described by</dt><dd><a href="https://vendor.example/rowgate?a=1&amp;b=2" target="_blank" rel="noopener noreferrer">vendor.example</a></dd>' in _pe(_M_REG),
    "Described by" in _pe(_reg_evil), "Described by" in _pe({})), (True, False, False))

print("== data for a matcher: no entry on file reads differently ==")
# The store test. Every entry on file: the three new parts of its page are
# there only for what they are made for (a cves[] row with the structured
# keys, a product whose record says what it is), and empty for every other
# entry, whose page is then the page from before (the test above). Its record
# in data/entries.json holds the entry's own products and texts, and the
# structured keys only where the entry has them. No facts line is loaded
# here: a CVE without one shows none. It expects no number of entries: the
# store of an organization's own instance may be empty or hold other entries.
_st_reg = content_model.load_registry()
_st_alias = content_model.product_alias_index(_st_reg)
_st_entries = [build.normalise_entry_text(e) for e in content_model.collect_entries()]
build._FACTS.clear()
_st_pending = build.load_legacy_pending(ROOT / "state" / "legacy_review.json")   # as main() marks them
for _st_e in _st_entries:
    if _st_e["id"] in _st_pending:
        _st_e["legacy_unverified"] = True
_st_index = build.build_entries_index(_st_entries, ref_ts=REF_TS, site_url="https://x.example/", registry=_st_reg, prod_aliases=_st_alias)
_st_rec = {e["id"]: e for e in _st_index["entries"]}
_st_moved: list[tuple[str, str]] = []
_st_keys = _st_notes = 0
for _st_e in _st_entries:
    _st_rows = [c for c in _st_e.get("cves") or [] if isinstance(c, dict) and c.get("id")]
    _st_has = any(content_model.has_range_keys(c) for c in _st_rows)
    _st_described = any((_st_reg.get(k) or {}).get("summary") for _st_n, k in build.entry_product_links(_st_e, _st_reg, _st_alias))
    _st_keys, _st_notes = _st_keys + _st_has, _st_notes + _st_described
    if bool(build.render_versions_data(_st_e)) != _st_has:
        _st_moved.append((_st_e["id"], "the versions as data"))
    if build.render_record_facts(_st_e, prefix="../../../"):
        _st_moved.append((_st_e["id"], "the public record without a line"))
    if bool(build.render_product_notes(_st_e, prefix="../../../", registry=_st_reg, prod_aliases=_st_alias)) != _st_described:
        _st_moved.append((_st_e["id"], "what its product is"))
    _st_one = _st_rec[_st_e["id"]]
    if [tuple(k in r for k in content_model.RANGE_ROW_KEYS) for r in _st_one["cves"]] != [(content_model.has_range_keys(c),) * 3 for c in _st_rows]:
        _st_moved.append((_st_e["id"], "a structured key that the entry does not have, or a missing one"))
    if [(r["id"], r["affected"], r["fixed"]) for r in _st_one["cves"]] != [(str(c["id"]), str(c.get("affected") or "") or None, str(c.get("fixed") or "") or None) for c in _st_rows]:
        _st_moved.append((_st_e["id"], "the texts of a CVE row"))
    if [a["name"] for a in _st_one["affected_products"]] != [str(p) for p in _st_e.get("affected_products") or []] or _st_one["last_changed_at"] != build.entry_last_changed_at(_st_e):
        _st_moved.append((_st_e["id"], "its products or its last change"))
    if _st_one["headline"] != str(_st_e.get("headline") or "") or _st_one["legacy_unverified"] is not (_st_e["id"] in _st_pending):
        _st_moved.append((_st_e["id"], "its headline, or whether an audit re-verified it"))
_st_marked = sum(e["legacy_unverified"] for e in _st_index["entries"])
assert_eq(f"{len(_st_entries)} entries on file: {_st_keys} with versions as data, {_st_notes} with a described product, {_st_marked} marked as not re-verified, "
          f"{sum(not e['cves'] for e in _st_index['entries'])} without a CVE row, and every other page as before", _st_moved[:5], [])
assert_eq("the file of the entries of the store passes its schema, and so does each product of the registry", schema_defects(_sch["entries"], json.loads(json.dumps(_st_index)))[:5], [])
assert_eq("a second making of it gives the same bytes", json.dumps(build.build_entries_index(list(reversed(_st_entries)), ref_ts=REF_TS, site_url="https://x.example/", registry=_st_reg), sort_keys=True)
          == json.dumps(_st_index, sort_keys=True), True)

print("== run links only to run pages ==")
_saved_runs = set(build._LINK_RUN_IDS)
build._LINK_RUN_IDS.clear()
build._LINK_RUN_IDS.update({"2026-07-03T0412Z-intel"})
_ub = build.render_update_block(E_CRIT, E_CRIT["updates"][0], None, prefix="../")
assert_not_in("update block: a run without a record is not linked", 'href="../runs/' + RUN2_ID, _ub)
assert_in("update block: the run is still named", "run " + RUN2_ID, _ub)
_chg = render_changes_page([E_CRIT], site_url="https://x.example/", cachebust="t", prefix="../",
                           canonical="https://x.example/changes/")
assert_not_in("changes page: no link to a missing run page", 'href="../runs/' + RUN2_ID, _chg)
build._LINK_RUN_IDS.clear()
build._LINK_RUN_IDS.update(_saved_runs)

print("== landing action items ==")
E_CRIT_OLD = mk_entry(
    "weekend-critical", day="2026-06-29", ts="2026-06-29T09:00:00Z", priority="critical",
    immediate_action={"title": "Isolate the weekend appliance", "action": "Pull it off the network."},
)
E_CRIT_STALE = mk_entry("stale-critical", day="2026-06-20", ts="2026-06-20T09:00:00Z",
                        priority="critical")
_land = _landing([E_CRIT, E_HIGH, E_CRIT_OLD, E_CRIT_STALE])
assert_not_in("the feed follows the reading window (a 4-day-old critical stays out)", "Isolate the weekend appliance", _land)
assert_not_in("a critical older than 7 days stays out", "entries/2026-06-20/stale-critical/", _land)
assert_in("the Tasks tab has its panel", 'id="action-items"', _land)
assert_match("the tab counts the tasks", r'Tasks <span data-count="tasks">1</span>', _land)
assert_in("landing task text", "Patch Coolify to", _land)
assert_true("the tasks sit below the feed",
            _land.index('data-action-items') > _land.index("data-brief-timeline>"))
assert_in("the checklist copy button needs the script", '<button class="btn js" type="button" data-copy-actions>Copy as checklist</button>', _land)
_brief_js = (ROOT / "site" / "assets" / "js" / "brief.js").read_text(encoding="utf-8")
assert_in("tasks keep done marks in this browser", "var DONE_KEY = 'cti-actions-done';", _brief_js)
assert_in("a done task copies as a ticked checklist item", "'- [x] ' : '- [ ] '", _brief_js)
assert_in("the landing reads the slim timeline payload", '"briefbook_url": "data/timeline.json"', _land)
assert_in("the landing names its keyboard shortcuts", 'Keys: <kbd>j</kbd>', _land)
_script = lambda n: (ROOT / "site" / "assets" / "js" / f"{n}.js").read_text(encoding="utf-8")  # noqa: E731
for _hook in re.findall(r"data-(?:window|action|order|view|brief|copy|tab)[a-z-]*", _land):
    if _hook != "data-window-end":
        assert_true(f"a script knows the hook {_hook}", _hook in _brief_js + _script("app"))
_land_none = _landing([E_HIGH])
assert_in("no task in the window: the note shows", '<div data-action-empty><p', _land_none)
assert_in("and the empty list is there for a wider window", '<div data-action-list></div>', _land_none)
_ai_html, _ai_n = build.render_action_items([E_HIGH, E_CRIT], prefix="../../")
assert_eq("render_action_items counts tasks", _ai_n, 1)
assert_in("render_action_items list", '<ul class="action-list" data-action-list>', _ai_html)
assert_eq("render_action_items: nothing to do renders nothing", build.render_action_items([E_HIGH], prefix=""), ("", 0))

print("== live page order: server and brief.js choose and order the same rows ==")
_ORD_OLD_RUN = "2026-07-02T0412Z-intel"
_ORD_RUNS = [RUN, dict(RUN, run_id=_ORD_OLD_RUN, date="2026-07-02",
                       started="2026-07-02T04:12:00Z", completed="2026-07-02T05:10:00Z")]


def _ord(slug, pri, ts, regions, run_id=RUN["run_id"], **kw):
    return mk_entry(slug, day=ts[:10], ts=ts, priority=pri, regions=regions, run_id=run_id,
                    actions=[f"Do {slug}."], **kw)


# One fire writes its critical entry first, so it carries the oldest stamp.
O_CRIT = _ord("ord-crit", "critical", "2026-07-03T04:20:00Z", ["global"],
              immediate_action={"title": "Block it", "action": "Block it now."})
O_HIGH = _ord("ord-high", "high", "2026-07-03T04:25:00Z", ["global"])
O_NOTE = _ord("ord-note", "notable", "2026-07-03T04:30:00Z", ["switzerland"])
O_ROUT = _ord("ord-rout", "routine", "2026-07-03T04:35:00Z", ["switzerland"])
O_NOTE2 = _ord("ord-note2", "notable", "2026-07-03T04:40:00Z", ["global"])
# The fire before.
O_PREV = _ord("ord-prev", "critical", "2026-07-02T04:20:00Z", ["switzerland"], run_id=_ORD_OLD_RUN,
              immediate_action={"title": "Patch it", "action": "Patch it now."})
_ORD_ALL = [O_NOTE, O_PREV, O_ROUT, O_CRIT, O_NOTE2, O_HIGH]


def _ids_in(html):
    return [i.rsplit("/", 1)[1] for i in re.findall(r'data-entry-id="([^"]+)"', html)]


_ORD_ACTIONS = ["ord-prev", "ord-crit", "ord-high", "ord-note", "ord-note2", "ord-rout"]
assert_eq("action items: priority, then home region, then latest activity",
          _ids_in(build.render_action_items(_ORD_ALL, prefix="")[0]), _ORD_ACTIONS)
assert_eq("section order on the day pages still leads with the home region",
          [e["slug"] for e in sorted([O_CRIT, O_NOTE], key=build.entry_sort_key)], ["ord-note", "ord-crit"])
# Search: a finding before a source, every hit says what it is, and an
# empty result never reads as an all-clear.
_sx = build.build_search_index(
    day_pages=["2026-07-03"], days={"2026-07-03": [E_CRIT]}, entries=[E_CRIT],
    entities=[{"key": "CVE-2026-1", "type": "cve", "title": "Coolify command injection", "last_covered": "2026-07-03",
               "cve_facts": {"exploited": True}}],
    attack_usage={}, sources=[{"id": "coolify-psa", "publisher": "Coolify", "reliability": "A", "category": ["vendor"]}])
_sx_by = {r["kind"]: r for r in _sx}
assert_eq("a finding's search title is its headline", _sx_by["entry"]["title"], build._entry_name(E_CRIT))
assert_true("a finding is found by its tasks and products", _sx_by["entry"]["text"] != "")
assert_true("a CVE hit starts with its id", _sx_by["entity"]["title"].startswith("CVE-2026-1: "))
assert_true("a CVE hit says that it is exploited", "exploited" in _sx_by["entity"]["meta"])
if shutil.which("node"):
    _sj = ("var window={};" + _script("search") + ";var i=" + json.dumps(_sx)
           + ";console.log(JSON.stringify(['coolify','CVE-2026-1','coolfiy','coolify zzzzzz','zzzzzz','CVE-2099-1','cve-2026-'].map("
             "function(q){var r=window.Search.query(i,q);return [r.map(function(x){return x.kind;}),!!r.near];})));")
    _so = json.loads(subprocess.run(["node", "-e", _sj], capture_output=True, text=True).stdout or "null")
    assert_eq("search: finding, CVE, then the source", _so and _so[0], [["entry", "entity", "source", "day"], False])
    assert_eq("search: an id leads to its own page first", _so and _so[1][0][0], "entity")
    assert_true("search: two swapped letters still find it, marked as closest", bool(_so and _so[2][0] and _so[2][1]))
    assert_true("search: one word too many shows the closest", bool(_so and _so[3][0] and _so[3][1]))
    assert_eq("search: nothing near is nothing", _so and _so[4][0], [])
    assert_eq("search: a half typed CVE id lists only ids that start with it", _so and (_so[5][0], "entity" in _so[6][0]), ([], True))

_node = shutil.which("node")
if _node:
    # brief.js chooses the rows of every other window: run its own functions
    # on the payload and compare them with the server's.
    _win_src = _brief_js[_brief_js.index("var lens = cfg.lens_regions"):_brief_js.index("    var SINCE = ")]
    _par = _ORD_ALL + [F_NEW, F_NEWUP, F_CHG, F_QUIET, F_CORR, F_CORR_T, F_INT, F_OLD, E_CRIT, E_OLD,
                       _t("home-old", "2026-07-03T01:00:00Z", ["switzerland"]), _t("away-new", "2026-07-03T05:00:00Z", ["global"])]
    _tl = build.briefbook_timeline(build_briefbook(_par, _ORD_RUNS, ref_ts=REF_TS, prefix="../"), {e["id"]: e for e in _par})
    for _hrs in (12, 24, 168, 720):
        _js = ("var lastVisit=null,visitAt=null,cfg=" + json.dumps({"lens_regions": list(build.ORG_LENS_REGIONS), "priority_rank": build.PRIORITY_RANK})
               + ",esc=String,data=" + json.dumps(_tl) + f",refTs=new Date('2026-07-03T12:00:00Z'),passesFilter=function(){{return true;}};"
               + _win_src + f"var w=feedWindow(new Date(refTs-{_hrs}*36e5)),o=function(x){{return [x.e.id,x.st.state,x.st.html];}};"
               "console.log(JSON.stringify([w.rows.map(o),w.quiet.map(o)]));")
        _out = subprocess.run([_node, "-e", _js], capture_output=True, text=True)
        _want = [[[e["id"], st, build.quiet_row(e, r, c, prefix="../") if st == "quiet" else build.finding_row(e, prefix="../", rec=r, change=c)]
                  for e, st, r, c in part]
                 for part in build.feed_window(_par, REF_TS - timedelta(hours=_hrs), REF_TS)]
        _got = json.loads(_out.stdout or "null") or _out.stderr
        assert_eq(f"brief.js shows the server's rows, {_hrs} h", _got == _want or _got, True)
    # The line of the last visit: critical first, what is new, the line, the rest.
    _lay = _brief_js[_brief_js.index("  var MONTHS = "):_brief_js.index("  function init()")] + _win_src
    _rows = [("critical", 1), ("high", 9), ("high", 1), ("notable", 9), ("notable", 2)]
    _js = ("var lastVisit=null,visitAt=new Date('2026-12-26T06:12:00Z'),cfg={priority_rank:{critical:0,high:1,notable:2,routine:3}},sitePrefix=function(){return '';},document={querySelector:function(){}},data={},refTs=new Date();"
           + _lay + "var r=" + json.dumps(_rows) + ".map(function(x,i){return {priority:x[0],seen:x[1],html:'{'+i+'}'};}),out=[];"
           "[null,5,9,0].forEach(function(v){lastVisit=v;out.push(layout(r));});console.log(JSON.stringify(out));")
    _out = subprocess.run([_node, "-e", _js], capture_output=True, text=True)
    _lay_got = json.loads(_out.stdout or "null")
    _short = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]*>", " ", h)).strip()  # noqa: E731
    assert_eq("a first visit draws no line", _lay_got and _short(_lay_got[0]), "Critical 1 {0} High 2 {1}{2} Notable 2 {3}{4}")
    assert_eq("a return visit draws one line between what is new and what was seen", _lay_got and _short(_lay_got[1]),
              "Critical 1 {0} High 1 {1} Notable 1 {3} Your last visit 26 Dec 06:12 . You have seen everything below this line. High 1 {2} Notable 1 {4}")
    assert_eq("with nothing new the page says so and draws none", _lay_got and _short(_lay_got[2]),
              "Nothing new since your last visit, 26 Dec 06:12 . Critical 1 {0} High 2 {1}{2} Notable 2 {3}{4}")
    assert_true("with everything new there is no line", bool(_lay_got) and "visit" not in _lay_got[3])
    assert_true("brief.js writes the markup of the components", bool(_lay_got) and components.visit_divider("2026-12-26T06:12:00Z") in _lay_got[1]
                and components.priority_section("critical", ["{0}"], data={"data-tier": "critical"}) in _lay_got[1])
else:
    print("  skip  brief.js window check (no node here)")

_bb3 = {x["id"]: x for x in build_briefbook([E_CRIT], [], ref_ts=REF_TS, prefix="../")["entries"]}
assert_eq("briefbook action_label", _bb3[E_CRIT["id"]]["action_label"], "CVE-2026-34038")
assert_eq("briefbook actions_html is the rendered task",
          _bb3[E_CRIT["id"]]["actions_html"], ["Patch Coolify to ≥ v4.0.0-beta.469."])

print("== day page: task-changing records ==")
_RAISE_AT = "2026-07-03T06:00:00Z"
E_RAISED = mk_entry(
    "raised-to-critical", day="2026-07-01", ts="2026-07-01T09:00:00Z", priority="critical",
    immediate_action={"title": "Rotate the exposed signing key", "action": "Rotate it now."},
    actions=["Revoke every token minted with the old signing key."],
    updates=[{"at": _RAISE_AT, "run_id": RUN2_ID, "type": "update",
              "summary": "Exploitation confirmed; raised to critical.",
              "fields": ["priority", "immediate_action", "actions", "body"]}],
    updated_at=_RAISE_AT,
    body="Body.\n\n## Update — " + _RAISE_AT + "\n\nExploitation confirmed.",
)
E_BODY_ONLY = mk_entry(
    "body-only-update", day="2026-07-01", ts="2026-07-01T10:00:00Z", priority="critical",
    actions=["A task that did not change today."],
    updates=[{"at": _RAISE_AT, "run_id": RUN2_ID, "type": "update",
              "summary": "More detail.", "fields": ["body"]}],
    updated_at=_RAISE_AT,
    body="Body.\n\n## Update — " + _RAISE_AT + "\n\nMore detail.",
)
assert_true("task_changed_on: priority/actions in fields", build.task_changed_on(E_RAISED, "2026-07-03"))
assert_true("task_changed_on: a body-only record does not count",
            not build.task_changed_on(E_BODY_ONLY, "2026-07-03"))
assert_true("task_changed_on: another day does not count", not build.task_changed_on(E_RAISED, "2026-07-02"))
assert_eq("day_task_entries", [e["id"] for e in build.day_task_entries([E_HIGH], [E_RAISED, E_BODY_ONLY], "2026-07-03")],
          [E_HIGH["id"], E_RAISED["id"]])
_dp = render_day_page(
    "2026-07-03", [E_HIGH], [RUN], site_url="https://x.example/", cachebust="t",
    prefix="../../", canonical="https://x.example/daily/2026-07-03/",
    updated_entries=[E_RAISED, E_BODY_ONLY])
assert_in("the day's tasks carry the entry raised to critical that day", '<h3><span class="label">Critical</span> <a href="../../entries/2026-07-01/raised-to-critical/">', _dp)
assert_in("day action items carry its changed task", "Revoke every token minted", _dp)
assert_not_in("a body-only update adds no action item", "A task that did not change today.", _dp)

print("== entity last covered ==")
_ents10, _ = build_entities({}, [E_CVE_OLD, E_CRIT, E_LC], {"cves": []}, {"sources": []}, set())
_cve10 = {e["key"]: e for e in _ents10}["CVE-2026-34038"]
assert_eq("CVE entity carries the newest citing facts", (_cve10["cve_facts"]["cvss"], _cve10["cve_facts"]["kev"]),
          ("9.9", True))
assert_eq("CVE entity names its latest entry", _cve10["latest_entry_id"], E_CRIT["id"])
assert_eq("CVE last covered follows the latest change (an update after publication)",
          _cve10["last_covered"], UPD_AT[:10])
_lc_cve = dict(E_LC, cves=[{"id": "CVE-2026-7777", "status": ["patch-available"]}])
_ents10b, _ = build_entities({}, [_lc_cve], {"cves": []}, {"sources": []}, set())
_c7 = {e["key"]: e for e in _ents10b}["CVE-2026-7777"]
assert_eq("entity last covered: a correction after publication does not move it, it is no news (S-004)",
          (_c7["first_covered"], _c7["last_covered"]), ("2026-06-20", "2026-06-20"))

print("== Exposure labelled line ==")
_exp_html = enhance_brief_item_html(render_markdown(
    "Analysis.\n\n**Exposure:** internet-facing gateways on 7.x; check the admin banner."))
assert_in("Exposure becomes a callout", '<aside class="callout callout--exposure" role="note">', _exp_html)
assert_in("Exposure callout label", '<span class="callout__label">Exposure</span>', _exp_html)
_exp_entry = mk_entry("exposure-fixture", entities=["actor:unc9999"], body=(
    "Body.\n\n**Exposure:** every tenant on the legacy connector; check the connector log.\n\n"
    "**Detection:** process creation from the connector service.\n\n"
    "**Defender takeaway:** retire the legacy connector."))
_exp_ins = build.entry_insights(_exp_entry)
assert_eq("entry_insights lifts the Exposure line",
          _exp_ins["exposure"], "Every tenant on the legacy connector; check the connector log.")

# Hunt backlog: entries with a Detection line changed in the window, by priority.
print("== ops cost table ==")
with tempfile.TemporaryDirectory() as _td:
    _rd = Path(_td) / "retros" / "2026-12-05"
    _rd.mkdir(parents=True)
    (_rd / "2026-12-05T0355Z-intel.md").write_text(
        "---\nrun_id: 2026-12-05T0355Z-intel\nfacts:\n  usage:\n    cost_usd_est: 34.77\n"
        "    calls: 836\n    cache_read_tokens: 123300000\n    output_tokens: 1146000\n"
        "    thinking_tokens: 623000\n    by_agent:\n      - name: main\n        peak: 302000\n"
        "        cost_usd_est: 9.9\n      - name: S1\n        cost_usd_est: 6.99\n---\nbody\n",
        encoding="utf-8")
    (_rd / "2026-12-05T0355Z-other.md").write_text("---\nrun_id: x\nfacts: {}\n---\n", encoding="utf-8")
    _usage = build.load_retro_usage(Path(_td))
assert_eq("retro usage loads only retros with measured usage", sorted(_usage), ["2026-12-05T0355Z-intel"])
_cost_runs = [
    {"run_id": "2026-12-06T0355Z-intel", "kind": "intel"},
    {"run_id": "2026-12-05T0355Z-intel", "kind": "intel", "prompt_version": "v4.66",
     "entries_published": 3, "entries_updated": 4,
     "verification": {"iterations": [{"n": 1, "truth": 14, "editorial": 6}, {"n": 2}, {"n": 3}, {"n": 4}]}},
]
_ct = build.render_ops_cost_table(_cost_runs, _usage, prefix="../")
assert_in("cost table links the run", 'href="../runs/2026-12-05T0355Z-intel/"', _ct)
assert_in("cost table shows the estimate", ">$34.77</td>", _ct)
assert_in("cost table names the costliest sub-agent", "Threats and flaws <span class=\"nb\">$6.99</span>", _ct)
assert_in("cost table shows the verifier load", "first: 14 on facts, 6 on wording", _ct)
assert_in("cost table states the median", "costs about <b>$34.77</b>", _ct)
assert_not_in("a run without usage has no row", "2026-12-06T0355Z-intel", _ct)
assert_in("no usage at all says so", "No run has a measured cost yet.",
          build.render_ops_cost_table(_cost_runs, {}, prefix="../"))
assert_not_in("priced runs only: nothing about a missing price", "without a price", _ct)
# A local model has no price. The run stands in the table with its work, and never as free.
with tempfile.TemporaryDirectory() as _td:
    _rd = Path(_td) / "retros" / "2026-12-06"
    _rd.mkdir(parents=True)
    (_rd / "2026-12-06T0355Z-intel.md").write_text(
        "---\nrun_id: 2026-12-06T0355Z-intel\nfacts:\n  usage:\n    cost_usd_est: null\n    calls: 412\n"
        "    cache_read_tokens: 0\n    output_tokens: 90000\n    by_agent:\n      - name: main\n        peak: 90000\n"
        "        cost_usd_est: null\n      - name: S1\n        cost_usd_est: null\n---\nbody\n", encoding="utf-8")
    _free = build.load_retro_usage(Path(_td))
_cf = build.render_ops_cost_table(_cost_runs, _free, prefix="../")
assert_in("a run without a price says so", ">Not priced</td>", _cf)
assert_in("and shows its work", "412 calls, 90 K written", _cf)
assert_true("and claims no cost, no median and no cache", "$" not in _cf and "dollars" not in _cf and "read again</div>" not in _cf)
_cm2 = build.render_ops_cost_table(_cost_runs, {**_free, **_usage}, prefix="../")
assert_in("the median leaves the run without a price out", "costs about <b>$34.77</b>, the median of the last 1 with", _cm2)
assert_in("the page says why one has no cost", "1 run used a model without a price: the work is counted, the cost is not known.", _cm2)
_part = {"2026-12-05T0355Z-intel": {"cost_usd_est": 9.9, "calls": 10, "by_agent": [
    {"name": "main", "cost_usd_est": 9.9}, {"name": "S1", "cost_usd_est": None}]}}
_cp = build.render_ops_cost_table(_cost_runs, _part, prefix="../")
assert_in("a run with a priced and an unpriced model says that its cost is a part", "$9.90<div class=\"sub\">and a part without a price</div>", _cp)
assert_not_in("and the unpriced helper is not the dearest at no cost", "$0.00", _cp)

print("== hunt backlog ==")
_h_body = ("Body.\n\n**Detection:** proxy logs for the login path.\n\n"
           "**Triage:** a fabric address is benign.")
_h_hi_old = mk_entry("hunt-hi-old", day="2026-07-01", ts="2026-07-01T04:00:00Z", priority="high",
                     techniques=["T1190"], body=_h_body)
_h_hi_new = mk_entry("hunt-hi-new", day="2026-07-02", ts="2026-07-02T04:00:00Z", priority="high",
                     body="Body.\n\n**Detection:** sign-in logs for device-code grants.")
_h_crit = mk_entry("hunt-crit", day="2026-06-20", ts="2026-06-20T04:00:00Z", priority="critical",
                   body=_h_body)
_h_none = mk_entry("hunt-nodet", priority="critical", body="Body without a detection line.")
_h_stale = mk_entry("hunt-stale", day="2026-04-01", ts="2026-04-01T04:00:00Z", priority="critical",
                    body=_h_body)
_h_blind = mk_entry("hunt-blind-incident", day="2026-07-02", ts="2026-07-02T05:00:00Z", priority="routine",
                    kind="incident", techniques=[],
                    body="Body.\n\n**Detection:** The sources give no vector or behaviour to hunt.")
_hunts = build.build_hunts([_h_hi_old, _h_hi_new, _h_crit, _h_none, _h_stale, _h_blind],
                           ref_ts=REF_TS, site_url="https://x.example/")
assert_eq("hunt backlog: priority first, newest first within a priority",
          [i["id"].split("/")[-1] for i in _hunts["items"]], ["hunt-crit", "hunt-hi-new", "hunt-hi-old"])
_h0 = {i["id"].split("/")[-1]: i for i in _hunts["items"]}

# Contract 2.1: an outage without an attacker. It is a finding everywhere a reader looks and an attack nowhere.
E_OUTAGE = mk_entry("hospital-outage", day="2026-07-02", ts="2026-07-02T06:00:00Z", kind="outage", techniques=[], tags=["outage"],
                    regions=["switzerland"], sectors=["healthcare", "public-sector"], affected_products=["Microsoft 365"],
                    body="The hospital lost its network for a day and rules out an attack so far. An old note names T1190.\n\n"
                         "**Exposure:** Patients were sent elsewhere.\n\n**Detection:** Nothing to hunt.\n\n"
                         "**Defender takeaway:** Test the failover.")
assert_eq("outage: the model takes the fixture and its theme", content_model.validate_entry(E_OUTAGE, TAXONOMY), [])
assert_eq("outage: never on the hunt backlog, even with a Detection line",
          build.build_hunts([E_OUTAGE], ref_ts=REF_TS, site_url="https://x.example/")["items"], [])
assert_eq("outage: it stands with threats and incidents, and the section says so",
          (build.entry_section_key(E_OUTAGE), "outages" in dict(build.DAILY_SECTIONS)["active-threats"].lower(),
           "outages" in build._sect_title("active-threats", "")), ("active-threats", True, True))
assert_in("outage: the filter has a chip for it", 'data-fk="kind" data-fv="outage" aria-pressed="false">Outage<', render_day_page(
    "2026-07-03", [E_OUTAGE], [], site_url="https://x.example/", cachebust="t", prefix="../../", canonical="https://x.example/daily/2026-07-03/"))
_o_page = render_entry_page(E_OUTAGE, entries_by_id={}, registry={}, runs_by_id={}, day_pages=set(), site_url="https://x.example/",
                            cachebust="t", prefix="../../../", canonical=f'https://x.example/entries/{E_OUTAGE["id"]}/')
assert_in("outage: the finding page names the kind", "<p>Outage</p>", _o_page)
assert_not_in("outage: and shows no technique", "T1190</", _o_page)
assert_eq("outage: ATT&CK has no layer and no technique for it",
          (build.entry_navigator_layer(E_OUTAGE),
           content_model.entry_technique_ids(E_OUTAGE, build.ATTACK_TECHNIQUES)), (None, []))
assert_true("an incident whose sources state no behaviour is no hunt", "hunt-blind-incident" not in _h0)
assert_eq("hunt item carries the Detection line", _h0["hunt-hi-old"]["detection"],
          "Proxy logs for the login path.")
assert_eq("hunt item carries the Triage line", _h0["hunt-hi-old"]["triage"], "A fabric address is benign.")
assert_eq("no Triage line is null, never empty", _h0["hunt-hi-new"]["triage"], None)
assert_true("a mapped entry links its layer", _h0["hunt-hi-old"]["layer_url"].endswith("/attack-layer.json"))
assert_eq("an unmapped entry has no layer url", _h0["hunt-hi-new"]["layer_url"], None)
assert_eq("hunt window", _hunts["window_days"], build.HUNT_WINDOW_DAYS)
_h_page = build.render_hunt_page(_hunts, {e["id"]: e for e in (_h_hi_old, _h_hi_new, _h_crit)},
                                 site_url="https://x.example/", cachebust="t", prefix="../",
                                 canonical="https://x.example/hunt/")
assert_in("hunt page groups by priority", 'id="critical"', _h_page)
assert_in("hunt page shows the Detection line", "<dt>Detect</dt>", _h_page)
assert_in("and calls the other one Triage", "<dt>Triage</dt>", _h_page)
_h_many = [mk_entry(f"hunt-m{i}", day="2026-07-01", ts=f"2026-07-01T04:{i:02}:00Z", body=_h_hi_old["body"]) for i in range(9)]
_h_long = build.render_hunt_page(build.build_hunts(_h_many, ref_ts=datetime(2026, 7, 3, tzinfo=timezone.utc), site_url="https://x.example/"),
                                 {e["id"]: e for e in _h_many}, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/hunt/")
_h_open, _, _h_rest = _h_long.partition("<details data-hunt-more>")
assert_eq("a long priority shows its first findings, the rest behind a line with their number",
          (_h_open.count('class="hunt-item"'), _h_rest.count('class="hunt-item"'), "4 more notable findings" in _h_rest), (5, 4, True))
assert_in("an empty hunt page says what is empty", "says what to look for", build.render_hunt_page(
    {"items": []}, {}, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/hunt/"))
_h_twice = mk_entry("hunt-twice", sources=[{"url": "https://src.example/a", "publisher": "Example", "title": "A"}], day="2026-07-01", ts="2026-07-01T04:00:00Z", priority="high", body=(
    "Body ([Example, 2026-07-01](https://src.example/a)).\n\n**Detection:** Look here ([Example, 2026-07-01](https://src.example/a)). "
    "Then there ([Example, 2026-07-01](https://src.example/a))."))
_h_cited = build.render_hunt_page(build.build_hunts([_h_twice], ref_ts=datetime(2026, 7, 3, tzinfo=timezone.utc), site_url="https://x.example/"),
                                  {_h_twice["id"]: _h_twice}, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/hunt/")
assert_eq("a source named twice is a number both times, never ibid. and never its name",
          (_h_cited.count("ibid"), len(re.findall(r'href="https://src\.example/a"[^>]*>1<', _h_cited)), ">Example, 2026-07-01<" in _h_cited), (0, 2, False))
_h_words = "One sentence of the text holds about fourteen words so that it fills a line. "
assert_eq("a long paragraph becomes one point for each sentence, a short one stays",
          (build._hunt_points(_h_words * 5).count("\n- "), build._hunt_points(_h_words * 2)), (4, _h_words * 2))
assert_eq("the line of a fold ends on a word that does not hang",
          [build._hunt_label(t) for t in ("- SSH logins from unfamiliar addresses, root in the log or a page- or", "one two three four five six seven eight nine or a page-wide mark")],
          ["More: SSH logins from unfamiliar addresses, root in the log…", "More: one two three four five six seven eight nine…"])
assert_in("hunt page links the entry", 'href="../entries/2026-07-01/hunt-hi-old/"', _h_page)
assert_in("hunt page links the JSON twin", 'href="../data/hunts.json"', _h_page)
assert_match("hunt page carries its filter, only where a script runs", r'<label class="field js">Find<input [^>]*data-hunt-q', _h_page)
assert_in("hunt item carries its keys for the filter",
          'data-entities="' + " ".join(build.entry_match_keys(_h_hi_old)), _h_page)
assert_in("hunt page marks its nav link active", 'href="../hunt/" aria-current="page"', _h_page)
assert_not_in("hunt page carries no semicolon in its own copy",
              "; ", re.sub(r"<[^>]+>", "", _h_page[_h_page.index("<h1>Hunt"):_h_page.index('id="critical"')]))
_exp_intel = build.render_entity_guidance({"key": "actor:unc9999", "type": "actor", "title": "UNC9999"}, [_exp_entry], prefix="../../")
assert_match("the entity page says who is affected first", r'(?s)<h3>Affected</h3>.*<h3>Detect</h3>', _exp_intel)
assert_not_in("and shows no number of a list of sources that it does not have", 'class="cite"', _exp_intel)
_exp_only = mk_entry("exposure-only", body="Body.\n\n**Exposure:** only the exposure line here.")
assert_in("an entry with only an Exposure line still guides on the entity page",
          "Only the exposure line here.",
          build.render_entity_guidance({"key": "actor:x", "type": "actor", "title": "X"}, [_exp_only], prefix=""))

print("== the Detection list and its code (docs/adr/0083) ==")
# One reading: the site reads the list with the parser of the gate
# (tools/word_budget.py), and its own split of the labelled lines knows a
# fence by the same rule. Every text below goes through both.
_wb = reader_view.wb
_F = "`" * 3
_D_RULE = ("title: Interpreter started by a package install\nstatus: experimental\nlogsource:\n  category: process_creation\n"
           "detection:\n  selection_parent:\n    ParentImage|endswith:\n      - '/node'\n  selection_child:\n"
           "    - Image|endswith: '/osascript'\n  condition: all of selection_*")
_D_CITE = "([Example PSIRT, 2026-06-30](https://example.com/advisory-full-detect))"


def _d_hung(code: str, info: str = "sigma derived") -> str:
    return "\n".join(["  " + _F + info, *("  " + ln if ln else "" for ln in code.split("\n")), "  " + _F])


_D_FIRST = f"- Process creation: `osascript` or `powershell.exe -enc` started under `node` or `npm` (Sysmon EID 1, auditd `execve`) {_D_CITE}."
_D_SECOND = "- Network telemetry: DNS over HTTPS to a resolver that is not the corporate one."
_D_THIRD = f"- File system: a new script in the folder of the package {_D_CITE}."
_D_CHECK = "find . -path '*/node_modules/*' -name '*.sh' -newer package.json"
_D_LIST = "\n".join([_D_FIRST, _d_hung(_D_RULE), _D_SECOND, _D_THIRD, _d_hung(_D_CHECK, "commands source license=CC-BY-4.0")])
DET_BODY = (f"A package runs an install script that starts an interpreter {_D_CITE}.\n\n"
            f"**Detection:** Search the last 30 days.\n\n{_D_LIST}\n\n"
            "**Triage:** builds start interpreters under `node` too. The sign is the interpreter and the foreign resolver in one process tree.\n\n"
            "**Defender takeaway:** the update is not enough, because stolen sessions stay valid.")
_D_CASES = {
    "a fence under its item": DET_BODY,
    "a fence under the last item": f"Story.\n\n**Detection:**\n\n{_D_SECOND}\n{_D_FIRST}\n{_d_hung(_D_RULE)}\n\n**Triage:** builds do it too.",
    "a fence with an empty line": f"Story.\n\n**Detection:**\n\n{_D_FIRST}\n{_d_hung(_D_RULE.replace('detection:', chr(10) + 'detection:'))}\n{_D_SECOND}\n\n**Triage:** builds do it too.",
    "a fence between two items, behind an empty line": f"Story.\n\n**Detection:**\n\n{_D_FIRST}\n\n{_d_hung(_D_RULE)}\n{_D_SECOND}\n\n**Triage:** builds do it too.",
    "a list without code": f"Story.\n\n**Detection:**\n\n{_D_SECOND}\n- Mail flow: a new forwarding rule.\n\n**Triage:** builds do it too.",
    "a paragraph": "Story.\n\n**Detection:** proxy logs for the login path.\n\n**Triage:** builds do it too.",
}
# Texts on which the site once read differently from the gate. Each with what the entry is besides its body.
_D_GLOB = "grep -rc '**Triage:**' /srv/wiki/pages\nls **exposure-reports/**\ngrep -c '**Detection**' notes.txt"
_D_SIGMA_NOTE = _D_RULE.replace("status: experimental", "description: see **Detection** and **Defender takeaway:** in the notes of the vendor")
_D_MORE = {
    "label-shaped text inside a block, the list directly under the label": (
        f"Story.\n\n**Detection:** look back to May:\n{_D_THIRD}\n{_d_hung(_D_GLOB, 'commands derived')}\n{_D_SECOND}\n\n**Triage:** builds do it too.", {}),
    "label-shaped text inside a rule, the list directly under the label": (
        f"Story.\n\n**Detection:**\n{_D_FIRST}\n{_d_hung(_D_SIGMA_NOTE)}\n{_D_SECOND}\n\n**Triage:** builds do it too.", {}),
    "label-shaped text inside a block, behind an empty line": (
        f"Story.\n\n**Detection:**\n\n{_D_THIRD}\n{_d_hung(_D_GLOB, 'commands derived')}\n\n**Triage:** builds do it too.", {}),
    "a Detection line below the Depth part of a deep dive": (
        f"Story.\n\n**Triage:** builds do it too.\n\n## Depth\n\nThe long part.\n\n**Detection:** Search the last 30 days.\n\n{_D_LIST}", {"deep_dive": True}),
    "a Detection line below a heading Depth of an entry that is no deep dive": (
        f"Story.\n\n**Triage:** builds do it too.\n\n## Depth\n\nThe long part.\n\n**Detection:**\n\n{_D_LIST}", {}),
    "two Detection lines": (
        f"Story.\n\n**Detection:** Search the proxy logs first.\n\n{_D_SECOND}\n\n**Triage:** builds do it too.\n\n"
        f"**Detection:** Then the hosts.\n\n{_D_FIRST}\n{_d_hung(_D_RULE)}\n{_D_THIRD}", {}),
    "two Detection lines, the first without a list": (
        f"Story.\n\n**Detection:** Search the proxy logs first.\n\n**Triage:** builds do it too.\n\n**Detection:**\n\n{_D_FIRST}\n{_d_hung(_D_RULE)}", {}),
}
_rv_versions = dict(reader_view._RUN_VERSIONS)
reader_view.set_run_versions([mk_run(run_id="listed", prompt_version="v%d.%d" % _wb.ITEMS_SINCE), mk_run(run_id="before", prompt_version="v4.170")])
for _name, (_body, _kw) in {**{k: (v, {}) for k, v in _D_CASES.items()}, **_D_MORE}.items():
    _e = mk_entry("det", body=_body, run_id="listed", **_kw)
    _parts = reader_view.split_analysis(_e)
    _gate = [t.strip()[:1].upper() + t.strip()[1:] for label, t in _wb.labelled(_body) if label == "Detection"]
    assert_eq(f"{_name}: the site and the gate read the same Detection text, and Triage stays a line of its own",
              (_parts["detection"], _parts["triage"], _parts["narrative"].split(" ")[0].split("\n")[0] in ("A", "Story.")),
              ("\n\n".join(_gate), "Builds do it too." if "do it too" in _body else _parts["triage"], True))
    _want = [{"telemetry": i["class"], "text": i["sign"], **({"code": {k: v for k, v in i["code"].items() if v is not None}} if i["code"] else {})}
             for i in _wb.detection_items(_body)]
    assert_eq(f"{_name}: the items are the gate's own, and the text every export carries is the text they were read from",
              (reader_view.detection_items(_e), build.entry_insights(_e)["detection"] if _want else _parts["detection"]), (_want, _parts["detection"]))
    assert_eq(f"{_name}: no line of the code falls into the story or into another line",
              [k for k in ("narrative", "triage", "takeaway", "exposure", "depth") if _F in _parts[k] or "condition:" in _parts[k] or "grep -" in _parts[k]], [])
    # One record of an entry says one thing: its text holds every item, and the page shows every block whole, once, with its line.
    _blocks = [i["code"]["text"] for i in _want if "code" in i]
    _hrec = (build.build_hunts([dict(_e, techniques=["T1059"])], ref_ts=REF_TS, site_url="https://x.example/")["items"] or [{}])[0]
    assert_eq(f"{_name}: the hunt record's text holds what its items hold",
              ([i for i in _hrec.get("detection_items", []) if i["text"] not in " ".join(_hrec["detection"].split())], _hrec.get("detection_items", []), _hrec.get("triage")),
              ([], _want, _parts["triage"] or None))
    _sec = build._line_section(_e, _parts, "detection", prefix="../../../", base_url=None)
    assert_eq(f"{_name}: the page shows each block whole under its item, with its line",
              [html_mod.unescape(c) for c in re.findall(r'<figure class="code"><pre><code>(.*?)</code></pre><figcaption class="small">[^<]+ tested[^<]*</figcaption></figure>', _sec, re.S)], _blocks)
    _whole = _entry_html(_e)
    assert_eq(f"{_name}: and the whole page shows no block a second time, and none without its line",
              (_whole.split("<textarea")[0].count("<pre>"), _whole.split("<textarea")[0].count('<figure class="code">')), (len(_blocks), len(_blocks)))
E_DET = mk_entry("full-detect", day="2026-06-30", ts="2026-06-30T06:00:00Z", priority="high", kind="threat", techniques=["T1059"],
                 run_id="listed", title="Fixture package with an install script", headline="Fixture package starts an interpreter", body=DET_BODY)
DET_ITEMS = [
    {"telemetry": "process-creation", "text": _D_FIRST[len("- Process creation: "):], "code": {"format": "sigma", "origin": "derived", "text": _D_RULE}},
    {"telemetry": "network-telemetry", "text": _D_SECOND[len("- Network telemetry: "):]},
    {"telemetry": "file-system", "text": _D_THIRD[len("- File system: "):],
     "code": {"format": "commands", "origin": "source", "license": "CC-BY-4.0", "text": _D_CHECK}},
]
assert_eq("the items as data: class, sign, and code only where a block hangs, a license only on code taken over", reader_view.detection_items(E_DET), DET_ITEMS)
assert_eq("the keys stand in one order", [list(i) for i in reader_view.detection_items(E_DET)] + [list(i["code"]) for i in DET_ITEMS if "code" in i],
          [["telemetry", "text", "code"], ["telemetry", "text"], ["telemetry", "text", "code"], ["format", "origin", "text"], ["format", "origin", "license", "text"]])
assert_eq("every class is one of the taxonomy", {i["telemetry"] for i in DET_ITEMS} <= set(TAXONOMY["telemetry_classes"]), True)
assert_eq("an older entry with a list has no items, whatever its list says", [reader_view.detection_items(mk_entry("det-old", body=_D_CASES["a list without code"], run_id=r))
                                                                             for r in ("before", "no-such-run")], [[], []])
_d_old_code = reader_view.detection_items(mk_entry("det-old", body=f"Story.\n\n**Detection:**\n\n- **Shell history:** a new `curl` line {_D_CITE}.\n{_d_hung(_D_CHECK, 'commands derived')}", run_id="before"))
assert_eq("an older entry that gained code has them, so the code never stands without its line", (
    [i["telemetry"] for i in _d_old_code], _d_old_code[0]["code"]["format"]), ([None], "commands"))
assert_eq("what a text says above its list", [reader_view.detection_lead(t) for t in ("Search 30 days.\n\n- a\n- b", "- a\n- b", "No list.", "")],
          ["Search 30 days.", "", "No list.", ""])
# The cut: whole items, the code no word of it.
_d_long = ["one two three four five six seven eight nine ten."] * 12
assert_eq("a list within its bound stays whole, and one just over it too (a fold for a few words costs more than it saves)",
          [reader_view.open_items("", _d_long[:n], 45) for n in (4, 5, 9)], [4, 5, 9])
assert_eq("a long list opens with the items its bound holds, the lead counted, and at least one",
          [reader_view.open_items(lead, _d_long, b) for lead, b in (("", 45), ("Search the last thirty days first.", 45), ("", 5))], [4, 3, 1])
assert_eq("an item that names a clean-up or evidence step never waits", reader_view.open_items("", _d_long[:9] + ["Preserve the logs before you do it."] + _d_long[:8], 45), 10)
_d_many = "\n".join(f"- Process creation: sign {n} of a long list, said in about ten words here.\n{_d_hung(_D_RULE)}" for n in range(12))
_e = mk_entry("det-many", body=f"Story.\n\n**Detection:**\n\n{_d_many}", run_id="listed", priority="high", techniques=["T1059"])
_d_page = build._line_section(_e, reader_view.split_analysis(_e), "detection", prefix="../../../", base_url=None)
_d_open, _, _d_fold = _d_page.partition("<details")
assert_eq("the cut moves whole items: every block is whole on its side of the fold, and none is counted",
          ([p.count("<pre>") == p.count("</pre>") == p.count("<figure") == p.count("</figure>") == p.count("<li>") for p in (_d_open, _d_fold)],
           _d_open.count("<li>") + _d_fold.count("<li>"), _d_open.count("<li>"), reader_view.words(reader_view.split_analysis(_e)["detection"])), ([True, True], 12, 7, 12 * 14))
assert_in("and the fold says what it hides", "<summary>More: Process creation: sign 7 of a long list…</summary>", _d_page)
# Pages.
_d_sec = build._line_section(E_DET, reader_view.split_analysis(E_DET), "detection", prefix="../../../", base_url=None)
assert_in("the finding page: the lead, then each item with its class", '<div class="prose"><p>Search the last 30 days.</p><ul><li><b>Process creation:</b> <code>osascript</code>', _d_sec)
assert_in("the code stands under its item as it was written, with the line that says what it is",
          "</span>.<figure class=\"code\"><pre><code>title: Interpreter started by a package install\nstatus: experimental\n", _d_sec)
assert_eq("the line names the format, the origin and how far the code was checked, in the fixed words", re.findall(r"<figcaption class=\"small\">([^<]*)</figcaption>", _d_sec), [
    "Sigma rule, written from the cited source: structure checked, not tested on live data.",
    "Commands of a manual check, taken from the cited source under the license CC-BY-4.0: not checked, not tested."])
assert_eq("no fence line and no backtick of a fence reaches the page, and a citation is its number",
          (_F in _d_sec, "sigma derived" in _d_sec, "license=" in _d_sec, _d_sec.count('class="cite"')), (False, False, False, 2))
_d_whole = render_entry_page(E_DET, entries_by_id={}, registry={}, runs_by_id={}, day_pages=set(), site_url="https://x.example/",
                             cachebust="t", prefix="../../../", canonical=f'https://x.example/entries/{E_DET["id"]}/')
assert_eq("the page of the finding holds the Detect part once, and no inline style", (_d_whole.count(_d_sec), " style=" in _d_whole), (1, False))
assert_in("its ticket text has the label on a line of its own, so the first item is an item", f"**Detection:** Search the last 30 days.\n\n{_D_FIRST}\n  {_F}sigma derived\n",
          build.entry_ticket_md(E_DET, "https://x.example/"))
_e = mk_entry("det-nolead", body=f"Story.\n\n**Detection:**\n\n{_D_LIST}", run_id="listed")
assert_in("also without a lead", f"\n\n**Detection:**\n\n{_D_FIRST}\n", build.entry_ticket_md(_e, "https://x.example/"))
_d_guide = build.render_entity_guidance({"key": "actor:x", "type": "actor", "title": "X"}, [E_DET], prefix="../../")
assert_eq("the page of a name shows the same list, without the numbers of a source list it does not have",
          (_d_guide.count('<figure class="code">'), _d_guide.count("not tested"), 'class="cite"' in _d_guide), (2, 2, False))
# data/hunts.json and /hunt/.
_d_old = mk_entry("det-old", day="2026-06-30", ts="2026-06-30T05:00:00Z", priority="high", techniques=["T1190"], run_id="before", body=_D_CASES["a list without code"])
_d_hunts = build.build_hunts([E_DET, _d_old], ref_ts=REF_TS, site_url="https://x.example/")
_d_rec = {i["id"].split("/")[-1]: i for i in _d_hunts["items"]}
assert_eq("hunts.json: a record in the list form has its items beside the text, which stays the Markdown it is",
          (_d_rec["full-detect"]["detection_items"], _d_rec["full-detect"]["detection"], list(_d_rec["full-detect"])[-3:]),
          (DET_ITEMS, f"Search the last 30 days.\n\n{_D_LIST}", ["detection", "detection_items", "triage"]))
_HUNT_KEYS = ["id", "permalink", "markdown_url", "layer_url", "priority", "kind", "headline", "last_changed_at", "exploited", "kev",
              "techniques", "affected_products", "product_keys", "detection", "triage"]
assert_eq("the record of an older entry has the keys it always had", list(_d_rec["det-old"]), _HUNT_KEYS)
assert_in("the comment of the file names the new key", "detection_items[]", _d_hunts["_comment"])
_d_hunt = build.render_hunt_page(_d_hunts, {e["id"]: e for e in (E_DET, _d_old)}, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/hunt/")
assert_eq("the hunt page: each item with its class, the code under it with its line, an older list as it was",
          (_d_hunt.count("<b>Process creation:</b>"), _d_hunt.count('<figure class="code"><pre><code>'), _d_hunt.count("structure checked, not tested on live data"),
           _d_hunt.count("not checked, not tested"), "<li>Mail flow: a new forwarding rule.</li>" in _d_hunt, " style=" in _d_hunt), (1, 2, 1, 1, True, False))
_d_fold = build._hunt_row(build.build_hunts([_e_many := mk_entry("det-many", body=f"Story.\n\n**Detection:**\n\n{_d_many}", run_id="listed", priority="high", techniques=["T1059"])],
                                            ref_ts=REF_TS, site_url="https://x.example/")["items"][0], _e_many, prefix="../")
_d_fold = _d_fold.split("<dt>Detect</dt>")[1].split("</dd>")[0]
assert_eq("its cut keeps every block whole too, at the bound of that page",
          [(p.count("<pre>") == p.count("</pre>") == p.count("<li>"), p.count("<li>")) for p in _d_fold.partition("<details")[::2]], [(True, 3), (True, 9)])
# Every other export: the text as it is, with its code.
_d_guid = build._alert_guidance(E_DET)
assert_eq("alerts.json and briefbook.json keep the Markdown with its code, and gain no key",
          (_d_guid["detection"], sorted(_d_guid)), (f"Search the last 30 days.\n\n{_D_LIST}", ["detection", "exposure", "latest_update_takeaway", "takeaway", "triage"]))
# The card (docs decision D42): the whole item of the daily feed, the first half of an item of the item feeds, `html` of briefbook.json.
_d_lines = [components.code_line(format="sigma", origin="derived"), components.code_line(format="commands", origin="source", license="CC-BY-4.0")]
_d_card = build.render_entry_card(E_DET, prefix="https://x.example/", base_url="https://x.example/" + build.entry_url_path(E_DET))
assert_eq("the card: each block stands once, with the line of the page from the one function",
          (re.findall(r'<pre><code>[^<]*</code></pre><figcaption class="small">([^<]*)</figcaption></figure>', _d_card), _d_card.count("<pre>")), (_d_lines, 2))
assert_eq("page and card take the line from one function, so the words cannot drift",
          (re.findall(r'<figcaption class="small">([^<]*)</figcaption>', _d_sec), _d_lines),
          (_d_lines, ["Sigma rule, written from the cited source: structure checked, not tested on live data.",
                      "Commands of a manual check, taken from the cited source under the license CC-BY-4.0: not checked, not tested."]))
assert_in("the card: the box of the label holds its lead and its list", '<span class="callout__label">Detection</span><div class="callout__body">Search the last 30 days.<ul><li>Process creation: ', _d_card)
assert_eq("the card: no fence line reaches it, and the code is as it was written",
          ("sigma derived" in _d_card, "license=" in _d_card, _F in _d_card, html_mod.unescape(re.findall(r"<pre><code>(.*?)</code></pre>", _d_card, re.S)[0])), (False, False, False, _D_RULE))
_e = mk_entry("det-nolead", body=f"Story.\n\n**Detection:**\n\n{_D_LIST}\n\n**Triage:** builds do it too.", run_id="listed")
_d_card2 = build.render_entry_card(_e, prefix="https://x.example/")
assert_eq("the card: a label on a line of its own leaves no empty box, its list stands in it, and the next line follows",
          ('<div class="callout__body"></div>' in _d_card2, '<span class="callout__label">Detection</span><div class="callout__body"><ul><li>Process creation: ' in _d_card2,
           _d_card2.count("<ul>") == _d_card2.count("</ul>"), "</ul></div></aside>\n<p><strong>Triage:</strong> builds do it too.</p>" in _d_card2), (False, True, True, True))
_d_nested = build._callout_takes_list('<p>a</p><aside class="callout callout--detection" role="note"><span class="callout__label">Detection</span><div class="callout__body">Lead.</div></aside>\n'
                                      '<ul><li>one<ul><li>inner</li></ul></li><li>two</li></ul><p>after</p><aside class="callout callout--detection" role="note"><span>x</span><div class="callout__body">Alone.</div></aside><p>end</p>')
assert_eq("the box takes its whole list, an inner list too, and a box without a list stays as it is", _d_nested,
          '<p>a</p><aside class="callout callout--detection" role="note"><span class="callout__label">Detection</span><div class="callout__body">Lead.'
          '<ul><li>one<ul><li>inner</li></ul></li><li>two</li></ul></div></aside><p>after</p><aside class="callout callout--detection" role="note"><span>x</span><div class="callout__body">Alone.</div></aside><p>end</p>')
_d_oldcard = build.render_entry_card(_d_old, prefix="https://x.example/")
assert_eq("the card of an older entry is the card it always was: the generic rendering, its box and its list where they stood",
          ('<div class="callout__body"></div></aside>\n<ul><li>Network telemetry: ' in _d_oldcard, "<figure" in _d_oldcard), (True, False))
# A changelog section and a block outside a Detection item (the gate refuses the second): the line stands there too.
_d_upd = build.render_markdown(f"New signs.\n\n{_D_FIRST}\n{_d_hung(_D_RULE)}\n\n{_F}commands derived\nls -la\n{_F}\n\n{_F}yaml\nkey: value\n{_F}", code_lines=True)
assert_eq("wherever the text of an entry is rendered, a block with a fence line of detection code has its line, and any other block is plain",
          (re.findall(r'<figcaption class="small">([^<]*)</figcaption>', _d_upd), _d_upd.count("<pre>"), "<pre><code>key: value</code></pre>" in _d_upd),
          ([_d_lines[0], "Commands of a manual check, written from the cited source: not checked, not tested."], 3, True))
assert_eq("the rule of the fence line is the gate's, read through its parser",
          [reader_view.fence_line(i) for i in ("sigma derived", "commands source license=CC-BY-4.0", "Sigma derived", "yaml", "", "sigma", "sigma source", "commands source license=unknown", "sigma derived more")],
          [("sigma", "derived", ""), ("commands", "source", "CC-BY-4.0"), ("sigma", "derived", ""), None, None, None, None, None, None])
assert_eq("a page of the documentation keeps its example blocks plain", "<figure" in build.render_markdown(f"{_D_FIRST}\n{_d_hung(_D_RULE)}"), False)
# The item feeds: the card, then the labelled lines once more. The code stands in the card, so the lines name the signs and do not repeat it.
_d_feed = build._feed_guidance_html(E_DET, "https://x.example/")
assert_in("the feed: a text with a lead keeps it on the line of the label", "<p><strong>Detection:</strong> Search the last 30 days.</p>\n<ul><li>Process creation: ", _d_feed)
assert_eq("the feed lines: every item, no block a second time, no mark of a fence",
          (_d_feed.count("<li>"), _d_feed.count("<pre>"), "<figure" in _d_feed, _F in _d_feed, "sigma derived" in _d_feed), (3, 0, False, False, False))
assert_in("the feed: an item names its class and keeps its citation as a link", '<li>File system: a new script in the folder of the package (<a href="https://example.com/advisory-full-detect"', _d_feed)
_d_item = build._entry_feed_item(E_DET, site_url="https://x.example/")
assert_eq("an item of the item feeds shows each block once, with its line", (_d_item.count("<pre>"), [_d_item.count(l) for l in _d_lines]), (2, [1, 1]))
assert_in("the feed: an older list goes as the Markdown it is, as it always did, and the next line follows it",
          '<div class="feed-guidance">' + build.render_markdown("**Detection:**\n\n" + build.entry_insights(_d_old)["detection"], base_url="https://x.example/" + build.entry_url_path(_d_old),
                                                                repo_links=build._entry_repo_links(_d_old, "https://x.example/")) + "<p><strong>Triage:</strong>",
          build._feed_guidance_html(_d_old, "https://x.example/"))
_d_feed = build._feed_guidance_html(_e, "https://x.example/")
assert_in("the feed: a text that starts as a list has its label on a line of its own, so the first item is an item (it was a paragraph that began with a hyphen)",
          "<p><strong>Detection:</strong></p>\n<ul><li>Process creation: <code>osascript</code>", _d_feed)
assert_eq("and that list holds every item", (_d_feed.count("<li>"), _d_feed.count("<ul>"), "<p>- " in _d_feed or ">- Process" in _d_feed), (3, 1, False))
assert_in("a paragraph keeps the label in front of it", "<p><strong>Detection:</strong> Proxy logs for the login path.</p>",
          build._feed_guidance_html(mk_entry("det-para", body=_D_CASES["a paragraph"]), "https://x.example/"))
# Two Detection lines (the gate warns): each keeps its words and its items, in order, and nothing is said twice.
_e2 = mk_entry("det-two", body=_D_MORE["two Detection lines"][0], run_id="listed", priority="high", techniques=["T1059"])
_d_two = build._line_section(_e2, reader_view.split_analysis(_e2), "detection", prefix="../../../", base_url=None)
assert_eq("two Detection lines on the page: lead, list, lead, list",
          re.findall(r"<p>(Search the proxy logs first\.|Then the hosts\.)</p>|<b>([A-Za-z ]+):</b>", _d_two),
          [("Search the proxy logs first.", ""), ("", "Network telemetry"), ("Then the hosts.", ""), ("", "Process creation"), ("", "File system")])
_d_two_rec = build.build_hunts([_e2], ref_ts=REF_TS, site_url="https://x.example/")["items"][0]
assert_eq("and in the hunt record: the text of both, the items of both",
          (_d_two_rec["detection"].startswith("Search the proxy logs first.\n\n- Network telemetry"), "Then the hosts.\n\n- Process creation" in _d_two_rec["detection"],
           [i["telemetry"] for i in _d_two_rec["detection_items"]]), (True, True, ["network-telemetry", "process-creation", "file-system"]))
_e2o = dict(_e2, run_id="before", body=_e2["body"].replace(_d_hung(_D_RULE) + "\n", ""))
assert_eq("an older entry with two Detection lines keeps the text it had in every file: its first",
          build.entry_insights(_e2o)["detection"], f"Search the proxy logs first.\n\n{_D_SECOND}")

print("== the patterns the self check stops on stand in one small module ==")
import build_stops  # noqa: E402
assert_eq("site/build_stops.py holds the patterns as the build had them, letter for letter",
          [(x.pattern, x.flags & ~re.UNICODE) for x in (build_stops.CODE_SPAN_RE, build_stops.REFRESH_RE, build_stops.UTM_RE,
                                                        build_stops.CODE_PLACEHOLDER_RE, build_stops.LINK_PLACEHOLDER_RE,
                                                        build_stops.CODE_PLACEHOLDER_STRICT_RE)],
          [(r"<(pre|code)\b[^>]*>.*?</\1>", re.DOTALL | re.IGNORECASE), (r'http-equiv=["\']?refresh', re.IGNORECASE), (r"[?&]utm_[a-z_]+=", re.IGNORECASE),
           (r"\bCODE\d+\b", 0), (r"\bLINK\d+\b(?!\.html)", 0), (r"(?<![A-Za-z])CODE\d+(?![A-Za-z])", 0)])
assert_eq("the byte of a renderer placeholder stands there too", build_stops.PLACEHOLDER_BYTE, "\x00")
assert_eq("the build reads its em dash from there", (build._EM_DASH, build_stops.EM_DASH, len(build_stops.EM_DASH)), ("\u2014", "\u2014", 1))
_bs_src = (ROOT / "site" / "build_stops.py").read_text(encoding="utf-8")
assert_eq("the module imports nothing of the site when it is loaded, so the gate can read it without the build",
          sorted(set(re.findall(r"(?m)^(?:import|from) (\w+)", _bs_src))), ["__future__", "functools", "re", "typing"])
_bs_build = (ROOT / "site" / "build.py").read_text(encoding="utf-8")
assert_eq("and the build keeps no copy of a pattern that stands there",
          [x for x in ("utm_[a-z_]+=", "http-equiv=[", "<(pre|code)", r"CODE\d+", r"LINK\d+", r"CDATA\[(.+?)", r"]\((https?://)\"") if x in _bs_build], [])
# The table: one row per check of text, and the self check runs each through its row.
_bs_rows = {s.name: s for s in build_stops.table()}
assert_eq("the table names every check of text, whether it stops or warns, and the text it reads",
          [(s.name, s.effect, s.reads) for s in build_stops.table()],
          [("placeholder", "stop", "page"), ("refresh", "stop", "page"), ("em-dash", "stop", "page-or-feed"), ("tracking-parameter", "warn", "page-or-feed"),
           ("key", "stop", "file"), ("feed-emphasis", "warn", "feed-content"), ("feed-link", "warn", "feed-content")])
assert_eq("every pattern of the module is read by a row", {n for s in _bs_rows.values() for n in s.patterns}, {n for n in vars(build_stops) if n.isupper()})
import inspect  # noqa: E402
_bs_check = inspect.getsource(build.self_check) + inspect.getsource(build.redirects)
assert_eq("the self check runs every row by its name, and reads no pattern of the module past the table",
          ([n for n in _bs_rows if f'"{n}"' not in _bs_check], re.findall(r"build_stops\.[A-Z_]+", _bs_check)), ([], []))
assert_eq("and tests no text with a pattern of its own: what is left in it reads tags of the page, not text of an entry",
          sorted(re.findall(r"(\w+) = re\.compile\(", _bs_check)), ["data_island_re", "inline_script_re", "umami_tag_re"])
# Each row says what the build's own lines said, on the texts that tell the cases apart.
_B = build_stops


def _then_placeholder(text):
    if (_B.PLACEHOLDER_BYTE in text or ("CODE" in text and _B.CODE_PLACEHOLDER_RE.search(text)) or ("LINK" in text and _B.LINK_PLACEHOLDER_RE.search(text))):
        if _B.PLACEHOLDER_BYTE in text or ("CODE" in text and _B.CODE_PLACEHOLDER_STRICT_RE.search(text)):
            return True
    return False


def _then_feed(text, link):
    out = []
    for m in re.finditer(r"<content:encoded><!\[CDATA\[(.+?)\]\]></content:encoded>", text, re.DOTALL):
        scrub = re.sub(r"<code\b[^>]*>.*?</code>", "", m.group(1), flags=re.DOTALL)
        scrub = re.sub(r"<pre\b[^>]*>.*?</pre>", "", scrub, flags=re.DOTALL)
        out.append(bool(re.search(r"\[[^\]\n]{1,80}\]\((https?://)", scrub)) if link else "**" in scrub)
    return out


_bs_texts = ["", "plain", "a\x00b", "CODE0", "x CODE12 y", "EXIT_CODE1", "LINK3", "LINK3 and _CODE4", "LINK3.html CODE", "aCODE1", "CODE1a", "ENCODED",
             "a \u2014 b", "<code>a \u2014 b</code>", "<PRE>\u2014\n</PRE> \u2014", "<pre>\u2014</pre><code>\u2014</code>",
             "?utm_source=x", "&amp;UTM_Medium=x", "utm_source", "m_=", "<meta http-equiv=refresh>", "http-equiv=&quot;refresh", "HTTP-EQUIV='Refresh'",
             "ghp_" + "A" * 40, "a high-risk-" + "a" * 40]
assert_eq("the rows of a page say what the lines of the build said", [(_bs_rows["placeholder"].hits(t), _bs_rows["em-dash"].hits(t), _bs_rows["tracking-parameter"].hits(t),
                                                                    _bs_rows["refresh"].hits(t), _bs_rows["key"].hits(t)) for t in _bs_texts],
          [(_then_placeholder(t), "\u2014" in t and "\u2014" in _B.CODE_SPAN_RE.sub("", t), ("m_" in t or "M_" in t) and bool(_B.UTM_RE.search(t)),
            bool(_B.REFRESH_RE.search(t)), bool(scan_for_secrets(t))) for t in _bs_texts])
assert_eq("the rows hit what they are for", [[n for n in ("placeholder", "em-dash", "tracking-parameter", "refresh", "key") if _bs_rows[n].hits(t)]
                                             for t in ("x CODE12 y", "EXIT_CODE1", "a \u2014 b", "<code>a \u2014 b</code>", "?utm_source=x", "<meta http-equiv=refresh>", "ghp_" + "A" * 40)],
          [["placeholder"], [], ["em-dash"], [], ["tracking-parameter"], ["refresh"], ["key"]])
_bs_feed = "".join(f"<item><content:encoded><![CDATA[{c}]]></content:encoded></item>" for c in (
    "<p>fine</p>", "<p>an orphan ** here</p>", "<p><code>**Model:**</code> and <pre>[a](https://x.example/)\n**</pre></p>", "<p>[a](https://x.example/)</p>",
    "<p>[a](/relative) and [b]\n(https://x.example/)</p>", "<p>** and [a](http://x.example/)</p>"))
assert_eq("the two feed rows read the content of each item without its code, as the build did",
          ([_bs_rows["feed-emphasis"].hits(t) for t in build_stops.feed_prose(_bs_feed)], [_bs_rows["feed-link"].hits(t) for t in build_stops.feed_prose(_bs_feed)]),
          (_then_feed(_bs_feed, False), _then_feed(_bs_feed, True)))
assert_eq("and hit what they are for", ([_bs_rows["feed-emphasis"].hits(t) for t in build_stops.feed_prose(_bs_feed)], [_bs_rows["feed-link"].hits(t) for t in build_stops.feed_prose(_bs_feed)]),
          ([False, True, False, False, False, True], [False, False, False, True, False, True]))
# The two feed rows, asked of one entry before it is published (the gate's side of the two feed warnings).


def _fw(**kw):
    return build.entry_feed_warnings(mk_entry("fw", updated_at=UPD_AT, updates=[_rec()], **kw))


_FW_BODY = "A story with a [page](https://example.com/p) and a **strong** word.\n\n**Detection:**\n\n- Process creation: %s\n\n## Update \u2014 " + UPD_AT + "\n\n%s"
assert_eq("a clean entry warns in no feed, with bold, a link, a glob in a span and a glob in a block",
          _fw(body=_FW_BODY % (f"files under `**/logs` are read.\n  {_F}commands derived\n  ls **/logs/*.gz\n  {_F}", "New facts with a [page](https://example.com/q).")), [])
assert_eq("two asterisks the renderer cannot pair are left in the feed: alone, a glob, an opening without its end, in a changelog section",
          [_fw(body=_FW_BODY % (sign, upd)) for sign, upd in (("files under ** are read.", "New."), ("files under **/logs/*.gz are read.", "New."),
                                                              ("the **important part.", "New."), ("a shell.", "every path below /var/www/** is read."))],
          [["feed-emphasis"]] * 4)
assert_eq("a pair is bold, also with a space or a code span inside, and two pairs in one line are two bolds", _fw(body=_FW_BODY % ("the ** spaced ** and **`cmd` run** words, 2**10 and 2**20.", "New.")), [])
assert_eq("in a list item a pair over two lines is a pair only where the second line is indented",
          [_fw(body=_FW_BODY % (sign, "New.")) for sign in ("the **first\n  second** word.", "the **first\nsecond** word.")], [[], ["feed-emphasis"]])
assert_eq("a link the renderer does not take stays as it was written: a space or a line break in the address, no closing parenthesis, a link in the text of a link",
          [_fw(body=_FW_BODY % (sign, "New.")) for sign in ("see [the page](https://example.com/a b).", "see [the page](https://example.com/\n  p).",
                                                             "see [the page](https://example.com/p now.", "see [a [b](https://example.com/b) c](https://example.com/p).")],
          [["feed-link"]] * 4)
assert_eq("the title is written as plain text, so any two asterisks and any link in it are left, a pair and a code span too",
          [_fw(title=t) for t in ("The **paired** word", "The glob `**/logs`", "See [the page](https://example.com/p)")], [["feed-emphasis"], ["feed-emphasis"], ["feed-link"]])
assert_eq("headline, summary and the summary of a changelog record lose a stray pair of asterisks, and keep a link as it was written",
          ([_fw(headline="The **open word"), _fw(summary="The **open word."), build.entry_feed_warnings(mk_entry("fw", updated_at=UPD_AT, updates=[_rec(summary="The **open word.")]))],
           [_fw(headline="See [the page](https://example.com/p)"), _fw(summary="See [the page](https://example.com/p)."),
            build.entry_feed_warnings(mk_entry("fw", updated_at=UPD_AT, updates=[_rec(summary="See [the page](https://example.com/p).")]))]),
          ([[], [], []], [["feed-link"]] * 3))
# What a load strips and the key scan: one small module, the build's names for the same functions.
import text_guard  # noqa: E402
assert_eq("the build's own functions are those of site/text_guard.py, under the names they always had",
          [getattr(build, n) is getattr(text_guard, n) for n in ("_strip_controls", "scan_for_secrets", "mask_secrets", "_SECRET_PATTERNS", "_SECRET_ANCHORS")], [True] * 5)
assert_eq("that module imports nothing of the build", sorted(set(re.findall(r"(?m)^(?:import|from) (\w+)", (ROOT / "site" / "text_guard.py").read_text(encoding="utf-8")))),
          ["__future__", "content_model", "re"])
assert_eq("and the build keeps no second copy of either", [x for x in ("def _strip_controls", "def scan_for_secrets", "def mask_secrets", "_SECRET_PATTERNS: list", "AKIA[0-9A-Z]") if x in _bs_build], [])
_tg = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import build_stops, text_guard; "
                      "build_stops.stop('key').hits('x'); print(sorted(m for m in ('build', 'components', 'reader_view', 'yaml') if m in sys.modules))",
                      str(ROOT / "site")], capture_output=True, text=True)
assert_eq("the gate can load both without the build", (_tg.returncode, _tg.stdout.strip()), (0, "[]"))

print("== the Detection list: no entry on file reads differently ==")


def _old_labelled_runs(md: str) -> tuple[str, list[dict[str, str]]]:
    """`reader_view.labelled_runs` as it was before it knew a fence."""
    rv = reader_view
    keep: list[str] = []
    runs: list[dict[str, str]] = []
    in_list = False
    for block in re.split(r"\n\s*\n", (md or "").strip()):
        if in_list and rv._LIST_RE.match(block):
            runs[-1]["md"] = (runs[-1]["md"] + "\n\n" + block.strip("\n")).strip()
            continue
        hits = list(rv.LABEL_RE.finditer(block))
        in_list = bool(hits)
        head = block[:hits[0].start()] if hits else block
        if head.strip():
            keep.append(head.rstrip())
        for i, m in enumerate(hits):
            text = block[m.end():hits[i + 1].start() if i + 1 < len(hits) else len(block)].strip()
            text = text[:1].upper() + text[1:]
            label = m.group("label").strip()
            if set(re.findall(r"[a-z]+", label.lower())) - rv._PLAIN_LABEL:
                text = f"**{label}:** {text}"
            runs.append({"kind": rv._kind(label), "md": text})
    out = []
    for i, b in enumerate(keep):
        h = rv._HEAD_RE.match(b)
        nxt = rv._HEAD_RE.match(keep[i + 1]) if i + 1 < len(keep) else None
        bare = h and "\n" not in b.strip()
        if not (bare and (i + 1 == len(keep) or (nxt and len(nxt.group(1)) <= len(h.group(1))))):
            out.append(b)
    return "\n\n".join(out), [r for r in runs if r["md"]]


def _old_split(entry: dict) -> dict:
    """`reader_view.split_analysis` as it was: the Depth part of every entry, a labelled line below it left in it."""
    main = content_model.split_update_sections(entry.get("body") or "")[0]
    m = re.search(r"(?m)^##\s+Depth\s*$", main)
    narrative, runs = _old_labelled_runs(main[:m.start()] if m else main)
    return {"narrative": narrative, "depth": main[m.end():].strip() if m else "",
            **{k: "\n\n".join(r["md"] for r in runs if r["kind"] == k) for k in reader_view.LINES}}


@contextlib.contextmanager
def _old_rendering():
    """The renderer as it was: every fenced block plain, the box of a label as the generic rendering leaves it."""
    held = build._fenced_html, build._callout_takes_list
    build._fenced_html = lambda info, code, code_lines: f"<pre><code>{build._escape(code)}</code></pre>"
    build._callout_takes_list = lambda text: text
    try:
        yield
    finally:
        build._fenced_html, build._callout_takes_list = held


def _cards(entry: dict) -> list[str]:
    """What the feeds and briefbook.json show of an entry: its card, its item of the item feeds, each changelog block."""
    secs = {s["at"]: s for s in content_model.split_update_sections(entry.get("body") or "")[1] if s.get("at")}
    return [build.render_entry_card(entry, prefix="https://x.example/", base_url="https://x.example/" + build.entry_url_path(entry)),
            build._feed_guidance_html(entry, "https://x.example/"),
            *(build.render_update_block(entry, r, secs.get(str(r.get("at"))), prefix="https://x.example/")
              for r in entry.get("updates") or [] if not r.get("internal"))]


# The store test. Every entry on file that is not of the list form: its
# parts, its Detection text, its hunt record, the guidance every export
# carries and its card are what the reading before the change gives. An entry of the list form is new,
# and its items are meant to be there. It expects no number of entries: the
# store of an organization's own instance may be empty or hold other entries.
reader_view.set_run_versions(content_model.collect_runs())
_s_moved: list[tuple[str, str]] = []
_s_same = _s_listed = 0
for _e in map(build.normalise_entry_text, content_model.collect_entries()):
    if reader_view.detection_items(_e):
        _s_listed += 1
        continue
    _s_same += 1
    _main, _secs = content_model.split_update_sections(_e.get("body") or "")
    _then = [_old_labelled_runs(t) for t in (_main, *(s.get("body") or "" for s in _secs))]
    if [reader_view.labelled_runs(t) for t in (_main, *(s.get("body") or "" for s in _secs))] != _then:
        _s_moved.append((_e["id"], "the labelled lines"))
    if reader_view.split_analysis(_e) != _old_split(_e):
        _s_moved.append((_e["id"], "the parts of the page"))
    _now = _cards(_e)
    with _old_rendering():
        if _cards(_e) != _now:
            _s_moved.append((_e["id"], "the card, the feed lines or a changelog block"))
    _first = {k: next((r["md"] for r in _then[0][1] if r["kind"] == k), "") for k in reader_view.LINES}
    _guid = build._alert_guidance(_e)
    # (the takeaway of the exports may be that of the newest changelog section, so it is not compared here)
    if _first["detection"] != build.entry_insights(_e)["detection"] or any(_guid[k] != (_first[k] or None) for k in ("exposure", "detection", "triage")):
        _s_moved.append((_e["id"], "the guidance of the exports"))
    for _rec in build.build_hunts([_e], ref_ts=content_model.parse_ts(build.entry_last_changed_at(_e)), site_url="https://x.example/")["items"]:
        if list(_rec) != _HUNT_KEYS or _rec["detection"] != _first["detection"] or _rec["triage"] != (_first["triage"] or None):
            _s_moved.append((_e["id"], "the hunt record"))
    if _first["detection"] and f"**Detection:** {_first['detection']}\n" not in build.entry_ticket_md(_e, "https://x.example/"):
        _s_moved.append((_e["id"], "the ticket text"))
assert_eq(f"{_s_same} entries on file read as before the list form, card and feed lines byte for byte, {_s_listed} are of it", _s_moved[:5], [])
with _old_rendering():
    _d_then = _cards(E_DET)
assert_eq("and the comparison can fail: the card of a finding in the list form is not the card of the old rendering", _d_then[0] != _cards(E_DET)[0], True)
reader_view._RUN_VERSIONS.clear()
reader_view._RUN_VERSIONS.update(_rv_versions)

print("== threat model: landscape ==")
_TM_REG = {
    "actor:testfox": {"key": "actor:testfox", "name": "TestFox", "type": "actor"},
    "tool:foxkit": {"key": "tool:foxkit", "name": "FoxKit", "type": "tool"},
}
_TM_LENS = {"home_region": "switzerland", "sectors": ["public-sector"]}


def _tm_entry(slug, day, **kw):
    return mk_entry(slug, day=day, ts=f"{day}T04:00:00Z", **kw)


_TM_ENTRIES = [
    _tm_entry("tm-old", "2026-05-20", priority="high", entities=["actor:testfox"], techniques=["T1190"],
              affected_products=["Fortinet FortiGate"], regions=["switzerland"]),
    _tm_entry("tm-home", "2026-06-28", priority="high", kind="incident", entities=["actor:testfox"],
              techniques=["T1486"], regions=["switzerland"], sectors=["public-sector"], tags=["ransomware"]),
    _tm_entry("tm-kit", "2026-06-29", entities=["tool:foxkit"], techniques=["T1078"],
              affected_products=["Microsoft Entra ID"]),
    _tm_entry("tm-kit2", "2026-06-30", entities=["tool:foxkit"], techniques=["T1078"],
              affected_products=["Microsoft Entra ID"]),
]
_TM_SURFACE = {
    "reviewed": "2026-06-11",
    "components": [{"class": "network-edge", "name": "Zebragate", "vendor": "Zebravendor",
                    "exposure": "internet-facing", "criticality": "high", "notes": "zebranotes"}],
    "suppliers": [{"name": "Quokka Hosting", "relationship": "quokkarelation", "criticality": "high"}],
    "services": [{"name": "llamaportal", "criticality": "high", "depends_on": ["identity"]}],
}
_TM_STATE = {
    "schema": 1,
    "snapshots": [
        {"run_id": "2026-06-14T0900Z-audit", "as_of": "2026-06-14T04:00:00Z", "entries": 1,
         "top": {"actor": ["tool:foxkit"], "technique": [], "vector": [], "product_class": []}},
        {"run_id": "2026-06-21T0900Z-audit", "as_of": "2026-06-21T04:00:00Z", "entries": 1,
         "top": {"actor": ["tool:foxkit", "actor:testfox"], "technique": ["T1190"], "vector": ["T1190"],
                 "product_class": ["network-edge"]}},
    ],
    "pins": [{"kind": "actor", "key": "tool:foxkit", "reason": "Seen at a peer, 2026-06-29/tm-kit",
              "run_id": "2026-06-21T0900Z-audit", "since": "2026-06-21", "until": "2026-08-01"},
             {"kind": "technique", "key": "T1078", "reason": "Quokka Hosting uses it, https://example.com/x",
              "run_id": "2026-06-21T0900Z-audit", "since": "2026-06-21", "until": "2026-08-01"}],
}


def _tm_map(surface=None, state=None, **kw):
    return build.build_threat_model(_TM_ENTRIES, _TM_REG, surface=surface or {}, state=state or {}, lens=_TM_LENS, **kw)


def _tm_page(payload):
    return build.render_threat_model_page(payload, {e["id"]: e for e in _TM_ENTRIES}, site_url="https://x.example/",
                                          cachebust="t", prefix="../", canonical="https://x.example/threat-model/",
                                          registry=_TM_REG)


_tm_with = [build.threat_landscape.build(es, _TM_REG, lens=_TM_LENS) for es in (
    _TM_ENTRIES, _TM_ENTRIES + [_tm_entry("tm-outage", "2026-06-20", kind="outage", priority="high", techniques=[], tags=["outage"],
                                          affected_products=["Fortinet FortiGate"], regions=["switzerland"], sectors=["public-sector"])])]
assert_eq("outage: the threat model is the same with and without it", _tm_with[1], _tm_with[0])


def _tm_words(page):
    """The page as a reader reads it: its text alone, one space between words."""
    page = re.sub(r"</(?:li|p|dt|dd|td|th|h\d|summary)>", " ", page)
    return " ".join(html_mod.unescape(re.sub(r"<[^>]+>", "", page)).split())


_tm_plain = _tm_map()
_tm_html = _tm_page(_tm_plain)
_tm_text = _tm_words(_tm_html)
_tm_actor = {r["key"]: r for r in _tm_plain["landscape"]["rows"]["actor"]}
assert_eq("threat model ranks the store's own actors", sorted(_tm_actor), ["actor:testfox", "tool:foxkit"])
assert_true("threat model documents itself", _tm_plain["_comment"].startswith("The organization's threat model"))
assert_eq("no state file: no snapshot, no pins", (_tm_plain["landscape"]["snapshot"], _tm_plain["landscape"]["pins"]), (None, []))
assert_eq("off-map share counts the last 28 days against the lists before them",
          (_tm_plain["landscape"]["off_map"]["actor"], _tm_plain["landscape"]["off_map"]["days"]), ({"off": 3, "entries": 3}, 28))
assert_eq("empty surface reads as not configured", _tm_plain["organization"]["surface"],
          {"configured": False, "items": 0, "reviewed": "", "components": [], "suppliers": [], "services": []})
for _kind in build.threat_landscape.ROW_KINDS:
    assert_in(f"threat model page has the {_kind} table", f'id="{_kind.replace("_", "-")}"', _tm_html)
assert_in("a row links its evidence entry", 'href="../entries/2026-06-28/tm-home/"', _tm_html)
assert_in("an actor row links its entity page", 'href="../entities/actor%3Atestfox/"', _tm_html)
assert_in("a technique row links the matrix", 'href="../attack/#T1190"', _tm_html)
assert_match("the here count stands apart, with the sector share", r'data-l="Here"[^>]*>2<[^>]*class="sub">1 in sector<', _tm_html)
assert_in("a row says how many entries state no access vector", "1 of 2 findings states no way in", _tm_text)
assert_in("the page says what it does not know", "1 of 1 public incident in ", _tm_text)
assert_in("the page prints the off-map share", "3 of 3 (100 %) new findings", _tm_text)
assert_in("the page says it ranks and never filters", "ranks and never filters", _tm_html)
assert_in("the page says nothing is scanned", "Nothing is scanned", _tm_html)
assert_in("the page says no surface is configured", "No attack surface is configured", _tm_html)
assert_in("and what it is for", "It names the products, services and suppliers the organization runs.", _tm_text)
assert_in("the page says what an exclusion is for", "An exclusion says what the organization does not run", _tm_text)
assert_eq("the page never sends a reader to a file of the repository", re.findall(r"config/[\w.-]+|\b\w+\.yaml\b", _tm_text), [])
assert_in("threat model page links the JSON twin", 'href="../data/threat-model.json"', _tm_html)
assert_in("threat model page marks its nav link active", 'href="../threat-model/" aria-current="page"', _tm_html)
assert_in("threat model is a landing pivot", 'href="threat-model/"', _land)
assert_in("threat model is on the feeds page", "data/threat-model.json",
          build.render_feeds_page(site_url="https://x.example/", cachebust="t", prefix="../",
                                  canonical="https://x.example/feeds/"))
_tm_main = _tm_html[_tm_html.index("<main"):_tm_html.index("</main>")]
_tm_said = re.sub(r"\s+", " ", _tm_text)
assert_eq("what is not set is said once each", [_tm_said.count(w) for w in ("No attack surface is configured", "Nothing is scanned")], [1, 1])
assert_eq("a sentence starts with a capital letter", re.findall(r"[.!?] ([a-z]\w+ \w+)", _tm_words(_tm_main)), [])
assert_eq("an evidence link is a title, never a date or an id", [w for w in re.findall(r'<a class="ev"[^>]*>(.*?)</a>', _tm_main)
                                                           if re.fullmatch(r"[\d-]+|CVE-[\d-]+|\d{4}-\S+/\S+", re.sub(r"<[^>]+>", "", w))], [])
assert_true("and each row has some", _tm_main.count('class="ev"') > 5)
assert_eq("every ranking has the same columns", len({tuple(re.findall(r"<th[^>]*>(.*?)</th>", t)) for t in re.findall(
    r'<div class="ranking">.*?</table>', _tm_main, re.S)}), 1)
assert_eq("each row names one thing, the technique all exposures share stands above them",
          _tm_main[_tm_main.index('id="exposure"'):].split("</section>")[0].count("Exploit Public-Facing Application"), 1)
_tm_rise = copy.deepcopy(_tm_plain)
for _r in _tm_rise["landscape"]["rows"]["exposure"]:
    _r.update(trend="rising", rank_before=9)
assert_eq("nor does a rising exposure repeat it", re.findall(r'<a href="#exposure">([^<]*Exploit Public[^<]*)</a>', _tm_page(_tm_rise)), [])
assert_in("a rising exposure is there", '<a href="#exposure">', _tm_page(_tm_rise).split('id="moving"')[1])
assert_not_in("the sector does not stand on each row", "(public sector)", _tm_said)
assert_eq("no name of a file, a key or a step of the pipeline", [w for w in ("attack_surface", "scope_exclusions", "lead window", "EVT-", "constituency incident",
                                                                    "collects against") if w in _tm_said], [])
assert_eq("no heading of the threat model jumps a level", [(a, b) for a, b in (lambda h: zip(h, h[1:]))(
    [int(x) for x in re.findall(r"<h([1-6])", _tm_main)]) if b > a + 1], [])
# A part of the findings the lists did not hold names no way in at all: both numbers stand there, and they add up.
_tm_gap = copy.deepcopy(_tm_plain)
_tm_gap["landscape"]["hit_rate"].update(targets=64, carried=43, missed=["2026-06-29/tm-kit"] * 15, silent=6)
assert_in("the findings the lists did not hold add up", "Of the 21 that were not held, 15 fitted no row and 6 name no way in", _tm_words(_tm_page(_tm_gap)))

print("== trends ==")


def _tr_page(entries, day="2026-07-15T04:00:00Z"):
    return build.render_trends_page(entries, entities=[
        {"key": "actor:a", "type": "actor", "title": "Actor A", "first_covered": "2026-07-01",
         "appearances": [{"date": d} for d in ("2026-07-01", "2026-07-02", "2026-06-01")]}],
        ref_ts=build.parse_ts(day), site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/trends/")


# Themes of its own: an organization's branding may name others.
_had_cohorts, build.TREND_COHORTS = build.TREND_COHORTS, [
    {"key": k, "title": t, "tags": (k,), "sectors": (), "regions": (), "match": "any"} for k, t in (("ransomware", "Ransomware"), ("supply-chain", "Supply chain"))]
_trends = _tr_page([mk_entry(f"tr-{i}", day=d, ts=f"{d}T04:00:00Z", tags=["ransomware"], techniques=["T1190"])
                    for i, d in enumerate(["2026-06-23"] * 9 + ["2026-07-01"] * 2 + ["2026-07-08"] + ["2026-07-14"] * 4)]
                   + [mk_entry("tr-supply", day="2026-07-01", ts="2026-07-01T04:00:00Z", tags=["supply-chain"])])
_trends_text = _tm_words(_trends[_trends.index("<main"):_trends.index("</main>")])
assert_match("a card names the period of each number", r"Ransomware Last week 1 Week before 2 This week so far 4", _trends_text)
assert_in("one finding can count in several themes, and the page says so", "One finding can count in several themes.", _trends_text)
_tr_charts = {re.search(r'aria-label="([^,]+), W26 to W28', x).group(1): x for x in re.findall(r'<svg class="chart".*?</svg>', _trends, re.S)}
_tr_high = {k: max(float(h) for h in re.findall(r'width="[\d.]+" height="([\d.]+)"', x)) for k, x in _tr_charts.items()}
assert_eq("every chart has one scale: a week with 1 finding is a ninth of a week with 9", round(_tr_high["Ransomware"] / _tr_high["Supply chain"]), 9)
assert_eq("a chart stands on a line and names its first and last week",
          [k for k, x in _tr_charts.items() if not re.search(r"<line .*>W26</text>.*>W28</text>", x, re.S)], [])
assert_eq("names and techniques count over the same days", (_trends_text.count("Last 30 days"), "28 days" in _trends_text), (2, False))
assert_not_in("no column says 1 on every row", ">Findings</th>", _trends)
assert_eq("a week is a row, so no week is cut off", re.findall(r'scope="col">(W\d\d)', _trends), [])
assert_eq("the running week stands first and says so", re.findall(r"W\d\d(?:, not over yet)?", _trends[_trends.index("<table"):])[0], "W29, not over yet")
assert_in("without a full week the page says when the first chart comes", "The first chart appears when the first week is over.", _tr_page([]))
build.TREND_COHORTS = _had_cohorts
if not (Path(build.__file__).resolve().parents[1] / "config" / "instance.yaml").exists():
    assert_eq("a theme is written as the topic pages write it", [x["title"] for x in build.TREND_COHORTS
                                                                 if re.search(r"\w-(?:chain|abuse|sector)|/ week", x["title"])], [])
assert_eq("the graph page starts with a question, not with an empty frame", [w for w in ("data-graph-shell hidden", "<noscript") if w not in build.render_graph_page(
    {"generated_at": "x", "nodes": [], "edges": []}, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/graph/")], [])

assert_not_in("threat model page carries no semicolon in its own copy", "; ",
              re.sub(r"<[^>]+>|&[a-z#0-9]+;", "", _tm_html[_tm_html.index("<h1>Threat model"):_tm_html.index("</main>")]))

# The page shows everything the organization configured. The control is what
# goes into the repository and who may read the site, never a filter.
_tm_full = _tm_map(_TM_SURFACE, _TM_STATE, organization={
    "name": "Acme", "description": "A city",
    "exclusions": [{"id": "no-mainframe", "name": "Mainframes", "match": ["Example Mainframe OS"], "effect": "drop",
                    "reason": "None in the estate", "added": "2026-06-01", "review_by": "2027-06-01"}]})
_tm_full_html = _tm_page(_tm_full)
_tm_org = _tm_full["organization"]
assert_eq("the JSON holds the whole attack surface", _tm_org["surface"],
          {"configured": True, "items": 3, **_TM_SURFACE})
assert_eq("and the exclusions with their reasons", _tm_org["exclusions"][0]["reason"], "None in the estate")
for _w in ("Zebragate", "Zebravendor", "zebranotes", "Quokka Hosting", "quokkarelation", "llamaportal", "2026-06-11",
           "internet-facing", "Criticality", "Network edge", "Depends on Identity and access",
           "<b>Mainframes</b>: no finding", "None in the estate", "Example Mainframe OS"):
    assert_in(f"the page shows {_w}", _w, _tm_full_html)
assert_in("a row names the item that raised it", "Zebragate", json.dumps(_tm_full["landscape"]["rows"]))
assert_eq("the surface moves a weight", _tm_full["landscape"]["rows"] == _tm_plain["landscape"]["rows"], False)
assert_eq("a pin keeps a reason that names a supplier",
          [p["reason"] for p in _tm_full["landscape"]["pins"] if p["key"] == "T1078"],
          ["Quokka Hosting uses it, https://example.com/x"])

_tm_snap = _tm_map(None, _TM_STATE)
assert_eq("the last snapshot is the one compared", _tm_snap["landscape"]["snapshot"],
          {"run_id": "2026-06-21T0900Z-audit", "as_of": "2026-06-21T04:00:00Z"})
assert_eq("each row carries its rank in that snapshot",
          {r["key"]: r["rank_snapshot"] for r in _tm_snap["landscape"]["rows"]["actor"]}, {"tool:foxkit": 1, "actor:testfox": 2})
_tm_snap_html = _tm_page(_tm_snap)
assert_in("the page compares with the snapshot", "since the audit: ", _tm_snap_html)
assert_in("and says of which day it is", 'compares with the lists of 21 Jun', _tm_words(_tm_snap_html))
assert_in("the page shows an active pin with its reason", "Seen at a peer", _tm_snap_html)
assert_in("a pin's entry id links the entry by its title", 'Seen at a peer, <a href="../entries/2026-06-29/tm-kit/">Headline tm-kit</a>', _tm_snap_html)
assert_not_in("without a snapshot there is no such line", "since the audit", _tm_html.lower())

_tm_hit = _tm_plain["landscape"]["hit_rate"]
assert_eq("hit rate counts critical, high and home incidents, and the others beside them",
          (_tm_hit["targets"], _tm_hit["others"], _tm_hit["weeks"]), (1, 2, 4))
assert_in("the page shows the hit rate with its others share", "Of all other findings they held 0 of 2 (0 %)", _tm_text)
assert_in("every row says its confidence", "Confidence", re.findall(r'<td[^>]*data-l="([^"]+)"', _tm_html))
assert_not_in("a level is a word, never a colour", 'class="crit', _tm_html[_tm_html.index('id="landscape"'):_tm_html.index("</main>")])
assert_in("the method says what weights a vote",
          "The home region multiplies a vote by 2, the organization's sector by 1.5", _tm_text)

print("== threat model: records ==")
# The public example ships none. Every part then says what it is for and how a
# record gets there.
for _id, _noun, _how in (("requirements", "requirement", "Only the organization sets one"), ("events", "event", "The organization adds one"),
                         ("scenarios", "scenario", "The organization adds one")):
    _sec = _tm_html[_tm_html.index(f'id="{_id}"'):]
    _sec = _sec[:_sec.index("</section>")]
    assert_in(f"without a record, {_id} says so", f"No {_noun} yet.", _sec)
    assert_in(f"without a record, {_id} says who adds one", _how, _sec[:_sec.index("</p>")])
    assert_in(f"without a record, {_id} links the format", "threat-model/README.md", _sec)
_tm_none = build.render_threat_model_page(
    build.build_threat_model([], {}, surface={}, state={}, lens={"home_region": "", "sectors": []}), {},
    site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/threat-model/")
assert_in("an empty store has an empty landscape and still a page", "Nothing is ranked yet.", _tm_none)
assert_true("and claims no date", "as of" not in _tm_none.lower() and "1970" not in _tm_none and "2000-" not in _tm_none)
_tm_nil = build.build_threat_model([], {}, surface={}, state={}, lens={"home_region": "", "sectors": []})
assert_eq("nor does its JSON", (_tm_nil["as_of"], re.findall(r'"(?:19\d\d|2000)-[^"]*"', json.dumps(_tm_nil))), (None, []))
assert_eq("nor the digest a fire reads", build.threat_landscape.digest(build.threat_landscape.build([], {})),
          "**Landscape**: no entry is published yet, so nothing is ranked.\n")

_TR_FILES = {
    "requirements/PIR-001.md": """id: PIR-001
type: pir
title: "Remote access"
priority: high
created_at: "2026-06-01"
review_by: "2027-06-01"
question: "How do attackers get in through remote access?"
elements:
  - question: "Which gateway flaws are exploited now?"
search_terms: ["gateway zero-day"]
""",
    "requirements/RFI-2026-001.md": """id: RFI-2026-001
type: rfi
title: "FortiGate exposure"
requester: "Mail operations"
created_at: "2026-06-20"
ltiov: "2026-07-15"
question: "Is FortiGate exploited here?"
answers:
  - at: "2026-06-29T04:00:00Z"
    by: "2026-06-29T0400Z-intel"
    outcome: partial
    summary: "TestFox used it."
    entries: ["2026-05-20/tm-old"]
    leads:
      - title: "A page nobody verified"
        url: "https://lead.example/a"
""",
    "requirements/RFI-2026-002.md": """id: RFI-2026-002
type: rfi
title: "Numbat question"
requester: "Numbat office"
created_at: "2026-06-20"
ltiov: "2026-07-15"
question: "Does numbatware run here?"
""",
    "requirements/RFI-2026-003.md": """id: RFI-2026-003
type: rfi
title: "An old request"
created_at: "2026-05-01"
ltiov: "2026-05-15"
question: "Too late?"
""",
    "events/EVT-2026-vote.md": """id: EVT-2026-vote
type: event
title: "Federal vote"
priority: high
created_at: "2026-06-01"
starts: "2026-07-05"
ends: "2026-07-05"
why: "Voting services are a visible target."
hypotheses: ["Hacktivists overload websites."]
actions: ["Test the scrubbing switch."]
""",
    "events/EVT-2026-later.md": """id: EVT-2026-later
type: event
title: "Later summit"
created_at: "2026-06-01"
starts: "2026-11-05"
ends: "2026-11-07"
why: "Delegates are phished."
actions: ["Book the extra shift."]
""",
    "events/EVT-2026-gone.md": """id: EVT-2026-gone
type: event
title: "Gone fair"
created_at: "2026-05-01"
starts: "2026-06-01"
ends: "2026-06-02"
why: "Over."
actions: ["Staff the stand."]
""",
    "events/EVT-2026-numbat-move.md": """id: EVT-2026-numbat-move
type: event
title: "Numbat move"
created_at: "2026-06-01"
starts: "2026-07-01"
ends: "2026-07-09"
why: "numbatware moves."
""",
    "scenarios/SCN-edge.md": """id: SCN-edge
type: scenario
title: "A gateway opens the network"
created_at: "2026-06-01"
review_by: "2027-06-01"
actor_class: "Access brokers"
actors: ["actor:testfox"]
vectors: ["T1190"]
product_classes: ["network-edge"]
services: ["llamaportal"]
suppliers: ["Quokka Hosting"]
impact: "Loss of the network."
actions: ["Check the gateway version."]
evidence: ["2026-05-20/tm-old"]
---

It starts at the **gateway**. See [the entry](../../entries/2026-05-20/tm-old.md).
""",
    "scenarios/SCN-names-the-estate.md": """id: SCN-names-the-estate
type: scenario
title: "Our Zebragate falls"
created_at: "2026-06-01"
review_by: "2027-06-01"
tags: ["ransomware"]
impact: "Outage."
""",
    "scenarios/SCN-numbat.md": """id: SCN-numbat
type: scenario
title: "Numbat scenario"
created_at: "2026-06-01"
review_by: "2027-06-01"
tags: ["ransomware"]
impact: "numbatloss"
""",
    "scenarios/SCN-broken.md": """id: SCN-broken
type: scenario
title: "No impact, so not valid"
""",
}


def _tr_write(root):
    for _name, _text in _TR_FILES.items():
        _p = Path(root) / _name
        _p.parent.mkdir(parents=True, exist_ok=True)
        _p.write_text("---\n" + _text + ("" if "\n---\n" in _text else "---\n"), encoding="utf-8")


import contextlib  # noqa: E402
import posixpath  # noqa: E402
import io  # noqa: E402
with tempfile.TemporaryDirectory() as _td:
    _tr_write(_td)
    with contextlib.redirect_stderr(io.StringIO()) as _err:
        _recs = build.load_threat_records(Path(_td))
assert_eq("every valid record is loaded",
          sorted(r["id"] for r in _recs), sorted(Path(n).stem for n in _TR_FILES if "broken" not in n))
assert_in("an invalid record is announced", "SCN-broken.md", _err.getvalue())

_TR_NOW = build.parse_ts("2026-07-01T04:00:00Z")
_tm_old_entries = _TM_ENTRIES
_TM_ENTRIES = [dict(e, requirements=["PIR-001"]) if e["slug"] == "tm-kit" else e for e in _TM_ENTRIES]
_tr = _tm_map(records=_recs, now=_TR_NOW)
_tr_html = _tm_page(_tr)
_tr_text = _tm_words(_tr_html)
assert_eq("requirements: open requests, standing ones, then the ended",
          [(r["id"], r["state"]) for r in _tr["requirements"]],
          [("RFI-2026-001", "open"), ("RFI-2026-002", "open"), ("PIR-001", "active"), ("RFI-2026-003", "expired")])
assert_eq("a requirement lists the entries that name it or its answers name",
          [r["entries"] for r in _tr["requirements"]], [["2026-05-20/tm-old"], [], ["2026-06-29/tm-kit"], []])
assert_eq("events by date, their state from the date",
          [(r["id"], r["state"], r["live"]) for r in _tr["events"]],
          [("EVT-2026-gone", "past", False), ("EVT-2026-numbat-move", "running", True), ("EVT-2026-vote", "upcoming", True), ("EVT-2026-later", "upcoming", False)])
assert_in("a live event shows its actions", "Test the scrubbing switch.", _tr_html)
assert_in("an event before its lead window shows them too, with the day they apply from",
          "From 22 Oct 2026: Book the extra shift.", _tr_text)
assert_eq("a live event's actions carry no such date", (len(re.findall(r"From \d+ \w+ \d{4}: ", _tr_text)), "Before it Test the scrubbing switch." in _tr_text), (1, True))
assert_eq("the JSON holds them with their lead_start",
          [(r["actions"], r["lead_start"], r["live"]) for r in _tr["events"] if r["id"] == "EVT-2026-later"],
          [(["Book the extra shift."], "2026-10-22", False)])
assert_in("an ended event's actions are past tense", "Was to do Staff the stand.", _tr_text)
assert_eq("a record shows its words, on the page and in the data",
          [w for w in ("Numbat question", "Numbat office", "Numbat move", "numbatware moves.", "Numbat scenario", "numbatloss",
                       "Our Zebragate falls") if w not in _tr_html or w not in json.dumps(_tr)], [])
assert_in("a scenario names its service and supplier", "Against Network edge, llamaportal, Quokka Hosting", _tr_text)
assert_in("a requirement shows what the agents search for", "Searched for: gateway zero-day", _tr_html)
assert_in("an answer shows its outcome and summary", "<b>Partly answered</b>", _tr_html)
assert_in("a lead is a title and a link", '<a href="https://lead.example/a"', _tr_html)
assert_in("a record has an anchor", 'id="RFI-2026-001"', _tr_html)
assert_in("a scenario's text renders, its links routed", 'href="../entries/2026-05-20/tm-old/"', _tr_html)
assert_in("a scenario names its actor", 'href="../entities/actor%3Atestfox/">TestFox</a>', _tr_html)
assert_in("ended records fold", "1 ended", _tr_html)
assert_not_in("no part is called empty when it has a record", " yet.</b>", _tr_html)
assert_eq("a record written after the last fire is read on its own day",
          build.records_as_of(_recs, build.parse_ts("2026-01-01T00:00:00Z")).strftime("%Y-%m-%d"), "2026-06-29")
assert_not_in("a threat model action never reaches the brief's action items", "scrubbing",
              json.dumps(build.build_actions(_TM_ENTRIES, ref_ts=REF_TS, site_url="https://x.example/",
                                             registry=_TM_REG, prod_aliases={})))
# An answer that a later one replaced or withdrew is history, never current.
_RFI_BASE = """---
id: RFI-2026-004
type: rfi
title: "Gateway question"
created_at: "2026-06-20"
ltiov: "2026-07-15"
question: "Was the gateway used?"
answers:
  - at: "2026-06-28T04:00:00Z"
    by: "2026-06-28T0400Z-intel"
    outcome: answered
    summary: "WRONGCLAIM about it."
    entries: ["2026-05-20/tm-old"]
  - at: "2026-06-30T04:00:00Z"
    by: "2026-06-30T0400Z-intel"
    outcome: %s
    supersedes: "2026-06-28T04:00:00Z"
    %s
changes:
  - at: "2026-06-28T04:00:00Z"
    by: "2026-06-28T0400Z-intel"
    summary: "Answer: answered from 1 entry."
  - at: "2026-06-30T04:00:00Z"
    by: "2026-06-30T0400Z-intel"
    summary: "Answer: %s, replaces the one of 2026-06-28T04:00:00Z. The entry names another gateway."
---
"""
_RFI_NEW = _RFI_BASE % ("answered", 'summary: "RIGHTCLAIM about it."\n    entries: ["2026-06-28/tm-home"]', "answered from 1 entry")
_RFI_OUT = _RFI_BASE % ("nothing-found", 'searched: "vendor pages"', "nothing-found")


def _rfi_page(text):
    with tempfile.TemporaryDirectory() as _d:
        (Path(_d) / "requirements").mkdir()
        (Path(_d) / "requirements" / "RFI-2026-004.md").write_text(text, encoding="utf-8")
        _p = _tm_map(records=build.load_threat_records(Path(_d)), now=_TR_NOW)
    _h = _tm_page(_p)
    _h = _h[_h.index('id="RFI-2026-004"'):]
    _h = _h[:_h.index("</article>")]
    return _p["requirements"][0], _h[:_h.index("<details")], _h[_h.index("<details"):]


_row, _now_html, _hist = _rfi_page(_RFI_NEW)
assert_eq("the JSON gives the standing answer as the answer",
          (_row["answer"]["summary"], _row["state"], _row["entries"]), ("RIGHTCLAIM about it.", "answered", ["2026-06-28/tm-home"]))
assert_eq("a replaced answer is history, with its day and reason",
          [(a["summary"], a["replaced_at"], a["withdrawn"], a["reason"]) for a in _row["replaced_answers"]],
          [("WRONGCLAIM about it.", "2026-06-30T04:00:00Z", False, "The entry names another gateway.")])
assert_not_in("no field offers the answers unmarked", "answers", _row)
assert_true("the page shows the standing answer and not the replaced one",
            "RIGHTCLAIM" in _now_html and "WRONGCLAIM" not in _now_html and "tm-old" not in _now_html)
assert_true("its history marks the replaced one", re.search(
    r'<b>Replaced on <time datetime="2026-06-30[^<]*</time></b>, because: The entry names another gateway\..*?<s>WRONGCLAIM about it\.</s>', _hist))
_row, _now_html, _hist = _rfi_page(_RFI_OUT)
assert_eq("a withdrawn answer leaves the request open, without an answer or an entry",
          (_row["answer"], _row["state"], _row["live"], _row["entries"]), (None, "open", True, []))
assert_true("the page then says nothing was found", "<b>Nothing found</b>" in _now_html and "WRONGCLAIM" not in _now_html
            and "Answered" not in _now_html)
assert_true("and its history marks the withdrawal", "<b>Withdrawn on" in _hist and _row["replaced_answers"][0]["withdrawn"])

# tm-old is folded into tm-kit: the records still name the removed id.
_fold = [dict(e, updates=[{"at": "2026-06-30T04:00:00Z", "run_id": "x", "type": "improvement", "internal": True,
                           "summary": "Folded.", "fields": ["updates"], "merged_from": ["2026-05-20/tm-old"]}])
         if e["slug"] == "tm-kit" else e for e in _TM_ENTRIES if e["slug"] != "tm-old"]
_fold = build.shown_threat_records(_recs, _fold, _TR_NOW)
assert_eq("a scenario's folded case is its survivor",
          [r["evidence"] for r in _fold["scenarios"] if r["id"] == "SCN-edge"], [["2026-06-29/tm-kit"]])
_rfi = [r for r in _fold["requirements"] if r["id"] == "RFI-2026-001"][0]
assert_eq("so is an answer's", (_rfi["entries"], "tm-old" in json.dumps(_rfi)), (["2026-06-29/tm-kit"], False))
_TM_ENTRIES = _tm_old_entries

_rq_kw = dict(entries_by_id=by_id, registry={}, runs_by_id={}, day_pages=set(), site_url="https://x.example/",
              cachebust="t", prefix="../../../", canonical="https://x.example/entries/2026-07-03/coolify-rce/")
_rq = render_entry_page(E_CRIT, requirements=[r for r in _recs if r["id"] == "PIR-001"], **_rq_kw)
assert_in("an entry page shows the requirement it answers", 'href="../../../threat-model/#PIR-001"', _rq)
assert_in("an id without a record still shows", "<dt>Answers</dt><dd>RFI-2026-009</dd>",
          render_entry_page(E_CRIT, requirements=[{"id": "RFI-2026-009"}], **_rq_kw))
assert_not_in("an entry that answers none has no such group", "<dt>Answers</dt>", render_entry_page(E_CRIT, **_rq_kw))
_rq_tax = content_model.parse_taxonomy()
assert_eq("requirement ids validate", [content_model.validate_entry(dict(E_CRIT, requirements=v), _rq_tax) for v in
                                       (["PIR-001", "RFI-2026-001"], [], None)], [content_model.validate_entry(E_CRIT, _rq_tax)] * 3)
assert_true("a malformed requirement id is an error",
            all(any("requirement" in x for x in content_model.validate_entry(dict(E_CRIT, requirements=v), _rq_tax))
                for v in (["PIR-1"], ["SCN-edge"], "PIR-001")))

print("== the rows and leads (/vulnerabilities/) ==")
_ST_RULE = "cvss >= 9.0 + network + no-privileges + no-user + automatable + total + known-vendor"


def _st_lead(n, run, product, disposition, *, cves=None, rule="exploited", **more):
    row = {"id": f"L{n:02d}", "run_id": run, "origin": "stream", "rule": rule, "vendor": "Example Vendor",
           "vendor_id": "vendor:example", "product": product, "product_id": None,
           "cves": cves or [_st_cve(10000 + n)], "store": {"entry": None, "seen_in": []}, "also_kev_window": False,
           "carried_from": None, "disposition": disposition, "note": "", "day": run[:10]}
    return row | more


def _st_cve(n, score=9.8, by="cna", exploited=("kev",)):
    return {"id": f"CVE-2099-{n}", "title": f"Flaw {n} <in> a gateway", "published": "2099-01-01T00:00:00Z",
            "cvss": {"score": score, "vector": "CVSS:3.1/AV:N", "by": by} if score else None,
            "exploited": {"by": list(exploited), "since": "2026-07-01"} if exploited else None,
            "automatable": True, "impact": "total", "epss": 0.4}


# What public records really hold: an em dash in a vendor name stopped the first build with real leads.
_ST_ODD = "Odd \u2014 Name CODE7\x00"


_ST_ENTRY = dict(E_CRIT, id="2026-07-02/stream-hit", date="2026-07-02", slug="stream-hit", headline="Example Gateway is exploited",
                 discovered_at="2026-07-02T04:30:00Z", cves=[{"id": "CVE-2099-10001"}, {"id": "CVE-2099-10007"}],
                 updates=[{"at": "2026-07-02T09:00:00Z", "type": "improvement", "internal": True, "merged_from": ["2026-07-01/folded"]}])
_R1, _R2, _R0 = "2026-07-02T0355Z-intel", "2026-07-01T0355Z-intel", "2026-06-20T0355Z-intel"
_ST_STATE = {
    "version": 1, "last_read": "2026-07-02T03:57:10Z", "status": "ok",
    "leads": [
        _st_lead(9, _R0, "Example Oldtimer", "dropped:gate"),
        _st_lead(3, _R2, "Example Mail", "dropped:gate", rule=_ST_RULE, cves=[_st_cve(10003, exploited=())]),
        _st_lead(4, _R2, "Example Files", "dropped:scope", cves=[_st_cve(10004, score=None)]),
        _st_lead(5, _R2, "Example Forms", "dropped:no-detail", cves=[_st_cve(10005, by="cisa", exploited=("cisa",)), _st_cve(10025, exploited=("entry",))]),
        _st_lead(6, _R2, "Example Twin", "dropped:duplicate"),
        _st_lead(7, _R2, "Example Pair", "dropped:gate", cves=[_st_cve(10007), _st_cve(10017)]),
        _st_lead(1, _R1, "Example Gateway", "entry:2026-07-02/stream-hit", product_id="product:example-gateway", carried_from=_R2, day="2026-07-01"),
        _st_lead(2, _R1, "Example Portal", "covered:2026-07-01/folded"),
        _st_lead(8, _R1, "Example Queue", "dropped:carried"),
        _st_lead(10, _R1, "Example Many", "dropped:gate", cves=[_st_cve(10100 + i) for i in range(9)]),
        _st_lead(11, _R1, _ST_ODD, "dropped:gate", vendor=_ST_ODD, cves=[_st_cve(10011) | {"title": _ST_ODD}]),
    ],
    "carried_over": {"count": 1, "ids": ["CVE-2099-10008"], "since": {"CVE-2099-10008": _R1}}, "cursor": {"cve-list": "zebracursor"},
    "holes": ["This layer cannot see a flaw without a CVE id", "91 leads carried over to the next fire: CVE-2099-10008 and more",
              "9 critical flaws at 7 vendors that neither the store nor KEV names are no leads: Zebraholevendor (9)", f"critical flaws at {_ST_ODD}"],
    "unknown_vendors": [{"day": "2026-07-02", "vendor": _ST_ODD, "count": 0}, {"day": "2026-07-02", "vendor": "Nobody Knows", "count": 2}, {"day": "2026-07-01", "vendor": "Someone", "count": 1}],
}
_ST_ADV = [
    {"id": "adv-1a2b3c4d", "component": "Zebragate", "vendor_id": "vendor:example", "product_id": "product:example-gateway",
     "version": "7.4.9", "version_as_of": "2026-06-01", "update": "7.4.12", "if_installed": False,
     "cves": [_st_cve(10001) | {"answer": "affected", "reason": "in-range", "detail": "7.4.0 to 7.4.11", "evidence": "affected[0]",
                                "fixed": "7.4.12", "vendor_url": "https://vendor.example/adv", "entry": "2026-07-02/stream-hit"}],
     "rule": "advisory: affected + exploited", "sentences": ["The CVE record lists version 7.4.9 of Zebragate as affected."],
     "entry": "2026-07-02/stream-hit", "computed_at": "2026-07-02T03:58:00Z"},
    {"id": "adv-2", "component": "Zebramail", "vendor_id": None, "product_id": None, "version": "3.1", "version_as_of": None,
     "update": None, "if_installed": False, "cves": [_st_cve(10099, exploited=()) | {
         "answer": "affected", "reason": "in-range", "detail": "", "evidence": "", "fixed": None, "vendor_url": "javascript:x", "entry": None}],
     "rule": "advisory: affected + exposed + cvss >= 9.0", "sentences": ["The record names no fixed version."],
     "entry": None, "computed_at": "2026-07-02T03:58:00Z", "zebrafield": "zebravalue"}]
_st_kw = dict(entries=[_ST_ENTRY], site_url="https://x.example/", cve_pages={"CVE-2099-10001"},
              product_url=lambda k: f"entities/{k.replace(':', '%3A')}/" if k == "product:example-gateway" else "")
_st_kw["mask"] = build.mask_secrets
_st = cve_stream.build(_ST_STATE, _ST_ADV, **_st_kw)
_stl = {(x["run_id"], x["id"]): x for x in _st["leads"]}
assert_eq("the pages get every lead of the state file, in its order",
          [(x["run_id"], x["id"]) for x in _st["leads"]], [(x["run_id"], x["id"]) for x in _ST_STATE["leads"]])
assert_eq("no field of a lead is lost or changed", [{k: x[k] for k in y if k != "cves"} for x, y in zip(_st["leads"], _ST_STATE["leads"])],
          [{k: v for k, v in y.items() if k != "cves"} for y in _ST_STATE["leads"]])
assert_eq("a lead links its entry", _stl[_R1, "L01"]["outcome"]["entries"],
          [{"id": "2026-07-02/stream-hit", "headline": "Example Gateway is exploited",
            "permalink": "https://x.example/entries/2026-07-02/stream-hit/"}])
assert_eq("a folded entry resolves to its survivor", _stl[_R1, "L02"]["outcome"]["entries"][0]["id"], "2026-07-02/stream-hit")
assert_true("a dropped lead whose CVE has an entry names it, never only 'Dropped'", _stl[_R2, "L07"]["outcome"]["reviewed"])
assert_eq("and says how many of its CVEs the entry names", (_stl[_R2, "L07"]["outcome"]["cves_named"], len(_stl[_R2, "L07"]["cves"])), (1, 2))
assert_eq("a CVE without a page has no link", [c["url"] for c in _stl[_R2, "L03"]["cves"]], [None])
assert_eq("the input is not changed", "outcome" in _ST_STATE["leads"][0], False)
assert_eq("a lead keeps the record's words", _stl[_R1, "L11"]["vendor"], _ST_ODD)
assert_not_in("the reader's place in the sources is not published", "zebracursor", json.dumps(_st))


def _st_page(state, adv=None):
    """What `build` makes of a state file, and the page of it without rows."""
    p = cve_stream.build(state, adv, **_st_kw)
    v = cve_stream.build_rows({}, [], stored={}, history={}, state=state, cves={}, mentions={}, entries=[], names={}, kev=build._KEV, reason=lambda r: "", pages=set(),
                              products={"families": [], "vendor_run": [], "problem": None}, today="2026-07-02", built="2026-07-02T04:00:00Z", mask=build.mask_secrets)
    return p, build.render_vulnerabilities_page(v, p, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/vulnerabilities/")


_sth = _st_page(_ST_STATE, _ST_ADV)[1]
_stt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _sth[_sth.index("<main"):_sth.index("</main>")]))
assert_in("each advisory shows its sentences as the file gives them",
          "The CVE record lists version 7.4.9 of Zebragate as affected.", _sth)
assert_in("a field this page does not know still shows", "zebravalue", _stt)
assert_in("an advisory's fixed version and vendor page stand with its CVE", 'href="https://vendor.example/adv"', _sth)
assert_not_in("a vendor link is http or nothing", "javascript:", _sth)
assert_eq("the page loads one script of its own, from this site", re.findall(r'<script defer src="([^"]*vulns[^"]*)"', _sth), ["../assets/js/vulns.js?v=t"])
for _what, _more, _unread in (
        ("EPSS named by a hole", {"holes": ["epss could not be read (timeout): the leads have no EPSS value"]}, ["EPSS"]),
        ("EPSS named by sources", {"sources": {"cve-list": {"ok": True}, "kev": {"ok": True}, "epss": {"ok": False}}}, ["EPSS"]),
        ("KEV and the CVE list", {"status": "source-unread", "sources": {"cve-list": {"ok": False}, "kev": {"ok": False}}}, ["the CVE list", "CISA KEV"])):
    _p2, _h2 = _st_page(_ST_STATE | _more)
    _said = " and ".join(_unread)
    assert_eq(f"an unread source is named: {_what}", (_p2["unread_sources"], f"{_said[0].upper()}{_said[1:]} could not be read at the last try" in _h2), (_unread, True))

# A string in the shape of a key would fail the whole build (self_check), so it never leaves cve_stream.build.
_ST_KEYS = [_st_lead(50 + i, _R1, f"Product {smp}", "dropped:gate", vendor=f"Vendor {smp}", note=f"Seen {smp}",
                     cves=[_st_cve(10300 + i) | {"title": f"Flaw {smp}\u00e9 in it"}]) for i, smp in enumerate(_SECRET_SAMPLES.values())]
_ST_KEYS.append(_st_lead(70, _R1, "PRIVATE  KEY-----", "dropped:gate", vendor="-----BEGIN", cves=[_st_cve(10370) | {
    "title": "aws_secret_access_key=" + "a" * 40 + '"'}]))
_ST_KEYED = dict(_ST_STATE, leads=[*_ST_KEYS, *_ST_STATE["leads"]], holes=[f"No lead: {x}" for x in _SECRET_SAMPLES.values()],
                 unknown_vendors=[{"day": "2026-07-02", "vendor": x, "count": 1} for x in _SECRET_SAMPLES.values()])
_p2, _h2 = _st_page(_ST_KEYED, [dict(_ST_ADV[0], component=x, sentences=[f"{x} is listed."]) for x in _SECRET_SAMPLES.values()])
for _what, _text in (("page", _h2), ("page's data", json.dumps(_p2, sort_keys=True))):
    assert_eq(f"no key-shaped string reaches the {_what}", scan_for_secrets(_text), [])
    assert_in(f"the {_what} says that something was removed", "[removed]", _text)
assert_eq("a text without one is unchanged", build.mask_secrets("a high-risk-" + "a" * 40 + " finding"), "a high-risk-" + "a" * 40 + " finding")
_st0, _st0h = _st_page(None)
assert_in("without a state file the page says so", "No run has read the public records yet", _st0h)
assert_not_in("and shows no advisories section", "Computed advisories", _st0h)
assert_eq("the same fields are there, without leads", (set(_st0) == set(_st), _st0["leads"], _st0["status"]), (True, [], "not-read"))
with tempfile.TemporaryDirectory() as _td:
    _sp = Path(_td)
    assert_eq("no file is no state", cve_stream.load(_sp / "x.json"), None)
    (_sp / "x.json").write_text("{broken", encoding="utf-8")
    with contextlib.redirect_stderr(io.StringIO()) as _er:
        assert_eq("a broken file does not stop the build", cve_stream.load(_sp / "x.json"), {"status": "unreadable"})
    assert_in("and is announced", "x.json", _er.getvalue())
_pages = subprocess.run([sys.executable, str(ROOT / "site" / "test_cve_pages.py")], capture_output=True, text=True)
assert_eq("site/test_cve_pages.py passes", (_pages.returncode, _pages.stdout[-900:] if _pages.returncode else ""), (0, ""))
_parts = subprocess.run([sys.executable, str(ROOT / "site" / "test_components.py")], capture_output=True, text=True)
assert_eq("site/test_components.py passes", (_parts.returncode, _parts.stdout[-900:] if _parts.returncode else ""), (0, ""))
_exports = subprocess.run([sys.executable, str(ROOT / "site" / "test_exports_guidance.py")], capture_output=True, text=True)
assert_eq("site/test_exports_guidance.py passes", (_exports.returncode, _exports.stdout[-900:] if _exports.returncode else ""), (0, ""))
with tempfile.TemporaryDirectory() as _td:
    (Path(_td) / "p.yaml").write_text("products:\n\t- key: x\n", encoding="utf-8")
    with contextlib.redirect_stderr(io.StringIO()) as _er:
        assert_eq("product names that do not parse leave the pages without them",
                  (build.load_product_names(Path(_td) / "p.yaml"), build.load_product_names(Path(_td) / "none.yaml")), ({}, {}))
    assert_in("and it is announced", "p.yaml not loaded", _er.getvalue())
# After review R9.
_task_e = {"affected_products": ["Microsoft Windows 11", "Roundcube Webmail"], "immediate_action": None,
           "actions": ["Deploy the Windows update.", "Check every Roundcube instance.", "Reset the accounts that opened the file."]}
_task_f = lambda title, e=_task_e: build._tasks_for_product({"title": title, "aliases": []}, e)["actions"]  # noqa: E731
assert_eq("a product page takes no task about another product of the finding",
          (_task_f("Microsoft Windows"), _task_f("Roundcube Webmail")), ([_task_e["actions"][0], _task_e["actions"][2]], _task_e["actions"][1:]))
_near = build._filter_defs([{"regions": ["us", "europe", "dach", "switzerland", "apac"]}])[2]
_home9 = build.threat_landscape.org_lens()["home_region"]
assert_true("the home region stands first among the filters", _home9 not in _near or _near[0] == _home9)
assert_true("the shipped product names load", len(build.load_product_names(ROOT / "config" / "product-names.yaml")) > 5)

print("== a whole build: records, an attack surface, no GitHub ==")
# A small repository as an organization fills it, without a GitHub repository,
# built as a deployment builds it, then every file read.
with tempfile.TemporaryDirectory() as _td:
    _r = Path(_td) / "repo"
    for _d in ("site", "tools", "config", "attack", "docs", "prompts", "sources"):
        shutil.copytree(ROOT / _d, _r / _d, ignore=shutil.ignore_patterns("_site", "__pycache__", "*.pyc"))
    (_r / "README.md").write_text("# About\n\nSee [the state](state/x.json).\n", encoding="utf-8")
    (_r / "entities").mkdir()
    (_r / "entities" / "registry.yaml").write_text(
        'schema: 1\nentities:\n  - key: "actor:testfox"\n    name: "TestFox"\n    type: actor\n    summary: "An actor."\n    aliases: []\n'
        '  - key: "actor:newfox"\n    name: "NewFox"\n    type: actor\n    summary: "An actor."\n    aliases: []\n'
        # A product with what it is and the page that says so, and a key that was folded into it.
        '  - key: "product:rowgate"\n    name: "Example Rowgate"\n    type: product\n    summary: "A gateway for rows."\n'
        '    summary_source: "https://vendor.example/rowgate"\n    aliases: ["Rowgate"]\n'
        '  - key: "product:old-rowgate"\n    name: "Old Rowgate"\n    type: product\n    aliases: []\n    merged_into: "product:rowgate"\n'
        # A folded key whose name is an alias of its target, as 15 pairs of the store are: one product, not two (D46).
        '  - key: "product:rowgate-classic"\n    name: "Rowgate"\n    type: product\n    aliases: []\n    merged_into: "product:rowgate"\n', encoding="utf-8")
    for _e, _more in ((_TM_ENTRIES[0], ["RFI-2026-002", "PIR-001"]), (_TM_ENTRIES[1], ["RFI-2026-002"])):
        _fm = {k: v for k, v in _e.items() if k not in ("id", "date", "slug", "path", "body", "entities")}
        _fm |= {"requirements": _more, "actions": ["Answer for RFI-2026-002."]}
        _p = _r / _e["path"]
        _p.parent.mkdir(parents=True, exist_ok=True)
        _p.write_text(content_model.compose_frontmatter_doc(_fm, "Asked in RFI-2026-002, seen for EVT-2026-numbat-move."),
                      encoding="utf-8")
    # One entry with every field filled, so that each record type of data/ has a record to compare.
    _full = {k: v for k, v in E_CRIT.items() if k not in ("id", "date", "slug", "path", "body")}
    _full |= {"rule_advisory": {"ids": ["adv-1a2b3c4d"], "component": "Example Gateway", "product_id": None,
                                "rule": "advisory: affected + exploited", "computed_at": "2026-06-30T03:58Z"},
              "rule_admission": {"ids": ["due-1a2b3c4d"], "rule": "exploited", "family": "network-edge", "computed_at": "2026-06-30T03:58Z"}}
    _full |= {"title": "Fixture gateway flaw", "headline": "Fixture gateway flaw exploited", "discovered_at": "2026-06-30T04:00:00Z",
              "updated_at": "2026-07-01T04:30:00Z", "run_id": "2026-07-01T0400Z-intel", "entities": ["actor:testfox", "actor:newfox"],
              "techniques": ["T1190"], "updates": [{"at": "2026-07-01T04:30:00Z", "run_id": "2026-07-01T0400Z-intel", "type": "update",
                           "summary": "The vendor released a fix.", "fields": ["cves", "body"]}]}
    (_r / "entries" / "2026-06-30").mkdir(parents=True, exist_ok=True)
    (_r / "entries" / "2026-06-30" / "full-gateway.md").write_text(content_model.compose_frontmatter_doc(
        _full, "The flaw is used, as CVE-2023-34362 was.\n\n**Detection:** a new service account.\n\n**Triage:** an admin change has a ticket.\n\n"
               "**Defender takeaway:** close the port.\n\n"
               "## Update — 2026-07-01T04:30:00Z\n\nA fix is out.\n\n**Defender takeaway:** install it.\n"), encoding="utf-8")
    _home = build.threat_landscape.org_lens(_r / "tools" / "fixtures" / "filled-profile.yaml")
    _near = {k: v for k, v in _TM_ENTRIES[1].items() if k not in ("id", "date", "slug", "path", "body")}
    _near |= {"title": "Fixture incident at home", "headline": "Fixture incident at home", "discovered_at": "2026-06-30T05:00:00Z",
              "regions": [_home["home_region"]], "sectors": _home["sectors"][:1],
              # It names the product and has no CVE row, and no audit re-verified it (state/legacy_review.json below).
              "affected_products": ["Rowgate"]}
    (_r / "state").mkdir(exist_ok=True)
    (_r / "state" / "legacy_review.json").write_text(json.dumps({"entries": {"2026-06-30/full-incident": {"status": "pending"}}}), encoding="utf-8")
    (_r / "entries" / "2026-06-30" / "full-incident.md").write_text(
        content_model.compose_frontmatter_doc(_near, "Files were encrypted."), encoding="utf-8")
    _p = _r / "runs" / "2026-07-01" / "2026-07-01T0400Z-intel.md"
    _p.parent.mkdir(parents=True)
    _p.write_text(content_model.compose_frontmatter_doc(
        {"schema": 1, "run_id": "2026-07-01T0400Z-intel", "kind": "intel", "started": "2026-07-01T04:00:00Z",
         "completed": "2026-07-01T05:00:00Z", "model": "Claude"}, "Swept for SCN-numbat."), encoding="utf-8")
    # One entry of a fire from the list form on (docs/adr/0083): its Detection part is a list of items, two with code.
    _p = _r / "runs" / "2026-06-30" / "2026-06-30T0600Z-intel.md"
    _p.parent.mkdir(parents=True)
    _p.write_text(content_model.compose_frontmatter_doc(
        {"schema": 1, "run_id": "2026-06-30T0600Z-intel", "kind": "intel", "started": "2026-06-30T06:00:00Z", "completed": "2026-06-30T06:30:00Z",
         "model": "Claude", "prompt_version": "v%d.%d" % reader_view.wb.ITEMS_SINCE}, "A fire of the list form."), encoding="utf-8")
    (_r / E_DET["path"]).write_text(content_model.compose_frontmatter_doc(
        {k: v for k, v in E_DET.items() if k not in ("id", "date", "slug", "path", "body")} | {"run_id": "2026-06-30T0600Z-intel"}, DET_BODY), encoding="utf-8")
    # One entry with its versions as data (docs/adr/0085): a range, and a branch that has a fix and no range.
    _E_RNG = mk_entry("full-ranges", day="2026-06-30", ts="2026-06-30T06:10:00Z", priority="high", techniques=["T1190"], affected_products=["Example Rowgate"],
                      title="Fixture rowgate flaw", headline="Fixture rowgate flaw", run_id="2026-06-30T0600Z-intel",
                      cves=[{"id": "CVE-2099-88004", "cvss": "9.4", "vector": "zero-click", "auth": "pre-auth", "status": ["patch-available"],
                             "affected": "2.0.0 before 2.4.1, and the 3 branch before 3.1.2", "fixed": "2.4.1 and 3.1.2",
                             "affected_ranges": [{"product": "Example Rowgate", "introduced": "2.0.0", "fixed": "2.4.1"}], "fixed_versions": ["2.4.1", "3.1.2"], "ranges_complete": False}])
    (_r / _E_RNG["path"]).write_text(content_model.compose_frontmatter_doc(
        {k: v for k, v in _E_RNG.items() if k not in ("id", "date", "slug", "path", "body")}, "The gateway takes a request it should refuse.\n\n**Exposure:** a gateway that the internet reaches.\n"), encoding="utf-8")
    _tr_write(_r / "threat-model")
    (_r / "threat-model" / "requirements" / "RFI-2026-004.md").write_text(
        _RFI_NEW.replace("2026-06-28/tm-home", _TM_ENTRIES[1]["id"]), encoding="utf-8")
    # Every CVE the entries hold or name, and two that were only dropped (review R9 X1).
    _KEV_IDS = sorted({"CVE-2099-20003", "CVE-2099-20005"} | {c for f in (_r / "entries").rglob("*.md") for c in re.findall(r"CVE-\d{4}-\d{4,}", f.read_text(encoding="utf-8"))})
    # What a fire leaves of the CVE stream, and an instance's computed advisories.
    (_r / "state" / "vuln").mkdir(parents=True)
    _leads = [dict(x, cves=[dict(c, cvss=c["cvss"] or {"score": None, "vector": None, "by": None},
                                 exploited=c["exploited"] or {"by": [], "since": None}) for c in x["cves"]]) for x in _ST_KEYED["leads"]]
    _adv = [dict(a, cves=[dict(c, exploited=c["exploited"] or {"by": [], "since": None}) for c in a["cves"]]) for a in _ST_ADV]
    # The rest of the stream and the triage history are the fixtures tools/vuln.py is tested with.
    _vuln = _r / "tools" / "fixtures" / "vuln"
    _tool = json.loads((_vuln / "cve_stream_state.json").read_text(encoding="utf-8"))
    (_r / "state" / "cve_history.jsonl").write_text((_vuln / "cve_history.jsonl").read_text(encoding="utf-8").rstrip() + "\n" + json.dumps(
        {"id": "CVE-2026-34038", "events": [
            {"at": "2026-05-01T04:00Z", "run": "2026-05-01T0400Z-intel", "what": "dropped", "why": "borderline", "note": "no fix yet", "facts": None},
            {"at": "2026-06-29T04:00Z", "run": "2026-07-01T0400Z-intel", "what": "returned", "why": "exploited", "note": "", "facts": None}]}) + "\n", encoding="utf-8")
    (_r / "state" / "cve_stream.json").write_text(json.dumps(dict(
        _ST_KEYED, leads=_leads + _tool["leads"], reads=_tool["reads"], unknown_vendors=_tool["unknown_vendors"],
        kev={"read_at": "2026-07-02T04:00:00Z", "listed": {c: "2021-11-03" for c in _KEV_IDS}})).replace("2026-07-02/stream-hit", "2026-06-30/full-gateway"), encoding="utf-8")
    # Rows of a day, with one damaged line. A day before vuln_rows.FIRST_DAY has no file of its own, so it is a later one.
    _row = lambda i, **m: {"id": i, "pub": "2026-12-01", "seen": "2026-12-01", "mod": "2026-12-01", "vendor": "Example", "product": "Rowgate", "more": 0, "title": f"Row of {i}",  # noqa: E731
                           "score": [9.4, "4.0", "cna"], "way": "", "exploited": None, "poc": [], "auto": None, "impact": None, "ref": "https://vendor.example/adv", "src": ["cve"], **m}
    cve_stream.vw.write(_r / "state" / "cves", [_row("CVE-2099-88001"), _row("CVE-2026-34038", known="network-edge", rule="exploited-in-a-well-known-product", exploited={"by": ["euvd"], "since": "2026-07-01"}),
                                                _row("GHSA-aaaa-bbbb-cccc", src=["github"]), _row("CVE-2099-88003", pub="2026-06-20"), _row("CVE-2099-88004"), _row("CVE-2099-88002", vendor=f"V {_SECRET_SAMPLES[next(iter(_SECRET_SAMPLES))]}")])
    with (_r / "state" / "cves" / "2026" / "2026-12-01.jsonl").open("a", encoding="utf-8") as _fh:
        _fh.write("{broken\n")
    # The facts of three of those rows, each in the file of its row: one with a score, a listing and a product, one whose
    # vector has the shape of a key, one of an older CVE. The other rows have no line.
    _FACT = {"id": "CVE-2099-88001", "cvss": [{"score": 9.4, "version": "4.0", "severity": "CRITICAL", "vector": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N", "by": "cna"}],
             "kev": {"added": "2026-12-02", "due": "2026-12-23", "ransomware": "Unknown"}, "links": {"kev": ["https://vendor.example/adv"]},
             "affected": [{"vendor": "Example", "product": "Rowgate", "cpe": ["cpe:2.3:a:example:rowgate:*:*:*:*:*:*:*:*"], "default": "unaffected",
                           "ranges": [{"scheme": "semver", "introduced": "2.0.0", "fixed": "2.4.1"}], "fixed_versions": ["2.4.1"], "ranges_complete": True}]}
    # The line of the CVE that the entry with structured versions holds: a range that is wider than what is affected, with the fix inside it.
    _FACT4 = {"id": "CVE-2099-88004", "cvss": [{"score": 9.4, "version": "4.0", "severity": "CRITICAL", "vector": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N", "by": "cna"},
                                               {"score": 8.1, "version": "3.1", "by": "cisa"}],
              "kev": {"added": "2026-12-02", "due": "2026-12-23", "ransomware": "Known"}, "links": {"kev": ["https://vendor.example/adv-4"], "ref": ["https://research.example/poc-4"]},
              "affected": [{"vendor": "Example", "product": "Rowgate", "product_id": "product:rowgate", "ranges": [{"introduced": "2.0.0", "fixed": "3.0.0"}],
                            "fixed_versions": ["2.4.1", "3.0.0"], "ranges_complete": False}]}
    cve_stream.vfa.write(_r / "state" / "cve_facts", {
        "CVE-2099-88001": ("2026/2026-12-01.jsonl", _FACT), "CVE-2099-88004": ("2026/2026-12-01.jsonl", _FACT4),
        "CVE-2099-88002": ("2026/2026-12-01.jsonl", {"id": "CVE-2099-88002", "cvss": [{"score": 5.0, "vector": _SECRET_SAMPLES[next(iter(_SECRET_SAMPLES))], "by": "cna"}], "unstated": ["affected"]}),
        # Two products of one line with one CPE name in the older form: one complete with a range, one that is affected by default and names no version.
        "CVE-2099-88003": ("older/2026-06.jsonl", {"id": "CVE-2099-88003", "affected": [
            {"vendor": "Example", "product": "Rowgate", "cpe": ["cpe:/a:example:rowgate"], "ranges": [{"scheme": "semver", "introduced": "1.0.0", "fixed": "2.0.0"}], "ranges_complete": True},
            {"vendor": "Example", "product": "Rowgate packages", "cpe": ["cpe:/a:example:rowgate"], "default": "affected", "ranges_complete": False}], "unstated": ["cvss"]}),
        # A line whose row the site does not list: it goes out only when the setting of the site says "all".
        "CVE-2099-88009": ("older/2026-05.jsonl", {"id": "CVE-2099-88009", "unstated": ["cvss", "affected"]})})
    (_r / "state" / "cves_seen.json").write_text(json.dumps({"cves": [{"id": "CVE-2023-34362", "title": "An older flaw", "first_seen": "2026-06-30", "last_seen": "2026-06-30"}]}), encoding="utf-8")
    (_r / "state" / "vuln" / "advisories.json").write_text(json.dumps(_adv), encoding="utf-8")
    # A made-up profile: the live one holds whatever its organization filled in.
    _prof = (ROOT / "tools" / "fixtures" / "filled-profile.yaml").read_text(encoding="utf-8")
    _at = _prof.index("\nattack_surface:\n")
    _prof = _prof[:_at] + """
attack_surface:
  reviewed: "2026-06-11"
  components:
    - class: "network-edge"
      name: "Zebragate"
      vendor: "Zebravendor"
      exposure: "internet-facing"
      criticality: "high"
      notes: "zebranotes"
  suppliers:
    - name: "Quokka Hosting"
      relationship: "quokkarelation"
      criticality: "high"
  services:
    - name: "llamaportal"
      criticality: "high"
      depends_on: "identity"

scope_exclusions:
  - id: "no-mainframe"
    name: "Mainframe platforms"
    match:
      - "Example Mainframe OS"
    effect: "drop"
    reason: "No mainframe in the estate"
    added: "2026-06-25"
    review_by: "2027-06-01"
""" + _prof[_prof.index("\nvulnerability_triage:\n"):] + """
zebra_block_nobody_knows:
  depth: "1"
  rows:
    - name: "one"
"""
    assert_in("the profile keeps its vulnerability layer, whose answer names no component here",
              "\nvulnerability_layer:\n", _prof)
    (_r / "config" / "org-profile.yaml").write_text(_prof, encoding="utf-8")
    _by = Path(os.environ.get("BRANDING_YAML") or ROOT / "config" / "branding.yaml").read_text(encoding="utf-8")
    _by = re.sub(r"^  github_repo: .*$", '  github_repo: ""', _by, flags=re.M)
    if "github_repo:" not in _by:
        _by = 'site:\n  github_repo: ""\n' + _by
    (_r / "config" / "branding.yaml").write_text(_by, encoding="utf-8")
    # A runner's own variables stand in the environment and change nothing. The build runs with every look-up of a host written down.
    _env = {k: v for k, v in os.environ.items() if k not in ("BRANDING_YAML", "SITE_URL")} | {
        "GITHUB_REPO": "stray/value", "GITHUB_REPOSITORY": "stray/value", "GITHUB_ACTIONS": "true"}
    _res = subprocess.run([sys.executable, "-c", (
        "import runpy, socket, sys\n"
        "def asked(host, *a, **k):\n    open(sys.argv[2], 'a').write(f'{host}\\n')\n    raise OSError('no network in a test')\n"
        "socket.getaddrinfo = asked\nsys.path[0] = sys.argv[1]\nrunpy.run_path(sys.argv[1] + '/build.py', run_name='__main__')\n"),
        str(_r / "site"), str(_r / "asked.txt")], capture_output=True, text=True, env=_env)
    assert_true("without a GitHub repository the build asks no host for anything", not (_r / "asked.txt").exists())
    assert_eq("the small repository builds", (_res.returncode, _res.stderr[-600:] if _res.returncode else ""), (0, ""))
    _site = _r / "site" / "_site"
    assert_match("the build prints its size and file count", r"(?m)^site size: \d+\.\d MiB in \d+ files$", _res.stdout)
    _files = {p.relative_to(_site).as_posix(): p.read_text(encoding="utf-8", errors="replace")
              for p in _site.rglob("*") if p.is_file()} if _site.is_dir() else {}
    assert_true("it wrote the page and its JSON",
                {"threat-model/index.html", "data/threat-model.json"} <= set(_files))
    # A second build of the same repository, on the same day: nothing changed, so nothing is written.
    _res2 = subprocess.run([sys.executable, str(_r / "site" / "build.py")], capture_output=True, text=True, env=_env)
    _again = {p.relative_to(_site).as_posix(): p.read_bytes() for p in _site.rglob("*") if p.is_file()} if _site.is_dir() else {}
    assert_eq("a second build with no change writes no file, the index of the rows with its sha256 values included",
              (_res2.returncode, re.findall(r"writes=\d+", _res2.stdout), sorted(n for n in set(_files) | set(_again) if _files.get(n, "").encode("utf-8", errors="replace") != _again.get(n) and n.endswith((".json", ".html", ".txt")))[:5]),
              (0, ["writes=0"], []))
    assert_not_in("neither the layer nor an unknown block costs the build its attack surface",
                  "attack surface not read", _res.stderr)
    _shapes = {f"{n[5:-5]}:{p}": rows for n, t in _files.items() if re.fullmatch(r"data/(vulns/)?[\w-]+\.json", n)
               for p, rows in data_shapes(json.loads(t)).items()}
    # Every facts part is one type, `vulns/facts:`. A line promises its id and a product `ranges_complete`: every other key of a
    # line stands only where the record gives it (site/schemas/vulns-facts.schema.json names them all).
    for _fk_name in sorted(n for n in _files if re.fullmatch(r"data/vulns/facts/[\w/-]+\.json", n)):
        for _fk_path, _fk_rows in data_shapes(json.loads(_files[_fk_name])).items():
            _shapes.setdefault(f"vulns/facts:{_fk_path}", []).extend(_fk_rows)
    _want = json.loads((ROOT / "site" / "data_keys.json").read_text(encoding="utf-8"))
    assert_eq("no record of a data/*.json file lost a key of site/data_keys.json, and none has a key the file names neither as promised nor as optional",
              [d for d in data_key_defects(_want, _shapes) if d[0] != "site:github"], [])  # no GitHub here
    assert_eq("and the small repository has a record of every type, the optional ones too (its finding in the list form has them)", sorted(set(_want) - set(_shapes)), [])
    _hk = [r for r in _shapes.get("hunts:items[]", [])]
    assert_eq("its hunt file holds records with the items and records without, and both pass",
              (any("detection_items" in r for r in _hk), any("detection_items" not in r for r in _hk)), (True, True))
    # ── data for a matcher: entries.json, the schemas, the finding page, and the proof that docs/matching.md is enough ──
    _ej = json.loads(_files.get("data/entries.json", '{"entries": [], "products": {}}'))
    _ee = {e["id"]: e for e in _ej["entries"]}
    assert_eq("the build writes data/entries.json: every entry of the repository, in the order of the ids",
              ([e["id"] for e in _ej["entries"]], _ej.get("schema")), (sorted(p.relative_to(_r / "entries").as_posix()[:-3] for p in (_r / "entries").rglob("*.md")), 1))
    assert_eq("the entry with structured versions has them with the id of the product, every other row has none of the three keys",
              (_ee["2026-06-30/full-ranges"]["cves"], sorted({k for i, e in _ee.items() if i != "2026-06-30/full-ranges" for c in e["cves"] for k in c})),
              ([{"id": "CVE-2099-88004", "affected": "2.0.0 before 2.4.1, and the 3 branch before 3.1.2", "fixed": "2.4.1 and 3.1.2",
                 "affected_ranges": [{"product": "Example Rowgate", "product_id": "product:rowgate", "introduced": "2.0.0", "fixed": "2.4.1"}],
                 "fixed_versions": ["2.4.1", "3.1.2"], "ranges_complete": False}], ["affected", "fixed", "id"]))
    assert_eq("its products map has the record with what the product is and the page that says so, and the folded key leads to it",
              _ej["products"], {"product:rowgate": {"name": "Example Rowgate", "vendor_id": None, "aliases": ["Rowgate"], "summary": "A gateway for rows.", "summary_source": "https://vendor.example/rowgate"},
                                "product:old-rowgate": {"name": "Old Rowgate", "merged_into": "product:rowgate"}, "product:rowgate-classic": {"name": "Rowgate", "merged_into": "product:rowgate"}})
    _top = {n: json.loads(t) for n, t in _files.items() if re.fullmatch(r"data/[\w-]+\.json", n)}
    assert_eq("every data file with an object at the top says schema 1, and the one with a list at the top is a list as before",
              (sorted(n for n, d in _top.items() if isinstance(d, dict) and d.get("schema") != 1), sorted(n for n, d in _top.items() if not isinstance(d, dict))), ([], ["data/search.json"]))
    # Each schema against the file the build wrote.
    _built_schemas = {n[13:-12]: json.loads(t) for n, t in _files.items() if n.startswith("data/schemas/")}
    assert_eq("the schemas are on the site under data/schemas/, each as site/schemas/ has it and with its own address as $id",
              ({n: {k: v for k, v in s.items() if k != "$id"} for n, s in _built_schemas.items()}, [n for n, s in _built_schemas.items() if not re.fullmatch(rf"https?://[^/]+/data/schemas/{n}\.schema\.json", s.get("$id", ""))]),
              (_sch, []))
    _for = {"data/entries.json": "entries", "data/cves.json": "cves", "data/vulns/index.json": "vulns-index",
            **{n: "vulns-facts" if "/facts/" in n else "vulns-rows" for n in _files if n.startswith("data/vulns/") and n != "data/vulns/index.json"}}
    assert_eq("every built file a matcher reads passes its schema: the entries, the CVEs, the index, each part of rows and each part of facts",
              ({n: schema_defects(_sch[k], json.loads(_files[n]))[:3] for n, k in _for.items() if schema_defects(_sch[k], json.loads(_files[n]))}, len(_for) >= 9, sorted(set(_for.values()))),
              ({}, True, sorted(_sch)))
    # The finding page: versions as data, the public record of its CVE, and what its product is.
    _rg = _files.get("entries/2026-06-30/full-ranges/index.html", "")
    _rg_facts = (re.search(r'(?s)<h2>Facts</h2>.*?</section>', _rg) or [""])[0]
    assert_eq("the page of the entry with structured versions shows the range, the fixed versions and that the ranges are incomplete, under its facts", [w for w in (
        "<summary>Versions as data</summary>", "<div>Example Rowgate: from <code>2.0.0</code> up to, not including, <code>2.4.1</code></div>", "<dt>Fixed in</dt><dd><code>2.4.1</code>, <code>3.1.2</code></dd>",
        "<dd>Incomplete: the cited pages say more about affected versions than these ranges hold.") if w not in _rg_facts], [])
    assert_eq("and what public records state about its CVE: each score with its version and who gave it, the KEV listing with its days, the addresses behind it, labelled as computed", [w for w in (
        "<summary>Public records</summary>", "Computed from public records, not reviewed. They are not the sources of this finding.", "<dd>9.4, CVSS 4.0, CRITICAL, by the record&#39;s author<div><code>CVSS:4.0/",
        "<dd>8.1, CVSS 3.1, by CISA</dd>", '<dt>CISA KEV</dt><dd>Listed on <time datetime="2026-12-02">', '<dt>Action due</dt><dd><time datetime="2026-12-23">', "<dd>Known, in the catalogue&#39;s word</dd>",
        '<dt>Behind the listing</dt><dd><div><a href="https://vendor.example/adv-4" target="_blank" rel="noopener noreferrer">', '<dt>Tagged as an exploit</dt><dd><div><a href="https://research.example/poc-4"',
        '<a href="../../../vulnerabilities/?q=CVE-2099-88004">1 product with the versions of the record</a>') if w not in _rg_facts], [])
    assert_in("its product is described where the page says what is affected, with the source of the description as a link",
              '<span>A gateway for rows.</span> <span class="muted"><a href="https://vendor.example/rowgate" target="_blank" rel="noopener noreferrer">Source</a></span>', _rg)
    assert_eq("an entry without the keys, whose CVE has no line and whose product no summary, has none of the three parts",
              [(n, w) for n, t in _files.items() if n.startswith("entries/") and n.endswith(".html") and "full-ranges" not in n
               for w in ("Versions as data", "Public records", "A gateway for rows.") if w in t and (w, n) != ("A gateway for rows.", "entries/2026-06-30/full-incident/index.html")], [])
    assert_in("the page of the product names the page its description rests on",
              '<dt>Described by</dt><dd><a href="https://vendor.example/rowgate" target="_blank" rel="noopener noreferrer">vendor.example</a></dd>', _files.get("entities/product:rowgate/index.html", ""))
    assert_eq("llms.txt and the feeds page name the file of the entries, its schemas and the page that says how to match", [(n, w) for n in ("llms.txt", "feeds/index.html") for w in (
        "data/entries.json", "data/schemas/entries.schema.json", "about/docs/matching/") if w not in _files.get(n, "")], [])
    assert_true("the page that says how to match is built", "about/docs/matching/index.html" in _files)

    # The proof (docs/matching.md): an invented inventory against the built site, with the rules of that page and nothing else.
    # It reads published files only. The order of two versions is this inventory's own: numbers between dots. The site promises none.
    def _m_order(v: str) -> tuple:
        return tuple(int(x) for x in v.split("."))

    def _m_cpe(name: str) -> tuple:
        f = name.lower().split(":")
        return tuple(f[2:5]) if f[1] == "2.3" else (f[1].lstrip("/"), *f[2:4])

    def _m_in(v: str, r: dict) -> bool:
        return ((r["introduced"] == "0" or _m_order(r["introduced"]) <= _m_order(v)) and ("fixed" not in r or _m_order(v) < _m_order(r["fixed"]))
                and ("last_affected" not in r or _m_order(v) <= _m_order(r["last_affected"])))

    def _m_version(v: str, ranges: list, versions: list, fixed: list, complete: bool, line: bool) -> str:
        """Step 4 of the page. `default` is not asked: it decides nothing."""
        if v in versions:
            return "hit"
        for r in ranges:
            if _m_in(v, r):
                inside = any(_m_in(f, r) and f != r["introduced"] for f in fixed)
                return "follow-up" if line and not complete and inside else "hit"
        return "miss" if complete and (ranges or versions) else "follow-up"

    _M_RANK = ("hit", "follow-up", "miss")   # one CVE, several products or ranges: the stronger result stands

    def _m_match(inv: dict, files: dict) -> list:
        products = json.loads(files["data/entries.json"])["products"]
        # Step 1, rule 3: follow merged_into first, then count the keys. A folded record and its target are one product.
        named = {p.get("merged_into", k) for k, p in products.items() if inv["product"].lower() in [x.lower() for x in (p["name"], *p.get("aliases", []))]}
        pid = next(iter(named)) if len(named) == 1 else None
        out = []
        for part in json.loads(files["data/vulns/index.json"])["facts_parts"]:          # step 2: the products of the facts lines
            for line in json.loads(files["data/vulns/" + part["file"]])["lines"]:
                got = []
                for p in line.get("affected", []):
                    by = ("cpe" if inv.get("cpe") and any(_m_cpe(c) == _m_cpe(inv["cpe"]) for c in p.get("cpe", [])) else
                          "package" if inv.get("purl") and p.get("purl", "").split("@")[0] == inv["purl"].split("@")[0] else
                          "id" if pid and p.get("product_id") == pid else None)
                    if by:
                        got.append((_m_version(inv["version"], p.get("ranges", []), p.get("versions", []), p.get("fixed_versions", []), p["ranges_complete"], True), by))
                if got:                                                                  # one result for the line
                    result, by = min(got, key=lambda g: _M_RANK.index(g[0]))
                    out.append((line["id"], "line", by, result))
        for e in json.loads(files["data/entries.json"])["entries"]:                     # step 3: the findings
            if pid and any(a["product_id"] == pid for a in e["affected_products"]):
                how = "id, not re-verified" if e["legacy_unverified"] else "id"
                for c in e["cves"] or [{"id": None}]:                                   # no CVE row: the finding names the product, a follow-up
                    mine = [r for r in c.get("affected_ranges", []) if r["product_id"] == pid]
                    out.append((c["id"], e["id"], how, _m_version(inv["version"], mine, [], [], c["ranges_complete"], False) if mine else "follow-up"))
        return sorted(out, key=str)

    _M_CPE = "cpe:2.3:a:example:rowgate:{}:*:*:*:*:*:*:*"
    _M_ENTRY = "2026-06-30/full-ranges"
    _M_NAMED = (None, "2026-06-30/full-incident", "id, not re-verified", "follow-up")   # the finding without a CVE row that names the product
    for _what, _inv, _want in (
            ("a hit: the CPE name fits a line whose range holds the version, and the product id fits the line and the finding of another CVE, whose range holds it too, but that line has a fix inside "
             "its range. The name stands on a folded record and on its target, which are one product. A third line has two products with that CPE name in the older form: a miss and a follow-up are a follow-up",
             {"product": "Rowgate", "version": "2.3.0", "cpe": _M_CPE.format("2.3.0")},
             [("CVE-2099-88001", "line", "cpe", "hit"), ("CVE-2099-88003", "line", "cpe", "follow-up"), ("CVE-2099-88004", _M_ENTRY, "id", "hit"), ("CVE-2099-88004", "line", "id", "follow-up"), _M_NAMED]),
            ("a miss: the line is complete and its range ends before the version, and nothing else decides it",
             {"product": "Rowgate", "version": "2.4.1", "cpe": _M_CPE.format("2.4.1")},
             [("CVE-2099-88001", "line", "cpe", "miss"), ("CVE-2099-88003", "line", "cpe", "follow-up"), ("CVE-2099-88004", _M_ENTRY, "id", "follow-up"), ("CVE-2099-88004", "line", "id", "follow-up"), _M_NAMED]),
            ("two products of one line that disagree: a hit and a follow-up are a hit. The product that is affected by default and names no version gives the follow-up, never a hit of its own",
             {"product": "Rowgate", "version": "1.5.0", "cpe": "cpe:/a:example:rowgate:1.5.0"},
             [("CVE-2099-88001", "line", "cpe", "miss"), ("CVE-2099-88003", "line", "cpe", "hit"), ("CVE-2099-88004", _M_ENTRY, "id", "follow-up"), ("CVE-2099-88004", "line", "id", "follow-up"), _M_NAMED]),
            ("an incomplete range: a version below the one range of the finding is a follow-up and never a miss. A finding without a CVE row that names the product is a follow-up, and says that nobody re-verified it",
             {"product": "Example Rowgate", "version": "1.9.0"}, [("CVE-2099-88004", _M_ENTRY, "id", "follow-up"), ("CVE-2099-88004", "line", "id", "follow-up"), _M_NAMED]),
            ("a branch without a range: the finding has the fix of the 3 branch and no range for it, so the version is a follow-up",
             {"product": "Old Rowgate", "version": "3.0.5"}, [("CVE-2099-88004", _M_ENTRY, "id", "follow-up"), ("CVE-2099-88004", "line", "id", "follow-up"), _M_NAMED]),
            ("nothing: a product that no record, line or finding names", {"product": "Rowlamp", "version": "2.3.0", "cpe": "cpe:2.3:a:example:rowlamp:2.3.0:*:*:*:*:*:*:*"}, [])):
        assert_eq(f"matching by docs/matching.md, {_what}", _m_match(_inv, _files), _want)
    _m_two = [k for k, p in _ej["products"].items() if "rowgate" in [x.lower() for x in (p["name"], *p.get("aliases", []))]]
    assert_eq("the name of that inventory row fits two records, a folded one and its target: counted as records they would give no id", sorted(_m_two), ["product:rowgate", "product:rowgate-classic"])
    _m_marks = {f: {x["id"]: x["legacy_unverified"] for x in json.loads(_files[f"data/{f}.json"])[k]} for f, k in (("entries", "entries"), ("alerts", "alerts"), ("actions", "items"), ("briefbook", "entries"))}
    assert_eq("entries.json marks the entry that no audit re-verified, and only that one, and says of each entry what alerts.json, actions.json and briefbook.json say of it",
              ([i for i, v in _m_marks["entries"].items() if v], [(f, i) for f in ("alerts", "actions", "briefbook") for i, v in _m_marks[f].items() if _m_marks["entries"][i] is not v],
               all(m for m in _m_marks.values())), (["2026-06-30/full-incident"], [], True))
    assert_eq("and each record has the headline of its entry", (_ee[_M_ENTRY]["headline"], _ee["2026-06-30/full-incident"]["headline"]), ("Fixture rowgate flaw", "Fixture incident at home"))
    assert_true("and the branch without a range has its fixed version in the data, for the reader who follows up",
                "3.1.2" in _ee[_M_ENTRY]["cves"][0]["fixed_versions"] and not any(r["introduced"].startswith("3") for r in _ee[_M_ENTRY]["cves"][0]["affected_ranges"]))
    # Detection items and code, as the build writes them.
    _dh = {x["id"]: x for x in json.loads(_files.get("data/hunts.json", '{"items": []}'))["items"]}
    assert_eq("the built hunts.json: the finding in the list form has its items beside its text, the older finding the keys it always had",
              (_dh.get(E_DET["id"], {}).get("detection_items"), _dh.get(E_DET["id"], {}).get("detection"), list(_dh.get("2026-06-30/full-gateway", {}))),
              (DET_ITEMS, f"Search the last 30 days.\n\n{_D_LIST}", sorted(_HUNT_KEYS)))    # the file is written with its keys sorted
    assert_eq("its page and the hunt page show each block under its item, with the line that says what it is",
              [(t.count('<figure class="code"><pre><code>'), t.count("structure checked, not tested on live data"), t.count("not checked, not tested"), t.count("<b>Process creation:</b>"))
               for t in (_files.get(f'entries/{E_DET["id"]}/index.html', ""), _files.get("hunt/index.html", ""))], [(2, 1, 1, 1)] * 2)
    assert_eq("the items stand in hunts.json alone: no other data file, feed or export has the key",
              [n for n, t in _files.items() if "detection_items" in t and n.endswith((".json", ".xml", ".csv")) and n != "data/hunts.json"], [])
    _dg = [a["guidance"]["detection"] for a in json.loads(_files.get("data/alerts.json", '{"alerts": []}'))["alerts"] if a["id"] == E_DET["id"]]
    _ds = [o["description"] for o in json.loads(_files.get("stix/bundle.json", '{"objects": []}'))["objects"] if o["type"] == "report" and "Fixture package" in o["description"]]
    _dm = [a["value"] for n, t in _files.items() if n.startswith("misp/") and "Fixture package" in t for a in json.loads(t).get("Event", {}).get("Attribute", []) if a["comment"] == "Detection"]
    assert_eq("alerts.json, the STIX report and the MISP event carry the text as it is, with its code",
              (_dg, [f"\n\nDetection: Search the last 30 days.\n\n{_D_LIST}\n\nTriage: " in d for d in _ds], _dm), ([f"Search the last 30 days.\n\n{_D_LIST}"], [True], [f"Search the last 30 days.\n\n{_D_LIST}"]))
    # D42: wherever a built file shows a block, the block stands once per item and has its line.
    _dcount = {}
    for _n in (n for n in _files if n.endswith(".xml") and "/" not in n):
        for _it in re.findall(r"<item>.*?</item>", _files[_n], re.S):
            if "Fixture package" in _it:
                _t = html_mod.unescape(_it) if "&lt;pre&gt;" in _it else _it
                _dcount[_n] = (_t.count("<pre>"), _t.count(_d_lines[0]), _t.count(_d_lines[1]), _t.count('<div class="callout__body"></div>'))
    _dbb = [e for e in json.loads(_files.get("data/briefbook.json", '{"entries": []}'))["entries"] if e.get("id") == E_DET["id"]]
    assert_eq("every feed that shows the finding shows each block once, with its line, and no empty box",
              (sorted(set(_dcount.values())), "feed.xml" in _dcount and "feed-items.xml" in _dcount), ([(2, 1, 1, 0)], True))
    assert_eq("briefbook.json: the card in `html` has each block once, with its line",
              [(e["html"].count("<pre>"), e["html"].count(_d_lines[0]), e["html"].count(_d_lines[1])) for e in _dbb], [(2, 1, 1)])
    assert_in("the feed has it with the label on the line of its lead", "&lt;strong&gt;Detection:&lt;/strong&gt; Search the last 30 days.&lt;/p&gt;" if "&lt;strong&gt;Detection" in _files.get("feed-items.xml", "")
              else "<strong>Detection:</strong> Search the last 30 days.</p>", _files.get("feed-items.xml", ""))
    assert_in("the entry's Markdown twin is the file as it was written, fence line and all", f"  {_F}commands source license=CC-BY-4.0\n  {_D_CHECK}\n  {_F}", _files.get(f'entries/{E_DET["id"]}/index.md', ""))
    _vp, _vd = _files.get("vulnerabilities/index.html", ""), {n: json.loads(t) for n, t in _files.items() if n.startswith("data/vulns/")}
    assert_true("the build writes the page of the vulnerabilities and its parts", _vp and {"data/vulns/index.json", "data/vulns/decided.json", "data/vulns/on-file.json",
                "data/vulns/older.json", "data/vulns/day/2026-12-01.json"} <= set(_files))
    _html = {n: t for n, t in _files.items() if n.endswith(".html")}
    assert_eq("the policy of every page refuses an inline style, and no page holds one", ([n for n, t in _html.items() if not _refuses_inline_style(t)],
              [n for n, t in _html.items() if _INLINE_STYLE.search(t)]), ([], []))
    assert_eq("every page loads the one stylesheet of the site", [n for n, t in _html.items() if len(re.findall(r"assets/css/site\.css", t)) != 1 or "styles.css" in t], [])
    assert_eq("no page and no script sends a reader on", ([n for n, t in _html.items() if re.search(r"http-equiv=.?refresh", t, re.I)],
              [n for n, t in _files.items() if n.endswith(".js") and re.search(r"location\.replace", t)], build.redirects(_site)), ([], [], []))
    assert_eq("every link leads to a file and a part of it that the build wrote", build.dead_links(_site, "https://" + re.search(r"<loc>https?://([^/]+/)", _files["sitemap.xml"])[1]), [])
    def _tagged(x, at: str = "") -> set[str]:
        return ({at} if isinstance(x, str) and "<wbr>" in x else set()) if not isinstance(x, (dict, list)) else set().union(
            *(_tagged(v, k if isinstance(x, dict) and at != "feed" else at) for k, v in (x.items() if isinstance(x, dict) else enumerate(x))))
    assert_eq("no feed, text or data file carries a break point, only the rows that brief.js puts into the page (`feed` of timeline.json)", (
        [n for n, t in _files.items() if "<wbr>" in t and not n.endswith((".html", ".js")) and n != "data/timeline.json"], _tagged(json.loads(_files["data/timeline.json"])) - {"feed"}), ([], set()))
    _marks = {n: set(re.findall(r'data-region="([^"]*)"', t)) for n, t in _html.items()}
    assert_eq("every page marks its menu and its foot, and no mark is one the tracker does not know", (
        [n for n, m in _marks.items() if not {"menu", "footer"} <= m], set().union(*_marks.values()) - {"body", "sources", "quote", "facts", "record", "menu", "footer"}), ([], set()))
    assert_true("a finding marks its sources, facts and record too", {"sources", "facts", "record"} <= _marks["entries/2026-06-30/full-gateway/index.html"])
    assert_eq("an address that is gone has no file", [a for a in ("live", "cves", "stream", "topics", "threat-map", "regions", "sectors", "weekly", "briefs") if f"{a}/index.html" in _files], [])
    assert_in("and the page is in it", "/vulnerabilities/<", _files.get("sitemap.xml", ""))
    _nf = _files.get("404.html", "")
    assert_true("the page for a wrong address: one name for the archive, the newest findings, no index",
                ">Daily briefs</a>" in _nf and '<article class="row"' in _nf and "noindex" in _nf and "data-404-cve" in _nf)
    assert_eq("and it leads on: the live brief, the search of the vulnerabilities, all names, the archive",
              [w for w in ("The page at this address is gone", "Live brief</a>", "Search the vulnerabilities</a>", "All names</a>", "Daily briefs</a>") if w not in _nf], [])
    _sm = dict(re.findall(r"<url><loc>https?://[^/]+/([^<]*)</loc>(.*?)</url>", _files.get("sitemap.xml", "")))
    _pages = {n[:-10] for n, t in _files.items() if n.endswith("index.html") and 'content="noindex' not in t}
    assert_eq("the sitemap has every page that is for a search result, and no other (D-070, D-078)", sorted({unescape(urllib.parse.unquote(u)) for u in _sm} ^ _pages)[:5], [])
    # The copy of the repository in this test has no history, so its documents have no day.
    assert_eq("each with the day of its last change (D-071)", [u for u, t in _sm.items() if "<lastmod>" not in t and not u.startswith("about/")], [])
    _titles = [m for n in _pages if not n.startswith("entries/") for m in re.findall(r"<title>([^<]*)", _files[n + "index.html"])]
    assert_eq("no two of them share a title (D-076)", sorted({t for t in _titles if _titles.count(t) > 1}), [])
    assert_true("a topic page says when it last changed", re.search(r"/tags/[^<]+</loc><lastmod>\d{4}-", _files.get("sitemap.xml", "")))
    assert_eq("a tracked CVE has a row and no page", ("CVE-2099-88001" in _files["data/vulns/day/2026-12-01.json"], [n for n in _files if "CVE-2099-88001" in n]), (True, []))
    assert_eq("a damaged row file builds with a message, and the page says so", ("warning: state/cves: 1 files or lines" in _res.stderr, "Some rows on file could not be read" in _vp,
              [p["file"] for p in _vd["data/vulns/index.json"]["parts"] if p["damaged"]]), (True, True, ["day/2026-12-01.json"]))
    _vi = _vd["data/vulns/index.json"]
    assert_eq("every part is under 4 MiB and listed, the parts of the facts too", ([n for n in _vd if len(_files[n].encode()) >= 4 << 20],
              {f'data/vulns/{p["file"]}' for p in [*_vi["parts"], *_vi["facts_parts"]]} ^ set(_vd)), ([], {"data/vulns/index.json"}))
    # The facts of a CVE: parts of their own beside the rows, listed with a sha256, and the first day read from the store.
    assert_eq("the facts of the rows stand in parts of their own, one for the day and one for the month of an older CVE",
              [(p["file"], p["kind"], p["pub"], p["lines"]) for p in _vi["facts_parts"]], [("facts/day/2026-12-01.json", "day", "2026-12-01", 3), ("facts/older/2026-06.json", "older", "2026-06", 1)])
    assert_eq("each part of rows and of facts has the size and the sha256 of the file on disk", [p["file"] for p in [*_vi["parts"], *_vi["facts_parts"]]
              if (len(_files[f'data/vulns/{p["file"]}'].encode()), hashlib.sha256(_files[f'data/vulns/{p["file"]}'].encode()).hexdigest()) != (p["bytes"], p["sha256"])], [])
    assert_eq("a line is published as the store holds it, and no row part carries a fact",
              (_vd["data/vulns/facts/day/2026-12-01.json"]["lines"][0], [n for n in _vd if "/facts/" not in n and n != "data/vulns/index.json" and ("ranges_complete" in _files[n] or "CVSS:4.0" in _files[n])]), (_FACT, []))
    assert_eq("the index names the first day of the facts and says what is covered, as data and in words", (
        _vi["facts_since"], {k: _vi["coverage"][k] for k in ("computed", "reviewed", "row_absent", "facts_absent")}, len(_vi["coverage"]["sources"]),
        [w for w in ("first written on or after 2026-12-01", "A row without a facts line says nothing", "Nobody reviewed them") if w not in " ".join(_vi["coverage"]["text"])]),
        ("2026-12-01", {"computed": True, "reviewed": False, "row_absent": "no statement", "facts_absent": "no statement"}, 6, []))
    assert_eq("the index says as data from which day the facts are those of the whole store, that no line was left out, and how many lines of a part have a row listed here",
              (_vi["coverage"]["facts_complete_from"], _vi["facts_unread"], [(p["file"], p["rows_listed"], p["unread"], p["damaged"]) for p in _vi["facts_parts"]],
               [json.loads(_files[f'data/vulns/{p["file"]}'])["unread"] for p in _vi["facts_parts"]]),
              (cve_stream.back_to(_vi["today"], _vi["days"]), 0, [("facts/day/2026-12-01.json", 3, 0, False), ("facts/older/2026-06.json", 1, 0, False)], [[], []]))
    assert_eq("the facts on the site are those of the listed rows, and the index names the folder of the repository that holds every line",
              (_vi["coverage"]["facts_on_site"], _vi["coverage"]["facts_store"], "CVE-2099-88009" in "".join(_files[n] for n in _vd), (_r / _vi["coverage"]["facts_store"] / "older" / "2026-05.jsonl").is_file()),
              ("listed", "state/cve_facts/", False, True))
    assert_eq("the page has the place for the facts of one CVE, says since when there are any, and keeps its label", [w for w in (
        '<div class="more-text" data-vn-facts hidden></div>', "Facts are on file for rows first written on or after", "The rows come from public records and are not reviewed.") if w not in _vp], [])
    assert_eq("llms.txt names the parts of the facts and the fifth state of a CVE's history", [w for w in ("facts_parts[]", "facts_since", "sha256", "named|weaker", "rows_listed", "facts_unread", "facts_complete_from", "unread[]", "facts_on_site", "facts_store") if w not in _files.get("llms.txt", "")], [])
    _r38 = next(x for x in _vd["data/vulns/decided.json"]["rows"] if x["id"] == "CVE-2026-34038")
    assert_eq("the row of a covered CVE has its entry, its page, whose score it is and who says exploited, with the KEV day",
              (_r38["status"], _r38["entry"][0], _r38["page"], _r38["score"], _r38["exploited"]), ("entry", "2026-06-30/full-gateway", True, [9.4, "4.0", "cna"], {"by": ["kev", "euvd"], "since": "2021-11-03"}))
    assert_in("its headline is linked on the built page", 'href="../entries/2026-06-30/full-gateway/"', _vp)
    assert_eq("no key-shaped string of the state files is in the site", [n for n in ("vulnerabilities/index.html", *_vd)
                                                                         if any(x in _files.get(n, "") for x in _SECRET_SAMPLES.values())], [])
    assert_in("the built page shows the computed advisory", "Zebramail", _vp)
    for _w in ("Example Portal", "Zebramail", "Rowgate"):
        assert_not_in(f"{_w} stays out of the feed and the landing page", _w, _files.get("feed-items.xml", _w) + _files.get("index.html", _w))
    assert_eq("llms.txt and the feeds page name the new files", ("data/vulns/index.json" in _files.get("llms.txt", ""), "data/vulns/index.json" in _files.get("feeds/index.html", "")), (True, True))
    assert_in("an entry that a rule admitted says so", "Admitted by a rule, not by triage", _files.get("entries/2026-06-30/full-gateway/index.html", ""))
    # CVEs with a triage history: on the page of a covered one, on a small page of their own, in the index and in the data.
    _hist = json.loads(_files.get("data/cve-history.json", '{"cves": {}}'))["cves"]
    _only, _cov = _files.get("entities/CVE-2099-20003/index.html", ""), _files.get("entities/CVE-2026-34038/index.html", "")
    assert_eq("each CVE has one state", [_hist.get(c, {}).get("state") for c in ("CVE-2026-34038", "CVE-2099-20003", "CVE-2099-20002")],
              ["entry", "dropped", "lead"])
    assert_eq("the page of a covered CVE shows how it came back", [w for w in (
        'id="triage-history"', "<b>Published.</b>", "Back as a lead", "A close call, with too little urgency or reach for a finding: no fix yet",
        'href="../../runs/2026-07-01T0400Z-intel/"', '<a href="#triage-history">Published</a>') if w not in _cov], [])
    assert_eq("a dropped CVE has a page with its reason, out of search engines and the sitemap", (
        "Not relevant enough for the readers of this site" in _only, 'content="noindex, follow"' in _only, "CVE-2099-20003" in _files.get("sitemap.xml", "")), (True, True, False))
    _cve_all = {n.split("/")[1] for n in _files if re.fullmatch(r"entities/CVE-[\d-]+/index\.html", n)}
    assert_eq("a CVE that findings only name has no page and stands in the rows on file", ("CVE-2023-34362" in _cve_all, "CVE-2099-20003" in _cve_all,
              "CVE-2023-34362" in _files.get("data/vulns/on-file.json", "")), (False, True, True))
    # Valid HTML: no attribute twice in a tag (D-065), no id twice in a page, no level of heading left out (D-117).
    _odd = []
    for n, t in _files.items():
        if not re.fullmatch(r"(?:entities|vulnerabilities|sources)/.*index\.html", n):
            continue
        _lv = [1, *(int(x) for x in re.findall(r"<h([1-6])\b", t))]
        _ids = re.findall(r'\sid="([^"]*)"', t)
        _odd += [(n, a, b) for a, b in zip(_lv, _lv[1:]) if b > a + 1] + [(n, x) for x in sorted(set(_ids)) if _ids.count(x) > 1]
        _odd += [(n, x[:80]) for x in re.findall(r"<[a-z][^>]*>", t) if len(k := re.findall(r'\s([\w-]+)="[^"]*"', x)) != len(set(k))]
    assert_eq("vulnerabilities, entities and sources are valid in ids, attributes and headings", _odd, [])
    assert_true("that page stays small", 0 < len(_only.encode()) < 16_000)
    assert_eq("it is no entity record", [n for n in ("entities/index.html", "data/graph.json") if "CVE-2099-20003" in _files.get(n, "")]
              + [k for k in ("cves", "mentions") if "CVE-2099-20003" in json.loads(_files.get("data/cves.json", "{}")).get(k, {})], [])
    assert_true("search finds it", any(x["id"] == "CVE-2099-20003" and "not reviewed" in x["meta"] for x in json.loads(_files.get("data/search.json", "[]"))))
    assert_eq("the landing page lists open leads, below the findings and hidden with them", (
        '<section class="sec" id="leads">' in _files.get("index.html", ""), ">Not reviewed<" in _files.get("index.html", ""),
        _files.get("index.html", "").find('id="action-items"') > _files.get("index.html", "").find('id="leads"') > _files.get("index.html", "").find("data-window-end") > 0), (True, True, True))
    assert_in("cves.csv gained its columns at the end", ",latest_entry_url,state,came_back,kev_since,cvss_version\n", _files.get("data/cves.csv", ""))
    _cj = json.loads(_files.get("data/cves.json", "{}"))
    _kp = {c: _files.get(f"entities/{c}/index.html", "") for c in _KEV_IDS}
    _kp = {c: h for c, h in _kp.items() if "<dt>Exploited</dt>" in h}
    assert_true("the repository has listed CVEs of each kind", {"CVE-2099-20003", "CVE-2099-20005", "CVE-2026-34038"} <= set(_kp) and "CVE-2023-34362" in _cj["mentions"])
    assert_eq("no page of a CVE in the stored KEV list prints a no", [c for c, h in _kp.items() if not re.search(
        r"<dt>Exploited</dt><dd[^>]*>Yes, in CISA KEV since <time[^>]*>3 Nov 2021</time> <span class=\"muted\">\(catalogue read <time[^>]*>2 Jul 2026<", h)], [])
    _all = {x["id"]: x for n, d in _vd.items() for x in d.get("rows", [])}
    assert_eq("nor does its row", [c for c in _kp if "kev" not in _all[c].get("exploited", {}).get("by", []) or _all[c]["exploited"]["since"] != "2021-11-03"], [])
    assert_eq("the KEV day has its own field, for every CVE on file", (
        {r["kev_since"] for c, r in _cj["cves"].items() if c in _KEV_IDS}, _cj["kev_catalogue"]["listed"] == dict.fromkeys(_KEV_IDS, "2021-11-03")),
        ({"2021-11-03"}, True))
    assert_match("tasks come before the triage history of a published CVE", r'(?s)id="do-now".*>Facts</h2>.*id="triage-history".*id="findings"', _cov)
    assert_in("an entry a rule admitted says so", "Admitted by a rule for Example Gateway, not by triage",
              _files.get("entries/2026-06-30/full-gateway/index.html", ""))
    _shown = ("Zebragate", "Zebravendor", "zebranotes", "Quokka Hosting", "quokkarelation", "llamaportal",
              "No mainframe in the estate", *(Path(n).stem for n in _TR_FILES if "broken" not in n))
    for _n in ("threat-model/index.html", "data/threat-model.json"):
        assert_eq(f"{_n} shows the whole attack surface and every record",
                  [w for w in _shown if w not in _files.get(_n, "")], [])
    # Layout and filters in a real browser, where one is installed: what a text check cannot see.
    _node = None if os.environ.get("SITE_TEST_NO_BROWSER") else shutil.which("node")
    _bc = subprocess.run([_node, str(ROOT / "site" / "browser_check.js"), str(_site)], capture_output=True, text=True) if _node else None
    if _bc is None or _bc.returncode == 77:
        print("  skip browser check: " + (_bc.stdout.strip() if _bc else "node is not installed"))
    else:
        assert_eq("site/browser_check.js passes on the small repository", (_bc.returncode, (_bc.stdout + _bc.stderr)[-1500:] if _bc.returncode else ""), (0, ""))
    # ── the same repository with the other value of the one setting: every facts line of the store on the site ──
    _a = Path(_td) / "all-facts"
    shutil.copytree(_r, _a, ignore=shutil.ignore_patterns("_site", "__pycache__"))
    _cs = (_a / "site" / "cve_stream.py").read_text(encoding="utf-8")
    assert_eq("one line of site/cve_stream.py holds the setting", _cs.count('\nFACTS_ON_SITE = "listed"\n'), 1)
    (_a / "site" / "cve_stream.py").write_text(_cs.replace('\nFACTS_ON_SITE = "listed"\n', '\nFACTS_ON_SITE = "all"\n'), encoding="utf-8")
    _ra = [subprocess.run([sys.executable, str(_a / "site" / "build.py")], capture_output=True, text=True, env=_env) for _ in range(2)]
    _af = {p.relative_to(_a / "site" / "_site").as_posix(): p.read_text(encoding="utf-8", errors="replace") for p in (_a / "site" / "_site").rglob("*") if p.is_file()}
    _ai = json.loads(_af.get("data/vulns/index.json", "{}"))
    assert_eq("with the setting on all the build publishes every line of the store, says so as data, and a second build writes nothing",
              ([r.returncode for r in _ra], re.findall(r"writes=\d+", _ra[1].stdout), (_ai.get("coverage") or {}).get("facts_on_site"), (_ai.get("coverage") or {}).get("facts_complete_from"),
               [(p["file"], p["lines"], p["rows_listed"]) for p in _ai.get("facts_parts", [])], "CVE-2099-88009" in _af.get("data/vulns/facts/older/2026-05.json", "")),
              ([0, 0], ["writes=0"], "all", None, [("facts/day/2026-12-01.json", 3, 3), ("facts/older/2026-06.json", 1, 1), ("facts/older/2026-05.json", 1, 0)], True))
    assert_eq("and the two values differ in that part, the index, the page of the rows and nothing else",
              sorted(n for n in set(_af) | set(_files) if _af.get(n) != _files.get(n)), ["data/vulns/facts/older/2026-05.json", "data/vulns/index.json", "vulnerabilities/index.html"])
    # ── the same repository, where every text field holds markup: it stays text ──
    print("== a whole build of hostile text ==")
    _h = Path(_td) / "hostile"
    shutil.copytree(_r, _h, ignore=shutil.ignore_patterns("_site", "__pycache__"))
    _EVIL = '"\'><img src=x onerror=evil()></title></textarea></script><script>evil()</script><!--]]>'
    _EVIL_URL = 'https://evil.example/a"onmouseover="evil()\'><script>evil()</script>'
    # Ids, dates and words of a fixed list: another value there is an invalid record, which is another test.
    _FIXED = set("""schema kind priority tags regions sectors entities techniques id run_id type vector auth status date role verification confidence fields
        references migrated_from at updated_at discovered_at event_date key computed_at started completed to source nexus requirements day pub seen mod rule by what
        since origin answered_by state answer reason store entry found_at read_at last_read due until family way published ids merged_into reliability credibility
        level relevance likelihood impact version src poc known carried_from run why deep_dive_category from links scenarios events entries actors target surface
        category categories last_successful_fetch cadence language""".split())

    def _poison(x, key: str = "", more: str = ""):
        if isinstance(x, dict):
            return {k: _poison(v, k, more) for k, v in x.items()}
        if isinstance(x, list):
            return [_poison(v, key, more) for v in x]
        if not isinstance(x, str) or key in _FIXED or re.fullmatch(r"[\d:.TZ-]*", x):
            return x
        return _EVIL_URL if x.startswith("http") else x + more + _EVIL

    for _p in [p for _d in ("entries", "runs", "threat-model") for p in (_h / _d).rglob("*.md")]:
        _parts = content_model.split_frontmatter(_p.read_text(encoding="utf-8"))
        if not _parts or not isinstance(_fm := content_model.parse_yaml_subset(_parts[0]), dict):
            continue
        _body = re.sub(r"(?m)^(?!#)(.+)$", lambda m: f"{m[1]} {_EVIL}", _parts[1])
        _body += (f"\n\n{_EVIL}\n\n[x{_EVIL}](javascript:evil()) [y]({_EVIL_URL}) <{_EVIL_URL}> {_EVIL_URL} `{_EVIL}`\n\n"
                  f"| a{_EVIL} | b |\n|:--|--:|\n| {_EVIL} | {_EVIL} |\n\n- {_EVIL}\n")
        _p.write_text(content_model.compose_frontmatter_doc(_poison(_fm, more="\u202e\ufffe"), _body), encoding="utf-8")
    _reg, _esc = _h / "entities" / "registry.yaml", _EVIL.replace('"', '\\"')
    _reg.write_text(_reg.read_text(encoding="utf-8").replace("An actor.", "An actor. " + _esc).replace('"TestFox"', f'"TestFox{_esc}"')
                    .replace("aliases: []", f'aliases: ["{_esc}"]', 1).replace("A gateway for rows.", "A gateway for rows. " + _esc)
                    .replace("https://vendor.example/rowgate", _EVIL_URL.replace('"', '\\"')).replace('aliases: ["Rowgate"]', f'aliases: ["Rowgate", "Example Rowgate\u202e\ufffe{_esc}"]'), encoding="utf-8")
    # A state file can also hold half a character (an escape), which cannot be written.
    for _p in (_h / "state").rglob("*.json"):
        _p.write_text(json.dumps(_poison(json.loads(_p.read_text(encoding="utf-8")), more="\ud83d\u202e")), encoding="utf-8")
    for _p in (_h / "state").rglob("*.jsonl"):
        _p.write_text("".join((json.dumps(_poison(json.loads(x), more="\ud83d\u202e")) if x.startswith('{"') else x) + "\n"
                              for x in _p.read_text(encoding="utf-8").splitlines()), encoding="utf-8")
    _src_file = _h / "sources" / "sources.json"
    _srcs = json.loads(_src_file.read_text(encoding="utf-8"))
    _srcs["sources"][:6] = [_poison(s) for s in _srcs["sources"][:6]]
    _src_file.write_text(json.dumps(_srcs), encoding="utf-8")
    # A run record whose id is a way out of its folder: no page, and the landing page stays.
    _run = next((_h / "runs").rglob("*.md")).read_text(encoding="utf-8")
    (_h / "runs" / "2026-07-01" / "2026-07-01T0500Z-intel.md").write_text(re.sub(r"(?m)^run_id:.*$", 'run_id: ".."', _run), encoding="utf-8")
    _res = subprocess.run([sys.executable, str(_h / "site" / "build.py")], capture_output=True, text=True, env=_env)
    assert_eq("hostile text does not stop the build", (_res.returncode, _res.stderr[-900:] if _res.returncode else ""), (0, ""))
    _hs = _h / "site" / "_site"

    class _Active(HTMLParser):
        """What a browser would run or load of a text, read by a parser that the site does not use."""
        def __init__(self, text: str):
            super().__init__(convert_charrefs=True)
            self.hits: list[str] = []
            self.feed(text)
            self.close()

        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            own = a.get("type") in ("application/json", "application/ld+json") or _loader and a.get("src") == f"{_loader.strip()}/script.js" or re.fullmatch(r"[./]*assets/(js|vendor)/[a-z]+\.js\?v=\w+", a.get("src") or "")
            if tag in ("img", "iframe", "object", "embed", "base", "style", "meta" if "http-equiv" in a and "Security" not in a["http-equiv"] else "img") or tag == "script" and not own:
                self.hits.append(f"<{tag} {a}>"[:120])
            self.hits += [f"{tag} {k}={v}"[:120] for k, v in attrs if k.startswith("on") or k == "style" or not re.fullmatch(r"[a-zA-Z][\w-]*", k)
                          or k in ("href", "src", "action") and re.match(r"\s*(?:javascript|data|vbscript):|//", v or "", re.I)]

        def handle_comment(self, data):
            self.hits.append(f"comment {data[:80]}")

    assert_eq("the test's parser sees a tag, a handler, a scheme and a comment", [len(_Active(x).hits) for x in (
        "<img src=x>", "<p onclick=x>", '<a href="javascript:x">', "<!--x-->", "<script>x</script>", "<p>&lt;img&gt;</p>")], [1, 1, 1, 1, 1, 0])
    _hot = {p.relative_to(_hs).as_posix(): p.read_text(encoding="utf-8") for p in _hs.rglob("*") if p.suffix in (".html", ".json", ".xml", ".csv", ".txt")}
    assert_true("the hostile text is on many kinds of pages", {n.split("/")[0] for n, t in _hot.items() if n.endswith(".html") and "evil()" in t}
                >= {"index.html", "entries", "entities", "daily", "runs", "sources", "threat-model", "vulnerabilities"})
    assert_eq("and on none of them is it more than text", [(n, h) for n, t in _hot.items() if n.endswith(".html") for h in _Active(t).hits][:5], [])

    def _markup(x) -> list[str]:
        return [x] if isinstance(x, str) else [s for v in (x.values() if isinstance(x, dict) else x if isinstance(x, list) else ()) for s in _markup(v)]
    # `feed` is the one field whose markup brief.js puts into a page as it is.
    _rows = [s for e in json.loads(_hot["data/timeline.json"])["entries"] for s in _markup(e.get("feed"))]
    assert_eq("nor in the rows that brief.js puts into the page", (bool(_rows), [h for s in _rows for h in _Active(s).hits]), (True, []))
    _items = [(n, x.text or "") for n, t in _hot.items() if n.startswith("feed") and n.endswith(".xml") for x in ET.fromstring(t).iter() if x.tag.split("}")[-1] in ("description", "encoded")]
    assert_eq("nor in an item of a feed", (len(_items) > 4, [(n, h) for n, s in _items for h in _Active(s).hits][:5]), (True, []))
    _hr = _hot.get("entries/2026-06-30/full-ranges/index.html", "")
    assert_eq("the hostile text is in the versions of the finding, in the public record of its CVE and in the description of its product, and the build stays",
              [w for w in ("Versions as data", "Public records", "A gateway for rows. ") if w not in _hr or "evil()" not in _hr.split(w, 1)[1][:3000]], [])
    assert_eq("an address in pieces is no link on the finding page or the page of the product, and no address in the file of the entries",
              ([n for n in _hot if n.endswith(".html") and re.search(r'href="https://evil\.example/a[^"]*"[^>]*>(?:Source|evil\.example)<', _hot[n])],
               [k for k, p in json.loads(_hot["data/entries.json"])["products"].items() if "summary_source" in p]), ([], []))
    assert_eq("the file of the entries holds the hostile text as data and passes its schema",
              (schema_defects(_sch["entries"], json.loads(_hot["data/entries.json"])), "evil()" in _hot["data/entries.json"], "<img" in json.loads(_hot["data/entries.json"])["products"]["product:rowgate"]["summary"]), ([], True, True))
    assert_eq("no page, feed or data file turns the direction of its text", [n for n, t in _hot.items() if re.search("\u202e|\\\\u202e|\ufffe|\\\\ud83d", t)], [])
    assert_eq("a run id that leaves its folder gets a message and no page", ("unsafe run_id '..'" in _res.stderr, "data-window-select" in _hot["index.html"]), (True, True))
    if _node:
        _bc = subprocess.run([_node, str(ROOT / "site" / "browser_check.js"), str(_hs), "--hostile"], capture_output=True, text=True)
        if _bc.returncode == 77:
            print("  skip browser check of the hostile text: " + _bc.stdout.strip())
        else:
            assert_eq("no script of the site turns it into markup", (_bc.returncode, (_bc.stdout + _bc.stderr)[-1500:] if _bc.returncode else ""), (0, ""))
    # The next build of the repository stops at a changed script file. The output of the first stays.
    if build.UMAMI_SCRIPT_FILE:
        _vf = _r / "site" / "assets" / "vendor" / build.UMAMI_SCRIPT_FILE
        _good = _vf.read_bytes()
        _vf.write_bytes(_good + b"//")
        _bad = subprocess.run([sys.executable, str(_r / "site" / "build.py")], capture_output=True, text=True, env=_env)
        _vf.write_bytes(_good)
        assert_eq("a script that does not match its pinned hash stops the build",
                  (_bad.returncode != 0, f"{build.UMAMI_SCRIPT_FILE}: sha384 mismatch" in _bad.stderr), (True, True))
    _src = (_r / "entries" / "2026-05-20" / "tm-old.md").read_text(encoding="utf-8")
    assert_eq("the raw twin is the source file", _files.get("entries/2026-05-20/tm-old/index.md"), _src)
    for _id in ("PIR-001", "RFI-2026-002"):
        assert_in(f"the entry page links {_id}, which it answers", f"threat-model/#{_id}",
                  _files.get("entries/2026-05-20/tm-old/index.html", ""))
    assert_eq("only the entry of the standing answer shows the request it answers",
              ["RFI-2026-004" in _files.get(f"entries/{_e['id']}/index.html", "") for _e in _TM_ENTRIES[:2]], [False, True])
    assert_eq("without a GitHub repository no page allows a call to its API",
              [n for n, t in _files.items() if re.search(r"connect-src[^;\"]*github", t)], [])
    _self_link = re.compile(rf"github\.com/(?:{re.escape(branding_config.DEFAULTS['site']['github_repo'])}(?![\w-])|stray/value|[^\s\"'<>]*/(?:issues/new|security/advisories/new))", re.I)
    assert_eq("and no file of the site, the documents included, names the platform's own or asks for an issue there",
              sorted(n for n, t in _files.items() if _self_link.search(t)), [])
    assert_in("a command of a document says what to fill in instead", "git clone &lt;address of the upstream repository&gt;", _files.get("about/docs/private-deployment/index.html", ""))
    assert_true("with a repository the document keeps the address, so the check above can fail", _self_link.search(
        build.doc_html((ROOT / "docs" / "private-deployment.md").read_text(encoding="utf-8"), prefix="", src_dir="docs", site_url="https://x.example/")))
    assert_eq("and no page links it", [n for n, t in _files.items() if n.endswith((".html", ".txt", ".json"))
                                       and not n.startswith("about/") and re.search(r"github\.com/[\"/]", t)], [])
    assert_eq("and no page asks for feedback there", [n for n, t in _files.items() if n.endswith(".html") and 'class="foot"' in t
                                                      and ("/issues/new" in t or "Give feedback" in t)], [])
    _llms, _base = _files.get("llms.txt", ""), json.loads(_files.get("data/site.json", "{}")).get("site_url") or build.DEFAULT_SITE_URL.rstrip("/") + "/"
    # An address with a placeholder (`<uuid>`, YYYY-MM-DD) is a pattern, no address.
    _urls = {u.split("#")[0].rstrip(".,:;") for u in re.findall(re.escape(_base) + r"[^\s)\"`]*", _llms) if not re.search(r"<|YYYY", u)}
    assert_eq("every address in llms.txt that points into the site is a file the build wrote",
              sorted(u for u in _urls if (lambda f: f + "index.html" if not f or f.endswith("/") else f)(u[len(_base):]) not in _files
                     and not any(n.startswith("misp/") for n in _files if u == _base + "misp/")), [])
    assert_eq("llms.txt links the machine-readable sources", [x for x in (
        "feeds/", "feeds/#stix", "misp/manifest.json", "data/cves.csv", *(f"data/{n}.json" for n in ("actions", "alerts", "changes", "hunts", "threat-model")))
        if f"]({_base}{x})" not in _llms], [])
    assert_eq("robots.txt allows everything", _files.get("robots.txt", "").splitlines(),
              ["User-agent: *", "Allow: /", f"Sitemap: {_base}sitemap.xml"])
    assert_not_in("the header badge is gone", "github-link", _files.get("index.html", "github-link"))
    assert_eq("site.json names no repository", json.loads(_files.get("data/site.json", '{"github": 1}'))["github"], {})
    _adr = [p.stem for p in (_r / "docs" / "adr").glob("*.md") if p.stem not in ("README", "0000-template")]
    assert_eq("every decision record has a page", [s for s in _adr if f"about/docs/adr/{s}/index.html" not in _files], [])
    assert_true("the records' README is their index page, and the goals have a page",
                {"about/docs/adr/index.html", "about/docs/goals/index.html"} <= set(_files))
    # docs/README.md is the index of the repository: /about/ lists the documents itself
    assert_eq("the index of docs/ gets no page and takes no other page's place",
              ((_r / "docs" / "README.md").is_file(), [n for n in _files if n in ("about/docs/README/index.html", "about/docs/index.html")]), (True, []))
    _dead = []
    for _n, _t in _files.items():
        if _n.startswith("about/docs/") and _n.endswith("index.html"):
            for _h in re.findall(r'<a href="(\.\.?/[^"#?]*|/[^"#?]*)', _t):
                _to = _h.lstrip("/") if _h.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(_n), _h))
                _to = "" if _to == "." else _to.strip("/")
                if _to not in _files and (f"{_to}/index.html" if _to else "index.html") not in _files:
                    _dead.append((_n, _h))
    assert_eq("every link of the documentation pages resolves", _dead[:5], [])
    _lost = [(n, h) for n, t in _files.items() if n.startswith(("about/", "runs/", "ops/", "feeds/")) and n.endswith("index.html")
             for h in re.findall(r'href="#([^"]+)"', t) if f'id="{urllib.parse.unquote(h)}"' not in t]
    assert_eq("and every link into its own page finds its place (D-237)", _lost[:5], [])
    assert_eq("an address of these pages that is gone is not built, not even as a redirect (D31)", [n for n in (
        "stix", "about/docs", "about/docs/measurements", "about/prompts", "about/docs/adr/0000-template", "about/docs/cost-and-quality-v4.26")
        if f"{n}/index.html" in _files], [])
    assert_eq("and no page links one", [(n, h) for n, t in _files.items() if n.endswith((".html", ".txt", ".xml")) for h in re.findall(
        r'(?:href="|\()((?:https?://[^/"]+/|(?:\.\./)*|/)(?:stix|about/docs|about/docs/measurements|about/prompts|about/docs/adr/0000-template)/)[#"?)]', t)][:5], [])

_doc_md = "# T\n\nBefore.\n\n| Zebragate | high |\n\nAfter.\n"
assert_in("an /about/ page shows an attack surface composed into a prompt", "Zebragate",
          build.render_static_doc(md_text=_doc_md, title="T", description="d", prefix="../../../", src_dir="prompts",
                                  canonical="https://x.example/about/prompts/cti-run/", site_url="https://x.example/",
                                  cachebust="t"))

print("== documents, feeds, one run, the head for search engines ==")
_kw = dict(site_url="https://x.example/", cachebust="t")


def _doc(md, **kw):
    page = build.render_static_doc(md_text=md, **{**dict(title="Title", description="d", prefix="../../../", src_dir="docs",
                                                         canonical="https://x.example/about/docs/x/"), **_kw, **kw})
    return page[page.index("<main"):page.index("</main>")]


_dm = _doc("<!-- ORG-PROFILE:BEGIN x -->\n# One\n\nText with [a page](https://x.example/feeds/) and [out](https://o.example/a) and `code <b>`.\n\n"
           "```\n<!-- kept in code -->\n```\n\n# Two\n\n| Day | N |\n|---|---|\n| 2026-12-04 | 1 |\n\nDecided in session_01AbCdEfGhIjKlMnOpQrStUv.\n")
assert_eq("a comment of the file is not printed, one inside code is (D-234)", ("ORG-PROFILE" in _dm, "kept in code" in _dm), (False, True))
assert_eq("a document has one main title (D-243)", (_dm.count("<h1"), ">Two</h2>" in _dm), (1, True))
assert_eq("a link to this site stays in the tab, one that leaves has its target once (D-118, D-275)",
          ('<a href="../../../feeds/">' in _dm, re.findall(r'<a href="https://o\.example/a"[^>]*>', _dm)),
          (True, ['<a href="https://o.example/a" target="_blank" rel="noopener noreferrer">']))
assert_eq("the id of a session is not shown (D-238)", ("session_" in _dm, "an agent session" in _dm), (False, True))
assert_eq("a table of a document is a table of the site, and a day in it stays in one piece (D-239, D-240)",
          ('class="stack"' in _dm, re.search(r'class="nb">2026-12-04<', _dm) is not None, "style=" in _dm), (True, True, False))
_log = "# Changelog\n\nIntro.\n\n" + "".join(f"## 9.{n} — 2026-01-{n:02d} (what changed {n})\n\n- Point {n}.\n\n" for n in range(28, 0, -1))
_lp_ = build.render_changelog_page(_log, prefix="../../../", canonical="https://x.example/about/prompts/changelog/", **_kw)
assert_eq("the changelog page has the newest versions, their number and a link to the rest (D-235, D-242)",
          ("Point 28." in _lp_, f"Point {28 - build.CHANGELOG_SHOWN + 1}." in _lp_, f"Point {28 - build.CHANGELOG_SHOWN}." in _lp_, "28" in _lp_[_lp_.index("<main"):], "prompts/CHANGELOG.md" in _lp_),
          (True, True, False, True, True))

_ab = build.render_about_page(docs=[build.ROOT / "docs/goals.md"], prompts=[], measurements=[], n_records=1, n_versions=3, n_sources=5,
                              prefix="../", canonical="https://x.example/about/", **_kw)
_ab = _ab[_ab.index("<main"):_ab.index("</main>")]
assert_true("the page About says first what the site is, then how it works, then lists documents (D-093)",
            0 < _ab.index(build._escape(build.HOME_LEDE)) < _ab.index("How a finding is made") < _ab.index("How far to trust it") < _ab.index('id="docs"'))
assert_eq("and is short, without the file of the repository (D-231, D-232, D-276)",
          (len(re.sub(r"<[^>]+>", " ", _ab).split()) < 900, "README</h" in _ab, _ab.count("<h1")), (True, False, 1))
assert_true("it says that an AI writes, who checks, and that this is a demo",
            all(w in _ab for w in ("AI agent", "No human reads a finding", "compares every claim")) and (not build.BRANDING["site"]["demo_note"] or "demo" in _ab))

_real = (build.ROOT / "prompts/CHANGELOG.md").read_text(encoding="utf-8")
_rl_ = build.render_changelog_page(_real, prefix="../../../", canonical="https://x.example/about/prompts/changelog/", **_kw)
_rn = len(re.findall(r"(?m)^## ", _real))
assert_eq("the versions of the real changelog are found, every one of them (D-235, L-043)",
          (_rl_.count("What changed and why"), f"newest {min(_rn, build.CHANGELOG_SHOWN)} of {_rn} versions" in re.sub(r"<[^>]+>", "", _rl_)), (min(_rn, build.CHANGELOG_SHOWN), True))

_rows = [("bundle.json", "Everything", "Every finding.", 5292), ("recent.json", "New", "The last days.", 12)]
_fp = build.render_feeds_page(prefix="../", canonical="https://x.example/feeds/", stix_rows=_rows, **_kw)
_fp = _fp[_fp.index("<main"):]
assert_eq("each feed and bundle stands on the page once (D-226)",
          [f for f in ("feed.xml", "feed-items.xml", "feed-signal.xml", "stix/bundle.json", *(x[0] for x in build.SECTOR_FEED_SLICES))
           if len(re.findall(rf'<td[^>]*><a href="\.\./{re.escape(f)}"', _fp)) != 1], [])
assert_eq("in words a reader knows (D-227, D-228, D-229)", [w for w in (" · ", "PLUS", "changelog record", "latency", "TL;DR", "act-now", "dangling", "IOC", "corpus") if w in _fp], [])
assert_in("a count has its separator (D-230)", "5,292", _fp)
assert_eq("every part has its place", [i for i in ("rss", "stix", "misp", "data") if f'id="{i}"' not in _fp or f'href="#{i}"' not in _fp], [])

_run_x = mk_run("2026-07-05T0400Z-intel", date="2026-07-05", body=(
    "## Verification & coverage notes\n\n- borderline-drop: Example Gateway, no exploitation. Reopen on a public exploit.\n- **borderline-drop:** Second thing <script>x</script>\n"
    "  and its second line.\n- Contradictions: none.\n"),
    fetch_failures=[{"id": "unregistered", "url_tried": "https://a.example/x", "status_code": None, "error_class": None},
                    {"id": "src-b", "url_tried": "https://b.example/", "status_code": 403, "error_class": "transport-403", "mitigation_applied": "None"}],
    verification={"iterations": [{"n": 1, "verdict": "NEEDS_FIXES", "truth_count": 2, "findings_editorial": 1, "findings": [
        {"code": "F3", "entry": "entries/2026-07-01/old-name.md", "summary": "Wrong <b>number</b>"}]}, {"n": 2, "verdict": "CLEAN"}]})
build._FOLDED_INTO["2026-07-01/old-name"] = "2026-07-03/coolify-rce"
_rx = render_run_detail_page(_run_x, run_entries=[], day_pages=set(), prefix="../../", canonical="https://x.example/runs/2026-07-05T0400Z-intel/", **_kw)
build._FOLDED_INTO.clear()
_rm = _rx[_rx.index("<main"):_rx.index("</main>")]
assert_eq("what a run left out is a list with its number, the rest of its notes stands behind one line (D-223)", (
    build.run_left_out(_run_x["body"])[0], "Contradictions" in _rm[_rm.index("Notes of the run, in its own words"):], "borderline-drop" in _rm),
    (["Example Gateway, no exploitation. Reopen on a public exploit.", "Second thing <script>x</script> and its second line."], True, False))
assert_eq("a run page escapes the text of the record", ("<script>x" in _rm, "<b>number" in _rm), (False, False))
assert_not_in("a value that is missing is no word (D-224)", "None", _rm)
assert_eq("a page that could not be read says why", ("Refused (403)" in _rm, "Could not be read" in _rm), (True, True))
assert_match("counts under an older name are read", r"Points to fix</td>.{0,80}>2</td>.{0,80}>1</td>", _rm)
assert_eq("a finding that was folded is linked where it stands today (D-083)", ("old-name" in _rm, "entries/2026-07-03/coolify-rce/" in _rm), (False, True))
assert_eq("a long address of a record breaks behind its separators only, and stays escaped",
          [build._soft(x) for x in ('short <a>', '"' * 20, "https://a.example/" + "b" * 20 + "/<c>")],
          ["short &lt;a&gt;", "&quot;" * 20, "https://<wbr>a.<wbr>example/<wbr>" + "b" * 20 + "/<wbr>&lt;c&gt;"])
assert_eq("the names of the agents are jobs (D-258)", [build.agent_words(x) for x in ("S1", "S4", "truth-TE", "verify.iter4", "main", "A1-verify", "G2", "zz")],
          ["Threats and flaws", "Incidents", "Fact check of the audit", "Check", "Main agent", "Fact check of the audit", "Second search", "Helper"])
assert_eq("reasons in the words of a reader", [build._failure_words(*x) for x in (("captcha", 202), ("js-shell", 200), ("transport-404", 404), ("transport-5xx", 503), (None, ""))],
          ["Closed to machines", "Answered without usable text", "Not found", "Error of the server", "Could not be read"])

_hw = build.head_words
assert_eq("two pages never share a title because a topic has the name of a page (D-076)",
          _hw(f"Vulnerabilities · {build.SITE_NAME}", "d", "tags/vulnerabilities/")[0].split(" · ")[0], "Vulnerabilities: all findings")
assert_eq("the description of a product says what stands there (D-075)", (
    _hw(f"X Y · {build.SITE_NAME}", "A server for files.", "entities/product:x/")[1] == "A server for files.", "Findings about X Y: " in _hw(f"X Y · {build.SITE_NAME}", "X Y", "entities/product:x/")[1]), (True, True))
assert_true("no description is longer than a search result shows", len(_hw("x", "A long sentence about it, " * 20, "feeds/")[1]) <= 156)
assert_eq("one run, one source, one record, one measurement and one instruction are not for a search result (D-078)",
          [u for u in ("runs/2026-07-03T0412Z-intel/", "sources/x/", "about/docs/adr/0001-x/", "about/docs/measurements/x/", "about/prompts/cti-run/") if build.for_search(u)]
          + [u for u in ("", "ops/", "sources/", "about/", "about/docs/pipeline/", "about/docs/adr/", "feeds/", "entries/2026-07-03/x/") if not build.for_search(u)], [])
assert_in("and the page says it", 'content="noindex, follow"', _rx)
_marks = build.BRANDING["search"]
assert_eq("without a value there is no ownership mark", build._search_console_tags(), "")
build.BRANDING["search"] = {"google": "abc_-9", "bing": "F00"}
assert_eq("a value gives its mark, on the home page only", (
    build._search_console_tags(), "site-verification" in build.render_feeds_page(prefix="../", canonical="https://x.example/feeds/", **_kw)),
    ('\n<meta name="google-site-verification" content="abc_-9" />\n<meta name="msvalidate.01" content="F00" />', False))
build.BRANDING["search"] = _marks
assert_eq("an agent's name for a document is the one of its page", [k for k in build.DOC_PAGES if not (build.ROOT / f"{k}.md").is_file()], [])

print("== llms.txt ==")
with tempfile.TemporaryDirectory() as _td:
    _lp = Path(_td) / "llms.txt"
    build.write_llms_txt(_lp, site_url="https://x.example/", counts={"entries": 1},
                         latest_day="2026-07-02", generated="g")
    _lt = _lp.read_text(encoding="utf-8")
_mach = _lt[_lt.index("## Machine endpoints"):]
_order = [_mach.index(k) for k in ("data/actions.json", "data/cves.json", "data/alerts.json",
                                    "data/briefbook.json", "data/search.json", "data/graph.json",
                                    "data/attack.json", "stix/bundle.json", "attack-layer.json")]
assert_eq("llms.txt lists actions.json first, then the other endpoints in order", _order, sorted(_order))
assert_in("llms.txt summarises the actions.json fields", "last_changed_at, change (new|update|correction|improvement)", _mach)
assert_in("llms.txt names the briefbook permalinks", "markdown_permalink", _mach)
assert_in("llms.txt lists the threat model endpoint", "[threat-model.json](https://x.example/data/threat-model.json)", _mach)
assert_in("llms.txt lists the threat model page", "[Threat model](https://x.example/threat-model/)", _lt)
assert_in("llms.txt names the briefbook guidance fields",
          "`guidance` {exposure, detection, triage, takeaway, latest_update_takeaway:{at,md}}", _mach)
assert_not_in("llms.txt carries no em dash", "\u2014", _lt)

# Agents that want everything are sent to the repository. Search engines keep full access.
_BULK = "For bulk access, clone https://github.com/acme/brief instead of crawling this site."
_DIRECTIVES = ["User-agent: *", "Allow: /", "Sitemap: https://x.example/sitemap.xml"]
for _repo in ("acme/brief", ""):
    os.environ["CTIPILOT_GITHUB_REPO"] = _repo or "none"
    with tempfile.TemporaryDirectory() as _td:
        _lp, _rob = Path(_td) / "llms.txt", Path(_td) / "robots.txt"
        build.write_llms_txt(_lp, site_url="https://x.example/", counts={}, latest_day=None, generated="now")
        build.write_robots(_rob, sitemap_url="https://x.example/sitemap.xml")
        _lt, _rl = _lp.read_text(encoding="utf-8"), _rob.read_text(encoding="utf-8").splitlines()
    _label = "with a repository" if _repo else "without one"
    assert_eq(f"llms.txt {_label}: the sentence stands above the first section or nowhere",
              (_BULK in _lt.split("\n## ")[0].splitlines(), "bulk access" in _lt), (bool(_repo), bool(_repo)))
    assert_eq(f"robots.txt {_label}: one comment line at most, the same directives, nothing disallowed", _rl,
              ([f"# {_BULK}"] if _repo else []) + _DIRECTIVES)
os.environ.pop("CTIPILOT_GITHUB_REPO")

print("== source_health load warning ==")
import contextlib  # noqa: E402
import posixpath  # noqa: E402
import io  # noqa: E402
with tempfile.TemporaryDirectory() as _td:
    _bad = Path(_td) / "source_health.json"
    _bad.write_text("{not json", encoding="utf-8")
    _err = io.StringIO()
    with contextlib.redirect_stderr(_err):
        _sh_loaded = build.load_source_health(_bad)
    assert_eq("unparseable source_health.json loads as None", _sh_loaded, None)
    assert_in("unparseable source_health.json is announced", "warning: source_health.json not loaded", _err.getvalue())
    _good = Path(_td) / "ok.json"
    _good.write_text('{"latest": {}}', encoding="utf-8")
    assert_eq("valid source_health.json loads", build.load_source_health(_good), {"latest": {}})
    assert_eq("absent source_health.json is silent None", build.load_source_health(Path(_td) / "none.json"), None)

print("== briefbook and the 7-day alerts carry corrected entries ==")
E_CORR_OLD = mk_entry(
    "old-critical-corrected", day="2026-05-01", ts="2026-05-01T09:00:00Z", priority="critical",
    updates=[{"at": "2026-07-02T09:00:00Z", "run_id": RUN2_ID, "type": "correction",
              "summary": "Affected range corrected.", "fields": ["cves", "body"]}],
    body="Body.\n\n## Correction — 2026-07-02T09:00:00Z\n\nAffected range corrected.")
_bbc = build_briefbook([E_CORR_OLD, E_HIGH], [], ref_ts=REF_TS, prefix="../")
assert_true("briefbook includes an old entry corrected inside the window",
            E_CORR_OLD["id"] in [x["id"] for x in _bbc["entries"]])

# ---------------------------------------------------------------------
# The legacy flag: v2-migrated entries no audit has re-verified
# ---------------------------------------------------------------------
import tempfile as _tf  # noqa: E402
_lg_dir = Path(_tf.mkdtemp())
(_lg_dir / "legacy_review.json").write_text(json.dumps({"entries": {
    "2026-06-01/a": {"status": "pending"}, "2026-06-01/b": {"status": "reviewed"},
    "2026-06-01/c": {"status": "folded"}}}), encoding="utf-8")
(_lg_dir / "reviewed.json").write_text(json.dumps({"entries": {
    "2026-06-01/a": {"status": "pending"}, "2026-06-01/b": {"status": "reviewed", "run_id": "2026-10-11T1307Z-audit"},
    "2026-06-01/c": {"status": "reviewed", "run_id": "2026-10-20T0835Z-audit"}, "2026-06-01/d": {"status": "reviewed"},
    "2026-06-01/e": {"status": "unaudited", "run_id": "2026-10-11T1307Z-audit"}}}), encoding="utf-8")
assert_eq("a re-verified entry is dated with the end of its audit, or with the run id where the record is gone",
          _b.load_legacy_reviewed(_lg_dir / "reviewed.json", [{"run_id": "2026-10-11T1307Z-audit", "completed": "2026-10-19T19:19:00Z"}]),
          {"2026-06-01/b": "2026-10-19T19:19:00Z", "2026-06-01/c": "2026-10-20T08:35:00Z"})
assert_eq("no state file, no date", _b.load_legacy_reviewed(_lg_dir / "none.json", []), {})
assert_eq("legacy pending ids", _b.load_legacy_pending(_lg_dir / "legacy_review.json"), {"2026-06-01/a"})
assert_eq("legacy file absent flags nothing", _b.load_legacy_pending(_lg_dir / "missing.json"), set())
_LG = {"id": "2026-06-01/a", "kind": "threat", "priority": "notable", "legacy_unverified": True,
       "sources": [{"url": "https://a.example/1"}, {"url": "https://b.example/2"}]}
assert_eq("legacy entry label beats its source count", _b._verif_meta(_LG), ("p-warn", "not re-verified"))
assert_eq("contradicted still wins", _b._verif_meta(dict(_LG, verification="contradicted"))[1], "contradicted")
assert_eq("a re-verified entry keeps multi-source",
          _b._verif_meta({k: v for k, v in _LG.items() if k != "legacy_unverified"})[1], "multi-source")
_lg_page = lambda **kw: _entry_html(mk_entry("lg", **kw))  # noqa: E731
assert_eq("only an entry that nobody checked again has the caveat, above what happened",
          ["<h2>Not re-verified</h2>" in _lg_page(legacy_unverified=True).split("<h2>What happened")[0], "Not re-verified</h2>" in _lg_page()], [True, False])
assert_true("STIX schema declares legacy_unverified",
            "legacy_unverified" in stix_model.extension_schema("extension-definition--x")["properties"])

# ---------------------------------------------------------------------
# MISP feed export (site/misp_model.py, /misp/)
# ---------------------------------------------------------------------
print("== misp feed ==")
import hashlib as _hl  # noqa: E402
import misp_model  # noqa: E402
_ME = {
    "id": "2026-12-01/acme-vpn-rce", "date": "2026-12-01", "slug": "acme-vpn-rce",
    "title": "Acme VPN: pre-auth RCE exploited", "headline": "Acme VPN RCE exploited",
    "summary": "Attackers exploit the flaw.", "kind": "vulnerability", "priority": "critical",
    "discovered_at": "2026-12-01T04:00:00Z",
    "updates": [{"at": "2026-12-02T05:00:00Z", "type": "update"},
                {"at": "2026-12-03T06:00:00Z", "type": "correction", "internal": True}],
    "classification": {"reliability": "A", "credibility": 2},
    "cves": [{"id": "CVE-2026-1111"}, {"id": "CVE-2026-1111"}, {"id": "CVE-2026-2222"}],
    "sources": [{"url": "https://acme.example/psirt/1", "publisher": "Acme", "role": "primary"},
                {"title": "no url"}],
}
_ORG = {"name": "CTIPilot", "uuid": "00000000-0000-5000-8000-000000000001"}
_EVU = "11111111-1111-5111-8111-111111111111"
_kw = dict(event_uuid=_EVU, org=_ORG, permalink="https://ctipilot.ch/entries/2026-12-01/acme-vpn-rce/",
           cve_ids=["CVE-2026-1111", "CVE-2026-2222"], technique_ids=["T1190", "T9999"],
           technique_names={"T1190": "Exploit Public-Facing Application"},
           entity_tags=['ctipilot:actor="Example Group"'],
           guidance={"exposure": "Acme VPN 9.x on the internet.", "detection": "New child processes of the VPN daemon.",
                     "triage": None, "takeaway": "Patch before the weekend."})
_doc = misp_model.entry_event(_ME, **_kw)
_ev = _doc["Event"]
_tags = [t["name"] for t in _ev["Tag"]]
assert_eq("misp event uuid is the given (STIX report) uuid", _ev["uuid"], _EVU)
assert_eq("misp critical maps to threat level 1", _ev["threat_level_id"], "1")
assert_eq("misp notable maps to 2, routine to 3, unknown to 4",
          [misp_model.entry_event(dict(_ME, priority=p), **_kw)["Event"]["threat_level_id"]
           for p in ("notable", "routine", "")], ["2", "3", "4"])
assert_eq("misp timestamp follows the latest record of any type (an internal correction too)",
          _ev["timestamp"], str(misp_model.epoch("2026-12-03T06:00:00Z")))
assert_eq("misp date is the discovery day", _ev["date"], "2026-12-01")
assert_eq("misp event shares with all communities (public content) and is not protected",
          (_ev["distribution"], _ev["protected"], _ev["extends_uuid"]), ("3", False, ""))
assert_true("misp tags are global, with the reference generator's keys",
            all(t["local"] is False and t["relationship_type"] == "" for t in _ev["Tag"]))
assert_true("misp OSINT and Admiralty taxonomy tags",
            {"type:OSINT", 'admiralty-scale:source-reliability="a"',
             'admiralty-scale:information-credibility="2"'} <= set(_tags))
assert_true("misp ATT&CK galaxy tag in the galaxy's value format",
            'misp-galaxy:mitre-attack-pattern="Exploit Public-Facing Application - T1190"' in _tags)
assert_true("misp no galaxy tag for an id without a name", not any("T9999" in t for t in _tags))
assert_true("misp entity and priority tags", {'ctipilot:actor="Example Group"', 'ctipilot:priority="critical"'} <= set(_tags))
_attrs = _ev["Attribute"]
assert_true("misp every attribute is to_ids false (no IOCs)", all(a["to_ids"] is False for a in _attrs))
assert_true("misp attributes correlate and inherit the event's distribution",
            all(a["disable_correlation"] is False and a["distribution"] == "5" for a in _attrs))
assert_eq("misp one vulnerability attribute per CVE",
          sorted(a["value"] for a in _attrs if a["type"] == "vulnerability"), ["CVE-2026-1111", "CVE-2026-2222"])
assert_eq("misp guidance lines as text attributes, an absent Triage line left out",
          [a["comment"] for a in _attrs if a["type"] == "text"], ["Summary", "Exposure", "Detection", "Defender takeaway"])
assert_eq("misp links: permalink, then each cited source with a URL",
          [(a["comment"], a["value"]) for a in _attrs if a["type"] == "link"],
          [("Entry permalink", "https://ctipilot.ch/entries/2026-12-01/acme-vpn-rce/"),
           ("Acme (primary source)", "https://acme.example/psirt/1")])
_dup = misp_model.entry_event(dict(_ME, sources=_ME["sources"] + [
    {"url": "https://acme.example/psirt/1", "publisher": "Acme", "role": "update"},
    {"url": "https://acme.example/psirt/1", "publisher": "Acme", "role": "primary"}]), **_kw)["Event"]["Attribute"]
assert_eq("misp a source cited again merges into one link attribute, its comments joined once each",
          [(a["comment"], a["uuid"]) for a in _dup if a["value"] == "https://acme.example/psirt/1"],
          [(c, a["uuid"]) for a in _attrs if a["value"] == "https://acme.example/psirt/1"
           for c in ["Acme (primary source) | Acme (update source)"]])
assert_eq("misp attribute uuids are deterministic", misp_model.entry_event(_ME, **_kw), _doc)
assert_eq("misp attribute uuids are unique", len({a["uuid"] for a in _attrs}), len(_attrs))
assert_true("misp legacy entries carry the not re-verified tag",
            'ctipilot:verification="legacy-not-re-verified"' in
            [t["name"] for t in misp_model.entry_event(dict(_ME, legacy_unverified=True), **_kw)["Event"]["Tag"]])
_files = misp_model.feed_files(
    [_ME, dict(_ME, id="2026-12-01/other", title="Other")],
    event_uuid_of=lambda e: _EVU if e["id"] == _ME["id"] else "22222222-2222-5222-8222-222222222222",
    org=_ORG, permalink_of=lambda e: "https://ctipilot.ch/" + e["id"] + "/",
    cve_ids_of=lambda e: ["CVE-2026-1111"], technique_ids_of=lambda e: ["T1190"],
    technique_names={"T1190": "Exploit Public-Facing Application"},
    entity_tags_of=lambda e: [], guidance_of=lambda e: {})
_man = json.loads(_files["manifest.json"])
assert_eq("misp manifest lists every event file",
          sorted(_man), sorted(k[:-5] for k in _files if k.endswith(".json") and k != "manifest.json"))
assert_true("misp manifest header carries integer levels and timestamp",
            all(isinstance(_man[u][k], int) for u in _man for k in ("analysis", "threat_level_id", "timestamp")))
_hrows = _files["hashes.csv"].splitlines()
assert_true("misp hashes.csv rows are md5,event-uuid",
            all(re.fullmatch(r"[0-9a-f]{32},[0-9a-f-]{36}", r) for r in _hrows) and _hrows)
assert_true("misp hashes.csv carries the CVE value",
            f"{_hl.md5(b'CVE-2026-1111').hexdigest()},{_EVU}" in _hrows)
_misp_dir = Path(tempfile.mkdtemp())
_old_out = _b.OUT
try:
    _b.OUT = _misp_dir
    (_misp_dir / "misp").mkdir()
    (_misp_dir / "misp" / "stale-event.json").write_text("{}", encoding="utf-8")
    _cnt = _b.write_misp_feed([dict(_ME, entities=[])], {}, site_url="https://ctipilot.ch/")
finally:
    _b.OUT = _old_out
_written = sorted(p.name for p in (_misp_dir / "misp").iterdir())
assert_eq("misp writer: one event, the manifest and hashes.csv, a stale event removed",
          (len(_written), "stale-event.json" in _written, "manifest.json" in _written, "hashes.csv" in _written),
          (3, False, True, True))
assert_eq("misp writer counts events", _cnt, {"misp_events": 1})
_evfile = next(p for p in (_misp_dir / "misp").iterdir() if p.name not in ("manifest.json", "hashes.csv"))
assert_eq("misp event uuid is the uuid of the entry's STIX report id",
          _evfile.stem,
          stix_model.sid(stix_model.make_namespace(_b.DEFAULT_SITE_URL, _b.STIX_SETTINGS["id_namespace"]),
                         "report", f"entry:{_ME['id']}").split("--", 1)[1])

# ---------------------------------------------------------------------
# data/cves.csv (SIEM lookup table)
# ---------------------------------------------------------------------
print("== site size ==")
with tempfile.TemporaryDirectory() as _sd:
    (Path(_sd) / "a").mkdir()
    (Path(_sd) / "a" / "x.html").write_bytes(b"x" * 1000)
    (Path(_sd) / "y.json").write_bytes(b"y" * 24)
    assert_eq("site_size counts every file", _b.site_size(Path(_sd)), (1024, 2))
_mib = 1024 * 1024
assert_eq("no warning at the threshold", _b.size_warnings(_b.SITE_SIZE_WARN_MIB * _mib), [])
assert_match("a warning above it, with the size and the limit", r"701\.0 MiB.*700 MiB.*1 GB",
             " ".join(_b.size_warnings((_b.SITE_SIZE_WARN_MIB + 1) * _mib)))

print("== cves.csv ==")
import csv as _csv  # noqa: E402
_cp = {"cves": {
    "CVE-2026-2": {"cvss": "9.8", "exploited": True, "kev": True, "max_priority": "critical",
                   "status_union": ["exploited", "cisa-kev"], "products": ["product:acme-vpn"],
                   "affected": "Acme VPN 9.0 to 9.4,\nall editions", "fixed": "9.5", "entry_ids":
                   ["2026-12-02/b", "2026-12-01/a"], "last_changed_at": "2026-12-02T04:00:00Z"},
    "CVE-2026-1": {"cvss": None, "exploited": False, "kev": False, "max_priority": "routine",
                   "status_union": [], "products": [], "affected": None, "fixed": "",
                   "entry_ids": [], "last_changed_at": None},
}}
_rows = list(_csv.reader(_b.cves_csv(_cp, site_url="https://ctipilot.ch/").splitlines()))
assert_eq("cves.csv header", tuple(_rows[0]), _b.CVES_CSV_COLUMNS)
assert_eq("cves.csv one row per CVE, sorted", [r[0] for r in _rows[1:]], ["CVE-2026-1", "CVE-2026-2"])
_r2 = dict(zip(_rows[0], _rows[2]))
assert_eq("cves.csv booleans and joined lists",
          (_r2["exploited"], _r2["kev"], _r2["status"], _r2["products"]),
          ("true", "true", "exploited|cisa-kev", "product:acme-vpn"))
assert_eq("cves.csv free text keeps its comma and loses its line break",
          _r2["affected"], "Acme VPN 9.0 to 9.4, all editions")
assert_eq("cves.csv latest entry permalink and count",
          (_r2["latest_entry_url"], _r2["entry_count"]), ("https://ctipilot.ch/entries/2026-12-02/b/", "2"))
_r1 = dict(zip(_rows[0], _rows[1]))
assert_eq("cves.csv empty fields stay empty", (_r1["cvss"], _r1["affected"], _r1["latest_entry_url"]), ("", "", ""))

print("== the second sweep of the site ==")
_KW = dict(site_url="https://x.example/", cachebust="t", prefix="../../", canonical="https://x.example/p/")
_main_of = lambda p: p[p.index("<main"):p.index("</main>")]  # noqa: E731
_words_of = lambda p: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html_mod.unescape(p)))  # noqa: E731
_name_page = lambda ent, ents, reg={}: _main_of(build.render_entity_page(  # noqa: E731
    dict({"appearances": [], "subject_entry_ids": [e["id"] for e in ents]}, **ent), matching_entries=ents, registry=reg, **_KW))
_kev_link = {"external_refs": [{"label": "CISA KEV", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?search=CVE-2026-81"}]}
_kev_was, build._KEV = build._KEV, {**build._KEV, "listed": {"CVE-2026-82": "2026-07-01"}}
_kv = {c: _words_of(_name_page({"key": c, "type": "cve", "title": c, **_kev_link}, [mk_entry("k", cves=[{"id": c, "status": s}])]))
       for c, s in (("CVE-2026-81", []), ("CVE-2026-82", []), ("CVE-2026-83", ["cisa-kev"]))}
build._KEV = _kev_was
assert_eq("a link to a search of the KEV catalogue is no listing (S-002)", [re.search(r"KEV catalogue (.*?)Search the KEV catalogue", v).group(1).strip() for v in _kv.values()],
          ["", "Listed since 1 Jul 2026 .", "Listed."])
_t_old = mk_entry("t-old", ts="2026-07-01T04:00:00Z", affected_products=["Acme Gateway"], actions=["Patch 1."], title="Acme Gateway flaw one")
_t_new = mk_entry("t-new", ts="2026-07-02T04:00:00Z", affected_products=["Acme Gateway"], actions=["Patch 2."], title="Acme Gateway flaw two")
_t_fix = dict(_t_old, updates=[{"at": "2026-07-09T04:00:00Z", "type": "correction", "run_id": "r", "summary": "A word."}])
_tasks = build.render_entity_tasks(_pr, [_t_fix, _t_new], prefix="")
assert_true("the tasks of a name come from its newest finding, a correction moves nothing (S-003)", "Patch 2." in _tasks and ("Patch 1." not in _tasks or _tasks.index("Patch 2.") < _tasks.index("Patch 1.")))
_lone = _name_page({"key": "tool:lone", "type": "tool", "title": "Lone"}, [mk_entry("lone")])
assert_eq("a name without a connection has no empty part, and keeps the way to the graph (S-025)", ('id="connections"' in _lone, "graph/?focus=tool%3Alone" in _lone), (False, True))
_chr = {"at": "2026-07-05T04:00:00Z", "type": "update", "run_id": "r", "summary": "S.", "change": {"kind": "exploited", "line": "CISA wants CVE-2026-55591 fixed by 2026-12-23."}}
_chl = mk_entry("chl", updates=[_chr])
assert_in("a date and a CVE id never break in the line of a change (S-021)", '<span class="nb">CVE-2026-55591</span> fixed by <span class="nb">2026-12-23</span>', build.render_change(_chl, _chr, reader_view.change_of(_chr), prefix=""))
assert_in("nor in the description of a name", '<span class="nb">CVE-2024-55591</span>', _name_page({"key": "tool:lone", "type": "tool", "title": "Lone", "summary": "Enters through CVE-2024-55591 on firewalls."}, [mk_entry("lone")]))

# The archive and the day read one window (S-008).
_a_new = mk_entry("a-new", priority="notable", ts="2026-07-03T04:00:00Z")
_a_crit = mk_entry("a-crit", priority="critical", ts="2026-06-01T04:00:00Z", day="2026-06-01", updates=[{"at": "2026-07-03T05:00:00Z", "type": "update", "run_id": "r", "summary": "S.", "change": {"kind": "exploited", "line": "It is exploited."}}])
_aw = render_days_index_page({"2026-07-03": [_a_new]}, updates_by_day={"2026-07-03": [_a_crit]}, **_KW)
assert_match("the archive names the finding that the brief of the day puts first, and says when it is a changed one", r"Changed: .*Headline a-crit", _words_of(_main_of(_aw)))
_dp = render_day_page("2026-07-03", [_a_new], [], updated_entries=[_a_crit], **_KW)
assert_true("the brief of the day puts it first", _main_of(_dp).index("Headline a-crit") < _main_of(_dp).index("Headline a-new"))

# Operations (S-010, S-011, S-040, S-042).
_o_run = dict(RUN, duration_seconds=5820)
_o_long = dict(RUN, run_id="2026-07-02T0412Z-intel", date="2026-07-02", started="2026-07-02T04:12:00Z", duration_seconds=713520)
_o = _words_of(_main_of(render_ops_page([_o_run, _o_long, WEEKLY_RUN], [], n_findings=77, day_pages=set(), **_KW)))
assert_match("Published so far is what the site holds", r"\b77 findings\b", _o)
assert_true("the leading sentence counts research runs and audits, the weekly runs stay in the list", "2 research runs" in _o and WEEKLY_RUN["run_id"] in _o and "3 research runs" not in _o)
assert_true("a clock that ran while a run stood still is explained, and is no longest run", "198 h" in _o and "stopped" in _o and "longest 198" not in _o.lower())

assert_match("the id of a run can break where no line holds it (S-017)", r"<dt>Run</dt><dd><code>[^<]*<wbr>", run_page)

# Dates, states and numbers in words.
_ix = build.build_search_index(day_pages={"2026-07-03"}, days={"2026-07-03": [_a_new]}, entries=[_a_new], entities=[{"key": "tool:lone", "type": "tool", "title": "Lone", "last_covered": "2026-07-03"}],
                               attack_usage={}, sources=[], history_rows=[{"id": "CVE-2026-9", "title": "", "last_covered": "2026-07-02"}], states={"CVE-2026-9": "Dropped"})
assert_eq("a result of the search writes a date in words (S-015)", [r["id"] for r in _ix if re.search(r"\d{4}-\d{2}-\d{2}", r["meta"] + (r["title"] if r["kind"] == "day" else ""))], [])
_many_names = [{"key": f"tool:n{i}", "type": "tool", "title": f"N{i}", "appearances": [{"entry_id": "x"}], "entry_count": 1, "subject_entry_ids": ["x"], "last_covered": "2026-07-03"} for i in range(1200)]
assert_true("a chip separates its thousands like every number (S-027)", ">All 1,200<" in build.render_entities_index_page(_many_names, **_KW).replace("</span>", "").replace("<span>", ""))
_fx = {f: _main_of(build.render_facet_page(f, v, [_a_new], **_KW)) for f, v in (("tags", "vulnerabilities"), ("regions", "global"), ("sectors", "energy"))}
assert_eq("the page of a topic leads back to its own list (S-033)", [bool(re.search(p, _fx[f])) for f, p in (
    ("tags", r'href="\.\./\.\./tags/">All topics<'), ("regions", r'href="\.\./\.\./tags/#regions">All regions<'), ("sectors", r'href="\.\./\.\./tags/#sectors">All sectors<'))], [True] * 3)
assert_match("the list of versions renders code as code (S-034)", r"The key <code>window</code> moved\.", build.render_changelog_page(
    "# C\n\n## 4.1 — 2026-07-01 (the key `window` moved)\n\nText.\n", **_KW))
_adr = build.render_static_doc(md_text="# 0001. T\n\n- **Status:** superseded by [0002](0002-x.md)\n- **Date:** 2026-07-01\n\n## Context\n\nText.\n", title="T", description="d", kind="Decision record",
                               source="docs/adr/0001-t.md", src_dir="docs/adr", **_KW)
assert_true("a decision record writes its date and state like every page (S-049)", "Superseded by " in _words_of(_adr) and "1 Jul 2026" in _words_of(_adr) and ">2026-07-01<" not in _adr)
_adx = _words_of(_main_of(build.render_static_doc(md_text="# R\n\n## Index\n\n| No. | Decision | Status | Date |\n|---|---|---|---|\n| 1 | A thing | accepted | 2026-07-01 |\n", title="R", description="d", kind="Decision records",
                                 source="docs/adr/README.md", src_dir="docs/adr", **_KW)))
assert_match("and so does their list", r"A thing Accepted 1 Jul 2026", _adx)
_ss = lambda **kw: build.render_sources(mk_entry("ss", **kw))  # noqa: E731
assert_eq("two counts of sources say what each one counts (S-043)", [re.search(r"<summary>(.*?)</summary>", x).group(1) for x in (_ss(), _ss(verification="single-source"))],
          ["2 sources cited, 1 primary", "2 sources cited, 1 primary, and the finding rests on one"])
assert_in("About says which sources it counts (S-041)", "5 active public sources</a>", _ab)
assert_in("a day explains why its run counts more changes (S-045)", "A run also counts repairs", render_day_page("2026-07-03", [_a_new], [RUN], **_KW))
assert_match("the description of a day starts with the day (S-050)", r'<meta name="description" content="3 July 2026: ', _dp)
_sl2 = _main_of(build.render_source_list_page([dict(_SRCX, id=f"q{i}", status="active", entry_refs=[], appearances=[]) for i in range(3)], **_KW))
assert_match("each chip of the sources carries its number (S-051)", r"Not read lately \d", _sl2)

# Hunts by the news of their finding (S-026).
_hn = [mk_entry(f"hn{i}", priority="high", ts=f"2026-07-0{i}T04:00:00Z", body="**Detection:** Look for a new process.",
                updates=[{"at": "2026-07-03T05:00:00Z", "type": "correction", "run_id": "r", "summary": "S."}] if i == 1 else []) for i in (1, 2)]
_hp = _main_of(build.render_hunt_page(build.build_hunts(_hn, ref_ts=datetime(2026, 7, 4, tzinfo=timezone.utc), site_url="https://x.example/"), {e["id"]: e for e in _hn}, **_KW))
assert_true("a corrected finding keeps its day and its place on the hunt page", _hp.index("Headline hn2") < _hp.index("Headline hn1") and "3 Jul 2026" not in _words_of(_hp) and not re.search(r"(?i)changed\s+\d", _words_of(_hp)))

if build.ATTACK_TECHNIQUES:
    # One way to count: a sub-technique counts into its main technique (S-007, S-028, S-029, S-047).
    _s1, _s2, _s3 = mk_entry("s1", techniques=["T1059.001"]), mk_entry("s2", techniques=["T1059"]), mk_entry("s3", ts="2026-01-01T04:00:00Z", day="2026-01-01", techniques=["T1190"])
    _mx = _main_of(build.render_attack_matrix_page(
        [{"key": "actor:a", "type": "actor", "title": "Actor A", "techniques": {"T1059": [_s2["id"]], "T1059.001": [_s1["id"]]}}, {"key": "product:p", "type": "product", "title": "Product P", "techniques": {"T1059": [_s2["id"]]}}],
        {"T1059": [_s2["id"]], "T1059.001": [_s1["id"]], "T1190": [_s3["id"]]}, entries_by_id={e["id"]: e for e in (_s1, _s2, _s3)}, since="2026-06-09T00:00:00Z", **_KW))
    _bl = _mx[_mx.index('id="T1059"'):_mx.index('id="T1059.001"')]
    assert_match("the block of a technique lists as many findings as its cell counts", r'data-tid="T1059"[^>]*data-all="2"', _mx)
    assert_true("those of its sub-techniques stand in it, and it says so", "Headline s1" in _bl and "Headline s2" in _bl and "<h3>2 findings</h3>" in _bl and "counts for this technique too" in _bl)
    assert_match("an actor uses a technique, a product stands apart", r"(?s)<h3>Used by</h3>.*?Actor A</a>\s*<span[^>]*>2 findings.*<h3>Other names in these findings</h3>.*?Product P", _bl)
    assert_match("a technique seen earlier than the last 30 days is accounted for", r"0</span> of \d+ main techniques shown<span data-earlier>, 1 more seen earlier", _mx)
    assert_in("the page of a name says how many of its techniques are main ones", "1 main, 1 sub-techniques.", build.render_entity_attack_section({"key": "actor:a", "techniques": {"T1059": ["x"], "T1059.001": ["y"]}}, prefix=""))

# The threat model keeps five findings for a row (S-031).
_tm5 = [_tm_entry(f"tm5-{i}", f"2026-06-2{i}", entities=["actor:testfox"], techniques=["T1190"]) for i in range(1, 7)]
_TM_WAS, _TM_ENTRIES = _TM_ENTRIES, _tm5
_t5 = _tm_page(_tm_map())
_TM_ENTRIES = _TM_WAS
assert_match("the findings behind the first two stand one level down", r"3 more of the 6 findings</summary>(?:.*?class=\"ev\"){3}", _t5.replace("\n", " "))

# ---------------------------------------------------------------------
# Result
# ---------------------------------------------------------------------
print()
if FAILURES:
    print(f"{len(FAILURES)} failure(s):")
    for f in FAILURES:
        print(f"  · {f}")
    sys.exit(1)
print("All tests passed.")
sys.exit(0)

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
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from datetime import datetime, timedelta, timezone
from html import unescape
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

sys.path.insert(0, str(SITE))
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
    _verification_fix_rounds,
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
_do = build.render_feed_row(E_CRIT, "new", prefix="")
assert_in("a critical row is titled with its headline", ">Headline coolify-rce</a></h3>", _do)
assert_in("and says what to do now", '<p class="row-s row-do"><b>Do now:</b> Patch Coolify now</p>', _do)
assert_not_in("no action paragraph on the row", "Upgrade to v4.0.0-beta.469 immediately.", _do)
assert_not_in("a high row has no such line", "Do now:", build.render_feed_row(E_HIGH, "new", prefix=""))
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
assert_in("verification notes carry the run body", "Attack surface: no hits this run.", html)
assert_in("run note names the run id", "2026-07-03T0412Z-intel", html)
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
assert_match("card carries the watch keys a reader's watch list matches", r'data-entities="[^"]*CVE-2026-34038', card)
build._ENTRY_PRODUCT_KEYS["w-1"] = ["product:acme-gateway", "actor:dup"]
assert_eq("watch keys: entities, resolved products, CVE ids, each once",
          build.entry_watch_keys({"id": "w-1", "entities": ["actor:dup", "malware:x"],
                                  "cves": [{"id": "CVE-2026-1111"}, {"id": "CVE-2026-1111"}]}),
          ["actor:dup", "malware:x", "product:acme-gateway", "CVE-2026-1111"])
build._ENTRY_PRODUCT_KEYS.clear()
assert_in("the filter bar holds a watch-list chip, hidden until the browser watches something",
          '<div class="fgroup" data-watch-group hidden>', build.render_filter_bar(ALL_ENTRIES))
assert_in("the watch-list chip filters on the watch key", 'data-fk="watch" data-fv="watched"',
          build.render_filter_bar(ALL_ENTRIES))
_ent_idx = build.render_entities_index_page([], site_url="https://x.example/", cachebust="t",
                                            prefix="../", canonical="https://x.example/entities/")
assert_in("the entities index carries the watch-list panel, hidden until filled",
          'class="watch-panel" data-watch-panel hidden', _ent_idx)
assert_in("the watch-list panel can copy a share link", "data-watch-share>Copy share link</button>", _ent_idx)
assert_in("a shared watch list is offered, never applied silently", 'data-watch-import role="status" hidden', _ent_idx)
_ent_idx1 = build.render_entities_index_page(
    [{"key": "product:acme-gateway", "type": "product", "title": "Acme Gateway", "appearances": []}],
    site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/entities/")
assert_in("index rows carry the entity key a shared watch list resolves labels from",
          'data-entity-key="product:acme-gateway"', _ent_idx1)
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
_row = build.render_feed_row(F_BACK, "changed", rec=F_BACK["updates"][0], change=_back)
assert_in("C3: the feed row says so", '<span class="ck ck--correction">Tasks corrected</span> The workaround does not stop', _row)
_pl = build.feed_payload(F_BACK, prefix="../")["updates"]
assert_eq("C3: brief.js gets the same row", [(u["returns"], "Tasks corrected" in u["html"], "row--changed" in u["html"]) for u in _pl],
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
_row = '<span class="ck ck--withdrawn">Fix withdrawn</span> Cisco reissued 15.5.5-014.'
assert_in("withdrawn: the feed row and brief.js get the same words", _row, build.feed_payload(F_WITHDRAWN, prefix="../")["updates"][0]["html"])
assert_in("withdrawn: the finding page leads with it and its history names it", '<span class="hist-k ck--withdrawn">Fix withdrawn</span>',
          build.render_history(F_WITHDRAWN, prefix="../", base_url="https://x.test/"))
_ch = build.build_changes([F_WITHDRAWN], ref_ts=_until, site_url="https://x.test/")
assert_eq("withdrawn: changes.json names the kind", (_ch["items"][0]["returns"], _ch["items"][0]["kind"]), (True, "withdrawn"))
assert_in("withdrawn: changes.json explains every kind it can carry", " | ".join(content_model.CHANGE_KINDS), " ".join(_ch["_comment"].split()))
_css = (ROOT / "site" / "assets" / "css" / "styles.css").read_text(encoding="utf-8")
assert_eq("withdrawn: it has a color on the feed and in the history",
          [x for x in (".ck--withdrawn {", ".hist-k.ck--withdrawn,") if x not in _css], [])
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
E_LAB = mk_entry("lab", body=_LAB, updated_at=UPD_AT, updates=[_rec()])
_p = reader_view.split_analysis(E_LAB)
assert_eq("two labels in one paragraph are two lines", (_p["exposure"], _p["triage"]),
          ("Hosts with X on.", "A login from Y is benign."))
assert_eq("a list under a label belongs to it", _p["detection"], "Watch the logs.\n\n- one\n- two")
assert_eq("depth is its own part, changelog sections stay out", _p["depth"], "The long part.")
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
_DIFF = ('<a href="#entry-facts-h">Fix available</a>', "ok")
assert_eq("Movable Type: the exploited CVE's older fix is not named",
          _fix_fact((_EX, "9.3.2, 9.0.12, 8.8.8"), (_EX, "9.3.3, 9.0.13, 8.8.9"), (_PA, "9.3.3, 9.0.13, 8.8.9")), _DIFF)
assert_eq("Drupal: nor the first of two installer fixes",
          _fix_fact((_EX, "11.4.13, 11.3.22"), (_PA, "11.4.13, 11.3.22"), (_EX, "11.4.14, 11.3.23")), _DIFF)
assert_eq("Danfoss: nor one of two firmware lines",
          _fix_fact((_EX, "Firmware build 4.2"), (_PA, "Firmware R4.3.1"), (_PA, "Firmware R4.3.1")), _DIFF)
assert_eq("a CVE whose fixed version is not on file differs too", _fix_fact((_EX, "1.2"), (_PA, None)), _DIFF)
assert_eq("one version for all CVEs is named", _fix_fact((_EX, "1.2"), (_PA, "1.2 ")),
          ('Fix available <span class="muted">1.2</span>', "ok"))
assert_eq("an exploited CVE without a fix", _fix_fact((_PA, "1.2"), (["exploited"], None)),
          ('<a href="#entry-facts-h">Fix for some</a>', "bad"))
assert_eq("no fix links to the details as well", _fix_fact((["exploited", "no-patch"], None)), ('<a href="#entry-facts-h">No fix yet</a>', "bad"))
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
                    immediate_action={"title": "Upgrade now", "action": "Attacks run."}), ('Fix available <span class="muted">1.2</span>', "ok"))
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
           for t in (["no-patch"], ["patch-available"], [])], ["No fix yet", "Fix available", ""])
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
_feed = build.render_feed(_rows, _quiet)
assert_match("one group per priority with its count",
             r'tier--critical"><h2 class="tier-h">Critical <span class="tier-n">1</span></h2>', _feed)
assert_match("a critical row names the finding and says what to do now",
             r'">Headline coolify-rce</a></h3>.*?<b>Do now:</b> Patch Coolify now</p>', _feed)
_home = build._tier_html("notable", ["x", "y"], True)
assert_in("a group that puts the home region first says so", '<span class="tier-o">Switzerland, DACH and Europe first</span>', _home)
assert_match("a changed row names the finding first, then the change, then the facts",
             r'row--changed"[^>]*><h3 class="row-t"><a [^>]*>Headline f-chg</a></h3><p class="row-c"><span class="ck ck--update">Update</span> A fix is out\.</p>'
             r'<p class="fx-line">', _feed)
assert_match("a changed row carries both moments", r'<div class="row-w"><time [^>]*>changed 2026-07-03 07:00</time><time [^>]*>new 2026-\d\d-\d\d</time></div>', _feed)
assert_match("a new row with a change shows it", r'Headline f-newup</a></h3><p class="row-c">', _feed)
assert_in("smaller updates wait in a closed list", '<details class="quiet" data-quiet><summary>1 smaller update</summary>', _feed)
assert_match("a smaller update links its record", r'f-quiet/#update-2026-07-03T08:00:00Z">Headline f-quiet</a></span><span class="q-l">A researcher', _feed)
assert_not_in("S3: the list does not promise that nothing is to do", "nothing new to do", _feed)
assert_not_in("nor what kind they are", 'class="muted">added detail', _feed)
assert_not_in("the list needs no script to open", "data-quiet hidden", _feed)
assert_not_in("a routine row has no summary", "row-s", build.render_feed_row(mk_entry("r", priority="routine"), "new"))
_fl = build.render_facts_line(E_CRIT)
assert_match("facts in reading order", r"CVE-2026-34038.*exploited.*fix available.*multi-source.*1 task", _fl)
assert_in("an entry without a CVE names its kind", "<span>threat</span>", build.render_facts_line(E_HIGH))
_two = mk_entry("mix", title="CVE-2026-00002, Example Manager", tags=["vulnerabilities"], cves=[
    {"id": "CVE-2026-00001", "status": ["exploited", "cisa-kev"]}, {"id": "CVE-2026-00002", "status": ["patch-available"]}])
_fl = build.render_facts_line(_two)
assert_match("the row leads with the CVE of the title and says how many are exploited",
             r'entities/CVE-2026-00002/">CVE-2026-00002</a> \+1</span>.*<span class="fx--exp"><a class="fx--bad" href="entities/CVE-2026-00001/"[^>]*>1 of 2 exploited</a>', _fl)
_ff = {k: v for k, v, _c in build.entry_facts(_two, prefix="", registry={})}
assert_true("the strip leads with the CVE of the title", "CVE-2026-00002</a>" in _ff["CVE"])
assert_match("the strip names the exploited CVE and says that the sources report none for the other",
             r'^<a href="entities/CVE-2026-00001/">CVE-2026-00001</a> \(CISA KEV\)\. <span class="fs-rest">CVE-2026-00002: none confirmed by its sources</span>$', _ff["Exploited"])
_ffx = lambda *st: {k: v for k, v, _c in build.entry_facts(mk_entry("x", cves=[  # noqa: E731
    {"id": f"CVE-2026-0000{i}", "status": s} for i, s in enumerate(st)]), prefix="", registry={})}["Exploited"]
assert_eq("one state for all CVEs is one word", [_ffx(["cisa-kev"]), _ffx(["exploited"], ["exploited"]), _ffx(["poc-public"]),
                                                 _ffx(["cisa-kev"], ["exploited"])],
          ["Yes, CISA KEV", "Yes", "None confirmed by its sources", "Yes, CISA KEV for 1 of 2"])
assert_in("dach reads DACH", "<span>DACH</span>", build.render_facts_line(mk_entry("d", regions=["dach"])))
assert_in("nothing in the window says so", "Nothing in this window met the bar", build.render_feed([], []))
assert_in("a finding's anchor on a day or entity page stays", ' id="2026-07-03-f-new"',
          build.render_feed_row(F_NEW, "new", filterable=True))
assert_not_in("a changed row leaves that anchor to the finding's own row", " id=",
              build.render_feed_row(F_CHG, "changed", rec=F_CHG["updates"][0],
                                    change=reader_view.change_of(F_CHG["updates"][0]), filterable=True))
_pl = build.feed_payload(F_CHG, prefix="../", since="2026-07-03T08:00:00Z")
assert_eq("the payload starts at its window", [(u["at"], u["returns"]) for u in _pl["updates"]], [("2026-07-03T09:00:00Z", False)])
_pl = build.feed_payload(F_CHG, prefix="../")
assert_true("client and server show the same row: the payload is the server's own markup",
            build.render_feed_row(F_CHG, "changed", prefix="../", rec=F_CHG["updates"][0],
                                  change=reader_view.change_of(F_CHG["updates"][0])) == _pl["updates"][0]["html"])
assert_in("brief.js finds the change line it lifts into a new row", '<p class="row-c">', _pl["updates"][0]["html"])
assert_in("brief.js finds the place it puts it", "</h3>", _pl["new"])
assert_eq("an entry without tasks has no task group", _pl["tasks"], "")
assert_in("a task stands under its finding", '<p class="task-ref">', build.feed_payload(E_CRIT, prefix="../")["tasks"])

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


def _page(e, runs=None, **kw):
    return render_entry_page(e, **{**dict(
        entries_by_id=by_id, registry={}, runs_by_id=runs or {}, day_pages=set(), site_url="https://x.example/",
        cachebust="t", prefix="../../../", canonical=f'https://x.example/entries/{e["id"]}/'), **kw})


epage = _page(E_CRIT, {RUN["run_id"]: RUN, RUN2_ID: RUN2}, day_pages={"2026-07-03"})
assert_match("status line: priority, kind, published, updated",
             r'class="est">.*Critical</span><span>vulnerability</span>.*>published 2026-07-03</time><a href="#updates">.*updated 2026-07-03', epage)
assert_in("the last change that matters stands under the title", f'<a class="mono" href="#update-{UPD_AT}">2026-07-03</a>', epage)
# Contract 2.7: the feedback links. The template name and the field id are those of .github/ISSUE_TEMPLATE/entry-feedback.yml.
_gh_env = os.environ.get("GITHUB_REPO")
os.environ["GITHUB_REPO"] = "acme/brief"
_fb_page = _page(E_CRIT, {RUN["run_id"]: RUN})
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
os.environ["GITHUB_REPO"] = ""
_fb_none = _page(E_CRIT, {RUN["run_id"]: RUN})
assert_eq("without a repository there is no feedback link and no address",
          ("issues/new" in _fb_none, "Report a problem" in _fb_none, "Give feedback" in _fb_none, build.entry_feedback_url(E_CRIT)), (False, False, False, ""))
os.environ.pop("GITHUB_REPO")
if _gh_env is not None:
    os.environ["GITHUB_REPO"] = _gh_env
_order = [epage.find(x) for x in ('class="etitle"', 'class="echg"', 'class="fstrip"', 'class="edo"', 'class="esec esec--what"',
                                  'data-copy-ticket', 'id="updates"', 'Quoted evidence', 'id="sources"')]
assert_true("order: title, change, facts, do now, what happened, history, quotes, sources",
            -1 not in _order and _order == sorted(_order))
_strip = epage[epage.find('class="fstrip"'):epage.find("</dl>")]
for _l, _v in (("CVE", "CVE-2026-34038</a>"), ("Exploited", "Yes, CISA KEV"), ("Fix", "Fix available"), ("Attacker needs", "A login, no user action")):
    assert_match(f"fact strip: {_l}", rf"<dt>{_l}</dt><dd>.*?{_v}", _strip)
assert_in("the box names the immediate action", '<h2>Do now</h2><p class="edo-t">Patch Coolify now</p>', epage)
assert_in("every task stands whole in the box", "Patch Coolify to ≥ v4.0.0-beta.469.</div></li>", epage)
assert_match("why now waits behind a fold", r"<summary>Why now</summary><p>Upgrade to v4", epage)
assert_in("history is one list under both old anchors", 'id="updates"><h2 class="esec-h" id="revision-history">History', epage)
assert_match("a record is a fold with its own anchor", rf'<details class="fold hist hist--hot" id="update-{UPD_AT}"><summary>', epage)
assert_in("a record names its run and the fields it moved", f'{RUN2_ID}/">{RUN2_ID}</a> changed cves, body', epage)
assert_in("history ends with the publish event", '<span class="hist-k">Published</span>', epage)
assert_in("JSON-LD dateModified = updated_at", '"dateModified":"' + UPD_AT + '"', epage)
assert_in("JSON-LD datePublished = discovered_at", '"datePublished":"2026-07-03T04:21:09Z"', epage)
assert_match("the permalink carries the hidden ticket text", r"<textarea hidden[^>]*data-ticket>\*\*\[", epage)
for _f in ('<span class="frow__l">Type</span><span class="frow__v">rce</span>',
           '<span class="frow__l">Interaction</span><span class="frow__v">none (attacker-initiated)</span>',
           '<span class="frow__l">Auth</span><span class="frow__v">post-auth</span>',
           '<span class="frow__l">Fixed</span><span class="frow__v">v4.0.0-beta.469</span>',
           '<span class="frow__l">Affected</span><span class="frow__v">≤ v4.0.0-beta.420</span>',
           '<span class="frow__l">Produced by</span>', ">Event date</span>", ">index.md</a>",
           '<time datetime="2026-07-03">2026-07-03</time>'):
    assert_in("rail keeps " + re.sub("<[^>]+>", " ", _f).strip(), _f, epage)
assert_match("the rail is one open fold with a heading", r'<details class="fold erail-fold" open[^>]*><summary><h2[^>]* id="entry-facts-h">Details</h2>', epage)
assert_in("a source keeps its role and date", '<span class="muted">primary, 2026-07-03</span>', epage)
assert_in("entry advertises its raw markdown twin in the head", 'rel="alternate" type="text/markdown"', epage)
assert_in("entry JSON-LD points at the markdown encoding", '"encodingFormat":"text/markdown"', epage)
assert_eq("evidence quote appears exactly once", epage.count('class="entry-cite__quote"'), 1)
assert_eq("one h1", epage.count("<h1"), 1)

# Fallbacks: every part is optional, and an entry from before the word
# budget gets the same page.
_hp = _page(E_HIGH)
for _name, _m in (("history", 'id="revision-history"'), ("change line", 'class="echg"'), ("do now box", 'class="edo"'),
                  ("labelled lines", 'class="lns"')):
    assert_not_in(f"an entry without a {_name} shows no empty one", _m, _hp)
assert_in("a short analysis stands whole", "Analysis body of fortibleed-campaign", _hp)
assert_not_in("and is not repeated as a summary", '<p class="esum">', _hp)
assert_match("without a CVE the strip says where and when", r"<dt>Region</dt>.*>Europe</a>.*<dt>Event date</dt>", _hp)
assert_not_in("without a CVE the strip has no fix cell", "<dt>Fix</dt>", _hp)
_lp = _page(mk_entry("legacy", migrated_from="briefs/2026-07-03.md", body="## What\n\n" + "Old prose without labels goes on. " * 40))
assert_match("a long legacy analysis: the summary, then the full text behind a fold",
             r'<p class="esum">Summary legacy\.</p><details class="fold"><summary>Read the full analysis <span class="muted">\d+ words', _lp)
assert_in("a long analysis without a summary stays open", "Old prose without labels",
          _page(mk_entry("nosum", summary="", body="Old prose without labels goes on. " * 40)).split("<details")[0].split('esec--what')[-1])
assert_in("only an immediate action still fills the box", "<h2>Do now</h2>", _page(mk_entry("ia", immediate_action={"title": "Act", "action": "Pull the plug."})))
_lab = _page(E_LAB)
assert_eq("labelled lines in reading order", re.findall(r'class="ln ln--\w+"><h2>([^<]+)', _lab), ["Affected", "Detect", "Rule out", "Decide"])
assert_match("depth folds", r"Technical depth <span[^>]*>\d+ words</span></summary>", _lab)
_big = _page(mk_entry("big", body="Story.\n\n**Defender takeaway:** " + _long))
assert_match("a line past its budget folds the rest and names what it hides", r"ln--takeaway.*<summary>More: Sentence number \d+ has six words", _big)
_h, _r = reader_view.cut(_long.replace("Sentence number 15", "Delete the cache number 15"), 40)
assert_true("a clean-up step never folds", "Delete the cache" in _h and "Delete" not in _r)
assert_not_in("the rail does not repeat a product the entity list names", "Affected products", build.render_entry_rail(mk_entry(
    "prod-twice", affected_products=["Acme Gateway"], entities=["product:acme-gateway"]), prefix="", entries_by_id={},
    registry={"product:acme-gateway": {"key": "product:acme-gateway", "name": "Acme Gateway", "type": "product"}}))
_many = mk_entry("fold-x", body="Main.\n\n" + "".join(f"## Update — 2026-10-1{i}T03:00:00Z\n\nDelta {i}.\n\n" for i in range(7)),
                 updated_at="2026-10-16T03:00:00Z",
                 updates=[_rec(f"2026-10-1{i}T03:00:00Z", summary=f"s{i}.") for i in range(7)])
_hist = build.render_history(_many, prefix="")
assert_eq("every record renders once", _hist.count('id="update-'), 7)
assert_true("newest first, the older ones in a fold, anchors kept",
            _hist.index("update-2026-10-16") < _hist.index("4 earlier") < _hist.index("update-2026-10-10"))
assert_not_in("two older rows never fold", "earlier</summary>", build.render_history(dict(_many, updates=_many["updates"][:4]), prefix=""))
_head = lambda e: _page(e).split('class="echg"', 1)[-1].split('class="fstrip"')[0]  # noqa: E731
assert_match("S5: a correction newer than the shown change stands next to it in the header",
             r"A fix is out\..*Correction</span> The fix is no safe endpoint\..*#update-2026-07-03T08:00:00Z", _head(F_CORR_T))
_older = dict(F_CORR_T, updates=[_rec("2026-07-01T08:00:00Z", typ="correction", summary="Old slip."),
                                 _rec(fields=["actions"], summary="A fix is out.")])
assert_not_in("an older one stays in the history", "Old slip", _head(_older))
assert_match("C3: the page of a returned entry leads with the correction and links it",
             r'^>?<p class="row-c"><span class="ck ck--correction">Tasks corrected</span> The workaround.*#update-2026-07-03T08:00:00Z',
             _head(F_BACK).lstrip('"'))
_both = dict(F_BACK, updates=[_rec("2026-06-30T08:00:00Z", rid="new", change={"kind": "exploited", "line": "Attacks began."}),
                              F_BACK["updates"][0], _rec("2026-07-03T09:00:00Z", rid="new", typ="correction", summary="A typing slip.")])
assert_match("C3: an update before it keeps its line, a smaller correction after it does not take its place",
             r"Now exploited</span> Attacks began\..*Tasks corrected</span> The workaround", _head(_both))
assert_not_in("C3: the small one waits in the history", "typing slip", _head(_both))
assert_in("C3: the history marks the record as one that returned the entry", 'hist--hot" id="update-2026-07-03T08:00:00Z"',
          build.render_history(F_BACK, prefix=""))
_ups9 = "## Update — 2026-07-03T08:00:00Z\n\nThe hosts were counted again.\n"
_h9 = lambda s, sec=_ups9: build.render_history(mk_entry("s9", body="Body.\n\n" + sec, updated_at=UPD_AT, updates=[_rec(summary=s)]), prefix="")  # noqa: E731
_body9 = lambda h: h.split('class="ebody"', 1)[1]  # noqa: E731
assert_in("S9: a number only the summary holds stands above the section", "3,374 impacted servers",
          _body9(_h9("Censys counts 3,374 impacted servers.")))
assert_in("a CVE id too", "CVE-2026-55555", _body9(_h9("The flaw is CVE-2026-55555.")))
assert_not_in("a summary the section covers is not printed twice", "Hosts recounted", _body9(_h9("Hosts recounted.")))
assert_not_in("a quiet update leaves the header alone", 'class="echg"', _page(F_QUIET))
_closed = build.render_source_list({"sources": [{"url": "https://e.test/a", "publisher": "A"}],
                                    "closed_sources": [{"title": "Report", "provider": "P", "date": "2026-07-01"}]})
assert_in("a closed source is cited", "“Report” <span class=\"muted\">closed source, P, 2026-07-01</span>", _closed)
assert_eq("and never linked", _closed.count("<a "), 1)
assert_in("entry with no day page yet links the live brief", "Back to the live brief", _page(E_POLICY))
assert_in("deep-dive badge carries the category",
          "deep dive · edge-infrastructure", build.render_badges(E_DEEP, full=True))
builds_on_page = _page(E_BUILDS_ON)
assert_in("references render as a Builds on rail group", ">Builds on</h3>", builds_on_page)
assert_in("builds-on links the referenced entry",
          'href="../../../entries/2026-07-01/old-item/"', builds_on_page)
assert_in("migration provenance sits in the rail Record group",
          '<span class="frow__l">Imported from</span>', builds_on_page)
assert_in("migration provenance names the source", "briefs/2026-06-28.md", builds_on_page)
assert_match("a long fact reads as text", r'class="fs fs--text"', build.render_fact_strip([("Affected", "x" * 61, "")]))

print("== landing page (live brief at the site root) ==")


def _landing(entries, **kw):
    return render_live_brief_page(entries, **{**dict(ref_ts=REF_TS, site_url="https://x.example/", cachebust="t",
                                                     prefix="", canonical="https://x.example/"), **kw})


assert_in("S8: a topic of the last seven days has its chip on the 24 hour page", 'data-fv="week-only"',
          _landing([E_CRIT, mk_entry("w7", day="2026-06-29", ts="2026-06-29T04:00:00Z", tags=["week-only"])]))
landing = _landing([E_CRIT, E_HIGH, E_OLD, F_CHG, F_QUIET, F_OLD])
assert_in("landing is canonical at the root", '<link rel="canonical" href="https://x.example/" />', landing)
assert_match("the head counts new and changed", r"data-window-new>2</b> new, <b data-window-chg>1</b> changed", landing)
assert_not_in("a window with the same rows as the next wider one is no choice", '<option value="12"', landing)
for _h, _w in ((24, "24 hours"), (168, "7 days")):
    assert_match(f"window choice {_w}", rf'<option value="{_h}"[^>]*>{_w}</option>', landing)
assert_eq("two tabs", re.findall(r'role="tab"[^>]*data-tab="(\w+)"', landing), ["findings", "tasks"])
assert_in("without a script the tasks stand under the feed",
          'id="action-items"', landing[landing.find('id="brief-timeline"'):])
assert_not_in("and nothing hides them", 'id="action-items" hidden', landing)
assert_eq("one h1", landing.count("<h1"), 1)
assert_in("order control", 'data-order="run"', landing)
assert_in("density control", 'data-view="compact"', landing)
assert_in("tasks point at the hunt backlog", 'on the <a href="hunt/">hunt backlog</a>', landing)
assert_in("site identity comes from the branding", build._escape(build.HERO_SUBTITLE), landing)
for _u in ("daily/", "changes/", "entities/", "graph/", "vulnerabilities/", "attack/", "sources/", "trends/", "data/actions.json", "data/alerts.json",
           "data/changes.json", "data/cves.csv", "feeds/#data", "stix/", "llms.txt"):
    assert_in(f"landing links {_u}", f'href="{_u}"', landing)
assert_in("landing declares the WebSite identity node", '"@type":"WebSite"', landing)
assert_in("landing enumerates the window as a CollectionPage", '"@type":"CollectionPage"', landing)
assert_not_in("landing never links the retired /live/ page", 'href="live/"', landing)
_bf = _landing([F_OLD])
assert_in("an empty window says so", "Nothing in this window met the bar", _bf)
assert_not_in("and shows the no-task note", "data-action-empty hidden", _bf)

print("== /changes/ and data/changes.json ==")


def _changes(entries):
    return render_changes_page(entries, site_url="https://x.example/", cachebust="t",
                               prefix="../", canonical="https://x.example/changes/")


changes = _changes(ALL_ENTRIES + [F_CHG, F_INT])
assert_in("changes page lists the correction", "Correction: Victim count corrected", changes)
assert_in("changes row deep-links the record", 'href="../entries/2026-07-01/old-item/#update-' + CORR_AT + '"', changes)
assert_match("changes are grouped by UTC day", r'id="d-2026-07-03"><h2 class="tier-h">2026-07-03 <span class="tier-n">4 changes', changes)
assert_true("what returned a finding stands open, the rest behind a fold",
            changes.index("A fix is out.") < changes.index("2 smaller changes") < changes.index("Victim count corrected"))
assert_not_in("an internal record never shows", "f-int", changes)
_old_days = [mk_entry(f"d{i}", updates=[_rec(f"2026-06-0{i}T01:00:00Z")]) for i in range(1, 10)]
assert_eq("days past the first seven fold, their anchor stays",
          len(re.findall(r'<details class="fold chg-day" id="d-', _changes(_old_days))), 2)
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
assert_in("archive still counts a content day's entries",
          "4 findings", archive_html)

# The quiet day's page renders (0 entries) and surfaces its run-note.
by_id_all = {e["id"]: e for e in ALL_ENTRIES}
quiet_page = render_day_page("2026-07-05", [], [QUIET_RUN], entries_by_id=by_id_all,
                             site_url="https://x.example/", cachebust="t",
                             prefix="../../", canonical="https://x.example/briefs/2026-07-05/")
assert_in("quiet day page names the run", "2026-07-05T0009Z-intel", quiet_page)
assert_in("quiet day page reports zero entries", "No finding was published or changed on this day.", quiet_page)
upd_day_page = render_day_page("2026-07-03", days["2026-07-03"], [RUN, RUN2], entries_by_id=by_id_all,
                               site_url="https://x.example/", cachebust="t",
                               prefix="../../", canonical="https://x.example/daily/2026-07-03/",
                               updated_entries=[E_CRIT, E_OLD])
assert_match("day page counts the day's updates", r'<p class="vsub">\d+ findings? and 2 updates of 3 July, in their current state', upd_day_page)
assert_in("day page groups by priority like the live brief", '<section class="tier tier--critical">', upd_day_page)
assert_in("day page lists the corrections behind a fold", "<summary>1 correction or improvement</summary>", upd_day_page)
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
assert_in("run page notes stand open", '<div class="verif-body">', run_page)
assert_true("run page: what came out, what was left out, then the numbers",
            0 <= run_page.find("/entries/2026-07-03/coolify-rce/") < run_page.find('id="notes"') < run_page.find('id="telemetry"'))
assert_in("run page lists the run's entries",
          'href="../../entries/2026-07-03/coolify-rce/"', run_page)
run2_page = render_run_detail_page(
    RUN2, {}, run_entries=[E_CRIT, E_OLD], day_pages={"2026-07-03"},
    site_url="https://x.example/", cachebust="t", prefix="../../",
    canonical="https://x.example/runs/" + RUN2_ID + "/",
)
assert_in("run page distinguishes updated entries", 'class="ops-entry--updated"', run2_page)
assert_in("run page names the update type", '>correction</span>', run2_page)
assert_in("run page heading counts published and updated",
          "0 new findings, 2 updated", run2_page)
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
assert_eq("fix rounds exclude the confirmation pass",
          _verification_fix_rounds(FIXED_CONFIRMED_RUN), 1)
assert_eq("perfect confirmed run has zero fix rounds",
          _verification_fix_rounds(CONFIRMED_RUN), 0)

ops_page = render_ops_page(
    [RUN, QUIET_RUN, WEEKLY_RUN, CONFIRMED_RUN, FIXED_CONFIRMED_RUN, WAIVED_RUN, AUDIT_RUN],
    [], prefix="../",
    site_url="https://x.example/", cachebust="t",
    canonical="https://x.example/ops/", day_pages={"2026-07-03"},
    entries_by_run={"2026-07-03T0412Z-intel": [E_CRIT]},
)
assert_true("ops: no hidden per-run panels remain", "data-run-panel" not in ops_page)
assert_true("ops: jump-to selector removed", "ops-run-select" not in ops_page)
assert_in("ops: legacy #run= redirect marker present", 'data-runs-base="../runs/"', ops_page)
assert_in("ops: run-log cell is the run id linking its page",
          '<a href="../runs/2026-07-03T0412Z-intel/" '
          'title="open run details · verification &amp; coverage notes">2026-07-03T0412Z-intel</a>',
          ops_page)
assert_in("ops: latest-run panel carries its permalink",
          'href="../runs/2026-07-14T1308Z-audit/"', ops_page)
assert_in("ops: latest-run section renamed", ">Latest run</h2>", ops_page)
assert_in("ops: confirmed run pill", ">clean ×2</span>", ops_page)
assert_in("ops: fix-then-confirm pill", ">1↻ clean ×2</span>", ops_page)
assert_in("ops: waived run pill", ">clean · unconfirmed</span>", ops_page)
assert_in("ops: publish column pill", 'title="run record on main AND the site rebuild confirmed (Phase 7)">ok</span>', ops_page)
assert_in("ops: audit kind pill", '>audit</span>', ops_page)
assert_in("ops: audit retrospective pass column", 'title="A1-verify"', ops_page)
assert_in("ops: double-CLEAN KPI tile", "Double-CLEAN gate", ops_page)
assert_in("ops: kind split counts audits", "1 audit", ops_page)
assert_in("ops links the latest run", '/">2026-07-14T1308Z-audit</a>: ', ops_page)
assert_not_in("ops does not repeat the run's page", 'class="ops-latest"', ops_page)

audit_page = render_run_detail_page(
    AUDIT_RUN, {}, run_entries=[], day_pages=set(),
    site_url="https://x.example/", cachebust="t", prefix="../../",
    canonical="https://x.example/runs/2026-07-14T1308Z-audit/",
)
assert_in("audit run page shows the audit kind", ">audit</span>", audit_page)
assert_in("run page: confirmation chip", "✓ double-CLEAN · Opus + Sonnet", audit_page)
assert_in("audit run page renders its ad-hoc passes", "A1-verify", audit_page)
assert_true("audit run page has no synthetic S1 slot",
            "No record for this sub-agent" not in audit_page)
assert_eq("audit kind validates in the content model",
          [e for e in content_model.validate_run_record(AUDIT_RUN) if "kind" in e], [])

# {id: record} objects of the data files: their keys are data, not fields.
_DATA_MAPS = re.compile(r"(^|\.)(cves|techniques|relation_types|mentions|by|listed)$")


def data_shapes(v, path="", out=None):
    """{path of a record type: [key set of each record]} of one parsed file.
    site/data_keys.json lists the keys every record of a type had at v4.158:
    outside readers use them, so a key may be added there and none removed."""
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
for _key in ("surface_hit", "watchlist_hit"):
    assert_match(f"`{_key}` shows one label, attack surface", r"<span[^>]*>attack surface</span>",
                 build.render_badges({"kind": "threat", "priority": "high", _key: True}, full=True))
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
assert_match("an actor page names whose tasks it lists", r'<h2 class="esec-h">Tasks from findings about [^<]+</h2>', _unc_main)
assert_in("entity page offers a Watch button, shown by the script",
          'class="watch-btn" type="button" data-watch-key="actor:unc9999"', _unc_main)
assert_match("the Watch button stays hidden without the script", r'data-watch-key="actor:unc9999"[^>]*hidden>Watch</button>', _unc_main)
assert_not_in("a merged record offers no Watch button", "data-watch-key",
              build.render_entity_page(dict(_unc, merged_into="actor:other"), matching_entries=[],
                                       registry=_AMB_REG, site_url="https://x.example/", cachebust="t",
                                       prefix="../../", canonical="https://x.example/entities/actor%3Aunc9999/"))
assert_in("entity page renders the defender takeaway",
          "The edge appliance is the entry point", _unc_main)
assert_in("an entity page with entries is indexable",
          '<meta name="robots" content="index, follow', _unc_page)
assert_in("a record no entry is about or names stays out of search indexes",
          '<meta name="robots" content="noindex, follow" />',
          build.render_entity_page(_cm["CVE-2017-11882"] | {"appearances": []}, matching_entries=[],
                                   registry={}, site_url="https://x.example/", cachebust="t",
                                   prefix="../../", canonical="https://x.example/entities/CVE-2017-11882/"))
assert_match("an entry that only names the entity waits in the mentions list",
             r"One finding names [^<]+ in passing:</p><ul class=\"qlist\"><li class=\"qrow\">", _unc_main)
_eo = [_unc_main.find(x) for x in ('class="fstrip"', *(['id="attack"'] if build.ATTACK_TECHNIQUES else []), 'id="findings"',
                                   "Tasks from findings", 'class="ln ln--takeaway"')]
assert_true("actor page order: facts, how it works, findings, tasks", -1 not in _eo and _eo == sorted(_eo))
_cpage = lambda ent, ents: build.render_entity_page(  # noqa: E731
    ent, matching_entries=ents, registry={}, site_url="https://x.example/", cachebust="t", prefix="../../",
    canonical="https://x.example/entities/x/").split("<!-- Path prefix")[-1]
_c1 = dict({e["key"]: e for e in build_entities({}, [E_CRIT], {"cves": []}, {"sources": []}, set())[0]}["CVE-2026-34038"],
           title="Coolify, " + "a very long description of the flaw " * 8)
_cp = _cpage(_c1, [E_CRIT])
assert_in("a CVE page is headed by its id", "<h1>CVE-2026-34038</h1>", _cp)
assert_in("its long description waits in a fold", "<summary>Full description</summary>", _cp)
assert_in("a CVE page leads back to the list", '<nav class="crumbs" aria-label="Breadcrumb"><a href="../../vulnerabilities/">Vulnerabilities</a></nav>', _cp)
assert_match("a CVE page lights Vulnerabilities in the menu", r'class="subnav-link active" href="../../vulnerabilities/" aria-current="page"', _cp)
_eo = [_cp.find(x) for x in ('class="fstrip"', "<h2>Do now</h2>", 'id="findings"')]
assert_true("a CVE page starts with what to do", -1 not in _eo and _eo == sorted(_eo))
_cp = _cpage(dict(_c1, appearances=[]), [])
for _w in ("Not assessed here", "No fix on file", "No score on file"):
    assert_in(f"a CVE without a finding still says: {_w}", _w, _cp)
_pr = {"key": "product:acme-gateway", "type": "product", "title": "Acme Gateway", "appearances": []}
_round = mk_entry("round", title="Monthly round-up", affected_products=["Other", "Acme Gateway"], actions=["Patch other."])
_own = mk_entry("own", title="Acme Gateway flaw", affected_products=["Acme Gateway"], actions=["Patch Acme."])
assert_eq("a product page takes tasks only from findings about the product",
          ["Patch other." in build.render_entity_intel(_pr, [_round, _own], prefix=""),
           "Patch Acme." in build.render_entity_intel(_pr, [_round, _own], prefix="")], [False, True])
assert_in("a guidance line names the finding it comes from", '<p class="from muted">From <a href="../../entries/', _unc_main)
_many_e = [mk_entry(f"m{i}", ts=f"2026-07-0{i}T04:00:00Z", entities=["actor:many"]) for i in range(1, 10)]
_mh = build.render_entity_findings({"key": "actor:many", "type": "actor", "title": "Many", "appearances": []},
                                   _many_e, prefix="../../", empty_text="None.")
assert_eq("every finding renders once, the last changed first, the older ones folded",
          (_mh.count("<article"), _mh.index("Headline m9") < _mh.index("3 older findings") < _mh.index("Headline m3")), (9, True))
assert_match("rows on an entity page carry the watch and chip attributes",
             r'class="finding row row--new"[^>]* data-entities="actor:many"', _mh)
assert_in("an entity without a finding says so", "None.", build.render_entity_findings(
    {"key": "actor:x", "type": "actor", "title": "X", "appearances": []}, [], prefix="", empty_text="None."))
if build.ATTACK_TECHNIQUES:
    assert_in("ATT&CK profile stands open on an actor page",
              '<details class="ops-section atk-details" id="attack" open>', _unc_main)
assert_not_in("mention entry's technique stays off the page",
              "T1566", _unc_main.split('id="attack"')[0])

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
assert_in("the Sources row leaves the CVE record out", '<a href="#sources">1</a>', _rp)
assert_in("and so does the count of the source fold", 'Sources <span class="muted">1</span>', _rp)
assert_in("the list keeps the link, its number and its mark",
          f'<li value="2"><a href="{_REC}" target="_blank" rel="noopener noreferrer">Acme</a> '
          f'<span class="muted">{_MARK}, 2026-07-03</span></li>', _rp)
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
assert_in("its cited sources are counted without it", '>All cited sources <span class="verif-count">(1)</span>', _rc)
_rc_li = next(x for x in _rc.split('<li class="cite">') if _REC in x and "cite-link" in x)
assert_in("and list it with its mark", f'<span class="badge">{_MARK}</span>', _rc_li)
assert_not_in("never as primary", ">primary<", _rc_li)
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
    for _retired in build.UMAMI_RETIRED_HOSTS:
        assert_not_in(f"retired host {_retired} absent from CSP", _retired, build.CSP_META)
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
assert_eq(
    "a final NEEDS_FIXES below the cap is labelled residuals, at the cap cap-breach",
    (">residuals<" in build._ops_final_needs_fixes_pill({"n": 3}),
     ">cap-breach<" in build._ops_final_needs_fixes_pill({"n": 8}),
     ">residuals<" in build._ops_final_needs_fixes_pill({"n": "?"})),
    (True, True, True),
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
    ("Routine incident headline" in _days_html, "No new finding, 1 update to earlier ones" in _days_html,
     "Nothing new passed" in _days_html),
    (True, True, False),
)
assert_eq(
    "the single-source family folds into one badge, other statuses keep their own",
    (build.verification_flag_badges(["single-source", "single-source-national-cert"]).count("<span"),
     "incl. single-source" in build.verification_flag_badges(["single-source-victim"]),
     build.verification_flag_badges(["single-source", "contradicted"]).count("<span")),
    (1, True, 2),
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
    "the sources-changed panel tables the real edit and folds the bookkeeping into one line",
    (_sc_html.count("<tr><td"), "Fetch-state bookkeeping only" in _sc_html, "on 2 sources" in _sc_html),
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
assert_eq(
    "default favicon data-URI is byte-exact",
    branding_config.default_favicon_href(_shipped),
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' "
    "viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' "
    "fill='%23e85d75'/%3E%3Ctext x='50%25' y='52%25' text-anchor='middle' "
    "dominant-baseline='middle' font-family='ui-monospace,monospace' "
    "font-size='15' font-weight='700' fill='%230e1116'%3ECTI%3C/text%3E%3C/svg%3E",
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
    # the two light-theme selector shapes styles.css uses.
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
# NATO Admiralty classification + source-reliability rendering
# ---------------------------------------------------------------------
print("== admiralty classification + reliability badges ==")
# Source-reliability letters map to badge severity (A/B high, C med, D–F low);
# legacy HIGH/MEDIUM/LOW still tolerated on historical data.
assert_true("reliability A → high", "badge--high" in build.reliability_badge("A"))
assert_true("reliability B → high", "badge--high" in build.reliability_badge("B"))
assert_true("reliability C → med", "badge--med" in build.reliability_badge("C"))
assert_true("reliability E → low", "badge--low" in build.reliability_badge("E"))
assert_true("legacy HIGH → high", "badge--high" in build.reliability_badge("HIGH"))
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
assert_in("the rating stands on the feed row",
          "<span>B2 ", build.render_facts_line(E_CLS))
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
_assess = build.render_detail_assessment(E_CLS)
assert_in("assessment names the scheme",
          build.CLASSIFICATION_SCHEME_NAME.split()[0], _assess)
assert_in("assessment spells out source reliability", "Source reliability", _assess)
assert_in("assessment spells out info credibility", "Info credibility", _assess)
assert_in("assessment carries verification", "Verification", _assess)
assert_in("assessment carries confidence", "Confidence", _assess)
_assess_tri = build.render_detail_assessment(E_TRI)
assert_in("triage assessment carries the rating", "act-now", _assess_tri)
assert_in("triage assessment carries the rationale", "Exploited, exposed fleet.", _assess_tri)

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
    assert_eq("no window layer without a mapped entry",
              build.window_navigator_layers([], {}, ref=datetime(2026, 7, 9, tzinfo=timezone.utc)), [])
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
                 r'class="atk-cell h1" href="#T1190" data-tid="T1190" data-n="1" data-all="2"', _page_30)
    assert_match("the evidence is named by headline and date",
                 r'<li><a href="\.\./entries/2026-07-08/w-new/">Headline w-new</a> <span class="muted">2026-07-08</span>', _page_30)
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
    assert_in("rail chip carries the technique id", ">T1190</span>", _atk_page)
    assert_in("rail chip resolves the technique name",
              build.attack_technique_label("T1190"), _atk_page)
    assert_in("rail chip includes prose-derived ids", ">T1059</span>", _atk_page)
    assert_in("rail chip pivots into the overlap matrix",
              'href="../../../attack/#T1190"', _atk_page)
    assert_in("record group links the entry's STIX bundle",
              'href="stix.json" type="application/json" download', _atk_page)
    assert_in("rail links the entry's Navigator layer",
              'class="erail-dl" href="attack-layer.json" download', _atk_page)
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
    assert_not_in("an unmapped entry has no ATT&CK rail group", ">ATT&amp;CK techniques</h3>",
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
          stix_model.cve_vulnerability("CVE-2026-1", ns=uuid.uuid5(uuid.NAMESPACE_URL, "x"),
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
    extension_schema_url="https://ctipilot.ch/stix/extension-schema.json",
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
    extension_schema_url="https://ctipilot.ch/stix/extension-schema.json",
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
    extension_schema_url="https://ctipilot.ch/stix/extension-schema.json",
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
assert_in("source-health: content-fix group", "Reachable, but not returning usable content", _sh_html)
assert_in("source-health: stale group", "Returning content, but nothing recent", _sh_html)
assert_in("source-health: evidence line", "content: stale · 9,000 chars · newest 2025-11-07 (326 d)", _sh_html)
assert_not_in("source-health: healthy source omitted", ">ok-src<", _sh_html)
_sh_ok = {"last_updated": "x", "latest": {"ok-src": _sh["latest"]["ok-src"]}}
assert_in("source-health: all-clear wording", "returning relevant, current content",
          build._ops_render_source_health(_sh_ok))
# v4.18: a webfetch-only source is listed as handled, never floated as a problem.
_sh_wf = {"last_updated": "x", "latest": {
    "ok-src": _sh["latest"]["ok-src"],
    "wf-src": {"id": "wf-src", "status": "active", "fetch_method": "webfetch", "class": "bridge-blocked",
               "action": "none", "content_verdict": "webfetch-only"}}}
_sh_wf_html = build._ops_render_source_health(_sh_wf)
assert_in("source-health: webfetch-only note", "Read only through the agent-side", _sh_wf_html)
assert_in("source-health: webfetch-only all-clear", "1 through WebFetch", _sh_wf_html)
assert_not_in("source-health: webfetch-only not a problem", "Reachable, but not returning usable content", _sh_wf_html)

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
_rl_note = build.render_run_note(_rl_run, prefix="../../")
assert_match("repo-link: run note routes the audit report to GitHub",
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
assert_not_in("daily feed leaves the run notes on the day page", "Run notes body.", _df_xml2)
assert_in("daily feed names its provenance and links the day page",
          'AI-generated by 1 pipeline run, no human review. Each run\'s verification and coverage '
          'notes are on the <a href="https://x.example/daily/2026-07-02/">day page</a>.', _df_xml2)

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
assert_eq("rail chip: score with the note as tooltip",
          build._cvss_chip("9.8 (CVSS 3.1)", "x"), ['<span class="mono x" title="9.8 (CVSS 3.1)">CVSS 9.8</span>'])
assert_eq("rail chip: n/a renders nothing", build._cvss_chip("n/a", "x"), [])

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
assert_in("a run without a record is still named", ">2026-07-03T0412Z-intel</span>", _rp2)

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
assert_match("CVE page: the facts link the list, and the list stands after the tasks", r'(?s)href="#by-finding".*<h2>Do now</h2>.*id="by-finding".*id="findings"',
             build.render_entity_page(_cve_ent, matching_entries=[_PHP, _todo], entries_by_id={e["id"]: e for e in (_PHP, _todo)}, registry={},
                                      site_url="https://x.example/", cachebust="t", prefix="../../", canonical="https://x.example/entities/CVE-2026-7/"))
assert_eq("CVE page: a CVE with one statement has no list", build.render_cve_by_finding([], prefix="../../"), "")
assert_in("CVE page: a finding without a fix says so", "None stated",
          build.render_cve_by_finding(build.cve_facts("CVE-2026-7", [_PHP, _nofix])["by_entry"], prefix="../../"))
_long = build.render_cve_by_finding([dict(_multi["by_entry"][0], entry_id=f"2026-06-01/e{i}", products=[f"Product {i}"]) for i in range(9)], prefix="../../")
assert_eq("CVE page: a long list folds, and the fold names what it holds",
          (_long.split("<details", 1)[0].count('href="../../entries/'), _long.count('href="../../entries/'),
           "Product 8" in re.search(r'<details class="fold[^>]*><summary>(.*?)</summary>', _long).group(1)), (build.CVE_FINDINGS_OPEN, 9, True))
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
assert_eq("rail chip names the version", build._cvss_chip("9.3", "x", "4.0"), ['<span class="mono x">CVSS 4.0: 9.3</span>'])
assert_in("rail card names it", "CVSS 4.0: 9.3", build.render_entry_rail(_V4, prefix="../../../", registry={}, entries_by_id={}))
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

print("== landing action items + 7-day open criticals ==")
E_CRIT_OLD = mk_entry(
    "weekend-critical", day="2026-06-29", ts="2026-06-29T09:00:00Z", priority="critical",
    immediate_action={"title": "Isolate the weekend appliance", "action": "Pull it off the network."},
)
E_CRIT_STALE = mk_entry("stale-critical", day="2026-06-20", ts="2026-06-20T09:00:00Z",
                        priority="critical")
assert_eq("open_criticals: the 7-day alerts window",
          sorted(e["id"] for e in build.open_criticals([E_CRIT, E_CRIT_OLD, E_CRIT_STALE, E_HIGH], REF_TS)),
          sorted([E_CRIT["id"], E_CRIT_OLD["id"]]))
_land = _landing([E_CRIT, E_HIGH, E_CRIT_OLD, E_CRIT_STALE])
assert_not_in("the feed follows the reading window (a 4-day-old critical stays out)", "Isolate the weekend appliance", _land)
assert_not_in("a critical older than 7 days stays out", "entries/2026-06-20/stale-critical/", _land)
assert_in("the Tasks tab has its panel", 'id="action-items"', _land)
assert_match("the tab counts the tasks", r"Tasks <span data-window-act>1</span>", _land)
assert_in("landing task text", "Patch Coolify to", _land)
assert_true("the tasks sit below the feed",
            _land.index('data-action-items') > _land.index("data-brief-timeline>"))
assert_in("the checklist copy button waits for the script", 'data-copy-actions hidden>Copy as checklist</button>', _land)
_brief_js = (ROOT / "site" / "assets" / "js" / "brief.js").read_text(encoding="utf-8")
assert_in("tasks keep done marks in this browser", "var DONE_KEY = 'cti-actions-done';", _brief_js)
assert_in("a done task copies as a ticked checklist item", "'- [x] ' : '- [ ] '", _brief_js)
assert_in("the landing reads the slim timeline payload", '"briefbook_url": "data/timeline.json"', _land)
assert_in("the landing names its keyboard shortcuts", 'Keys: <kbd>j</kbd>', _land)
_script = lambda n: (ROOT / "site" / "assets" / "js" / f"{n}.js").read_text(encoding="utf-8")  # noqa: E731
_css_src = (ROOT / "site" / "assets" / "css" / "styles.css").read_text(encoding="utf-8")
assert_eq("every font size comes from the type scale",
          [m for m in re.findall(r"font-size:\s*([^;}\n]+)|(?<![-\w])font:\s*(?:\d{3} )?([\d.]+(?:px|rem|em)[^;}\n]*)", _css_src)
           if not re.match(r"var\(--fs-|max\(var\(--fs-12\)|0\.8em$|11pt$|inherit", m[0] or m[1])], [])
for _hook in re.findall(r"data-(?:window|action|order|view|brief|copy|tab)[a-z-]*", _land):
    if _hook not in ("data-action-empty",):
        assert_true(f"a script knows the hook {_hook}", _hook in _brief_js + _script("app") or _hook.startswith("data-window-"))
_land_none = _landing([E_HIGH])
assert_not_in("no task in the window: the note shows", "data-action-empty hidden", _land_none)
assert_in("and the empty list is there for a wider window", '<ul class="action-list" data-action-list></ul>', _land_none)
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
    _win_src = _brief_js[_brief_js.index("var lens = cfg.lens_regions"):_brief_js.index("// The reader's own marks go")]
    _par = _ORD_ALL + [F_NEW, F_NEWUP, F_CHG, F_QUIET, F_CORR, F_CORR_T, F_INT, F_OLD, E_CRIT, E_OLD,
                       _t("home-old", "2026-07-03T01:00:00Z", ["switzerland"]), _t("away-new", "2026-07-03T05:00:00Z", ["global"])]
    _tl = build.briefbook_timeline(build_briefbook(_par, _ORD_RUNS, ref_ts=REF_TS, prefix="../"), {e["id"]: e for e in _par})
    for _hrs in (12, 24, 168, 720):
        _js = ("var cfg=" + json.dumps({"lens_label": build._lens_label(), "lens_regions": list(build.ORG_LENS_REGIONS), "priority_rank": build.PRIORITY_RANK})
               + ",data=" + json.dumps(_tl) + f",refTs=new Date('2026-07-03T12:00:00Z'),passesFilter=function(){{return true;}};"
               + _win_src + f"var w=feedWindow(new Date(refTs-{_hrs}*36e5)),o=function(x){{return [x.e.id,x.st.state,x.st.html];}};"
               "console.log(JSON.stringify([w.rows.map(o),w.quiet.map(o)]));")
        _out = subprocess.run([_node, "-e", _js], capture_output=True, text=True)
        _want = [[[e["id"], st, build.render_feed_row(e, st, prefix="../", rec=r, change=c)]
                  for e, st, r, c in part]
                 for part in build.feed_window(_par, REF_TS - timedelta(hours=_hrs), REF_TS)]
        _got = json.loads(_out.stdout or "null") or _out.stderr
        assert_eq(f"brief.js shows the server's rows, {_hrs} h", _got == _want or _got, True)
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
    "2026-07-03", [E_HIGH], [RUN], entries_by_id={}, site_url="https://x.example/", cachebust="t",
    prefix="../../", canonical="https://x.example/daily/2026-07-03/",
    updated_entries=[E_RAISED, E_BODY_ONLY])
assert_in("the day's tasks carry the entry raised to critical that day", "Rotate the exposed signing key", _dp)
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
assert_eq("entity last covered: a correction after publication moves it",
          (_c7["first_covered"], _c7["last_covered"]), ("2026-06-20", _LC_CORR[:10]))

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
assert_in("cost table shows the estimate", "<strong>$34.77</strong>", _ct)
assert_in("cost table names the costliest sub-agent", "S1 <span class=\"muted\">$6.99</span>", _ct)
assert_in("cost table shows the verifier load", "<td class=\"num\">4</td><td>14 truth · 6 editorial</td>", _ct)
assert_in("cost table states the median", "<strong>$34.77</strong>. Estimated", _ct)
assert_not_in("a run without usage has no row", "2026-12-06T0355Z-intel", _ct)
assert_in("no usage at all says so", "No fire has measured usage yet",
          build.render_ops_cost_table(_cost_runs, {}, prefix="../"))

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
assert_in("outage: the filter has a chip for it", 'data-fk="kind" data-fv="outage">Outage<', build.render_filter_bar([E_OUTAGE]))
_o_page = render_entry_page(E_OUTAGE, entries_by_id={}, registry={}, runs_by_id={}, day_pages=set(), site_url="https://x.example/",
                            cachebust="t", prefix="../../../", canonical=f'https://x.example/entries/{E_OUTAGE["id"]}/')
assert_in("outage: the finding page names the kind", "<span>outage</span>", _o_page)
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
assert_in("hunt page shows the Detection line", '<div class="ln"><h4>Detect</h4>', _h_page)
assert_in("hunt page shows the Triage line", '<div class="ln"><h4>Rule out</h4>', _h_page)
assert_in("hunt page opens critical and high", '<details class="hunt-group" id="critical" open>', _h_page)
assert_in("hunt page folds the rest", '<details class="hunt-group" id="notable">', build.render_hunt_page(
    build.build_hunts([mk_entry("hunt-n", day="2026-07-01", ts="2026-07-01T04:00:00Z", body=_h_hi_old["body"])],
                      ref_ts=datetime(2026, 7, 3, tzinfo=timezone.utc), site_url="https://x.example/"),
    {}, site_url="https://x.example/", cachebust="t", prefix="../", canonical="https://x.example/hunt/"))
assert_in("hunt page links the entry", 'href="../entries/2026-07-01/hunt-hi-old/"', _h_page)
assert_in("hunt page links the JSON twin", 'href="../data/hunts.json"', _h_page)
assert_in("hunt page carries its filter bar, hidden until app.js wires it",
          '<div class="toolbar hunt-filter" data-hunt-filter hidden>', _h_page)
assert_in("hunt item carries its watch keys for the watched badge",
          'data-entities="' + " ".join(build.entry_watch_keys(_h_hi_old)), _h_page)
assert_in("hunt page marks its nav link active", 'href="../hunt/" aria-current="page"', _h_page)
assert_in("hunt backlog is in the subnav", 'href="../hunt/"', build._subnav_html("../", ""))
assert_in("hunt backlog is in the mobile drawer", 'href="../hunt/"', build._more_menu_links("../", "hunt"))
assert_not_in("hunt page carries no semicolon in its own copy",
              "; ", _h_page[_h_page.index("<h1>Hunt backlog"):_h_page.index('id="critical"')])
_exp_intel = build.render_entity_intel({"key": "actor:unc9999", "type": "actor", "title": "UNC9999"},
                                       [_exp_entry], prefix="../../")
assert_match("the entity page says who is affected first", r'ln--exposure"><h2>Affected</h2>.*ln--detection"><h2>Detect</h2>', _exp_intel)
_exp_only = mk_entry("exposure-only", body="Body.\n\n**Exposure:** only the exposure line here.")
assert_in("an entry with only an Exposure line still guides on the entity page",
          "Only the exposure line here.",
          build.render_entity_intel({"key": "x", "type": "actor", "title": "X"}, [_exp_only], prefix=""))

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
# `publish` is a key of an older profile. Nothing reads it.
_TM_SURFACE = {
    "reviewed": "2026-06-11", "publish": False,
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


_tm_plain = _tm_map()
_tm_html = _tm_page(_tm_plain)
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
assert_in("the here count stands apart, with the sector share", "2 (1 in sector)", _tm_html)
assert_in("a row says how many entries state no access vector", "1 of 2 state none", _tm_html)
assert_in("the page says what it does not know", "1 of 1 public incident ", _tm_html)
assert_in("the page prints the off-map share", "3 of 3 (100 %) new findings", _tm_html)
assert_in("the page says it ranks and never filters", "ranks and never filters", _tm_html)
assert_in("the page says nothing is scanned", "Nothing is scanned", _tm_html)
assert_in("the page says no surface is configured", "No attack surface is configured", _tm_html)
assert_in("and how an organization fills it", "<code>attack_surface</code> in <code>config/org-profile.yaml</code>", _tm_html)
assert_in("the page says what an exclusion is for and where it goes", "<code>scope_exclusions</code> in", _tm_html)
assert_in("threat model page links the JSON twin", 'href="../data/threat-model.json"', _tm_html)
assert_in("threat model page marks its nav link active", 'href="../threat-model/" aria-current="page"', _tm_html)
assert_in("threat model is in the mobile drawer", 'href="../threat-model/"', build._more_menu_links("../", "hunt"))
assert_in("threat model is a landing pivot", 'href="threat-model/"', _land)
assert_in("threat model is on the feeds page", "data/threat-model.json",
          build.render_feeds_page(site_url="https://x.example/", cachebust="t", prefix="../",
                                  canonical="https://x.example/feeds/"))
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
          {"configured": True, "items": 3, **{k: v for k, v in _TM_SURFACE.items() if k != "publish"}})
assert_eq("and the exclusions with their reasons", _tm_org["exclusions"][0]["reason"], "None in the estate")
for _w in ("Zebragate", "Zebravendor", "zebranotes", "Quokka Hosting", "quokkarelation", "llamaportal", "2026-06-11",
           "internet-facing", "high criticality", "Network edge", "Depends on Identity and access",
           "<b>Mainframes</b>: no entry", "None in the estate", "Example Mainframe OS"):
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
assert_in("the page compares with the snapshot", "Since audit 2026-06-21", _tm_snap_html)
assert_in("the page shows an active pin with its reason", "Seen at a peer", _tm_snap_html)
assert_in("a pin's entry id links the entry", '<a href="../entries/2026-06-29/tm-kit/">2026-06-29/tm-kit</a>', _tm_snap_html)
assert_not_in("without a snapshot there is no such column", "Since audit", _tm_html)

_tm_hit = _tm_plain["landscape"]["hit_rate"]
assert_eq("hit rate counts critical, high and home incidents, and the others beside them",
          (_tm_hit["targets"], _tm_hit["others"], _tm_hit["weeks"]), (1, 2, 4))
assert_in("the page shows the hit rate with its others share", "Of all other findings it carried 0 of 2 (0 %)", _tm_html)
assert_in("every row says its confidence", '<th scope="col">Confidence</th>', _tm_html)
assert_in("the method says what weights a vote",
          "The home region multiplies a vote by 2, the organization's sector by 1.5", _tm_html)

print("== threat model: records ==")
# The public example ships none. Every part then says what it is for and how a
# record gets there.
for _id, _noun, _dir in (("requirements", "requirement", "requirements"), ("events", "event", "events"),
                         ("scenarios", "scenario", "scenarios")):
    _sec = _tm_html[_tm_html.index(f'id="{_id}"'):]
    _sec = _sec[:_sec.index("</section>")]
    assert_in(f"without a record, {_id} says so", f"No {_noun} yet.", _sec)
    assert_in(f"without a record, {_id} says where one goes", f"<code>threat-model/{_dir}/</code>", _sec)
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
publish: false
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
publish: false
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
publish: false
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
assert_eq("every valid record is loaded, a legacy publish: false changes nothing",
          sorted(r["id"] for r in _recs), sorted(Path(n).stem for n in _TR_FILES if "broken" not in n))
assert_in("an invalid record is announced", "SCN-broken.md", _err.getvalue())

_TR_NOW = build.parse_ts("2026-07-01T04:00:00Z")
_tm_old_entries = _TM_ENTRIES
_TM_ENTRIES = [dict(e, requirements=["PIR-001"]) if e["slug"] == "tm-kit" else e for e in _TM_ENTRIES]
_tr = _tm_map(records=_recs, now=_TR_NOW)
_tr_html = _tm_page(_tr)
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
          'From <time class="nowrap" datetime="2026-10-22">2026-10-22</time>, when its lead window opens:</p>'
          '<ul class="tm-list"><li>Book the extra shift.</li>', _tr_html)
assert_eq("a live event's actions carry no such date", _tr_html.count("when its lead window opens"), 1)
assert_eq("the JSON holds them with their lead_start",
          [(r["actions"], r["lead_start"], r["live"]) for r in _tr["events"] if r["id"] == "EVT-2026-later"],
          [(["Book the extra shift."], "2026-10-22", False)])
assert_in("an ended event's actions are past tense", "<dt>Was to do</dt><dd><ul class=\"tm-list\"><li>Staff the stand.</li>",
          _tr_html)
assert_eq("a record shows whatever a legacy publish key says",
          [w for w in ("Numbat question", "Numbat office", "Numbat move", "numbatware moves.", "Numbat scenario", "numbatloss",
                       "Our Zebragate falls") if w not in _tr_html or w not in json.dumps(_tr)], [])
assert_not_in("the key itself is not exported", '"publish"', json.dumps(_tr))
assert_in("a scenario names its service and supplier", 'llamaportal</span><span class="echip">Quokka Hosting', _tr_html)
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
    r"<b>Replaced on .*?2026-06-30</time></b>, because: The entry names another gateway\..*?<s>WRONGCLAIM about it\.</s>", _hist))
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
assert_in("an id without a record still shows", ">RFI-2026-009</span>",
          render_entry_page(E_CRIT, requirements=[{"id": "RFI-2026-009"}], **_rq_kw))
assert_not_in("an entry that answers none has no such group", ">Answers</h3>", render_entry_page(E_CRIT, **_rq_kw))
_rq_tax = content_model.parse_taxonomy()
assert_eq("requirement ids validate", [content_model.validate_entry(dict(E_CRIT, requirements=v), _rq_tax) for v in
                                       (["PIR-001", "RFI-2026-001"], [], None)], [content_model.validate_entry(E_CRIT, _rq_tax)] * 3)
assert_true("a malformed requirement id is an error",
            all(any("requirement" in x for x in content_model.validate_entry(dict(E_CRIT, requirements=v), _rq_tax))
                for v in (["PIR-1"], ["SCN-edge"], "PIR-001")))

print("== the rows and leads (/vulnerabilities/, data/cve-stream.json) ==")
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
assert_eq("the data file keeps every lead of the state file, in its order",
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
assert_eq("the data file keeps the record's words", _stl[_R1, "L11"]["vendor"], _ST_ODD)
assert_not_in("the reader's place in the sources is not published", "zebracursor", json.dumps(_st))


def _st_page(state, adv=None):
    """The deprecated data file and the page of a state file without rows."""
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
for _what, _text in (("page", _h2), ("data file", json.dumps(_p2, sort_keys=True))):
    assert_eq(f"no key-shaped string reaches the {_what}", scan_for_secrets(_text), [])
    assert_in(f"the {_what} says that something was removed", "[removed]", _text)
assert_eq("a text without one is unchanged", build.mask_secrets("a high-risk-" + "a" * 40 + " finding"), "a high-risk-" + "a" * 40 + " finding")
_st0, _st0h = _st_page(None)
assert_in("without a state file the page says so", "No fire has read the public records yet", _st0h)
assert_not_in("and shows no advisories section", "Computed advisories", _st0h)
assert_eq("the data file then has the same top-level fields and no leads", (set(_st0) == set(_st), _st0["leads"], _st0["status"]), (True, [], "not-read"))
with tempfile.TemporaryDirectory() as _td:
    _sp = Path(_td)
    assert_eq("no file is no state", cve_stream.load(_sp / "x.json"), None)
    (_sp / "x.json").write_text("{broken", encoding="utf-8")
    with contextlib.redirect_stderr(io.StringIO()) as _er:
        assert_eq("a broken file does not stop the build", cve_stream.load(_sp / "x.json"), {"status": "unreadable"})
    assert_in("and is announced", "x.json", _er.getvalue())
_stub = build.render_redirect_page("/vulnerabilities/", title="Moved", site_url="https://x.example/", cachebust="t", keep_query="../assets/js/vulns.js?v=t")
assert_eq("an old address goes on without a script, and with one keeps query and fragment", (
    'content="0; url=/vulnerabilities/"' in _stub, '<script src="../assets/js/vulns.js?v=t" data-moved="vulnerabilities/"></script>' in _stub), (True, True))

_pages = subprocess.run([sys.executable, str(ROOT / "site" / "test_cve_pages.py")], capture_output=True, text=True)
assert_eq("site/test_cve_pages.py passes", (_pages.returncode, _pages.stdout[-900:] if _pages.returncode else ""), (0, ""))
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
_css9 = (ROOT / "site" / "assets" / "css" / "styles.css").read_text(encoding="utf-8")
assert_eq("the open filter panel has no height limit", re.findall(r"\.filterbar[^{}]*\{[^}]*(?:max-height|overflow)[^}]*\}", _css9), [])
assert_eq("a table leaves its scroll box only inside a width query", re.findall(r"^\.data-wrap:has[^\n]*visible", _css9, re.M), [])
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
        '  - key: "actor:newfox"\n    name: "NewFox"\n    type: actor\n    summary: "An actor."\n    aliases: []\n', encoding="utf-8")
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
              "regions": [_home["home_region"]], "sectors": _home["sectors"][:1]}
    (_r / "entries" / "2026-06-30" / "full-incident.md").write_text(
        content_model.compose_frontmatter_doc(_near, "Files were encrypted."), encoding="utf-8")
    _p = _r / "runs" / "2026-07-01" / "2026-07-01T0400Z-intel.md"
    _p.parent.mkdir(parents=True)
    _p.write_text(content_model.compose_frontmatter_doc(
        {"schema": 1, "run_id": "2026-07-01T0400Z-intel", "kind": "intel", "started": "2026-07-01T04:00:00Z",
         "completed": "2026-07-01T05:00:00Z", "model": "Claude"}, "Swept for SCN-numbat."), encoding="utf-8")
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
                                                _row("GHSA-aaaa-bbbb-cccc", src=["github"]), _row("CVE-2099-88003", pub="2026-06-20"), _row("CVE-2099-88002", vendor=f"V {_SECRET_SAMPLES[next(iter(_SECRET_SAMPLES))]}")])
    with (_r / "state" / "cves" / "2026" / "2026-12-01.jsonl").open("a", encoding="utf-8") as _fh:
        _fh.write("{broken\n")
    (_r / "state" / "cves_seen.json").write_text(json.dumps({"cves": [{"id": "CVE-2023-34362", "title": "An older flaw", "first_seen": "2026-06-30", "last_seen": "2026-06-30"}]}), encoding="utf-8")
    (_r / "state" / "vuln" / "advisories.json").write_text(json.dumps(_adv), encoding="utf-8")
    # A made-up profile: the live one holds whatever its organization filled in.
    _prof = (ROOT / "tools" / "fixtures" / "filled-profile.yaml").read_text(encoding="utf-8")
    _at = _prof.index("\nattack_surface:\n")
    _prof = _prof[:_at] + """
attack_surface:
  reviewed: "2026-06-11"
  publish: false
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
    _env = {k: v for k, v in os.environ.items() if k not in ("GITHUB_REPO", "BRANDING_YAML", "SITE_URL")}
    _res = subprocess.run([sys.executable, str(_r / "site" / "build.py")], capture_output=True, text=True, env=_env)
    assert_eq("the small repository builds", (_res.returncode, _res.stderr[-600:] if _res.returncode else ""), (0, ""))
    _site = _r / "site" / "_site"
    assert_match("the build prints its size and file count", r"(?m)^site size: \d+\.\d MiB in \d+ files$", _res.stdout)
    _files = {p.relative_to(_site).as_posix(): p.read_text(encoding="utf-8", errors="replace")
              for p in _site.rglob("*") if p.is_file()} if _site.is_dir() else {}
    assert_true("it wrote the page and its JSON",
                {"threat-model/index.html", "data/threat-model.json", "threat-map/index.html"} <= set(_files))
    assert_not_in("neither the layer nor an unknown block costs the build its attack surface",
                  "attack surface not read", _res.stderr)
    _shapes = {f"{n[5:-5]}:{p}": rows for n, t in _files.items() if re.fullmatch(r"data/(vulns/)?[\w-]+\.json", n)
               for p, rows in data_shapes(json.loads(t)).items()}
    _want = json.loads((ROOT / "site" / "data_keys.json").read_text(encoding="utf-8"))
    assert_eq("no record of a data/*.json file lost a key of site/data_keys.json",
              [(p, k) for p, keys in _want.items() for k in keys.split()
               if p != "site:github" and any(k not in r for r in _shapes.get(p, []))], [])  # no GitHub here
    assert_eq("and the small repository has a record of every type", sorted(set(_want) - set(_shapes)), [])
    _vp, _vd = _files.get("vulnerabilities/index.html", ""), {n: json.loads(t) for n, t in _files.items() if n.startswith("data/vulns/")}
    assert_true("the build writes the page of the vulnerabilities and its parts", _vp and {"data/vulns/index.json", "data/vulns/decided.json", "data/vulns/on-file.json",
                "data/vulns/older.json", "data/vulns/day/2026-12-01.json", "data/cve-stream.json"} <= set(_files))
    assert_eq("both old addresses lead there, out of the sitemap", [(o, f'url=/vulnerabilities/"' in _files.get(f"{o}/index.html", ""), f"/{o}/<" in _files.get("sitemap.xml", "")) for o in ("cves", "stream")],
              [("cves", True, False), ("stream", True, False)])
    assert_in("and the page is in it", "/vulnerabilities/<", _files.get("sitemap.xml", ""))
    assert_eq("no page links an old address", [n for n, t in _files.items() if n.endswith(".html") and re.search(r'href="(?:\.\./)*(?:/)?(?:cves|stream)/"', t)], [])
    assert_eq("a tracked CVE has a row and no page", ("CVE-2099-88001" in _files["data/vulns/day/2026-12-01.json"], [n for n in _files if "CVE-2099-88001" in n]), (True, []))
    assert_eq("a damaged row file builds with a message, and the page says so", ("warning: state/cves: 1 files or lines" in _res.stderr, "Some rows on file could not be read" in _vp,
              [p["file"] for p in _vd["data/vulns/index.json"]["parts"] if p["damaged"]]), (True, True, ["day/2026-12-01.json"]))
    assert_eq("every part is under 4 MiB and listed", ([n for n in _vd if len(_files[n].encode()) >= 4 << 20],
              {f'data/vulns/{p["file"]}' for p in _vd["data/vulns/index.json"]["parts"]} ^ set(_vd)), ([], {"data/vulns/index.json"}))
    _r38 = next(x for x in _vd["data/vulns/decided.json"]["rows"] if x["id"] == "CVE-2026-34038")
    assert_eq("the row of a covered CVE has its entry, its page, whose score it is and who says exploited, with the KEV day",
              (_r38["status"], _r38["entry"][0], _r38["page"], _r38["score"], _r38["exploited"]), ("entry", "2026-06-30/full-gateway", True, [9.4, "4.0", "cna"], {"by": ["kev", "euvd"], "since": "2021-11-03"}))
    assert_in("its headline is linked on the built page", 'href="../entries/2026-06-30/full-gateway/"', _vp)
    assert_eq("no key-shaped string of the state files is in the site", [n for n in ("vulnerabilities/index.html", "data/cve-stream.json", *_vd)
                                                                         if any(x in _files.get(n, "") for x in _SECRET_SAMPLES.values())], [])
    assert_in("the built page shows the computed advisory", "Zebramail", _vp)
    for _w in ("Example Portal", "Zebramail"):
        assert_in(f"the kept data file has {_w}", _w, _files.get("data/cve-stream.json", ""))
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
        'id="triage-history"', "Entry published", "Back as a lead", "Judged borderline and left out: no fix yet",
        'href="../../runs/2026-07-01T0400Z-intel/"', "<dt>Triage</dt>") if w not in _cov], [])
    assert_eq("a dropped CVE has a page with its reason, out of search engines and the sitemap", (
        "Did not meet the inclusion bar" in _only, 'content="noindex, follow"' in _only, "CVE-2099-20003" in _files.get("sitemap.xml", "")), (True, True, False))
    _cve_pages = {n.split("/")[1] for n in _files if re.fullmatch(r"entities/CVE-[\d-]+/index\.html", n)}
    assert_eq("every CVE with a page answers at /cves/<id>/ too, and no other", (
        {n.split("/")[1] for n in _files if re.fullmatch(r"cves/CVE-[\d-]+/index\.html", n)} ^ _cve_pages, "CVE-2099-20003" in _cve_pages,
        [c for c in _cve_pages if f'content="0; url=/entities/{c}/"' not in _files.get(f"cves/{c}/index.html", "")],
        "/cves/CVE-" in _files.get("sitemap.xml", "")), (set(), True, [], False))
    assert_true("that page stays small", 0 < len(_only.encode()) < 16_000)
    assert_eq("it is no entity record", [n for n in ("entities/index.html", "data/graph.json") if "CVE-2099-20003" in _files.get(n, "")]
              + [k for k in ("cves", "mentions") if "CVE-2099-20003" in json.loads(_files.get("data/cves.json", "{}")).get(k, {})], [])
    assert_true("search finds it", any(x["id"] == "CVE-2099-20003" and "not reviewed" in x["meta"] for x in json.loads(_files.get("data/search.json", "[]"))))
    assert_eq("the landing page lists open leads, below the findings and hidden with them", (
        "Leads, not reviewed" in _files.get("index.html", ""), 'id="leads" data-panel="findings"' in _files.get("index.html", ""),
        _files.get("index.html", "").find('id="leads"') > _files.get("index.html", "").find("data-window-end") > 0), (True, True, True))
    assert_in("cves.csv gained its columns at the end", ",latest_entry_url,state,came_back,kev_since,cvss_version\n", _files.get("data/cves.csv", ""))
    _cj = json.loads(_files.get("data/cves.json", "{}"))
    _kp = {c: _files.get(f"entities/{c}/index.html", "") for c in _KEV_IDS}
    _kp = {c: h for c, h in _kp.items() if "<dt>Exploited</dt>" in h}
    assert_true("the repository has listed CVEs of each kind", {"CVE-2099-20003", "CVE-2099-20005", "CVE-2026-34038", "CVE-2023-34362"} <= set(_kp) and "CVE-2023-34362" in _cj["mentions"])
    assert_eq("no page of a CVE in the stored KEV list prints a no", [c for c, h in _kp.items() if not re.search(
        r"<dt>Exploited</dt><dd>Yes, CISA KEV since 2021-11-03 <span class=\"muted tst-of\">computed from the catalogue, read 2026-07-02<", h)], [])
    _all = {x["id"]: x for n, d in _vd.items() for x in d.get("rows", [])}
    assert_eq("nor does its row", [c for c in _kp if "kev" not in _all[c].get("exploited", {}).get("by", []) or _all[c]["exploited"]["since"] != "2021-11-03"], [])
    assert_eq("the KEV day has its own field, for every CVE on file", (
        {r["kev_since"] for c, r in _cj["cves"].items() if c in _KEV_IDS}, _cj["kev_catalogue"]["listed"] == dict.fromkeys(_KEV_IDS, "2021-11-03")),
        ({"2021-11-03"}, True))
    assert_match("tasks come before the triage history of a published CVE", r'(?s)<dl class="fstrip">.*<h2>Do now</h2>.*id="triage-history".*id="findings"', _cov)
    assert_in("an entry a rule admitted says so", "Admitted by a rule for Example Gateway, not by triage",
              _files.get("entries/2026-06-30/full-gateway/index.html", ""))
    # The surface and three records carry a legacy `publish: false`.
    _shown = ("Zebragate", "Zebravendor", "zebranotes", "Quokka Hosting", "quokkarelation", "llamaportal",
              "No mainframe in the estate", *(Path(n).stem for n in _TR_FILES if "broken" not in n))
    for _n in ("threat-model/index.html", "data/threat-model.json"):
        assert_eq(f"{_n} shows the whole attack surface and every record",
                  [w for w in _shown if w not in _files.get(_n, "")], [])
    # Layout and filters in a real browser, where one is installed: what a text check cannot see.
    _node = shutil.which("node")
    _bc = subprocess.run([_node, str(ROOT / "site" / "browser_check.js"), str(_site)], capture_output=True, text=True) if _node else None
    if _bc is None or _bc.returncode == 77:
        print("  skip browser check: " + (_bc.stdout.strip() if _bc else "node is not installed"))
    else:
        assert_eq("site/browser_check.js passes on the small repository", (_bc.returncode, (_bc.stdout + _bc.stderr)[-1500:] if _bc.returncode else ""), (0, ""))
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
    assert_in("/threat-map/ redirects", "threat-model/", _files.get("threat-map/index.html", ""))
    assert_true("the redirect is not in the sitemap", "threat-map/" not in _files.get("sitemap.xml", "threat-map/"))
    assert_eq("without a GitHub repository no page allows a call to its API",
              [n for n, t in _files.items() if re.search(r"connect-src[^;\"]*github", t)], [])
    assert_eq("and no page links it", [n for n, t in _files.items() if n.endswith((".html", ".txt", ".json"))
                                       and not n.startswith("about/") and re.search(r"github\.com/[\"/]", t)], [])
    assert_eq("and no page asks for feedback there", [n for n, t in _files.items() if n.endswith(".html") and 'class="footer"' in t
                                                      and ("/issues/new" in t or "Give feedback" in t)], [])
    _llms, _base = _files.get("llms.txt", ""), json.loads(_files.get("data/site.json", "{}")).get("site_url") or build.DEFAULT_SITE_URL.rstrip("/") + "/"
    # An address with a placeholder (`<uuid>`, YYYY-MM-DD) is a pattern, no address.
    _urls = {u.rstrip(".,:;") for u in re.findall(re.escape(_base) + r"[^\s)\"`]*", _llms) if not re.search(r"<|YYYY", u)}
    assert_eq("every address in llms.txt that points into the site is a file the build wrote",
              sorted(u for u in _urls if (lambda f: f + "index.html" if not f or f.endswith("/") else f)(u[len(_base):]) not in _files
                     and not any(n.startswith("misp/") for n in _files if u == _base + "misp/")), [])
    assert_eq("llms.txt links the machine-readable sources", [x for x in (
        "feeds/", "stix/", "misp/manifest.json", "data/cves.csv", *(f"data/{n}.json" for n in ("actions", "alerts", "changes", "hunts", "threat-model")))
        if f"]({_base}{x})" not in _llms], [])
    assert_eq("robots.txt allows everything", _files.get("robots.txt", "").splitlines(),
              ["User-agent: *", "Allow: /", f"Sitemap: {_base}sitemap.xml"])
    assert_not_in("the header badge is gone", "github-link", _files.get("index.html", "github-link"))
    assert_eq("site.json names no repository", json.loads(_files.get("data/site.json", '{"github": 1}'))["github"], {})
    _adr = [p.stem for p in (_r / "docs" / "adr").glob("*.md") if p.stem != "README"]
    assert_eq("every decision record has a page", [s for s in _adr if f"about/docs/adr/{s}/index.html" not in _files], [])
    assert_true("the records' README is their index page, and the goals have a page",
                {"about/docs/adr/index.html", "about/docs/goals/index.html"} <= set(_files))
    assert_in("a moved document keeps its old address", "url=/about/docs/measurements/2026-12-02-cost-and-quality/",
              _files.get("about/docs/cost-and-quality-v4.26/index.html", ""))
    _dead = []
    for _n, _t in _files.items():
        if _n.startswith("about/docs/") and _n.endswith("index.html"):
            for _h in re.findall(r'<a href="(\.\.?/[^"#?]*|/[^"#?]*)', _t):
                _to = _h.lstrip("/") if _h.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(_n), _h))
                _to = "" if _to == "." else _to.strip("/")
                if _to not in _files and (f"{_to}/index.html" if _to else "index.html") not in _files:
                    _dead.append((_n, _h))
    assert_eq("every link of the documentation pages resolves", _dead[:5], [])
    assert_in("a repo file without a page goes to /about/", 'href="../about/"', _files.get("about/index.html", ""))

_doc_md = "# T\n\nBefore.\n\n| Zebragate | high |\n\nAfter.\n"
assert_in("an /about/ page shows an attack surface composed into a prompt", "Zebragate",
          build.render_static_doc(md_text=_doc_md, title="T", description="d", prefix="../../../", src_dir="prompts",
                                  canonical="https://x.example/about/prompts/cti-run/", site_url="https://x.example/",
                                  cachebust="t"))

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
_gh_env = os.environ.get("GITHUB_REPO")
for _repo in ("acme/brief", ""):
    os.environ["GITHUB_REPO"] = _repo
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
os.environ.pop("GITHUB_REPO")
if _gh_env is not None:
    os.environ["GITHUB_REPO"] = _gh_env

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
assert_true("open_criticals and briefbook agree on it",
            E_CORR_OLD["id"] in [e["id"] for e in build.open_criticals([E_CORR_OLD], REF_TS)])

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
assert_in("legacy caveat on the entry page", "Not re-verified", _b.render_legacy_callout(_LG))
assert_eq("no caveat on a verified entry", _b.render_legacy_callout({"id": "x"}), "")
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
    _sha, _cnt = _b.write_misp_feed([dict(_ME, entities=[])], {}, site_url="https://ctipilot.ch/")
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

# On a phone the tasks of a finding come before its facts.
print("== phone order ==")
_css = (ROOT / "site" / "assets" / "css" / "styles.css").read_text(encoding="utf-8")
assert_match("a finding with tasks reorders its blocks on a narrow screen",
             r"(?s)@media \(max-width: 720px\) \{\s*\.entry-layout:has\(\.edo\) \{ display: flex; flex-direction: column; \}", _css)
_dnh = build.render_entry_page(
    mk_entry("do-now", actions=["Patch now."], cves=[{"id": "CVE-2026-1", "cvss": "9.8"}]), entries_by_id={}, registry={}, runs_by_id={},
    day_pages=set(), site_url="https://x.example/", cachebust="t", prefix="../../../", canonical="https://x.example/e/")
assert_match("the blocks it orders are children of the two boxes it opens",
             r'(?s)<header class="ehead">.*<dl class="fstrip">.*</header>\s*<div class="entry-main">\s*<section class="edo"', _dnh)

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

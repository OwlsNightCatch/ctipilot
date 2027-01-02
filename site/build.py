#!/usr/bin/env python3
"""Build the static-site bundle for GitHub Pages (CTI pipeline v4 SSG).

Inputs (read-only · the v3 content model, see docs/pipeline.md):
    entries/YYYY-MM-DD/<slug>.md   per-finding entry files (via site/content_model.py)
    entities/registry.yaml         global entity registry
    runs/YYYY-MM-DD/<run-id>.md    per-run records (telemetry + verification notes)
    state/cves_seen.json           flat CVE index
    state/cve_history.jsonl        triage decisions on CVEs, one line each (optional, like
                                   state/cve_stream.json, state/cves/ and state/vuln/)
    config/product-names.yaml      CPE and package URL of products, for their pages
    state/source_health.json       source accessibility snapshots (optional)
    sources/sources.json           curated source list
    site/taxonomy.yaml             controlled vocabulary
    docs/*.md / prompts/*.md       rendered under /about/ (docs/README.md is the index
                                   of the repository, and /about/ lists the documents itself)

Outputs (written under site/_site/):
    /                              THE landing page IS the live rolling brief: default 24 h
                                   window server-rendered (assets/js/brief.js re-renders from
                                   data/briefbook.json) + knowledge-base pivots below the feed
    /changes/                      every changelog record store-wide, newest first
    /daily/                        completed-day index (archive), newest first
    /daily/YYYY-MM-DD/             one completed UTC day (canonical daily structure)
    /entries/YYYY-MM-DD/<slug>/    per-entry permalinks (badges, changelog sections,
                                   revision history, run link); each permalink also
                                   publishes its raw source at <permalink>index.md (advertised
                                   via <link rel="alternate" type="text/markdown">)
    /entities/ /entities/<key>/    unified entity pages (registry + CVE universe)
    /vulnerabilities/              every CVE the pipeline reads, its status and why (site/cve_stream.py),
                                   and an instance's computed advisories
    /entities/<CVE>/               also a small noindex page for a CVE that was only a lead or a drop
                                   (site/cve_history.py), with what was decided. A CVE that findings
                                   only name, a merged name and a name without a finding have no page:
                                   links lead to where they stand (entity_elsewhere)
    /sources/ /sources/<id>/       source catalogue + per-source pages
    /tags/<t>/ /regions/<r>/ /sectors/<s>/  per-tag / region / sector entry indexes
    /threat-model/                 the organization's threat model: requirements, events and scenarios
                                   (threat-model/) and the landscape (site/threat_landscape.py)
    /trends/                       entries-per-ISO-week cohort dashboard
    /ops/                          run telemetry dashboard (from runs/**)
    /runs/<run-id>/                per-run detail pages: full telemetry panel +
                                   verification & coverage notes (linked from the
                                   live brief ordered by run and the ops run log)
    /feeds/ + feed*.xml            daily / per-entry (+ one item per changelog record)
                                   + 8 sector slices
    /stix/*.json                   STIX 2.1 bundle endpoints (full / recent /
                                   entity graph / per-sector; via site/stix_model.py)
    /about/**                      what the site is, the documents, decision records, measurements and instructions
    /data/actions.json             do-now tasks of every entry changed in the last 14 days
                                   (the "what do I do now" poll surface for agents)
    /data/cves.json                every analysed CVE: cvss / exploited / kev / fixed / entries
    /data/vulns/*.json             the rows of /vulnerabilities/ in parts: index, decided, on-file, older
                                   and one file for each day of publication
    /data/vulns/facts/             the facts of those rows (state/cve_facts/) in parts of their own
    /data/cve-history.json         every CVE with its state (entry, lead, dropped, named, weaker) and
                                   its triage events, stored and derived
    /data/cves.csv                 the same records as CSV rows for a SIEM lookup table
    /data/entries.json             every entry for a tool that matches an inventory: ids, products with
                                   their ids, CVE rows with versions as data where the entry has them,
                                   and the product records by key (docs/matching.md)
    /data/schemas/*.schema.json    the JSON Schemas of the files a matcher reads (site/schemas/)
    /data/briefbook.json           last-35-days entries+runs with pre-rendered card HTML
                                   (+ each entry's markdown_url · the raw-source endpoint,
                                   absolute permalink / markdown_permalink, last_changed_at)
    /data/changes.json             every changelog record of the last 35 days, one line each,
                                   and whether it returned its finding to the live brief
    /data/timeline.json            briefbook.json without the card HTML, plus each entry's feed rows
    /data/alerts.json              critical|high entries changed in the last 7 days
                                   (notification hooks; keyed on last_changed_at)
    /data/search.json              search index (day / entry / entity / technique / source)
    /data/graph.json /data/graph-names.json  entity graph · its search names
    /data/attack.json              ATT&CK usage per entity
    /llms.txt                      AI-agent site map: what this is + machine endpoints
    /data/site.json /sitemap.xml /robots.txt /404.html

Design properties (unchanged from v2):
    - stdlib-only Python; no build dependencies
    - vendored-library SHA-256/384 integrity check on entry
    - atomic per-file writes (temp + os.replace) + orphan pruning
    - deterministic: identical inputs produce a byte-identical tree; every
      timestamp derives from entry/run frontmatter, never now()
    - strict CSP; end-of-build self-check (pages, links, feeds, secrets)

The site URL is read from SITE_URL env var; falls back to the deployed Pages
URL. Schema-invalid entries or a broken registry ABORT the build (fail-loud,
same philosophy as v2 taxonomy validation); sparse migrated run records
render gracefully with em-dash cells.
"""

from __future__ import annotations

import csv
import base64
import hashlib
import html as html_module
import io
import itertools
import json
import math
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from html import unescape
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("CTIPILOT_SITE_OUT") or SITE / "_site")  # `python3 tools/ci.py site --out DIR` sets it, as a full path

# Shared v3 content model — THE parser/loader/validator for entries,
# the entity registry and run records (sibling module; sys.path[0] is
# site/ when invoked as `python3 site/build.py`).
sys.path.insert(0, str(SITE))
import content_model  # noqa: E402
from content_model import (  # noqa: E402
    KIND_DAILY_SECTION,
    UPDATE_TYPE_HEADINGS,
    collect_entries,
    collect_runs,
    load_registry,
    parse_taxonomy,
    parse_ts,
    validate_entry,
    validate_registry,
)


# === BRANDING PROFILE ===================================================
#
# Every site-identity / theme / analytics value comes from
# config/branding.yaml via the sibling loader module (fail-loud on unknown
# keys; upstream defaults on a missing file/key, so the upstream-shipped
# config builds a byte-identical site). Downstream forks customize ONLY
# config/branding.yaml + site/branding/ and merge upstream freely — no
# identity literal may be reintroduced below this point. See
# docs/customization.md.
import build_stops  # noqa: E402  (sibling module: the text patterns the self check stops on, shared with the gate)
from text_guard import (  # noqa: E402,F401  (sibling module: what a load strips and the key scan, shared with the gate)
    _strip_controls, _SECRET_PATTERNS, _SECRET_ANCHORS, scan_for_secrets, mask_secrets)
import components  # noqa: E402  (sibling module: every part a page is built from)
import icons  # noqa: E402  (sibling module: the icon files)
import branding_config  # noqa: E402  (sibling module; sys.path[0] is site/)
import stix_model  # noqa: E402  (sibling module; the STIX 2.1 derived layer)
import misp_model  # noqa: E402  (sibling module, the MISP feed derived layer)
import cve_history  # noqa: E402  (sibling module, the triage history of a CVE)
import cve_stream  # noqa: E402  (sibling module, the leads of the CVE stream)
import threat_landscape  # noqa: E402  (sibling module, the threat model's rankings)
import reader_view  # noqa: E402  (sibling module: feed state, entry parts, word cuts)
# The threat model's records, state reader, measures and profile reader live
# with its command line tool. Appended, so no module of tools/ shadows one here.
sys.path.append(str(ROOT / "tools"))
import threat_model as threat_model_tool  # noqa: E402
import threat_records  # noqa: E402

BRANDING = branding_config.load_branding()

SITE_NAME = BRANDING["site"]["name"].strip()
WORDMARK_STRONG = BRANDING["site"]["wordmark_strong"]
WORDMARK_ACCENT = BRANDING["site"]["wordmark_accent"]
TAGLINE = BRANDING["site"]["tagline"].strip()
HOME_LEDE = BRANDING["site"]["lede"].strip()
# The first line of the live page: what this is and for whom.
HOME_INTRO = (BRANDING["site"].get("intro") or HOME_LEDE.partition(". ")[0].rstrip(".") + ".").strip()
HOME_META_DESCRIPTION = BRANDING["site"]["meta_description"].strip()
FOOTER_TAGLINE = BRANDING["site"]["footer_tagline"].strip()
SITE_LANG = BRANDING["site"]["lang"].strip()
SITE_LOCALE = BRANDING["site"]["locale"].strip()

# Navigation segment labels and the "latest" target for the Daily segment.
# main() overwrites LATEST_DAY_REL with the most recent day page path once
# it is known; the archive-index fallback keeps the nav valid before any
# brief exists. Overridable via config/branding.yaml `site.nav_*`.
NAV_LIVE_LABEL = (BRANDING["site"].get("nav_live") or "Live").strip()
NAV_DAILY_LABEL = (BRANDING["site"].get("nav_daily") or "Daily").strip()
NAV_CHANGES_LABEL = (BRANDING["site"].get("nav_changes") or "Changes").strip()
LATEST_DAY_REL = "daily/"

# The AI notice, one line on every page, which cannot be closed. The text may
# carry inline HTML. The link points at the About page.
AI_BAR_HTML = (
    BRANDING["site"].get("ai_bar_html")
    or 'AI-generated, no human review. <span class="not-phone">Check critical claims against the source.</span>'
).strip()
AI_BAR_LINK_LABEL = (BRANDING["site"].get("ai_bar_link_label") or "How it works").strip()

# Landing-page hero copy (eyebrow / headline / subtitle). Overridable via
# config/branding.yaml `site.hero_*`; the subtitle defaults to site.lede.
HERO_EYEBROW = (BRANDING["site"].get("hero_eyebrow") or "").strip()
HERO_TITLE = (BRANDING["site"].get("hero_title") or "").strip()
HERO_SUBTITLE = (BRANDING["site"].get("hero_subtitle") or HOME_LEDE).strip()
# The landing page's own <h1>. The hero copy above is positioning, and it
# renders at the FOOT of the page (§ sitenote) so the findings lead; this is
# the functional title of what the reader is actually looking at.
LIVE_TITLE = (BRANDING["site"].get("live_title") or NAV_LIVE_LABEL).strip()
DEMO_NOTE = (BRANDING["site"].get("demo_note") or "").strip()

DEFAULT_SITE_URL = BRANDING["site"]["url"].rstrip("/") + "/"

# Theme override layer — empty strings across config/branding.yaml (the
# upstream default) yield an empty override, no branding.css is emitted,
# and site.css keeps owning every design token.
BRANDING_CSS = branding_config.render_branding_css(BRANDING)
BRANDING_ASSETS_DIR = SITE / "branding"
HAS_CUSTOM_CSS = (BRANDING_ASSETS_DIR / "custom.css").is_file()
THEME_COLOR_DARK = BRANDING["theme"]["dark"]["bg"].strip() or "#13171d"
THEME_COLOR_LIGHT = BRANDING["theme"]["light"]["bg"].strip() or "#ffffff"

# RSS channel descriptions (channel titles derive from SITE_NAME + TAGLINE).
FEED_DAILY_DESCRIPTION = BRANDING["feeds"]["daily_description"].strip()
FEED_ITEMS_DESCRIPTION = BRANDING["feeds"]["items_description"].strip()

# STIX 2.1 export (config/branding.yaml `stix:`). The id namespace derives
# from the CANONICAL branding URL, never the SITE_URL env override, so a
# preview build emits the same object ids as production.
STIX_SETTINGS = branding_config.stix_settings(BRANDING)

# RSS truncation per feed (HTML archive is unbounded). FEED_ITEMS_MAX caps
# the COMBINED list of entry items + changelog-record items. A daily item
# carries the whole day page (up to about 250 KB on a busy day), so two
# weeks keep feed.xml near 2 MB where 30 days made it over 4 MB.
FEED_DAILY_MAX = 14
FEED_ITEMS_MAX = 50


# === RESOURCE CAPS ======================================================
#
# Per-file ceilings for everything the build reads from disk. A poisoned
# state file or a runaway agent run could plant a multi-hundred-MB file;
# the build would otherwise attempt to load and render it and OOM the
# runner. Caps fail the build with a clear message instead. Loose by
# design — the largest legitimate entry on record is a few tens of KB.
MAX_BRIEF_BYTES = 4 * 1024 * 1024            # 4 MB per entry / run / docs file
MAX_STATE_BYTES = 16 * 1024 * 1024           # 16 MB per state file
MAX_VENDOR_BYTES = 4 * 1024 * 1024           # 4 MB per vendored JS file
MAX_ENTRIES_DIR_BYTES = 256 * 1024 * 1024    # 256 MB total entries/ + runs/ trees


def _read_text_capped(path: Path, max_bytes: int, *, encoding: str = "utf-8") -> str:
    """Read `path` as text but refuse if its on-disk size exceeds the
    ceiling. Used at every input boundary."""
    size = path.stat().st_size
    if size > max_bytes:
        raise RuntimeError(
            f"refused: {path} is {size} bytes, exceeds cap of {max_bytes}"
        )
    return path.read_text(encoding=encoding)


# === SECRET REDACTOR (write-time) =======================================
#
# The scan for key-shaped strings (`scan_for_secrets`, `mask_secrets`, their
# patterns and anchors) stands in site/text_guard.py and is imported above
# under the names it always had. The self check runs it over every written
# file and refuses the build on a hit.


# === REGEXES ============================================================

LINK_RE = re.compile(r"\[([^\]\n]+)\]\((https?://[^)\s]+)\)")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


# === SLUG / HOST HELPERS ================================================

# Path-segment safety: every value that becomes a URL path segment AND a
# filesystem path segment (CVE id, source id, topic key, brief name, item
# slug) MUST match this regex. The build refuses to emit otherwise — a
# state-file entry like `{"id": "../foo"}` could otherwise traverse out of
# the `_site` output directory and overwrite source files (briefs, prompts,
# state, workflows). State files are agent-written, which means they're
# only as trustworthy as the prompt is uncorrupted; we treat them as
# untrusted at this boundary.
#
# `:` is allowed because the agent uses it as a topic-key qualifier
# (`actor:Lazarus`, `campaign:mini-shai-hulud`, `incident:foo-2026`); it
# is safe in URL path segments (it gets percent-encoded by
# `urllib.parse.quote(safe='')`) and on Linux/macOS filesystems (the
# only deployment targets). The forbidden chars are `/`, `\`, `..`,
# leading `.`, leading `-`, NUL, whitespace, control characters, and
# anything outside alnum + `:` `.` `_` `-`.
_SAFE_ID_RE = re.compile(r"^[A-Za-z0-9:._-]+$")


def is_safe_path_segment(value: str) -> bool:
    """True iff `value` is a non-empty path-segment-safe string with no
    leading `.` / `-` / `:` (so `.`, `..`, `.htaccess`-style and
    `--rf`-style values are rejected)."""
    if not value or value[0] in (".", "-", ":"):
        return False
    if ".." in value:
        return False
    return bool(_SAFE_ID_RE.fullmatch(value))   # `match` lets a line break at the end pass


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def _unique_anchor(anchor: str, used: set[str]) -> str:
    """Return ``anchor`` unless the page already claimed it, else the first
    free ``<anchor>-2``, ``-3``, … variant. An id has to be unique in a
    document: two headings with the same text (or a heading colliding with a
    chrome id) otherwise leave every deep link pointing at the first one."""
    base = anchor or "section"
    candidate = base
    k = 2
    while candidate in used:
        candidate = f"{base}-{k}"
        k += 1
    used.add(candidate)
    return candidate


def _doc_title(stem: str) -> str:
    """Human title for a docs/ or prompts/ file name. `.capitalize()` alone
    turned `cti-run.md` into "Cti run"; the acronyms in these file names are
    part of the vocabulary this site is written in."""
    acronyms = {"cti": "CTI", "stix": "STIX", "cve": "CVE", "cves": "CVEs",
                "rss": "RSS", "api": "API", "llm": "LLM", "attack": "ATT&CK",
                "ai": "AI", "ioc": "IOC", "iocs": "IOCs", "ui": "UI"}
    words = stem.replace("-", " ").split()
    out = [acronyms.get(w.lower(), w) for w in words]
    if out and out[0] not in acronyms.values():
        out[0] = out[0][:1].upper() + out[0][1:]
    return " ".join(out)


def _md_title(path: Path) -> str:
    """A document's own first heading, else a title from its file name."""
    m = re.search(r"^# +(.+?)\s*$", path.read_text(encoding="utf-8", errors="replace"), re.M)
    return m.group(1) if m else _doc_title(path.stem)


def host_of(url: str) -> str:
    try:
        h = (urllib.parse.urlparse(url).hostname or "").lower().strip()
        return h.removeprefix("www.")
    except Exception:
        return ""


def url_prefix_of(url: str) -> str:
    try:
        u = urllib.parse.urlparse(url)
        host = (u.hostname or "").lower().removeprefix("www.")
        if not host:
            return ""
        path = u.path or "/"
        if "/" in path:
            head, _, tail = path.rpartition("/")
            if "." in tail:
                path = head + "/"
        return f"{host}{path}"
    except Exception:
        return ""


def rfc822(ts: datetime) -> str:
    """RFC 822 timestamp string · `Wed, 02 Oct 2002 15:00:00 +0000`."""
    return ts.astimezone(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")


# === VENDORED LIBRARY INTEGRITY ========================================

def verify_vendored_hashes() -> None:
    """Abort the build if any vendored library's bytes don't match HASHES.
    Catches both silent on-disk tampering and accidental upgrades.

    Verifies *both* the sha256 and sha384 lines in HASHES so a future
    attacker cannot defeat the check by colliding only one algorithm.
    """
    vendor = SITE / "assets" / "vendor"
    hashes_file = vendor / "HASHES"
    if not hashes_file.exists():
        print(f"warning: {hashes_file} missing; skipping integrity check", file=sys.stderr)
        return
    # algo -> {fname -> digest}
    expected: dict[str, dict[str, str]] = {"sha256": {}, "sha384": {}}
    for raw in hashes_file.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("//"):
            continue
        parts = line.split()
        if len(parts) != 3:
            continue
        algo, fname, digest = parts
        if algo in expected:
            expected[algo][fname] = digest
    failures: list[str] = []
    files_seen = set(expected["sha256"]) | set(expected["sha384"])
    for fname in sorted(files_seen):
        path = vendor / fname
        if not path.exists():
            failures.append(f"{fname}: missing")
            continue
        body = path.read_bytes()
        for algo in ("sha256", "sha384"):
            want = expected[algo].get(fname)
            if want is None:
                # Not every file has both lines — only validate what is
                # listed.
                continue
            got = hashlib.new(algo, body).hexdigest()
            if got != want:
                failures.append(
                    f"{fname}: {algo} mismatch (expected {want}, got {got})"
                )
    if failures:
        print("VENDORED LIBRARY INTEGRITY CHECK FAILED:", file=sys.stderr)
        for f in failures:
            print(f"  · {f}", file=sys.stderr)
        print(
            "Refuse to build a site with mismatched vendor bytes. "
            "If this is a deliberate upgrade, regenerate site/assets/vendor/HASHES.",
            file=sys.stderr,
        )
        sys.exit(2)


# === TAXONOMY ==========================================================
#
# The taxonomy parser is the shared one in site/content_model.py
# (imported above as `parse_taxonomy`) so build, check_run and migration
# can never drift. It returns {key: set(values)}.


# === MARKDOWN RENDERER (build-time, pure-Python) =======================

# A focused renderer that handles every Markdown construct the briefs and
# docs actually use: H1-H4 headings, paragraphs, ordered + unordered lists,
# blockquotes, fenced code, indented code, hr, pipe tables, inline bold /
# italic / code / links, plus HTML escaping. DOMPurify is no longer in the
# pipeline — the renderer's allowlist does the sanitization.

_INLINE_LINK_RE = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
# An inline citation's label is "<publisher>, YYYY-MM-DD". Two citation links
# separated only by punctuation or "and" are one citation group.
_CITE_LABEL_RE = re.compile(r"^[^\[\]\n]{1,100}, \d{4}-\d{2}-\d{2}$")
_CITE_JOIN_RE = re.compile(r"^[\s;,()]*(?:and|&)?[\s;,()]*$", re.I)
_INLINE_CODE_RE = re.compile(r"`([^`]+)`")
_INLINE_BOLD_RE = re.compile(r"\*\*((?:[^*]|\*(?!\*))+?)\*\*")
_INLINE_ITAL_RE = re.compile(r"(?<![\\*])\*([^*\n]+)\*(?!\*)")
_INLINE_ITAL_UNDER_RE = re.compile(r"(?<![\w_])_([^_\n]+)_(?![\w_])")
_INLINE_AUTOLINK_RE = re.compile(r"(?<![\(\"<\w])(https?://[^\s<>\)\x00]+)")


def _escape(s: str) -> str:
    """HTML-escape a string. Used everywhere except inside `<code>` (which
    is also escaped · the rule is uniform)."""
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )


# URL-scheme allowlist for rendered <a href> values. Briefs are LLM-generated
# from external sources; a prompt-injected source could plant a Markdown link
# of the form `[click](javascript:...)`, `[click](data:text/html,...)`,
# `[click](vbscript:...)`. The strict CSP delivered by the page would block
# `javascript:` script execution in compliant browsers, but `data:` URIs are
# still permitted by some browsers in `<a href>` and would render attacker
# HTML. Centralised allowlist enforced at every render site.
_ALLOWED_SCHEMES = ("http://", "https://", "mailto:", "tel:")


def _safe_url(url: str) -> str:
    """Return `url` unchanged if its scheme is on the allowlist, an anchor /
    relative path is acceptable too. Otherwise return '#' so the link
    becomes inert (defence-in-depth alongside CSP). Whitespace and control
    characters are stripped · they can be used to obfuscate `javascript:`
    payloads (e.g. `java\\nscript:alert(1)`)."""
    if not url:
        return "#"
    # Strip leading/trailing whitespace and any embedded ASCII control
    # characters (incl. NUL, tab, newline, CR) so an attacker can't smuggle
    # `java\tscript:` through the scheme check.
    stripped = "".join(c for c in url if ord(c) > 0x20 and c not in ("\x7f",)).strip()
    if not stripped:
        return "#"
    # Refuse protocol-relative URLs (`//evil.example/x`) and any URL that
    # leads with backslashes (`\\evil.example\x`, `\\\\…`). A Markdown
    # link `[click](//evil/x)` would otherwise render as
    # `<a href="//evil/x">` and the browser would navigate to
    # `https://evil/x` — neither XSS nor blocked by the strict CSP, but a
    # cross-origin redirect that brief content should never be able to
    # cause. The legitimate Markdown shape for an external link is the
    # explicit-scheme form, which the allowlist below admits.
    if stripped.startswith("//") or stripped.startswith("\\"):
        return "#"
    # Some renderers normalise backslash in URL paths; reject any URL that
    # starts with a `/\` or `\/` mix as well.
    if stripped[:2] in ("/\\", "\\/"):
        return "#"
    lower = stripped.lower()
    # Anchor-only or fragment links are safe.
    if lower.startswith("#") or lower.startswith("?"):
        return stripped
    # Relative path (no scheme). A scheme always has a colon before any '/'
    # or '?' or '#'. Find the first occurrence of any of those.
    first_special = min(
        (i for i in (lower.find(c) for c in (":", "/", "?", "#")) if i >= 0),
        default=-1,
    )
    if first_special < 0 or lower[first_special] != ":":
        # No scheme present — relative URL.
        return stripped
    # A scheme is present; must match the allowlist.
    for s in _ALLOWED_SCHEMES:
        if lower.startswith(s):
            return stripped
    return "#"


# === INPUT SANITISATION =================================================

# `_strip_controls` and its pattern stand in site/text_guard.py, imported above
# under the names they always had: the gate reads a text as the build does,
# without loading the build.


def _strip_line_comment(line: str) -> str:
    """Drop a JS `//` line comment, including a trailing one. Quote state is
    tracked so a `//` inside a string literal (`"https://…"`) survives."""
    quote = ""
    i = 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\":
                i += 2
                continue
            if ch == quote:
                quote = ""
        elif ch in "\"'`":
            quote = ch
        elif ch == "/" and line[i + 1:i + 2] == "/":
            return line[:i]
        i += 1
    return line


# === EM-DASH NORMALISATION =============================================
#
# House rule (operator directive 2026-08-29): the em dash never appears in
# anything the site renders — chrome copy AND finding prose. Site chrome is
# written without one; entry prose is normalised here, at the presentation
# boundary, because the content store holds ~10k of them across the whole
# archive and an entry is only ever modifiable through its changelog.
#
# The rewrite is punctuation-only and never drops words:
#   · a PAIRED dash inside one sentence becomes a parenthetical — the only
#     substitution that cannot merge an inner list into the outer sentence;
#   · a SINGLE dash becomes a semicolon when what follows is an independent
#     clause (it carries a finite verb and does not open with a conjunction
#     or a relative pronoun), and a comma otherwise (appositive, gloss,
#     figure, trailing clause);
#   · a leading dash on a line or list item is simply dropped.
#
# Code spans, fenced code and verbatim source quotes are never touched —
# see `normalise_entry_text` for the quote carve-out.
_EM_DASH = build_stops.EM_DASH
# The neutral "no value" mark in tables, KPI tiles and meta rows. A lone
# dash used to fill that slot; the design's dot does the same job without
# reintroducing the character this module exists to remove.
NO_VALUE = "·"

# Openers after which the following text is NOT an independent clause:
# coordinating conjunctions, subordinators and relative pronouns all attach
# the clause to what came before, so a comma is the correct joint.
_CLAUSE_ATTACHERS = frozenset("""
and but so or yet nor then than while whilst although though because since
unless until whereas which who whom whose where when that as if
with without including includes namely ie eg i.e. e.g. per via from to for
""".split())

# Finite verbs / auxiliaries. Their presence early in the following clause
# is the signal that it stands on its own and wants a semicolon.
_FINITE_VERBS = frozenset("""
is are was were be been being has have had does do did will would can could
should shall must may might needs need requires require remains remain stays
stay ships ship adds add brings bring means mean leaves leave recommends
recommend ran runs run gives give makes make takes take treats treat applies
apply confirms confirm reports report states state notes note warns warn
lacks lack carries carry sits sit lands land breaks break fails fail works
work exists exist affects affect covers cover follows follow supersedes
supersede replaces replace expects expect assumes assume
""".split())

_WORD_RE = re.compile(r"[A-Za-z][A-Za-z.'’-]*")
# Sentence split that keeps the terminator with its sentence. Deliberately
# naive (no abbreviation table): a mis-split only changes whether two dashes
# are seen as a pair, never the words themselves.
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")
# The end of a sentence that the split above misses, inside bold or brackets.
_SENTENCE_END_RE = re.compile(r"[.!?][\"'*)\]]*\s")


def _clause_wants_semicolon(tail: str) -> bool:
    """True when `tail` (the text right after a single em dash) reads as an
    independent clause: it does not open with a conjunction / relative
    pronoun and it carries a finite verb within its first clause."""
    head = re.split(r"[,;:.!?()]", tail, maxsplit=1)[0]
    words = _WORD_RE.findall(head)[:12]
    if not words:
        return False
    first = words[0].lower().rstrip(".")
    if first in _CLAUSE_ATTACHERS:
        return False
    # A present participle opens an adjunct ("…, suggesting the gap is
    # not specific to…"), never an independent clause, however many finite
    # verbs its own subordinate clauses carry.
    if first.endswith("ing"):
        return False
    return any(w.lower() in _FINITE_VERBS for w in words[1:])


def tail_opens_a_word(text: str) -> bool:
    return text.lstrip()[:1].isalnum()


def _dedash_sentence(sentence: str) -> str:
    """Rewrite every em dash in one sentence."""
    if _EM_DASH not in sentence:
        return sentence
    # A dash opening a line / list item is decoration, not punctuation.
    sentence = re.sub(rf"^\s*{_EM_DASH}\s*", "", sentence)
    if _EM_DASH not in sentence:
        return sentence
    parts = sentence.split(_EM_DASH)
    # Exactly two dashes wrapping an interior span → parenthesis pair, so a
    # comma-bearing aside can never merge into the surrounding sentence.
    if len(parts) == 3:
        before, inner, after = parts
        inner_s = inner.strip()
        # Two dashes with the end of a sentence between them are no pair.
        if _SENTENCE_END_RE.search(inner):
            inner_s = ""
        if inner_s and "(" not in inner_s and ")" not in inner_s:
            tail = after.lstrip()
            gap = "" if tail[:1] in {",", ".", ";", ":", "!", "?", ""} else " "
            return f"{before.rstrip()} ({inner_s}){gap}{tail}"
        # An aside with a bracket of its own stands between commas instead.
        if inner_s and inner_s.count("(") == inner_s.count(")") and before.strip() and tail_opens_a_word(after):
            return f"{before.rstrip()}, {inner_s.rstrip(',;')}, {after.lstrip()}"
    out = parts[0]
    for tail in parts[1:]:
        joint = "; " if _clause_wants_semicolon(tail.lstrip()) else ", "
        left = out.rstrip()
        # Never stack punctuation: an existing terminator already joins.
        if left.endswith((",", ";", ":", ".", "!", "?", "(", "[")):
            joint = " "
        out = left + joint + tail.lstrip()
    return out


def dedash(text: str) -> str:
    """Remove every em dash from a run of prose (see the module note).
    Idempotent; text without an em dash is returned unchanged."""
    if not text or _EM_DASH not in text:
        return text
    return "".join(
        _dedash_sentence(chunk) if _EM_DASH in chunk else chunk
        for chunk in _split_keeping_newlines(text)
    )


def _split_keeping_newlines(text: str) -> list[str]:
    """Split prose into sentence-ish chunks without losing a byte: line
    breaks bound a chunk (a Markdown line is never mid-sentence for our
    purposes) and so does sentence-final punctuation."""
    chunks: list[str] = []
    for i, line in enumerate(text.split("\n")):
        if i:
            chunks.append("\n")
        pos = 0
        for m in _SENTENCE_SPLIT_RE.finditer(line):
            chunks.append(line[pos:m.end()])
            pos = m.end()
        chunks.append(line[pos:])
    return chunks


_CODE_FENCE_RE = re.compile(r"^\s*(```|~~~)")
_CODE_SPAN_RE = re.compile(r"`[^`]*`", re.DOTALL)
# `## Update — 2026-08-29T04:09:00Z` is STRUCTURE, not prose: the changelog
# heading is how a body section pairs with its `updates[]` record
# (content_model.UPDATE_HEADING_RE). Rewriting its dash would orphan every
# section on the site. The heading is never rendered as text anyway — the
# renderer replaces it with the styled `.entry-update__head` row.
_UPDATE_HEADING_RE = content_model.UPDATE_HEADING_RE
# `- **Geographic anomalies** — connections from …`: a bolded term followed
# by a dash is a definition, and a colon is what a definition takes.
_DEFN_TERM_RE = re.compile(
    rf"^(\s*(?:[-*+]|\d+[.)])\s+)?(\*\*[^*\n]+\*\*)\s*{_EM_DASH}\s*"
)


def dedash_markdown(md: str) -> str:
    """`dedash` over Markdown: fenced code blocks and code spans are passed
    through byte-for-byte. Code spans are matched over the WHOLE segment, not
    per line: a span may wrap across lines, and pairing backticks line by line
    would mistake a closing backtick for an opening one and eat the prose
    between two unrelated spans."""
    if not md or _EM_DASH not in md:
        return md
    # Split into alternating non-fence / fence segments, keeping every byte.
    segments: list[tuple[bool, list[str]]] = []
    in_fence = False
    for line in md.split("\n"):
        if _CODE_FENCE_RE.match(line):
            segments.append((in_fence, [line]))
            in_fence = not in_fence
            continue
        if segments and segments[-1][0] == in_fence and len(segments[-1][1]) and not _CODE_FENCE_RE.match(segments[-1][1][-1]):
            segments[-1][1].append(line)
        else:
            segments.append((in_fence, [line]))
    out: list[str] = []
    for fenced, lines in segments:
        text = "\n".join(lines)
        if fenced or _EM_DASH not in text:
            out.append(text)
            continue
        spans: list[str] = []

        def stash(m: re.Match) -> str:
            # Code spans stay byte-for-byte. In the /about/ documentation an
            # em dash inside backticks is often normative SYNTAX (the
            # changelog heading format `## <Type> — <at>`), and rewriting it
            # would publish a wrong spec.
            spans.append(m.group(0))
            return f"\x00S{len(spans) - 1}\x00"

        stashed = _CODE_SPAN_RE.sub(stash, text)
        rewritten = "\n".join(
            ln if _UPDATE_HEADING_RE.match(ln)
            else dedash(_DEFN_TERM_RE.sub(
                lambda m: (m.group(1) or "") + m.group(2) + ": ", ln))
            for ln in stashed.split("\n")
        )
        for i, span in enumerate(spans):
            rewritten = rewritten.replace(f"\x00S{i}\x00", span)
        out.append(rewritten)
    return "\n".join(out)


# Keys whose value is a machine identifier, not prose: ids, URLs, dates,
# codes. Evidence quotes are NOT on this list — the house rule is absolute,
# so a quoted em dash is rewritten like any other, punctuation only, with
# the byte-exact original still published at the entry's `index.md` twin
# and at the cited source URL.
_DEDASH_SKIP_KEYS = frozenset({
    "url", "id", "run_id", "slug", "path", "date", "discovered_at",
    "updated_at", "at", "markdown_url", "key", "merged_into", "cve", "cves",
    "techniques", "sources", "closed_sources", "evidence", "classification",
    "org_triage", "verification",
})


def _dedash_value(value, *, key: str = ""):
    """Recursively normalise prose inside a loaded content structure.
    A SCALAR under a skipped key is left byte-for-byte (verbatim quotes,
    ids, URLs, codes); a CONTAINER under one is still walked, so its own
    prose sub-keys (a source's `publisher`, a CVE's `affected`) normalise
    like any other prose."""
    if isinstance(value, str):
        value = _strip_controls(value)
        return dedash_markdown(value) if key == "body" else dedash(value)
    if isinstance(value, list):
        return [_dedash_value(v, key=key) for v in value]
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            if k in _DEDASH_SKIP_KEYS:
                out[k] = _dedash_value(v, key="") if isinstance(v, (list, dict)) else _strip_controls(v) if isinstance(v, str) else v
            else:
                out[k] = _dedash_value(v, key=k)
        return out
    return value


def normalise_entry_text(record: dict) -> dict:
    """Presentation-boundary normalisation for one loaded entry / run /
    registry record. Content on disk is untouched: `entries/**/*.md` stays
    the canonical source and is still published verbatim as each entry's
    `index.md` twin."""
    return _dedash_value(record)


# === REPO-PATH LINKS ====================================================
#
# Markdown in the content store, the docs and the prompts links other repo
# files by their path relative to the file that holds the link: an entry
# at entries/2026-07-11/x.md writes `../2026-06-29/y.md`, an audit run
# record writes `../../docs/audits/<date>.md`, docs/customization.md writes
# `pipeline.md`. None of those paths exist on the deployed site, so every
# renderer that emits such prose resolves the path against the source
# file's repo directory and routes the result to the page that serves it:
#
#     entries/<date>/<slug>.md, <date>/<slug>[.md]  → entries/<date>/<slug>/  (a real entry,
#                                                     else that day page, else daily/)
#     runs/<date>/<run-id>.md                       → runs/<run-id>/          (a real run)
#     briefs/<date>[.md|/], daily/<date>/           → daily/<date>/           (retired route)
#     weekly/…, briefs/weekly/…                     → daily/                  (routine retired)
#     docs/<name>.md, prompts/<name>.md             → about/docs|prompts/<name>/
#     docs/adr|measurements/<name>.md               → about/docs/adr|measurements/<name>/
#     README.md                                     → about/
#     anything else                                 → the file on GitHub at main (/about/ without a
#                                                     GitHub repository)
#
# main() fills the link universe once the store is loaded; an empty set
# means "unknown" (unit tests, a fresh fork) and admits every well-formed
# id, the same convention as _SOURCE_PAGE_IDS.
_LINK_ENTRY_IDS: set[str] = set()
_LINK_RUN_IDS: set[str] = set()
_LINK_DAY_PAGES: set[str] = set()
# A finding that was folded into another has no page. A link to it leads to the
# finding that stands: {id that is gone: id that stands}.
_FOLDED_INTO: dict[str, str] = {}

_REPO_ENTRY_PATH_RE = re.compile(
    r"^(?:entries/)?(\d{4}-\d{2}-\d{2})/([a-z0-9][a-z0-9-]{0,59})(?:\.md|/)?$")
_REPO_RUN_PATH_RE = re.compile(r"^runs/\d{4}-\d{2}-\d{2}/([A-Za-z0-9][A-Za-z0-9:TZ-]{3,63})(?:\.md|/)?$")
_REPO_DAY_PATH_RE = re.compile(r"^(?:briefs|daily)/(\d{4}-\d{2}-\d{2})(?:\.md|/)?$")
_URL_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def github_repo() -> str:
    """`owner/name` of the repository on GitHub, "" when the deployment names
    none. The site then carries no GitHub link to itself and never calls its API."""
    return branding_config.github_repo(BRANDING)


def _feedback_url(path: str) -> str:
    """A page of the repository's "new issue" form, "" without a repository."""
    return f"https://github.com/{github_repo()}/issues/new{path}" if github_repo() else ""


def entry_feedback_url(entry: dict[str, Any]) -> str:
    """The form for one finding (.github/ISSUE_TEMPLATE/entry-feedback.yml, its
    field `entry`). The public entry id is the only value the address carries."""
    eid = str(entry["id"])
    return _feedback_url("?" + urllib.parse.urlencode(
        {"template": "entry-feedback.yml", "title": f"[entry] {eid}", "entry": eid}, quote_via=urllib.parse.quote, safe=""))


def _main_branch() -> str:
    """`deployment.main_branch` of the org profile, `main` unless it names another."""
    try:
        dep = (content_model.parse_yaml_subset(ORG_PROFILE_PATH.read_text(encoding="utf-8")) or {}).get("deployment")
        return str((dep or {}).get("main_branch") or "main").strip()
    except (OSError, content_model.YamlSubsetError):
        return "main"


def _repo_blob_url() -> str:
    """The GitHub blob root repo files link to (`…/blob/main/`), "" without a
    GitHub repository."""
    return f"https://github.com/{github_repo()}/blob/{MAIN_BRANCH}/" if github_repo() else ""


def _known(value: str, universe: set[str]) -> bool:
    return value in universe or not universe


# The folders under docs/ that render with it: folder -> name on the site.
# docs/audits/ stays in the repository.
DOC_FOLDERS = {"adr": "Decision records", "measurements": "Measurements"}


def _remap_repo_link(path: str, prefix: str, *, src_dir: str = "") -> str:
    """Route one repo-relative link target to a URL that resolves on the
    site (mapping table in the section comment above).

    `prefix` is the site root as seen from the rendering page: a relative
    path (`../../`) or an absolute site URL (feeds). `src_dir` is the repo
    directory of the Markdown file that holds the link (`entries/2026-07-11`,
    `runs/2026-07-18`, `docs`); a leading `/` means the repo root. Absolute
    URLs, fragments, queries and protocol-relative links come back unchanged
    (the scheme allowlist in `_safe_url` still judges them)."""
    if (not path or path.startswith(("#", "?", "//", "\\"))
            or _URL_SCHEME_RE.match(path)):
        return path
    p, frag = path, ""
    for sep in ("#", "?"):
        if sep in p:
            p, tail = p.split(sep, 1)
            frag = sep + tail + frag
    is_dir = p.endswith("/")
    if p.startswith("/"):
        rp = p.lstrip("/")
    else:
        rp = posixpath.normpath(posixpath.join(src_dir or "", p)) if p else (src_dir or "")
        # A path that climbs above the repo root is clamped to it.
        while rp.startswith("../"):
            rp = rp[3:]
        if rp in (".", ".."):
            rp = ""
    rp = rp.rstrip("/")
    if is_dir and rp:
        rp += "/"
    m = _REPO_ENTRY_PATH_RE.match(rp)
    if m:
        eid = f"{m.group(1)}/{m.group(2)}"
        if eid in _FOLDED_INTO:   # its own anchors went with its page
            return f"{prefix}entries/{_FOLDED_INTO[eid]}/"
        if _known(eid, _LINK_ENTRY_IDS):
            return f"{prefix}entries/{eid}/{frag}"
        # An entry the store does not hold (deleted, or a typo): the day
        # it was dated to is the closest page that exists.
        day = m.group(1)
        return prefix + (f"daily/{day}/" if day in _LINK_DAY_PAGES else "daily/") + frag
    m = _REPO_RUN_PATH_RE.match(rp)
    if m and _known(m.group(1), _LINK_RUN_IDS):
        return f"{prefix}runs/{m.group(1)}/{frag}"
    m = _REPO_DAY_PATH_RE.match(rp)
    if m:
        day = m.group(1)
        return prefix + (f"daily/{day}/" if _known(day, _LINK_DAY_PAGES) else "daily/") + frag
    if re.match(r"^(?:briefs/)?weekly(?:/|$)", rp) or rp in ("briefs", "briefs/", "daily",
                                                           "daily/", "entries", "entries/"):
        return prefix + "daily/" + frag
    if rp in ("brief", "brief/", "live", "live/"):
        # The live brief renders at the site root.
        return (prefix or "./") + frag
    if rp in ("runs", "runs/"):
        return prefix + "ops/" + frag
    if rp == "docs/README.md" or rp.rstrip("/") in ("docs", "prompts"):   # their lists are parts of the page About
        return prefix + "about/#" + rp.split("/")[0]
    if rp == "prompts/CHANGELOG.md":
        return prefix + "about/prompts/changelog/" + frag
    if rp in ("README.md", ""):
        return prefix + ("about/" if rp else "") + frag
    m = re.match(r"^(docs|prompts)/([^/]+)\.md$", rp)
    if m and (ROOT / rp).is_file():
        return prefix + f"about/{m.group(1)}/{m.group(2)}/" + frag
    m = re.match(rf"^docs/({'|'.join(DOC_FOLDERS)})(?:/(?:([^/]+)\.md)?)?$", rp)
    if m and (ROOT / rp).exists():
        if m.group(2) in (None, "README", "0000-template"):   # the list. The template of a record is no page
            return prefix + ("about/docs/adr/" + frag if m.group(1) == "adr" else f"about/#{m.group(1)}")
        return prefix + f"about/docs/{m.group(1)}/{m.group(2)}/" + frag
    # Everything else (state/, sources/, tools/, docs/audits/, .github/) is
    # served by GitHub at the head of `main`. Without a GitHub repository no
    # page serves it, and /about/ is the nearest one.
    return _repo_blob_url() + rp + frag if github_repo() else prefix + "about/"


def _has_run_page(rid: str) -> bool:
    """A run id that has a /runs/<id>/ page (main() fills the universe; a
    changelog record written by a fire whose run record has not landed yet,
    e.g. an audit still in progress, is named but not linked)."""
    return bool(rid) and is_safe_path_segment(rid) and _known(rid, _LINK_RUN_IDS)


def _run_path(rid: str) -> str:
    """The address of a run's page below the root, "" when it has none."""
    return f"runs/{rid}/" if _has_run_page(rid) else ""


def _entry_repo_links(entry: dict[str, Any], prefix: str) -> tuple[str, str]:
    """`repo_links` for rendering an entry's prose: its repo directory plus
    the page's site-root prefix (see `_remap_repo_link`)."""
    return (f"entries/{entry.get('date') or ''}", prefix)


def _run_repo_links(run: dict[str, Any], prefix: str) -> tuple[str, str]:
    """`repo_links` for rendering a run record's body."""
    src = posixpath.dirname(str(run.get("path") or "")) or f"runs/{run.get('date') or ''}"
    return (src, prefix)


def render_inline(s: str, *, base_url: str | None = None,
                  repo_links: tuple[str, str] | None = None) -> str:
    """Render Markdown inline constructs to HTML.

    `base_url` (when given) absolutises relative links so the result is
    self-contained (used by RSS body rendering · RSS readers don't have a
    base URL to resolve against).

    `repo_links` = `(src_dir, prefix)` routes repo-relative link targets
    (`../2026-06-29/x.md`, `../../docs/audits/…`) through
    `_remap_repo_link` BEFORE any `base_url` join, so a path authored
    relative to the source file never resolves against the page URL.
    """
    # Strip ASCII control characters at the parse boundary, same reasoning
    # as in render_markdown. The renderer's placeholder markers all use
    # \x00 — keeping that byte out of the input keeps the substitution
    # loop unambiguous.
    s = _strip_controls(s)
    # House rule: no em dash reaches a reader. Entry / run text is already
    # normalised at load; this catches everything else that renders through
    # the Markdown path (docs and prompt pages, the pinned ATT&CK dataset's
    # technique descriptions, README excerpts). `dedash_markdown` is
    # idempotent, so text normalised at load passes through unchanged.
    s = dedash_markdown(s)
    # Step 1: extract code spans first so we don't re-process their bytes.
    placeholders: dict[str, str] = {}

    def stash_code(m: re.Match) -> str:
        key = f"\x00CODE{len(placeholders)}\x00"
        placeholders[key] = "<code>" + _escape(m.group(1)) + "</code>"
        return key

    s = _INLINE_CODE_RE.sub(stash_code, s)

    # Step 2: extract links (their inner text may still take inline
    # formatting after we've stashed the URL).
    #
    # A citation that repeats the previous citation group's only source
    # renders as an italic "ibid." link (the full label in its title). Entries
    # cite every clause, so a paragraph drawn from one advisory otherwise reads
    # "(JetBrains, 2026-12-02)" five times. The first citation of each
    # paragraph stays whole (the state is per call), and the stored Markdown,
    # the JSON outputs and the feeds' text keep every label.
    cite_state: dict[str, Any] = {"end": None, "group": [], "prev": []}

    def stash_link(m: re.Match) -> str:
        text = m.group(1)
        url = m.group(2)
        if repo_links is not None:
            url = _remap_repo_link(url, repo_links[1], src_dir=repo_links[0])
        if base_url and not (url.startswith("http://") or url.startswith("https://") or url.startswith("mailto:")):
            url = urllib.parse.urljoin(base_url, url)
        # Defence-in-depth URL-scheme allowlist (alongside CSP). A
        # prompt-injected source could plant a `[click](javascript:…)` or
        # `[click](data:text/html,…)` Markdown link in a brief; reject
        # anything outside the allowlist by neutering the href.
        url = _safe_url(url)
        # Recurse on link text for inline formatting (excluding nested
        # links, which Markdown forbids anyway).
        rendered_text = render_inline_no_links(text)
        key = f"\x00LINK{len(placeholders)}\x00"
        # External links (anything starting with http/https/mailto) open in a
        # new tab; in-site relative links stay in the current tab. The reader
        # is consuming a brief and clicking citations to verify them — losing
        # the brief tab on every click is bad UX.
        is_external = url.startswith("http://") or url.startswith("https://") or url.startswith("mailto:")
        target_attr = ' target="_blank"' if is_external else ""
        repeat = False
        if is_external and _CITE_LABEL_RE.match(text.strip()):
            between = (m.string[cite_state["end"]:m.start()]
                       if cite_state["end"] is not None else None)
            if between is not None and _CITE_JOIN_RE.match(between):
                cite_state["group"].append(url)
            else:
                cite_state["prev"], cite_state["group"] = cite_state["group"], [url]
                joins_next = re.match(r"[\s;,]*(?:and\s+|&\s*)?\[", m.string[m.end():])
                repeat = cite_state["prev"] == [url] and not joins_next
            cite_state["end"] = m.end()
        else:
            cite_state.update(end=None, group=[], prev=[])
        if repeat:
            placeholders[key] = (
                f'<a class="cite-rep" href="{_escape(url)}"{target_attr} rel="noopener noreferrer" '
                f'title="{_escape(text.strip())}">ibid.</a>'
            )
            return key
        placeholders[key] = (
            f'<a href="{_escape(url)}"{target_attr} rel="noopener noreferrer">{rendered_text}</a>'
        )
        return key

    s = _INLINE_LINK_RE.sub(stash_link, s)

    # A bare address becomes a link too. It is put aside like the others: what
    # stays in the text is escaped below. The mark that ends a sentence or an
    # emphasis is not part of it.
    def stash_autolink(m: re.Match) -> str:
        url = m.group(1).rstrip(".,;:!?*_'\"")
        key = f"\x00LINK{len(placeholders)}\x00"
        placeholders[key] = f'<a href="{_escape(_safe_url(url))}" target="_blank" rel="noopener noreferrer">{_escape(url)}</a>'
        return key + m.group(1)[len(url):]

    s = _INLINE_AUTOLINK_RE.sub(stash_autolink, s)

    # Step 3: bold (greedy then italic).
    s = _INLINE_BOLD_RE.sub(lambda m: "\x00B" + m.group(1) + "\x00b", s)
    # Step 4: italic (`*...*` and `_..._`). Avoid eating bullet markers
    # by requiring no whitespace adjacent to the asterisks.
    s = _INLINE_ITAL_RE.sub(lambda m: "\x00I" + m.group(1) + "\x00i", s)
    s = _INLINE_ITAL_UNDER_RE.sub(lambda m: "\x00I" + m.group(1) + "\x00i", s)
    # Step 5: now escape the remaining text. Markers \x00 are preserved.
    s = _escape(s)
    s = s.replace("\x00B", "<strong>").replace("\x00b", "</strong>")
    s = s.replace("\x00I", "<em>").replace("\x00i", "</em>")
    # Step 6: restore placeholders (codes + links) — fixed-point loop so
    # nested markers (e.g. an inline-code span inside a link's label,
    # which got stashed as `\x00CODE0\x00` while the surrounding link
    # was stashed as `\x00LINK1\x00`) get fully expanded.
    for _ in range(8):  # bounded; placeholders are flat by construction
        changed = False
        for key, value in placeholders.items():
            new_s = s.replace(_escape(key), value).replace(key, value)
            if new_s != s:
                s = new_s
                changed = True
        if not changed:
            break
    return s


def render_inline_no_links(s: str) -> str:
    """Inline rendering that skips link/auto-link expansion. Used inside
    link text where nested links are illegal anyway.

    Note: deliberately does NOT call `_strip_controls` here. This function
    is invoked from inside `render_inline`'s link-substitution loop on
    text that already contains the renderer's `\\x00CODE…\\x00`
    placeholder markers; stripping at this depth would remove those
    markers and leak placeholder digits ("CODE0") into the output. The
    top-level entry points (`render_inline`, `render_markdown`) already
    stripped controls at the parse boundary.
    """
    placeholders: dict[str, str] = {}

    def stash_code(m: re.Match) -> str:
        key = f"\x00CODE{len(placeholders)}\x00"
        placeholders[key] = "<code>" + _escape(m.group(1)) + "</code>"
        return key

    s = _INLINE_CODE_RE.sub(stash_code, s)
    s = _INLINE_BOLD_RE.sub(lambda m: "\x00B" + m.group(1) + "\x00b", s)
    s = _INLINE_ITAL_RE.sub(lambda m: "\x00I" + m.group(1) + "\x00i", s)
    s = _INLINE_ITAL_UNDER_RE.sub(lambda m: "\x00I" + m.group(1) + "\x00i", s)
    s = _escape(s)
    s = s.replace("\x00B", "<strong>").replace("\x00b", "</strong>")
    s = s.replace("\x00I", "<em>").replace("\x00i", "</em>")
    for _ in range(8):
        changed = False
        for key, value in placeholders.items():
            new_s = s.replace(_escape(key), value).replace(key, value)
            if new_s != s:
                s = new_s
                changed = True
        if not changed:
            break
    return s


def _fenced_html(info: str, code: str, code_lines: bool) -> str:
    """A fenced block as HTML. With `code_lines` (the text of an entry), a
    block whose fence line says what it is (`<format> derived`, `<format>
    source license=<id>`, docs/adr/0083) stands with the line that says so
    (`components.code_block`): wherever detection code is shown, the reader
    sees beside it that nobody has run it. Every other block is plain."""
    said = reader_view.fence_line(info.strip()) if code_lines and info.strip() else None
    if said is None:
        return f"<pre><code>{_escape(code)}</code></pre>"
    return components.code_block(code, format=said[0], origin=said[1], license=said[2])


def render_markdown(md: str, *, base_url: str | None = None,
                    heading_offset: int = 0, heading_base: int | None = None,
                    anchor_prefix: str = "",
                    repo_links: tuple[str, str] | None = None,
                    code_lines: bool = False) -> str:
    """Render Markdown text to HTML. Block-level constructs:
        - headings (# .. ######)
        - paragraphs
        - unordered lists (`- ` or `* `, allowing nested by 2-space indent)
        - ordered lists (`1. `)
        - blockquotes (`> `)
        - fenced code blocks (```)
        - indented code blocks (4 spaces) · minimal
        - horizontal rules (`---` or `***`)
        - pipe tables
        - inline-only fallback for everything else.

    ``heading_offset`` demotes every heading by that many levels (capped at
    h6). Content markdown is authored as a standalone document starting at
    `#`; when it is embedded inside a page that already owns an ``<h1>`` (a
    run note on a day page, a run record on its own page), the embed passes
    an offset so the document keeps one heading outline instead of sprouting
    a second ``<h1>``. ``heading_base`` says it the other way round: render
    the document's *own* top heading at that level and everything below it
    on consecutive levels (its distinct authored levels are mapped onto
    ``heading_base``, ``heading_base + 1``, ... so an authoring gap can
    never emit a skipped level). Records differ in whether they open at
    `#` or `##`, so
    a fixed offset leaves a level skipped in half of them; a base does not.

    ``anchor_prefix`` namespaces the generated heading ids. Several run notes
    render on one day page and each carries the same
    `## Verification & coverage notes` heading; without a prefix they all
    claim the same id. Repeats *within* one document get a numeric suffix for
    the same reason: an id must be unique in a page.

    ``repo_links`` = ``(src_dir, prefix)`` is forwarded to every inline
    render (see `render_inline`): entry and run prose pass it so a link
    authored relative to the source file reaches the page that serves it.
    """
    # Strip ASCII control characters at the parse boundary. Briefs are
    # generated by an LLM from publisher prose; legitimate output never
    # contains \x00..\x08 / \x0B / \x0C / \x0E..\x1F / \x7F. A literal
    # \x00 in input would otherwise collide with the renderer's
    # `\x00CODE…\x00` / `\x00LINK…\x00` placeholder markers and could
    # smuggle attacker text into the placeholder substitution loop.
    md = _strip_controls(md)
    md = dedash_markdown(md)   # see render_inline
    lines = md.replace("\r\n", "\n").split("\n")
    # With `heading_base` the document's headings are re-levelled in reading
    # order: the first one lands on `heading_base`, and each following one is
    # a sibling of, or exactly one level below, its nearest shallower
    # ancestor. Relative nesting survives; an authoring gap (an entry whose
    # first heading is `####` while `###` appears only later) can never emit
    # a skipped level, which a fixed offset would.
    heading_stack: list[tuple[int, int]] | None = (
        [] if heading_base is not None else None
    )
    if heading_stack is not None:
        heading_offset = 0
    out: list[str] = []
    used_anchors: set[str] = set()
    i = 0
    n = len(lines)

    def is_blank(s: str) -> bool:
        return not s.strip()

    while i < n:
        line = lines[i]
        # Fenced code (```)
        if line.lstrip().startswith("```"):
            i += 1
            buf: list[str] = []
            while i < n and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1  # consume closing fence
            out.append(_fenced_html(line.lstrip()[3:], chr(10).join(buf), code_lines))
            continue
        # ATX heading
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if m:
            raw_level = len(m.group(1))
            if heading_stack is not None:
                while heading_stack and heading_stack[-1][0] >= raw_level:
                    heading_stack.pop()
                level = min(
                    (heading_stack[-1][1] + 1) if heading_stack else heading_base,
                    6,
                )
                heading_stack.append((raw_level, level))
            else:
                level = min(raw_level + heading_offset, 6)
            text = m.group(2)
            anchor = _unique_anchor(anchor_prefix + slugify(text), used_anchors)
            rendered = render_inline(text, base_url=base_url, repo_links=repo_links)
            out.append(f'<h{level} id="{anchor}">{rendered}</h{level}>')
            i += 1
            continue
        # Horizontal rule
        if re.match(r"^\s*([-*_])\s*\1\s*\1\s*$", line) or re.match(r"^---+$", line.strip()):
            out.append("<hr/>")
            i += 1
            continue
        # Pipe table — needs a header row + separator row.
        if (
            line.lstrip().startswith("|")
            and i + 1 < n
            and re.match(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?\s*$", lines[i + 1])
        ):
            head_cells = [c.strip() for c in line.strip().strip("|").split("|")]
            sep_cells = [c.strip() for c in lines[i + 1].strip().strip("|").split("|")]
            # A right column gets a class: the policy of every page refuses an inline style.
            marks = [' class="num"' if s.endswith(":") and not s.startswith(":") else "" for s in sep_cells]
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            out.append('<div class="table-wrap"><table>')
            out.append("<thead><tr>")
            for idx, h in enumerate(head_cells):
                out.append(f'<th{marks[idx] if idx < len(marks) else ""}>{render_inline(h, base_url=base_url, repo_links=repo_links)}</th>')
            out.append("</tr></thead><tbody>")
            for row in rows:
                out.append("<tr>")
                for idx, c in enumerate(row):
                    out.append(f'<td{marks[idx] if idx < len(marks) else ""}>{render_inline(c, base_url=base_url, repo_links=repo_links)}</td>')
                out.append("</tr>")
            out.append("</tbody></table></div>")
            continue
        # Blockquote
        if line.lstrip().startswith(">"):
            buf2: list[str] = []
            while i < n and (lines[i].lstrip().startswith(">") or (buf2 and not is_blank(lines[i]))):
                buf2.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            # UPDATE-block extension: when an item opens with the
            # `> **UPDATE (originally covered ...):**` callout, the agent
            # routinely writes the body that follows as plain paragraphs
            # rather than as `> `-prefixed lines, so the rendered HTML
            # closes the blockquote after the label and leaves the
            # update content visually outside the callout. Detect that
            # shape and absorb the following paragraphs into the same
            # blockquote until we hit a heading, HR, fenced code,
            # another blockquote, or a metadata-footer line.
            extras_class = ""
            if buf2 and re.search(r"\*\*UPDATE\b", buf2[0]):
                extras_class = ' class="callout-update"'
                while i < n:
                    la = lines[i]
                    stripped = la.lstrip()
                    if not stripped:
                        buf2.append("")
                        i += 1
                        continue
                    if (stripped.startswith("#")
                            or stripped.startswith("```")
                            or re.match(r"^\s*([-*_])\s*\1\s*\1\s*$", la)
                            or re.match(r"^---+$", stripped)
                            or re.match(r"^[—-]\s*\*", stripped)
                            or stripped.startswith(">")):
                        break
                    buf2.append(la)
                    i += 1
                while buf2 and not buf2[-1].strip():
                    buf2.pop()
            inner = render_markdown("\n".join(buf2), base_url=base_url, repo_links=repo_links, code_lines=code_lines)
            out.append(f"<blockquote{extras_class}>{inner}</blockquote>")
            continue
        # Unordered list
        if re.match(r"^[-*]\s+\S", line.lstrip()):
            buf3: list[tuple[int, str]] = []
            while i < n:
                ll = lines[i]
                is_item = bool(re.match(r"^[-*]\s+\S", ll.lstrip()))
                if not is_item and not (buf3 and _list_continues(lines, i, _UL_ITEM_RE)):
                    break
                if not is_item and not ll.strip():
                    # Blank line inside the list: remember the paragraph
                    # break, then keep collecting.
                    ind0, txt = buf3[-1]
                    if not txt.endswith("\n"):
                        buf3[-1] = (ind0, txt + "\n")
                    i += 1
                    continue
                indent = len(ll) - len(ll.lstrip())
                m_li = re.match(r"^[-*]\s+(.*)$", ll.lstrip())
                if m_li:
                    buf3.append((indent, m_li.group(1)))
                    i += 1
                elif buf3 and ll.lstrip().startswith("```"):
                    block, i = _take_fence(lines, i)
                    ind0, txt = buf3[-1]
                    buf3[-1] = (ind0, txt + "\n" + block)
                else:
                    # continuation line: append to last item
                    if buf3:
                        ind0, txt = buf3[-1]
                        buf3[-1] = (ind0, txt + "\n" + ll.strip())
                    i += 1
            out.append(_render_list(buf3, ordered=False, base_url=base_url, repo_links=repo_links, code_lines=code_lines))
            continue
        # Ordered list
        if re.match(r"^\d+\.\s+\S", line.lstrip()):
            buf4: list[tuple[int, str]] = []
            first_no = int(re.match(r"^(\d+)\.", line.lstrip()).group(1))
            while i < n:
                ll = lines[i]
                is_item = bool(re.match(r"^\d+\.\s+\S", ll.lstrip()))
                if not is_item and not (buf4 and _list_continues(lines, i, _OL_ITEM_RE)):
                    break
                if not is_item and not ll.strip():
                    ind0, txt = buf4[-1]
                    if not txt.endswith("\n"):
                        buf4[-1] = (ind0, txt + "\n")
                    i += 1
                    continue
                indent = len(ll) - len(ll.lstrip())
                m_li = re.match(r"^\d+\.\s+(.*)$", ll.lstrip())
                if m_li:
                    buf4.append((indent, m_li.group(1)))
                    i += 1
                elif buf4 and ll.lstrip().startswith("```"):
                    block, i = _take_fence(lines, i)
                    ind0, txt = buf4[-1]
                    buf4[-1] = (ind0, txt + "\n" + block)
                else:
                    if buf4:
                        ind0, txt = buf4[-1]
                        buf4[-1] = (ind0, txt + "\n" + ll.strip())
                    i += 1
            out.append(_render_list(buf4, ordered=True, base_url=base_url,
                                    start=first_no, repo_links=repo_links, code_lines=code_lines))
            continue
        # Blank line
        if is_blank(line):
            i += 1
            continue
        # Paragraph: gather until blank
        buf5: list[str] = [line]
        i += 1
        while i < n and not is_blank(lines[i]) and not lines[i].lstrip().startswith(("#", ">", "```", "- ", "* ", "|")):
            # also bail on ordered list start
            if re.match(r"^\d+\.\s+\S", lines[i].lstrip()):
                break
            if re.match(r"^---+$", lines[i].strip()):
                break
            buf5.append(lines[i])
            i += 1
        para = "\n".join(buf5).strip()
        if para:
            out.append(f"<p>{render_inline(para, base_url=base_url, repo_links=repo_links)}</p>")

    return "\n".join(out)


# Callout labels we lift out of paragraph prose into a styled aside block.
# These are conventional editorial markers in the brief:
# the "Defender takeaway" line is the operationally-actionable summary
# closing every item, "Action items" / "Detection guidance" / "Hunting
# hints" are occasional auxiliary callouts. By promoting the
# `<strong>Label:</strong>` run into `<aside class="callout
# callout--takeaway">…</aside>`, the brief reader gets a visual anchor
# at the bottom of each item without the agent having to learn new
# Markdown syntax. The label may open the paragraph or sit mid-paragraph
# (single-paragraph entry bodies close with the takeaway inline); any
# prose before the label stays behind as its own <p>.
_CALLOUT_LABELS = {
    "defender takeaway":  "callout--takeaway",
    "defender note":      "callout--takeaway",
    "defender action":    "callout--takeaway",
    "action":             "callout--action",
    "action item":        "callout--action",
    "action items":       "callout--action",
    "detection guidance": "callout--detection",
    "detection":          "callout--detection",
    "hunting hints":      "callout--detection",
    "hunting hint":       "callout--detection",
    # `**Exposure:**`: who is affected and how to tell (the actionability
    # contract's first closing line), in the info tint.
    "exposure":           "callout--exposure",
}
_CALLOUT_LABEL_RE = re.compile(
    r"<p>(?P<pre>(?:(?!</p>).)*?)<strong>\s*(?P<label>"
    + "|".join(re.escape(lbl) for lbl in _CALLOUT_LABELS)
    + r")\s*[:—–-]\s*</strong>(?P<rest>.*?)</p>",
    re.IGNORECASE | re.DOTALL,
)


def enhance_brief_item_html(html: str) -> str:
    """Promote `**Defender takeaway:**`-style bold-label runs inside
    rendered brief items into structured callout asides.

    The agent writes the operational summary at the close of each item
    with a bold label — either as its own paragraph or, in
    single-paragraph entry bodies, mid-paragraph after the narrative.
    The renderer has already turned that into
    `<p>[…prose… ]<strong>Label:</strong> …</p>`. Lift the labelled run
    into an `<aside class="callout callout--takeaway">` so the
    stylesheet can give it dedicated visual weight (accent border, label
    badge) without changing how the agent writes briefs; any prose
    before the label is re-emitted as its own `<p>`.

    Idempotent · calling twice has no effect because the regex requires
    the `<strong>Label:</strong>` run inside a `<p>` wrapper, and the
    transform leaves the label inside an `<aside>` instead."""

    def _wrap(m: re.Match[str]) -> str:
        raw_label = m.group("label").strip()
        cls = _CALLOUT_LABELS.get(raw_label.lower(), "callout--takeaway")
        # Title-case the label so "defender takeaway" → "Defender takeaway"
        # but preserve "Defender Takeaway" if the agent already cased it.
        display = raw_label if raw_label[:1].isupper() else raw_label.capitalize()
        pre = m.group("pre").strip()
        pre_html = f"<p>{pre}</p>" if pre else ""
        rest = m.group("rest").strip()
        # The label now stands alone, so the body starts a sentence: capitalise
        # its first letter ("review GPO-write..." -> "Review ..."), never
        # inside a code span or a link.
        rest = re.sub(
            r"^((?:\s|<(?!code|a[\s>])[^>]+>)*)([a-z])",
            lambda mm: mm.group(1) + mm.group(2).upper(), rest, count=1,
        )
        return (
            f'{pre_html}'
            f'<aside class="callout {cls}" role="note">'
            f'<span class="callout__label">{_escape(display)}</span>'
            f'<div class="callout__body">{rest}</div>'
            f'</aside>'
        )

    return _CALLOUT_LABEL_RE.sub(_wrap, html)


_DETECT_CALLOUT = '<aside class="callout callout--detection" role="note">'


def _callout_takes_list(html: str) -> str:
    """The card of an entry in the list form: the list that follows the
    Detection label goes into the box of that label. The template writes the
    label on a line of its own, so the box would stand empty above its list."""
    out, at = "", 0
    while True:
        box = html.find(_DETECT_CALLOUT, at)
        end = html.find("</div></aside>", box) if box >= 0 else -1
        if end < 0:
            return out + html[at:]
        after = end + len("</div></aside>")
        rest = html[after:].lstrip("\n")
        if not rest.startswith("<ul>"):
            out, at = out + html[at:after], after
            continue
        # the list closes where its own tags balance: an item may hold a list
        depth, i = 0, 0
        for m in re.finditer(r"<(/?)ul\b[^>]*>", rest):
            depth += -1 if m.group(1) else 1
            if depth == 0:
                i = m.end()
                break
        if not i:
            return out + html[at:]
        out += html[at:end] + rest[:i] + "</div></aside>"
        html, at = html[:after] + rest[i:], after


_UL_ITEM_RE = re.compile(r"^[-*]\s+\S")
_OL_ITEM_RE = re.compile(r"^\d+\.\s+\S")


def _list_continues(lines: list[str], i: int, item_re: "re.Pattern[str]") -> bool:
    """Does line ``i`` keep an open list going?

    Indented non-blank lines continue the current item (the long-standing
    rule). A *blank* line keeps the list open when the next non-blank line
    is either an indented continuation (prose or a fenced block belonging to
    the item) or the next marker of the same list. Without that, a list
    written with air between its items was cut into one list per item, which
    restarted `<ol>` numbering at 1 on every step."""
    ln = lines[i]
    if ln.strip():
        return ln.startswith("  ")
    for j in range(i + 1, len(lines)):
        nxt = lines[j]
        if not nxt.strip():
            continue
        if nxt.startswith("  "):
            return True
        return bool(item_re.match(nxt))
    return False


def _take_fence(lines: list[str], i: int) -> tuple[str, int]:
    """Consume the fenced block that opens at ``lines[i]`` and return it
    (dedented to the fence's own indent) plus the index after it."""
    opener = lines[i]
    pad = len(opener) - len(opener.lstrip())
    block = [opener.lstrip()]
    i += 1
    while i < len(lines) and not lines[i].lstrip().startswith("```"):
        ln = lines[i]
        block.append(ln[pad:] if ln[:pad].strip() == "" else ln.lstrip())
        i += 1
    if i < len(lines):
        block.append("```")
        i += 1
    return "\n".join(block), i


def _render_list_item(text: str, *, base_url: str | None,
                      repo_links: tuple[str, str] | None = None, code_lines: bool = False) -> str:
    """Render one list item.

    A single-paragraph item is inline-rendered exactly as before. An item
    that carries a fenced block or a paragraph break renders as prose +
    `<pre><code>` + further `<p>` paragraphs, so code keeps its formatting
    and continuation prose keeps its break instead of collapsing into the
    first sentence."""
    text = text.strip("\n")
    if "```" not in text and "\n\n" not in text:
        return render_inline(text, base_url=base_url, repo_links=repo_links)
    parts: list[str] = []

    def flush(prose: str) -> None:
        for chunk in re.split(r"\n\s*\n", prose):
            chunk = chunk.strip()
            if not chunk:
                continue
            html = render_inline(chunk, base_url=base_url, repo_links=repo_links)
            parts.append(html if not parts else f"<p>{html}</p>")

    buf: list[str] = []
    lines = text.split("\n")
    k = 0
    while k < len(lines):
        if lines[k].lstrip().startswith("```"):
            flush("\n".join(buf))
            buf = []
            info = lines[k].lstrip()[3:]
            k += 1
            code: list[str] = []
            while k < len(lines) and not lines[k].lstrip().startswith("```"):
                code.append(lines[k])
                k += 1
            k += 1  # closing fence
            parts.append(_fenced_html(info, chr(10).join(code), code_lines))
            continue
        buf.append(lines[k])
        k += 1
    flush("\n".join(buf))
    return "".join(parts)


def _render_list(items: list[tuple[int, str]], *, ordered: bool, base_url: str | None,
                 start: int = 1, repo_links: tuple[str, str] | None = None, code_lines: bool = False) -> str:
    """Render a (flat) Markdown list. Nested lists are emitted by treating
    a deeper-indented run as a nested list inside the prior <li>.

    ``start`` carries the first marker's number: the prompts number their
    phase steps from `0.`, and prose that says "step 3" has to match the
    number the reader sees."""
    tag = "ol" if ordered else "ul"
    if not items:
        return f"<{tag}></{tag}>"
    base_indent = items[0][0]
    open_tag = f'<ol start="{start}">' if (ordered and start != 1) else f"<{tag}>"
    out = [open_tag]
    n = len(items)
    j = 0
    while j < n:
        indent, text = items[j]
        if indent > base_indent:
            # Collect the nested run
            nested: list[tuple[int, str]] = []
            while j < n and items[j][0] > base_indent:
                nested.append(items[j])
                j += 1
            # Re-base the indents and recurse
            min_indent = min(i for i, _ in nested)
            nested_re = [(ind - min_indent, t) for ind, t in nested]
            inner = _render_list(nested_re, ordered=False, base_url=base_url,
                                 repo_links=repo_links, code_lines=code_lines)
            # Append inner to the previous li
            if out and out[-1].endswith("</li>"):
                out[-1] = out[-1][: -len("</li>")] + inner + "</li>"
            else:
                out.append(f"<li>{inner}</li>")
            continue
        # Render the item; if its body has a paragraph break, expand
        rendered = _render_list_item(text, base_url=base_url, repo_links=repo_links, code_lines=code_lines)
        out.append(f"<li>{rendered}</li>")
        j += 1
    out.append(f"</{tag}>")
    return "".join(out)


# === ATOMIC WRITE ======================================================

_WRITE_COUNTER = {"writes": 0, "skips": 0, "deleted": 0}
_WRITTEN_PATHS: set[Path] = set()


def atomic_write_text(path: Path, content: str) -> bool:
    """Write `content` to `path` via temp + os.replace. Returns True if the
    on-disk bytes changed (or the file did not previously exist), False if
    `content` matched what was already on disk (no write). The bool drives
    the determinism check at the end of the build."""
    path.parent.mkdir(parents=True, exist_ok=True)
    _WRITTEN_PATHS.add(path.resolve())
    encoded = content.encode("utf-8")
    if path.exists():
        try:
            existing = path.read_bytes()
        except OSError:
            existing = b""
        if existing == encoded:
            _WRITE_COUNTER["skips"] += 1
            return False
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(encoded)
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    _WRITE_COUNTER["writes"] += 1
    return True


def atomic_write_bytes(path: Path, data: bytes) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    _WRITTEN_PATHS.add(path.resolve())
    if path.exists():
        try:
            existing = path.read_bytes()
        except OSError:
            existing = b""
        if existing == data:
            _WRITE_COUNTER["skips"] += 1
            return False
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    _WRITE_COUNTER["writes"] += 1
    return True


def prune_orphans(out: Path) -> None:
    """Walk the output tree; delete any file we did not (re)write this
    run. Empty directories left behind are removed too. Called at the
    very end of a successful build so a partial / aborted build never
    deletes anything."""
    expected = _WRITTEN_PATHS
    # Compare resolved paths to be safe.
    for p in list(out.rglob("*")):
        if p.is_file():
            if p.resolve() not in expected:
                try:
                    p.unlink()
                    _WRITE_COUNTER["deleted"] += 1
                except OSError:
                    pass
    # Drop empty dirs (deepest first).
    for p in sorted(out.rglob("*"), key=lambda x: -len(x.parts)):
        if p.is_dir():
            try:
                p.rmdir()
            except OSError:
                pass  # not empty, fine


# === HTML LAYOUT / TEMPLATES ===========================================
#
# The DOM emitted here mirrors the previous SPA's render.js so the
# existing CSS (entity-list, panel, data table, brief-layout, brief-cited,
# cite-list, e-meta, e-tag, badges) renders cleanly. The user-facing
# difference vs. the previous SPA is that all content is now in HTML on
# first paint (no JS-driven rendering, no Markdown fetched-and-parsed
# client-side). JS still handles topbar wiring, search autocomplete,
# list-page filter chips, and the brief-page tag/region/section toggles.

# Umami analytics — config-driven via config/branding.yaml `analytics:`.
# `provider: "umami"` injects the snippet on every page and allows exactly
# the hosts it needs in the CSP; `provider: "none"` is the one-line off switch —
# no snippet, first-party-only CSP. umami_snippet and CSP_META below are
# BUILT from the same constants so the script's loader host and the CSP's
# allowed hosts can never silently drift apart again.
#
# With `script_file` the tracker is a file of this site (site/assets/vendor/),
# loaded with the sha384 of vendor/HASHES as its integrity attribute. No other
# host can then run code in a reader's browser. The script takes its collector
# from `data-host-url` on its own tag, so the snippet names the beacon host
# there and nothing depends on the default built into the file.
#
# REGRESSION GUARD (2026-06-20). The loader served from UMAMI_SCRIPT_HOST
# (`cloud.umami.is/script.js`) POSTs its pageview beacon to a *different*
# host — `gateway.umami.is/api/send` (the script's built-in default; see the
#   const K=`${(x||"https://gateway.umami.is").replace(/\/$/,"")}/api/send`
# in the minified loader). The CSP `connect-src` MUST list that beacon host
# or the browser silently blocks every beacon: the script loads fine and not
# one pageview is recorded. The original integration hard-coded the now-RETIRED
# `api-gateway.umami.dev` beacon host and nothing tied the CSP to the loader's
# real endpoint, so the mismatch shipped from the very first commit and went
# undetected until analytics were noticed to be empty. Before ever changing
# UMAMI_BEACON_HOST, re-derive it from the live script (the `/api/send` default
# host above) — do not trust memory/training data for this value. The
# import-time assertion after CSP_META holds the policy to it on every build (including the deploy-site
# CI step, which runs `python3 site/build.py`).
ANALYTICS_ENABLED = BRANDING["analytics"]["provider"] == "umami"
# The footer's privacy line must stay true to the analytics switch:
# Umami is cookieless aggregate counting, which is still measurement.
# One sentence says what is counted and links the page that explains it.
ANALYTICS_EVENTS = ANALYTICS_ENABLED and BRANDING["analytics"]["events"] != "off"
_FOOTER_PRIVACY = (
    f"This site counts page views{' and some clicks' if ANALYTICS_EVENTS else ''}, without cookies"
    if ANALYTICS_ENABLED else "No cookies, no tracking"
)
UMAMI_WEBSITE_ID = BRANDING["analytics"]["umami"]["website_id"].strip()
UMAMI_SCRIPT_FILE = BRANDING["analytics"]["umami"]["script_file"].strip() if ANALYTICS_ENABLED else ""
UMAMI_SCRIPT_HOST = BRANDING["analytics"]["umami"]["script_host"].strip().rstrip("/")
UMAMI_BEACON_HOST = BRANDING["analytics"]["umami"]["beacon_host"].strip().rstrip("/")


def vendor_integrity(fname: str) -> str:
    """The `integrity` value of a file in site/assets/vendor/, from its sha384
    line in HASHES. `verify_vendored_hashes` holds the file to that line and
    the self-check holds the copy in the output to it. No line, no build: a
    page never names a file nobody pinned."""
    text = (SITE / "assets" / "vendor" / "HASHES").read_text(encoding="utf-8")
    m = re.search(rf"^sha384\s+{re.escape(fname)}\s+([0-9a-f]{{96}})\s*$", text, re.M)
    if not m:
        raise SystemExit(f"site/assets/vendor/HASHES has no sha384 line for {fname}")
    return "sha384-" + base64.b64encode(bytes.fromhex(m.group(1))).decode("ascii")


UMAMI_INTEGRITY = vendor_integrity(UMAMI_SCRIPT_FILE) if UMAMI_SCRIPT_FILE else ""
# The one host that counts: the branding's site.url, never the SITE_URL of a
# trial build. A browser reports a name with an umlaut in its xn-- form.
ANALYTICS_HOST = (urllib.parse.urlsplit(DEFAULT_SITE_URL).hostname or "").encode("idna").decode("ascii")
# The tag sends nothing by itself. assets/js/track.js asks it to, and reads
# from these attributes what the config says (docs/analytics.md).
UMAMI_GATE_ATTRS = f'data-domains="{ANALYTICS_HOST}" data-auto-track="false"' + (
    "" if BRANDING["analytics"]["human_signal"] != "off" else ' data-human-signal="off"') + (
    "" if BRANDING["analytics"]["events"] != "off" else ' data-events="off"')
# Every event a script may send. The same list stands in track.js, with the
# properties of each.
TRACK_EVENTS = ("copy-ticket", "copy-link", "copy-tasks", "download", "filter", "window", "open-external")


def track_problems(scripts: dict[str, str]) -> list[str]:
    """What the site's scripts (path -> text) would send that they may not:
    track.js holds another list of events than TRACK_EVENTS, a script names an
    event outside it or not as a plain string, or it calls the tracker itself
    and so passes the gate by."""
    out: list[str] = []
    for name, text in sorted(scripts.items()):
        if name.rsplit("/", 1)[-1] == "track.js":
            block = re.search(r"var EVENTS = \{\n(.*?)\n  \};", text, re.S)
            got = re.findall(r"^    '([^']+)':", block.group(1), re.M) if block else []
            if sorted(got) != sorted(TRACK_EVENTS):
                out.append(f"{name} knows the events {got}, site/build.py TRACK_EVENTS {list(TRACK_EVENTS)}")
        elif "umami" in text:
            out.append(f"{name} names the tracker · only track.js may call it, use window.siteEvent")
        for arg in re.findall(r"\bsiteEvent\s*\(\s*([^,)]*)", text):
            if arg.strip()[1:-1] not in TRACK_EVENTS or arg.strip()[0] not in "'\"":
                out.append(f"{name} sends the event {arg.strip() or 'without a name'} · allowed are, as plain strings, "
                           + ", ".join(TRACK_EVENTS))
    return out


def umami_snippet(*, pfx: str, cachebust: str) -> str:
    """The analytics tags of one page, "" with analytics off: the tracker, and
    after it the script that decides when it sends."""
    if not ANALYTICS_ENABLED:
        return ""
    src = (f'src="{pfx}assets/vendor/{UMAMI_SCRIPT_FILE}?v={cachebust}" integrity="{UMAMI_INTEGRITY}" '
           f'crossorigin="anonymous" data-host-url="{UMAMI_BEACON_HOST}" ' if UMAMI_SCRIPT_FILE
           else f'src="{UMAMI_SCRIPT_HOST}/script.js" ')
    return (f'<script defer {src}data-website-id="{UMAMI_WEBSITE_ID}" data-exclude-search="true" {UMAMI_GATE_ATTRS}></script>\n'
            f'<script defer src="{pfx}assets/js/track.js?v={cachebust}"></script>')


# The policy names what a page may load and refuses the rest: no frame, no
# worker, no media, no <base>. `data:` images are the icons of site.css. The
# fonts are for a rebrand (site/branding/custom.css), upstream has none.
# No page asks GitHub for anything: the build reads the count of stars and
# writes it into the bar.
_CSP_UMAMI_SCRIPT = f" {UMAMI_SCRIPT_HOST}" if ANALYTICS_ENABLED and not UMAMI_SCRIPT_FILE else ""
_CSP_SCRIPT_SRC = "'self'" + _CSP_UMAMI_SCRIPT
_CSP_CONNECT_SRC = "'self'" + _CSP_UMAMI_SCRIPT + (
    f" {UMAMI_BEACON_HOST}" if ANALYTICS_ENABLED else ""
)
CSP_META = (
    '<meta http-equiv="Content-Security-Policy" content='
    f"\"default-src 'none'; script-src {_CSP_SCRIPT_SRC}; "
    "style-src 'self'; img-src 'self' data:; font-src 'self'; manifest-src 'self'; "
    f"connect-src {_CSP_CONNECT_SRC}; "
    "object-src 'none'; base-uri 'none'; form-action 'none'; "
    'upgrade-insecure-requests" />'
)

# Structural guard — runs at import, so a bad edit aborts `python3 site/build.py`
# (and the deploy) with a clear message before a single page is written, rather
# than shipping a CSP that silently blocks analytics. Deterministic: a pure
# function of the constants above, never of brief content, so it can never
# false-positive on editorial drift.
if ANALYTICS_ENABLED:
    assert UMAMI_SCRIPT_FILE or UMAMI_SCRIPT_HOST in CSP_META, "CSP is missing the Umami script host (script-src/connect-src)"
    assert UMAMI_BEACON_HOST in CSP_META, (
        f"CSP connect-src is missing the Umami beacon host {UMAMI_BEACON_HOST!r}; "
        "the loader POSTs pageviews to <beacon-host>/api/send and the browser blocks "
        "every beacon otherwise (analytics silently dead)"
    )
else:
    assert umami_snippet(pfx="", cachebust="") == "" and "umami" not in CSP_META, (
        "analytics.provider is 'none' but an analytics host survived into the "
        "snippet or CSP · the off switch must remove every third-party origin"
    )

# --- Branding-driven template fragments ---------------------------------
#
# Each helper resolves to the built-in upstream default when the matching
# config/branding.yaml value is empty, and to the operator's override
# (a file under site/branding/, copied to /branding/ in the output) when
# set. Byte-identical to the pre-branding template in the default state.

_FAVICON_FILE = BRANDING["logo"]["favicon"].strip()
_FAVICON_TEXT = BRANDING["logo"]["favicon_text"].strip()


def icon_files() -> dict[str, bytes]:
    """The icon files at the root of the site, by name: none when
    `logo.favicon` names a file, one SVG with the letters of
    `logo.favicon_text` when it has some, else the mark of the header in
    every size (site/icons.py)."""
    if _FAVICON_FILE:
        return {}
    logo = BRANDING["logo"]
    if _FAVICON_TEXT:
        return {"icon.svg": branding_config.favicon_text_svg(BRANDING).encode("utf-8")}
    return icons.files(logo["favicon_bg"].strip(), logo["favicon_fg"].strip(), name=SITE_NAME, theme=THEME_COLOR_DARK)


ICON_FILES = icon_files()


def _branding_asset_url(rel: str, *, pfx: str, cachebust: str) -> str:
    return f"{pfx}branding/{_escape(rel)}?v={cachebust}"


def _brand_mark_html(*, pfx: str, cachebust: str) -> str:
    rel = BRANDING["logo"]["header_mark"].strip()
    if rel:
        return (
            f'<img src="{_branding_asset_url(rel, pfx=pfx, cachebust=cachebust)}" alt="" />'
        )
    return components.BRAND_MARK


def _icon_links(*, pfx: str, cachebust: str) -> str:
    """The `<link>`s to the icon files, only to those that exist."""
    if _FAVICON_FILE:
        return f'<link rel="icon" href="{_branding_asset_url(_FAVICON_FILE, pfx=pfx, cachebust=cachebust)}" />'
    links = (("favicon.ico", 'rel="icon" sizes="32x32"'), ("icon.svg", 'rel="icon" type="image/svg+xml"'),
             ("apple-touch-icon.png", 'rel="apple-touch-icon"'), ("site.webmanifest", 'rel="manifest"'))
    return "\n".join(f'<link {rel} href="{pfx}{name}" />' for name, rel in links if name in ICON_FILES)


def _branding_css_links(*, pfx: str, cachebust: str) -> str:
    """Extra stylesheet <link>s after site.css: the generated theme
    override (assets/css/branding.css) and the operator's free-form
    site/branding/custom.css · each only when it exists."""
    links = ""
    if BRANDING_CSS:
        links += f'\n<link rel="stylesheet" href="{pfx}assets/css/branding.css?v={cachebust}" />'
    if HAS_CUSTOM_CSS:
        links += f'\n<link rel="stylesheet" href="{pfx}branding/custom.css?v={cachebust}" />'
    return links


_COPYRIGHT_NOTE = " ".join(BRANDING["site"]["copyright_note"].split())
# Stars of the repository, read once by main() before the first page is
# written. None when the build could not read them: the link stands alone.
GITHUB_STARS: int | None = None


def _shell(*, pfx: str, cachebust: str) -> components.Shell:
    """What every page has in common, from config/branding.yaml."""
    note = _escape(_COPYRIGHT_NOTE)
    owner = f"© {datetime.now(timezone.utc).year} {_escape(SITE_NAME)}"
    counted = f"{_FOOTER_PRIVACY}."
    return components.Shell(
        name=SITE_NAME, strong=WORDMARK_STRONG, accent=WORDMARK_ACCENT,
        notice_html=AI_BAR_HTML, notice_link=AI_BAR_LINK_LABEL,
        briefs=(("live", "", NAV_LIVE_LABEL), ("daily", LATEST_DAY_REL, NAV_DAILY_LABEL), ("changes", "changes/", NAV_CHANGES_LABEL)),
        repo=github_repo(), stars=GITHUB_STARS, mark_html=_brand_mark_html(pfx=pfx, cachebust=cachebust),
        feedback_url=_feedback_url("/choose"),
        footer=(
            f"{owner}{', ' if note[:1].islower() else '. '}{note}" if note else f"{owner}.",
            _escape(FOOTER_TAGLINE),
            f'<a href="{pfx}about/docs/analytics/">{counted}</a>' if ANALYTICS_ENABLED else counted,
        ))


# === STRUCTURED DATA (JSON-LD) ==========================================
# schema.org JSON-LD emitted as non-executable <script type="application/ld+json">
# data islands. They help Google understand each page (Article dates, site
# identity, breadcrumbs) and give AI answer engines a clean, grounded model of
# the content. The build's inline-<script> CSP self-check already exempts the
# ld+json type, and every string is unicode-escaped below so entry-derived
# text can never break out of the <script> element. Identity fields come from
# the branding constants — never a literal — so a fork rebrands from config.


def _json_ld_script(obj: dict[str, Any]) -> str:
    """Serialize one JSON-LD object into a non-executable ld+json data island.

    `<`, `>` and `&` are unicode-escaped (valid JSON) so an entry title or
    summary containing markup can never terminate the <script> element or
    inject executable content."""
    payload = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    payload = (
        payload.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    )
    return f'<script type="application/ld+json">{payload}</script>'


def _ld_org(site_url: str) -> dict[str, Any]:
    """The publisher/author Organization node (the autonomous pipeline).

    Used as both `author` and `publisher` on Article nodes — authorship is
    honestly the pipeline itself (disclosed site-wide via the AI-provenance
    bar and each entry's PROVENANCE block)."""
    org = {"@type": "Organization", "name": SITE_NAME, "url": site_url}
    return {**org, "sameAs": [f"https://github.com/{github_repo()}"]} if github_repo() else org


def _ld_breadcrumb(trail: list[tuple[str, str]]) -> dict[str, Any]:
    """A BreadcrumbList from an explicit (name, absolute-url) trail. Explicit
    (not URL-derived) so every crumb points at a page that actually exists —
    several path prefixes (e.g. /entries/, /tags/) have no landing page."""
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
            for i, (name, url) in enumerate(trail)
        ],
    }


def _ld_website(site_url: str) -> dict[str, Any]:
    """The WebSite entity — declares the site's name, canonical URL, language
    and publisher for the home page (helps search engines resolve the site
    name shown in results)."""
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE_NAME,
        "url": site_url,
        "description": HOME_META_DESCRIPTION,
        "inLanguage": SITE_LANG,
        "publisher": {"@type": "Organization", "name": SITE_NAME, "url": site_url},
    }


def _ld_home(site_url: str) -> list[dict[str, Any]]:
    org = {"@context": "https://schema.org", **_ld_org(site_url)}
    return [_ld_website(site_url), org]


def _ld_article(
    entry: dict[str, Any],
    *,
    canonical: str,
    site_url: str,
    registry: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """An Article/TechArticle node for a per-finding entry permalink.

    datePublished is the entry's `discovered_at` (first publication);
    dateModified is `updated_at` — the latest changelog record — when the
    entry has been updated, else the same moment. `about` links the CVEs
    and registered entities the finding concerns; `keywords` carries the
    tags and regions."""
    title = str(entry.get("title") or entry["id"])
    published = str(entry.get("discovered_at") or "")
    modified = str(entry.get("updated_at") or published)
    kind = str(entry.get("kind") or "")
    atype = "TechArticle" if kind in ("vulnerability", "research") else "Article"
    about: list[dict[str, Any]] = [
        {"@type": "Thing", "name": cid} for cid in entry_cve_ids(entry)
    ]
    for key in entry.get("entities") or []:
        key = content_model.resolve_entity_key(registry or {}, str(key))
        name = ((registry or {}).get(key) or {}).get("name") or str(key)
        about.append({"@type": "Thing", "name": name})
    obj: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": atype,
        "headline": title[:110],
        "name": title,
        "description": (entry.get("summary") or entry.get("headline") or "").strip()[:300],
        "url": canonical,
        "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
        "datePublished": published,
        "dateModified": modified,
        "inLanguage": SITE_LANG,
        "isAccessibleForFree": True,
        "author": _ld_org(site_url),
        "publisher": _ld_org(site_url),
    }
    keywords = list(entry.get("tags") or []) + list(entry.get("regions") or [])
    if keywords:
        obj["keywords"] = ", ".join(str(k) for k in keywords)
    if about:
        obj["about"] = about
    return obj


def _ld_collection(
    *,
    name: str,
    description: str,
    canonical: str,
    site_url: str,
    items: list[tuple[str, str]] | None = None,
) -> dict[str, Any]:
    """A CollectionPage node for a day brief or an index page. `items`
    is an optional (absolute-url, name) list, rendered as a bounded ItemList
    so answer engines can enumerate the entries a listing page collects."""
    obj: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": name,
        "url": canonical,
        "description": description,
        "inLanguage": SITE_LANG,
        "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": site_url},
    }
    if items:
        capped = items[:50]
        obj["mainEntity"] = {
            "@type": "ItemList",
            "numberOfItems": len(items),
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": u, "name": n}
                for i, (u, n) in enumerate(capped)
            ],
        }
    return obj


# Pages for a reader who follows a link, not for a search result: the page of
# one run, one source, one decision record, one measurement and one
# instruction. They say "noindex, follow" and stay out of the sitemap.
_NOT_FOR_SEARCH = re.compile(r"(?:runs|sources|about/prompts|about/docs/adr|about/docs/measurements)/[^/]+/")
# And the page of a name that says nothing its one finding does not say
# (`says_little`). main() fills it before it writes a page.
_LITTLE_TO_SAY: set[str] = set()


def for_search(rel_url: str) -> bool:
    """Whether a page of this address belongs in a search result. The head of
    the page and the sitemap ask the same question here."""
    return rel_url not in _LITTLE_TO_SAY and not _NOT_FOR_SEARCH.fullmatch(rel_url)


def says_little(entity: dict[str, Any], matching_entries: list[dict[str, Any]]) -> bool:
    """Whether the page of a name holds the name and at most one finding: no
    description, no technique, no other name. A CVE has its record."""
    title = str(entity.get("title") or entity.get("key") or "")
    about = _text_key(_strip_md_emphasis(str(entity.get("summary") or "")))
    subjects = _entity_subject_entries(entity, matching_entries)
    return entity.get("type") != "cve" and (not subjects or len(subjects) == 1 and about in (
        "", _text_key(title), _text_key(_entry_name(subjects[0]))) and not any(entity.get(k) for k in ("techniques", "relation_rows", "related_entities")))


def head_words(title: str, description: str, rel_url: str) -> tuple[str, str]:
    """The title and the description of a page as a search result shows them.
    The page of a topic, region or sector whose title is only its name says
    that it holds findings (a topic and a page of the menu can share a name).
    A page of a name that has nothing to say about it says what stands there.
    No description is longer than 155 characters."""
    name = title.removesuffix(f" · {SITE_NAME}")
    if re.fullmatch(r"(?:tags|regions|sectors)/[^/]+/", rel_url) and "finding" not in name.lower():
        title = head_title(f"{name}: all findings")
    if rel_url.startswith("entities/") and description.strip().casefold() in ("", name.casefold()):
        description = (f"Findings about {name}: which versions are affected, what is exploited and which update fixes it."
                       if urllib.parse.unquote(rel_url).startswith("entities/product:") else
                       f"Findings about {name}, each checked against its source.")
    return title, components.cut_sentence(description)


def _search_console_tags() -> str:
    """The ownership marks of search engines (`search:` in
    config/branding.yaml), on the home page only. Empty values give none."""
    marks = (("google-site-verification", BRANDING["search"]["google"]), ("msvalidate.01", BRANDING["search"]["bing"]))
    return "".join(f'\n<meta name="{name}" content="{_escape(value.strip())}" />' for name, value in marks if value.strip())


def base_template(
    *,
    title: str,
    description: str,
    body: str,
    canonical: str,
    site_url: str,
    cachebust: str,
    extra_head: str = "",
    rel_alternate: list[tuple[str, str, str]] | None = None,
    home_relative_prefix: str = "",
    body_class: str = "",
    active_nav: str = "",
    active_page: str = "",
    seo: dict[str, Any] | None = None,
    skip: tuple[str, str] | None = None,
) -> str:
    """Return a complete HTML document. `body` holds the sections of the page
    (`components.section`). The policy allows no inline script and no inline
    style.

    `skip` is a second skip link (anchor, label) past a page's own controls.
    A breadcrumb of three or more steps shows its parents above the page,
    except where `seo["parents"]` is False (the page has its own way back).

    `home_relative_prefix` is "../" * depth · used to point relative asset
    references back to the site root from a nested path. `active_nav` is
    one of "live" / "daily" / "changes", `active_page` the key of a reference
    page (`components.REFERENCE`, `components.MORE`, "about").
    """
    rel_alternate = rel_alternate or []
    alt_links = "".join(
        f'<link rel="alternate" type="{_escape(t)}" title="{_escape(title_)}" href="{_escape(href)}" />'
        for t, title_, href in rel_alternate
    )
    pfx = home_relative_prefix
    body_attr = f' class="{_escape(body_class)}"' if body_class else ""
    shell = _shell(pfx=pfx, cachebust=cachebust)
    skip2 = f'\n<a class="skip" href="{_escape(skip[0])}">{_escape(skip[1])}</a>' if skip else ""

    # --- SEO / social / structured-data head fragments ------------------
    seo = seo or {}
    rel_url = canonical.removeprefix(site_url)
    title, description = head_words(title, description, rel_url)
    robots = seo.get("robots") or ("index, follow, max-image-preview:large" if for_search(rel_url) else "noindex, follow")
    og_type = seo.get("og_type") or "website"
    image = (seo.get("image") or "").strip()
    article = seo.get("article") or {}
    json_ld: list[dict[str, Any]] = list(seo.get("json_ld") or [])
    crumbs = seo.get("breadcrumb") or []
    if crumbs:
        json_ld.append(_ld_breadcrumb(crumbs))

    parents = "" if (seo.get("parents") is False or len(crumbs) < 3) else (
        '<nav class="crumbs" aria-label="Breadcrumb">'
        + '<span aria-hidden="true"> / </span>'.join(
            f'<a href="{_escape(url.replace(site_url, pfx or "./", 1))}">{_escape(name)}</a>' for name, url in crumbs[1:-1])
        + "</nav>")
    if not image and "icon-512.png" in ICON_FILES:
        image, tw_card = f"{site_url}icon-512.png", "summary"
    else:
        tw_card = "summary_large_image" if image else "summary"
    image_tags = f'\n<meta property="og:image" content="{_escape(image)}" />' if image else ""
    article_bits: list[str] = []
    if article:
        if article.get("published"):
            article_bits.append(
                f'<meta property="article:published_time" content="{_escape(str(article["published"]))}" />'
            )
        if article.get("modified"):
            article_bits.append(
                f'<meta property="article:modified_time" content="{_escape(str(article["modified"]))}" />'
            )
        if article.get("section"):
            article_bits.append(
                f'<meta property="article:section" content="{_escape(str(article["section"]))}" />'
            )
        article_bits.append(f'<meta property="article:author" content="{_escape(SITE_NAME)}" />')
        for tg in article.get("tags") or []:
            article_bits.append(f'<meta property="article:tag" content="{_escape(str(tg))}" />')
    article_tags = "".join(article_bits)
    ld_tags = "".join(_json_ld_script(o) for o in json_ld)

    return f"""<!doctype html>
<html lang="{_escape(SITE_LANG)}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="theme-color" content="{_escape(THEME_COLOR_DARK)}" media="(prefers-color-scheme: dark)" />
<meta name="theme-color" content="{_escape(THEME_COLOR_LIGHT)}" media="(prefers-color-scheme: light)" />
{CSP_META}
<meta name="referrer" content="strict-origin-when-cross-origin" />
<title>{_escape(title)}</title>
<meta name="description" content="{_escape(description)}" />
<meta name="robots" content="{_escape(robots)}" />{_search_console_tags() if not rel_url else ""}
<link rel="canonical" href="{_escape(canonical)}" />
<meta property="og:site_name" content="{_escape(SITE_NAME)}" />
<meta property="og:type" content="{_escape(og_type)}" />
<meta property="og:title" content="{_escape(title)}" />
<meta property="og:description" content="{_escape(description)}" />
<meta property="og:url" content="{_escape(canonical)}" />
<meta property="og:locale" content="{_escape(SITE_LOCALE)}" />{image_tags}{article_tags}
<meta name="twitter:card" content="{tw_card}" />
<link rel="stylesheet" href="{pfx}assets/css/site.css?v={cachebust}" />{_branding_css_links(pfx=pfx, cachebust=cachebust)}
<link rel="alternate" type="application/rss+xml" title="{_escape(SITE_NAME)} · Daily" href="{pfx}feed.xml" />
<link rel="alternate" type="application/rss+xml" title="{_escape(SITE_NAME)} · Per item" href="{pfx}feed-items.xml" />
<link rel="alternate" type="application/stix+json" title="{_escape(SITE_NAME)} · STIX 2.1 recent" href="{pfx}stix/recent.json" />
{_icon_links(pfx=pfx, cachebust=cachebust)}
{alt_links}
{umami_snippet(pfx=pfx, cachebust=cachebust)}
<meta name="cti-site-prefix" content="{pfx}" />
<script src="{pfx}assets/js/theme.js?v={cachebust}"></script>
<script defer src="{pfx}assets/js/search.js?v={cachebust}"></script>
<script defer src="{pfx}assets/js/app.js?v={cachebust}"></script>
{ld_tags}
{extra_head}
</head>
<body{body_attr}>
<a class="skip" href="#main">Skip to content</a>{skip2}
{components.bar(shell, pfx=pfx, active=active_nav or active_page)}
{components.notice(shell, pfx=pfx, address=canonical or site_url)}
<main class="page" id="main">{parents}{body}</main>
{components.footer(shell, pfx=pfx)}
</body>
</html>
"""


# Intelligence-classification scheme (NATO Admiralty by default). The
# scheme — its display name and the reliability/credibility code
# definitions — lives in config/org-profile.yaml `classification:` (the same
# block compose_prompts.py renders into the pipeline prompts), so the badges
# and legends the site renders can never drift from what the agents were
# instructed to assess. The NATO doctrine text below is only the fallback
# for a fork that ships without a profile.
_NATO_RELIABILITY_FALLBACK = {
    "A": "Completely reliable", "B": "Usually reliable", "C": "Fairly reliable",
    "D": "Not usually reliable", "E": "Unreliable", "F": "Reliability cannot be judged",
}
_NATO_CREDIBILITY_FALLBACK = {
    "1": "Confirmed by other sources", "2": "Probably true", "3": "Possibly true",
    "4": "Doubtful", "5": "Improbable", "6": "Truth cannot be judged",
}
ORG_PROFILE_PATH = ROOT / "config" / "org-profile.yaml"
MAIN_BRANCH = _main_branch()


def _load_classification_scheme() -> tuple[str, dict[str, str], dict[str, str]]:
    """(scheme name, {reliability code: definition}, {credibility code:
    definition}) from the org profile; NATO doctrine fallback when the
    profile is absent or unparseable (the site must always build)."""
    try:
        doc = content_model.parse_yaml_subset(
            ORG_PROFILE_PATH.read_text(encoding="utf-8")
        )
        ic = ((doc or {}).get("classification") or {}).get("intel_classification") or {}
        rel = {
            str(r["code"]): str(r.get("definition") or "")
            for r in ic.get("reliability") or [] if isinstance(r, dict) and r.get("code")
        }
        cred = {
            str(c["code"]): str(c.get("definition") or "")
            for c in ic.get("credibility") or [] if isinstance(c, dict) and c.get("code")
        }
        if rel and cred:
            return (str(ic.get("name") or "NATO Admiralty code"), rel, cred)
    except (OSError, content_model.YamlSubsetError, KeyError, TypeError):
        pass
    return ("NATO Admiralty code", dict(_NATO_RELIABILITY_FALLBACK),
            dict(_NATO_CREDIBILITY_FALLBACK))


(CLASSIFICATION_SCHEME_NAME,
 ADMIRALTY_RELIABILITY_MEANING,
 ADMIRALTY_CREDIBILITY_MEANING) = _load_classification_scheme()

# Badge kicker — the short mark in front of the code (`NATO B2`). The first
# word of the configured scheme name, so a renamed scheme relabels the badge.
CLASSIFICATION_KICKER = (CLASSIFICATION_SCHEME_NAME.split() or ["NATO"])[0].upper()


def _meaning_short(definition: str) -> str:
    """`Completely reliable — authoritative primary…` → `Completely reliable`
    (the org profile's definitions carry a long rationale after an em-dash;
    badges and legends want the short label, tooltips the full text)."""
    return definition.split(_EM_DASH, 1)[0].strip() or definition.strip()


def _chrome_text(s: str) -> str:
    """Normalise a config-sourced string for UI chrome (tooltips, labels).
    The org profile's own copy may carry an em dash; site chrome never
    does, so it takes the same rewrite as finding prose."""
    return dedash(s)


def reliability_tier_class(letter: str) -> str:
    """Map a NATO Admiralty source-reliability letter to a badge severity
    class: A/B → high (green), C → med (amber), D–F → low (red)."""
    key = (letter or "").strip().upper()
    if key in ("A", "B"):
        return "badge--high"
    if key == "C":
        return "badge--med"
    return "badge--low"


def classification_meta(cls: Any) -> dict[str, str] | None:
    """Render-ready view of an entry's `classification` block: the collapsed
    code (`B2`), the reliability tier (`high|med|low`), the per-axis codes
    with their configured short labels + full definitions, and the composed
    tooltip. None when the entry carries no classification (triage-kind
    entries use `org_triage`; pre-scheme entries carry nothing)."""
    if not isinstance(cls, dict):
        return None
    rel = str(cls.get("reliability") or "").strip().upper()
    cred = str(cls.get("credibility") if cls.get("credibility") is not None else "").strip()
    if not rel and not cred:
        return None
    rel_def = ADMIRALTY_RELIABILITY_MEANING.get(rel, "")
    cred_def = ADMIRALTY_CREDIBILITY_MEANING.get(cred, "")
    rel_short = _meaning_short(rel_def) if rel_def else "source reliability"
    cred_short = _meaning_short(cred_def) if cred_def else "information credibility"
    title = (
        f"{CLASSIFICATION_SCHEME_NAME} · source reliability {rel}: {rel_short} · "
        f"information credibility {cred}: {cred_short}"
    )
    return {
        "code": f"{rel}{cred}",
        "tier": reliability_tier_class(rel).removeprefix("badge--"),
        "reliability": rel,
        "reliability_short": rel_short,
        "reliability_def": rel_def,
        "credibility": cred,
        "credibility_short": cred_short,
        "credibility_def": cred_def,
        "title": title,
    }


def render_classification_badge(cls: Any) -> str:
    """The intelligence-classification badge (`NATO B2`) rendered in every
    finding's `.badges` strip — feed cards and the
    entry detail all carry it, tinted by the source-reliability tier so how
    much to trust the item reads at a glance; the configured scheme's full
    meaning sits on hover."""
    meta = classification_meta(cls)
    if not meta:
        return ""
    return (
        f'<span class="b cls cls-{meta["tier"]}" title="{_escape(meta["title"])}">'
        f'<span class="k">{_escape(CLASSIFICATION_KICKER)}</span>{_escape(meta["code"])}</span>'
    )


def render_org_triage_badge(ot: Any) -> str:
    """Triage-kind entries (vulnerabilities by default) are rated with the
    org's triage scheme instead of the Admiralty code — surface that rating
    with the same badge weight, rationale on hover."""
    if not isinstance(ot, dict) or not ot.get("category"):
        return ""
    title = str(ot.get("rationale") or "Organization triage rating")
    return (
        f'<span class="b tri" title="{_escape(title)}">'
        f'<span class="k">TRIAGE</span>{_escape(str(ot["category"]))}</span>'
    )


def cisa_kev_search_url(cve_id: str) -> str:
    return (
        "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"
        "?search=" + urllib.parse.quote(cve_id)
        + "&field_date_added_wrapper=all&field_cve=&sort_by=field_date_added&items_per_page=20&url="
    )


# === ENTRY MODEL (v3) ===================================================
#
# Entries are loaded through content_model.collect_entries() and are the
# atomic intelligence unit. Everything below derives render-time
# groupings from the entry frontmatter — nothing is parsed out of
# Markdown headings any more.

# Priority sort rank (lower renders first).
PRIORITY_RANK = {"critical": 0, "high": 1, "notable": 2, "routine": 3}

# Org-lens regions render first inside the threat sections (mirrors the
# v2 editorial ordering; the same tuple is exported to brief.js through
# the /brief/ data island so server and client grouping cannot drift).
ORG_LENS_REGIONS = ("switzerland", "dach", "europe")

# Canonical daily / window brief structure (docs/pipeline.md § Rendering).
# Section keys `tldr`, `action-items` and `verification-notes` are
# synthesised; the rest bucket entries via `entry_section_key`.
DAILY_SECTIONS: list[tuple[str, str]] = [
    ("tldr", "0. TL;DR"),
    ("active-threats", "1. Active Threats, Trending Actors, Notable Incidents, Outages & Disclosures"),
    ("trending-vulnerabilities", "2. Trending Vulnerabilities"),
    ("research", "3. Research, Reports & Policy"),
    ("updates", "4. Updates to Prior Coverage"),
    ("deep-dive", "5. Deep Dive"),
    ("action-items", "6. Action Items"),
    ("verification-notes", "7. Verification Notes"),
]

# A v2-migrated entry no audit has re-verified (state/legacy_review.json):
# its sources were never checked against its claims under the current
# standard, so its source count says nothing about how far to trust it.
LEGACY_UNVERIFIED_LABEL = "not re-verified"
LEGACY_UNVERIFIED_NOTE = (
    "Migrated from the pipeline's first store and not yet re-verified against "
    "its sources under the current standard. Spot checks of these entries found "
    "most carried at least one wrong claim, so confirm anything you act on in "
    "the linked primary source."
)

VERIFICATION_BADGE_LABEL = {
    "single-source": "single-source",
    "single-source-national-cert": "single-source · national CERT",
    "single-source-victim": "single-source · victim disclosure",
    "contradicted": "contradicted",
}


def entry_url_path(entry: dict[str, Any]) -> str:
    """Site-root-relative permalink path for an entry, with trailing
    slash · `entries/2026-07-03/coolify-cve-2026-34038-rce/`."""
    return f"entries/{entry['date']}/{entry['slug']}/"


def run_url_path(run: dict[str, Any]) -> str:
    """Site-root-relative permalink path for a run record's detail page ·
    `runs/2026-07-13T1212Z-intel/`. Run ids are filesystem-safe (compact
    `THHMMZ` timestamps, no colons)."""
    return f"runs/{run.get('run_id')}/"


def entry_section_key(entry: dict[str, Any]) -> str | None:
    """Brief section for an operational entry, by kind. The one orthogonal
    override: deep_dive → deep-dive. The "updates" section is NOT a kind
    bucket — it is derived from the entries' `updates[]` changelog records
    dated inside the rendered day/window (see render_brief_sections).
    Legacy weekly-only kinds map to None (not rendered in any brief)."""
    if entry.get("deep_dive"):
        return "deep-dive"
    return KIND_DAILY_SECTION.get(entry.get("kind") or "")


# A CVE id inside prose: not part of a longer id on either side.
_CVE_IN_PROSE_RE = re.compile(r"(?<![\w-])CVE-\d{4}-\d{4,7}(?!\d)")


def entry_cve_ids(entry: dict[str, Any]) -> list[str]:
    out: list[str] = []
    for c in entry.get("cves") or []:
        if isinstance(c, dict) and c.get("id"):
            cid = str(c["id"])
            if cid not in out:
                out.append(cid)
    return out


def entry_cve_status_union(entry: dict[str, Any]) -> list[str]:
    out: list[str] = []
    for c in entry.get("cves") or []:
        for st in (c.get("status") or []) if isinstance(c, dict) else []:
            if st not in out:
                out.append(str(st))
    return out


def _entry_region_lens_hit(entry: dict[str, Any]) -> bool:
    return bool(set(entry.get("regions") or []) & set(ORG_LENS_REGIONS))


def entry_sort_key(entry: dict[str, Any]) -> tuple:
    """Section-body ordering: org-lens regions first, then priority,
    then discovered_at descending."""
    ts = entry.get("discovered_at") or ""
    return (
        0 if _entry_region_lens_hit(entry) else 1,
        PRIORITY_RANK.get(entry.get("priority") or "notable", 2),
        # invert the timestamp string for a descending sort inside an
        # ascending tuple sort (fixed-width ISO-8601 Z strings compare
        # lexically, so a codepoint-wise complement inverts the order).
        "".join(chr(0x10FFFF - ord(ch)) for ch in ts),
        entry.get("id") or "",
    )


def action_sort_key(entry: dict[str, Any]) -> tuple:
    """Action Items ordering: priority first, then org-lens regions, then
    latest activity descending. An
    on-shift team works the list from the top, so a critical task never sits
    below a home-region routine one (platform review 2026-12-25)."""
    return (
        PRIORITY_RANK.get(entry.get("priority") or "notable", 2),
        0 if _entry_region_lens_hit(entry) else 1,
        "".join(chr(0x10FFFF - ord(ch)) for ch in entry_activity(entry)["at"] or ""),
        entry.get("id") or "",
    )


def entries_by_day(entries: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """Group OPERATIONAL entries by their UTC folder date. A day page
    exists iff the date has at least one operational entry."""
    out: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in list(entries):
        out[e["date"]].append(e)
    return dict(sorted(out.items()))


def _iso_week_of(date_str: str) -> str | None:
    """Convert YYYY-MM-DD to YYYY-Www. Returns None on bad input."""
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", (date_str or "").strip())
    if not m:
        return None
    try:
        dt = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        iso_year, iso_week, _ = dt.isocalendar()
        return f"{iso_year}-W{iso_week:02d}"
    except (ValueError, OverflowError):
        return None


def daily_run_dates(runs: list[dict[str, Any]]) -> set[str]:
    """UTC dates (YYYY-MM-DD) of every intel/audit fire (the legacy weekly
    records never made a day page) · the days that ran,
    whatever they published. Unioned with the content days so an all-quiet
    day (0 entries) still gets a page, an archive slot and resolvable
    run-links: a quiet window is a first-class outcome, not an absence."""
    return {
        str(r.get("date")) for r in runs
        if r.get("kind") != "weekly" and DATE_RE.match(str(r.get("date") or ""))
    }


# The entry's reader-facing changelog records: `internal: true` records
# (pipeline-internal metadata fixes) are never rendered anywhere.
visible_updates = reader_view.visible_updates


def latest_update_record(entry: dict[str, Any]) -> dict[str, Any] | None:
    """The last visible `updates[]` changelog record of an entry, or None."""
    recs = visible_updates(entry)
    return recs[-1] if recs else None


def entry_last_changed_at(entry: dict[str, Any]) -> str:
    """The moment the entry last changed for a reader: `max(discovered_at,
    every non-internal updates[].at)`, a fixed-width UTC Z string ("" when
    the entry has no timestamp at all). Unlike `updated_at` (which only a
    `type: update` record moves) this also moves on a correction or an improvement: it is
    the change signal a poller alerts on (alerts.json, actions.json) and the
    "last covered" date of an entity. Same definition as
    tools/build_prior_coverage.py."""
    stamps = [str(entry.get("discovered_at") or "")]
    stamps.extend(str(r.get("at") or "") for r in visible_updates(entry))
    return max(stamps)


def entry_news_at(entry: dict[str, Any]) -> str:
    """The moment of the entry's last news: published, or its last `update`
    record. A correction and an improvement repair a finding and are no news,
    so every list that says "newest first" and every "changed" reads this."""
    return max([str(entry.get("discovered_at") or ""),
                *(str(r.get("at") or "") for r in visible_updates(entry) if str(r.get("type") or "update") == "update")])


def latest_change_type(entry: dict[str, Any]) -> str:
    """`new` for an entry with no reader-facing changelog record, else the
    type of its latest one (update | correction | improvement)."""
    rec = latest_update_record(entry)
    return str(rec.get("type") or "update") if rec else "new"


def _cve_statuses(cv: Any) -> list[str]:
    return [str(s).lower() for s in (cv.get("status") or [])] if isinstance(cv, dict) else []


def _cve_record_exploited(cv: Any) -> bool:
    """A cves[] record reports exploitation: status `exploited` or
    `cisa-kev` (site/taxonomy.yaml `cve_status`)."""
    return any(s in ("exploited", "cisa-kev") for s in _cve_statuses(cv))


def _entry_kev(entry: dict[str, Any]) -> bool:
    """Any of the entry's CVEs is on the CISA KEV list."""
    return any("cisa-kev" in _cve_statuses(cv) for cv in entry.get("cves") or [])


# One rule for the score across the site, data/cves.json and the STIX bundle.
_cvss_score = content_model.cvss_score
_cvss_note = content_model.cvss_note
_cvss_version = content_model.cvss_version


def _cvss_words(score: str, version: str | None) -> str:
    """"CVSS 4.0: 9.3", or "CVSS 9.3" where the row names no version."""
    return f"CVSS {version}: {score}" if version else f"CVSS {score}"


def _cve_min_record(cv: dict[str, Any]) -> dict[str, Any]:
    """The patch-relevant slice of one cves[] record, for the JSON feeds."""
    return {
        "id": str(cv.get("id") or ""),
        "cvss": _cvss_score(cv.get("cvss")),
        "cvss_note": _cvss_note(cv.get("cvss")),
        "cvss_version": _cvss_version(cv),
        "status": [str(s) for s in (cv.get("status") or [])],
        "affected": str(cv.get("affected") or "") or None,
        "fixed": str(cv.get("fixed") or "") or None,
    }


def entry_activity(entry: dict[str, Any]) -> dict[str, Any]:
    """The entry's latest activity: `{at, run_id, is_update, record}`.

    `at` is `content_model.entry_activity_ts`: published, updated, or returned
    by a correction with a change line. When that moment is a record, `run_id` is the updating fire's id and
    `record` the changelog record — the live brief, ordered by run, groups the entry under
    THAT run and flags it UPD (docs/pipeline.md § Entry lifecycle)."""
    at = content_model.entry_activity_ts(entry) or ""
    rec = next((r for r in visible_updates(entry) if str(r.get("at") or "") == at), None)
    if rec and at != str(entry.get("discovered_at") or ""):
        return {"at": at, "run_id": str(rec.get("run_id") or ""), "is_update": True, "record": rec}
    return {"at": at, "run_id": str(entry.get("run_id") or ""), "is_update": False, "record": None}


def update_sections_by_at(entry: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """`{at: section}` for the entry's `## <Type> — <at>` body sections."""
    _main, sections = content_model.split_update_sections(entry.get("body") or "")
    return {sc["at"]: sc for sc in sections}


def update_records_in(entry: dict[str, Any], since: datetime | None,
                      until: datetime | None = None,
                      day: str | None = None) -> list[dict[str, Any]]:
    """Changelog records of `entry` dated inside a scope: a UTC day
    (`day` = YYYY-MM-DD) or a half-open [since, until) window. Internal
    records are pipeline bookkeeping and never surface."""
    out: list[dict[str, Any]] = []
    for rec in visible_updates(entry):
        at = str(rec.get("at") or "")
        ts = parse_ts(at)
        if ts is None:
            continue
        if day is not None:
            if at[:10] == day:
                out.append(rec)
            continue
        if since is not None and ts < since:
            continue
        if until is not None and ts >= until:
            continue
        out.append(rec)
    return out


# Changelog `fields` that change what a responder has to do.
_TASK_FIELDS = frozenset({"priority", "immediate_action", "actions"})


def task_changed_on(entry: dict[str, Any], day: str) -> bool:
    """True when a reader-facing changelog record dated `day` declares a
    change to the entry's `priority`, `immediate_action` or `actions` in its
    `fields` (a `cves[0].status`-style path counts by its top-level key)."""
    for rec in update_records_in(entry, None, None, day=day):
        top = {re.split(r"[.\[]", str(f), maxsplit=1)[0] for f in (rec.get("fields") or [])
               if isinstance(f, str)}
        if top & _TASK_FIELDS:
            return True
    return False


def day_task_entries(day_entries: list[dict[str, Any]],
                     updated_entries: list[dict[str, Any]] | None,
                     day: str) -> list[dict[str, Any]]:
    """The entries whose tasks and alarm standing belong to a day page: the
    day's own entries plus every earlier entry whose changelog record that
    day changed its priority, immediate action or actions (an entry raised
    to critical, or given a new do-now task, on that day)."""
    out = list(day_entries)
    seen = {e["id"] for e in out}
    for e in updated_entries or []:
        if e["id"] not in seen and task_changed_on(e, day):
            out.append(e)
            seen.add(e["id"])
    return out


def reference_ts(entries: list[dict[str, Any]], runs: list[dict[str, Any]]) -> datetime:
    """The build's deterministic 'now': the newest content moment across
    entry discovered_at and run started/completed timestamps. Anchors
    the /brief/ default window, briefbook/alerts windows and RSS
    lastBuildDate without ever calling now()."""
    best: datetime | None = None
    for e in entries:
        ts = parse_ts(content_model.entry_activity_ts(e))
        if ts and (best is None or ts > best):
            best = ts
    for r in runs or []:
        for field in ("completed", "started"):
            ts = parse_ts(r.get(field))
            if ts and (best is None or ts > best):
                best = ts
    return best or datetime(2000, 1, 1, tzinfo=timezone.utc)


def select_tldr_entries(window_entries: list[dict[str, Any]], cap: int = 6) -> list[dict[str, Any]]:
    """TL;DR bullet selection: every critical first, then every high;
    if that yields fewer than 3 bullets, pad with the newest notable
    entries. Hard cap 6."""
    by_recency = sorted(
        window_entries,
        key=lambda e: (str(e.get("discovered_at") or ""), e.get("id") or ""),
        reverse=True,
    )
    crit = [e for e in by_recency if e.get("priority") == "critical"]
    high = [e for e in by_recency if e.get("priority") == "high"]
    picked = crit + high
    if len(picked) < 3:
        notable = [e for e in by_recency if e.get("priority") == "notable"]
        picked = picked + notable[: 3 - len(picked)]
    return picked[:cap]


def runs_in_window(runs: list[dict[str, Any]], since: datetime,
                   until: datetime | None = None) -> list[dict[str, Any]]:
    """Run records whose completed (fallback started) moment falls in
    [since, until). Newest first."""
    out: list[dict[str, Any]] = []
    for r in runs or []:
        ts = parse_ts(r.get("completed")) or parse_ts(r.get("started"))
        if ts is None:
            continue
        if ts >= since and (until is None or ts < until):
            out.append(r)
    out.sort(key=lambda r: str(r.get("completed") or r.get("started") or ""), reverse=True)
    return out


# === ENTRY CARD RENDERERS (v3) =========================================
#
# One server-side card renderer feeds every consumer: /brief/, the day
# pages, the per-entry embeds on entity pages, the RSS bodies AND
# data/briefbook.json (whose `html` field is this exact card, so
# brief.js only ever regroups + concatenates — no client-side Markdown).


def _fmt_long_stamp(ts_str: str | None) -> str:
    """`2026-08-24T09:50:00Z` → `24 Aug 2026 09:50 UTC` (changelog headers)."""
    ts = parse_ts(ts_str)
    return ts.strftime("%Y-%m-%d %H:%M UTC") if ts else ""


def _update_type_label(rtype: str) -> str:
    return UPDATE_TYPE_HEADINGS.get(str(rtype or ""), "Update")


def _entry_source_by_publisher(entry: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """publisher (lower-cased) -> its source dict, from the entry's own
    source list · lets an evidence quote link back to the article it was
    taken from."""
    out: dict[str, dict[str, Any]] = {}
    for s in entry.get("sources") or []:
        if isinstance(s, dict) and s.get("publisher"):
            out.setdefault(str(s["publisher"]).strip().lower(), s)
    return out


def _cite_attribution_html(pub: str, src_by_pub: dict[str, dict[str, Any]]) -> str:
    """One attribution caption for a quoted source. Links to the matching
    source URL (with its date) when we have it, so the quote is checkable
    against the original; plain publisher name otherwise."""
    if not pub:
        return ""
    src = src_by_pub.get(pub.lower())
    if src and src.get("url"):
        url = _escape(_safe_url(str(src["url"])))
        date = str(src.get("date") or "")
        date_html = (
            f' <span class="entry-cite__date mono">{_escape(date)}</span>' if date else ""
        )
        inner = (
            f'<a href="{url}" target="_blank" rel="noopener noreferrer">{_escape(pub)}</a>'
            f"{date_html}"
        )
    else:
        inner = _escape(pub)
    return f'<figcaption class="entry-cite__attr">{inner}</figcaption>'


def render_entry_evidence(entry: dict[str, Any]) -> str:
    """Verbatim source quotes rendered as a distinct "cited from the
    reporting" block · deliberately neutral so it never reads as the
    pipeline's own voice (that is the accent Defender-takeaway callout).
    Consecutive quotes from the same publisher are grouped under a single
    attribution, so a source is cited once no matter how many lines it
    backs (no citation-in-citation repetition)."""
    evs = [
        ev for ev in (entry.get("evidence") or [])
        if isinstance(ev, dict) and ev.get("quote")
    ]
    if not evs:
        return ""
    src_by_pub = _entry_source_by_publisher(entry)

    groups: list[tuple[str, list[str]]] = []
    for ev in evs:
        pub = str(ev.get("publisher") or "").strip()
        quote = str(ev["quote"])
        if groups and groups[-1][0] == pub:
            groups[-1][1].append(quote)
        else:
            groups.append((pub, [quote]))

    figures: list[str] = []
    for pub, quotes in groups:
        quote_html = "".join(
            f'<p class="entry-cite__quote">{_inline_text(q)}</p>' for q in quotes
        )
        figures.append(
            '<figure class="entry-cite">'
            f"{quote_html}{_cite_attribution_html(pub, src_by_pub)}"
            "</figure>"
        )
    return (
        '<div class="entry-cites" role="group" aria-label="Quoted from the reporting">'
        + "".join(figures)
        + "</div>"
    )


def _entry_body_markdown(entry: dict[str, Any]) -> str:
    """The entry's MAIN analysis Markdown — everything above the first
    `## <Type> — <at>` changelog section (those render separately, styled,
    via render_update_sections)."""
    main, _sections = content_model.split_update_sections(entry.get("body") or "")
    return main


def render_update_block(entry: dict[str, Any], record: dict[str, Any],
                        section: dict[str, Any] | None, *, prefix: str = "",
                        base_url: str | None = None, with_summary: bool = False,
                        entry_link: bool = False,
                        anchor: bool = True) -> str:
    """One changelog record as a styled, timestamped block:
    `<section class="entry-update entry-update--<type>">` with a header row
    (type badge · long stamp · run link · changed fields) and the section
    body as HTML. `with_summary` prepends the record's summary (day pages /
    feeds); `entry_link` appends an "open finding" link.
    Callers pass only visible (non-internal) records."""
    rtype = str(record.get("type") or "update")
    at = str(record.get("at") or "")
    rid = str(record.get("run_id") or "")
    body_md = (section or {}).get("body") or ""
    body_html = enhance_brief_item_html(render_markdown(
        body_md, base_url=base_url, repo_links=_entry_repo_links(entry, prefix), code_lines=True)) if body_md else ""
    run_html = (
        (f'<a class="mono entry-update__run" href="{_escape(prefix)}runs/{_escape(rid)}/">run {_escape(rid)}</a>'
         if _has_run_page(rid) else f'<span class="mono entry-update__run">run {_escape(rid)}</span>')
        if rid else ""
    )
    summary_html = (
        f'<p class="entry-update__summary">{_inline_text(str(record.get("summary") or ""))}</p>'
        if with_summary and record.get("summary") else ""
    )
    link_html = (
        f'<p class="entry-update__link"><a href="{_escape(prefix)}{_escape(entry_url_path(entry))}">'
        f'Open finding: {_escape(str(entry.get("title") or entry["id"]))} →</a></p>'
        if entry_link else ""
    )
    fields = [str(f) for f in (record.get("fields") or []) if isinstance(f, str)]
    fields_html = (
        '<span class="entry-update__fields">'
        + "".join(f'<span class="echip echip--muted">{_escape(f)}</span>' for f in fields)
        + "</span>"
    ) if fields else ""
    return (
        f'<section class="entry-update entry-update--{_escape(rtype)}" '
        # `#update-<at>` belongs to the entry permalink. A card that shows
        # the same record elsewhere must not claim the id again.
        + (f'id="update-{_escape(at)}" ' if anchor else "")
        + f'data-update-at="{_escape(at)}">'
        '<header class="entry-update__head">'
        f'<span class="b upd upd--{_escape(rtype)}">{_escape(_update_type_label(rtype))}</span>'
        f'<time class="mono entry-update__time" datetime="{_escape(at)}">{_escape(_fmt_long_stamp(at))}</time>'
        f"{run_html}{fields_html}"
        "</header>"
        f"{summary_html}{body_html}{link_html}"
        "</section>"
    )


def render_update_sections(entry: dict[str, Any], *, prefix: str = "",
                           base_url: str | None = None) -> str:
    """Every changelog record of the entry as a styled block, in order,
    paired with its body section by `at`: the full form for the feeds and
    briefbook.json. Internal records never render."""
    by_at = update_sections_by_at(entry)
    blocks = "".join(render_update_block(entry, r, by_at.get(str(r.get("at") or "")), prefix=prefix, base_url=base_url, anchor=False)
                     for r in visible_updates(entry))
    return f'<div class="entry-updates">{blocks}</div>' if blocks else ""


def render_update_card(entry: dict[str, Any], record: dict[str, Any], *,
                       prefix: str = "", base_url: str | None = None) -> str:
    """§ Updates to Prior Coverage card on a day page: the finding's badges
    and title (linked), then the changelog record as a block carrying its
    summary, the section body and an "open finding" link."""
    url = f"{prefix}{entry_url_path(entry)}"
    section = update_sections_by_at(entry).get(str(record.get("at") or ""))
    return (
        f'<article class="finding entry-card update-card" '
        f'data-entry-id="{_escape(entry["id"])}" '
        f'data-tags="{_escape(" ".join(entry.get("tags") or []))}" '
        f'data-regions="{_escape(" ".join(entry.get("regions") or []))}" '
        f'data-kind="{_escape(entry.get("kind") or "")}" '
        f'data-priority="{_escape(_pri_of(entry))}" '
        f'data-discovered="{_escape(entry.get("discovered_at") or "")}" '
        f'data-updated="{_escape(str(record.get("at") or ""))}">'
        f"{render_badges(entry, prefix=prefix)}"
        f'<h3 class="f-h"><a href="{_escape(url)}">{_escape(entry.get("title") or entry["id"])}</a></h3>'
        f'<p class="update-card__origin muted">First published {_escape(str(entry.get("discovered_at") or "")[:10])}'
        f' · <a href="{_escape(url)}">open finding →</a></p>'
        + render_update_block(entry, record, section, prefix=prefix, base_url=base_url,
                              with_summary=True, anchor=False)
        + f"{render_source_line(entry, prefix=prefix)}"
        "</article>"
    )


def render_fix_row(entry: dict[str, Any], record: dict[str, Any], *,
                   prefix: str = "") -> str:
    """A correction or improvement in a day's § Updates to Prior Coverage
    as one compact row: type, time, the finding's title linked to its
    changelog section, the run, and the record's summary. Only `update`
    records (new developments) get the full card. An audit day carries up
    to 147 corrections and improvements, and as full cards they made a
    1 MB page that buried the five real updates. The row carries the
    card's filter attributes, so the day page's chips hide it the same
    way."""
    rtype = str(record.get("type") or "correction")
    at = str(record.get("at") or "")
    rid = str(record.get("run_id") or "")
    url = f"{prefix}{entry_url_path(entry)}#update-{at}"
    run_html = (
        (f' <a class="mono fix-row__run" href="{_escape(prefix)}runs/{_escape(rid)}/">run {_escape(rid)}</a>'
         if _has_run_page(rid) else f' <span class="mono fix-row__run">run {_escape(rid)}</span>')
        if rid else ""
    )
    return (
        f'<li class="finding fix-row fix-row--{_escape(rtype)}" '
        f'data-entry-id="{_escape(entry["id"])}" '
        f'data-tags="{_escape(" ".join(entry.get("tags") or []))}" '
        f'data-regions="{_escape(" ".join(entry.get("regions") or []))}" '
        f'data-kind="{_escape(entry.get("kind") or "")}" '
        f'data-priority="{_escape(_pri_of(entry))}" '
        f'data-updated="{_escape(at)}">'
        f'<span class="b upd upd--{_escape(rtype)}">{_escape(_update_type_label(rtype))}</span>'
        f'<time class="mono fix-row__time" datetime="{_escape(at)}">{_escape(_fmt_long_stamp(at))}</time>'
        f'<a class="fix-row__title" href="{_escape(url)}">{_escape(entry.get("title") or entry["id"])}</a>'
        f"{run_html}"
        + (f'<p class="fix-row__summary">{_inline_text(str(record.get("summary") or ""))}</p>'
           if record.get("summary") else "")
        + "</li>"
    )


def _entry_ref_label(entry: dict[str, Any] | None, *, max_len: int = 96) -> str:
    """The readable name of a referenced entry (its headline, else title),
    cut at a word boundary; empty when the entry is unknown."""
    if not entry:
        return ""
    text = _strip_md_emphasis(str(entry.get("headline") or entry.get("title") or ""))
    if len(text) <= max_len:
        return text
    return text[:max_len].rsplit(" ", 1)[0].rstrip(",;:- ") + "…"


def _short_entry_label(entry: dict[str, Any], *, max_len: int = 52) -> str:
    """A compact clickable label for an entry reference (used by the Action
    Items list). Prefers the CVE id(s); otherwise the headline/title cut at
    a word boundary."""
    cves = entry_cve_ids(entry)
    if cves:
        return cves[0] + (f" +{len(cves) - 1}" if len(cves) > 1 else "")
    text = _strip_md_emphasis(entry.get("headline") or entry.get("title") or entry["id"])
    if len(text) <= max_len:
        return text
    return text[:max_len].rsplit(" ", 1)[0].rstrip(",;:—- ") + "…"


# ── finding primitives ───────────────────────────────────────────────
# A finding renders three ways: the feed row (landing, day, entity and
# changes pages), the full card (feeds, briefbook.json) and its own page.
# These helpers keep priority, verification and badge words the same.
_PRI_LABEL = {"critical": "CRITICAL", "high": "HIGH", "notable": "NOTABLE", "routine": "ROUTINE"}
_PRI_CLASS = {"critical": "crit", "high": "pri"}


def _pri_of(entry: dict[str, Any]) -> str:
    return (entry.get("priority") or "notable").lower()


def _pri_label(entry: dict[str, Any]) -> str:
    pr = _pri_of(entry)
    return _PRI_LABEL.get(pr, pr.upper())


def _pri_badge_class(entry: dict[str, Any]) -> str:
    return _PRI_CLASS.get(_pri_of(entry), "")


def _verif_meta(entry: dict[str, Any]) -> tuple[str, str]:
    """(provenance-css-class, label) for a finding's verification state."""
    ver = entry.get("verification")
    if ver == "contradicted":
        return ("p-crit", "contradicted")
    if entry.get("legacy_unverified"):
        return ("p-warn", LEGACY_UNVERIFIED_LABEL)
    if ver in VERIFICATION_BADGE_LABEL:
        return ("p-warn", VERIFICATION_BADGE_LABEL[ver])
    n = _source_count(entry)
    return ("p-ok", "multi-source") if n >= 2 else ("p-warn", "single-source")


def _entry_exploited(entry: dict[str, Any]) -> bool:
    """The site's `exploited` signal: an exploitation tag, or any CVE whose
    status reports exploitation (`exploited`, or `cisa-kev`: the KEV list
    only carries known-exploited CVEs)."""
    tags = {str(t).lower() for t in (entry.get("tags") or [])}
    if {"actively-exploited", "exploited", "in-the-wild"} & tags:
        return True
    return any(
        ("exploit" in str(s).lower()) or (str(s).lower() == "cisa-kev")
        for s in entry_cve_status_union(entry)
    )


def _lead_cve_ids(entry: dict[str, Any]) -> list[str]:
    """The entry's CVE ids, the one its title names first."""
    return list(dict.fromkeys(str(c["id"]) for c in reader_view.cve_records(entry)))


def _cve_label(entry: dict[str, Any]) -> str:
    cves = _lead_cve_ids(entry)
    if not cves:
        return ""
    return cves[0] + (f" +{len(cves) - 1}" if len(cves) > 1 else "")


def _source_count(entry: dict[str, Any]) -> int:
    return len(content_model.counted_sources(entry))


def _fmt_stamp(ts_str: str | None) -> str:
    """`2026-07-03T04:21:09Z` → `2026-07-03 04:21` (row stamp, UTC like every time here)."""
    ts = parse_ts(ts_str)
    return ts.strftime("%Y-%m-%d %H:%M") if ts else ""


def render_prov_row(entry: dict[str, Any], *, prefix: str = "",
                    open_label: str = "Open finding →") -> str:
    """The mono provenance strip under a finding: kind · stamp ·
    verification · open-link. (CVE lives in the top badges; the source
    list lives in its own clickable row below.)"""
    url = f"{prefix}{entry_url_path(entry)}"
    v_class, v_label = _verif_meta(entry)
    parts: list[str] = []
    if entry.get("kind"):
        parts.append(f'<span>{_escape(str(entry["kind"]))}</span>')
    stamp = _fmt_stamp(entry.get("discovered_at"))
    if stamp:
        parts.append(f"<span>{_escape(stamp)}</span>")
    parts.append(f'<span class="{v_class}">{_escape(v_label)}</span>')
    parts.append(f'<a class="refs" href="{_escape(url)}">{_escape(open_label)}</a>')
    return '<div class="prov">' + "".join(parts) + "</div>"


def render_badges(entry: dict[str, Any], *, prefix: str = "", full: bool = False) -> str:
    """The `.badges` strip at the top of a finding / entry
    detail. Priority, CVE (linked to its page), exploited, updated, and the
    reliability rating — the Admiralty classification (or the org-triage
    rating on triage-kind entries) rides on EVERY card so how much to trust
    an item reads at a glance in the live and daily views alike;
    `full` adds kind / deep-dive / attack surface (entry detail)."""
    parts = [f'<span class="b {_pri_badge_class(entry)}">{_escape(_pri_label(entry))}</span>']
    cves = entry_cve_ids(entry)
    if cves:
        label = _cve_label(entry)
        parts.append(
            f'<a class="b cve" href="{prefix}entities/{_escape(cves[0])}/">{_escape(label)}</a>'
        )
    if _entry_exploited(entry):
        parts.append('<span class="b exp">exploited</span>')
    if visible_updates(entry):
        n_upd = len(visible_updates(entry))
        parts.append(
            f'<span class="b upd" title="{n_upd} changelog record'
            f'{"" if n_upd == 1 else "s"} · updated {_escape(_fmt_long_stamp(entry.get("updated_at")))}">updated</span>'
        )
    cls = render_classification_badge(entry.get("classification"))
    if cls:
        parts.append(cls)
    tri = render_org_triage_badge(entry.get("org_triage"))
    if tri:
        parts.append(tri)
    if full:
        if entry.get("kind"):
            parts.append(f'<span class="b">{_escape(str(entry["kind"]))}</span>')
        if entry.get("deep_dive"):
            ddc = str(entry.get("deep_dive_category") or "").strip()
            parts.append(f'<span class="b">deep dive{" · " + _escape(ddc) if ddc else ""}</span>')
        if content_model.surface_hit(entry):
            parts.append('<span class="b" title="Included because it names something the organization runs or depends on">attack surface</span>')
    return '<div class="badges">' + "".join(parts) + "</div>"


def render_source_line(entry: dict[str, Any], *, prefix: str = "") -> str:
    """A compact, clickable 'Sources: a · b · c' row rendered at the foot
    of every card. Closed sources are cited, not linked."""
    bits: list[str] = []
    seen_pubs: set[str] = set()
    for s in entry.get("sources") or []:
        if not isinstance(s, dict):
            continue
        url = _escape(_safe_url(str(s.get("url") or "")))
        raw_label = str(s.get("publisher") or s.get("url") or "source")
        if content_model.is_cve_record(s.get("url")):
            raw_label += f" ({content_model.CVE_RECORD_LABEL})"
        # Two articles from the same publisher collapse to one link — a
        # compact footer row, not a citation list (the entry page has that).
        if raw_label in seen_pubs:
            continue
        seen_pubs.add(raw_label)
        label = _escape(raw_label)
        bits.append(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>')
    for c in entry.get("closed_sources") or []:
        if isinstance(c, dict) and c.get("title"):
            bits.append(f'<span class="src-closed">{_escape(str(c["title"]))}</span>')
    if not bits:
        return ""
    return '<div class="f-sources"><span class="f-sources__l">Sources:</span> ' + " · ".join(bits) + "</div>"


def _entry_name(entry: dict[str, Any]) -> str:
    return _strip_md_emphasis(str(entry.get("headline") or entry.get("title") or entry["id"]))


def entry_tasks(entry: dict[str, Any]) -> list[str]:
    """The do-now tasks of an entry as Markdown: its `actions[]`, else the
    text of its immediate action."""
    acts = [a.strip() for a in entry.get("actions") or [] if isinstance(a, str) and a.strip()]
    ia = entry.get("immediate_action")
    if not acts and isinstance(ia, dict):
        acts = [t for t in [str(ia.get("action") or ia.get("title") or "").strip()] if t]
    return acts


def _exploited_ids(entry: dict[str, Any]) -> list[str]:
    """The CVEs of the entry whose own record reports exploitation."""
    return [str(c["id"]) for c in reader_view.cve_records(entry) if reader_view.is_exploited(c)]


# The slugs of site/taxonomy.yaml that read wrong as plain words. A region, a
# theme and a sector all take their name from here (`_facet_name`).
_SLUG_NAME = {
    "dach": "DACH", "us": "US", "uk": "UK", "apac": "APAC", "latam": "LATAM", "russia-cis": "Russia and CIS", "middle-east": "Middle East",
    "us-nexus": "US nexus", "eu-nexus": "EU nexus", "north-korea-nexus": "North Korea nexus",
    "rce": "Remote code execution", "lpe": "Local privilege escalation", "priv-esc": "Privilege escalation",
    "auth-bypass": "Authentication bypass", "pre-auth": "No login needed", "dos": "Denial of service", "ddos": "DDoS",
    "sqli": "SQL injection", "info-disclosure": "Information disclosure", "ot-ics": "OT and ICS", "ai-abuse": "AI abuse",
    "cisa-kev": "CISA KEV", "poc-public": "Public exploit", "patch-available": "Fix available", "no-patch": "No fix",
    "actively-exploited": "Exploited", "enisa-critical": "ENISA critical",
}


_TYPE_WORD = {"cve": ("CVE", "CVEs"), "malware": ("Malware", "Malware"), "policy": ("Policy", "Policies"),
              "technique": ("Technique", "Techniques")}


_WORDS = {"vulns": "Vulnerabilities", "ch-eu": "Switzerland and Europe", "vendor-psirt": "Vendor advisories",
          "gov": "Government", "active-breaking": "Breaking news"}


def _words(slug: Any) -> str:
    """A slug from the source list as a label."""
    return _WORDS.get(str(slug)) or str(slug).replace("-", " ").replace("_", " ").capitalize()


def _type_word(etype: str, many: bool = False) -> str:
    """An entity type as a label: CVE, Actor, Products."""
    one = str(etype).replace("-", " ").capitalize()
    return _TYPE_WORD.get(str(etype), (one, one + "s"))[many] if etype else ""


def _facet_name(value: Any) -> str:
    """The slug of a region, a sector or a theme as a person writes it."""
    return _SLUG_NAME.get(str(value)) or str(value).replace("-", " ").capitalize()


def feed_window(entries: list[dict[str, Any]], since: datetime, until: datetime
                ) -> tuple[list[tuple], list[tuple]]:
    """(rows, smaller updates) of one reading window, each `(entry, state,
    record, change)`. Rows: priority, new before changed, then latest, the new
    ones of the home region first. brief.js `feedWindow` orders the same way."""
    rows: list[tuple] = []
    quiet: list[tuple] = []
    for e in entries:
        st = reader_view.feed_state(e, since, until)
        if st:
            (quiet if st[0] == "quiet" else rows).append((e, *st))
    rows.sort(key=lambda x: x[0]["id"])
    rows.sort(key=lambda x: str(x[0].get("discovered_at") if x[1] == "new" else x[2].get("at")), reverse=True)
    rows.sort(key=lambda x: (PRIORITY_RANK.get(_pri_of(x[0]), 2), x[1] != "new",
                             x[1] == "new" and not _entry_region_lens_hit(x[0])))
    quiet.sort(key=lambda x: (PRIORITY_RANK.get(_pri_of(x[0]), 2), x[0]["id"]))
    return rows, quiet


def day_window(day: str, new: Iterable[dict[str, Any]], updated: Iterable[dict[str, Any]]) -> tuple[list[tuple], list[tuple]]:
    """`feed_window` of one UTC day: the findings published on it and those
    with a changelog record of it. The brief of a day and the archive read it."""
    start = datetime.fromisoformat(f"{day}T00:00:00+00:00")
    both = {e["id"]: e for e in [*new, *updated]}
    return feed_window(list(both.values()), start, start + timedelta(days=1) - timedelta(seconds=1))


def _origin_word(entry: dict[str, Any]) -> str:
    """The one caution a row carries about its sources, "" for a finding with
    more than one that agree."""
    label = _verif_meta(entry)[1]
    return {"contradicted": "Sources disagree", LEGACY_UNVERIFIED_LABEL: "Not re-verified"}.get(
        label, "One source" if label.startswith("single-source") else "")


def exploited_words(entry: dict[str, Any]) -> str | bool:
    """"2 of 4 exploited" when only some of its CVEs are, else True or False."""
    ids, hot = _lead_cve_ids(entry), _exploited_ids(entry)
    return f"{len(hot)} of {len(ids)} exploited" if hot and len(hot) < len(ids) else _entry_exploited(entry)


def finding_row(entry: dict[str, Any], *, prefix: str, rec: dict[str, Any] | None = None, change: dict[str, Any] | None = None,
                filterable: bool = False, to_update: bool = False, show_priority: bool = False, last_change: bool = False) -> str:
    """One finding as the row of every list (`components.feed_row`).
    Its one line is the change when `rec` and `change` say that it changed,
    what to do now on a critical finding, else the first sentence of the
    summary (a routine finding has the title alone). The date is the moment
    that brought it into the list. `filterable` adds the attributes the chips
    of a day page match, `to_update` links the record instead of the top of
    the finding, `show_priority` is for a list that no priority groups,
    `last_change` for the page of a name or a topic, where the date is the last
    news (`entry_news_at`) with its year and says when it is a change."""
    at = str(rec.get("at") or "") if rec else ""
    ids = _lead_cve_ids(entry)
    ia = entry.get("immediate_action")
    now = _strip_md_emphasis(str(ia.get("title") or "")).strip() if isinstance(ia, dict) and _pri_of(entry) == "critical" else ""
    line = (change["label"], change["line"]) if change else ("Do now", now) if now else None
    summary = "" if line or _pri_of(entry) == "routine" else reader_view.first_sentence(entry.get("summary") or "")
    data: dict[str, Any] = {"data-entry-id": entry["id"]}
    if filterable:
        data |= _filter_data(entry)
    return components.feed_row(
        id=str(entry["id"]).replace("/", "-") if filterable and not to_update else "",
        href=f"{prefix}{entry_url_path(entry)}" + (f"#update-{at}" if to_update and at else ""), title=_entry_name(entry),
        change=line, summary=summary, priority=_pri_of(entry) if show_priority else "", data=data,
        facts=components.facts_line(
            cves=ids, kind=str(entry.get("kind") or ""), exploited=exploited_words(entry), fix=reader_view.fix_state(entry)[0],
            tasks=len(entry_tasks(entry)), when=entry_news_at(entry) if last_change else at or str(entry.get("discovered_at") or ""), origin=_origin_word(entry),
            when_word="changed" if last_change and _was_changed(entry) else "", href=lambda c: f"{prefix}entities/{c}/", year=last_change))


def _was_changed(entry: dict[str, Any]) -> bool:
    """Whether the finding had news after its publication."""
    return entry_news_at(entry) > str(entry.get("discovered_at") or "")


def _filter_data(entry: dict[str, Any]) -> dict[str, str]:
    """What the chips of a day page and of /changes/ match a row against."""
    return {"data-tags": " ".join(entry.get("tags") or []), "data-regions": " ".join(entry.get("regions") or []),
            "data-kind": entry.get("kind") or "", "data-priority": _pri_of(entry)}


def quiet_row(entry: dict[str, Any], rec: dict[str, Any], change: dict[str, Any], *, prefix: str) -> str:
    """One smaller update in the closed list under the feed."""
    at = str(rec.get("at") or "")
    line = change.get("line") or ""
    if change.get("label", "Detail") != "Detail":
        line = f'{change["label"]}: {line}'
    return components.small_row(href=f"{prefix}{entry_url_path(entry)}#update-{at}", title=_entry_name(entry), line=line,
                                when=at, data={"data-entry-id": entry["id"]})


def quiet_section(rows_html: list[str], prefix: str) -> str:
    """The smaller updates behind one closed line. Mirrored in brief.js."""
    if not rows_html:
        return ""
    return components.section("Also changed", components.closed_block(
        _plural(len(rows_html), "smaller update"), f'<ul class="names">{"".join(rows_html)}</ul>'
        f'<p><a href="{prefix}changes/">All changes</a></p>', data={"data-quiet": True}))


def finding_sections(rows: list[tuple], quiet: list[tuple], *, prefix: str, filterable: bool = False) -> str:
    """The list of the live brief: one section for each priority, then the
    smaller updates. `rows` and `quiet` come from `feed_window`. brief.js
    writes the same markup for every other window."""
    out = []
    for p in content_model.PRIORITIES:
        tier = [finding_row(e, prefix=prefix, rec=r, change=c, filterable=filterable) for e, _st, r, c in rows if _pri_of(e) == p]
        if tier:
            out.append(components.priority_section(p, tier, data={"data-tier": p}))
    return "".join(out) + quiet_section([quiet_row(e, r, c, prefix=prefix) for e, _st, r, c in quiet], prefix)


def feed_payload(entry: dict[str, Any], *, prefix: str, since: str = "") -> dict[str, Any]:
    """The entry's rows, rendered once, for data/timeline.json: brief.js
    picks a row by window and never builds one. `updates` holds the records of
    `reader_view.feed_updates` from `since` on, oldest first, and `returns` says whether the
    record brings the entry back to the feed."""
    ups = []
    for r in reader_view.feed_updates(entry):
        if str(r.get("at") or "") < since:
            continue
        c = reader_view.change_of(r)
        ups.append({"at": str(r.get("at") or ""), "run_id": str(r.get("run_id") or ""), "returns": c["returns"],
                    "html": finding_row(entry, prefix=prefix, rec=r, change=c) if c["returns"] else quiet_row(entry, r, c, prefix=prefix)})
    return {"new": finding_row(entry, prefix=prefix), "updates": ups, "tasks": finding_tasks(entry, prefix=prefix)}


def finding_tasks(entry: dict[str, Any], *, prefix: str) -> str:
    """The tasks of one finding for the Tasks tab, "" when it has none."""
    tasks = entry_tasks(entry)
    return components.task_group(
        href=f"{prefix}{entry_url_path(entry)}", title=_entry_name(entry), priority=_pri_of(entry), data={"data-entry-id": entry["id"]},
        tasks_html=[render_inline(t, repo_links=_entry_repo_links(entry, prefix)) for t in tasks]) if tasks else ""


def render_task_group(entry: dict[str, Any], *, prefix: str, base_url: str | None = None,
                      stamp: str = "", brief: bool = False) -> str:
    """The do-now tasks of one finding under its name, "" when it has none.
    brief.js adds the tick to each task. `brief` shows the first sentence of
    each task, the finding under the name has the whole."""
    tasks = entry_tasks(entry)
    if not tasks:
        return ""
    url = f"{prefix}{entry_url_path(entry)}"
    pri = _pri_of(entry)
    name = _entry_name(entry)
    items = "".join(
        f'<li class="action-list__item"><div class="action-list__body">'
        f'{render_inline(reader_view.first_sentence(t, 30) if brief else t, base_url=base_url, repo_links=_entry_repo_links(entry, prefix))}</div></li>'
        for t in tasks)
    return (f'<li class="task-group" data-entry-id="{_escape(entry["id"])}"><p class="task-ref">'
            f'<span class="pri pri--{pri}">{pri.capitalize()}</span> '
            f'<a href="{_escape(url)}">{_escape(name)}</a>'
            + (f' <span class="muted">{_escape(stamp)}</span>' if stamp else "")
            + f'</p><ul class="task-list">{items}</ul></li>')


def render_entry_card(
    entry: dict[str, Any],
    *,
    prefix: str = "",
    base_url: str | None = None,
    entries_by_id: dict[str, dict[str, Any]] | None = None,
    lead: bool = False,
) -> str:
    """The canonical `.finding` · used on day pages, entity-page embeds,
    feed bodies and briefbook.json. Carries data-tags/data-regions/
    data-kind/data-priority/data-discovered/data-updated so the filter chips
    and brief.js keep working. The main analysis renders first,
    then evidence, then every changelog record as a styled
    `.entry-update` block (render_update_sections)."""
    url = f"{prefix}{entry_url_path(entry)}"
    body_html = enhance_brief_item_html(
        # The card's own title is an <h3>, and the same body renders on
        # several cards per page: start the body's headings below the title
        # and namespace their anchors by entry id.
        # `code_lines`: a block of detection code stands with the line that
        # says what it is. The card is the whole item of the daily feed and
        # the `html` of briefbook.json, where no page follows it.
        render_markdown(_entry_body_markdown(entry), base_url=base_url,
                        heading_base=4,
                        anchor_prefix=f'{str(entry["id"]).replace("/", "-")}-',
                        repo_links=_entry_repo_links(entry, prefix), code_lines=True)
    )
    if reader_view.detection_runs(entry):
        body_html = _callout_takes_list(body_html)
    updates_html = render_update_sections(entry, prefix=prefix, base_url=base_url)
    refs = [str(r) for r in (entry.get("references") or [])]
    refs_html = ""
    if refs:
        # Name the referenced finding, not its storage id.
        ref_links = " · ".join(
            f'<a href="{_escape(prefix)}entries/{_escape(r)}/" title="{_escape(r)}">'
            f'{_escape(_entry_ref_label((entries_by_id or {}).get(r)) or r)}</a>'
            for r in refs
        )
        refs_html = f'<p class="entry-references"><strong>Builds on:</strong> {ref_links}</p>'
    return (
        f'<article class="finding entry-card{" lead" if lead else ""}" '
        f'data-entry-id="{_escape(entry["id"])}" '
        f'data-tags="{_escape(" ".join(entry.get("tags") or []))}" '
        f'data-regions="{_escape(" ".join(entry.get("regions") or []))}" '
        f'data-kind="{_escape(entry.get("kind") or "")}" '
        f'data-priority="{_escape(_pri_of(entry))}" '
        f'data-discovered="{_escape(entry.get("discovered_at") or "")}" '
        f'data-updated="{_escape(entry.get("updated_at") or "")}">'
        f"{render_badges(entry, prefix=prefix)}"
        # Anchor on the entry id, not the bare slug: two entries from
        # different days can carry the same slug and a listing page that
        # shows both would otherwise claim one id twice.
        f'<h3 class="f-h" id="{_escape(str(entry["id"]).replace("/", "-"))}">'
        f'<a href="{_escape(url)}">{_escape(entry.get("title") or entry["id"])}</a></h3>'
        f"{body_html}{render_entry_evidence(entry)}{updates_html}{refs_html}"
        f"{render_prov_row(entry, prefix=prefix)}"
        f"{render_source_line(entry, prefix=prefix)}"
        f"</article>"
    )


# === CANONICAL BRIEF ASSEMBLER (v3) ====================================

SECTION_EMPTY_STUB = (
    "No qualifying items in window · this section is intentionally left empty."
)


def _empty_stub_html() -> str:
    return f'<p class="muted section-empty"><em>{_escape(SECTION_EMPTY_STUB)}</em></p>'


def _inline_text(s: str) -> str:
    """Headline / summary fields are *mostly* plain text, but migrated v2
    content may carry inline Markdown emphasis. Render it (escaped, no
    links) so `**bold**` never leaks verbatim into pages or feeds. Any
    `**` still literal AFTER rendering is an unbalanced marker in the
    (immutable) source field — never meaningful prose — so drop it rather
    than ship raw Markdown syntax to readers."""
    out = render_inline_no_links((s or "").strip())
    if "**" in out:
        out = out.replace("**", "")
    # a field-leading `*Word` with no matching closer is a broken emphasis
    # opener from the (immutable) source, not prose — drop the marker
    return re.sub(r"^\*+(?=\w)", "", out)


def _text_key(s: str) -> str:
    """Case/punctuation-insensitive comparison key for two pieces of prose ·
    used to spot a headline that merely restates the title."""
    return re.sub(r"[^a-z0-9]+", " ", _strip_md_emphasis(s or "").lower()).strip()


def _strip_md_emphasis(s: str) -> str:
    """Reduce a one-line field to plain text: remove PAIRED Markdown
    emphasis markers (`**x**` / `*x*` → x) before trimming stray edge
    asterisks. A bare .strip("*") on a headline that OPENS with a bold
    token ("**Avalon** framework …") eats only the edge markers and leaks
    the mid-string closer as a raw `**` into labels, bullets and feeds —
    always strip pairs first."""
    s = re.sub(r"\*\*([^*\n]+)\*\*", r"\1", s or "")
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", s)
    # anything left as ** is an unbalanced marker, never meaningful text
    return s.replace("**", "").strip().strip("*").strip()


def render_tldr_bullets(picked: list[dict[str, Any]], *, prefix: str = "") -> str:
    lis: list[str] = []
    for e in picked:
        url = f"{prefix}{entry_url_path(e)}"
        headline = _strip_md_emphasis(e.get("headline") or e.get("title") or e["id"]).rstrip(".")
        tail = _keep_arrow_attached(
            _inline_text(e.get("summary") or ""), f'<a href="{_escape(url)}">→</a>'
        )
        lis.append(
            "<li>"
            f"<strong>{_inline_text(headline)}.</strong> "
            f"{tail}"
            "</li>"
        )
    return f"<ul>{''.join(lis)}</ul>" if lis else _empty_stub_html()


# Clean, ordinal-free section titles for the editorial (.sect) headers.
_NEW_SECT_TITLE = {
    "active-threats": "Active threats, incidents, outages & disclosures",
    "trending-vulnerabilities": "Trending vulnerabilities",
    "research": "Research, reports & policy",
    "updates": "Updates to prior coverage",
    "deep-dive": "Deep dive",
    "action-items": "Action items",
}


def _sect_title(key: str, fallback: str) -> str:
    return _NEW_SECT_TITLE.get(key) or re.sub(r"^\s*\d+\.\s*", "", fallback)


def _sect_header(num: int, title: str, count: int) -> str:
    """One day-brief section header. It is a real `<h2>`: the sections are
    the day page's outline, and a `<div>` left the page reading as an h1
    followed by a flat run of h3 findings."""
    anchor = slugify(title)
    return (
        f'<h2 class="sect" id="{_escape(anchor)}">'
        f'<span class="n">{num:02d}</span>'
        f'<span class="t">{_escape(title)}</span>'
        f'<span class="c">{count} item{"" if count == 1 else "s"}</span>'
        "</h2>"
    )


def _secnav_html(items: list[tuple[str, int]]) -> str:
    """In-page jump row rendered under the TL;DR of a day brief:
    one chip per rendered section (anchor = slugified title) with its
    item count. Empty when fewer than two sections rendered."""
    if len(items) < 2:
        return ""
    chips = "".join(
        f'<a class="secnav-chip" href="#{_escape(slugify(t))}">{_escape(t)}'
        f' <span class="secnav-n">{n}</span></a>'
        for t, n in items
    )
    return f'<nav class="secnav" aria-label="Sections">{chips}</nav>'


def _keep_arrow_attached(html: str, link_html: str) -> str:
    """Join a trailing arrow link to the last word so it can never wrap onto
    a line of its own. A lone `→` under a paragraph reads as a broken list
    item; bound to the final word it reads as the end of the sentence."""
    body = html.rstrip()
    cut = body.rfind(" ")
    if cut < 0:
        return f'<span class="nowrap-tail">{body} {link_html}</span>'
    return (
        body[:cut]
        + f' <span class="nowrap-tail">{body[cut + 1:]} {link_html}</span>'
    )


def render_tldr_list(
    picked: list[dict[str, Any]], *, prefix: str = "",
    eyebrow: str = "TL;DR · the day in one read",
) -> str:
    """The numbered TL;DR list at the top of a day's feed body."""
    if not picked:
        return ""
    lis: list[str] = []
    for i, e in enumerate(picked, 1):
        url = f"{prefix}{entry_url_path(e)}"
        headline = _strip_md_emphasis(e.get("headline") or e.get("title") or e["id"]).rstrip(".")
        summ = _inline_text(e.get("summary") or "")
        tail = _keep_arrow_attached(summ, f'<a href="{_escape(url)}">→</a>')
        lis.append(
            f'<li data-entry-id="{_escape(e["id"])}"><span class="num">{i:02d}</span>'
            f"<span><b>{_inline_text(headline)}.</b> {tail}</span></li>"
        )
    return (
        '<div class="tldr">'
        f'<span class="eyebrow eyebrow--muted">{_escape(eyebrow)}</span>'
        f'<ol>{"".join(lis)}</ol></div>'
    )


def render_action_items(entries: list[dict[str, Any]], *, prefix: str,
                        base_url: str | None = None, in_order: bool = False) -> tuple[str, int]:
    """Every do-now task of `entries`, grouped under its finding, highest
    priority first (`action_sort_key`, or the caller's order with
    `in_order`). Returns `(html, count)`, "" when no entry carries a task,
    the normal case."""
    ordered = entries if in_order else sorted(entries, key=action_sort_key)
    groups = [render_task_group(e, prefix=prefix, base_url=base_url) for e in ordered]
    n = sum(len(entry_tasks(e)) for e in ordered)
    return (f'<ul class="action-list" data-action-list>{"".join(groups)}</ul>' if n else ""), n


def render_brief_sections(
    entries: list[dict[str, Any]],
    runs: list[dict[str, Any]],
    *,
    prefix: str = "",
    base_url: str | None = None,
    entries_by_id: dict[str, dict[str, Any]] | None = None,
    updated_entries: list[dict[str, Any]] | None = None,
    updates_day: str | None = None,
    updates_window: tuple[datetime | None, datetime | None] | None = None,
    action_entries: list[dict[str, Any]] | None = None,
) -> str:
    """The body of one day in the daily RSS feed: the day's sections with
    whole cards, because a feed body has no other page to open. (The day
    page groups by priority like the live brief.) `entries` must already be
    scoped to the day (by discovered_at).
    `runs` are the day's run records. One line at the end counts them and
    says where their notes stand, with `base_url`, the page of the day.
    Sections render only when non-empty.

    § Updates to Prior Coverage is derived from the entries' changelog
    (docs/pipeline.md § Entry lifecycle): `updated_entries` are the entries
    with at least one `updates[]` record dated inside the scope — a UTC day
    (`updates_day`) or a [since, until) window (`updates_window`) — and each
    such record renders as an update card (type · time · summary · section
    body · link). An entry first published AND updated in scope appears in
    both its kind section and § Updates.

    `action_entries` (default: `entries`) are the entries whose tasks fill
    § Action Items: a day page adds the earlier entries whose changelog
    record that day changed their tasks or priority.
    """
    ops = list(entries)
    by_id = entries_by_id or {e["id"]: e for e in ops}

    buckets: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in ops:
        skey = entry_section_key(e)
        if skey:
            buckets[skey].append(e)
    for skey in buckets:
        buckets[skey].sort(key=entry_sort_key)

    # § Updates: (entry, record) pairs dated in scope, newest first.
    update_hits: list[tuple[dict[str, Any], dict[str, Any]]] = []
    since, until = updates_window if updates_window else (None, None)
    for e in updated_entries if updated_entries is not None else []:
        for rec in update_records_in(e, since, until, day=updates_day):
            update_hits.append((e, rec))
    update_hits.sort(key=lambda er: (str(er[1].get("at") or ""), er[0]["id"]), reverse=True)

    out: list[str] = [render_tldr_list(select_tldr_entries(ops), prefix=prefix)]
    secnav_items: list[tuple[str, int]] = []

    num = 0
    for key, title in DAILY_SECTIONS:
        if key in ("tldr", "verification-notes"):
            continue
        if key == "action-items":
            actions_html, n_actions = render_action_items(
                action_entries if action_entries is not None else ops,
                prefix=prefix, base_url=base_url)
            if not n_actions:
                continue
            num += 1
            out.append(_sect_header(num, _sect_title(key, title), n_actions) + actions_html)
            secnav_items.append((_sect_title(key, title), n_actions))
            continue
        if key == "updates":
            if not update_hits:
                continue
            num += 1
            # New developments as full cards first; corrections and
            # improvements (they never re-float an entry either) as one
            # compact list after them.
            cards = "".join(
                render_update_card(e, rec, prefix=prefix, base_url=base_url)
                for e, rec in update_hits if str(rec.get("type") or "update") == "update"
            )
            fixes = [(e, rec) for e, rec in update_hits
                     if str(rec.get("type") or "update") != "update"]
            if fixes:
                cards += (
                    '<div class="fix-group">'
                    f'<h3 class="fix-group__h">Corrections and improvements<span class="esec-n">{len(fixes)}</span></h3>'
                    '<ul class="fix-list">'
                    + "".join(render_fix_row(e, rec, prefix=prefix) for e, rec in fixes)
                    + "</ul></div>"
                )
            out.append(_sect_header(num, _sect_title(key, title), len(update_hits)) + cards)
            secnav_items.append((_sect_title(key, title), len(update_hits)))
            continue
        section_entries = buckets.get(key, [])
        if not section_entries:
            continue
        num += 1
        findings = "".join(
            render_entry_card(
                e, prefix=prefix, base_url=base_url,
                entries_by_id=by_id, lead=(e.get("priority") == "critical"),
            )
            for e in section_entries
        )
        out.append(_sect_header(num, _sect_title(key, title), len(section_entries)) + findings)
        secnav_items.append((_sect_title(key, title), len(section_entries)))

    out.insert(1, _secnav_html(secnav_items))
    if base_url:
        n = len(runs or [])
        out.append(
            '<p class="verif">AI-generated by '
            + (f"{n} pipeline run" + ("" if n == 1 else "s") if n else "the pipeline")
            + ', no human review. What each run checked and left out stands on its own page, linked from the '
            f'<a href="{_escape(base_url)}">page of the day</a>.</p>'
        )
    return "".join(out)


# === LIVE BRIEF + DAY PAGES (v3) =======================================

DEFAULT_WINDOW_HOURS = 24
BRIEF_WINDOW_CHOICES = (6, 12, 24, 48, 72, 168)
BRIEFBOOK_WINDOW_DAYS = 35
ALERTS_WINDOW_DAYS = 7


_REGIONS_AROUND = {"switzerland": ("dach", "europe"), "dach": ("switzerland", "europe"), "uk": ("europe",), "nordics": ("europe",)}
FILTER_TOPICS = 24      # chips for the most frequent topics


def _filter_defs(entries: list[dict[str, Any]]) -> tuple[list[str], list[str], list[str]]:
    kinds: list[str] = []
    seen: set[str] = set()
    for e in entries:
        k = e.get("kind")
        if k and k not in seen:
            seen.add(k)
            kinds.append(k)
    tags = [t for t, _n in sorted(Counter(t for e in entries for t in e.get("tags") or []).items(),
                                  key=lambda x: (-x[1], x[0]))]
    # The reader's own region first, then the ones around it, then by name.
    home = threat_landscape.org_lens()["home_region"]
    near = [home, *_REGIONS_AROUND.get(home, ())]
    regions = sorted({r for e in entries for r in (e.get("regions") or [])},
                     key=lambda r: (near.index(r) if r in near else len(near), _facet_name(r).lower()))
    return kinds, tags, regions


# The brief's windows count back from its newest run, so a reader between
# fires still sees the last fire's findings under "last 24 h". Past this many
# hours without a new run the LIVE badge says how old the brief is instead
# (brief.js), so a stalled pipeline never reads as live (site review
# 2026-12-06: a reader two days on saw 45-hour-old findings under LIVE).
LIVE_STALE_HOURS = 36


def _window_label(hours: int) -> str:
    return f"{hours // 24} days" if hours % 24 == 0 and hours > 24 else f"{hours} hours"


def window_words(hours: int) -> str:
    """"Last 24 hours", "Last 2 days". Mirrored in brief.js."""
    return f"Last {_window_label(hours)}"


HOW_IT_WORKS = (
    "An AI agent collects reports and writes one page for each finding. A second agent then checks every claim against its "
    "source. When something changes, the page is updated and the change gets a date. No human reviews the findings, so check "
    "the linked source before you act on a critical one.")
LAST_VISIT_NOTE = "Your browser remembers when you were last here, so that the brief can draw the line \u201cYour last visit\u201d. Nothing is sent."


def what_this_is() -> str:
    """The paragraphs that explain the site, on the landing and the About
    page under a heading that asks what this is: `site.lede`, how it works, and the note of a demo
    setup (`site.demo_note`, its first sentence in bold). A fork's own
    `hero_title` and `hero_subtitle` stand below."""
    paras = [("", HOME_LEDE), ("How it works.", HOW_IT_WORKS)]
    if DEMO_NOTE:
        first, _, rest = DEMO_NOTE.partition(". ")
        paras.append((first.rstrip(".") + ".", rest))
    if HERO_TITLE:
        paras.append((f"{HERO_EYEBROW}: {HERO_TITLE}" if HERO_EYEBROW else HERO_TITLE, HERO_SUBTITLE))
    return "".join("<p>" + (f"<b>{_escape(a)}</b> " if a else "") + f"{_escape(b)}</p>" for a, b in paras)


def home_intro() -> str:
    """The first line of the live page, one sentence: what the site is, for
    whom (`site.intro`), and that it is a demo setup when `site.demo_note` says
    so (its first sentence goes in front)."""
    demo = DEMO_NOTE.partition(". ")[0].rstrip(".")
    if not demo:
        return HOME_INTRO
    first = HOME_INTRO.split(" ", 1)[0]
    said = HOME_INTRO if first == SITE_NAME or first[1:] != first[1:].lower() else HOME_INTRO[:1].lower() + HOME_INTRO[1:]
    return f"{demo}: {said}"


def render_live_brief_page(
    entries: list[dict[str, Any]],
    *,
    ref_ts: datetime,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    leads_html: str = "",
) -> str:
    """/ · the landing page IS the live brief: what is new or changed in the
    default window, most urgent first, with the tasks one click away. An
    earlier finding returns only when an update changes what to do, or a
    correction says that a task or the priority was wrong
    (`reader_view.change_of`). The smaller updates wait in a closed list.
    brief.js picks the rows of any other window from data/timeline.json, so
    client and server never render the same row twice in two ways, and it
    draws the line of the last visit. `leads_html` is the part with the open
    leads (cve_history.render_landing)."""
    since = ref_ts - timedelta(hours=DEFAULT_WINDOW_HOURS)
    rows, quiet = feed_window(entries, since, ref_ts)
    shown = [x[0] for x in rows]
    # The chips serve every window the reader can choose.
    widest = [x[0] for x in feed_window(entries, ref_ts - timedelta(hours=max(BRIEF_WINDOW_CHOICES)), ref_ts)[0]]

    def window_key(hours: int) -> list[str]:
        r, q = feed_window(entries, ref_ts - timedelta(hours=hours), ref_ts)
        return [x[0]["id"] + x[1] for x in r + q]
    # A window that shows the same rows as the next wider one is no choice.
    keys = {h: window_key(h) for h in BRIEF_WINDOW_CHOICES}
    windows = [h for i, h in enumerate(BRIEF_WINDOW_CHOICES) if h == DEFAULT_WINDOW_HOURS
               or h == BRIEF_WINDOW_CHOICES[-1] or keys[h] != keys[BRIEF_WINDOW_CHOICES[i + 1]]]
    # Data island: the constants brief.js needs (CSP-safe application/json,
    # it never runs).
    config = {
        "briefbook_url": "data/timeline.json",
        "default_hours": DEFAULT_WINDOW_HOURS,
        "lens_regions": list(ORG_LENS_REGIONS),
        "priority_rank": PRIORITY_RANK,
        "reference_ts": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "stale_hours": LIVE_STALE_HOURS,
    }
    data_island = (
        '<script type="application/json" id="brief-config">'
        + _escape_json_island(json.dumps(config, sort_keys=True)) + "</script>"
    )
    kinds, tags, regions = _filter_defs(widest)
    # Every kind gets a chip, not only those of the default window: the
    # reader widens the window in the browser. brief.js hides the chips
    # without a finding in the chosen window.
    kinds += [k for k in content_model.KINDS if k not in kinds]

    def chips(fk: str, values: Iterable[str]) -> tuple[tuple[str, str], ...]:
        return tuple((str(v), _facet_name(v)) for v in values)
    panel = components.filter_panel([
        components.Group("Priority", "priority", chips("priority", content_model.PRIORITIES)),
        components.Group("Kind", "kind", chips("kind", kinds)),
        components.Group("Region", "region", chips("region", regions)),
        components.Group("Topic", "tag", tuple(sorted(chips("tag", tags[:FILTER_TOPICS]), key=lambda x: x[1].lower()))),
        components.Group("Order", "order", (("priority", "Most urgent first"), ("run", "By run")), kind="view", pressed="priority"),
        components.Group("Show", "view", (("full", "Titles and summaries"), ("compact", "Titles only")), kind="view", pressed="full"),
    ])
    n_tasks = sum(len(entry_tasks(e)) for e in shown)
    head = components.page_head(LIVE_TITLE, home_intro(), body=(
        components.window_control([(str(h), window_words(h)) for h in windows], str(DEFAULT_WINDOW_HOURS),
                                  last_run=ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"))
        + components.controls(components.tabs([("findings", "Findings", "findings", len(rows)), ("tasks", "Tasks", "action-items", n_tasks)]), panel)))
    if not rows:
        last = max(map(reader_view.feed_at, entries), default="")
        nothing = f"No finding in the last {DEFAULT_WINDOW_HOURS} hours." + (f" The last one is from {components.date_words(last, year=False)}." if last else "")
        feed_top = components.section("Findings", components.empty(
            nothing, action_html=components.button("Show 7 days", data={"data-window-set": "168"}, js=True)))
    else:
        feed_top = ""
    earlier = components.section("Earlier", components.button("Show one more day", data={"data-window-more": True}, js=True)
                                 + f'<p class="muted" data-window-end><a href="{prefix}daily/">Every day in the archive</a></p>')
    task_list = "".join(finding_tasks(e, prefix=prefix) for e in shown)
    tasks_part = components.section(
        "Tasks", f'<div data-action-list>{task_list}</div>'
        + components.empty("No finding in this window has a task.", data={"data-action-empty": True, "hidden": bool(n_tasks)})
        + f'<p class="small">A tick stays in this browser. What to look for in the logs is under <a href="{prefix}hunt/">Hunt</a>.</p>',
        side_html=components.button("Copy as checklist", data={"data-copy-actions": True}, js=True, hidden=not n_tasks)
        + '<p role="status" data-copy-status></p><textarea data-copy-text hidden readonly aria-label="Tasks as text"></textarea>')
    about = components.section("What this is", '<div class="prose">' + what_this_is()
        + f'<p class="js">{_escape(LAST_VISIT_NOTE)}</p><p><a href="{prefix}about/">How it works in detail</a></p>'
        + '<p class="small js">Keys: <kbd>j</kbd> and <kbd>k</kbd> move between findings, <kbd>o</kbd> opens one, <kbd>/</kbd> searches.</p></div>', id="what")
    body = f"""{head}
{data_island}
<div class="tab-findings" id="findings">
<div id="brief-timeline" tabindex="-1" aria-label="Findings" data-region="body" data-brief-timeline>{feed_top}{finding_sections(rows, quiet, prefix=prefix)}</div>
{earlier}
{leads_html}
</div>
<div class="tab-tasks" id="action-items" data-region="body" data-action-items>{tasks_part}</div>
{about}
"""
    # The landing page carries the WebSite/Organization identity nodes plus
    # a CollectionPage enumerating the current window, so search engines and
    # answer engines get both the site identity and today's content in one
    # fetch of the canonical root URL.
    json_ld = _ld_home(site_url) + [
        _ld_collection(
            name=f"{SITE_NAME}: live brief",
            description=f"{_plural(len(rows), 'finding')} in the last {DEFAULT_WINDOW_HOURS} hours.",
            canonical=canonical,
            site_url=site_url,
            items=[(site_url + entry_url_path(e), str(e.get("title") or e["id"])) for e in shown],
        )
    ]
    return base_template(
        skip=("#brief-timeline", "Skip to findings"),
        title=f"{SITE_NAME}: {TAGLINE}",
        description=components.cut_sentence(HOME_META_DESCRIPTION),
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        active_nav="live",
        extra_head=f'<script defer src="{prefix}assets/js/brief.js?v={cachebust}"></script>',
        seo={"og_type": "website", "json_ld": json_ld},
    )


def _escape_json_island(payload: str) -> str:
    """Make a JSON payload safe inside a <script type="application/json">
    data island: forbid `</script>` breakouts and HTML comment openers."""
    return (
        payload.replace("</", "<\\/")
        .replace("<!--", "<\\u0021--")
    )


DAILY_NAME = "Daily briefs"      # the one name of the archive


def _day_words(day: str, *, weekday: bool = False, year: bool = True) -> str:
    """"26 December 2026", "Saturday, 26 December 2026"."""
    t = components.parse_moment(day)
    if not t:
        return day
    return (f"{t:%A}, " if weekday else "") + f"{t.day} {t:%B}" + (f" {t.year}" if year else "")


def _day_counts(new: int, changed: int, small: int, fixes: int) -> str:
    """What one day brought, every record counted once: "8 new findings, 5
    changed findings and 2 smaller updates"."""
    parts = [_plural(new, "new finding"), _plural(changed, "changed finding"), _plural(small, "smaller update"),
             _plural(fixes, "correction or improvement", "corrections and improvements")]
    return cve_stream.and_list([p for p, n in zip(parts, (new, changed, small, fixes)) if n])


def _small_change_row(entry: dict[str, Any], rec: dict[str, Any], change: dict[str, Any], *, prefix: str, priority: bool = False) -> str:
    """A smaller change in a closed list that the chips narrow. `priority`
    says it in words where no group does."""
    at, line = str(rec.get("at") or ""), _whole_line(rec, change)
    if change.get("label", "Detail") != "Detail":
        line = f'{change["label"]}: {line}'
    if priority:
        line = f"{_pri_of(entry).capitalize()}. {line}"
    return components.small_row(href=f"{prefix}{entry_url_path(entry)}#update-{at}", title=_entry_name(entry), line=line, when=at,
                                data={"data-entry-id": entry["id"], **_filter_data(entry)})


def _run_line(run: dict[str, Any], *, prefix: str) -> tuple[str, str, str]:
    """One run of a day: its id, and what it read and published. Its notes on
    checks and gaps stand on its own page."""
    rid = str(run.get("run_id") or "")
    code = f'<span class="id">{_escape(rid)}</span>'
    hours, new, changed = run.get("window_hours"), run.get("entries_published"), run.get("entries_updated")
    said = [f"read {hours:g} hours of sources"] if isinstance(hours, (int, float)) and str(run.get("kind") or "intel") == "intel" else []
    if isinstance(new, int):
        said.append(f"published {_plural(new, 'finding') if new else 'no finding'}")
    if isinstance(changed, int) and changed:
        said.append(f"changed {_plural(changed, 'earlier finding')}")
    words = cve_stream.and_list(said)
    kind = {"audit": "Quality audit"}.get(str(run.get("kind") or ""), "")
    words = ": ".join(x for x in (kind, words) if x)
    return (f'<a href="{prefix}{run_url_path(run)}">{code}</a>' if _has_run_page(rid) else code, "", _escape(words[:1].upper() + words[1:]))


def render_day_page(
    day: str,
    day_entries: list[dict[str, Any]],
    day_runs: list[dict[str, Any]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    prev_day: str | None = None,
    next_day: str | None = None,
    updated_entries: list[dict[str, Any]] | None = None,
) -> str:
    """/daily/YYYY-MM-DD/ · one UTC day in the layout and with the rows of the
    live brief: a section for each priority, the smaller updates and the
    corrections behind one line each, the Tasks tab (`day_task_entries`: the
    day's entries plus those whose record that day changed their priority,
    immediate action or actions), then the runs of the day. `updated_entries`
    are the entries with a changelog record of that day."""
    ops = sorted(list(day_entries), key=entry_sort_key)
    start = datetime.fromisoformat(f"{day}T00:00:00+00:00")
    everything = list({e["id"]: e for e in ops + list(updated_entries or [])}.values())
    rows, quiet = day_window(day, ops, updated_entries or [])
    # What no feed shows: corrections and improvements that moved no task.
    shown = {id(r) for e in everything for r in reader_view.feed_updates(e)}
    fixes = sorted(((e, r) for e in updated_entries or [] for r in update_records_in(e, None, None, day=day)
                    if id(r) not in shown), key=lambda x: (PRIORITY_RANK.get(_pri_of(x[0]), 2), str(x[1].get("at") or "")))
    n_new = sum(x[1] == "new" for x in rows)
    counts = _day_counts(n_new, len(rows) - n_new, len(quiet), len(fixes))

    sections = []
    for p in content_model.PRIORITIES:
        tier = [finding_row(e, prefix=prefix, rec=r, change=c, filterable=True) for e, _st, r, c in rows if _pri_of(e) == p]
        if tier:
            sections.append(components.priority_section(p, tier, data={"data-tier": p, "data-rows": "count"}))
    folds = "".join(
        components.closed_block(name, f'<ul class="names">{"".join(lis)}</ul>', data={"data-rows": "count"})
        for name, lis in (
            (_plural(len(quiet), "smaller update"), [_small_change_row(e, r, c, prefix=prefix) for e, _st, r, c in quiet]),
            (_plural(len(fixes), "correction or improvement", "corrections and improvements"),
             [_small_change_row(e, r, reader_view.change_of(r), prefix=prefix) for e, r in fixes])) if lis)
    if folds:
        sections.append(components.section("Also changed", folds, data={"data-rows": True}))
    no_match = components.empty("No finding of this day matches the filter.", data={"data-rows-empty": True, "hidden": True},
                                action_html=components.button("Clear filters", data={"data-filter-reset": True}, js=True))
    findings = "".join(sections) + no_match if sections else components.section(
        "Findings", components.empty("No finding was published or changed on this day."))

    tasked = [e for e in day_task_entries(ops, updated_entries, day) if entry_tasks(e)]
    n_tasks = sum(len(entry_tasks(e)) for e in tasked)
    tasks = components.section("Tasks", "".join(finding_tasks(e, prefix=prefix) for e in tasked)
                               or components.empty("No finding of this day has a task."))

    kinds, tags, regions = _filter_defs(everything)
    pris = [p for p in content_model.PRIORITIES if any(_pri_of(e) == p for e in everything)]

    def chips(fk: str, values: Iterable[str]) -> tuple[tuple[str, str], ...]:
        return tuple((str(v), _facet_name(v)) for v in values)
    panel = components.filter_panel([
        components.Group("Priority", "priority", chips("priority", pris)),
        components.Group("Kind", "kind", chips("kind", kinds)),
        components.Group("Region", "region", chips("region", regions)),
        components.Group("Topic", "tag", tuple(sorted(chips("tag", tags[:FILTER_TOPICS]), key=lambda x: x[1].lower()))),
    ]) if everything else ""
    around = [(f"{prefix}daily/{d}/", f"{word}: {components.date_words(d, year=False)}") if d else None
              for d, word in ((next_day, "Day after"), (prev_day, "Day before"))]
    archive = components.link_button(f"All {DAILY_NAME.lower()}", f"{prefix}daily/")
    today = "" if next_day else f' What is new right now stands in the <a href="{prefix or "./"}">live brief</a>.'
    head = components.page_head(_day_words(day), "What was new on this day, in its current state.", side_html=(
        f"<p>{start:%A}</p>" + components.pager(*around, label="The day before and after")), body=(
        (f"<p>{_escape(counts[:1].upper() + counts[1:])}.{today}</p>" if counts else f"<p>{today.strip()}</p>" if today else "")
        + (components.controls(components.tabs([("findings", "Findings", "findings", len(rows)), ("tasks", "Tasks", "action-items", n_tasks)]), panel)
           if everything else "")))
    runs_part = components.section("Runs of this day", components.names(_run_line(r, prefix=prefix) for r in day_runs)
                                   + '<p class="small">A run also counts repairs that change nothing for a reader, so its number can be higher than that of the day. '
                                   'What it checked, and which sources it could not read, stands on its page.</p>') if day_runs else ""
    other = components.section("Other days", components.pager(*around, label="Other days") + f'<p class="btns">{archive}</p>')
    body = f"""{head}
<div class="tab-findings" id="findings" data-region="body">{findings}</div>
<div class="tab-tasks" id="action-items" data-region="body">{tasks}</div>
{runs_part}
{other}
"""
    name = f"Threat brief of {_day_words(day)}"
    top = next((x[0] for x in rows), None)
    description = components.cut_sentence(
        f"{_day_words(day)}: " + (f"{counts}. " if counts else "no finding was published or changed on this day. ")
        + (f"First: {_entry_name(top).rstrip('.')}." if top else ""))
    return base_template(
        title=f"{name} · {SITE_NAME}",
        description=description,
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        active_nav="daily",
        seo={
            "og_type": "article",
            "breadcrumb": [(SITE_NAME, site_url), (DAILY_NAME, site_url + "daily/"), (_day_words(day), canonical)],
            "parents": False,
            "article": {"published": day, "modified": day, "section": DAILY_NAME},
            "json_ld": [_ld_collection(name=name, description=description, canonical=canonical, site_url=site_url,
                                       items=[(site_url + entry_url_path(e), e.get("title") or e["id"]) for e in ops])],
        },
    )


ARCHIVE_OPEN_DAYS = 14      # the newest months stand open until this many days show


def render_days_index_page(
    days: dict[str, list[dict[str, Any]]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    updates_by_day: dict[str, list[dict[str, Any]]] | None = None,
) -> str:
    """/daily/ · the archive: every published day, newest first, one section
    for each month and the older months behind one line. A field finds a day by
    its date, a headline or a CVE. A day with no new finding but changelog
    records on earlier ones says so, with the newest updated entry, rather
    than calling itself quiet."""
    months: dict[str, list[tuple[str, dict[str, Any], list[str]]]] = {}
    n_findings: Counter[str] = Counter()
    for day in sorted(days, reverse=True):
        entries, upd = days[day], (updates_by_day or {}).get(day, [])
        n_upd = sum(len(update_records_in(e, None, None, day=day)) for e in upd)
        # The rows of the brief of that day, so both pages name the same finding
        # first and count the same critical ones, those that came back included.
        rows, _quiet = day_window(day, entries, upd)
        moved = sorted(upd, key=lambda e: str(e.get("updated_at") or ""), reverse=True)
        said = (("" if rows[0][1] == "new" else "Changed: ") + _entry_name(rows[0][0]) if rows
                else f"No new finding. Changed: {_entry_name(moved[0])}" if moved else "No new finding. Nothing passed the checks.")
        t = components.parse_moment(day)
        link = f'<a href="{prefix}daily/{_escape(day)}/">{_escape(f"{t:%a} {t.day} {t:%b}" if t else day)}</a>'
        crit = sum(_pri_of(x[0]) == "critical" for x in rows)
        # Every form of the date that a reader sees or types, the headlines and the CVEs of the day.
        words = " ".join([day, _day_words(day, weekday=True), f"{t:%a %b}" if t else "", *(_entry_name(e) for e in [*entries, *moved]),
                          *sorted({c for e in entries for c in entry_cve_ids(e)})]).lower()
        months.setdefault(day[:7], []).append((day, {"data-day": words}, [
            components.cell(link, cls="num"), components.cell(components.keep_paths_whole(said)),
            components.cell(len(entries) or "", cls="num", label="New"), components.cell(crit or "", cls="num crit", label="Critical"),
            components.cell(n_upd or "", cls="num", label="Changes")]))
        n_findings[day[:7]] += len(entries)
    parts, open_days = [], 0
    for month, lines in months.items():
        t = components.parse_moment(month + "-01")
        name = f"{t:%B %Y}" if t else month
        listing = components.table(["Day", "Most urgent finding", "New", "Critical", "Changes"], [r[2] for r in lines],
                                   caption=f"The days of {name}", row_data=[r[1] for r in lines])
        if open_days >= ARCHIVE_OPEN_DAYS:
            listing = components.closed_block(f"{_plural(len(lines), 'day')}, {_plural(n_findings[month], 'finding')}", listing)
        open_days += len(lines)
        parts.append(components.section(name, listing, id=f"m-{month}", cls="days", data={"data-month": True}))
    head = components.page_head(DAILY_NAME, "One brief for each day, newest first.", body=(
        f'<p>What is new right now stands in the <a href="{prefix or "./"}">live brief</a>.</p>'
        + components.text_field("Find a day by date, headline or CVE", hint="26 December", data={"data-day-q": True})
        + f'<p class="small" role="status" data-day-count>{_plural(len(days), "day")}</p>'
        + components.empty("No day matches these words. Try a CVE id, a product or a month.", data={"data-day-empty": True, "hidden": True})))
    body = head + ("".join(parts) or components.section("Days", components.empty("No brief is published yet.")))
    first = min(days, default="")
    description = components.cut_sentence(
        f"The threat brief of each of {len(days)} days since {_day_words(first)}, with its most urgent finding." if first else "One threat brief for each day.")
    title = f"Daily threat briefs · {SITE_NAME}"
    return base_template(
        title=title,
        description=description,
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        active_nav="daily",
        seo={
            "breadcrumb": [(SITE_NAME, site_url), (DAILY_NAME, canonical)],
            "json_ld": [_ld_collection(name=title, description=description, canonical=canonical, site_url=site_url,
                                       items=[(site_url + f"daily/{d}/", f"Threat brief of {_day_words(d)}") for d in sorted(days, reverse=True)])],
        },
    )


# === PER-ENTRY PERMALINK ===============================================

# The words of a flaw type (`cves[].type`) that are no tag of the site.
_FLAW_WORDS = {"xss": "Cross-site scripting", "ssrf": "Server-side request forgery", "sqli": "SQL injection"}
_FIX_FACT = {"no fix yet": ("None yet", "crit"), "mitigation only": ("Mitigation only", "warn"), "fix available": ("Available", "ok")}
CVE_ROWS = 8              # rows of the CVE table that stand open, exploited ones first
TECHNIQUE_ROWS = 10       # techniques that stand open
HISTORY_OPEN = 4
CELL_CHARS = 110          # a longer list of versions shows its start and opens on demand


def _flaw_words(value: Any) -> str:
    return _FLAW_WORDS.get(str(value)) or _facet_name(value) if value else ""


def _product_link(name: str, key: str, prefix: str) -> str:
    return _entity_link(key, name, prefix) if key else _escape(name)


def _cve_exploited(cve: dict[str, Any]) -> bool:
    """The sources of the finding or the KEV catalogue say that it is exploited."""
    return reader_view.is_exploited(cve) or str(cve["id"]) in _KEV["listed"]


def _in_kev(cve: dict[str, Any]) -> bool:
    return "cisa-kev" in _cve_statuses(cve) or str(cve["id"]) in _KEV["listed"]


def _source_word(entry: dict[str, Any]) -> str:
    """How many sources stand behind a finding, for the rating."""
    word = _origin_word(entry).lower()
    n = _source_count(entry)
    return word or _plural(n, "source")


def entry_facts(entry: dict[str, Any], *, prefix: str, registry: dict[str, dict[str, Any]],
                prod_aliases: dict[str, str] | None = None) -> list[tuple[str, str, str]]:
    """The facts a responder checks first, for `components.facts_block`:
    product, exploited, fix, attacker needs, CVE with score, rating. Never
    more than six. A finding without a CVE says who, where and when instead."""
    prods = entry_product_links(entry, registry, prod_aliases)
    product = " and ".join(_product_link(p, k, prefix) for p, k in prods[:2 if len(prods) == 2 else 1])
    if len(prods) > 2:
        product += f' and <a href="#products">{len(prods) - 1} more</a>'
    rows = [("Product" if len(prods) < 2 else "Products", product, "")]
    cves = reader_view.cve_records(entry)
    exploited = _entry_exploited(entry)
    fix, _state = reader_view.fix_state(entry)
    fix_word, fix_cls = _FIX_FACT.get(fix, (fix.capitalize(), ""))
    if cves:
        # Per CVE when they differ: the flag of one flaw never stands on another.
        hot = [c for c in cves if _cve_exploited(c)]
        kev = [c for c in hot if _in_kev(c)]
        value = "None reported"
        if hot and len(hot) < len(cves):
            value = f'<a href="#cves">{len(hot)} of {len(cves)}</a>' + (", CISA KEV" if kev else "")
        elif hot or exploited:
            value = "Yes" + (", CISA KEV" if kev and len(kev) == len(cves) else
                             f", CISA KEV for {len(kev)} of {len(cves)}" if kev else "")
        rows.append(("Exploited", value, "crit" if hot or exploited else ""))
        if fix == "fix for some":
            n = sum("patch-available" in _cve_statuses(c) for c in cves)
            fix_word, fix_cls = f'<a href="#cves">For {n} of {len(cves)}</a>', "warn"
        # A version stands here only when it fixes every CVE of the entry and
        # no task names one: a task may ask for a later version than `fixed`.
        versions = {str(c.get("fixed") or "").strip() for c in cves}
        fixed = versions.pop() if len(versions) == 1 else ""
        ia = entry.get("immediate_action")
        tasks = [*(entry.get("actions") or []), *(ia.values() if isinstance(ia, dict) else [])]
        if fix == "fix available" and len(fixed) <= 40 and re.search(r"\d", fixed) and not any(reader_view.names_version(str(t)) for t in tasks):
            fix_word = f"Available in {_inline_text(fixed)}"
        rows.append(("Fix", fix_word, fix_cls))
        needs = [reader_view.attacker_needs(c) for c in cves]
        lead_needs = _escape(needs[0])
        if lead_needs and len(set(needs)) > 1:
            lead_needs += ', <a href="#cves">differs by CVE</a>'
        rows.append(("Attacker needs", lead_needs, ""))
        if len(cves) == 1:
            cid, score = _escape(str(cves[0]["id"])), _cvss_score(cves[0].get("cvss"))
            rows.append(("CVE", f'<a class="id" href="{prefix}entities/{cid}/">{cid}</a>'
                         + (f", {_escape(_cvss_words(score, _cvss_version(cves[0])))}" if score else ""), ""))
        else:
            scored = [(float(s), s, c) for c in cves if (s := _cvss_score(c.get("cvss"))) and re.fullmatch(r"\d+(?:\.\d+)?", s)]
            top = max(scored, key=lambda x: x[0], default=None)
            rows.append(("CVEs", f'<a href="#cves">{len(cves)}'
                         + (f", highest {_escape(_cvss_words(top[1], _cvss_version(top[2])))}" if top else "") + "</a>", ""))
    else:
        def links(kind: str) -> str:
            vals = list(entry.get(kind) or [])
            return ", ".join(f'<a href="{prefix}{kind}/{_escape(str(v))}/">{_escape(_facet_name(v))}</a>' for v in vals[:2]) + (
                f' and <a href="#record">{len(vals) - 2} more</a>' if len(vals) > 2 else "")
        rows += [("Exploited", "Yes" if exploited else "", "crit"), ("Fix", fix_word, fix_cls)]
        if entry.get("kind") == "vulnerability":
            rows.append(("CVE", "No id on file", ""))
        rows += [("Sector", links("sectors"), ""), ("Region", links("regions"), ""),
                 ("Event", components.time_tag(entry.get("event_date")), "")]
        rows = [r for r in rows if r[1]]
        for spare in ("Region", "Event", "Sector"):
            if len(rows) >= components.MAX_ENTRY_FACTS:
                rows = [r for r in rows if r[0] != spare]
    code = content_model.classification_code(entry)
    tri = entry.get("org_triage")
    if not code and isinstance(tri, dict):
        code = str(tri.get("code") or tri.get("category") or "")
    rating = ", ".join(x for x in (code, _source_word(entry)) if x)
    rows.append(("Rating", f'<a href="#rating">{_escape(rating[:1].upper() + rating[1:])}</a>', ""))
    return [r for r in rows if r[1]]


def _kev_note(entry: dict[str, Any]) -> str:
    """Where "CISA KEV" comes from when the finding itself does not say it."""
    ids = [str(c["id"]) for c in reader_view.cve_records(entry)
           if str(c["id"]) in _KEV["listed"] and "cisa-kev" not in _cve_statuses(c)]
    if not ids:
        return ""
    read = components.time_tag(str(_KEV["read_at"] or "")[:10]) or "on an unknown day"
    return f'<p class="small">{_escape(cve_stream.and_list(ids))}: listed in the CISA KEV catalogue, read {read}. The sources of this finding do not say so.</p>'


# What the structured versions of a finding say about themselves (docs/adr/0085).
VERSIONS_INTRO = "From the cited pages, checked with the finding. For a tool that compares versions: a reader goes by the text."
VERSIONS_COMPLETE = "Every range that the cited pages state is listed."
VERSIONS_INCOMPLETE = ("Incomplete: the cited pages say more about affected versions than these ranges hold. "
                       "The text has the whole boundary, and a version outside the ranges is not cleared.")
VERSIONS_NO_RANGE = "Incomplete: no cited page states a range with its start. The text has the boundary, and no version is cleared."
RECORD_LINKS_SHOWN = 5    # addresses of one kind that a finding page shows of a CVE's public record


def _said(value: Any) -> str:
    """A value of a record from outside as text: a string or a number, else ""."""
    return str(value) if isinstance(value, (str, int, float)) and not isinstance(value, bool) else ""


def _public_text(value: Any) -> str:
    """One value of a public record as HTML (cve_stream.plain: no control
    byte, no em dash, no shape of a placeholder of the renderer)."""
    return _escape(cve_stream.plain(_said(value)))


def _version_code(value: Any) -> str:
    return f"<code>{_public_text(value)}</code>"


def range_words(r: dict[str, Any]) -> str:
    """One range in the words of the vulnerabilities page (cve_stream.FACT_WORDS):
    "From 7.0 up to, not including, 7.2.6", the versions as code."""
    w = cve_stream.FACT_WORDS
    start = w["first"] if _said(r.get("introduced")) == "0" else w["from"].format(_version_code(r.get("introduced")))
    end = (w["fixed"].format(_version_code(r["fixed"])) if _said(r.get("fixed")) else
           w["last"].format(_version_code(r["last_affected"])) if _said(r.get("last_affected")) else w["open"])
    scheme = f' ({w["scheme"].format(_public_text(r["scheme"]))})' if _said(r.get("scheme")) else ""
    return f"{start} {end}{scheme}"


def render_versions_data(entry: dict[str, Any]) -> str:
    """The versions of a finding's CVEs as data, behind one line under the
    facts: each range in words, the fixed versions, and whether the ranges are
    all that the cited pages state. Only for a cves[] row that has the keys
    (content_model.has_range_keys). "" for every other entry, whose page
    stays as it was."""
    cves = reader_view.cve_records(entry)
    rows = [c for c in cves if content_model.has_range_keys(c)]
    if not rows:
        return ""
    blocks = []
    for c in rows:
        ranges = [r for r in c.get("affected_ranges") or [] if isinstance(r, dict) and _said(r.get("introduced"))]
        said = []
        for r in ranges:
            words = range_words(r)
            said.append(f'<div>{_escape(str(r.get("product") or ""))}: {words[:1].lower() + words[1:]}</div>' if _said(r.get("product")) else f"<div>{words}</div>")
        fixed = ", ".join(_version_code(v) for v in c.get("fixed_versions") or [] if _said(v))
        state = VERSIONS_COMPLETE if c.get("ranges_complete") is True else VERSIONS_INCOMPLETE if ranges else VERSIONS_NO_RANGE
        blocks.append((f'<p><b>{_escape(str(c["id"]))}</b></p>' if len(cves) > 1 else "")
                      + components.pairs([("Affected", "".join(said)), ("Fixed in", fixed), ("Ranges", state)]))
    return components.closed_block("Versions as data" + (f", {_plural(len(rows), 'CVE')}" if len(cves) > 1 else ""),
                                   f'<p class="small">{VERSIONS_INTRO}</p>' + "".join(blocks))


def _record_links(urls: Any, more_href: str) -> str:
    """Addresses a public record states behind a claim, each on its line. One
    is a link only when it is an http or https address in one piece."""
    w = cve_stream.FACT_WORDS
    said = [u for u in (urls if isinstance(urls, list) else []) if _said(u).strip()]
    out = []
    for u in said[:RECORD_LINKS_SHOWN]:
        url = _http_address(cve_stream.plain(_said(u)))
        out.append(f'<div><a href="{_escape(url)}" target="_blank" rel="noopener noreferrer">{_escape(url)}</a></div>' if url else f"<div>{_public_text(u)}</div>")
    if len(said) > RECORD_LINKS_SHOWN:
        out.append(f'<div><a href="{_escape(more_href)}">{_escape(w["more"].format(len(said) - RECORD_LINKS_SHOWN))}</a></div>')
    return "".join(out)


def render_record_facts(entry: dict[str, Any], *, prefix: str) -> str:
    """What the facts line of each CVE of a finding states (state/cve_facts/,
    as data/vulns/facts/ publishes it), behind one line under the facts: every
    score with its version and who gave it, the KEV listing with its days, and
    the addresses a source states behind a claim. Computed and not reviewed,
    and labelled so, as on /vulnerabilities/, whose words these are
    (cve_stream.FACT_WORDS). The products and versions of the record stand
    there. "" for a finding none of whose CVEs has a line on the site."""
    w = cve_stream.FACT_WORDS
    cves = reader_view.cve_records(entry)
    found = [(str(c["id"]), _FACTS[str(c["id"])]) for c in cves if isinstance(_FACTS.get(str(c["id"])), dict)]
    if not found:
        return ""
    blocks = []
    for cid, line in found:
        more = f"{prefix}vulnerabilities/?q={urllib.parse.quote(cid, safe='')}"
        unstated = line.get("unstated") if isinstance(line.get("unstated"), list) else []
        rows: list[tuple[str, str]] = []
        for sc in line.get("cvss") if isinstance(line.get("cvss"), list) else []:
            if not isinstance(sc, dict):
                continue
            by = _said(sc.get("by"))
            who = "GitHub" if by == "cna" and cid.startswith("GHSA-") else w["who"].get(by, by)
            number = f'{sc["score"]:.1f}' if isinstance(sc.get("score"), (int, float)) and not isinstance(sc.get("score"), bool) else _said(sc.get("score"))
            words = ", ".join(x for x in (number, f'CVSS {_said(sc.get("version"))}' if _said(sc.get("version")) else "", _said(sc.get("severity")),
                                          f'{w["by"]} {who}' if who else "") if x)
            rows.append((w["score"], _public_text(words) + (f'<div>{_version_code(sc["vector"])}</div>' if _said(sc.get("vector")) else "")))
        if "cvss" in unstated:
            rows.append((w["score"], _escape(w["no_score"])))
        kev = line.get("kev") if isinstance(line.get("kev"), dict) else None
        if kev:
            day = lambda k: components.time_tag(cve_stream.plain(_said(kev.get(k))))  # noqa: E731
            rows += [(w["kev"], w["added"].format(day("added")) if _said(kev.get("added")) else w["listed"]), (w["due"], day("due")),
                     (w["ransomware"], _escape(w["own_word"]).format(_public_text(kev.get("ransomware"))) if _said(kev.get("ransomware")) else "")]
        links = line.get("links") if isinstance(line.get("links"), dict) else {}
        rows += [(w["kev_link"], _record_links(links.get("kev"), more)), (w["ref"], _record_links(links.get("ref"), more))]
        products = [x for x in line.get("affected") if isinstance(x, dict)] if isinstance(line.get("affected"), list) else []
        rows.append((w["products"], f'<a href="{_escape(more)}">{_plural(len(products), "product")} with the versions of the record</a>' if products
                     else _escape(w["no_products"]) if "affected" in unstated else ""))
        blocks.append((f"<p><b>{_escape(cid)}</b></p>" if len(cves) > 1 else "") + components.pairs(rows))
    return components.closed_block("Public records" + (f", {_plural(len(found), 'CVE')}" if len(cves) > 1 else ""),
                                   f'<p class="small">{_escape(w["label"])} They are not the sources of this finding.</p>' + "".join(blocks))


def render_product_notes(entry: dict[str, Any], *, prefix: str, registry: dict[str, dict[str, Any]],
                         prod_aliases: dict[str, str] | None = None) -> str:
    """What each product of a finding is, where its record says so
    (`summary`, docs/adr/0085): the name, the description under it, and the
    page it rests on as a link (`summary_source`, an http or https address).
    "" where no product of the finding has a summary."""
    items, seen = [], set()
    for name, key in entry_product_links(entry, registry, prod_aliases):
        rec = registry.get(key) or {}
        text = " ".join(_strip_md_emphasis(str(rec.get("summary") or "")).split())
        if not key or key in seen or not text:
            continue
        seen.add(key)
        src = _http_address(rec.get("summary_source"))
        items.append((f'<b>{_product_link(str(rec.get("name") or name), key, prefix)}</b>', _escape(text),
                      f'<a href="{_escape(src)}" target="_blank" rel="noopener noreferrer">Source</a>' if src else ""))
    return components.names(items)


def _cite(entry: dict[str, Any], html_text: str) -> str:
    """Citations as small numbers, tables of the text in a box that scrolls."""
    return reader_view.cite_numbers(html_text, entry).replace(
        '<div class="table-wrap">', '<div class="scroll" tabindex="0" role="region" aria-label="Table">')


def _entry_prose(entry: dict[str, Any], md: str, *, prefix: str, base_url: str | None) -> str:
    return components.prose(_cite(entry, render_markdown(
        md, base_url=base_url, heading_base=3, repo_links=_entry_repo_links(entry, prefix), code_lines=True)))


def _cut_prose(entry: dict[str, Any], md: str, bound: int, *, prefix: str, base_url: str | None) -> str:
    """The text up to its word budget, the rest behind a line that says what it hides."""
    head, rest = reader_view.cut(md, bound)
    out = _entry_prose(entry, head, prefix=prefix, base_url=base_url)
    return out + (components.closed_block(f"More: {reader_view.fold_label(rest)}",
                                          _entry_prose(entry, rest, prefix=prefix, base_url=base_url)) if rest else "")


def _fold_line(rest: str) -> str:
    return f"More: {reader_view.fold_label(rest)}"


def _detect_list(entry: dict[str, Any], bound: int, *, prefix: str, base_url: str | None, line=_fold_line) -> str:
    """The Detect part of an entry in the list form (docs/adr/0083): what it
    says above its list, then each item with its class and, under it, its code
    with the line that says what the code is (`components.code_block`). Items
    beyond `bound` words wait behind one line, named by `line`: whole items,
    and the code is never counted or split. An entry with a second Detection
    line shows each with its own words and its own items, in order
    (`reader_view.detection_runs`). "" for an older Detection text, which the
    caller shows as it always did."""
    runs = reader_view.detection_runs(entry)
    if not runs:
        return ""
    links = _entry_repo_links(entry, prefix)
    # In order: ("lead", its Markdown) and ("item", its record). A lead goes with the items below it.
    pieces = [p for r in runs for p in ([("lead", r["lead"])] if r["lead"] else []) + [("item", i) for i in r["items"]]]
    items = [v for kind, v in pieces if kind == "item"]
    said = [(f"{_facet_name(i['telemetry'])}: " if i["telemetry"] else "") + i["text"] for i in items]

    def item(i: dict[str, Any]) -> str:
        code = i.get("code")
        return ("<li>" + (f"<b>{_escape(_facet_name(i['telemetry']))}:</b> " if i["telemetry"] else "")
                + _cite(entry, render_inline(i["text"], base_url=base_url, repo_links=links))
                + (components.code_block(_strip_controls(code["text"]), format=code["format"], origin=code["origin"],
                                         license=code.get("license") or "") if code else "") + "</li>")

    def show(some: list[tuple[str, Any]]) -> str:
        out, held = "", ""
        for kind, v in some:
            if kind == "item":
                held += item(v)
                continue
            out += (f"<ul>{held}</ul>" if held else "") + _cite(entry, render_markdown(v, base_url=base_url, heading_base=3, repo_links=links))
            held = ""
        return components.prose(out + (f"<ul>{held}</ul>" if held else ""))
    n = reader_view.open_items(pieces[0][1] if pieces[0][0] == "lead" else "", said, bound)    # at least one item stays open
    if n >= len(items):
        return show(pieces)
    cut = [k for k, (kind, _v) in enumerate(pieces) if kind == "item"][n]
    cut -= 1 if cut and pieces[cut - 1][0] == "lead" else 0
    return show(pieces[:cut]) + components.closed_block(line(said[n]), show(pieces[cut:]))


_BODY = {"data-region": "body"}


def render_do_now(entry: dict[str, Any], *, prefix: str, base_url: str | None = None) -> str:
    """Do now: the immediate action's title, every task whole, and why it
    cannot wait behind one line. "" when the entry asks for nothing."""
    tasks = entry_tasks(entry)
    if not tasks:
        return ""
    ia = entry.get("immediate_action")
    ia = ia if isinstance(ia, dict) else {}
    title, why = str(ia.get("title") or "").strip(), str(ia.get("action") or "").strip()

    def inline(t: str) -> str:
        return _cite(entry, render_inline(t, base_url=base_url, repo_links=_entry_repo_links(entry, prefix)))
    body = (f"<p><b>{_inline_text(title)}</b></p>" if title else "") + components.task_box(map(inline, tasks))
    if why and tasks != [why]:
        body += components.closed_block("Why now", components.prose(f"<p>{inline(why)}</p>"))
    return components.section("Do now", body, id="do-now", data=_BODY)


def render_change(entry: dict[str, Any], rec: dict[str, Any], change: dict[str, Any], *, prefix: str, base_url: str | None = None) -> str:
    """The newest change of a finding: what kind, its line, its text."""
    at = str(rec.get("at") or "")
    word = "Corrected" if str(rec.get("type")) == "correction" else "Changed"
    text = _record_text(entry, rec)
    body = f'<p><b>{_escape(change["label"].rstrip("."))}.</b> {components.keep_paths_whole(change["line"])}</p>'
    if reader_view.words(text) > reader_view.words(change["line"]) + 5:
        body += components.closed_block("Read the change", _entry_prose(entry, text, prefix=prefix, base_url=base_url))
    return components.section(f"{word} {components.date_words(at, year=False)}", body, id=f"update-{at}", data=_BODY)


_FIGURE_RE = re.compile(r"CVE-\d{4}-\d+|\d+(?:[.,]\d+)*")


def _record_text(entry: dict[str, Any], rec: dict[str, Any]) -> str:
    """The section of a changelog record, with its summary in front when that
    holds a number or a CVE id that the section leaves out."""
    summary = str(rec.get("summary") or "")
    body = (update_sections_by_at(entry).get(str(rec.get("at") or "")) or {}).get("body") or summary
    return f"{summary}\n\n{body}" if set(_FIGURE_RE.findall(summary)) - set(_FIGURE_RE.findall(body)) else body


# The labelled lines of an entry: reader label and the words that stay open.
_LINE_LABELS = (("exposure", "Affected", "Exposure"), ("detection", "Detect", "Detection"),
                ("triage", "Triage", "Triage"), ("takeaway", "Decide", "Defender takeaway"))


def _line_section(entry: dict[str, Any], lines: dict[str, str], kind: str, *, prefix: str, base_url: str | None, more: str = "") -> str:
    """Affected, Detect, Triage or Decide as a part of the page, `more` below the text."""
    label, name = next((x, n) for k, x, n in _LINE_LABELS if k == kind)
    md = lines.get(kind) or ""
    listed = _detect_list(entry, reader_view.wb.LABELS[name], prefix=prefix, base_url=base_url) if md and kind == "detection" else ""
    if md and kind in ("exposure", "detection"):
        md = reader_view.as_bullets(md)
    body = (listed or (_cut_prose(entry, md, reader_view.wb.LABELS[name], prefix=prefix, base_url=base_url) if md else "")) + more
    return components.section(label, body, data=_BODY) if body else ""


# A narrative up to this many words shows whole, in place of the summary.
NARRATIVE_OPEN_WORDS = 120


def render_what_happened(entry: dict[str, Any], parts: dict[str, Any], *, prefix: str,
                         base_url: str | None = None) -> str:
    """What happened: a short analysis as it stands, a long one as the summary
    with the full text behind one line. `## Depth` always waits behind one."""
    md, depth = parts["narrative"], parts["depth"]
    n = reader_view.words(md)
    summary = str(entry.get("summary") or "").strip()
    kw: dict[str, Any] = {"prefix": prefix, "base_url": base_url}
    if md and (n <= NARRATIVE_OPEN_WORDS or not summary):
        body = _entry_prose(entry, md, **kw)
    else:
        body = components.prose(f"<p>{_inline_text(summary)}</p>") if summary else ""
        if md:
            body += components.closed_block(f"Full analysis, {n} words", _entry_prose(entry, md, **kw))
    if depth:
        body += components.closed_block(f"Technical depth, {reader_view.words(depth)} words", _entry_prose(entry, depth, **kw))
    return components.section("What happened", body, data=_BODY) if body else ""


def _long_text(text: str) -> str:
    """A list of versions: whole, or its start with the whole behind one line."""
    short = _clip_words(text, CELL_CHARS)
    return _inline_text(short) + ("" if short == " ".join(text.split()) else components.closed_block("Show all", f"<p>{_inline_text(text)}</p>"))


def _cve_words(cve: dict[str, Any]) -> str:
    """"Remote code execution, no login, no user action"."""
    needs = reader_view.attacker_needs(cve)
    return ", ".join(x for x in (_flaw_words(cve.get("type")), needs[:1].lower() + needs[1:] if cve.get("type") else needs) if x)


def _cve_row(cve: dict[str, Any], *, prefix: str, words: str) -> list[str]:
    cid, st = _escape(str(cve["id"])), _cve_statuses(cve)
    affected, fixed = " ".join(str(cve.get("affected") or "").split()), " ".join(str(cve.get("fixed") or "").split())
    sub = [_long_text(affected)] if affected else []
    if words:
        sub.append(_escape(words))
    if _cve_exploited(cve):
        hot = components.cell("Exploited", cls="t crit", sub_html="CISA KEV" if _in_kev(cve) else "")
    else:
        hot = components.cell("Public exploit" if "poc-public" in st else "", cls="t")
    # "Available" and green only when the record says so: the field `fixed` can
    # hold "no official patch".
    version_in, done = re.search(r"\d", fixed), "patch-available" in st
    short = bool(version_in) and len(fixed) <= 24
    if fixed and not short:
        sub.append(f"Fixed in {_long_text(fixed)}" if version_in and done else f"Fix: {_long_text(fixed)}")
    if done or short:
        fix = components.cell(f"Fixed in {_escape(fixed)}" if short else "Available", cls="t ok" if done else "t", label="" if short else "Fix")
    elif "no-patch" in st:
        fix = components.cell("No fix", cls="t crit")
    else:
        fix = components.cell("Mitigation only" if "mitigation-only" in st else "", cls="t warn")
    score = _cvss_score(cve.get("cvss"))
    version = _cvss_version(cve)
    epss = f'EPSS {_escape(str(cve["epss"]))}' if cve.get("epss") not in (None, "") else ""
    return [components.cell(f'<a class="id" href="{prefix}entities/{cid}/">{cid}</a>', sub_html=sub), hot, fix,
            components.cell(_escape(score or _cvss_note(cve.get("cvss")) or ""), cls="t num" if score else "", label=f"CVSS {version}" if version else "CVSS", sub_html=epss)]


def render_cve_table(entry: dict[str, Any], *, prefix: str) -> str:
    """Every CVE of a finding with more than one: exploited ones first, a
    long list behind one line that says how many of the rest are exploited.
    What is the same for all stands once, in the margin."""
    cves = reader_view.cve_records(entry)
    if len(cves) < 2:
        return ""
    cves.sort(key=lambda c: not _cve_exploited(c))
    words = {_cve_words(c) for c in cves}
    same = words.pop() if len(words) == 1 else ""

    def table(part: list[dict[str, Any]], caption: str) -> str:
        versions = {_cvss_version(c) for c in part if _cvss_score(c.get("cvss"))}
        score = f"CVSS {next(iter(versions))}" if len(versions) == 1 and next(iter(versions)) else "CVSS"
        return components.table(["CVE and affected versions", "Exploited", "Fix", score],
                                [_cve_row(c, prefix=prefix, words="" if same else _cve_words(c)) for c in part], caption=caption)
    cut_at = CVE_ROWS if len(cves) > CVE_ROWS + 3 else len(cves)
    body, rest = table(cves[:cut_at], f"The {len(cves)} CVEs of this finding" if cut_at == len(cves) else f"The first {cut_at} of {len(cves)} CVEs"), cves[cut_at:]
    if rest:
        hot = sum(map(_cve_exploited, rest))
        body += components.closed_block(f"{len(rest)} more CVEs" + (f", {hot} exploited" if hot else ""), table(rest, f"The other {len(rest)} CVEs"))
    return components.section("CVEs", body, id="cves", note=f"{'Both' if len(cves) == 2 else f'All {len(cves)}'}: {same[:1].lower() + same[1:] if not same[:2].isupper() else same}." if same else "",
                              data={"data-region": "facts"})


def _one_cve_facts(entry: dict[str, Any]) -> str:
    """What the facts leave out about the CVE of a finding with only one."""
    cves = reader_view.cve_records(entry)
    if len(cves) != 1:
        return ""
    c = cves[0]
    return components.pairs([
        ("Versions", _long_text(str(c.get("affected") or ""))), ("Fixed in", _long_text(str(c.get("fixed") or ""))),
        ("Flaw", _escape(_flaw_words(c.get("type")))), ("Severity", "" if _cvss_score(c.get("cvss")) else _escape(_cvss_note(c.get("cvss")) or "")), ("Exploit code", "Public" if "poc-public" in _cve_statuses(c) else ""),
        ("EPSS", _escape(str(c["epss"])) if c.get("epss") not in (None, "") else "")])


# The fields of a changelog record (`updates[].fields`) in the reader's words.
_FIELD_WORDS = {
    "actions": "tasks", "immediate_action": "tasks", "body": "text", "summary": "text", "headline": "title", "cves": "CVEs",
    "sources": "sources", "evidence": "sources", "sourcing_note": "rating", "classification": "rating", "confidence": "rating",
    "verification": "rating", "org_triage": "rating", "affected_products": "products", "event_date": "date of the event", "entities": "names",
    "tags": "topics", "references": "related findings", "updates": "history", "closed_sources": "sources", "deep_dive": "topics"}


def render_history(entry: dict[str, Any], *, prefix: str, base_url: str | None = None,
                   run_ids: set[str] | None = None, shown: Iterable[str] = ()) -> str:
    """The changelog as one list, newest first: date, kind, one line. Each
    record opens to its section and names the run and the fields it moved.
    `shown` are the times of the records that stand at the top of the page
    already. The anchors `#updates`, `#revision-history` and `#update-<at>`
    are linked from /changes/, the feeds and other sites."""
    recs = visible_updates(entry)
    if not recs:
        return ""

    def run_link(rid: str) -> str:
        known = rid in run_ids if run_ids is not None else _has_run_page(rid)
        return f'<a href="{prefix}runs/{_escape(rid)}/">{_escape(rid)}</a>' if known else _escape(rid)

    rows = []
    for r in reversed(recs):
        at, ch, rid = str(r.get("at") or ""), reader_view.change_of(r), str(r.get("run_id") or "")
        tops = [re.split(r"[.\[]", f, maxsplit=1)[0] for f in r.get("fields") or [] if isinstance(f, str)]
        fields = list(dict.fromkeys(_FIELD_WORDS.get(f, f.replace("_", " ")) for f in tops))
        note = f"Run {run_link(rid)}" + (f" changed the {_escape(cve_stream.and_list(fields))}" if fields else "") + "." if rid else ""
        if at in shown:
            rows.append(components.record(at, ch["label"], "Shown at the top of the page.", href=f"#update-{at}", note_html=note))
        else:
            rows.append(components.record(at, ch["label"], ch["line"], id=f"update-{at}", note_html=note,
                                          body_html=_entry_prose(entry, _record_text(entry, r), prefix=prefix, base_url=base_url)))
    first, rid = str(entry.get("discovered_at") or ""), str(entry.get("run_id") or "")
    rows.append(components.record(first, "Published", "", note_html=f"Run {run_link(rid)}." if rid else ""))
    head, rest = (rows[:HISTORY_OPEN], rows[HISTORY_OPEN:]) if len(rows) - HISTORY_OPEN >= 3 else (rows, [])
    body = f'<div id="updates">{"".join(head)}{components.closed_block(f"{len(rest)} earlier", "".join(rest)) if rest else ""}</div>'
    return components.section("History", body, id="revision-history", count=len(recs))


def render_sources(entry: dict[str, Any]) -> str:
    """The numbered sources and the quotes, each behind one line. The numbers
    are the ones `cite_numbers` puts in the text: the source's place in
    `sources[]`. A CVE record page keeps its number and is named for what it
    is. Closed sources follow, cited and never linked."""
    items, primary = [], 0
    for i, s in enumerate(entry.get("sources") or []):
        if not isinstance(s, dict):
            continue
        role = (content_model.CVE_RECORD_LABEL if content_model.is_cve_record(s.get("url"))
                else str(s.get("role") or ("primary" if i == 0 else "corroborating")))
        primary += role.startswith("primary")
        items.append((f'<a href="{_escape(_safe_url(str(s.get("url") or "")))}" target="_blank" rel="noopener noreferrer">'
                      f'{i + 1}. {_escape(str(s.get("publisher") or s.get("url") or "source"))}</a>', "",
                      ", ".join(x for x in (_escape(role), components.time_tag(s.get("date"))) if x)))
    n = _source_count(entry)
    for c in entry.get("closed_sources") or []:
        if isinstance(c, dict):
            n += 1
            ref = f"reference {_escape(str(c['ref']))}" if c.get("ref") else ""
            items.append(("", f"“{_escape(str(c.get('title') or ''))}”", ", ".join(x for x in (
                "closed source", _escape(str(c.get("provider") or "")), components.time_tag(c.get("date")), ref) if x)))
    body = ""
    if items:
        said = _plural(n, "source") if n else _plural(len(items), "record")
        said += f" cited, {primary} primary" if primary else " cited"
        # Several pages can repeat the one report a finding rests on.
        if n > 1 and _origin_word(entry) == "One source":
            said += ", and the finding rests on one"
        body = components.closed_block(said, components.names(items, ordered=True),
                                       id="sources", data={"data-region": "sources"})
    quotes: list[tuple[str, list[str]]] = []
    for q in entry.get("evidence") or []:
        if isinstance(q, dict) and q.get("quote"):
            pub = str(q.get("publisher") or "").strip()
            if quotes and quotes[-1][0] == pub:
                quotes[-1][1].append(str(q["quote"]))
            else:
                quotes.append((pub, [str(q["quote"])]))
    if quotes:
        by_pub = _entry_source_by_publisher(entry)

        def said_by(pub: str) -> str:
            src = by_pub.get(pub.lower()) or {}
            link = (f'<a href="{_escape(_safe_url(str(src["url"])))}" target="_blank" rel="noopener noreferrer">{_escape(pub)}</a>'
                    if src.get("url") else _escape(pub))
            return ", ".join(x for x in (link, components.time_tag(src.get("date"))) if x)
        body += components.closed_block(_plural(sum(len(t) for _, t in quotes), "quote") + " from the sources",
                                        components.quotes((map(_inline_text, ts), said_by(pub)) for pub, ts in quotes), data={"data-region": "quote"})
    return components.section("Sources", body) if body else ""


def render_techniques(entry: dict[str, Any], *, prefix: str) -> str:
    """Every technique the entry maps (frontmatter and prose, revoked ids
    resolved forward), one line each: id, name, tactic. A technique of several
    tactics stands under the first one."""
    items, seen = [], set()
    for tac, tids in group_techniques_by_tactic(content_model.entry_technique_ids(entry, ATTACK_TECHNIQUES)):
        for tid in tids:
            if tid not in seen:
                seen.add(tid)
                items.append((f'<a class="id" href="{prefix}attack/#{_escape(tid)}">{_escape(tid)}</a>',
                              _escape(attack_technique_label(tid)), _escape(str(tac.get("name") or ""))))
    if not items:
        return ""
    cut_at = TECHNIQUE_ROWS if len(items) > TECHNIQUE_ROWS + 2 else len(items)
    body = components.names(items[:cut_at])
    if items[cut_at:]:
        body += components.closed_block(f"{len(items) - cut_at} more techniques", components.names(items[cut_at:]))
    return components.section("Techniques", body)


def render_rating(entry: dict[str, Any], *, prefix: str) -> str:
    """What the rating means in words, how sure the pipeline is, and the note
    that explains it. A finding that a rule admitted says so here."""
    lines = []
    meta = classification_meta(entry.get("classification"))
    if meta:
        rel, cred = meta["reliability_short"], meta["credibility_short"]
        lines.append(f'<b>{_escape(meta["code"])}</b> ({_escape(CLASSIFICATION_SCHEME_NAME)}). Source: {_escape(rel[:1].lower() + rel[1:])}. '
                     f"Information: {_escape(cred[:1].lower() + cred[1:])}.")
    tri = entry.get("org_triage")
    if isinstance(tri, dict) and tri.get("category"):
        code = str(tri.get("code") or "")
        lines.append(f'<b>{_escape(" ".join(dict.fromkeys(x for x in (code, str(tri["category"])) if x)))}</b>. {_escape(str(tri.get("rationale") or ""))}'.strip())
    label, conf = _verif_meta(entry)[1], str(entry.get("confidence") or "").strip()
    said = {"contradicted": "The sources disagree.", "multi-source": "More than one source reports it.",
            LEGACY_UNVERIFIED_LABEL: "Not checked again against its sources yet.",
            VERIFICATION_BADGE_LABEL["single-source-national-cert"]: "One source reports it, a national CERT.",
            VERIFICATION_BADGE_LABEL["single-source-victim"]: "One source reports it, the affected organization itself."}.get(label, "One source reports it.")
    lines.append(said + (f" Our confidence is {_escape(conf)}." if conf else ""))
    note = str(entry.get("sourcing_note") or "").strip()
    if note:
        lines.append(_inline_text(note))
    rules = cve_stream.rule_advisory_html(entry, prefix=prefix) + cve_stream.rule_admission_html(entry, prefix=prefix, families=_PRODUCTS["families"])
    return components.section("Rating", components.prose("".join(f"<p>{x}</p>" for x in lines) + rules), id="rating")


def render_related(entry: dict[str, Any], *, prefix: str, entries_by_id: dict[str, dict[str, Any]]) -> str:
    """The earlier findings this one builds on, by title."""
    items = []
    for r in entry.get("references") or []:
        other = entries_by_id.get(str(r))
        items.append((f'<a href="{prefix}entries/{_escape(str(r))}/">{_escape(_entry_name(other) if other else str(r))}</a>', "",
                      components.time_tag((other or {}).get("date"))))
    return components.section("Related", components.names(items)) if items else ""


def render_record(entry: dict[str, Any], *, prefix: str, registry: dict[str, dict[str, Any]], prod_aliases: dict[str, str] | None = None,
                  run_ids: set[str] | None = None, requirements: list[dict[str, Any]] | None = None) -> str:
    """The bookkeeping of a finding: moments, products, names, where it
    applies, topics, downloads, the run and the full title."""
    def entity(key: str) -> str:
        return _entity_link(key, str((registry.get(key) or {}).get("name") or key), prefix)

    def facet(kind: str) -> list[str]:
        return [f'<a href="{prefix}{kind}/{_escape(str(v))}/">{_escape(_facet_name(v))}</a>' for v in entry.get(kind) or []]
    linked = entry_product_links(entry, registry, prod_aliases)
    products = [_product_link(p, k, prefix) for p, k in linked]
    have = {k for _, k in linked if k}
    people = []
    for key in map(str, entry.get("entities") or []):
        kind = str((registry.get(key) or {}).get("type") or key.split(":", 1)[0])
        if kind == "product":
            if key not in have:
                products.append(entity(key))
        else:
            people.append(f"{entity(key)} ({_escape(kind.replace('-', ' '))})")
    answers = [f'<a href="{prefix}threat-model/#{_escape(r["id"])}">{_inline_text(str(r["title"]))}</a>' if r.get("title") else _escape(r["id"])
               for r in requirements or []]
    files = ['<a href="index.md" type="text/markdown">Markdown</a>', '<a href="stix.json" type="application/json" download>STIX 2.1</a>']
    if ATTACK_VERSION and content_model.entry_technique_ids(entry, ATTACK_TECHNIQUES):
        files.append('<a href="attack-layer.json" download>Navigator layer</a>')
    rid = str(entry.get("run_id") or "")
    known = (rid in run_ids) if run_ids is not None else is_safe_path_segment(rid)
    title = _strip_md_emphasis(str(entry.get("title") or ""))

    def moment(ts: Any) -> str:
        return components.time_tag(ts, clock=True) + (" UTC" if ts and len(str(ts)) > 10 else "")
    body = components.pairs([
        ("Published", moment(entry.get("discovered_at"))), ("Changed", moment(entry.get("updated_at"))),
        ("Event", components.time_tag(entry.get("event_date"))),
        ("Products", f'<span id="products">{", ".join(products)}</span>' if products else ""), ("Names", ", ".join(people)),
        ("Applies to", ", ".join(facet("regions") + facet("sectors"))), ("Topics", ", ".join(facet("tags"))),
        ("Answers", ", ".join(answers)), ("Download", ", ".join(files)),
        ("Run", (f'<a href="{prefix}runs/{urllib.parse.quote(rid, safe="")}/">{_escape(rid)}</a>' if known else _escape(rid)) if rid else ""),
        ("Imported from", _escape(str(entry.get("migrated_from") or "").strip())),
        ("Full title", _escape(title) if title and _text_key(title) != _text_key(_entry_name(entry)) else "")])
    return components.section("Record", body, id="record", data={"data-region": "record"})


def entry_page_title(entry: dict[str, Any], product: str = "") -> str:
    """The title in a search result: a finding about one CVE starts with its
    id and the product, when the headline does not name them. The name of the
    site stands only behind a title of up to 60 characters."""
    name, cves = _entry_name(entry), entry_cve_ids(entry)
    if len(cves) == 1 and cves[0] not in name:
        name = cves[0] + (f", {product}" if product and product.lower() not in name.lower() else "") + f": {name}"
    return name if len(name) > 60 else f"{name} · {SITE_NAME}"


def entry_page_description(entry: dict[str, Any]) -> str:
    """The text in a search result: the state first, then the summary, at most
    155 characters."""
    hot, fix = exploited_words(entry), reader_view.fix_state(entry)[0]
    state = " ".join(f"{x}." for x in (hot if isinstance(hot, str) else "Exploited" if hot else "", fix.capitalize()) if x)
    text = _strip_md_emphasis(str(entry.get("summary") or entry.get("headline") or ""))
    return f"{state} {components.cut_sentence(text, 154 - len(state) if state else 155)}".strip()


def render_entry_page(
    entry: dict[str, Any],
    *,
    entries_by_id: dict[str, dict[str, Any]],
    registry: dict[str, dict[str, Any]],
    runs_by_id: dict[str, dict[str, Any]],
    day_pages: set[str],
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    prod_aliases: dict[str, str] | None = None,
    requirements: list[dict[str, Any]] | None = None,
) -> str:
    """/entries/YYYY-MM-DD/<slug>/ · one finding, decision first: title, what
    to do now, the facts, the last change, what happened, affected versions,
    detection, triage, what to decide, hand over, sources. The reference part
    (techniques, rating, related, history, record) ends the page and is one
    closed line on the phone. Nothing stands beside the text.

    Everything is decided at render time, so an entry without tasks, labelled
    lines or updates, and one written before the word budget, gets the same
    page with fewer parts. `runs_by_id` decides which run ids link a page,
    `prod_aliases` is the build's product alias index and `requirements` the
    threat model requirements the entry answers."""
    entry = reader_view.without_old_mark(entry)
    day = entry["date"]
    # An entry of the last week stands in the live brief's windows and links
    # back there, an older one to its day page. app.js points the link at the
    # page the reader came from.
    recent = day not in day_pages or (date.fromisoformat(max(day_pages)) - date.fromisoformat(day)).days < 7
    parent_url, parent_label = ((prefix or "./", "the live brief") if recent
                                else (f"{prefix}daily/{day}/", f"the brief of {components.date_words(day)}"))
    name = _entry_name(entry)
    kw: dict[str, Any] = {"prefix": prefix, "base_url": canonical}
    upd = str(entry.get("updated_at") or "")
    margin = [components.priority_word(_pri_of(entry)), _escape(str(entry.get("kind") or "").replace("-", " ").capitalize()),
              "Deep dive" if entry.get("deep_dive") else "", "Attack surface" if content_model.surface_hit(entry) else "",
              f'<a href="#revision-history">Changed {components.time_tag(upd)}</a>' if upd else components.time_tag(entry.get("discovered_at"))]
    changes = [x for x in (reader_view.latest_change(entry, corrections=False), reader_view.later_correction(entry)) if x]
    parts = reader_view.split_analysis(entry)
    products = entry_product_links(entry, registry, prod_aliases)
    facts = components.facts_block(entry_facts(entry, prefix=prefix, registry=registry, prod_aliases=prod_aliases))
    ref = (render_techniques(entry, prefix=prefix) + render_rating(entry, prefix=prefix)
           + render_related(entry, prefix=prefix, entries_by_id=entries_by_id)
           + render_history(entry, run_ids=set(runs_by_id), shown=[str(r.get("at") or "") for r, _ in changes], **kw)
           + render_record(entry, prefix=prefix, registry=registry, prod_aliases=prod_aliases, run_ids=set(runs_by_id), requirements=requirements))
    body = "\n".join(x for x in (
        f'<p class="crumbs"><a href="{_escape(parent_url)}" data-back-link>Back to {_escape(parent_label)}</a></p>',
        components.finding_head(name, margin=margin),
        render_do_now(entry, **kw),
        components.section("Facts", facts + _kev_note(entry) + render_versions_data(entry) + render_record_facts(entry, prefix=prefix)),
        *(render_change(entry, r, ch, **kw) for r, ch in changes),
        components.section("Not re-verified", components.prose(f"<p>{_escape(LEGACY_UNVERIFIED_NOTE)}</p>")) if entry.get("legacy_unverified") else "",
        render_what_happened(entry, parts, **kw),
        _line_section(entry, parts, "exposure", more=render_product_notes(entry, prefix=prefix, registry=registry, prod_aliases=prod_aliases) + _one_cve_facts(entry), **kw),
        render_cve_table(entry, prefix=prefix),
        *(_line_section(entry, parts, k, **kw) for k in ("detection", "triage", "takeaway")),
        components.section("Hand over", components.hand_over(ticket=entry_ticket_md(entry, site_url), priority=_pri_of(entry),
                                                             kind=str(entry.get("kind") or ""), report_url=entry_feedback_url(entry))),
        render_sources(entry),
        components.closed_block("Techniques, rating, record" if ref.startswith('<section class="sec"><div class="name"><h2>Techniques') else "Rating, record",
                                ref, cls="ref", fold=True),
    ) if x)
    # Breadcrumb trail (absolute URLs) mirroring the entry's real parent
    # navigation — every crumb points at a page that exists.
    trail: list[tuple[str, str]] = [(SITE_NAME, site_url)]
    if day in day_pages:
        trail.append(("Daily", site_url + "daily/"))
        trail.append((day, site_url + f"daily/{day}/"))
    else:
        trail.append(("Live", site_url))
    trail.append((name, canonical))
    entry_ld = _ld_article(entry, canonical=canonical, site_url=site_url, registry=registry)
    # Point answer engines at the raw-source twin of this permalink.
    entry_ld["encoding"] = {
        "@type": "MediaObject",
        "contentUrl": canonical + "index.md",
        "encodingFormat": "text/markdown",
    }
    return base_template(
        title=entry_page_title(entry, products[0][0] if len(products) == 1 else ""),
        description=entry_page_description(entry),
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        rel_alternate=[
            ("text/markdown", "Raw Markdown source", canonical + "index.md"),
        ],
        seo={
            "og_type": "article",
            "breadcrumb": trail,
            "parents": False,
            "article": {
                "published": entry.get("discovered_at"),
                "modified": entry.get("updated_at") or entry.get("discovered_at"),
                "section": entry.get("kind"),
                "tags": list(entry.get("tags") or []) + list(entry.get("regions") or []),
            },
            "json_ld": [entry_ld],
        },
    )


def change_records(entries: list[dict[str, Any]], since: str = "") -> list[dict[str, Any]]:
    """Every reader-facing changelog record from `since` on, newest first,
    as `{at, entry, record, change}`: the one list behind /changes/ and
    data/changes.json."""
    out = [{"at": str(r.get("at") or ""), "entry": e, "record": r, "change": reader_view.change_of(r)}
           for e in entries for r in visible_updates(e) if str(r.get("at") or "") >= (since or "0")]
    out.sort(key=lambda x: (x["at"], x["entry"]["id"]), reverse=True)
    return out


CHANGES_COMMENT = (
    "Every reader-facing changelog record of the last 35 days, newest first. "
    "returns = the record brought its finding back to the live brief, because "
    "it changes what a team does. With type correction the earlier task or "
    "priority was wrong, the threat did not move. A record with returns false "
    "added detail, or corrected or improved the entry. kind is what moved ("
    + " | ".join(content_model.CHANGE_KINDS) + "), null when the record does not say. "
    "line is the change in one sentence. derived = the pipeline did not write "
    "kind and line: the build read them from the record's fields and summary "
    "(every record from before pipeline v4.159). Schema: {at, id, permalink, "
    "markdown_url, headline, priority, entry_kind, type, returns, kind, line, "
    "derived, summary, fields[], cve_ids[], entities[]}. permalink opens the "
    "record on the finding's page. See docs/pipeline.md."
)


def build_changes(entries: list[dict[str, Any]], *, ref_ts: datetime, site_url: str) -> dict[str, Any]:
    """data/changes.json · what changed in published findings, for a poller
    that wants the change and not the whole entry again."""
    since = (ref_ts - timedelta(days=BRIEFBOOK_WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    items = []
    for x in change_records(entries, since):
        e, r, c = x["entry"], x["record"], x["change"]
        url = site_url + entry_url_path(e)
        items.append({
            "at": x["at"], "id": e["id"], "permalink": f'{url}#update-{x["at"]}', "markdown_url": url + "index.md",
            "headline": _entry_name(e), "priority": _pri_of(e), "entry_kind": e.get("kind"),
            "type": str(r.get("type") or "update"), "returns": c["returns"], "kind": c["kind"],
            "line": c["line"], "derived": c["derived"],
            "summary": " ".join(str(r.get("summary") or "").split()),
            "fields": [str(f) for f in r.get("fields") or []],
            "cve_ids": entry_cve_ids(e), "entities": list(e.get("entities") or []),
        })
    return {"_comment": CHANGES_COMMENT, "generated_at": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "window_days": BRIEFBOOK_WINDOW_DAYS, "items": items}


# === CHANGES (store-wide changelog) ====================================


# /changes/ shows this many most-recent days expanded; older days fold.
CHANGES_OPEN_DAYS = 7


def _whole_line(rec: dict[str, Any], change: dict[str, Any]) -> str:
    """The line of a change without a cut. A line that the build took from an
    older record is clipped for the live brief (`reader_view.clip`), and the
    part left out can hold what matters ("so neither is confirmed exploited").
    This gives the whole sentence of the record that it came from."""
    line = str(change.get("line") or "")
    if "\u2026" not in line or not change.get("derived"):
        return line
    sentences = reader_view.wb.split_sentences(reader_view.wb.plain_prose(str(rec.get("summary") or "")))
    start = " ".join(line.split("\u2026")[0].split()[:4]).lower()
    return (next((s for s in sentences if reader_view.first_sentence(s) == line), "")
            or next((s for s in sentences if start in s.lower()), "") or " ".join(sentences[:1]) or line)


def render_changes_page(
    entries: list[dict[str, Any]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    max_records: int = 400,
) -> str:
    """/changes/ · every reader-facing changelog record, newest day first.
    The records that returned a finding to the live brief stand open as its
    rows, the added detail, corrections and improvements of each day behind
    one line. Every row opens its record on the finding's page."""
    recs = change_records(entries)
    total, n_entries = len(recs), len({x["entry"]["id"] for x in recs})
    recs = recs[:max_records]
    by_day: dict[str, list[dict[str, Any]]] = {}
    for x in recs:
        by_day.setdefault(x["at"][:10], []).append(x)

    def row(x: dict[str, Any]) -> str:
        change = {**x["change"], "line": _whole_line(x["record"], x["change"])}
        if change["returns"]:
            return finding_row(x["entry"], prefix=prefix, rec=x["record"], change=change, filterable=True, to_update=True, show_priority=True)
        return _small_change_row(x["entry"], x["record"], change, prefix=prefix, priority=True)
    recent, older = [], []
    for i, (day, xs) in enumerate(by_day.items()):
        # The minute inside a run means nothing: priority orders the day.
        xs = sorted(xs, key=lambda x: PRIORITY_RANK.get(_pri_of(x["entry"]), 2))
        hot = [row(x) for x in xs if x["change"]["returns"]]
        rest = [row(x) for x in xs if not x["change"]["returns"]]
        inner = "".join(hot)
        if rest:
            inner += components.closed_block(_plural(len(rest), "smaller change"), f'<ul class="names">{"".join(rest)}</ul>', data={"data-rows": "count"})
        if i < CHANGES_OPEN_DAYS:
            recent.append(components.section(_day_words(day, year=False), inner, id=f"d-{day}", count=_plural(len(xs), "change"), stick=True, data={"data-rows": "count"}))
        else:
            said = f"{_day_words(day)}: {_plural(len(xs), 'change')}" + (f", {len(hot)} back in the live brief" if hot else "")
            older.append(components.closed_block(said, inner, id=f"d-{day}", data={"data-rows": True}))
    chips = components.filter_panel([components.Group("Priority", "priority", tuple((p, p.capitalize()) for p in content_model.PRIORITIES))])
    head = components.page_head("Changes", "What we updated or corrected, newest first.", body=(
        f'<p>A finding shown in full came back to the <a href="{prefix or "./"}">live brief</a>, because the change affects what you do. '
        "Everything else waits behind \u201csmaller changes\u201d.</p>" + components.controls(chips) if recs else ""))
    listing = "".join(recent) or components.section("Findings", components.empty("No finding has changed yet."))
    if older:
        listing += components.section("Earlier days", "".join(older), data={"data-rows": True})
    if recs:
        listing += components.empty("No change on this page matches the filter.", data={"data-rows-empty": True, "hidden": True},
                                    action_html=components.button("Clear filters", data={"data-filter-reset": True}, js=True))
    capped = (f" This page shows the latest {len(recs)}. Older ones stand in the history of each finding." if total > len(recs) else "")
    foot = components.section("All changes", (
        f"<p>{_plural(total, 'change')} to {_plural(n_entries, 'finding')} so far.{capped}</p>"
        f'<p>Follow them as <a href="{prefix}data/changes.json">a data file</a> or in <a href="{prefix}feeds/">a feed</a>.</p>'))
    title = f"Changes to published findings · {SITE_NAME}"
    description = components.cut_sentence(
        f"What we updated or corrected, newest first: {total} dated changes to {n_entries} findings, each linked to its record.")
    items = list({x["entry"]["id"]: (site_url + entry_url_path(x["entry"]),
                                     str(x["entry"].get("title") or x["entry"]["id"])) for x in recs}.values())
    return base_template(
        title=title,
        description=description,
        body=head + f'<div data-region="body">{listing}</div>' + foot,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        active_nav="changes",
        seo={
            "breadcrumb": [(SITE_NAME, site_url), ("Changes", canonical)],
            "json_ld": [_ld_collection(name=title, description=description, canonical=canonical, site_url=site_url, items=items)],
        },
    )


# === BRIEFBOOK + ALERTS JSON (v3) ======================================


def _change_field(rec: dict[str, Any]) -> dict[str, Any] | None:
    """`{kind|null, line, derived}` of a changelog record that returned its
    finding to the live brief, null for every other record. A correction adds
    `type`, so that a reader of this field alone sees that the earlier text
    was wrong."""
    c = reader_view.change_of(rec)
    if not c["returns"]:
        return None
    return {"kind": c["kind"], "line": c["line"], "derived": c["derived"],
            **({"type": "correction"} if content_model.returning_correction(rec) else {})}


def _latest_change_field(entry: dict[str, Any]) -> dict[str, Any] | None:
    hit = reader_view.latest_change(entry)
    return {"at": str(hit[0].get("at") or ""), **(_change_field(hit[0]) or {})} if hit else None


def briefbook_timeline(book: dict[str, Any], entries_by_id: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """data/timeline.json · briefbook.json without each entry's `html` card
    and `guidance` lines and without the runs' `html`, plus `feed` on every
    entry: its rows and tasks as HTML (`feed_payload`), which is what
    brief.js shows. The other fields stay for outside readers."""
    since = (parse_ts(book["generated_at"]) - timedelta(days=BRIEFBOOK_WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")

    def bare(rows: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
        return [{k: v for k, v in r.items() if k not in ("html", "guidance")} for r in rows or []]
    return dict(book, runs=bare(book.get("runs")), entries=[
        {**r, "feed": feed_payload(entries_by_id[r["id"]], prefix="../", since=since)}
        for r in bare(book.get("entries"))])


def build_briefbook(
    entries: list[dict[str, Any]],
    runs: list[dict[str, Any]],
    *,
    ref_ts: datetime,
    prefix: str = "../",
    site_url: str = "",
) -> dict[str, Any]:
    """data/briefbook.json · the last BRIEFBOOK_WINDOW_DAYS days of
    entries BY ACTIVITY (content_model.entry_activity_ts) and runs, each
    entry carrying its full card HTML plus its changelog (`updates` with
    the `change` that returned it to the live brief, `updated_at`,
    `activity_at`, `activity_run_id`, `activity_is_update`). `prefix` is the
    path from data/briefbook.json back to the site root ("../"), so the
    embedded URLs resolve for consumers reading the file in place. With `site_url`
    each entry also carries absolute `permalink` / `markdown_permalink`
    (for an agent that fetched the file out of context) and
    `last_changed_at` (`entry_last_changed_at`: moves on every reader-facing
    changelog record, corrections included). `runs[].url` is the run's own
    detail page."""
    since = ref_ts - timedelta(days=BRIEFBOOK_WINDOW_DAYS)
    window = content_model.entries_in_window(entries, since, None, activity=True)
    # Plus every entry whose last reader-facing change (a correction counts)
    # is in the window, so the client alarm (open criticals, keyed on
    # last_changed_at) sees the same entries as the server-rendered one.
    in_window = {e["id"] for e in window}
    since_s = since.strftime("%Y-%m-%dT%H:%M:%SZ")
    window = window + [e for e in entries if e["id"] not in in_window
                       and entry_last_changed_at(e) >= since_s]
    by_id = {e["id"]: e for e in entries}

    out_entries: list[dict[str, Any]] = []
    for e in sorted(window, key=lambda x: (content_model.entry_activity_ts(x) or "", x["id"]),
                    reverse=True):
        act = entry_activity(e)
        ia = e.get("immediate_action")
        ia_out = None
        if isinstance(ia, dict):
            ia_out = {
                "title": str(ia.get("title") or ""),
                "action": str(ia.get("action") or "").strip(),
            }
            for ev in e.get("evidence") or []:
                if isinstance(ev, dict) and ev.get("quote"):
                    ia_out["evidence_quote"] = str(ev["quote"])
                    ia_out["evidence_publisher"] = str(ev.get("publisher") or "")
                    break
        html = render_entry_card(e, prefix=prefix, entries_by_id=by_id)
        # Sources deduped by publisher (first occurrence wins), as in
        # render_source_line.
        sources_min: list[dict[str, str]] = []
        _seen_pubs: set[tuple[str, bool]] = set()
        for s in e.get("sources") or []:
            if not isinstance(s, dict):
                continue
            pub = str(s.get("publisher") or s.get("url") or "source")
            record = content_model.is_cve_record(s.get("url"))
            if (pub, record) in _seen_pubs:
                continue
            _seen_pubs.add((pub, record))
            sources_min.append({"publisher": pub, "url": _safe_url(str(s.get("url") or "")),
                                **({"note": content_model.CVE_RECORD_LABEL} if record else {})})
        out_entries.append({
            "id": e["id"],
            "url": prefix + entry_url_path(e),
            # The entry's raw Markdown source (frontmatter + body) — the
            # machine-readable twin of the HTML permalink.
            "markdown_url": prefix + entry_url_path(e) + "index.md",
            "permalink": (site_url + entry_url_path(e)) if site_url else None,
            "markdown_permalink": (site_url + entry_url_path(e) + "index.md") if site_url else None,
            "last_changed_at": entry_last_changed_at(e) or None,
            "date": e["date"],
            "discovered_at": e.get("discovered_at"),
            "kind": e.get("kind"),
            "priority": e.get("priority") or "notable",
            "headline": e.get("headline") or "",
            "summary": (e.get("summary") or "").strip(),
            "title": e.get("title") or e["id"],
            "tags": list(e.get("tags") or []),
            "regions": list(e.get("regions") or []),
            "sectors": list(e.get("sectors") or []),
            "entities": list(e.get("entities") or []),
            "product_keys": [k for k in _ENTRY_PRODUCT_KEYS.get(e["id"], [])
                             if k not in (e.get("entities") or [])],
            "cve_ids": entry_cve_ids(e),
            "cve_status": entry_cve_status_union(e),
            "cve_label": _cve_label(e),
            "techniques": content_model.entry_technique_ids(e, ATTACK_TECHNIQUES),
            "run_id": e.get("run_id"),
            "source_count": _source_count(e),
            "sources_min": sources_min,
            "exploited": _entry_exploited(e),
            "verification_label": _verif_meta(e)[1],
            "verification_class": _verif_meta(e)[0],
            "updated_at": e.get("updated_at"),
            "activity_at": act["at"],
            "activity_run_id": act["run_id"],
            "activity_is_update": act["is_update"],
            "updates": [
                {"at": str(r.get("at") or ""), "run_id": str(r.get("run_id") or ""),
                 "type": str(r.get("type") or "update"),
                 "summary": " ".join(str(r.get("summary") or "").split()),
                 "change": _change_field(r)}
                for r in visible_updates(e)
            ],
            "update_count": len(visible_updates(e)),
            "deep_dive": bool(e.get("deep_dive")),
            "actions": [a for a in (e.get("actions") or []) if isinstance(a, str)],
            # The tasks as the server renders them (inline Markdown, links
            # routed).
            "actions_html": [
                render_inline(a.strip(), repo_links=_entry_repo_links(e, prefix))
                for a in (e.get("actions") or []) if isinstance(a, str) and a.strip()
            ],
            "action_label": _short_entry_label(e),
            "surface_hit": content_model.surface_hit(e),
            "verification": e.get("verification"),
            "legacy_unverified": bool(e.get("legacy_unverified")),
            "classification": content_model.classification_code(e) or None,
            "classification_html": render_classification_badge(e.get("classification")) or None,
            "org_triage": (
                {"category": str(e["org_triage"].get("category") or ""),
                 "rationale": str(e["org_triage"].get("rationale") or "")}
                if isinstance(e.get("org_triage"), dict) and e["org_triage"].get("category")
                else None
            ),
            "org_triage_html": render_org_triage_badge(e.get("org_triage")) or None,
            "immediate_action": ia_out,
            # The labelled lines as fields, as in alerts.json, so an agent
            # never parses the card to learn who is exposed.
            "guidance": _alert_guidance(e),
            "html": html,
        })

    out_runs: list[dict[str, Any]] = []
    for r in runs_in_window(runs, since, None):
        out_runs.append({
            "run_id": r.get("run_id"),
            "url": prefix + run_url_path(r),
            "date": r.get("date"),
            "kind": r.get("kind"),
            "started": r.get("started"),
            "completed": r.get("completed"),
            "window_hours": r.get("window_hours"),
            "gap_hours": r.get("gap_hours"),
            "model": r.get("model"),
            "entries_published": r.get("entries_published"),
            "html": render_markdown(r.get("body") or "",
                                    repo_links=_run_repo_links(r, prefix)),
        })

    return {
        "generated_at": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_days": BRIEFBOOK_WINDOW_DAYS,
        "entries": out_entries,
        "runs": out_runs,
    }


ALERTS_COMMENT = (
    "Notification-hook surface: every priority critical|high entry whose "
    "last_changed_at falls in the last 7 days, most recently changed first. "
    "last_changed_at = max(discovered_at, every non-internal updates[].at): "
    "it moves on a new finding AND on every reader-facing update, correction "
    "or improvement (updated_at moves only on a type:update record). Poll "
    "this file and alert on a new `id` OR a changed `last_changed_at` for a "
    "known id. `immediate_action` is non-null exactly when priority is "
    "critical. URLs are absolute (`url` == `permalink`; `markdown_url` is the "
    "entry's raw Markdown source). Schema: {id, url, permalink, markdown_url, "
    "priority, kind, headline, summary, discovered_at, updated_at|null, "
    "last_changed_at, latest_change:{at,kind|null,line,derived}|null, "
    "updates[{at,type,summary}], "
    "immediate_action:{title,action}|null, actions[], exploited, kev, "
    "cve_ids[], cves[{id,cvss|null,cvss_note|null,cvss_version|null,status[],affected|null,"
    "fixed|null}], "
    "affected_products[], entities[], techniques[], tags[], sectors[], "
    "regions[], verification, classification|null, "
    "org_triage:{category,rationale}|null, latest_change = the newest record "
    "that changed what to do, in one line (fields as in data/changes.json, plus "
    "type:correction where the earlier task or priority was wrong), "
    "guidance:{exposure,detection,"
    "triage,takeaway,latest_update_takeaway:{at,md}|null}}. guidance holds the "
    "entry's labelled lines from its main analysis as Markdown, each null where "
    "the entry has none: exposure = who is affected and how to tell, detection "
    "= the telemetry class and the post-patch compromise check, triage = the "
    "benign-lookalike discriminator (null when the sources support none), "
    "takeaway = the decision that changes. exploited = an exploitation tag "
    "or a CVE status of exploited/cisa-kev; kev = a CVE on the CISA KEV list. "
    "techniques[] carries the entry's MITRE ATT&CK ids (frontmatter + "
    "prose-derived, revoked ids resolved forward); classification is the "
    "collapsed Admiralty code (e.g. B2). For the do-now task list of every "
    "priority, poll data/actions.json. See docs/pipeline.md."
)


def build_alerts(
    entries: list[dict[str, Any]],
    *,
    ref_ts: datetime,
    site_url: str,
) -> dict[str, Any]:
    """data/alerts.json · the critical/high entries whose last reader-facing
    change (`entry_last_changed_at`) falls in the last ALERTS_WINDOW_DAYS
    days; the notification-hook surface. Keyed on the change signal, not
    on `updated_at`: a smaller correction to a critical entry does not return
    it to the live brief, but a poller acting on the old text has to hear of
    it."""
    since = (ref_ts - timedelta(days=ALERTS_WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    stamped = [(entry_last_changed_at(e), e) for e in entries
               if e.get("priority") in ("critical", "high")]
    alerts: list[dict[str, Any]] = []
    for lc, e in sorted(stamped, key=lambda x: (x[0], x[1]["id"]), reverse=True):
        if not lc or lc < since:
            continue
        ia = e.get("immediate_action")
        permalink = site_url + entry_url_path(e)
        alerts.append({
            "id": e["id"],
            "url": permalink,
            "permalink": permalink,
            "markdown_url": permalink + "index.md",
            "priority": e.get("priority"),
            "kind": e.get("kind"),
            "headline": e.get("headline") or "",
            "summary": (e.get("summary") or "").strip(),
            "discovered_at": e.get("discovered_at"),
            "updated_at": e.get("updated_at"),
            "last_changed_at": lc,
            "latest_change": _latest_change_field(e),
            "updates": [
                {"at": str(r.get("at") or ""), "type": str(r.get("type") or "update"),
                 "summary": " ".join(str(r.get("summary") or "").split())}
                for r in visible_updates(e)
            ],
            "immediate_action": (
                {"title": str(ia.get("title") or ""), "action": str(ia.get("action") or "").strip()}
                if isinstance(ia, dict) else None
            ),
            "actions": [a.strip() for a in (e.get("actions") or []) if isinstance(a, str) and a.strip()],
            "exploited": _entry_exploited(e),
            "kev": _entry_kev(e),
            "cve_ids": entry_cve_ids(e),
            "cves": [_cve_min_record(cv) for cv in (e.get("cves") or [])
                     if isinstance(cv, dict) and cv.get("id")],
            "affected_products": [str(p) for p in (e.get("affected_products") or [])],
            "entities": list(e.get("entities") or []),
            "techniques": content_model.entry_technique_ids(e, ATTACK_TECHNIQUES),
            "tags": list(e.get("tags") or []),
            "sectors": list(e.get("sectors") or []),
            "regions": list(e.get("regions") or []),
            "verification": e.get("verification"),
            "legacy_unverified": bool(e.get("legacy_unverified")),
            "classification": content_model.classification_code(e) or None,
            "org_triage": (
                {"category": str(e["org_triage"].get("category") or ""),
                 "rationale": str(e["org_triage"].get("rationale") or "")}
                if isinstance(e.get("org_triage"), dict) and e["org_triage"].get("category")
                else None
            ),
            "guidance": _alert_guidance(e),
        })
    return {
        "_comment": ALERTS_COMMENT,
        "generated_at": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_days": ALERTS_WINDOW_DAYS,
        "alerts": alerts,
    }


def _alert_guidance(e: dict[str, Any]) -> dict[str, Any]:
    """The entry's labelled guidance lines for a triage agent, field by
    field: the same runs the entity page lifts (`entry_insights`), as
    Markdown, null where the entry has none (an absent Triage line means
    no honest discriminator, never an empty one)."""
    ins = entry_insights(e)
    out: dict[str, Any] = {k: (ins.get(k) or None)
                           for k in ("exposure", "detection", "triage", "takeaway")}
    out["latest_update_takeaway"] = ins.get("update_takeaway") or None
    return out


HUNT_WINDOW_DAYS = 30

HUNTS_COMMENT = (
    "The hunt and detection backlog: every entry with a Detection line whose "
    "last_changed_at falls in the last 30 days (left out: an outage, and an "
    "incident that maps no technique, whose sources state no behaviour), sorted by priority "
    "(critical, high, notable, routine), then most recently changed first. "
    "detection and triage are the entry's labelled lines as Markdown, from "
    "its main analysis (triage null where no honest benign-lookalike "
    "discriminator exists, never empty). Schema: {id, permalink, "
    "markdown_url, layer_url, priority, kind, headline, last_changed_at, "
    "exploited, kev, techniques[], affected_products[], product_keys[], "
    "detection, triage}. layer_url is the entry's ATT&CK Navigator layer, "
    "null when it maps no technique. A record whose Detection text is a "
    "list of items carries detection_items[] beside it, the same list as "
    "data: {telemetry, text, code}. telemetry is a value of "
    "telemetry_classes in the taxonomy, or null where the item opens with "
    "none, text the sign as Markdown. code "
    "stands only on an item with detection code: {format, origin, license, "
    "text}, origin derived (written from the cited source) or source (taken "
    "from it, then with its license). The structure of a sigma block was "
    "checked. No code was run on live data. Page: hunt/. See docs/pipeline.md."
)


def build_hunts(
    entries: list[dict[str, Any]],
    *,
    ref_ts: datetime,
    site_url: str,
) -> dict[str, Any]:
    """data/hunts.json and the /hunt/ page: the Detection and Triage lines
    of every entry changed in the last HUNT_WINDOW_DAYS days that carries a
    Detection line. A detection engineer's work queue, the way § Action
    Items is the responder's. product_keys come from the build's product
    resolution (_ENTRY_PRODUCT_KEYS)."""
    since = (ref_ts - timedelta(days=HUNT_WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    items: list[dict[str, Any]] = []
    for e in entries:
        lc = entry_last_changed_at(e)
        if not lc or lc < since:
            continue
        ins = entry_insights(e)
        if not ins["detection"]:
            continue
        tids = content_model.entry_technique_ids(e, ATTACK_TECHNIQUES)
        # An incident maps no technique only when its sources state no
        # behaviour at all (cti-run.md v4.79), so its Detection line can only
        # say there is nothing to hunt (Bedag, 2026-12-12).
        # An outage has no attacker, so there is nothing to hunt either.
        if e.get("kind") == "outage" or (e.get("kind") == "incident" and not tids):
            continue
        permalink = site_url + entry_url_path(e)
        listed = reader_view.detection_items(e)
        items.append({
            "id": e["id"],
            "permalink": permalink,
            "markdown_url": permalink + "index.md",
            "layer_url": (permalink + "attack-layer.json") if tids and ATTACK_VERSION else None,
            "priority": e.get("priority"),
            "kind": e.get("kind"),
            "headline": e.get("headline") or e.get("title") or "",
            "last_changed_at": lc,
            "exploited": _entry_exploited(e),
            "kev": _entry_kev(e),
            "techniques": tids,
            "affected_products": [str(p) for p in (e.get("affected_products") or [])],
            "product_keys": list(_ENTRY_PRODUCT_KEYS.get(str(e["id"]), [])),
            "detection": ins["detection"],
            # Only beside a Detection text in the list form (docs/adr/0083):
            # the record of an older entry keeps exactly the keys it had.
            **({"detection_items": listed} if listed else {}),
            "triage": ins["triage"] or None,
        })
    items.sort(key=lambda r: (r["last_changed_at"], r["id"]), reverse=True)
    items.sort(key=lambda r: PRIORITY_RANK.get(str(r["priority"]), 9))
    return {
        "_comment": HUNTS_COMMENT,
        "generated_at": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_days": HUNT_WINDOW_DAYS,
        "items": items,
    }


ACTIONS_WINDOW_DAYS = 14

ACTIONS_COMMENT = (
    "What to do now: one item per entry that carries a do-now task "
    "(non-empty actions[] or an immediate_action), any priority, whose "
    "last_changed_at falls in the last 14 days. Sorted by priority "
    "(critical, high, notable, routine), then most recently changed first. "
    "last_changed_at = max(discovered_at, every non-internal updates[].at); "
    "`change` names what moved it (new | update | correction | improvement). "
    "Poll and act on a new `id` or a changed `last_changed_at`. Schema: {id, "
    "permalink, markdown_url, priority, kind, headline, summary, "
    "last_changed_at, change, latest_change:{at,kind|null,line,derived}|null "
    "(the newest record that changed what to do, in one line, plus "
    "type:correction where the earlier task or priority was wrong), "
    "immediate_action:{title,action}|null, "
    "actions[], exploited, kev, cves[{id,cvss|null,cvss_note|null,cvss_version|null,status[],"
    "affected|null,fixed|null}], affected_products[], product_keys[], techniques[], "
    "classification|null, verification}. product_keys[] are the registry "
    "product entities the affected_products[] strings resolve to (page: "
    "entities/<key>/). URLs are absolute; markdown_url is the entry's raw "
    "Markdown source. See docs/pipeline.md."
)


def entry_product_links(entry: dict[str, Any], registry: dict[str, Any],
                       prod_aliases: dict[str, str] | None = None) -> list[tuple[str, str]]:
    """`[(product string, registry key | "")]` for each `affected_products[]`
    string, in order: the product entity the string folds onto (a tombstone
    resolved forward), or "" when no registry record carries it. Pass the
    `content_model.product_alias_index(registry)` built once per build;
    rebuilding it per call costs a registry walk each time."""
    if prod_aliases is None:
        prod_aliases = content_model.product_alias_index(registry)
    out: list[tuple[str, str]] = []
    for p in entry.get("affected_products") or []:
        pkey = content_model.resolve_entity_key(
            registry, content_model.product_key(str(p), prod_aliases))
        out.append((str(p), pkey if pkey and pkey in registry else ""))
    return out


def build_actions(
    entries: list[dict[str, Any]],
    *,
    ref_ts: datetime,
    site_url: str,
    registry: dict[str, Any],
    prod_aliases: dict[str, str] | None = None,
) -> dict[str, Any]:
    """data/actions.json · the file an agent polls for "what do I do now":
    every entry with a do-now task (`actions[]` or `immediate_action`) whose
    `entry_last_changed_at` falls in the last ACTIONS_WINDOW_DAYS days, any
    priority, sorted by priority rank then most recent change. Each item is
    self-contained: the tasks, the exposure facts to match them against
    (CVEs with fixed versions, affected products and their registry keys,
    exploitation flags) and the permalinks to the full analysis."""
    if prod_aliases is None:
        prod_aliases = content_model.product_alias_index(registry)
    since = (ref_ts - timedelta(days=ACTIONS_WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    items: list[dict[str, Any]] = []
    for e in entries:
        lc = entry_last_changed_at(e)
        if not lc or lc < since:
            continue
        actions = [a.strip() for a in (e.get("actions") or []) if isinstance(a, str) and a.strip()]
        ia = e.get("immediate_action")
        ia_out = None
        if isinstance(ia, dict) and (str(ia.get("title") or "").strip()
                                     or str(ia.get("action") or "").strip()):
            ia_out = {"title": str(ia.get("title") or "").strip(),
                      "action": str(ia.get("action") or "").strip()}
        if not (actions or ia_out):
            continue
        permalink = site_url + entry_url_path(e)
        prods = entry_product_links(e, registry, prod_aliases)
        items.append({
            "id": e["id"],
            "permalink": permalink,
            "markdown_url": permalink + "index.md",
            "priority": _pri_of(e),
            "kind": e.get("kind"),
            "headline": e.get("headline") or "",
            "summary": (e.get("summary") or "").strip(),
            "last_changed_at": lc,
            "change": latest_change_type(e),
            "latest_change": _latest_change_field(e),
            "immediate_action": ia_out,
            "actions": actions,
            "exploited": _entry_exploited(e),
            "kev": _entry_kev(e),
            "cves": [_cve_min_record(cv) for cv in (e.get("cves") or [])
                     if isinstance(cv, dict) and cv.get("id")],
            "affected_products": [p for p, _k in prods],
            "product_keys": sorted({k for _p, k in prods if k}),
            "techniques": content_model.entry_technique_ids(e, ATTACK_TECHNIQUES),
            "classification": content_model.classification_code(e) or None,
            "verification": e.get("verification"),
            "legacy_unverified": bool(e.get("legacy_unverified")),
        })
    # Priority first, then newest change first (stable id tiebreak).
    items.sort(key=lambda it: it["id"])
    items.sort(key=lambda it: it["last_changed_at"], reverse=True)
    items.sort(key=lambda it: PRIORITY_RANK.get(it["priority"], len(PRIORITY_RANK)))
    return {
        "_comment": ACTIONS_COMMENT,
        "generated_at": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_days": ACTIONS_WINDOW_DAYS,
        "items": items,
    }


def _products_named(entry: dict[str, Any], cv: dict[str, Any]) -> list[str]:
    """The entry's products that this CVE row is about: the only one, or
    those its Affected and Fixed text names, with or without the vendor's
    name. A vendor can have more than one word, but a single last word counts
    only when it reads as a name of its own ("PAN-OS", never "Server"). A round-up also lists products of its other CVEs, so a product
    the row does not name is left out, never guessed."""
    prods = [str(p) for p in entry.get("affected_products") or [] if p]
    if len(prods) < 2:
        return prods
    text = f'{cv.get("affected") or ""} {cv.get("fixed") or ""}'

    def named(p: str) -> bool:
        words = p.split()
        names = [" ".join(words[i:]) for i in range(min(len(words), 4))]
        return any(re.search(rf"(?<!\w){re.escape(n)}(?!\w)", text, re.I) for i, n in enumerate(names)
                   if i < 1 or " " in n or len(words) == 2 or re.search(r"[A-Z].*[A-Z]", n) and len(n) > 2)
    return [p for p in prods if named(p)]


def cve_product(cid: str, citing: list[dict[str, Any]], registry: dict[str, Any], prod_aliases: dict[str, str] | None = None) -> str:
    """The product of a CVE that has no row of its own (state/cves/), as an entry
    gives it: those of its products that the CVE's own Affected and Fixed text
    names, else its only product. The entries in the order of cve_statements,
    since a later one is often about a product that ships the flawed library.
    "" when no entry says it, never the first product of a round-up
    (2026-12-27: two plugins carried a third's name)."""
    for e in sorted(citing, key=lambda e: (PRIORITY_RANK.get(_pri_of(e), len(PRIORITY_RANK)), str(e.get("discovered_at") or ""))):
        said = {p for cv in e.get("cves") or [] if isinstance(cv, dict) and str(cv.get("id") or "") == cid for p in _products_named(e, cv)}
        links = [(p, str((registry.get(k) or {}).get("name") or p)) for p, k in entry_product_links(e, registry, prod_aliases)]
        names = list(dict.fromkeys(n for p, n in links if p in said)) or (list({n for _p, n in links}) if len({n for _p, n in links}) == 1 else [])
        if names:
            return ", ".join(names[:2]) + (f" and {len(names) - 2} more" if len(names) > 2 else "")
    return ""


def cve_statements(cid: str, citing: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """What each entry says is affected and fixed for one CVE, where they
    differ: `[{entry_id, title, priority, products, affected, fixed}]`, the
    highest priority first, then the entry published first (it is most often
    the one about the flaw itself). [] when the entries with a statement say
    the same, so the caller shows that one statement."""
    rows = []
    for e in sorted(citing, key=lambda e: (PRIORITY_RANK.get(_pri_of(e), len(PRIORITY_RANK)), str(e.get("discovered_at") or ""))):
        for cv in e.get("cves") or []:
            if not isinstance(cv, dict) or str(cv.get("id") or "") != cid or not (cv.get("affected") or cv.get("fixed")):
                continue
            rows.append({
                "entry_id": str(e.get("id") or ""),
                "title": _strip_md_emphasis(str(e.get("headline") or e.get("title") or e.get("id") or "")),
                "priority": _pri_of(e),
                "products": _products_named(e, cv),
                "affected": str(cv.get("affected") or "") or None,
                "fixed": str(cv.get("fixed") or "") or None,
            })
    return rows if len({(r["affected"], r["fixed"]) for r in rows}) > 1 else []


def _statement_label(row: dict[str, Any], limit: int) -> str:
    """Whose fix a row is: its first `limit` products, else the finding."""
    prods = row["products"]
    more = f" and {len(prods) - limit} more" if len(prods) > limit else ""
    return ", ".join(prods[:limit]) + more if prods else row["title"]


def cve_facts(cid: str, citing: list[dict[str, Any]]) -> dict[str, Any]:
    """The patch-relevant facts of one CVE across the entries citing it
    (`citing` sorted ascending by discovered_at): the score of the newest
    record that states one with its CVSS version, the status union, and the
    exploited / KEV flags.

    `affected` and `fixed` are never one entry's text when the entries
    differ: a flaw in a library has another fix in each product, and the
    newest entry once put a printer's release on the page of a PHP flaw.
    `by_entry` then holds each entry's statement, and the two fields join
    them as "<product>: <text> | <product>: <text>"."""
    recs = [cv for e in citing for cv in (e.get("cves") or [])
            if isinstance(cv, dict) and str(cv.get("id") or "") == cid]
    by_entry = cve_statements(cid, citing)

    def said(key: str) -> str | None:
        if len({r[key] for r in by_entry}) > 1:
            return " | ".join(f"{_statement_label(r, 2)}: {r[key]}" for r in by_entry if r[key])
        return next((str(cv[key]) for cv in reversed(recs) if cv.get(key)), None)

    # The score comes from the newest record that states one, so a later
    # "n/a" or vendor rating never hides an earlier base score.
    cvss, cvss_note, cvss_version = None, None, None
    for cv in reversed(recs):
        if _cvss_score(cv.get("cvss")):
            cvss, cvss_note, cvss_version = _cvss_score(cv.get("cvss")), _cvss_note(cv.get("cvss")), _cvss_version(cv)
            break
    else:
        cvss_note = next((_cvss_note(cv.get("cvss")) for cv in reversed(recs)
                          if _cvss_note(cv.get("cvss"))), None)
    statuses = sorted({str(st) for cv in recs for st in (cv.get("status") or [])})
    return {
        "cvss": cvss,
        "cvss_note": cvss_note,
        "cvss_version": cvss_version,
        "status_union": statuses,
        "exploited": any(_cve_record_exploited(cv) for cv in recs),
        "kev": "cisa-kev" in (st.lower() for st in statuses),
        "affected": said("affected"),
        "fixed": said("fixed"),
        "by_entry": by_entry,
    }


CVES_COMMENT = (
    "Every CVE the entry store analyses (an entry's cves[] record), keyed by "
    "id. cvss is the base score as a string (\"9.8\") or null, cvss_note "
    "the scorer, CVSS version or vendor rating when the record states one, "
    "cvss_version the CVSS version (\"4.0\") where the record has it as a "
    "field, else null. The score comes from the newest citing entry that "
    "states one. affected and fixed are free text. Where the citing entries "
    "differ (a library flaw is fixed in another release of each product), "
    "by_entry[] holds each statement {entry_id, title, priority, products[], "
    "affected|null, fixed|null}, highest priority first, and affected and "
    "fixed join them as \"<product>: <text> | <product>: <text>\", so read "
    "by_entry[] for a version. products[] there are the entry's products the "
    "statement names, empty when it names none. by_entry is [] when there is "
    "one statement. "
    "status_union[] is every status any citing record carries, exploited = "
    "a status of exploited or cisa-kev, kev = cisa-kev. products[] are the "
    "registry product entities the citing entries' affected_products[] "
    "resolve to (page: entities/<key>/). max_priority is the highest "
    "priority among citing entries; entry_ids[] are newest first; "
    "last_changed_at is the latest reader-facing change of any citing entry "
    "(poll and re-read a CVE when it moves). mentions maps every CVE an "
    "entry names in its text without a cves[] record (a related, earlier or "
    "sibling flaw, or one an actor used that the entry does not analyse) to "
    "those entries' ids, newest first: context, not an analysis, so look a "
    "CVE up in cves first and in mentions second. Entry permalink: "
    "<site>/entries/<entry id>/. triage says since when a published entry "
    "covers the CVE and when it came back after a drop, null when it was never "
    "dropped (data/cve-history.json has the events). kev_since is the day CISA "
    "added the CVE to its KEV catalogue, computed from the catalogue and not "
    "stated by an entry (exploited and kev are what the entries say). null: "
    "not in the catalogue at kev_catalogue.read_at, or never compared when "
    "read_at is null, and no statement that nobody exploits it. "
    "kev_catalogue.listed has the day for every CVE on file, also for those "
    "of mentions and for dropped ones. See docs/pipeline.md."
)


def build_cves_payload(
    entries: list[dict[str, Any]],
    *,
    ref_ts: datetime,
    registry: dict[str, Any],
    prod_aliases: dict[str, str] | None = None,
) -> dict[str, Any]:
    """data/cves.json (main() adds `triage` from the history, and the KEV days) · one record per CVE the store analyses: the
    patch-relevant facts (CVSS, affected and fixed versions, exploitation
    and KEV state), the products it touches and the entries that cover it.
    `cve_facts` holds the rule for a CVE that several entries analyse."""
    if prod_aliases is None:
        prod_aliases = content_model.product_alias_index(registry)
    citing: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in sorted(entries, key=lambda x: (str(x.get("discovered_at") or ""), x["id"])):
        for cid in entry_cve_ids(e):
            citing[cid].append(e)
    out: dict[str, dict[str, Any]] = {}
    for cid in sorted(citing):
        es = citing[cid]
        products = sorted({k for e in es for _p, k in entry_product_links(e, registry, prod_aliases) if k})
        out[cid] = {
            **cve_facts(cid, es),
            "products": products,
            "max_priority": min((_pri_of(e) for e in es),
                                key=lambda p: PRIORITY_RANK.get(p, len(PRIORITY_RANK))),
            "entry_ids": [e["id"] for e in reversed(es)],
            "last_changed_at": max(entry_last_changed_at(e) for e in es) or None,
        }
    # A CVE an entry only names (2026-12-13: 202 ids, among them the six
    # nginx flaws of an update section and the five CVEs a Hunt.io report
    # says the actor used) had no row at all, so a triage agent looking one
    # up found nothing although an entry discusses it.
    mentions: dict[str, list[str]] = defaultdict(list)
    for e in sorted(entries, key=lambda x: (str(x.get("discovered_at") or ""), x["id"]), reverse=True):
        prose = "\n".join(str(e.get(k) or "") for k in ("title", "headline", "body"))
        for cid in sorted(set(_CVE_IN_PROSE_RE.findall(prose)) - set(entry_cve_ids(e))):
            mentions[cid].append(e["id"])
    return {
        "_comment": CVES_COMMENT,
        "generated_at": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "cves": out,
        "mentions": dict(sorted(mentions.items())),
    }


CVES_CSV_COLUMNS = (
    "cve", "cvss", "exploited", "kev", "max_priority", "status", "products",
    "affected", "fixed", "entry_count", "last_changed_at", "latest_entry_url",
    "state", "came_back", "kev_since", "cvss_version",  # appended, so no column of an existing lookup moved
)


def cves_csv(payload: dict[str, Any], *, site_url: str) -> str:
    """data/cves.csv · the cves.json records as one CSV row per CVE, for a
    lookup table of a log platform (loaded as a file). Lists are joined
    with "|", booleans are true or false,
    free text loses its line breaks, and latest_entry_url is the permalink
    of the newest citing entry. Free text that a spreadsheet would run as a
    formula (it starts with =, +, - or @) gets an apostrophe in front."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(CVES_CSV_COLUMNS)

    def _flat(v: Any) -> str:
        text = " ".join(str(v).split()) if v not in (None, "") else ""
        return f"'{text}" if text[:1] in ("=", "+", "-", "@") else text

    for cid, rec in sorted((payload.get("cves") or {}).items()):
        ids = rec.get("entry_ids") or []
        w.writerow([
            cid,
            _flat(rec.get("cvss")),
            "true" if rec.get("exploited") else "false",
            "true" if rec.get("kev") else "false",
            _flat(rec.get("max_priority")),
            "|".join(str(s) for s in rec.get("status_union") or []),
            "|".join(str(s) for s in rec.get("products") or []),
            _flat(rec.get("affected")),
            _flat(rec.get("fixed")),
            str(len(ids)),
            _flat(rec.get("last_changed_at")),
            f"{site_url}entries/{ids[0]}/" if ids else "",
            _flat((rec.get("triage") or {}).get("state")),
            _flat((rec.get("triage") or {}).get("came_back")),
            _flat(rec.get("kev_since")),
            _flat(rec.get("cvss_version")),
        ])
    return buf.getvalue()


# === DATA FOR A MATCHER (docs/matching.md) ==============================

# Every data file with an object at the top carries it. Keys are added, and
# none is renamed or removed, while the number stays.
DATA_SCHEMA = 1


def with_schema(payload: dict[str, Any]) -> dict[str, Any]:
    """A data file as it is written: `schema` beside its own keys. A file
    that names its own number keeps it."""
    return {"schema": DATA_SCHEMA, **payload}


ENTRIES_COMMENT = (
    "Every finding of the store, for a tool that matches an inventory: one record per entry in the order of the ids, and one map of the "
    "products they name. An entry is researched by agents, and no person reviewed it. legacy_unverified says whether it was verified: "
    "false, agents verified it against its sources. true, the entry was made from an old daily brief and no audit "
    "re-verified it: report what it states as not re-verified. A record: id (permanent), headline (what the finding is, in one line), kind, priority, "
    "legacy_unverified, discovered_at, updated_at (the last update, null without one), last_changed_at (the last change of any kind: read "
    "the record again when it moves), permalink, markdown_url (the entry file as it is), affected_products[{name (as the entry writes it), product_id "
    "(product:<slug>, the key of products{}, null where the name resolves to no record), vendor_id (vendor:<slug>, null where the naming "
    "table knows none)}], cves[{id, affected and fixed (the reader's text, null where the entry has none)}]. A cves[] row of an entry "
    "first published by prompt v4.172 or later also has affected_ranges[{product, product_id, introduced, fixed | last_affected, scheme}], "
    "fixed_versions[] and ranges_complete. All three or none: a row without them says nothing about versions as data, and its text holds "
    "them. introduced \"0\" is the first version. fixed is the first version without the flaw, last_affected the last one with it, a "
    "range with neither has no end stated. ranges_complete false: the cited pages say more about affected versions than the ranges hold, "
    "or state no range with its start. An empty list never says that no version is affected. Versions are text as the cited page prints "
    "them, and nothing here orders them. products{}: name, vendor_id, and where the record has them aliases[], cpe[] and purl[] (the "
    "product's names in the CPE dictionary and as a package URL, without a version), summary (what the product is) and summary_source "
    "(the address of the page the summary rests on). A record with merged_into is a key that was folded into another one: follow it "
    "before you count the records that fit a name, so that a folded record and its target are one. "
    "How to match, and what an absent value means: docs/matching.md. The schema of this file: data/schemas/entries.schema.json."
)


def load_product_vendors(path: Path, registry: dict[str, Any]) -> dict[str, str]:
    """{product key: vendor id} for the product records of the registry, as
    `python3 tools/vuln.py name` answers (tools/vuln_names.py): the vendor of
    the product's row in config/product-names.yaml, else the vendor whose
    name the product's name starts with. A product without either has none.
    A file that does not parse is announced and gives no vendor id."""
    import vuln_names
    try:
        doc = content_model.parse_yaml_subset(path.read_text(encoding="utf-8"))
        rows = [r for r in (doc.get("products") if isinstance(doc, dict) else None) or [] if isinstance(r, dict)]
        table = {str(r.get("key") or f"row {i}"): {"aliases": [], **r, "cve": [x for x in r.get("cve") or [] if str(x).count(" | ") >= 2]} for i, r in enumerate(rows)}
        names = vuln_names.Names(table, [v for v in doc.get("vendors") or [] if isinstance(v, dict) and v.get("key") and v.get("name")], registry)
        return {k: v for k, r in registry.items() if isinstance(r, dict) and r.get("type") == "product" and not r.get("merged_into")
                and str(v := names.resolve(k)["vendor_id"] or "").startswith("vendor:")}
    except FileNotFoundError:
        return {}
    except (OSError, ValueError, IndexError, TypeError, KeyError, AttributeError) as exc:
        print(f"warning: {path.name} not loaded ({exc}); data/entries.json names no vendor id", file=sys.stderr)
        return {}


def entry_index_record(entry: dict[str, Any], *, site_url: str, registry: dict[str, Any], prod_aliases: dict[str, str],
                       vendors: dict[str, str]) -> dict[str, Any]:
    """One record of data/entries.json. The structured versions of a cves[]
    row stand only where the entry has them (content_model.has_range_keys):
    a row without them gets no key and never an empty list.
    `headline` and `legacy_unverified` are the keys of briefbook.json,
    alerts.json and actions.json, the second set by main() from
    state/legacy_review.json."""
    links = entry_product_links(entry, registry, prod_aliases)
    key_of = {name: key for name, key in links}
    rows: list[dict[str, Any]] = []
    for cv in entry.get("cves") or []:
        if not isinstance(cv, dict) or not cv.get("id"):
            continue
        row: dict[str, Any] = {"id": str(cv["id"]), "affected": str(cv.get("affected") or "") or None, "fixed": str(cv.get("fixed") or "") or None}
        if content_model.has_range_keys(cv):
            row["affected_ranges"] = [
                {"product": str(r.get("product") or ""), "product_id": key_of.get(str(r.get("product") or "")) or None,
                 **{k: str(r[k]) for k in ("scheme", "introduced", "fixed", "last_affected") if r.get(k) not in (None, "")}}
                for r in cv.get("affected_ranges") or [] if isinstance(r, dict)]
            row["fixed_versions"] = [str(v) for v in cv.get("fixed_versions") or []]
            row["ranges_complete"] = cv.get("ranges_complete") is True
        rows.append(row)
    permalink = site_url + entry_url_path(entry)
    return {
        "id": entry["id"], "headline": str(entry.get("headline") or ""), "kind": str(entry.get("kind") or ""), "priority": _pri_of(entry),
        "legacy_unverified": bool(entry.get("legacy_unverified")), "discovered_at": str(entry.get("discovered_at") or "") or None, "updated_at": str(entry.get("updated_at") or "") or None,
        "last_changed_at": entry_last_changed_at(entry) or None, "permalink": permalink, "markdown_url": permalink + "index.md",
        "affected_products": [{"name": name, "product_id": key or None, "vendor_id": vendors.get(key) if key else None} for name, key in links],
        "cves": rows,
    }


def build_entries_index(entries: list[dict[str, Any]], *, ref_ts: datetime, site_url: str, registry: dict[str, Any],
                        prod_aliases: dict[str, str] | None = None, names: dict[str, dict[str, list[str]]] | None = None,
                        vendors: dict[str, str] | None = None) -> dict[str, Any]:
    """data/entries.json: every entry with what a matcher needs of it, and
    the product records of the registry by key. `names` are the CPE and
    package names of `load_product_names`, `vendors` the vendor ids of
    `load_product_vendors`. Nothing here is computed beyond the resolution
    of a product name to its id: versions and texts are the entry's own."""
    if prod_aliases is None:
        prod_aliases = content_model.product_alias_index(registry)
    vendors, names = vendors or {}, names or {}
    products: dict[str, dict[str, Any]] = {}
    for key in sorted(k for k, r in registry.items() if isinstance(r, dict) and r.get("type") == "product"):
        r = registry[key]
        rec: dict[str, Any] = {"name": str(r.get("name") or "")}
        if r.get("merged_into"):
            rec["merged_into"] = content_model.resolve_entity_key(registry, key) or str(r["merged_into"])
        else:
            rec["vendor_id"] = vendors.get(key)
            rec.update({k: v for k, v in (
                ("aliases", [str(a) for a in r.get("aliases") or [] if isinstance(a, str) and a.strip()]),
                ("cpe", list((names.get(key) or {}).get("cpe") or [])), ("purl", list((names.get(key) or {}).get("purl") or [])),
                ("summary", " ".join(str(r.get("summary") or "").split())), ("summary_source", _http_address(r.get("summary_source")))) if v})
        products[key] = rec
    return {
        "_comment": ENTRIES_COMMENT, "schema": DATA_SCHEMA, "generated_at": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "entries": [entry_index_record(e, site_url=site_url, registry=registry, prod_aliases=prod_aliases, vendors=vendors)
                    for e in sorted(entries, key=lambda e: str(e["id"]))],
        "products": products,
    }


def _http_address(value: Any) -> str:
    """An address from the store when it is one a page may link and a file may
    carry as an address: http or https, in one piece. Anything else is "" ."""
    url = str(value or "").strip()
    return url if re.fullmatch(r"https?://[^\s<>\"'`\\]+", url) else ""


def write_schemas(out: Path, site_url: str) -> list[str]:
    """The JSON Schemas of site/schemas/ under data/schemas/, each with the
    address it is published at as its `$id`. The names written."""
    done = []
    for path in sorted((SITE / "schemas").glob("*.schema.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        atomic_write_text(out / "data" / "schemas" / path.name, json.dumps({"$id": f"{site_url}data/schemas/{path.name}", **doc}, indent=1) + "\n")
        done.append(path.name)
    return done


_FACT_LINE_ID = re.compile(r'\s*\{\s*"id"\s*:\s*"([^"]+)"')   # the id a facts line opens with


def facts_of(texts: dict[str, str], wanted: set[str]) -> dict[str, dict[str, Any]]:
    """The facts lines of the CVEs in `wanted`, read from the parts as the
    site publishes them (cve_stream.build_rows `facts`: one line per CVE,
    masked and without unseen characters). A CVE whose line is not on the
    site has no record here, and a line that does not parse is left out."""
    out: dict[str, dict[str, Any]] = {}
    if not wanted:
        return out
    decode = json.JSONDecoder().raw_decode
    for text in texts.values():
        at = text.find('"lines":[')
        for raw in text[at + 9:].split(",\n") if at >= 0 else ():
            hit = _FACT_LINE_ID.match(raw)
            if hit and hit[1] in wanted:
                try:
                    line = decode(raw.lstrip())[0]
                except ValueError:
                    continue
                if isinstance(line, dict):
                    out[hit[1]] = line
    return out


# === LIST PAGES =======================================================

# Filled by main(): the KEV listings of the CVEs on file (cve_history.kev_block),
# the row of each CVE (state/cves/), the facts lines of the CVEs that entries
# hold (data/vulns/facts/) and the list of well-known products.
_KEV: dict[str, Any] = {"read_at": None, "listed": {}}
_ROWS: dict[str, dict[str, Any]] = {}
_FACTS: dict[str, dict[str, Any]] = {}
_PRODUCTS: dict[str, Any] = {"families": [], "vendor_run": [], "problem": None}


def load_product_names(path: Path) -> dict[str, dict[str, list[str]]]:
    """CPE and package URL by registry key (cve_stream.standard_names). A file
    that does not parse is announced and leaves the product pages without them."""
    try:
        return cve_stream.standard_names(content_model.parse_yaml_subset(path.read_text(encoding="utf-8")))
    except FileNotFoundError:
        return {}
    except (OSError, ValueError, IndexError, TypeError) as exc:
        print(f"warning: {path.name} not loaded ({exc}); product pages show no CPE or package URL", file=sys.stderr)
        return {}


def render_history_page(cid: str, rec: dict[str, Any], *, lead: dict[str, Any] | None, site_url: str,
                        cachebust: str, prefix: str, canonical: str, named: list[tuple[str, str]] = ()) -> str:
    """The page of a CVE that was a lead or a drop and that no finding is about
    (cve_history.render_page_body). There are thousands, so it stays small and
    out of the search engines and the sitemap. `named` are the findings that
    name it in passing, address and title."""
    what = cve_history.name_of(rec, lead, _ROWS.get(cid))
    return base_template(
        title=_site_title(components.cut_sentence(f"{cid} {what}".strip(), 60)),
        active_page="vulnerabilities",
        description=components.cut_sentence(f"{cid} {what}".strip() + f": {cve_history.STATE_WORDS[rec['state']].lower()}, no published finding."),
        # Masked once more, like the page of the rows.
        body=mask_secrets(cve_history.render_page_body(cid, rec, prefix=prefix, site_url=site_url, run_url=_run_path, lead=lead, kev=_KEV, row=_ROWS.get(cid), named=named)),
        canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix,
        seo={"robots": "noindex, follow",
             "breadcrumb": [(SITE_NAME, site_url), ("Vulnerabilities", site_url + "vulnerabilities/"), (cid, canonical)]},
    )


# === VULNERABILITIES (/vulnerabilities/ + data/vulns/) =================

def render_vulnerabilities_page(view: dict[str, Any], stream: dict[str, Any], *, site_url: str, cachebust: str,
                                prefix: str, canonical: str) -> str:
    """/vulnerabilities/ · every CVE with its status (cve_stream.build_rows)
    and, in an instance, the computed advisories (cve_stream.build)."""
    about = "Search CVEs by product, exploitation, fix and score. Each row shows what public records say and whether it became a finding."
    return base_template(
        title=f"Vulnerabilities: every CVE and what was decided · {SITE_NAME}",
        active_page="vulnerabilities",
        description=about,
        # Masked once more: the page joins and rewrites the values the payload masked one by one.
        body=mask_secrets(cve_stream.render_body(view, stream, prefix=prefix, site_url=site_url)),
        canonical=canonical, site_url=site_url, cachebust=cachebust,
        home_relative_prefix=prefix,
        extra_head=f'<script defer src="{prefix}assets/js/vulns.js?v={cachebust}"></script>',
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Vulnerabilities", canonical)],
             "json_ld": [_ld_collection(name=f"Vulnerabilities · {SITE_NAME}", description=about, canonical=canonical, site_url=site_url)]},
    )


# === SOURCE LIST + DETAIL ==============================================

def _stale_days_for_source(s: dict[str, Any], today: date) -> int:
    """Days since `last_successful_fetch`. Returns -1 if the source
    has never been successfully fetched (or the field is malformed). Caller
    decides whether to flag negative as 'never fetched' or 'stale forever'."""
    lf = s.get("last_successful_fetch")
    if not lf or not re.match(r"^\d{4}-\d{2}-\d{2}$", str(lf)):
        return -1
    try:
        dt = datetime.strptime(lf, "%Y-%m-%d").date()
        return (today - dt).days
    except ValueError:
        return -1


def _filter_table(scope: str, portion: int, table_html: str) -> str:
    """A `components.table` whose rows app.js filters and shows in portions."""
    return table_html.replace("<table ", f'<table data-filter-table="{scope}" data-page-size="{portion}" ', 1)


def _chip_set(name: str, facet: str, options: list[tuple[str, str]], extra_html: str = "") -> str:
    """One group of chips of a list page: `(value, words)`, the first one on.
    app.js reads and writes `aria-pressed`."""
    chips = "".join(f'<button type="button" class="chip" data-filter-chip="{facet}" data-value="{_escape(v)}" '
                    f'aria-pressed="{"true" if i == 0 else "false"}">{_escape(t)}</button>' for i, (v, t) in enumerate(options))
    return f'<fieldset><legend>{_escape(name)}</legend><div class="btns">{chips}{extra_html}</div></fieldset>'


SOURCE_STATUS = {
    "active": "Read regularly.",
    "candidate": "New and read like the others. It becomes active when findings of three runs cite it.",
    "demoted": "Rated lower or paused after failed reads.",
}
_ABOUT_THE_PIPELINE = re.compile(
    r"\b(?:fetch\w*|bridge|extract|jina|webfetch|curl|HTTP|rss|csaf|recipe|probe\w*|sweep\w*|surfaced|candidate|audit|cadence|navigation|"
    r"(?:intel|this) run|deep dive|brief|in rotation)\b|tools/|https?://|§|\b\d{4}-\d\d-\d\d|\b\d{4}-W\d\d|[Aa]dded as", re.I)


def _source_about(source: dict[str, Any]) -> str:
    """What a source is, in one sentence, from the first of its notes. The notes
    are the agents' log, so a sentence about reading it is no description."""
    log = str(source.get("notes") or "").split(" | ")[0].strip()
    said = reader_view.first_sentence(re.sub(r"\s*\(added [\d-]+\)", "", log), 40).strip()
    said = re.sub(r"\s*[—–]\s*", ", ", re.sub(r"\.{2,}$", ".", said))
    return "" if not said or _ABOUT_THE_PIPELINE.search(said) or ";" in said else said[0].upper() + said[1:]


def _reliability_words(letter: str) -> str:
    """"A, completely reliable"."""
    code = str(letter or "").strip().upper()
    said = _chrome_text(_meaning_short(ADMIRALTY_RELIABILITY_MEANING.get(code, "")))
    return ", ".join(x for x in (code, said[:1].lower() + said[1:]) if x) or "Not rated yet"


def render_source_list_page(
    sources: list[dict[str, Any]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    reliability_codes: dict[str, Any] | None = None,
) -> str:
    """/sources/ · every source by name with its rating in words, its status,
    what it covers and how often findings cite it. The meaning of the letters
    and of the status, and the numbers, stand closed below."""
    rating = Counter((s.get("reliability") or "").strip().upper() for s in sources)
    status = Counter(str(s.get("status") or "") for s in sources)
    topics = Counter(str(c) for s in sources for c in s.get("category") or [])
    letters = sorted(x for x in rating if x)
    today = datetime.now(timezone.utc).date()

    rows, data = [], []
    # Alphabetical by the name the reader sees, not by the internal id.
    for s in sorted(sources, key=lambda x: str(x.get("publisher") or x.get("id") or "").casefold()):
        # "Not read lately" keeps the active sources no fetch reached for a week.
        days = _stale_days_for_source(s, today)
        cats = [str(c) for c in s.get("category") or []]
        last = (s.get("appearances") or [""])[0]
        rows.append([
            components.cell(f'<a href="{prefix}sources/{urllib.parse.quote(s["id"], safe="")}/">{_escape(s.get("publisher") or s["id"])}</a>', sub_html=_escape(", ".join(_words(c) for c in cats))),
            components.cell(_escape(_reliability_words(s.get("reliability") or "")), label="Reliability"),
            components.cell(_escape(_words(s.get("status") or "")) or NO_VALUE, cls="t", label="Status"),
            components.cell(str(len(s.get("entry_refs") or [])), cls="num", label="Findings"),
            components.cell(components.time_tag(last) if last else "Never", cls="t", label="Last cited")])
        data.append({"data-source-id": s["id"], "data-source-cats": ",".join(cats), "data-source-status": s.get("status") or "", "data-source-rel": (s.get("reliability") or "").strip().upper(),
                     "data-source-stale": "yes" if s.get("status") == "active" and (days == -1 or days > 7) else "no"})
    n_stale = sum(d["data-source-stale"] == "yes" for d in data)
    stale = ('<button type="button" class="chip" data-filter-chip="source-stale" data-value="yes" aria-pressed="false" '
             f'title="Active sources that no run read in the last 7 days">Not read lately {n_stale}</button>')
    side = components.text_field("Search", hint="Name or topic", data={"data-filter-input": "sources"}) + components.filter_box(
        _chip_set("Reliability", "source-rel", [("all", "Any")] + [(x, f"{x} {rating[x]}") for x in letters])
        + _chip_set("Status", "source-status", [("all", "Any")] + [(x, f"{_words(x)} {status[x]}") for x in sorted(status) if x], stale)
        + _chip_set("Topic", "source-cat", [("all", "Any")] + [(x, f"{_words(x)} {n}") for x, n in sorted(topics.items(), key=lambda kv: (-kv[1], kv[0]))]), open=True)
    table = _filter_table("sources", 50, components.table(["Publisher", "Reliability", "Status", "Findings", "Last cited"], rows, caption="Sources by name", row_data=data)) if rows \
        else components.empty("No source is on file yet.")

    codes = reliability_codes if isinstance(reliability_codes, dict) else {}
    scale = components.names((f"<b>{_escape(c)}</b>", _escape(re.sub(r"\s+—\s+", ". ", str(codes.get(c) or ADMIRALTY_RELIABILITY_MEANING.get(c, c)), count=1)).replace("; ", ", "),
                              _plural(rating[c], "source") if rating[c] else "no source") for c in list("ABCDEF") + sorted(set(codes) - set("ABCDEF")))
    known = {x: SOURCE_STATUS.get(x, "") for x in [*SOURCE_STATUS, *sorted(set(status) - set(SOURCE_STATUS))] if status.get(x)}
    states = components.names((f"<b>{_escape(_words(x))}</b>", _escape(said), _plural(status[x], "source")) for x, said in known.items())
    cited = sorted(((len(s.get("entry_refs") or []), s) for s in sources if s.get("entry_refs")), key=lambda x: (-x[0], str(x[1].get("publisher") or x[1]["id"]).casefold()))
    top = components.names((f'<a href="{prefix}sources/{urllib.parse.quote(s["id"], safe="")}/">{_escape(s.get("publisher") or s["id"])}</a>', "", _plural(n, "finding")) for n, s in cited[:12])
    stats = components.numbers([("Sources", len(sources)), ("Active and never cited", sum(s.get("status") == "active" and not s.get("entry_refs") for s in sources)),
                                ("Citations", sum(n for n, _s in cited))]) + (f"<h3>The {min(12, len(cited))} cited in most findings</h3>{top}" if top else "")
    about = f"{len(sources)} publications we read, each rated for reliability."
    return base_template(
        title=f"Sources and how reliable they are · {SITE_NAME}",
        active_page="sources",
        description=f"The {len(sources)} publications behind the findings: reliability rating, topics and how often each is cited.",
        body="\n".join((
            components.page_head("Sources", "Where the findings come from.", body='<p class="muted">Every source has a <a href="#ratings">rating from A to F</a> and a <a href="#status">status</a>.</p>'),
            components.section("Publishers", f'<p class="muted small" role="status" data-list-count="sources">{len(sources):,}</p>{table}', side_html=side),
            components.section("How to read it", components.closed_block(
                "What the letters mean", '<p>The letters are the NATO Admiralty scale. An original or official source rates higher than one that repeats others.</p>' + scale, id="ratings")
                + components.closed_block("What the status means", states, id="status") + components.closed_block("In numbers", stats)))),
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "breadcrumb": [(SITE_NAME, site_url), ("Sources", canonical)],
            "json_ld": [_ld_collection(name=f"Sources · {SITE_NAME}", description=about, canonical=canonical, site_url=site_url)],
        },
    )


SOURCE_ROWS_OPEN = 25


def render_source_page(
    source: dict[str, Any],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
) -> str:
    """One source: what it is, its rating and status in words, and every
    finding that cites it. Of value to a reader of a finding, not to a search
    engine, so it stays out of the index."""
    name = str(source.get("publisher") or source["id"])
    failures = next((source.get(k) for k in ("consecutive_fetch_failures", "consecutive_failures") if isinstance(source.get(k), int)), 0)
    about, refs, url = _source_about(source), source.get("entry_refs") or [], str(source.get("url") or "")
    status = str(source.get("status") or "")
    langs = [{"en": "English", "de": "German", "fr": "French", "it": "Italian", "nl": "Dutch", "es": "Spanish", "pl": "Polish"}.get(str(x), str(x)) for x in source.get("language") or []]
    facts = [
        ("Reliability", _escape(_reliability_words(source.get("reliability") or ""))),
        ("Status", _escape(". ".join(x for x in (_words(status), SOURCE_STATUS.get(status, "")) if x)) if status else ""),
        ("Covers", _escape(", ".join(_words(c) for c in source.get("category") or []))),
        ("Language", _escape(", ".join(langs))),
        ("Last read", (components.time_tag(str(source.get("last_successful_fetch"))) if source.get("last_successful_fetch") else "Never")
         + (f', then {_plural(int(failures), "failed read")}' if failures else "")),
    ]
    items = [(f'<a href="{prefix}entries/{_escape(r["id"])}/">{_escape(r["title"])}</a>', "", components.time_tag(r["date"])) for r in refs]
    cited = components.names(items[:SOURCE_ROWS_OPEN]) if items else '<p class="muted">No finding cites it yet.</p>'
    if items[SOURCE_ROWS_OPEN:]:
        cited += components.closed_block(f"{len(items) - SOURCE_ROWS_OPEN} older findings", components.names(items[SOURCE_ROWS_OPEN:]))
    per_week = Counter(filter(None, (_iso_week_of(str(r["date"])) for r in refs)))
    weeks = _full_weeks(list(per_week.items()))
    if len(weeks) > 3:
        values = [n for _w, n in weeks]
        cited += components.closed_block("Findings per week", components.bar_chart(values, first=_week_words(weeks[0][0]), last=_week_words(weeks[-1][0]), scale=max(values), what=f"Findings that cite {name}"))
    lead = (f"<p>{_escape(about)}</p>" if about else "") + (f'<p><a href="{_escape(_safe_url(url))}" target="_blank" rel="noopener noreferrer">{_escape(url)}</a></p>' if url else "")
    return base_template(
        title=_site_title(f"{name}: source"),
        active_page="sources",
        description=components.cut_sentence(f"{name}, rated {_reliability_words(source.get('reliability') or '')}. {f"Cited in {_plural(len(refs), 'finding')}." if refs else "Not cited yet."} {about}".strip()),
        body="\n".join((components.finding_head(name, margin=["Source"]),
                        components.section("Facts", f'<div class="more-text">{lead}</div>{components.facts_block(facts)}'),
                        components.section("Cited in", cited, count=_plural(len(refs), "finding") if refs else None, id="cited"))),
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "robots": "noindex, follow",
            "breadcrumb": [(SITE_NAME, site_url), ("Sources", site_url + "sources/"), (name, canonical)],
        },
    )


# === TOPICS, REGIONS, SECTORS ==========================================

TOPICS_NAME = "Topics, regions and sectors"
_FACET_WORDS = {"tags": ("Topics", "on this topic", "What a finding is about."), "regions": ("Regions", "in this region", "Where it happened, or whom it concerns."),
                "sectors": ("Sectors", "about this sector", "Whom it hit, or who should act.")}
FACET_ROWS = 30           # findings of a topic that stand open as rows, the older ones wait by month


def render_topics_page(facets: dict[str, list[tuple[str, int]]], *, site_url: str, cachebust: str, prefix: str, canonical: str) -> str:
    """/tags/ · every topic, region and sector with its number of findings,
    the most used first. /regions/ and /sectors/ lead to their part of it."""
    parts = "".join(components.section(
        _FACET_WORDS[f][0], components.name_columns((f'<a href="{prefix}{f}/{_escape(v)}/">{_escape(_facet_name(v))}</a>', str(n)) for v, n in vals)
        if vals else components.empty("No finding names one yet."),
        id="topics" if f == "tags" else f, note=_FACET_WORDS[f][2], count=len(vals)) for f, vals in facets.items())
    head = components.page_head(TOPICS_NAME, "Pick one to see every finding on it.",
                                body="<p>The number says how many findings name it. The most used stand first.</p>")
    counts = cve_stream.and_list([f"{len(v)} {_FACET_WORDS[f][0].lower()}" for f, v in facets.items()])
    description = f"Every finding by subject, place and industry: {counts}, each with its number of findings."
    return base_template(
        title=f"{TOPICS_NAME} of our findings · {SITE_NAME}", description=description, body=head + parts, canonical=canonical, site_url=site_url,
        cachebust=cachebust, home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), (TOPICS_NAME, canonical)],
             "json_ld": [_ld_collection(name=TOPICS_NAME, description=description, canonical=canonical, site_url=site_url)]})


def _older_row(entry: dict[str, Any], *, prefix: str) -> str:
    """An older finding of a topic: title, date, and in words what the facts
    line of a full row says."""
    ids, hot, fix = _lead_cve_ids(entry), exploited_words(entry), reader_view.fix_state(entry)[0]
    facts = [_pri_of(entry), ids[0] if len(ids) == 1 else f"{len(ids)} CVEs" if ids else str(entry.get("kind") or "").replace("-", " "),
             hot if isinstance(hot, str) else "exploited" if hot else "", fix]
    line = ", ".join(x for x in facts if x)
    return components.small_row(href=f"{prefix}{entry_url_path(entry)}", title=_entry_name(entry), line=line[:1].upper() + line[1:],
                                when=entry_news_at(entry)[:10])


def render_facet_page(facet: str, value: str, bucket: list[dict[str, Any]], *, site_url: str, cachebust: str, prefix: str, canonical: str) -> str:
    """/tags/<t>/, /regions/<r>/, /sectors/<s>/ · every finding on one topic,
    region or sector, ordered and dated by their last news like the page of a
    name. The newest stand as its rows, the older ones behind one line for
    each month."""
    ordered = sorted(bucket, key=lambda e: (entry_news_at(e), e["id"]), reverse=True)
    group, where, _note = _FACET_WORDS[facet]
    name = _facet_name(value)
    n_open = FACET_ROWS if len(ordered) > FACET_ROWS + 10 else len(ordered)

    def row(e: dict[str, Any]) -> str:
        hit = reader_view.latest_change(e, corrections=False)
        return finding_row(e, prefix=prefix, show_priority=True, last_change=True, **({"rec": hit[0], "change": hit[1]} if hit else {}))
    months: dict[str, list[dict[str, Any]]] = {}
    for e in ordered[n_open:]:
        months.setdefault(entry_news_at(e)[:7], []).append(e)
    body = components.page_head(name, f"{_plural(len(ordered), 'finding')} {where}, newest first.",
                                side_html=components.link_button(f"All {facet if facet != 'tags' else 'topics'}", f"{prefix}tags/{'' if facet == 'tags' else '#' + facet}"))
    body += components.section("Newest" if months else "Findings", "".join(map(row, ordered[:n_open])), count=n_open, stick=True, data=_BODY)
    if months:
        body += components.section("Earlier", "".join(components.closed_block(
            f"{components.parse_moment(m + '-01'):%B %Y}, {_plural(len(xs), 'finding')}",
            f'<ul class="names">{"".join(_older_row(e, prefix=prefix) for e in xs)}</ul>') for m, xs in months.items()),
            count=len(ordered) - n_open, data=_BODY)
    description = components.cut_sentence(
        f"{_plural(len(ordered), 'finding')} {where}, newest first." + (f" The latest: {_entry_name(ordered[0]).rstrip('.')}." if ordered else ""))
    title = f"{name}: findings {where}"
    return base_template(
        title=f"{title} · {SITE_NAME}", description=description, body=body, canonical=canonical, site_url=site_url,
        cachebust=cachebust, home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), (TOPICS_NAME, f"{site_url}tags/"), (name, canonical)], "parents": False,
             "json_ld": [_ld_collection(name=title, description=description, canonical=canonical, site_url=site_url,
                                        items=[(site_url + entry_url_path(e), _entry_name(e)) for e in ordered[:n_open]])]})


# === TRENDS DASHBOARD ====================================

# Trend "cohorts" — each tile on /trends/ aggregates by week the count of
# items whose footer carries any of the listed taxonomy values. The cohort
# set lives ONLY in config/branding.yaml `trends.cohorts` (no in-code
# default, no fallback); never silently rename a cohort key (entity URLs
# don't move, but the trend chart's labels do).
TREND_COHORTS: list[dict[str, Any]] = branding_config.trend_cohorts(BRANDING)

TRENDS_PAGE_DESCRIPTION = (
    "Findings per week by theme: "
    + ", ".join(re.sub(r"\s*(?:items\s*)?/\s*week$", "", c["title"]) for c in TREND_COHORTS)
    + ". And the names and techniques of the last 30 days."
)


def _trend_title(cohort: dict[str, Any]) -> str:
    """A cohort's name without its unit: the branding file writes
    "Ransomware items / week", the page says once that it counts findings."""
    return re.sub(r"\s*(?:items\s*)?/\s*week$", "", str(cohort["title"]))


def _item_matches_cohort(footer: dict[str, Any], cohort: dict[str, Any]) -> bool:
    """Returns True when a parsed footer dict matches the cohort spec.
    Cohort match modes: `any` · at least one of the listed tags / sectors /
    regions appears in the footer. `all` · every listed tag must be in the
    footer's tags (sectors / regions ignored)."""
    tags = set(footer.get("tags") or [])
    sectors = set(footer.get("sectors") or [])
    regions = set(footer.get("regions") or [])
    want_tags = set(cohort.get("tags") or [])
    want_sectors = set(cohort.get("sectors") or [])
    want_regions = set(cohort.get("regions") or [])
    if cohort.get("match") == "all":
        return bool(want_tags and want_tags.issubset(tags))
    # `any` (default)
    return bool(
        (want_tags and tags & want_tags)
        or (want_sectors and sectors & want_sectors)
        or (want_regions and regions & want_regions)
    )


def fetch_github_metadata(repo: str, *, timeout: float = 6.0) -> dict[str, Any]:
    """Best-effort fetch of `https://api.github.com/repos/<repo>`
    so the bar can say how many stars the repository has. Returns `{url, stars,
    full_name}` on success; empty dict on any failure (network down, rate
    limited, parse error, blocked address) and, without a call, when
    `site.github_stars` is off. The build never fails on this: without a count
    the star links the repository and says no number."""
    if not repo or "/" not in repo or BRANDING["site"]["github_stars"] == "off":
        return {}
    api = f"https://api.github.com/repos/{repo}"
    try:
        import urllib.request, urllib.error
        req = urllib.request.Request(
            api,
            headers={
                "User-Agent": f"{SITE_NAME} site build (github.com/{repo})",
                "Accept": "application/vnd.github+json",
            },
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status != 200:
                return {}
            data = json.loads(resp.read(64 * 1024).decode("utf-8", errors="replace"))
            return {
                "url": data.get("html_url") or f"https://github.com/{repo}",
                "stars": int(data.get("stargazers_count") or 0),
                "full_name": data.get("full_name") or repo,
            }
    except Exception:
        return {}


HUNT_LINE_WORDS = 45     # of a line shown before its fold
HUNT_OPEN = 5            # findings of a priority shown before the rest folds, and no fold for two more
HUNT_LIST_WORDS = 60     # a longer paragraph of three sentences or more becomes a list
_LOOSE_END_RE = re.compile(r"(?:\s+(?:\S*-|a|an|and|as|at|by|for|from|in|into|of|on|or|that|the|to|with))+$", re.IGNORECASE)


def _hunt_points(md: str) -> str:
    """A long paragraph as a list, one sentence for each point. The words do
    not change."""
    out: list[str] = []
    for block in re.split(r"\n\s*\n", md or ""):
        parts = [] if re.match(r"\s*(?:[-*]|\d+[.)])\s|\s*\|", block) else [" ".join(s.split()) for s in reader_view.md_sentences(block)]
        parts = [p for p in parts if p]
        out.append("\n".join(f"- {p}" for p in parts) if len(parts) > 2 and reader_view.words(block) > HUNT_LIST_WORDS else block)
    return "\n\n".join(out)


def _hunt_label(rest: str) -> str:
    """The line of a fold: the first words behind it, ending on a whole word
    that does not hang in the air."""
    text = reader_view.fold_label(rest, 10)
    return "More: " + (_LOOSE_END_RE.sub("", text[:-1]) + "…" if text.endswith("…") else text)


def _hunt_text(entry: dict[str, Any], md: str, *, prefix: str) -> str:
    """One line of a finding with its sources as numbers, the end of a long one folded."""
    head, rest = reader_view.cut(_hunt_points(reader_view.as_bullets(md)), HUNT_LINE_WORDS)

    def show(t: str) -> str:
        return components.prose(_cite(entry, render_markdown(
            t, base_url=prefix + entry_url_path(entry), heading_base=4, repo_links=_entry_repo_links(entry, prefix), code_lines=True)))
    return show(head) + (components.closed_block(_hunt_label(rest), show(rest)) if rest else "")


def _hunt_row(it: dict[str, Any], entry: dict[str, Any], *, prefix: str) -> str:
    url = prefix + entry_url_path(entry)
    tids = it.get("techniques") or []
    more = ""
    if tids:
        layer = f'<p><a href="{url}attack-layer.json" download>Navigator layer of these techniques</a></p>' if it.get("layer_url") else ""
        more = components.closed_block(components.plural(len(tids), "technique"), components.names(
            (f'<a href="{prefix}attack/#{_escape(t)}">{_escape(attack_technique_label(t))}</a>', "", f'<span class="id">{_escape(t)}</span>')
            for t in tids) + layer)
    return components.hunt_item(
        href=url, title=_entry_name(entry), more_html=more,
        facts=components.facts_line(
            cves=_lead_cve_ids(entry), kind=str(entry.get("kind") or ""), exploited=exploited_words(entry), fix=reader_view.fix_state(entry)[0],
            origin=_origin_word(entry), when=entry_news_at(entry), when_word="changed" if _was_changed(entry) else "", href=lambda c: f"{prefix}entities/{c}/"),
        detect_html=_detect_list(entry, HUNT_LINE_WORDS, prefix=prefix, base_url=url, line=_hunt_label)
        or _hunt_text(entry, it["detection"], prefix=prefix),
        triage_html=_hunt_text(entry, it["triage"], prefix=prefix) if it.get("triage") else "",
        data={"data-entry-id": it["id"], "data-entities": " ".join(entry_match_keys(entry))})


def render_hunt_page(hunts: dict[str, Any], entries_by_id: dict[str, dict[str, Any]], *,
                     site_url: str, cachebust: str, prefix: str, canonical: str) -> str:
    """/hunt/ · what to look for (build_hunts): per priority, each finding's
    Detection line and, where it has one, its Triage line, with the techniques
    it maps and its Navigator layer. The first findings of a priority stand
    open, the rest behind one line."""
    groups: dict[str, list[str]] = defaultdict(list)
    known = [(it, entries_by_id[it["id"]]) for it in hunts.get("items") or [] if it["id"] in entries_by_id]
    for it, entry in sorted(known, key=lambda x: (entry_news_at(x[1]), x[1]["id"]), reverse=True):
        groups[_pri_of(entry)].append(_hunt_row(it, entry, prefix=prefix))
    total = sum(map(len, groups.values()))
    sections = ""
    for pri in sorted(groups, key=lambda p: PRIORITY_RANK.get(p, 9)):
        rows = groups[pri]
        n = len(rows) if len(rows) <= HUNT_OPEN + 2 else HUNT_OPEN
        body = "".join(rows[:n])
        if rows[n:]:
            body += components.closed_block(f"{len(rows) - n} more {pri} findings", "".join(rows[n:]), data={"data-hunt-more": True})
        sections += components.section(
            "", body, id=pri, stick=True, data={"data-hunt-group": True},
            name_html=f'{components.priority_word(pri)} <span class="muted" data-hunt-n>{len(rows)}</span>')
    tools = components.text_field("Find", hint="Product, technique, CVE or word", data={"data-hunt-q": True}) if total else ""
    listing = (f'<p class="small" role="status" data-hunt-count>{_plural(total, "finding")}</p>' + components.empty(
        "Nothing to look for fits these words. That is no all-clear. Try fewer words, or search the whole site.",
        action_html=components.button("Search the whole site", data={"data-search-open": True}, js=True),
        data={"data-hunt-empty": True, "hidden": True})) if total else components.empty(
        f"No finding of the last {HUNT_WINDOW_DAYS} days says what to look for.",
        action_html=components.link_button("Open the live brief", prefix or "./"))
    how = components.closed_block("How to read this page", components.prose(
        "<p>Detect names the kind of log first and no product, so it fits what you run. "
        "Triage says how to tell the attack from normal activity. It stands only where a source gives an honest way to.</p>"
        f"<p>The list holds findings that changed in the last {HUNT_WINDOW_DAYS} days. The date is the day of the finding, or of its last update. A corrected finding stays in the list and keeps its date.</p>"))
    take = components.names([
        (f'<a href="{prefix}data/hunts.json">This list as data</a>', "", "JSON"),
        (f'<a href="{prefix}attack/layer-7d.json" download>Techniques of the last 7 days</a>', "", "Navigator layer"),
        (f'<a href="{prefix}attack/layer-30d.json" download>Techniques of the last 30 days</a>', "", "Navigator layer")])
    body = (components.page_head("Hunt", f"What to look for in your logs, from the findings of the last {HUNT_WINDOW_DAYS} days.",
                                 body=tools + listing)
            + sections + components.section("About this list", how + take))
    return base_template(
        title=f"Hunt · {SITE_NAME}",
        active_page="hunt",
        description=(f"What to look for in your logs: the detection and triage advice of every finding that changed "
                     f"in the last {HUNT_WINDOW_DAYS} days, by priority."),
        body=body,
        canonical=canonical, site_url=site_url, cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Hunt", canonical)]},
    )


# === THREAT MODEL ======================================================
# The organization's threat model: what the organization is, what it asks,
# what is coming up, how it expects to be attacked, and the landscape. The
# records live in threat-model/ (tools/threat_records.py), the ranking in
# site/threat_landscape.py. This section only presents. The page and
# data/threat-model.json render the same payload, so they cannot disagree.

THREAT_MODEL_DAYS = threat_landscape.TREND_DAYS
THREAT_MODEL_OPEN = 10     # rows shown before the fold, and no fold for two rows more

THREAT_MODEL_COMMENT = (
    "The organization's threat model in five parts. It ranks, explains and "
    "directs collection. It never filters: absence or a low rank is no reason "
    "to drop or lower anything. organization: the profile's own words, nothing "
    "is scanned. requirements[] (type pir or rfi), events[] and scenarios[] are "
    "the records an operator or an agent wrote (origin), with `state` as of "
    "as_of. `live` means that fires collect against the record today. "
    "actions[] apply while it is live, for an event from its lead_start to its "
    "ends. A request's `answer` is the one that stands, null without one. "
    "searches[] found nothing. replaced_answers[] are history: a later answer "
    "replaced or withdrew (withdrawn) each, for the `reason`. Never read one as "
    "current. requirements[].entries and "
    "evidence[] are entry ids (the page is entries/<id>/). landscape: "
    "derived from the entry store alone. landscape.rows{exposure (an access "
    "vector at a product class), sector_technique, incident (theme tags of "
    "home-region incidents), vector, product_class, technique, actor}[] each "
    "carry key, name, rank, weight (relative to the first row), confidence "
    "(high, medium, low, from the number and age of its entries), entries, "
    "here (entries of the home region), here_sector (those also in the "
    "organization's sector), first_seen, last_seen, trend (new, rising, "
    f"steady, falling: three ranks or more against {THREAT_MODEL_DAYS} days "
    "before as_of), rank_before (null when not ranked then), rank_snapshot "
    "(its rank in the last audit's snapshot, present only when `snapshot` is "
    "not null, null when not listed there), vectors[] and no_vector (access "
    "vectors its entries map, and how many entries map none), surface[] and "
    "evidence[] (entry ids, heaviest first). ranked holds the full length of "
    "each list. patterns: the home region's and sector's public incidents, "
    "no_vector of them stating no access vector. hit_rate: of the critical "
    "and high entries and home incidents of the last weeks (targets), how many "
    "the model carried on the day their week began, beside the same share of "
    "all other entries (others). off_map: per ranking, how many of the "
    "`entries` first published since `since` name something there, and how many "
    "name nothing from its top list as it stood before (`off`). pins[]: threats "
    "an audit expects, a judgment with a reason and an end, moving no rank. "
    "organization.surface: what the organization says it runs (components, "
    "suppliers, services), organization.exclusions: what it says it does not "
    "run. Everything configured is shown, so the site belongs where its readers "
    "may see it."
)

def load_threat_records(root: Path | None = None) -> list[dict[str, Any]]:
    """Every valid record. The gate fails on an invalid one, and here it costs
    the page that record, not the build."""
    recs, broken = threat_records.load(threat_records.DIR if root is None else root)
    good = threat_records.readable(recs)
    for line in broken + [f"{r['_path'].name}: not valid" for r in recs if r not in good]:
        print(f"warning: threat model record {line} (python3 tools/threat_model.py check); the page cannot show it",
              file=sys.stderr)
    return content_model.without_unseen(good)


def records_as_of(records: list[dict[str, Any]], ref: datetime) -> datetime:
    """The day the records are read on: the build's own `now`, or the newest
    record when an operator added one after the last fire. Never the clock."""
    stamps = [threat_records.moment(r["created_at"]) for r in records]
    stamps += [threat_records.moment(c.get("at")) for r in records for c in r["changes"] + (r.get("answers") or [])]
    return max([ref] + [s for s in stamps if s])


def _answers(rec: dict[str, Any]) -> dict[str, Any]:
    """A request's answers by what they are today: `answer` stands (None
    without one), `searches` found nothing, `replaced_answers` are history,
    each with the day and the reason a later one replaced or withdrew it."""
    if rec["type"] != "rfi":
        return {}
    given = sorted(rec.get("answers") or [], key=lambda a: str(a["at"]))
    stands = threat_records.current_answer(rec)
    later = {str(a["supersedes"]): a for a in given if a.get("supersedes")}
    replaced = []
    for a in given:
        if a["outcome"] == "nothing-found" or a is stands:
            continue
        by = later.get(str(a["at"])) or stands or given[-1]
        # tools/threat_model.py writes the reason into the change of the same moment.
        note = next((str(c["summary"]) for c in rec["changes"] if c.get("at") == by["at"]
                     and "replaces the one of" in str(c["summary"])), "")
        reason = re.sub(r"^.*?replaces the one of \S+?\.(?:\s+|$)", "", note, flags=re.S)
        replaced.append({**a, "replaced_at": by["at"], "withdrawn": by["outcome"] == "nothing-found",
                         "reason": reason.strip()})
    return {"answer": stands, "searches": [a for a in given if a["outcome"] == "nothing-found"],
            "replaced_answers": replaced}


def shown_threat_records(records: list[dict[str, Any]], entries: list[dict[str, Any]],
                          now: datetime) -> dict[str, list[dict[str, Any]]]:
    """{requirements, events, scenarios} as the page and the JSON show them,
    the ones that count today first."""
    known = {e["id"] for e in entries}
    changed = {e["id"]: str(e.get("updated_at") or e.get("discovered_at") or "") for e in entries}
    out: dict[str, list[dict[str, Any]]] = {"requirements": [], "events": [], "scenarios": []}
    gone = threat_records.folded(entries)
    for r in records:
        # A case or an answer that was folded away counts as its survivor.
        r = threat_records.resolved(r, gone)
        fields = (threat_records.COMMON | threat_records.FIELDS[r["type"]]) - {"status", "answers"}
        row = {k: v for k, v in r.items() if k in fields and v not in (None, "", [])}
        row.update(state=threat_records.state(r, now), live=threat_records.live(r, now), text=r["body"])
        if r["type"] in ("event", "scenario"):
            row["actions"] = list(r["actions"])
            row["evidence"] = [i for i in r["evidence"] if i in known]
        else:
            row.update(_answers(r))
            row["entries"] = sorted((i for i in threat_records.answering(r, entries) if i in known),
                                    key=lambda i: (changed[i], i), reverse=True)
        if r["type"] == "event":
            row["lead_start"] = threat_records.lead_start(r).strftime("%Y-%m-%d")
        out[threat_records.FOLDERS[r["type"]]].append(normalise_entry_text(row))
    rank = threat_records.PRIORITIES.index
    out["requirements"].sort(key=lambda r: (not r["live"], r["type"] == "pir", str(r.get("ltiov") or ""),
                                            rank(r["priority"]), r["id"]))
    out["events"].sort(key=lambda r: (str(r["starts"]), r["id"]))
    out["scenarios"].sort(key=lambda r: (not r["live"], rank(r["priority"]), r["id"]))
    return out


def load_organization(now: datetime) -> dict[str, Any]:
    """The profile's words about the organization: name, description and
    the active scope exclusions with their reasons."""
    try:
        profile = content_model.parse_yaml_subset(ORG_PROFILE_PATH.read_text(encoding="utf-8")) or {}
    except (OSError, content_model.YamlSubsetError):
        profile = {}
    org = profile.get("organization") or {}
    try:
        import scope_rules
        rules = scope_rules.load_rules(now=now.date())
    except (Exception, SystemExit) as exc:  # noqa: BLE001 (a profile error is the gate's to report)
        print(f"warning: scope exclusions not read ({type(exc).__name__}: {exc})", file=sys.stderr)
        rules = []
    return _dedash_value({
        "name": str(org.get("name") or ""), "description": " ".join(str(org.get("description") or "").split()),
        "exclusions": [{k: r[k] for k in ("id", "name", "match", "effect", "reason", "added", "review_by") if r.get(k)}
                       for r in rules]})


def build_threat_model(
    entries: list[dict[str, Any]],
    registry: dict[str, Any],
    *,
    surface: dict[str, Any],
    state: dict[str, Any],
    records: list[dict[str, Any]] | None = None,
    organization: dict[str, Any] | None = None,
    now: datetime | None = None,
    lens: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """data/threat-model.json and the /threat-model/ page. `records` come from
    load_threat_records(). `surface` is the profile's attack surface, shown
    whole and weighing the landscape. `state` is state/threat_model.json, {}
    while no audit has written one."""
    tl = threat_landscape
    records = records or []
    lens = tl.org_lens() if lens is None else lens
    classes = tl.load_classes()

    def at(as_of: datetime | None) -> dict[str, Any]:
        return tl.build(entries, registry, as_of=as_of, classes=classes, techniques=ATTACK_TECHNIQUES,
                        surface=surface, lens=lens, pins=state.get("pins") or [])

    doc = at(None)
    land = tl.export(doc)
    until = parse_ts(doc["as_of"]) or datetime(1970, 1, 1, tzinfo=timezone.utc)
    now = records_as_of(records, now or until)

    since = until - timedelta(days=THREAT_MODEL_DAYS)
    store = SimpleNamespace(entries=entries, registry=registry, classes=classes,
                            techniques=ATTACK_TECHNIQUES, lens=lens, build=at)
    off = threat_model_tool.period(store, tl.tops(at(since)), since, until)["off"]
    land["off_map"] = {"days": THREAT_MODEL_DAYS, "since": since.strftime("%Y-%m-%dT%H:%M:%SZ"),
                       **{k: {"off": n, "entries": total} for k, (n, total) in off.items()}}
    weeks = threat_model_tool.hit_rate(store, until, scenarios=records)
    by: dict[str, int] = defaultdict(int)
    for w in weeks:
        for k, n in w["by"].items():
            by[k] += n
    total = lambda key: sum(w[key] for w in weeks)  # noqa: E731
    land["hit_rate"] = {"weeks": len(weeks), "since": weeks[0]["since"] if weeks else None,
                        "targets": total("targets"), "carried": total("carried"),
                        "others": total("others"), "others_carried": total("others_carried"), "by": dict(by),
                        "silent": sum(len(w["silent"]) for w in weeks), "missed": [i for w in weeks for i in w["missed"]]}

    snaps = sorted(state.get("snapshots") or [], key=lambda s: (s["as_of"], s["run_id"]))
    last = snaps[-1] if snaps else None
    land["snapshot"] = {"run_id": last["run_id"], "as_of": last["as_of"]} if last else None
    if last:
        for kind, rows in land["rows"].items():
            ranks = {k: i for i, k in enumerate((last.get("top") or {}).get(kind) or [], 1)}
            for r in rows:
                r["rank_snapshot"] = ranks.get(r["key"])
    items = tl.surface_index(surface)["count"]
    about = _dedash_value({"configured": bool(items), "items": items, "reviewed": surface.get("reviewed") or "",
                           **{k: [{f: v for f, v in row.items() if v not in (None, "", [])} for row in surface.get(k) or []]
                              for k in ("components", "suppliers", "services")}})
    organization = {**(organization or {}), "home_region": land.pop("home_region"), "sectors": land.pop("sectors"),
                    "surface": about}
    land.pop("surface")
    land.pop("schema")
    if not land["entries"]:
        # An empty store has no date of its own, only placeholders.
        land["as_of"] = land["hit_rate"]["since"] = land["off_map"]["since"] = None
    return {"_comment": THREAT_MODEL_COMMENT, "schema": tl.SCHEMA,
            "as_of": now.strftime("%Y-%m-%dT%H:%M:%SZ") if land["entries"] or records else None,
            "organization": organization, **shown_threat_records(records, entries, now), "landscape": land}


_LANDSCAPE_TABLES: list[tuple[str, str, str]] = [
    ("exposure", "Exposures", "Where to look first, whoever comes: a way in at a kind of technology."),
    ("sector_technique", "Techniques in our sector",
     "From the findings that touch the organization's sector. The exploit of a public-facing application is left out, "
     "because nearly every finding has it."),
    ("incident", "Incidents here", "What public incidents in the home region had in common."),
    ("vector", "Access vectors", "How attackers got in, as the sources of the findings state it."),
    ("product_class", "Product classes", "The kind of technology the affected products belong to."),
    ("technique", "Techniques", "Every ATT&CK technique of the findings, the ways in included."),
    ("actor", "Actors and tools",
     "Actors, campaigns, malware and tools with two findings or more. Names are weak evidence: most that appear next "
     "were not on this list."),
]
_LANDSCAPE_GLANCE = ("exposure", "sector_technique", "incident", "actor")
THREAT_MODEL_EVIDENCE = 2     # findings named under a row, the data file holds five


def _plural(n: int, one: str, many: str = "") -> str:
    return f"{n:,} {one if n == 1 else many or one + 's'}"


def _pct(n: int, total: int) -> str:
    return f"{n} of {total}" + (f" ({100 * n / total:.0f} %)" if total else "")


def render_threat_model_page(payload: dict[str, Any], entries_by_id: dict[str, dict[str, Any]], *,
                             site_url: str, cachebust: str, prefix: str, canonical: str,
                             registry: dict[str, Any] | None = None) -> str:
    """/threat-model/ · what is coming up, the landscape, how the organization
    expects to be attacked, what it asks and what it is (build_threat_model).
    A part without a record says so in one line, under "Not filled in yet"."""
    registry = registry or {}
    c = components
    org, land = payload["organization"], payload["landscape"]
    rows_by_kind = land["rows"]
    home = str(org.get("home_region") or "the home region").replace("-", " ")
    home = home.title() if org.get("home_region") else home
    sector = " and ".join(str(s).replace("-", " ") for s in org.get("sectors") or [])
    snap, surface = land.get("snapshot"), org["surface"]
    classes = threat_landscape.load_classes()
    readme = _remap_repo_link("threat-model/README.md", prefix) if github_repo() else ""

    # --- small parts --------------------------------------------------------
    def out_link(url: Any, text: Any) -> str:
        return f'<a href="{_escape(_safe_url(str(url)))}" target="_blank" rel="noopener noreferrer">{_escape(str(text))}</a>'

    def entry_link(eid: str) -> str:
        e = entries_by_id.get(eid)
        return f'<a href="{prefix}{_escape(entry_url_path(e))}">{c.keep_whole(_inline_text(_entry_name(e)))}</a>' if e else _escape(eid)

    def entry_list(ids: list[str]) -> str:
        """Findings by title, newest first, the sixth on folded."""
        rows = [(f'<a href="{prefix}{_escape(entry_url_path(e))}">{c.keep_whole(_inline_text(_entry_name(e)))}</a>', "", c.time_tag(i[:10]))
                for i, e in ((i, entries_by_id.get(i)) for i in ids) if e]
        n = 5 if len(rows) > 7 else len(rows)
        return c.names(rows[:n]) + (c.closed_block(f"{len(rows) - n} more findings", c.names(rows[n:])) if rows[n:] else "")

    def technique_link(tid: str) -> str:
        return f'<a href="{prefix}attack/#{_escape(tid)}">{_escape(attack_technique_label(tid))}</a>'

    def class_name(cid: Any) -> str:
        return str((classes.get(cid) or {}).get("name") or cid or "")

    def name_link(kind: str, r: dict[str, Any]) -> str:
        key = str(r["key"])
        if kind == "actor":
            return f'<a href="{_entity_url(key, prefix=prefix)}">{_escape(r["name"])}</a>'
        if kind == "incident":
            return f'<a href="{prefix}tags/{_escape(key)}/">{_escape(r["name"])}</a>'
        if kind in ("product_class", "exposure"):
            return _escape(r["name"])     # a kind of technology has no page
        return technique_link(key.split("@")[0])

    def prose(text: Any) -> str:
        return _inline_text(" ".join(str(text or "").split()))

    def sentence(text: Any) -> str:
        out = prose(text).rstrip()
        return out + ("" if not out or out[-1] in ".!?" else ".")

    def body_text(r: dict[str, Any]) -> str:
        folder = threat_records.FOLDERS[r["type"]]
        return c.prose(_cite({}, render_markdown(r["text"], heading_base=4, repo_links=(f"threat-model/{folder}", prefix)))) if r.get("text") else ""

    # --- records ------------------------------------------------------------
    empties: list[tuple[str, str, str]] = []

    def part(anchor: str, label: str, purpose: str, how: str, noun: str, n: int, inner: str) -> str:
        if n:
            return c.section(label, inner, id=anchor, count=n, note=purpose)
        empties.append((anchor, f"No {noun} yet.", how))
        return ""

    def provenance(r: dict[str, Any]) -> str:
        by = str(r.get("created_by") or "")
        who = "Set by the organization" if r["origin"] != "agent" else "Added by an agent"
        if r["origin"] == "agent" and _has_run_page(by):
            who = f'<a href="{prefix}runs/{_escape(by)}/">{who}</a>'
        said = f"{who} on {c.time_tag(r['created_at'])}."
        if r.get("review_by") and r["live"]:
            said += f" To be checked by {c.time_tag(r['review_by'])}."
        pages = ", ".join(out_link(s["url"], s.get("publisher") or s["url"])
                          for s in r.get("sources") or [] if isinstance(s, dict) and s.get("url"))
        if pages:
            said += f" Source: {pages}."
        terms = r.get("search_terms") or r.get("watch_terms") or []
        # The line of the replaced answer gives the reason, so the change need not repeat it.
        log = [(str(x["at"]), sentence(re.sub(r", replaces the one of .*", ".", str(x["summary"]), flags=re.S))) for x in r.get("changes") or []]
        log += [(str(a["at"]),
                 f'<b>{"Withdrawn" if a["withdrawn"] else "Replaced"} on {c.time_tag(a["replaced_at"], clock=True)}</b>'
                 + (f', because: {sentence(a["reason"])}' if a["reason"] else ".") + f' The answer then was: <s>{prose(a["summary"])}</s>')
                for a in r.get("replaced_answers") or []]
        return ((f'<p class="small">Searched for: {_escape(", ".join(map(str, terms)))}.</p>' if terms else "")
                + f'<p class="small">{said}</p>'
                + (c.closed_block(f"History, {_plural(len(log), 'record')}", c.lines(
                    f"{c.time_tag(at, clock=True)}: {text}" for at, text in sorted(log, key=lambda x: x[0]))) if log else ""))

    def record(r: dict[str, Any], inner: str, facts: list[str], *, show_id: bool = False) -> str:
        state = "standing" if r["type"] == "pir" and r["live"] else r["state"]
        line = [state.capitalize(), f'{r["priority"]} priority', *facts, *([f'<span class="id">{_escape(r["id"])}</span>'] if show_id else [])]
        return c.dossier(prose(r["title"]), inner + provenance(r), id=r["id"], facts_html=", ".join(line))

    def answers(r: dict[str, Any]) -> str:
        """What holds today: the standing answer, and the newest search that
        found nothing when it is newer. The rest is history."""
        words = {"answered": "Answered", "partial": "Partly answered", "nothing-found": "Nothing found"}
        stands, last = r.get("answer"), (r.get("searches") or [None])[-1]
        if last and stands and str(last["at"]) < str(stands["at"]):
            last = None
        out = ""
        for a in filter(None, (stands, last)):
            leads = c.lines(out_link(x["url"], x["title"]) for x in a.get("leads") or [])
            out += (f'<p><b>{words[a["outcome"]]}</b> on {c.time_tag(a["at"])}.'
                    + (f' {sentence(a["summary"])}' if a.get("summary") else "")
                    + (f' Searched: {sentence(a["searched"])}' if a.get("searched") else "") + "</p>"
                    + (f'<p class="small">Pages to follow up, not checked here:</p>{leads}' if leads else ""))
        return out

    def requirement(r: dict[str, Any]) -> str:
        inner = (f'<p>{prose(r["question"])}</p>' + c.lines(prose(e["question"]) for e in r.get("elements") or [] if isinstance(e, dict))
                 + body_text(r) + answers(r))
        if r["entries"]:
            inner += f'<p class="small">Findings that answer it:</p>{entry_list(r["entries"])}'
        elif r["live"] and not r.get("answer") and not r.get("searches"):
            inner += "<p>No finding answers it yet.</p>"
        facts = []
        if r["type"] == "rfi":
            facts = [f'needed by {c.time_tag(r["ltiov"])}'] + ([f'asked by {_escape(str(r["requester"]))}'] if r.get("requester") else [])
        return record(r, inner, facts, show_id=True)

    def event(r: dict[str, Any]) -> str:
        one_day = str(r["ends"])[:10] == str(r["starts"])[:10]
        todo = c.lines(map(prose, r["actions"]))
        if todo and not r["live"] and r["state"] == "upcoming":
            todo = f'<p>From {c.time_tag(r["lead_start"])}:</p>{todo}'
        inner = f'<p>{prose(r["why"])}</p>{body_text(r)}' + c.pairs([
            ("Expected", c.lines(map(prose, r.get("hypotheses") or []))),
            ({"upcoming": "Before it", "running": "To do now"}.get(r["state"], "Was to do"), todo),
            ("Regions", _escape(", ".join(_facet_name(x) for x in r.get("regions") or []))),
            ("Findings", entry_list(r["evidence"]))])
        facts = [c.time_tag(r["starts"]) + ("" if one_day else f' to {c.time_tag(r["ends"])}')]
        if r["state"] == "upcoming":
            facts.append(f'searched for from {c.time_tag(r["lead_start"])}')
        return record(r, inner, facts)

    used_tags = {t for e in entries_by_id.values() for t in e.get("tags") or []}

    def scenario(r: dict[str, Any]) -> str:
        who = [prose(r["actor_class"])] if r.get("actor_class") else []
        who += [f'<a href="{_entity_url(k, prefix=prefix)}">{_escape(str((registry.get(k) or {}).get("name") or k))}</a>'
                for k in r.get("actors") or []]
        against = [*map(class_name, r.get("product_classes") or []), *(r.get("services") or []), *(r.get("suppliers") or [])]
        themes = ", ".join(f'<a href="{prefix}tags/{_escape(t)}/">{_escape(_facet_name(t))}</a>' if t in used_tags
                           else _escape(_facet_name(t)) for t in r.get("tags") or [])
        inner = body_text(r) + c.pairs([
            ("Who", ", ".join(who)), ("Why", prose(r.get("motive"))),
            ("How", ", ".join(map(technique_link, [*(r.get("vectors") or []), *(r.get("techniques") or [])]))),
            ("Against", _escape(", ".join(map(str, against)))), ("Theme", themes), ("Impact", prose(r["impact"])),
            ("Do now" if r["live"] else "Was to do", c.lines(map(prose, r["actions"]))),
            ("Cases", entry_list(sorted(r["evidence"], reverse=True)) or ("No published finding shows it yet." if r["live"] else ""))])
        return record(r, inner, [])

    def split(rows: list[dict[str, Any]], render: Any, noun: str) -> str:
        """The records that count today, the ended ones behind one line."""
        ended = ("past", "cancelled", "retired", "closed", "expired", "answered")
        now, old = [r for r in rows if r["state"] not in ended], [r for r in rows if r["state"] in ended]
        return (("".join(map(render, now)) or f"<p>No {noun} is open today.</p>")
                + (c.closed_block(f"{len(old)} ended", "".join(map(render, reversed(old)))) if old else ""))

    reqs, events, scenarios = payload["requirements"], payload["events"], payload["scenarios"]
    events_html = part(
        "events", "Coming up", "Dates that change the threat: a vote, a summit, a migration, a legal deadline.",
        "An event is a date that changes the threat, such as a vote or a migration. The organization adds one, or an agent "
        "does when a page it cites gives the date.", "event", len(events), split(events, event, "event"))
    scenarios_html = part(
        "scenarios", "Scenarios", "The ways the organization expects to be attacked. A finding that shows one is its case.",
        "A scenario says who attacks, how, and against what. The organization adds one, or an agent does when a finding "
        "shows a way of attack that is missing here.", "scenario", len(scenarios), split(scenarios, scenario, "scenario"))
    reqs_html = part(
        "requirements", "Requirements", "What the organization wants to know. A standing question is asked again and again, "
        "a request needs an answer by a day.",
        "A requirement is a question the organization wants answered. Only the organization sets one, never an agent.",
        "requirement", len(reqs), split(reqs, requirement, "requirement"))

    # --- the organization ---------------------------------------------------
    def own_table(title: str, rows: list[dict[str, Any]], detail: Any) -> str:
        """What the organization runs, the internet-facing and critical first."""
        levels = ("high", "medium", "low")
        rows = sorted(rows, key=lambda r: (r.get("exposure") != "internet-facing",
                                           levels.index(r["criticality"]) if r.get("criticality") in levels else 3, str(r.get("name") or "")))
        return (f"<h3>{title}</h3>" + c.table(["Name", "Exposure", "Criticality"], [[
            c.cell(prose(r["name"]) if r.get("name") else "Product not named", sub_html=[detail(r), prose(r.get("notes"))]),
            c.cell(_escape(str(r.get("exposure") or "not stated")), label="Exposure"),
            c.cell(_escape(str(r.get("criticality") or "not stated")), label="Criticality")] for r in rows], caption=title)) if rows else ""

    own = ""
    if surface["configured"]:
        facing = sum(x.get("exposure") == "internet-facing" for x in surface["components"])
        n_comp, n_sup, n_serv = (len(surface[k]) for k in ("components", "suppliers", "services"))
        own = (f'<h2 id="attack-surface">Attack surface</h2><p>What the organization says it runs: {_plural(n_comp, "component")}'
               + (f" ({facing} internet-facing)" if facing else "") + f', {_plural(n_serv, "service")} and {_plural(n_sup, "supplier")}. '
               + (f'Last reviewed {c.time_tag(surface["reviewed"])}. ' if surface["reviewed"] else "No review date is set. ")
               + "A technology that is missing here is unknown, not excluded.</p>"
               + own_table("Components", surface["components"], lambda r: _escape(", ".join(
                   x for x in (str(r.get("vendor") or ""), class_name(r.get("class")) or "Other product") if x)))
               + own_table("Services", surface["services"], lambda r: "Depends on " + _escape(", ".join(map(class_name, r["depends_on"])))
                           if r.get("depends_on") else "")
               + own_table("Suppliers", surface["suppliers"], lambda r: prose(r.get("relationship"))))
        rank = (f"What the organization runs ({_plural(surface['items'], 'item')}"
                + (f", reviewed {c.time_tag(surface['reviewed'])}" if surface["reviewed"] else "") + ") raises the rows that touch it.")
    else:
        empties.append(("attack-surface", "No attack surface is configured.",
                        "It names the products, services and suppliers the organization runs. The findings about them are then "
                        "searched for first, and the rows that touch them rise."))
        rank = "The ranks rest on the home region and the sector alone, because no attack surface is configured."
    effects = {"drop": "no finding", "brief": "a short finding"}
    excluded = org.get("exclusions") or []
    not_used = ('<h2 id="not-in-use">Not in use</h2><p>A finding that affects only these is left out or kept short. A critical one, or a '
                "high one that is exploited, is always reported.</p>" + c.lines(
                    f'<b>{prose(x["name"])}</b>: {effects.get(x["effect"], _escape(x["effect"]))}'
                    + (f', until {c.time_tag(x["review_by"])}' if x.get("review_by") else "") + "."
                    + (f' {sentence(x["reason"])}' if x.get("reason") else "")
                    + (f' Covers {_escape(", ".join(map(str, x["match"])))}.' if x.get("match") else "") for x in excluded)) if excluded else ""
    if not excluded:
        empties.append(("not-in-use", "No technology is excluded.",
                        "An exclusion says what the organization does not run, so that a finding about it alone takes no reading "
                        "time. It has a reason and a review date."))
    organization = c.section("Organization", c.pairs([
        ("Name", _escape(str(org.get("name") or ""))), ("Constituency", sentence(org.get("description"))),
        ("Home region", _escape(home) if org.get("home_region") else ""), ("Sector", _escape(sector.capitalize()))]) + own + not_used,
        id="organization", note="In the words of its own configuration")
    not_set = c.section("Not filled in yet", "".join(f'<p id="{a}"><b>{what}</b> {how}</p>' for a, what, how in empties)
                        + (f"<p>{out_link(readme, 'How to add a record, with examples')}</p>" if readme else ""), id="not-set") if empties else ""

    # --- landscape: what moves ----------------------------------------------
    labels = {kind: label for kind, label, _ in _LANDSCAPE_TABLES}

    def movers(direction: str) -> list[tuple[str, str, str]]:
        def link(kind: str, r: dict[str, Any]) -> str:
            if kind != "exposure":
                return name_link(kind, r)
            tid, _, cid = str(r["key"]).partition("@")   # the common way in stands once, above the list of exposures
            return f'<a href="#exposure">{_escape(class_name(cid) if tid == threat_landscape.COMMON_VECTOR else r["name"])}</a>'
        return [(link(kind, r), "", f'{labels[kind]}, rank {r["rank_before"]} to {r["rank"]}')
                for kind in _LANDSCAPE_GLANCE for r in [x for x in rows_by_kind[kind] if x["trend"] == direction][:3]]

    def reason_html(pin: dict[str, Any]) -> str:
        out: list[str] = []
        for bit in re.split(r"(https?://[^\s,)]+|\b\d{4}-\d{2}-\d{2}/[a-z0-9][a-z0-9-]+)", str(pin.get("reason") or "")):
            if bit.startswith("http") and _safe_url(bit):
                out.append(out_link(bit, urllib.parse.urlsplit(bit).netloc))
            else:
                out.append(entry_link(bit) if bit in entries_by_id else _escape(bit))
        return "".join(out)

    up, down, fresh = movers("rising"), movers("falling"), land.get("new_names") or []
    moving = (f'<h3 id="moving">Rising against {THREAT_MODEL_DAYS} days ago</h3>' + (c.names(up) or "<p>Nothing rose by three ranks or more.</p>")
              + (c.closed_block(f"Falling, {_plural(len(down), 'row')}", c.names(down)) if down else "")
              + (c.closed_block(f"{_plural(len(fresh), 'new name')} with one finding so far, not ranked yet", c.names(
                  (name_link("actor", n), entry_link(n["evidence"][0]), c.time_tag(n["first_seen"])) for n in fresh)) if fresh else ""))
    pins = land.get("pins") or []
    if pins:
        moving += ('<h3 id="pins">Expected by the weekly audit</h3><p>A judgment with a cited reason and an end date. It moves no rank.</p>'
                   + c.lines(f'<b>{name_link(p["kind"], p)}</b>, until {c.time_tag(p["until"])}: {reason_html(p)}' for p in pins))

    # --- how well it does, and what it does not know ------------------------
    pat, off, hits = land["patterns"], land["off_map"], land["hit_rate"]
    actor_off, facts = off["actor"], []
    if hits["targets"]:
        by = _escape(", ".join(f'{(labels.get(k) or k).lower()} {n}' for k, n in sorted(hits["by"].items(), key=lambda kv: (-kv[1], kv[0]))))
        left = hits["targets"] - hits["carried"]
        gap = [f'{len(hits["missed"])} fitted no row'] if hits["missed"] else []
        gap += [f'{hits["silent"]} name no way in, product or actor, so no row could fit'] if hits["silent"] else []
        facts += [
            f'Since {c.time_tag(hits["since"])} the lists already held {_pct(hits["carried"], hits["targets"])} of the findings that count most: '
            f"the critical and high ones and the incidents in {_escape(home)}. Each was compared with the lists as they stood before its week.",
            f'Of all other findings they held {_pct(hits["others_carried"], hits["others"])}. That share shows how much fits by chance, '
            "because longer lists raise both."]
        if left and gap:
            facts.append(f'Of the {left} that were not held, {" and ".join(gap)}.')
        if by:
            facts.append(f"Which list held them: {by}. One finding can count several times. The list of incidents here is made of "
                         "such incidents, so it fits most of them by itself.")
    if actor_off["entries"]:
        facts.append(f'{_pct(actor_off["off"], actor_off["entries"])} new findings of the last {off["days"]} days that name an actor or tool '
                     f"name none of the first {threat_landscape.TOP['actor']} on the list before.")
    if pat["incidents"]:
        facts.append(f'{pat["no_vector"]} of {_plural(pat["incidents"], "public incident")} in {_escape(home)}'
                     + (f" ({_escape(sector)}, last {pat['window_days']} days)" if sector else f" (last {pat['window_days']} days)")
                     + f' {"does" if pat["incidents"] == 1 else "do"} not say how the attackers got in. At least {pat["supplier"]} came through a '
                     f'supplier and {pat["extortion"]} involved extortion.')
    facts.append("The lists show what this site covered and what victims publish, not the world. A missing name or a low rank means nothing.")
    flags = (("supplier", "through a supplier"), ("extortion", "extortion"), ("no_vector", "way in not stated"))
    incidents = [(entry_link(i), "", _escape(", ".join(w for k, w in flags if i in pat["evidence"][k])))
                 for i in sorted(pat["evidence"]["incidents"], reverse=True)]
    unknown = c.section("How well it does", c.lines(map(c.keep_whole, facts))
                        + (c.closed_block(f'{_plural(len(incidents), "incident")} in our sector', c.names(incidents)) if incidents else "")
                        + (c.closed_block(f'{_plural(len(hits["missed"]), "finding")} that fitted no row',
                                          c.names((entry_link(i), "", c.time_tag(i[:10])) for i in hits["missed"])) if hits["missed"] else ""),
                        id="unknown", note="And what it does not know")

    # --- the rankings -------------------------------------------------------
    def row(kind: str, r: dict[str, Any]) -> list[str]:
        name, subs = name_link(kind, r), []
        if kind == "exposure":
            tid, _, cid = str(r["key"]).partition("@")
            name = _escape(class_name(cid))
            if tid != threat_landscape.COMMON_VECTOR:
                subs.append(f"Way in: {technique_link(tid)}")
        if kind in ("actor", "product_class"):
            named = ", ".join(_escape(attack_technique_label(t)) for t in r["vectors"])
            subs.append((f"Ways in: {named}." if named else "")
                        + (f' {r["no_vector"]} of {_plural(r["entries"], "finding")} state{"s" if r["no_vector"] == 1 else ""} no way in.' if r["no_vector"] else ""))
        if r["surface"]:
            subs.append(f'Our own: {_escape(", ".join(r["surface"]))}')
        found = [entry_link(i).replace("<a ", '<a class="ev" ', 1) for i in r["evidence"]]
        subs += found[:THREAT_MODEL_EVIDENCE]
        if found[THREAT_MODEL_EVIDENCE:]:
            more = found[THREAT_MODEL_EVIDENCE:]
            subs.append(c.closed_block(f'{len(more)} more of the {_plural(r["entries"], "finding")}', "".join(more)))
        move = [f'rank {r["rank_before"]} to {r["rank"]}'] if r["trend"] in ("rising", "falling") else []
        if snap:
            was = r.get("rank_snapshot")
            d = (was or 0) - r["rank"]
            move.append("since the audit: " + ("new" if was is None else "same" if not d else f'{"up" if d > 0 else "down"} {abs(d)}'))
        weight = f'{r["weight"]:.2f}' if r["weight"] >= 0.005 else "under 0.01"
        return [c.cell(f'{r["rank"]}. {name}', sub_html=subs), c.cell(r["entries"], cls="num", label="Findings"),
                c.cell(r["here"], cls="num", label="Here", sub_html=f'{r["here_sector"]} in sector' if r["here_sector"] else ""),
                c.cell(_escape(r["trend"]), label="Trend", sub_html=move),
                c.cell(_escape(r["confidence"]), label="Confidence", sub_html=f"weight {weight}"),
                c.cell(c.time_tag(r["last_seen"], year=False), label="Last fact")]

    def ranked_table(kind: str, rows: list[dict[str, Any]]) -> str:
        return c.ranking(c.table(["Name and strongest findings", "Findings", "Here", "Trend", "Confidence", "Last fact"],
                                 [row(kind, r) for r in rows], caption=f'{labels[kind]}, ranks {rows[0]["rank"]} to {rows[-1]["rank"]}'))

    tables, listed = "", []
    for kind, label, note in _LANDSCAPE_TABLES:
        rows, ranked = rows_by_kind[kind], land["ranked"][kind]
        cut = THREAT_MODEL_OPEN if len(rows) > THREAT_MODEL_OPEN + 2 else len(rows)
        body = ""
        if kind == "exposure" and rows:
            body = (f"<p>The way in is {technique_link(threat_landscape.COMMON_VECTOR)}, unless a row names another one.</p>")
        body += ranked_table(kind, rows[:cut]) if rows else "<p>Nothing is ranked yet.</p>"
        if rows[cut:]:
            body += c.closed_block(f"Ranks {cut + 1} to {len(rows)}", ranked_table(kind, rows[cut:]))
        if ranked > len(rows):
            body += f'<p class="small">The first {len(rows)} of {ranked} are listed.</p>'
        anchor = kind.replace("_", "-")
        listed.append((anchor, label))
        tables += c.section(label, body, id=anchor, count=ranked, note=note)
    as_of = f', as of {c.time_tag(land["as_of"][:10])}' if land["as_of"] else ""
    has_rows = any(rows_by_kind.values())
    landscape = c.section("Landscape", (
        f'<p>Ranked from the {_plural(land["entries"], "finding")} of the last year{as_of}. Every row names its strongest findings. '
        f'"Here" counts the findings that touch {_escape(home)}.</p>{moving}' if has_rows else c.empty(
            "Nothing is ranked yet. The lists fill as findings are published.")), id="landscape", note="What is moving")
    if not has_rows:
        tables, listed, unknown = "", [], ""

    half, factor = threat_landscape.HALF_LIFE_DAYS.values(), threat_landscape
    conf = " ".join(f"{name.capitalize()} confidence needs {least} findings, {recent} of them with a new fact in the last {days} days."
                    for name, least, recent, days in factor.CONFIDENCE)
    method = c.section("How it is made", c.lines([
        "The model says what to search for first. It ranks and never filters: nothing is dropped or lowered because it is missing here.",
        "What the organization wrote stays as it is. Agents only add findings, answers and change records to it.",
        "An event is over after its last day. A request expires after the day it is needed by.",
        f"Each finding votes once in each list, with its priority. The home region multiplies a vote by {factor.HOME_FACTOR:g}, the "
        f"organization's sector by {factor.SECTOR_FACTOR:g}. The vote halves every {min(half)} to {max(half)} days, and only a new fact renews it. "
        "The weight is relative to the first row.",
        f"{conf} Every other row is low.",
        f'Rising and falling mean three ranks or more against {THREAT_MODEL_DAYS} days ago. "New" means not ranked then.'
        + (f' "Since the audit" compares with the lists of {c.time_tag(snap["as_of"])}.' if snap else ""),
        f"{rank} It comes only from the organization's own configuration. Nothing is scanned."
        if surface["configured"] else f"{rank} Nothing is scanned."])
        + f'<p><a href="{prefix}data/threat-model.json">The model as data</a>, with five findings for each row'
        + (f', as of {c.time_tag(payload["as_of"], clock=True)} UTC' if payload["as_of"] else "") + ".</p>", id="method")

    toc = "".join(f'<li><a href="#{a}">{_escape(t)}</a></li>' for a, t, there in (
        ("events", "Coming up", events_html), ("landscape", "Landscape", True), *((a, t, True) for a, t in listed),
        ("unknown", "How well it does", unknown), ("scenarios", "Scenarios", scenarios_html), ("requirements", "Requirements", reqs_html),
        ("organization", "Organization", True), ("not-set", "Not filled in yet", not_set), ("method", "How it is made", True)) if there)
    head = c.page_head("Threat model", "What threatens this organization, what it wants to know, and what is coming up.",
                       body=f'<nav aria-label="On this page">{c.closed_block("On this page", f"""<ul class="toc">{toc}</ul>""", fold=True)}</nav>')
    return base_template(
        title=f"Threat model · {SITE_NAME}",
        active_page="threat-model",
        description=("What threatens this organization, what it wants to know and what is coming up: events, "
                     f"scenarios, requirements and the landscape from the findings of {SITE_NAME}."),
        body=head + events_html + landscape + tables + scenarios_html + reqs_html + organization + not_set + unknown + method,
        canonical=canonical, site_url=site_url, cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Threat model", canonical)]},
    )


def load_threat_model_state() -> dict[str, Any]:
    """state/threat_model.json, written by the weekly audit alone. Absent is
    normal. An unreadable file costs the page its trend and pins, not the
    build."""
    try:
        return threat_model_tool.load_state()
    except (OSError, ValueError) as exc:
        print(f"warning: state/threat_model.json not loaded ({exc}); /threat-model/ shows no snapshot and no pins",
              file=sys.stderr)
        return {}


def _address(url: str) -> str:
    """An address as text that breaks behind its separators only."""
    return "<code>" + "<wbr>".join(_escape(x) for x in re.split(r"(?<=[/.=_-])(?=[^/.=_-])", url)) + "</code>"


def stix_section(rows: list[tuple[str, str, str, int]], *, site_url: str, prefix: str) -> str:
    """The part of /feeds/ on the STIX bundles. `rows` is what
    `write_stix_outputs` wrote: (file, title, description, objects)."""
    f = prefix + "stix/"
    table = components.table(["Bundle", "What it holds", "Objects"], [
        [components.cell(f'<a href="{f}{_escape(name)}">{_escape(title)}</a>', sub_html=_address(f"{site_url}stix/{name}")),
         components.cell(desc), components.cell(f"{n:,}", cls="num", label="Objects")] for name, title, desc, n in rows], caption="STIX bundles") if rows else ""
    ids = components.prose(
        "<ul><li><strong>An id never changes.</strong> It is computed from the permanent key of the finding, name or CVE. So you can import a bundle "
        "again without duplicates, and two reports about the same actor or CVE point to the same object.</li>"
        "<li><strong>Changes.</strong> <code>modified</code> of a report moves with every change of the finding. A correction also comes as a "
        f"<code>note</code> on the report. The label <code>{_escape(stix_model.NOT_REVERIFIED)}</code> marks a report that no audit has checked again yet. "
        "No object is ever deleted. A name that turned out to be a duplicate goes into the object that stays.</li>"
        "<li><strong>Confidence.</strong> It follows the second character of our rating: 1 is 90, 2 is 70, 3 is 50, 4 is 30, 5 is 10. For 6 and "
        "without a rating there is none.</li>"
        "<li><strong>More fields.</strong> Source reliability, number of sources, kind, priority and the lines on exposure, detection, triage and "
        f'decision stand in an extension with its own <a href="{f}extension-schema.json">schema</a>. The tasks and those lines also stand in the '
        "<code>description</code>, for a platform that skips the extension.</li>"
        "<li><strong>Marking.</strong> Everything is TLP:WHITE.</li></ul>")
    objects = components.prose(
        "<ul><li>One <code>report</code> for each finding, one <code>vulnerability</code> for each CVE.</li>"
        "<li>Names as <code>intrusion-set</code>, <code>campaign</code>, <code>malware</code>, <code>tool</code> or <code>incident</code>, themes as "
        "<code>grouping</code>, policy items as <code>report</code>.</li>"
        "<li>Techniques as the <code>attack-pattern</code> objects of MITRE, and the connections between names that a source states.</li>"
        "<li>No indicators and no observables. This site publishes no addresses, domains or file hashes to block.</li></ul>")
    how = components.prose(
        f'<ul><li>Import <a href="{f}bundle.json">bundle.json</a> once, then read <a href="{f}recent.json">recent.json</a> as often as you like. '
        "Every object that a report names is in the same file.</li>"
        "<li>A platform that cannot read an address needs a small import job that fetches the file and passes the bundle on.</li>"
        "<li>For a single finding, add <code>stix.json</code> to its address.</li>"
        "<li>When the form of the exported text changes, import <code>bundle.json</code> once more. That last happened on "
        f"{components.date_words(stix_model.TEXT_FORMAT_AT[:10])}.</li>"
        "<li>The files need no login. There is no TAXII server, because this site only serves files.</li></ul>")
    return components.section("STIX 2.1", (
        "<p>For threat intelligence platforms that read STIX. The files are written anew with every publication.</p>" + table
        + components.closed_block("How to import", how) + components.closed_block("Which objects there are", objects)
        + components.closed_block("Ids, changes and confidence", ids)), id="stix")


def render_feeds_page(*, site_url: str, cachebust: str, prefix: str, canonical: str,
                      stix_rows: list[tuple[str, str, str, int]] | None = None) -> str:
    """/feeds/: every way to take the findings along. RSS feeds with one per
    configured sector (`feeds.sector_slices`), STIX, MISP, JSON and CSV. Each
    address stands here once."""
    p = prefix
    feeds = [
        ("feed-items.xml", "Every finding and every change",
         "The last 50. A change is an item of its own, and its title says what kind it is. The categories name priority, topics, regions, state and CVE ids."),
        (SIGNAL_FEED[0], "Critical, high and exploited only", "For an alert channel. New findings and their updates."),
        ("feed.xml", "One item for each day", f"For a daily read, the last {FEED_DAILY_MAX} days. The item holds the findings, changes and tasks of the day."),
        *((fname, title, _chrome_text(description).rstrip(".") + ".") for fname, _s, _t, title, description in SECTOR_FEED_SLICES),
    ]
    rss = components.table(["Feed", "What it holds"], [
        [components.cell(f'<a href="{p}{_escape(f)}">{_escape(t)}</a>', sub_html=_address(site_url + f)), components.cell(_escape(d))] for f, t, d in feeds],
        caption="RSS feeds")
    # JSON and CSV for automation (alert hooks, SIEM lookups, detection
    # backlogs). llms.txt carries the same list for agents, with every field.
    data_rows = [
        ("data/actions.json", "Tasks to do now",
         f"Every finding with a task that changed in the last {ACTIONS_WINDOW_DAYS} days, critical first, with its CVEs, fixed versions, products and techniques. "
         "A new <code>id</code> or a changed <code>last_changed_at</code> means work."),
        ("data/alerts.json", "Alerts",
         f"Critical and high findings that changed in the last {ALERTS_WINDOW_DAYS} days, with exposure, detection, triage and decision as separate fields."),
        ("data/changes.json", "Changes",
         f'Every change of the last {BRIEFBOOK_WINDOW_DAYS} days in one line. <code>returns</code> marks a change of what to do. Also as a <a href="{p}changes/">page</a>.'),
        ("data/hunts.json", "Hunts",
         f'What to look for, from the findings of the last {HUNT_WINDOW_DAYS} days, with techniques and products. Also as a <a href="{p}hunt/">page</a>.'),
        ("data/threat-model.json", "Threat model",
         f'What the organization wants to know, what is coming up, and which exposures and techniques weigh most for it. Also as a <a href="{p}threat-model/">page</a>.'),
        ("data/vulns/index.json", "Vulnerabilities",
         "New and changed CVEs from six public sources with status, score, exploitation and the rule that chose them. Nobody reviewed the rows. The file explains "
         f'the fields and names its parts. A CVE that is missing is not cleared. Also as a <a href="{p}vulnerabilities/">page</a>.'),
        ("data/cves.csv", "CVEs of the findings",
         "One row for each CVE, for a lookup in a SIEM: score, exploited, priority, products, affected and fixed versions, latest finding. The same as "
         f'<a href="{p}data/cves.json">JSON</a>.'),
        ("data/entries.json", "Every finding and product, for matching",
         "Every finding with its products, their ids and its CVE rows, and every product with what it is. A new finding also has its affected and fixed "
         f'versions as data. For a tool that compares an inventory with this site: <a href="{p}about/docs/matching/">how to match</a> says which file to '
         f'read for what, and what a missing value means. Each file it names has a <a href="{p}data/schemas/entries.schema.json">JSON Schema</a> '
         "under <code>data/schemas/</code>."),
        ("data/cve-history.json", "History of every CVE",
         "What was decided about it and when: published, waiting, left out with the reason, or back with a new fact. A flaw that was left out is not cleared."),
        ("attack/layer-7d.json", "ATT&CK layers",
         f'For the ATT&amp;CK Navigator: the last 7 days, the last <a href="{p}attack/layer-30d.json">30 days</a> and <a href="{p}attack/layer-all.json">everything</a>. '
         "Findings and names with techniques have a file of their own."),
        ("data/graph.json", "Connections",
         f'Which actors, malware, products and CVEs belong together, and which source says so. <a href="{p}data/attack.json">attack.json</a> has the techniques of each name.'),
        ("data/briefbook.json", "Everything of the brief", f"Findings and runs of the last {BRIEFBOOK_WINDOW_DAYS} days with their addresses, facts and finished HTML."),
    ]
    data = components.table(["File", "What it holds"], [
        [components.cell(f'<a href="{p}{_escape(path)}">{_escape(label)}</a>', sub_html=_address("/" + path)), components.cell(desc)] for path, label, desc in data_rows],
        caption="JSON and CSV files")
    jumps = "".join(components.link_button(w, f"#{a}") for a, w in (("rss", "RSS"), ("stix", "STIX"), ("misp", "MISP"), ("data", "JSON and CSV")))
    body = components.page_head("Feeds and data", "Follow the findings in your own tools.", body=f'<p class="btns">{jumps}</p>')
    body += components.section("RSS", rss + "<p>A feed reader finds the first and the daily feed by itself when you give it the address of this site.</p>"
                               + components.closed_block("How an item says what it is", components.prose(
                                   "<ul><li>The date of a finding is the moment it was found, the date of a change is the moment of the change.</li>"
                                   "<li>The id of a change is the address of the finding with <code>#update-</code> and the time behind it.</li>"
                                   "<li>The daily feed has the short points in the description and the whole day in <code>content:encoded</code>. The CVE ids of the day "
                                   "are its categories.</li></ul>")), id="rss")
    body += stix_section(stix_rows or [], site_url=site_url, prefix=p)
    body += components.section("MISP", (
        f'<p>In MISP, open Sync Actions, then Feeds, and add a feed. Choose the source format "MISP Feed" and this address:</p>'
        f'<p><a href="{p}misp/manifest.json">{_address(site_url + "misp/")}</a></p>'
        + components.closed_block("What an event holds", components.prose(
            "<ul><li>One event for each finding. Its uuid is that of the STIX report.</li>"
            "<li>A <code>vulnerability</code> for each CVE, a <code>link</code> for the finding and each source, and a <code>text</code> for the summary, the tasks and the "
            "lines on exposure, detection, triage and decision.</li>"
            "<li>Tags for the rating (<code>admiralty-scale</code>) and the techniques (<code>mitre-attack-pattern</code>).</li>"
            "<li>Every attribute has <code>to_ids: false</code>. The feed never fills a blocklist.</li>"
            "<li>The time of an event moves with every change, so MISP takes corrections too.</li></ul>"))), id="misp")
    body += components.section("JSON and CSV", (
        "<p>Files for scripts, a SIEM or a ticket system. Read them as often as you like.</p>" + data
        + "<p>Every finding also has its text (<code>index.md</code>) and its STIX bundle (<code>stix.json</code>) behind its address. "
        f'<a href="{p}llms.txt">llms.txt</a> lists every file with its fields.</p>'), id="data")
    title = "Feeds and data: RSS, STIX, MISP, JSON and CSV"
    return base_template(
        title=head_title(title), active_page="feeds", description=FEEDS_PAGE_DESCRIPTION, body=body,
        canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Feeds and data", canonical)]},
    )


# === ACTOR-TIMELINE STRIP =================================

# === STATIC DOC (about / docs / changelog) =============================

_DOC_LINK_RE = re.compile(r'<a\s+href="([^"]*)"[^>]*>', re.IGNORECASE)

# The documents by file name: their title and the one line that says what they
# answer. A document that is not named here takes its own first heading and
# its first sentence, so a new file needs no line.
DOC_PAGES: dict[str, tuple[str, str]] = {
    "docs/goals": ("Goals", "What this platform is for, for whom, and what it will not do."),
    "docs/architecture": ("Architecture", "How it works in detail: every part, what it reads and writes, and one run step by step."),
    "docs/pipeline": ("The data model", "What a finding, a name and a run record hold, and how a published finding changes."),
    "docs/vulnerability-layer": ("New vulnerabilities", "How new flaws are read from six public sources, and what a row does not say."),
    "docs/matching": ("How to match", "Which file a tool reads to match an inventory against this site, and what each field promises."),
    "docs/vulnerability-rules": ("Vulnerability rules", "Which flaws become a finding, which wait for a look, and how to change that."),
    "docs/analytics": ("Reader analytics", "What this site counts about its readers, and what it does not."),
    "docs/private-deployment": ("Your own copy", "How an organization runs its own copy and keeps taking the improvements."),
    "docs/customization": ("Customization", "What an organization can set: name, look, region, sector and products."),
    "docs/operating": ("Operating", "For the person who runs it: set it up, change it, watch it and repair it."),
    "docs/routines": ("Routines", "Which agents run, with which instructions, and what starts them."),
    "docs/operator-patches": ("Waiting for the operator", "What only the person who runs the platform can do."),
    "docs/measurements/2026-12-02-context-anatomy": ("What fills the memory of a run", "Which parts of one research run made it read so much text again and again."),
    "docs/measurements/2026-12-02-cost-and-quality": ("Cost and quality, December 2026", "Which changes should make a run cheaper without a loss of quality, and how that is measured."),
    "docs/measurements/2026-12-02-post-verifier-fixes": ("Do late corrections hold?", "Whether a correction made after the last check was right."),
    "docs/measurements/2026-12-03-fire-cost-trend": ("Cost of the runs, first days of December", "What each research run was billed while the instructions changed."),
    "docs/measurements/2026-12-06-cost-review": ("Cost of the runs, after the review", "What a run costs now, where the money goes, and what was changed."),
    "docs/measurements/2026-12-17-verifier-scope-yield": ("What a second look finds", "How many real errors each reason for checking a claim again brought up."),
    "prompts/cti-run": ("Research run", "What the main agent of a research run is told, step by step."),
    "prompts/research-missions": ("Research missions", "What each research agent looks for."),
    "prompts/verification": ("Verification policy", "How many sources a claim needs, and when it counts as checked."),
    "prompts/entry-template": ("Templates", "What a finding and the record of a run look like."),
    "prompts/rule-admitted": ("Findings by a rule", "How a flaw that a rule chose becomes a finding."),
    "prompts/computed-advisory": ("Computed advisories", "How an advisory about an organization's own product is written."),
    "prompts/check-run-fixes": ("Fixes for failed checks", "What to do when the check before publishing fails."),
    "prompts/quality-audit": ("Quality audit", "What the agent is told that reads published findings again."),
    "prompts/platform-review": ("Platform review", "How the platform itself is reviewed and improved."),
    "prompts/architecture-challenge": ("Architecture challenge", "How the design is questioned from outside."),
}


def _rewrite_about_links(html: str, *, prefix: str, src_dir: str = "", site_url: str = "") -> str:
    """Rewrite the links of rendered Markdown from docs/ and prompts/ to
    addresses that resolve on the site.

    The files link other files relative to their own place (`../prompts/x.md`
    from docs/). `src_dir` names that place, `_remap_repo_link` holds the
    mapping (a file with a page goes to its page, anything else to the file on
    GitHub). A full address of this site becomes a relative link. Only a link
    that leaves the site opens a new tab, and it says so once."""

    def sub(m: re.Match) -> str:
        raw = html_module.unescape(m.group(1))
        if site_url and raw.startswith(site_url):
            new = (prefix + raw[len(site_url):]) or "./"
        else:
            new = _remap_repo_link(raw, prefix, src_dir=src_dir)
        outside = new.startswith(("http://", "https://", "mailto:"))
        return f'<a href="{_escape(new)}"' + (' target="_blank" rel="noopener noreferrer"' if outside else "") + ">"

    return _DOC_LINK_RE.sub(sub, html)


def md_without_comments(md: str) -> str:
    """Markdown without its HTML comments (marks for the tools that write a
    file). A comment that stands as code is text and stays."""
    return re.sub(r"(^```.*?^```|`[^`\n]*`)|<!--.*?-->[ \t]*\n?", lambda m: m.group(1) or "", md, flags=re.S | re.M)


def _soft_code(html: str) -> str:
    """Rendered Markdown in which a long path or name in code can break behind
    its separators, and a date never breaks."""
    def code(m: re.Match) -> str:
        text = html_module.unescape(m.group(1))
        if len(text) < 16 or "<" in m.group(1):
            return m.group(0)
        return "<code>" + "<wbr>".join(_escape(x) for x in re.split(r"(?<=[/\\._:=,|?&-])(?=[^\s/\\._:=,|?&-])(?!(?<=\.)\w{1,4}(?!\w))", text)) + "</code>"
    out = []
    for part in re.split(r"(<pre>.*?</pre>)", html, flags=re.S):
        if not part.startswith("<pre>"):
            part = re.sub(r"<code>(.*?)</code>", code, part, flags=re.S)
            part = "".join(x if x.startswith("<") else re.sub(r"(?<![\w/.-])\d{4}-\d{2}-\d{2}(?![\w/-])", r'<span class="nb">\g<0></span>', x)
                           for x in re.split(r"(<[^>]+>)", part))
        out.append(part)
    return "".join(out)


def _doc_tables(html: str) -> str:
    """The Markdown tables of a document as `components.table`: they carry no
    inline style, which the policy of the page refuses, and turn into rows on
    the phone."""
    def words(cell: str) -> str:
        return html_module.unescape(re.sub(r"<[^>]*>", "", cell)).strip()

    def one(m: re.Match) -> str:
        heads = [words(h) for h in re.findall(r"<th\b[^>]*>(.*?)</th>", m.group(0), re.S)]
        rows = []
        for tr in re.findall(r"<tr>(.*?)</tr>", m.group(0).split("<tbody>", 1)[-1], re.S):
            cells = re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)
            rows.append([components.cell(c, label=heads[i] if 0 < i < len(heads) else "",
                                         cls="num" if re.fullmatch(r"[$~+-]?\d[\d.,]*\s?(?:%|K|M|h|s|min)?", words(c)) else "") for i, c in enumerate(cells)])
        return f'<div class="scroll">{components.table(heads, rows, caption="Table: " + ", ".join(h for h in heads if h))}</div>'
    return re.sub(r'<div class="table-wrap"><table>.*?</table></div>', one, html, flags=re.S)


_UPSTREAM_ADDRESS = rf"https://github\.com/{re.escape(branding_config.DEFAULTS['site']['github_repo'])}(?![\w-])(?:\.git)?(?:/[^\s<>()\"'`]*)?"


def _without_upstream_address(md: str) -> str:
    """The text without the platform's address on GitHub, for a site without a
    repository there: a link keeps its words, a command says what to fill in."""
    md = re.sub(rf"\[([^\]\n]+)\]\({_UPSTREAM_ADDRESS}\)", r"\1", md, flags=re.I)
    return re.sub(_UPSTREAM_ADDRESS, "<address of the upstream repository>", md, flags=re.I)


def doc_html(md: str, *, prefix: str, src_dir: str, site_url: str, heading_base: int | None = None, anchor_prefix: str = "") -> str:
    """The text of a file of the repository, ready for a page. Ids of
    the sessions that wrote a record stay in the file."""
    md = re.sub(r"\bsession_[0-9A-Za-z]{10,}", "an agent session", md_without_comments(md))
    if not github_repo():
        md = _without_upstream_address(md)
    kw: dict[str, Any] = {"heading_base": heading_base, "anchor_prefix": anchor_prefix} if heading_base else {}
    html = _rewrite_about_links(render_markdown(md, **kw), prefix=prefix, src_dir=src_dir, site_url=site_url)
    return _soft_code(_doc_tables(html))


def doc_parts(html: str) -> tuple[str, str, list[tuple[str, str, str]]]:
    """(title, text before the first part, [(anchor, name, text)]) of a
    rendered document. A second main title becomes a part."""
    m = re.search(r"<h1\b[^>]*>(.*?)</h1>\s*", html, re.S)
    title = html_module.unescape(re.sub(r"<[^>]*>", "", m.group(1))) if m else ""
    rest = html[:m.start()] + html[m.end():] if m else html
    rest = re.sub(r"<(/?)h1\b", r"<\1h2", rest)
    chunks = re.split(r"(?=<h2\b)", rest)
    parts = []
    for c in chunks[1:]:
        h = re.match(r'<h2\b(?: id="([^"]*)")?[^>]*>(.*?)</h2>\s*', c, re.S)
        parts.append((html_module.unescape(h.group(1) or ""), h.group(2), re.sub(r"<hr/>\s*$", "", c[h.end():].strip())))
    return title, re.sub(r"<hr/>\s*$", "", chunks[0].strip()), parts


def doc_page_words(path: Path) -> tuple[str, str]:
    """The title and the one line of a document: from `DOC_PAGES`, else its
    own first heading and the first sentence of its text."""
    try:
        key = path.relative_to(ROOT).with_suffix("").as_posix()
    except ValueError:
        key = path.stem
    if key in DOC_PAGES:
        return DOC_PAGES[key]
    md = md_without_comments(path.read_text(encoding="utf-8", errors="replace"))
    title = dedash(re.sub(r"^\d{4}\.\s+", "", _strip_md_emphasis(_md_title(path))))
    decided = re.search(r"^## Decision\s+(.+?)(?:\n\n|\Z)", md, re.M | re.S)
    para = decided.group(1) if decided else next(
        (p for p in re.split(r"\n\s*\n", md) if p.strip() and not re.match(r"\s*(?:#|>|\||[-*] |\d+\. |```|---)", p)), "")
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", _strip_md_emphasis(" ".join(para.split()))).replace("`", "")
    return title, dedash(components.cut_sentence(text)) or f"{title}."


def doc_dates(root: Path | None = None) -> dict[str, str]:
    """{path of a file under docs/ or prompts/: the day of its last commit}.
    Empty without the whole history, where every file would seem to be as new
    as the copy."""
    def git(*args: str) -> str:
        try:
            r = subprocess.run(["git", "-C", str(root or ROOT), *args], capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.SubprocessError):
            return ""
        return r.stdout if r.returncode == 0 else ""
    if git("rev-parse", "--is-shallow-repository").strip() != "false":
        return {}
    out: dict[str, str] = {}
    day = ""
    for line in git("log", "--format=%x01%cs", "--name-only", "--relative", "--", "docs", "prompts").splitlines():
        if line.startswith("\x01"):
            day = line[1:]
        elif line:
            out.setdefault(line, day)
    return out


def head_title(title: str) -> str:
    """The title of a page in a search result: the name of the site stands
    behind it as long as the title alone has at most 60 characters."""
    return title if len(title) > 60 else f"{title} · {SITE_NAME}"


def _doc_crumbs(site_url: str, canonical: str, title: str, *, records: bool = False) -> list[tuple[str, str]]:
    return [(SITE_NAME, site_url), ("About", site_url + "about/"),
            *([(DOC_FOLDERS["adr"], site_url + "about/docs/adr/")] if records else []), (title, canonical)]


_RECORD_STATES = ("accepted", "proposed", "superseded", "amended", "rejected", "deprecated")


def _record_words(value: str) -> str:
    """A date or the state of a decision record as the other pages write it."""
    day = re.sub(r'^<span class="nb">|</span>$', "", value.strip())
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
        return components.time_tag(day)
    return value[:1].upper() + value[1:] if value.startswith(_RECORD_STATES) else value


def render_static_doc(
    *, md_text: str, title: str, description: str, prefix: str, canonical: str,
    site_url: str, cachebust: str, line: str = "", kind: str = "Document",
    changed: str = "", source: str = "", src_dir: str = "",
) -> str:
    """One file of docs/ or prompts/ as a page: its title, the line that says
    what it answers, a list of its parts when it is long, then each part with
    its name in the margin. `source` is the path of the file, `changed` the
    day of its last commit."""
    _own, intro, parts = doc_parts(doc_html(md_text, prefix=prefix, src_dir=src_dir, site_url=site_url))
    number = re.match(r"(\d{4})-", posixpath.basename(source)) if kind == "Decision record" else None
    facts = []
    if kind == "Decision record":
        # Status, date and deciders open every record as a list.
        m = re.match(r"\s*<ul>((?:<li><strong>[^<]+:</strong>.*?</li>)+)</ul>", intro, re.S)
        if m:
            facts = re.findall(r"<li><strong>([^<]+):</strong>\s*(.*?)</li>", m.group(1), re.S)
            intro = intro[m.end():].strip()
    if src_dir == "docs/adr":
        facts = [(k, _record_words(v)) for k, v in facts]
        parts = [(a, n, re.sub(r"(<td[^>]*>)(.*?)(?=</td>)", lambda m: m.group(1) + _record_words(m.group(2)), b)) for a, n, b in parts]
    margin = [_escape(kind) + (f" {number.group(1)}" if number else ""),
              f"Changed {components.time_tag(changed)}" if changed else "",
              f'<a href="{_escape(_repo_blob_url() + source)}" target="_blank" rel="noopener noreferrer">File in the repository</a>'
              if source and github_repo() else ""]
    if src_dir == "docs/adr" and not number:
        # The list of the records comes first, how to write one after it.
        at = next((i for i, p in enumerate(parts) if re.search(r"\bindex\b", p[1], re.I)), None)
        if at is not None:
            anchor, _name, body = parts.pop(at)
            how = "".join(f'<h3 id="{_escape(a)}">{n}</h3>{b}' for a, n, b in parts)
            parts = [(anchor, "Records", body), ("how-records-work", "How a record is made",
                                                components.closed_block("When one is required, what it says and how it changes", components.document(how)))]
    contents = components.closed_block(
        f"{len(parts)} parts", components.names([(f'<a href="#{_escape(a)}">{n}</a>', "", "") for a, n, _b in parts])) if len(parts) > 4 else ""
    body = components.document_head(title, line, margin=margin, body=components.pairs(facts) + components.document(intro) + contents)
    body += "".join(components.section("", b if b.startswith("<details") else components.document(b), id=a, name_html=n) for a, n, b in parts)
    return base_template(
        title=head_title(title), description=description, body=body, canonical=canonical, site_url=site_url,
        cachebust=cachebust, home_relative_prefix=prefix, active_page="about",
        seo={"breadcrumb": _doc_crumbs(site_url, canonical, title, records=bool(number))},
    )


CHANGELOG_SHOWN = 20


def render_changelog_page(md_text: str, *, prefix: str, canonical: str, site_url: str, cachebust: str, changed: str = "") -> str:
    """The newest versions of the instructions, each with what changed in one
    sentence and its whole text behind a closed line. The file holds them all."""
    chunks = re.split(r"(?m)^(?=## \d)", md_without_comments(md_text))[1:]
    out = []
    for c in chunks[:CHANGELOG_SHOWN]:
        head, _, text = c.partition("\n")
        m = re.match(r"## (\d[\d.]*)\s*\W+\s*(\d{4}-\d{2}-\d{2})\s*(?:\((.*)\))?", head)
        if not m:
            continue
        said = dedash(_strip_md_emphasis(m.group(3) or "")).strip()
        said = said[:1].upper() + said[1:]
        inner = doc_html(text, prefix=prefix, src_dir="prompts", site_url=site_url, heading_base=3, anchor_prefix=f"v{slugify(m.group(1))}-")
        out.append(components.section(m.group(1), (f"<p>{_soft_code(render_inline(said.rstrip('.') + '.'))}</p>" if said else "")
                                      + components.closed_block("What changed and why", components.document(re.sub(r"<hr/>\s*$", "", inner.strip()))),
                                      note=components.date_words(m.group(2)), id=f"v{slugify(m.group(1))}"))
    file = (f'<a href="{_escape(_repo_blob_url())}prompts/CHANGELOG.md" target="_blank" rel="noopener noreferrer">the file in the repository</a>'
            if github_repo() else "the file <code>prompts/CHANGELOG.md</code> of the repository")
    title = "Changes of the instructions"
    line = "What changed in the instructions of the agents, and why."
    body = components.page_head("Changes of the instructions", line, body=(
        f"<p>The newest {len(out)} of {len(chunks)} versions stand here. All of them are in {file}.</p>" if len(chunks) > len(out)
        else f"<p>{_plural(len(out), 'version')}.</p>")) + "".join(out)
    return base_template(
        title=head_title(title), description=f"{line} The newest {len(out)} versions with their dates.", body=body, canonical=canonical,
        site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix, active_page="about",
        seo={"breadcrumb": _doc_crumbs(site_url, canonical, title)})


def render_about_page(*, docs: list[Path], prompts: list[Path], measurements: list[Path], n_records: int, n_versions: int, n_sources: int,
                      prefix: str, canonical: str, site_url: str, cachebust: str) -> str:
    """/about/: what this is and how far to trust it on the first screen, then
    the documents. A reader who stops after the first part knows that an AI
    writes the findings, how they are checked and that this is a demo setup."""
    have = {p.relative_to(ROOT).with_suffix("").as_posix() for p in (*docs, *prompts) if p.is_relative_to(ROOT)}
    feedback = _feedback_url("/choose")
    links = [components.link_button(words, prefix + f"about/{key}/") for words, key in
             (("How it works in detail", "docs/architecture"), ("Set up your own copy", "docs/private-deployment")) if key in have]
    if feedback:
        links.append(components.link_button("Give feedback", feedback, outside=True))
    steps = [
        ("Collect.", f'Research agents read <a href="{prefix}sources/">{n_sources} active public sources</a>: advisories of vendors and '
                     "national agencies, official flaw records, security research and the news."),
        ("Choose.", "Only what a defender of the chosen region and sector has to know becomes a finding. A rule also brings in "
                    "newly published flaws that are already exploited. What was left out, and why, stands on "
                    f'the <a href="{prefix}ops/">page of each run</a>.'),
        ("Write.", "The main agent writes one page for each finding: what happened, who is affected, what to do and how to detect it. "
                   "Every claim links its source."),
        ("Check.", "Another agent, which did not see the work, opens the sources and compares every claim. What a source does not say is "
                   f"corrected or taken out, and the check starts again, up to {VERIFIER_ITERATION_CAP} times. Points that are still open then "
                   "are listed on the page of the run."),
        ("Keep current.", "News about a finding goes onto the same page, with a date. A regular audit reads published findings again and "
                          f'corrects them. All of it stands under <a href="{prefix}changes/">Changes</a>.'),
    ]
    trust = [
        ("Written by an AI", "No human reads a finding before it is published. Open the linked source before you act on a critical one."),
        ("Rating", f'Each finding says how reliable its source is and how well the information is confirmed. The <a href="{prefix}sources/">sources</a> '
                   "page explains the letters and numbers."),
        ("One source", "A finding needs two independent sources. One that rests on a single source says so."),
        ("Not complete", "A flaw or an incident that is missing here is not cleared."),
        ("No blocklists", "Findings describe how attackers work. They hold no addresses, domains or file hashes to block."),
    ]

    def rows(paths: list[Path], kind: str, more: list[tuple[str, str]] = ()) -> str:
        order = {k: i for i, k in enumerate(DOC_PAGES)}
        items = []
        for p in sorted(paths, key=lambda p: (order.get(p.relative_to(ROOT).with_suffix("").as_posix() if p.is_relative_to(ROOT) else "", 99), p.stem)):
            title, line = doc_page_words(p)
            items.append([components.cell(f'<a href="{prefix}about/{kind}/{_escape(p.stem)}/">{_escape(title)}</a>'), components.cell(_escape(line))])
        items += [[components.cell(link), components.cell(line)] for link, line in more]
        return components.table(["Document", "What it says"], items, caption={"docs": "Documents", "docs/measurements": "Measurements", "prompts": "Instructions of the agents"}[kind]) if items else ""

    more_docs = [(f'<a href="{prefix}about/docs/adr/">{_plural(n_records, "decision record")}</a>', "What was decided, why, and what was rejected.")] if n_records else []
    if github_repo():
        more_docs.append((f'<a href="{_escape(_repo_blob_url())}README.md" target="_blank" rel="noopener noreferrer">README</a>', "The first page of the repository."))
    prompt_more = [(f'<a href="{prefix}about/prompts/changelog/">Changes of the instructions</a>', f"What changed and why, in {_plural(n_versions, 'version')}.")] if n_versions else []
    body = components.page_head("About", "What defenders need to know, checked against its source and kept up to date.", body=(
        components.prose(what_this_is()) + (f'<p class="btns">{"".join(links)}</p>' if links else "")))
    body += components.section("How a finding is made", components.steps(steps), id="how")
    body += components.section("How far to trust it", components.pairs((k, v) for k, v in trust), id="trust")
    if docs or more_docs:
        body += components.section("Documents", rows(docs, "docs", more_docs), id="docs",
                                   note="For readers who want to know more, and for people who run a copy.")
    if prompts or prompt_more:
        body += components.section("Instructions of the agents", rows(prompts, "prompts", prompt_more), id="prompts",
                                   note="The text that the agents work by, word for word.")
    if measurements:
        body += components.section("Measurements", rows(measurements, "docs/measurements"), id="measurements",
                                   note="What was measured when the platform was changed.")
    return base_template(
        title=f"About {SITE_NAME}: how findings are made and checked",
        description=components.cut_sentence("Who writes the findings, how each claim is checked against its source, how far to trust them, and how to run your own copy."),
        body=body, canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix, active_page="about",
        seo={"breadcrumb": [(SITE_NAME, site_url), ("About", canonical)]})


# === TRENDS PAGE (v3 — counts ENTRIES per ISO week) ====================


def render_trends_page(entries: list[dict[str, Any]], *,
                        entities: list[dict[str, Any]],
                        ref_ts: datetime,
                        site_url: str, cachebust: str,
                        prefix: str, canonical: str) -> str:
    """/trends/ · findings per ISO week of `discovered_at` and theme, then the
    names and techniques of the last 30 days.

    The running week is never drawn and never compared with a full one: it
    stands as a number of its own, "This week so far"."""
    def page(body: str) -> str:
        return base_template(
            title=f"Trends · {SITE_NAME}", active_page="trends", description=TRENDS_PAGE_DESCRIPTION,
            body=components.page_head("Trends", "Findings per week by theme, and the names that come up most.") + body,
            canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix,
            seo={"breadcrumb": [(SITE_NAME, site_url), ("Trends", canonical)]})

    ref_date = ref_ts.date()
    iso_now = ref_date.isocalendar()
    current_week = f"{iso_now[0]:04d}-W{iso_now[1]:02d}"
    week_buckets: dict[str, Counter] = {c["key"]: Counter() for c in TREND_COHORTS}
    week_set: set[str] = set()
    for e in entries:
        week = _iso_week_of(e.get("date") or "")
        if not week:
            continue
        week_set.add(week)
        for cohort in TREND_COHORTS:
            if _item_matches_cohort(e, cohort):
                week_buckets[cohort["key"]][week] += 1
    weeks = sorted(w for w in week_set if w < current_week)[-12:]
    if not weeks:
        return page(components.section("Themes", components.empty(
            "No full week has findings yet. The first chart appears when the first week is over.",
            action_html=components.link_button("Open the live brief", prefix or "./"))))

    def theme_url(cohort: dict[str, Any]) -> str:
        for key in ("tags", "regions", "sectors"):  # a theme no finding has yet has no page
            if cohort.get(key) and any(cohort[key][0] in (e.get(key) or []) for e in entries):
                return f"{prefix}{key}/{urllib.parse.quote(str(cohort[key][0]), safe='')}/"
        return ""

    def week_word(w: str) -> str:
        return w.split("-")[-1]  # "2026-W27" is "W27"

    # --- themes: every chart has the scale of the highest week of all ------
    scale = max(week_buckets[c["key"]][w] for c in TREND_COHORTS for w in weeks) if TREND_COHORTS else 0
    cards = []
    for cohort in TREND_COHORTS:
        bucket, name = week_buckets[cohort["key"]], _trend_title(cohort)
        values = [bucket[w] for w in weeks]
        figures = [("Last week", values[-1])] + ([("Week before", values[-2])] if len(values) > 1 else []) + [("This week so far", bucket[current_week])]
        url = theme_url(cohort)
        cards.append(components.card(name, components.numbers(figures)
                                     + components.bar_chart(values, first=week_word(weeks[0]), last=week_word(weeks[-1]), scale=scale, what=name)
                                     + (f'<p><a href="{_escape(url)}">Findings on this theme</a></p>' if url else "")))
    rows = [[components.cell(week_word(w) + (", not over yet" if w == current_week else ""), cls="t")]
            + [components.cell(week_buckets[c["key"]][w], cls="num", label=_trend_title(c)) for c in TREND_COHORTS]
            for w in [current_week, *reversed(weeks)]]
    rows.append([components.cell(f"All {len(weeks)} full weeks" if len(weeks) > 1 else "Full week", cls="t")]
                + [components.cell(sum(week_buckets[c["key"]][w] for w in weeks), cls="num", label=_trend_title(c)) for c in TREND_COHORTS])
    themes = (
        f'<p>{_plural(len(weeks), "full week")}, {_escape(weeks[0])} to {_escape(weeks[-1])}, all on one scale: the top line stands for {_plural(scale, "finding")}. '
        "One finding can count in several themes.</p>"
        + components.cards(cards)
        + components.closed_block("The numbers of each week", components.table(
            ["Week", *(_trend_title(c) for c in TREND_COHORTS)], rows, caption="Findings per week and theme"), cls="figures")
        + f'<p>The themes are broad. <a href="{prefix}tags/">Topics</a> cut finer.</p>')

    # --- names and techniques, both over the same 30 days -------------------
    d30 = (ref_date - timedelta(days=30)).isoformat()
    d60 = (ref_date - timedelta(days=60)).isoformat()
    active: list[tuple[dict[str, Any], int, int, str]] = []
    fresh: list[tuple[dict[str, Any], str, int]] = []
    for ent in entities:
        etype = (ent.get("type") or "").lower()
        dates = sorted(a.get("date") or "" for a in ent.get("appearances") or [])
        if etype in {"cve", "annual-report", "report"} or not dates:
            continue
        recent = sum(d >= d30 for d in dates)
        if recent:
            active.append((ent, recent, sum(d60 <= d < d30 for d in dates), dates[-1]))
        first = ent.get("first_covered") or dates[0]
        # new names a reader may not know yet are threats, not the products
        # they hit: one incident registered nine plugins and filled the list
        # (2026-12-07)
        if first >= d30 and etype not in {"product", "policy", "trend"}:
            fresh.append((ent, first, len(dates)))
    active.sort(key=lambda t: (-t[1], -(t[1] - t[2]), t[0].get("title", "").lower()))
    fresh.sort(key=lambda t: (t[1], t[0].get("title", "").lower()), reverse=True)

    def link(ent: dict[str, Any]) -> str:
        return f'<a href="{_entity_url(str(ent["key"]), prefix=prefix)}">{_escape(ent.get("title") or ent["key"])}</a>'

    def shown(n: int, total: int, what: str) -> str:
        return f"{n} of {total} {what}" if total > n else f"{total} {what}"
    out = components.section("Themes", themes, note="Findings by the week they were first published")
    if active:
        out += components.section("Most active", components.table(
            ["Name", "Last 30 days", "30 days before", "Last finding"],
            [[components.cell(link(ent), sub_html=_escape(_type_word((ent.get("type") or "").lower()))),
              components.cell(recent, cls="num", label="Last 30 days"), components.cell(prior, cls="num", label="30 days before"),
              components.cell(components.time_tag(last, year=False), cls="num", label="Last finding")] for ent, recent, prior, last in active[:12]],
            caption="Names with the most findings of the last 30 days"),
            note=shown(min(12, len(active)), len(active), "names of the last 30 days"))
    if fresh:
        out += components.section("New names", components.names(
            (link(ent), "", _escape(_type_word((ent.get("type") or "").lower())) + ", " + components.time_tag(first, year=False)
             + (f", {n} findings" if n > 1 else "")) for ent, first, n in fresh[:12]),
            note=shown(min(12, len(fresh)), len(fresh), "names first seen in the last 30 days"))
    if ATTACK_TECHNIQUES:
        now_, before = Counter(), Counter()
        for e in entries:
            d = str(e.get("date") or "")
            if d >= d60:
                (now_ if d >= d30 else before).update(set(content_model.entry_technique_ids(e, ATTACK_TECHNIQUES)))
        top = sorted(now_.items(), key=lambda kv: (-kv[1], -(kv[1] - before[kv[0]]), kv[0]))[:12]
        if top:
            out += components.section("Techniques", components.table(
                ["Technique", "Last 30 days", "30 days before"],
                [[components.cell(f'<a href="{prefix}attack/#{_escape(t)}">{_escape(attack_technique_label(t))}</a>', sub_html=f'<span class="id">{_escape(t)}</span>'),
                  components.cell(n, cls="num", label="Last 30 days"), components.cell(before[t], cls="num", label="30 days before")] for t, n in top],
                caption="Techniques with the most findings of the last 30 days"),
                note=shown(len(top), len(now_), "techniques of the last 30 days"))
    return page(out)


# === OPS DASHBOARD =====================================================
#
# The Ops page renders directly from runs/** (content_model.collect_runs)
# and sources/sources.json.
# It is read-only — no JavaScript chart libraries — so every visualisation is
# built as inline SVG. The CSP allows scripts from the site itself (`script-src
# 'self'`, plus the analytics script host only where the branding sets no local
# `script_file`) and never 'unsafe-inline', so charts are static SVG with no
# event handlers.
#
# Every helper below returns a str of HTML (or SVG) that goes straight into
# render_ops_page.


def _ops_canonical_model(name: Any) -> str:
    """Collapse a self-reported model string to a canonical family+version tag
    for the Ops dashboard. Self-identification lives in the agents (the prompts
    say nothing about this normalisation) · here we just fold the harmless
    variants together so the "Models in use" view is legible. Accepts either a
    friendly name (with OR without the "Claude"/"Anthropic" prefix) or a
    canonical model id — a sub-agent that reports `model: "Sonnet 5"` /
    `model_id: "claude-sonnet-5"` is identifying itself, not leaving a gap:

        "Claude Opus 4.8"                        → "Claude Opus 4.8"
        "Anthropic Claude Opus 4.8"              → "Claude Opus 4.8"
        "Claude Opus 4.8 (1M context)"           → "Claude Opus 4.8"
        "Anthropic Claude Opus 4.8 (1M context)" → "Claude Opus 4.8"
        "Sonnet 5"                               → "Claude Sonnet 5"  (prefix optional)
        "claude-sonnet-5"                        → "Claude Sonnet 5"  (canonical id)
        "claude-opus-4-8"                        → "Claude Opus 4.8"
        "claude-haiku-4-5-20251001"              → "Claude Haiku 4.5" (date suffix dropped)
        "Claude Fable 5"                         → "Claude Fable 5"   (future-proof)

    Anything that doesn't resolve to `<Family> <Version>` — "unknown", the
    tier-only fallback "opus-tier", "manual full-source audit session",
    "Anthropic Claude (specific model not determined)", "" · folds to "unknown".
    No model list is hardcoded, so a new family/version works without a code
    change."""
    if not isinstance(name, str):
        return "unknown"
    s = name.strip()
    # Canonical model-id form: `claude-<family>-<major>[-<minor>][-<date>]`.
    # A bare tier label like "opus-tier" has no numeric version → no match.
    mid = re.match(r"(?i)^claude-([a-z]+)-(\d+)(?:-(\d+))?\b", s)
    if mid:
        ver = mid.group(2) + (f".{mid.group(3)}" if mid.group(3) else "")
        return f"Claude {mid.group(1).capitalize()} {ver}"
    s = re.sub(r"^\s*anthropic\s+", "", s, flags=re.I)  # drop vendor prefix
    s = re.sub(r"\s*\([^)]*\)\s*", " ", s).strip()       # drop "(1M context)" etc.
    # Friendly form: "<Family> <Version>" with an optional leading "Claude".
    m = re.match(r"(?i)^(?:claude\s+)?([a-z]+)\s+(\d+(?:\.\d+)?)\b", s)
    if not m or m.group(1).lower() == "claude":  # "Claude 4" alone → not identifiable
        return "unknown"
    return f"Claude {m.group(1).capitalize()} {m.group(2)}"


VERIFIER_ITERATION_CAP = 8  # prompts/cti-run.md Phase 5.7, cap 8 with fail-open


# `claude-sonnet-5`, also behind a provider (`anthropic/claude-sonnet-5`).
_CLAUDE_ID_RE = re.compile(r"(?i)(?:^|[/.])(?=claude-(?:[a-z]+-)?\d)")


def _other_model_name(model: Any, model_id: Any, harness: Any) -> str:
    """The name of a model that is not Claude, "" where the record does not
    show one. No list of model families: the evidence is the id of the record.
    With a `harness` the launcher of a local run wrote it, so any id counts.
    Without one an agent did, so it needs a digit ("opus-tier" and "unknown"
    are no ids). A name that says Claude beside another model's id is
    what a local model says when asked, and the id is shown instead."""
    name, mid = (" ".join(x.replace("`", "").split()) if isinstance(x, str) else "" for x in (model, model_id))
    name, mid = ("" if x.lower().startswith("unknown") else x for x in (name, mid))
    if _CLAUDE_ID_RE.search(mid) or not (harness or re.search(r"\d", mid)):
        return ""
    return dedash(_clip_words(mid if not name or "claude" in name.lower() else name, 60))


def _ops_model_label(model: Any, model_id: Any = None, harness: Any = None) -> str:
    """Resolve a run/sub-agent record's model to a canonical Ops tag, preferring
    the self-reported friendly `model` but falling back to the canonical
    `model_id` when the friendly string doesn't resolve. Returns "unknown" only
    when neither field identifies a `<Family> <Version>` — the genuine
    identification gap the Ops page surfaces (e.g. the env-var fallback pair
    "Anthropic Claude (Opus-tier)" / "opus-tier"). A model that is not Claude
    keeps its own name (`_other_model_name`). `harness` is the key of the run
    record, also for the agents of the run."""
    other = _other_model_name(model, model_id, harness)
    if other:
        return other
    label = _ops_canonical_model(model)
    if label == "unknown" and model_id:
        at = _CLAUDE_ID_RE.search(str(model_id))
        label = _ops_canonical_model(str(model_id)[at.end():] if at else model_id)
    return label


def _ops_count_sources(value: Any) -> int:
    # Sub-agent telemetry records sources_attempted / sources_used as either a
    # list of source IDs (legacy) or an integer count. Accept both.
    if isinstance(value, bool):
        return 0
    if isinstance(value, int):
        return max(0, value)
    if isinstance(value, list):
        return len(value)
    return 0


def _verification_clean_publish(run: dict[str, Any]) -> bool:
    """True when a run published with the verifier's final verdict CLEAN.

    The canonical signal is ``verification_residual_count == 0``: per the
    run-log schema it is ``0`` on a clean publish and ``> 0`` only when the
    iteration cap was hit with NEEDS_FIXES still outstanding. This is
    independent of how many iterations it took · a brief that reached CLEAN
    after remediation published just as clean as one that passed on the first
    pass. The earlier definition required ``verification_iterations == 1``,
    which conflated "clean on the first try" with "published clean" and
    undercounted the rate badly (it counted only the single-pass runs and
    dropped every brief that reached CLEAN after one or more remediation
    rounds · the bulk of all runs).

    Returns ``False`` for runs where verification never ran / was not recorded
    (``verification_iterations is None``) so they are excluded from the rate
    rather than silently counted as clean.

    "Published clean" is deliberately orthogonal to the v3.23 double-CLEAN
    gate: whether that CLEAN was confirmed by a second model is classified
    separately by ``_verification_confirmation``, and the remediation effort
    behind it by ``_verification_fix_rounds``.
    """
    if run.get("verification_iterations") is None:
        return False
    return (run.get("verification_residual_count") or 0) == 0


# Prompt v3.23 introduced the double-CLEAN publish gate: a CLEAN publish
# requires the final TWO verifier iterations both CLEAN. v3.23–v4.0 also
# required the two passes to run on two different models (the opus/sonnet
# rotation); v4.1 retired that — a single Sonnet 5 verifier definition
# runs every iteration, so a same-definition confirming pair is the normal
# confirmed shape from then on. Runs from before v3.23 legitimately
# published on a single CLEAN — reported as such, never flagged.
_DOUBLE_CLEAN_FROM = (3, 23)
_SINGLE_VERIFIER_FROM = (4, 1)
_PV_RE = re.compile(r"^v?(\d+)\.(\d+)")


def _prompt_version_tuple(pv: Any) -> tuple[int, int] | None:
    """`v3.23` / `3.23(.x)` → (3, 23); None when unparseable."""
    m = _PV_RE.match(str(pv or "").strip())
    return (int(m.group(1)), int(m.group(2))) if m else None


def _verifier_identity(it: dict[str, Any]) -> str:
    """Which verifier ran an iteration — `subagent_type` (main-agent
    recorded, reliable) first, self-reported model id/name as fallback."""
    return (str(it.get("subagent_type") or "").strip()
            or str(it.get("model_id") or "").strip()
            or str(it.get("model") or "").strip())


def _verification_confirmation(run: dict[str, Any]) -> dict[str, Any]:
    """Classify a run's standing under the v3.23 double-CLEAN publish gate.

    Returns ``{"status", "gated", "waiver", "models"}`` where ``status`` is:

    - ``confirmed``   — final two iterations both CLEAN (the gate's success
      outcome; from v4.1 the two passes run the same single definition);
    - ``same-model``  — v3.23–v4.0 only: final two both CLEAN but the same
      verifier identity under the rotation era (legitimate only as a
      recorded spawn-failure exception);
    - ``waived``      — final CLEAN unconfirmed, with
      ``verification.confirmation_waived`` naming why (recorded fail-open);
    - ``single``      — final CLEAN unconfirmed, no waiver. Expected on
      pre-v3.23 runs (``gated`` False); a gate violation on v3.23+ runs;
    - ``fix-checked`` — v4.60 low-residual early exit whose fixes a final
      CLEAN ``fix-check`` pass re-read (decision rule 5);
    - ``residual``    — final verdict NEEDS_FIXES (low-residual early exit
      or cap fail-open — the gate governs only the CLEAN path);
    - ``none``        — no per-iteration telemetry recorded.

    ``gated`` is True when the run's prompt_version is v3.23+, ``waiver``
    carries the confirmation_waived string, ``models`` the confirming pair's
    self-reported model names (for display) when status is confirmed."""
    v = _prompt_version_tuple(run.get("prompt_version"))
    gated = v is not None and v >= _DOUBLE_CLEAN_FROM
    ver = run.get("verification") if isinstance(run.get("verification"), dict) else {}
    waiver = str(ver.get("confirmation_waived") or "").strip() or None
    raw = ver.get("iterations") if isinstance(ver.get("iterations"), list) else []
    iters = [i for i in raw if isinstance(i, dict)]
    out = {"status": "none", "gated": gated, "waiver": waiver, "models": None}
    if not iters:
        return out
    final = iters[-1]
    if (final.get("verdict") or "").upper() != "CLEAN":
        out["status"] = "residual"
        return out
    prev = iters[-2] if len(iters) >= 2 else None
    if prev is not None and final.get("role") == "fix-check" \
            and (prev.get("verdict") or "").upper() != "CLEAN":
        out["status"] = "fix-checked"
        return out
    if prev is None or (prev.get("verdict") or "").upper() != "CLEAN":
        out["status"] = "waived" if waiver else "single"
        return out
    ia, ib = _verifier_identity(prev), _verifier_identity(final)
    out["models"] = (str(prev.get("model") or ia or "?"),
                     str(final.get("model") or ib or "?"))
    rotation_era = v is not None and v < _SINGLE_VERIFIER_FROM
    out["status"] = "same-model" if (rotation_era and ia and ib and ia == ib) else "confirmed"
    return out


def load_retro_usage(root: Path | None = None) -> dict[str, dict[str, Any]]:
    """{run id: facts.usage} from every retrospective under retros/<date>/
    (written by tools/publish_run.py close from the fire's own transcripts,
    tools/session_usage.py). Retros without measured usage are skipped. A
    local model has no price, so its usage has calls and `cost_usd_est: null`."""
    base = (root or ROOT) / "retros"
    out: dict[str, dict[str, Any]] = {}
    if not base.is_dir():
        return out
    for day in sorted(base.iterdir()):
        if not (day.is_dir() and re.match(r"^\d{4}-\d{2}-\d{2}$", day.name)):
            continue
        for path in sorted(day.glob("*.md")):
            try:
                fm_text, _body = content_model.split_frontmatter(
                    _read_text_capped(path, 400_000))
                fm = content_model.parse_yaml_subset(fm_text)
            except Exception:  # noqa: BLE001 (a malformed retro is retro.py check's job)
                continue
            usage = ((fm or {}).get("facts") or {}).get("usage") if isinstance(fm, dict) else None
            if isinstance(usage, dict) and (usage.get("cost_usd_est") is not None or usage.get("calls")):
                out[path.stem] = usage
    return out


# What the names of the agents in a run record mean to a reader. The first
# pattern that fits the start of the name wins.
_AGENT_WORDS = tuple((re.compile(p, re.I), w) for p, w in (
    (r"main$", "Main agent"),
    (r"S1\b", "Threats and flaws"), (r"S2b?\b", "Region and sector"), (r"S3\b", "Research"), (r"S4\b", "Incidents"),
    (r"S5\b", "The organization's own reports"), (r"S[67]\b", "Advisories for own products"), (r"S[89]\b", "New CVEs"),
    (r"W\d", "Week in review"), (r"(?:resweep-)?G\d|A\d+-gap", "Second search"),
    (r"truth|A\d+-verify|deep-read-verification", "Fact check of the audit"), (r"verif", "Check"),
    (r"DR|SR|deep", "Close reading"), (r"FU|follow", "Follow-up"), (r"repair", "Repair"),
))
_RUN_KIND_WORDS = {"intel": "Research run", "audit": "Quality audit", "weekly": "Weekly summary"}
_PUBLISH_WORDS = {"ok": ("Yes", ""), "main-only": ("Not confirmed", "warn"), "pending": ("Not confirmed", "warn")}
# The rules of the check, in words. The codes stand in agents/cti-verification.md.
_F_CODE_LABEL: dict[str, str] = {
    "F1": "Broken link", "F2": "Link too general", "F3": "The source does not say it", "F4": "No source supports it", "F5": "Source missing",
    "F6": "A better source exists", "F7": "Should be left out", "F8": "Something is missing", "F9": "Sources disagree", "F10": "Angle missed",
    "F11": "Advice", "F12": "One source, not marked", "F13": "A link that no source states", "F14": "A number or scope without source",
    "F15": "Two things with one name", "F16": "Priority", "F17": "Rating", "F18": "Task",
}
# How a page could not be read. The first pattern that fits "<class> <code>"
# of the record wins, because the records name the same thing in many ways.
_FAILURE_WORDS = tuple((re.compile(p, re.I), w) for p, w in (
    (r"captcha|challenge|interstitial|checkpoint|anti-bot|waf", "Closed to machines"), (r"robots", "Closed to robots"),
    (r"quota|credit|reader|\b402\b", "The page reader had no credit"), (r"paywall|login", "Only with an account"), (r"consent|cookie", "Behind a consent notice"),
    (r"geo", "Closed to our region"), (r"\b429\b|rate", "Too many requests"), (r"tls|cert", "Certificate error"), (r"timeout", "No answer in time"),
    (r"reset", "The connection broke off"), (r"\b(?:404|410)\b|not-found|dead", "Not found"), (r"dns", "Name not found"), (r"5xx|\b5\d\d\b", "Error of the server"),
    (r"\b(?:401|403)\b|block", "Refused"), (r"stale", "An old copy"), (r"undated", "A list without dates"),
    (r"shell|spa|empty|content|listing|parse|recipe|\b20\d\b", "Answered without usable text"),
))


def _failure_words(error_class: Any, code: Any) -> str:
    text = f"{error_class or ''} {code}"
    return next((w for p, w in _FAILURE_WORDS if p.search(text)), "Could not be read")


def _soft(text: str) -> str:
    """Text of a record as HTML. A long address, path or name in it breaks only
    behind its separators or before one of its words, so that it never makes a table wider than the page,
    and a day never breaks."""
    return "".join(re.sub(r"\d{4}-\d{2}-\d{2}", r'<span class="nb">\g<0></span>', _escape(w)) if len(w) < 29 else "<wbr>".join(_escape(x) for x in re.split(r"(?<=[/\\._?=&,:|-])(?=[^/\\._?=&,:|-])|(?<=[a-z])(?=[A-Z][a-z]+[A-Z])", w))
                   for w in re.split(r"(\s+)", text))


def agent_words(name: Any) -> str:
    """The job of an agent by its name in the record, "Helper" for an unknown one."""
    text = re.sub(r"^verify\.iter", "verify ", str(name or "").strip())
    return next((w for p, w in _AGENT_WORDS if p.match(text)), "Helper")


def _agent_cell(name: Any) -> str:
    return f'{_escape(agent_words(name))} <span class="muted small">{_escape(str(name))}</span>'


def _tokens(n: Any) -> str:
    """"762 K", "2.1 M"."""
    n = int(n or 0)
    return f"{n / 1e6:.1f} M" if n >= 1e6 else f"{n / 1000:.0f} K"


def _took(seconds: Any) -> str:
    """"1 h 25 min", "" when nobody wrote it down."""
    try:
        s = int(seconds)
    except (TypeError, ValueError):
        return ""
    if s <= 0:
        return ""
    if s < 60:
        return f"{s} s"
    m = round(s / 60)
    return f"{m} min" if m < 60 else f"{m // 60} h {m % 60:02d} min"


def _model_words(model: Any, model_id: Any = None, harness: Any = None) -> str:
    label = _ops_model_label(model, model_id, harness)
    return "Not stated" if label == "unknown" else label.removeprefix("Claude ")


def _share(n: int, total: int) -> str:
    """A share in whole percent that never says 0 for something that happened."""
    if not total:
        return ""
    pct = n / total * 100
    return "under 1 %" if 0 < pct < 1 else "over 99 %" if 99 < pct < 100 else f"{pct:.0f} %"


def _median(values: list[float]) -> float:
    v = sorted(values)
    return (v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2) if v else 0


def run_check_words(run: dict[str, Any]) -> tuple[str, str]:
    """(words, class) for how the checks of a run ended, in the words that the
    Operations page explains."""
    status = _verification_confirmation(run)["status"]
    left = run.get("verification_residual_count")
    left = left if isinstance(left, int) and left > 0 else 0
    open_words = f"{_plural(left, 'open point')}" if left else "Open points"
    if status in ("confirmed", "same-model"):
        return "Clean twice", "ok"
    if status == "fix-checked":
        return "Clean, fixes read again", "ok"
    if status == "residual":
        its = [i for i in run["verification"]["iterations"] if isinstance(i, dict)]
        n = its[-1].get("n")
        capped = (n if isinstance(n, int) else len(its)) >= VERIFIER_ITERATION_CAP
        return (f"{open_words} after {VERIFIER_ITERATION_CAP} checks" if capped else open_words), "warn"
    if status in ("waived", "single"):
        return "Clean once", ""
    if run.get("verification_iterations") is None:
        return "Not on record", "muted"
    return (open_words, "warn") if left else ("Clean", "ok")


def _run_name(run: dict[str, Any]) -> str:
    return _RUN_KIND_WORDS.get(str(run.get("kind") or "intel"), "Run")


def _run_link(run: dict[str, Any], prefix: str) -> str:
    rid = str(run.get("run_id") or "?")
    return f'<a class="id" href="{prefix}runs/{urllib.parse.quote(rid, safe="")}/">{_escape(rid)}</a>'


def _runs_table(runs: list[dict[str, Any]], *, prefix: str, caption: str) -> str:
    rows = []
    for r in runs:
        words, cls = run_check_words(r)
        online, on_cls = _PUBLISH_WORDS.get(str(r.get("publish_status") or ""), ("Not on record", "muted"))
        version = str(r.get("prompt_version") or "").lstrip("v")
        sub = ", ".join(x for x in (_run_name(r), _model_words(r.get("model"), r.get("model_id"), r.get("harness")), f"v{version}" if version else "") if x)
        rows.append([
            components.cell(_run_link(r, prefix), sub_html=_escape(sub)),
            components.cell(r.get("entries_published") or 0, cls="num", label="New"),
            components.cell(r.get("entries_updated") or 0, cls="num", label="Updated"),
            components.cell(len(r.get("fetch_failures") or []), cls="num", label="Not read"),
            components.cell(_escape(words), cls=cls, label="Check"),
            components.cell(online, cls=on_cls, label="Online"),
            components.cell(_escape(_took(r.get("duration_seconds"))), cls="num", label="Took"),
        ])
    return components.table(["Run", "New", "Updated", "Not read", "Check", "Online", "Took"], rows, caption=caption)


RUNS_SHOWN = 20


def _runs_by_month(runs: list[dict[str, Any]], *, prefix: str) -> str:
    """The newest runs, then every earlier month behind one line."""
    out = _runs_table(runs[:RUNS_SHOWN], prefix=prefix, caption=f"The last {min(len(runs), RUNS_SHOWN)} runs")
    for month, group in itertools.groupby(runs[RUNS_SHOWN:], key=lambda r: str(r.get("date") or "")[:7]):
        rows = list(group)
        try:
            name = datetime.strptime(month, "%Y-%m").strftime("%B %Y")
        except ValueError:
            name = "Without a date"
        out += components.closed_block(f"{name}: {len(rows)} earlier runs" if len(rows) != 1 else f"{name}: 1 earlier run",
                                       _runs_table(rows, prefix=prefix, caption=f"Runs of {name}"))
    return out


def render_ops_cost_table(runs_desc: list[dict[str, Any]],
                          usage_by_run: dict[str, dict[str, Any]], *, prefix: str,
                          limit: int = 20) -> str:
    """What the runs cost: the median, a bar for each research run, and one
    row for each run with a measurement, newest first. The checks and what
    the first one found stand in the row, because the cost follows them. A cost
    of None is unknown and never free: the row says so, and the median and the
    bars leave the run out."""
    rows: list[list[str]] = []
    research: list[tuple[str, float]] = []
    n_measured = n_unpriced = 0
    for r in runs_desc:
        u = usage_by_run.get(str(r.get("run_id") or ""))
        if not u:
            continue
        n_measured += 1
        cost = None if u.get("cost_usd_est") is None else float(u["cost_usd_est"])
        if cost is None:
            n_unpriced += 1
        elif r.get("kind", "intel") == "intel":
            research.append((str(r.get("date") or r.get("run_id") or "")[:10], cost))
        if len(rows) >= limit:
            continue
        agents = [a for a in u.get("by_agent") or [] if isinstance(a, dict)]
        main = next((a for a in agents if a.get("name") == "main"), {})
        top = max((a for a in agents if a.get("name") != "main" and a.get("cost_usd_est") is not None), key=lambda a: a["cost_usd_est"], default=None)
        partly = cost is not None and any(a.get("cost_usd_est", 0) is None for a in agents)
        its = [i for i in ((r.get("verification") or {}).get("iterations") or []) if isinstance(i, dict)]
        first = f'first: {its[0].get("truth") or 0} on facts, {its[0].get("editorial") or 0} on wording' if its else ""
        thinking = int(u.get("thinking_tokens") or 0)
        rows.append([
            components.cell(_run_link(r, prefix), sub_html=f"v{_escape(str(r.get('prompt_version')).lstrip('v'))}" if r.get("prompt_version") else ""),
            components.cell("Not priced" if cost is None else f"${cost:.2f}", cls="num", label="Cost", sub_html="and a part without a price" if partly else ""),
            components.cell(f'{_escape(agent_words(top.get("name")))} <span class="nb">${float(top.get("cost_usd_est") or 0):.2f}</span>' if top else "",
                            label="Dearest helper"),
            components.cell(len(its) or "", cls="num", label="Checks", sub_html=_escape(first)),
            components.cell(f'{int(u.get("calls") or 0):,} calls, {_tokens(u.get("output_tokens"))} written', label="Work", sub_html=", ".join(x for x in (
                f"{_tokens(thinking)} of it thinking" if thinking else "", f'{_tokens(u.get("cache_read_tokens"))} read again' if u.get("cache_read_tokens") else "",
                f'at most {_tokens(main["peak"])} at once' if main.get("peak") else "") if x)),
        ])
    if not rows:
        return components.empty("No run has a measured cost yet.")
    recent = [c for _d, c in research[:7]]
    out = ""
    if recent:
        shown = list(reversed(research[:30]))
        top_cost = max(c for _d, c in shown)
        out = (f"<p>A research run costs about <b>${_median(recent):.2f}</b>, the median of the last {len(recent)} with a measurement.</p>"
               + (components.run_chart([c for _d, c in shown], first=components.date_words(shown[0][0], year=False), last=components.date_words(shown[-1][0], year=False),
                                       what=f"Cost of the last {len(shown)} research runs in US dollars", top=top_cost, top_label=f"${top_cost:.0f}",
                                       words=[f"${c:.0f}" for _d, c in shown]) if len(shown) > 2 else ""))
    table_help = ("<p class=\"small\">A call is one request to a model. The other numbers of the work are tokens, which are parts of words. Read again is text that the model "
                  "already had. At once is the most that the main agent held in mind.</p>")
    if n_measured > n_unpriced:
        out += "<p class=\"small\">Estimated from the logs of the run, within a few percent of the bill. Prices in US dollars.</p>"
    if n_unpriced:
        out += f"<p class=\"small\">{_plural(n_unpriced, 'run')} used a model without a price: the work is counted, the cost is not known.</p>"
    return (out
            + components.closed_block(f"{len(rows)} of {_plural(n_measured, 'measured run')}" if n_measured > len(rows) else _plural(n_measured, "measured run"),
                                      components.table(["Run", "Cost", "Dearest helper", "Checks", "Work"], rows,
                                                       caption="Cost of each measured run") + table_help))


def _checks_section(runs_desc: list[dict[str, Any]]) -> str:
    rated = [r for r in runs_desc if r.get("verification_iterations") is not None]
    clean = sum(1 for r in rated if _verification_clean_publish(r))
    gated = [(r, _verification_confirmation(r)["status"]) for r in runs_desc if _verification_confirmation(r)["gated"]]
    n = Counter(s for _r, s in gated)
    rows = [("Last check was clean", f"{clean} of {_plural(len(rated), 'run')}, {_share(clean, len(rated))}" if rated else "")]
    if gated:
        rows += [("Clean twice", f"{n['confirmed']} of the {len(gated)} runs since two clean checks are the aim"),
                 ("Fixes read again", str(n["fix-checked"])), ("With open points", str(n["residual"])),
                 ("Clean once", str(n["single"] + n["waived"] + n["same-model"]))]
    help_ = components.closed_block("What the words mean", components.prose(
        "<ul><li><b>Check</b>: an agent that did not see the work compares every claim with its source. After a repair the next check starts.</li>"
        "<li><b>Clean twice</b>: two checks in a row found nothing to correct. This is the aim.</li>"
        "<li><b>Fixes read again</b>: the last check found little, it was corrected, and another agent read the corrections.</li>"
        "<li><b>Clean once</b>: the last check found nothing, and no second one followed.</li>"
        f"<li><b>Open points</b>: the run published although the last check still found something. This happens after {VERIFIER_ITERATION_CAP} checks, or when little "
        "is left. The points stand on the page of the run.</li>"
        "<li><b>Online</b>: whether the run saw its findings on this site before it ended.</li></ul>"))
    return components.section("Checks", components.pairs(rows) + help_, id="checks")


def _models_section(runs_desc: list[dict[str, Any]]) -> str:
    """One table and no picture of the same numbers."""
    by: dict[str, Counter[str]] = defaultdict(Counter)
    for r in runs_desc:
        by[_model_words(r.get("model"), r.get("model_id"), r.get("harness"))]["main"] += 1
        for a in (r.get("sub_agents") or {}).values():
            if isinstance(a, dict):
                by[_model_words(a.get("model"), a.get("model_id"), r.get("harness"))]["research"] += 1
        for it in ((r.get("verification") or {}).get("iterations") or []):
            if isinstance(it, dict):
                by[_model_words(it.get("model"), it.get("model_id"), r.get("harness"))]["check"] += 1
    if not by:
        return ""
    order = sorted(by.items(), key=lambda kv: (kv[0] == "Not stated", -sum(kv[1].values())))
    table = components.table(["Model", "Runs", "Helpers", "Checks"], [
        [components.cell(_escape(name)), *(components.cell(f"{c[k]:,}", cls="num", label=w) for k, w in (("main", "Runs"), ("research", "Helpers"), ("check", "Checks")))]
        for name, c in order], caption="How often each model worked, and as what")
    named = sum(1 for name in by if name != "Not stated")
    unknown = sum(by["Not stated"].values()) if "Not stated" in by else 0
    return components.section("Models", f"<p>{_plural(named, 'model')} since the first run."
                              + (f" In {_plural(unknown, 'case')} the record does not say which one." if unknown else "") + "</p>" + table, id="models")


def _helpers_section(runs_desc: list[dict[str, Any]], last: int = 16) -> str:
    """What the four research agents brought back lately, and how often a
    helper did not return."""
    returns = [a for r in runs_desc for a in (r.get("sub_agents") or {}).values() if isinstance(a, dict)]
    stalled = sum(1 for a in returns if a.get("returned") is False)
    recent = [r for r in runs_desc if r.get("kind", "intel") == "intel" and r.get("sub_agents")][:last]
    rows = []
    for key in ("S1", "S2", "S3", "S4"):
        got = [a for a in ((r.get("sub_agents") or {}).get(key) for r in recent) if isinstance(a, dict) and a.get("returned") is not False]
        if got:
            used, given = (sum(_ops_count_sources(a.get(k)) for a in got) for k in ("sources_used", "sources_attempted"))
            rows.append([components.cell(_agent_cell(key)),
                         components.cell(f"{_median([a.get('items_returned') or 0 for a in got]):g}", cls="num", label="Reports"),
                         components.cell(f"{used} of {given}" if given else "", cls="num", label="Sources with news"),
                         components.cell(_took(_median([a.get("duration_seconds") or 0 for a in got])), cls="t", label="Took")])
    failures = sum(len(r.get("fetch_failures") or []) for r in runs_desc)
    if not returns:
        return components.section("Agents", components.empty("No helper is on record yet."), id="agents")
    text = (f"<p>{f'{stalled:,} of {len(returns):,}' if stalled else f'None of {len(returns):,}'} helpers did not come back{f' ({_share(stalled, len(returns))})' if stalled else ''}. "
            f"{_plural(failures, 'page')} could not be read in {_plural(len(runs_desc), 'run')}.</p>")
    return components.section("Agents", text + (components.table(
        ["Research agent", "Reports", "Sources with news", "Took"], rows, caption=f"The research agents in the last {len(recent)} runs")
        + f'<p class="small">The last {_plural(len(recent), "research run")}: reports and time are medians, sources are sums.</p>' if rows else ""), id="agents")


def _durations_body(runs_desc: list[dict[str, Any]]) -> str:
    timed = [(str(r.get("date") or "")[:10], int(r["duration_seconds"])) for r in runs_desc if r.get("duration_seconds")]
    if not timed:
        return components.empty("No run has a duration yet.")
    mid = _median([s for _d, s in timed])
    shown = list(reversed(timed[:60]))
    # A run that waited for days (a resumed audit) would flatten every other bar.
    usual = sorted(s for _d, s in shown)[int(len(shown) * .9)]
    top = max(1, math.ceil(usual * 1.25 / 3600)) * 3600
    cut = [(d, s) for d, s in shown if s > top]
    # The clock of a run also runs while it is stopped and waits to go on, so
    # more than a day is no working time.
    waited = [x for x in timed if x[1] > 24 * 3600]
    (long_d, long_s), short_s = max([x for x in timed if x not in waited] or timed, key=lambda x: x[1]), min(s for _d, s in timed)
    wait_words = (f" The clock also runs while a run is stopped and waits to go on: {_plural(len(waited), 'run')} show{'s' if len(waited) == 1 else ''} more than a day"
                  f"{f', at most {_took(max(s for _d, s in waited))}' if len(waited) < len(timed) else ''}.") if waited else ""
    chart = components.run_chart([s / 3600 for _d, s in shown], first=components.date_words(shown[0][0], year=False), last=components.date_words(shown[-1][0], year=False),
                                 what=f"Duration of the last {len(shown)} runs", top=top / 3600, top_label=f"{top // 3600} h",
                                 words=[_took(s) for _d, s in shown]) if len(shown) > 2 else ""
    cut_words = (f"{'One bar is' if len(cut) == 1 else f'{len(cut)} bars are'} cut off at the top. " if cut else "")
    return (f"<p>A run takes about <b>{_took(mid)}</b>, the median of {_plural(len(timed), 'run')}.</p>" + chart
            + f'<p class="small">{cut_words}The shortest run took {_took(short_s)}, the longest {_took(long_s)} on {components.date_words(long_d)}.{wait_words}</p>')


def _ops_render_source_health(source_health: dict[str, Any] | None, *, prefix: str = "", n_sources: int = 0) -> str:
    """What the last check of the sources found: how many it read, which it
    cannot judge, and one row for each source that has a problem. A healthy
    one has its page and no row here."""
    latest = (source_health or {}).get("latest") if isinstance(source_health, dict) else None
    if not latest:
        return components.empty("The sources have not been checked yet.")
    records = [r for r in latest.values() if isinstance(r, dict)]
    flagged = sorted((r for r in records if r.get("action") not in (None, "", "none")), key=lambda r: str(r.get("id")))
    outside = sorted(str(r.get("id", "?")) for r in records if r.get("content_verdict") == "webfetch-only")
    total = len(records)
    at = components.time_tag(source_health.get("last_updated"), clock=True) if components.parse_moment(source_health.get("last_updated")) else ""
    listed = f" The list has {n_sources} today." if n_sources and n_sources != total else ""
    out = f"<p>The last check read {_plural(total, 'source')}{f' on {at}' if at else ''}.{listed} "
    out += (f"{len(flagged)} {'has' if len(flagged) == 1 else 'have'} a problem.</p>" if flagged else "All of them work.</p>")
    words = {"needs-bridge": "Refuses the usual reader", "needs-demote": "Cannot be read", "needs-content-fix": "Answers without usable text",
             "stale-content": "Nothing new for too long"}
    means = {"needs-bridge": "It answers the first way of reading with a refusal. The agents need another way.",
             "needs-demote": "No way to read it works today. Until one does, its reports can be missing here.",
             "needs-content-fix": "The page opens, but no text comes with it. Until that changes, its reports can be missing here.",
             "stale-content": "It can be read, but its newest report is old. It may have moved or stopped."}
    rows = []
    for r in flagged:
        verdict = []
        if isinstance(r.get("content_alnum"), int) and r["content_alnum"]:
            verdict.append(f"{r['content_alnum']:,} characters read")
        if r.get("newest_item"):
            age = r.get("newest_item_age_days")
            verdict.append(f"newest report of {components.date_words(r['newest_item'])}" + (f", {_plural(age, 'day')} old" if isinstance(age, int) else ""))
        # `action_reason` is written for the agents. The reader gets what it means, and the answer of the server.
        if code := r.get("status_code") or next(iter(re.findall(r"\bHTTP (\d{3})\b", str(r.get("error") or ""))), ""):
            verdict.append(f"answered with HTTP {code}")
        rows.append([components.cell(_source_ref(str(r.get("id", "?")), prefix=prefix), sub_html=_escape({"active": "in use", "candidate": "on trial", "demoted": "no longer used"}.get(str(r.get("status")), ""))),
                     components.cell(_escape(words.get(str(r.get("action")), "Needs a look")), cls="warn", label="Problem"),
                     components.cell(_escape(means.get(str(r.get("action")), "The next audit looks at it.")), sub_html=_escape(", ".join(verdict)))])
    if rows:
        out += components.table(["Source", "Problem", "What it means"], rows, caption="Sources with a problem")
    if outside:
        out += components.closed_block(f"{_plural(len(outside), 'source')} that this check cannot judge", (
            "<p>The machine that checks cannot reach them. The research agents read them another way.</p>"
            + components.names([(_source_ref(i, prefix=prefix), "", "") for i in outside])))
    return out


def render_ops_page(
    runs: list[dict[str, Any]],
    sources: list[dict[str, Any]],
    *,
    prefix: str,
    site_url: str,
    cachebust: str,
    canonical: str,
    source_health: dict[str, Any] | None = None,
    day_pages: set[str] | None = None,
    entries_by_run: dict[str, list[dict[str, Any]]] | None = None,
    usage_by_run: dict[str, dict[str, Any]] | None = None,
    n_findings: int = 0,
) -> str:
    """/ops/: how the last runs went. The state on top, every run in one
    table, then time and cost, the checks, the agents, the models and the
    sources. Every number comes from the run records, the retrospectives and
    the check of the sources, all of them files of the repository. It names no
    time for the next run: the operator starts them at will. `n_findings` is
    the number of findings on the site."""
    runs_desc = sorted(runs, key=lambda r: str(r.get("started") or r.get("run_id") or ""), reverse=True)
    latest = runs_desc[0] if runs_desc else None
    health = [r for r in ((source_health or {}).get("latest") or {}).values() if isinstance(r, dict) and r.get("action") not in (None, "", "none")]
    # The sentence counts the two kinds of run that exist. The retired weekly
    # ones stand in the list with their name.
    active = [r for r in runs_desc if str(r.get("kind") or "intel") in content_model.ACTIVE_RUN_KINDS]
    published = [r.get("entries_published") or 0 for r in active if str(r.get("kind") or "intel") == "intel" and r.get("entries_published") is not None]
    facts: list[tuple[str, ...]] = []
    if latest:
        rid = str(latest.get("run_id") or "")
        when = components.time_tag(latest.get("started"), year=False, clock=True) or _escape(rid)
        facts.append(("Last run", f'<a href="{prefix}runs/{urllib.parse.quote(rid, safe="")}/">{when}</a>'))
        facts.append(("Its last check", _escape(run_check_words(latest)[0]), {"muted": ""}.get(run_check_words(latest)[1], run_check_words(latest)[1])))
        facts.append(("Open problems", f'<a href="#sources">{_plural(len(health), "source")}</a>', "warn") if health else ("Open problems", "None", "ok"))
        facts.append(("Published so far", _plural(n_findings, 'finding')))
        facts.append(("Changed so far", f"{sum(r.get('entries_updated') or 0 for r in runs_desc):,} times"))
    kinds = Counter(str(r.get("kind") or "intel") for r in active)
    split = cve_stream.and_list([_plural(kinds[k], one, many) for k, one, many in (
        ("intel", "research run", "research runs"), ("audit", "quality audit", "quality audits")) if kinds[k]])
    since = f" since {components.date_words(str(active[-1].get('date'))[:10])}" if active else ""
    log = (f"<p>{split}{since}. "
           f"A research run publishes {sum(published) / len(published):.1f} findings on average. The number behind the model is the version of the "
           f'<a href="{prefix}about/prompts/changelog/">instructions</a>.</p>' if published else "")
    body = components.page_head("Operations", "How the last runs went.", body=components.facts_block(facts) if facts else "")
    body += components.section("Runs", (log + _runs_by_month(runs_desc, prefix=prefix)) if runs_desc else components.empty("No run is on record yet."),
                               id="runs")
    if runs_desc:
        body += components.section("Time", _durations_body(runs_desc), id="time")
        review = f'<p><a href="{prefix}about/docs/measurements/2026-12-06-cost-review/">What makes a run dear, and what was done about it</a></p>' \
            if (ROOT / "docs/measurements/2026-12-06-cost-review.md").is_file() else ""
        body += components.section("Cost", render_ops_cost_table(runs_desc, usage_by_run or {}, prefix=prefix) + review, id="cost")
        body += _checks_section(runs_desc) + _helpers_section(runs_desc) + _models_section(runs_desc)
    body += components.section("Sources", _ops_render_source_health(source_health, prefix=prefix, n_sources=len(sources))
                               + f'<p><a href="{prefix}sources/">All sources</a></p>', id="sources")
    return base_template(
        title=head_title("Operations: runs, checks, cost and sources"),
        active_page="ops",
        description="How the last runs went: what each one published, how its checks ended, how long it took, what it cost, and which sources have a problem.",
        body=body, canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Operations", canonical)]},
    )


# === ONE RUN ============================================================

_DROP_RE = re.compile(r"^\s*[-*]\s+(?:\*\*)?borderline[- ]drops?(?:\*\*)?\s*:\s*(?:\*\*)?\s*(.+)$", re.I)


def run_left_out(body: str) -> tuple[list[str], str]:
    """(what the run left out, one text each, the rest of its notes). A line
    that belongs to an item by its indent stays with it."""
    drops: list[str] = []
    rest: list[str] = []
    open_item = False
    for line in body.splitlines():
        m = _DROP_RE.match(line)
        if m:
            drops.append(m.group(1).strip())
            open_item = True
        elif open_item and re.match(r"^\s{2,}\S", line) and not re.match(r"^\s*[-*]\s", line):
            drops[-1] += " " + line.strip()
        else:
            open_item = False
            rest.append(line)
    return drops, "\n".join(rest)


def _pass_counts(it: dict[str, Any]) -> list[int | None]:
    """Findings of one check on facts, on wording, and its advice. Old records
    have other names for the same three numbers."""
    out: list[int | None] = []
    for k in ("truth", "editorial", "advisory"):
        v = next((it[n] for n in (k, f"{k}_count", f"findings_{k}", f"{k}_findings") if it.get(n) is not None), None)
        out.append(len(v) if isinstance(v, list) else v if isinstance(v, int) else None)
    return out


def _run_checks(run: dict[str, Any], *, prefix: str, names: dict[str, str]) -> str:
    """How the findings of the run were checked: one row for each check, then
    what each of them found. `names` is the short name of each finding of the
    run by its id."""
    its = [i for i in ((run.get("verification") or {}).get("iterations") or []) if isinstance(i, dict)]
    words, _cls = run_check_words(run)
    dropped = run.get("entries_dropped_by_verification")
    took_out = f" The checks took out {_plural(dropped, 'finding')}." if isinstance(dropped, int) and dropped > 0 else ""
    out = f"<p>{_escape(words)}.{took_out}</p>"
    waiver = str((run.get("verification") or {}).get("confirmation_waived") or "").strip()
    if waiver:
        out += f"<p>Why no second check followed: {_soft(dedash(_clip_words(waiver, 300)))}</p>"
    if not its:
        n = run.get("verification_iterations")
        return out + (f"<p>{_plural(n, 'check')}. The record does not say what each one found.</p>" if isinstance(n, int) else "")
    rows, details = [], ""
    for i, it in enumerate(its):
        n = it.get("n") or it.get("iteration") or i + 1
        clean = str(it.get("verdict") or "").upper() == "CLEAN"
        verdict = "Clean" if clean else "Points to fix" if it.get("verdict") else "Not on record"
        counts = _pass_counts(it)
        rows.append([components.cell(f"Check {_escape(str(n))}"), components.cell(verdict, cls="ok" if clean else "", label="Result"),
                     *(components.cell("" if c is None else c, cls="num", label=w) for c, w in zip(counts, ("Facts", "Wording", "Advice"))),
                     components.cell(_escape(_model_words(it.get("model"), it.get("model_id"), run.get("harness"))), cls="t", label="Model"),
                     components.cell(_took(it.get("duration_seconds")), cls="num", label="Took")])
        found = [f for f in it.get("findings") or [] if isinstance(f, dict)]
        if not found:
            continue
        lines = []
        for f in found:
            code = str(f.get("code") or "")
            rule = _F_CODE_LABEL.get(code) or _words(f.get("category") or "").capitalize() or "Point"
            entry = str(f.get("entry") or "").removeprefix("entries/").removesuffix(".md")
            entry = _FOLDED_INTO.get(entry, entry)
            where = (f'<a href="{prefix}entries/{_escape(entry)}/">{_escape(names.get(entry) or "An earlier finding")}</a>' if content_model.ENTRY_ID_RE.match(entry) and _known(entry, _LINK_ENTRY_IDS)
                     else _escape(_clip_words(str(f.get("section") or f.get("item") or ""), 60)))
            url = str(f.get("url_or_quote") or "")
            if url.startswith(("http://", "https://")):
                where += (", " if where else "") + f'<a href="{_escape(_safe_url(url))}" target="_blank" rel="noopener noreferrer">{_escape(host_of(url) or "source")}</a>'
            fix = _soft(dedash(_clip_words(str(f.get("remediation_applied") or ""), 220)))
            outcome = {"deferred": "Left for later.", "residual-at-cap": "Still open.", "dropped-item": "The finding was left out.", "declined": "Declined."}.get(str(f.get("remediation_outcome") or ""), "")
            said = _clip_words(str(f.get("summary") or f.get("item") or ""), 240)
            lines.append([components.cell(_escape(rule), sub_html=where), components.cell(_soft(dedash(said))),
                          components.cell(" ".join(x for x in (fix, outcome) if x), label="Fix")])
        details += components.closed_block(f"Check {n}: {_plural(len(found), 'point')}", components.table(["Rule", "What it found", "Fix"], lines, caption=f"What check {n} found"))
    out += components.table(["Check", "Result", "Facts", "Wording", "Advice", "Model", "Took"], rows, caption="The checks of this run")
    if str(its[-1].get("verdict") or "").upper() == "NEEDS_FIXES" and not its[-1].get("findings"):
        details += "<p>The last check found points, and the record does not say which.</p>"
    return out + details


_HARNESS_WORDS = {"claude-code": "Claude Code", "opencode": "OpenCode"}


def _run_helpers(run: dict[str, Any]) -> str:
    """One row for each helper of the run."""
    def number(tele: dict[str, Any], name: str) -> int | None:
        try:
            return int(tele.get(name))
        except (TypeError, ValueError):
            return None
    rows = []
    recorded = {k: a for k, a in (run.get("sub_agents") or {}).items() if isinstance(a, dict)}
    for key, a in sorted(recorded.items(), key=lambda kv: (not re.match(r"S\d", str(kv[0])), str(kv[0]))):
        tele = a.get("telemetry") if isinstance(a.get("telemetry"), dict) else {}
        used, given = _ops_count_sources(a.get("sources_used")), _ops_count_sources(a.get("sources_attempted"))
        looked = [(number(tele, k), w) for k, w in (("webfetch_calls", "page"), ("bridge_fetches", "tool read"), ("urls_checked", "address"))]
        looks = [_plural(n, w, "addresses checked" if w == "address" else "") for n, w in looked if n]
        n_search = number(tele, "websearch_calls")
        if n_search:
            looks.insert(0, _plural(n_search, "search", "searches"))
        tokens = a.get("subagent_tokens") or sum(number(tele, k) or 0 for k in ("tokens_in", "tokens_out"))
        back = a.get("returned") is not False
        items = a.get("items_returned")
        rows.append([
            components.cell(_agent_cell(key)),
            components.cell(items if back and items is not None else "" if back else "Did not come back", cls="num" if back else "warn", label="Reports" if back else ""),
            components.cell(f"{used} of {given}" if given else used or "", cls="num", label="Sources with news"),
            components.cell(", ".join(looks), sub_html=f"{tokens:,} tokens" if isinstance(tokens, int) and tokens else "", label="Looked at" if looks else ""),
            components.cell(_escape(_model_words(a.get("model"), a.get("model_id"), run.get("harness"))), cls="t", label="Model"),
            components.cell(_took(a.get("duration_seconds") or tele.get("duration_seconds")), cls="t", label="Took")])
    ran_on = _model_words(run.get("model"), run.get("model_id"), run.get("harness"))
    harness = _clip_words(str(run.get("harness") or ""), 40)
    if harness:  # only a local run names its harness
        ran_on += f" in {_HARNESS_WORDS.get(harness, harness)}"
    main = f"<p>The main agent ran on {_escape(ran_on)}.</p>" if not ran_on.startswith("Not stated") else ""
    missing = [agent_words(k).lower() for k in ("S1", "S2", "S3", "S4") if k not in recorded] if run.get("kind", "intel") == "intel" and recorded else []
    out = main + (components.table(["Helper", "Reports", "Sources with news", "Looked at", "Model", "Took"], rows, caption="The helpers of this run")
                  if rows else components.empty("No helper is on record for this run."))
    if missing:
        out += f"<p>Not on record: {_escape(', '.join(missing))}.</p>"
    return out + _ops_render_bridge_uses(run.get("bridge_uses") or [])


def _ops_render_bridge_uses(uses: list[Any] | None) -> str:
    """What the run read through the page reader, as one closed line."""
    uses = [u for u in uses or [] if isinstance(u, dict)]
    if not uses:
        return ""
    plain = {"ok": "read", "empty-feed": "empty", "item-not-found": "not found"}
    outcomes = Counter(plain.get(str(u.get("outcome") or ""), "other") for u in uses)
    methods = Counter(" ".join(str(u.get("method") or "not named").split()[:2]) for u in uses)
    return components.closed_block(f"{_plural(len(uses), 'noted read')} through the page reader", (
        f"<p>{', '.join(f'{n} {w}' for w, n in outcomes.most_common())}.</p>"
        + components.names([(_soft_code(f"<code>{_escape(_clip_words(m, 80))}</code>"), "", _plural(n, "time")) for m, n in methods.most_common(8)])
        + (f"<p>{len(methods) - 8} more ways.</p>" if len(methods) > 8 else "")))


def _ops_render_fetch_failures(failures: list[Any], *, prefix: str) -> str:
    """One row for each page that the run needed and could not read."""
    rows = []
    for f in failures:
        if not isinstance(f, dict):
            continue
        sid = str(f.get("id") or f.get("source_id") or "")
        url = str(f.get("url_tried") or "")
        code = next((c for c in (f.get("status_code"), f.get("code"), f.get("status")) if c not in (None, "")), "")
        why = _failure_words(f.get("error_class"), code)
        said = str(f.get("error_message") or f.get("error") or f.get("note") or f.get("reason") or "")
        tried = [str(m) for m in f.get("attempted_methods") or [] if m] or ([str(f["fetch_method"])] if f.get("fetch_method") else [])
        link = f'<a href="{_escape(_safe_url(url))}" target="_blank" rel="noopener noreferrer">{_escape(host_of(url) or url[:60])}</a>' if url.startswith(("http://", "https://")) else ""
        named = sid and sid not in ("unregistered", "?") and (sid in _SOURCE_PAGE_IDS or not _SOURCE_PAGE_IDS)
        first = _source_ref(sid, prefix=prefix) if named else link or _escape(sid or "Not named")
        instead = re.sub(r"^none\b(?=.)", "nothing", str(f.get("mitigation_applied") or "").strip(), flags=re.I)
        instead = instead[:1].upper() + instead[1:]
        rows.append([components.cell(first, sub_html=[link if named else ""]),
                     components.cell(_escape(why) + (f" ({_escape(str(code))})" if re.fullmatch(r"[345]\d\d", str(code)) else ""), label="Why",
                                     sub_html=[_soft(dedash(_clip_words(said, 220))), _soft("tried " + ", then ".join(t.removeprefix("bridge:") for t in tried) if tried else "")]),
                     components.cell(_soft(dedash(_clip_words(instead, 220))) if instead and instead.lower() != "none" else "Nothing", label="Instead",
                                     sub_html="The run had the content from another place." if f.get("covered_anyway") is True else "")])
    return components.table(["Source", "Why", "What the run did instead"], rows, caption="Pages the run could not read") if rows else (
        components.empty("The run could read every page it needed."))


def _ops_render_run_sources_changed(run: dict[str, Any], *, prefix: str) -> str:
    """What the run changed in the list of sources. The counters of a fetch
    (last read, quiet, failed) stand in one closed line."""
    sc = [c for c in (run.get("sources_changed") or []) if isinstance(c, dict)]
    if not sc:
        return components.empty("The run changed nothing in the list of sources.")
    kinds = [_source_change_kind(c.get("change")) for c in sc]
    rows = []
    for c, k in zip(sc, kinds):
        if k == "fetch-state":
            continue
        text = ". ".join(x.rstrip(".") for x in (str(c.get("change") or "").strip(), str(c.get("reason") or "").strip()) if x and x.lower() != k)
        moved = f'from {c["from"]} to {c["to"]}' if c.get("from") and c.get("to") else f'to {c["to"]}' if c.get("to") else ""
        rows.append([components.cell(_source_ref(str(c.get("id", "?")), prefix=prefix)), components.cell(_SOURCE_CHANGE_WORDS.get(k, "Changed"), label="Change"),
                     components.cell(_soft(dedash(_clip_words(text[:1].upper() + text[1:], 300))), sub_html=_soft(_clip_words(moved, 160)))])
    counters = sorted({str(c.get("id", "?")) for c, k in zip(sc, kinds) if k == "fetch-state"})
    out = components.table(["Source", "Change", "What and why"], rows, caption="Changes to the list of sources") if rows else ""
    if counters:
        out += components.closed_block(f"When {_plural(len(counters), 'source')} last answered was noted",
                                       f"<p>{', '.join(_source_ref(i, prefix=prefix) for i in counters)}</p>")
    return out


def render_run_detail_page(
    run: dict[str, Any],
    palette: dict[str, str] | None = None,
    *,
    run_entries: list[dict[str, Any]],
    day_pages: set[str],
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
) -> str:
    """/runs/<run-id>/: what one run published and changed, what it left out
    and why, what it could not read, then how it was checked and who worked on
    it. `palette` is not used any more."""
    rid = str(run.get("run_id") or run.get("date") or "?")
    day = str(run.get("date") or "")
    kind = str(run.get("kind") or "intel")
    name = _run_name(run)
    started = components.parse_moment(run.get("started"))
    moment = components.date_words(run.get("started"), clock=True) if started else components.date_words(day) or day
    title = f"{name} of {moment}"

    new = [e for e in run_entries if str(e.get("run_id") or "") == rid]
    changed = [(e, r) for e in run_entries for r in [next((r for r in reversed(e.get("updates") or [])
               if isinstance(r, dict) and str(r.get("run_id") or "") == rid), None)] if r and str(e.get("run_id") or "") != rid]
    new.sort(key=lambda e: PRIORITY_RANK.get(_pri_of(e), 9))
    changed.sort(key=lambda x: PRIORITY_RANK.get(_pri_of(x[0]), 9))
    words, cls = run_check_words(run)
    online, on_cls = _PUBLISH_WORDS.get(str(run.get("publish_status") or ""), ("", ""))
    facts = [("New findings", str(run.get("entries_published") if run.get("entries_published") is not None else len(new))),
             ("Findings changed", str(run.get("entries_updated") if run.get("entries_updated") is not None else len(changed))),
             ("Last check", _escape(words), "" if cls == "muted" else cls)]
    if _took(run.get("duration_seconds")):
        facts.append(("Took", _took(run.get("duration_seconds"))))
    if isinstance(run.get("window_hours"), (int, float)):
        facts.append(("Looked back", f'{run["window_hours"]:g} hours'))
    if online:
        facts.append(("Seen online", online, on_cls))
    stood = str(run.get("stood_down") or "").strip()
    lead = {"audit": "What the audit read again, corrected and added.", "weekly": "What the summary of the week held."}.get(kind, "What it published, what it left out and why.")
    day_link = f'<p><a href="{prefix}daily/{_escape(day)}/">All findings of that day</a></p>' if day in day_pages else ""
    body = components.document_head(title, lead, margin=[_escape(name), f'<a href="{prefix}ops/">All runs</a>'], body=(
        (f"<p>It stopped before it began: {_escape(_words(stood))}.</p>" if stood else "") + components.facts_block(facts) + day_link))

    # What came out, what was left out and why, what could not be read, then the numbers.
    if new:
        body += components.section("New findings", "".join(finding_row(e, prefix=prefix, show_priority=True) for e in new), count=len(new), id="new")
    if changed:
        rows = "".join(components.small_row(
            # A record of a small repair has no place of its own on the page of the finding.
            href=f"{prefix}{entry_url_path(e)}" + ("" if r.get("internal") else f"#update-{r.get('at')}"), title=_entry_name(e), when=str(r.get("at") or ""),
            label=_update_type_label(str(r.get("type") or "update")).capitalize(),
            line=str(reader_view.change_of(r).get("line") or r.get("summary") or "")) for e, r in changed)
        body += components.section("Findings changed", f'<ul class="names">{rows}</ul>', count=len(changed), id="changed")
    if not new and not changed:
        body += components.section("New findings", components.empty(
            "Nothing new passed the checks in this run." if not run.get("entries_published") else "The findings of this run stand in others today."), id="new")

    def said(md: str, **more: Any) -> str:
        """Words of the run record. An agent sometimes set a whole sentence as
        code, and the dash of `dedash` is out of place there as well."""
        src, pfx = _run_repo_links(run, prefix)
        return re.sub(rf"\s*{_EM_DASH}\s*", ", ", doc_html(md, prefix=pfx, src_dir=src, site_url=site_url, **more))

    def notes_html(md: str) -> str:
        md = re.sub(r"\A\s*#+ Verification (?:&|and) coverage notes\s*\n", "", md)
        return components.document(said(md.strip(), heading_base=3, anchor_prefix=f"{slugify(rid)}-")) if md.strip() else ""
    drops, rest = run_left_out(str(run.get("body") or ""))
    notes = notes_html(rest)
    if drops:
        items = [re.sub(r"</?p>", "", said(d)) for d in drops]
        shown, more = items[:10], items[10:]
        listed = "<ul>{}</ul>".format
        left = components.document(listed("".join(f"<li>{x}</li>" for x in shown)))
        if more:
            left += components.closed_block(f"{len(more)} more", components.document(listed("".join(f"<li>{x}</li>" for x in more))))
        body += components.section("Left out, and why", left + (components.closed_block("Notes of the run, in its own words", notes) if notes else ""), id="notes", count=len(drops))
    else:
        body += components.section("Notes of the run", notes or components.empty("The run left no notes."), id="notes", note="In its own words.")
    failures = [f for f in run.get("fetch_failures") or [] if isinstance(f, dict)]
    body += components.section("Not read", _ops_render_fetch_failures(failures, prefix=prefix), id="gaps", count=len(failures) or None, data={"data-region": "sources"})
    body += components.section("Checks", _run_checks(run, prefix=prefix, names={str(e.get("id")): _short_entry_label(e) for e in run_entries}), id="telemetry")
    body += components.section("Agents", _run_helpers(run), id="agents")
    body += components.section("Sources changed", _ops_render_run_sources_changed(run, prefix=prefix), id="sources-changed", data={"data-region": "sources"})
    deep = str(run.get("deep_dive") or "")
    deep = _FOLDED_INTO.get(deep, deep)
    record = f"runs/{day}/{rid}.md"
    model_id = str(run.get("model_id") or "")
    body += components.section("Record", components.pairs([
        ("Run", _soft_code(f"<code>{_escape(rid)}</code>")), ("Kind", _escape(kind)),
        ("Started", components.time_tag(run.get("started"), clock=True) if started else ""),
        ("Ended", components.time_tag(run.get("completed"), clock=True) if components.parse_moment(run.get("completed")) else ""),
        ("Since the last run", f'{run["gap_hours"]:g} hours' if isinstance(run.get("gap_hours"), (int, float)) else ""),
        ("Model", _soft_code(f"<code>{_escape(model_id)}</code>") if model_id else ""),
        ("Instructions", _escape(str(run.get("prompt_version") or "").lstrip("v"))),
        ("Publication", _escape(dedash(str(run.get("publish_note") or ""))) or _escape(str(run.get("publish_status") or ""))),
        ("In depth", f'<a href="{prefix}entries/{_escape(deep)}/">{_escape(deep.split("/", 1)[-1])}</a>' if content_model.ENTRY_ID_RE.match(deep) and _known(deep, _LINK_ENTRY_IDS) else ""),
        ("File", f'<a href="{_escape(_repo_blob_url())}{_escape(record)}" target="_blank" rel="noopener noreferrer">The record in the repository</a>' if github_repo() else ""),
    ]), id="record", data={"data-region": "record"})
    pub = _plural(int(run.get("entries_published") or 0), "new finding")
    return base_template(
        title=head_title(title),
        active_page="ops",
        description=f"{title}: {pub}, {run.get('entries_updated') or 0} changed. What it left out and why, what it could not read, and how it was checked.",
        body=body, canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Operations", site_url + "ops/"), (title, canonical)]},
    )


# The kinds of a change to the list of sources, in the words of a run page.
_SOURCE_CHANGE_WORDS = {
    "added": "New", "promoted": "Now in use", "demoted": "No longer used", "recovered": "Works again", "fetch_method": "Read another way",
    "url": "New address", "reliability": "Rating", "recategorised": "Topic", "status": "State", "notes": "Note", "edit": "Changed",
    "fetch-state": "Last answer",
}

# `sources_changed[].change` is free text in the records ("last_successful_fetch
# set to 2026-12-07: its ExtendThemes post was used", "candidate added
# (reliability A, rss): ..."), so the panel files each under a kind by its
# opening words. About two thirds are fetch-state bookkeeping (the last
# successful fetch, the quiet and failure counters), which the panel folds
# into one line so the real edits stand out.
_SOURCE_CHANGE_KINDS = (
    (("promot", "candidate promoted"), "promoted"),
    (("demot",), "demoted"),
    (("recover",), "recovered"),
    (("last_successful_fetch", "consecutive_quiet_periods", "consecutive_fetch_failures",
      "consecutive_failures", "quiet counter", "failure counter", "bookkeeping",
      "fetch_failure", "successful fetch", "contributing run"), "fetch-state"),
    (("candidate added", "added", "new candidate", "new source", "registered",
      "discovery -> candidate"), "added"),
    (("fetch_method", "fetch-method", "health_cmd", "recipe"), "fetch_method"),
    (("rss_url", "url", "feed"), "url"),
    (("reliability",), "reliability"),
    (("category", "recategor", "content_scope"), "recategorised"),
    (("status",), "status"),
    (("note",), "notes"),
)


def _source_change_kind(change: Any) -> str:
    text = str(change or "").strip().lstrip("'\"> ").lower()
    if text in _SOURCE_CHANGE_WORDS:
        return text
    squeezed = text.replace(" ", "")
    if "candidate->active" in squeezed:
        return "promoted"
    if "->demoted" in squeezed:
        return "demoted"
    for prefixes, kind in _SOURCE_CHANGE_KINDS:
        if text.startswith(prefixes):
            return kind
    # a batch line ("20 essential and rotation sources were fetched ...:
    # last_successful_fetch -> ...") and the older counter spelling
    if (text[:1].isdigit() or text.startswith(("roughly", "about"))) and (
            "last_succ" in text or "quiet" in text):
        return "fetch-state"
    return "edit"


# Ids that get a /sources/<id>/ page this build (filled in main()). A run
# record can name a source id that never made it into sources.json (a
# one-off primary document); linking it would ship a 404.
_SOURCE_PAGE_IDS: set[str] = set()

# entry id -> the product entities its affected_products[] resolve to,
# filled once per build after the product alias index exists.
_ENTRY_PRODUCT_KEYS: dict[str, list[str]] = {}


def entry_match_keys(entry: dict[str, Any]) -> list[str]:
    """Every key an entry stands under: its entities[], the product entities
    its affected_products[] resolve to, and its CVE ids (a CVE entity page's
    key is the CVE id). The filter of /hunt/ searches them (`data-entities`),
    and what entities[] does not hold is the briefbook entry's
    `product_keys`."""
    return _unique([*(entry.get("entities") or []),
                    *_ENTRY_PRODUCT_KEYS.get(str(entry.get("id") or ""), []),
                    *entry_cve_ids(entry)])


CVE_INDEX_TITLE_CHARS = content_model.CVE_TITLE_CHARS


def _clip_words(text: str, limit: int) -> str:
    """Cut `text` at a word boundary within `limit` characters and mark the
    cut with an ellipsis; short text passes through unchanged."""
    text = " ".join(str(text or "").split())
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(",;:.- ") + "…"


def _source_ref(sid: str, *, prefix: str, inner_html: str | None = None,
                cls: str = "") -> str:
    """A link to the source's page when it has one, else the same label as
    plain text, so a run-record id outside sources.json never 404s."""
    label = inner_html if inner_html is not None else _escape(sid)
    cls_attr = f' class="{cls}"' if cls else ""
    if sid in _SOURCE_PAGE_IDS or not _SOURCE_PAGE_IDS:
        return (f'<a{cls_attr} href="{prefix}sources/{urllib.parse.quote(sid, safe="")}/">'
                f'{label}</a>')
    return f'<span{cls_attr} title="Not in the curated source list">{label}</span>'


# error-class → CSS-modifier mapping for the rich fetch_failures table.
# (the run-detail <select> and its _ops_run_picker_label were removed:
#  run selection is the Run log table itself — each row's run id links to
#  /runs/<run-id>/.)


# === RSS BUILDERS ======================================================

def _cdata_safe(s: str) -> str:
    """Make `s` safe to embed inside `<![CDATA[ … ]]>`. The current
    Markdown renderer always HTML-escapes `>` (so `]]>` never appears
    organically in rendered output), but defence-in-depth: split a literal
    `]]>` across two CDATA sections so a future renderer change cannot
    silently allow a CDATA-break injection that would let attacker XML
    leak into the RSS feed body."""
    return s.replace("]]>", "]]]]><![CDATA[>")


_DOCTYPE_RE = re.compile(r"<!\s*DOCTYPE\b", re.IGNORECASE)
_ENTITY_DECL_RE = re.compile(r"<!\s*ENTITY\b", re.IGNORECASE)


def _xml_validate(content: str) -> list[str]:
    """Sanity-parse the build's own RSS output. The input is XML the build
    generated from already-escaped data, but the parser is configured
    defensively so any future change that pipes untrusted XML through this
    function cannot trigger XXE / billion-laughs.

    Defense layers:
      1. Refuse any document that contains a `<!DOCTYPE …>` or `<!ENTITY
         …>` declaration. The build's own RSS feeds never declare a
         DOCTYPE, so this is a no-cost rejection that blocks both
         billion-laughs (which requires nested entity declarations) and
         classic XXE (which requires a DOCTYPE).
      2. Use stdlib `xml.etree.ElementTree.fromstring` for well-formedness
         parsing. Python 3.7.1+ stdlib does not load external DTDs by
         default; combined with rule (1), no external entity reference
         can be triggered.
    """
    if _DOCTYPE_RE.search(content) or _ENTITY_DECL_RE.search(content):
        return ["refused: DOCTYPE / ENTITY declarations not permitted in feed XML"]
    # The pre-filter above blocks DOCTYPE and ENTITY declarations, so the
    # parse below cannot trigger XXE or billion-laughs. Bandit's B314
    # rule warns about ET.fromstring on untrusted input; the input here
    # is sanitised, so we suppress the warning.
    try:
        ET.fromstring(content)  # nosec B314
        return []
    except ET.ParseError as e:
        return [str(e)]


def _channel_rss(
    *,
    title: str,
    link: str,
    self_link: str,
    description: str,
    last_build: str,
    items_xml: str,
) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<rss version="2.0" '
        'xmlns:atom="http://www.w3.org/2005/Atom" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" '
        'xmlns:content="http://purl.org/rss/1.0/modules/content/">'
        '<channel>'
        f'<title>{_escape(title)}</title>'
        f'<link>{_escape(link)}</link>'
        f'<atom:link href="{_escape(self_link)}" rel="self" type="application/rss+xml"/>'
        f'<description>{_escape(description)}</description>'
        '<language>en</language>'
        f'<lastBuildDate>{last_build}</lastBuildDate>'
        f'{items_xml}'
        '</channel></rss>'
    )


# === SECTOR-SPECIFIC RSS FEED SLICES ======================
#
# One feed per audience sector. Each is a filtered slice of build_items_feed
# (per-H3 entries) where the item's footer Sector / Tags carry the relevant
# value. Subscribers filter at the feed layer instead of trying to parse the
# brief. The slice set lives ONLY in config/branding.yaml
# `feeds.sector_slices` (no in-code default, no fallback).
#
# (sector_filename, [accept_sectors], [accept_tags], title_suffix, description)
SECTOR_FEED_SLICES: list[tuple[str, tuple[str, ...], tuple[str, ...], str, str]] = (
    branding_config.sector_feed_slices(BRANDING)
)

FEEDS_PAGE_DESCRIPTION = "Follow the findings in a feed reader, a SIEM or a threat intelligence platform: RSS, STIX 2.1, MISP, JSON and CSV, without a login."


# === FEED BUILDERS (v3) ================================================


def _day_pub_ts(day_entries: list[dict[str, Any]]) -> datetime:
    """A day page's publish moment = the newest discovered_at among its
    entries (deterministic; true discovery latency, not commit time)."""
    best = datetime(2000, 1, 1, tzinfo=timezone.utc)
    for e in day_entries:
        ts = parse_ts(e.get("discovered_at"))
        if ts and ts > best:
            best = ts
    return best


def build_daily_feed(
    days: dict[str, list[dict[str, Any]]],
    runs_by_day: dict[str, list[dict[str, Any]]],
    *,
    site_url: str,
    ref_ts: datetime,
    updates_by_day: dict[str, list[dict[str, Any]]] | None = None,
) -> tuple[str, datetime]:
    """feed.xml · one item per DAY page: title `CTI Daily Brief · <date>`,
    description = the day's TL;DR bullets, content = the day page's body
    HTML (incl. § Updates to Prior Coverage from `updates_by_day`). Last
    FEED_DAILY_MAX COMPLETED days: the still-rolling UTC day of `ref_ts`
    has no day page yet (the live brief serves it), so an item for it would
    link a 404 and change under the reader until the day completes."""
    items_xml: list[str] = []
    most_recent = datetime.fromtimestamp(0, tz=timezone.utc)
    today = ref_ts.strftime("%Y-%m-%d")
    completed = [d for d in days.keys() if d < today]
    for day in sorted(completed, reverse=True)[:FEED_DAILY_MAX]:
        day_entries = sorted(days[day], key=entry_sort_key)
        url = f"{site_url}daily/{day}/"
        by_id = {e["id"]: e for e in day_entries}
        day_updated = (updates_by_day or {}).get(day, [])
        body_html = render_brief_sections(
            day_entries, runs_by_day.get(day, []),
            prefix=site_url, base_url=url, entries_by_id=by_id,
            updated_entries=day_updated, updates_day=day,
            action_entries=day_task_entries(day_entries, day_updated, day),
        )
        tldr = select_tldr_entries(day_entries)
        desc_html = render_tldr_bullets(tldr, prefix=site_url)
        cve_ids = sorted({c for e in day_entries for c in entry_cve_ids(e)})
        cats = "".join(f"<category>{_escape(c)}</category>" for c in cve_ids[:8])
        pub = _day_pub_ts(day_entries)
        items_xml.append(
            "<item>"
            f"<title>{_escape(f'CTI Daily Brief · {day}')}</title>"
            f"<link>{_escape(url)}</link>"
            f'<guid isPermaLink="true">{_escape(url)}</guid>'
            f"<pubDate>{rfc822(pub)}</pubDate>"
            f"<dc:date>{_escape(pub.strftime('%Y-%m-%dT%H:%M:%SZ'))}</dc:date>"
            f"{cats}"
            f"<description><![CDATA[{_cdata_safe(desc_html)}]]></description>"
            f"<content:encoded><![CDATA[{_cdata_safe(body_html)}]]></content:encoded>"
            "</item>"
        )
        if pub > most_recent:
            most_recent = pub
    feed = _channel_rss(
        title=f"{SITE_NAME} · Daily ({TAGLINE})",
        link=site_url,
        self_link=site_url + "feed.xml",
        description=FEED_DAILY_DESCRIPTION,
        last_build=rfc822(most_recent if items_xml else ref_ts),
        items_xml="".join(items_xml),
    )
    return feed, most_recent


def _feed_priority(entry: dict[str, Any]) -> list[str]:
    """The priority as a feed category ("priority:critical"), first in the
    item so the cap on categories never drops it. The prefix keeps it apart
    from tags. It is not in the title: chat and ticket readers match on
    titles, and a changed priority would show an old item as a new one."""
    return [f"priority:{_pri_of(entry)}"]


def _entry_feed_item(entry: dict[str, Any], *, site_url: str,
                     entries_by_id: dict[str, dict[str, Any]] | None = None) -> str:
    """One RSS <item> for an entry: title = headline, description =
    summary, content = the entry card plus its Exposure, Detection, Triage
    and Defender takeaway lines (a reader in a feed client works the item
    without opening the site), pubDate = discovered_at, categories =
    priority + tags + regions + CVE status + CVE ids, each once."""
    url = site_url + entry_url_path(entry)
    ts = parse_ts(entry.get("discovered_at")) or datetime(2000, 1, 1, tzinfo=timezone.utc)
    body_html = (
        render_entry_card(entry, prefix=site_url, base_url=url,
                          entries_by_id=entries_by_id)
        + _feed_guidance_html(entry, site_url)
    )
    cat_parts = _unique(
        _feed_priority(entry)
        + list(entry.get("tags") or [])
        + list(entry.get("regions") or [])
        + entry_cve_status_union(entry)
        + entry_cve_ids(entry)
    )
    cats = "".join(f"<category>{_escape(c)}</category>" for c in cat_parts[:16])
    desc_html = f"<p>{_inline_text(entry.get('summary') or '')}</p>"
    return (
        "<item>"
        f"<title>{_escape(entry.get('headline') or entry.get('title') or entry['id'])}</title>"
        f"<link>{_escape(url)}</link>"
        f'<guid isPermaLink="true">{_escape(url)}</guid>'
        f"<pubDate>{rfc822(ts)}</pubDate>"
        f"<dc:date>{_escape(entry.get('discovered_at') or '')}</dc:date>"
        f"{cats}"
        f"<description><![CDATA[{_cdata_safe(desc_html)}]]></description>"
        f"<content:encoded><![CDATA[{_cdata_safe(body_html)}]]></content:encoded>"
        "</item>"
    )


def entry_feed_warnings(entry: dict[str, Any], *, site_url: str = "https://x.example/") -> list[str]:
    """The feed rows of site/build_stops.py (`feed-emphasis`, `feed-link`)
    that the feed items of one entry hit, as the build would write them if
    the entry stood alone: its item of the item feed, the item of each
    changelog record a reader sees, the body of the day it was found on and
    of each day it changed on (the daily feed). [] is a clean entry.

    The self check asks the same rows of the same content, feed file by feed
    file, and warns. This function asks them of one entry before it is
    published, so the gate can refuse what would make the build warn. `entry`
    is an entry as `content_model` loads it."""
    e = normalise_entry_text(entry)
    by_id, url = {e["id"]: e}, site_url + entry_url_path(e)
    records = reader_view.visible_updates(e)
    found = str(e.get("discovered_at") or "")[:10]
    days = [render_brief_sections([e], [], prefix=site_url, base_url=url, entries_by_id=by_id, updated_entries=[e],
                                  updates_day=found, action_entries=[e])]
    days += [render_brief_sections([], [], prefix=site_url, base_url=url, entries_by_id=by_id, updated_entries=[e],
                                   updates_day=d, action_entries=day_task_entries([], [e], d))
             for d in sorted({str(r.get("at") or "")[:10] for r in records} - {found})]
    xml = (_entry_feed_item(e, site_url=site_url, entries_by_id=by_id)
           + "".join(_update_feed_item(e, r, site_url=site_url) for r in records)
           + "".join(f"<content:encoded><![CDATA[{_cdata_safe(b)}]]></content:encoded>" for b in days))
    return [name for name in ("feed-emphasis", "feed-link")
            if any(build_stops.stop(name).hits(text) for text in build_stops.feed_prose(xml))]


def _unique(values: list[Any]) -> list[str]:
    """Values as strings, first occurrence kept, order preserved."""
    seen: set[str] = set()
    out: list[str] = []
    for v in values:
        k = str(v)
        if k and k not in seen:
            seen.add(k)
            out.append(k)
    return out


_FEED_GUIDANCE = (("exposure", "Exposure"), ("detection", "Detection"),
                  ("triage", "Triage"), ("takeaway", "Defender takeaway"))


def _labelled_md(label: str, text: str) -> str:
    """A labelled line as Markdown. A text that opens with a list has its
    label on a line of its own: on the line of the label its first item would
    be no item, and the list would begin with the second."""
    return f"**{label}:**{chr(10) * 2 if reader_view.wb.LIST_ITEM_RE.match(text) else ' '}{text}"


def _feed_guidance_html(entry: dict[str, Any], site_url: str) -> str:
    """The entry's labelled guidance lines as plain HTML for a feed client
    (no site CSS there): a bold label opens each run, as in the entry."""
    ins = entry_insights(entry)
    rl = _entry_repo_links(entry, site_url)
    url = site_url + entry_url_path(entry)
    # The card stands above these lines in the item and holds each block of
    # detection code once, with the line that says what it is. So the
    # Detection part of an entry in the list form names its signs here and
    # does not show the code a second time (`strip_code` of the gate's parser).
    listed = bool(reader_view.detection_runs(entry))
    parts = [render_markdown(_labelled_md(label, reader_view.wb.strip_code(ins[kind]) if listed and kind == "detection" else ins[kind]),
                             base_url=url, repo_links=rl, code_lines=True)
             for kind, label in _FEED_GUIDANCE if ins.get(kind)]
    return f'<div class="feed-guidance">{"".join(parts)}</div>' if parts else ""


def _update_feed_item(entry: dict[str, Any], record: dict[str, Any], *,
                      site_url: str) -> str:
    """One RSS <item> per changelog record (docs/pipeline.md § Entry
    lifecycle): guid `<entry url>#update-<at>` (not a permalink), pubDate =
    the record's `at`, title prefixed by the record type, description =
    the record's summary, content = the styled update block + a link to
    the living entry."""
    url = site_url + entry_url_path(entry)
    at = str(record.get("at") or "")
    ts = parse_ts(at) or datetime(2000, 1, 1, tzinfo=timezone.utc)
    rtype = str(record.get("type") or "update")
    section = update_sections_by_at(entry).get(at)
    ch = reader_view.change_of(record)
    opening = f"<p><strong>{_escape(ch['label'])}:</strong> {_escape(ch['line'])}</p>" if ch["returns"] else ""
    body_html = opening + render_update_block(entry, record, section, prefix=site_url, base_url=url,
                                              with_summary=True, entry_link=True)
    cat_parts = _unique(_feed_priority(entry) + ["update", rtype] + list(entry.get("tags") or []) + entry_cve_ids(entry))
    cats = "".join(f"<category>{_escape(c)}</category>" for c in cat_parts[:16])
    desc_html = opening + f"<p>{_inline_text(str(record.get('summary') or ''))}</p>"
    headline = entry.get("headline") or entry.get("title") or entry["id"]
    return (
        "<item>"
        f"<title>{_escape(_update_type_label(rtype))}: {_escape(str(headline))}</title>"
        f"<link>{_escape(url)}#update-{_escape(at)}</link>"
        f'<guid isPermaLink="false">{_escape(url)}#update-{_escape(at)}</guid>'
        f"<pubDate>{rfc822(ts)}</pubDate>"
        f"<dc:date>{_escape(at)}</dc:date>"
        f"{cats}"
        f"<description><![CDATA[{_cdata_safe(desc_html)}]]></description>"
        f"<content:encoded><![CDATA[{_cdata_safe(body_html)}]]></content:encoded>"
        "</item>"
    )


def _feed_items_for(entries: list[dict[str, Any]], *, site_url: str,
                    entries_by_id: dict[str, dict[str, Any]] | None,
                    cap: int) -> tuple[list[str], datetime]:
    """Entry items + one item per changelog record, ordered by their own
    timestamp (newest first), capped to `cap` combined. Returns the XML
    fragments and the newest timestamp."""
    stamped: list[tuple[str, str, int, dict[str, Any], dict[str, Any] | None]] = []
    for e in entries:
        stamped.append((str(e.get("discovered_at") or ""), e["id"], 0, e, None))
        for rec in visible_updates(e):
            if rec.get("at"):
                stamped.append((str(rec["at"]), e["id"], 1, e, rec))
    stamped.sort(key=lambda t: (t[0], t[1], t[2]), reverse=True)
    picked = stamped[:cap]
    items = [
        _update_feed_item(e, rec, site_url=site_url) if rec is not None
        else _entry_feed_item(e, site_url=site_url, entries_by_id=entries_by_id)
        for _ts, _id, _k, e, rec in picked
    ]
    most_recent = datetime.fromtimestamp(0, tz=timezone.utc)
    for t, *_rest in picked:
        ts = parse_ts(t)
        if ts and ts > most_recent:
            most_recent = ts
    return items, most_recent


def build_items_feed(
    entries: list[dict[str, Any]],
    *,
    site_url: str,
    ref_ts: datetime,
) -> tuple[str, datetime]:
    """feed-items.xml · one item per ENTRY (pubDate = discovered_at, true
    discovery latency) plus one item per changelog record (pubDate = the
    record's at), newest first, FEED_ITEMS_MAX combined."""
    by_id = {e["id"]: e for e in entries}
    items_xml, most_recent = _feed_items_for(entries, site_url=site_url,
                                             entries_by_id=by_id, cap=FEED_ITEMS_MAX)
    feed = _channel_rss(
        title=f"{SITE_NAME} · Per item",
        link=site_url,
        self_link=site_url + "feed-items.xml",
        description=FEED_ITEMS_DESCRIPTION,
        last_build=rfc822(most_recent if items_xml else ref_ts),
        items_xml="".join(items_xml),
    )
    return feed, most_recent


def build_sector_feeds(
    entries: list[dict[str, Any]],
    *,
    site_url: str,
    ref_ts: datetime,
) -> list[tuple[str, str, datetime]]:
    """The 8 sector slices · the per-entry feed (entry items + one item per
    changelog record) filtered on entry sectors / tags (SECTOR_FEED_SLICES,
    branding-overridable). Returns `[(filename, xml, most_recent_ts), …]`."""
    by_id = {e["id"]: e for e in entries}
    out: list[tuple[str, str, datetime]] = []
    for fname, accept_sectors, accept_tags, title_suffix, description in SECTOR_FEED_SLICES:
        accept_sectors_set = set(accept_sectors)
        accept_tags_set = set(accept_tags)
        candidates = [
            e for e in entries
            if (set(e.get("sectors") or []) & accept_sectors_set)
            or (set(e.get("tags") or []) & accept_tags_set)
        ]
        items_xml, most_recent = _feed_items_for(candidates, site_url=site_url,
                                                 entries_by_id=by_id, cap=FEED_ITEMS_MAX)
        feed = _channel_rss(
            title=f"{SITE_NAME} · {title_suffix}",
            link=site_url,
            self_link=site_url + fname,
            description=description,
            last_build=rfc822(most_recent if items_xml else ref_ts),
            items_xml="".join(items_xml),
        )
        out.append((fname, feed, most_recent))
    return out


# The on-shift slice: what the team acts on today, nothing it only reads.
SIGNAL_FEED = (
    "feed-signal.xml",
    "High signal · critical, high and exploited findings",
    "Entries rated critical or high, or naming a CVE that is exploited or in CISA's KEV, "
    "and every update to one, newest first, last 50. The slice an on-shift team pipes into "
    "its chat or ticket queue. Routine and notable findings without exploitation stay out. "
    "The first category of an item is its priority, such as priority:critical.",
)
_SIGNAL_PRIORITIES = frozenset({"critical", "high"})
_SIGNAL_STATUSES = frozenset({"exploited", "cisa-kev"})


def entry_is_signal(entry: dict[str, Any]) -> bool:
    """Critical or high, or a CVE that is exploited or KEV-listed."""
    return (str(entry.get("priority") or "") in _SIGNAL_PRIORITIES
            or bool(set(entry_cve_status_union(entry)) & _SIGNAL_STATUSES))


def build_signal_feed(
    entries: list[dict[str, Any]],
    *,
    site_url: str,
    ref_ts: datetime,
) -> tuple[str, str, datetime]:
    """feed-signal.xml · the per-entry feed filtered to `entry_is_signal`.
    Returns `(filename, xml, most_recent_ts)`, the shape of a sector slice."""
    fname, title, description = SIGNAL_FEED
    by_id = {e["id"]: e for e in entries}
    items_xml, most_recent = _feed_items_for([e for e in entries if entry_is_signal(e)],
                                             site_url=site_url, entries_by_id=by_id,
                                             cap=FEED_ITEMS_MAX)
    feed = _channel_rss(
        title=f"{SITE_NAME} · High signal",
        link=site_url,
        self_link=site_url + fname,
        description=description,
        last_build=rfc822(most_recent if items_xml else ref_ts),
        items_xml="".join(items_xml),
    )
    return fname, feed, most_recent

# === STIX 2.1 EXPORT ====================================================
#
# /stix/ — machine-readable STIX 2.1 bundle endpoints, consumed on a pull
# model exactly like the RSS feeds (compiler: the sibling stix_model
# module; every object id is deterministic, so re-ingestion is
# idempotent). GitHub Pages cannot serve the TAXII 2.1 media type,
# X-TAXII-* headers or query filtering the spec MUSTs (operator decision
# 2026-08-29: bundle URLs only, no TAXII-shaped surface) — consumers poll
# the bundle URLs (a threat intelligence platform: an import job or feed
# ingestion; anything else: HTTP GET + any STIX 2.1 tooling).


def write_stix_outputs(
    entries: list[dict[str, Any]],
    registry: dict[str, Any],
    cves_raw: dict[str, Any],
    *,
    site_url: str,
    ref: datetime,
) -> tuple[dict[str, Any], list[tuple[str, str, str, int]]]:
    """Compile the store to STIX 2.1 and write the /stix/ endpoints:

        stix/bundle.json            full corpus
        stix/recent.json            activity in the briefbook window, ref-closed
        stix/entities.json          the core entity graph (SDOs + SROs)
        stix/sector-<slug>.json     one per sector feed slice, ref-closed
        stix/extension-schema.json  JSON Schema behind the extension-definition
        <entry permalink>stix.json  one per entry, its report ref-closed

    Returns (counts, page rows for render_feeds_page). Windowed/filtered bundles ship the reference
    closure of their reports — a bundle never carries a dangling ref."""
    ns = stix_model.make_namespace(DEFAULT_SITE_URL, STIX_SETTINGS["id_namespace"])
    compiled = stix_model.compile_stix(
        entries, registry,
        cves_seen_records=cves_raw.get("cves") or [],
        attack_dataset=ATTACK or None,
        ns=ns,
        publisher_name=STIX_SETTINGS["publisher_name"],
        site_url=site_url,
        extension_schema_url=site_url + "stix/extension-schema.json",
        guidance_of=_alert_guidance, address_of=_entity_url,
    )
    objects = compiled["objects"]
    anchor_ids = set(compiled["anchor_ids"])
    report_ids = compiled["report_ids"]

    rows: list[tuple[str, str, str, int]] = []

    def _emit(fname: str, title: str, desc: str, doc: dict, n_objects: int) -> None:
        text = stix_model.serialize(doc)
        atomic_write_text(OUT / "stix" / fname, text)
        rows.append((fname, title, desc, n_objects))

    def _closure_bundle(name: str, seed_report_ids: set[str]) -> tuple[dict, int]:
        closure = stix_model.reference_closure(objects, seed_report_ids | anchor_ids)
        objs = [objects[i] for i in sorted(closure)]
        return stix_model.make_bundle(ns, name, objs), len(objs)

    all_objs = list(objects.values())
    _emit(
        "bundle.json", "Everything",
        "Every finding with its CVEs, names, techniques, connections and corrections. For the first import.",
        stix_model.make_bundle(ns, "all", all_objs), len(all_objs),
    )

    cutoff = (ref - timedelta(days=BRIEFBOOK_WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    recent_ids = {
        report_ids[e["id"]] for e in entries
        # An entry that lost its caveat has to reach a platform that polls this file.
        if max(content_model.entry_activity_ts(e) or "", str(e.get("legacy_reviewed_at") or "")) >= cutoff
    }
    bundle, n = _closure_bundle("recent", recent_ids)
    _emit(
        "recent.json", f"The last {BRIEFBOOK_WINDOW_DAYS} days",
        "Every finding that is new or changed, with everything it names. The one to read regularly.",
        bundle, n,
    )

    # The core entity graph: SDO types without object_refs (their citing
    # reports would otherwise cascade the whole corpus in) + the SROs
    # connecting them. trend/policy/report registry entities travel in the
    # full and windowed bundles instead.
    graph_ids = {
        oid for oid, o in objects.items()
        if o["type"] in ("intrusion-set", "campaign", "malware", "tool", "incident")
    }
    graph_ids |= {
        oid for oid, o in objects.items()
        if o["type"] == "relationship"
        and o["source_ref"] in graph_ids and o["target_ref"] in graph_ids
    }
    graph_objs = [objects[i] for i in sorted(graph_ids | anchor_ids)]
    _emit(
        "entities.json", "Names and connections",
        "Actors, campaigns, malware, tools and incidents, and which source connects them. Without the findings.",
        stix_model.make_bundle(ns, "entities", graph_objs), len(graph_objs),
    )

    for fname, accept_sectors, accept_tags, title_suffix, description in SECTOR_FEED_SLICES:
        slug = fname[len("feed-"):-len(".xml")] if fname.startswith("feed-") else fname
        accept_sectors_set, accept_tags_set = set(accept_sectors), set(accept_tags)
        seed = {
            report_ids[e["id"]] for e in entries
            if (set(e.get("sectors") or []) & accept_sectors_set)
            or (set(e.get("tags") or []) & accept_tags_set)
        }
        bundle, n = _closure_bundle(f"sector:{slug}", seed)
        _emit(f"sector-{slug}.json", title_suffix,
              _escape(description), bundle, n)

    schema_doc = stix_model.extension_schema(
        stix_model.sid(ns, "extension-definition", "extension-definition:entry-metadata")
    )
    text = json.dumps(schema_doc, indent=2, sort_keys=True)
    atomic_write_text(OUT / "stix" / "extension-schema.json", text)

    # One finding as its own bundle beside its permalink (stix.json): the
    # entry's report and its reference closure, for a manual import into a
    # TIP.
    n_entry_bundles = 0
    for e in entries:
        rep_id = report_ids.get(e["id"])
        if not rep_id:
            continue
        bundle, _n = _closure_bundle(f"entry:{e['id']}", {rep_id})
        atomic_write_text(OUT / entry_url_path(e) / "stix.json",
                          stix_model.serialize(bundle))
        n_entry_bundles += 1

    counts = {
        "stix_objects": len(objects),
        "stix_files": len(rows) + 1,  # and the schema
        "stix_entry_bundles": n_entry_bundles,
    }
    return counts, rows


def write_misp_feed(
    entries: list[dict[str, Any]],
    registry: dict[str, Any],
    *,
    site_url: str,
) -> dict[str, int]:
    """Write the static MISP feed under /misp/ (site/misp_model.py): one
    event per entry, manifest.json and hashes.csv. A MISP instance adds it
    as a feed of format "MISP Feed" with the URL <site>/misp/. Event uuids
    are the uuid part of the entry's STIX report id. Returns the counts."""
    ns = stix_model.make_namespace(DEFAULT_SITE_URL, STIX_SETTINGS["id_namespace"])
    techniques = (ATTACK or {}).get("techniques") or {}
    technique_names = {tid: str(rec.get("name") or "") for tid, rec in techniques.items()
                       if isinstance(rec, dict)}

    def _event_uuid(e: dict) -> str:
        return stix_model.sid(ns, "report", f"entry:{e['id']}").split("--", 1)[1]

    def _cve_ids(e: dict) -> list[str]:
        seen: list[str] = []
        for c in e.get("cves") or []:
            if isinstance(c, dict) and c.get("id") and str(c["id"]) not in seen:
                seen.append(str(c["id"]))
        return seen

    def _entity_tags(e: dict) -> list[str]:
        out: list[str] = []
        for key in e.get("entities") or []:
            canon = content_model.resolve_entity_key(registry, str(key))
            rec = registry.get(canon)
            if not isinstance(rec, dict) or rec.get("merged_into"):
                continue
            etype = str(rec.get("type") or "")
            if etype in misp_model.ENTITY_TAG_TYPES and rec.get("name"):
                out.append(f'ctipilot:{etype}={misp_model.quoted(str(rec["name"]))}')
        return sorted(set(out))

    files = misp_model.feed_files(
        entries,
        event_uuid_of=_event_uuid,
        org={"name": STIX_SETTINGS["publisher_name"],
             "uuid": str(uuid.uuid5(ns, "misp-org"))},
        permalink_of=lambda e: site_url + entry_url_path(e),
        cve_ids_of=_cve_ids,
        technique_ids_of=lambda e: [t for t in content_model.entry_technique_ids(e, techniques)
                                    if t in technique_names],
        technique_names=technique_names,
        entity_tags_of=_entity_tags,
        guidance_of=_alert_guidance,
    )
    out_dir = OUT / "misp"
    out_dir.mkdir(parents=True, exist_ok=True)
    for stale in out_dir.glob("*.json"):
        if stale.name not in files:
            stale.unlink()
    for name, text in files.items():
        atomic_write_text(out_dir / name, text)
    return {"misp_events": len(files) - 2}


def _fill_weekly_timeline(buckets: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Take a sparse `[(YYYY-Www, count)]` list and fill in zero counts
    for every ISO week between min and max so the sparkline shows the
    coverage rhythm rather than a single dot. If only one bucket
    exists, return it as-is · the sparkline helper handles that.
    (Calendar-week bucketing for /trends/ and entity sparklines — nothing
    to do with the retired weekly routine.)"""
    if len(buckets) < 2:
        return buckets
    from datetime import date as _date, timedelta as _td

    def parse_wk(s: str) -> _date | None:
        m = re.match(r"^(\d{4})-W(\d{2})$", s)
        if not m:
            return None
        try:
            return _date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1)
        except (ValueError, OverflowError):
            return None

    by_label = dict(buckets)
    starts = [parse_wk(lbl) for lbl, _ in buckets]
    starts = [s for s in starts if s]
    if len(starts) < 2:
        return buckets
    cur, end = min(starts), max(starts)
    out: list[tuple[str, int]] = []
    while cur <= end:
        iso_year, iso_week, _ = cur.isocalendar()
        lbl = f"{iso_year}-W{iso_week:02d}"
        out.append((lbl, by_label.get(lbl, 0)))
        cur += _td(days=7)
    return out


def _entity_url(key: str, *, prefix: str = "") -> str:
    """The address of a name: its page, or where a name without one stands
    (`entity_elsewhere`). Every link to a name asks here."""
    return prefix + (_ENTITY_ELSEWHERE.get(key) or f"entities/{urllib.parse.quote(key, safe='')}/")


def render_entities_index_page(
    entities: list[dict[str, Any]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
) -> str:
    """/entities/ · every actor, malware, product and other name with a finding
    in one table, the newest first, with a search and the types as chips. A
    CVE has its own list. A name without a finding stands in a closed block
    under the table with an anchor for the links to it. A merged
    record gives its names to its survivor's search."""
    by_key = {str(e["key"]): e for e in entities}
    also: dict[str, list[str]] = defaultdict(list)
    for e in entities:
        if e.get("merged_into"):
            also[str(e["merged_into"])] += [str(e["key"]), str(e.get("title") or ""), *map(str, e.get("aliases") or [])]
    names = [e for e in entities if not e.get("merged_into") and e.get("type") != "cve"]
    listed = [e for e in names if not entity_elsewhere(e)]
    waiting = sorted((e for e in names if entity_elsewhere(e)), key=lambda e: str(e.get("title") or e["key"]).casefold())

    def subject_count(e: dict[str, Any]) -> int:
        return sum(1 for a in e.get("appearances") or [] if not a.get("mention"))
    rows, data = [], []
    for e in listed:
        title, etype = str(e.get("title") or e["key"]), str(e.get("type") or "")
        own = [str(x) for x in e.get("aliases") or [] if _text_key(str(x)) != _text_key(title)]
        rows.append([
            components.cell(f'<a href="{_entity_url(str(e["key"]), prefix=prefix)}">{_escape(title)}</a>',
                            sub_html=_escape("Also " + ", ".join(own[:3]) + (f" and {len(own) - 3} more names" if len(own) > 3 else "")) if own and etype != "product" else ""),
            components.cell(_escape(_type_word(etype) or "Other"), cls="t"),
            components.cell(str(subject_count(e)), cls="num", label="Findings"),
            components.cell(components.time_tag(str(e.get("last_covered") or "")[:10]), cls="t", label="Last news")])
        # The key and every other name are searchable ("unc6240" finds ShinyHunters).
        data.append({"data-entity-type": etype, "data-aliases": " ".join([str(e["key"]), *own, *also.get(str(e["key"]), [])])})
    count = Counter(str(e.get("type") or "") for e in listed)
    chips = [("all", f"All {len(listed):,}")] + [(t, f"{_type_word(t, many=True)} {n:,}") for t, n in sorted(count.items(), key=lambda kv: (-kv[1], kv[0])) if t]
    side = components.text_field("Search", hint="Name or alias", data={"data-filter-input": "entities"}) + components.filter_box(_chip_set("Type", "entity-type", chips), open=True)
    table = _filter_table("entities", 100, components.table(["Name", "Type", "Findings", "Last news"], rows, caption="Names by the day of their last news", row_data=data)) if rows \
        else components.empty("No finding names anything yet.")

    def line(e: dict[str, Any]) -> str:
        stated = [f'{_escape(r["label"])} {_entity_link(str(r["key"]), str(r["title"]), prefix)}' for r in (e.get("relation_rows") or [])[:3]]
        named = [_entry_link(str(a.get("entry_id")), {str(a.get("entry_id")): {"title": a.get("entry_title"), "headline": a.get("entry_title")}}, prefix) for a in (e.get("appearances") or [])[:1]]
        about = components.cut_sentence(_strip_md_emphasis(str(e.get("summary") or "")))
        text = " ".join(x for x in (
            _escape(about) if _text_key(about) != _text_key(str(e.get("title") or "")) else "",
            f"Connections: {', '.join(stated)}." if stated else "", f"Named in {named[0]}." if named else "") if x)
        return (f'<li id="{_escape(str(e["key"]))}"><b>{_escape(str(e.get("title") or e["key"]))}</b> <span class="muted">{_escape(_type_word(e.get("type")) or "Other")}</span>'
                + (f"<p>{text}</p>" if text else "") + "</li>")
    weeks: Counter[str] = Counter()
    for e in listed:
        weeks.update({w for w, _n in e.get("weekly_buckets") or []})
    course = _full_weeks(list(weeks.items()))[-26:]
    values = [n for _w, n in course]
    recent = (datetime.now(timezone.utc) - timedelta(days=30)).strftime("%Y-%m-%d")
    stats = components.numbers([("Names with a finding", len(listed)), ("With news in the last 30 days", sum(str(e.get("last_covered") or "")[:10] >= recent for e in listed)),
                                ("Without a finding", len(waiting))])
    if len(values) > 3:
        stats += "<h3>Names in the findings of each week</h3>" + components.bar_chart(values, first=_week_words(course[0][0]), last=_week_words(course[-1][0]), scale=max(values), what="Names with a finding")
    more = components.closed_block(f"Without a finding, {len(waiting)}", '<p class="muted">Names on file that no finding is about yet.</p>'
                                   f'<ul class="names">{"".join(map(line, waiting))}</ul>', id="without") if waiting else ""
    intro = (f'<p class="muted">CVEs have their own list: <a href="{prefix}vulnerabilities/">Vulnerabilities</a>. '
             f'Findings also by <a href="{prefix}tags/#sectors">sector</a> and <a href="{prefix}tags/#regions">region</a>.</p>')
    about = "Actors, malware, products and incidents, with every finding about them."
    return base_template(
        title=f"Actors, malware, products and incidents · {SITE_NAME}",
        active_page="entities",
        description=f"{len(listed)} actors, malware families, products, campaigns and incidents, each with every finding about it.",
        body="\n".join((components.page_head("Entities", about, body=intro),
                        components.section("Names", f'<p class="muted small" role="status" data-list-count="entities">{len(listed):,}</p>{table}', side_html=side),
                        components.section("More", more + components.closed_block("In numbers", stats), id="rest"))),
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "breadcrumb": [(SITE_NAME, site_url), ("Entities", canonical)],
            "json_ld": [_ld_collection(name=f"Entities · {SITE_NAME}", description=about, canonical=canonical, site_url=site_url)],
        },
    )


# === SOURCE + ENTITY ANNOTATION (v3) ===================================
#
# The entity universe = entities/registry.yaml (actors, campaigns,
# malware, tools, incidents, reports, trends, policy) + CVE entities
# (from entries' cves[] and state/cves_seen.json for historical ids).
# Appearances come from entries: an entry counts when its `entities`
# list carries the key, or its title/body mentions the entity's name or
# an alias (the v2 phrase-matching approach, ported to entry dicts).
# Timelines derive from entry dates; citations from entry sources; the
# old v2 coverage-log "delta timeline" is replaced by appearance dates plus
# each entry's own changelog (updates[]).


def _source_prefix_index(sources_raw: dict[str, Any]) -> list[tuple[str, str, str]]:
    prefixes: list[tuple[str, str, str]] = []
    for s in sources_raw.get("sources", []):
        pfx = url_prefix_of(s.get("url") or "")
        host = host_of(s.get("url") or "")
        if pfx or host:
            prefixes.append((pfx, host, s["id"]))
    prefixes.sort(key=lambda t: (len(t[0]), len(t[1])), reverse=True)
    return prefixes


def _resolve_source_id(prefixes: list[tuple[str, str, str]],
                       host: str, prefix: str) -> str | None:
    """The source a cited URL belongs to: the longest source URL prefix it
    starts with, else the source on its host (a subdomain counts, and on a
    shared host such as github.com only the same account does, see
    content_model.cites_source) that shares the most leading path segments
    with it, the same host before a parent domain. cisa.gov carries four
    sources, and an alert under /news-events/ belongs to the advisories
    record, not to the KEV catalogue's longer URL."""
    for pfx, _h, sid in prefixes:
        if pfx and prefix.startswith(pfx):
            return sid
    lsegs = (prefix or "").split("/")[1:]
    best, best_key = None, None
    for pfx, h, sid in prefixes:
        if not h or not content_model.cites_source(prefix or host, pfx or h):
            continue
        shared = 0
        for a, b in zip(lsegs, (pfx or "").split("/")[1:]):
            if not a or a != b:
                break
            shared += 1
        key = (host == h, shared)
        if best_key is None or key > best_key:
            best, best_key = sid, key
    return best


def _entry_link_records(entry: dict[str, Any]) -> list[dict[str, str]]:
    """Frontmatter sources + inline body links of one entry, deduped by
    URL (frontmatter wins · it carries the publisher label)."""
    seen: dict[str, dict[str, str]] = {}
    for s in entry.get("sources") or []:
        if not isinstance(s, dict):
            continue
        url = str(s.get("url") or "")
        if not url or url in seen:
            continue
        seen[url] = {
            "label": str(s.get("publisher") or url),
            "url": url,
            "host": host_of(url),
            "prefix": url_prefix_of(url),
        }
    for m in LINK_RE.finditer(entry.get("body") or ""):
        url = m.group(2).strip()
        if url in seen:
            continue
        seen[url] = {
            "label": m.group(1).strip(),
            "url": url,
            "host": host_of(url),
            "prefix": url_prefix_of(url),
        }
    return list(seen.values())


def annotate_sources(sources_raw: dict[str, Any],
                     entries: list[dict[str, Any]]) -> dict[str, Any]:
    """Attach per-source citation telemetry derived from entries:
    `appearances` (sorted dates, newest first · drives the list page and
    the cadence sparkline) and `entry_refs` ([{id, title, date}], newest
    first · drives the per-source page)."""
    prefixes = _source_prefix_index(sources_raw)
    dates: dict[str, set[str]] = defaultdict(set)
    refs: dict[str, dict[str, dict[str, str]]] = defaultdict(dict)
    for e in entries:
        for link in _entry_link_records(e):
            if content_model.is_cve_record(link["url"]):
                continue
            sid = _resolve_source_id(prefixes, link["host"], link["prefix"])
            if not sid:
                continue
            dates[sid].add(e["date"])
            refs[sid].setdefault(e["id"], {
                "id": e["id"],
                "title": _entry_name(e),
                "date": e["date"],
            })
    enriched = []
    for s in sources_raw.get("sources", []):
        entry_refs = sorted(refs.get(s["id"], {}).values(),
                            key=lambda r: (r["date"], r["id"]), reverse=True)
        enriched.append({
            **s,
            "appearances": sorted(dates.get(s["id"], set()), reverse=True),
            "entry_refs": entry_refs,
        })
    return {**sources_raw, "sources": enriched}


def _registry_phrases(ent: dict[str, Any]) -> tuple[list[str], list[str]]:
    """Match phrases for a registry entity → `(phrases, cased)`.

    `phrases` — case-folded MULTI-token labels, matched case-insensitively
    at word boundaries (a raw `in` match lets "Lace" attach to "necklace"
    and pollute co-occurrence).
    `cased` — single-token labels (incl. 2–3-char acronyms like "INC",
    "888"), matched CASE-SENSITIVELY against the registered casing or its
    sentence-start capitalization. Group names are proper nouns in prose,
    so this keeps "Coolify ships a fix" attaching to `coolify` while a
    disclosure "embargo lifted" or an "unsafe deserialization" no longer
    attaches to the actors named Embargo / Unsafe.

    Casing cannot help when the label IS the ordinary word ("fingerprint")
    or opens a sentence ("Embargo window: …"), or names something else
    ("CrowdStrike Falcon"). Those labels sit in the record's
    `ambiguous_labels` and never phrase-match at all
    (`content_model.prose_match_labels`). An explicit `entities[]` key is
    the only thing that attaches an entry through them."""
    phrases: list[str] = []
    cased: list[str] = []
    for label in content_model.prose_match_labels(ent):
        if not isinstance(label, str):
            continue
        raw = label.strip()
        if not raw:
            continue
        if re.search(r"\s", raw):
            p = raw.lower()
            if len(p) >= 4 and p not in phrases:
                phrases.append(p)
        elif (len(raw) >= 4 or re.fullmatch(r"[A-Z0-9]{2,3}", raw)) and raw not in cased:
            cased.append(raw)
    return phrases, cased


_WORD_BOUNDARY_CACHE: dict[tuple[str, bool], "re.Pattern[str]"] = {}


def _word_pat(token: str, cased: bool) -> "re.Pattern[str]":
    pat = _WORD_BOUNDARY_CACHE.get((token, cased))
    if pat is None:
        boundary = r"[A-Za-z0-9]" if cased else r"[a-z0-9]"
        pat = re.compile(
            r"(?<!" + boundary + r")" + re.escape(token) + r"(?!" + boundary + r")"
        )
        _WORD_BOUNDARY_CACHE[(token, cased)] = pat
    return pat


def _phrase_hits(haystack_folded: str, haystack_raw: str,
                 phrases: list[str], cased: list[str]) -> bool:
    """Word-boundary phrase match: substring prefilter (cheap), then a
    boundary-anchored regex confirm (correct)."""
    for p in phrases:
        if p in haystack_folded and _word_pat(p, False).search(haystack_folded):
            return True
    for w in cased:
        if w in haystack_raw and _word_pat(w, True).search(haystack_raw):
            return True
        # sentence-start tolerance for lowercase brand names ("coolify" →
        # "Coolify ships…"); never widens an already-capitalized name.
        cap = w[:1].upper() + w[1:]
        if cap != w and cap in haystack_raw and _word_pat(cap, True).search(haystack_raw):
            return True
    return False


def _entry_appearance(entry: dict[str, Any]) -> dict[str, Any]:
    skey = entry_section_key(entry)
    return {
        "date": entry["date"],
        "section": skey or "",
        "entry_id": entry["id"],
        "entry_title": entry.get("title") or entry["id"],
        "delta_summary": entry.get("headline") or "",
    }


def build_entities(
    registry: dict[str, dict[str, Any]],
    entries: list[dict[str, Any]],
    cves_seen_raw: dict[str, Any],
    sources_raw: dict[str, Any],
    day_pages: set[str],
) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    """Returns `(entities, entries_by_entity_key)`.

    Every entity carries the unified render shape: key, type, title,
    summary, aliases, appearances[], briefs (linkable day dates),
    flags (non-multi-source verification values seen), citations[],
    weekly_buckets, section_distribution, source_distribution,
    external_refs (CVE only), first/last_covered (+ first/last_seen id
    aliases for CVEs), related_entities (filled by
    compute_related_entities)."""
    prefixes = _source_prefix_index(sources_raw)
    matched: dict[str, list[dict[str, Any]]] = defaultdict(list)
    # Entries that name the entity as their SUBJECT: an `entities[]` key, an
    # `affected_products[]` string (products) or a `cves[]` id (CVEs). The
    # rest of `matched` only mentions the entity in prose ("sells footholds
    # to Qilin, Akira and Rhysida"). A mention belongs on the page's
    # timeline, tagged as one, but it never lends the entity that entry's
    # techniques, products, sectors or action items.
    explicit_ids: dict[str, set[str]] = defaultdict(set)
    # Effective ATT&CK technique ids per entry (frontmatter ∪ prose,
    # revoked ids resolved forward) — aggregated per entity below so every
    # entity/CVE page and the /attack/ matrix stay evidence-bound.
    tech_by_entry = techniques_by_entry(entries)

    # --- registry entities: explicit key + phrase matching -------------
    # Tombstones (`merged_into`) never match: their names/aliases live on
    # the canonical record, and explicit references to a tombstoned key
    # resolve to the canonical entity so old (immutable) entries keep
    # feeding the surviving node of the graph.
    specs = []
    for key, ent in registry.items():
        if ent.get("merged_into"):
            continue
        # Products never phrase-match prose. A product name is ordinary
        # technical vocabulary — an entry that says "a PHP deserialization
        # bug" is not coverage OF PHP — so prose matching would attach a
        # third of the store to a handful of generic nodes and drown the
        # actor/campaign graph in them. `affected_products[]` is the
        # entry's own statement that the product is in scope, and it is the
        # only thing that attaches one.
        if str(ent.get("type") or "") == "product":
            continue
        folded, acronyms = _registry_phrases(ent)
        specs.append((key, folded, acronyms))
    # `affected_products[]` attaches an entry to its product entities the
    # same way `entities[]` does — the strings are release-precise and the
    # registry's product aliases fold them onto one key, so a reader asking
    # "what has happened to SharePoint?" gets every release on one page
    # without any entry being rewritten.
    product_aliases = content_model.product_alias_index(registry)
    for e in entries:
        explicit = set(
            content_model.resolve_entity_key(registry, str(k))
            for k in (e.get("entities") or [])
        )
        explicit.update(
            content_model.resolve_entity_key(registry, k)
            for k in content_model.entry_product_keys(e, product_aliases)
        )
        haystack_raw = ((e.get("title") or "") + "\n" + (e.get("headline") or "")
                        + "\n" + (e.get("body") or ""))
        haystack = haystack_raw.lower()
        for key, folded, acronyms in specs:
            if key in explicit:
                matched[key].append(e)
                explicit_ids[key].add(e["id"])
            elif _phrase_hits(haystack, haystack_raw, folded, acronyms):
                matched[key].append(e)
        # Products attach on the entry's own statement of scope only (the
        # specs loop above deliberately excludes them from prose matching).
        for key in explicit:
            if key.startswith("product:") and key in registry \
                    and not registry[key].get("merged_into"):
                matched[key].append(e)
                explicit_ids[key].add(e["id"])

    # --- CVE entities ---------------------------------------------------
    cve_entries: dict[str, list[dict[str, Any]]] = defaultdict(list)
    # An entry that names a CVE in its prose without listing it in cves[]
    # (a related or historical bug) is a mention: a tagged row on the CVE's
    # timeline, outside every aggregate, the graph and the co-occurrence.
    cve_mentions: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in entries:
        listed = entry_cve_ids(e)
        for cid in listed:
            cve_entries[cid].append(e)
        prose = "\n".join(str(e.get(k) or "") for k in ("title", "headline", "body"))
        for cid in sorted(set(_CVE_IN_PROSE_RE.findall(prose)) - set(listed)):
            cve_mentions[cid].append(e)
    cves_seen_by_id: dict[str, dict[str, Any]] = {}
    for c in cves_seen_raw.get("cves", []) or []:
        if isinstance(c, dict) and c.get("id"):
            cves_seen_by_id[str(c["id"])] = c

    def _mk_common(key: str, ents: list[dict[str, Any]],
                   explicit: set[str] | None = None) -> dict[str, Any]:
        """`explicit` = ids of the entries that key the entity (None: all
        of `ents` do, as for CVEs)."""
        subject_ids = {e["id"] for e in ents} if explicit is None else explicit
        apps = sorted(
            ({**_entry_appearance(e), "mention": e["id"] not in subject_ids}
             for e in ents),
            key=lambda a: (a["date"], a["entry_id"]))
        flags = sorted({
            str(e.get("verification"))
            for e in ents
            if e.get("verification") and e.get("verification") != "multi-source"
        })
        cite_bucket: dict[str, dict[str, Any]] = {}
        for e in ents:
            for link in _entry_link_records(e):
                cur = cite_bucket.get(link["url"])
                if cur:
                    if e["id"] not in cur["entry_ids"]:
                        cur["entry_ids"].append(e["id"])
                    continue
                cite_bucket[link["url"]] = {
                    "label": link["label"],
                    "url": link["url"],
                    "host": link["host"],
                    "source_id": _resolve_source_id(prefixes, link["host"], link["prefix"]),
                    "entry_ids": [e["id"]],
                }
        citations = sorted(cite_bucket.values(), key=lambda c: (c.get("host") or "", c["url"]))
        wk_counts: dict[str, int] = {}
        sd: dict[str, int] = {}
        for a in apps:
            wk = _iso_week_of(a["date"])
            if wk:
                wk_counts[wk] = wk_counts.get(wk, 0) + 1
            if a["section"]:
                sd[a["section"]] = sd.get(a["section"], 0) + 1
        host_counts: dict[str, int] = {}
        for c in citations:
            h = (c.get("host") or "").strip()
            if h and not content_model.is_cve_record(c["url"]):
                host_counts[h] = host_counts.get(h, 0) + 1
        # The TTP profile is evidence-bound to entries ABOUT the entity: an
        # entry that mentions an actor in passing documents someone else's
        # behavior, not the actor's.
        tech: dict[str, list[str]] = {}
        for e in ents:
            if e["id"] not in subject_ids:
                continue
            for tid in tech_by_entry.get(e["id"], ()):
                tech.setdefault(tid, []).append(e["id"])
        dates = [a["date"] for a in apps]
        # "Last covered" is the last news of a finding ABOUT the entity, the
        # date at the top of its page. A correction to an older one is no
        # news. A mention in passing counts only where there is nothing else.
        last_covered = max((entry_news_at(e)[:10] for e in
                            [e for e in ents if e["id"] in subject_ids] or ents), default="")
        return {
            "appearances": apps,
            "briefs": sorted({d for d in dates if d in day_pages}, reverse=True),
            "flags": flags,
            "citations": citations,
            "weekly_buckets": sorted(wk_counts.items()),
            "section_distribution": sd,
            "source_distribution": host_counts,
            "first_covered": dates[0] if dates else "",
            "last_covered": last_covered,
            "related_entities": [],
            "external_refs": [],
            "techniques": {t: sorted(set(v)) for t, v in tech.items()},
            "subject_entry_ids": sorted(subject_ids),
        }

    entities: list[dict[str, Any]] = []
    for key, ent in registry.items():
        ents = matched.get(key, [])
        rec = _mk_common(key, ents, explicit_ids.get(key, set()))
        first_seen = str(ent.get("first_seen") or "")
        if first_seen and (not rec["first_covered"] or first_seen < rec["first_covered"]):
            rec["first_covered"] = first_seen
        entities.append({
            "key": key,
            "type": ent.get("type") or key.split(":", 1)[0],
            "title": ent.get("name") or key,
            "summary": ent.get("summary") or "",
            "aliases": list(ent.get("aliases") or []),
            "nexus": ent.get("nexus"),
            "merged_into": ent.get("merged_into") or "",
            "relations": [dict(r) for r in (ent.get("relations") or []) if isinstance(r, dict)],
            **rec,
        })

    all_cve_ids = set(cve_entries) | set(cves_seen_by_id)
    for cid in sorted(all_cve_ids):
        ents = cve_entries.get(cid, [])
        rec = _mk_common(cid, ents)
        seen = cves_seen_by_id.get(cid, {})
        first = rec["first_covered"] or str(seen.get("first_seen") or "")
        last = rec["last_covered"] or str(seen.get("last_seen") or "")
        if seen.get("first_seen") and str(seen["first_seen"]) < (first or "9999"):
            first = str(seen["first_seen"])
        if seen.get("last_seen") and str(seen["last_seen"]) > (last or ""):
            last = str(seen["last_seen"])
        rec["first_covered"], rec["last_covered"] = first, last
        by_disc = sorted(ents, key=lambda x: (str(x.get("discovered_at") or ""), x["id"]))
        rec["cve_facts"] = cve_facts(cid, by_disc)
        # The entry whose coverage changed last (the /cves/ list links it).
        latest = max(ents, key=lambda x: (entry_last_changed_at(x), x["id"]), default=None)
        rec["latest_entry_id"] = latest["id"] if latest else ""
        rec["entry_count"] = len(ents)
        if cve_mentions.get(cid):
            rec["appearances"] = sorted(
                rec["appearances"]
                + [{**_entry_appearance(m), "mention": True} for m in cve_mentions[cid]],
                key=lambda a: (a["date"], a["entry_id"]))
        rec["external_refs"] = [
            {"label": "NVD", "url": f"https://nvd.nist.gov/vuln/detail/{cid}"},
            {"label": "cve.org", "url": f"https://www.cve.org/CVERecord?id={cid}"},
            {"label": "CISA KEV", "url": cisa_kev_search_url(cid)},
        ]
        entities.append({
            "key": cid,
            "id": cid,
            "type": "cve",
            "title": (seen.get("title") or (ents[0].get("title") if ents else "") or cid),
            "summary": "",
            "aliases": [],
            "first_seen": first,
            "last_seen": last,
            "primary_source_url": seen.get("primary_source_url") or "",
            **rec,
        })
        matched[cid] = ents

    entities.sort(key=lambda e: e.get("last_covered", "") or "", reverse=True)
    return entities, dict(matched)


def derived_edge_qualified(entry: dict[str, Any]) -> bool:
    """Evidence-quality gate for DERIVED graph edges (entity co-occurrence
    and entity↔CVE): only focused reporting creates them. Annual and
    periodic-report treatments mention many unrelated entities by
    construction — two names sharing a quarterly ransomware ranking is
    summarization, not a connection. Curated `relations[]` are untouched:
    they carry their own source entry."""
    return (entry.get("kind") or "") != "annual-report"


def compute_related_entities(
    entities: list[dict[str, Any]],
    entries_by_entity_key: dict[str, list[dict[str, Any]]],
) -> dict[str, dict[str, int]]:
    """Fill each entity's two relationship surfaces (docs/pipeline.md
    § Relationships) and return the co-occurrence index `{a: {b: count}}`:

    - `relation_rows` — the CURATED typed edges (registry `relations[]`),
      seen from this entity's side: outgoing edges under the type's
      forward reading, incoming edges under its inverse reading,
      symmetric edges on both endpoints. Every row carries the relation
      type, reading label, note, and the establishing source entry.
    - `related_entities` — the DERIVED co-occurrence list: two entities
      referenced by the same QUALIFIED entry (`derived_edge_qualified` —
      focused reporting only; annual-report roundups never create derived
      edges); score = count
      of distinct shared entries, top 8. Curated neighbours are marked
      (`curated: True`) so the renderer can dedupe, but they no longer
      masquerade as co-occurrence rows — the typed edge is its own
      surface."""
    entry_to_keys: dict[str, set[str]] = defaultdict(set)
    for k, ents in entries_by_entity_key.items():
        for e in ents:
            if derived_edge_qualified(e):
                entry_to_keys[e["id"]].add(k)
    by_key = {e["key"]: e for e in entities}
    co: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for keys in entry_to_keys.values():
        klist = sorted(keys)
        for i, a in enumerate(klist):
            for b in klist[i + 1:]:
                co[a][b] += 1
                co[b][a] += 1

    # --- curated typed edges, rendered from both endpoints --------------
    for ent in entities:
        ent.setdefault("relation_rows", [])
    for ent in entities:
        for rel in ent.get("relations") or []:
            rtype = str(rel.get("type") or "")
            spec = content_model.RELATION_TYPES.get(rtype)
            other = by_key.get(str(rel.get("to") or ""))
            if spec is None or other is None:
                continue  # validate_registry rejects these; render defensively

            def _row(target: dict[str, Any], label: str, direction: str) -> dict[str, Any]:
                return {
                    "key": target["key"],
                    "type": target.get("type") or "",
                    "title": target.get("title") or target["key"],
                    "rel_type": rtype,
                    "label": label,
                    "direction": direction,
                    "source": rel.get("source"),
                    "note": rel.get("note"),
                    "count": co.get(ent["key"], {}).get(target["key"], 0),
                }

            if spec["symmetric"]:
                ent["relation_rows"].append(_row(other, spec["label"], "sym"))
                other["relation_rows"].append(_row(ent, spec["label"], "sym"))
            else:
                ent["relation_rows"].append(_row(other, spec["label"], "out"))
                other["relation_rows"].append(_row(ent, spec["inverse"], "in"))
    label_order = [s["label"] for s in content_model.RELATION_TYPES.values()]
    label_order += [s["inverse"] for s in content_model.RELATION_TYPES.values()]
    for ent in entities:
        ent["relation_rows"].sort(key=lambda r: (
            label_order.index(r["label"]) if r["label"] in label_order else 99,
            r["title"].lower(),
        ))

    # --- derived co-occurrence (top 8) -----------------------------------
    for k, related_counts in co.items():
        ent = by_key.get(k)
        if not ent:
            continue
        curated_neighbours = {r["key"] for r in ent.get("relation_rows") or []}
        rows = []
        for other_key, n in related_counts.items():
            other = by_key.get(other_key)
            if not other:
                continue
            rows.append({
                "key": other_key,
                "type": other.get("type") or "",
                "title": other.get("title") or other_key,
                "count": n,
                "curated": other_key in curated_neighbours,
            })
        rows.sort(key=lambda r: (-r["count"], r["title"].lower()))
        ent["related_entities"] = rows[:8]
        ent["related_total"] = sum(not r["curated"] for r in rows)
    return {a: dict(bs) for a, bs in co.items()}


# === ENTITY DETAIL PAGE (v3) ===========================================

def entry_insights(entry: dict[str, Any]) -> dict[str, Any]:
    """The operational guidance of one entry as fields, for the feeds, the
    hunt backlog, the ticket text and data/alerts.json.

    `takeaway` / `exposure` / `triage` / `detection` come from the MAIN
    analysis (first
    run of each), because that is where the substantive guidance lives: a
    later update section's detection note often says only that nothing
    supersedes the original. `update_takeaway` is the newest changelog
    section's own takeaway, `{at, md}`, when it has one: the delta a
    returning reader needs."""
    main, sections = content_model.split_update_sections(entry.get("body") or "")
    found: dict[str, Any] = {"takeaway": "", "exposure": "", "triage": "",
                             "detection": "", "update_takeaway": None}
    for ins in reader_view.labelled_runs(main)[1]:
        if not found[ins["kind"]]:
            found[ins["kind"]] = ins["md"]
    # An entry in the list form: the whole Detection part, so the text and
    # the items every file carries say the same (an older entry keeps its text).
    found["detection"] = reader_view.detection_text(entry, found["detection"])
    for sec in reversed(sections):
        hit = next((i for i in reader_view.labelled_runs(sec.get("body") or "")[1]
                    if i["kind"] == "takeaway"), None)
        if hit:
            found["update_takeaway"] = {"at": sec.get("at") or "", "md": hit["md"]}
            break
    if not found["takeaway"] and found["update_takeaway"]:
        found["takeaway"] = found["update_takeaway"]["md"]
        found["update_takeaway"] = None
    return found


def _ticket_action_text(a: Any) -> str:
    if isinstance(a, dict):
        return str(a.get("text") or a.get("action") or "").strip()
    return str(a or "").strip()


TICKET_ITEMS = 5         # techniques and sources a ticket names before it links the page


def entry_ticket_md(entry: dict[str, Any], site_url: str) -> str:
    """A case-ready Markdown summary of one entry for an analyst's ticket
    or case system: priority and headline, the permalink, rating and dates,
    the immediate action, the summary, CVEs, affected products, ATT&CK ids,
    the defender actions, the Exposure / Detection / Triage / takeaway lines
    and the sources. Only what the entry states, links kept as Markdown."""
    url = site_url + entry_url_path(entry)
    pri = str(entry.get("priority") or "").upper() or "UNRATED"
    title = _strip_md_emphasis(str(entry.get("title") or entry.get("headline") or entry.get("id") or ""))
    lede = _strip_md_emphasis(str(entry.get("headline") or ""))
    rating = []
    cls = entry.get("classification") or {}
    if isinstance(cls, dict) and cls.get("reliability"):
        rating.append(f"NATO {cls.get('reliability')}{cls.get('credibility') or ''}")
    tri = entry.get("org_triage")
    if isinstance(tri, dict) and (tri.get("code") or tri.get("category")):
        rating.append(str(tri.get("code") or tri.get("category")))
    rating.append(_verif_meta(entry)[1])
    if entry.get("discovered_at"):
        rating.append(f"first published {_fmt_long_stamp(str(entry.get('discovered_at')))}")
    if entry.get("updated_at"):
        rating.append(f"updated {_fmt_long_stamp(str(entry.get('updated_at')))}")
    out = [f"**[{pri}] {title}**"]
    if lede and _text_key(lede) != _text_key(title):
        out.append(lede)
    out += [url, " · ".join(x for x in rating if x), ""]
    ia = entry.get("immediate_action")
    ia_title = _strip_md_emphasis(str(ia.get("title") or "")).strip().rstrip(".") if isinstance(ia, dict) else ""
    ia_text = " ".join(str(ia.get("action") or "").split()) if isinstance(ia, dict) else str(ia or "").strip()
    if ia_title or ia_text:
        out += [f"**Immediate action{': ' + ia_title if ia_title else ''}.** {ia_text}".rstrip(), ""]
    if entry.get("summary"):
        out += [str(entry["summary"]).strip(), ""]
    facts = []
    for cv in entry.get("cves") or []:
        if not isinstance(cv, dict) or not cv.get("id"):
            continue
        bits = []
        if cv.get("cvss"):
            bits.append(_cvss_words(str(cv["cvss"]), _cvss_version(cv)))
        status = cv.get("status") or []
        if isinstance(status, list) and status:
            bits.append(", ".join(str(x) for x in status))
        if cv.get("fixed"):
            bits.append(f"fixed {cv['fixed']}")
        facts.append(f"- {cv['id']}" + (f" ({' · '.join(bits)})" if bits else ""))
    prods = [str(p) for p in (entry.get("affected_products") or []) if p]
    if prods:
        facts.append("- Affected: " + ", ".join(prods))
    techs = [str(t) for t in (entry.get("techniques") or []) if isinstance(t, str)]
    if techs:
        facts.append("- ATT&CK: " + ", ".join(techs[:TICKET_ITEMS])
                     + (f" and {len(techs) - TICKET_ITEMS} more on the page" if len(techs) > TICKET_ITEMS else ""))
    if facts:
        out += facts + [""]
    acts = [t for t in (_ticket_action_text(a) for a in (entry.get("actions") or [])) if t]
    if acts:
        out += ["**Defender actions:**"] + [f"- {t}" for t in acts] + [""]
    ins = entry_insights(entry)
    listed = bool(reader_view.detection_items(entry))    # an older text keeps the line it had
    for kind, label in _FEED_GUIDANCE:
        if ins.get(kind):
            out += [_labelled_md(label, ins[kind]) if listed and kind == "detection" else f"**{label}:** {ins[kind]}", ""]
    cited = [(i, x) for i, x in enumerate(entry.get("sources") or [])
             if isinstance(x, dict) and x.get("url")]
    srcs = [ix for ix in cited if not content_model.is_cve_record(ix[1]["url"])]
    records = [ix for ix in cited if content_model.is_cve_record(ix[1]["url"])]
    more: list[tuple[int, dict[str, Any]]] = []
    # A long-lived entry cites dozens of pages (Danfoss: 64), which buries
    # the ticket under its own reading list. The ticket keeps the first
    # few, primary sources first, and points at the page for the rest.
    if len(srcs) > TICKET_ITEMS:
        def _is_primary(ix: tuple[int, dict[str, Any]]) -> bool:
            i, x = ix
            return str(x.get("role") or ("primary" if i == 0 else "")).startswith("primary")
        srcs = sorted(srcs, key=lambda ix: not _is_primary(ix))
        srcs, more = srcs[:TICKET_ITEMS], srcs[TICKET_ITEMS:]
    if srcs or records:
        out.append("**Sources:**")
        for _i, x in srcs + records:
            who = str(x.get("publisher") or "").strip()
            when = str(x.get("date") or "").strip()
            label = ", ".join(b for b in (who, when) if b) or x["url"]
            mark = f" ({content_model.CVE_RECORD_LABEL})" if content_model.is_cve_record(x["url"]) else ""
            out.append(f"- [{label}]({x['url']}){mark}")
        if more:
            k = sum(1 for ix in more if str(ix[1].get("role") or "").startswith("primary"))
            out.append(f"- {len(more)} more source{'' if len(more) == 1 else 's'} ({k} primary) on the entry page: {url}#sources")
    return "\n".join(out).strip() + "\n"


# === ENTITY PAGE ========================================================

def _entity_subject_entries(entity: dict[str, Any],
                            matching_entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The matching entries that are ABOUT the entity (keyed, not merely
    mentioned), newest activity first. An entity record without the
    `subject_entry_ids` field (older callers, tests) treats every match as
    a subject."""
    ids = entity.get("subject_entry_ids")
    pool = (matching_entries if ids is None
            else [e for e in matching_entries if e["id"] in set(ids)])
    return sorted(pool, key=lambda e: (content_model.entry_activity_ts(e) or "", e["id"]),
                  reverse=True)


def entity_elsewhere(entity: dict[str, Any], triage: dict[str, Any] | None = None) -> str:
    """Where a record stands that has no page of its own, as an address below
    the root, "" for one that has a page. A merged record stands on the page of
    its survivor, a CVE that findings only name in its row, a name without a
    finding in its line of the list. A CVE that a run dropped or raised has a
    page."""
    key = str(entity.get("key") or "")
    if entity.get("merged_into"):
        return f'entities/{urllib.parse.quote(str(entity["merged_into"]), safe="")}/'
    about = [a for a in entity.get("appearances") or [] if not a.get("mention")]
    if entity.get("type") == "cve":
        return "" if about or (triage or {}).get("state") in ("lead", "dropped") else f"vulnerabilities/?q={urllib.parse.quote(key, safe='')}"
    return "" if about else f"entities/#{urllib.parse.quote(key, safe=':')}"


# Filled by main(): where the record without a page of its own stands, by key.
_ENTITY_ELSEWHERE: dict[str, str] = {}


def _entity_link(key: str, title: str, prefix: str) -> str:
    return f'<a href="{_escape(_entity_url(key, prefix=prefix))}">{_escape(title)}</a>'


def _entry_link(eid: str, by_id: dict[str, dict[str, Any]], prefix: str) -> str:
    e = by_id.get(eid)
    return f'<a href="{prefix}entries/{_escape(eid)}/">{_escape(_entry_name(e) if e else eid)}</a>'


def entity_facts(entity: dict[str, Any], subjects: list[dict[str, Any]], *,
                 prefix: str, triage: dict[str, Any] | None = None) -> list[tuple[str, str, str]]:
    """The facts of an entity page, six at most. A CVE page always shows
    exploitation, fix and score: what no source says is said, never left out.
    Every other page says how much is on file, how hot it is and whom it hits.
    Only entries ABOUT the entity count."""
    if (entity.get("type") or "").lower() == "cve":
        cid = str(entity.get("key") or "")
        f = cve_facts(cid, sorted(subjects, key=lambda e: str(e.get("discovered_at") or "")))
        recs = [c for e in subjects for c in e.get("cves") or []
                if isinstance(c, dict) and str(c.get("id")) == cid]
        fix = reader_view.fix_state({"cves": [{"status": f["status_union"]}]})[0]
        if f["by_entry"]:
            # One product's version in this cell would read as the fix of the
            # flaw, so the state stands here and the versions in the list.
            fix = reader_view.fix_state({"cves": [c for c in recs if c.get("affected") or c.get("fixed")]})[0]
        differs = {k: len({r[k] for r in f["by_entry"]}) > 1 for k in ("fixed", "affected")}
        words, cls = components.FIX_WORDS.get(fix, ("", ""))
        to_list = '<a href="#by-finding">{}isted per finding</a>'
        if differs["fixed"]:
            fix_html = f'{words}, {to_list.format("l")}' if words else to_list.format("L")
        else:
            fix_html = _long_text(f["fixed"]) if f["fixed"] else words or "No fix on file"
        known = {s for c in recs for s in _cve_statuses(c)}
        row = _ROWS.get(cid) or {}
        return [x for x in (
            ("Exploited", *cve_history.exploited(cid, triage, kev=_KEV, stated=f if recs else None, row=row)),
            ("Fix", fix_html, cls),
            (f'CVSS {f["cvss_version"]}' if f["cvss_version"] else "CVSS", _escape(f["cvss"] or f["cvss_note"] or "No score on file"), ""),
            ("Affected", to_list.format("L") if differs["affected"] else _long_text(f["affected"]) if f["affected"] else "", ""),
            ("Attacker needs", _escape(next((n for n in map(reader_view.attacker_needs, recs) if n), "")), ""),
            ("Exploit code", "Public" if "poc-public" in known or row.get("poc") else "", ""),
        ) if x[1]]
    mentions = sum(1 for a in entity.get("appearances") or [] if a.get("mention"))
    pri = Counter(_pri_of(e) for e in subjects)
    rows = [("Findings", str(len(subjects)) + (f' <span class="muted">and {_plural(mentions, "mention")}</span>' if mentions else ""), ""),
            ("Priority", ", ".join(f"{pri[p]} {p}" for p in content_model.PRIORITIES if pri.get(p)), "")]
    for label, field in (("Sectors", "sectors"), ("Regions", "regions")):
        top = Counter(str(x) for e in subjects for x in e.get(field) or [] if x and x != "global")
        said = [f'<a href="{prefix}{field}/{_escape(k)}/">{_escape(_facet_name(k))}</a>' for k, _n in top.most_common(3)]
        rows.append((label, ", ".join(said) + (f' <span class="muted">and {len(top) - 3} more</span>' if len(top) > 3 else ""), ""))
    if subjects:
        rows.append(("First finding", components.time_tag(min(str(e.get("discovered_at") or "")[:10] for e in subjects)), ""))
    return [r for r in rows if r[1]]


CVE_FINDINGS_OPEN = 4


def render_cve_by_finding(rows: list[dict[str, Any]], *, prefix: str) -> str:
    """The list on the page of a CVE that several findings fix in their own
    way, linked from the facts: each finding's product, affected versions and
    fix. `rows` are `cve_statements`, "" for none. The first CVE_FINDINGS_OPEN
    stand open, and the line over the others names their products, so a
    reader sees whether theirs is in it."""
    if not rows:
        return ""

    def table(part: list[dict[str, Any]], caption: str) -> str:
        said = lambda text: _long_text(text) if text else '<span class="muted">None stated</span>'  # noqa: E731
        return components.table(["Product and finding", "Fix", "Affected"], [[
            components.cell(_escape(_statement_label(r, 3)) if r["products"] else "", sub_html=f'<a href="{prefix}entries/{_escape(r["entry_id"])}/">{_escape(r["title"])}</a>'),
            components.cell(said(r["fixed"]), label="Fix"), components.cell(said(r["affected"]), label="Affected")] for r in part], caption=caption)
    head, rest = rows[:CVE_FINDINGS_OPEN], rows[CVE_FINDINGS_OPEN:]
    named = ", ".join(_unique([_statement_label(r, 1) for r in rest]))
    return components.section("Fix per finding", f'{table(head, "Fix and affected versions, one row per finding")}' + (
        components.closed_block(f"{len(rest)} more: {named}", table(rest, "The other findings")) if rest else ""),
        id="by-finding", count=len(rows))


ENTITY_ROWS_OPEN = 6


def _is_own_finding(entity: dict[str, Any], entry: dict[str, Any]) -> bool:
    """Whether a finding is about this name itself: its title names it, or it
    leads the list of products (a product) or of names (every other type). One
    product of twenty in a round-up is no subject, and neither is the incident
    that a finding on an actor recalls. A finding that lists a CVE is about it."""
    if (entity.get("type") or "").lower() == "cve":
        return True
    names = {_text_key(str(n)) for n in [entity.get("title"), *(entity.get("aliases") or [])] if n}
    said = _text_key(f'{entry.get("title") or ""} {entry.get("headline") or ""}')
    if any(n and n in said for n in names):
        return True
    if (entity.get("type") or "").lower() == "product":
        return _text_key(str((entry.get("affected_products") or [""])[0])) in names
    keys = [str(k) for k in entry.get("entities") or [] if not str(k).startswith("product:")]
    return keys[:1] == [str(entity.get("key") or "")]


def _own_first(entity: dict[str, Any], entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The findings about the name itself, then the ones that involve it, each newest first."""
    return sorted(entries, key=lambda e: (_is_own_finding(entity, e), entry_news_at(e), e["id"]), reverse=True)


def _tasks_for_product(entity: dict[str, Any], entry: dict[str, Any]) -> dict[str, Any]:
    """The entry without the tasks that are about another of its products: a
    Windows page never sends the reader to a Roundcube server. A task counts
    as another product's when it says that product's name (its first two
    words that this product does not share) and none of this product's."""
    def words(names: list[Any]) -> list[str]:
        return [w for n in names if n for w in re.findall(r"[A-Za-z][\w.+-]{2,}", str(n))]
    own = {w.lower() for w in words([entity.get("title"), *(entity.get("aliases") or [])])}
    others = {w for p in entry.get("affected_products") or [] for w in [x for x in words([p]) if x.lower() not in own][:2]
              if any(c.isupper() for c in w)}
    vendor = {str(entity.get("title") or "").split(" ")[0].lower()}

    def ours(task: str) -> bool:
        said = set(words([task]))
        return not said & others or bool({w.lower() for w in said} & (own - vendor or own))
    ia = entry.get("immediate_action")
    return {**entry, "actions": [a for a in entry.get("actions") or [] if ours(str(a))],
            "immediate_action": ia if not isinstance(ia, dict) or ours(str(ia.get("action") or ia.get("title") or "")) else None}


def _without_marks(html_text: str) -> str:
    """The text of a finding without its source numbers. They count the
    finding's own list of sources, which is not on this page."""
    return re.sub(r'\s*<span class="cites">.*?</span>', "", html_text)


def _from_finding(entry: dict[str, Any], *, prefix: str) -> str:
    """Which finding a text on the page of a name comes from, and its day."""
    return f'<p class="small">From <a href="{prefix}{entry_url_path(entry)}">{_escape(_entry_name(entry))}</a>, {components.time_tag(entry_news_at(entry)[:10])}</p>'


def render_entity_tasks(entity: dict[str, Any], subject_entries: list[dict[str, Any]], *, prefix: str) -> str:
    """Do now: every task, whole, of the newest finding about the name itself
    that has one. The tasks of its older findings, and of findings on something
    else that involve it, wait behind one line each. "" when none asks for
    anything. A product page takes no task from a finding where the product is
    one of many."""
    is_product = (entity.get("type") or "").lower() == "product"
    if is_product:
        subject_entries = [_tasks_for_product(entity, e) for e in subject_entries if _is_own_finding(entity, e)]
    asks = _own_first(entity, [e for e in subject_entries if entry_tasks(e)])
    if not asks:
        return ""

    def tasks(e: dict[str, Any]) -> list[str]:
        return [_without_marks(_cite(e, render_inline(t, repo_links=_entry_repo_links(e, prefix)))) for t in entry_tasks(e)]

    def block(what: str, part: list[dict[str, Any]]) -> str:
        return components.closed_block(what, "".join(
            components.task_group(href=f"{prefix}{entry_url_path(e)}", title=f"{_entry_name(e)}, {components.date_words(entry_news_at(e)[:10])}",
                                  priority=_pri_of(e), tasks_html=tasks(e)) for e in part), cls="more-text") if part else ""

    def n(part: list[dict[str, Any]], one: str) -> str:
        return _plural(sum(len(entry_tasks(e)) for e in part), one)
    own = [e for e in asks if is_product or _is_own_finding(entity, e)]
    others = [e for e in asks if e not in own]
    body = components.task_box(tasks(own[0])) + _from_finding(own[0], prefix=prefix) if own else ""
    body += block(f"{n(own[1:], 'older task')}, check the date before you act", own[1:])
    body += block(f"{n(others, 'task')} from findings on something else that involve it", others)
    return components.section("Do now", body, id="do-now")


def render_entity_guidance(entity: dict[str, Any], subject_entries: list[dict[str, Any]], *, prefix: str) -> str:
    """Who is affected, how to detect it, how to triage and what to decide,
    from the newest finding about the name itself. Every other finding's
    stands behind one line."""
    said = []
    for e in _own_first(entity, subject_entries):
        parts, out = reader_view.split_analysis(e), ""
        for kind, label, _name in _LINE_LABELS:
            md = parts.get(kind) or ""
            if md:
                # no fold on this page: a bound no text reaches
                listed = _detect_list(e, len(md), prefix=prefix, base_url=None) if kind == "detection" else ""
                md = reader_view.as_bullets(md) if kind in ("exposure", "detection") else md
                out += f"<h3>{label}</h3>{_without_marks(listed or _entry_prose(e, md, prefix=prefix, base_url=None))}"
        if out:
            said.append((e, out))
    if not said:
        return ""
    body = f'<div class="more-text">{said[0][1]}</div>{_from_finding(said[0][0], prefix=prefix)}'
    if said[1:]:
        body += components.closed_block(f"Guidance from {_plural(len(said) - 1, 'other finding')}",
                                        "".join(f'<div class="row more-text">{_from_finding(e, prefix=prefix)}{out}</div>' for e, out in said[1:]))
    return components.section("Guidance", body, id="guidance")


def render_entity_findings(entity: dict[str, Any], subject_entries: list[dict[str, Any]], *,
                           prefix: str, empty_text: str) -> str:
    """Every finding on file for the entity as rows, the last news first, each
    with its priority: the newest few open, the older ones and the findings
    that only mention the entity behind one line each. On a CVE page a row
    shows the state of this CVE, not of the finding's others."""
    is_cve = entity.get("type") == "cve"
    title = str((entity.get("key") if is_cve else entity.get("title")) or "")

    def row(e: dict[str, Any]) -> str:
        hit = reader_view.latest_change(e, corrections=False)
        if is_cve:
            e = {**e, "cves": [c for c in e.get("cves") or [] if isinstance(c, dict) and str(c.get("id")) == entity["key"]] or e.get("cves")}
        return finding_row(e, prefix=prefix, rec=hit[0] if hit else None, change=hit[1] if hit else None, show_priority=True, last_change=True)
    ordered = sorted(subject_entries, key=lambda e: (entry_news_at(e), e["id"]), reverse=True)
    head, rest = ordered, []
    if len(ordered) - ENTITY_ROWS_OPEN >= 2:
        head, rest = ordered[:ENTITY_ROWS_OPEN], ordered[ENTITY_ROWS_OPEN:]
    named = sorted((a for a in entity.get("appearances") or [] if a.get("mention")), key=lambda a: str(a.get("entry_id") or ""), reverse=True)
    mentions = components.names((f'<a href="{prefix}entries/{_escape(str(a.get("entry_id") or ""))}/">{_escape(str(a.get("entry_title") or a.get("entry_id") or ""))}</a>', "",
                                 components.time_tag(str(a.get("date") or "")[:10])) for a in named)
    body = f'<div>{"".join(row(e) for e in head)}</div>' if ordered else f'<p class="muted">{_escape(empty_text)}</p>'
    if rest:
        body += components.closed_block(f"{len(rest)} older findings", "".join(row(e) for e in rest))
    if len(named) == 1:
        body += f'<p class="muted">One finding names {_escape(title)} in passing:</p>{mentions}'
    elif named:
        body += components.closed_block(f"{len(named)} findings name {title} in passing", mentions)
    return components.section("Findings", body, id="findings", count=len(ordered) or None, note="Newest first, times in UTC" if len(ordered) > 1 else "Time in UTC" if ordered else "")


def is_connected(entity: dict[str, Any]) -> bool:
    """Whether the page of a name has a connection to show: one that a source
    states, or another name in the same finding."""
    return bool(entity.get("relation_rows")) or any(not r.get("curated") for r in entity.get("related_entities") or [])


def _graph_button(entity: dict[str, Any], prefix: str) -> str:
    return components.link_button("Open in the graph", f'{prefix}graph/?focus={urllib.parse.quote(str(entity["key"]), safe="")}')


def render_entity_relations(entity: dict[str, Any], *, prefix: str, by_id: dict[str, dict[str, Any]]) -> str:
    """What sources say the entity is connected to, by kind of connection and
    each with the finding that states it, then the names that share a finding
    with it, and the way to the graph. "" without any, and the way to the graph
    then stands in the record."""
    if not is_connected(entity):
        return ""
    grouped: dict[str, list[dict[str, Any]]] = {}
    for r in entity.get("relation_rows") or []:
        grouped.setdefault(r["label"], []).append(r)
    body = "".join(f'<h3>{_escape(label[:1].upper() + label[1:])}</h3>' + components.names(
        (_entity_link(r["key"], str(r["title"]), prefix), f'<span class="muted">{_escape(_type_word(r.get("type") or ""))}</span>',
         f'stated in {_entry_link(str(r["source"]), by_id, prefix)}' if r.get("source") else "") for r in rows) for label, rows in grouped.items())
    near = [r for r in entity.get("related_entities") or [] if not r.get("curated")]
    if near:
        total = max(int(entity.get("related_total") or 0), len(near))
        body += components.closed_block(f"Named in the same findings, {total if total == len(near) else f'the first {len(near)} of {total}'}", '<p class="muted">No source states a connection to them.</p>' + components.names(
            (_entity_link(r["key"], r["key"] if r.get("type") == "cve" else str(r["title"]), prefix),
             _escape(components.cut_sentence(str(r["title"]), 100)) if r.get("type") == "cve" and r["title"] != r["key"] else "",
             ", ".join(x for x in ("" if r.get("type") == "cve" else _escape(_type_word(r.get("type") or "")), _plural(r["count"], "finding") if r.get("count") else "") if x))
            for r in near))
    return components.section("Connections", f'<div class="more-text">{body}</div><p class="btns">{_graph_button(entity, prefix)}</p>', id="connections")


ENTITY_NAMES_SHOWN = 24


def _entity_pivots(entity: dict[str, Any], subjects: list[dict[str, Any]], *, prefix: str, registry: dict[str, dict[str, Any]],
                   prod_aliases: dict[str, str]) -> tuple[list[tuple[str, str]], set[str]]:
    """CVEs, products and topics of the findings ABOUT the entity as pairs, so
    a passing mention (an Oracle advisory that recalls Cl0p's history) never
    lends its products or CVEs. A product page lists the versions of it that
    findings name in place of products. The second value holds those names."""
    count: dict[str, Counter[str]] = {k: Counter() for k in ("cves", "products", "tags")}
    hot: set[str] = set()
    for e in subjects:
        for c in e.get("cves") or []:
            if isinstance(c, dict) and c.get("id"):
                count["cves"][str(c["id"])] += 1
                hot |= {str(c["id"])} if _cve_exploited(c) else set()
        count["products"].update(p for p in (str(x).strip() for x in e.get("affected_products") or []) if p)
        count["tags"].update(t for t in (str(x).strip() for x in e.get("tags") or []) if t)

    def line(items: list[str]) -> str:
        return ", ".join(items[:ENTITY_NAMES_SHOWN]) + (f' <span class="muted">and {len(items) - ENTITY_NAMES_SHOWN} more</span>' if len(items) > ENTITY_NAMES_SHOWN else "")

    def ranked(kind: str) -> list[str]:
        return [k for k, _n in sorted(count[kind].items(), key=lambda kv: (-kv[1], kv[0]))]
    is_cve, own, products, versions = entity.get("type") == "cve", str(entity.get("key") or ""), [], []
    for p in ranked("products"):
        key = content_model.resolve_entity_key(registry, content_model.product_key(p, prod_aliases))
        if entity.get("type") != "product":
            products.append(_entity_link(key, p, prefix) if key and key in registry else _escape(p))
        elif key == own and p.lower() != str(entity.get("title") or "").strip().lower():
            versions.append(p)
    # A CVE page leaves the CVEs out: they would be itself and the ones that merely share its findings.
    cves = [] if is_cve else [(f'<a class="id" href="{prefix}entities/{_escape(c)}/">{_escape(c)}</a>', c in hot) for c in ranked("cves")]
    return [("Exploited CVEs", line([x for x, bad in cves if bad])), ("Other CVEs" if hot else "CVEs", line([x for x, bad in cves if not bad])),
            ("Versions named", line(list(map(_escape, versions)))), ("Products", line(products)),
            ("Topics", line([f'<a href="{prefix}tags/{_escape(t)}/">{_escape(_facet_name(t))}</a>' for t in ranked("tags")]))], {v.lower() for v in versions}


def render_entity_sources(entity: dict[str, Any], *, prefix: str, by_id: dict[str, dict[str, Any]]) -> str:
    """Every source behind the findings with the finding that cites it, the
    first one of the entity first. A source with a page here is linked once."""
    primary = host_of(entity.get("primary_source_url", "") or "")
    items, linked, records = [], set(), 0   # a CVE record is listed and is no source (docs/adr/0055)
    for c in sorted(entity.get("citations") or [], key=lambda c: ((c.get("host") or "") != primary, c.get("host") or "", c.get("url") or "")):
        host, sid, record = str(c.get("host") or ""), str(c.get("source_id") or ""), content_model.is_cve_record(c.get("url"))
        records += record
        profile = sid and sid not in linked and (sid in _SOURCE_PAGE_IDS or not _SOURCE_PAGE_IDS)
        linked.add(sid)
        ids = sorted(c.get("entry_ids") or [], reverse=True)
        cited = f"cited in {_entry_link(str(ids[0]), by_id, prefix)}" + (f" and {len(ids) - 1} more" if len(ids) > 1 else "") if ids else ""
        items.append((f'<a href="{_escape(_safe_url(str(c.get("url") or "")))}" target="_blank" rel="noopener noreferrer">{_escape(str(c.get("label") or c.get("url") or ""))}</a>', "",
                      ", ".join(x for x in (_escape(host), "primary" if primary and host == primary and not record else "", _escape(content_model.CVE_RECORD_LABEL) if record else "",
                                            f'<a href="{prefix}sources/{urllib.parse.quote(sid, safe="")}/">about this source</a>' if profile else "", cited) if x)))
    return components.section("Sources", components.closed_block(" and ".join(x for x in (_plural(len(items) - records, "source") if len(items) > records else "", _plural(records, "CVE record") if records else "") if x), components.names(items)), id="sources", data={"data-region": "sources"}) if items else ""


def _entity_weeks(entity: dict[str, Any]) -> str:
    """Findings per week, once there are enough to show a course."""
    weeks = _full_weeks(entity.get("weekly_buckets") or [])
    if len(weeks) < 4 or sum(n for _w, n in weeks) < 4:
        return ""
    values = [int(n) for _w, n in weeks]
    return components.closed_block("Findings per week", components.bar_chart(values, first=_week_words(weeks[0][0]), last=_week_words(weeks[-1][0]), scale=max(values), what="Findings per week"))


def _full_weeks(buckets: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Every week from the first to the last full one. The running week is left out."""
    now = _iso_week_of(datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    return [(w, n) for w, n in _fill_weekly_timeline(sorted(buckets)) if w != now]


def _week_words(week: str) -> str:
    """"2026-W19" as "week 19, 2026"."""
    year, _, n = str(week).partition("-W")
    return f"week {int(n)}, {year}" if n.isdigit() else str(week)


def _about_entity(entity: dict[str, Any], subjects: list[dict[str, Any]]) -> str:
    """The description of the page of an entity for a search result, at most
    155 characters. Many a product has only its name on file: then the count
    and the newest finding say what the page holds."""
    title, about = str(entity.get("title") or entity.get("key") or ""), _strip_md_emphasis(str(entity.get("summary") or ""))
    if about and _text_key(about) != _text_key(title):
        return components.cut_sentence(about)
    if not subjects:
        return components.cut_sentence(f"{title}: named in {_plural(len(entity.get('appearances') or []), 'finding')}.")
    hot = len({str(c.get("id")) for e in subjects for c in e.get("cves") or [] if isinstance(c, dict) and _cve_exploited(c)})
    return components.cut_sentence(f"{title}: {_plural(len(subjects), 'finding')}" + (f", {_plural(hot, 'exploited CVE')}" if hot else "") + f". Newest: {_entry_name(subjects[0])}")


def _site_title(title: str) -> str:
    """The name of the site stands behind a title of up to 60 characters only."""
    return title if len(title) > 60 else f"{title} · {SITE_NAME}"


ENTITY_INTRO_CHARS = 240
ENTITY_ABOUT_CHARS = 420   # a description up to this length stands whole


def render_entity_page(
    entity: dict[str, Any],
    *,
    matching_entries: list[dict[str, Any]] | None = None,
    entries_by_id: dict[str, dict[str, Any]] | None = None,
    registry: dict[str, dict[str, Any]] | None = None,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    prod_aliases: dict[str, str] | None = None,
    triage: dict[str, Any] | None = None,
    names: dict[str, list[str]] | None = None,
) -> str:
    """One page for every type of record with a finding: a CVE and every type
    of the registry (actor, campaign, malware, tool, incident, report, trend,
    policy, product). The order is the same for all: what it is, what to do
    now, the facts, for a CVE its fix per finding and what was decided, the
    findings, guidance, techniques, connections, sources, the record. A record
    without a finding has no page (`entity_elsewhere`). `triage` is a CVE's
    record of cve_history.build, `names` a product's CPE and package URLs,
    `prod_aliases` the build's one product alias index (built here when
    omitted)."""
    etype = (entity.get("type") or "").lower()
    is_cve = etype == "cve"
    key = str(entity.get("key") or "")
    title = str(entity.get("title") or key or "Untitled")
    by_id = entries_by_id or {}
    reg = registry or {}
    aliases = prod_aliases if prod_aliases is not None else content_model.product_alias_index(reg)
    # Entries that key the entity drive every part of this page. A passing
    # mention only earns a line in the list of mentions.
    subjects = _entity_subject_entries(entity, matching_entries or [])
    row = _ROWS.get(key) or {}
    product = (cve_product(key, sorted(subjects, key=lambda e: str(e.get("discovered_at") or "")), reg, aliases)
               or (cve_stream.lead_name(row) if row.get("product") else "")) if is_cve else ""
    heading = f"{key} {product}".strip() if is_cve else title

    about = _strip_md_emphasis(str(entity.get("summary") or (title if is_cve and title != key else "")))
    # The title of a finding stands once, in its row. A name is no description of itself.
    if _text_key(about) in {_text_key(x) for x in (title if not is_cve else "", product, heading, *map(_entry_name, subjects)) if x}:
        about = ""
    about = " ".join(about.split())
    intro = about if len(about) <= ENTITY_ABOUT_CHARS else components.cut_sentence(about, ENTITY_INTRO_CHARS)
    lead = (f"<p>{components.keep_paths_whole(intro)}</p>" if intro else "") + (
        components.closed_block("Full description", components.prose(f"<p>{_escape(about)}</p>")) if intro != about else "")

    newest = max(subjects, key=entry_news_at, default=None)
    news = f'{"Changed" if _was_changed(newest) else "Newest finding"} {components.time_tag(entry_news_at(newest)[:10])}' if newest else ""
    margin = [f'<a href="#triage-history">{_escape(cve_history.STATE_WORDS[triage["state"]])}</a>' if is_cve and triage else _escape(_type_word(etype) or "Name"),
              news]
    facts = entity_facts(entity, subjects, prefix=prefix, triage=triage)
    pivots, versions = _entity_pivots(entity, subjects, prefix=prefix, registry=reg, prod_aliases=aliases)
    # Names the reader has not met as the title or as a named version.
    other = [str(a) for a in entity.get("aliases") or [] if _text_key(str(a)) != _text_key(title) and str(a).lower() not in versions]
    # An analyst looks for the name of another vendor first, so they stand on top.
    if other:
        lead += f"<p>Also known as {components.keep_paths_whole(', '.join(other))}</p>"
    code = lambda kind: ", ".join(f"<code>{_escape(x)}</code>" for x in (names or {}).get(kind) or [])  # noqa: E731
    single = sum(_origin_word(e) == "One source" for e in subjects)
    listed = (f'Listed since {components.time_tag(_KEV["listed"][key])}. ' if _KEV["listed"].get(key) else
              "Listed. " if is_cve and any(str(c.get("id")) == key and _in_kev(c) for e in subjects for c in reader_view.cve_records(e)) else "")
    where = [(label, ", ".join(f'<a href="{prefix}{field}/{_escape(v)}/">{_escape(_facet_name(v))}</a>' for v in _unique([str(x) for e in subjects for x in e.get(field) or []])))
             for label, field in (("Sectors", "sectors"), ("Regions", "regions"))]
    # The page a product's description rests on (`summary_source`, docs/adr/0085), where the page shows the description.
    described = _http_address((reg.get(key) or {}).get("summary_source")) if etype == "product" and about else ""
    record = components.pairs([
        ("Described by", f'<a href="{_escape(described)}" target="_blank" rel="noopener noreferrer">{_escape(urllib.parse.urlsplit(described).netloc)}</a>' if described else ""),
        ("CPE", code("cpe")), ("Package URL", code("purl")), *pivots, *where,
        ("Sourcing", "The finding rests on one source" if single == len(subjects) == 1 else f"{single} of {len(subjects)} findings {'rests' if single == 1 else 'rest'} on one source" if single else ""),
        ("Public record", cve_history.record_html(key, row) if is_cve else ""),
        # Every CVE has this link, and it is a search: "listed" stands only where the catalogue or a source says so.
        ("KEV catalogue", next((f'{listed}<a href="{_escape(_safe_url(r["url"]))}" target="_blank" rel="noopener noreferrer">Search the KEV catalogue</a>'
                                for r in entity.get("external_refs") or [] if "kev" in str(r.get("label") or "").lower()), "")),
    ]) + _entity_weeks(entity) + ("" if is_cve or is_connected(entity) else f'<p class="btns">{_graph_button(entity, prefix)}</p>')
    body = "\n".join(x for x in (
        components.finding_head(heading, margin=margin),
        render_entity_tasks(entity, subjects, prefix=prefix),
        components.section("Facts", lead + components.facts_block(facts)) if lead or facts else "",
        render_cve_by_finding(cve_statements(key, subjects), prefix=prefix) if is_cve else "",
        cve_history.render_block(triage, prefix=prefix, site_url=site_url, run_url=_run_path) if is_cve and triage else "",
        render_entity_findings(entity, subjects, prefix=prefix, empty_text=f"No finding is about this {(_type_word(etype) or 'name').lower() if not is_cve else 'CVE'} yet."),
        render_entity_guidance(entity, subjects, prefix=prefix),
        render_entity_attack_section(entity, prefix=prefix, by_id=by_id),
        render_entity_relations(entity, prefix=prefix, by_id=by_id),
        render_entity_sources(entity, prefix=prefix, by_id=by_id),
        components.section("Record", record, id="record", data={"data-region": "record"}) if record else "",
    ) if x)
    page_title = _site_title(f"{heading}: exploitation and fix" if is_cve else f"{title}: findings, techniques and links" if entity.get("techniques") else f"{title}: findings and links")
    if is_cve:
        hot = next((re.sub(r"<[^>]*>", "", v) for k, v, _c in facts if k == "Exploited"), "")
        fix = next((re.sub(r"<details.*", "", v, flags=re.S) for k, v, _c in facts if k == "Fix"), "")
        said = " ".join(unescape(f"{heading}. Exploited: {hot[:1].lower() + hot[1:]}. Fix: {re.sub(r'<[^>]*>', '', fix)}.").replace("..", ".").split())
        description = components.cut_sentence(f"{said} {about or (_entry_name(subjects[0]) if subjects else '')}".strip())
    else:
        description = _about_entity(entity, subjects)
    section = ("Vulnerabilities", "vulnerabilities/") if is_cve else ("Entities", "entities/")
    return base_template(
        title=page_title,
        active_page=section[1].rstrip("/"),
        description=description,
        body=mask_secrets(body) if triage else body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "breadcrumb": [(SITE_NAME, site_url), (section[0], site_url + section[1]), (key if is_cve else title, canonical)],
            "json_ld": [_ld_collection(name=page_title, description=description, canonical=canonical, site_url=site_url,
                                       items=[(site_url + entry_url_path(e), e.get("title") or e["id"]) for e in subjects])],
        },
    )


# === MITRE ATT&CK LAYER =================================================
#
# attack/enterprise-attack.json (written by tools/attack_data.py, contract
# in attack/README.md) pins the ATT&CK release the whole site renders
# against — tactic table, technique names, definitions, lifecycle flags.
# Entity/CVE → technique mappings are DERIVED, evidence-bound: the union of
# each referencing entry's `techniques[]` frontmatter and its in-prose
# T-ids (`content_model.entry_technique_ids`), revoked ids resolved forward.
# Everything below degrades to nothing when the dataset is absent so the
# site still builds — tools/check_run.py is what FAILs a missing dataset.

# The pinned dataset is never hand-edited (attack/README.md); MITRE's own
# technique prose carries em dashes, so it takes the same rewrite as
# every other string this site renders.
ATTACK = _dedash_value(content_model.load_attack_dataset() or {})
ATTACK_TECHNIQUES: dict[str, dict[str, Any]] = ATTACK.get("techniques") or {}
ATTACK_TACTICS: list[dict[str, Any]] = ATTACK.get("tactics") or []
ATTACK_VERSION: str = str(ATTACK.get("attack_version") or "")
NAVIGATOR_LAYER_VERSION = "4.5"   # layer-format version understood by the
                                  # ATT&CK Navigator (mitre-attack/attack-navigator)


def techniques_by_entry(entries: list[dict[str, Any]]) -> dict[str, list[str]]:
    """{entry id: [technique ids]} for every entry, empty without a dataset."""
    if not ATTACK_TECHNIQUES:
        return {}
    return {
        e["id"]: content_model.entry_technique_ids(e, ATTACK_TECHNIQUES)
        for e in entries
    }


def attack_technique_label(tid: str) -> str:
    """Navigator-style display name: sub-techniques as `Parent: Sub`."""
    rec = ATTACK_TECHNIQUES.get(tid) or {}
    name = str(rec.get("name") or tid)
    if rec.get("subtechnique"):
        parent = ATTACK_TECHNIQUES.get(str(rec.get("parent") or "")) or {}
        if parent.get("name"):
            return f"{parent['name']}: {name}"
    return name


def group_techniques_by_tactic(tids: list[str]) -> list[tuple[dict[str, Any], list[str]]]:
    """[(tactic record, [technique ids])] in official matrix order; a
    technique appears under every tactic it maps (like the Navigator).
    Ids the pinned dataset does not know land under a synthetic
    `unmapped` bucket at the end instead of being dropped."""
    buckets: dict[str, list[str]] = {t["shortname"]: [] for t in ATTACK_TACTICS}
    unmapped: list[str] = []
    for tid in sorted(tids):
        rec = ATTACK_TECHNIQUES.get(tid)
        placed = False
        for short in (rec or {}).get("tactics") or []:
            if short in buckets:
                buckets[short].append(tid)
                placed = True
        if not placed:
            unmapped.append(tid)
    out: list[tuple[dict[str, Any], list[str]]] = [
        (t, buckets[t["shortname"]]) for t in ATTACK_TACTICS if buckets[t["shortname"]]
    ]
    if unmapped:
        out.append((
            {"shortname": "unmapped", "name": "Not in pinned ATT&CK release",
             "id": "", "definition": "", "url": ""},
            unmapped,
        ))
    return out


def render_entity_attack_section(entity: dict[str, Any], *, prefix: str, by_id: dict[str, dict[str, Any]] | None = None) -> str:
    """The techniques that findings show for the entity: each one once, in
    matrix order, with every tactic it serves. Its id opens the definition on
    the ATT&CK page. Behind one line stand the findings that show each, then
    the way to the matrix and the Navigator layer."""
    tech: dict[str, list[str]] = entity.get("techniques") or {}
    if not tech or not ATTACK_TECHNIQUES:
        return ""
    tactics: dict[str, list[str]] = {}
    for tac, tids in group_techniques_by_tactic(list(tech)):
        for tid in tids:
            tactics.setdefault(tid, []).append(str(tac.get("name") or ""))
    code = lambda tid: f'<a class="id" href="{prefix}attack/#{_escape(tid)}">{_escape(tid)}</a>'  # noqa: E731

    def state(tid: str) -> str:
        rec = ATTACK_TECHNIQUES.get(tid) or {}
        return "revoked by MITRE" if rec.get("revoked") else "deprecated by MITRE" if rec.get("deprecated") else ""
    items = [(code(tid), _escape(attack_technique_label(tid)), _escape(", ".join(x for x in (*tacs, state(tid)) if x))) for tid, tacs in tactics.items()]
    cut_at = TECHNIQUE_ROWS if len(items) > TECHNIQUE_ROWS + 2 else len(items)
    body = components.names(items[:cut_at])
    if items[cut_at:]:
        body += components.closed_block(f"{len(items) - cut_at} more techniques", components.names(items[cut_at:]))

    def shown(tid: str) -> str:
        ids = sorted(set(tech[tid]), reverse=True)
        return ", ".join(_entry_link(x, by_id or {}, prefix) for x in ids[:6]) + (f" and {len(ids) - 6} older" if len(ids) > 6 else "")
    found = len({x for ids in tech.values() for x in ids})
    if found > 1:  # a single one stands above, in the list of findings
        body += components.closed_block(f"The {found} findings that show them", components.names((code(tid), shown(tid), "") for tid in tactics))
    main = sum(not (ATTACK_TECHNIQUES.get(tid) or {}).get("subtechnique") for tid in tactics)
    matrix = f'{prefix}attack/?sel={urllib.parse.quote(str(entity.get("key") or ""), safe="")}'
    return components.section("Techniques", body + '<p class="btns">' + components.link_button("Compare on the matrix", matrix)
                              + f'<a class="btn" href="attack-layer.json" download>Navigator layer</a></p>', id="attack", count=len(items),
                              note=f"{main} main, {len(items) - main} sub-techniques. MITRE ATT&CK v{ATTACK_VERSION}")


def attack_navigator_layer(entity: dict[str, Any], *, empty: bool = False) -> dict[str, Any] | None:
    """An ATT&CK Navigator layer (layer format 4.5) for one entity's
    evidence-bound techniques — score = number of published entries mapping
    the technique; comments carry the entry ids. Importable at
    https://mitre-attack.github.io/attack-navigator/ . None without a
    technique, or with `empty` a layer that holds none."""
    tech: dict[str, list[str]] = entity.get("techniques") or {}
    if not ATTACK_VERSION or not (tech or empty):
        return None
    max_score = max((len(v) for v in tech.values()), default=1)
    records: list[dict[str, Any]] = []
    parents_with_subs: set[str] = set()
    for tid, eids in sorted(tech.items()):
        uniq = sorted(set(eids))
        records.append({
            "techniqueID": tid,
            "score": len(uniq),
            "comment": "entries: " + ", ".join(uniq),
        })
        rec = ATTACK_TECHNIQUES.get(tid) or {}
        if rec.get("subtechnique") and rec.get("parent"):
            parents_with_subs.add(str(rec["parent"]))
    scored = {r["techniqueID"] for r in records}
    for r in records:
        if r["techniqueID"] in parents_with_subs:
            r["showSubtechniques"] = True
    for parent in sorted(parents_with_subs - scored):
        records.append({"techniqueID": parent, "showSubtechniques": True})
    return {
        "name": f"{entity.get('title') or entity.get('key')}, {SITE_NAME} coverage",
        "versions": {
            "attack": ATTACK_VERSION.split(".")[0],
            "layer": NAVIGATOR_LAYER_VERSION,
            "navigator": "5.1.0",
        },
        "domain": "enterprise-attack",
        "description": (
            f"Evidence-bound MITRE ATT&CK techniques observed in {SITE_NAME} "
            f"entries referencing {entity.get('title') or entity.get('key')}. "
            "Score = number of published entries mapping the technique. "
            f"Pinned dataset: ATT&CK v{ATTACK_VERSION}."
        ),
        "sorting": 3,
        "layout": {"layout": "side", "showID": True, "showName": True},
        "hideDisabled": False,
        "techniques": records,
        "gradient": {
            "colors": ["#ffe766", "#ff6666"],
            "minValue": 0,
            "maxValue": max_score,
        },
        "legendItems": [],
        "metadata": [
            {"name": "source", "value": SITE_NAME},
            {"name": "entity", "value": str(entity.get("key") or "")},
            {"name": "attack_version", "value": ATTACK_VERSION},
        ],
    }


def entry_navigator_layer(entry: dict[str, Any]) -> dict[str, Any] | None:
    """The ATT&CK Navigator layer of one finding: every technique the entry
    maps (entry_technique_ids, revoked ids resolved forward), score 1 each,
    written beside the entry page as attack-layer.json. A responder loads it
    into the Navigator to lay one campaign or exploit chain over their own
    detection coverage layer."""
    eid = str(entry.get("id") or "")
    tids = content_model.entry_technique_ids(entry, ATTACK_TECHNIQUES)
    if not eid or not tids:
        return None
    title = str(entry.get("title") or eid)
    layer = attack_navigator_layer({"key": eid, "title": title,
                                    "techniques": {t: [eid] for t in tids}})
    if layer is None:
        return None
    layer["name"] = f"{title}, {SITE_NAME}"[:250]
    layer["description"] = (
        f"MITRE ATT&CK techniques mapped by the {SITE_NAME} entry {eid}. "
        f"Pinned dataset: ATT&CK v{ATTACK_VERSION}."
    )
    layer["metadata"] = [
        {"name": "source", "value": SITE_NAME},
        {"name": "entry", "value": eid},
        {"name": "attack_version", "value": ATTACK_VERSION},
    ]
    return layer


# The /attack/ page's static Navigator layers: (file label, days or None
# for the whole store, link text). Score = entries mapping the technique
# whose latest activity falls inside the window.
ATTACK_WINDOW_LAYERS: tuple[tuple[str, int | None, str], ...] = (
    ("7d", 7, "last 7 days"),
    ("30d", 30, "last 30 days"),
    ("all", None, "whole store"),
)


def window_navigator_layers(
    entries: list[dict[str, Any]],
    tech_by_entry: dict[str, list[str]],
    *,
    ref: datetime,
) -> list[tuple[str, str, int, dict[str, Any]]]:
    """[(file name, link text, technique count, layer)] for every
    ATTACK_WINDOW_LAYERS window. A window without a technique has an empty
    layer, because /feeds/, /hunt/ and llms.txt name each file. A detection engineer lays the window's layer over their own coverage
    layer to see which techniques the brief reported that they cannot
    see."""
    out: list[tuple[str, str, int, dict[str, Any]]] = []
    for label, days, text in ATTACK_WINDOW_LAYERS:
        cutoff = (ref - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ") if days else ""
        usage: dict[str, list[str]] = defaultdict(list)
        for e in entries:
            eid = str(e.get("id") or "")
            if days and (content_model.entry_activity_ts(e) or "") < cutoff:
                continue
            for tid in tech_by_entry.get(eid) or []:
                usage[tid].append(eid)
        layer = attack_navigator_layer({"key": f"window:{label}",
                                        "title": text, "techniques": dict(usage)}, empty=True)
        if layer is None:
            continue
        n_entries = len({eid for v in usage.values() for eid in v})
        # A store-wide technique can carry hundreds of entries: the comment
        # keeps the newest 25 ids (ids start with the date) and a count.
        for rec in layer["techniques"]:
            ids = sorted(set(usage.get(rec["techniqueID"]) or []), reverse=True)
            if len(ids) > 25:
                rec["comment"] = (f"{len(ids)} entries, newest: "
                                  + ", ".join(ids[:25]))
        scope = (f"entries with activity in the {text} up to "
                 f"{ref.strftime('%Y-%m-%d %H:%M')} UTC") if days else "every published entry"
        layer["name"] = f"{SITE_NAME} ATT&CK coverage, {text}"
        layer["description"] = (
            f"MITRE ATT&CK techniques mapped by {n_entries} {SITE_NAME} "
            f"{'entry' if n_entries == 1 else 'entries'}: {scope}. Score = number "
            f"of entries mapping the technique. Pinned dataset: ATT&CK v{ATTACK_VERSION}."
        )
        layer["metadata"] = [
            {"name": "source", "value": SITE_NAME},
            {"name": "window", "value": label},
            {"name": "generated_at", "value": ref.strftime("%Y-%m-%dT%H:%M:%SZ")},
            {"name": "attack_version", "value": ATTACK_VERSION},
        ]
        out.append((f"layer-{label}.json", text, len(usage), layer))
    return out


def build_attack_data_payload(
    entities_list: list[dict[str, Any]], *, generated_at: str
) -> dict[str, Any]:
    """data/attack.json — the client-side dataset for /attack/'s overlap
    view (assets/js/attack.js): the pinned release's active technique
    universe + matrix order, and every entity's derived technique counts.
    Definitions stay server-rendered (they live in the page HTML), keeping
    this payload lean."""
    techniques: dict[str, dict[str, Any]] = {}
    for tid, rec in ATTACK_TECHNIQUES.items():
        if rec.get("revoked") or rec.get("deprecated"):
            continue
        techniques[tid] = {
            "name": rec.get("name"),
            "tactics": list(rec.get("tactics") or []),
            "parent": rec.get("parent"),
        }
    ents: list[dict[str, Any]] = []
    for ent in entities_list:
        tech = ent.get("techniques") or {}
        if not tech or ent.get("merged_into"):
            continue
        ents.append({
            "key": ent["key"],
            "type": ent.get("type") or "",
            "title": ent.get("title") or ent["key"],
            "techniques": {tid: len(set(eids)) for tid, eids in sorted(tech.items())},
        })
    ents.sort(key=lambda r: (-len(r["techniques"]), str(r["title"]).lower()))
    return {
        "attack_version": ATTACK_VERSION,
        "generated_at": generated_at,
        "tactics": [
            {"id": t.get("id"), "shortname": t.get("shortname"), "name": t.get("name")}
            for t in ATTACK_TACTICS
        ],
        "techniques": techniques,
        "entities": ents,
    }


def build_search_index(*, day_pages: Any, days: dict[str, list[dict[str, Any]]], entries: list[dict[str, Any]],
                       entities: list[dict[str, Any]], attack_usage: dict[str, list[str]],
                       sources: list[dict[str, Any]], history_rows: list[dict[str, Any]] = (),
                       states: dict[str, str] | None = None) -> list[dict[str, Any]]:
    """data/search.json, one row per page. `title` is the name the page
    carries, `meta` the grey line of a result, `text` more words to find a
    finding by, `at` the day it last changed and `hot` 1 when it is
    critical or exploited. search.js ranks by kind, then by these.
    `history_rows` are the CVEs without an entry (cve_history.index_row),
    `states` their triage state in words. A lead or a drop is never hot. A
    record without a page leads to where its address leads, a merged one gives
    its place to its survivor."""
    idx: list[dict[str, Any]] = []
    small = {str(r["id"]) for r in history_rows}
    for day in sorted(day_pages, reverse=True):
        day_ops = days.get(day, [])
        tldr = select_tldr_entries(day_ops, cap=1)
        idx.append({
            "kind": "day", "id": day, "title": f"Daily brief {components.date_words(day)}",
            "hint": (tldr[0].get("headline") or "")[:240] if tldr else "",
            "meta": _plural(len(day_ops), "finding"), "at": day,
            "route": f"daily/{day}/",
            "tags": sorted({c for e in day_ops for c in entry_cve_ids(e)})[:6],
        })
    for e in entries:
        exploited = any(reader_view.is_exploited(c) for c in e.get("cves") or [] if isinstance(c, dict))
        at = (content_model.entry_activity_ts(e) or str(e.get("discovered_at") or ""))[:10]
        name = _entry_name(e)
        long = str(e.get("title") or "")
        idx.append({
            "kind": "entry", "id": e["id"], "title": name, "hint": (e.get("summary") or "").strip()[:240],
            "text": " ".join(x for x in (
                long if long != name else "",
                " ".join(str(p.get("product") if isinstance(p, dict) else p) for p in e.get("affected_products") or []),
                *entry_tasks(e)) if x)[:400],
            "meta": ", ".join(x for x in (_pri_of(e), "exploited" if exploited else "",
                                          reader_view.fix_state(e)[0] if e.get("cves") else "", components.date_words(at)) if x),
            "at": at, "hot": int(exploited or _pri_of(e) == "critical"),
            "route": entry_url_path(e),
            "tags": list(e.get("tags") or [])[:4] + entry_cve_ids(e)[:4],
        })
    for ent in entities:
        if ent.get("merged_into") or ent["key"] in small:
            continue
        cve = ent.get("type") == "cve"
        exploited = bool((ent.get("cve_facts") or {}).get("exploited"))
        listed = cve and ent["key"] in _KEV["listed"]
        title = ent.get("title") or ent["key"]
        last = str(ent.get("last_covered") or "")[:10]
        idx.append({
            "kind": "entity", "id": ent["key"],
            "title": f"{ent['key']}: {_clip_words(title, 120)}" if cve and title != ent["key"] else title,
            "hint": "", "meta": ", ".join(x for x in (
                _type_word(ent.get("type")), "exploited" if exploited else "in CISA KEV" if listed else "", f"last finding {components.date_words(last)}" if last else "") if x),
            "at": last, "hot": int(exploited or listed),
            "route": _entity_url(str(ent["key"])),
            "tags": [ent.get("type") or ""] + (ent.get("flags") or []),
        })
    for row in history_rows:
        idx.append({
            "kind": "entity", "id": row["id"], "title": f"{row['id']}: {row['title']}" if row["title"] else row["id"],
            "hint": "", "meta": f"{_type_word('cve')}, {(states or {}).get(row['id'], '').lower()}, not reviewed, {components.date_words(row['last_covered'])}",
            "at": row["last_covered"], "hot": 0, "route": f"entities/{row['id']}/", "tags": ["cve"],
        })
    for tid in sorted(attack_usage):
        rec = ATTACK_TECHNIQUES.get(tid) or {}
        idx.append({
            "kind": "technique", "id": tid, "title": f"{tid} {attack_technique_label(tid)}",
            "hint": str(rec.get("definition") or "")[:240],
            "meta": f"ATT&CK technique, {_plural(len(attack_usage[tid]), 'finding')}",
            "route": f"attack/#{tid}", "tags": list(rec.get("tactics") or []),
        })
    for s in sources:
        idx.append({
            "kind": "source", "id": s["id"], "title": s.get("publisher") or s["id"],
            "hint": ", ".join(s.get("category") or []),
            "meta": f"Source, rated {s.get('reliability') or 'not yet'}",
            "route": f"sources/{urllib.parse.quote(s['id'], safe='')}/",
            "tags": (s.get("category") or []) + [s.get("reliability") or "", s.get("status") or ""],
        })
    return idx


ATTACK_NAMES = 8         # names and findings a technique lists, the counts say how many there are
ATTACK_FINDINGS = 5
_ATTACK_USERS = ("actor", "campaign", "malware", "tool")




def attack_text(definition: Any) -> str:
    """A technique's definition as plain text. The dataset writes code in
    HTML tags and backticks, and some of it escaped."""
    text = components.html.unescape(str(definition or "")).strip()
    return re.sub(r"`|</?(?:code|pre|br|p|b|i|em|strong)\b[^>]*>", "", text)


def render_attack_matrix_page(
    entities_list: list[dict[str, Any]],
    attack_usage: dict[str, list[str]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    window_layers: list[tuple[str, str, int]] | None = None,
    entries_by_id: dict[str, dict[str, Any]] | None = None,
    since: str = "",
) -> str:
    """/attack/ · the techniques of the findings. One part for each tactic
    with a cell for each technique, its number of findings in the cell, then
    one closed block for each technique (what it is, who uses it, which
    findings show it). It opens on the findings with activity after `since`
    (30 days). attack.js switches to all findings, opens a technique in a
    dialog and compares names. `attack_usage` is {technique id: [entry ids]}."""
    c, by_id = components, entries_by_id or {}

    def page(body: str, head: str = "") -> str:
        scripts = "".join(f'<script defer src="{prefix}assets/js/{f}.js?v={cachebust}"></script>' for f in ("pick", "attack"))
        return base_template(
            title=f"ATT&CK matrix · {SITE_NAME}",
            description="Which MITRE ATT&CK techniques the findings show, how often, and who uses them.",
            body=c.page_head("ATT&CK", "The techniques our findings show, and how often.", body=head) + body,
            canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix, active_page="attack",
            extra_head=scripts, seo={"breadcrumb": [(SITE_NAME, site_url), ("ATT&CK matrix", canonical)]})

    if not ATTACK_TECHNIQUES:
        return page(c.section("Matrix", c.empty("The list of techniques is missing from this build, so the matrix cannot be shown.")))
    recent = {eid for eid, e in by_id.items() if (content_model.entry_activity_ts(e) or "") >= since}
    active = {tid: rec for tid, rec in ATTACK_TECHNIQUES.items() if not rec.get("revoked") and not rec.get("deprecated")}
    children: dict[str, list[str]] = defaultdict(list)
    for tid, rec in active.items():
        if rec.get("subtechnique") and rec.get("parent"):
            children[str(rec["parent"])].append(tid)

    def findings_of(tid: str) -> set[str]:
        """The findings with a technique or one of its sub-techniques."""
        return {eid for t in (tid, *children.get(tid, [])) for eid in attack_usage.get(t) or []}

    def out_link(url: Any, text: str) -> str:
        return f'<a href="{_escape(_safe_url(str(url or "")))}" target="_blank" rel="noopener noreferrer">{_escape(text)}</a>'

    # --- the matrix -----------------------------------------------------------
    listed: set[str] = set(attack_usage)
    tactics = ""
    for tac in ATTACK_TACTICS:
        parents = sorted((tid for tid, rec in active.items()
                          if not rec.get("subtechnique") and tac["shortname"] in (rec.get("tactics") or [])),
                         key=lambda t: str(active[t].get("name") or t).lower())
        cells, never, shown = [], [], 0
        for tid in parents:
            ever, name = findings_of(tid), str(active[tid].get("name") or tid)
            if not ever:
                never.append((out_link(active[tid].get("url"), name), "", f'<span class="id">{_escape(tid)}</span>'))
                continue
            listed.add(tid)
            n = len(ever & recent) if recent else len(ever)
            shown += bool(n)
            cells.append(c.matrix_cell(tid, name, n, total=len(ever), subs=children.get(tid, [])))
        body = c.matrix(cells) + f'<p data-none{"" if not shown else " hidden"}>No finding of this time shows one of these techniques.</p>'
        if never:
            body += c.closed_block(f'{_plural(len(never), "main technique")} never seen', c.names(never))
        tactics += c.section(
            str(tac.get("name") or ""), body, id=str(tac.get("id") or ""), note=f'Tactic {tac.get("id") or ""}', data={"data-tactic": True},
            side_html=f'<p><span data-seen>{shown}</span> of {_plural(len(parents), "main technique")} shown'
                      f'<span data-earlier>{f", {len(cells) - shown} more seen earlier" if len(cells) > shown else ""}</span></p>')

    # --- one closed block for each technique ----------------------------------
    # A sub-technique counts into its main one here too, as in the cells.
    holders: dict[str, list[tuple[int, dict[str, Any]]]] = defaultdict(list)
    for ent in entities_list:
        if not ent.get("merged_into"):
            of: dict[str, set[str]] = defaultdict(set)
            for tid, eids in (ent.get("techniques") or {}).items():
                for t in {tid, str((ATTACK_TECHNIQUES.get(tid) or {}).get("parent") or tid)}:
                    of[t].update(eids)
            for tid, ids in of.items():
                holders[tid].append((len(ids), ent))
    tactic_names = {t["shortname"]: str(t.get("name") or "") for t in ATTACK_TACTICS}

    def about(tid: str) -> str:
        rec = ATTACK_TECHNIQUES.get(tid) or {}
        eids = sorted(findings_of(tid), reverse=True)
        ranked = sorted(holders[tid], key=lambda r: (-r[0], str(r[1].get("title") or "").lower()))
        subs = [s for s in children.get(tid, []) if attack_usage.get(s)]
        fwd = str(rec.get("revoked_by") or "")
        state = (f"MITRE withdrew this technique{f' in favour of {fwd}' if fwd else ''}." if rec.get("revoked")
                 else "MITRE no longer maintains this technique." if rec.get("deprecated") else "")
        body = f"<p>{_escape(state)}</p>" if state else ""
        definition = attack_text(rec.get("definition"))
        body += f"<p>{components.keep_paths_whole(definition)}</p>" if definition else ""
        where = ", ".join(tactic_names[s] for s in rec.get("tactics") or [] if s in tactic_names)
        body += f'<p class="small">{_escape(where) + ". " if where else ""}{out_link(rec["url"], "Read it at MITRE") if rec.get("url") else ""}</p>'
        if children.get(tid):
            body += f'<h3>Sub-techniques, {len(subs)} of {len(children[tid])} seen</h3><p class="small">A finding with one of them counts for this technique too.</p>' + c.names(
                (f'<a href="#{_escape(s)}">{_escape(str(ATTACK_TECHNIQUES[s].get("name") or s))}</a>', f'<span class="id">{_escape(s)}</span>',
                 _plural(len(set(attack_usage[s])), "finding")) for s in subs)
        # An actor uses a technique. A product or a CVE is attacked with it.
        for head_, who in (("Used by", [r for r in ranked if r[1].get("type") in _ATTACK_USERS]),
                           ("Other names in these findings", [r for r in ranked if r[1].get("type") not in _ATTACK_USERS])):
            if not who:
                continue
            body += f'<h3>{head_}{f", {ATTACK_NAMES} of {len(who):,}" if len(who) > ATTACK_NAMES else ""}</h3>' + c.names(
                (f'<a href="{_entity_url(str(ent["key"]), prefix=prefix)}">'
                 f'{_escape(str(ent["key"] if ent.get("type") == "cve" else ent.get("title") or ent["key"]))}</a>', "", _plural(n, "finding"))
                for n, ent in who[:ATTACK_NAMES])
        if eids:
            body += f'<h3>{f"The newest {ATTACK_FINDINGS} of {len(eids):,} findings" if len(eids) > ATTACK_FINDINGS else _plural(len(eids), "finding")}</h3>' + c.names(
                (f'<a href="{prefix}{_escape(entry_url_path(by_id[e]) if e in by_id else f"entries/{e}/")}">'
                 f'{_escape(_entry_name(by_id[e]) if e in by_id else e)}</a>', "", c.time_tag(e[:10])) for e in eids[:ATTACK_FINDINGS])
        return f'<div class="body" data-about>{body}</div>'

    rows = "".join(c.closed_block(f"{tid} {attack_technique_label(tid)}", about(tid), id=tid) for tid in sorted(listed))
    directory = c.section("Every technique seen", c.closed_block(
        f"{_plural(len(listed), 'technique and sub-technique', 'techniques and sub-techniques')} with what it is, who uses it and its findings", rows) if rows
        else c.empty("No finding names a technique yet."), id="techniques")

    # --- compare --------------------------------------------------------------
    compare = c.section("Compare", (
        c.picker("Find a name", id="atk-q", hint="Actor, campaign, malware or CVE", picked="Names in the comparison")
        + f'<div data-atk-modes hidden>{c.choice("Show", "atk-mode", (("any", "Of any name"), ("overlap", "Of two or more"), ("all", "Of all names")), on=("any",))}</div>'
        + '<p role="status" data-atk-status></p>'
        + f'<div class="btns" data-atk-actions hidden>{c.button("Save as Navigator layer", data={"data-atk-export": True}, js=True)}'
        + f'{c.button("Clear", data={"data-atk-clear": True}, js=True)}</div>'),
        id="compare", note="See which techniques up to 8 names share", data={"data-attack-compare": True, "hidden": True})

    # --- how to read it -------------------------------------------------------
    seen = [t for t in attack_usage if t in active]
    sub_seen = sum(bool(active[t].get("subtechnique")) for t in seen)
    mapped = sum(bool(e.get("techniques")) and not e.get("merged_into") for e in entities_list)
    layers = c.names((f'<a href="{_escape(fname)}" download>{_escape(text)}</a>', "", "Navigator layer") for fname, text, _n in window_layers or [])
    how = c.section("About this page", c.closed_block("How to read it", c.prose(
        "<p>A finding counts for a technique when it names the technique or one of its sub-techniques. The number in a cell says how many "
        "findings do, and a darker cell means more.</p>"
        "<p>A technique never seen here says nothing about whether attackers use it. It only means that no finding here named it.</p>"
        f"<p>{len(seen)} of {len(active)} techniques and sub-techniques are in a finding: {len(seen) - sub_seen} of "
        f"{sum(not r.get('subtechnique') for r in active.values())} main ones and {sub_seen} sub-techniques. "
        f"{mapped:,} names can be compared.</p>"))
        + layers + f'<p class="small">MITRE ATT&amp;CK Enterprise v{_escape(ATTACK_VERSION)}, '
        f'{c.time_tag(str(ATTACK.get("upstream_modified") or "")[:10])}. Definitions © '
        f'{out_link("https://attack.mitre.org/resources/legal-and-branding/terms-of-use/", "The MITRE Corporation")}.</p>')
    island = ('<script type="application/json" id="attack-config">' + _escape_json_island(json.dumps(
        {"data_url": "data/attack.json", "max_selection": 8, "steps": list(c.HEAT_STEPS)}, sort_keys=True)) + "</script>")
    head = (f'<div data-atk-span>{c.choice("Count", "span", (("n", "Last 30 days"), ("all", "All findings")), on=("n",))}</div>'
            + c.heat_legend("Findings in a cell", data={"data-atk-legend": True}))
    return page(compare + tactics + directory + how + island, head)


# === THREAT GRAPH (/graph/ + data/graph.json) ==========================


def build_graph_payload(
    entities_list: list[dict[str, Any]],
    entries_by_entity_key: dict[str, list[dict[str, Any]]],
    co: dict[str, dict[str, int]],
    *,
    generated_at: str,
) -> dict[str, Any]:
    """data/graph.json — the full threat graph for /graph/ (assets/js/graph.js).

    Nodes: every canonical registry entity, every CVE connected to at least
    one entity, and every ATT&CK technique with at least one entity mapping
    (techniques are a toggleable layer). Edges carry their derivation
    (docs/pipeline.md § Relationships): `relation` = curated typed edge with
    its source entry; `co-occurrence` / `cve` / `technique` = derived,
    with the supporting entry ids/counts. Derived edges obey the
    `derived_edge_qualified` evidence gate — the `co` index is already
    filtered by `compute_related_entities`, and the per-edge supporting
    entry lists here apply the same gate, so an edge never cites a weekly
    recap or report roundup as its evidence. The client renders curated
    and derived edges distinctly and can answer "why does this edge
    exist?" for every line it draws."""
    by_key = {e["key"]: e for e in entities_list}
    entity_nodes: dict[str, dict[str, Any]] = {}
    for ent in entities_list:
        if ent.get("type") == "cve" or ent.get("merged_into"):
            continue
        entity_nodes[ent["key"]] = {
            "id": ent["key"],
            "kind": "entity",
            "type": ent.get("type") or "",
            "label": ent.get("title") or ent["key"],
            "nexus": ent.get("nexus") or None,
            "entries": len(ent.get("appearances") or []),
            "first": ent.get("first_covered") or None,
            "last": ent.get("last_covered") or None,
        }

    edges: list[dict[str, Any]] = []
    curated_pairs: set[frozenset[str]] = set()
    for ent in entities_list:
        for rel in ent.get("relations") or []:
            to = str(rel.get("to") or "")
            rtype = str(rel.get("type") or "")
            spec = content_model.RELATION_TYPES.get(rtype)
            if spec is None or ent["key"] not in entity_nodes or to not in entity_nodes:
                continue
            curated_pairs.add(frozenset((ent["key"], to)))
            edges.append({
                "source": ent["key"],
                "target": to,
                "kind": "relation",
                "type": rtype,
                "label": spec["label"],
                "inverse": spec["inverse"],
                "symmetric": spec["symmetric"],
                "entry": rel.get("source") or "",
                "note": rel.get("note") or "",
                "count": co.get(ent["key"], {}).get(to, 0),
            })

    # Derived edges. `co` covers every attachment surface (explicit keys +
    # word-boundary phrase matches + CVE ids), so slice it by node class.
    cve_nodes: dict[str, dict[str, Any]] = {}

    def _cve_exploited(cid: str) -> bool:
        for e in entries_by_entity_key.get(cid, []):
            for c in e.get("cves") or []:
                if isinstance(c, dict) and c.get("id") == cid and \
                        "exploited" in (c.get("status") or []):
                    return True
        return False

    seen_pairs: set[frozenset[str]] = set()
    for a, others in sorted(co.items()):
        for b, n in sorted(others.items()):
            pair = frozenset((a, b))
            if len(pair) != 2 or pair in seen_pairs:
                continue
            seen_pairs.add(pair)
            a_is_ent, b_is_ent = a in entity_nodes, b in entity_nodes
            a_is_cve = content_model.CVE_ID_RE.match(a) is not None
            b_is_cve = content_model.CVE_ID_RE.match(b) is not None
            shared = sorted(
                {e["id"] for e in entries_by_entity_key.get(a, []) if derived_edge_qualified(e)}
                & {e["id"] for e in entries_by_entity_key.get(b, []) if derived_edge_qualified(e)},
                reverse=True,
            )[:6]
            if a_is_ent and b_is_ent:
                if pair in curated_pairs:
                    continue  # the typed edge already carries the count
                edges.append({
                    "source": a, "target": b, "kind": "co-occurrence",
                    "count": n, "entries": shared,
                })
            elif (a_is_ent and b_is_cve) or (b_is_ent and a_is_cve):
                ekey, cid = (a, b) if a_is_ent else (b, a)
                cent = by_key.get(cid)
                if cent is None:
                    continue
                if cid not in cve_nodes:
                    cve_nodes[cid] = {
                        "id": cid,
                        "kind": "cve",
                        "type": "cve",
                        "label": cid,
                        "title": cent.get("title") or cid,
                        "exploited": _cve_exploited(cid),
                        "entries": int(cent.get("entry_count") or 0),
                        "first": cent.get("first_covered") or None,
                        "last": cent.get("last_covered") or None,
                    }
                edges.append({
                    "source": ekey, "target": cid, "kind": "cve",
                    "count": n, "entries": shared,
                })
            # CVE↔CVE pairs (same-advisory clusters) are deliberately skipped.

    # ATT&CK technique layer (toggleable client-side; default off).
    tech_nodes: dict[str, dict[str, Any]] = {}
    for ent in entities_list:
        if ent["key"] not in entity_nodes:
            continue
        for tid, eids in sorted((ent.get("techniques") or {}).items()):
            rec = ATTACK_TECHNIQUES.get(tid) or {}
            if rec.get("revoked") or rec.get("deprecated"):
                continue
            if tid not in tech_nodes:
                tech_nodes[tid] = {
                    "id": tid,
                    "kind": "technique",
                    "type": "technique",
                    "label": tid,
                    "title": str(rec.get("name") or tid),
                    "entries": 0,  # filled below: number of mapped entities
                }
            edges.append({
                "source": ent["key"], "target": tid, "kind": "technique",
                "count": len(set(eids)), "entries": sorted(set(eids), reverse=True)[:6],
            })
    for tid, node in tech_nodes.items():
        node["entries"] = sum(
            1 for e in edges if e["kind"] == "technique" and e["target"] == tid
        )

    nodes = list(entity_nodes.values()) + list(cve_nodes.values()) + list(tech_nodes.values())
    for node in nodes:  # a name without a page of its own: where it stands
        if at := _ENTITY_ELSEWHERE.get(node["id"]):
            node["at"] = at
    return {
        "generated_at": generated_at,
        "relation_types": {
            t: {"label": s["label"], "inverse": s["inverse"], "symmetric": s["symmetric"]}
            for t, s in content_model.RELATION_TYPES.items()
        },
        "nodes": nodes,
        "edges": edges,
    }


def graph_names(graph_payload: dict[str, Any]) -> dict[str, Any]:
    """data/graph-names.json: [id, label, type, connections] of every node.
    The graph page searches these and loads graph.json on the first pick."""
    deg = Counter(x for e in graph_payload.get("edges") or [] if e.get("kind") != "technique"
                  for x in (e["source"], e["target"]))
    return {"generated_at": graph_payload.get("generated_at"),
            "nodes": [[n["id"], n["label"] + (f' {n["title"]}' if n.get("title") and n["title"] != n["label"] else ""),
                       n.get("type") or "", deg[n["id"]]] for n in graph_payload.get("nodes") or []]}


def render_graph_page(
    graph_payload: dict[str, Any],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
) -> str:
    """/graph/ · the graph of names. The page is a field to pick a name, the
    drawing with a list of the same connections (graph.js fills both after a
    pick), and the most connected names as links, which work without a script."""
    c = components
    nodes, edges = graph_payload.get("nodes") or [], graph_payload.get("edges") or []
    deg = Counter(x for e in edges if e.get("kind") != "technique" for x in (e["source"], e["target"]))
    kinds = Counter(str(e.get("kind")) for e in edges)
    ents = [n for n in nodes if n.get("kind") == "entity"]
    top = sorted(ents, key=lambda n: (-deg[n["id"]], n["label"].lower()))[:20]

    def pick(n: dict[str, Any]) -> str:
        return f'<a href="?focus={urllib.parse.quote(n["id"], safe="")}">{_escape(n["label"])}</a>'

    # Actors, campaigns and malware: what a look usually starts from.
    starts = sorted((n for n in ents if n["type"] in ("actor", "campaign", "malware")), key=lambda n: (-deg[n["id"]], n["id"]))[:6]
    present = {str(n.get("type") or "") for n in nodes}
    legend = [(t, _type_word(t)) for t in ("actor", "campaign", "malware", "tool", "incident", "product", "report", "trend", "policy",
                                           "cve", "technique") if t in present]
    view = (c.choice("Reach", "graph-reach", (("1", "1 step"), ("2", "2 steps"), ("all", "Everything")), on=("1",))
            + c.choice("Show", "graph-layer", (("entity", "Names"), ("cve", "CVEs"), ("technique", "Techniques")), on=("entity", "cve"))
            + c.choice("Lines", "graph-edges", (("relation", "Stated"), ("derived", "Same finding")), on=("relation", "derived"))
            + f'<div class="btns">{c.button("Start over", data={"data-graph-reset": True}, js=True)}</div>')
    head = (c.picker("Find a name", id="graph-q", hint="Actor, product, CVE or technique", picked="Starting points")
            + (f'<p data-graph-start>Or start with {", ".join(map(pick, starts))}.</p>' if starts else "")
            + '<p class="small" role="status" data-graph-note></p>'
            "<noscript><p>The graph needs JavaScript. The page of each name lists the same connections.</p></noscript>")
    rows = c.names((f'<a href="{_entity_url(n["id"], prefix=prefix)}">{_escape(n["label"])}</a>', "",
                    f'{_escape(_type_word(n["type"]))}, {_plural(deg[n["id"]], "connection")}, '
                    f'<a class="js" href="?focus={urllib.parse.quote(n["id"], safe="")}" aria-label="Show {_escape(n["label"])} in the graph">show in the graph</a>')
                   for n in top)
    how = c.section("About this page", c.closed_block("How to read it", c.prose(
        "<p>A solid line is a connection that a source states, such as “uses” or “attributed to”. The list names the finding behind it.</p>"
        "<p>A dashed line only means that both names stand in the same finding. It does not say that they belong together.</p>"
        "<p>The graph shows what connects to your starting points. Add the neighbours of a name, or widen the reach, to see more. "
        "“Path to” shows the shortest way between two names.</p>"
        f'<p>{len(ents):,} names, {sum(n.get("kind") == "cve" for n in nodes):,} CVEs, {sum(n.get("kind") == "technique" for n in nodes):,} techniques. '
        f'{kinds["relation"]:,} connections are stated and {kinds["co-occurrence"] + kinds["cve"]:,} come from the same finding. '
        f'<a href="{prefix}about/docs/pipeline/">How connections are recorded</a></p>')))
    island = ('<script type="application/json" id="graph-config">' + _escape_json_island(json.dumps(
        {"data_url": "data/graph.json", "names_url": "data/graph-names.json", "types": {t: w for t, w in legend},
         "nexus": {x: _facet_name(x) for x in sorted({str(n["nexus"]) for n in nodes if n.get("nexus")})}}, sort_keys=True)) + "</script>")
    scripts = "".join(f'<script defer src="{prefix}assets/js/{f}.js?v={cachebust}"></script>' for f in ("pick", "graph"))
    return base_template(
        title=f"Threat graph · {SITE_NAME}",
        description="How the actors, campaigns, malware, products, CVEs and techniques of the findings connect.",
        body=(c.page_head("Graph", "Pick a name and see what it is connected to.", body=head) + c.graph_box(legend, view_html=view)
              + (c.section("Most connected", rows, note=f"{len(top)} of {_plural(len(ents), 'name')}") if rows
                 else c.section("Most connected", c.empty("No name has a connection yet.")))
              + how + island),
        canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix, active_page="graph",
        extra_head=scripts, seo={"breadcrumb": [(SITE_NAME, site_url), ("Threat graph", canonical)]},
    )


# === SITE ASSETS COPY ==================================================

def copy_assets() -> None:
    """Copy site/assets to _site/assets via atomic_write_bytes so unchanged
    files aren't re-written. Strip sourceMappingURL from vendored libs in
    the deployed copy (kept pristine in source tree for HASHES integrity
    verification)."""
    src = SITE / "assets"
    dst = OUT / "assets"
    sourcemap_re = re.compile(rb"\n?//# sourceMappingURL=[^\n]+", re.MULTILINE)
    for src_path in src.rglob("*"):
        if not src_path.is_file():
            continue
        rel = src_path.relative_to(src)
        dst_path = dst / rel
        # Belt-and-braces size cap on every asset. Vendored JS lives in
        # site/assets/vendor/ and is also covered by the SHA-256 + SHA-384
        # check; the size cap here is the cheaper first check.
        size = src_path.stat().st_size
        if src_path.parent.name == "vendor" and size > MAX_VENDOR_BYTES:
            raise RuntimeError(
                f"refused: vendor asset {src_path} is {size} bytes, "
                f"exceeds cap of {MAX_VENDOR_BYTES}"
            )
        body = src_path.read_bytes()
        # A file with an integrity attribute reaches the browser byte for byte.
        if src_path.suffix == ".js" and src_path.parent.name == "vendor" and src_path.name != UMAMI_SCRIPT_FILE:
            cleaned = sourcemap_re.sub(b"", body)
            if cleaned != body:
                body = cleaned
        atomic_write_bytes(dst_path, body)
    for name, data in ICON_FILES.items():
        atomic_write_bytes(OUT / name, data)

    # Downstream branding assets (logos, favicon, fonts, custom.css) from
    # site/branding/ → _site/branding/. Docs stay out of the output.
    bsrc = BRANDING_ASSETS_DIR
    if bsrc.exists():
        for src_path in bsrc.rglob("*"):
            if not src_path.is_file() or src_path.suffix == ".md":
                continue
            size = src_path.stat().st_size
            if size > MAX_VENDOR_BYTES:
                raise RuntimeError(
                    f"refused: branding asset {src_path} is {size} bytes, "
                    f"exceeds cap of {MAX_VENDOR_BYTES}"
                )
            atomic_write_bytes(
                OUT / "branding" / src_path.relative_to(bsrc),
                src_path.read_bytes(),
            )


def cachebust_value() -> str:
    """A short content-hashed fingerprint over the JS + CSS assets +
    taxonomy + branding overrides. Deterministic across runs with the
    same inputs; identical to the pre-branding fingerprint while no
    branding override exists (empty theme, no site/branding/ assets)."""
    h = hashlib.sha256()
    for p in sorted((SITE / "assets").rglob("*")):
        if p.is_file() and p.suffix in (".js", ".css"):
            h.update(p.relative_to(SITE).as_posix().encode("utf-8"))
            h.update(b"\x00")
            h.update(p.read_bytes())
            h.update(b"\x00")
    tax = SITE / "taxonomy.yaml"
    if tax.exists():
        h.update(tax.read_bytes())
    if BRANDING_CSS:
        h.update(b"\x00branding.css\x00")
        h.update(BRANDING_CSS.encode("utf-8"))
    if BRANDING_ASSETS_DIR.exists():
        for p in sorted(BRANDING_ASSETS_DIR.rglob("*")):
            if p.is_file() and p.suffix != ".md":
                h.update(p.relative_to(SITE).as_posix().encode("utf-8"))
                h.update(b"\x00")
                h.update(p.read_bytes())
                h.update(b"\x00")
    return h.hexdigest()[:10]


# === SITEMAP / ROBOTS ==================================================

def write_sitemap(urls: list[tuple[str, str]], *, out_path: Path) -> None:
    """`urls` is a list of (loc, lastmod). Emit /sitemap.xml."""
    body = "".join(
        "<url>"
        f"<loc>{_escape(loc)}</loc>"
        + (f"<lastmod>{_escape(lastmod)}</lastmod>" if lastmod else "")
        + "</url>"
        for loc, lastmod in urls
    )
    atomic_write_text(
        out_path,
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + body
        + "</urlset>",
    )


def bulk_access_note() -> str:
    """Where an agent that wants everything goes, "" without a repository."""
    return (f"For bulk access, clone https://github.com/{github_repo()} instead of crawling this site."
            if github_repo() else "")


def write_robots(out_path: Path, *, sitemap_url: str) -> None:
    """Everything is open to every crawler. The note is a comment, no rule."""
    note = bulk_access_note()
    atomic_write_text(
        out_path,
        (f"# {note}\n" if note else "") + f"User-agent: *\nAllow: /\nSitemap: {sitemap_url}\n",
    )


def write_security_txt(out_path: Path, *, repo: str, expires: str, site_url: str) -> None:
    """RFC 9116 security.txt. Routes reports through GitHub Private
    Vulnerability Reporting so we never need to publish a contact email. The
    field is mandatory, so without a GitHub repository it names /about/."""
    contact = (
        f"# Report a vulnerability privately via GitHub PVR:\n"
        f"#   https://github.com/{repo}/security/advisories/new\n"
        f"# Repo Settings -> Code security -> Private vulnerability reporting\n"
        f"# must be enabled for the link above to accept submissions.\n"
        f"Contact: https://github.com/{repo}/security/advisories/new\n"
    ) if repo else f"Contact: {site_url}about/\n"
    body = (
        f"{contact}"
        f"Expires: {expires}\n"
        f"Preferred-Languages: en\n"
        f"Canonical: {site_url}.well-known/security.txt\n"
    )
    atomic_write_text(out_path, body)


def write_llms_txt(
    out_path: Path,
    *,
    site_url: str,
    counts: dict[str, int],
    latest_day: str | None,
    generated: str,
) -> None:
    """/llms.txt — the AI-agent site map (https://llmstxt.org convention).

    One fetch tells an agent what this site is, where the content lives,
    and which machine endpoints to prefer over HTML scraping. All identity
    values come from config/branding.yaml; the endpoint map mirrors the
    build's actual outputs (keep in sync with the module docstring)."""
    n = counts or {}
    note = bulk_access_note()
    note = f"\n{note}\n" if note else ""
    body = f"""# {SITE_NAME}

> {TAGLINE}. {HOME_META_DESCRIPTION}
{note}
Fully AI-generated cyber threat intelligence with no human review; every finding
cites its primary sources and carries a NATO Admiralty reliability/credibility
rating. Audience: Tier 2/3 incident responders, threat hunters and detection
engineers, and automated SOC/triage agents. No IOCs are published: entries are
TTP/behavior-level knowledge, ATT&CK-mapped in frontmatter. One permalink per
finding for its whole life; later developments and corrections are appended as
dated changelog records on the same entry, never as duplicates.
Generated {generated} · {n.get("entries", 0)} entries · {n.get("entities", 0)} entities · {n.get("cves", 0)} CVEs on file.

## Reading surfaces

- [Live brief]({site_url}): the landing page, what is new in the last 24 h plus the earlier findings an update changed the tasks or facts of, highest priority first
- [Daily briefs]({site_url}daily/): the settled record of each UTC day{f" (latest: {site_url}daily/{latest_day}/)" if latest_day else ""}
- [Recent changes]({site_url}changes/): every change to a published finding, newest day first, the ones that change what to do on top
- [Entries]({site_url}entries/YYYY-MM-DD/slug/): one permalink per finding with full changelog and revision history
- [Entities]({site_url}entities/): actors, campaigns, malware, incidents, with typed, sourced relationships
- [Vulnerabilities]({site_url}vulnerabilities/): new and changed CVEs from six public sources, each with its status (published entry, entry due, open lead, dropped, tracked), whose score it carries, who reports exploitation and which rule chose it. Rows are computed and not reviewed, only a published entry is researched. Filters stand in the address: status, exploited, score, days, family, q
- [ATT&CK]({site_url}attack/): technique coverage matrix, Navigator-layer exports
- [Hunt backlog]({site_url}hunt/): the Detection and Triage lines of every entry changed in the last 30 days, by priority
- [Threat model]({site_url}threat-model/): what the organization asks, what is coming up for it, how it expects to be attacked, and which exposures, techniques and incident themes weigh most for it, with the evidence and what the model does not know
- [Sources]({site_url}sources/): the curated source catalogue, reliability-rated
- [About]({site_url}about/): what this site is, how a finding is made and checked, how far to trust it, the documents and the instructions of the agents

## Machine endpoints (prefer these over scraping HTML)

- [actions.json]({site_url}data/actions.json): START HERE for "what do I do now". Every entry with a do-now task (actions[] or an immediate_action) changed in the last 14 days, any priority, critical first. Per item: id, permalink, markdown_url, priority, kind, headline, summary, last_changed_at, change (new|update|correction|improvement), immediate_action, actions[], exploited, kev, cves[{{id,cvss,cvss_note,cvss_version,status[],affected,fixed}}], affected_products[], product_keys[], techniques[], classification, verification. Act on a new id or a changed last_changed_at
- [cves.json]({site_url}data/cves.json): every CVE the store analyses, keyed by id: cvss (the base score as a string such as "9.8", or null), cvss_note (the scorer, CVSS version or a vendor rating, when stated), cvss_version (such as "4.0", or null), status_union[], exploited, kev, affected, fixed, by_entry[] (each entry's products, affected and fixed when the entries differ. affected and fixed then name each product before its text), products[], max_priority, entry_ids[], last_changed_at, triage, kev_since (the day of the CISA KEV listing, computed from the catalogue. exploited and kev are what the entries say). `kev_catalogue` has that day for every CVE on file. Its `mentions` map gives each CVE an entry only names in its text (no cves[] record) the ids of those entries: context, look there second
- [vulns/index.json]({site_url}data/vulns/index.json): NOT REVIEWED. Start here for the CVE rows: status and last read of each source, holes[], rules{{lead,entry}}, the list of well-known products, totals, counts[] by day of publication, words, and parts[]{{file,kind,day,rows,bytes,sha256}}, each beside this file. facts_parts[]{{file,kind,pub,lines,bytes,sha256,rows_listed,unread,damaged}} names the files with the facts lines for a tool that matches an inventory: the line of every row listed here, so of every CVE published on or after coverage.facts_complete_from and of an earlier one while its row is listed (coverage.facts_on_site is listed), or every line of the store (all). Every line stands in the repository under coverage.facts_store (state/cve_facts/, one file for each day of publication, older/ by month): read an older line there. Also NOT REVIEWED (a part is {{schema,part,lines[],unread[]}}, one line per CVE: cvss[] with vector and who gave it, kev{{added,due,ransomware}}, links{{kev[],ref[]}}, affected[] with cpe[], package, purl, ranges[], versions[], fixed_versions[], default and ranges_complete, unstated[]). facts_since is the first day a row was written with a line, and a row without a line says nothing about its scores or products. A line that could not be read is left out, counted in facts_unread and in unread of its part, and named in unread[] of the part file: that CVE has facts this site cannot show. coverage{{computed,reviewed,sources[],rows_from,row_absent,facts_absent,facts_on_site,facts_complete_from,facts_store,text[]}} says what is read and what an absence means. [decided.json]({site_url}data/vulns/decided.json) has every row of the last 90 days that is an entry, a due entry, a lead or a drop, and older exploited ones. [on-file.json]({site_url}data/vulns/on-file.json) has the CVEs decided earlier or only named in an entry, [older.json]({site_url}data/vulns/older.json) old CVEs whose record changed, and day/YYYY-MM-DD.json all CVEs published on that day. A row: id, status (entry|due|lead|dropped|tracked), score[number,version,who], exploited{{by[],since}}, poc[], rule, src[], known, no_action, ref, entry[id,headline], why, day. A key without a value is left out, and a CVE that is absent is not cleared
- [cve-history.json]({site_url}data/cve-history.json): the triage history of every CVE, keyed by id: state (entry|lead|dropped|named|weaker: no entry and no decision, a source took back what it said), since, reason (why it was dropped, or what was taken back), came_back (when a dropped one returned), events[{{at,what,why,note,facts,entry,url,run,name}}] (what covered: a report was left out while an entry held the CVE, which is no drop). entry is the only published state. A drop is a decision about publishing, not about risk, and a CVE that is missing here is not cleared
- [cves.csv]({site_url}data/cves.csv): the same CVE records as one CSV row each (cve, cvss, exploited, kev, max_priority, status, products, affected, fixed, entry_count, last_changed_at, latest_entry_url, state, came_back, kev_since, cvss_version), lists joined with "|", for a SIEM lookup table
- [entries.json]({site_url}data/entries.json): every entry of the store, all time, in the order of the ids, for a tool that matches an inventory (the reading order of the files is on the page How to match, next line): id, headline, kind, priority, legacy_unverified (true: made from an old daily brief and never re-verified, so report what it states as not re-verified), discovered_at, updated_at, last_changed_at, permalink, markdown_url, affected_products[{{name,product_id,vendor_id}}] (an id is null where the name resolves to none), cves[{{id,affected,fixed}}] (free text, null where the entry has none). A cves[] row of an entry first published by prompt v4.172 or later also has affected_ranges[{{product,product_id,introduced,fixed|last_affected,scheme}}], fixed_versions[] and ranges_complete, all three or none: a row without them says nothing about versions as data, and an empty list never says that no version is affected. Versions are text, and nothing here orders them. products{{}} maps every product id to name, vendor_id and, where the record has them, aliases[], cpe[], purl[], summary (what the product is) and summary_source, or to merged_into for a key that was folded into another one (follow it before you count the records that fit a name). Entries are researched by agents and, where legacy_unverified is false, verified by agents. The rows and facts under data/vulns/ are computed and not reviewed
- [How to match]({site_url}about/docs/matching/): START HERE to match an inventory. The contract for a tool that matches an inventory against this site: which file to read for what, what each field guarantees and what it does not, how to match (an exact CPE or package name first, then product id and version in range), and what a missing key, an empty list, ranges_complete false, unstated and the cut marks mean
- JSON Schemas of the files a matcher reads, in the folder data/schemas/ of this site: [entries.schema.json]({site_url}data/schemas/entries.schema.json), [cves.schema.json]({site_url}data/schemas/cves.schema.json), [vulns-index.schema.json]({site_url}data/schemas/vulns-index.schema.json), [vulns-rows.schema.json]({site_url}data/schemas/vulns-rows.schema.json) (decided, on-file, older and a day part), [vulns-facts.schema.json]({site_url}data/schemas/vulns-facts.schema.json) (a facts part). Every data file with an object at the top has `schema` (1): keys are added, none is renamed or removed while the number stays
- [hunts.json]({site_url}data/hunts.json): the hunt backlog as JSON, every entry with a Detection line changed in the last 30 days: priority, techniques[], product_keys[], layer_url, detection and triage as Markdown, and detection_items[] where the Detection part is a list of items (telemetry class, sign, and the code of an item that has a block)
- [alerts.json]({site_url}data/alerts.json): critical/high entries changed in the last 7 days (alert on a new id or a changed last_changed_at), with actions, CVEs, affected products, exploitation flags and each entry's exposure, detection, triage and takeaway lines as separate fields
- [changes.json]({site_url}data/changes.json): every changelog record of the last 35 days, newest first: at, id, permalink (opens the record), priority, type (update|correction|improvement), returns (true: the record changes what a team does and brought the finding back to the live brief. With type correction the earlier task or priority was wrong), kind ({"|".join(content_model.CHANGE_KINDS)}, or null), line (the change in one sentence), derived (true: kind and line were read from the record's fields and summary), summary, fields[]. The newest such change of an entry is `latest_change` in actions.json and alerts.json
- [threat-model.json]({site_url}data/threat-model.json): the organization's threat model, "what matters most to us and why". organization (surface: components, suppliers and services in use, exclusions: what is not in use), requirements[] (pir and rfi: question, state, entries[] that answer it, answer: the one that stands or null, replaced_answers[]: history, never current), events[] (starts, ends, why, hypotheses[], actions[]), scenarios[] (actors[], vectors[], techniques[], product_classes[], impact, evidence[]), each with state and live. landscape.rows{{exposure,sector_technique,incident,vector,product_class,technique,actor}}[] with rank, weight, confidence, entries, here (home region), here_sector, trend and evidence[] entry ids, plus patterns, hit_rate, off_map, new_names and pins. It ranks and never filters: absence or a low rank is no reason to drop an alert
- [briefbook.json]({site_url}data/briefbook.json): last 35 days of entries + runs; each entry carries `permalink` and `markdown_permalink` (absolute), `last_changed_at`, the labelled lines of every priority as `guidance` {{exposure, detection, triage, takeaway, latest_update_takeaway:{{at,md}}}} (Markdown, null where the entry has none, same fields as alerts.json), and the card HTML
- Raw entry Markdown: append `index.md` to any entry permalink ({site_url}entries/YYYY-MM-DD/slug/index.md) for the exact source file, frontmatter + body
- One entry as STIX 2.1: append `stix.json` to any entry permalink for a bundle of its report and every object the report references
- [MISP feed]({site_url}misp/manifest.json): add {site_url}misp/ as a feed of format "MISP Feed". One event per entry ({site_url}misp/<uuid>.json, the uuid of its STIX report id) with CVE, link, task and guidance-text attributes, all to_ids false, Admiralty and ATT&CK galaxy tags, plus hashes.csv
- [search.json]({site_url}data/search.json): site-wide search index (days, entries, entities, techniques, sources)
- [graph.json]({site_url}data/graph.json): the entity graph, typed and sourced relationships plus derived co-occurrence
- [attack.json]({site_url}data/attack.json): ATT&CK technique usage per entity, evidence-bound to entries
- [STIX 2.1]({site_url}feeds/#stix): [bundle.json]({site_url}stix/bundle.json) (full), [recent.json]({site_url}stix/recent.json), [entities.json]({site_url}stix/entities.json) (entity graph) and per-sector bundles, stable ids
- ATT&CK Navigator layers: {site_url}entities/<key>/attack-layer.json for every entity with mapped techniques, and <entry permalink>attack-layer.json for every entry that maps one, plus {site_url}attack/layer-7d.json, layer-30d.json and layer-all.json (the brief's coverage by window, score = entry count)
- [RSS]({site_url}feeds/): daily digest, per-entry (one item per changelog record too), an act-now slice ({site_url}feed-signal.xml: critical, high or exploited findings and their updates), and sector-sliced feeds. Each per-entry item carries its finding's priority as a category (priority:critical, priority:high, priority:notable, priority:routine)
- [sitemap.xml]({site_url}sitemap.xml)
"""
    atomic_write_text(out_path, body)


# === SELF-CHECK =========================================================

# The build warns at this size of the output. GitHub Pages, the host, takes a
# site of at most 1 GB. The output was 382 MiB on 2026-12-26 and grows by 41 to
# 56 MiB a month, so 700 MiB leaves four to six months to make it smaller.
SITE_SIZE_WARN_MIB = 700


def site_size(out: Path) -> tuple[int, int]:
    """(bytes, files) of the output tree."""
    sizes = [p.stat().st_size for p in out.rglob("*") if p.is_file()]
    return sum(sizes), len(sizes)


def size_warnings(n_bytes: int) -> list[str]:
    """The self-check warning of a site that nears its host's limit."""
    mib = n_bytes / 1024 ** 2
    return [] if mib <= SITE_SIZE_WARN_MIB else [
        f"the site is {mib:.1f} MiB, above {SITE_SIZE_WARN_MIB} MiB: GitHub Pages stops at 1 GB, so make pages smaller or fewer"]


_ATTR_LINK_RE = re.compile(r'\s(?:href|src)=\\?"([^"\\]*)')
_ROUTE_RE = re.compile(r'"route": "([^"]*)"')
# What stands in front of an address of this site that a reader or a program
# can follow, by type of file. Every other one is an example in running text.
_BEFORE_ADDRESS = {"html": '"', "xml": '[">]', "json": '["(]', "txt": r"\]\(", "csv": ","}


def dead_links(root: Path, site_url: str) -> list[str]:
    """Every link of a built site, in a page, a feed, a data file or the
    sitemap, that leads to a file or a part of a page the build did not write:
    "page -> address". The site has no redirect, so a link names the page
    itself."""
    texts = {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8", errors="replace")
             for p in root.rglob("*") if p.is_file() and p.suffix[1:] in _BEFORE_ADDRESS}
    files = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
    absolute = {ext: re.compile(f"{before}({re.escape(site_url)}[^\"<>()\\s\\\\,]*)") for ext, before in _BEFORE_ADDRESS.items()}
    good: dict[str, bool] = {}

    def leads_somewhere(url: str) -> bool:
        address, _, part = url.partition("#")
        path = urllib.parse.unquote(address.partition("?")[0])
        path += "index.html" if not path or path.endswith("/") else ""
        if path not in files:
            return False
        return not part or not path.endswith(".html") or f' id="{_escape(urllib.parse.unquote(part))}"' in texts[path]

    dead: list[str] = []
    for name, text in sorted(texts.items()):
        ext = name.rsplit(".", 1)[-1]
        found = set(absolute[ext].findall(text))
        if ext in ("html", "xml", "json"):
            found.update(urllib.parse.urljoin(site_url + name, x) for x in _ATTR_LINK_RE.findall(text))
        if name == "data/search.json":
            found.update(site_url + x for x in _ROUTE_RE.findall(text))
        for url in sorted(found):
            url = unescape(url)
            if not url.startswith(site_url) or "/YYYY-MM-DD/" in url:   # the form of an address, in llms.txt
                continue
            key = url.removeprefix(site_url)
            if key not in good:
                good[key] = leads_somewhere(key)
            if not good[key]:
                dead.append(f"{name} -> {url}")
    return dead


def redirects(root: Path) -> list[str]:
    """Every file of a built site that sends a reader on by itself. There is
    none by the operator's order: a page that is gone is gone, and the
    not-found page helps on (docs/pipeline.md, "The site")."""
    refresh, jump = build_stops.stop("refresh").hits, re.compile(r"\blocation\.replace\s*\(")
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and (
        p.suffix == ".html" and refresh(p.read_text(encoding="utf-8", errors="replace"))
        or p.suffix == ".js" and jump.search(p.read_text(encoding="utf-8", errors="replace"))))


_TAG_RE = re.compile(r"""<([a-zA-Z][^\s/>]*)((?:[^>"']|"[^"]*"|'[^']*')*)>""")
_ATTR_RE = re.compile(r"""([^\s"'=<>/]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+))""")
_NEVER_TAGS = frozenset(("style", "iframe", "frame", "object", "embed", "base", "applet"))
_URL_ATTRS = frozenset(("href", "src", "action", "formaction", "xlink:href", "poster"))


def active_markup(page: str) -> list[str]:
    """What of a finished page could run or load something it may not: a tag
    that no page has, an attribute with a script or a style, an address that is
    code. Text that only talks about such a thing is escaped and no finding.
    The renderers escape every value, so a hit is a mistake in one of them."""
    out: list[str] = []
    for m in _TAG_RE.finditer(page):
        tag, rest = m.group(1).lower(), m.group(2)
        if tag in _NEVER_TAGS:
            out.append(f"<{tag}>")
        if "=" not in rest:
            continue
        for name, *values in _ATTR_RE.findall(rest):
            name, value = name.lower(), "".join(values)
            if name in ("style", "srcdoc", "formaction") or re.fullmatch(r"on[a-z]+", name):
                out.append(f"<{tag} {name}>")
            elif name in _URL_ATTRS and re.match(r"(?:javascript|vbscript|data):", re.sub(r"[\x00-\x20]+", "", unescape(value)), re.IGNORECASE):
                out.append(f"<{tag} {name}={value[:40]}>")
    return out


def self_check(
    *,
    pages: list[str],
    feed_files: list[Path],
    site_url: str,
) -> tuple[list[str], list[str]]:
    """Run the post-build self-check.

    Returns ``(errors, warnings)``. Errors block the build (exit 4) —
    they're truly broken-site signals: a page that is not on disk, inline
    <script> (CSP-fatal), markup that is code or a style, Markdown-renderer placeholder leakage (the
    renderer's fixed-point regressed), XML parse error in a feed,
    secret-shaped token leaked into output. Warnings are cosmetic /
    quality signals · Umami snippet count mismatch on a non-redirect
    page, raw `**Markdown**` or `[..](http..)` surviving into RSS
    `<content:encoded>`, UTM parameters in URLs. They get printed but
    do not abort the build, because the deploy-site workflow blocking
    on a cosmetic regression has historically caused outages · see
    the 2026-05-10 incident where the build failed on a sub-agent's
    verbatim `**Model:**` self-id string inside a `<code>` block.

    Every check that the text of an entry can reach is a row of the table in
    site/build_stops.py (`build_stops.stop(<name>)`): what it looks for, on
    which text, and whether it stops or warns. This function gives each row
    its text and words the finding. The gate (`tools/check_run.py`) reads the
    same table, so a new check of text goes there as a row, never in here."""
    errors: list[str] = []
    warnings: list[str] = []
    placeholder, tracking, em_dash, key_shaped = (build_stops.stop(n).hits for n in ("placeholder", "tracking-parameter", "em-dash", "key"))
    feed_emphasis, feed_link = build_stops.stop("feed-emphasis").hits, build_stops.stop("feed-link").hits
    errors += [f"a page of this build is not on disk: {p}" for p in pages if not (OUT / p).exists()]
    # ONE walk of the output tree, each file read ONCE: every per-file check
    # below runs on the same text (the tree holds ~10k files and ~250 MB;
    # four walks and four reads per page were a third of the build).
    texts: dict[str, dict[Path, str]] = {"html": {}, "xml": {}, "md": {}, "json": {}, "txt": {}}
    for dirpath, _dirnames, filenames in os.walk(OUT):
        for fn in filenames:
            ext = fn.rsplit(".", 1)[-1] if "." in fn else ""
            if ext not in texts:
                continue
            path = Path(dirpath) / fn
            try:
                texts[ext][path] = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
    for bucket in texts.values():
        # Deterministic report order whatever order the filesystem lists.
        for k in sorted(bucket, key=lambda p: p.as_posix()):
            bucket[k] = bucket.pop(k)
    errors.extend(track_problems({
        p.relative_to(OUT).as_posix(): p.read_text(encoding="utf-8", errors="replace")
        for p in (OUT / "assets").rglob("*.js") if p.name not in ("umami.js", UMAMI_SCRIPT_FILE)}))
    # Every emitted HTML file contains the Umami snippet exactly once and
    # carries no inline `<script>` block (CSP `script-src 'self'` would
    # refuse to execute it).
    inline_script_re = re.compile(r"<script(?:\s[^>]*)?>(?!\s*</script>)[^<]", re.IGNORECASE)
    # Non-executable JSON data islands (<script type="application/json">,
    # used by /brief/ to hand grouping constants to brief.js) are exempt:
    # browsers never execute them and CSP script-src does not apply. Strip
    # them before scanning so only genuinely executable inline bodies flag.
    data_island_re = re.compile(
        r'<script\s[^>]*type=(?:"|\')application/(?:ld\+)?json(?:"|\')[^>]*>.*?</script>',
        re.IGNORECASE | re.DOTALL,
    )
    # Match the actual `<script>` tag that loads Umami, not stray textual
    # mentions of the URL (which can appear in docs that describe the
    # analytics setup). Host comes from config/branding.yaml; with
    # analytics off, every page must carry ZERO analytics tags. The whole
    # snippet has to stand: a tag without its hash or its gate does not count.
    expected_umami_count = 1 if ANALYTICS_ENABLED else 0
    umami_tag_re = re.compile(
        re.escape(umami_snippet(pfx="PFX", cachebust="BUST")).replace("PFX", r"[^\"?]*").replace("BUST", r"\w*")
        if ANALYTICS_ENABLED else r"<script[^>]*(?:data-website-id=|/track\.js)")
    if UMAMI_SCRIPT_FILE:
        served = OUT / "assets" / "vendor" / UMAMI_SCRIPT_FILE
        got = base64.b64encode(hashlib.sha384(served.read_bytes()).digest()).decode("ascii") if served.is_file() else "no file"
        if f"sha384-{got}" != UMAMI_INTEGRITY:
            errors.append(f"assets/vendor/{UMAMI_SCRIPT_FILE} does not match the integrity hash in the pages · "
                          "every browser would refuse the script")
    umami_warnings: list[str] = []
    for path, text in texts["html"].items():
        umami_count = len(umami_tag_re.findall(text))
        if umami_count != expected_umami_count:
            # Cosmetic — analytics may not load on this page, but the
            # page itself is fine. Aggregate so one umami misconfig
            # doesn't produce 100 lines of warnings.
            umami_warnings.append(str(path.relative_to(OUT)))
        if "<script" in text and inline_script_re.search(data_island_re.sub("", text)):
            errors.append(
                f"inline <script> body in {path.relative_to(OUT)} · "
                "CSP would refuse to execute it. Move to an external file under assets/js/."
            )
        # Text in a data island is no markup, so it stops no build.
        if active_markup(text) and (active := active_markup(data_island_re.sub("", text))):
            errors.append(f"active markup in {path.relative_to(OUT)}: {', '.join(active[:3])} · a value reached the page without being escaped, "
                          "or a renderer writes what the policy of the page refuses")
        # Markdown-renderer placeholder leakage: `\x00CODE0\x00` markers
        # are stripped to literal "CODE0" text by browsers. If any survive
        # into the published HTML, the renderer's fixed-point substitution
        # is broken.
        # (The row `placeholder` of site/build_stops.py: its two steps and
        # its substring gates stand there.)
        if placeholder(text):
            errors.append(
                f"markdown placeholder leak in {path.relative_to(OUT)} · "
                "inline-code or link substitution is broken (renderer fixed-point regressed)"
            )
    if umami_warnings:
        if len(umami_warnings) == 1:
            warnings.append(
                f"umami <script> tag count != {expected_umami_count} in {umami_warnings[0]}"
            )
        else:
            warnings.append(
                f"umami <script> tag count != {expected_umami_count} in {len(umami_warnings)} pages "
                f"(first: {umami_warnings[0]}) · analytics misconfig, page content unaffected"
            )

    def _feed_text(fp: Path) -> str:
        cached = texts["xml"].get(fp)
        return cached if cached is not None else fp.read_text(encoding="utf-8")

    # No raw `**Markdown**` survives in any RSS content. Cosmetic — feed
    # readers still parse and display the content; the regression is
    # editorial drift the maintainer should know about, not a delivery
    # failure that justifies blocking the deploy.
    for fp in feed_files:
        text = _feed_text(fp) if fp.exists() else ""
        if not text:
            continue
        # Only the content:encoded bodies are inspected, each without what
        # stands in <code> or <pre> (`build_stops.feed_prose`):
        # `**...**` and `[..](http..)` inside <code>/<pre> are literal text
        # correctly rendered from backtick-quoted markdown — not unrendered
        # emphasis/link tokens (e.g. an item body discussing a sub-agent's
        # verbatim `**Model:**` self-id string is rendered as
        # <code>**Model:**</code> and must not false-positive).
        for scrub in build_stops.feed_prose(text):
            # Markdown emphasis tokens that should have rendered to HTML.
            # Any surviving `**` — paired OR orphaned — is a leak: a paired
            # token means unrendered emphasis; a lone one means a renderer
            # half-stripped a bold headline/summary (the .strip("*") class
            # _strip_md_emphasis exists to prevent). Entry style keeps code
            # in backticks, so post-scrub prose never legitimately carries
            # a double asterisk.
            if feed_emphasis(scrub):
                warnings.append(f"feed {fp.name}: unrendered/orphaned Markdown `**` in content:encoded")
                break
            if feed_link(scrub):
                warnings.append(f"feed {fp.name}: unrendered Markdown `[..](http..)` in content:encoded")
                break
    # All three feeds parse as valid XML — CRITICAL (broken feed = broken
    # delivery, not cosmetic).
    for fp in feed_files:
        if fp.exists():
            errs = _xml_validate(_feed_text(fp))
            for e in errs:
                errors.append(f"feed {fp.name}: XML parse error · {e}")
    # No UTM parameters in any URL on the site. Cosmetic / privacy-tracking
    # hygiene; not a delivery failure.
    utm_pages: list[str] = []
    page_texts = list(texts["html"].items()) + list(texts["xml"].items())
    for path, text in page_texts:
        if tracking(text):
            utm_pages.append(str(path.relative_to(OUT)))
    if utm_pages:
        if len(utm_pages) == 1:
            warnings.append(f"UTM parameter present in URL inside {utm_pages[0]}")
        else:
            warnings.append(
                f"UTM parameter present in URL inside {len(utm_pages)} pages "
                f"(first: {utm_pages[0]}) · strip and reissue"
            )

    # House rule: no em dash anywhere the site renders text. Entry prose is
    # normalised at load (see EM-DASH NORMALISATION); this catches the other
    # source — a chrome literal typed into build.py, the CSS or the JS. The
    # raw `index.md` twins are excluded on purpose: they are the content
    # store's verbatim source, not rendered copy.
    emdash_pages: list[str] = []
    for path, text in page_texts:
        # `<pre>` / `<code>` hold verbatim specimens: YAML templates, shell
        # snippets, ASCII diagrams and format specs quoted from the repo's
        # own docs. Their punctuation is data, not copy, and the row
        # `em-dash` of site/build_stops.py spares them.
        if em_dash(text):
            emdash_pages.append(str(path.relative_to(OUT)))
    for rel in ("assets/css/site.css", "assets/js/app.js", "assets/js/brief.js",
                "assets/js/attack.js", "assets/js/graph.js", "assets/js/search.js",
                "assets/js/theme.js", "assets/js/pick.js", "assets/js/track.js", "assets/js/vulns.js"):
        asset = OUT / rel
        if not asset.exists():
            continue
        text = asset.read_text(encoding="utf-8", errors="replace")
        # Comments are source documentation, never rendered; only string
        # literals and CSS `content:` values reach a reader.
        rendered = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
        rendered = "\n".join(_strip_line_comment(ln) for ln in rendered.split("\n"))
        if _EM_DASH in rendered:
            emdash_pages.append(rel)
    if emdash_pages:
        errors.append(
            f"em dash in {len(emdash_pages)} rendered file(s) (first: {emdash_pages[0]}) · "
            "site copy never uses one; normalise the source literal"
        )

    # No known-shape secret tokens in any emitted file. CRITICAL — failing
    # the build is always preferable to silently propagating a secret to
    # gh-pages and the RSS feeds. `scan_for_secrets` gates each pattern on
    # its anchor literal (`_SECRET_ANCHORS`), so a clean file costs one
    # lower() and a few substring tests.
    for ext in ("html", "xml", "md", "json", "txt"):
        for path, text in texts[ext].items():
            for label, sample in scan_for_secrets(text) if key_shaped(text) else ():
                errors.append(
                    f"secret-shaped token in {path.relative_to(OUT)}: {label} ({sample})"
                )
    return errors, warnings


def load_legacy_pending(path: Path) -> set[str]:
    """Ids of v2-migrated entries no audit has re-verified yet
    (state/legacy_review.json `status: pending`, kept by
    tools/legacy_review.py). The store's text stays as published; the site
    labels these entries "not re-verified" on every surface and flags them
    in the JSON and STIX exports, so neither an analyst nor a triage agent
    takes an unchecked migration for a verified finding. Optional: a missing
    or unreadable file flags nothing and is announced on stderr."""
    if not path.exists():
        return set()
    try:
        data = json.loads(_read_text_capped(path, MAX_STATE_BYTES))
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"warning: {path.name} not loaded ({exc}); no entry is labelled "
              "not re-verified", file=sys.stderr)
        return set()
    rows = data.get("entries") if isinstance(data, dict) else None
    if not isinstance(rows, dict):
        return set()
    return {str(k) for k, v in rows.items()
            if isinstance(v, dict) and v.get("status") == "pending"}


def load_legacy_reviewed(path: Path, runs: list[dict[str, Any]]) -> dict[str, str]:
    """`{entry id: UTC timestamp}` of the migrated entries an audit has
    re-verified. The state file names the audit and no date, so the date is
    the end of that run, and the minute in its id where the run record is
    missing. The STIX and MISP exports date the lost caveat with it. A bad
    file is announced by `load_legacy_pending`."""
    try:
        rows = json.loads(_read_text_capped(path, MAX_STATE_BYTES)).get("entries")
    except (AttributeError, OSError, RuntimeError, ValueError):
        return {}
    ended = {str(r.get("run_id")): str(r.get("completed") or r.get("started") or "") for r in runs}
    out: dict[str, str] = {}
    for eid, row in rows.items() if isinstance(rows, dict) else ():
        rid = str(row.get("run_id") or "") if isinstance(row, dict) and row.get("status") == "reviewed" else ""
        at = ended.get(rid) or re.sub(r"^(\d{4}-\d\d-\d\dT\d\d)(\d\d)Z.*$", r"\1:\2:00Z", rid)
        if parse_ts(at):
            out[str(eid)] = at
    return out


def load_source_health(path: Path) -> dict[str, Any] | None:
    """state/source_health.json, or None when it is absent or unreadable.
    The file is optional (the /ops/ source-health panel renders without
    it), so a parse error never fails the build, but it is announced on
    stderr like every other data problem: a silently empty panel reads as
    "every source is healthy"."""
    if not path.exists():
        return None
    try:
        data = json.loads(_read_text_capped(path, MAX_STATE_BYTES))
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"warning: {path.name} not loaded ({exc}); the /ops/ source-health "
              "panel renders without it", file=sys.stderr)
        return None
    if not isinstance(data, dict):
        print(f"warning: {path.name} is not a JSON object; the /ops/ source-health "
              "panel renders without it", file=sys.stderr)
        return None
    return data


# === MAIN ==============================================================

def main() -> int:
    verify_vendored_hashes()
    taxonomy = parse_taxonomy(SITE / "taxonomy.yaml")

    site_url = os.environ.get("SITE_URL", DEFAULT_SITE_URL).rstrip("/") + "/"

    OUT.mkdir(exist_ok=True)
    tmp_dir = OUT / ".tmp"
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)

    copy_assets()
    global GITHUB_STARS
    github_meta = fetch_github_metadata(github_repo())
    GITHUB_STARS = github_meta.get("stars")
    cachebust = cachebust_value()
    atomic_write_bytes(OUT / ".nojekyll", b"")
    if BRANDING_CSS:
        atomic_write_text(OUT / "assets" / "css" / "branding.css", BRANDING_CSS)

    # ---- Content-tree size guard --------------------------------------
    total_content = 0
    for tree in (ROOT / "entries", ROOT / "runs"):
        if tree.exists():
            total_content += sum(p.stat().st_size for p in tree.rglob("*") if p.is_file())
    if total_content > MAX_ENTRIES_DIR_BYTES:
        print(
            f"error: entries/ + runs/ trees are {total_content} bytes, "
            f"exceeds cap of {MAX_ENTRIES_DIR_BYTES}",
            file=sys.stderr,
        )
        return 5

    # ---- Load the v3 content model ------------------------------------
    try:
        entries = collect_entries()
        registry = load_registry()
        runs = collect_runs()
    except content_model.YamlSubsetError as exc:
        print(f"CONTENT PARSE FAILED: {exc}", file=sys.stderr)
        return 3

    # ---- Fail-loud schema validation (entries + registry) -------------
    fatal_errors: list[str] = list(
        validate_registry(registry, entry_ids={e["id"] for e in entries})
    )
    registry_keys = set(registry)
    for e in entries:
        fatal_errors.extend(validate_entry(e, taxonomy, registry_keys=registry_keys))
        if not is_safe_path_segment(e.get("date") or "") or not is_safe_path_segment(e.get("slug") or ""):
            fatal_errors.append(f"{e.get('id')}: unsafe path segment in date/slug")
    if fatal_errors:
        print("CONTENT VALIDATION FAILED:", file=sys.stderr)
        for err in fatal_errors:
            print(f"  · {err}", file=sys.stderr)
        return 3

    # ---- Presentation-boundary text normalisation ----------------------
    # Validation ran against the store as written; everything downstream of
    # here (pages, feeds, briefbook.json, STIX, search) renders em-dash-free
    # prose. The store itself and each entry's raw index.md twin are
    # untouched. See the EM-DASH NORMALISATION note above.
    entries = [normalise_entry_text(e) for e in entries]
    runs = [normalise_entry_text(r) for r in runs]
    reader_view.set_run_versions(runs)
    registry = {k: normalise_entry_text(v) if isinstance(v, dict) else v
                for k, v in registry.items()}

    # ---- Supporting state ----------------------------------------------
    cves_raw = {"cves": []}
    if (ROOT / "state" / "cves_seen.json").exists():
        cves_raw = json.loads(
            _read_text_capped(ROOT / "state" / "cves_seen.json", MAX_STATE_BYTES)
        )
    sources_raw = json.loads(
        _read_text_capped(ROOT / "sources" / "sources.json", MAX_STATE_BYTES)
    )
    source_health = load_source_health(ROOT / "state" / "source_health.json")
    legacy_pending = load_legacy_pending(ROOT / "state" / "legacy_review.json")
    legacy_reviewed = load_legacy_reviewed(ROOT / "state" / "legacy_review.json", runs)
    for e in entries:
        if e.get("id") in legacy_pending:
            e["legacy_unverified"] = True
        elif e.get("id") in legacy_reviewed:
            e["legacy_reviewed_at"] = legacy_reviewed[e["id"]]
    # The state files carry rendered prose too (CVE titles, source
    # notes on /sources/), so they take the same normalisation as entries.
    cves_raw = normalise_entry_text(cves_raw)
    sources_raw = normalise_entry_text(sources_raw)
    if isinstance(source_health, dict):
        source_health = normalise_entry_text(source_health)

    # ---- Derived indexes -------------------------------------------------
    entries_by_id = {e["id"]: e for e in entries}
    days = entries_by_day(entries)
    # Entries with a changelog record dated on a given UTC day — the day
    # page's § Updates to Prior Coverage (docs/pipeline.md § Entry lifecycle).
    updates_by_day: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in list(entries):
        for rec in visible_updates(e):
            if isinstance(rec.get("at"), str):
                d_ = rec["at"][:10]
                if DATE_RE.match(d_) and e not in updates_by_day[d_]:
                    updates_by_day[d_].append(e)
    # Every fire is a first-class event — including an all-quiet one that
    # published nothing. Its run record is the artifact, so the day must
    # stay visible: listed in the archive, its run-notes rendered, its
    # run-links resolvable. The page/link universe is therefore the union of
    # content days (entries first published OR updated that day) and the
    # days that merely ran. `days` itself stays entry-driven (the RSS feeds
    # carry published content only, never an empty item); the union drives
    # page generation, the archive index, the search index, the home cards,
    # and every "is there a page for this date?" link decision.
    ref = reference_ts(entries, runs)
    threat_recs = load_threat_records()
    threat_now = records_as_of(threat_recs, ref)
    answered_by: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rec in threat_recs:
        if rec["type"] in ("pir", "rfi"):
            for eid in threat_records.answering(rec, entries):
                answered_by[eid].append(rec)
    stated = {rec["id"] for rec in threat_recs}
    for e in entries:
        # An id whose record is gone still tells what the entry answers.
        answered_by[e["id"]] += [{"id": i} for i in e.get("requirements") or [] if i not in stated]
    # Daily = COMPLETED UTC days only. The current (rolling) day is served
    # exclusively by the Live view; it gets no /daily/<today>/ page and is
    # absent from the day archive until it completes.
    today = ref.strftime("%Y-%m-%d")
    day_pages = {d for d in (set(days) | set(updates_by_day) | daily_run_dates(runs)) if d < today}
    # Point the Daily topbar segment at the most recent page.
    global LATEST_DAY_REL
    if day_pages:
        LATEST_DAY_REL = f"daily/{max(day_pages)}/"
    runs_by_id = {str(r.get("run_id")): r for r in runs if r.get("run_id")}
    # The repo-link universe (see REPO-PATH LINKS): a link in entry or run
    # prose that names an entry, a run record or a day page routes to its
    # page only when that page is emitted below; anything else degrades to
    # the nearest index instead of a 404.
    _LINK_ENTRY_IDS.clear()
    _LINK_ENTRY_IDS.update(e["id"] for e in entries)
    _FOLDED_INTO.clear()
    _FOLDED_INTO.update((mf, e["id"]) for e in entries for rec in (e.get("updates") or [])
                        for mf in content_model.merged_ids(rec) if mf not in entries_by_id)
    _LINK_RUN_IDS.clear()
    _LINK_RUN_IDS.update(rid for rid in runs_by_id if is_safe_path_segment(rid))
    _LINK_DAY_PAGES.clear()
    _LINK_DAY_PAGES.update(day_pages)
    # entries_by_run: the entries a run PUBLISHED plus the entries it UPDATED
    # (a changelog record carrying its run_id) — the run detail page lists
    # both, visually distinct.
    entries_by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in entries:
        rid = str(e.get("run_id") or "")
        if rid:
            entries_by_run[rid].append(e)
        for rec in e.get("updates") or []:
            urid = str((rec or {}).get("run_id") or "") if isinstance(rec, dict) else ""
            if urid and urid != rid and e not in entries_by_run[urid]:
                entries_by_run[urid].append(e)
    runs_by_day: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in runs:
        rdate = str(r.get("date") or "")
        if not DATE_RE.match(rdate):
            continue
        if r.get("kind") == "weekly":
            continue  # legacy weekly records: ops/run pages only, no day page
        runs_by_day[rdate].append(r)
    for k in runs_by_day:
        runs_by_day[k].sort(key=lambda r: str(r.get("started") or ""), reverse=True)

    # One product alias index per build (folded product label → registry
    # key): the entry rails, the entity pages and actions.json all resolve
    # affected_products[] strings through it.
    prod_aliases = content_model.product_alias_index(registry)
    _ENTRY_PRODUCT_KEYS.clear()
    for _e in entries:
        _pk = _unique([k for _p, k in entry_product_links(_e, registry, prod_aliases) if k])
        if _pk:
            _ENTRY_PRODUCT_KEYS[_e["id"]] = _pk
    sources = annotate_sources(sources_raw, entries)
    _SOURCE_PAGE_IDS.clear()
    _SOURCE_PAGE_IDS.update(
        str(x.get("id")) for x in sources["sources"]
        if is_safe_path_segment(str(x.get("id") or ""))
    )
    entities_list, entries_by_entity_key = build_entities(
        registry, entries, cves_raw, sources_raw, day_pages
    )
    cooccurrence = compute_related_entities(entities_list, entries_by_entity_key)
    cves_list = [e for e in entities_list if e.get("type") == "cve"]

    # ---- Rows, leads and triage history (before every page that shows them) --
    stream_state = cve_stream.load(ROOT / "state" / "cve_stream.json")
    _KEV.update(cve_history.kev_block(stream_state))
    _PRODUCTS.update(cve_stream.known_products(ROOT / "config" / "well-known-products.yaml"))
    stored, history_ok = cve_history.load(ROOT / "state" / "cve_history.jsonl", ROOT / "state" / "vuln" / "cve_history.jsonl")
    cves_payload = build_cves_payload(entries, ref_ts=ref, registry=registry, prod_aliases=prod_aliases)
    # A read between two fires can be newer than the newest entry and run.
    rows_day = max(today, str((stream_state or {}).get("last_read") or "")[:10])
    cve_rows, rows_lost = cve_stream.load_rows(ROOT / "state" / "cves", rows_day, {*cves_payload["cves"], *cves_payload["mentions"], *stored})
    _ROWS.clear()
    _ROWS.update(cve_rows)
    cve_facts_at = (ROOT / "state" / "cve_facts", ROOT / "state" / "cves")  # the facts of a CVE and the rows they belong to
    cve_history.PRODUCTS = prod_aliases
    stored = cve_stream.with_aliases(stored, cve_rows)
    history = cve_history.build(
        stored, entries=entries, named=set(cves_payload["mentions"]), carried=cve_history.carried_ids(stream_state),
        first_seen={str(c["id"]): str(c.get("first_seen") or "") for c in cves_raw.get("cves") or []
                    if isinstance(c, dict) and c.get("id")},
        site_url=site_url, mask=mask_secrets, ok=history_ok)
    triage = history["cves"]
    for cid, row in cves_payload["cves"].items():
        row["triage"] = {k: triage[cid][k] for k in ("state", "since", "came_back")}
        row["kev_since"] = _KEV["listed"].get(cid)
    cves_payload["kev_catalogue"] = dict(_KEV)
    # A record without a finding has no page: a link leads to where it stands.
    _ENTITY_ELSEWHERE.clear()
    _ENTITY_ELSEWHERE.update({k: to for x in entities_list if is_safe_path_segment(k := str(x.get("key") or "")) and (to := entity_elsewhere(x, triage.get(k)))})
    for k, to in list(_ENTITY_ELSEWHERE.items()):  # a merged record stands where its survivor stands
        end = content_model.resolve_entity_key(registry, k) or k
        _ENTITY_ELSEWHERE[k] = _ENTITY_ELSEWHERE.get(end, to) if end != k else to
    entity_pages = {k for x in entities_list if is_safe_path_segment(k := str(x.get("key") or "")) and k not in _ENTITY_ELSEWHERE
                    and not (x.get("type") == "cve" and (triage.get(k) or {}).get("state") in ("lead", "dropped"))}
    # A CVE that a fire raised or dropped and no finding is about gets a small
    # page of its own. One that is only tracked has a row on /vulnerabilities/
    # and no page.
    history_only = [cid for cid, r in triage.items() if r["state"] in ("lead", "dropped") and cid not in entity_pages]

    def product_url(key: str) -> str:
        key = content_model.resolve_entity_key(registry, key) or ""
        return _entity_url(key) if key in entity_pages else ""

    cve_pages = {str(c["key"]) for c in cves_list} & entity_pages | set(history_only)
    stream = cve_stream.build(
        stream_state, cve_stream.load(ROOT / "state" / "vuln" / "advisories.json"),
        entries=entries, site_url=site_url, cve_pages=cve_pages, product_url=product_url, mask=mask_secrets)
    lead_of = {str(c["id"]): x for x in reversed(stream["leads"]) for c in x["cves"] if c.get("id")}
    by_id = {e["id"]: e for e in entries}
    cve_names = {str(c["key"]): (_clip_words(" ".join(str(c.get("title") or "").split()), CVE_INDEX_TITLE_CHARS) if c.get("title") != c["key"] else "",
                                 cve_product(str(c["key"]), [by_id[i] for i in (cves_payload["cves"].get(str(c["key"])) or {}).get("entry_ids") or []], registry, prod_aliases))
                 for c in cves_list}
    cve_names.update({cid: ("", cve_history.name_of(triage[cid], lead_of.get(cid), _ROWS.get(cid))) for cid in history_only})
    vulns = cve_stream.build_rows(
        cve_rows, rows_lost, stored=stored, history=triage, state=stream_state, cves=cves_payload["cves"], mentions=cves_payload["mentions"],
        entries=entries, names=cve_names, kev=_KEV, reason=cve_history.short_reason, pages=cve_pages, products=_PRODUCTS,
        today=rows_day, built=ref.strftime("%Y-%m-%dT%H:%M:%SZ"), mask=mask_secrets, facts_at=cve_facts_at)
    product_names = load_product_names(ROOT / "config" / "product-names.yaml")
    product_vendors = load_product_vendors(ROOT / "config" / "product-names.yaml", registry)
    # The facts lines of the CVEs that findings hold, as the site publishes them: a finding page shows them.
    _FACTS.clear()
    _FACTS.update(facts_of(vulns.get("facts") or {}, {c for e in entries for c in entry_cve_ids(e)}))

    # Store-wide ATT&CK usage: {technique id: [entry ids]} — drives the
    # /attack/ matrix heat, the technique directory, and the search index.
    tech_by_entry_all = techniques_by_entry(entries)
    attack_usage: dict[str, list[str]] = defaultdict(list)
    for eid, tids in tech_by_entry_all.items():
        for tid in tids:
            attack_usage[tid].append(eid)
    attack_usage = {t: sorted(set(v)) for t, v in attack_usage.items()}

    written: list[str] = []   # every page, as a path below the output
    sitemap: list[tuple[str, str]] = []

    def emit_html(rel_url: str, html: str, *, lastmod: str = "", index: bool = True) -> None:
        """`rel_url` looks like 'briefs/2026-07-03/' or '' for home. The
        path on disk becomes `<rel_url>index.html`, with percent-encoded
        characters decoded back to literal form (GitHub Pages decodes
        `%3A` → `:` before file lookup).

        `index=False` writes the page but keeps it OUT of sitemap.xml: a page
        that says `noindex`. A sitemap lists only pages for a search result."""
        rel_path = rel_url + "index.html" if rel_url.endswith("/") or rel_url == "" else rel_url
        if rel_url == "":
            rel_path = "index.html"
        fs_path = urllib.parse.unquote(rel_path)
        out_path = OUT / fs_path
        try:
            resolved = out_path.resolve()
            out_resolved = OUT.resolve()
            if not (resolved == out_resolved or out_resolved in resolved.parents):
                raise RuntimeError(
                    f"refused: rel_url {rel_url!r} resolves outside _site/ "
                    f"({resolved} not under {out_resolved})"
                )
        except RuntimeError:
            raise
        except Exception as exc:  # noqa: BLE001
            raise RuntimeError(f"refused: cannot resolve {rel_url!r}: {exc}")
        atomic_write_text(out_path, html)
        written.append(fs_path)
        if index and for_search(rel_url):
            sitemap.append((site_url + rel_url, lastmod))

    # ---- the live window + briefbook -----------------------------------
    briefbook = build_briefbook(entries, runs, ref_ts=ref, prefix="../", site_url=site_url)

    # ---- Day pages + index ---------------------------------------------
    # Iterate the union: content days AND days that only ran (a page for a
    # quiet day renders 0 entries + that day's run-notes).
    _day_seq = sorted(day_pages)
    for _i, day in enumerate(_day_seq):
        day_entries = days.get(day, [])
        rel_url = f"daily/{day}/"
        emit_html(
            rel_url,
            render_day_page(
                day, day_entries, runs_by_day.get(day, []),
                site_url=site_url,
                cachebust=cachebust,
                prefix="../../",
                canonical=site_url + rel_url,
                prev_day=_day_seq[_i - 1] if _i > 0 else None,
                next_day=_day_seq[_i + 1] if _i + 1 < len(_day_seq) else None,
                updated_entries=updates_by_day.get(day, []),
            ),
            lastmod=max([day] + [str(r.get("at"))[:10] for e in updates_by_day.get(day, [])
                                 for r in (e.get("updates") or []) if isinstance(r, dict)
                                 and str(r.get("at") or "")[:10] == day]),
        )
    emit_html(
        "daily/",
        render_days_index_page(
            {d: days.get(d, []) for d in day_pages},
            site_url=site_url,
            cachebust=cachebust,
            prefix="../",
            canonical=site_url + "daily/",
            updates_by_day=updates_by_day,
        ),
        lastmod=max(day_pages) if day_pages else "",
    )

    # ---- Per-entry permalinks + tag/region indexes ----------------------
    tag_index: dict[str, list[dict[str, Any]]] = defaultdict(list)
    region_index: dict[str, list[dict[str, Any]]] = defaultdict(list)
    sector_index: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in entries:
        rel_url = entry_url_path(e)
        emit_html(
            rel_url,
            render_entry_page(
                e,
                entries_by_id=entries_by_id,
                registry=registry,
                runs_by_id=runs_by_id,
                day_pages=day_pages,
                site_url=site_url,
                cachebust=cachebust,
                prefix="../../../",
                canonical=site_url + rel_url,
                prod_aliases=prod_aliases,
                requirements=answered_by.get(e["id"]),
            ),
            lastmod=(str(e.get("updated_at") or "")[:10] or e["date"]),
        )
        # Raw Markdown twin of the permalink: the entry's exact source file
        # (frontmatter + body) at <permalink>index.md — advertised via
        # <link rel="alternate" type="text/markdown">, the entry meta line,
        # and markdown_url in data/briefbook.json.
        src_md = ROOT / e["path"]
        try:
            atomic_write_text(
                OUT / rel_url / "index.md",
                src_md.read_text(encoding="utf-8"),
            )
        except OSError as exc:
            print(f"warning: raw markdown for {e['id']} not published: {exc}",
                  file=sys.stderr)
        # The finding's ATT&CK Navigator layer, linked from the rail's
        # ATT&CK group as a relative href.
        e_layer = entry_navigator_layer(e)
        if e_layer is not None:
            atomic_write_text(
                OUT / rel_url / "attack-layer.json",
                json.dumps(e_layer, indent=1, sort_keys=True),
            )
        for t in e.get("tags") or []:
            tag_index[t].append(e)
        for r in e.get("regions") or []:
            region_index[r].append(e)
        for sec in e.get("sectors") or []:
            sector_index[sec].append(e)
    newest_run_day = max((str(r.get("date") or r.get("started") or "")[:10] for r in runs), default="")

    def newest_day(bucket: list[dict[str, Any]]) -> str:
        return max((str(e.get("updated_at") or "")[:10] or e["date"] for e in bucket), default="")

    def tag_or_region_page(facet: str, value: str, bucket: list[dict[str, Any]]) -> str:
        return render_facet_page(facet, value, bucket, site_url=site_url, cachebust=cachebust, prefix="../../",
                                 canonical=f"{site_url}{facet}/{value}/")

    # /tags/ lists every topic, region and sector with its number of findings.
    facets = {facet: sorted(((v, len(b)) for v, b in index_map.items() if is_safe_path_segment(v)), key=lambda x: (-x[1], x[0]))
              for facet, index_map in (("tags", tag_index), ("regions", region_index), ("sectors", sector_index))}
    emit_html("tags/", render_topics_page(facets, site_url=site_url, cachebust=cachebust, prefix="../", canonical=site_url + "tags/"),
              lastmod=newest_day(entries))

    for tag, bucket in tag_index.items():
        if not is_safe_path_segment(tag):
            print(f"warning: skipping tag index with unsafe tag {tag!r}", file=sys.stderr)
            continue
        emit_html(f"tags/{tag}/", tag_or_region_page("tags", tag, bucket), lastmod=newest_day(bucket))
    for region, bucket in region_index.items():
        if not is_safe_path_segment(region):
            print(f"warning: skipping region index with unsafe region {region!r}", file=sys.stderr)
            continue
        emit_html(f"regions/{region}/", tag_or_region_page("regions", region, bucket), lastmod=newest_day(bucket))
    for sector, bucket in sector_index.items():
        if not is_safe_path_segment(sector):
            print(f"warning: skipping sector index with unsafe sector {sector!r}", file=sys.stderr)
            continue
        emit_html(f"sectors/{sector}/", tag_or_region_page("sectors", sector, bucket), lastmod=newest_day(bucket))

    # ---- Entity pages -----------------------------------------------------
    _LITTLE_TO_SAY.clear()
    _LITTLE_TO_SAY.update(f"entities/{urllib.parse.quote(x['key'], safe='')}/" for x in entities_list
                          if x.get("key") in entity_pages and says_little(x, entries_by_entity_key.get(x["key"], [])))
    for ent in entities_list:
        ekey = ent.get("key", "") or ""
        if not is_safe_path_segment(ekey):
            print(f"warning: skipping entity with unsafe key {ekey!r}", file=sys.stderr)
            continue
        if ekey not in entity_pages:
            continue
        rel_url = f"entities/{urllib.parse.quote(ekey, safe='')}/"
        emit_html(rel_url, render_entity_page(
            ent,
            matching_entries=entries_by_entity_key.get(ekey, []),
            entries_by_id=entries_by_id,
            registry=registry,
            site_url=site_url,
            cachebust=cachebust,
            prefix="../../",
            canonical=site_url + rel_url,
            prod_aliases=prod_aliases,
            triage=triage.get(ekey) if ent.get("type") == "cve" else None,
            names=product_names.get(ekey),
        ), lastmod=(ent.get("last_covered") or "")[:10])
        # Evidence-bound ATT&CK Navigator layer for every mapped entity —
        # sits next to the page (…/attack-layer.json) so the page's
        # download link is a plain relative href.
        layer = attack_navigator_layer(ent)
        if layer is not None:
            atomic_write_text(
                OUT / urllib.parse.unquote(rel_url) / "attack-layer.json",
                json.dumps(layer, indent=1, sort_keys=True),
            )

    for cid in history_only:
        rel_url = f"entities/{cid}/"
        emit_html(rel_url, render_history_page(
            cid, triage[cid], lead=lead_of.get(cid), site_url=site_url, cachebust=cachebust,
            prefix="../../", canonical=site_url + rel_url,
            named=[(f"../../entries/{i}/", _entry_name(by_id[i])) for i in cves_payload["mentions"].get(cid) or [] if i in by_id]), index=False)

    # ---- Source pages ------------------------------------------------------
    for s in sources["sources"]:
        if not is_safe_path_segment(s.get("id", "") or ""):
            print(f"warning: skipping source entry with unsafe id {s.get('id')!r}", file=sys.stderr)
            continue
        rel_url = f"sources/{urllib.parse.quote(s['id'], safe='')}/"
        emit_html(
            rel_url,
            render_source_page(
                s,
                site_url=site_url,
                cachebust=cachebust,
                prefix="../../",
                canonical=site_url + rel_url,
            ),
            lastmod=(s.get("last_successful_fetch") or "")[:10],
        )

    # ---- List pages -----------------------------------------------------
    history_rows = [cve_history.index_row(cid, triage[cid], lead_of.get(cid), _ROWS.get(cid)) for cid in history_only
                    if cve_history.in_index(triage[cid], today)]
    emit_html(
        "entities/",
        render_entities_index_page(
            entities_list, site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "entities/",
        ),
        lastmod=newest_day(entries),
    )
    atomic_write_text(OUT / "data" / "cve-history.json", json.dumps(with_schema(history), sort_keys=True))
    emit_html(
        "vulnerabilities/",
        render_vulnerabilities_page(vulns, stream, site_url=site_url, cachebust=cachebust,
                                    prefix="../", canonical=site_url + "vulnerabilities/"),
        lastmod=rows_day,
    )
    for name, part in cve_stream.files(vulns).items():
        atomic_write_text(OUT / "data" / "vulns" / name, part)
    emit_html(
        "sources/",
        render_source_list_page(
            sources["sources"], site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "sources/",
            reliability_codes=sources.get("reliability_codes"),
        ),
        # The list changes with the runs that read the sources.
        lastmod=newest_run_day,
    )

    # ---- Landing page: the live rolling brief at the site root -------------
    # The brief IS the home page — content on the first paint, zero clicks.
    # The store-wide counts feed the knowledge-base pivot band below the
    # feed, whose Daily tile opens the archive its count describes.
    day_keys = sorted(day_pages, reverse=True)
    latest_completed = day_keys[0] if day_keys else None
    recent_entries = sorted(
        entries, key=lambda e: (str(e.get("discovered_at") or ""), e["id"]), reverse=True
    )
    counts = {
        "entries": len(entries),
        # The same sets the index pages list: every day page (a day with
        # only changelog records or a quiet run has one too) and every live
        # registry record (a merged one is part of its survivor).
        "days": len(day_pages),
        "updates": sum(len(visible_updates(e)) for e in entries),
        "entities": sum(1 for x in entities_list if not x.get("merged_into")),
        "cves": len(cves_list),
        "sources": len(sources["sources"]),
        "attack_techniques_covered": len(attack_usage),
    }
    hunts = build_hunts(entries, ref_ts=ref, site_url=site_url)
    counts["hunt_items"] = len(hunts["items"])
    threat_model = build_threat_model(entries, registry, surface=threat_model_tool.attack_surface(),
                                      state=load_threat_model_state(),
                                      records=threat_recs, organization=load_organization(threat_now),
                                      now=threat_now)
    emit_html(
        "",
        render_live_brief_page(
            entries,
            ref_ts=ref,
            site_url=site_url,
            cachebust=cachebust,
            prefix="",
            canonical=site_url,
            leads_html=mask_secrets(cve_history.render_landing(cve_history.landing(stream), prefix="", site_url=site_url)),
        ),
        lastmod=ref.strftime("%Y-%m-%d"),
    )

    # ---- /changes/ — the store-wide changelog ------------------------------
    all_update_dates = [
        str(rec.get("at") or "")[:10]
        for e in entries for rec in visible_updates(e)
    ]
    emit_html(
        "changes/",
        render_changes_page(
            entries,
            site_url=site_url,
            cachebust=cachebust,
            prefix="../",
            canonical=site_url + "changes/",
        ),
        lastmod=max(all_update_dates) if all_update_dates else ref.strftime("%Y-%m-%d"),
    )

    # ---- /about/** ------------------------------------------------------
    # One page per file of docs/ and prompts/. The lists of the documents, the
    # measurements and the instructions stand on /about/ itself. A record is
    # made from adr/0000-template.md, which is no page.
    docs_dir, prompts_dir = ROOT / "docs", ROOT / "prompts"
    docs_files = sorted(p for p in docs_dir.glob("*.md") if p.stem != "README")   # the index of the repository: /about/ is its page
    prompt_files = sorted(p for p in prompts_dir.glob("*.md") if p.name != "CHANGELOG.md")
    records = sorted(p for p in (docs_dir / "adr").glob("*.md") if p.stem != "0000-template")
    measurement_files = sorted((docs_dir / "measurements").glob("*.md"), reverse=True)
    changelog_path = prompts_dir / "CHANGELOG.md"
    changelog = changelog_path.read_text(encoding="utf-8", errors="replace") if changelog_path.exists() else ""
    changed_on = doc_dates()

    emit_html(
        "about/",
        render_about_page(
            docs=docs_files, prompts=prompt_files, measurements=[p for p in measurement_files if p.stem != "README"],
            n_records=sum(1 for p in records if p.stem != "README"), n_versions=len(re.findall(r"(?m)^## \d", changelog)),
            n_sources=sum(1 for x in sources["sources"] if x.get("status") == "active"),
            prefix="../", canonical=site_url + "about/", site_url=site_url, cachebust=cachebust),
        lastmod=max(changed_on.values(), default=""),
    )
    for path, folder, kind in (*((p, "docs", "Document") for p in docs_files), *((p, "docs/adr", "Decision record") for p in records),
                               *((p, "docs/measurements", "Measurement") for p in measurement_files if p.stem != "README"),
                               *((p, "prompts", "Instructions") for p in prompt_files)):
        listing = path.stem == "README"
        rel_url = f"about/{folder}/" + ("" if listing else f"{path.stem}/")
        source = f"{folder}/{path.name}"
        title, line = (DOC_FOLDERS["adr"], "What was decided about this platform, why, and what was rejected.") if listing else doc_page_words(path)
        emit_html(
            rel_url,
            render_static_doc(
                md_text=_read_text_capped(path, MAX_BRIEF_BYTES), title=title, description=line, line="" if folder == "docs/adr" and not listing else line,
                kind=DOC_FOLDERS["adr"] if listing else kind, changed=changed_on.get(source, ""), source=source, src_dir=folder,
                prefix="../" * rel_url.count("/"), canonical=site_url + rel_url, site_url=site_url, cachebust=cachebust),
            lastmod=changed_on.get(source, ""),
        )
    if changelog:
        rel_url = "about/prompts/changelog/"
        emit_html(rel_url, render_changelog_page(changelog, prefix="../../../", canonical=site_url + rel_url, site_url=site_url, cachebust=cachebust),
                  lastmod=changed_on.get("prompts/CHANGELOG.md", ""))

    # ---- /ops/ + /trends/ + /feeds/ ---------------------------------------
    emit_html(
        "ops/",
        render_ops_page(
            runs,
            sources["sources"],
            prefix="../",
            site_url=site_url,
            cachebust=cachebust,
            canonical=site_url + "ops/",
            source_health=source_health,
            day_pages=day_pages,
            entries_by_run=entries_by_run,
            usage_by_run=load_retro_usage(),
            n_findings=len(entries),
        ),
        lastmod=newest_run_day,
    )

    # ---- /runs/<run-id>/ — per-run detail pages -------------------------
    # One page per recorded run: the ops detail panel + the record's
    # verification & coverage notes. Linked from the live timeline's run
    # dividers, the ops run log, and the run navigator. One shared palette
    # keeps model colours consistent across the whole page family.
    for r in runs:
        run_rid = str(r.get("run_id") or "")
        if not run_rid:
            continue
        if not is_safe_path_segment(run_rid):   # ".." would be the landing page
            print(f"warning: skipping run record with unsafe run_id {run_rid!r}", file=sys.stderr)
            continue
        rel_url = run_url_path(r)
        emit_html(
            rel_url,
            render_run_detail_page(
                r,
                run_entries=entries_by_run.get(run_rid, []),
                day_pages=day_pages,
                site_url=site_url,
                cachebust=cachebust,
                prefix="../../",
                canonical=site_url + rel_url,
            ),
            lastmod=str(r.get("date") or ""),
        )
    emit_html(
        "trends/",
        render_trends_page(
            entries, entities=entities_list, ref_ts=ref,
            site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "trends/",
        ),
        lastmod=ref.strftime("%Y-%m-%d"),
    )
    attack_window_layers = window_navigator_layers(entries, tech_by_entry_all, ref=ref)
    for fname, _text, _n, layer in attack_window_layers:
        atomic_write_text(OUT / "attack" / fname, json.dumps(layer, indent=1, sort_keys=True))
    emit_html(
        "attack/",
        render_attack_matrix_page(
            entities_list, attack_usage,
            site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "attack/",
            window_layers=[(f, t, n) for f, t, n, _l in attack_window_layers],
            entries_by_id=entries_by_id, since=(ref - timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        ),
        lastmod=ref.strftime("%Y-%m-%d"),
    )
    emit_html(
        "hunt/",
        render_hunt_page(hunts, entries_by_id, site_url=site_url, cachebust=cachebust,
                         prefix="../", canonical=site_url + "hunt/"),
        lastmod=ref.strftime("%Y-%m-%d"),
    )
    emit_html(
        "threat-model/",
        render_threat_model_page(threat_model, entries_by_id, site_url=site_url, cachebust=cachebust,
                                 prefix="../", canonical=site_url + "threat-model/", registry=registry),
        lastmod=(threat_model["as_of"] or "")[:10],
    )
    graph_payload = build_graph_payload(
        entities_list, entries_by_entity_key, cooccurrence,
        generated_at=ref.strftime("%Y-%m-%dT%H:%M:%SZ"),
    )
    emit_html(
        "graph/",
        render_graph_page(
            graph_payload,
            site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "graph/",
        ),
        lastmod=ref.strftime("%Y-%m-%d"),
    )
    # ---- /404.html ---------------------------------------------------------
    site_base_path = urllib.parse.urlparse(site_url).path or "/"
    if not site_base_path.endswith("/"):
        site_base_path += "/"
    # app.js fills the first line when the address asked for a CVE.
    err_body = components.section("This page does not exist", (
        '<p class="lead" data-404-cve>The page at this address is gone, or the address was never right. Search finds every finding, CVE and name.</p>'
        '<div class="btns">' + components.button("Search", data={"data-search-open": True}, js=True)
        + "".join(components.link_button(words, site_base_path + rel) for words, rel in (
            ("Live brief", ""), ("Search the vulnerabilities", "vulnerabilities/"), ("All names", "entities/"), (DAILY_NAME, "daily/"))) + "</div>"), level=1)
    if recent_entries:
        err_body += components.section("Latest findings", "".join(
            finding_row(e, prefix=site_base_path, show_priority=True) for e in recent_entries[:5]), data=_BODY)
    if github_repo():
        err_body += components.section("A broken link?", (
            f'<p>Did a link on this site bring you here? Please <a href="https://github.com/{github_repo()}/issues" target="_blank" '
            'rel="noopener noreferrer">report it on GitHub</a>.</p>'))
    err = base_template(
        title=f"Page not found · {SITE_NAME}",
        description="This address holds no page. Search, or start from the live brief.",
        body=err_body,
        canonical=site_url + "404.html",
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=site_base_path,
        seo={"robots": "noindex, follow"},
    )
    atomic_write_text(OUT / "404.html", err)

    # ---- RSS feeds -----------------------------------------------------
    daily_xml, _daily_recent = build_daily_feed(days, runs_by_day, site_url=site_url, ref_ts=ref,
                                               updates_by_day=updates_by_day)
    items_xml, _items_recent = build_items_feed(entries, site_url=site_url, ref_ts=ref)
    atomic_write_text(OUT / "feed.xml", daily_xml)
    atomic_write_text(OUT / "feed-items.xml", items_xml)
    sector_feed_results = build_sector_feeds(entries, site_url=site_url, ref_ts=ref)
    sector_feed_results.append(build_signal_feed(entries, site_url=site_url, ref_ts=ref))
    for fname, xml, _ts in sector_feed_results:
        atomic_write_text(OUT / fname, xml)

    # ---- Sitemap / robots / security.txt / CNAME -----------------------
    write_robots(OUT / "robots.txt", sitemap_url=site_url + "sitemap.xml")
    write_security_txt(
        OUT / ".well-known" / "security.txt",
        repo=github_repo(),
        expires="2027-05-08T00:00:00Z",
        site_url=site_url,
    )
    write_llms_txt(
        OUT / "llms.txt",
        site_url=site_url,
        counts=counts,
        latest_day=latest_completed,
        generated=ref.strftime("%Y-%m-%d %H:%M UTC"),
    )
    cname_src = ROOT / "CNAME"
    if cname_src.exists():
        atomic_write_text(OUT / "CNAME", _read_text_capped(cname_src, 1024))

    # ---- data/ payloads --------------------------------------------------
    # Every file with an object at the top says `schema` (with_schema). search.json
    # is a list and cves.csv a table: they cannot.
    atomic_write_text(
        OUT / "data" / "briefbook.json", json.dumps(with_schema(briefbook), sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "timeline.json", json.dumps(with_schema(briefbook_timeline(briefbook, entries_by_id)), sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "changes.json",
        json.dumps(with_schema(build_changes(entries, ref_ts=ref, site_url=site_url)), indent=2, sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "hunts.json", json.dumps(with_schema(hunts), indent=2, sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "threat-model.json", json.dumps(threat_model, sort_keys=True)
    )
    alerts = build_alerts(entries, ref_ts=ref, site_url=site_url)
    atomic_write_text(
        OUT / "data" / "alerts.json", json.dumps(with_schema(alerts), indent=2, sort_keys=True)
    )
    actions_payload = build_actions(entries, ref_ts=ref, site_url=site_url,
                                    registry=registry, prod_aliases=prod_aliases)
    atomic_write_text(
        OUT / "data" / "actions.json", json.dumps(with_schema(actions_payload), indent=2, sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "cves.json", json.dumps(with_schema(cves_payload), sort_keys=True)
    )
    # Every entry and every product for a tool that matches an inventory, and the schemas of the files it reads.
    atomic_write_text(OUT / "data" / "entries.json", json.dumps(build_entries_index(
        entries, ref_ts=ref, site_url=site_url, registry=registry, prod_aliases=prod_aliases, names=product_names, vendors=product_vendors),
        sort_keys=True, separators=(",", ":")))
    write_schemas(OUT, site_url)
    atomic_write_text(OUT / "data" / "cves.csv", cves_csv(cves_payload, site_url=site_url))
    attack_payload = build_attack_data_payload(
        entities_list, generated_at=ref.strftime("%Y-%m-%dT%H:%M:%SZ")
    )
    atomic_write_text(
        OUT / "data" / "attack.json", json.dumps(with_schema(attack_payload), sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "graph.json", json.dumps(with_schema(graph_payload), sort_keys=True)
    )
    atomic_write_text(OUT / "data" / "graph-names.json", json.dumps(with_schema(graph_names(graph_payload)), sort_keys=True))

    # ---- STIX 2.1 bundle endpoints (/stix/) ------------------------------
    stix_counts, stix_rows = write_stix_outputs(
        entries, registry, cves_raw, site_url=site_url, ref=ref
    )
    stix_counts.update(write_misp_feed(entries, registry, site_url=site_url))
    emit_html(
        "feeds/",
        render_feeds_page(site_url=site_url, cachebust=cachebust, prefix="../", canonical=site_url + "feeds/", stix_rows=stix_rows),
        lastmod=ref.strftime("%Y-%m-%d"),
    )

    # Last, so that no page written above can be missing in it.
    write_sitemap(sorted(sitemap, key=lambda x: x[0]), out_path=OUT / "sitemap.xml")

    counts = dict(counts, tags=len(tag_index), regions=len(region_index), sectors=len(sector_index), **stix_counts)

    # ---- Search index -----------------------------------------------------
    search_idx = build_search_index(
        day_pages=day_pages, days=days, entries=recent_entries, entities=entities_list,
        attack_usage=attack_usage, sources=sources["sources"], history_rows=history_rows,
        states={cid: cve_history.STATE_WORDS[triage[cid]["state"]] for cid in history_only})
    atomic_write_text(OUT / "data" / "search.json", json.dumps(search_idx))

    # ---- site.json ---------------------------------------------------------
    repo = github_repo()
    site_meta = {
        "site_url": site_url,
        "cachebust": cachebust,
        "latest_entry": recent_entries[0]["discovered_at"] if recent_entries else None,
        "counts": counts,
        "github": github_meta or ({"url": f"https://github.com/{repo}"} if repo else {}),
    }
    atomic_write_text(OUT / "data" / "site.json", json.dumps(with_schema(site_meta), indent=2, sort_keys=True))

    # ---- Prune orphans + self-check --------------------------------------
    prune_orphans(OUT)
    feed_files = [OUT / "feed.xml", OUT / "feed-items.xml"] + [
        OUT / fname for fname, _xml, _ts in sector_feed_results
    ]
    errors, warnings = self_check(pages=written, feed_files=feed_files, site_url=site_url)
    errors += [f"{name} sends the reader on by itself · the site has no redirect" for name in redirects(OUT)]
    if dead := dead_links(OUT, site_url):
        warnings.append(f"{len(dead)} link(s) to a page or a part of a page that the build did not write (first: {'; '.join(dead[:3])})")
    n_bytes, n_files = site_size(OUT)
    warnings += size_warnings(n_bytes)
    if warnings:
        print("SELF-CHECK WARNINGS (non-blocking):", file=sys.stderr)
        for w in warnings:
            print(f"  · {w}", file=sys.stderr)
    if errors:
        print("SELF-CHECK FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  · {e}", file=sys.stderr)
        return 4

    print(
        f"built {OUT} · entries={counts['entries']} days={counts['days']} "
        f"updates={counts['updates']} entities={counts['entities']} "
        f"cves={counts['cves']} sources={counts['sources']} "
        f"tags={counts['tags']} regions={counts['regions']} "
        f"sectors={counts['sectors']} "
        f"stix_objects={stix_counts['stix_objects']} "
        f"cachebust={cachebust} "
        f"· writes={_WRITE_COUNTER['writes']} skips={_WRITE_COUNTER['skips']}"
    )
    print(f"site size: {n_bytes / 1024 ** 2:.1f} MiB in {n_files} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())



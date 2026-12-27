#!/usr/bin/env python3
"""Build the static-site bundle for GitHub Pages (CTI pipeline v4 SSG).

Inputs (read-only · the v3 content model, see docs/pipeline.md):
    entries/YYYY-MM-DD/<slug>.md   per-finding entry files (via site/content_model.py)
    entities/registry.yaml         global entity registry
    runs/YYYY-MM-DD/<run-id>.md    per-run records (telemetry + verification notes)
    state/cves_seen.json           flat CVE index
    state/cve_history.jsonl        triage decisions on CVEs, one line each (optional, like
                                   state/cve_stream.json and state/vuln/)
    config/product-names.yaml      CPE and package URL of products, for their pages
    state/source_health.json       source accessibility snapshots (optional)
    sources/sources.json           curated source list
    site/taxonomy.yaml             controlled vocabulary
    README.md / docs/*.md / prompts/*.md   rendered under /about/

Outputs (written under site/_site/):
    /                              THE landing page IS the live rolling brief: default 24 h
                                   window server-rendered (assets/js/brief.js re-renders from
                                   data/briefbook.json) + knowledge-base pivots below the feed
    /live/                         noindex meta-refresh redirect stub → / (legacy inbound links)
    /changes/                      every changelog record store-wide, newest first
    /daily/                        completed-day index (archive), newest first
    /daily/YYYY-MM-DD/             one completed UTC day (canonical daily structure)
    /entries/YYYY-MM-DD/<slug>/    per-entry permalinks (badges, changelog sections,
                                   revision history, run link); folded v3 update entries
                                   redirect here (updates[].merged_from); each permalink also
                                   publishes its raw source at <permalink>index.md (advertised
                                   via <link rel="alternate" type="text/markdown">)
    /entities/ /entities/<key>/    unified entity pages (registry + CVE universe)
    /stream/                       leads that rules raised from public CVE records and what became
                                   of each (site/cve_stream.py), and an instance's computed advisories
    /entities/<CVE>/               also a small noindex page for a CVE that was only a lead or a drop
                                   (site/cve_history.py), with its triage history
    /cves/ /topics/                CVE index · redirect to /entities/ (+ legacy redirects)
    /sources/ /sources/<id>/       source catalogue + per-source pages
    /tags/<t>/ /regions/<r>/ /sectors/<s>/  per-tag / region / sector entry indexes
    /threat-model/                 the organization's threat model: requirements, events and scenarios
                                   (threat-model/) and the landscape (site/threat_landscape.py).
                                   /threat-map/ redirects here
    /trends/                       entries-per-ISO-week cohort dashboard
    /ops/                          run telemetry dashboard (from runs/**)
    /runs/<run-id>/                per-run detail pages: full telemetry panel +
                                   verification & coverage notes (linked from the
                                   live brief ordered by run and the ops run log)
    /feeds/ + feed*.xml            daily / per-entry (+ one item per changelog record)
                                   + 8 sector slices
    /stix/ + /stix/*.json          STIX 2.1 bundle endpoints (full / recent /
                                   entity graph / per-sector; via site/stix_model.py)
    /about/**                      README, docs (incl. docs/pipeline.md), prompts
    /data/actions.json             do-now tasks of every entry changed in the last 14 days
                                   (the "what do I do now" poll surface for agents)
    /data/cves.json                every analysed CVE: cvss / exploited / kev / fixed / entries
    /data/cve-stream.json          the leads of /stream/, 14 days, with their links
    /data/cve-history.json         every CVE with its state (entry, lead, dropped, named) and its
                                   triage events, stored and derived
    /data/cves.csv                 the same records as CSV rows for a SIEM lookup table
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
    /data/site.json /data/build_manifest.json /sitemap.xml /robots.txt /404.html

Design properties (unchanged from v2):
    - stdlib-only Python; no build dependencies
    - vendored-library SHA-256/384 integrity check on entry
    - atomic per-file writes (temp + os.replace) + orphan pruning
    - deterministic: identical inputs produce a byte-identical tree; every
      timestamp derives from entry/run frontmatter, never now()
    - strict CSP; end-of-build self-check (manifest, feeds, secrets)

The site URL is read from SITE_URL env var; falls back to the deployed Pages
URL. Schema-invalid entries or a broken registry ABORT the build (fail-loud,
same philosophy as v2 taxonomy validation); sparse migrated run records
render gracefully with em-dash cells.
"""

from __future__ import annotations

import csv
import base64
import hashlib
import io
import itertools
import json
import math
import os
import posixpath
import re
import shutil
import sys
import tempfile
import uuid
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(__file__).resolve().parent
OUT = SITE / "_site"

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

# AI-provenance bar (dismissible strip under the topbar). The label copy may
# carry inline HTML (e.g. a bold lead-in); the link points at the About page.
AI_BAR_HTML = (
    BRANDING["site"].get("ai_bar_html")
    or '<b>AI-generated, no human review.</b> <span class="ai-x">Check critical claims '
    "against the linked source.</span>"
).strip()
AI_BAR_LINK_LABEL = (BRANDING["site"].get("ai_bar_link_label") or "How it works").strip()

# Landing-page hero copy (eyebrow / headline / subtitle). Overridable via
# config/branding.yaml `site.hero_*`; the subtitle defaults to site.lede.
HERO_EYEBROW = (BRANDING["site"].get("hero_eyebrow") or "").strip()
HERO_TITLE = (BRANDING["site"].get("hero_title") or "Read the signal, not the noise.").strip()
HERO_SUBTITLE = (BRANDING["site"].get("hero_subtitle") or HOME_LEDE).strip()
# The landing page's own <h1>. The hero copy above is positioning, and it
# renders at the FOOT of the page (§ sitenote) so the findings lead; this is
# the functional title of what the reader is actually looking at.
LIVE_TITLE = (BRANDING["site"].get("live_title") or "Live threat brief").strip()

DEFAULT_SITE_URL = BRANDING["site"]["url"].rstrip("/") + "/"
DEFAULT_GITHUB_REPO = BRANDING["site"]["github_repo"].strip()

# Theme override layer — empty strings across config/branding.yaml (the
# upstream default) yield an empty override, no branding.css is emitted,
# and styles.css keeps owning every design token.
BRANDING_CSS = branding_config.render_branding_css(BRANDING)
BRANDING_ASSETS_DIR = SITE / "branding"
HAS_CUSTOM_CSS = (BRANDING_ASSETS_DIR / "custom.css").is_file()
THEME_COLOR_DARK = BRANDING["theme"]["dark"]["bg"].strip() or "#0e1116"
THEME_COLOR_LIGHT = BRANDING["theme"]["light"]["bg"].strip() or "#fafbfc"

# Build-generated SVG chart colors (Ops / Trends / entities).
CHART_ACCENT_RGB = BRANDING["charts"]["accent_rgb"].strip() or "232,93,117"
CHART_INFO_RGB = BRANDING["charts"]["info_rgb"].strip() or "121,192,255"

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
# Last-line guard against the agent accidentally pasting a credential
# into a brief, the docs, or the search index. Runs at the emit boundary,
# inspecting every emitted page / feed / JSON blob for known
# secret-shaped tokens. Refuses the build (non-zero exit) if any pattern
# hits — failing the build is preferable to silently propagating a
# secret to the public site, RSS feeds, and gh-pages.
#
# This is *not* a substitute for keeping secrets out of the runner. It
# is a defence-in-depth check for the autonomous-agent failure mode where
# the agent paraphrases the runner's environment into prose.
_SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("AWS secret access key (heuristic)",
     re.compile(r"(?i)\baws_secret_access_key\s*[:=]\s*[\"']?[A-Za-z0-9/+=]{40}[\"']?")),
    # GitHub fine-grained PAT format: github_pat_<22 chars>_<59 chars>.
    # `\b` is unreliable around the underscore, so we drop it and rely on
    # the surrounding non-word context being absent of word characters.
    ("GitHub fine-grained PAT",
     re.compile(r"github_pat_[A-Za-z0-9]{22}_[A-Za-z0-9_]{50,}")),
    ("GitHub classic / OAuth token",
     re.compile(r"\b(?:ghp|gho|ghs|ghr|ghu)_[A-Za-z0-9]{36,255}\b")),
    ("Anthropic API key",
     re.compile(r"\bsk-ant-(?:api|admin|sid)[A-Za-z0-9]*-[A-Za-z0-9_-]{20,}\b")),
    ("OpenAI API key",
     re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{30,255}\b")),
    ("Slack token",
     re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("Stripe live key",
     re.compile(r"\b(?:sk|pk|rk)_live_[A-Za-z0-9]{20,}\b")),
    # Google API keys are exactly 39 chars including the AIza prefix
    # (4 + 35 = 39). Match exactly that to avoid false-positives on
    # arbitrary base64 substrings starting with AIza.
    ("Google API key",
     re.compile(r"(?<![A-Za-z0-9_-])AIza[0-9A-Za-z_-]{35}(?![A-Za-z0-9_-])")),
    ("PEM private key block",
     re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED |PGP )?PRIVATE KEY-----")),
    # Real JWTs have base64url segments. Each segment is at least 6
    # chars in practice (a header alone is ~30); we accept ≥6 to keep
    # the test sample short while still excluding obvious non-JWT
    # 3-segment dotted strings.
    ("JWT (eyJ. style)",
     re.compile(r"\beyJ[A-Za-z0-9_-]{6,}\.[A-Za-z0-9_-]{6,}\.[A-Za-z0-9_-]{6,}\b")),
]


# Scan gate: the lowercase literal(s) every pattern above cannot match
# without, and whether that literal must open a word (the pattern starts
# with `\b`). A substring test runs at C speed while each regex costs a full
# scan of the text, so a clean file (all of them, normally) costs one
# `lower()` and a few substring tests instead of eleven regex passes. A
# single combined alternation was measured first and is SLOWER in CPython
# (the alternation is tried at every position), so the gate stays literal.
# A NEW PATTERN MUST ADD ITS ANCHOR HERE: site/test_build.py feeds one
# sample per pattern through scan_for_secrets and fails on a missed label.
_SECRET_ANCHORS: dict[str, tuple[tuple[str, ...], bool]] = {
    "AWS access key id": (("akia",), True),
    "AWS secret access key (heuristic)": (("aws_secret_access_key",), True),
    "GitHub fine-grained PAT": (("github_pat_",), False),
    "GitHub classic / OAuth token": (("ghp_", "gho_", "ghs_", "ghr_", "ghu_"), True),
    "Anthropic API key": (("sk-ant-",), True),
    "OpenAI API key": (("sk-",), True),
    "Slack token": (("xoxa-", "xoxb-", "xoxp-", "xoxr-", "xoxs-"), True),
    "Stripe live key": (("_live_",), False),
    "Google API key": (("aiza",), False),
    "PEM private key block": (("-----begin ",), False),
    "JWT (eyJ. style)": (("eyj",), True),
}
_ASCII_WORD = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_")


def _secret_anchor_present(lowered: str, literals: tuple[str, ...], word_start: bool) -> bool:
    """True when `lowered` holds one of `literals` where the pattern could
    match: anywhere, or (word_start) not glued to a preceding ASCII word
    character, the one case where the pattern's leading `\b` must fail."""
    for lit in literals:
        i = lowered.find(lit)
        while i >= 0:
            if not word_start or i == 0 or lowered[i - 1] not in _ASCII_WORD:
                return True
            i = lowered.find(lit, i + 1)
    return False


def scan_for_secrets(text: str) -> list[tuple[str, str]]:
    """Return [(pattern_label, matched_excerpt), …] for any hits in `text`.
    Empty list means clean. Each pattern runs only when its anchor literal
    (`_SECRET_ANCHORS`) is present; a pattern without an anchor always
    runs."""
    lowered = text.lower()
    out: list[tuple[str, str]] = []
    for label, pat in _SECRET_PATTERNS:
        anchor = _SECRET_ANCHORS.get(label)
        if anchor is not None and not _secret_anchor_present(lowered, *anchor):
            continue
        m = pat.search(text)
        if m:
            sample = m.group(0)
            # Truncate so we don't echo the secret whole into stderr.
            redacted = sample[:8] + "…" + sample[-4:] if len(sample) > 16 else "***"
            out.append((label, redacted))
    return out


_SECRET_MASKS = [re.compile(pat.pattern, pat.flags & ~re.UNICODE | re.ASCII) for _label, pat in _SECRET_PATTERNS]


def mask_secrets(text: str) -> str:
    """`text` without any string `scan_for_secrets` would report. For words
    of outside records only (cve_stream.build): there a key-shaped string is
    somebody else's and must not stop a publish. Everywhere else the scan
    refuses the build. ASCII matching, because JSON writes a letter such as
    e-acute as an escape, which then ends a word. A closing quote stays, so
    markup around a match stays whole."""
    if not any(_secret_anchor_present(text.lower(), lits, False) for lits, _w in _SECRET_ANCHORS.values()):
        return text
    for pat in _SECRET_MASKS:
        text = pat.sub(lambda m: "[removed]" + (m.group(0)[-1] if m.group(0)[-1] in "\"'" else ""), text)
    return text


# === REGEXES ============================================================

CVE_RE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b")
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
    return bool(_SAFE_ID_RE.match(value))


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


def _demote_md_headings(md: str, *, by: int = 1) -> str:
    """Push every ATX heading in ``md`` down ``by`` levels (max h6). Used
    when a standalone document is appended inside another one."""
    def _shift(m: "re.Match[str]") -> str:
        return "#" * min(len(m.group(1)) + by, 6) + m.group(2)
    return re.sub(r"(?m)^(#{1,6})(\s+\S)", _shift, md)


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
_INLINE_AUTOLINK_RE = re.compile(r"(?<![\(\"<\w])(https?://[^\s<>\)]+)")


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

# ASCII control chars (excluding `\t`, `\n`, `\r`) and DEL. These never
# appear in legitimate brief / docs Markdown; they can confuse the
# renderer's `\x00`-prefixed placeholder substitution loop and should
# not survive into the output (the end-of-build self-check already
# refuses output that contains `\x00`, but stripping at the input
# boundary makes the renderer pipeline impossible to confuse in the
# first place).
_CONTROL_CHAR_RE = re.compile(r"[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]")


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


def _strip_controls(text: str) -> str:
    """Strip ASCII control characters that have no place in Markdown
    input. Tab / newline / carriage-return are preserved."""
    if not text:
        return text
    return _CONTROL_CHAR_RE.sub("", text)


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
_EM_DASH = "—"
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
        if inner_s and "(" not in inner_s and ")" not in inner_s:
            tail = after.lstrip()
            gap = "" if tail[:1] in {",", ".", ";", ":", "!", "?", ""} else " "
            return f"{before.rstrip()} ({inner_s}){gap}{tail}"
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
        return dedash_markdown(value) if key == "body" else dedash(value)
    if isinstance(value, list):
        return [_dedash_value(v, key=key) for v in value]
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            if k in _DEDASH_SKIP_KEYS:
                out[k] = _dedash_value(v, key="") if isinstance(v, (list, dict)) else v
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

_REPO_ENTRY_PATH_RE = re.compile(
    r"^(?:entries/)?(\d{4}-\d{2}-\d{2})/([a-z0-9][a-z0-9-]{0,59})(?:\.md|/)?$")
_REPO_RUN_PATH_RE = re.compile(r"^runs/\d{4}-\d{2}-\d{2}/([A-Za-z0-9][A-Za-z0-9:TZ-]{3,63})(?:\.md|/)?$")
_REPO_DAY_PATH_RE = re.compile(r"^(?:briefs|daily)/(\d{4}-\d{2}-\d{2})(?:\.md|/)?$")
_URL_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def github_repo() -> str:
    """`owner/name` of the repository on GitHub, "" when the deployment names
    none. The site then carries no GitHub link and never calls its API."""
    return os.environ.get("GITHUB_REPO", DEFAULT_GITHUB_REPO).strip()


def _feedback_url(path: str) -> str:
    """A page of the repository's "new issue" form, "" without a repository."""
    return f"https://github.com/{github_repo()}/issues/new{path}" if github_repo() else ""


def entry_feedback_url(entry: dict[str, Any]) -> str:
    """The form for one finding (.github/ISSUE_TEMPLATE/entry-feedback.yml, its
    field `entry`). The public entry id is the only value the address carries."""
    eid = str(entry["id"])
    return _feedback_url("?" + urllib.parse.urlencode(
        {"template": "entry-feedback.yml", "title": f"[entry] {eid}", "entry": eid}, quote_via=urllib.parse.quote, safe=""))


def _feedback_link(url: str, text: str) -> str:
    return (f'<a href="{_escape(url)}" target="_blank" rel="noopener noreferrer" title="Opens a public issue form on GitHub">'
            f"{_escape(text)}</a>" if url else "")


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
# A document that moved keeps its old address: page under /about/docs/ -> its new one.
MOVED_DOCS = {"cost-and-quality-v4.26": "measurements/2026-12-02-cost-and-quality"}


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
        if _known(f"{m.group(1)}/{m.group(2)}", _LINK_ENTRY_IDS):
            return f"{prefix}entries/{m.group(1)}/{m.group(2)}/{frag}"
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
    if rp in ("docs", "docs/"):
        return prefix + "about/docs/" + frag
    if rp in ("prompts", "prompts/"):
        return prefix + "about/prompts/" + frag
    if rp == "prompts/CHANGELOG.md":
        return prefix + "about/prompts/changelog/" + frag
    if rp in ("README.md", ""):
        return prefix + ("about/" if rp else "") + frag
    m = re.match(r"^(docs|prompts)/([^/]+)\.md$", rp)
    if m and (ROOT / rp).is_file():
        return prefix + f"about/{m.group(1)}/{m.group(2)}/" + frag
    m = re.match(rf"^docs/({'|'.join(DOC_FOLDERS)})(?:/(?:([^/]+)\.md)?)?$", rp)
    if m and (ROOT / rp).exists():
        page = "" if m.group(2) in (None, "README") else f"{m.group(2)}/"
        return prefix + f"about/docs/{m.group(1)}/{page}" + frag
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

    # Step 3: bold (greedy then italic).
    s = _INLINE_BOLD_RE.sub(lambda m: "\x00B" + m.group(1) + "\x00b", s)
    # Step 4: italic (`*...*` and `_..._`). Avoid eating bullet markers
    # by requiring no whitespace adjacent to the asterisks.
    s = _INLINE_ITAL_RE.sub(lambda m: "\x00I" + m.group(1) + "\x00i", s)
    s = _INLINE_ITAL_UNDER_RE.sub(lambda m: "\x00I" + m.group(1) + "\x00i", s)
    # Step 5: bare URL autolinks (only when not already inside an anchor).
    s = _INLINE_AUTOLINK_RE.sub(
        lambda m: f'<a href="{_escape(m.group(1))}" rel="noopener noreferrer">{_escape(m.group(1))}</a>',
        s,
    )
    # Step 6: now escape the remaining text. Markers \x00 are preserved.
    s = _escape(s)
    s = s.replace("\x00B", "<strong>").replace("\x00b", "</strong>")
    s = s.replace("\x00I", "<em>").replace("\x00i", "</em>")
    # Step 7: restore placeholders (codes + links) — fixed-point loop so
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


def render_markdown(md: str, *, base_url: str | None = None,
                    heading_offset: int = 0, heading_base: int | None = None,
                    anchor_prefix: str = "",
                    repo_links: tuple[str, str] | None = None) -> str:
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
            # Capture lang
            fence = line.lstrip()[:3]
            lang_match = re.match(r"^```\s*([a-zA-Z0-9_+-]*)\s*$", line.strip())
            lang = lang_match.group(1) if lang_match else ""
            i += 1
            buf: list[str] = []
            while i < n and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1  # consume closing fence
            cls = f' class="lang-{_escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{_escape(chr(10).join(buf))}</code></pre>")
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
            aligns: list[str] = []
            for s in sep_cells:
                if s.startswith(":") and s.endswith(":"):
                    aligns.append("center")
                elif s.endswith(":"):
                    aligns.append("right")
                else:
                    aligns.append("left")
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            out.append('<div class="table-wrap"><table>')
            out.append("<thead><tr>")
            for idx, h in enumerate(head_cells):
                a = aligns[idx] if idx < len(aligns) else "left"
                out.append(f'<th style="text-align:{a}">{render_inline(h, base_url=base_url, repo_links=repo_links)}</th>')
            out.append("</tr></thead><tbody>")
            for row in rows:
                out.append("<tr>")
                for idx, c in enumerate(row):
                    a = aligns[idx] if idx < len(aligns) else "left"
                    out.append(f'<td style="text-align:{a}">{render_inline(c, base_url=base_url, repo_links=repo_links)}</td>')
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
            inner = render_markdown("\n".join(buf2), base_url=base_url, repo_links=repo_links)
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
            out.append(_render_list(buf3, ordered=False, base_url=base_url, repo_links=repo_links))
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
                                    start=first_no, repo_links=repo_links))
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


_FENCE_RE = re.compile(r"^```\s*([a-zA-Z0-9_+-]*)\s*$")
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
                      repo_links: tuple[str, str] | None = None) -> str:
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
            m = _FENCE_RE.match(lines[k].strip())
            lang = m.group(1) if m else ""
            k += 1
            code: list[str] = []
            while k < len(lines) and not lines[k].lstrip().startswith("```"):
                code.append(lines[k])
                k += 1
            k += 1  # closing fence
            cls = f' class="lang-{_escape(lang)}"' if lang else ""
            parts.append(f"<pre><code{cls}>{_escape(chr(10).join(code))}</code></pre>")
            continue
        buf.append(lines[k])
        k += 1
    flush("\n".join(buf))
    return "".join(parts)


def _render_list(items: list[tuple[int, str]], *, ordered: bool, base_url: str | None,
                 start: int = 1, repo_links: tuple[str, str] | None = None) -> str:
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
                                 repo_links=repo_links)
            # Append inner to the previous li
            if out and out[-1].endswith("</li>"):
                out[-1] = out[-1][: -len("</li>")] + inner + "</li>"
            else:
                out.append(f"<li>{inner}</li>")
            continue
        # Render the item; if its body has a paragraph break, expand
        rendered = _render_list_item(text, base_url=base_url, repo_links=repo_links)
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
# host above) — do not trust memory/training data for this value — and never
# reintroduce a host listed in UMAMI_RETIRED_HOSTS. The import-time assertion
# after CSP_META enforces both rules on every build (including the deploy-site
# CI step, which runs `python3 site/build.py`).
ANALYTICS_ENABLED = BRANDING["analytics"]["provider"] == "umami"
# The footer's privacy line must stay true to the analytics switch:
# Umami is cookieless aggregate counting, which is still measurement.
_FOOTER_PRIVACY = (
    "no cookies · cookieless aggregate analytics" if ANALYTICS_ENABLED
    else "no cookies · no tracking"
)
UMAMI_WEBSITE_ID = BRANDING["analytics"]["umami"]["website_id"].strip()
UMAMI_SCRIPT_FILE = BRANDING["analytics"]["umami"]["script_file"].strip() if ANALYTICS_ENABLED else ""
UMAMI_SCRIPT_HOST = BRANDING["analytics"]["umami"]["script_host"].strip().rstrip("/")
UMAMI_BEACON_HOST = BRANDING["analytics"]["umami"]["beacon_host"].strip().rstrip("/")
UMAMI_RETIRED_HOSTS = ("https://api-gateway.umami.dev",)  # NEVER reintroduce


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


def umami_snippet(*, pfx: str, cachebust: str) -> str:
    """The analytics tag of one page, "" with analytics off."""
    if not ANALYTICS_ENABLED:
        return ""
    src = (f'src="{pfx}assets/vendor/{UMAMI_SCRIPT_FILE}?v={cachebust}" integrity="{UMAMI_INTEGRITY}" '
           f'crossorigin="anonymous" data-host-url="{UMAMI_BEACON_HOST}" ' if UMAMI_SCRIPT_FILE
           else f'src="{UMAMI_SCRIPT_HOST}/script.js" ')
    return f'<script defer {src}data-website-id="{UMAMI_WEBSITE_ID}" data-exclude-search="true"></script>'


# api.github.com is allowed in connect-src so the topbar GitHub badge can
# fetch the live star count client-side when the build-time fetch had no
# network (data/site.json then carries no `stars`). It is a public,
# unauthenticated, read-only endpoint; no analytics or tracking concern.
# A deployment without a GitHub repository allows no such call.
_CSP_GITHUB_API = " https://api.github.com" if github_repo() else ""
_CSP_UMAMI_SCRIPT = f" {UMAMI_SCRIPT_HOST}" if ANALYTICS_ENABLED and not UMAMI_SCRIPT_FILE else ""
_CSP_SCRIPT_SRC = "'self'" + _CSP_UMAMI_SCRIPT
_CSP_CONNECT_SRC = "'self'" + _CSP_GITHUB_API + _CSP_UMAMI_SCRIPT + (
    f" {UMAMI_BEACON_HOST}" if ANALYTICS_ENABLED else ""
)
CSP_META = (
    '<meta http-equiv="Content-Security-Policy" content='
    f"\"default-src 'self'; script-src {_CSP_SCRIPT_SRC}; "
    "style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
    f"connect-src {_CSP_CONNECT_SRC}; "
    "object-src 'none'; base-uri 'self'; form-action 'none'; "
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
    for _retired_host in UMAMI_RETIRED_HOSTS:
        assert _retired_host not in CSP_META, (
            f"retired Umami host {_retired_host!r} reappeared in the CSP · it no longer "
            f"receives beacons; the live host is {UMAMI_BEACON_HOST!r}. See UMAMI_RETIRED_HOSTS."
        )
else:
    assert umami_snippet(pfx="", cachebust="") == "" and "umami" not in CSP_META, (
        "analytics.provider is 'none' but an analytics host survived into the "
        "snippet or CSP · the off switch must remove every third-party origin"
    )

GH_ICON_SVG = (
    '<svg class="github-icon" viewBox="0 0 16 16" aria-hidden="true" focusable="false">'
    '<path fill-rule="evenodd" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 16 8c0-4.42-3.58-8-8-8z"/>'
    '</svg>'
)


# --- Branding-driven template fragments ---------------------------------
#
# Each helper resolves to the built-in upstream default when the matching
# config/branding.yaml value is empty, and to the operator's override
# (a file under site/branding/, copied to /branding/ in the output) when
# set. Byte-identical to the pre-branding template in the default state.

FAVICON_DATA_URI = branding_config.default_favicon_href(BRANDING)

_DEFAULT_BRAND_MARK_SVG = (
    '<svg viewBox="0 0 24 24" focusable="false" aria-hidden="true">\n'
    '          <path d="M3.5 12a8.5 8.5 0 0 1 17 0" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/>\n'
    '          <path d="M7.5 12a4.5 4.5 0 0 1 9 0" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.55"/>\n'
    '          <circle cx="12" cy="12" r="2" fill="currentColor"/>\n'
    '        </svg>'
)


def _branding_asset_url(rel: str, *, pfx: str, cachebust: str) -> str:
    return f"{pfx}branding/{_escape(rel)}?v={cachebust}"


def _brand_mark_html(*, pfx: str, cachebust: str) -> str:
    rel = BRANDING["logo"]["header_mark"].strip()
    if rel:
        return (
            f'<img class="brand-logo" '
            f'src="{_branding_asset_url(rel, pfx=pfx, cachebust=cachebust)}" alt="" />'
        )
    return _DEFAULT_BRAND_MARK_SVG


def _favicon_href(*, pfx: str, cachebust: str) -> str:
    rel = BRANDING["logo"]["favicon"].strip()
    if rel:
        return _branding_asset_url(rel, pfx=pfx, cachebust=cachebust)
    return FAVICON_DATA_URI


def _branding_css_links(*, pfx: str, cachebust: str) -> str:
    """Extra stylesheet <link>s after styles.css: the generated theme
    override (assets/css/branding.css) and the operator's free-form
    site/branding/custom.css · each only when it exists."""
    links = ""
    if BRANDING_CSS:
        links += f'\n<link rel="stylesheet" href="{pfx}assets/css/branding.css?v={cachebust}" />'
    if HAS_CUSTOM_CSS:
        links += f'\n<link rel="stylesheet" href="{pfx}branding/custom.css?v={cachebust}" />'
    return links


_FOOTER_TAGLINE_HTML = (
    f"<span>{_escape(FOOTER_TAGLINE)}</span>" if FOOTER_TAGLINE else ""
)
# `site.footer_lede` has no slot in the single-row footer; it stays in the
# branding contract for a fork that restores a taller one.
_COPYRIGHT_NOTE_HTML = _escape(
    " ".join(BRANDING["site"]["copyright_note"].split())
)


def _nav_segments_html(pfx: str, active_nav: str) -> str:
    """The Live / Daily / Changes segmented control. Live → the landing
    page (the rolling brief renders at the site root); Daily → the latest
    day page (LATEST_DAY_REL is set in main(); it falls back to the archive
    index when no page exists yet); Changes → the store-wide changelog."""
    def seg(nav_key: str, href: str, label: str, live_led: bool = False) -> str:
        active = " active" if active_nav == nav_key else ""
        cur = ' aria-current="page"' if active_nav == nav_key else ""
        led = '<span class="ld"><i></i></span>' if live_led else ""
        target = (pfx + href) or "./"
        return f'<a class="seg-btn{active}" href="{target}"{cur}>{led}{_escape(label)}</a>'
    return (
        seg("live", "", NAV_LIVE_LABEL, live_led=True)
        + seg("daily", LATEST_DAY_REL, NAV_DAILY_LABEL)
        + seg("changes", "changes/", NAV_CHANGES_LABEL)
    )


def _subnav_html(pfx: str, active_page: str) -> str:
    """Second topbar row: every pivot surface, exactly once. Primary
    knowledge-base surfaces on the left, secondary site links (feeds,
    about) right-aligned. Desktop-only — the mobile drawer carries the
    same links via `_more_menu_links(drawer=True)`. `active_page` marks
    the current surface ("entities" / "cves" / "attack" / "sources" /
    "threat-model" / "hunt" / "trends" / "ops" / "feeds" / "about" / "")."""
    items = [
        ("entities", "entities/", "Entities"),
        ("graph", "graph/", "Graph"),
        ("cves", "cves/", "CVEs"),
        ("stream", "stream/", "CVE stream"),
        ("attack", "attack/", "ATT&amp;CK"),
        ("threat-model", "threat-model/", "Threat model"),
        ("hunt", "hunt/", "Hunt"),
        ("sources", "sources/", "Sources"),
        ("trends", "trends/", "Trends"),
        ("ops", "ops/", "Operations"),
    ]
    tail_items = [
        ("feeds", "feeds/", "Feeds"),
        ("about", "about/", "About"),
    ]
    current = ' aria-current="page"'

    def link(key: str, href: str, label: str, extra_cls: str = "") -> str:
        active = " active" if active_page == key else ""
        cur = current if active_page == key else ""
        return (
            f'<a class="subnav-link{extra_cls}{active}" '
            f'href="{pfx}{href}"{cur}>{label}</a>'
        )

    links = "".join(link(k, h, l) for k, h, l in items)
    tail = "".join(link(k, h, l, " subnav-link--aux") for k, h, l in tail_items)
    return (
        '<nav class="subnav desktop-only" aria-label="Knowledge base">'
        '<div class="subnav-in">'
        f"{links}"
        f'<span class="subnav-spring" aria-hidden="true"></span>'
        f"{tail}"
        "</div></nav>"
    )


def _more_menu_links(pfx: str, active_page: str = "") -> str:
    """Mobile-drawer link set: the desktop subnav (which is hidden on
    mobile) plus the CVE stream and the site links. `active_page` as in
    `_subnav_html`."""
    # No "Archive" here: the daily archive is reached from the Daily view
    # itself (each day page links "All days").
    rows = [
        (f"{pfx}entities/", "Entities", "actors · malware"),
        (f"{pfx}graph/", "Graph", "threat graph"),
        (f"{pfx}cves/", "CVEs", "tracked"),
        (f"{pfx}stream/", "CVE stream", "leads, not reviewed"),
        (f"{pfx}attack/", "ATT&CK", "matrix"),
        (f"{pfx}threat-model/", "Threat model", "what matters here"),
        (f"{pfx}hunt/", "Hunt", "detections"),
        (f"{pfx}sources/", "Sources", "curated"),
        (f"{pfx}trends/", "Trends", "analysis"),
        (f"{pfx}ops/", "Operations", "runs"),
    ]
    tail = [
        (f"{pfx}about/", "About", ""),
        (f"{pfx}feeds/", "Feeds and data", ""),
        (f"{pfx}stix/", "STIX bundles", "2.1"),
    ]
    def row(href: str, label: str, hint: str) -> str:
        hint_html = f'<span class="mono">{_escape(hint)}</span>' if hint else ""
        here = ' aria-current="page"' if active_page and href == f"{pfx}{active_page}/" else ""
        return f'<a href="{href}"{here}>{_escape(label)} {hint_html}</a>'
    body = "".join(row(*r) for r in rows + tail)
    if github_repo():
        body += (
            f'<a href="https://github.com/{github_repo()}" target="_blank" rel="noopener noreferrer">GitHub '
            '<span class="mono"><span class="star">★</span> <span class="github-stars" id="github-stars-menu" hidden></span></span></a>'
        )
    return body


def _display_popover_inner() -> str:
    """Theme (system/light/dark) + reader-accommodation toggles. app.js /
    theme.js reflect the active state onto these controls."""
    return (
        '<div class="dpop-row"><span class="dpop-l">Theme</span>'
        '<div class="mini-seg" data-theme-seg>'
        '<button type="button" data-theme-set="system">System</button>'
        '<button type="button" data-theme-set="light">Light</button>'
        '<button type="button" data-theme-set="dark">Dark</button>'
        "</div></div>"
        '<div class="sep"></div>'
        '<button class="dpop-toggle" type="button" role="switch" aria-checked="false" data-font-toggle>'
        '<span class="dpop-tl"><b>Dyslexia-friendly</b><small>Legible font &amp; wider spacing</small></span>'
        '<span class="sw"><i></i></span></button>'
        '<button class="dpop-toggle" type="button" role="switch" aria-checked="false" data-density-toggle>'
        '<span class="dpop-tl"><b>Comfortable spacing</b><small>Looser line height</small></span>'
        '<span class="sw"><i></i></span></button>'
    )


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
    """Return a complete HTML document.

    `skip` is a second skip link (anchor, label) past a page's own controls.
    A breadcrumb of three or more steps shows its parents above the page,
    except where `seo["parents"]` is False (the page has its own way back).

    `home_relative_prefix` is "../" * depth · used to point relative asset
    references back to the site root from a nested path. `active_nav` is
    one of "live" / "daily" (marks the active segment).
    """
    rel_alternate = rel_alternate or []
    alt_links = "".join(
        f'<link rel="alternate" type="{_escape(t)}" title="{_escape(title_)}" href="{_escape(href)}" />'
        for t, title_, href in rel_alternate
    )
    pfx = home_relative_prefix
    body_attr = f' class="{_escape(body_class)}"' if body_class else ""
    gh_link = (
        f'\n      <a class="ghlink" id="github-link" href="https://github.com/{github_repo()}" target="_blank" '
        'rel="noopener noreferrer" aria-label="GitHub repository" title="View source on GitHub">'
        f'{GH_ICON_SVG}<span class="github-stars" id="github-stars" hidden></span></a>'
    ) if github_repo() else ""
    gh_foot = (f'\n    <a href="https://github.com/{github_repo()}" target="_blank" rel="noopener noreferrer">GitHub</a>'
               if github_repo() else "")
    feedback = _feedback_link(_feedback_url("/choose"), "Give feedback")
    feedback = f"\n    {feedback}" if feedback else ""
    segments = _nav_segments_html(pfx, active_nav)
    skip2 = f'\n<a class="skip" href="{_escape(skip[0])}">{_escape(skip[1])}</a>' if skip else ""

    # --- SEO / social / structured-data head fragments ------------------
    seo = seo or {}
    robots = seo.get("robots") or "index, follow, max-image-preview:large"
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
    tw_card = "summary_large_image" if image else "summary"
    image_tags = (
        f'<meta property="og:image" content="{_escape(image)}" />'
        f'<meta name="twitter:image" content="{_escape(image)}" />'
        if image
        else ""
    )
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
<meta name="robots" content="{_escape(robots)}" />
<link rel="canonical" href="{_escape(canonical)}" />
<meta property="og:site_name" content="{_escape(SITE_NAME)}" />
<meta property="og:type" content="{_escape(og_type)}" />
<meta property="og:title" content="{_escape(title)}" />
<meta property="og:description" content="{_escape(description)}" />
<meta property="og:url" content="{_escape(canonical)}" />
<meta property="og:locale" content="{_escape(SITE_LOCALE)}" />{image_tags}{article_tags}
<meta name="twitter:card" content="{tw_card}" />
<meta name="twitter:title" content="{_escape(title)}" />
<meta name="twitter:description" content="{_escape(description)}" />
<link rel="stylesheet" href="{pfx}assets/css/styles.css?v={cachebust}" />{_branding_css_links(pfx=pfx, cachebust=cachebust)}
<link rel="alternate" type="application/rss+xml" title="{_escape(SITE_NAME)} · Daily" href="{pfx}feed.xml" />
<link rel="alternate" type="application/rss+xml" title="{_escape(SITE_NAME)} · Per item" href="{pfx}feed-items.xml" />
<link rel="alternate" type="application/stix+json" title="{_escape(SITE_NAME)} · STIX 2.1 recent" href="{pfx}stix/recent.json" />
<link rel="sitemap" type="application/xml" href="{pfx}sitemap.xml" />
<link rel="icon" href="{_favicon_href(pfx=pfx, cachebust=cachebust)}" />
{alt_links}
{umami_snippet(pfx=pfx, cachebust=cachebust)}
<!-- Path prefix back to the site root, used by app.js to build URLs. -->
<meta name="cti-site-prefix" content="{pfx}" />
<script src="{pfx}assets/js/theme.js?v={cachebust}"></script>
<script defer src="{pfx}assets/js/search.js?v={cachebust}"></script>
<script defer src="{pfx}assets/js/app.js?v={cachebust}"></script>
<script defer src="{pfx}assets/vendor/filter.min.js?v={cachebust}"></script>
{ld_tags}
{extra_head}
</head>
<body{body_attr}>
<a class="skip" href="#main">Skip to content</a>{skip2}
<header class="topbar">
  <div class="topbar-in">
    <a class="brand" href="{pfx}" aria-label="Home · {_escape(SITE_NAME)}">
      <span class="brand-mark" aria-hidden="true">{_brand_mark_html(pfx=pfx, cachebust=cachebust)}</span>
      <span class="brand-text"><strong>{_escape(WORDMARK_STRONG)}</strong><span class="tld">{_escape(WORDMARK_ACCENT)}</span></span>
    </a>
    <nav class="seg" aria-label="Briefs">{segments}</nav>
    <div class="util desktop-only">
      <button type="button" class="search" data-search-open aria-label="Search">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg>Search<span class="kbd">/</span>
      </button>
      <div class="more-wrap">
        <button class="ib" type="button" data-display-toggle aria-label="Display and accessibility settings" title="Display &amp; accessibility" aria-expanded="false"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="M4 7h9M17 7h3M4 17h3M11 17h9"></path><circle cx="15" cy="7" r="2.2"></circle><circle cx="9" cy="17" r="2.2"></circle></svg></button>
        <div class="menu dpop" data-display-menu hidden>{_display_popover_inner()}</div>
      </div>{gh_link}
    </div>
    <div class="util mobile-only">
      <button class="ib" type="button" data-search-open aria-label="Search" title="Search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg></button>
      <button class="ib" type="button" data-drawer-toggle aria-label="Open menu" title="Menu" aria-expanded="false" aria-controls="site-drawer"><svg class="ic-open" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"></path></svg><svg class="ic-close" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg></button>
    </div>
  </div>
  {_subnav_html(pfx, active_page)}
  <div class="drawer mobile-only" id="site-drawer" data-drawer hidden>
    <button type="button" class="msearch" data-search-open><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg>Search</button>
    {_more_menu_links(pfx, active_page)}
    <div class="dpop-row" style="padding:12px 6px 4px;border-top:1px solid var(--border-soft);margin-top:6px;"><span class="dpop-l">Theme</span><div class="mini-seg" data-theme-seg><button type="button" data-theme-set="system">System</button><button type="button" data-theme-set="light">Light</button><button type="button" data-theme-set="dark">Dark</button></div></div>
    <button class="dpop-toggle" type="button" role="switch" aria-checked="false" data-font-toggle><span class="dpop-tl"><b>Dyslexia-friendly</b><small>Legible font &amp; spacing</small></span><span class="sw"><i></i></span></button>
    <button class="dpop-toggle" type="button" role="switch" aria-checked="false" data-density-toggle><span class="dpop-tl"><b>Comfortable spacing</b><small>Looser line height</small></span><span class="sw"><i></i></span></button>
  </div>
</header>
<div class="aibar" data-aibar>
  <div class="aibar-in">
    <span class="idot" aria-hidden="true"></span>
    <span>{AI_BAR_HTML}</span>
    <a href="{pfx}about/">{_escape(AI_BAR_LINK_LABEL)}</a>
    <button class="aiclose" type="button" data-ai-dismiss title="Dismiss · I understand" aria-label="Dismiss AI notice">✕</button>
  </div>
</div>
<div class="search-modal" data-search-modal role="dialog" aria-modal="true" aria-label="Search">
  <div class="search-modal__scrim" data-search-close></div>
  <div class="search-modal__panel">
    <form class="searchbox" role="search" data-search-form>
      <div class="search-modal__head">
        <div class="searchbox">
          <label class="visually-hidden" for="q">Search findings, CVEs, names, sources</label>
          <input id="q" type="search" autocomplete="off" spellcheck="false" placeholder="Search" />
          <kbd class="kbd-hint" aria-hidden="true">esc</kbd>
        </div>
        <button type="button" class="search-close" data-search-close aria-label="Close search"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg></button>
      </div>
      <ul id="suggestions" class="suggestions" role="listbox" aria-label="Search results" hidden></ul>
    </form>
  </div>
</div>
<main id="main" class="main"><div class="view">{parents}{body}</div></main>
<footer class="footer" role="contentinfo">
  <div class="foot">
    <span>© {datetime.now(timezone.utc).year} {_escape(SITE_NAME)}{" · " + _COPYRIGHT_NOTE_HTML if _COPYRIGHT_NOTE_HTML else ""}</span>{_FOOTER_TAGLINE_HTML}
    <a href="{pfx}about/prompts/verification/">Verification policy</a>
    <a href="{pfx}about/">How this works</a>
    <a href="{pfx}feeds/">RSS</a>{feedback}{gh_foot}
    <span class="foot-end" id="footer-meta">build {_escape(cachebust[:7])} · {_FOOTER_PRIVACY}</span>
  </div>
</footer>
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
    class: A/B → high (green), C → med (amber), D–F → low (red). Tolerates the
    legacy HIGH/MEDIUM/LOW tokens on any historical data."""
    key = (letter or "").strip().upper()
    if key in ("A", "B", "HIGH"):
        return "badge--high"
    if key in ("C", "MEDIUM"):
        return "badge--med"
    return "badge--low"


def reliability_badge(r: str) -> str:
    """Source-reliability badge for the NATO Admiralty letters A–F."""
    meaning = ADMIRALTY_RELIABILITY_MEANING.get((r or "").strip().upper())
    title = (
        f' title="Admiralty source reliability · {_escape(_meaning_short(meaning))}"'
        if meaning else ""
    )
    return f'<span class="badge {reliability_tier_class(r)}"{title}>{_escape(r or "")}</span>'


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

# Compact section labels for dense UI (the recent-runs overview breakdown).
SECTION_SHORT: dict[str, str] = {
    "active-threats": "Threats",
    "trending-vulnerabilities": "Vulns",
    "research": "Research",
    "updates": "Updates",
    "deep-dive": "Deep dive",
}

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


def verification_flag_badges(flags: Any, *, suffix: str = "") -> str:
    """The verification statuses entries about a record carry, as neutral
    badges: "incl. single-source" means at least one referencing entry is
    single-sourced, never a verdict on the record. The single-source family
    (plain, national CERT, victim disclosure) folds into one badge whose
    tooltip names its kinds: raw codes side by side read as a stutter
    (site review 2026-12-07)."""
    groups: dict[str, list[str]] = {}
    for f in flags or []:
        code = str(f).lower()
        groups.setdefault("single-source" if code.startswith("single-source") else code, []).append(code)
    return "".join(
        ' <span class="badge" title="At least one entry about this record carries this verification status'
        + (": " + _escape(", ".join(VERIFICATION_BADGE_LABEL.get(m, m) for m in members)) if len(members) > 1 else "")
        + f'">incl. {_escape(VERIFICATION_BADGE_LABEL.get(group, group))}{_escape(suffix)}</span>'
        for group, members in groups.items()
    )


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


def entries_in_window(entries: list[dict[str, Any]], since: datetime,
                      until: datetime | None = None) -> list[dict[str, Any]]:
    return content_model.entries_in_window(entries, since, until)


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


def _cvss_chip(value: Any, cls: str, version: str | None = None) -> list[str]:
    """The rail's CVSS chip: the score, the full scoring note as its tooltip.
    A value without a score shows the note unlabelled ("medium (nginx.org
    rating)"), "n/a" shows nothing."""
    score, note = _cvss_score(value), _cvss_note(value)
    title = f' title="{_escape(note)}"' if note else ""
    if score:
        return [f'<span class="mono {cls}"{title}>{_escape(_cvss_words(score, version))}</span>']
    if note:
        return [f'<span class="{cls}">{_escape(_clip_words(note, 60))}</span>']
    return []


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


def _fmt_utc_stamp(ts_str: str | None) -> str:
    """`2026-07-03T04:21:09Z` → `2026-07-03 04:21 UTC` · the bare stamp for
    a labelled metadata row (the label supplies the word, not the value)."""
    ts = parse_ts(ts_str)
    return ts.strftime("%Y-%m-%d %H:%M") + " UTC" if ts else ""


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


def _page_help(*paragraphs: str) -> str:
    """The longer "how to read this" text of a page, closed under its one
    line of introduction. Each paragraph is HTML."""
    return ('<details class="page-help"><summary>How to read this page</summary>'
            + "".join(f"<p>{p}</p>" for p in paragraphs) + "</details>")


def _fold(summary_html: str, inner_html: str, cls: str = "", *, anchor: str = "") -> str:
    """A collapsed `<details class="fold">` for what a reader opens on
    demand. app.js opens it on a jump to an anchor inside and before
    printing."""
    c = f"fold {cls}".strip()
    ident = f' id="{_escape(anchor)}"' if anchor else ""
    return f'<details class="{c}"{ident}><summary>{summary_html}</summary>{inner_html}</details>'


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
        body_md, base_url=base_url, repo_links=_entry_repo_links(entry, prefix))) if body_md else ""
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
        f'data-entities="{_escape(" ".join(entry_watch_keys(entry)))}" '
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
        f'data-entities="{_escape(" ".join(entry_watch_keys(entry)))}" '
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


def render_legacy_callout(entry: dict[str, Any]) -> str:
    """The entry page's caveat for a v2-migrated entry no audit has
    re-verified (empty for every other entry)."""
    if not entry.get("legacy_unverified"):
        return ""
    return (
        '<aside class="callout callout--caveat legacy-note" role="note" '
        'aria-label="Not re-verified">'
        '<span class="callout__label">Not re-verified</span>'
        f'<div class="callout__body"><p>{_escape(LEGACY_UNVERIFIED_NOTE)}</p></div>'
        "</aside>\n"
    )


def render_badges(entry: dict[str, Any], *, prefix: str = "", full: bool = False) -> str:
    """The `.badges` strip at the top of a finding / entry
    detail. Priority, CVE (linked to its page), exploited, updated, and the
    reliability rating — the Admiralty classification (or the org-triage
    rating on triage-kind entries) rides on EVERY card so how much to trust
    an item reads at a glance in the live and daily views alike;
    `full` adds kind / deep-dive / watchlist (entry detail)."""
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
        if entry.get("watchlist_hit"):
            parts.append('<span class="b" title="Included via an org-profile watchlist match">watchlist</span>')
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


def _entry_attrs(entry: dict[str, Any], updated: str | None = None) -> str:
    """The data attributes every card and row of a finding carries: the day
    page's chips, the reader's watch list (`entry_watch_keys`) and the
    entity index filter on them. `updated` is the moment the row stands for,
    the entry's own `updated_at` by default."""
    return (
        f'data-entry-id="{_escape(entry["id"])}" '
        f'data-tags="{_escape(" ".join(entry.get("tags") or []))}" '
        f'data-regions="{_escape(" ".join(entry.get("regions") or []))}" '
        f'data-entities="{_escape(" ".join(entry_watch_keys(entry)))}" '
        f'data-kind="{_escape(entry.get("kind") or "")}" '
        f'data-priority="{_escape(_pri_of(entry))}" '
        f'data-discovered="{_escape(entry.get("discovered_at") or "")}" '
        f'data-updated="{_escape(entry.get("updated_at") or "" if updated is None else updated)}"'
    )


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


def _change_class(change: dict[str, Any]) -> str:
    """The color follows the word: a line labelled "Update" has none of its
    own, and a corrected fact never gets the color of a new one."""
    if change["label"] in reader_view.CORRECTED_LABEL.values():
        return "correction"
    return "update" if change["label"] == "Update" else _escape(change["kind"] or "update")


def _change_html(change: dict[str, Any]) -> str:
    """The change line: what kind of change in words, then the line."""
    return (f'<p class="row-c"><span class="ck ck--{_change_class(change)}">{_escape(change["label"])}</span> '
            f'{_escape(change["line"])}</p>')


def _exploited_ids(entry: dict[str, Any]) -> list[str]:
    """The CVEs of the entry whose own record reports exploitation."""
    return [str(c["id"]) for c in reader_view.cve_records(entry) if reader_view.is_exploited(c)]


def render_facts_line(entry: dict[str, Any], *, prefix: str = "") -> str:
    """What a responder checks first, on one line: CVE, exploited, fix,
    rating, tasks. An entry without a CVE names its kind instead. When only
    some CVEs are exploited the line says how many and links the first."""
    bits: list[str] = []
    ids = _lead_cve_ids(entry)
    if ids:
        more = f" +{len(ids) - 1}" if len(ids) > 1 else ""
        bits.append(f'<span><a class="fx--cve" href="{prefix}entities/{_escape(ids[0])}/">{_escape(ids[0])}</a>{more}</span>')
    elif entry.get("kind"):
        bits.append(f'<span>{_escape(str(entry["kind"]))}</span>')
    hot = _exploited_ids(entry)
    if hot and len(hot) < len(ids):
        bits.append(f'<span class="fx--exp"><a class="fx--bad" href="{prefix}entities/{_escape(hot[0])}/" '
                    f'title="{_escape(", ".join(hot))}">{len(hot)} of {len(ids)} exploited</a></span>')
    elif _entry_exploited(entry):
        bits.append('<span class="fx--exp fx--bad">exploited</span>')
    fix, cls = reader_view.fix_state(entry)
    if fix:
        bits.append(f'<span class="fx--{cls}">{fix}</span>')
    lens = [r for r in entry.get("regions") or [] if r in ORG_LENS_REGIONS]
    if lens:
        bits.append(f'<span>{_escape(_region_name(lens[0]))}</span>')
    bits.append(f'<span>{_rating_words(entry)}</span>')
    n = len(entry_tasks(entry))
    if n:
        bits.append(f'<span class="fx--do">{_plural(n, "task")}</span>')
    return '<p class="fx-line">' + "".join(bits) + "</p>"


def _region_name(region: str) -> str:
    """`dach` is DACH and `uk` is UK, other regions read as names."""
    words = str(region).replace("-", " ")
    return words.upper() if words in ("dach", "us", "uk", "apac", "latam") else words.title()


# Theme tags that are abbreviations or read wrong as plain words.
_TAG_NAME = {
    "rce": "Remote code execution", "lpe": "Local privilege escalation", "priv-esc": "Privilege escalation",
    "auth-bypass": "Authentication bypass", "pre-auth": "No login needed", "dos": "Denial of service", "ddos": "DDoS",
    "sqli": "SQL injection", "info-disclosure": "Information disclosure", "ot-ics": "OT and ICS", "ai-abuse": "AI abuse",
    "cisa-kev": "CISA KEV", "poc-public": "Public exploit", "patch-available": "Fix available", "no-patch": "No fix",
    "actively-exploited": "Exploited", "north-korea-nexus": "North Korea nexus", "enisa-critical": "ENISA critical",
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


def _facet_name(facet: str, value: Any) -> str:
    """A region, sector or theme slug as the words of a fact."""
    if facet == "tags":
        return _TAG_NAME.get(str(value)) or str(value).replace("-", " ").capitalize()
    return _region_name(value) if facet == "regions" else str(value).replace("-", " ").capitalize()


def _rating_words(entry: dict[str, Any]) -> str:
    """The rating (Admiralty code or the organization's triage category) and
    the verification state."""
    code = content_model.classification_code(entry)
    tri = entry.get("org_triage")
    if not code and isinstance(tri, dict):
        code = str(tri.get("code") or tri.get("category") or "")
    return " ".join(_escape(x) for x in (code, _verif_meta(entry)[1]) if x)


def render_do_line(entry: dict[str, Any]) -> str:
    """What to do now, on the row of a critical finding: the title of its
    immediate action. "" for every other row."""
    ia = entry.get("immediate_action")
    text = _strip_md_emphasis(str(ia.get("title") or "")).strip() if isinstance(ia, dict) else ""
    return (f'<p class="row-s row-do"><b>Do now:</b> {_escape(text)}</p>'
            if text and _pri_of(entry) == "critical" else "")


def render_feed_row(entry: dict[str, Any], state: str, *, prefix: str = "",
                    rec: dict[str, Any] | None = None, change: dict[str, Any] | None = None,
                    filterable: bool = False, to_update: bool = False,
                    show_priority: bool = False) -> str:
    """One finding as a compact row, the same everywhere on the site.

    `new`      headline, one sentence, the facts (plus the change line when
               the entry already changed after it was published)
    `changed`  headline, the change, the facts
    `quiet`    one line in the closed list of smaller updates

    A critical row says what to do now in place of the summary.
    `filterable` (day, changes and entity pages) adds the `finding` class and
    the attributes the chips and the watch list read. `to_update`
    (/changes/) links the record instead of the finding and leaves out the
    time, `show_priority` puts the priority word in front of the title where
    no group heading says it."""
    url = f"{prefix}{entry_url_path(entry)}"
    pri = _pri_of(entry)
    title = _escape(_entry_name(entry))
    word = f'<span class="pri pri--{pri}">{pri.capitalize()}</span> ' if show_priority else ""
    attrs = (_entry_attrs(entry, str(rec.get("at") or "") if rec else None) if filterable
             else f'data-entry-id="{_escape(entry["id"])}"')
    fcls = "finding " if filterable else ""
    at = str(rec.get("at") or "") if rec else ""

    def stamp(ts: Any, word: str = "", day: bool = False) -> str:
        text = _fmt_stamp(ts)[:10] if day else _fmt_stamp(ts)
        return f'<time datetime="{_escape(str(ts or ""))}">{word}{_escape(text)}</time>'

    # Two moments when the entry changed, so a wider window still says that
    # it changed today. brief.js lifts this cell into a new row.
    published = entry.get("discovered_at")
    when = ('<div class="row-w">' + (stamp(published) if not rec else stamp(at) if state == "quiet" else
                                     stamp(at, "changed ") + stamp(published, "new ", day=True)) + "</div>"
            ) if not to_update else ""

    if state != "new" and (state == "quiet" or to_update):
        url += f"#update-{at}"
    if state == "quiet":
        line = (change or {}).get("line") or ""
        if (change or {}).get("label", "Detail") != "Detail":
            line = f'{change["label"]}: {line}'
        return (f'<li class="{fcls}qrow" data-card {attrs}>'
                f'<span class="row-t">{word}<a href="{_escape(url)}">{title}</a></span>'
                f'<span class="q-l">{_escape(line)}</span>{when}</li>')
    if state == "changed":
        return (f'<article class="{fcls}row row--changed" data-card {attrs}>'
                f'<h3 class="row-t">{word}<a href="{_escape(url)}">{title}</a></h3>'
                f"{_change_html(change or {})}{render_do_line(entry)}{render_facts_line(entry, prefix=prefix)}{when}</article>")
    lead = render_do_line(entry) or (
            "" if pri == "routine" else
            f'<p class="row-s">{_escape(reader_view.first_sentence(entry.get("summary") or ""))}</p>')
    # Day and entity pages address a finding as `#<day>-<slug>`.
    anchor = f' id="{_escape(str(entry["id"]).replace("/", "-"))}"' if filterable else ""
    return (f'<article class="{fcls}row row--new"{anchor} data-card {attrs}>'
            f'<h3 class="row-t">{word}<a href="{_escape(url)}">{title}</a></h3>'
            f'{_change_html(change) if change else ""}{lead}{render_facts_line(entry, prefix=prefix)}'
            f"{when}</article>")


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


def _lens_label() -> str:
    """The home region in words, for the line that explains a group's order."""
    names = [_region_name(r) for r in ORG_LENS_REGIONS]
    return ", ".join(names[:-1]) + (" and " if names[1:] else "") + "".join(names[-1:])


def _tier_html(priority: str, rows_html: list[str], home_first: bool = False) -> str:
    """One priority group. `home_first`: findings of the home region stand
    before newer ones, which the heading says. Mirrored in brief.js."""
    note = f' <span class="tier-o">{_escape(_lens_label())} first</span>' if home_first else ""
    return (f'<section class="tier tier--{priority}"><h2 class="tier-h">{priority.capitalize()} '
            f'<span class="tier-n">{len(rows_html)}</span>{note}</h2>{"".join(rows_html)}</section>')


def _quiet_html(rows_html: list[str], prefix: str) -> str:
    """The closed list under the feed. Mirrored in brief.js."""
    if not rows_html:
        return ""
    return (f'<details class="quiet" data-quiet><summary>{_plural(len(rows_html), "smaller update")}</summary>'
            f'<ul>{"".join(rows_html)}</ul><p class="quiet-all"><a href="{prefix}changes/">All changes</a></p></details>')


def render_feed(rows: list[tuple], quiet: list[tuple], *, prefix: str = "", filterable: bool = False) -> str:
    """The feed of the landing and the day pages: one group per priority,
    then the smaller updates."""
    out = []
    for p in content_model.PRIORITIES:
        tier = [x for x in rows if _pri_of(x[0]) == p]
        if tier:
            home = [x[1] == "new" and _entry_region_lens_hit(x[0]) for x in tier]
            out.append(_tier_html(p, [render_feed_row(e, st, prefix=prefix, rec=r, change=c, filterable=filterable)
                                      for e, st, r, c in tier], any(home) and not all(home)))
    out.append(_quiet_html([render_feed_row(e, st, prefix=prefix, rec=r, change=c, filterable=filterable)
                            for e, st, r, c in quiet], prefix))
    return "".join(out) or '<p class="feed-empty">Nothing in this window met the bar. Widen the window to look further back.</p>'


def feed_payload(entry: dict[str, Any], *, prefix: str, since: str = "") -> dict[str, Any]:
    """The entry's feed rows, rendered once, for data/timeline.json: brief.js
    picks a row by window and never builds one. `updates` holds the records of
    `reader_view.feed_updates` from `since` on, oldest first, and `returns` says whether the
    record brings the entry back to the feed."""
    ups = []
    for r in reader_view.feed_updates(entry):
        if str(r.get("at") or "") < since:
            continue
        c = reader_view.change_of(r)
        ups.append({"at": str(r.get("at") or ""), "run_id": str(r.get("run_id") or ""),
                    "returns": c["returns"],
                    "html": render_feed_row(entry, "changed" if c["returns"] else "quiet",
                                            prefix=prefix, rec=r, change=c)})
    return {"new": render_feed_row(entry, "new", prefix=prefix), "updates": ups,
            "tasks": render_task_group(entry, prefix=prefix)}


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
    section_key: str | None = None,
    base_url: str | None = None,
    entries_by_id: dict[str, dict[str, Any]] | None = None,
    heading_level: int = 3,
    is_new: bool = False,
    lead: bool = False,
) -> str:
    """The canonical `.finding` · used on day pages, entity-page embeds,
    feed bodies and briefbook.json. Carries data-tags/data-regions/
    data-entities/data-kind/data-priority/data-discovered/data-updated so
    the live filter chips, the reader's watch list (`entry_watch_keys`) and
    brief.js keep working. The main analysis renders first,
    then evidence, then every changelog record as a styled
    `.entry-update` block (render_update_sections). `section_key` is
    retained for signature compatibility (findings are grouped by their
    section server-side)."""
    url = f"{prefix}{entry_url_path(entry)}"
    body_html = enhance_brief_item_html(
        # The card's own title is an <h3>, and the same body renders on
        # several cards per page: start the body's headings below the title
        # and namespace their anchors by entry id.
        render_markdown(_entry_body_markdown(entry), base_url=base_url,
                        heading_base=4,
                        anchor_prefix=f'{str(entry["id"]).replace("/", "-")}-',
                        repo_links=_entry_repo_links(entry, prefix))
    )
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
        f'data-entities="{_escape(" ".join(entry_watch_keys(entry)))}" '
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


def render_run_note(run: dict[str, Any], *, base_url: str | None = None,
                    head_level: int = 3, prefix: str = "") -> str:
    """One run record's verification & coverage notes under a compact
    header (run_id, models, window_hours, entries_published).

    ``head_level`` is the heading level of that compact header; the record's
    own headings render one level below it. A day page with no entries has
    nothing between its `<h1>` and these notes, so it passes 2. `prefix` is
    the page's site-root prefix: the record's repo-relative links (an audit
    report under docs/audits/, a sibling run record) route through it."""
    rid = str(run.get("run_id") or "?")
    bits: list[str] = []
    kind = str(run.get("kind") or "")
    if kind and kind != "intel":
        bits.append(_escape(kind))
    model = run.get("model")
    if model:
        bits.append(_escape(str(model)))
    wh = run.get("window_hours")
    if isinstance(wh, (int, float)):
        bits.append(f"window {wh:g} h")
    ep = run.get("entries_published")
    if isinstance(ep, int):
        bits.append(f"{ep} entr{'y' if ep == 1 else 'ies'} published")
    header_meta = " · ".join(bits)
    # The record is authored as a standalone document (its own `# Run …`
    # title). Embedded under this note's h3 — several notes to a day page —
    # it must not open a second <h1>, and its heading anchors must be
    # namespaced by run id or every note claims the same ones.
    body_html = render_markdown(
        run.get("body") or "",
        base_url=base_url,
        heading_base=min(head_level + 1, 6),
        anchor_prefix=f"{slugify(rid)}-",
        repo_links=_run_repo_links(run, prefix),
    )
    hl = max(2, min(head_level, 5))
    return (
        f'<div class="run-note" data-run-id="{_escape(rid)}">'
        f'<h{hl} class="run-note__head"><span class="mono">{_escape(rid)}</span>'
        + (f' <span class="muted">· {header_meta}</span>' if header_meta else "")
        + f"</h{hl}>"
        f'<div class="run-note__body">{body_html}</div>'
        "</div>"
    )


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


def _verif_block(runs: list[dict[str, Any]], *, base_url: str | None = None,
                 heading: str, empty: str, prefix: str = "") -> str:
    """The `.verif` provenance block at the foot of a day brief.
    Collapsed by default (a <details>); each run's notes are rendered as a
    cleanly separated block, revealed on click."""
    notes = [render_run_note(r, base_url=base_url, head_level=2, prefix=prefix)
             for r in runs or []]
    inner = "".join(notes) if notes else f"<p>{empty}</p>"
    count = len(notes)
    summary_meta = (
        f'<span class="verif-count">{count} run' + ("" if count == 1 else "s") + "</span>"
        if count else '<span class="verif-count">notes</span>'
    )
    return (
        '<details class="verif">'
        f'<summary class="vh">{heading}{summary_meta}'
        '<svg class="verif-chev" viewBox="0 0 24 24" width="12" height="12" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">'
        '<path d="M6 9l6 6 6-6"></path></svg></summary>'
        f'<div class="verif-body">{inner}</div>'
        "</details>"
    )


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
    run_notes: bool = True,
) -> str:
    """The body of one day in the daily RSS feed: the day's sections with
    whole cards, because a feed body has no other page to open. (The day
    page groups by priority like the live brief.) `entries` must already be
    scoped to the day (by discovered_at).
    `runs` are the day's run records (their bodies become § Verification,
    or with `run_notes=False`, the feed's case, one provenance line that
    links `base_url`).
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
                e, prefix=prefix, section_key=key, base_url=base_url,
                entries_by_id=by_id, lead=(e.get("priority") == "critical"),
            )
            for e in section_entries
        )
        out.append(_sect_header(num, _sect_title(key, title), len(section_entries)) + findings)
        secnav_items.append((_sect_title(key, title), len(section_entries)))

    out.insert(1, _secnav_html(secnav_items))
    if run_notes:
        out.append(_verif_block(
            runs, base_url=base_url, prefix=prefix,
            heading="Verification &amp; coverage notes",
            empty="Every essential source was fetched; no single-source or contradicted items in this window.",
        ))
    elif base_url:
        # A feed body names its provenance and links the page that carries
        # each run's notes instead of repeating them in every item.
        n = len(runs or [])
        out.append(
            '<p class="verif">AI-generated by '
            + (f"{n} pipeline run" + ("" if n == 1 else "s") if n else "the pipeline")
            + f', no human review. Each run\'s verification and coverage notes are on the '
            f'<a href="{_escape(base_url)}">day page</a>.</p>'
        )
    return "".join(out)


# === LIVE BRIEF + DAY PAGES (v3) =======================================

DEFAULT_WINDOW_HOURS = 24
BRIEF_WINDOW_CHOICES = (6, 12, 24, 48, 72, 168)
BRIEFBOOK_WINDOW_DAYS = 35
ALERTS_WINDOW_DAYS = 7


def open_criticals(entries: list[dict[str, Any]], ref_ts: datetime,
                   days: int = ALERTS_WINDOW_DAYS) -> list[dict[str, Any]]:
    """The `priority: critical` entries whose last reader-facing change
    (`entry_last_changed_at`) falls in the last `days` days up to `ref_ts`:
    the alerts.json window for notification hooks. The landing alarm
    follows the reading window instead."""
    since = (ref_ts - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    until = ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ")
    return [e for e in entries if _pri_of(e) == "critical"
            and since <= entry_last_changed_at(e) <= until]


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
                     key=lambda r: (near.index(r) if r in near else len(near), _region_name(r).lower()))
    return kinds, tags, regions


def render_filter_toggle() -> str:
    return (
        '<button class="ftoggle" type="button" data-filter-toggle aria-expanded="false">'
        '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4"></path></svg>'
        'Filter<span class="fcount" data-filter-count hidden>0</span>'
        '<svg class="fchev" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg>'
        "</button>"
    )


# The brief's windows count back from its newest run, so a reader between
# fires still sees the last fire's findings under "last 24 h". Past this many
# hours without a new run the LIVE badge says how old the brief is instead
# (brief.js), so a stalled pipeline never reads as live (site review
# 2026-12-06: a reader two days on saw 45-hour-old findings under LIVE).
LIVE_STALE_HOURS = 36


def render_filter_bar(entries: list[dict[str, Any]], extra: str = "") -> str:
    """The collapsible chip filter bar (Priority, Kind, Region, Topics), then
    the page's own controls in `extra`. Chips carry data-fk / data-fv. app.js
    and brief.js match them against each finding's data-priority / data-kind
    / data-tags / data-regions. brief.js writes the count of the chosen
    window into each chip and hides the ones without a finding. On a phone
    the topics start closed."""
    kinds, tags, regions = _filter_defs(entries)
    # Every priority and every kind gets a chip, not only those of the
    # default window: the reader widens the window client-side, and a
    # routine incident or a research note had no chip to select it
    # (site review 2026-12-06). The window's own kinds lead.
    kinds = kinds + [k for k in content_model.ACTIVE_KINDS if k not in kinds]

    def grp(label: str, fk: str, items: list[str], fold: bool = False) -> str:
        if not items:
            return ""
        chips = "".join(
            f'<button class="fchip" type="button" data-fk="{_escape(fk)}" '
            f'data-fv="{_escape(str(v))}">{_escape(_facet_name(fk + "s", v))}<span class="fn" data-fn></span></button>'
            for v in items
        )
        if fold:
            return (f'<details class="fgroup ftopics" open data-fold-on-phone><summary class="fg-l">{_escape(label)} '
                    f'({len(items)})</summary><div class="fgroup">{chips}</div></details>')
        return f'<div class="fgroup"><span class="fg-l">{_escape(label)}</span>{chips}</div>'

    return (
        '<div class="filterbar inline" data-filterbar><div class="filterbar-in">'
        + grp("Priority", "priority", list(content_model.PRIORITIES))
        + grp("Kind", "kind", kinds)
        + grp("Region", "region", regions)
        + grp("Topics", "tag", sorted(tags[:FILTER_TOPICS], key=lambda t: _facet_name("tags", t).lower()), fold=True)
        # The reader's own watch list (localStorage, app.js): shown only once
        # the browser watches something, from a product, actor or CVE page.
        + '<div class="fgroup" data-watch-group hidden><span class="fg-l">Watch list</span>'
        '<button class="fchip" type="button" data-fk="watch" data-fv="watched">Watched only</button></div>'
        + '<button class="fclear" type="button" data-filter-clear hidden>Clear filters</button>'
        + (f'<div class="fview">{extra}</div>' if extra else "") + "</div></div>"
    )


def _window_label(hours: int) -> str:
    return f"{hours // 24} days" if hours % 24 == 0 and hours > 24 else f"{hours} hours"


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
    default window, grouped by priority, with the do-now tasks one click
    away. An earlier finding returns only when an update changes what to do,
    or a correction says that a task or the priority was wrong
    (`reader_view.change_of`). The smaller updates wait in a closed list.
    brief.js picks the rows of any other window from data/timeline.json, so
    client and server never render the same row twice in two ways.
    `leads_html` is the block of open leads (cve_history.render_landing)."""
    since = ref_ts - timedelta(hours=DEFAULT_WINDOW_HOURS)
    rows, quiet = feed_window(entries, since, ref_ts)
    shown = [x[0] for x in rows]
    # The chips serve every window the reader can choose.
    widest = [x[0] for x in feed_window(entries, ref_ts - timedelta(hours=max(BRIEF_WINDOW_CHOICES)), ref_ts)[0]]
    n_new = sum(1 for x in rows if x[1] == "new")

    def window_key(hours: int) -> list[str]:
        r, q = feed_window(entries, ref_ts - timedelta(hours=hours), ref_ts)
        return [x[0]["id"] + x[1] for x in r + q]
    # A window that shows the same rows as the next wider one is no choice.
    keys = {h: window_key(h) for h in BRIEF_WINDOW_CHOICES}
    windows = [h for i, h in enumerate(BRIEF_WINDOW_CHOICES) if h == DEFAULT_WINDOW_HOURS
               or h == BRIEF_WINDOW_CHOICES[-1] or keys[h] != keys[BRIEF_WINDOW_CHOICES[i + 1]]]
    options = "".join(
        f'<option value="{h}"{" selected" if h == DEFAULT_WINDOW_HOURS else ""}>{_window_label(h)}</option>'
        for h in windows
    )
    # Data island: the constants brief.js needs (CSP-safe application/json,
    # it never runs).
    config = {
        "briefbook_url": "data/timeline.json",
        "default_hours": DEFAULT_WINDOW_HOURS,
        "lens_label": _lens_label(),
        "lens_regions": list(ORG_LENS_REGIONS),
        "priority_rank": PRIORITY_RANK,
        "reference_ts": ref_ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "stale_hours": LIVE_STALE_HOURS,
    }
    data_island = (
        '<script type="application/json" id="brief-config">'
        + _escape_json_island(json.dumps(config, sort_keys=True)) + "</script>"
    )
    tasks_html, n_tasks = render_action_items(shown, prefix=prefix, in_order=True)
    view_controls = (
        '<div class="fgroup"><span class="fg-l">Order</span>'
        '<span class="viewseg" role="group" aria-label="Order" data-order-toggle>'
        '<button type="button" data-order="priority" aria-pressed="true">Priority</button>'
        '<button type="button" data-order="run" aria-pressed="false">By run</button></span></div>'
        '<div class="fgroup"><span class="fg-l">Show</span>'
        '<span class="viewseg" role="group" aria-label="List density" data-view-toggle>'
        '<button type="button" data-view="full" aria-pressed="true">Summaries</button>'
        '<button type="button" data-view="compact" aria-pressed="false">Headlines</button></span></div>'
    )
    body = f"""
<header class="lh">
  <h1 class="lh-t">{_escape(LIVE_TITLE)}</h1>
  <p class="lh-s"><b data-window-new>{n_new}</b> new, <b data-window-chg>{len(rows) - n_new}</b> changed in the last
    <select data-window-select aria-label="Reading window">{options}</select></p>
  <p class="lh-u briefstat"><span class="livedot" aria-hidden="true"><i></i></span><span class="streaming">Live</span>
    <span class="live-updated">last run {ref_ts.strftime("%Y-%m-%d %H:%M")} UTC</span></p>
</header>
<div class="tabs" data-tabs>
  <div class="tabs-l" role="tablist" aria-label="Brief">
    <button role="tab" type="button" id="tab-findings" aria-controls="brief-timeline" aria-selected="true" data-tab="findings">Findings <span data-window-total>{len(rows)}</span></button>
    <button role="tab" type="button" id="tab-tasks" aria-controls="action-items" aria-selected="false" data-tab="tasks">Tasks <span data-window-act>{n_tasks}</span></button>
  </div>
  {render_filter_toggle()}
</div>
{render_filter_bar(widest, extra=view_controls)}
{data_island}
<div id="brief-timeline" class="feed" tabindex="-1" aria-labelledby="tab-findings" data-panel="findings" data-brief-timeline>{render_feed(rows, quiet, prefix=prefix)}</div>
<button class="loadbtn" type="button" data-panel="findings" data-window-more>Show one more day</button>
<p class="loadmore end" data-panel="findings" data-window-end hidden>This is the start of the retained window. <a href="{prefix}daily/">Open the day archive</a></p>
{leads_html}
<section class="landing-actions" id="action-items" aria-labelledby="action-items-h" data-panel="tasks" data-action-items>
  <h2 class="tier-h" id="action-items-h">Tasks <span class="tier-n" data-action-count>{n_tasks}</span></h2>
  <button class="action-panel__copy" type="button" data-copy-actions hidden>Copy as checklist</button>
  {tasks_html or '<ul class="action-list" data-action-list></ul>'}
  <p class="muted" data-action-empty{" hidden" if n_tasks else ""}>No finding in this window carries a task.</p>
  <p class="muted">A tick stays in this browser. Detection work is on the <a href="{prefix}hunt/">hunt backlog</a>.</p>
</section>
<footer class="lfoot">
  <p>{f"{_escape(HERO_EYEBROW)}: " if HERO_EYEBROW else ""}<b>{_escape(HERO_TITLE)}</b> {_escape(HERO_SUBTITLE)} An earlier finding returns only when an update changes what you do. Every update is under <a href="{prefix}changes/">Changes</a>. <a href="{prefix}about/">How this works</a></p>
  <p class="lkeys">Keys: <kbd>j</kbd> and <kbd>k</kbd> move between findings, <kbd>o</kbd> opens one, <kbd>/</kbd> searches.</p>
  <details class="fold"><summary>Data and feeds</summary><p class="machine-line">
    <a class="mono" href="{prefix}data/actions.json">actions.json</a> ·
    <a class="mono" href="{prefix}data/alerts.json">alerts.json</a> ·
    <a class="mono" href="{prefix}data/changes.json">changes.json</a> ·
    <a class="mono" href="{prefix}data/hunts.json">hunts.json</a> ·
    <a class="mono" href="{prefix}data/threat-model.json">threat-model.json</a> ·
    <a class="mono" href="{prefix}data/cves.csv">cves.csv</a> ·
    <a class="mono" href="{prefix}feeds/">RSS</a> ·
    <a class="mono" href="{prefix}stix/">STIX 2.1</a> ·
    <a class="mono" href="{prefix}feeds/#misp">MISP feed</a> ·
    <a class="mono" href="{prefix}llms.txt">llms.txt</a> ·
    <a href="{prefix}feeds/#data">every address</a>
  </p></details>
</footer>
<script src="{prefix}assets/js/spa-redirect.js?v={cachebust}"></script>
"""
    n = len(rows)
    description = (
        f"{HOME_META_DESCRIPTION} Live now: {_plural(n, 'finding')} in the last {DEFAULT_WINDOW_HOURS} h."
        + (f" Top: {shown[0].get('headline') or ''}" if shown else "")
    )[:300]
    # The landing page carries the WebSite/Organization identity nodes plus
    # a CollectionPage enumerating the current window, so search engines and
    # answer engines get both the site identity and today's content in one
    # fetch of the canonical root URL.
    json_ld = _ld_home(site_url) + [
        _ld_collection(
            name=f"{SITE_NAME} · live brief",
            description=f"{_plural(n, 'finding')} in the current {DEFAULT_WINDOW_HOURS} h window.",
            canonical=canonical,
            site_url=site_url,
            items=[(site_url + entry_url_path(e), str(e.get("title") or e["id"])) for e in shown],
        )
    ]
    return base_template(
        skip=("#brief-timeline", "Skip to findings"),
        title=f"{SITE_NAME} · {TAGLINE}",
        description=description,
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        body_class="reading home-live",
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


def _datenav_html(*, prefix: str, prev_rel: str, next_rel: str, label: str) -> str:
    """‹ prev · <label> · next › date navigator (day headers).
    `prev_rel` is the OLDER page, `next_rel` the NEWER; empty → disabled."""
    left = (
        f'<a href="{prefix}{prev_rel}" aria-label="Older">‹</a>' if prev_rel
        else '<span class="navbtn disabled" aria-hidden="true">‹</span>'
    )
    right = (
        f'<a href="{prefix}{next_rel}" aria-label="Newer">›</a>' if next_rel
        else '<span class="navbtn disabled" aria-hidden="true">›</span>'
    )
    return f'<div class="datenav">{left}<span class="d">{_escape(label)}</span>{right}</div>'


def render_day_page(
    day: str,
    day_entries: list[dict[str, Any]],
    day_runs: list[dict[str, Any]],
    *,
    entries_by_id: dict[str, dict[str, Any]],
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    prev_day: str | None = None,
    next_day: str | None = None,
    updated_entries: list[dict[str, Any]] | None = None,
) -> str:
    """/daily/YYYY-MM-DD/ · one UTC day in the layout of the live brief:
    priority groups, the smaller updates and the corrections behind folds,
    the Tasks tab (`day_task_entries`: the day's entries plus those whose
    record that day changed their priority, immediate action or actions),
    then that day's run notes. `updated_entries` are the entries with a
    changelog record of that day."""
    ops = sorted(list(day_entries), key=entry_sort_key)
    n = len(ops)
    n_upd = sum(len(update_records_in(e, None, None, day=day)) for e in (updated_entries or []))
    n_runs = len(day_runs)
    try:
        dt = datetime.strptime(day, "%Y-%m-%d")
        long_date = f"{dt.strftime('%A')}, {dt.day} {dt.strftime('%B %Y')}"
        short_date = dt.strftime("%a %Y-%m-%d")
    except ValueError:
        long_date = day
        short_date = day
    datenav = _datenav_html(
        prefix=prefix,
        prev_rel=f"daily/{prev_day}/" if prev_day else "",
        next_rel=f"daily/{next_day}/" if next_day else "",
        label=short_date,
    )
    # The same rows as the live brief over this one day. The Tasks tab also
    # carries the earlier entries whose record that day raised their priority
    # or changed their tasks.
    start = datetime.fromisoformat(f"{day}T00:00:00+00:00")
    everything = list({e["id"]: e for e in ops + list(updated_entries or [])}.values())
    rows, quiet = feed_window(everything, start, start + timedelta(days=1) - timedelta(seconds=1))
    feed_html = render_feed(rows, quiet, prefix=prefix, filterable=True) if rows or quiet else ""
    # What no feed shows: corrections and improvements that moved no task.
    shown = {id(r) for e in everything for r in reader_view.feed_updates(e)}
    fixes = sorted(((e, r) for e in updated_entries or [] for r in update_records_in(e, None, None, day=day)
                    if id(r) not in shown), key=lambda x: (PRIORITY_RANK.get(_pri_of(x[0]), 2), str(x[1].get("at") or "")))
    if fixes:
        feed_html += (
            f'<details class="quiet"><summary>{_plural(len(fixes), "correction or improvement", "corrections and improvements")}</summary><ul>'
            + "".join(render_feed_row(e, "quiet", prefix=prefix, rec=r, change=reader_view.change_of(r), filterable=True)
                      for e, r in fixes) + "</ul></details>")
    feed_html = feed_html or '<p class="feed-empty">No finding was published or changed on this day.</p>'
    tasks_html, n_tasks = render_action_items(day_task_entries(ops, updated_entries, day), prefix=prefix, base_url=canonical)
    notes = _verif_block(day_runs, base_url=canonical, prefix=prefix, heading="Verification and coverage notes",
                         empty="No run record of this day holds notes.")
    in_words = f"{start.day} {start.strftime('%B')}"
    updates_words = f" and {_plural(n_upd, 'update')}" if n_upd else ""
    today = f' Today is in the <a href="{prefix or "./"}">live brief</a>.' if not next_day else ""
    body = f"""
<div class="briefhead">
  {datenav}
  <a class="allbriefs" href="{prefix}daily/">All days</a>
</div>
<h1 class="vtitle">{_escape(long_date)}</h1>
<p class="vsub">{_plural(n, "finding")}{updates_words} of {_escape(in_words)}, in their current state.{today}</p>
<div class="tabs" data-tabs>
  <div class="tabs-l" role="tablist" aria-label="Brief">
    <button role="tab" type="button" id="tab-findings" aria-controls="day-findings" aria-selected="true" data-tab="findings">Findings <span>{len(rows)}</span></button>
    <button role="tab" type="button" id="tab-tasks" aria-controls="action-items" aria-selected="false" data-tab="tasks">Tasks <span>{n_tasks}</span></button>
  </div>
  {render_filter_toggle()}
</div>
{render_filter_bar(everything)}
<div id="day-findings" class="feed" aria-labelledby="tab-findings" data-panel="findings">{feed_html}</div>
<section class="landing-actions" id="action-items" aria-labelledby="action-items-h" data-panel="tasks">
  <h2 class="tier-h" id="action-items-h">Tasks <span class="tier-n">{n_tasks}</span></h2>
  {tasks_html or '<p class="muted">No finding of this day carries a task.</p>'}
</section>
{notes}
"""
    tldr = select_tldr_entries(ops)
    description = (tldr[0].get("summary") or "").strip()[:280] if tldr else f"Daily CTI brief for {day}."
    description = description or f"Daily CTI brief for {day}."
    day_items = [(site_url + entry_url_path(e), e.get("title") or e["id"]) for e in ops]
    return base_template(
        title=f"CTI Daily Brief · {day}",
        description=description,
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        body_class="reading",
        active_nav="daily",
        seo={
            "og_type": "article",
            "breadcrumb": [
                (SITE_NAME, site_url),
                ("Daily", site_url + "daily/"),
                (day, canonical),
            ],
            "parents": False,
            "article": {"published": day, "modified": day, "section": "Daily brief"},
            "json_ld": [
                _ld_collection(
                    name=f"CTI Daily Brief · {day}",
                    description=description,
                    canonical=canonical,
                    site_url=site_url,
                    items=day_items,
                )
            ],
        },
    )


def render_days_index_page(
    days: dict[str, list[dict[str, Any]]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    updates_by_day: dict[str, list[dict[str, Any]]] | None = None,
) -> str:
    """/briefs/ · the day archive: every published day page, newest
    first, as an `.arc` list with a live text filter. A day with no new
    finding but changelog records on earlier ones says so, with the
    newest updated entry, rather than calling itself quiet."""
    rows: list[str] = []
    for day in sorted(days.keys(), reverse=True):
        entries = days[day]
        n = len(entries)
        cves = len({c for e in entries for c in entry_cve_ids(e)})
        crit = sum(1 for e in entries if e.get("priority") == "critical")
        # a day of routine findings only has no TL;DR pick, so its top
        # story falls back to the newest finding rather than a bare label
        top = select_tldr_entries(entries) or sorted(
            entries, key=lambda e: (str(e.get("discovered_at") or ""), e.get("id") or ""), reverse=True)
        heads = [_strip_md_emphasis(str(e.get("headline") or e.get("title") or "")) for e in top]
        upd_entries = (updates_by_day or {}).get(day, [])
        n_upd = sum(len(update_records_in(e, None, None, day=day)) for e in upd_entries)
        upd_heads = [_strip_md_emphasis(str(e.get("headline") or e.get("title") or ""))
                     for e in sorted(upd_entries, key=lambda e: str(e.get("updated_at") or ""), reverse=True)]
        try:
            dt_ = datetime.strptime(day, "%Y-%m-%d")
            short = dt_.strftime("%a %Y-%m-%d")
            long_ = dt_.strftime("%A %d %B %Y")
        except ValueError:
            short = long_ = day
        # The date appears once (the left column); the row leads with the
        # day's top story. Every date form the reader can see or type is in
        # the filter haystack ("sep 2026", "september", "2026-09-29").
        haystack = " ".join(
            [day, short, long_] + heads + [e.get("title") or "" for e in entries]
            + [c for e in entries for c in entry_cve_ids(e)] + upd_heads
        ).lower()
        upd_txt = f"{n_upd} update" + ("" if n_upd == 1 else "s")
        if n:
            count_txt = (f"{n} finding" + ("" if n == 1 else "s") + (f" · {crit} critical" if crit else "")
                         + (f" · {upd_txt}" if n_upd else ""))
            title_txt = _inline_text(_clip_words(heads[0], 150)) if heads else "Findings"
            more = [h for h in heads[1:3] if h]
            sub = (_inline_text(_clip_words(" · ".join(more), 170)) if more
                   else (f"{cves} CVE" + ("" if cves == 1 else "s") if cves else ""))
        elif n_upd:
            count_txt = upd_txt
            title_txt = "No new finding, " + upd_txt + " to earlier ones"
            sub = (_inline_text(_clip_words("Updated: " + " · ".join(h for h in upd_heads[:2] if h), 170))
                   if upd_heads else "")
        else:
            count_txt = ""
            title_txt = "No new finding"
            sub = "Nothing new passed the checks."
        rows.append(
            f'<a class="arc" href="{prefix}daily/{_escape(day)}/" '
            f'data-brief-kind="daily" data-brief-haystack="{_escape(haystack)}">'
            f'<span class="arc-d">{_escape(short)}</span>'
            f'<span class="arc-b"><span class="arc-t">{title_txt}</span>'
            f'<span class="arc-s">{sub}</span></span>'
            f'<span class="arc-c">{_escape(count_txt)}</span></a>'
        )

    n_days = len(days)
    listing = (
        f'<div class="arclist" data-filter-list="briefs" data-page-size="50">{"".join(rows)}</div>'
        if rows else '<div class="section-empty">No entries published yet.</div>'
    )
    body = f"""
<h1>Daily briefs</h1>
<p class="subtitle">One page per day, newest first. The last 24 hours stand on the <a href="{prefix if prefix else './'}">live brief</a>.</p>
<div class="toolbar">
  <input class="input" id="briefs-q" type="search" aria-label="Filter daily briefs" placeholder="Filter by date, headline or CVE" autocomplete="off" spellcheck="false" data-filter-input="briefs" />
</div>
<p class="list-count" data-list-count="briefs"></p>
{listing}
"""
    return base_template(
        title=f"Daily briefs · {SITE_NAME}",
        description=f"{n_days} archived daily brief day pages, newest first.",
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        body_class="reading",
        active_nav="daily",
        seo={
            "breadcrumb": [(SITE_NAME, site_url), ("Daily", canonical)],
            "json_ld": [
                _ld_collection(
                    name=f"Daily briefs · {SITE_NAME}",
                    description=f"{n_days} archived daily brief day pages, newest first.",
                    canonical=canonical,
                    site_url=site_url,
                    items=[
                        (site_url + f"daily/{d}/", f"CTI Daily Brief · {d}")
                        for d in sorted(days.keys(), reverse=True)
                    ],
                )
            ],
        },
    )


# === PER-ENTRY PERMALINK (v3) ==========================================

# The CVE rail's "Interaction" row: taxonomy `cve_vectors` in reader words.
_CVE_INTERACTION = {
    "zero-click": "none (attacker-initiated)",
    "user-interaction": "a user must act",
    "physical": "physical access",
    "local": "local access",
}


def _fact_row(label: str, value_html: str, *, title: str = "",
              value_cls: str = "") -> str:
    """One labelled row in an entry-detail fact table (`.frow`). The label
    supplies the noun, the value carries only the fact — so a column of
    rows reads as a table, not as a run-on mono line."""
    t = f' title="{_escape(_chrome_text(title))}"' if title else ""
    vc = f" {value_cls}" if value_cls else ""
    return (
        f'<div class="frow"{t}>'
        f'<span class="frow__l">{_escape(label)}</span>'
        f'<span class="frow__v{vc}">{value_html}</span></div>'
    )


def render_detail_assessment(entry: dict[str, Any]) -> str:
    """The `Assessment` fact table in the entry-detail rail — the
    one-glance answer to "how far do I trust this?": the Admiralty
    classification spelled out per axis (or the org-triage rating on
    triage-kind entries), the verification state and the analyst
    confidence. The sourcing note, when present, explains the rating."""
    rows: list[str] = []
    meta = classification_meta(entry.get("classification"))
    if meta:
        rows.append(
            '<div class="fact-code">'
            + render_classification_badge(entry.get("classification"))
            + f'<span class="fact-scheme">{_escape(CLASSIFICATION_SCHEME_NAME)}</span></div>'
        )
        rows.append(_fact_row(
            "Source reliability",
            f'<b class="mono">{_escape(meta["reliability"])}</b> '
            f'{_escape(meta["reliability_short"])}',
            title=meta["reliability_def"],
        ))
        rows.append(_fact_row(
            "Info credibility",
            f'<b class="mono">{_escape(meta["credibility"])}</b> '
            f'{_escape(meta["credibility_short"])}',
            title=meta["credibility_def"],
        ))
    ot = entry.get("org_triage")
    if isinstance(ot, dict) and ot.get("category"):
        rows.append('<div class="fact-code">' + render_org_triage_badge(ot) + "</div>")
        if ot.get("rationale"):
            rows.append(_fact_row("Rationale", _escape(str(ot["rationale"]))))
    v_class, v_label = _verif_meta(entry)
    rows.append(_fact_row("Verification", _escape(v_label), value_cls=v_class))
    conf = str(entry.get("confidence") or "").strip()
    if conf:
        rows.append(_fact_row("Confidence", _escape(conf)))
    note = str(entry.get("sourcing_note") or "").strip()
    if note:
        rows.append(f'<p class="fact-note">{_escape(note)}</p>')
    return "".join(rows)


def render_detail_record(entry: dict[str, Any], *, prefix: str,
                         run_ids: set[str] | None = None) -> str:
    """The `Record` fact table at the FOOT of the entry-detail rail — the
    bookkeeping a reader almost never needs mid-triage: publication and
    event stamps, the source count, the raw-Markdown twin, the run that
    produced the entry and (on imported entries) where it came from.
    Deliberately the last group in the rail: the run-dashboard link is
    provenance, not a reading path, and has no business under the title.
    The producing run links its own detail page (`runs/<id>/`, static, no
    script needed) when `run_ids` holds it; a run without a record is
    named, not linked."""
    rows: list[str] = []
    pub = _fmt_utc_stamp(entry.get("discovered_at"))
    if pub:
        rows.append(_fact_row(
            "Published",
            f'<time datetime="{_escape(str(entry.get("discovered_at") or ""))}">{_escape(pub)}</time>',
        ))
    upd = _fmt_utc_stamp(entry.get("updated_at")) if entry.get("updated_at") else ""
    if upd:
        rows.append(_fact_row(
            "Updated",
            f'<a href="#revision-history"><time datetime="{_escape(str(entry.get("updated_at")))}">'
            f"{_escape(upd)}</time></a>",
        ))
    ev_date = str(entry.get("event_date") or "").strip()
    if ev_date:
        rows.append(_fact_row(
            "Event date", f'<time datetime="{_escape(ev_date)}">{_escape(ev_date)}</time>',
            title="Date of the underlying event or primary publication",
        ))
    nsrc = _source_count(entry)
    if nsrc:
        rows.append(_fact_row("Sources", f'<a href="#sources">{nsrc}</a>'))
    rows.append(_fact_row(
        "Raw source",
        '<a class="mono" href="index.md" type="text/markdown">index.md</a>',
        title="This entry's exact Markdown source: frontmatter plus body",
    ))
    rows.append(_fact_row(
        "STIX 2.1",
        '<a class="mono" href="stix.json" type="application/json" download>stix.json</a>',
        title="This finding as a STIX 2.1 bundle: its report and every object "
              "the report references, for an import into a TIP",
    ))
    rid = str(entry.get("run_id") or "")
    if rid:
        has_page = (rid in run_ids) if run_ids is not None else is_safe_path_segment(rid)
        rows.append(_fact_row(
            "Produced by",
            (f'<a class="mono" href="{prefix}runs/{urllib.parse.quote(rid, safe="")}/">'
             f"{_escape(rid)}</a>") if has_page else f'<span class="mono">{_escape(rid)}</span>',
            title="The pipeline run that first published this entry",
        ))
    mig = str(entry.get("migrated_from") or "").strip()
    if mig:
        rows.append(_fact_row(
            "Imported from", f'<span class="mono">{_escape(mig)}</span>',
            title="Imported from the retired v2 brief store: metadata may be "
                  "lower-fidelity (placeholder evidence, sparse entities/techniques)",
        ))
    return "".join(rows)


_RAIL_CVE_CARDS = 2       # cards open, the rest in a fold: as cards up to _RAIL_CVE_FOLDED, else one line each
_RAIL_CVE_FOLDED = 6
_RAIL_ENTITIES = 8
_RAIL_REFERENCES = 3
_RAIL_FACT_CHARS = 110


def render_entry_rail(
    entry: dict[str, Any],
    *,
    prefix: str,
    registry: dict[str, dict[str, Any]],
    entries_by_id: dict[str, dict[str, Any]],
    prod_aliases: dict[str, str] | None = None,
    run_ids: set[str] | None = None,
    requirements: list[dict[str, Any]] | None = None,
) -> str:
    """The entry-detail rail: EVERY piece of metadata the entry carries,
    in one column, grouped and ordered by how a responder uses it —
    identifiers and exposure first (CVEs, affected products), then trust
    (assessment), then the pivots (entities, ATT&CK, related entries,
    taxonomy), then the bookkeeping (record). Nothing here scrolls on its
    own: the rail is fully expanded and the page has exactly one
    scrollbar. `prod_aliases` is the build's one product alias index
    (built here when omitted); `run_ids` the runs that have a run page."""
    groups: list[str] = []

    def group(label: str, inner: str) -> None:
        if inner:
            groups.append(
                f'<section class="erail-group"><h3 class="erail-l">{_escape(label)}</h3>'
                f"{inner}</section>"
            )

    def chips(inner: str) -> str:
        return f'<div class="echips">{inner}</div>' if inner else ""

    # --- CVEs: the hard identifiers, each with its own exposure block ----
    # A long list (a vendor's monthly patch release) keeps the rail from
    # growing to several times the article: _RAIL_CVE_CARDS cards stand open,
    # exploited / KEV CVEs first, and the others wait inside a disclosure
    # that says when one of them is exploited. Nothing scrolls on its own.
    cve_list = [cv for cv in (entry.get("cves") or []) if isinstance(cv, dict) and cv.get("id")]

    def _hot(cv: dict[str, Any]) -> bool:
        return any(str(st) in ("exploited", "cisa-kev") for st in (cv.get("status") or []))

    def _cve_card(cv: dict[str, Any]) -> str:
        cid = str(cv["id"])
        head_bits = [
            f'<a class="mono erail-cve__id" href="{prefix}entities/{_escape(cid)}/">{_escape(cid)}</a>'
        ]
        head_bits.extend(_cvss_chip(cv.get("cvss"), "erail-cve__cvss", _cvss_version(cv)))
        st_chips = "".join(
            f'<span class="b{" exp" if str(st) in ("exploited", "cisa-kev") else ""}">'
            f"{_escape(str(st))}</span>"
            for st in (cv.get("status") or [])
        )
        detail: list[str] = []
        if cv.get("epss") not in (None, ""):
            detail.append(_fact_row("EPSS", f'<span class="mono">{_escape(str(cv["epss"]))}</span>'))
        for label, key in (("Type", "type"), ("Interaction", "vector"), ("Auth", "auth")):
            if cv.get(key):
                val = str(cv[key])
                if key == "vector":
                    # the taxonomy's `vector` is the victim-interaction
                    # requirement only; "zero-click" beside "post-auth" read
                    # as a contradiction, so the page says what it means
                    val = _CVE_INTERACTION.get(val, val)
                detail.append(_fact_row(label, _inline_text(val)))
        for label, key in (("Affected", "affected"), ("Fixed", "fixed")):
            if cv.get(key):
                detail.append(_fact_row(label, _long_fact(str(cv[key]), _RAIL_FACT_CHARS)))
        return (
            '<article class="erail-cve">'
            f'<div class="erail-cve__head">{"".join(head_bits)}</div>'
            + (f'<div class="erail-cve__st">{st_chips}</div>' if st_chips else "")
            + ("".join(detail))
            + "</article>"
        )

    def _cve_line(cv: dict[str, Any]) -> str:
        cid = str(cv["id"])
        bits = [f'<a class="mono erail-cve__id" href="{prefix}entities/{_escape(cid)}/">{_escape(cid)}</a>']
        bits.extend(_cvss_chip(cv.get("cvss"), "muted", _cvss_version(cv)))
        if cv.get("type"):
            bits.append(f'<span class="muted">{_inline_text(str(cv["type"]))}</span>')
        if _hot(cv):
            bits.append('<span class="fx--bad">exploited</span>')
        return '<div class="erail-cve-row">' + "".join(bits) + "</div>"

    if len(cve_list) <= _RAIL_CVE_CARDS:
        cve_html = "".join(_cve_card(cv) for cv in cve_list)
    else:
        hot = [cv for cv in cve_list if _hot(cv)][:_RAIL_CVE_CARDS]
        hot_ids = {id(cv) for cv in hot}
        cards = hot or cve_list[:_RAIL_CVE_CARDS]
        card_ids = {id(cv) for cv in cards} | hot_ids
        rest = [cv for cv in cve_list if id(cv) not in card_ids]
        cve_html = "".join(_cve_card(cv) for cv in cards)
        if rest:
            cve_html += (
                '<details class="erail-cve-more">'
                f'<summary>{len(rest)} more CVE{"" if len(rest) == 1 else "s"}'
                + (f', {n_hot} exploited' if (n_hot := sum(map(_hot, rest))) else "") + "</summary>"
                + "".join((_cve_card if len(rest) <= _RAIL_CVE_FOLDED else _cve_line)(cv) for cv in rest)
                + "</details>"
            )
    group("CVEs", cve_html)

    # Each product string keeps the release precision the entry authored,
    # and links to the product entity that folds every release onto one
    # page (every vulnerability, incident and campaign touching it).
    # A product the Entities group lists under the same name stands there only.
    listed = {_text_key(str((registry.get(k) or {}).get("name") or "")) for k in entry.get("entities") or []}
    prod_chips: list[str] = []
    for p, pkey in entry_product_links(entry, registry, prod_aliases):
        if _text_key(str(p)) in listed:
            continue
        label = _escape(str(p))
        if pkey:
            prod_chips.append(
                f'<a class="echip" href="{prefix}entities/'
                f'{urllib.parse.quote(pkey, safe="")}/" '
                f'title="Everything covered for {_escape(str((registry.get(pkey) or {}).get("name") or pkey))}">'
                f"{label}</a>"
            )
        else:
            prod_chips.append(f'<span class="echip">{label}</span>')
    cut_at = _RAIL_ENTITIES if len(prod_chips) > _RAIL_ENTITIES + 2 else len(prod_chips)
    group("Affected products", chips("".join(prod_chips[:cut_at])) + (
        _fold(f"{len(prod_chips) - cut_at} more products", chips("".join(prod_chips[cut_at:]))) if prod_chips[cut_at:] else ""))

    # The assessment always renders (every entry has a verification state),
    # so the rail — and with it the two-column layout — is universal.
    group("Assessment", render_detail_assessment(entry))

    group("Answers", "".join(
        f'<a class="erail-ref" href="{prefix}threat-model/#{_escape(r["id"])}">'
        f'<span class="erail-ref__t">{_inline_text(str(r["title"]))}</span>'
        f'<span class="mono erail-ref__id">{_escape(r["id"])}</span></a>' if r.get("title") else
        f'<span class="erail-ref"><span class="mono erail-ref__id">{_escape(r["id"])}</span></span>'
        for r in requirements or []
    ))

    # Entity chips carry their registry type: on a rail, "ShieldBreak" and
    # "Nightmare Eclipse" are indistinguishable without it, and tool vs actor
    # is the first thing a hunter needs from the name.
    ent_chips: list[str] = []
    for key in entry.get("entities") or []:
        rec = registry.get(key) or {}
        kind = str(rec.get("type") or str(key).split(":", 1)[0] or "").strip()
        ent_chips.append(
            f'<a class="echip echip--ent" href="{prefix}entities/{urllib.parse.quote(str(key), safe="")}/">'
            + (f'<span class="echip-k">{_escape(kind)}</span>' if kind else "")
            # The name is its own element: an anonymous text node inside a
            # flex chip cannot shrink, and a long entity name then spills
            # back over the type label instead of wrapping.
            + f'<span class="echip-t">{_escape(str(rec.get("name") or key))}</span></a>'
        )
    cut_at = _RAIL_ENTITIES if len(ent_chips) > _RAIL_ENTITIES + 2 else len(ent_chips)
    group("Entities", chips("".join(ent_chips[:cut_at])) + (
        _fold(f"{len(ent_chips) - cut_at} more entities", chips("".join(ent_chips[cut_at:]))) if ent_chips[cut_at:] else ""))

    # Effective ids (frontmatter ∪ prose, revoked resolved forward) with
    # resolved names — a T-number alone is not a visible mapping. Chips jump
    # to the in-body mapping section, where the MITRE links live.
    # Every technique the entry maps (frontmatter ∪ prose, revoked ids
    # resolved forward) with its resolved name — a T-number alone is not a
    # visible mapping. Each chip pivots into the site's own ATT&CK matrix,
    # where the definition, the MITRE page and every other entry mapping
    # the technique already live.
    # One line each under its tactic, the first RAIL_TECHNIQUES open. A
    # technique of several tactics stands under the first one only.
    entry_tids = content_model.entry_technique_ids(entry, ATTACK_TECHNIQUES)
    lines: list[tuple[str, str]] = []
    seen_tids: set[str] = set()
    for tac, tids in group_techniques_by_tactic(entry_tids):
        for tid in tids:
            if tid not in seen_tids:
                seen_tids.add(tid)
                lines.append((str(tac.get("name") or "Other"),
                              f'<li><a href="{prefix}attack/#{_escape(tid)}" title="'
                              f'{_escape(_chrome_text(str((ATTACK_TECHNIQUES.get(tid) or {}).get("definition") or "")[:220]))}">'
                              f'<span class="mono">{_escape(tid)}</span> {_escape(attack_technique_label(tid))}</a></li>'))

    def by_tactic(part: list[tuple[str, str]]) -> str:
        return "".join(f'<p class="tq-t">{_escape(name)}</p><ul class="tq">{"".join(x[1] for x in grp)}</ul>'
                       for name, grp in itertools.groupby(part, key=lambda x: x[0]))
    cut_at = RAIL_TECHNIQUES if len(lines) > RAIL_TECHNIQUES + 2 else len(lines)
    tech_chips = by_tactic(lines[:cut_at]) + (
        _fold(f"{len(lines) - cut_at} more techniques", by_tactic(lines[cut_at:])) if lines[cut_at:] else "")
    # The finding's own Navigator layer sits next to the page
    # (entry_navigator_layer, written by main), so the href is relative.
    if tech_chips and ATTACK_VERSION:
        tech_chips += (
            '<a class="erail-dl" href="attack-layer.json" download>'
            "Navigator layer (JSON)</a>"
        )
    group("ATT&CK techniques", tech_chips)

    # `references[]` — the earlier entries this finding builds on, shown by
    # title rather than by raw id so the link is readable.
    ref_rows: list[str] = []
    for r in entry.get("references") or []:
        rid_ = str(r)
        other = entries_by_id.get(rid_)
        label = _short_entry_label(other) if other else rid_
        ref_rows.append(
            f'<a class="erail-ref" href="{prefix}entries/{_escape(rid_)}/">'
            f'<span class="erail-ref__t">{_escape(label)}</span>'
            f'<span class="mono erail-ref__id">{_escape(rid_)}</span></a>'
        )
    cut_at = _RAIL_REFERENCES if len(ref_rows) > _RAIL_REFERENCES + 1 else len(ref_rows)
    group("Builds on", "".join(ref_rows[:cut_at]) + (
        _fold(f"{len(ref_rows) - cut_at} more findings", "".join(ref_rows[cut_at:])) if ref_rows[cut_at:] else ""))

    # Without a CVE the strip under the title carries region, sector and date.
    in_strip = not entry_cve_ids(entry)
    if not in_strip or len(entry.get("regions") or []) > 3:
        group("Regions", chips("".join(
            f'<a class="echip" href="{prefix}regions/{_escape(str(r))}/">{_escape(_region_name(r))}</a>'
            for r in entry.get("regions") or []
        )))
    if not in_strip or len(entry.get("sectors") or []) > 3:
        group("Sectors", chips("".join(
            f'<a class="echip" href="{prefix}sectors/{_escape(str(sc))}/">{_escape(_facet_name("sectors", sc))}</a>'
            for sc in entry.get("sectors") or []
        )))
    main_groups, groups[:] = "".join(groups), []
    group("Tags", chips("".join(
        f'<a class="echip" href="{prefix}tags/{_escape(str(t))}/">{_escape(str(t))}</a>'
        for t in entry.get("tags") or []
    )))
    group("Record", render_detail_record(entry, prefix=prefix, run_ids=run_ids))

    return (
        '<aside class="erail" aria-labelledby="entry-facts-h">'
        '<details class="fold erail-fold" open data-fold-on-phone>'
        '<summary><h2 class="erail-h" id="entry-facts-h">Details</h2> '
        '<span class="erail-what">products, techniques, confidence, downloads</span></summary>'
        + main_groups + _fold("Tags, dates and downloads", "".join(groups), "erail-more") + "</details></aside>"
    )


RAIL_TECHNIQUES = 8      # technique lines of the rail before the fold


FACT_BOLD_CHARS = 60


def render_fact_strip(rows: list[tuple[str, str, str]]) -> str:
    """The `.fstrip` under a page title: `(label, value html, state)` cells
    in reading order, empty values left out. `state` is "", "bad" or "ok".
    A value past `FACT_BOLD_CHARS` reads as text, not as a bold fact."""
    return '<dl class="fstrip">' + "".join(
        f'<div class="fs{f" fs--{state}" if state else ""}'
        f'{" fs--text" if len(re.sub(r"<[^>]+>", "", value)) > FACT_BOLD_CHARS else ""}"><dt>{_escape(label)}</dt><dd>{value}</dd></div>'
        for label, value, state in rows if value) + "</dl>"


def entry_facts(entry: dict[str, Any], *, prefix: str, registry: dict[str, dict[str, Any]],
                prod_aliases: dict[str, str] | None = None) -> list[tuple[str, str, str]]:
    """The facts a responder checks first, for `render_fact_strip`. An entry
    without a CVE shows where, whom and when instead."""
    def more(n: int) -> str:
        return f' <a class="muted" href="#entry-facts-h">+{n}</a>' if n > 0 else ""

    def link(kind: str, values: list[Any]) -> str:
        return ", ".join(f'<a href="{prefix}{kind}/{_escape(str(v))}/">'
                         f'{_escape(_facet_name(kind, v))}</a>'
                         for v in values[:3]) + more(len(values) - 3)

    prods = entry_product_links(entry, registry, prod_aliases)
    rows = [("Product", ", ".join(
        f'<a href="{prefix}entities/{urllib.parse.quote(k, safe="")}/">{_escape(p)}</a>' if k else _escape(p)
        for p, k in prods[:2]) + more(len(prods) - 2), "")]
    cves = reader_view.cve_records(entry)
    exploited = _entry_exploited(entry)
    if cves:
        lead = cves[0]
        score = _cvss_score(lead.get("cvss"))
        cid = _escape(str(lead["id"]))
        rows.append(("CVE", f'<a href="{prefix}entities/{cid}/">{cid}</a>'
                     + (f' <span class="muted">{_escape(_cvss_words(score, _cvss_version(lead)))}</span>' if score else "") + more(len(cves) - 1), ""))
        # Per CVE when they differ: the flag of one flaw never stands on
        # another (review RU1 B2, RSA Authentication Manager).
        hot = [c for c in cves if reader_view.is_exploited(c) or str(c["id"]) in _KEV["listed"]]
        kev = [c for c in hot if "cisa-kev" in _cve_statuses(c) or str(c["id"]) in _KEV["listed"]]
        exploited = exploited or bool(hot)
        if hot and len(hot) < len(cves):
            named = ", ".join(f'<a href="{prefix}entities/{_escape(str(c["id"]))}/">{_escape(str(c["id"]))}</a>'
                              + (" (CISA KEV)" if c in kev else "") for c in hot[:2]) + more(len(hot) - 2)
            value = f'{named}. <span class="fs-rest">{cid if lead not in hot else "The others"}: none confirmed by its sources</span>'
        elif exploited:
            value = "Yes" + (", CISA KEV" if kev and len(kev) == len(cves) else
                             f", CISA KEV for {len(kev)} of {len(cves)}" if kev else "")
        else:
            value = "None confirmed by its sources"
        if any(c for c in kev if "cisa-kev" not in _cve_statuses(c)):
            value += f' <span class="muted">computed from the KEV catalogue, read {_escape(str(_KEV["read_at"] or "")[:10] or "on an unknown day")}</span>'
        rows.append(("Exploited", value, "bad" if exploited else ""))
        fix, state = reader_view.fix_state(entry)
        # A version stands here only when it fixes every CVE of the entry and
        # no task names one: a task may ask for a later version than `fixed`.
        versions = {str(c.get("fixed") or "").strip() for c in cves}
        fixed = versions.pop() if len(versions) == 1 else ""
        ia = entry.get("immediate_action")
        tasks = [*(entry.get("actions") or []), *(ia.values() if isinstance(ia, dict) else [])]
        value = _escape(fix[:1].upper() + fix[1:])
        if state == "ok" and len(fixed) <= 40 and re.search(r"\d", fixed) and not any(reader_view.names_version(str(t)) for t in tasks):
            value += f' <span class="muted">{_inline_text(fixed)}</span>'
        elif value:
            value = f'<a href="#entry-facts-h">{value}</a>'
        rows.append(("Fix", value, state))
        rows.append(("Attacker needs", _escape(reader_view.attacker_needs(lead)), ""))
    else:
        if entry.get("kind") == "vulnerability":
            rows.append(("CVE", '<span class="muted">No id on file</span>', ""))
        rows.append(("Exploited", "Yes" if exploited else "", "bad"))
        fix, state = reader_view.fix_state(entry)
        rows.append(("Fix", _escape(fix[:1].upper() + fix[1:]), state))
        rows.append(("Region", link("regions", list(entry.get("regions") or [])), ""))
        rows.append(("Sector", link("sectors", list(entry.get("sectors") or [])), ""))
        rows.append(("Event date", _escape(str(entry.get("event_date") or "")), ""))
    rows.append(("Confidence", f'<a href="#entry-facts-h">{_rating_words(entry)}</a>', ""))
    return rows


def _prose_html(entry: dict[str, Any], md: str, *, prefix: str, base_url: str | None) -> str:
    """Entry Markdown for the entry page and the pages that lift its lines:
    citations as small numbers, labelled lines as callouts."""
    return reader_view.cite_numbers(enhance_brief_item_html(render_markdown(
        md, base_url=base_url, heading_base=3, repo_links=_entry_repo_links(entry, prefix))), entry)


def render_do_now(entry: dict[str, Any], *, prefix: str, base_url: str | None = None) -> str:
    """The "Do now" box: the immediate action's title, every task whole, and
    why it cannot wait behind a fold. "" when the entry asks for nothing."""
    tasks = entry_tasks(entry)
    ia = entry.get("immediate_action")
    ia = ia if isinstance(ia, dict) else {}
    title, why = str(ia.get("title") or "").strip(), str(ia.get("action") or "").strip()
    if not tasks:
        return ""
    has_actions = tasks != [why]

    def inline(t: str) -> str:
        return reader_view.cite_numbers(
            render_inline(t, base_url=base_url, repo_links=_entry_repo_links(entry, prefix)), entry)
    return (
        f'<section class="edo" data-entry-id="{_escape(entry["id"])}"><h2>Do now</h2>'
        + (f'<p class="edo-t">{_inline_text(title)}</p>' if title else "")
        + '<ul class="action-list">'
        + "".join(f'<li class="action-list__item"><div class="action-list__body">{inline(t)}</div></li>' for t in tasks)
        + "</ul>" + (_fold("Why now", f"<p>{inline(why)}</p>") if why and has_actions else "") + "</section>")


# The labelled lines of an entry: reader label and the words that stay open.
_LINE_LABELS = (("exposure", "Affected", "Exposure"), ("detection", "Detect", "Detection"),
                ("triage", "Rule out", "Triage"), ("takeaway", "Decide", "Defender takeaway"))


def render_labelled_lines(entry: dict[str, Any], lines: dict[str, str], *, prefix: str,
                          base_url: str | None = None) -> str:
    """Affected, Detect, Rule out, Decide: each line up to its word budget,
    the rest of a longer one behind a fold. Detection and Exposure turn a
    semicolon list into bullets."""
    out = []
    for kind, label, name in _LINE_LABELS:
        md = lines.get(kind) or ""
        if not md:
            continue
        if kind in ("exposure", "detection"):
            md = reader_view.as_bullets(md)
        head, rest = reader_view.cut(md, reader_view.wb.LABELS[name])
        body = _prose_html(entry, head, prefix=prefix, base_url=base_url)
        if rest:
            body += _fold(f"More: {_escape(reader_view.fold_label(rest))}",
                          _prose_html(entry, rest, prefix=prefix, base_url=base_url))
        out.append(f'<div class="ln ln--{kind}"><h2>{label}</h2><div class="ln-b">{body}</div></div>')
    return f'<section class="lns" aria-label="Guidance">{"".join(out)}</section>' if out else ""


# A narrative up to this many words shows whole, in place of the summary.
NARRATIVE_OPEN_WORDS = 120


def render_what_happened(entry: dict[str, Any], parts: dict[str, Any], *, prefix: str,
                         base_url: str | None = None) -> str:
    """"What happened": a short analysis as it stands, a long one as the
    summary with the full text behind a fold. `## Depth` always folds."""
    md, depth = parts["narrative"], parts["depth"]
    n = reader_view.words(md)
    summary = str(entry.get("summary") or "").strip()

    def prose(t: str) -> str:
        return f'<div class="ebody">{_prose_html(entry, t, prefix=prefix, base_url=base_url)}</div>'
    if md and (n <= NARRATIVE_OPEN_WORDS or not summary):
        inner = prose(md)
    else:
        inner = f'<p class="esum">{_inline_text(summary)}</p>'
        if md:
            inner += _fold(f'Read the full analysis <span class="muted">{n} words</span>', prose(md))
    if depth:
        inner += _fold(f'Technical depth <span class="muted">{reader_view.words(depth)} words</span>', prose(depth))
    return f'<section class="esec esec--what"><h2 class="esec-h">What happened</h2>{inner}</section>'


HISTORY_OPEN = 4


_FIGURE_RE = re.compile(r"CVE-\d{4}-\d+|\d+(?:[.,]\d+)*")


def render_history(entry: dict[str, Any], *, prefix: str, base_url: str | None = None,
                   run_ids: set[str] | None = None) -> str:
    """The changelog as one list, newest first: date, kind, one line. Each
    record opens to its section and names the run and the fields it moved.
    A record that returned the entry to the feed stands out in words and
    weight. The anchors `#updates`, `#revision-history` and `#update-<at>`
    are linked from /changes/, the feeds and other sites."""
    recs = visible_updates(entry)
    if not recs:
        return ""
    by_at = update_sections_by_at(entry)

    def run_link(rid: str) -> str:
        if not rid:
            return ""
        known = rid in run_ids if run_ids is not None else _has_run_page(rid)
        return (f'<a class="mono" href="{prefix}runs/{_escape(rid)}/">{_escape(rid)}</a>' if known
                else f'<span class="mono">{_escape(rid)}</span>')

    rows = []
    top = reader_view.latest_change(entry)
    for r in reversed(recs):
        at, ch = str(r.get("at") or ""), reader_view.change_of(r)
        summary = str(r.get("summary") or "")
        body = (by_at.get(at) or {}).get("body") or summary
        # A number or CVE id that only the summary holds must not get lost.
        if set(_FIGURE_RE.findall(summary)) - set(_FIGURE_RE.findall(body)):
            body = f"{summary}\n\n{body}"
        fields = [str(f) for f in r.get("fields") or [] if isinstance(f, str)]
        # The line of the newest change stands under the title already.
        line = "shown above" if top and top[0] is r else ch["line"]
        rows.append(
            f'<details class="fold hist{" hist--hot" if ch["returns"] else ""}" id="update-{_escape(at)}"><summary>'
            f'<time class="mono" datetime="{_escape(at)}" title="{_escape(_fmt_long_stamp(at))}">{_escape(at[:10])}</time>'
            f'<span class="hist-k ck--{_change_class(ch)}">{_escape(ch["label"])}</span>'
            f'<span class="hist-l">{_escape(line)}</span></summary>'
            f'<div class="ebody">{_prose_html(entry, body, prefix=prefix, base_url=base_url)}'
            f'<p class="hist-r muted">{run_link(str(r.get("run_id") or ""))}'
            + (f' changed {_escape(", ".join(fields))}' if fields else "") + "</p></div></details>")
    first = str(entry.get("discovered_at") or "")
    rows.append(f'<p class="hist hist--pub"><time class="mono" datetime="{_escape(first)}" '
                f'title="{_escape(_fmt_long_stamp(first))}">{_escape(first[:10])}</time>'
                f'<span class="hist-k">Published</span><span class="hist-l hist-r">{run_link(str(entry.get("run_id") or ""))}</span></p>')
    head, rest = rows, []
    if len(rows) - HISTORY_OPEN >= 3:
        head, rest = rows[:HISTORY_OPEN], rows[HISTORY_OPEN:]
    return ('<section class="esec esec--history" id="updates">'
            f'<h2 class="esec-h" id="revision-history">History <span class="esec-n">{len(recs)}</span></h2>'
            + "".join(head) + (_fold(f"{len(rest)} earlier", "".join(rest)) if rest else "") + "</section>")


def render_source_list(entry: dict[str, Any]) -> str:
    """The numbered source list. The numbers are the ones `cite_numbers`
    puts in the text: the source's place in `sources[]`. A CVE record page
    keeps its number and is named for what it is. Closed sources follow,
    cited and never linked."""
    rows = []
    for i, s in enumerate(entry.get("sources") or []):
        if not isinstance(s, dict):
            continue
        role = (content_model.CVE_RECORD_LABEL if content_model.is_cve_record(s.get("url"))
                else str(s.get("role") or ("primary" if i == 0 else "corroborating")))
        meta = ", ".join(x for x in (role, str(s.get("date") or "").strip()) if x)
        rows.append(f'<li value="{i + 1}"><a href="{_escape(_safe_url(str(s.get("url") or "")))}" target="_blank" '
                    f'rel="noopener noreferrer">{_escape(str(s.get("publisher") or s.get("url") or "source"))}</a> '
                    f'<span class="muted">{_escape(meta)}</span></li>')
    for c in entry.get("closed_sources") or []:
        if isinstance(c, dict):
            extras = [str(b) for b in (c.get("provider"), c.get("date")) if b]
            if c.get("ref"):
                extras.append(f"ref: {c['ref']}")
            rows.append(f'<li>“{_escape(str(c.get("title") or ""))}” '
                        f'<span class="muted">{_escape(", ".join(["closed source", *extras]))}</span></li>')
    return f'<ol class="srcs">{"".join(rows)}</ol>' if rows else ""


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
    """/entries/YYYY-MM-DD/<slug>/ · decision first: title, the last change
    that matters, the facts, what to do now, what happened, the labelled
    lines, the changelog. The full analysis, quotes and sources wait behind
    folds, every other piece of metadata stands in the rail.

    Everything is decided at render time, so an entry without tasks, labelled
    lines or updates, and one written before the word budget, gets the same
    page with fewer parts. `runs_by_id` decides which run ids link a page,
    `prod_aliases` is the build's product alias index and `requirements` the
    threat model requirements the entry answers."""
    day = entry["date"]
    # An entry of the last week stands in the live brief's windows and links
    # back there, an older one to its day page. app.js points the link at the
    # page the reader came from.
    recent = day not in day_pages or (date.fromisoformat(max(day_pages)) - date.fromisoformat(day)).days < 7
    parent_url, parent_label = ((prefix or "./", "the live brief") if recent
                                else (f"{prefix}daily/{day}/", f"Daily brief {day}"))
    name, long_title = _entry_name(entry), _strip_md_emphasis(str(entry.get("title") or ""))
    pri = _pri_of(entry)
    status = [f'<span class="pri pri--{pri}">{pri.capitalize()}</span>']
    if entry.get("kind"):
        status.append(f'<span>{_escape(str(entry["kind"]).replace("-", " "))}</span>')
    if entry.get("deep_dive"):
        cat = str(entry.get("deep_dive_category") or "").strip()
        status.append(f'<span>deep dive{", " + _escape(cat) if cat else ""}</span>')
    if entry.get("watchlist_hit"):
        status.append('<span title="Included via an org-profile watchlist match">watchlist</span>')
    disc = str(entry.get("discovered_at") or "")
    status.append(f'<time datetime="{_escape(disc)}" title="{_escape(_fmt_long_stamp(disc))}">published {_escape(disc[:10])}</time>')
    upd = str(entry.get("updated_at") or "")
    if upd:
        status.append(f'<a href="#updates"><time datetime="{_escape(upd)}" title="{_escape(_fmt_long_stamp(upd))}">'
                      f'updated {_escape(upd[:10])}</time></a>')
    change_html = ""
    hit = reader_view.latest_change(entry, corrections=False)
    for rec, ch in filter(None, (hit, reader_view.later_correction(entry))):
        at = str(rec.get("at") or "")
        # A correction that moved a task or the priority counts like the change above it.
        change_html += (f'<div class="echg{" echg--corr" if ch["label"] == "Correction" else ""}">{_change_html(ch)}'
                        f'<a class="mono" href="#update-{_escape(at)}">{_escape(at[:10])}</a></div>')
    parts = reader_view.split_analysis(entry)
    kw: dict[str, Any] = {"prefix": prefix, "base_url": canonical}
    evidence = render_entry_evidence(entry)
    n_quotes = sum(1 for q in entry.get("evidence") or [] if isinstance(q, dict) and q.get("quote"))
    sources = render_source_list(entry)
    n_sources = _source_count(entry) + sum(1 for c in entry.get("closed_sources") or [] if isinstance(c, dict))
    report_link = _feedback_link(entry_feedback_url(entry), "Report a problem with this finding")
    report_link = f" {report_link}" if report_link else ""
    body = f"""
<a class="back" href="{_escape(parent_url)}" data-back-link>← Back to {_escape(parent_label)}</a>
<div class="entry-layout entry-layout--rail">
<header class="ehead"><p class="est">{"".join(status)}</p>
<h1 class="etitle">{_escape(name)}</h1>
{f'<p class="etitle-long">{_escape(long_title)}</p>' if long_title and _text_key(long_title) != _text_key(name) else ""}{change_html}{render_fact_strip(entry_facts(entry, prefix=prefix, registry=registry, prod_aliases=prod_aliases))}{cve_stream.rule_advisory_html(entry, prefix=prefix)}</header>
<div class="entry-main">
{render_legacy_callout(entry)}{render_do_now(entry, **kw)}
{render_what_happened(entry, parts, **kw)}
{render_labelled_lines(entry, parts, **kw)}
<div class="eshare"><button class="share" type="button" data-copy-link aria-label="Copy link to this finding">Copy link</button>
<button class="share" type="button" data-copy-ticket aria-label="Copy this finding as Markdown for a ticket or case">Copy for ticket</button>
<textarea hidden readonly aria-hidden="true" data-nosnippet data-ticket>{_escape(entry_ticket_md(entry, site_url))}</textarea></div>
{render_history(entry, run_ids=set(runs_by_id), **kw)}
{_fold(f'Quoted evidence <span class="muted">{n_quotes}</span>', evidence, "fold--sec") if evidence else ""}
{_fold(f'Sources <span class="muted">{n_sources}</span>', sources, "fold--sec", anchor="sources") if sources else ""}
<p class="eprov muted">AI-generated, no human review. Check operationally critical claims against the linked primary source.{report_link}</p>
</div>
{render_entry_rail(entry, prefix=prefix, registry=registry, entries_by_id=entries_by_id,
                   prod_aliases=prod_aliases, run_ids=set(runs_by_id), requirements=requirements)}
</div>
"""
    description = (entry.get("summary") or "").strip()[:280] or (entry.get("headline") or "")[:280]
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
        title=name,
        description=description,
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        body_class="reading entry-detail",
        # No view is marked here: app.js marks the one the reader came from,
        # by the same rule as the back link.
        active_nav="",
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
    The records that returned a finding to the live brief stand open, the
    added detail, corrections and improvements of each day behind one fold.
    Every row opens its record on the finding's page."""
    recs = change_records(entries)
    total, n_entries = len(recs), len({x["entry"]["id"] for x in recs})
    recs = recs[:max_records]
    by_day: dict[str, list[dict[str, Any]]] = {}
    for x in recs:
        by_day.setdefault(x["at"][:10], []).append(x)

    blocks: list[str] = []
    for i, (day, xs) in enumerate(by_day.items()):
        def row(x: dict[str, Any]) -> str:
            return render_feed_row(x["entry"], "changed" if x["change"]["returns"] else "quiet", prefix=prefix,
                                   rec=x["record"], change=x["change"], to_update=True, filterable=True, show_priority=True)
        # The minute inside a run means nothing: priority orders the day.
        xs = sorted(xs, key=lambda x: PRIORITY_RANK.get(_pri_of(x["entry"]), 2))
        hot = [row(x) for x in xs if x["change"]["returns"]]
        rest = [row(x) for x in xs if not x["change"]["returns"]]
        inner = "".join(hot) + (
            f'<details class="quiet"><summary>{_plural(len(rest), "smaller change")}</summary>'
            f'<ul>{"".join(rest)}</ul></details>' if rest else "")
        if i < CHANGES_OPEN_DAYS:
            blocks.append(f'<section class="chg-day" id="d-{_escape(day)}"><h2 class="tier-h">{_escape(day)} '
                          f'<span class="tier-n">{_plural(len(xs), "change")}</span></h2>{inner}</section>')
        else:
            blocks.append(f'<details class="fold chg-day" id="d-{_escape(day)}"><summary>{_escape(day)} '
                          f'<span class="muted">{_plural(len(xs), "change")}, {len(hot)} back in the brief</span></summary>{inner}</details>')
    if len(by_day) > CHANGES_OPEN_DAYS:
        blocks.insert(CHANGES_OPEN_DAYS, '<h2 class="esec-h">Earlier days</h2>')
    listing = "".join(blocks) or '<p class="feed-empty">No finding has changed yet.</p>'
    chips = "".join(f'<button class="fchip" type="button" data-fk="priority" data-fv="{p}">{p.capitalize()}</button>'
                    for p in content_model.PRIORITIES)
    capped = (f" This page shows the latest {len(recs)}, older ones stay in the history of each finding."
              if total > len(recs) else "")
    body = f"""
<h1 class="vtitle">Recent changes</h1>
<p class="vsub">What changed in published findings, newest day first, by priority. An open row brought its finding back to the <a href="{prefix or "./"}">live brief</a>, because it changes what you do.</p>
<div class="toolbar" data-filterbar role="group" aria-label="Priority">{chips}<button class="fclear" type="button" data-filter-clear hidden>Clear filters</button></div>
<div class="feed">{listing}</div>
<p class="muted">{_plural(total, "change")} to {_plural(n_entries, "finding")}.{capped} Also as <a class="mono" href="{prefix}data/changes.json">changes.json</a> and in the <a href="{prefix}feeds/">RSS feed</a>.</p>
"""
    description = (
        f"Store-wide changelog: {total} dated developments, corrections and "
        f"improvements across {n_entries} published findings, newest first."
    )
    items = list({x["entry"]["id"]: (site_url + entry_url_path(x["entry"]),
                                     str(x["entry"].get("title") or x["entry"]["id"])) for x in recs}.values())
    return base_template(
        title=f"Recent changes · {SITE_NAME}",
        description=description,
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        body_class="reading",
        active_nav="changes",
        seo={
            "breadcrumb": [(SITE_NAME, site_url), ("Changes", canonical)],
            "json_ld": [
                _ld_collection(
                    name=f"Recent changes · {SITE_NAME}",
                    description=description,
                    canonical=canonical,
                    site_url=site_url,
                    items=items,
                )
            ],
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
            "watchlist_hit": bool(e.get("watchlist_hit")),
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
    "null when it maps no technique. Page: hunt/. See docs/pipeline.md."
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
    SIEM lookup table (a Splunk lookup, an Elastic enrich index loaded by
    file upload). Lists are joined with "|", booleans are true or false,
    free text loses its line breaks, and latest_entry_url is the permalink
    of the newest citing entry."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(CVES_CSV_COLUMNS)

    def _flat(v: Any) -> str:
        return " ".join(str(v).split()) if v not in (None, "") else ""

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


# === CVE LIST (filtered view of /entities/) ===========================
# CVE detail lives in `render_entity_page` (one renderer for every entity
# type). This section only owns the type-filtered listing page at
# /cves/. The legacy /cves/<id>/ URLs are HTML meta-refresh stubs to
# /entities/CVE-<id>/, emitted by `render_redirect_page`.

def _kb_stats_fold(chart_html: str) -> str:
    """A list page's statistics, closed under the list."""
    if not chart_html.strip():
        return ""
    return (
        '<details class="kb-stats">'
        '<summary class="kb-stats__s">Overview</summary>'
        f"{chart_html}</details>"
    )


def _list_toolbar(scope: str, label: str, chips: str = "") -> str:
    """Search box, chips and the count line of a list page. app.js filters
    the rows of `data-filter-table` / `data-filter-list` = `scope`, shows
    them in portions (`data-page-size`) and writes "N of M" into the count."""
    return (
        f'<div class="toolbar"><input class="input" id="{scope}-q" type="search" aria-label="{_escape(label)}" '
        f'placeholder="{_escape(label)}" autocomplete="off" spellcheck="false" data-filter-input="{scope}" /></div>'
        + chips
        + f'<p class="muted list-count" role="status" data-list-count="{scope}"></p>'
    )


# The KEV listings of the CVEs on file (cve_history.kev_block), filled by main().
_KEV: dict[str, Any] = {"read_at": None, "listed": {}}


def render_cve_list_page(
    cves: list[dict[str, Any]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    history: dict[str, dict[str, Any]] | None = None,
    left_out: int = 0,
) -> str:
    """/cves/ · one row per CVE on file, the last change first. The cells
    carry `data-l`, the label the stacked row of a narrow screen shows. A
    new column is one more `<th scope="col">` and `<td data-l>`, a new filter row one
    more `<div class="toolbar">` in `chips` (app.js reads `data-cve-*`).
    `history` gives each CVE's triage state (cve_history.build). `cves` holds
    the CVEs of the entries and rows of `cve_history.index_row`, `left_out`
    counts the drops that are too old for the table."""
    def _cve_year(cid: str) -> str:
        m = re.match(r"^CVE-(\d{4})-", cid or "")
        return m.group(1) if m else ""

    none = lambda words: f'<span class="muted">{words}</span>'  # noqa: E731
    year_counts: dict[str, int] = {}
    n_exploited = 0
    states: Counter[str] = Counter()
    rows = []
    for c in cves:
        facts = c.get("cve_facts") or {}
        day = str(c.get("last_covered") or "")[:10] or str(c.get("latest_entry_id") or "").split("/", 1)[0]
        rec = (history or {}).get(str(c["id"])) or {"state": "entry" if c.get("entry_count") else "named"}
        words, bad = cve_history.exploited(str(c["id"]), rec, kev=_KEV, stated=facts if rec["state"] == "entry" else None, short=True)
        exploited = bool(bad)
        n_exploited += exploited
        exp_html = f'<span class="fx--bad">{words}</span>' if exploited else none(words)
        state = [rec["state"]] + (["back"] if rec.get("came_back") else [])
        states.update(state)
        # A cvss field can carry a whole scoring note ("9.8 (CNA) / 7.0
        # (NVD re-score)"): the column shows the leading score, the tooltip
        # the full text.
        cvss_raw = str(facts.get("cvss") or "").strip()
        cvss_score = _cvss_score(cvss_raw)
        cvss_title = str(facts.get("cvss_note") or "") or cvss_raw
        cvss_html = (f'<span class="mono" title="{_escape(cvss_title)}">{_escape(cvss_score)}</span>'
                     + (f' <span class="muted">v{_escape(facts["cvss_version"])}</span>' if facts.get("cvss_version") else "") if cvss_score
                     else f'<span class="muted" title="{_escape(cvss_title or "No score on file")}">No score</span>')
        fixed = str(facts.get("fixed") or "").strip()
        fixes = {r["fixed"] for r in facts.get("by_entry") or [] if r["fixed"]}
        fixed_html = (none(f'Differs, {len(facts["by_entry"])} findings') if len(fixes) > 1 else f'<span title="{_escape(fixed)}">{_inline_text(_clip_words(fixed, 60))}</span>'
                      if fixed else none("No fix on file"))
        year = _cve_year(c["id"])
        if year:
            year_counts[year] = year_counts.get(year, 0) + 1
        # a state title can run to several hundred characters (a run once
        # wrote a whole finding into it): the row shows a clipped title, the
        # tooltip and the filter keep the whole of it
        full_title = " ".join(str(c.get("title", "") or "").split())
        short_title = _clip_words(full_title, CVE_INDEX_TITLE_CHARS)
        clipped = short_title != full_title
        title_html = _escape(short_title) or none("Product not on file")
        rows.append(
            f'<tr data-cve-year="{_escape(year)}" data-cve-state="{",".join(state)}"'
            + (' data-cve-exploited="1"' if exploited else "")
            + (f' data-cve-haystack="{_escape(full_title)}"' if clipped else "")
            + ">"
            f'<td class="cve-id"><a href="{prefix}entities/{_escape(c["id"])}/">{_escape(c["id"])}</a></td>'
            f'<td class="cve-t"' + (f' title="{_escape(full_title)}"' if clipped else "") + f'>{title_html}</td>'
            f'<td class="cve-st" data-l="State">{cve_history.state_cell(rec)}</td>'
            f'<td class="cve-cvss num nowrap" data-l="CVSS">{cvss_html}</td>'
            f'<td class="cve-exp" data-l="Exploited">{exp_html}</td>'
            f'<td class="cve-fixed" data-l="Fix">{fixed_html}</td>'
            f'<td class="cve-last mono muted nowrap" data-l="Changed">{_escape(day) or NO_VALUE}</td>'
            f'</tr>'
        )
    table = (
        '<div class="data-wrap"><table class="data stack" data-filter-table="cves" data-page-size="50">'
        '<caption class="visually-hidden">CVEs on file, the last change first</caption>'
        '<thead><tr><th scope="col">CVE</th><th scope="col">Title</th><th scope="col">State</th><th scope="col">CVSS</th><th scope="col">Exploited</th>'
        '<th scope="col">Fix</th><th scope="col">Changed</th></tr></thead>'
        '<tbody>' + "".join(rows) + '</tbody>'
        '</table></div>'
    ) if rows else '<div class="empty">No CVEs match.</div>'

    # The newest years stand alone, the long tail of old ones is one chip.
    years = sorted(year_counts, reverse=True)
    alone, old = (years[:5], years[5:]) if len(years) > 6 else (years, [])

    def chip(facet: str, value: str, label: str, n: int, on: str = "") -> str:
        return (f'<button type="button" class="chip{on}" data-filter-chip="{facet}" data-value="{_escape(value)}">'
                f'{_escape(label)} <span class="chip-n">{n}</span></button>')
    chips = (
        '<div class="toolbar">'
        + chip("cve-year", "all", "All", len(cves), " active")
        + "".join(chip("cve-year", y, y, year_counts[y]) for y in alone)
        + (chip("cve-year", " ".join(old), f"{old[0]} and older", sum(year_counts[y] for y in old)) if old else "")
        + chip("cve-exploited", "1", "Exploited", n_exploited) + "</div>"
        + '<div class="toolbar">' + chip("cve-state", "all", "All states", len(cves), " active")
        + "".join(chip("cve-state", s, w, states[s]) for s, w in cve_history.STATE_WORDS.items() if states[s])
        + (chip("cve-state", "back", "Came back", states["back"]) if states["back"] else "") + "</div>")
    covered = [c for c in cves if not c.get("history_only")]
    kev_note = (f' Days of a KEV listing are computed from <a href="{cve_history.KEV_URL}" target="_blank" rel="noopener noreferrer">CISA\'s catalogue</a>, '
                f'read {_escape(str(_KEV["read_at"])[:10])}.' if _KEV["read_at"] else "")
    older = (f'<p class="muted">{_plural(left_out, "older drop")} of more than a year ago '
             f'{"stands" if left_out == 1 else "stand"} in <a class="mono" href="{prefix}data/cve-history.json">cve-history.json</a> only.</p>'
             if left_out else "")
    body = f"""
<h1>CVEs</h1>
<p class="subtitle">Every CVE a finding names, and every one that was raised as a lead or dropped, the last change first. A CVE's page says why. New leads stand in the <a href="{prefix}stream/">CVE stream</a>.{kev_note}</p>
{_list_toolbar("cves", "Filter by CVE, product or title", chips)}
{table}
{older}
{_kb_stats_fold(render_overview_charts(covered, prefix=prefix, label="CVEs"))}
"""
    return base_template(
        title=f"CVEs · {SITE_NAME}",
        active_page="cves",
        description=f"{len(covered)} CVEs named in findings, with score, exploitation, fix and triage state.",
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "breadcrumb": [(SITE_NAME, site_url), ("CVEs", canonical)],
            "json_ld": [
                _ld_collection(
                    name=f"CVEs · {SITE_NAME}",
                    description=f"{len(covered)} CVEs named in findings.",
                    canonical=canonical,
                    site_url=site_url,
                )
            ],
        },
    )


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
                        cachebust: str, prefix: str, canonical: str) -> str:
    """The page of a CVE that was a lead or a drop and that no entry holds
    (cve_history.render_page_body). There are thousands, so it stays small and
    out of the search engines, the sitemap and the entity records."""
    return base_template(
        title=f"{cid} · {SITE_NAME}",
        active_page="cves",
        description=f"{cid}: {cve_history.STATE_WORDS[rec['state']].lower()}, no published finding.",
        # Masked once more, like the stream page.
        body=mask_secrets(cve_history.render_page_body(cid, rec, prefix=prefix, site_url=site_url, run_url=_run_path, lead=lead, kev=_KEV)),
        canonical=canonical, site_url=site_url, cachebust=cachebust, home_relative_prefix=prefix,
        seo={"robots": "noindex, follow",
             "breadcrumb": [(SITE_NAME, site_url), ("CVEs", site_url + "cves/"), (cid, canonical)]},
    )


# === CVE STREAM (/stream/ + data/cve-stream.json) ======================

def render_stream_page(payload: dict[str, Any], *, site_url: str, cachebust: str,
                       prefix: str, canonical: str) -> str:
    """/stream/ · the leads of the CVE stream and, in an instance, its
    computed advisories (cve_stream.build)."""
    return base_template(
        title=f"CVE stream · {SITE_NAME}",
        active_page="stream",
        description="Leads that rules raised from public CVE records, and which of them became a reviewed finding. "
                    "Computed, not reviewed.",
        # Masked once more: the page joins and rewrites the values the payload masked one by one.
        body=mask_secrets(cve_stream.render_body(payload, prefix=prefix, site_url=site_url)),
        canonical=canonical, site_url=site_url, cachebust=cachebust,
        home_relative_prefix=prefix,
        body_class="reading",
        seo={"breadcrumb": [(SITE_NAME, site_url), ("CVEs", site_url + "cves/"), ("CVE stream", canonical)]},
    )


# === TOPIC LIST (filtered view of /entities/) =========================
# Topic detail lives in `render_entity_page` (one renderer for every
# entity type). This section only owns the type-filtered listing page
# at /topics/. The legacy /topics/<key>/ URLs are HTML meta-refresh
# stubs to /entities/<key>/, emitted by `render_redirect_page`.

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


def render_reliability_legend(reliability_codes: dict[str, Any] | None,
                              counts: dict[str, int]) -> str:
    """A key for the NATO Admiralty source-reliability letters, driven by
    sources.json `reliability_codes` (falls back to the standard doctrine).
    ALL six letters are always shown — the scale is doctrine and reads
    incomplete otherwise — with the current source count per letter;
    letters with no sources render muted."""
    codes = reliability_codes if isinstance(reliability_codes, dict) and reliability_codes else {}
    order = list("ABCDEF") + [c for c in codes if c not in set("ABCDEF")]
    items = []
    for c in order:
        definition = _chrome_text(str(codes.get(c) or f"{ADMIRALTY_RELIABILITY_MEANING.get(c, c)}."))
        tier = reliability_tier_class(c).replace("badge--", "")  # high | med | low
        n = counts.get(c, 0)
        zero_cls = " rel-key__item--zero" if not n else ""
        count_html = (
            f'<span class="rel-key__count mono">{n} source{"" if n == 1 else "s"}</span>'
            if n else '<span class="rel-key__count rel-key__count--zero mono">none tracked</span>'
        )
        items.append(
            f'<li class="rel-key__item rel-key__item--{tier}{zero_cls}">'
            f'<span class="rel-key__code">{_escape(c)}</span>'
            f'<span class="rel-key__def">{_escape(definition)} {count_html}</span></li>'
        )
    if not items:
        return ""
    example_badge = render_classification_badge({"reliability": "B", "credibility": 2})
    return (
        '<details class="rel-key"><summary>Source reliability · '
        'NATO Admiralty scale (A–F)</summary>'
        '<p class="rel-key__intro muted">Each source is rated for reliability on the NATO '
        'Admiralty scale, weighting original / primary authorities over aggregators. Every '
        'intelligence entry additionally carries a two-part Admiralty classification '
        f'(reliability letter + credibility number, e.g. {example_badge}): the same badge '
        'is shown on every finding in the live and daily views.</p>'
        f'<ul class="rel-key__list">{"".join(items)}</ul></details>'
    )


def render_source_list_page(
    sources: list[dict[str, Any]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    reliability_codes: dict[str, Any] | None = None,
) -> str:
    cats = sorted({c for s in sources for c in (s.get("category") or [])})
    stats = sorted({s.get("status") or "" for s in sources if s.get("status")})
    rel_counts: dict[str, int] = {}
    for s in sources:
        r = (s.get("reliability") or "").strip().upper()
        if r:
            rel_counts[r] = rel_counts.get(r, 0) + 1
    rel_order = [c for c in ("A", "B", "C", "D", "E", "F") if c in rel_counts]
    rel_order += sorted(set(rel_counts) - set(rel_order))
    today = datetime.now(timezone.utc).date()

    cat_chips = "".join(
        f'<button type="button" class="chip" data-filter-chip="source-cat" data-value="{_escape(c)}">{_escape(_words(c))}</button>'
        for c in cats
    )
    status_chips = "".join(
        f'<button type="button" class="chip" data-filter-chip="source-status" data-value="{_escape(s)}">{_escape(_words(s))}</button>'
        for s in stats
    )
    rel_chips = "".join(
        f'<button type="button" class="chip" data-filter-chip="source-rel" data-value="{_escape(c)}" '
        f'title="{_escape(_chrome_text(ADMIRALTY_RELIABILITY_MEANING.get(c, "")))}">{_escape(c)}</button>'
        for c in rel_order
    )

    rows = []
    # Alphabetical by the name the reader sees, not by the internal id.
    for s in sorted(sources, key=lambda x: str(x.get("publisher") or x.get("id") or "").casefold()):
        n_cites = len(s.get("entry_refs") or [])
        last_cited = (s.get("appearances") or [""])[0]
        rel = (s.get("reliability") or "").strip().upper()
        # The "Not read lately" chip keeps the active sources no fetch reached for a week.
        days = _stale_days_for_source(s, today)
        stale = "yes" if s.get("status") == "active" and (days == -1 or days > 7) else "no"
        rows.append(
            f'<tr data-source-cats="{_escape(",".join(s.get("category") or []))}" '
            f'data-source-status="{_escape(s.get("status") or "")}" '
            f'data-source-rel="{_escape(rel)}" data-source-stale="{stale}" data-source-id="{_escape(s["id"])}">'
            f'<td class="st-main"><a href="{prefix}sources/{urllib.parse.quote(s["id"], safe="")}/">{_escape(s.get("publisher") or s["id"])}</a></td>'
            f'<td data-l="Reliability">{reliability_badge(s.get("reliability") or "")}</td>'
            f'<td data-l="Status">{_escape(_words(s.get("status") or "")) or NO_VALUE}</td>'
            f'<td data-l="Covers">{_escape(", ".join(_words(c) for c in s.get("category") or [])) or NO_VALUE}</td>'
            f'<td class="num" data-l="Cited">{n_cites}</td>'
            f'<td class="mono nowrap muted" data-l="Last cited">{_escape(last_cited) or "never"}</td>'
            '</tr>'
        )

    table = (
        '<div class="data-wrap"><table class="data stack stack--phone" data-filter-table="sources" data-page-size="50">'
        '<caption class="visually-hidden">Sources by name</caption>'
        '<thead><tr><th scope="col">Publisher</th><th scope="col">Reliability</th><th scope="col">Status</th>'
        '<th scope="col">Covers</th><th scope="col">Cited</th><th scope="col">Last cited</th></tr></thead>'
        '<tbody>' + "".join(rows) + '</tbody>'
        '</table></div>'
    ) if rows else '<div class="empty">No sources match.</div>'

    chart_block = render_sources_overview_charts(sources, prefix=prefix)
    legend_block = render_reliability_legend(reliability_codes, rel_counts)
    chips = f"""<details class="fold list-filters"><summary>More filters</summary>
<div class="toolbar"><button type="button" class="chip active" data-filter-chip="source-rel" data-value="all">Any reliability</button>{rel_chips}</div>
<div class="toolbar"><button type="button" class="chip active" data-filter-chip="source-status" data-value="all">Any status</button>{status_chips}
<button type="button" class="chip" data-filter-chip="source-stale" data-value="yes" title="Active sources that no fetch reached in the last 7 days">Not read lately</button></div>
<div class="toolbar"><button type="button" class="chip active" data-filter-chip="source-cat" data-value="all">Any topic</button>{cat_chips}</div>
</details>"""
    body = f"""
<h1>Sources</h1>
<p class="subtitle">The {len(sources)} publications the pipeline reads. The letter rates how reliable each one is, A best.</p>
{_list_toolbar("sources", "Filter by name", chips)}
{table}
{_kb_stats_fold(chart_block + legend_block)}
"""
    return base_template(
        title=f"Sources · {SITE_NAME}",
        active_page="sources",
        description=f"{len(sources)} curated CTI sources.",
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "breadcrumb": [(SITE_NAME, site_url), ("Sources", canonical)],
            "json_ld": [
                _ld_collection(
                    name=f"Sources · {SITE_NAME}",
                    description=f"{len(sources)} curated CTI sources.",
                    canonical=canonical,
                    site_url=site_url,
                )
            ],
        },
    )


def render_source_page(
    source: dict[str, Any],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
) -> str:
    cats = source.get("category", []) or []
    langs = source.get("language", []) or []
    fetch_failures = source.get("consecutive_fetch_failures")
    quiet_periods = source.get("consecutive_quiet_periods")

    rel = (source.get("reliability") or "").strip().upper()
    failures = fetch_failures if isinstance(fetch_failures, int) else source.get("consecutive_failures")
    facts = [
        ("Reliability", _escape(f"{rel}, {_chrome_text(_meaning_short(ADMIRALTY_RELIABILITY_MEANING.get(rel, '')))}".strip(", ")), ""),
        ("Status", _escape(_words(source.get("status") or "")), ""),
        ("Cited in", _plural(len(source.get("entry_refs") or []), "finding"), ""),
        ("Last read", _escape(source.get("last_successful_fetch") or "never"), ""),
        ("Covers", _escape(", ".join(_words(c) for c in cats)), ""),
        ("Failed reads in a row", str(failures) if failures else "", "bad"),
    ]
    # The notes are the agents' log: one line, then dated remarks. The reader
    # gets its first sentence, the log stays behind a fold.
    log = [n.strip() for n in str(source.get("notes") or "").split(" | ") if n.strip()]
    lead = reader_view.first_sentence(log[0], 40) if log and not re.match(r"(Added )?\d{4}-\d\d-\d\d", log[0]) else ""
    fetch_log = ([f"Language: {', '.join(langs)}."] if langs else []) + (
        [f"Quiet runs in a row: {quiet_periods}."] if isinstance(quiet_periods, int) else []) + log
    log_html = _fold(f'Fetch notes for the agents <span class="muted">{len(fetch_log)}</span>',
                     "<ul class=\"st-holes\">" + "".join(f"<li>{_escape(n)}</li>" for n in fetch_log) + "</ul>",
                     "fold--sec") if fetch_log else ""

    appearances = source.get("appearances", []) or []
    # Per-source citation timeline — same ISO-week bucketing the entity
    # pages use, zero-filled across the source's coverage span. Quick
    # at-a-glance read of "is this source still active in our coverage
    # cadence or is it slipping out of rotation?".
    spark_block = ""
    if appearances:
        wk_counts: dict[str, int] = {}
        for n in appearances:
            wk = _iso_week_of(n)
            if wk:
                wk_counts[wk] = wk_counts.get(wk, 0) + 1
        timeline = _fill_weekly_timeline(sorted(wk_counts.items()))
        spark_values = [float(c) for _, c in timeline]
        if spark_values:
            spark_svg = _ops_svg_sparkline(
                spark_values, width=300, height=48,
                label=f"Citations per ISO week for {source.get('publisher') or source['id']}",
            )
            spark_block = (
                '<div class="ops-chart-card">'
                '<p class="muted" style="font-size:var(--fs-12);margin:0 0 0.3rem">'
                f'Days with a citation in each of the last {len(timeline)} weeks.'
                '</p>'
                f'{spark_svg}'
                '</div>'
            )

    entry_refs = source.get("entry_refs", []) or []
    if entry_refs:
        app_lis = []
        for ref in entry_refs:
            app_lis.append(
                f'<li><a class="e-title" href="{prefix}entries/{_escape(ref["id"])}/">{_escape(ref["title"])}</a>'
                f'<span class="e-meta">{_escape(ref["date"])}</span></li>'
            )
        appearances_block = f'<ul class="entity-list entity-list--flat" data-paged="25">{"".join(app_lis)}</ul>'
    else:
        appearances_block = '<p class="muted">No finding cites it yet.</p>'

    url = _safe_url(source.get("url", "") or "")
    body = f"""
<h1>{_escape(source.get('publisher') or source['id'])}</h1>
{f'<p class="subtitle">{_escape(lead)}</p>' if lead else ""}
<p class="subtitle"><a href="{_escape(url)}" target="_blank" rel="noopener noreferrer">{_escape(source.get('url', '') or '')}</a></p>
{render_fact_strip(facts)}
<section class="esec"><h2 class="esec-h">Cited in <span class="esec-n">{len(entry_refs)}</span></h2>
{appearances_block}</section>
{_fold("Citations per week", spark_block, "fold--sec") if spark_block else ""}
{log_html}
"""
    return base_template(
        title=f"{source.get('publisher') or source['id']} · Sources · {SITE_NAME}",
        active_page="sources",
        description=f"{source.get('publisher') or source['id']} · {', '.join(cats) or 'curated CTI source'}",
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "breadcrumb": [
                (SITE_NAME, site_url),
                ("Sources", site_url + "sources/"),
                (source.get("publisher") or source["id"], canonical),
            ],
        },
    )


# === GENERIC INDEX (used for tag and region indexes) ==================

_FACET_NOUN = {"tags": "topics", "regions": "regions", "sectors": "sectors"}


def render_index_page(
    *,
    title: str,
    intro: str,
    items: list[tuple[str, str, str]],  # (label, href, hint)
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
    description: str,
    parent: tuple[str, str] | None = None,
) -> str:
    """A plain list page. `parent` is (name, site path) of the index above it."""
    rows = "".join(
        f'<li><a class="e-title" href="{_escape(href)}">{_escape(label)}</a>'
        + (f'<span class="e-meta">{_escape(hint)}</span>' if hint else '')
        + '</li>'
        for label, href, hint in items
    )
    body = f"""
<h1>{_escape(title)}</h1>
{('<p class="subtitle">' + _escape(intro) + '</p>') if intro else ''}
{('<ul class="entity-list entity-list--flat" data-paged="50">' + rows + '</ul>') if rows else '<div class="empty">No items.</div>'}
"""
    return base_template(
        title=f"{title} · {SITE_NAME}",
        description=description,
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "breadcrumb": [(SITE_NAME, site_url), *([(parent[0], site_url + parent[1])] if parent else []), (title, canonical)],
            "json_ld": [
                _ld_collection(
                    name=title,
                    description=description,
                    canonical=canonical,
                    site_url=site_url,
                )
            ],
        },
    )


# === TRENDS DASHBOARD ====================================

# Trend "cohorts" — each tile on /trends/ aggregates by week the count of
# items whose footer carries any of the listed taxonomy values. The cohort
# set lives ONLY in config/branding.yaml `trends.cohorts` (no in-code
# default, no fallback); never silently rename a cohort key (entity URLs
# don't move, but the trend chart's labels do).
TREND_COHORTS: list[dict[str, Any]] = branding_config.trend_cohorts(BRANDING)

TRENDS_PAGE_DESCRIPTION = (
    "Weekly trend dashboard across all CTI briefs · "
    + ", ".join(c["title"] for c in TREND_COHORTS) + "."
)


def _trend_title(cohort: dict[str, Any]) -> str:
    """A cohort's name without its unit: the branding file writes
    "Ransomware items / week", the page says once that it counts findings."""
    return re.sub(r"\s*(?:items\s*)?/\s*week$", "", str(cohort["title"]))


def _trends_cohort_note(prefix: str) -> str:
    """The last paragraph of the page help."""
    return (
        f'The themes are broad on purpose. <a href="{prefix}tags/">Topics</a> cut finer.'
    )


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
    so the topbar can render a live star count. Returns `{url, stars,
    full_name}` on success; empty dict on any failure (network down, rate
    limited, parse error, blocked address). The build never fails on this —
    the topbar gracefully degrades to icon-only when stars are absent."""
    if not repo or "/" not in repo:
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


_NUM_WORDS = ("no", "one", "two", "three", "four", "five", "six", "seven",
              "eight", "nine", "ten")


def _count_words(n: int, noun: str, *, bare: bool = False) -> str:
    """`3, "feed"` -> "Three feeds" (sentence-initial) or, with `bare`,
    "three feeds". Numbers past ten stay digits."""
    word = _NUM_WORDS[n] if 0 <= n < len(_NUM_WORDS) else str(n)
    out = f"{word} {noun}{'' if n == 1 else 's'}"
    return out if bare else out[:1].upper() + out[1:]


HUNT_LINE_WORDS = 45     # of a line shown before its fold


def render_hunt_page(hunts: dict[str, Any], entries_by_id: dict[str, dict[str, Any]], *,
                     site_url: str, cachebust: str, prefix: str, canonical: str) -> str:
    """/hunt/ · the hunt and detection backlog (build_hunts): per priority,
    each entry's Detection line and, where it has one, its Triage line, with
    the techniques it maps and its Navigator layer."""
    items = hunts.get("items") or []
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for it in items:
        groups[str(it.get("priority") or "routine")].append(it)
    sections: list[str] = []
    for pri in sorted(groups, key=lambda p: PRIORITY_RANK.get(p, 9)):
        cards: list[str] = []
        for it in groups[pri]:
            e = entries_by_id.get(it["id"]) or {"id": it["id"], "priority": pri}
            url = prefix + entry_url_path(e) if e.get("date") else it["permalink"]
            rl = _entry_repo_links(e, prefix) if e.get("path") else ("", "")
            # The date is the entry's last change of any type (a correction
            # too), which can be later than the "updated" date its page shows.
            meta = [f'<span>{_escape(_words(it.get("kind") or ""))}</span>']
            if it.get("exploited"):
                meta.append('<span class="fx--bad">exploited</span>')
            meta.append(f'<span>changed <time datetime="{_escape(it["last_changed_at"])}">'
                        f'{_escape(it["last_changed_at"][:10])}</time></span>')

            def line(label: str, md: str, bullets: bool) -> str:
                head, rest = reader_view.cut(reader_view.as_bullets(md) if bullets else md, HUNT_LINE_WORDS)
                return (f'<div class="ln"><h4>{label}</h4><div class="ln-b">{render_markdown(head, repo_links=rl)}'
                        + (_fold(f"More: {_escape(reader_view.fold_label(rest))}", render_markdown(rest, repo_links=rl))
                           if rest else "") + "</div></div>")
            chips = "".join(
                f'<a class="echip echip--tech" href="{prefix}attack/#{_escape(t)}">'
                f'<span class="mono">{_escape(t)}</span> {_escape(attack_technique_label(t))}</a>'
                for t in it.get("techniques") or []
            )
            if it.get("layer_url"):
                chips += (f'<a class="echip" href="{url}attack-layer.json" download '
                          'title="The techniques as an ATT&amp;CK Navigator layer">Navigator layer</a>')
            n_tech = len(it.get("techniques") or [])
            cards.append(
                f'<article class="hunt-item" data-entry-id="{_escape(it["id"])}" '
                f'data-entities="{_escape(" ".join(entry_watch_keys(e)))}">'
                f'<h3 class="row-t"><a href="{_escape(url)}">{_escape(it["headline"])}</a></h3>'
                f'<p class="fx-line">{"".join(meta)}</p>'
                + line("Detect", it["detection"], True)
                + (line("Rule out", it["triage"], False) if it.get("triage") else "")
                + (_fold(_plural(n_tech, "ATT&amp;CK technique"), f'<div class="echips">{chips}</div>') if chips else "")
                + "</article>"
            )
        # What a hunter takes first stands open, the rest waits in its fold. On a phone only the critical ones are open.
        sections.append(
            f'<details class="hunt-group" id="{_escape(pri)}"{" open" if pri in ("critical", "high") else ""}{" data-fold-on-phone" if pri == "high" else ""}>'
            f'<summary><h2 class="tier-h">{_escape(pri.capitalize())} '
            f'<span class="tier-n">{len(groups[pri])}</span></h2></summary>'
            + "".join(cards) + "</details>"
        )
    jumps = "".join(f'<a class="chip" href="#{_escape(p)}">{_escape(p.capitalize())} <span class="chip-n">{len(groups[p])}</span></a>'
                    for p in sorted(groups, key=lambda p: PRIORITY_RANK.get(p, 9)))
    empty = ('<p class="muted">No finding with a Detection line changed in the last '
             f'{HUNT_WINDOW_DAYS} days.</p>') if not items else ""
    body = f"""
  <h1>Hunt backlog</h1>
  <p class="subtitle">What to look for: the detection advice of every finding that changed in the last {HUNT_WINDOW_DAYS} days.</p>
{_page_help("Each line names the kind of log first and no product, so it fits any stack. "
            "Rule out says how to tell the attack from normal activity, where a source gives an honest way to.",
            f'The same list as data: <a class="mono" href="{prefix}data/hunts.json">hunts.json</a>. As ATT&amp;CK layers: '
            f'<a href="{prefix}attack/layer-7d.json" download>7 days</a>, <a href="{prefix}attack/layer-30d.json" download>30 days</a>.')}
<div class="toolbar">{jumps}</div>
<div class="toolbar hunt-filter" data-hunt-filter hidden>
  <input class="input" id="hunt-q" type="search" aria-label="Filter the hunt backlog" placeholder="Filter by product, technique, CVE or word" autocomplete="off" spellcheck="false" data-hunt-q />
  <button class="fchip" type="button" data-hunt-watched hidden>Watched only</button>
  <span class="muted" data-hunt-count aria-live="polite"></span>
</div>
{empty}<p class="filter-empty" data-hunt-empty role="status" hidden>No detection advice here matches. No match is not an all-clear.</p>
{"".join(sections)}
"""
    return base_template(
        title=f"Hunt backlog · {SITE_NAME}",
        active_page="hunt",
        description=(f"Detection and triage lines of every {SITE_NAME} entry changed in the last "
                     f"{HUNT_WINDOW_DAYS} days, by priority."),
        body=body,
        canonical=canonical, site_url=site_url, cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Hunt backlog", canonical)]},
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
    return good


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
    """The profile's words about the organization: name, description, standing
    interests and the active scope exclusions with their reasons."""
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
        "interests": [str(i) for i in (profile.get("watchlist") or {}).get("interests") or []],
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
    ("exposure", "Exposures", "A way in at a kind of technology. These rows say where to look, whoever comes."),
    ("sector_technique", "Techniques in our sector",
     "ATT&amp;CK techniques from findings that touch the organization's sector. The exploit of a public-facing "
     "application is left out, because nearly every finding has it."),
    ("incident", "Incidents here", "What public incidents in the home region had in common, by theme."),
    ("vector", "Access vectors", "How attackers got in, as the findings' sources state it."),
    ("product_class", "Product classes", "The kind of technology the affected products belong to."),
    ("technique", "Techniques", "Every mapped ATT&amp;CK technique, the access vectors included."),
    ("actor", "Actors and tools",
     "Actors, campaigns, malware and tools. A name needs two findings to be ranked. Names are weak evidence: most "
     "that appear next were not on the list."),
]
_LANDSCAPE_GLANCE = ("exposure", "sector_technique", "incident", "actor")


def _plural(n: int, one: str, many: str = "") -> str:
    return f"{n:,} {one if n == 1 else many or one + 's'}"


def _pct(n: int, total: int) -> str:
    return f"{n} of {total}" + (f" ({100 * n / total:.0f} %)" if total else "")


def render_threat_model_page(payload: dict[str, Any], entries_by_id: dict[str, dict[str, Any]], *,
                             site_url: str, cachebust: str, prefix: str, canonical: str,
                             registry: dict[str, Any] | None = None) -> str:
    """/threat-model/ · the organization, what it asks, what is coming up, how
    it expects to be attacked, and the landscape (build_threat_model). A part
    without a record says what it is for and how one gets there."""
    registry = registry or {}
    org, land = payload["organization"], payload["landscape"]
    rows_by_kind = land["rows"]
    home = str(org.get("home_region") or "the home region").replace("-", " ").title()
    sector = " and ".join(str(s).replace("-", " ") for s in org.get("sectors") or []) or "sector"
    snap = land.get("snapshot")
    surface = org["surface"]
    classes = threat_landscape.load_classes()
    readme = _remap_repo_link("threat-model/README.md", prefix)
    contract = ('<code>threat-model/README.md</code>' if not github_repo()
                else f'<a class="mono" href="{_escape(readme)}" target="_blank" rel="noopener noreferrer">threat-model/README.md</a>')

    # --- links ------------------------------------------------------------
    def entry_link(eid: str, text: str = "", title: str = "") -> str:
        e = entries_by_id.get(eid)
        if not e:
            return _escape(text or eid)
        label = title or _short_entry_label(e)
        attrs = f' title="{_escape(label)}" aria-label="{_escape(eid[:10] + ", " + label)}"' if text else ""
        return f'<a href="{prefix}{_escape(entry_url_path(e))}"{attrs}>{_escape(text or label)}</a>'

    def entry_list(ids: list[str]) -> str:
        """Entries by headline, newest first, the sixth on folded."""
        lis = [f'<li><span class="mono muted">{_escape(i[:10])}</span> <a href="{prefix}{_escape(entry_url_path(e))}">'
               f'{_inline_text(str(e.get("headline") or e.get("title") or i))}</a></li>'
               for i, e in ((i, entries_by_id.get(i)) for i in ids) if e]
        first, rest = (lis[:5], lis[5:]) if len(lis) > 7 else (lis, [])
        return (f'<ul class="tm-list">{"".join(first)}</ul>'
                + (_fold(f"{len(rest)} more", f'<ul class="tm-list">{"".join(rest)}</ul>') if rest else ""))

    def name_link(kind: str, r: dict[str, Any]) -> str:
        name = _escape(r["name"])
        if kind == "actor":
            return f'<a href="{_entity_url({"key": r["key"]}, prefix=prefix)}">{name}</a>'
        if kind == "incident":
            return f'<a href="{prefix}tags/{_escape(r["key"])}/">{name}</a>'
        if kind == "product_class":
            return name
        return f'<a href="{prefix}attack/#{_escape(r["key"].split("@")[0])}">{name}</a>'

    def technique_chips(ids: list[str]) -> str:
        return "".join(f'<a class="echip echip--tech" href="{prefix}attack/#{_escape(t)}"><span class="mono">{_escape(t)}'
                       f'</span> {_escape(attack_technique_label(t))}</a>' for t in ids)

    def chips(values: list[str]) -> str:
        return "".join(f'<span class="echip">{_escape(str(v))}</span>' for v in values)

    # --- records ----------------------------------------------------------
    def part(anchor: str, label: str, purpose: str, how: str, noun: str, n: int, inner: str) -> str:
        head = (f'<section class="tm-part" id="{anchor}"><h2 class="section-head">{label}'
                + (f' <span class="verif-count">({n})</span>' if n else "") + f"</h2><p class=\"muted tm-note\">{purpose}</p>")
        if n:
            return head + inner + "</section>"
        # An empty part is one line in the fold at the end.
        empties.append(f'<li id="{anchor}"><b>No {noun} yet.</b> {how}</li>')
        return ""

    def fact(label: str, html: str) -> str:
        return f'<div class="tm-fact"><dt>{label}</dt><dd>{html}</dd></div>' if html else ""

    def prose(text: Any) -> str:
        return _inline_text(" ".join(str(text or "").split()))

    def bullets(values: list[Any], tag: str = "ul") -> str:
        return f'<{tag} class="tm-list">' + "".join(f"<li>{prose(v)}</li>" for v in values) + f"</{tag}>" if values else ""

    def day(value: Any) -> str:
        return f'<time class="nowrap" datetime="{_escape(str(value))}">{_escape(str(value)[:10])}</time>'

    def body_text(r: dict[str, Any]) -> str:
        folder = threat_records.FOLDERS[r["type"]]
        return (f'<div class="brief-prose tm-text">'
                f'{render_markdown(r["text"], heading_base=4, repo_links=(f"threat-model/{folder}", prefix))}</div>'
                if r.get("text") else "")

    def provenance(r: dict[str, Any]) -> str:
        by = str(r.get("created_by") or "")
        if r["origin"] != "agent":
            who = "Set by the organization"
        elif _has_run_page(by):
            who = f'Added by an agent in <a class="mono" href="{prefix}runs/{_escape(by)}/">{_escape(by)}</a>'
        else:
            who = f"Added by an agent in {_escape(by)}"
        pages = ", ".join(
            f'<a href="{_escape(_safe_url(str(s["url"])))}" target="_blank" rel="noopener noreferrer">'
            f'{_escape(str(s.get("publisher") or s["url"]))}</a>'
            for s in r.get("sources") or [] if isinstance(s, dict) and s.get("url"))
        review = f' · to be checked by {day(r["review_by"])}' if r.get("review_by") and r["live"] else ""
        terms = r.get("search_terms") or r.get("watch_terms") or []
        # The line of the replaced answer gives the reason, so the change need not repeat it.
        log = [(str(c["at"]), c["by"], prose(re.sub(r", replaces the one of .*", ".", str(c["summary"]), flags=re.S))) for c in r.get("changes") or []]
        log += [(str(a["at"]), a["by"],
                 f'<b>{"Withdrawn" if a["withdrawn"] else "Replaced"} on {day(a["replaced_at"])}</b>'
                 + (f', because: {prose(a["reason"]).rstrip(".")}.' if a["reason"] else ".")
                 + f' <span class="muted">The answer then was: <s>{prose(a["summary"])}</s></span>')
                for a in r.get("replaced_answers") or []]
        history = "".join(f'<li>{day(at)} <span class="mono">{_escape(str(who_))}</span>: {text}</li>'
                          for at, who_, text in sorted(log, key=lambda x: x[0]))
        return ((f'<p class="muted tm-prov">Searched for: {_escape(", ".join(map(str, terms)))}</p>' if terms else "")
                + f'<p class="muted tm-prov">{who} on {day(r["created_at"])}{review}'
                + (f" · Source: {pages}" if pages else "") + "</p>"
                + (_fold(f"History ({len(log)})", f'<ul class="tm-list">{history}</ul>') if history else ""))

    def card(r: dict[str, Any], inner: str, when: str = "") -> str:
        live = " badge--accent" if r["live"] else ""
        label = {"pir": "standing", "active": "active"}.get(r["type"] if r["type"] == "pir" and r["live"] else r["state"],
                                                            r["state"])
        return (f'<article class="tm-rec{"" if r["live"] else " tm-rec--off"}" id="{_escape(r["id"])}">'
                f'<p class="tm-rec__meta"><span class="mono">{_escape(r["id"])}</span> '
                f'<span class="badge{live}">{_escape(label)}</span> '
                f'<span class="badge">{_escape(r["priority"])} priority</span>{when}</p>'
                f'<h3 class="tm-rec__t">{prose(r["title"])}</h3>{inner}{provenance(r)}</article>')

    def answers(r: dict[str, Any]) -> str:
        """What holds today: the standing answer, and the newest search that
        found nothing when it is newer. The rest is history."""
        words = {"answered": "Answered", "partial": "Partly answered", "nothing-found": "Nothing found"}
        stands, last = r.get("answer"), (r.get("searches") or [None])[-1]
        if last and stands and str(last["at"]) < str(stands["at"]):
            last = None
        out = []
        for a in filter(None, (stands, last)):
            leads = "".join(
                f'<li><a href="{_escape(_safe_url(str(x["url"])))}" target="_blank" rel="noopener noreferrer">'
                f'{_escape(str(x["title"]))}</a></li>' for x in a.get("leads") or [])
            out.append(
                f'<div class="tm-answer"><p><b>{words[a["outcome"]]}</b> on {day(a["at"])}'
                + (f': {prose(a["summary"])}' if a.get("summary") else "")
                + (f'. Searched: {prose(a["searched"])}' if a.get("searched") else "") + "</p>"
                + (f'<p class="muted">Leads, not verified here:</p><ul class="tm-list">{leads}</ul>' if leads else "")
                + "</div>")
        return "".join(out)

    def requirement(r: dict[str, Any]) -> str:
        questions = [e["question"] for e in r.get("elements") or [] if isinstance(e, dict)]
        found = entry_list(r["entries"])
        inner = (f'<p class="tm-q">{prose(r["question"])}</p>{bullets(questions)}{body_text(r)}{answers(r)}'
                 + (f'<p class="tm-sub">Findings that answer it</p>{found}' if r["entries"] else
                    ("" if r.get("answer") or r.get("searches") or not r["live"] else '<p class="muted">No finding answers it yet.</p>')))
        when = ""
        if r["type"] == "rfi":
            when = (f' <span class="tm-when">needed by {day(r["ltiov"])}</span>'
                    + (f' <span class="tm-when">asked by {_escape(str(r["requester"]))}</span>' if r.get("requester") else ""))
        return card(r, inner, when)

    def event(r: dict[str, Any]) -> str:
        span = day(r["starts"]) + (f' to {day(r["ends"])}' if str(r["ends"])[:10] != str(r["starts"])[:10] else "")
        inner = (f'<p>{prose(r["why"])}</p>{body_text(r)}<dl class="tm-facts">'
                 + fact("Expected", bullets(r.get("hypotheses") or []))
                 + fact({"upcoming": "Before it starts", "running": "Now"}.get(r["state"], "Was to do"),
                        ("" if r["live"] or r["state"] != "upcoming" or not r["actions"] else
                         f'<p class="muted">From {day(r["lead_start"])}, when its lead window opens:</p>')
                        + bullets(r["actions"]))
                 + fact("Regions", chips(r.get("regions") or []))
                 + fact("Findings about it", entry_list(r["evidence"]) if r["evidence"] else "") + "</dl>")
        lead = f' <span class="tm-when">collected against from {day(r["lead_start"])}</span>' if r["state"] == "upcoming" else ""
        return f'<li class="tm-event"><div class="tm-event__d mono">{span}</div>{card(r, inner, lead)}</li>'

    def scenario(r: dict[str, Any]) -> str:
        who = [prose(r["actor_class"])] if r.get("actor_class") else []
        who += [f'<a href="{_entity_url({"key": k}, prefix=prefix)}">{_escape(str((registry.get(k) or {}).get("name") or k))}</a>'
                for k in r.get("actors") or []]
        what = ([str((classes.get(c) or {}).get("name") or c) for c in r.get("product_classes") or []]
                + list(r.get("services") or []) + list(r.get("suppliers") or []))
        themes = "".join(f'<a class="echip" href="{prefix}tags/{_escape(t)}/">{_escape(t)}</a>'
                         if any(t in (e.get("tags") or []) for e in entries_by_id.values())
                         else f'<span class="echip">{_escape(t)}</span>' for t in r.get("tags") or [])
        inner = (body_text(r) + '<dl class="tm-facts">'
                 + fact("Who", ", ".join(who)) + fact("Why", prose(r.get("motive")))
                 + fact("How", technique_chips([*(r.get("vectors") or []), *(r.get("techniques") or [])]))
                 + fact("Against", chips(what)) + fact("Theme", themes) + fact("Impact", prose(r["impact"]))
                 + fact("Do now" if r["live"] else "Was to do", bullets(r["actions"]))
                 + fact("Cases", entry_list(sorted(r["evidence"], reverse=True)) if r["evidence"]
                        else ('<span class="muted">No published finding shows it yet.</span>' if r["live"] else ""))
                 + "</dl>")
        return card(r, inner)

    def split(rows: list[dict[str, Any]], render: Any, label: str, wrap: str = "{}") -> str:
        """The records that count today, the ended ones folded."""
        ended = ("past", "cancelled", "retired", "closed", "expired", "answered")
        now, old = [r for r in rows if r["state"] not in ended], [r for r in rows if r["state"] in ended]
        return ((wrap.format("".join(map(render, now))) if now else f'<p class="muted">{label}: none open today.</p>')
                + (_fold(f"{len(old)} ended", wrap.format("".join(map(render, reversed(old))))) if old else ""))

    reqs, events, scenarios = payload["requirements"], payload["events"], payload["scenarios"]
    empties: list[str] = []
    reqs_html = (
        part("requirements", "Intelligence requirements",
             "What the organization wants to know. A standing requirement (PIR) is asked again and again. A request "
             "(RFI) needs an answer by a date. Every run hands the questions that are due to its research agents "
             "first. An answer says only what the findings it names say.",
             "Only the organization sets requirements, never an agent. An operator adds a file under "
             "<code>threat-model/requirements/</code>, and the next run picks it up.",
             "requirement", len(reqs), split(reqs, requirement, "Requirements")))
    events_html = (
        part("events", "Events",
               "What stands on the calendar and changes the threat: a vote, a summit, a migration, a legal deadline. "
               "Every run collects against an event from the start of its lead window to its end, and tests what "
               "is expected of it.",
               "An operator adds a file under <code>threat-model/events/</code>. A research agent adds an event when a "
               "page it cites gives the date, and the weekly audit checks that.",
               "event", len(events), split(events, event, "Events", '<ol class="tm-events">{}</ol>')))
    scenarios_html = (
        part("scenarios", "Scenarios",
               "The ways the organization expects to be attacked: who, how, and against what. A published finding that "
               "shows one is listed as its case.",
               "An operator adds a file under <code>threat-model/scenarios/</code>. An agent adds a scenario when a "
               "published finding shows a way of attack the model lacks, and the weekly audit checks that.",
               "scenario", len(scenarios), split(scenarios, scenario, "Scenarios")))

    # --- the organization --------------------------------------------------
    def class_name(cid: Any) -> str:
        return str((classes.get(cid) or {}).get("name") or cid or "")

    def level(row: dict[str, Any]) -> str:
        """The badges of one component, supplier or service."""
        crit, expo = row.get("criticality"), row.get("exposure")
        return " ".join(
            f'<span class="badge{" badge--accent" if strong else ""}">{_escape(str(text))}</span>'
            for text, strong in ((expo, expo == "internet-facing"), (f"{crit} criticality", crit == "high"))
            if text and text != "None criticality")

    def item(name: str, row: dict[str, Any], detail: str = "") -> str:
        more = " · ".join(x for x in (detail, prose(row.get("notes"))) if x)
        return f'<li><b>{name}</b><p class="tm-box__lv">{level(row)}</p>' + (f'<p class="muted">{more}</p>' if more else "") + "</li>"

    def box(title: str, items: list[str]) -> str:
        return (f'<section class="tm-box"><h4 class="tm-box__t">{_escape(title)} <span class="muted">{len(items)}</span></h4>'
                f'<ul class="tm-items">{"".join(items)}</ul></section>') if items else ""

    def urgency(row: dict[str, Any]) -> tuple[bool, int, str]:
        levels = ("high", "medium", "low")
        return (row.get("exposure") != "internet-facing",
                levels.index(row["criticality"]) if row.get("criticality") in levels else 3, str(row.get("name") or ""))

    if surface["configured"]:
        groups: dict[str, list[dict[str, Any]]] = {}
        for c in sorted(surface["components"], key=urgency):
            groups.setdefault(str(c.get("class") or ""), []).append(c)
        facing = sum(c.get("exposure") == "internet-facing" for c in surface["components"])
        reviewed = f' Last reviewed {day(surface["reviewed"])}.' if surface["reviewed"] else " No review date is set."
        n_comp, n_sup, n_serv = (len(surface[k]) for k in ("components", "suppliers", "services"))
        component_boxes = "".join(
            box(class_name(cid) or "Other products",
                [item(prose(c["name"]) if c.get("name") else "Product not named", c, prose(c.get("vendor"))) for c in rows])
            for cid, rows in groups.items())
        other_boxes = (
            box("Services", [item(prose(s.get("name")), s, "Depends on " + _escape(", ".join(map(class_name, s["depends_on"])))
                                  if s.get("depends_on") else "") for s in sorted(surface["services"], key=urgency)])
            + box("Suppliers", [item(prose(s.get("name")), s, prose(s.get("relationship")))
                                for s in sorted(surface["suppliers"], key=urgency)]))
        own = (f'<p class="muted tm-note">What the organization says it runs: {_plural(n_comp, "component")}'
               + (f" ({facing} internet-facing)" if facing else "")
               + f', {_plural(n_serv, "service")}, {_plural(n_sup, "supplier")}.{reviewed} A technology that is missing here '
               "is unknown, not excluded.</p>"
               + (f'<div class="tm-grid">{component_boxes}</div>' if component_boxes else "")
               + (f'<div class="tm-grid">{other_boxes}</div>' if other_boxes else ""))
        rank = (f'The ranks are raised by the organization\'s own attack surface ({_plural(surface["items"], "item")}'
                + (f', reviewed {_escape(surface["reviewed"])}' if surface["reviewed"] else "") + ").")
    else:
        own = ""
        empties.append('<li id="attack-surface"><b>No attack surface is configured.</b> It names the components, services and '
                       "suppliers the organization runs. Every run then watches for exactly those, and the rows that touch them "
                       "rise. An operator fills <code>attack_surface</code> in <code>config/org-profile.yaml</code>.</li>")
        rank = "No attack surface is configured, so the landscape rests on the home region and the sector."
    effects = {"drop": "no entry", "brief": "a short entry"}
    excluded = org.get("exclusions") or []
    not_used = (
        '<p class="muted tm-note">A finding that affects only these gets no entry or a short one. A critical one, or a high '
        'one under exploitation, is always reported.</p><ul class="tm-list">'
        + "".join(f'<li><b>{prose(x["name"])}</b>: {effects.get(x["effect"], _escape(x["effect"]))}'
                  + (f', until {day(x["review_by"])}' if x.get("review_by") else "") + "."
                  + (f' {prose(x["reason"]).rstrip(".")}.' if x.get("reason") else "")
                  + (f' <span class="muted">Covers {_escape(", ".join(map(str, x["match"])))}.</span>' if x.get("match") else "")
                  + "</li>" for x in excluded) + "</ul>"
    ) if excluded else ""
    if not excluded:
        empties.append(
            '<li id="not-in-use"><b>No technology is excluded.</b> An exclusion says what the organization does not run, so '
            "that a finding about it alone takes no reading time. An operator adds one under <code>scope_exclusions</code> in "
            "<code>config/org-profile.yaml</code>, with a reason and a review date.</li>")
    description = str(org.get("description") or "").rstrip()
    organization = (
        '<section class="tm-part" id="organization"><h2 class="section-head">Organization</h2>'
        '<p class="muted tm-note">Who this model is for, in the words of its own configuration. Nothing is scanned.</p>'
        '<dl class="tm-facts tm-facts--org">'
        + fact("Name", _escape(str(org.get("name") or "")))
        + fact("Constituency", _escape(description + ("" if not description or description.endswith(".") else ".")))
        + fact("Home region", _escape(home) if org.get("home_region") else "")
        + fact("Sector", _escape(sector) if org.get("sectors") else "")
        + fact("Interests", bullets(org.get("interests") or []))
        + "</dl>" + (f'<h3 class="tm-h" id="attack-surface">Attack surface</h3>{own}' if own else "")
        + (f'<h3 class="tm-h" id="not-in-use">Not in use</h3>{not_used}' if not_used else "") + "</section>")
    not_set = (f'<section class="tm-part" id="not-set"><h2 class="section-head">Not filled in yet</h2>'
               f'<ul class="tm-list">{"".join(empties)}</ul><p class="muted">The format, with examples to copy: {contract}</p></section>'
               if empties else "")

    # --- landscape: at a glance ---------------------------------------------
    def trend(r: dict[str, Any]) -> str:
        t = r["trend"]
        move = f', rank {r["rank_before"]} to {r["rank"]}' if t in ("rising", "falling") else ""
        return f'<span class="tm-trend tm-trend--{_escape(t)}">{_escape(t)}{move}</span>'

    def since_audit(r: dict[str, Any]) -> str:
        was = r.get("rank_snapshot")
        if was is None:
            return "not listed then"
        d = was - r["rank"]
        return "same" if not d else f'{"up" if d > 0 else "down"} {abs(d)}'

    labels = {kind: label for kind, label, _ in _LANDSCAPE_TABLES}
    cards = "".join(
        f'<section class="pivot tm-glance" aria-label="{labels[kind]}"><h3 class="pivot-h">'
        f'<a href="#{kind.replace("_", "-")}">{labels[kind]}</a></h3><ol>'
        + "".join(
            f'<li>{name_link(kind, r)} <span class="muted">{r["here"]} here'
            + (f', {_escape(r["trend"])}' if r["trend"] != "steady" else "") + "</span></li>"
            for r in rows_by_kind[kind][:5])
        + "</ol></section>"
        for kind in _LANDSCAPE_GLANCE if rows_by_kind[kind]
    )

    def movers(direction: str) -> str:
        bits = [f'{name_link(kind, r)} (rank {r["rank_before"]} to {r["rank"]})'
                for kind in _LANDSCAPE_GLANCE
                for r in [x for x in rows_by_kind[kind] if x["trend"] == direction][:3]]
        return ", ".join(bits) or "nothing"

    fresh = ", ".join(
        f'{name_link("actor", n)} ({entry_link(n["evidence"][0], n["first_seen"][:10])})'
        for n in land.get("new_names") or []) or "none"
    moving = (
        '<h3 class="tm-h" id="moving">What is moving</h3>'
        f'<ul class="tm-list"><li><b>Rising</b> against {THREAT_MODEL_DAYS} days ago: {movers("rising")}.</li>'
        f'<li><b>Falling</b>: {movers("falling")}.</li>'
        f"<li><b>New names</b> with one finding so far, not ranked yet: {fresh}.</li></ul>"
    )

    # --- pins -------------------------------------------------------------
    def reason_html(pin: dict[str, Any]) -> str:
        out: list[str] = []
        for bit in re.split(r"(https?://[^\s,)]+|\b\d{4}-\d{2}-\d{2}/[a-z0-9][a-z0-9-]+)", str(pin.get("reason") or "")):
            if bit.startswith("http") and _safe_url(bit):
                out.append(f'<a href="{_escape(_safe_url(bit))}" rel="noopener noreferrer">{_escape(bit)}</a>')
            elif bit in entries_by_id:
                out.append(f'<a href="{prefix}{_escape(entry_url_path(entries_by_id[bit]))}">{_escape(bit)}</a>')
            else:
                out.append(_escape(bit))
        return "".join(out)

    pins = land.get("pins") or []
    pins_html = (
        '<h3 class="tm-h" id="pins">Expected by the weekly audit</h3>'
        '<p class="muted">A judgment with a cited reason and an end date. It moves no rank.</p><ul class="tm-list">'
        + "".join(f'<li><b>{name_link(p["kind"], p)}</b>, until {_escape(p["until"])}: {reason_html(p)}</li>'
                  for p in pins) + "</ul>"
    ) if pins else ""

    # --- how well it does, and what it does not know ------------------------
    pat, off, hits = land["patterns"], land["off_map"], land["hit_rate"]
    actor_off = off["actor"]
    by = ", ".join(f'{(labels.get(k) or k + "s").lower()} {n}'
                   for k, n in sorted(hits["by"].items(), key=lambda kv: (-kv[1], kv[0])))
    checked = (
        f'<li>Since {_escape(str(hits["since"]))} the model carried {_pct(hits["carried"], hits["targets"])} of the findings '
        f'that are critical, high or an incident in {_escape(home)}, counted on the day their week began. Of all other '
        f'findings it carried {_pct(hits["others_carried"], hits["others"])}. A list that only grows longer raises both.'
        + (f" Carried by: {_escape(by)} (one finding can count several times). The incident rows match most home incidents "
           "by construction." if by else "") + "</li>"
    ) if hits["targets"] else ""
    flags = (("supplier", "through a supplier"), ("extortion", "extortion"), ("no_vector", "no access vector stated"))
    incidents = "".join(
        f"<li>{entry_link(eid)}"
        + "".join(f' <span class="badge">{label}</span>' for key, label in flags if eid in pat["evidence"][key])
        + "</li>" for eid in sorted(pat["evidence"]["incidents"], reverse=True))
    missed = "".join(f"<li>{entry_link(i)}</li>" for i in hits["missed"])
    unknown = (
        '<h3 class="tm-h" id="unknown">How well it does, and what it does not know</h3><ul class="tm-list">'
        + checked
        + (f'<li>{_pct(actor_off["off"], actor_off["entries"])} new findings of the last {off["days"]} days that name an '
           f"actor or tool name none of the top {threat_landscape.TOP['actor']} as they stood before.</li>"
           if actor_off["entries"] else "")
        + f'<li>{pat["no_vector"]} of {_plural(pat["incidents"], "public incident")} in {_escape(home)} '
        f'({_escape(sector)}, last {pat["window_days"]} days) state{"s" if pat["incidents"] == 1 else ""} no access '
        f'vector. At least {pat["supplier"]} came through a supplier and {pat["extortion"]} involved extortion. '
        "The access rows show only what sources state.</li>"
        "<li>The landscape describes what this brief covered and what victims publish, not the world. A missing "
        "name or a low rank means nothing.</li></ul>"
        + (_fold(f'The {_plural(pat["incidents"], "incident")} in our sector', f'<ul class="tm-list">{incidents}</ul>')
           if incidents else "")
        + (_fold(f'The {_plural(len(hits["missed"]), "finding")} the model missed', f'<ul class="tm-list">{missed}</ul>')
           if missed else "")
    )

    # --- the tables ---------------------------------------------------------
    def table(kind: str, rows: list[dict[str, Any]]) -> str:
        ours = any(r["surface"] for r in rows_by_kind[kind])
        access = kind in ("actor", "product_class")
        head = ["#", "Name", "Confidence", "Weight", "Findings", "Here", f"Trend, {THREAT_MODEL_DAYS} days"]
        if snap:
            head.append(f'Since audit {snap["as_of"][:10]}')
        if access:
            head.append("Access vectors")
        if ours:
            head.append("Our surface")
        head += ["Last fact", "Evidence, heaviest first"]
        trs: list[str] = []
        for r in rows:
            weight = f'{r["weight"]:.2f}' if r["weight"] >= 0.005 else "&lt;0.01"
            here = str(r["here"]) + (f' ({r["here_sector"]} in sector)' if r["here_sector"] else "")
            tds = [f'<td class="num">{r["rank"]}</td>', f'<td class="tm-name">{name_link(kind, r)}</td>',
                   f'<td>{_escape(r["confidence"])}</td>',
                   f'<td class="num">{weight}</td>', f'<td class="num">{r["entries"]}</td>',
                   f'<td class="nowrap">{here}</td>', f'<td class="nowrap">{trend(r)}</td>']
            if snap:
                tds.append(f'<td class="nowrap">{since_audit(r)}</td>')
            if access:
                named = ", ".join(_escape(attack_technique_label(t)) for t in r["vectors"])
                none = f'{r["no_vector"]} of {r["entries"]} state none' if r["no_vector"] else ""
                tds.append(f'<td class="tm-access">{named}'
                           + (f' <span class="muted">{none}</span>' if none else "") + "</td>")
            if ours:
                tds.append(f'<td>{_escape(", ".join(r["surface"]))}</td>')
            lead, *rest = r["evidence"]
            more = " ".join(entry_link(i, i[:10]) for i in rest)
            tds += [f'<td class="mono nowrap">{_escape(r["last_seen"])}</td>',
                    f'<td class="tm-ev">{entry_link(lead)}' + (f' <span class="mono">{more}</span>' if more else "")
                    + "</td>"]
            # On a phone the name leads and the labels stand in front of the values.
            tds = [re.sub(r"^<td", f'<td data-l="{_escape(h)}"', td, count=1) if h not in ("#", "Name") else td
                   for h, td in zip(head, tds)]
            trs.append(f'<tr>{"".join(tds)}</tr>')
        return ('<div class="data-wrap"><table class="data stack tm-table"><thead><tr>'
                + "".join(f'<th scope="col">{h}</th>' for h in head)
                + f'</tr></thead><tbody>{"".join(trs)}</tbody></table></div>')

    tables: list[str] = []
    for kind, label, note in _LANDSCAPE_TABLES:
        rows, ranked = rows_by_kind[kind], land["ranked"][kind]
        cut = THREAT_MODEL_OPEN if len(rows) > THREAT_MODEL_OPEN + 2 else len(rows)
        first, rest = rows[:cut], rows[cut:]
        tables.append(
            f'<section id="{kind.replace("_", "-")}"><h3 class="tm-h">{label} '
            f'<span class="verif-count">({ranked} ranked)</span></h3><p class="muted">{note}</p>'
            + (table(kind, first) if rows else '<p class="muted">Nothing ranked yet.</p>')
            + (_fold(f"Ranks {len(first) + 1} to {len(rows)}", table(kind, rest)) if rest else "")
            + "</section>")
    landscape = (
        '<section class="tm-part" id="landscape"><h2 class="section-head">Landscape</h2>'
        f'<p class="muted tm-note">What the {_plural(land["entries"], "finding")} of the last year say presses on '
        f'this constituency{", as of " + _escape(land["as_of"][:10]) if land["as_of"] else ""}. Every rank is derived and links its findings. "Here" counts '
        f"the findings that touch {_escape(home)}.</p>"
        + (f'<div class="pivotband">{cards}</div>{moving}{pins_html}{unknown}{"".join(tables)}' if cards else
           '<div class="tm-empty"><p><b>Nothing is ranked yet.</b> The landscape fills by itself as runs publish '
           "entries.</p></div>") + "</section>")

    half, factor = threat_landscape.HALF_LIFE_DAYS.values(), threat_landscape
    conf = "".join(f"{name} needs {least} findings, {recent} of them with a new fact in the last {days} days. "
                   for name, least, recent, days in factor.CONFIDENCE).capitalize()
    as_of = (f'As of {_escape(payload["as_of"][:16].replace("T", " "))} UTC. '
             if payload["as_of"] else "")
    # What moves comes first, the organization's own words after it.
    toc = "".join(f'<a class="secnav-chip" href="#{a}">{t}' + (f' <span class="secnav-n">{n}</span>' if n is not None else "")
                  + "</a>" for a, t, n, html in (
                      ("events", "Events", len(events), events_html), ("landscape", "Landscape", None, landscape),
                      ("scenarios", "Scenarios", len(scenarios), scenarios_html),
                      ("requirements", "Requirements", len(reqs), reqs_html),
                      ("organization", "Organization", None, organization), ("not-set", "Not filled in yet", None, not_set),
                      ("method", "How it is made", None, "x")) if html)
    body = f"""
  <h1>Threat model</h1>
  <p class="subtitle">What threatens this organization, what it wants to know, and what is coming up.</p>
{_page_help("Every research run reads this model and collects against it. The model ranks and never filters: nothing is dropped or lowered because it is missing here.",
            f'{as_of}Data: <a class="mono" href="{prefix}data/threat-model.json">threat-model.json</a>')}
<nav class="secnav" aria-label="Sections">{toc}</nav>
{events_html}
{landscape}
{scenarios_html}
{reqs_html}
{organization}
{not_set}
<h2 class="section-head" id="method">How it is made</h2>
<ul class="tm-list">
  <li>Requirements, events and scenarios are files in the repository. What the organization wrote stays as it is. Agents only append evidence, answers and change records to it.</li>
  <li>Dates decide the state of a record. An event is over after its last day, a request expires after the day it is needed by.</li>
  <li>In the landscape each finding votes once per ranking, with its priority. The home region multiplies a vote by {factor.HOME_FACTOR:g}, the organization's sector by {factor.SECTOR_FACTOR:g}. The vote halves every {min(half)} to {max(half)} days, and only a new fact renews it. Weight is relative to the first row.</li>
  <li>{conf}Every other row is low.</li>
  <li>A move is three ranks or more against {THREAT_MODEL_DAYS} days ago. "New" means not ranked then.</li>
  <li>{rank} An attack surface comes only from the organization's own configuration. Nothing is scanned.</li>
</ul>
"""
    return base_template(
        title=f"Threat model · {SITE_NAME}",
        active_page="threat-model",
        description=("What threatens this organization, what it wants to know and what is coming up: requirements, "
                     f"events, scenarios and the landscape derived from the {SITE_NAME} entry store."),
        body=body,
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


def render_feeds_page(*, site_url: str, cachebust: str,
                       prefix: str, canonical: str) -> str:
    """Single discovery page for every RSS feed: the two main feeds plus
    one per configured sector slice (`feeds.sector_slices`, possibly none).
    Every count on the page is derived from those lists. `<head>`
    rel=alternate autodiscovery for the two main feeds is unchanged."""
    main_feeds: list[tuple[str, str, str]] = [
        ("feed.xml", f"Daily · one item per day page, last {FEED_DAILY_MAX}",
         "One item per archived day. Description carries the day's TL;DR bullets. <code>&lt;content:encoded&gt;</code> carries the day page's findings, updates and action items, and links the page for each run's verification notes. Categories carry the day's CVEs."),
        ("feed-items.xml", "Per entry · every published finding and every update, last 50",
         "One item per pipeline entry (<code>&lt;pubDate&gt;</code> = the entry's <code>discovered_at</code> · true discovery latency) PLUS one item per changelog record · an update, correction or improvement appended to a published entry (guid <code>&lt;entry url&gt;#update-&lt;at&gt;</code>, <code>&lt;pubDate&gt;</code> = the record's time, title prefixed by the record type). Categories carry tags + regions + CVE status + CVE ids."),
    ]
    sector_feeds: list[tuple[str, str, str]] = [
        (fname, f"Sector · {title}", description)
        for fname, _accept_sectors, _accept_tags, title, description
        in SECTOR_FEED_SLICES
    ]

    def _row(fname: str, title: str, description: str) -> str:
        return (
            '<li class="feeds-row">'
            f'<div class="feeds-row__head">'
            f'<a class="feeds-row__title" href="{prefix}{fname}">{_escape(title)}</a>'
            f'<a class="feeds-row__url mono" href="{prefix}{fname}">/{fname}</a>'
            f'</div>'
            f'<p class="feeds-row__desc">{description}</p>'
            '</li>'
        )

    subs = [("feed-items.xml", "Every finding and every change", "a team that follows everything"),
            (SIGNAL_FEED[0], "Critical, high and exploited only", "an alert channel"),
            ("feed.xml", f"One item per day, last {FEED_DAILY_MAX} days", "a daily read"),
            *((fname, title, "one sector") for fname, title, _d in sector_feeds)]
    start_table = (
        '<div class="data-wrap"><table class="data stack stack--phone">'
        '<thead><tr><th scope="col">Feed</th><th scope="col">Address</th><th scope="col">Good for</th></tr></thead><tbody>'
        + "".join(f'<tr><td><a href="{prefix}{_escape(f)}">{_escape(t.removeprefix("Sector · "))}</a></td>'
                  f'<td class="mono">{_escape(site_url)}{_escape(f)}</td><td data-l="for">{_escape(w)}</td></tr>' for f, t, w in subs)
        + "</tbody></table></div>")
    n_sector = len(sector_feeds)
    sector_disc = (
        f" The act-now slice and the {_count_words(n_sector, 'sector slice', bare=True)} "
        "are listed on this page only."
        if n_sector else " The act-now slice is listed on this page only."
    )
    sector_section = (
        '<section style="margin-top:1.6rem">\n'
        '  <h2 class="section-head">Sector slices</h2>\n'
        f'  <p class="muted" style="margin:0 0 0.6rem">Per-sector filtered slices of <a href="{prefix}feed-items.xml" class="mono">feed-items.xml</a>, matched on each entry\'s sectors / tags. Subscribe to the slice you care about instead of parsing every entry.</p>\n'
        f'  <ul class="feeds-list">{"".join(_row(f, t, d) for f, t, d in sector_feeds)}</ul>\n'
        "</section>\n"
        if n_sector else ""
    )
    signal_section = (
        '<section style="margin-top:1.6rem">\n'
        '  <h2 class="section-head">Act-now slice</h2>\n'
        f'  <ul class="feeds-list">{_row(SIGNAL_FEED[0], SIGNAL_FEED[1], SIGNAL_FEED[2])}</ul>\n'
        "</section>\n"
    )
    # JSON and CSV endpoints for automation (alert hooks, SIEM lookups,
    # detection backlogs). llms.txt carries the same list for agents.
    data_rows = [
        ("data/actions.json", "Do-now tasks",
         f"Every entry with a do-now task changed in the last {ACTIONS_WINDOW_DAYS} days, critical first, "
         "with its actions, CVEs (fixed releases, exploitation, KEV), affected products and techniques. "
         "Act on a new id or a changed <code>last_changed_at</code>."),
        ("data/alerts.json", "Alert hook",
         f"Critical and high entries changed in the last {ALERTS_WINDOW_DAYS} days, each with its Exposure, "
         "Detection, Triage and takeaway lines as separate fields. Alert on a new id or a changed "
         "<code>last_changed_at</code>."),
        ("data/changes.json", "Changes",
         f"Every change to a published finding in the last {BRIEFBOOK_WINDOW_DAYS} days, one line each. "
         "<code>returns</code> marks an update that changes what to do. Page: <a href=\"{p}changes/\">changes</a>."),
        ("data/hunts.json", "Hunt backlog",
         f"Every entry with a Detection line changed in the last {HUNT_WINDOW_DAYS} days: priority, techniques, "
         "products, its Navigator layer, and the Detection and Triage lines as Markdown."),
        ("data/threat-model.json", "Threat model",
         "The organization's intelligence requirements with the entries that answer them, its events and scenarios, "
         "and the landscape: exposures, techniques and incident themes ranked with confidence, trend, home-region "
         "count and evidence entries. It ranks and never filters. Page: <a href=\"{p}threat-model/\">threat model</a>."),
        ("data/cve-stream.json", "CVE stream",
         "Leads that rules raised from public CVE records in the last 14 days, not reviewed, each with its outcome and the "
         "entry it became. It raises candidates and clears nothing. Page: <a href=\"{p}stream/\">CVE stream</a>."),
        ("data/cve-history.json", "Triage history of every CVE",
         "One state for each CVE (published entry, open lead, dropped, named in an entry) with the events behind it: when a "
         "rule raised it, why a fire dropped it, what brought it back. A drop is a decision about publishing and clears nothing."),
        ("data/cves.csv", "SIEM lookup table",
         "One row per CVE the store analyses: CVSS, exploited, KEV, highest priority, status, products, "
         "affected and fixed releases, entry count, last change, the latest entry's URL, the triage state and the day of the KEV listing. "
         "<a href=\"{p}data/cves.json\">cves.json</a> carries the same records keyed by id."),
        ("data/briefbook.json", "The brief's data",
         f"The last {BRIEFBOOK_WINDOW_DAYS} days of entries and runs with permalinks, last change, "
         "the Exposure, Detection, Triage and takeaway lines as separate fields, and card HTML."),
        ("attack/layer-7d.json", "ATT&CK Navigator layers",
         "Technique layers for the last 7 days, the last 30 days (<a href=\"{p}attack/layer-30d.json\">layer-30d.json</a>) "
         "and the whole store (<a href=\"{p}attack/layer-all.json\">layer-all.json</a>). Every entry and entity "
         "that maps a technique has an <code>attack-layer.json</code> beside its page."),
        ("data/graph.json", "Entity graph",
         "Typed, sourced relationships between actors, campaigns, malware, products and CVEs, plus derived "
         "co-occurrence. <a href=\"{p}data/attack.json\">attack.json</a> holds ATT&amp;CK usage per entity."),
    ]
    data_items = "".join(_row(path, label, desc.replace("{p}", prefix))
                         for path, label, desc in data_rows)
    data_section = (
        '<section style="margin-top:1.6rem" id="data">\n'
        '  <h2 class="section-head">JSON and CSV endpoints</h2>\n'
        "  <p>Static files rebuilt on every publish, so poll them as often as you like. Every entry also "
        "ships as Markdown (<code>index.md</code>) and as a STIX 2.1 bundle (<code>stix.json</code>) beside "
        f'its permalink. <a href="{prefix}llms.txt">llms.txt</a> lists every endpoint with its fields.</p>\n'
        f'  <ul class="feeds-list">{data_items}</ul>\n'
        "</section>\n"
    )
    body = f"""
  <h1>Feeds and data</h1>
  <p class="subtitle">Follow the findings in a feed reader, a SIEM or a threat intelligence platform.</p>
<h2 class="section-head">Subscribe</h2>
{start_table}
<p>For platforms: <a href="{prefix}stix/">STIX 2.1</a>, <a href="#misp">MISP</a>, <a href="#data">JSON and CSV</a>.</p>

<section>
  <h2 class="section-head">What a feed item carries</h2>
  <ul class="feeds-list">{''.join(_row(f, t, d) for f, t, d in main_feeds)}</ul>
</section>

{signal_section}{sector_section}
<section style="margin-top:1.6rem">
  <h2 class="section-head">Autodiscovery</h2>
  <p>Every page on this site advertises the two main feeds via <code>&lt;link rel="alternate" type="application/rss+xml"&gt;</code> in the document head, so any feed reader pointed at the homepage finds them automatically.{sector_disc}</p>
</section>

<section style="margin-top:1.6rem">
  <h2 class="section-head">STIX 2.1</h2>
  <p>For TIP platforms (OpenCTI and friends) the same content ships as pull-model <a href="{prefix}stix/">STIX 2.1 bundle endpoints</a> · full corpus, rolling window, entity graph, and the same sector slices · with deterministic object ids, so re-ingestion is idempotent.</p>
</section>

<section style="margin-top:1.6rem" id="misp">
  <h2 class="section-head">MISP feed</h2>
  <p>A MISP instance subscribes to the knowledge base as a feed: Sync Actions, Feeds, add a feed with source format <strong>MISP Feed</strong> and the URL <a class="mono" href="{prefix}misp/manifest.json">{_escape(site_url)}misp/</a>. One event per entry (the event uuid is the uuid of the entry's STIX report id), carrying a <code>vulnerability</code> attribute per CVE, <code>link</code> attributes for the permalink and every cited source, and <code>text</code> attributes for the summary, the tasks and the Exposure, Detection, Triage and takeaway lines. Tags use the <code>admiralty-scale</code> taxonomy for the entry's rating and the <code>mitre-attack-pattern</code> galaxy for its techniques. Every attribute is <code>to_ids: false</code>, because the store is IOC-free: the feed correlates CVEs and sources with your other events and puts the guidance beside them, it never feeds a blocklist. An event's timestamp moves with every changelog record, so a pull refreshes corrected entries.</p>
</section>
{data_section}"""
    return base_template(
        title=f"Feeds and data · {SITE_NAME}",
        active_page="feeds",
        description=FEEDS_PAGE_DESCRIPTION,
        body=body,
        canonical=canonical, site_url=site_url, cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Feeds and data", canonical)]},
    )


# === ACTOR-TIMELINE STRIP =================================

def _actor_timeline_strip(entity: dict[str, Any]) -> str:
    """Horizontal timeline strip for actor / campaign /
    incident / tool entity pages. Marker dot per appearance between the
    first and last coverage dates. Hover tooltip names the brief. Renders
    above the existing Story timeline; falls back to empty string for
    entity types where the strip would add no signal (CVE, vulnerability-
    trend · those use a different sparkline shape already)."""
    etype = (entity.get("type") or "").lower()
    if etype not in ("actor", "campaign", "incident", "tool", "annual-report"):
        return ""
    apps = sorted(entity.get("appearances", []) or [],
                  key=lambda a: a.get("date") or "")
    if len(apps) < 2:
        return ""
    first_iso = apps[0].get("date") or ""
    last_iso = apps[-1].get("date") or ""
    try:
        y0, m0, d0 = (int(x) for x in first_iso[:10].split("-"))
        y1, m1, d1 = (int(x) for x in last_iso[:10].split("-"))
        first = date(y0, m0, d0)
        last = date(y1, m1, d1)
    except Exception:
        return ""
    span_days = max((last - first).days, 1)
    dots: list[str] = []
    for a in apps:
        d_iso = a.get("date") or ""
        try:
            y, m, d = (int(x) for x in d_iso[:10].split("-"))
            here = date(y, m, d)
        except Exception:
            continue
        offset_pct = max(0.0, min(100.0, (here - first).days / span_days * 100.0))
        bp = a.get("brief_path") or ""
        title = (a.get("delta_summary") or "").strip()
        title_full = f"{d_iso}" + (f" · {title}" if title else "")
        dots.append(
            f'<span class="actor-timeline__dot" style="left:{offset_pct:.2f}%" title="{_escape(title_full)}"></span>'
        )
    return (
        '<section class="actor-timeline" aria-label="Coverage timeline">'
        '<div class="actor-timeline__strip">'
        '<div class="actor-timeline__line"></div>'
        + "".join(dots)
        + '</div>'
        '<div class="actor-timeline__ends">'
        f'<span class="mono">{_escape(first_iso)}</span>'
        f'<span class="mono muted">{len(apps)} appearance{"s" if len(apps) != 1 else ""}</span>'
        f'<span class="mono">{_escape(last_iso)}</span>'
        '</div>'
        '</section>'
    )


# === STATIC DOC (about / docs / changelog) =============================

_ABOUT_LINK_RE = re.compile(
    r'<a\s+href="([^"#?][^"]*)"',
    re.IGNORECASE,
)


def _rewrite_about_links(html: str, *, prefix: str, src_dir: str = "") -> str:
    """Rewrite relative repo paths in rendered Markdown to URLs that
    actually resolve on the deployed static site.

    Inputs are README.md / docs/*.md / prompts/*.md (including CHANGELOG),
    all of which link other repo files relative to their own location
    (`[verification](../prompts/verification.md)` from docs/, `pipeline.md`
    between two docs, `docs/operating.md` from the README). Those resolve
    on github.com but 404 on the deployed Pages site, where everything is
    rendered into /about/docs/<name>/ or /about/prompts/<name>/. `src_dir`
    names the directory of the Markdown source ("" for the README and the
    generated /about/ landing, "docs", "prompts"); `_remap_repo_link` holds
    the mapping table (docs and prompts to their /about/ page, legacy brief
    routes to /daily/, anything else to the file on GitHub)."""

    def sub(m: re.Match) -> str:
        raw = (m.group(1).replace("&quot;", '"').replace("&#39;", "'")
               .replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&"))
        new = _remap_repo_link(raw, prefix, src_dir=src_dir)
        # If the rewritten URL is external (e.g. relative paths the agent
        # typed in docs/*.md got remapped to github.com/.../blob/main/...),
        # add target="_blank" so it opens in a new tab. The original render
        # pass only set target on hrefs that were already external before
        # the rewrite.
        is_external = new.startswith("http://") or new.startswith("https://") or new.startswith("mailto:")
        attrs = f'href="{_escape(new)}"'
        if is_external:
            attrs += ' target="_blank"'
        return f'<a {attrs}'

    return _ABOUT_LINK_RE.sub(sub, html)


def render_static_doc(
    *, md_text: str, title: str, description: str, prefix: str, canonical: str,
    site_url: str, cachebust: str, subtitle: str | None = None,
    active_page: str = "", src_dir: str = "",
) -> str:
    # No base_url here — we want relative repo paths like
    # `prompts/verification.md` to stay relative so _rewrite_about_links
    # can route them to /about/prompts/verification/ instead of letting urljoin
    # resolve them against the canonical URL (which would 404). `src_dir` is
    # the repo directory the Markdown came from, which relative links are
    # authored against.
    rendered = render_markdown(md_text)
    rendered = _rewrite_about_links(rendered, prefix=prefix, src_dir=src_dir)
    body = f"""
<article class="static-doc">
  {('<p class="subtitle">' + _escape(subtitle) + '</p>') if subtitle else ''}
  <div class="brief-prose">{rendered}</div>
</article>
"""
    # Breadcrumb derived from the canonical path — every /about/** intermediate
    # segment has a real landing page, so the cumulative crumb URLs all resolve.
    _label_map = {"about": "About", "docs": "Documentation", "prompts": "Prompts", "changelog": "CHANGELOG",
                  **DOC_FOLDERS}
    trail: list[tuple[str, str]] = [(SITE_NAME, site_url)]
    if canonical.startswith(site_url):
        segs = [s for s in canonical[len(site_url):].split("/") if s]
        acc = site_url
        for i, seg in enumerate(segs):
            acc = acc + seg + "/"
            is_last = i == len(segs) - 1
            name = title.split(" · ")[0] if is_last else _label_map.get(seg, seg.replace("-", " ").capitalize())
            trail.append((name, canonical if is_last else acc))
    return base_template(
        title=title,
        description=description,
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        body_class="reading",
        active_page=active_page,
        seo={"breadcrumb": trail if len(trail) > 1 else None},
    )


# === TRENDS PAGE (v3 — counts ENTRIES per ISO week) ====================


def render_trends_page(entries: list[dict[str, Any]], *,
                        entities: list[dict[str, Any]],
                        ref_ts: datetime,
                        site_url: str, cachebust: str,
                        prefix: str, canonical: str) -> str:
    """/trends/ · the analysis dashboard, bucketing ENTRIES by the ISO
    week of discovered_at.

    Statistical honesty rule: the current ISO week is always PARTIAL
    while the pipeline is running, so it is never compared against a
    complete week — every delta on this page is latest-complete-week vs
    the week before it, and the running week is shown separately as
    "so far". (The old week-over-week delta made every tile read as a
    decline until Sunday night.)

    Beyond the cohort tiles the page carries the surfaces an operator
    doing actor tracking actually pivots on: a cohort × week matrix,
    entity momentum (most-active + first-seen), and ATT&CK technique
    momentum — each row linking to its entity / tag / matrix page."""
    ops = list(entries)
    if not ops:
        body = (
            "<h1>Trends</h1>"
            '<p class="muted">No entries yet · trend dashboard is empty.</p>'
        )
        return base_template(
            title=f"Trends · {SITE_NAME}",
            active_page="trends",
            description="Weekly trend dashboard across all published entries.",
            body=body,
            canonical=canonical, site_url=site_url, cachebust=cachebust,
            home_relative_prefix=prefix,
            seo={"breadcrumb": [(SITE_NAME, site_url), ("Trends", canonical)]},
        )

    ref_date = ref_ts.date()
    iso_now = ref_date.isocalendar()
    current_week = f"{iso_now[0]:04d}-W{iso_now[1]:02d}"

    week_buckets: dict[str, dict[str, int]] = {c["key"]: {} for c in TREND_COHORTS}
    week_set: set[str] = set()
    for e in ops:
        week = _iso_week_of(e.get("date") or "") or "unknown"
        week_set.add(week)
        for cohort in TREND_COHORTS:
            if _item_matches_cohort(e, cohort):
                bucket = week_buckets[cohort["key"]]
                bucket[week] = bucket.get(week, 0) + 1

    week_set.discard("unknown")
    complete_weeks = sorted(w for w in week_set if w < current_week)[-12:]
    if not complete_weeks:
        body = '<h1>Trends</h1><p class="muted">No complete weekly buckets yet.</p>'
        return base_template(
            title=f"Trends · {SITE_NAME}",
            active_page="trends",
            description="Weekly trend dashboard across all published entries.",
            body=body, canonical=canonical, site_url=site_url, cachebust=cachebust,
            home_relative_prefix=prefix,
            seo={"breadcrumb": [(SITE_NAME, site_url), ("Trends", canonical)]},
        )

    def _cohort_pivot(cohort: dict[str, Any]) -> str:
        if cohort.get("tags"):
            return f'{prefix}tags/{cohort["tags"][0]}/'
        if cohort.get("regions"):
            return f'{prefix}regions/{cohort["regions"][0]}/'
        if cohort.get("sectors"):
            return f'{prefix}sectors/{cohort["sectors"][0]}/'
        return ""

    # ---- cohort tiles: complete-week deltas + partial-week note --------
    cards: list[str] = []
    for cohort in TREND_COHORTS:
        bucket = week_buckets[cohort["key"]]
        values = [float(bucket.get(w, 0)) for w in complete_weeks]
        partial = int(bucket.get(current_week, 0))
        total_recent = int(sum(values))
        last_complete = int(values[-1]) if values else 0
        was = f"was {int(values[-2])}" if len(values) >= 2 else ""
        spark_html = _ops_svg_sparkline(
            values,
            label=f"{_trend_title(cohort)} (last {len(complete_weeks)} complete weeks)",
            width=240, height=44,
        )
        pivot_href = _cohort_pivot(cohort)
        inner = (
            f'<p class="trends-card__title">{_escape(_trend_title(cohort))}</p>'
            f'<p class="trends-card__value">{last_complete}</p>'
            f'<p class="trends-card__sub">{was}{", " if was else ""}<b>{partial}</b> so far this week</p>'
            f"{spark_html}"
            f'<p class="trends-card__sub trends-card__sub--foot">{total_recent} in {_plural(len(complete_weeks), "full week")}</p>'
        )
        if pivot_href:
            cards.append(
                f'<a class="trends-card trends-card--link" href="{_escape(pivot_href)}">{inner}</a>'
            )
        else:
            cards.append(f'<div class="trends-card">{inner}</div>')

    # ---- cohort × week matrix (the drill-down numbers) ------------------
    matrix_weeks = complete_weeks[-8:]
    def _wk_label(w: str) -> str:
        return w.split("-")[-1]  # "2026-W27" → "W27"
    head_cells = "".join(
        f'<th scope="col" class="num" title="{_escape(w)}">{_escape(_wk_label(w))}</th>'
        for w in matrix_weeks
    ) + f'<th scope="col" class="num trend-partial" title="{_escape(current_week)}, not over yet">{_escape(_wk_label(current_week))}*</th>'
    matrix_rows = []
    for cohort in TREND_COHORTS:
        bucket = week_buckets[cohort["key"]]
        pivot_href = _cohort_pivot(cohort)
        name = _trend_title(cohort)
        label = (
            f'<a href="{_escape(pivot_href)}">{_escape(name)}</a>'
            if pivot_href else _escape(name)
        )
        cells = "".join(
            f'<td class="num">{bucket.get(w, 0) or "<span class=muted>0</span>"}</td>'
            for w in matrix_weeks
        )
        cells += f'<td class="num trend-partial">{bucket.get(current_week, 0) or "<span class=muted>0</span>"}</td>'
        matrix_rows.append(f'<tr><td>{label}</td>{cells}</tr>')
    matrix_html = (
        '<div class="data-wrap"><table class="data trend-matrix">'
        f'<thead><tr><th scope="col">Theme</th>{head_cells}</tr></thead>'
        f'<tbody>{"".join(matrix_rows)}</tbody></table></div>'
        f'<p class="chart-note muted">* {_escape(current_week)} is not over yet.</p>'
    )

    # ---- entity momentum: the actor-tracking surface --------------------
    d30 = (ref_date - timedelta(days=30)).isoformat()
    d60 = (ref_date - timedelta(days=60)).isoformat()
    skip_types = {"cve", "annual-report", "report"}
    momentum: list[tuple[dict[str, Any], int, int, str]] = []
    fresh: list[tuple[dict[str, Any], str, int]] = []
    for ent in entities:
        etype = (ent.get("type") or "").lower()
        if etype in skip_types:
            continue
        dates = sorted(a.get("date") or "" for a in ent.get("appearances") or [])
        if not dates:
            continue
        recent = sum(1 for d in dates if d >= d30)
        prior = sum(1 for d in dates if d60 <= d < d30)
        if recent:
            momentum.append((ent, recent, prior, dates[-1]))
        first = ent.get("first_covered") or dates[0]
        # new names a reader may not know yet are threats, not the products
        # they hit: one incident registered nine plugins and filled the list
        # (2026-12-07)
        if first >= d30 and etype not in {"product", "policy", "trend"}:
            fresh.append((ent, first, len(dates)))
    momentum.sort(key=lambda t: (-t[1], -(t[1] - t[2]), t[0].get("title", "").lower()))
    fresh.sort(key=lambda t: (t[1], t[0].get("title", "").lower()), reverse=True)

    def _etag(etype: str) -> str:
        return f'<span class="e-tag e-tag--{_escape(etype or "none")}">{_escape(_type_word(etype))}</span>'

    momentum_rows = "".join(
        f'<tr><td><a href="{_entity_url(ent, prefix=prefix)}">{_escape(ent.get("title") or ent["key"])}</a></td>'
        f'<td>{_etag((ent.get("type") or "").lower())}</td>'
        f'<td class="num" data-l="Findings">{recent}</td>'
        f'<td class="num muted" data-l="was">{prior}</td>'
        f'<td class="muted" data-l="last">{_escape(last)}</td></tr>'
        for ent, recent, prior, last in momentum[:12]
    )
    momentum_panel = (
        '<div class="ops-chart-card">'
        '<h3 class="section-head">Most active, last 30 days</h3>'
        '<div class="data-wrap"><table class="data stack stack--phone">'
        '<thead><tr><th scope="col">Entity</th><th scope="col">Type</th><th scope="col" class="num">Findings</th>'
        '<th scope="col" class="num">30 days before</th><th scope="col">Last</th></tr></thead>'
        f'<tbody>{momentum_rows}</tbody></table></div>'
        '</div>'
    ) if momentum_rows else ""

    fresh_rows = "".join(
        f'<tr><td><a href="{_entity_url(ent, prefix=prefix)}">{_escape(ent.get("title") or ent["key"])}</a></td>'
        f'<td>{_etag((ent.get("type") or "").lower())}</td>'
        f'<td data-l="since">{_escape(first)}</td>'
        f'<td class="num" data-l="Findings">{n}</td></tr>'
        for ent, first, n in fresh[:12]
    )
    fresh_panel = (
        '<div class="ops-chart-card">'
        '<h3 class="section-head">New names, last 30 days</h3>'
        '<div class="data-wrap"><table class="data stack stack--phone">'
        '<thead><tr><th scope="col">Entity</th><th scope="col">Type</th><th scope="col">First seen</th>'
        '<th scope="col" class="num">Findings</th></tr></thead>'
        f'<tbody>{fresh_rows}</tbody></table></div>'
        '</div>'
    ) if fresh_rows else ""

    # ---- ATT&CK technique momentum --------------------------------------
    tech_panel = ""
    if ATTACK_TECHNIQUES:
        d28 = (ref_date - timedelta(days=28)).isoformat()
        d56 = (ref_date - timedelta(days=56)).isoformat()
        tech_recent: dict[str, int] = {}
        tech_prior: dict[str, int] = {}
        for e in ops:
            d = str(e.get("date") or "")
            if d >= d28:
                target = tech_recent
            elif d >= d56:
                target = tech_prior
            else:
                continue
            for tid in content_model.entry_technique_ids(e, ATTACK_TECHNIQUES):
                target[tid] = target.get(tid, 0) + 1
        top_tech = sorted(
            tech_recent.items(),
            key=lambda kv: (-kv[1], -(kv[1] - tech_prior.get(kv[0], 0)), kv[0]),
        )[:12]
        if top_tech:
            tech_rows = "".join(
                f'<tr><td><a href="{prefix}attack/#{_escape(tid)}">{_escape(attack_technique_label(tid))}</a> '
                f'<span class="mono muted">{_escape(tid)}</span></td>'
                f'<td class="num" data-l="Findings">{n}</td>'
                f'<td class="num muted" data-l="was">{tech_prior.get(tid, 0)}</td></tr>'
                for tid, n in top_tech
            )
            tech_panel = (
                '<div class="ops-chart-card" style="grid-column:1/-1">'
                '<h3 class="section-head">Techniques, last 28 days</h3>'
                '<div class="data-wrap"><table class="data stack stack--phone">'
                '<thead><tr><th scope="col">Technique</th><th scope="col" class="num">Findings</th>'
                '<th scope="col" class="num">28 days before</th></tr></thead>'
                f'<tbody>{tech_rows}</tbody></table></div>'
                '</div>'
            )

    help_ = [f"Findings by the ISO week they were first published. {_escape(current_week)} is not over, so it is never compared with a full week.",
             _trends_cohort_note(prefix)]
    body = f"""
  <h1>Trends</h1>
  <p class="subtitle">Findings per week by theme. The big number is the last full week, {_escape(complete_weeks[-1])}.</p>
{_page_help(*help_)}
<section>
  <div class="trends-grid">{''.join(cards)}</div>
</section>
<section>
  <h2 class="section-head">Week by week</h2>
  {matrix_html}
</section>
<section>
  <h2 class="section-head">Names and techniques</h2>
  <div class="trend-panels">
    {momentum_panel}
    {fresh_panel}
    {tech_panel}
  </div>
</section>
"""
    return base_template(
        title=f"Trends · {SITE_NAME}",
        active_page="trends",
        description=TRENDS_PAGE_DESCRIPTION,
        body=body,
        canonical=canonical, site_url=site_url, cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Trends", canonical)]},
    )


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


def _ops_format_duration(seconds: float | int | None) -> str:
    """Compact human-readable duration. 0 / None / negative → '—'."""
    if not seconds or seconds <= 0:
        return "·"
    s = int(seconds)
    if s < 90:
        return f"{s}s"
    if s < 3600:
        return f"{s // 60}m {s % 60:02d}s"
    h = s // 3600
    m = (s % 3600) // 60
    return f"{h}h {m:02d}m"


def _ops_svg_sparkline(values: list[float], *, width: int = 220, height: int = 36,
                       stroke: str = "var(--accent)", fill: str = f"rgba({CHART_ACCENT_RGB},0.18)",
                       label: str = "") -> str:
    """Inline SVG line + filled-area sparkline. Empty values → placeholder."""
    if not values or all(v <= 0 for v in values):
        return f'<div class="ops-spark ops-spark--empty" aria-label="{_escape(label)}">no data</div>'
    n = len(values)
    if n == 1:
        values = [values[0], values[0]]
        n = 2
    vmax = max(values) or 1.0
    vmin = min(values)
    span = max(vmax - vmin, 1e-9)
    pad = 2
    x_step = (width - 2 * pad) / max(n - 1, 1)
    pts = []
    for i, v in enumerate(values):
        x = pad + i * x_step
        # Invert Y because SVG y grows downward.
        y = pad + (1 - (v - vmin) / span) * (height - 2 * pad)
        pts.append((x, y))
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area_pts = f"{pad},{height - pad} {line} {width - pad},{height - pad}"
    # The box stretches (preserveAspectRatio="none"), so no end dot (it
    # would render as an ellipse) and a stroke that ignores the stretch.
    aria = _escape(label or "trend")
    return (
        f'<svg class="ops-spark" viewBox="0 0 {width} {height}" '
        f'preserveAspectRatio="none" role="img" aria-label="{aria}">'
        f'<polygon points="{area_pts}" fill="{fill}" stroke="none"/>'
        f'<polyline points="{line}" fill="none" stroke="{stroke}" stroke-width="1.5" '
        f'stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
        f'</svg>'
    )


def _ops_svg_bars(values: list[float], *, width: int = 220, height: int = 56,
                   color: str = "var(--accent-soft)", track: str = "var(--bg-elev-2)",
                   label: str = "") -> str:
    """Inline SVG vertical-bar chart (one bar per value)."""
    if not values:
        return f'<div class="ops-spark ops-spark--empty" aria-label="{_escape(label)}">no data</div>'
    n = len(values)
    vmax = max(max(values), 1.0)
    pad = 1
    bar_gap = 1
    available = width - 2 * pad - bar_gap * (n - 1)
    bar_w = max(available / n, 1)
    rects: list[str] = []
    for i, v in enumerate(values):
        x = pad + i * (bar_w + bar_gap)
        h = (v / vmax) * (height - 2 * pad)
        y = height - pad - h
        rects.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" '
            f'fill="{color}" rx="1"/>'
        )
    aria = _escape(label or "bars")
    return (
        f'<svg class="ops-spark" viewBox="0 0 {width} {height}" '
        f'preserveAspectRatio="none" role="img" aria-label="{aria}">'
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="{track}" rx="3"/>'
        + "".join(rects)
        + '</svg>'
    )


def _ops_svg_stacked_bars(stacks: list[list[tuple[float, str]]], *, width: int = 220,
                           height: int = 56, track: str = "var(--bg-elev-2)",
                           label: str = "") -> str:
    """Inline SVG stacked vertical bars. Each entry in `stacks` is a list of
    (value, color) tuples drawn from bottom to top."""
    if not stacks:
        return f'<div class="ops-spark ops-spark--empty" aria-label="{_escape(label)}">no data</div>'
    n = len(stacks)
    totals = [sum(v for v, _ in s) for s in stacks]
    vmax = max(totals + [1.0])
    pad = 1
    bar_gap = 1
    available = width - 2 * pad - bar_gap * (n - 1)
    bar_w = max(available / n, 1)
    rects: list[str] = []
    for i, stack in enumerate(stacks):
        x = pad + i * (bar_w + bar_gap)
        cursor_y = height - pad
        for value, color in stack:
            if value <= 0:
                continue
            h = (value / vmax) * (height - 2 * pad)
            cursor_y -= h
            rects.append(
                f'<rect x="{x:.1f}" y="{cursor_y:.1f}" width="{bar_w:.1f}" '
                f'height="{h:.1f}" fill="{color}"/>'
            )
    aria = _escape(label or "stacked bars")
    return (
        f'<svg class="ops-spark" viewBox="0 0 {width} {height}" '
        f'preserveAspectRatio="none" role="img" aria-label="{aria}">'
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="{track}" rx="3"/>'
        + "".join(rects)
        + '</svg>'
    )


def _ops_svg_donut(slices: list[tuple[str, float, str]], *, size: int = 110,
                    hole: float = 0.55, label: str = "") -> str:
    """Donut chart from (label, value, color) slices. Returns ``(svg, legend)``
    bundled in a wrapping <figure>. Tiny slices collapse into 'other' visually
    but stay listed in the legend."""
    total = sum(v for _, v, _ in slices if v > 0)
    if total <= 0:
        return f'<div class="ops-spark ops-spark--empty" aria-label="{_escape(label)}">no data</div>'
    cx = cy = size / 2
    r_outer = size / 2 - 2
    r_inner = r_outer * hole
    paths: list[str] = []
    legend_items: list[str] = []
    angle = -90.0  # start at 12 o'clock
    for name, value, color in slices:
        if value <= 0:
            continue
        sweep = (value / total) * 360.0
        if sweep >= 359.99:
            # full circle — draw as ring with two arcs
            paths.append(
                f'<circle cx="{cx}" cy="{cy}" r="{r_outer}" fill="{color}"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r_inner}" fill="var(--bg)"/>'
            )
        else:
            a0 = math.radians(angle)
            a1 = math.radians(angle + sweep)
            large = 1 if sweep > 180 else 0
            x0o = cx + r_outer * math.cos(a0)
            y0o = cy + r_outer * math.sin(a0)
            x1o = cx + r_outer * math.cos(a1)
            y1o = cy + r_outer * math.sin(a1)
            x0i = cx + r_inner * math.cos(a1)
            y0i = cy + r_inner * math.sin(a1)
            x1i = cx + r_inner * math.cos(a0)
            y1i = cy + r_inner * math.sin(a0)
            d = (
                f"M {x0o:.2f} {y0o:.2f} "
                f"A {r_outer} {r_outer} 0 {large} 1 {x1o:.2f} {y1o:.2f} "
                f"L {x0i:.2f} {y0i:.2f} "
                f"A {r_inner} {r_inner} 0 {large} 0 {x1i:.2f} {y1i:.2f} Z"
            )
            paths.append(f'<path d="{d}" fill="{color}"/>')
        angle += sweep
        pct = value / total * 100
        legend_items.append(
            '<li class="ops-legend__item">'
            f'<span class="ops-legend__swatch" style="background:{color}"></span>'
            f'<span class="ops-legend__label">{_escape(name)}</span>'
            f'<span class="ops-legend__value mono">{int(value)} <span class="muted">({pct:.0f}%)</span></span>'
            '</li>'
        )
    aria = _escape(label or "distribution")
    svg = (
        f'<svg class="ops-donut" viewBox="0 0 {size} {size}" '
        f'role="img" aria-label="{aria}">' + "".join(paths) + '</svg>'
    )
    legend_html = f'<ul class="ops-legend">{"".join(legend_items)}</ul>' if legend_items else ""
    return f'<div class="ops-donut-wrap">{svg}{legend_html}</div>'


def _ops_svg_heatmap(rows: list[tuple[str, list[tuple[float, str]]]], *, cell: int = 22,
                      gap: int = 3, label: str = "") -> str:
    """Heatmap with row labels. Each row is (label, [(value 0–1, tooltip)]).
    Cell colour interpolates between bg-elev-2 (0) and accent (1).

    With only a few runs in the window the heatmap cells dwarf the row
    labels visually if the cell size is small, so we default to a 22 px
    cell · comfortable on desktop, still legible on narrow viewports
    because the wrapping `<div class="ops-heatmap-wrap">` provides
    horizontal scroll."""
    if not rows:
        return f'<div class="ops-spark ops-spark--empty" aria-label="{_escape(label)}">no data</div>'
    max_cols = max((len(cells) for _, cells in rows), default=0)
    if max_cols == 0:
        return f'<div class="ops-spark ops-spark--empty" aria-label="{_escape(label)}">no data</div>'
    label_col = 36
    width = label_col + max_cols * cell + (max_cols - 1) * gap + 4
    height = len(rows) * cell + (len(rows) - 1) * gap + 4
    parts: list[str] = []
    for ri, (rlabel, cells) in enumerate(rows):
        y = 2 + ri * (cell + gap)
        parts.append(
            f'<text x="0" y="{y + cell - 6:.0f}" class="ops-heatmap__label" '
            f'font-family="var(--mono)" font-size="12" fill="var(--text-muted)">{_escape(rlabel)}</text>'
        )
        for ci, (value, tip) in enumerate(cells):
            x = label_col + ci * (cell + gap)
            v = max(0.0, min(1.0, float(value)))
            # Mix accent colour with elevation; alpha encodes intensity.
            alpha = 0.18 + 0.82 * v
            colour = f"rgba({CHART_ACCENT_RGB},{alpha:.2f})" if v > 0 else "var(--bg-elev-2)"
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" '
                f'fill="{colour}"><title>{_escape(tip)}</title></rect>'
            )
    aria = _escape(label or "heatmap")
    # `width` / `height` attributes pin the natural render size — the SVG would
    # otherwise scale to fill the parent container (CSS `width: 100%` default
    # behaviour) and the cells become huge on desktop. We still keep viewBox
    # so the SVG remains responsive when the parent is narrower than `width`.
    return (
        f'<svg class="ops-heatmap" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" '
        f'role="img" aria-label="{aria}">{"".join(parts)}</svg>'
    )


_MODEL_PALETTE: list[str] = BRANDING["charts"]["model_palette"] or [
    "#e85d75", "#79c0ff", "#56d364", "#ffd866", "#d2a8ff",
    "#ff9b6b", "#56b3d3", "#bd9bff", "#9bdc4d",
]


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


def _ops_final_needs_fixes_pill(it: dict[str, Any]) -> str:
    """The pill for a run whose last verifier iteration was NEEDS_FIXES.
    At the 8-iteration cap the fail-open valve fired (`cap-breach`); below
    it the loop published with logged residuals under decision rule 5
    (a low-residual fix-check), which is normal and not drift."""
    try:
        n = int(it.get("n"))
    except (TypeError, ValueError):
        n = 0
    if n >= VERIFIER_ITERATION_CAP:
        return ('<span class="ops-pill ops-pill--crit" title="the 8-iteration cap fired: '
                'published without a CLEAN verdict">cap-breach</span>')
    return ('<span class="ops-pill ops-pill--warn" title="published below the cap with the '
            'residual findings logged (decision rule 5)">residuals</span>')


def _ops_model_label(model: Any, model_id: Any = None) -> str:
    """Resolve a run/sub-agent record's model to a canonical Ops tag, preferring
    the self-reported friendly `model` but falling back to the canonical
    `model_id` when the friendly string doesn't resolve. Returns "unknown" only
    when neither field identifies a `<Family> <Version>` — the genuine
    identification gap the Ops page surfaces (e.g. the env-var fallback pair
    "Anthropic Claude (Opus-tier)" / "opus-tier")."""
    label = _ops_canonical_model(model)
    if label == "unknown" and model_id:
        label = _ops_canonical_model(model_id)
    return label


def _ops_color_for_model(name: str, assigned: dict[str, str]) -> str:
    """Stable palette assignment; 'unknown' always renders muted. The name is
    canonicalised first so every variant of a model shares one colour."""
    key = _ops_canonical_model(name)
    if not key or key.lower() in ("unknown", "·", "—"):
        return "var(--text-muted)"
    if key in assigned:
        return assigned[key]
    colour = _MODEL_PALETTE[len(assigned) % len(_MODEL_PALETTE)]
    assigned[key] = colour
    return colour


def _ops_pill(text: str, *, kind: str = "neutral") -> str:
    return f'<span class="ops-pill ops-pill--{kind}">{_escape(text)}</span>'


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


def _verification_fix_rounds(run: dict[str, Any]) -> int | None:
    """How many verifier iterations returned NEEDS_FIXES — the remediation
    rounds the run actually needed. Distinct from the iteration count: under
    the v3.23 double-CLEAN gate a defect-free run takes two iterations
    (CLEAN + the other-model confirmation) with ZERO fix rounds, so
    ``iterations - 1`` would wrongly paint every confirmed run as
    remediated. Falls back to the legacy scalar approximation
    (``verification_iterations - 1``) when per-iteration telemetry is
    absent; None when verification never ran."""
    ver = run.get("verification") if isinstance(run.get("verification"), dict) else {}
    raw = ver.get("iterations") if isinstance(ver.get("iterations"), list) else []
    iters = [i for i in raw if isinstance(i, dict)]
    if iters:
        return sum(1 for it in iters if (it.get("verdict") or "").upper() != "CLEAN")
    vi = run.get("verification_iterations")
    if vi is None:
        return None
    return max(0, int(vi) - 1)


def load_retro_usage(root: Path | None = None) -> dict[str, dict[str, Any]]:
    """{run id: facts.usage} from every retrospective under retros/<date>/
    (written by tools/publish_run.py close from the fire's own transcripts,
    tools/session_usage.py). Retros without measured usage are skipped."""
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
            if isinstance(usage, dict) and usage.get("cost_usd_est") is not None:
                out[path.stem] = usage
    return out


def render_ops_cost_table(runs_desc: list[dict[str, Any]],
                          usage_by_run: dict[str, dict[str, Any]], *, prefix: str,
                          limit: int = 20) -> str:
    """/ops/ § Cost: one row per fire with measured usage, newest first: the
    estimated cost, calls, cache reads, output, the main agent's peak
    context, the costliest sub-agent, and the verifier's iterations after
    its first pass's truth and editorial findings (from the run record),
    because a busy fire's cost follows those."""
    rows: list[str] = []
    costs: list[float] = []
    for r in runs_desc:
        rid = str(r.get("run_id") or "")
        u = usage_by_run.get(rid)
        if not u:
            continue
        cost = float(u.get("cost_usd_est") or 0)
        if r.get("kind", "intel") == "intel":
            costs.append(cost)
        if len(rows) >= limit:
            continue
        agents = [a for a in u.get("by_agent") or [] if isinstance(a, dict)]
        main = next((a for a in agents if a.get("name") == "main"), {})
        top = max((a for a in agents if a.get("name") != "main"),
                  key=lambda a: a.get("cost_usd_est") or 0, default=None)
        its = [i for i in ((r.get("verification") or {}).get("iterations") or [])
               if isinstance(i, dict)]
        first = its[0] if its else {}
        first_txt = (f'{first.get("truth", 0)} truth · {first.get("editorial", 0)} editorial'
                     if first else "")
        thinking = int(u.get("thinking_tokens") or 0)
        out_txt = f'{int(u.get("output_tokens") or 0) / 1000:.0f}K'
        if thinking:
            out_txt += f' <span class="muted">({thinking / 1000:.0f}K thinking)</span>'
        rows.append(
            "<tr>"
            f'<td><a class="mono" href="{prefix}runs/{urllib.parse.quote(rid, safe="")}/">{_escape(rid)}</a></td>'
            f'<td>{_escape(str(r.get("prompt_version") or ""))}</td>'
            f'<td class="num">{r.get("entries_published") or 0} / {r.get("entries_updated") or 0}</td>'
            f'<td class="num"><strong>${cost:.2f}</strong></td>'
            f'<td class="num">{int(u.get("calls") or 0)}</td>'
            f'<td class="num">{(u.get("cache_read_tokens") or 0) / 1e6:.1f}M</td>'
            f'<td class="num">{out_txt}</td>'
            f'<td class="num">{int(main.get("peak") or 0) // 1000}K</td>'
            + (f'<td>{_escape(str(top.get("name")))} <span class="muted">${float(top.get("cost_usd_est") or 0):.2f}</span></td>'
               if top else "<td></td>")
            + f'<td class="num">{len(its)}</td><td>{_escape(first_txt)}</td>'
            "</tr>"
        )
    if not rows:
        return '<p class="muted">No fire has measured usage yet.</p>'
    recent = sorted(costs[:7])
    mid = len(recent) // 2
    med = (recent[mid] if len(recent) % 2 else (recent[mid - 1] + recent[mid]) / 2) if recent else 0.0
    return (
        f'<p class="ops-subtitle">Median of the last {len(recent)} measured intel '
        f"fire{'s' if len(recent) != 1 else ''}: <strong>${med:.2f}</strong>. Estimated from "
        "each fire's own transcripts (<code>tools/session_usage.py</code>, prices solved from "
        "billed totals), within a few percent of the bill. Published / updated counts the "
        "fire's new entries and changelog records.</p>"
        '<div class="data-wrap"><table class="data ops-cost">'
        "<thead><tr><th scope='col'>Run</th><th scope='col'>Prompt</th><th scope='col'>New / upd.</th><th scope='col'>Est. USD</th>"
        "<th scope='col'>Calls</th><th scope='col'>Cache reads</th><th scope='col'>Output</th><th scope='col'>Main peak</th>"
        "<th scope='col'>Costliest sub-agent</th><th scope='col'>Verifier passes</th><th scope='col'>First pass</th></tr></thead>"
        f'<tbody>{"".join(rows)}</tbody></table></div>'
    )


def render_ops_page(
    runs_input: list[dict[str, Any]] | None,
    sources: list[dict[str, Any]] | None,
    *,
    prefix: str,
    site_url: str,
    cachebust: str,
    canonical: str,
    source_health: dict[str, Any] | None = None,
    day_pages: set[str] | None = None,
    entries_by_run: dict[str, list[dict[str, Any]]] | None = None,
    usage_by_run: dict[str, dict[str, Any]] | None = None,
) -> str:
    """Operations dashboard.

    Reads run records from `runs/**` (via content_model.collect_runs) and
    `sources/sources.json`. Renders KPI tiles, charts (inline SVG, no JS),
    per-run tables, sub-agent telemetry, verification breakdown. Every
    visualisation degrades gracefully when a (migrated, sparse) record is
    missing optional blocks · em-dash cells, never a crash.
    """
    all_runs = list(runs_input or [])
    day_pages = day_pages or set()
    entries_by_run = entries_by_run or {}
    # Dashboard structure:
    #   - Health KPIs + trend charts are GLOBAL — computed over every recorded
    #     run, not a 30-run slice (the operator asked for global stats).
    #   - The run-log table renders all runs (paginated client-side); it is
    #     ALSO the run selection surface — every row's Run cell is the run id
    #     linking to that run's detail page at /runs/<run-id>/.
    #   - The dashboard renders ONLY the latest run's detail panel inline;
    #     every other run's identical panel lives on its own page (the old
    #     in-page 30-panel selector was replaced by the per-run pages).
    #   - The fetch-density heatmap stays a compact recent window.
    all_desc = list(reversed(all_runs))          # newest first, ALL runs
    runs_desc = all_desc                          # KPIs + charts: global
    runs_asc = list(reversed(runs_desc))          # chronological, all runs
    heatmap_runs = all_desc[:16]                  # fetch-density (compact)

    daily_runs = [r for r in runs_desc if r.get("kind", "intel") not in ("weekly", "audit")]
    weekly_runs = [r for r in runs_desc if r.get("kind") == "weekly"]
    audit_runs = [r for r in runs_desc if r.get("kind") == "audit"]
    kind_split_label = f"{len(daily_runs)} intel" + (
        f" · {len(weekly_runs)} weekly (legacy)" if weekly_runs else ""
    ) + (
        f" · {len(audit_runs)} audit" if audit_runs else ""
    )
    today = datetime.now(timezone.utc).date()

    # ----- KPI computation --------------------------------------------------
    total_runs = len(all_runs)
    last_run = all_runs[-1] if all_runs else None
    last_run_date = last_run.get("date") if last_run else None
    days_since_last = -1
    if last_run_date and re.match(r"^\d{4}-\d{2}-\d{2}$", last_run_date):
        try:
            days_since_last = (today - datetime.strptime(last_run_date, "%Y-%m-%d").date()).days
        except ValueError:
            days_since_last = -1

    durations = [r.get("duration_seconds") or 0 for r in runs_desc if r.get("duration_seconds")]
    # The median, not the mean: early audit records carry multi-day wall-clock
    # from resumed sessions (2026-10-11: 198 h) and run records are immutable.
    _sd = sorted(durations)
    median_duration = (_sd[len(_sd) // 2] if len(_sd) % 2
                       else (_sd[len(_sd) // 2 - 1] + _sd[len(_sd) // 2]) / 2) if _sd else 0
    items_published = [r.get("entries_published") or 0 for r in runs_desc if r.get("entries_published") is not None]
    avg_items = sum(items_published) / len(items_published) if items_published else 0
    total_items = sum(items_published)
    total_updates = sum(r.get("entries_updated") or 0 for r in runs_desc)

    # Verification cleanliness: a brief "published clean" whenever the final
    # verifier verdict was CLEAN (residual == 0), whether that took one pass
    # or several remediation rounds. See _verification_clean_publish.
    clean_runs = sum(1 for r in runs_desc if _verification_clean_publish(r))
    rated_runs = sum(1 for r in runs_desc if r.get("verification_iterations") is not None)
    clean_rate = (clean_runs / rated_runs * 100) if rated_runs else None

    # Double-CLEAN gate (prompt v3.23+): every gated run's confirmation
    # standing, so the dashboard shows whether CLEAN publishes really carry
    # two models' agreement and how often the fail-opens fire.
    conf_by_run = {id(r): _verification_confirmation(r) for r in runs_desc}
    gated_runs = [r for r in runs_desc if conf_by_run[id(r)]["gated"]]
    gated_counts = Counter(conf_by_run[id(r)]["status"] for r in gated_runs)
    gated_confirmed = gated_counts.get("confirmed", 0)
    gated_fallopen = (gated_counts.get("waived", 0) + gated_counts.get("single", 0)
                      + gated_counts.get("same-model", 0))
    gated_residual = gated_counts.get("residual", 0)
    gated_fix_checked = gated_counts.get("fix-checked", 0)

    # Aggregate failure / stall counts across the window.
    total_failures = sum(len(r.get("fetch_failures") or []) for r in runs_desc)
    stalled_subagents = 0
    sub_agent_returns = 0
    for r in runs_desc:
        for a in (r.get("sub_agents") or {}).values():
            if not isinstance(a, dict):
                continue
            sub_agent_returns += 1
            if a.get("returned") is False:
                stalled_subagents += 1

    # Distinct models across main agent + sub-agents + verifiers — counted on
    # the canonical tag, excluding the "unknown" bucket (not a real model).
    distinct_models: set[str] = set()
    for r in runs_desc:
        c = _ops_model_label(r.get("model"), r.get("model_id"))
        if c != "unknown":
            distinct_models.add(c)
        for a in (r.get("sub_agents") or {}).values():
            if not isinstance(a, dict):
                continue
            c = _ops_model_label(a.get("model"), a.get("model_id"))
            if c != "unknown":
                distinct_models.add(c)
        for it in ((r.get("verification") or {}).get("iterations") or []):
            if isinstance(it, dict):
                c = _ops_model_label(it.get("model"), it.get("model_id"))
                if c != "unknown":
                    distinct_models.add(c)

    # ----- Sparkline series (chronological order) ---------------------------
    duration_series = [r.get("duration_seconds") or 0 for r in runs_asc]
    items_series = [r.get("entries_published") or 0 for r in runs_asc]
    failures_series = [len(r.get("fetch_failures") or []) for r in runs_asc]
    # Runs per calendar day (chronological) — the cadence chart. A flat
    # one-bar-per-run series would render as a solid wall; this shows the
    # actual multiple-fires-per-day rhythm.
    _rpd: dict[str, int] = {}
    for r in runs_asc:
        d = str(r.get("date") or "")[:10]
        if d:
            _rpd[d] = _rpd.get(d, 0) + 1
    runs_per_day_series = [float(v) for _, v in sorted(_rpd.items())]

    # Verification stacks: clean outcome (green) + remediation rounds (yellow)
    # + residuals (red). Green marks a clean publish regardless of how many
    # iterations it took; yellow shows the FIX rounds it actually needed
    # (NEEDS_FIXES iterations — not the raw iteration count, which since the
    # v3.23 double-CLEAN gate includes the other-model confirmation pass and
    # would paint every perfectly clean run yellow).
    verification_stacks: list[list[tuple[float, str]]] = []
    for r in runs_asc:
        clean = 1 if _verification_clean_publish(r) else 0
        needs = _verification_fix_rounds(r) or 0
        residuals = r.get("verification_residual_count") or 0
        verification_stacks.append([
            (clean, "var(--ok)"),
            (needs, "var(--warn)"),
            (residuals, "var(--crit)"),
        ])

    # ----- Model distribution (donut) --------------------------------------
    model_role_counts: dict[str, dict[str, int]] = {}  # model → {main, research, verify}
    palette: dict[str, str] = {}

    def _bump(role: str, model: Any, model_id: Any = None) -> None:
        # Canonicalise so all variants of a model fold into one slice, and fall
        # back to the canonical model_id when the friendly name is vague; the
        # "unknown" bucket is kept (it surfaces genuine identification gaps).
        canon = _ops_model_label(model, model_id)
        bucket = model_role_counts.setdefault(canon, {"main": 0, "research": 0, "verify": 0})
        bucket[role] += 1

    for r in runs_desc:
        _bump("main", r.get("model"), r.get("model_id"))
        for a in (r.get("sub_agents") or {}).values():
            if isinstance(a, dict):
                _bump("research", a.get("model"), a.get("model_id"))
        for it in ((r.get("verification") or {}).get("iterations") or []):
            if isinstance(it, dict):
                _bump("verify", it.get("model"), it.get("model_id"))

    donut_slices: list[tuple[str, float, str]] = []
    for name, roles in sorted(model_role_counts.items(), key=lambda kv: -sum(kv[1].values())):
        total = sum(roles.values())
        donut_slices.append((name, total, _ops_color_for_model(name, palette)))
    donut_html = _ops_svg_donut(donut_slices, size=130, label="Model distribution") if donut_slices else \
        '<p class="muted">No model data recorded yet.</p>'

    role_table_rows: list[str] = []
    for name, roles in sorted(model_role_counts.items(), key=lambda kv: -sum(kv[1].values())):
        colour = _ops_color_for_model(name, palette)
        total = sum(roles.values())
        role_table_rows.append(
            '<tr>'
            f'<td><span class="ops-legend__swatch" style="background:{colour}"></span> {_escape(name)}</td>'
            f'<td class="mono">{roles["main"]}</td>'
            f'<td class="mono">{roles["research"]}</td>'
            f'<td class="mono">{roles["verify"]}</td>'
            f'<td class="mono"><strong>{total}</strong></td>'
            '</tr>'
        )
    if role_table_rows:
        models_table_html = (
            '<table class="data ops-models-table">'
            '<thead><tr><th scope="col">Model</th><th scope="col">Main</th><th scope="col">Research</th><th scope="col">Verify</th><th scope="col">Total</th></tr></thead>'
            '<tbody>' + "".join(role_table_rows) + '</tbody></table>'
        )
    else:
        models_table_html = ""

    # ----- Sub-agent allocation heatmap ------------------------------------
    # The research agents by number. Helpers and truth passes have names of their own.
    sa_keys = sorted({k for r in heatmap_runs for k in (r.get("sub_agents") or {}) if re.fullmatch(r"[SW]\d+", str(k))},
                     key=lambda k: (k[0], int(k[1:])))
    heatmap_rows: list[tuple[str, list[tuple[float, str]]]] = []
    heatmap_asc = list(reversed(heatmap_runs))  # compact recent window, chronological
    for k in sa_keys:
        cells: list[tuple[float, str]] = []
        present = False
        for r in heatmap_asc:
            a = (r.get("sub_agents") or {}).get(k)
            if not isinstance(a, dict):
                cells.append((0.0, f"{r.get('date','?')} {k}: not in this run"))
                continue
            present = True
            if a.get("returned") is False:
                cells.append((0.0, f"{r.get('date','?')} {k}: stalled"))
                continue
            attempted = _ops_count_sources(a.get("sources_attempted"))
            used = _ops_count_sources(a.get("sources_used"))
            ratio = (used / attempted) if attempted else 0.0
            cells.append((ratio, f"{r.get('date','?')} {k}: {used}/{attempted} sources used, {a.get('items_returned', 0)} items"))
        if present:
            heatmap_rows.append((k, cells))
    heatmap_html = _ops_svg_heatmap(heatmap_rows, cell=14, gap=2, label="Sub-agent fetch density (used/attempted)") \
        if heatmap_rows else '<p class="muted">No sub-agent allocation recorded yet.</p>'

    # ----- Latest-run detail -------------------------------------------------
    # One line and the link: the run's own page carries the whole picture.
    latest_run = all_desc[0] if all_desc else None
    if latest_run is not None:
        latest_rid = str(latest_run.get("run_id") or "")
        ents = entries_by_run.get(latest_rid, [])
        n_new = sum(1 for e in ents if str(e.get("run_id") or "") == latest_rid)
        run_detail_html = (
            f'<p><a class="mono" href="{prefix}runs/{_escape(latest_rid)}/">{_escape(latest_rid)}</a>: '
            f'{_plural(n_new, "new finding")}, {len(ents) - n_new} updated, '
            f'{_escape(_ops_format_duration(latest_run.get("duration_seconds")))}.</p>')
    else:
        run_detail_html = '<p class="muted">No runs recorded yet.</p>'

    # The GLOBAL "Verification iterations" table was removed. Per-
    # iteration verdicts now live ONLY in a run's detail panel (the latest
    # inline here, every run on its /runs/<run-id>/ page), so the same
    # data is not presented twice.

    # ----- Run-log table (ALL runs, paginated client-side) -----------------
    # The history is the run selection surface: every row's Run cell is the
    # run id, linking to that run's detail page. No separate selector widget.
    runs_table_html = _ops_render_runs_table(all_desc, palette, prefix=prefix)

    # ----- Stale-active-sources MOVED TO /sources/ ----------------
    # The "Stale active sources" panel that previously lived here is now
    # rendered exclusively on /sources/ — alongside the source's
    # reliability, status, category tags, and lifecycle counters
    # (consecutive_quiet_periods, consecutive_fetch_failures). The Ops
    # dashboard no longer surfaces it at all (follow-up: the
    # placeholder block was confusing — the operator just wants it gone).

    # ----- KPI tiles --------------------------------------------------------
    last_run_label = _escape(last_run_date or "·")
    if days_since_last >= 0:
        last_run_label += f' <span class="muted ops-kpi__delta">{_plural(days_since_last, "day") + " ago" if days_since_last else "today"}</span>'
    clean_rate_str = f"{clean_rate:.0f}%" if clean_rate is not None else "·"
    clean_rate_sub = f"{clean_runs}/{rated_runs} clean publish" if rated_runs else "no telemetry yet"
    if gated_runs:
        clean_rate_sub += f" · {gated_confirmed} double-confirmed"
    if clean_rate is None:
        clean_rate_kind = "neutral"
    elif clean_rate >= 80:
        clean_rate_kind = "ok"
    elif clean_rate >= 50:
        clean_rate_kind = "warn"
    else:
        clean_rate_kind = "crit"
    distinct_models_str = str(len(distinct_models)) if distinct_models else "·"
    # the newest run's own models (main agent first), so the subtitle names
    # what runs today rather than the first three names of the alphabet
    latest_models: list[str] = []
    if runs_desc:
        r0 = runs_desc[0]
        pairs = [(r0.get("model"), r0.get("model_id"))]
        pairs += [(a.get("model"), a.get("model_id")) for a in (r0.get("sub_agents") or {}).values()
                  if isinstance(a, dict)]
        pairs += [(it.get("model"), it.get("model_id"))
                  for it in ((r0.get("verification") or {}).get("iterations") or []) if isinstance(it, dict)]
        for m, mid in pairs:
            c = _ops_model_label(m, mid)
            if c != "unknown" and c not in latest_models:
                latest_models.append(c)
    distinct_models_sub = (f"the latest run: {', '.join(latest_models)}" if latest_models
                           else "no model recorded")

    # Primary row — the operator's first look: freshness, verification quality,
    # sub-agent reliability. Each carries a status colour. Volume / cadence /
    # runtime KPIs sit in the smaller secondary grid below.
    primary_kpis = (
        '<div class="ops-kpi-row">'
        + _ops_kpi_tile("Last run", last_run_label,
                        sub=f"{kind_split_label}",
                        kind=("warn" if days_since_last > 1 else "ok"),
                        primary=True)
        + _ops_kpi_tile("Verification clean-rate", clean_rate_str, sub=clean_rate_sub,
                        kind=clean_rate_kind, primary=True,
                        chart=_ops_svg_stacked_bars(verification_stacks, width=160, height=30,
                                                      label="Verification verdicts"))
        + _ops_kpi_tile("Sub-agent stalls", str(stalled_subagents),
                        sub=f"out of {sub_agent_returns} sub-agent returns",
                        kind=("crit" if stalled_subagents > 0 else "ok"), primary=True)
        + _ops_kpi_tile("Fetch failures", str(total_failures),
                        sub=f"coverage gaps across {len(runs_desc)} runs",
                        kind=("warn" if total_failures > 0 else "ok"), primary=True,
                        chart=_ops_svg_bars(failures_series, width=160, height=30,
                                              color="var(--warn)",
                                              label="Fetch failures per run (chronological)"))
        + '</div>'
    )

    secondary_kpis = (
        '<div class="ops-kpi-grid">'
        + _ops_kpi_tile("Runs", str(min(total_runs, len(runs_desc))),
                        sub=kind_split_label,
                        chart=_ops_svg_bars(runs_per_day_series,
                                              width=140, height=28,
                                              color="var(--accent)", track="var(--bg)",
                                              label="Runs per day (chronological)"))
        + _ops_kpi_tile("Median duration",
                        _ops_format_duration(median_duration),
                        sub=f"min {_ops_format_duration(min(durations) if durations else 0)} · "
                            f"max {_ops_format_duration(max(durations) if durations else 0)}",
                        chart=_ops_svg_sparkline(duration_series, width=140, height=28,
                                                  stroke="var(--info)", fill=f"rgba({CHART_INFO_RGB},0.2)",
                                                  label="Run duration over time"))
        + _ops_kpi_tile("Findings published",
                        str(total_items),
                        sub=f"avg {avg_items:.1f} per run · {total_updates} updates",
                        chart=_ops_svg_bars(items_series, width=140, height=28,
                                              color="var(--ok)",
                                              label="Entries per run"))
        + _ops_kpi_tile(
            "Double-CLEAN gate",
            (f"{gated_confirmed}/{len(gated_runs)}" if gated_runs else "·"),
            sub=(
                (f"confirmed by two consecutive CLEAN passes · "
                 + (f"{gated_fix_checked} early exit with fixes re-read · " if gated_fix_checked else "")
                 + f"{gated_residual} residual publish · {gated_fallopen} fail-open")
                if gated_runs else "no v3.23+ runs yet (gate active from the next fire)"
            ),
            kind=("warn" if gated_fallopen else ("ok" if gated_runs else "neutral")),
        )
        + '</div>'
    )

    run_count_label = f"{len(all_desc)} run{'' if len(all_desc) == 1 else 's'}"
    source_health_html = _ops_render_source_health(source_health, prefix=prefix)
    body = f"""
<h1>Operations</h1>
<p class="subtitle">How the runs behind this site do: {run_count_label} so far.</p>
{_page_help("Every number comes from the run records and the source list of the repository. Nothing here is a finding about a threat.",
            f'A run id opens that run: what it published, what it left out and why, and what its checks found. The contract is in <a href="{prefix}about/docs/pipeline/">the pipeline data model</a>.')}

<nav class="ops-nav" aria-label="Dashboard sections">
  <span class="ops-nav__label">Jump to</span>
  <a href="#health">Health</a>
  <a href="#runlog">Run log</a>
  <a href="#cost">Cost</a>
  <a href="#latest">Latest run</a>
</nav>

<section class="ops-cluster" id="health">
  <h2 class="ops-cluster__head">Health</h2>
  {primary_kpis}
  {secondary_kpis}

  <div class="ops-subsection">
    <h3 class="ops-subhead">Source accessibility · needs attention</h3>
    {source_health_html}
  </div>

  <div class="ops-subsection">
    <h3 class="ops-subhead">Models in use <span class="muted" style="font-weight:400">· {distinct_models_str} distinct</span></h3>
    <p class="ops-subtitle">In {_escape(distinct_models_sub)}. An agent that did not name its model counts as unknown.</p>
    <div class="ops-models">
      <div class="ops-models__chart">{donut_html}</div>
      <div class="ops-models__table">{models_table_html}</div>
    </div>
  </div>

  <div class="ops-subsection">
    <h3 class="ops-subhead">Sub-agent fetch density <span class="muted" style="font-weight:400">· last {len(heatmap_runs)} runs</span></h3>
    <p class="ops-subtitle">One cell is one agent in one run: sources used out of sources tried. An empty cell means the agent did not run.</p>
    <div class="ops-heatmap-wrap">{heatmap_html}</div>
  </div>
</section>

<section class="ops-cluster" id="runlog" data-runs-base="{prefix}runs/">
  <h2 class="ops-cluster__head">Run log</h2>
  {runs_table_html}
</section>

<section class="ops-cluster" id="cost">
  <h2 class="ops-cluster__head">Cost</h2>
  <p class="ops-cluster__intro">Tokens per run as measured, newest first. Background: <a href="{_remap_repo_link('docs/measurements/2026-12-06-cost-review.md', prefix)}">the cost review</a>.</p>
  {render_ops_cost_table(runs_desc, usage_by_run or {}, prefix=prefix)}
</section>

<section class="ops-cluster" id="latest">
  <h2 class="ops-cluster__head">Latest run</h2>
  {run_detail_html}
</section>
"""
    return base_template(
        title=f"Operations · {SITE_NAME}",
        active_page="ops",
        description="Live agent telemetry: run cadence, durations, model split, sub-agent allocation, verification verdicts, fetch failures, source-rotation health.",
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Operations", canonical)]},
    )


def render_run_detail_page(
    run: dict[str, Any],
    palette: dict[str, str],
    *,
    run_entries: list[dict[str, Any]],
    day_pages: set[str],
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
) -> str:
    """/runs/<run-id>/ · one run record's complete picture on its own page:
    the same detail panel the Ops dashboard shows for the latest run
    (sub-agent telemetry, per-iteration verification verdicts + findings,
    sources changed, coverage gaps, bridge invocations) PLUS the run
    record's narrative body — the verification & coverage notes, where
    borderline drops and judged-not-relevant items are recorded. Linked
    from the live brief ordered by run and the ops run log, so a reader
    can check any day what a run dropped and why."""
    rid = str(run.get("run_id") or run.get("date") or "?")
    date = str(run.get("date") or "")
    kind = str(run.get("kind") or "intel")
    parts = _ops_run_panel_parts(
        run, palette, prefix=prefix, day_pages=day_pages, run_entries=run_entries,
    )
    day_link = f' <a href="{prefix}daily/{_escape(date)}/">All findings of that day</a>.' if date in day_pages else ""
    # The reader's order: what came out, what was left out and why, what
    # could not be read, then the numbers and the checks.
    body = f"""
<h1 class="mono">{_escape(rid)}</h1>
<p class="subtitle">{"The weekly audit" if kind == "audit" else "One research run"} of {_escape(date or "?")}: what it published, what it left out and why.{day_link}</p>
{parts["findings"]}
<section id="notes">
  <h2 class="section-head">What it left out, and why</h2>
  <div class="verif-body">{render_run_note(run, base_url=canonical, prefix=prefix)}</div>
</section>
{parts["gaps"]}
<section id="telemetry">
  <h2 class="section-head">Numbers and checks</h2>
  {parts["telemetry"]}
  {parts["detail"]}
</section>
"""
    return base_template(
        title=f"Run {rid} · {SITE_NAME}",
        active_page="ops",
        description=f"Run {rid}: what it published, what it left out and why, and what its checks found.",
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("Operations", site_url + "ops/"),
                            (rid, canonical)]},
    )


_SOURCES_CHANGE_BADGE = {
    "promoted": "ok", "recovered": "ok", "added": "ok",
    "demoted": "crit",
    "recategorised": "neutral", "url": "neutral",
    "reliability": "warn", "fetch_method": "warn",
    "status": "warn", "notes": "neutral", "edit": "neutral", "fetch-state": "neutral",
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
    if text in _SOURCES_CHANGE_BADGE:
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
# filled once per build after the product alias index exists. The reader's
# watch list (app.js / brief.js) matches on these as well as entities[].
_ENTRY_PRODUCT_KEYS: dict[str, list[str]] = {}


def entry_watch_keys(entry: dict[str, Any]) -> list[str]:
    """The keys a reader's watch list matches an entry on: its entities[],
    the product entities its affected_products[] resolve to, and its CVE
    ids (a CVE entity page's key is the CVE id). Carried as the cards'
    `data-entities` and, minus what entities[] already holds, as the
    briefbook entry's `product_keys`."""
    return _unique([*(entry.get("entities") or []),
                    *_ENTRY_PRODUCT_KEYS.get(str(entry.get("id") or ""), []),
                    *entry_cve_ids(entry)])


CVE_INDEX_TITLE_CHARS = 110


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


def _ops_pager_wrap(inner_html: str, *, pagesize: int = 10, size_select: bool = False) -> str:
    """Wrap a table (whose <tbody> carries `data-pager-rows`) in a client-side
    pager container (app.js `wireOpsPagers`). The control bar is hidden until JS
    reveals it, so the no-JS fallback is the full, unpaginated table. When
    `size_select` is set, a 10/35/50/100 rows-per-page <select> is offered."""
    size_html = ""
    if size_select:
        opts = "".join(
            f'<option value="{s}"{" selected" if s == pagesize else ""}>{s}</option>'
            for s in (10, 35, 50, 100)
        )
        size_html = ('<label class="ops-pager__size">Rows per page '
                     f'<select data-pager-size aria-label="Rows per page">{opts}</select></label>')
    bar = (
        '<div class="ops-pager__bar" data-pager-bar hidden>'
        f'{size_html}'
        '<div class="ops-pager__nav">'
        '<button type="button" class="ops-pager__btn" data-pager-prev>‹ Prev</button>'
        '<span class="ops-pager__status" data-pager-status></span>'
        '<button type="button" class="ops-pager__btn" data-pager-next>Next ›</button>'
        '</div></div>'
    )
    return f'<div class="ops-pager" data-ops-pager data-pagesize="{pagesize}">{bar}{inner_html}</div>'


def _ops_render_run_sources_changed(run: dict[str, Any], *, prefix: str) -> str:
    """the `sources_changed[]` edits a SINGLE run made to
    sources/sources.json, rendered as a table of what moved (promotions,
    demotions, new candidates, and fetch-method / category / reliability / url
    corrections). Lives inside the per-run detail panel so the run-detail
    selector shows each run's source-list edits, not just the latest's."""
    sc = [c for c in (run.get("sources_changed") or []) if isinstance(c, dict)]
    if not sc:
        body = '<p class="muted">No source-list edits recorded for this run.</p>'
    else:
        kinds = [_source_change_kind(c.get("change")) for c in sc]
        counts = Counter(kinds)
        summary = " · ".join(f"{n} {k}" for k, n in counts.most_common())
        edits = [c for c, k in zip(sc, kinds) if k != "fetch-state"]
        bookkeeping = sorted({str(c.get("id", "?")) for c, k in zip(sc, kinds) if k == "fetch-state"})
        # the kind tally only beside a table: alone it repeats the bookkeeping line
        parts = [f'<p class="muted ops-latest__failures-help">{_escape(summary)}.</p>'] if edits else []
        if edits:
            rows = "".join(
                f'<tr><td class="mono">{_source_ref(str(c.get("id", "?")), prefix=prefix)}</td>'
                f'<td><span class="ops-pill ops-pill--{_SOURCES_CHANGE_BADGE.get(k, "neutral")}">{_escape(k)}</span></td>'
                + (f'<td class="mono muted">{_escape(str(c.get("from") or "·"))} → {_escape(str(c.get("to") or "·"))}</td>'
                   if c.get("from") or c.get("to") else '<td class="mono muted">·</td>')
                + f'<td class="muted">{_escape(" · ".join(x for x in (str(c.get("change") or "").strip(), str(c.get("reason") or "").strip()) if x and x.lower() != k))}</td></tr>'
                for c, k in ((c, _source_change_kind(c.get("change"))) for c in edits)
            )
            table = (
                '<div class="data-wrap"><table class="data">'
                '<thead><tr><th scope="col">Source</th><th scope="col">Change</th><th scope="col">From → To</th><th scope="col">What and why</th></tr></thead>'
                f'<tbody data-pager-rows>{rows}</tbody></table></div>'
            )
            parts.append(_ops_pager_wrap(table, pagesize=10, size_select=False))
        if bookkeeping:
            links = ", ".join(_source_ref(i, prefix=prefix) for i in bookkeeping)
            parts.append(
                f'<p class="muted ops-latest__failures-help">Fetch-state bookkeeping only '
                f'(last successful fetch, quiet and failure counters) on {len(bookkeeping)} '
                f'source{"s" if len(bookkeeping) != 1 else ""}: {links}.</p>')
        body = "".join(parts)
    return (
        '<div class="ops-latest__failures">'
        '<h3 class="ops-mini-head">Sources changed (this run)</h3>'
        '<p class="muted ops-latest__failures-help">Edits this run made to <code>sources/sources.json</code> · '
        'promotions, demotions, new candidates, and fetch-method / category / reliability / url corrections '
        '(the run record&#39;s <code>sources_changed[]</code>). Paginated; 10 per page.</p>'
        f'{body}</div>'
    )


_SOURCE_STATUS_KIND = {"active": "ok", "candidate": "neutral", "demoted": "crit"}


def _ops_render_source_health(source_health: dict[str, Any] | None, *, prefix: str = "") -> str:
    """surface ONLY the unsolved accessibility problems from
    `state/source_health.json` (written by tools/source_health.py, which probes
    EVERY source with the bridge's UA and exercises the api/bridge recipes).

    The panel floats only sources whose derived `action` is not `none` · i.e.
    sources that need a dedicated bridge fetcher (browser UA refused, not yet on
    the bridge) or need demotion (dead/erroring, or an already-implemented
    bridge recipe now failing). It deliberately does NOT list healthy sources,
    already-demoted sources, or sources already served by a working bridge —
    those are handled, not problems."""
    if not isinstance(source_health, dict) or not source_health:
        return (
            '<div class="empty"><p>No <code>state/source_health.json</code> snapshot yet.</p>'
            '<p class="muted">Written by <code>tools/source_health.py</code> (run at the end of every '
            'routine + a scheduled GitHub Action) · a periodic accessibility probe of every source that '
            'also verifies the api/bridge recipes still work.</p></div>'
        )
    latest = source_health.get("latest") or {}
    fetched_at = source_health.get("last_updated", "?")
    total = len(latest)
    flagged = [r for r in latest.values()
               if isinstance(r, dict) and r.get("action") not in (None, "", "none")]
    intro = (
        f'<p class="ops-subtitle">Periodic probe of all <strong>{total}</strong> sources · snapshot '
        f'<span class="mono">{_escape(str(fetched_at))}</span>. Every source is read through its '
        f'own recipe and judged twice: <strong>reachable</strong> via the configured fetch method, '
        f'and <strong>working</strong> · readable content (not a challenge or JS shell), security-'
        f'relevant, with a recently dated item. Only <strong>unsolved problems</strong> are '
        f'listed below · healthy sources and already-demoted sources are omitted.</p>'
    )
    # v4.18: sources whose working reader is the agent-side WebFetch tool. The
    # probe runs inside the container these hosts wall out, so it cannot judge
    # their content; they are handled, not problems, and listed for visibility.
    webfetch_only = sorted(str(r.get("id", "?")) for r in latest.values()
                           if isinstance(r, dict) and r.get("content_verdict") == "webfetch-only")
    if webfetch_only:
        intro += (
            f'<p class="muted">Read only through the agent-side <code>WebFetch</code> tool '
            f'({len(webfetch_only)}): '
            + ", ".join(_source_ref(i, prefix=prefix) for i in webfetch_only)
            + '. This container cannot read these hosts, so the probe cannot judge their content; '
              'the research sub-agents and the audit verify them with WebFetch.</p>'
        )
    if not flagged:
        if webfetch_only:
            return (
                intro
                + '<p class="ops-pill ops-pill--ok ops-pill--wrap">✓ All '
                + f'{total} sources working · {total - len(webfetch_only)} verified by this probe, '
                + f'{len(webfetch_only)} through WebFetch · nothing needs a bridge, a recipe fix '
                + 'or demotion.</p>'
            )
        return (
            intro
            + '<p class="ops-pill ops-pill--ok ops-pill--wrap">✓ All '
            + f'{total} sources reachable and returning relevant, current content · nothing needs '
            + 'a bridge, a recipe fix or demotion.</p>'
        )

    def _group(rows_data: list[dict[str, Any]], heading: str, help_txt: str) -> str:
        if not rows_data:
            return ""
        rows = "".join(
            f'<tr>'
            f'<td class="mono">{_source_ref(str(r.get("id", "?")), prefix=prefix)}</td>'
            f'<td><span class="ops-pill ops-pill--{_SOURCE_STATUS_KIND.get(r.get("status"), "neutral")}">'
            f'{_escape(r.get("status") or "?")}</span></td>'
            f'<td class="mono muted">{_escape(r.get("fetch_method") or "·")}</td>'
            f'<td class="mono muted">{_escape(r.get("class") or "?")}'
            f'{(" " + str(r.get("status_code"))) if r.get("status_code") else ""}</td>'
            f'<td class="muted">{_escape(r.get("action_reason") or "")}'
            f'{_ops_content_evidence(r)}</td>'
            f'</tr>'
            for r in sorted(rows_data, key=lambda x: x.get("id", ""))
        )
        return (
            f'<h4 class="ops-mini-head" style="margin-top:1rem">{heading} '
            f'<span class="ops-pill ops-pill--crit">{len(rows_data)}</span></h4>'
            f'<p class="muted ops-latest__failures-help">{help_txt}</p>'
            '<div class="data-wrap"><table class="data">'
            '<thead><tr><th scope="col">Source</th><th scope="col">Status</th><th scope="col">Method</th><th scope="col">Probe</th><th scope="col">What to do</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>'
        )

    needs_bridge = [r for r in flagged if r.get("action") == "needs-bridge"]
    needs_demote = [r for r in flagged if r.get("action") == "needs-demote"]
    needs_content = [r for r in flagged if r.get("action") == "needs-content-fix"]
    stale = [r for r in flagged if r.get("action") == "stale-content"]
    other = [r for r in flagged if r.get("action") not in (
        "needs-bridge", "needs-demote", "needs-content-fix", "stale-content")]
    return (
        intro
        + _group(needs_bridge, "Needs a dedicated bridge fetcher (or demotion)",
                 "A browser-grade UA is refused on these, but they are not yet routed through "
                 "<code>tools/fetch_source.py</code>. Build a dedicated bridge recipe · or demote if "
                 "even the bridge can't reach them.")
        + _group(needs_demote, "Failing · fix the recipe or demote",
                 "Dead / erroring sources, or sources whose already-implemented "
                 "<code>api</code>/<code>bridge</code> recipe is now failing. Update the URL/recipe, or demote.")
        + _group(needs_content, "Reachable, but not returning usable content",
                 "The recipe answers, yet what it returns is a challenge or JS shell, nothing at all, "
                 "or a page with no security content. Fix the URL, feed or recipe.")
        + _group(stale, "Returning content, but nothing recent",
                 "Readable and relevant, yet the newest dated item is older than the source's "
                 "staleness limit. A dark source, a listing URL that stopped showing new posts, or a "
                 "low-cadence publisher that needs its own <code>max_staleness_days</code>.")
        + _group(other, "Review", "Unexpected probe outcome · inspect.")
    )


def _ops_content_evidence(r: dict[str, Any]) -> str:
    """One muted line under a flagged source's reason: what its content read
    actually returned (verdict, text volume, newest dated item)."""
    verdict = r.get("content_verdict")
    if not verdict:
        return ""
    bits = [f"content: {verdict}"]
    if isinstance(r.get("content_alnum"), int):
        bits.append(f"{r['content_alnum']:,} chars")
    if r.get("newest_item"):
        age = r.get("newest_item_age_days")
        bits.append(f"newest {r['newest_item']}" + (f" ({age} d)" if isinstance(age, int) else ""))
    return f'<br><span class="mono muted">{_escape(" · ".join(bits))}</span>'


def _ops_kpi_tile(label: str, value: str, *, sub: str = "", kind: str = "neutral",
                   chart: str = "", primary: bool = False) -> str:
    """One KPI tile. `value` may contain HTML (e.g. embedded muted span).

    `primary=True` marks a prominent tile for the Health cluster's top row
    (larger value, more padding via the `.ops-kpi--primary` modifier)."""
    sub_html = f'<div class="ops-kpi__sub">{_escape(sub)}</div>' if sub else ""
    chart_html = f'<div class="ops-kpi__chart">{chart}</div>' if chart else ""
    primary_cls = " ops-kpi--primary" if primary else ""
    return (
        f'<div class="ops-kpi ops-kpi--{kind}{primary_cls}">'
        f'<div class="ops-kpi__label">{_escape(label)}</div>'
        f'<div class="ops-kpi__value">{value}</div>'
        f'{sub_html}'
        f'{chart_html}'
        f'</div>'
    )


# error-class → CSS-modifier mapping for the rich fetch_failures table.
_FETCH_FAILURE_CLASS_KIND: dict[str, str] = {
    "transport-403": "warn",
    "transport-429": "warn",
    "transport-5xx": "crit",
    "transport-tls": "crit",
    "transport-dns": "crit",
    "transport-timeout": "warn",
    "spa-empty-body": "warn",
    "paywall": "warn",
    "robots-blocked": "warn",
    "geo-blocked": "warn",
    "rate-limited": "warn",
    "other": "neutral",
}


def _ops_render_fetch_failures(failures: list[dict[str, Any]], *, prefix: str) -> str:
    """render the (now-strict) fetch_failures shape as a "Coverage
    gaps" table. Each row is a source the brief needed but couldn't get
    via any recipe (bridge / corroborating alternate publisher), so the row's
    intrinsic meaning is "operator should look at this · content was
    missing." Earlier versions of this table doubled as a bridge-use log;
    those were split out into `bridge_uses[]` (rendered separately).

    Soft-signal handling: a record with `covered_anyway: true` survived
    in the data only because an older sub-agent prompt logged a recovered
    fetch here · the agent prompts tell sub-agents not to do this, but the table
    still tolerates such records and tags them yellow ("recovered · does
    not belong here") so the operator can quickly
    distinguish current-shape from drift.
    """
    if not failures:
        return (
            '<p class="muted">No coverage gaps in this run · every source '
            'the brief needed returned usable content via its documented '
            'recipe.</p>'
        )

    rows: list[str] = []
    for f in failures:
        if not isinstance(f, dict):
            rows.append('<tr><td colspan="5" class="muted">malformed entry (not a dict)</td></tr>')
            continue
        sid = f.get("id") or "?"
        is_legacy = "url_tried" not in f and "attempted_methods" not in f
        url_tried = f.get("url_tried") or ""
        fetch_method = f.get("fetch_method") or ""
        status_code = f.get("status_code", f.get("code", f.get("status", "")))
        error_class = f.get("error_class") or ("legacy-shape" if is_legacy else "other")
        error_message = f.get("error_message") or f.get("note") or ""
        attempted = f.get("attempted_methods") or []
        mitigation = f.get("mitigation_applied") or ""
        covered_anyway = f.get("covered_anyway")
        kind = _FETCH_FAILURE_CLASS_KIND.get(error_class, "warn" if is_legacy else "neutral")

        # yellow soft-signal flag when a recovered fetch is logged
        # here against the new (stricter) schema rule.
        soft_signal = (covered_anyway is True) and not is_legacy

        method_chain_html = ""
        if attempted:
            method_chain_html = " → ".join(
                f'<span class="ops-pill ops-pill--{("ok" if m.startswith("bridge:") else "warn")}">{_escape(m)}</span>'
                for m in attempted if isinstance(m, str)
            )
        elif fetch_method:
            method_chain_html = f'<span class="ops-pill ops-pill--neutral">{_escape(fetch_method)}</span>'
        else:
            method_chain_html = '<span class="muted mono">–</span>'

        url_html = (
            f'<a class="mono" href="{_escape(_safe_url(url_tried))}" target="_blank" rel="noopener noreferrer">{_escape(url_tried[:80])}</a>'
            if url_tried.startswith(("http://", "https://"))
            else f'<span class="mono muted">{_escape(url_tried[:80] or "·")}</span>'
        )
        mitigation_html = (
            f'<span class="ops-prose" title="{_escape(mitigation)}">{_escape(_clip_words(mitigation, 220))}</span>'
            if mitigation else '<span class="muted">none</span>'
        )

        # Source cell — with the soft-signal badge when applicable.
        sid_extra = ""
        if is_legacy:
            sid_extra = '<div class="muted" style="font-size:var(--fs-12)">legacy shape · needs detail</div>'
        elif soft_signal:
            sid_extra = (
                '<div class="muted" style="font-size:var(--fs-12);color:var(--warn)">'
                'covered via alternate · should NOT be in this list'
                '</div>'
            )

        row_class = ' class="ops-coverage-gaps__row--soft"' if soft_signal else ""
        rows.append(
            f'<tr{row_class}>'
            f'<td>{_source_ref(sid, prefix=prefix, inner_html=f"<strong>{_escape(sid)}</strong>", cls="mono")}'
            + sid_extra
            + '</td>'
            f'<td>{url_html}</td>'
            f'<td>{method_chain_html}</td>'
            f'<td>{_ops_pill(str(status_code) if status_code != "" else "·", kind=kind)}'
            + (f' <span class="muted mono">{_escape(error_class)}</span>' if error_class != "other" else '')
            + (f'<div class="muted" style="font-size:var(--fs-12);margin-top:0.15rem">{_escape(_clip_words(error_message, 220))}</div>' if error_message else '')
            + '</td>'
            f'<td>{mitigation_html}</td>'
            '</tr>'
        )
    return (
        '<div class="data-wrap"><table class="data ops-fetch-failures ops-coverage-gaps">'
        '<thead><tr>'
        '<th scope="col">Source (uncovered)</th><th scope="col">URL tried</th><th scope="col">Method chain</th>'
        '<th scope="col">Status / class</th><th scope="col">What the agent did instead</th>'
        '</tr></thead>'
        '<tbody>' + "".join(rows) + '</tbody></table></div>'
    )


def _ops_render_bridge_uses(uses: list[dict[str, Any]] | None) -> str:
    """render the optional bridge_uses[] telemetry as a compact
    counter strip. Each entry is `{id, method, outcome}` from a sub-agent's
    `## Bridge uses` section. Outcomes are grouped (ok / empty-feed /
    item-not-found / other) so the operator sees bridge effectiveness at
    a glance without the "is this a failure?" ambiguity that polluted the
    legacy fetch_failures table.
    """
    if not uses:
        return ""

    from collections import Counter
    by_outcome: Counter[str] = Counter()
    by_method: Counter[str] = Counter()
    for u in uses:
        if not isinstance(u, dict):
            continue
        by_outcome[u.get("outcome") or "unknown"] += 1
        m = u.get("method") or ""
        # Drop the source-id from bridge:url; group by subcommand only.
        by_method[m.split(":", 1)[0] + (":" + m.split(":", 1)[1].split(" ", 1)[0] if ":" in m else "")] += 1

    total = sum(by_outcome.values())
    if total == 0:
        return ""

    outcome_chips = []
    for outcome, label, kind in (
        ("ok",             "ok",             "ok"),
        ("empty-feed",     "empty feed",     "neutral"),
        ("item-not-found", "item not found", "warn"),
    ):
        n = by_outcome.get(outcome, 0)
        if n:
            outcome_chips.append(
                f'<span class="ops-pill ops-pill--{kind}"><span class="mono">{n}</span> {_escape(label)}</span>'
            )
    other = total - sum(by_outcome.get(k, 0) for k in ("ok", "empty-feed", "item-not-found"))
    if other:
        outcome_chips.append(
            f'<span class="ops-pill ops-pill--neutral"><span class="mono">{other}</span> other</span>'
        )

    method_lines = [
        f'<li><span class="mono">{_escape(method)}</span> <span class="muted">×{count}</span></li>'
        for method, count in by_method.most_common(8)
    ]

    return (
        '<div class="ops-bridge-uses">'
        '<h3 class="ops-mini-head">Bridge invocations (this run)</h3>'
        f'<p class="muted">{total} bridge call{"s" if total != 1 else ""} this run · '
        'these are <em>successful</em> bridge fetches (separate from "Coverage gaps" above).</p>'
        f'<div class="ops-bridge-uses__chips">{"".join(outcome_chips)}</div>'
        f'<ul class="ops-bridge-uses__methods">{"".join(method_lines)}</ul>'
        '</div>'
    )


_F_CODE_LABEL: dict[str, str] = {
    "F1": "broken-url", "F2": "generic-url", "F3": "claim-not-supported",
    "F4": "hallucinated-fact", "F5": "missing-citation",
    "F6": "strengthen-primary-source", "F7": "drop",
    "F8": "needs-more-research", "F9": "surface-contradiction",
    "F10": "missed-angle", "F11": "editorial-advisory",
    "F12": "single-source-flag-missing",
}


def _ops_render_verification_iterations(
    iters: list[Any], *,
    legacy_count: int | None,
    legacy_residual: int | None,
    confirmation: dict[str, Any] | None = None,
    dropped: int | None = None,
) -> tuple[str, str]:
    """return (chips_html, findings_html) instead of one combined
    string. The chips_html is the compact iteration timeline that fits in
    the 2-column "Verification" panel slot; the findings_html is a stack
    of per-iteration finding tables intended to be rendered in a
    full-width block beneath the latest-run card, like the Coverage Gaps
    table already gets full-width treatment.

    Previously only the FINAL iteration's findings rendered (the
    cap-breach signal). The dashboard renders every iteration's `findings[]`
    that is non-empty so the operator can walk the verifier's full
    debugging trail · what did iter-1 flag, what did the main agent fix,
    what did iter-2 then flag, etc.

    The chip row remains the at-a-glance roll-up; the per-iteration
    tables are the debug surface.
    """
    if not iters:
        if legacy_count is not None:
            chip = (
                f'<p class="muted">{legacy_count} iteration{"s" if (legacy_count or 0) != 1 else ""} · '
                f'{legacy_residual or 0} residual{"s" if (legacy_residual or 0) != 1 else ""} '
                '(legacy scalar · per-iteration breakdown not recorded)</p>'
            )
            return chip, ""
        return '<p class="muted">No verification telemetry recorded.</p>', ""

    # ── Chip row (compact roll-up) ────────────────────────────────────
    # A leading summary chip states the run's standing under the v3.23
    # double-CLEAN publish gate; the per-iteration chips follow.
    chip_blocks: list[str] = []
    conf = confirmation or {}
    status = conf.get("status")
    if status == "confirmed":
        ma, mb = conf.get("models") or ("?", "?")
        pair = f"{_escape(ma)} ×2" if ma == mb else f"{_escape(ma)} + {_escape(mb)}"
        chip_blocks.append(
            f'<span class="ops-pill ops-pill--ok" title="double-CLEAN publish gate '
            f'(v3.23+): the final two iterations returned CLEAN in independent passes">'
            f'✓ double-CLEAN · {pair}</span>'
        )
    elif status == "same-model":
        chip_blocks.append(
            '<span class="ops-pill ops-pill--warn" title="the final two iterations '
            'returned CLEAN but ran the same verifier; legitimate only as a recorded '
            'spawn-failure exception">double-CLEAN · same model</span>'
        )
    elif status == "fix-checked":
        chip_blocks.append(
            '<span class="ops-pill ops-pill--ok" title="low-residual early exit (decision '
            'rule 5): the final fix-check pass re-read every fix and returned CLEAN">'
            '✓ early exit · fixes re-read</span>'
        )
    elif status == "waived":
        waiver = (conf.get("waiver") or "")[:80]
        chip_blocks.append(
            f'<span class="ops-pill ops-pill--warn" title="published on a single CLEAN '
            f'under a recorded fail-open">unconfirmed CLEAN · waived: {_escape(waiver)}</span>'
        )
    elif status == "single" and conf.get("gated"):
        chip_blocks.append(
            '<span class="ops-pill ops-pill--warn" title="v3.23+ run published on a '
            'single CLEAN with no confirmation pass and no recorded waiver: '
            'check_run flags this pre-commit">unconfirmed CLEAN</span>'
        )
    for it in iters:
        if not isinstance(it, dict):
            continue
        verdict = it.get("verdict", "?")
        kind = "ok" if verdict == "CLEAN" else "warn"
        n = it.get("n", "?")
        model = it.get("model", "unknown")
        t = it.get("truth", 0)
        e = it.get("editorial", 0)
        a = it.get("advisory", 0)
        chip_blocks.append(
            f'<span class="ops-pill ops-pill--{kind}">'
            f'#{_escape(str(n))} {_escape(verdict)} '
            f'<span class="muted">· {_escape(model)} · t={t} e={e} a={a}</span>'
            '</span>'
        )
    chips_html = '<div class="ops-chip-row">' + " ".join(chip_blocks) + '</div>'
    if isinstance(dropped, int) and dropped > 0:
        chips_html += (
            f'<p class="muted">{dropped} entr{"y" if dropped == 1 else "ies"} '
            'dropped by verification this run (recorded in the verification &amp; '
            'coverage notes).</p>'
        )

    # ── Per-iteration findings tables (full-width, stacked) ───────────
    final_idx = len(iters) - 1

    def _render_one_iter_table(it: dict[str, Any], iter_idx: int) -> str:
        """Render the findings table for one iteration; return '' when
        the iteration has no findings[] or only empty entries."""
        findings = it.get("findings") or []
        # Filter out non-dict garbage early.
        findings = [fd for fd in findings if isinstance(fd, dict)]
        if not findings:
            return ""

        # Most records name no item, and an empty column costs a phone a line per row.
        has_item = any(fd.get("item") or fd.get("url_or_quote") for fd in findings)
        n = it.get("n", "?")
        verdict = (it.get("verdict") or "").upper() or "?"
        verdict_kind = "ok" if verdict == "CLEAN" else "warn"
        model = _ops_model_label(it.get("model"), it.get("model_id"))
        t_count = it.get("truth", 0)
        e_count = it.get("editorial", 0)
        a_count = it.get("advisory", 0)
        dur = _ops_format_duration(it.get("duration_seconds"))
        is_final = iter_idx == final_idx
        cap_breach_badge = (" " + _ops_final_needs_fixes_pill(it)
                            if is_final and verdict == "NEEDS_FIXES" else "")

        f_rows: list[str] = []
        for fd in findings:
            code = fd.get("code") or "?"
            category = fd.get("category") or _F_CODE_LABEL.get(code, "?")
            section = fd.get("section") or "·"
            item = _clip_words(fd.get("item") or "", 80)
            url_or_quote = fd.get("url_or_quote") or ""
            summary = _clip_words(fd.get("summary") or "", 240)
            rem = _clip_words(fd.get("remediation_applied") or "", 220)
            outcome = (fd.get("remediation_outcome") or "")
            outcome_kind = {
                "fixed-clean": "ok", "fixed-degraded": "warn",
                "dropped-item": "neutral", "deferred": "warn",
                "residual-at-cap": "crit",
            }.get(outcome, "neutral")
            url_html = (
                f'<a href="{_escape(_safe_url(url_or_quote))}" target="_blank" rel="noopener noreferrer">{_escape(urllib.parse.urlsplit(url_or_quote).netloc or "source")}</a>'
                if url_or_quote.startswith(("http://", "https://"))
                else f'<span class="muted">{_escape(_clip_words(url_or_quote, 120))}</span>' if url_or_quote else ''
            )
            f_rows.append(
                '<tr>'
                f'<td><strong>{_escape(code)}</strong> <span class="muted">{_escape(category)}</span></td>'
                f'<td><span class="e-tag">{_escape(section)}</span></td>'
                + (f'<td>{_escape(item)} {url_html}</td>' if has_item else "") +
                f'<td class="st-main">{_escape(summary)}</td>'
                f'<td data-l="Fix">{_escape(rem) or "·"}{(" " + _ops_pill(outcome, kind=outcome_kind)) if outcome else ""}</td>'
                '</tr>'
            )

        # Heading line: iteration number, verdict pill, counts, model, duration.
        heading = (
            f'<summary>Pass {_escape(str(n))} '
            f'<span class="ops-pill ops-pill--{verdict_kind}">{_escape(verdict)}</span>'
            f'{cap_breach_badge}'
            f' <span class="muted">· {len(findings)} finding{"s" if len(findings) != 1 else ""} '
            f'({t_count} on facts, {e_count} on wording, {a_count} advice)'
            f' · {_escape(model)}{f" · {_escape(dur)}" if dur else ""}'
            '</span></summary>'
        )
        return (
            '<details class="fold ops-iter">'
            + heading
            + '<div class="data-wrap"><table class="data stack stack--phone ops-iter__table">'
            '<thead><tr><th scope="col">Rule</th><th scope="col">Section</th>'
            + ('<th scope="col">Item</th>' if has_item else "")
            + '<th scope="col">What the check found</th><th scope="col">Fix</th></tr></thead>'
            f'<tbody>{"".join(f_rows)}</tbody></table></div>'
            '</details>'
        )

    iter_tables: list[str] = []
    has_any_findings = False
    cap_breach_iter = None
    for idx, it in enumerate(iters):
        if not isinstance(it, dict):
            continue
        table = _render_one_iter_table(it, idx)
        if table:
            iter_tables.append(table)
            has_any_findings = True
        if idx == final_idx and (it.get("verdict") or "").upper() == "NEEDS_FIXES":
            cap_breach_iter = it

    # If the final iteration was a NEEDS_FIXES cap-breach but recorded no
    # findings[], note that explicitly — the operator still needs to see
    # the cap-breach signal even when the verifier's findings array is
    # empty (legacy contract).
    cap_breach_note = ""
    if cap_breach_iter is not None and not (cap_breach_iter.get("findings") or []):
        n = cap_breach_iter.get("n", "?")
        cap_breach_note = (
            '<div class="ops-iter ops-iter--no-detail">'
            f'<h4 class="ops-iter__head">Iteration <span class="mono">#{_escape(str(n))}</span> '
            f'{_ops_final_needs_fixes_pill(cap_breach_iter)}</h4>'
            '<p class="muted">The final NEEDS_FIXES iteration recorded no per-finding detail. '
            'The dashboard cannot show WHAT the verifier flagged. '
            'See <code>.claude/agents/cti-verification.md</code> § Findings summary for the contract.</p>'
            '</div>'
        )

    findings_html = ""
    if has_any_findings or cap_breach_note:
        findings_html = (
            '<div class="ops-latest__verification">'
            f'<h3 class="ops-mini-head">What each check found</h3>'
            + "".join(iter_tables)
            + cap_breach_note
            + '</div>'
        )

    return chips_html, findings_html


# (the run-detail <select> and its _ops_run_picker_label were removed:
#  run selection is the Run log table itself — each row's run id links to
#  /runs/<run-id>/.)


def _ops_run_panel_parts(run: dict[str, Any], palette: dict[str, str], *,
                                   prefix: str,
                                   day_pages: set[str] | None = None,
                                   run_entries: list[dict[str, Any]] | None = None) -> dict[str, str]:
    """The parts of a run page: `findings` (published and updated), `gaps`
    (sources it could not read), `telemetry` (models, sub-agents, verifier
    roll-up) and `detail` (source edits, bridge calls, each check's findings)."""
    date = run.get("date") or "?"
    rid = str(run.get("run_id") or date)
    kind = run.get("kind", "intel")
    day_pages = day_pages or set()
    main_id = run.get("model_id") or ""
    main_name = _ops_model_label(run.get("model"), main_id)
    main_colour = _ops_color_for_model(main_name, palette)
    pv = (run.get("prompt_version") or "?").lstrip("v")
    duration = _ops_format_duration(run.get("duration_seconds"))
    items_pub = run.get("entries_published")
    items_pub_str = str(items_pub) if items_pub is not None else "·"
    items_upd = run.get("entries_updated")
    items_upd_str = str(items_upd) if items_upd is not None else "·"
    deep_dive = run.get("deep_dive") or "·"
    deep_dive_html = (
        f'<a href="{prefix}entries/{_escape(deep_dive)}/">{_escape(deep_dive)}</a>'
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}/[a-z0-9-]+", str(deep_dive)) else _escape(deep_dive)
    )
    failures = run.get("fetch_failures") or []

    # Sub-agent cards. Base slots per kind + any extra recorded keys
    # (the conditional S5 closed-source intake agent; W3 on legacy weekly
    # records). Audit runs have
    # no fixed slots — their retrospective passes carry ad-hoc keys, so only
    # the recorded ones render (no synthetic "absent" S1–S4 cards).
    if kind == "weekly":
        base_keys: tuple[str, ...] = ("W1", "W2")
    elif kind == "audit":
        base_keys = ()
    else:
        base_keys = ("S1", "S2", "S3", "S4")
    recorded = run.get("sub_agents") or {}
    extra_keys = tuple(k for k in sorted(recorded) if k not in base_keys)
    sa_cards: list[str] = []
    for k in base_keys + extra_keys:
        a = recorded.get(k) or {}
        sa_cards.append(_ops_render_subagent_card(k, a, palette))
    sa_grid = (
        f'<div class="ops-sa-grid">{"".join(sa_cards)}</div>'
        if sa_cards else
        '<p class="muted">No sub-agent passes recorded for this run '
        '(stood-down fire or pre-Phase-1 abort).</p>'
    )

    # Entries this run published (links to permalinks) + entries it UPDATED
    # (a changelog record carrying this run's id) — visually distinct rows.
    rid_here = str(run.get("run_id") or "")
    entries_block = ""
    if run_entries:
        def _row(e: dict[str, Any]) -> str:
            recs = [r for r in (e.get("updates") or [])
                    if isinstance(r, dict) and str(r.get("run_id") or "") == rid_here]
            is_new = str(e.get("run_id") or "") == rid_here
            pill = ""
            if recs and not is_new:
                rtype = str(recs[-1].get("type") or "update")
                pill = (f' <span class="ops-pill ops-pill--warn" title="{_escape(_fmt_long_stamp(recs[-1].get("at")))}">'
                        f'{_escape(_update_type_label(rtype).lower())}</span>')
            elif recs:
                pill = ' <span class="ops-pill ops-pill--neutral">new + updated</span>'
            return (
                f'<li class="{"ops-entry--updated" if (recs and not is_new) else "ops-entry--new"}">'
                f'<a class="e-title" href="{prefix}entries/{_escape(e["id"])}/">{_escape(_entry_name(e))}</a>'
                f'<span class="e-meta"><span>{_escape(_pri_of(e).capitalize())}</span><span>{_escape(_words(e.get("kind") or "").lower())}</span>'
                f'{pill}</span></li>'
            )
        lis = "".join(_row(e) for e in sorted(run_entries, key=lambda e: (
            str(e.get("run_id") or "") != rid_here, PRIORITY_RANK.get(_pri_of(e), 9))))
        n_new = sum(1 for e in run_entries if str(e.get("run_id") or "") == rid_here)
        n_upd = len(run_entries) - n_new
        head = f"{_plural(n_new, 'new finding')}" + (f", {n_upd} updated" if n_upd else "")
        entries_block = (
            f'<h2 class="section-head">{_escape(head)}</h2>'
            f'<ul class="entity-list entity-list--flat">{lis}</ul>'
        )
    elif isinstance(items_pub, int) and items_pub == 0:
        entries_block = (
            '<h2 class="section-head">No new finding</h2>'
            '<p class="muted">Nothing new passed the checks in this window.</p>'
        )

    # "Coverage gaps" table replaces the old "Fetch failures"
    # one. Schema is the same; the sub-agent prompt rule is that
    # only un-recoverable misses get logged here. Soft-signal records
    # (covered_anyway: true that survived from the old logging rule)
    # render with a yellow row badge.
    failures_html = _ops_render_fetch_failures(failures, prefix=prefix)
    # `bridge_uses[]` is an optional sub-agent telemetry stream
    # showing where the bridge was successfully invoked. Separate panel
    # so success and failure don't share a list.
    bridge_uses_html = _ops_render_bridge_uses(run.get("bridge_uses") or [])
    # per-run source-list edits, rendered inside this panel so the
    # run-detail selector shows each run's source changes, not just the latest.
    run_sources_changed_html = _ops_render_run_sources_changed(run, prefix=prefix)

    # verification iteration renderer now returns TWO fragments:
    # a compact chip row (iteration timeline) for the 2-col Verification
    # slot, and a full-width findings_html block (per-iteration finding
    # tables for EVERY iteration with findings — not just the final one).
    # The findings_html escapes the .ops-latest card the same way the
    # Coverage Gaps table does, so the operator gets full-page-width to
    # read the verifier's debugging trail across all iterations.
    iters = ((run.get("verification") or {}).get("iterations") or [])
    verif_chips_html, verif_findings_html = _ops_render_verification_iterations(
        iters,
        legacy_count=run.get("verification_iterations"),
        legacy_residual=run.get("verification_residual_count"),
        confirmation=_verification_confirmation(run),
        dropped=run.get("entries_dropped_by_verification"),
    )

    # Head pills: publish follow-through (Phase 7, v3.14+) and a stood-down
    # marker (a fire that legitimately aborted pre-Phase-1, e.g. the
    # duplicate-audit guard) — both operator signals that were previously
    # only visible in the raw record.
    ps = run.get("publish_status")
    publish_pill = {
        "ok": '<span class="ops-pill ops-pill--ok" title="run record on main AND the site rebuild confirmed (Phase 7)">publish ok</span>',
        "main-only": '<span class="ops-pill ops-pill--warn" title="record reached main but the site rebuild never confirmed">publish main-only</span>',
        "pending": '<span class="ops-pill ops-pill--warn" title="Phase 7 never confirmed publication">publish pending</span>',
    }.get(ps or "", "")
    stood_down = str(run.get("stood_down") or "").strip()
    stood_down_pill = (
        f'<span class="ops-pill ops-pill--warn" title="fire aborted before Phase 1 '
        f'spawned any workers; a stand-down still writes its run record">'
        f'stood down: {_escape(stood_down)}</span>'
        if stood_down else ""
    )

    telemetry = f"""
<div class="ops-latest">
  <div class="ops-latest__head">
    <div>
      <span class="ops-pill ops-pill--neutral">{_escape(kind)}</span>
      <span class="ops-pill ops-pill--accent">prompt v{_escape(pv)}</span>
      {publish_pill}
      {stood_down_pill}
    </div>
    <div class="ops-latest__meta">
      <span class="mono">{_escape(duration)}</span>
      <span class="muted">duration</span>
      <span class="mono">{_escape(items_pub_str)}</span>
      <span class="muted">published</span>
      <span class="mono">{_escape(items_upd_str)}</span>
      <span class="muted">updates</span>
    </div>
  </div>
  <div class="ops-latest__main">
    <span class="ops-legend__swatch" style="background:{main_colour}"></span>
    <span class="mono"><strong>{_escape(main_name)}</strong></span>
    {f'<span class="mono muted">({_escape(main_id)})</span>' if main_id else ''}
    <span class="muted">main agent</span>
  </div>
  {sa_grid}
  <div class="ops-latest__row ops-latest__row--summary">
    <div>
      <h3 class="ops-mini-head">Verification</h3>
      {verif_chips_html}
    </div>
    <div>
      <h3 class="ops-mini-head">Deep dive</h3>
      <p class="mono ops-deep">{deep_dive_html}</p>
    </div>
  </div>
</div>

"""
    gaps = (f'<h2 class="section-head">{_plural(len(failures), "source")} it could not read</h2>{failures_html}'
            if failures else "")
    return {"findings": entries_block, "gaps": gaps, "telemetry": telemetry,
            "detail": run_sources_changed_html + bridge_uses_html + verif_findings_html}


def _ops_render_subagent_card(key: str, data: dict[str, Any], palette: dict[str, str]) -> str:
    if not data:
        return (
            f'<div class="ops-sa-card ops-sa-card--missing">'
            f'<div class="ops-sa-card__head"><strong>{_escape(key)}</strong>'
            ' <span class="ops-pill ops-pill--neutral">absent</span></div>'
            '<p class="muted">No record for this sub-agent.</p>'
            '</div>'
        )
    if data.get("returned") is False:
        model_name = _ops_model_label(data.get("model"), data.get("model_id"))
        return (
            f'<div class="ops-sa-card ops-sa-card--stalled">'
            f'<div class="ops-sa-card__head"><strong>{_escape(key)}</strong>'
            ' <span class="ops-pill ops-pill--crit">stalled</span></div>'
            f'<p class="muted mono">{_escape(model_name)}</p>'
            '<p class="muted">Did not return (stalled with no write for 60 min, or cut off); the run went on without it.</p>'
            '</div>'
        )

    model_id = data.get("model_id") or ""
    model_name = _ops_model_label(data.get("model"), model_id)
    colour = _ops_color_for_model(model_name, palette)
    used = _ops_count_sources(data.get("sources_used"))
    attempted = _ops_count_sources(data.get("sources_attempted"))
    items = data.get("items_returned") or 0
    tele = data.get("telemetry") or {}

    # operator feedback drove a second round of card simplification:
    #   1. Drop the `used / attempted` progress bar entirely — it visually
    #      implied a quality score, but a 5/63-source slice on a quiet day
    #      is perfectly normal for S3 and 14/16 on a busy day for S1 is also
    #      normal. Same percentage, different meanings.
    #   2. Reorder metrics so what-the-agent-delivered is first, source
    #      coverage (a debug signal) is last.
    #   3. "Cited sources: 14 of 16 in slice" instead of "Sources 14 of 16
    #      contributed (87%)" — the new phrasing tells the operator what the
    #      denominator actually is (the spawn-message slice) without the
    #      misleading percentage chrome.

    def _format_duration(secs: Any) -> str | None:
        try:
            n = int(secs)
        except (TypeError, ValueError):
            return None
        if n < 60:
            return f"{n}s"
        return f"{n // 60}m {n % 60:02d}s"

    # Duration: prefer top-level duration_seconds; fall back to telemetry.
    dur_raw = data.get("duration_seconds")
    if dur_raw in (None, ""):
        dur_raw = tele.get("duration_seconds")
    dur_str = _format_duration(dur_raw)

    # 1. Items returned — primary "did the agent deliver" signal.
    items_line = (
        '<dt>Items returned</dt>'
        f'<dd><span class="mono">{items}</span></dd>'
    )

    # 2. Duration: wall-clock, raw seconds in the tooltip (no time cap since 2026-09-29).
    if dur_str:
        duration_line = (
            '<dt>Duration</dt>'
            f'<dd><span class="mono" title="{dur_raw} s wall-clock">{_escape(dur_str)}</span></dd>'
        )
    else:
        duration_line = '<dt>Duration</dt><dd class="muted">not reported</dd>'

    # 3. Tool calls — three related counters on one line.
    def _tc(name: str) -> Any:
        v = tele.get(name)
        if v in (None, ""):
            return None
        # Coerce non-numeric strings ("not captured", "unknown", "n/a", …) to
        # None so the card renders "not reported" instead of "not captured
        # WebFetch". Older sub-agent prompts allowed string sentinels; the
        # current contract says integer-or-omit.
        if isinstance(v, str):
            try:
                return int(v)
            except (TypeError, ValueError):
                return None
        return v

    wf = _tc("webfetch_calls")
    ws = _tc("websearch_calls")
    br = _tc("bridge_fetches")
    if wf is not None or ws is not None or br is not None:
        tc_parts = []
        if wf is not None:
            tc_parts.append(f'<span class="ops-sa-card__tc" title="WebFetch tool calls"><span class="mono">{_escape(str(wf))}</span> <span class="muted">WebFetch</span></span>')
        if ws is not None:
            tc_parts.append(f'<span class="ops-sa-card__tc" title="WebSearch tool calls"><span class="mono">{_escape(str(ws))}</span> <span class="muted">WebSearch</span></span>')
        if br is not None:
            tc_parts.append(f'<span class="ops-sa-card__tc" title="`python3 tools/fetch_source.py` invocations"><span class="mono">{_escape(str(br))}</span> <span class="muted">bridge</span></span>')
        toolcalls_line = (
            '<dt>Tool calls</dt>'
            f'<dd class="ops-sa-card__toolcalls">{"".join(tc_parts)}</dd>'
        )
    else:
        toolcalls_line = '<dt>Tool calls</dt><dd class="muted">not reported</dd>'

    # 4. Cited sources — single number with the denominator visible inline as
    # "of N in slice" (no percentage, no bar). Tooltip explains what the
    # denominator IS (the spawn-message slice) so the operator doesn't read
    # the number as a quality score.
    sources_tooltip = (
        f"sub-agent was given a {attempted}-source slice in its spawn message; "
        "cited the listed N. quiet-day slices legitimately cite few · this is "
        "coverage telemetry, not a quality score."
    )
    if attempted:
        cited_line = (
            '<dt>Cited sources</dt>'
            f'<dd><span class="mono" title="{_escape(sources_tooltip)}">{used}</span>'
            f' <span class="muted">of {attempted} in slice</span></dd>'
        )
    elif used:
        cited_line = (
            '<dt>Cited sources</dt>'
            f'<dd><span class="mono">{used}</span></dd>'
        )
    else:
        cited_line = '<dt>Cited sources</dt><dd class="muted">none</dd>'

    # Optional extras (urls_checked, tokens_in/out) — deemphasised secondary row.
    extras: list[str] = []
    if _tc("urls_checked") is not None:
        extras.append(f'<span class="ops-sa-card__extra"><span class="mono">{_escape(str(_tc("urls_checked")))}</span> <span class="muted">URLs checked</span></span>')
    if _tc("tokens_in") is not None or _tc("tokens_out") is not None:
        ti = _tc("tokens_in")
        to = _tc("tokens_out")
        if ti is not None:
            extras.append(f'<span class="ops-sa-card__extra"><span class="mono">{_escape(str(ti))}</span> <span class="muted">tokens in</span></span>')
        if to is not None:
            extras.append(f'<span class="ops-sa-card__extra"><span class="mono">{_escape(str(to))}</span> <span class="muted">tokens out</span></span>')
    extras_block = (
        f'<div class="ops-sa-card__extras">{"".join(extras)}</div>'
        if extras else ""
    )

    return f"""
<div class="ops-sa-card">
  <div class="ops-sa-card__head">
    <strong>{_escape(key)}</strong>
    <span class="ops-legend__swatch" style="background:{colour}"></span>
    <span class="mono">{_escape(model_name)}</span>
    {f'<span class="mono muted">({_escape(model_id)})</span>' if model_id else ''}
  </div>
  <dl class="ops-sa-card__metrics">
    {items_line}
    {duration_line}
    {toolcalls_line}
    {cited_line}
  </dl>
  {extras_block}
</div>
"""


def _ops_render_runs_table(runs: list[dict[str, Any]], palette: dict[str, str], *,
                            prefix: str) -> str:
    if not runs:
        return (
            '<div class="empty">'
            '<p>No run records under <code>runs/</code> yet.</p>'
            '<p class="muted">Every pipeline fire writes one record at <code>runs/&lt;date&gt;/&lt;run-id&gt;.md</code> in its final phase. The first run will create it.</p>'
            '</div>'
        )

    def _sa_cell(a: dict[str, Any] | None) -> str:
        if not a:
            return '<span class="muted">–</span>'
        if a.get("returned") is False:
            return '<span class="ops-pill ops-pill--crit">stalled</span>'
        used = _ops_count_sources(a.get("sources_used"))
        attempted = _ops_count_sources(a.get("sources_attempted"))
        items = a.get("items_returned") or 0
        m = _ops_model_label(a.get("model"), a.get("model_id"))
        colour = _ops_color_for_model(m, palette) if m else "var(--text-muted)"
        # runs-table cells show the items-returned headline only;
        # source coverage moved to a tooltip on the cell. The inline
        # "(12/18 sources)" parenthetical was visual clutter at table
        # density and the number-pair was ambiguous without context.
        tooltip = (
            f"{_escape(m or 'unknown')} · "
            f"{used} of {attempted} sources cited (slice size = {attempted}, contributed = {used})"
            if attempted else _escape(m or "unknown")
        )
        return (
            f'<span class="ops-legend__swatch" style="background:{colour}" '
            f'title="{tooltip}"></span>'
            f' <span class="mono" title="{tooltip}">{items}</span>'
            f'<span class="muted" title="{tooltip}"> items</span>'
        )

    rows: list[str] = []
    for r in runs:
        sa = r.get("sub_agents") or {}
        kind = r.get("kind", "intel")
        # Sub-agent columns: fixed S1–S4 slots (W1–W2 on legacy weekly
        # records); audit
        # runs record ad-hoc retrospective-pass keys, so show the first four
        # recorded ones. Rows are always padded to four columns so the table
        # aligns across kinds.
        if kind == "weekly":
            keys: list[str] = ["W1", "W2"]
        elif kind == "audit":
            keys = sorted(k for k in sa if isinstance(sa.get(k), dict))[:4]
        else:
            keys = ["S1", "S2", "S3", "S4"]
        cells = "".join(
            f'<td title="{_escape(k)}">{_sa_cell(sa.get(k))}</td>' for k in keys
        )
        cells += '<td><span class="muted">–</span></td>' * (4 - len(keys))
        failures = len(r.get("fetch_failures") or [])
        failures_html = (
            f'<span class="ops-pill ops-pill--warn">{failures}</span>'
            if failures
            else '<span class="muted">0</span>'
        )
        main_name = _ops_model_label(r.get("model"), r.get("model_id"))
        main_colour = _ops_color_for_model(main_name, palette)

        # Publish follow-through (Phase 7 telemetry, v3.14+).
        ps = r.get("publish_status")
        if ps == "ok":
            pub_html = ('<span class="ops-pill ops-pill--ok" title="run record on main '
                        'AND the site rebuild confirmed (Phase 7)">ok</span>')
        elif ps == "main-only":
            pub_html = ('<span class="ops-pill ops-pill--warn" title="record reached main '
                        'but the site rebuild never confirmed">main-only</span>')
        elif ps == "pending":
            pub_html = ('<span class="ops-pill ops-pill--warn" title="Phase 7 never '
                        'confirmed publication; the fire died before the amendment '
                        'or its push failed">pending</span>')
        else:
            pub_html = '<span class="muted" title="pre-v3.14 record · no publish telemetry">·</span>'

        # Verification verdict — residual-aware, and double-CLEAN-aware for
        # v3.23+ runs (×2 = the final two iterations CLEAN in independent
        # passes; fix rounds count NEEDS_FIXES iterations, so a defect-free
        # confirmed run reads `clean ×2`, never a remediation warning).
        verif_iters = r.get("verification_iterations")
        verif_residual = r.get("verification_residual_count") or 0
        conf = _verification_confirmation(r)
        fix_rounds = _verification_fix_rounds(r) or 0
        if verif_iters is None:
            verif_html = '<span class="muted">–</span>'
        elif verif_residual:
            verif_html = (
                f'<span class="ops-pill ops-pill--crit" '
                f'title="{verif_iters} iteration(s); {verif_residual} unresolved finding(s) '
                f'(low-residual early exit or cap fail-open)">'
                f'{verif_iters}↻ · {verif_residual}r</span>'
            )
        elif conf["gated"] and conf["status"] == "same-model":
            verif_html = (
                '<span class="ops-pill ops-pill--warn" '
                'title="double-CLEAN reached, but both confirming iterations ran the same '
                'verifier; legitimate only as a recorded spawn-failure exception">'
                'clean ×2 same-model</span>'
            )
        elif conf["gated"] and conf["status"] in ("single", "waived"):
            reason = conf["waiver"] or "no confirmation pass recorded"
            verif_html = (
                f'<span class="ops-pill ops-pill--warn" '
                f'title="published on a single CLEAN · {_escape(reason)}">'
                'clean · unconfirmed</span>'
            )
        else:
            x2 = " ×2" if conf["status"] == "confirmed" else ""
            x2_title = (" · double-CLEAN confirmed by two consecutive CLEAN passes"
                        if conf["status"] == "confirmed" else "")
            if fix_rounds:
                verif_html = (
                    f'<span class="ops-pill ops-pill--warn" '
                    f'title="{verif_iters} iteration(s), {fix_rounds} fix round(s), '
                    f'published clean{x2_title}">'
                    f'{fix_rounds}↻ clean{x2}</span>'
                )
            else:
                verif_html = (
                    f'<span class="ops-pill ops-pill--ok" '
                    f'title="no findings{x2_title or " (pre-v3.23 single-CLEAN gate)"}">'
                    f'clean{x2}</span>'
                )
        duration = _ops_format_duration(r.get("duration_seconds"))
        items_pub = r.get("entries_published")
        items_pub_str = str(items_pub) if items_pub is not None else "·"
        items_upd = r.get("entries_updated")
        items_upd_str = str(items_upd) if items_upd is not None else "·"
        sc = [c for c in (r.get("sources_changed") or []) if isinstance(c, dict)]
        sc_counts = Counter(_source_change_kind(c.get("change")) for c in sc)
        sc_edits = len(sc) - sc_counts.get("fetch-state", 0)
        sc_tip = ", ".join(f"{n} {k}" for k, n in sc_counts.most_common())
        if sc_edits:
            # the count is the real edits, fetch-state bookkeeping only in the tooltip
            src_delta_html = (f'<span class="ops-pill ops-pill--neutral" title="{_escape(sc_tip)}">'
                              f'{sc_edits}</span>')
        elif sc:
            src_delta_html = f'<span class="muted" title="{_escape(sc_tip)}">0</span>'
        else:
            src_delta_html = '<span class="muted">0</span>'

        rid = str(r.get("run_id") or r.get("date") or "?")
        # The Run cell is the history's run selection surface: the run id
        # itself (unambiguous across multiple fires per day), linking to the
        # run's own detail page (telemetry panel + verification & coverage
        # notes).
        run_cell = (
            f'<a href="{prefix}runs/{_escape(rid)}/" '
            f'title="open run details · verification &amp; coverage notes">{_escape(rid)}</a>'
            if r.get("run_id")
            else f'<span>{_escape(rid)}</span>'
        )
        rows.append(
            '<tr>'
            f'<td class="mono">{run_cell}</td>'
            f'<td><span class="ops-pill ops-pill--neutral">{_escape(kind)}</span></td>'
            f'<td><span class="ops-legend__swatch" style="background:{main_colour}"></span>'
            f' <span class="mono">{_escape(main_name)}</span></td>'
            f'<td class="mono muted">v{_escape(str(r.get("prompt_version", "?")).lstrip("v"))}</td>'
            f'<td class="mono">{_escape(duration)}</td>'
            f'<td class="mono">{_escape(items_pub_str)}</td>'
            f'<td class="mono">{_escape(items_upd_str)}</td>'
            f'{cells}'
            f'<td>{failures_html}</td>'
            f'<td>{src_delta_html}</td>'
            f'<td>{pub_html}</td>'
            f'<td>{verif_html}</td>'
            '</tr>'
        )

    table = (
        '<div class="data-wrap"><table class="data ops-runs-table">'
        '<thead><tr><th scope="col" title="Run id: links to the run\'s detail page">Run</th>'
        '<th scope="col">Kind</th><th scope="col">Main model</th><th scope="col">Prompt</th><th scope="col">Duration</th>'
        '<th scope="col" title="Findings published this run">New</th>'
        '<th scope="col" title="Existing entries this run appended a changelog record to">Upd</th>'
        '<th scope="col" title="S1 (intel) / W1 (legacy weekly) / 1st audit pass">S1</th>'
        '<th scope="col" title="S2 (intel) / W2 (legacy weekly) / 2nd audit pass">S2</th>'
        '<th scope="col" title="S3 (intel) / 3rd audit pass">S3</th>'
        '<th scope="col" title="S4 (intel) / 4th audit pass">S4</th>'
        '<th scope="col" title="Fetch failures (coverage gaps)">Fetch fail</th>'
        '<th scope="col" title="sources/sources.json edits this run, fetch-state bookkeeping left out (hover for breakdown)">Src Δ</th>'
        '<th scope="col" title="Publish follow-through (Phase 7): ok / main-only / pending">Pub</th>'
        '<th scope="col" title="Verification verdict · ×2 = double-CLEAN confirmed by two consecutive CLEAN passes (v3.23+)">Verif</th>'
        '</tr></thead>'
        '<tbody data-pager-rows>' + "".join(rows) + '</tbody></table></div>'
    )
    return _ops_pager_wrap(table, pagesize=10, size_select=True)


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

FEEDS_PAGE_DESCRIPTION = (
    "All RSS feeds · daily, per item (incl. updates), an act-now slice (critical, high, exploited), plus "
    f"{len(SECTOR_FEED_SLICES)} sector-specific "
    f"slice{'' if len(SECTOR_FEED_SLICES) == 1 else 's'} "
    "(" + ", ".join(s[3] for s in SECTOR_FEED_SLICES) + "), the STIX 2.1 and MISP feeds, "
    "and the JSON and CSV endpoints for alert hooks, SIEM lookups and hunt backlogs."
)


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
            run_notes=False,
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


def _feed_guidance_html(entry: dict[str, Any], site_url: str) -> str:
    """The entry's labelled guidance lines as plain HTML for a feed client
    (no site CSS there): a bold label opens each run, as in the entry."""
    ins = entry_insights(entry)
    rl = _entry_repo_links(entry, site_url)
    url = site_url + entry_url_path(entry)
    parts = [render_markdown(f"**{label}:** {ins[kind]}", base_url=url, repo_links=rl)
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
# the bundle URLs (OpenCTI: an external-import connector or feed
# ingestion; anything else: HTTP GET + any STIX 2.1 tooling).


def write_stix_outputs(
    entries: list[dict[str, Any]],
    registry: dict[str, Any],
    cves_raw: dict[str, Any],
    *,
    site_url: str,
    ref: datetime,
) -> tuple[dict[str, str], dict[str, Any], list[tuple[str, str, str, int]]]:
    """Compile the store to STIX 2.1 and write the /stix/ endpoints:

        stix/bundle.json            full corpus
        stix/recent.json            activity in the briefbook window, ref-closed
        stix/entities.json          the core entity graph (SDOs + SROs)
        stix/sector-<slug>.json     one per sector feed slice, ref-closed
        stix/extension-schema.json  JSON Schema behind the extension-definition
        <entry permalink>stix.json  one per entry, its report ref-closed

    Returns (sha256 map for the manifest, counts, page rows for
    render_stix_page). Windowed/filtered bundles ship the reference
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
        guidance_of=_alert_guidance,
    )
    objects = compiled["objects"]
    anchor_ids = set(compiled["anchor_ids"])
    report_ids = compiled["report_ids"]

    hashes: dict[str, str] = {}
    rows: list[tuple[str, str, str, int]] = []

    def _emit(fname: str, title: str, desc: str, doc: dict, n_objects: int) -> None:
        text = stix_model.serialize(doc)
        atomic_write_text(OUT / "stix" / fname, text)
        hashes[f"stix/{fname}"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
        rows.append((fname, title, desc, n_objects))

    def _closure_bundle(name: str, seed_report_ids: set[str]) -> tuple[dict, int]:
        closure = stix_model.reference_closure(objects, seed_report_ids | anchor_ids)
        objs = [objects[i] for i in sorted(closure)]
        return stix_model.make_bundle(ns, name, objs), len(objs)

    all_objs = list(objects.values())
    _emit(
        "bundle.json", "Full corpus",
        "Every exported object: one report per entry, the entity SDOs, one "
        "vulnerability per analysed CVE, the cited ATT&amp;CK attack-patterns, "
        "the curated relationships, and correction notes.",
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
        "recent.json", f"Recent · last {BRIEFBOOK_WINDOW_DAYS} days",
        "Reports first published or updated inside the rolling window, plus "
        "everything they reference (reference closure). The endpoint to poll.",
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
        "entities.json", "Entity graph",
        "The registry's actors (intrusion sets), campaigns, malware, tools "
        "and incidents with the curated typed relationships between them: "
        "no reports.",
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
        _emit(f"sector-{slug}.json", f"Sector · {title_suffix}",
              _escape(description), bundle, n)

    schema_doc = stix_model.extension_schema(
        stix_model.sid(ns, "extension-definition", "extension-definition:entry-metadata")
    )
    text = json.dumps(schema_doc, indent=2, sort_keys=True)
    atomic_write_text(OUT / "stix" / "extension-schema.json", text)
    hashes["stix/extension-schema.json"] = hashlib.sha256(text.encode("utf-8")).hexdigest()

    # One finding as its own bundle beside its permalink (stix.json): the
    # entry's report and its reference closure, for a manual import into a
    # TIP. Not in the manifest's hash map: there is one per entry.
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
        "stix_files": len(hashes),
        "stix_entry_bundles": n_entry_bundles,
    }
    return hashes, counts, rows


def write_misp_feed(
    entries: list[dict[str, Any]],
    registry: dict[str, Any],
    *,
    site_url: str,
) -> tuple[str, dict[str, int]]:
    """Write the static MISP feed under /misp/ (site/misp_model.py): one
    event per entry, manifest.json and hashes.csv. A MISP instance adds it
    as a feed of format "MISP Feed" with the URL <site>/misp/. Event uuids
    are the uuid part of the entry's STIX report id. Returns the sha256 of
    manifest.json (the manifest's hash map carries only that file, one
    event file per entry would bloat it) and counts."""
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
    manifest_sha = hashlib.sha256(files["manifest.json"].encode("utf-8")).hexdigest()
    return manifest_sha, {"misp_events": len(files) - 2}


def render_stix_page(rows: list[tuple[str, str, str, int]], *, site_url: str,
                     cachebust: str, prefix: str, canonical: str) -> str:
    """Human discovery page for the /stix/ bundle endpoints — what a
    consuming platform needs to know without reading the pipeline docs."""

    def _row(fname: str, title: str, description: str, n: int) -> str:
        return (
            '<li class="feeds-row">'
            f'<div class="feeds-row__head">'
            f'<a class="feeds-row__title" href="{prefix}stix/{fname}">{_escape(title)}</a>'
            f'<a class="feeds-row__url mono" href="{prefix}stix/{fname}">/stix/{fname}</a>'
            f'</div>'
            f'<p class="feeds-row__desc">{description} <span class="mono muted">{n} objects</span></p>'
            '</li>'
        )

    body = f"""
<header>
  <h1>STIX 2.1 bundles</h1>
  <p class="subtitle">The knowledge base as machine-readable STIX 2.1, rebuilt on every publish and consumed on a pull model like the RSS feeds. One <code>report</code> per entry; registry entities as <code>intrusion-set</code> / <code>campaign</code> / <code>malware</code> / <code>tool</code> / <code>incident</code> (trends as <code>grouping</code>, policy items as <code>report</code>); one shared <code>vulnerability</code> per CVE; cited techniques as MITRE's canonical <code>attack-pattern</code> objects; the curated entity relationships as SROs. No indicators and no observables · this store is IOC-free by design.</p>
</header>

<section style="margin-top:1.4rem">
  <h2 class="section-head">Endpoints</h2>
  <ul class="feeds-list">{''.join(_row(*r) for r in rows)}</ul>
</section>

<section style="margin-top:1.6rem">
  <h2 class="section-head">Identity &amp; versioning guarantees</h2>
  <ul>
    <li><strong>Stable ids.</strong> Every STIX id is UUIDv5 over the permanent store key (entry id, registry key, CVE id), so one finding / entity / CVE keeps one id forever and re-ingestion is idempotent. Two reports touching the same actor or CVE reference the same object; that shared-object graph is how a consuming platform connects coverage across briefs without duplicates.</li>
    <li><strong>Versioning.</strong> A report's <code>modified</code> follows the entry's changelog (every update, correction or improvement); corrections additionally ship as <code>note</code> objects attached to the report. The label <code>{_escape(stix_model.NOT_REVERIFIED)}</code> marks a report that no audit has re-verified yet, and <code>modified</code> moves when an audit takes it away. Objects are never deleted; superseded registry entities are merged into their canonical object.</li>
    <li><strong>Confidence.</strong> <code>confidence</code> maps the entry's NATO Admiralty credibility digit per STIX 2.1 Appendix A (1→90, 2→70, 3→50, 4→30, 5→10; 6 and unrated → omitted). The reliability letter, verification tier, kind, priority, permanent ids and the entry's exposure, detection, triage and takeaway lines travel in a property extension (schema: <a class="mono" href="{prefix}stix/extension-schema.json">/stix/extension-schema.json</a>). The tasks and those lines also stand in the report's <code>description</code>, so a platform that skips the extension still shows them.</li>
    <li><strong>Marking.</strong> Everything is TLP:WHITE.</li>
  </ul>
</section>

<section style="margin-top:1.6rem">
  <h2 class="section-head">Ingesting</h2>
  <p>Poll <a class="mono" href="{prefix}stix/recent.json">/stix/recent.json</a> (reference-closed · never a dangling ref) on your schedule and import it as a standard STIX 2.1 bundle; seed once from <a class="mono" href="{prefix}stix/bundle.json">/stix/bundle.json</a>. For OpenCTI, a minimal external-import connector fetching the URL and pushing the bundle via pycti is all that's needed; deterministic ids make every re-import an upsert. To import a single finding by hand, append <span class="mono">stix.json</span> to its permalink (linked in every entry's Record group): its report and every object the report references, the same ids as here. When the form of the exported text changes, the affected objects get a new <code>modified</code>. Import <code>bundle.json</code> once more then, because <code>recent.json</code> carries only its window. The last such change was on {_escape(stix_model.TEXT_FORMAT_AT[:10])}. These are plain JSON files on a static host: there is <strong>no TAXII server</strong> here (a static host cannot satisfy the TAXII 2.1 media-type and header requirements), and no authentication.</p>
</section>
"""
    return base_template(
        title=f"STIX 2.1 bundles · {SITE_NAME}",
        active_page="feeds",
        description=f"STIX 2.1 bundle endpoints for {SITE_NAME}: full corpus, rolling window, entity graph, and per-sector slices, pull-model ingestion for TIP platforms.",
        body=body,
        canonical=canonical, site_url=site_url, cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={"breadcrumb": [(SITE_NAME, site_url), ("STIX 2.1 bundles", canonical)]},
    )


# Stable colour palette for non-model legend swatches (donut slices,
# bar segments). Distinct from `_MODEL_PALETTE` so a future page that
# ever needs both at once doesn't collide.
_ENTITY_PALETTE: list[str] = BRANDING["charts"]["entity_palette"] or [
    "#e85d75", "#79c0ff", "#56d364", "#ffd866", "#d2a8ff",
    "#ff9b6b", "#56b3d3", "#bd9bff", "#9bdc4d", "#f48fb1",
    "#a3d977", "#7eb9ff",
]


_ENTITY_TYPE_TOKENS = frozenset((
    "actor", "campaign", "malware", "tool", "incident", "report",
    "trend", "policy", "product", "cve", "technique",
))


def _entity_palette_color(label: str, assigned: dict[str, str]) -> str:
    key = (label or "").strip().lower()
    if not key:
        return "var(--text-muted)"
    # An entity type keeps the colour the list labels and the graph give it
    # (the --g-* tokens), unless a fork configured its own chart palette.
    if key in _ENTITY_TYPE_TOKENS and not BRANDING["charts"]["entity_palette"]:
        return f"var(--g-{key})"
    if key in assigned:
        return assigned[key]
    color = _ENTITY_PALETTE[len(assigned) % len(_ENTITY_PALETTE)]
    assigned[key] = color
    return color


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


def render_redirect_page(
    target_url: str, *, title: str, site_url: str, cachebust: str,
) -> str:
    """Minimal HTML meta-refresh stub. Used at /cves/<id>/ and
    /topics/<key>/ now that the canonical URL is /entities/<key>/.

    Plain HTML, not the full base_template · these pages are never
    indexed (canonical points elsewhere), and we don't want the navbar /
    analytics overhead of a full render for what's essentially a
    redirect."""
    safe_target = _safe_url(target_url)
    return (
        '<!doctype html>\n<html lang="en"><head>\n'
        '<meta charset="utf-8">\n'
        f'<title>{_escape(title)}</title>\n'
        f'<link rel="canonical" href="{_escape(site_url + target_url.lstrip("/"))}">\n'
        f'<meta http-equiv="refresh" content="0; url={_escape(safe_target)}">\n'
        '<meta name="robots" content="noindex">\n'
        '</head><body>\n'
        f'<p>Redirecting to <a href="{_escape(safe_target)}">{_escape(target_url)}</a>.</p>\n'
        '</body></html>\n'
    )


def _entity_url(entity: dict[str, Any], *, prefix: str = "") -> str:
    """Canonical URL for an entity. Always under /entities/<key>/."""
    key = entity.get("key") or ""
    return f"{prefix}entities/{urllib.parse.quote(key, safe='')}/"


def render_overview_charts(
    entities: list[dict[str, Any]],
    *,
    prefix: str,
    label: str = "entities",
) -> str:
    """KPI strip + type-distribution donut + activity sparkline for the
    CVE / topic / entity overview pages. Reuses the Ops-page SVG
    primitives so the dashboard look stays consistent across the
    site. Returns an HTML block ready to drop into a page body.

    The strip auto-adapts to the entity set passed in:
      - /cves/ overview filters to type=cve  → Year-distribution bars
      - /entities/ overview shows everything → Type-distribution donut
                                                + Coverage activity
                                                  sparkline (per ISO
                                                  week, last 26 weeks)
    """
    if not entities:
        return '<div class="empty muted">No entities yet.</div>'

    total = len(entities)
    by_type: dict[str, int] = {}
    by_year: dict[str, int] = {}
    weeks_combined: dict[str, int] = {}
    last_30d_count = 0

    from datetime import date as _date, timedelta as _td
    today = _date.today()
    cutoff = today - _td(days=30)

    for e in entities:
        t = e.get("type") or "·"
        by_type[t] = by_type.get(t, 0) + 1
        # Per-year bucket from CVE id when applicable.
        if t == "cve":
            ym = re.match(r"^CVE-(\d{4})", e.get("key", ""))
            if ym:
                by_year[ym.group(1)] = by_year.get(ym.group(1), 0) + 1
        # Recent-30-day coverage.
        last = e.get("last_covered") or ""
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", last)
        if m:
            try:
                d = _date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
                if d >= cutoff:
                    last_30d_count += 1
            except (ValueError, OverflowError):
                pass
        # Roll up weekly buckets across the entity set.
        for wk, n in (e.get("weekly_buckets") or []):
            weeks_combined[wk] = weeks_combined.get(wk, 0) + n

    # Top types (any with at least one entry).
    type_pairs = sorted(by_type.items(), key=lambda kv: -kv[1])
    assigned: dict[str, str] = {}
    type_slices = [(k, float(v), _entity_palette_color(k, assigned)) for k, v in type_pairs]
    donut_html = _ops_svg_donut(type_slices, size=140, label=f"{label} by type")

    # Per-year ranked bars when CVE-heavy (only if ≥ 2 distinct years).
    # Labelled inline bars — an unlabeled SVG bar row next to a value
    # list made the sub-1% years invisible.
    bars_block = ""
    if len(by_year) >= 2:
        year_pairs = sorted(by_year.items(), key=lambda kv: kv[0], reverse=True)
        max_y = max(v for _, v in year_pairs) or 1
        bar_rows = "".join(
            f'<li class="rankbar">'
            f'<span class="rankbar__label mono">{_escape(y)}</span>'
            f'<span class="rankbar__track"><span class="rankbar__fill" style="width:{max(2, round(n / max_y * 100))}%"></span></span>'
            f'<span class="rankbar__value mono">{n}</span></li>'
            for y, n in year_pairs
        )
        bars_block = (
            '<div class="ops-chart-card">'
            '<h2 class="section-head" style="margin-top:0">By year</h2>'
            f'<ul class="rankbar-list">{bar_rows}</ul>'
            '</div>'
        )

    # Activity sparkline — last 26 weeks of combined coverage.
    spark_block = ""
    if weeks_combined:
        all_weeks = sorted(weeks_combined.keys())[-26:]
        spark_values = [float(weeks_combined.get(w, 0)) for w in all_weeks]
        spark_svg = _ops_svg_sparkline(
            spark_values, width=300, height=58,
            label=f"Aggregate {label} mentions per week"
        )
        spark_block = (
            '<div class="ops-chart-card">'
            '<h2 class="section-head" style="margin-top:0">Recent coverage</h2>'
            '<p class="muted" style="font-size:var(--fs-12);margin:0 0 0.3rem">'
            f'Aggregate mentions per ISO week, last {len(all_weeks)} weeks.'
            '</p>'
            f'{spark_svg}'
            '</div>'
        )

    # KPI strip.
    if len(by_type) > 1:
        total_sub = f"{len(by_type)} types"
    elif by_year:
        years_sorted = sorted(by_year)
        total_sub = f"{years_sorted[0]} – {years_sorted[-1]}"
    else:
        total_sub = ""
    kpi_html = (
        '<div class="ops-kpi-grid">'
        + _ops_kpi_tile(f"Total {label}", str(total),
                         sub=total_sub, kind="accent")
        + _ops_kpi_tile("Changed in 30 days", str(last_30d_count),
                         kind="ok" if last_30d_count else "neutral")
        + '</div>'
    )

    # A single-type set (e.g. /cves/) makes the type donut a meaningless
    # 100% ring — drop it and let the year bars / sparkline carry the row.
    donut_block = ""
    if len(by_type) > 1:
        donut_block = (
            '<div class="ops-chart-card">'
            '<h2 class="section-head" style="margin-top:0">By type</h2>'
            f'{donut_html}'
            '</div>'
        )

    return (
        '<section class="ops-section">'
        f'{kpi_html}'
        '<div class="ops-charts-row">'
        f'{donut_block}'
        f'{spark_block}'
        f'{bars_block}'
        '</div>'
        '</section>'
    )


def render_sources_overview_charts(
    sources: list[dict[str, Any]],
    *,
    prefix: str,
) -> str:
    """Structure snapshot for the /sources/ overview page: a KPI strip
    plus three equal panels — status mix, the FULL NATO Admiralty A–F
    reliability distribution (zero-count letters stay visible so the
    scale reads complete), and the most-cited sources (citation-bias
    surface)."""
    if not sources:
        return '<div class="empty muted">No sources yet.</div>'

    total = len(sources)
    by_status: dict[str, int] = {}
    by_reliability: dict[str, int] = {}
    by_category: dict[str, int] = {}
    citations_by_source: list[tuple[str, str, int]] = []  # (id, publisher, count)
    active_uncited = 0
    n_active = n_demoted = n_candidate = 0

    for s in sources:
        status = s.get("status") or "·"
        by_status[status] = by_status.get(status, 0) + 1
        if status == "active":
            n_active += 1
        elif status == "demoted":
            n_demoted += 1
        elif status == "candidate":
            n_candidate += 1
        rel = (s.get("reliability") or "·").strip().upper()
        by_reliability[rel] = by_reliability.get(rel, 0) + 1
        for c in s.get("category") or []:
            by_category[c] = by_category.get(c, 0) + 1
        n_apps = len(s.get("entry_refs") or []) or len(s.get("appearances") or [])
        if s.get("status") == "active" and n_apps == 0:
            active_uncited += 1
        citations_by_source.append((s.get("id", ""), s.get("publisher", "") or s.get("id", ""), n_apps))

    total_citations = sum(c for _, _, c in citations_by_source)

    # KPI strip.
    kpi_html = (
        '<div class="ops-kpi-grid">'
        + _ops_kpi_tile("Total sources", str(total),
                         sub=f"{len(by_category)} categories", kind="accent")
        + _ops_kpi_tile("Active", str(n_active),
                         sub=f"{active_uncited} never cited",
                         kind="warn" if active_uncited > n_active * 0.25 else "ok")
        + _ops_kpi_tile("Candidate", str(n_candidate),
                         sub="awaiting promotion review")
        + _ops_kpi_tile("Demoted", str(n_demoted),
                         sub="kept for audit history",
                         kind="neutral")
        + _ops_kpi_tile("Citations", str(total_citations),
                         sub=f"avg {total_citations / max(n_active, 1):.1f} per active source")
        + '</div>'
    )

    def _dist_rows(rows: list[tuple[str, int, str, str]], denom: int) -> str:
        """rows: (label_html, count, fill_css_color, row_extra_class)."""
        out = []
        for label_html, count, color, extra in rows:
            pct = round(count / denom * 100) if denom else 0
            width = max(3, pct) if count else 0
            out.append(
                f'<li class="rankbar{extra}">'
                f'<span class="rankbar__label">{label_html}</span>'
                f'<span class="rankbar__track"><span class="rankbar__fill" '
                f'style="width:{width}%;background:{color}"></span></span>'
                f'<span class="rankbar__value mono">{count}</span></li>'
            )
        return f'<ul class="rankbar-list">{"".join(out)}</ul>'

    # Panel 1 — status mix, semantic colours (active must read healthy,
    # demoted must read inert).
    status_color = {
        "active": "var(--ok)",
        "candidate": "var(--info)",
        "demoted": "var(--text-muted)",
    }
    status_rows = [
        (_escape(k), v, status_color.get(k, "var(--warn)"), "")
        for k, v in sorted(by_status.items(), key=lambda kv: -kv[1])
    ]
    status_panel = (
        '<div class="ops-chart-card">'
        '<h2 class="section-head" style="margin-top:0">By status</h2>'
        '<p class="chart-note muted">Lifecycle state of every tracked source.</p>'
        + _dist_rows(status_rows, total)
        + '</div>'
    )

    # Panel 2 — the complete Admiralty scale. Letters with zero sources
    # are rendered muted (never dropped): the scale is doctrine, and an
    # analyst must see at a glance that nothing below C is in the list.
    _rel_high = BRANDING["charts"]["reliability_high"].strip() or "#56d364"
    _rel_med = BRANDING["charts"]["reliability_medium"].strip() or "#ffd866"
    _rel_low = BRANDING["charts"]["reliability_low"].strip() or "#e85d75"
    rel_color = {"A": _rel_high, "B": _rel_high, "C": _rel_med,
                 "D": _rel_low, "E": _rel_low, "F": _rel_low}
    rel_rows = []
    for letter in "ABCDEF":
        count = by_reliability.get(letter, 0)
        meaning = ADMIRALTY_RELIABILITY_MEANING.get(letter, "")
        label = (
            f'<span class="rel-letter rel-letter--{reliability_tier_class(letter).replace("badge--", "")}"'
            f' title="{_escape(_chrome_text(meaning))}">{letter}</span>'
            f'<span class="rel-word">{_escape(meaning.split(" — ")[0] if " — " in meaning else meaning)}</span>'
        )
        rel_rows.append((label, count, rel_color[letter], "" if count else " rankbar--zero"))
    legacy = {k: v for k, v in by_reliability.items() if k not in set("ABCDEF")}
    for k, v in sorted(legacy.items()):
        rel_rows.append((_escape(k), v, "var(--text-muted)", ""))
    rel_panel = (
        '<div class="ops-chart-card">'
        '<h2 class="section-head" style="margin-top:0">By reliability · NATO Admiralty A–F</h2>'
        '<p class="chart-note muted">Full scale shown; zero-count letters stay visible. '
        'The pipeline keeps nothing below C on the active list.</p>'
        + _dist_rows(rel_rows, total)
        + '</div>'
    )

    # Panel 3 — most-cited sources (top 12), the citation-bias surface.
    top_cited = sorted(
        [t for t in citations_by_source if t[2] > 0],
        key=lambda t: (-t[2], t[1].lower()),
    )[:12]
    top_panel = ""
    if top_cited:
        max_n = max(n for _, _, n in top_cited) or 1
        bar_rows = "".join(
            f'<li class="rankbar">'
            f'{_source_ref(sid, prefix=prefix, inner_html=_escape(pub[:42]), cls="rankbar__label")}'
            f'<span class="rankbar__track"><span class="rankbar__fill" style="width:{max(4, round(n / max_n * 100))}%"></span></span>'
            f'<span class="rankbar__value mono">{n}</span></li>'
            for sid, pub, n in top_cited
        )
        top_panel = (
            '<div class="ops-chart-card">'
            '<h2 class="section-head" style="margin-top:0">Most-cited sources</h2>'
            '<p class="chart-note muted">Top 12 by citing-entry count. A narrow '
            'distribution here is a citation-bias risk.</p>'
            f'<ul class="rankbar-list">{bar_rows}</ul>'
            '</div>'
        )

    return (
        '<section class="ops-section">'
        f'{kpi_html}'
        '<div class="src-panels">'
        f'{status_panel}'
        f'{rel_panel}'
        f'{top_panel}'
        '</div>'
        '</section>'
    )


def render_entities_index_page(
    entities: list[dict[str, Any]],
    *,
    site_url: str,
    cachebust: str,
    prefix: str,
    canonical: str,
) -> str:
    """/entities/ · every entity of every type in one list, the last change
    first, with a search box and type chips above and the statistics closed
    below. Merged tombstones keep their permalink page but not a row."""
    entities = [e for e in entities if not e.get("merged_into")]
    type_counts: dict[str, int] = {}
    for e in entities:
        t = e.get("type", "") or ""
        if t:
            type_counts[t] = type_counts.get(t, 0) + 1
    type_chips = "".join(
        f'<button type="button" class="chip" data-filter-chip="entity-type" data-value="{_escape(t)}">{_escape(_type_word(t, many=True))}'
        f' <span class="chip-n">{n}</span></button>'
        for t, n in sorted(type_counts.items(), key=lambda kv: (-kv[1], kv[0]))
    )

    rows: list[str] = []
    for e in entities:
        n = len(e.get("appearances") or [])
        etype = e.get("type", "") or ""
        day = str(e.get("last_covered") or "")[:10]
        rows.append(
            '<li data-entity-type="' + _escape(etype) + '" '
            'data-entity-key="' + _escape(e["key"]) + '" '
            # Aliases and the key are searchable ("unc6240" finds
            # ShinyHunters) without cluttering the row.
            'data-aliases="' + _escape(" ".join([e["key"], *(str(x) for x in (e.get("aliases") or []))])) + '">'
            f'<a class="e-title" href="{_entity_url(e, prefix=prefix)}">{_escape(e.get("title") or e["key"])}</a>'
            f'<span class="e-meta"><span class="e-tag e-tag--{_escape(etype or "none")}">{_escape(_type_word(etype) or "Other")}</span>'
            f'<span>{_plural(n, "finding")}</span>'
            + (f'<span class="nowrap">changed {_escape(day)}</span>' if day else "")
            + '</span></li>'
        )

    list_html = (
        '<ul class="entity-list entity-list--flat" data-filter-list="entities" data-page-size="100">' + "".join(rows) + '</ul>'
    ) if rows else '<div class="empty">No entities match.</div>'
    chips = ('<div class="toolbar"><button type="button" class="chip active" data-filter-chip="entity-type" data-value="all">'
             f'All <span class="chip-n">{len(entities)}</span></button>{type_chips}</div>')

    body = f"""
<h1>Entities</h1>
<p class="subtitle">Everything the findings name: products, CVEs, actors, malware, incidents. Also by <a href="{prefix}sectors/">sector</a> and <a href="{prefix}regions/">region</a>.</p>

<div class="watch-import" data-watch-import role="status" hidden>
  <span data-watch-import-text></span>
  <button type="button" class="watch-import__btn" data-watch-import-add>Add them</button>
  <button type="button" class="watch-import__btn" data-watch-import-dismiss>Dismiss</button>
</div>

<section class="watch-panel" data-watch-panel hidden>
  <h2 class="section-head">Your watch list</h2>
  <p class="watch-panel__note">Kept in this browser only. The brief marks every finding on these, and its filter can show them alone. Add more with the Watch button on any product, actor or CVE page.</p>
  <ul class="watch-list" data-watch-list></ul>
  <button type="button" class="watch-import__btn watch-panel__share" data-watch-share>Copy share link</button>
</section>
{_list_toolbar("entities", "Filter entities", chips)}
{list_html}
{_kb_stats_fold(render_overview_charts(entities, prefix=prefix, label="entities"))}
"""
    return base_template(
        title=f"Entities · {SITE_NAME}",
        active_page="entities",
        description=f"{len(entities)} products, CVEs, actors, malware and incidents the findings name.",
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            "breadcrumb": [(SITE_NAME, site_url), ("Entities", canonical)],
            "json_ld": [
                _ld_collection(
                    name=f"Entities · {SITE_NAME}",
                    description=f"{len(entities)} entities the findings name.",
                    canonical=canonical,
                    site_url=site_url,
                )
            ],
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
        # kept for _actor_timeline_strip compatibility
        "brief_path": entry.get("path") or "",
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
        # "Last covered" is the last time a finding ABOUT the entity changed
        # for a reader (a correction to an older one counts), the "Changed" of
        # its page. A mention in passing counts only where there is nothing else.
        last_covered = max((entry_last_changed_at(e)[:10] for e in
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
    for kind, label in _FEED_GUIDANCE:
        if ins.get(kind):
            out += [f"**{label}:** {ins[kind]}", ""]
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


def _long_fact(text: str, limit: int = 160) -> str:
    """A fact that runs to a list of releases: its start, the whole in a fold."""
    short = _clip_words(text, limit)
    return _inline_text(short) if short == text else (
        _inline_text(short) + _fold("Show all", _inline_text(text), "fs-more"))


def entity_facts(entity: dict[str, Any], subjects: list[dict[str, Any]], *,
                 prefix: str, triage: dict[str, Any] | None = None) -> list[tuple[str, str, str]]:
    """The fact strip of an entity page: exposure first on a CVE page, then
    how much is on file, how hot it is, whom it hits and when it last
    changed. Only entries ABOUT the entity count."""
    rows: list[tuple[str, str, str]] = []
    apps = entity.get("appearances") or []
    n_mentions = sum(1 for a in apps if a.get("mention"))
    if (entity.get("type") or "").lower() == "cve":
        # Always the same rows: what no source says is said, never left out.
        cid = str(entity.get("key") or "")
        f = cve_facts(cid, sorted(subjects, key=lambda e: str(e.get("discovered_at") or "")))
        recs = [c for e in subjects for c in e.get("cves") or []
                if isinstance(c, dict) and str(c.get("id")) == cid]
        fix, state = reader_view.fix_state({"cves": [{"status": f["status_union"]}]})
        if f["by_entry"]:
            # One product's version in this cell would read as the fix of the
            # flaw, so the state stands here and the versions in the list.
            fix, state = reader_view.fix_state({"cves": [c for c in recs if c.get("affected") or c.get("fixed")]})
        differs = {k: len({r[k] for r in f["by_entry"]}) > 1 for k in ("fixed", "affected")}
        words = _escape(fix[:1].upper() + fix[1:])
        to_list = '<a href="#by-finding">{}isted per finding</a>'
        if differs["fixed"]:
            fix_row = ("Fix", f'{words}, {to_list.format("l")}' if words else to_list.format("L"), state)
        else:
            fix_row = ("Fix", _long_fact(f["fixed"]) if f["fixed"] else words or "No fix on file",
                       "" if len(f["fixed"] or "") > FACT_BOLD_CHARS else state)
        rows += [
            ("Exploited", *cve_history.exploited(cid, triage, kev=_KEV, stated=f if recs else None)),
            fix_row,
            (f'CVSS {f["cvss_version"]}' if f["cvss_version"] else "CVSS", _escape(f["cvss"] or f["cvss_note"] or "No score on file"), ""),
            ("Affected", to_list.format("L") if differs["affected"] else _long_fact(f["affected"] or ""), ""),
            ("Attacker needs", _escape(next((n for n in map(reader_view.attacker_needs, recs) if n), "")), ""),
            *([cve_history.fact_row(triage)] if triage else []),
        ]
    pri = Counter(_pri_of(e) for e in subjects)
    rows.append(("Findings", str(len(apps) - n_mentions)
                 + (f' <span class="muted">and {_plural(n_mentions, "mention")}</span>' if n_mentions else ""), ""))
    rows.append(("Priority", _escape(", ".join(f"{pri[p]} {p}" for p in content_model.PRIORITIES if pri.get(p))),
                 "bad" if pri.get("critical") else ""))
    for label, field in (("Sectors", "sectors"), ("Regions", "regions")):
        top = Counter(str(x) for e in subjects for x in e.get(field) or [] if x and x != "global")
        rows.append((label, ", ".join(f'<a href="{prefix}{field}/{_escape(k)}/">{_escape(_facet_name(field, k))}</a>'
                                      for k, _n in top.most_common(3)), ""))
    if subjects:
        rows.append(("Changed", _escape(max(entry_last_changed_at(e) for e in subjects)[:10]), ""))
    return rows


CVE_FINDINGS_OPEN = 4


def render_cve_by_finding(rows: list[dict[str, Any]], *, prefix: str) -> str:
    """The list on the page of a CVE that several findings fix in their own
    way, after the tasks, linked from the facts: each finding's product, affected versions and fix, with a link.
    `rows` are `cve_statements`, "" for none. The first CVE_FINDINGS_OPEN
    stand open, and the fold over the others names their products, so a
    reader sees whether theirs is in it."""
    if not rows:
        return ""

    def table(part: list[dict[str, Any]]) -> str:
        def cell(label: str, text: str | None) -> str:
            return (f'<td data-l="{label}">' + (_long_fact(text, _RAIL_FACT_CHARS) if text else '<span class="muted">None stated</span>') + "</td>")
        return (
            '<div class="data-wrap"><table class="data stack stack--phone cve-by">'
            '<caption class="visually-hidden">Fix and affected versions, one row per finding</caption>'
            '<thead><tr><th scope="col">Finding</th><th scope="col">Fix</th><th scope="col">Affected</th></tr></thead><tbody>'
            + "".join(
                f'<tr><td>{f"<b>{_escape(_statement_label(r, 3))}</b> " if r["products"] else ""}'
                f'<a href="{prefix}entries/{_escape(r["entry_id"])}/">{_escape(r["title"])}</a></td>'
                + cell("Fix", r["fixed"]) + cell("Affected", r["affected"]) + "</tr>" for r in part)
            + "</tbody></table></div>")
    head, rest = rows[:CVE_FINDINGS_OPEN], rows[CVE_FINDINGS_OPEN:]
    named = ", ".join(_unique([_statement_label(r, 1) for r in rest]))
    return (
        '<section class="esec" aria-labelledby="by-finding"><h2 class="esec-h" id="by-finding">Fix and affected versions per finding '
        f'<span class="esec-n">{len(rows)}</span></h2>{table(head)}'
        + (_fold(f'{len(rest)} more: <span class="muted">{_escape(named)}</span>', table(rest)) if rest else "") + "</section>")


ENTITY_ROWS_OPEN = 6


def _is_subject_product(entity: dict[str, Any], entry: dict[str, Any]) -> bool:
    """A finding is about a product when its title names it or it leads the
    affected list. One product of twenty in a round-up is no subject."""
    names = {_text_key(str(n)) for n in [entity.get("title"), *(entity.get("aliases") or [])] if n}
    said = _text_key(f'{entry.get("title") or ""} {entry.get("headline") or ""}')
    first = _text_key(str((entry.get("affected_products") or [""])[0]))
    return any(n and (n in said or n == first) for n in names)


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


def render_entity_intel(entity: dict[str, Any], subject_entries: list[dict[str, Any]],
                        *, prefix: str) -> str:
    """What to do about the entity, from the entries ABOUT it: the tasks and
    the guidance lines of the finding that changed last, every other
    finding's behind one fold each. "" when no entry carries either. Only a
    CVE page says "Do now". On every other page the tasks are those of the
    findings, one sentence each, and a product page takes none from a
    finding where the product is one of many."""
    is_cve = (entity.get("type") or "").lower() == "cve"
    if (entity.get("type") or "").lower() == "product":
        subject_entries = [_tasks_for_product(entity, e) for e in subject_entries if _is_subject_product(entity, e)]
    head = "Do now" if is_cve else f'Tasks from findings about {_escape(str(entity.get("title") or ""))}'
    by_change = sorted(subject_entries, key=lambda x: (entry_last_changed_at(x), x["id"]), reverse=True)

    def dated(e: dict[str, Any]) -> str:
        return f"changed {entry_last_changed_at(e)[:10]}"
    with_tasks = [e for e in by_change if entry_tasks(e)]
    out = ""
    if with_tasks:
        lead, older = with_tasks[0], with_tasks[1:]
        n_old = sum(len(entry_tasks(e)) for e in older)
        out += (
            f'<section class="{"edo" if is_cve else "esec edo-b"}" aria-label="Tasks"><h2{"" if is_cve else ' class="esec-h"'}>{head}</h2>'
            f'<ul class="action-list">{render_task_group(lead, prefix=prefix, stamp=dated(lead), brief=not is_cve)}</ul>'
            + (_fold(f'{_plural(n_old, "older task")} <span class="muted">check the date before you act</span>',
                     '<ul class="action-list">'
                     + "".join(render_task_group(e, prefix=prefix, stamp=dated(e), brief=not is_cve) for e in older) + "</ul>")
               if older else "") + "</section>")
    guided = []
    for e in by_change:
        parts = reader_view.split_analysis(e)
        # An entry without a takeaway still tells a defender what changes:
        # its first task. The lead's tasks already stand in the box above.
        if not parts["takeaway"] and entry_tasks(e) and (not with_tasks or e is not with_tasks[0]):
            parts["takeaway"] = entry_tasks(e)[0]
        lines = render_labelled_lines(e, parts, prefix=prefix)
        if lines:
            guided.append((e, lines))
    if guided:
        lead, lines = guided[0]
        out += (
            f'<section class="esec" aria-label="Guidance"><p class="from muted">From '
            f'<a href="{prefix}{entry_url_path(lead)}">{_escape(_entry_name(lead))}</a>, {dated(lead)}</p>{lines}'
            + (_fold(f'Guidance from {_plural(len(guided) - 1, "other finding")}', "".join(
                f'<section class="esec"><p class="from"><a href="{prefix}{entry_url_path(e)}">{_escape(_entry_name(e))}</a> '
                f'<span class="muted">{dated(e)}</span></p>{ln}</section>' for e, ln in guided[1:]))
               if guided[1:] else "") + "</section>")
    return f'<div class="entity-intel">{out}</div>' if out else ""


def render_entity_findings(entity: dict[str, Any], subject_entries: list[dict[str, Any]], *,
                           prefix: str, empty_text: str) -> str:
    """Every entry on file for the entity as feed rows, last changed first:
    the newest few open, the older ones and the entries that only mention
    the entity behind folds."""
    title = str((entity.get("key") if entity.get("type") == "cve" else entity.get("title")) or "")

    def row(e: dict[str, Any]) -> str:
        hit = reader_view.latest_change(e)
        return render_feed_row(e, "new", prefix=prefix, filterable=True, rec=hit[0] if hit else None,
                               change=hit[1] if hit else None)
    ordered = sorted(subject_entries, key=lambda e: (reader_view.feed_at(e), e["id"]), reverse=True)
    head, rest = ordered, []
    if len(ordered) - ENTITY_ROWS_OPEN >= 2:
        head, rest = ordered[:ENTITY_ROWS_OPEN], ordered[ENTITY_ROWS_OPEN:]
    mentions = "".join(
        f'<li class="qrow"><a class="row-t" href="{prefix}entries/{_escape(str(a.get("entry_id") or ""))}/">'
        f'{_escape(str(a.get("entry_title") or a.get("entry_id") or ""))}</a>'
        f'<span class="row-w">{_escape(str(a.get("date") or ""))}</span></li>'
        for a in sorted(entity.get("appearances") or [], key=lambda a: str(a.get("entry_id") or ""), reverse=True)
        if a.get("mention"))
    n_m = mentions.count("<li")
    return (
        f'<section class="esec" id="findings"><h2 class="esec-h">Findings <span class="esec-n">{len(ordered)}</span></h2>'
        + ("".join(row(e) for e in head) if ordered else f'<p class="muted">{_escape(empty_text)}</p>')
        + (_fold(f"{len(rest)} older findings", "".join(row(e) for e in rest)) if rest else "")
        + ("" if not mentions else
           f'<p class="muted mention-1">One finding names {_escape(title)} in passing:</p><ul class="qlist">{mentions}</ul>'
           if n_m == 1 else
           _fold(f'{n_m} mentions <span class="muted">findings that name {_escape(title)} in passing</span>',
                 f'<ul class="qlist">{mentions}</ul>')) + "</section>")


CVE_INTRO_CHARS = 120
CVE_TITLE_CHARS = 60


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
    """Single renderer for every entity type · CVE + every registry type
    (actor, campaign, malware, tool, incident, report, trend, policy,
    product). Laid out for the analyst who pivots here to decide what to
    do: header, fact strip, tasks and guidance of the finding that changed
    last, every finding as a feed row, then relationships, pivots, the
    ATT&CK profile, co-occurrence, coverage statistics and the cited
    sources, the last four folded. An actor, a campaign, malware or a tool
    starts with its ATT&CK profile and relationships instead and has the
    tasks after the findings. This function also renders every CVE page:
    the parts of its `body` stand in reading order, so a new section is one
    more `{…}` line there. `triage` is a CVE's record of cve_history.build:
    its timeline stands after the tasks of an entry, else before the rest,
    `names` a product's CPE and package URLs. `prod_aliases` is the build's
    one product alias index (built here when omitted)."""
    etype = (entity.get("type") or "").lower()
    title = entity.get("title") or entity.get("key") or "Untitled"
    key = entity.get("key") or ""
    apps = sorted(entity.get("appearances", []) or [],
                  key=lambda a: (a.get("date") or "", a.get("entry_id") or ""),
                  reverse=True)
    citations = entity.get("citations", []) or []
    # Entries that key the entity drive every aggregate on this page; a
    # passing prose mention only earns a line in the closed mentions list.
    subject_entries = _entity_subject_entries(entity, matching_entries or [])
    n_mentions = sum(1 for a in apps if a.get("mention"))

    # --- Coverage over time -------------------------------------------
    spark_values = [float(c) for _, c in _fill_weekly_timeline(entity.get("weekly_buckets", []) or [])]
    spark_html = _ops_svg_sparkline(
        spark_values, label=f"Weekly mention count for {title}", width=240, height=42,
    ) if len(spark_values) > 1 else ""
    sd = entity.get("section_distribution", {}) or {}
    src_dist = entity.get("source_distribution", {}) or {}

    intel_html = render_entity_intel(entity, subject_entries, prefix=prefix)
    # --- Section distribution (labelled rank bars) ---------------------
    section_block = ""
    if sd:
        items_sorted = sorted(sd.items(), key=lambda kv: -kv[1])
        max_v = max(v for _, v in items_sorted) or 1
        bar_rows = "".join(
            f'<li class="rankbar">'
            f'<span class="rankbar__label">{_escape(SECTION_SHORT.get(k, k) or "·")}</span>'
            f'<span class="rankbar__track"><span class="rankbar__fill" style="width:{max(4, round(v / max_v * 100))}%"></span></span>'
            f'<span class="rankbar__value mono">{v}</span></li>'
            for k, v in items_sorted
        )
        section_block = (
            '<div class="ops-section">'
            '<h3 class="section-head">Where this entity is cited</h3>'
            '<div class="ops-charts-row">'
            '<div class="ops-chart-card">'
            f'<ul class="rankbar-list">{bar_rows}</ul>'
            "</div></div></div>"
        )

    # --- Source distribution donut --------------------------------------
    donut_block = ""
    if src_dist:
        items_sorted = sorted(src_dist.items(), key=lambda kv: -kv[1])
        head, tail = items_sorted[:8], items_sorted[8:]
        if tail:
            head.append(("other", sum(v for _, v in tail)))
        assigned: dict[str, str] = {}
        # "other" (the folded tail) always renders neutral so it never
        # collides with a real host's categorical colour.
        slices = [
            (k, float(v),
             "var(--text-muted)" if k == "other" else _entity_palette_color(k, assigned))
            for k, v in head
        ]
        donut_html = _ops_svg_donut(slices, size=140, label="Source distribution")
        donut_block = (
            '<div class="ops-section">'
            '<h3 class="section-head">Source distribution</h3>'
            f'<div class="ops-chart-card">{donut_html}</div>'
            "</div>"
        )

    # --- Relationships (curated typed edges) ----------------------------
    graph_url = f'{prefix}graph/?focus={urllib.parse.quote(entity["key"], safe="")}'
    relation_rows = entity.get("relation_rows", []) or []
    relations_block = ""
    if relation_rows:
        grouped: dict[str, list[dict[str, Any]]] = {}
        for r in relation_rows:
            grouped.setdefault(r["label"], []).append(r)
        group_html: list[str] = []
        for label, rows_g in grouped.items():
            items: list[str] = []
            for r in rows_g:
                other_url = f'{prefix}entities/{urllib.parse.quote(r["key"], safe="")}/'
                src = r.get("source") or ""
                src_html = (
                    f' · <a class="mono" href="{prefix}entries/{_escape(str(src))}/" '
                    f'title="Entry whose cited reporting establishes this relationship">{_escape(str(src).split("/", 1)[0])}</a>'
                    if src else ""
                )
                note_html = (
                    f'<div class="muted" style="font-size:var(--fs-13)">{_escape(str(r["note"]))}</div>'
                    if r.get("note") else ""
                )
                items.append(
                    "<li>"
                    f'<span><a class="e-title" href="{other_url}">{_escape(r["title"])}</a>'
                    f'<div class="e-meta"><span class="e-tag e-tag--{_escape((r.get("type") or "none"))}">{_escape(_type_word(r.get("type") or "")) or NO_VALUE}</span>'
                    f'<span class="muted">stated in{src_html.replace(" · ", " ", 1)}</span></div>'
                    f"{note_html}</span></li>"
                )
            group_html.append(
                f'<h3 class="rel-group-head">{_escape(label)}</h3>'
                f'<ul class="entity-list">{"".join(items)}</ul>'
            )
        relations_block = (
            '<section class="esec"><h2 class="esec-h">Connected to '
            f'<a class="mini-btn" href="{graph_url}">Open in the graph</a></h2>'
            + "".join(group_html) + "</section>"
        )

    # --- Co-occurring entities (derived) ---------------------------------
    related = entity.get("related_entities", []) or []
    related_block = ""
    if related:
        rows: list[str] = []
        for r in related:
            other_url = f'{prefix}entities/{urllib.parse.quote(r["key"], safe="")}/'
            curated_badge = (
                '<span class="badge badge--accent" title="Also connected by a typed relationship above">linked</span>'
                if r.get("curated") else ""
            )
            count_marker = (
                f'<span class="e-apps" title="Number of entries where both entities co-appear">×{r["count"]}</span>'
                if r.get("count") else ""
            )
            rows.append(
                "<li>"
                f'<span><a class="e-title" href="{other_url}">{_escape(r["title"])}</a>'
                f"{count_marker}"
                f'<div class="e-meta"><span class="e-tag e-tag--{_escape((r.get("type") or "none"))}">{_escape(_type_word(r.get("type") or "")) or NO_VALUE}</span>'
                f"{curated_badge}</div>"
                "</span></li>"
            )
        related_block = (
            '<section class="esec">' + _fold(
                f'Named in the same findings <span class="muted">{len(rows)}, no stated connection</span>',
                f'<ul class="entity-list">{"".join(rows)}</ul>', "fold--sec") + "</section>"
        )
    if not relations_block and not related_block:
        related_block = (
            '<p class="muted" style="margin-top:1.2rem">'
            f'<a class="mini-btn" href="{graph_url}">Open in the graph</a></p>'
        )

    # --- Cited sources ---------------------------------------------------
    primary_host = host_of(entity.get("primary_source_url", "") or "")
    cite_items: list[str] = []
    for c in sorted(citations, key=lambda c: ((c.get("host") or "") != primary_host,
                                              c.get("host") or "", c.get("url") or "")):
        h = c.get("host") or ""
        record = content_model.is_cve_record(c.get("url"))
        is_primary = bool(primary_host) and h == primary_host and not record
        source_id = c.get("source_id")
        cite_url = _safe_url(c.get("url", ""))
        eids = c.get("entry_ids") or []
        entry_links = ", ".join(
            f'<a href="{prefix}entries/{_escape(eid)}/" class="mono">{_escape(eid.split("/", 1)[0])}</a>'
            for eid in sorted(set(eids), reverse=True)[:6]
        )
        cite_items.append(
            '<li class="cite">'
            f'<a class="cite-link" href="{_escape(cite_url)}" target="_blank" rel="noopener noreferrer">'
            f'<span class="cite-host">{_escape(h)}</span>'
            + ('<span class="badge badge--accent" title="Primary source recorded by the agent">primary</span>' if is_primary else "")
            + (f'<span class="badge">{_escape(content_model.CVE_RECORD_LABEL)}</span>' if record else "")
            + f'<span class="cite-label">{_escape(c.get("label") or c.get("url", ""))}</span>'
            f'<span class="cite-url muted">{_escape(c.get("url", ""))}</span>'
            "</a>"
            '<div class="cite-meta muted">'
            + (f'<a href="{prefix}sources/{urllib.parse.quote(source_id, safe="")}/">source profile</a> · '
               if source_id and (source_id in _SOURCE_PAGE_IDS or not _SOURCE_PAGE_IDS) else "")
            + "cited in " + (entry_links or '<span class="muted">–</span>')
            + "</div></li>"
        )
    citations_block = ""
    if cite_items:
        n_cited = sum(1 for c in citations if not content_model.is_cve_record(c.get("url")))
        citations_block = (
            '<details class="cite-details">'
            f'<summary class="section-head">All cited sources <span class="verif-count">({n_cited})</span></summary>'
            f'<ul class="cite-list">{"".join(cite_items)}</ul>'
            "</details>"
        )

    # --- External references (CVE only) --------------------------------
    ext_block = ""
    if entity.get("external_refs"):
        ext_links = " · ".join(
            f'<a href="{_escape(_safe_url(r["url"]))}" target="_blank" rel="noopener noreferrer">{_escape(r["label"])}</a>'
            for r in entity["external_refs"]
        )
        ext_block = (
            '<h3 style="margin-top:1.2rem">External references</h3>'
            f"<p>{ext_links}</p>"
        )

    # --- Header ----------------------------------------------------------
    # Verification flags are context, not alarms — neutral badge styling.
    # A flag means at least one referencing entry carries it, so the badge
    # says so: a bare "single-source" beside a product with 67 sources read
    # as a verdict on the whole record (site review 2026-12-06).
    flag_badges = verification_flag_badges(entity.get("flags"), suffix=" findings")
    # A CVE page is headed by its id, the name people search and paste. The
    # description on file follows in one line, a long one in full in a fold.
    is_cve = etype == "cve"
    about = str(entity.get("summary") or (title if is_cve and title != key else ""))
    intro = _clip_words(about, CVE_INTRO_CHARS) if is_cve else about
    summary_html = (f'<p class="subtitle">{_escape(intro)}</p>' if intro else "") + (
        _fold("Full description", f'<p class="muted">{_escape(about)}</p>') if intro != about else "")
    heading = key if is_cve else title
    merged_html = ""
    if entity.get("merged_into"):
        target = entity["merged_into"]
        target_url = f'{prefix}entities/{urllib.parse.quote(target, safe="")}/'
        merged_html = (
            '<p class="subtitle"><span class="badge badge--accent">merged</span> '
            "This entity was merged into "
            f'<a href="{target_url}" class="mono">{_escape(target)}</a>; '
            "coverage continues there.</p>"
        )

    stats_html = "".join([
        f'<div class="ops-chart-card">{spark_html}</div>' if spark_html else "",
        _actor_timeline_strip(entity), section_block, donut_block])
    stats_block = _fold("Statistics", stats_html, "fold--sec") if stats_html else ""

    # --- Pivot chips: CVEs + affected products + tags --------------------
    # Aggregated across the entries ABOUT the entity so the page carries
    # every hunting pivot in one place, and a passing mention (an Oracle
    # advisory that recalls Cl0p's history) never lends its products or
    # CVEs to the entity. ATT&CK has its own collapsed section below.
    prod_counts: dict[str, int] = {}
    tag_counts: dict[str, int] = {}
    cve_counts: dict[str, int] = {}
    cve_exploited: set[str] = set()
    release_counts: dict[str, int] = {}
    for me in subject_entries:
        for cv in me.get("cves") or []:
            if not isinstance(cv, dict) or not cv.get("id"):
                continue
            cid = str(cv["id"])
            cve_counts[cid] = cve_counts.get(cid, 0) + 1
            if any(str(st) in ("exploited", "cisa-kev") for st in (cv.get("status") or [])):
                cve_exploited.add(cid)
        for pr in me.get("affected_products") or []:
            pr = str(pr).strip()
            if pr:
                prod_counts[pr] = prod_counts.get(pr, 0) + 1
        for tg in me.get("tags") or []:
            tg = str(tg).strip()
            if tg:
                tag_counts[tg] = tag_counts.get(tg, 0) + 1

    def _chiprow(title: str, chips: list[str]) -> str:
        if not chips:
            return ""
        return (
            '<div class="pivot-group">'
            f'<span class="pivot-group__l">{_escape(title)}</span>'
            f'<div class="echips">{"".join(chips)}</div></div>'
        )

    # Affected products, as a pivot, answers "what does this actor/campaign
    # hit?" — a real question on every entity type EXCEPT a product, where
    # the same list would just be the other products named in the same
    # entries. That is co-occurrence, and the Co-occurring entities section
    # below already owns it. A product page shows its own metadata instead:
    # the release spellings the store actually used for it, and the CVEs
    # carried by the entries that named it.
    _reg = registry or {}
    _prod_aliases = (prod_aliases if prod_aliases is not None
                     else content_model.product_alias_index(_reg))
    prod_chips: list[str] = []
    for p, _n in sorted(prod_counts.items(), key=lambda kv: (-kv[1], kv[0])):
        pkey = content_model.resolve_entity_key(
            _reg, content_model.product_key(p, _prod_aliases))
        cnt = f' <span class="echip-n">×{_n}</span>' if _n > 1 else ""
        if etype == "product":
            # On a product page every string that resolves HERE is one of
            # this product's own covered releases; anything else is another
            # product and belongs to co-occurrence.
            if pkey == key:
                # the product's own name is the page title, not a release
                if str(p).strip().lower() != str(title).strip().lower():
                    release_counts[p] = _n
            continue
        if pkey and pkey in _reg:
            prod_chips.append(
                f'<a class="echip" href="{prefix}entities/'
                f'{urllib.parse.quote(pkey, safe="")}/">{_escape(p)}{cnt}</a>'
            )
        else:
            prod_chips.append(f'<span class="echip">{_escape(p)}{cnt}</span>')
        if len(prod_chips) >= 16:
            break

    # The exact `affected_products[]` spellings entries used for this
    # product: which releases the coverage actually names, rather than the
    # record's full alias list (which also carries merge instructions no
    # entry has used yet).
    release_chips = [
        f'<span class="echip">{_escape(r)}'
        + (f' <span class="echip-n">×{n}</span>' if n > 1 else "") + "</span>"
        for r, n in sorted(release_counts.items(), key=lambda kv: (-kv[1], kv[0]))
    ]
    # Aliases the reader has not already met as a covered release: on a
    # product page the record's aliases ARE release spellings, and repeating
    # the ones the Releases-covered row lists (with counts, and with the
    # evidence behind them) would say the same thing twice. What survives is
    # the genuinely new information: the spellings this record answers to
    # that no entry has used yet.
    _shown = {r.lower() for r in release_counts}
    _extra_aliases = [a for a in (entity.get("aliases") or [])
                      if str(a).lower() not in _shown]
    alias_html = ""
    if etype == "product":
        alias_html = cve_stream.names_html(names, _extra_aliases)
    elif _extra_aliases:
        alias_html = (
            '<p class="muted">Aliases: '
            + ", ".join(_escape(a) for a in _extra_aliases)
            + "</p>"
        )

    # Every CVE the coverage carries, exploited ones first: "what is
    # known-broken in this product?" and "what does this actor exploit?"
    # in one row. A CVE page skips it (the row would be itself plus the
    # CVEs that merely share its entries).
    cve_chips = [] if etype == "cve" else [
        f'<a class="echip{" echip--exp" if c in cve_exploited else ""}" '
        f'href="{prefix}entities/{_escape(c)}/"'
        + (' title="Reported exploited"' if c in cve_exploited else "")
        + f">{_escape(c)}"
        + (f' <span class="echip-n">×{n}</span>' if n > 1 else "") + "</a>"
        for c, n in sorted(cve_counts.items(),
                           key=lambda kv: (kv[0] not in cve_exploited, -kv[1], kv[0]))[:24]
    ]
    tag_chips = [
        f'<a class="echip" href="{prefix}tags/{_escape(tg)}/">{_escape(tg)}'
        + (f' <span class="echip-n">×{n}</span>' if n > 1 else "") + "</a>"
        for tg, n in sorted(tag_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:16]
    ]
    pivot_block = ""
    pivot_rows = (
        _chiprow("CVEs (exploited first)" if cve_exploited else "CVEs", cve_chips)
        + _chiprow("Releases covered", release_chips)
        + _chiprow("Affected products", prod_chips)
        + _chiprow("Tags", tag_chips)
    )
    if pivot_rows:
        pivot_block = (
            '<div class="pivot-panel">'
            f'<h2 class="esec-h">{"Named together with it" if is_cve else "CVEs, products and topics"}</h2>'
            f"{pivot_rows}</div>"
        )

    # The reader's watch list (app.js, this browser only): a tombstone never
    # matches an entry, so a merged record offers no button.
    watch_btn = "" if (entity.get("merged_into") or not key) else (
        f'<button class="watch-btn" type="button" data-watch-key="{_escape(key)}" '
        f'data-watch-label="{_escape(title)}" aria-pressed="false" hidden>Watch</button>'
    )
    # Who acts, or what is used: how it works comes first, then the findings,
    # then the tasks. A product, a CVE and the rest start with what to do.
    actor_like = etype in ("actor", "campaign", "malware", "tool")
    how_block = render_entity_attack_section(entity, prefix=prefix, open_=actor_like,
                                             by_id=entries_by_id)
    triage_block = mask_secrets(cve_history.render_block(triage, prefix=prefix, site_url=site_url, run_url=_run_path)) if triage else ""
    covered = bool(triage) and triage["state"] == "entry"
    body = f"""
<div class="ent-head"><h1>{_escape(heading)}</h1>{watch_btn}</div>
{summary_html}
<p class="est">{'' if is_cve else f'<span>{_escape(_type_word(etype) or "Entity")}</span>'}{flag_badges}</p>
{merged_html}
{alias_html}

{render_fact_strip(entity_facts(entity, subject_entries, prefix=prefix, triage=triage))}
{"" if covered else triage_block}
{(how_block + relations_block) if actor_like else intel_html}
{render_cve_by_finding(cve_statements(key, subject_entries), prefix=prefix) if is_cve else ""}
{triage_block if covered else ""}

{render_entity_findings(
    entity, subject_entries, prefix=prefix,
    empty_text=(
        f"No finding is about {'this CVE' if is_cve else 'this ' + (_type_word(etype) or 'entity').lower()} yet."
    ))}

{(intel_html) if actor_like else relations_block}

{pivot_block}

{'' if actor_like else how_block}

{related_block}
{stats_block}
{ext_block}
{citations_block}
"""
    ent_items = [
        (site_url + entry_url_path(e), e.get("title") or e["id"])
        for e in subject_entries
    ]
    page_title = (f"{key}: {_clip_words(title, CVE_TITLE_CHARS)}" if title != key else key) if is_cve else title
    page_title += f" · {SITE_NAME}"
    section = ("CVEs", "cves/") if is_cve else ("Entities", "entities/")
    return base_template(
        title=page_title,
        active_page=section[1].rstrip("/"),
        description=_clip_words(f"{key}: {about}" if is_cve and about else about or title, 280),
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        seo={
            # A record no entry is about or names (a CVE on file from a
            # retired entry, a registry key whose entries were folded) keeps
            # its page for inbound links but stays out of search indexes.
            **({} if entity.get("appearances") else {"robots": "noindex, follow"}),
            "breadcrumb": [
                (SITE_NAME, site_url),
                (section[0], site_url + section[1]),
                (heading, canonical),
            ],
            "json_ld": [
                _ld_collection(
                    name=page_title,
                    description=(entity.get("summary") or title)[:280],
                    canonical=canonical,
                    site_url=site_url,
                    items=ent_items,
                )
            ],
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


def _attack_lifecycle_badge(tid: str) -> str:
    rec = ATTACK_TECHNIQUES.get(tid) or {}
    if rec.get("revoked"):
        fwd = rec.get("revoked_by")
        return (f'<span class="badge badge--low" title="Revoked by MITRE'
                + (f'; superseded by {_escape(str(fwd))}' if fwd else "")
                + '">revoked</span>')
    if rec.get("deprecated"):
        return '<span class="badge badge--low" title="Deprecated by MITRE">deprecated</span>'
    return ""


def render_entity_attack_section(entity: dict[str, Any], *, prefix: str, open_: bool = False,
                                 by_id: dict[str, dict[str, Any]] | None = None) -> str:
    """The entity page's `ATT&CK techniques` section: evidence-bound TTPs
    grouped by tactic (matrix order), each with the pinned release's
    definition and the entries that support it, plus the Navigator-layer
    export and a jump into the overlap matrix.

    Collapsed by default (`open_` on an actor page, where it answers the
    first question): the profile is a reference for the hunter who
    wants it, not the first thing a reader deciding what to do has to
    scroll past. The closed summary names the technique count and the
    number of tactics. Opened, it shows one line per tactic with its
    technique names, then the per-technique definitions and evidence."""
    tech: dict[str, list[str]] = entity.get("techniques") or {}
    if not tech or not ATTACK_TECHNIQUES:
        return ""
    key = str(entity.get("key") or "")
    evidence_entries = {eid for eids in tech.values() for eid in eids}
    groups = group_techniques_by_tactic(list(tech))
    group_blocks: list[str] = []
    for tac, tids in groups:
        rows: list[str] = []
        for tid in tids:
            rec = ATTACK_TECHNIQUES.get(tid) or {}
            eids = sorted(set(tech.get(tid) or []), reverse=True)
            entry_links = _evidence_list(eids, by_id or {}, prefix=prefix, cap=6)
            mitre_link = (
                f'<p class="muted"><a href="{_escape(_safe_url(str(rec.get("url") or "")))}" target="_blank" '
                f'rel="noopener noreferrer">MITRE page</a></p>'
            ) if rec.get("url") else ""
            definition = str(rec.get("definition") or "").strip()
            def_html = f"<p>{_escape(definition)}</p>" if definition else ""
            rows.append(
                '<details class="atk-row">'
                f'<summary><span class="mono atk-id">{_escape(tid)}</span>'
                f'<span class="atk-name">{_escape(attack_technique_label(tid))}</span>'
                f'<span class="badge badge--low" title="Findings that show this technique">×{len(eids)}</span>'
                f"{_attack_lifecycle_badge(tid)}</summary>"
                f'<div class="atk-def">{def_html}'
                f'{entry_links}{mitre_link}'
                "</div></details>"
            )
        group_blocks.append(
            '<div class="atk-group">'
            f'<h3 class="atk-tactic">{_escape(str(tac.get("name") or ""))}'
            + (f' <span class="mono muted">{_escape(str(tac.get("id") or ""))}</span>'
               if tac.get("id") else "")
            + f"</h3>{''.join(rows)}</div>"
        )
    matrix_href = f'{prefix}attack/?sel={urllib.parse.quote(key, safe="")}'
    tactic_lines = "".join(
        '<li><span class="atk-brief__tac">' + _escape(str(tac.get("name") or "")) + "</span>"
        + '<span class="atk-brief__techs">'
        + " · ".join(f'<span class="mono">{_escape(tid)}</span> {_escape(attack_technique_label(tid))}' for tid in tids)
        + "</span></li>"
        for tac, tids in groups
    )
    n_tac = len(groups)
    return (
        f'<details class="ops-section atk-details" id="attack"{" open" if open_ else ""}>'
        '<summary class="section-head">ATT&amp;CK techniques '
        f'<span class="verif-count">({len(tech)} across {n_tac} '
        f"tactic{'s' if n_tac != 1 else ''})</span></summary>"
        '<p class="muted" style="margin-top:0.3rem">'
        f"From {_plural(len(evidence_entries), 'finding')}, MITRE ATT&CK v{_escape(ATTACK_VERSION)}. "
        f'<a href="{_escape(matrix_href)}">Compare on the matrix</a>, '
        '<a href="attack-layer.json" download>Navigator layer (JSON)</a>'
        "</p>"
        f'<ul class="atk-brief">{tactic_lines}</ul>'
        + _fold("Definitions and evidence", "".join(group_blocks))
        + "</details>"
    )


def attack_navigator_layer(entity: dict[str, Any]) -> dict[str, Any] | None:
    """An ATT&CK Navigator layer (layer format 4.5) for one entity's
    evidence-bound techniques — score = number of published entries mapping
    the technique; comments carry the entry ids. Importable at
    https://mitre-attack.github.io/attack-navigator/ ."""
    tech: dict[str, list[str]] = entity.get("techniques") or {}
    if not tech or not ATTACK_VERSION:
        return None
    max_score = max(len(v) for v in tech.values())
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
    ATTACK_WINDOW_LAYERS window that maps at least one technique. A
    detection engineer lays the window's layer over their own coverage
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
                                        "title": text, "techniques": dict(usage)})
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


def _evidence_list(eids: list[str], by_id: dict[str, dict[str, Any]], *, prefix: str, cap: int) -> str:
    """The findings behind a mapping, newest first, by headline and date."""
    def one(eid: str) -> str:
        e = by_id.get(eid)
        return (f'<li><a href="{prefix}entries/{_escape(eid)}/">{_escape(_entry_name(e) if e else eid)}</a> '
                f'<span class="muted">{_escape(eid[:10])}</span></li>')
    return (f'<ul class="atk-ev">{"".join(one(x) for x in eids[:cap])}'
            + (f'<li class="muted">and {len(eids) - cap} older</li>' if len(eids) > cap else "") + "</ul>") if eids else ""


def build_search_index(*, day_pages: Any, days: dict[str, list[dict[str, Any]]], entries: list[dict[str, Any]],
                       entities: list[dict[str, Any]], attack_usage: dict[str, list[str]],
                       sources: list[dict[str, Any]], history_rows: list[dict[str, Any]] = (),
                       states: dict[str, str] | None = None) -> list[dict[str, Any]]:
    """data/search.json, one row per page. `title` is the name the page
    carries, `meta` the grey line of a result, `text` more words to find a
    finding by, `at` the day it last changed and `hot` 1 when it is
    critical or exploited. search.js ranks by kind, then by these.
    `history_rows` are the CVEs without an entry (cve_history.index_row),
    `states` their triage state in words. A lead or a drop is never hot."""
    idx: list[dict[str, Any]] = []
    for day in sorted(day_pages, reverse=True):
        day_ops = days.get(day, [])
        tldr = select_tldr_entries(day_ops, cap=1)
        idx.append({
            "kind": "day", "id": day, "title": f"Daily brief {day}",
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
                                          reader_view.fix_state(e)[0] if e.get("cves") else "", at) if x),
            "at": at, "hot": int(exploited or _pri_of(e) == "critical"),
            "route": entry_url_path(e),
            "tags": list(e.get("tags") or [])[:4] + entry_cve_ids(e)[:4],
        })
    for ent in entities:
        cve = ent.get("type") == "cve"
        exploited = bool((ent.get("cve_facts") or {}).get("exploited"))
        listed = cve and ent["key"] in _KEV["listed"]
        title = ent.get("title") or ent["key"]
        last = str(ent.get("last_covered") or "")[:10]
        idx.append({
            "kind": "entity", "id": ent["key"],
            "title": f"{ent['key']}: {_clip_words(title, 120)}" if cve and title != ent["key"] else title,
            "hint": "", "meta": ", ".join(x for x in (
                _type_word(ent.get("type")), "exploited" if exploited else "in CISA KEV" if listed else "", f"last finding {last}" if last else "") if x),
            "at": last, "hot": int(exploited or listed),
            "route": f"entities/{urllib.parse.quote(ent['key'], safe='')}/",
            "tags": [ent.get("type") or ""] + (ent.get("flags") or []),
        })
    for row in history_rows:
        idx.append({
            "kind": "entity", "id": row["id"], "title": f"{row['id']}: {row['title']}" if row["title"] else row["id"],
            "hint": "", "meta": f"{_type_word('cve')}, {(states or {}).get(row['id'], '').lower()}, not reviewed, {row['last_covered']}",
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
    """/attack/ — the Navigator-style coverage matrix. Server-rendered:
    the full enterprise matrix in official tactic order, cells heat-shaded
    by store-wide entry coverage, plus a per-technique evidence directory
    (definitions, entities, entries) that doubles as the no-JS fallback.
    assets/js/attack.js adds the interactive part: multi-select entities
    (actors / campaigns / malware / CVEs) and shade the matrix by how many
    of the selection use each technique — ATT&CK-Navigator-layer semantics
    without leaving the site. `attack_usage` is {technique id: [entry ids]}
    across the whole store. The matrix opens on the findings with activity
    after `since` (30 days), attack.js switches it to the whole store: each
    cell carries both counts."""
    by_id = entries_by_id or {}
    recent = {eid for eid, e in by_id.items() if (content_model.entry_activity_ts(e) or "") >= since}
    if not ATTACK_TECHNIQUES:
        body = (
            "<h1>ATT&CK coverage matrix</h1>"
            '<p class="subtitle">The pinned ATT&CK dataset '
            "(<code>attack/enterprise-attack.json</code>) is missing; run "
            "<code>python3 tools/attack_data.py --update</code>.</p>"
        )
        return base_template(
            title="ATT&CK matrix", description="ATT&CK coverage matrix.",
            body=body, canonical=canonical, site_url=site_url,
            cachebust=cachebust, home_relative_prefix=prefix,
        )

    active = {
        tid: rec for tid, rec in ATTACK_TECHNIQUES.items()
        if not rec.get("revoked") and not rec.get("deprecated")
    }
    children: dict[str, list[str]] = defaultdict(list)
    for tid, rec in active.items():
        if rec.get("subtechnique") and rec.get("parent"):
            children[str(rec["parent"])].append(tid)

    def rollup_entries(parent: str) -> set[str]:
        out = set(attack_usage.get(parent) or [])
        for sub in children.get(parent, []):
            out.update(attack_usage.get(sub) or [])
        return out

    def heat_class(n: int) -> str:
        # Log steps: 1, 2 to 7, 8 to 31, 32 to 127, 128 and more. attack.js
        # uses the same ones.
        return "h" + str(sum(n >= x for x in (1, 2, 8, 32, 128)))

    # --- The matrix ------------------------------------------------------
    covered_parents = 0
    columns: list[str] = []
    for tac in ATTACK_TACTICS:
        short = tac["shortname"]
        parents = sorted(
            (tid for tid, rec in active.items()
             if not rec.get("subtechnique") and short in (rec.get("tactics") or [])),
            key=lambda t: str(active[t].get("name") or t).lower(),
        )
        cells: list[str] = []
        col_covered = 0
        for tid in parents:
            rec = active[tid]
            ever = rollup_entries(tid)
            n_all, n = len(ever), len(ever & recent) if recent else len(ever)
            if n_all:
                col_covered += 1
            subs = children.get(tid, [])
            covered_subs = sum(1 for s in subs if attack_usage.get(s))
            sub_hint = (
                f'<span class="atk-sub" title="{covered_subs} of {len(subs)} sub-techniques seen">'
                f"▸{covered_subs}/{len(subs)}</span>"
            ) if subs else ""
            tooltip = str(rec.get("definition") or "")[:220]
            # Only a technique with published evidence has a row in the
            # directory below, so only that cell is a link. The rest stay
            # spans: an anchor to an id that is not on the page is a dead
            # click, not a navigation.
            has_row = tid in attack_usage
            cell_tag = (f'<a class="atk-cell {heat_class(n)}" href="#{_escape(tid)}"'
                        if has_row else f'<span class="atk-cell {heat_class(n)}"')
            cells.append(
                f'{cell_tag} '
                f'data-tid="{_escape(tid)}" data-n="{n}" data-all="{n_all}" data-subs="{_escape(",".join(subs))}" '
                f'title="{_escape(tooltip)}">'
                f'<span class="atk-cell-name">{_escape(str(rec.get("name") or tid))}</span>'
                f'<span class="atk-cell-meta"><span class="mono">{_escape(tid)}</span>'
                + f'<span class="atk-count" title="Findings with this technique or a sub-technique">{n or ""}</span>'
                + f"{sub_hint}</span>"
                '<span class="atk-dots" data-dots></span>'
                + ("</a>" if has_row else "</span>")
            )
        covered_parents += col_covered
        columns.append(
            '<div class="atk-col">'
            f'<div class="atk-colhead"><b>{_escape(str(tac.get("name") or ""))}</b>'
            f'<span class="muted">{col_covered}/{len(parents)} · <span class="mono">{_escape(str(tac.get("id") or ""))}</span></span>'
            f"</div>{''.join(cells)}</div>"
        )

    # --- Per-technique evidence directory (no-JS fallback + anchors) -----
    ent_by_tid: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for ent in entities_list:
        if ent.get("merged_into"):
            continue
        for tid, eids in (ent.get("techniques") or {}).items():
            ent_by_tid[tid].append({"ent": ent, "count": len(set(eids))})
    directory_blocks: list[str] = []
    # A technique that belongs to several tactics gets one row per tactic.
    # The first row keeps the bare `#T1078` anchor the matrix links to; the
    # repeats are namespaced by tactic so no id is claimed twice.
    dir_anchors: set[str] = set()
    for tac, tids in group_techniques_by_tactic(sorted(attack_usage)):
        rows: list[str] = []
        for tid in tids:
            rec = ATTACK_TECHNIQUES.get(tid) or {}
            eids = sorted(set(attack_usage.get(tid) or []), reverse=True)
            holders = sorted(ent_by_tid.get(tid, []),
                             key=lambda r: (-r["count"], str(r["ent"].get("title") or "").lower()))
            chips = " ".join(
                f'<a class="echip" href="{prefix}entities/{urllib.parse.quote(str(h["ent"]["key"]), safe="")}/">'
                f'{_escape(str((h["ent"]["key"] if h["ent"].get("type") == "cve" else h["ent"].get("title")) or h["ent"]["key"]))}'
                f' <span class="mono">×{h["count"]}</span></a>'
                for h in holders[:8]
            ) + (f' <span class="muted">+{len(holders) - 8} more</span>' if len(holders) > 8 else "")
            entry_links = _evidence_list(eids, by_id, prefix=prefix, cap=5)
            definition = str(rec.get("definition") or "").strip()
            mitre_link = (
                f'<a href="{_escape(_safe_url(str(rec.get("url") or "")))}" target="_blank" '
                'rel="noopener noreferrer">MITRE page</a>'
            ) if rec.get("url") else ""
            row_anchor = _unique_anchor(
                tid if tid not in dir_anchors else f'{tid}-{tac.get("id") or "x"}',
                dir_anchors,
            )
            rows.append(
                f'<details class="atk-row" id="{_escape(row_anchor)}">'
                f'<summary><span class="mono atk-id">{_escape(tid)}</span>'
                f'<span class="atk-name">{_escape(attack_technique_label(tid))}</span>'
                f'<span class="badge badge--low">×{len(eids)}</span>'
                f"{_attack_lifecycle_badge(tid)}</summary>"
                f'<div class="atk-def">'
                + (f"<p>{_escape(definition)}</p>" if definition else "")
                + (f'<p class="atk-holders">{chips}</p>' if chips else "")
                + entry_links + (f'<p class="muted">{mitre_link}</p>' if mitre_link else "")
                + "</div></details>"
            )
        directory_blocks.append(
            '<div class="atk-group">'
            f'<h3 class="atk-tactic">{_escape(str(tac.get("name") or ""))}'
            + (f' <span class="mono muted">{_escape(str(tac.get("id") or ""))}</span>'
               if tac.get("id") else "")
            + f"</h3>{''.join(rows)}</div>"
        )

    n_active_parents = sum(1 for r in active.values() if not r.get("subtechnique"))
    n_covered = len([t for t in attack_usage if t in active])
    n_covered_subs = sum(
        1 for t in attack_usage if active.get(t, {}).get("subtechnique")
    )
    mapped_entities = [e for e in entities_list
                       if (e.get("techniques") and not e.get("merged_into"))]

    config = {
        "data_url": "data/attack.json",
        "max_selection": 8,
    }
    data_island = (
        '<script type="application/json" id="attack-config">'
        + _escape_json_island(json.dumps(config, sort_keys=True))
        + "</script>"
    )

    # Static Navigator layers of the brief's recent and store-wide
    # coverage (window_navigator_layers), written next to this page.
    layer_links = ""
    if window_layers:
        layer_links = " Navigator layers: " + ", ".join(
            f'<a href="{_escape(fname)}" download>{_escape(text)}</a>' for fname, text, _n in window_layers) + "."

    body = f"""
<h1>ATT&amp;CK matrix</h1>
<p class="subtitle">Which attacker techniques the findings show, and how often.</p>
{_page_help(
    "Darker means more findings. A technique counts when a finding maps it. ▸ says how many of its sub-techniques were seen. "
    "Select a cell to read what it is and which findings show it.",
    "An empty cell means that no finding here mapped the technique. It says nothing about whether attackers use it.",
    f"{n_covered} of {len(active)} techniques seen ({n_covered - n_covered_subs} of {n_active_parents} main, {n_covered_subs} sub), "
    f"{len(mapped_entities):,} entities mapped. MITRE ATT&amp;CK Enterprise v{_escape(ATTACK_VERSION)}, "
    f"{_escape(str(ATTACK.get('upstream_modified') or ''))[:10]}.{layer_links} Definitions © "
    '<a href="https://attack.mitre.org/resources/legal-and-branding/terms-of-use/" target="_blank" rel="noopener noreferrer">The MITRE Corporation</a>.')}

<div class="atk-picker panel" data-attack-picker hidden>
  <div class="atk-picker-head">
    <label for="atk-q"><strong>Compare</strong> up to 8 actors, campaigns, malware or CVEs</label>
    <div class="atk-modes" role="group" aria-label="Overlap mode">
      <button type="button" class="mini-btn active" data-atk-mode="any" title="Shade techniques used by at least one selected entity">Any of them</button>
      <button type="button" class="mini-btn" data-atk-mode="overlap" title="Shade only techniques shared by two or more selected entities">Two or more</button>
      <button type="button" class="mini-btn" data-atk-mode="all" title="Shade only techniques common to every selected entity">All of them</button>
    </div>
  </div>
  <input id="atk-q" type="search" autocomplete="off" spellcheck="false"
         placeholder="Actor, campaign, malware or CVE" />
  <ul class="atk-suggest" data-atk-suggest hidden></ul>
  <div class="atk-chips" data-atk-chips></div>
  <p class="atk-note" data-atk-note role="status" hidden></p>
  <div class="atk-picker-foot muted">
    <span data-atk-status aria-live="polite"></span>
    <button type="button" class="mini-btn" data-atk-export hidden
            title="Download the current selection as an ATT&CK Navigator layer (format {NAVIGATOR_LAYER_VERSION})">Export Navigator layer</button>
    <button type="button" class="mini-btn" data-atk-clear hidden>Clear</button>
  </div>
</div>
<div class="atk-legendbar">
  <div class="mini-seg" role="group" aria-label="Time span" data-atk-span hidden>
    <button type="button" class="active" aria-pressed="true" data-span="n">Last 30 days</button>
    <button type="button" aria-pressed="false" data-span="all">All findings</button>
  </div>
  <p class="muted atk-legend">
    <span data-atk-legend-heat>Findings:
     <span class="atk-swatch h1"></span>1 <span class="atk-swatch h2"></span>2 to 7
     <span class="atk-swatch h3"></span>8 to 31 <span class="atk-swatch h4"></span>32 to 127
     <span class="atk-swatch h5"></span>128 and more</span>
    <span data-atk-legend-cmp hidden><span class="atk-swatch atk-swatch--ol"></span>used by the selection
    <span class="atk-swatch atk-swatch--dim"></span>not mapped. The dots say by which one.</span>
  </p>
</div>
<div class="atk-matrix-wrap" tabindex="0" aria-label="ATT&CK matrix · scrollable in both directions">
  <div class="atk-matrix">{''.join(columns)}</div>
</div>

<dialog class="atk-sheet" data-atk-sheet aria-label="Technique"><button type="button" class="mini-btn" data-atk-sheet-close>Close</button><div data-atk-sheet-body></div></dialog>
<details class="fold fold--sec"><summary>Every technique seen, with its findings</summary>
{''.join(directory_blocks) or '<p class="muted">No finding maps a technique yet.</p>'}</details>
{data_island}
"""
    return base_template(
        title=f"ATT&CK matrix · {SITE_NAME}",
        description="Which MITRE ATT&CK techniques the findings show, how often, and by whom.",
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        active_page="attack",
        extra_head=f'<script defer src="{prefix}assets/js/attack.js?v={cachebust}"></script>',
        seo={
            "breadcrumb": [
                (SITE_NAME, site_url),
                ("ATT&CK matrix", canonical),
            ],
        },
    )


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
    """/graph/ — the interactive threat graph. Server-rendered fallback: a
    top-connected-entities directory (fully usable without JS); graph.js
    adds the canvas force-layout exploration surface."""
    nodes = graph_payload.get("nodes") or []
    edges = graph_payload.get("edges") or []
    deg: dict[str, int] = defaultdict(int)
    for e in edges:
        if e.get("kind") == "technique":
            continue
        deg[e["source"]] += 1
        deg[e["target"]] += 1
    ent_nodes = [n for n in nodes if n.get("kind") == "entity"]
    top = sorted(ent_nodes, key=lambda n: (-deg.get(n["id"], 0), n["label"].lower()))[:20]
    n_rel = sum(1 for e in edges if e.get("kind") == "relation")
    n_co = sum(1 for e in edges if e.get("kind") == "co-occurrence")
    n_cve = sum(1 for e in edges if e.get("kind") == "cve")

    n_cve_nodes = sum(1 for n in nodes if n.get("kind") == "cve")
    n_tech = sum(1 for n in nodes if n.get("kind") == "technique")
    top_rows = "".join(
        f'<li><a class="e-title" href="?focus={urllib.parse.quote(n["id"], safe="")}">{_escape(n["label"])}</a>'
        f'<span class="e-meta"><span class="e-tag e-tag--{_escape(n["type"] or "none")}">{_escape(_type_word(n["type"]))}</span>'
        f'<span>{_plural(deg.get(n["id"], 0), "connection")}</span>'
        f'<a href="{prefix}entities/{urllib.parse.quote(n["id"], safe="")}/">Open page</a></span></li>'
        for n in top
    )
    # In the empty canvas: actors, campaigns and malware, what a picture starts from.
    starts = "".join(
        f'<a class="echip" href="?focus={urllib.parse.quote(n["id"], safe="")}">{_escape(n["label"])}</a>'
        for n in sorted((n for n in ent_nodes if n["type"] in ("actor", "campaign", "malware")),
                        key=lambda n: (-deg.get(n["id"], 0), n["id"]))[:6])

    config = {"data_url": "data/graph.json", "names_url": "data/graph-names.json"}
    data_island = (
        '<script type="application/json" id="graph-config">'
        + _escape_json_island(json.dumps(config, sort_keys=True))
        + "</script>"
    )
    # Node-type legend: one swatch per type present in the dataset, in the
    # order an analyst reads a threat picture. The swatch colours are the
    # same `--g-<type>` tokens graph.js paints the nodes with.
    legend_order = ("actor", "campaign", "malware", "tool", "incident", "product",
                    "report", "trend", "policy", "cve", "technique")
    present_types = {str(n.get("type") or "") for n in nodes}
    legend_types = [t for t in legend_order if t in present_types]
    legend_html = (
        '<div class="graph-legend" aria-label="Graph legend">'
        + "".join(
            f'<span class="g-leg"><i class="g-sw g-sw--{t}" aria-hidden="true"></i>'
            f'{_type_word(t)}</span>'
            for t in legend_types
        )
        + '<span class="g-leg-sep" aria-hidden="true"></span>'
        '<span class="g-leg"><i class="g-ln" aria-hidden="true"></i>stated by a source</span>'
        '<span class="g-leg"><i class="g-ln g-ln--dash" aria-hidden="true"></i>same finding</span>'
        '<span class="g-leg"><i class="g-sw g-sw--cve g-sw--ring" aria-hidden="true"></i>Exploited CVE</span>'
        '<span class="g-leg"><i class="g-sw g-sw--seed" aria-hidden="true"></i>Starting point</span>'
        "</div>"
    )
    body = f"""
<h1>Threat graph</h1>
<p class="subtitle">Pick an entity to see what is connected to it.</p>

<div class="graph-shell panel" data-graph-shell hidden>
  <div class="graph-toolbar">
    <input id="graph-q" type="search" aria-label="Find a starting point in the graph" autocomplete="off" spellcheck="false"
           placeholder="Find a name, CVE or technique" />
    <ul class="atk-suggest" data-graph-suggest hidden></ul>
    <div class="graph-toggles" role="group" aria-label="Reach from the starting points">
      <button type="button" class="mini-btn active" data-graph-reach="1">1 step</button>
      <button type="button" class="mini-btn" data-graph-reach="2">2 steps</button>
      <button type="button" class="mini-btn" data-graph-reach="all">Everything connected</button>
    </div>
    <div class="graph-toggles" role="group" aria-label="Node layers">
      <button type="button" class="mini-btn active" data-graph-layer="entity">Entities</button>
      <button type="button" class="mini-btn active" data-graph-layer="cve">CVEs</button>
      <button type="button" class="mini-btn" data-graph-layer="technique">Techniques</button>
    </div>
    <div class="graph-toggles" role="group" aria-label="Edge classes">
      <button type="button" class="mini-btn active" data-graph-edges="relation">Stated</button>
      <button type="button" class="mini-btn active" data-graph-edges="derived">Same finding</button>
    </div>
    <button type="button" class="mini-btn" data-graph-reset>Reset</button>
  </div>
  <div class="graph-seeds" data-graph-seeds aria-label="Starting points"></div>
  <div class="graph-stage" data-graph-stage>
    <canvas data-graph-canvas role="img" aria-label="Threat graph. The list of connections stands beside it."></canvas>
    <div class="graph-start" data-graph-start><p>Nothing picked yet. Start with one of these:</p><div class="echips">{starts}</div></div>
    <div class="graph-zoom" role="group" aria-label="Zoom">
      <button type="button" class="mini-btn" data-graph-zoom="in" aria-label="Zoom in" title="Zoom in">+</button>
      <button type="button" class="mini-btn" data-graph-zoom="out" aria-label="Zoom out" title="Zoom out">−</button>
      <button type="button" class="mini-btn" data-graph-zoom="fit" aria-label="Fit the graph to the view" title="Fit the graph to the view">Fit</button>
    </div>
  </div>
  <aside class="graph-panel" data-graph-panel hidden></aside>
  {legend_html}
  <p class="muted graph-hint" data-graph-status role="status"></p>
</div>
{_page_help("A solid line is a connection a source states, such as &quot;uses&quot; or &quot;attributed to&quot;. Select an entity to see the finding behind it.",
            "A dashed line is computed: both stand in the same finding. It is no statement that they belong together.",
            "The view shows only what connects to your starting points. Double-click an entity to add its neighbours, "
            "or widen the reach. Path to shows the shortest way between two entities.",
            f'{len(ent_nodes):,} entities, {n_cve_nodes:,} CVEs, {n_tech:,} techniques, {n_rel:,} stated and {n_co + n_cve:,} computed connections. '
            f'<a href="{prefix}about/docs/pipeline/">How connections are recorded</a>.')}
<noscript><p class="muted">The graph needs JavaScript. Every entity page lists the same connections.</p></noscript>

<h2 class="section-head">Most connected</h2>
<ul class="entity-list entity-list--flat">{top_rows}</ul>
{data_island}
"""
    return base_template(
        title=f"Threat graph · {SITE_NAME}",
        description=(
            "How the actors, campaigns, malware, products, CVEs and techniques of the findings connect."
        ),
        body=body,
        canonical=canonical,
        site_url=site_url,
        cachebust=cachebust,
        home_relative_prefix=prefix,
        active_page="graph",
        extra_head=f'<script defer src="{prefix}assets/js/graph.js?v={cachebust}"></script>',
        seo={
            "breadcrumb": [
                (SITE_NAME, site_url),
                ("Threat graph", canonical),
            ],
        },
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
- [CVEs]({site_url}cves/): every vulnerability on file with its appearance trail
- [CVE stream]({site_url}stream/): leads that rules raised from public CVE records in the last 7 days, computed and not reviewed, each with the published entry it became or why it has none
- [ATT&CK]({site_url}attack/): technique coverage matrix, Navigator-layer exports
- [Hunt backlog]({site_url}hunt/): the Detection and Triage lines of every entry changed in the last 30 days, by priority
- [Threat model]({site_url}threat-model/): what the organization asks, what is coming up for it, how it expects to be attacked, and which exposures, techniques and incident themes weigh most for it, with the evidence and what the model does not know
- [Sources]({site_url}sources/): the curated source catalogue, reliability-rated
- [About]({site_url}about/): how the pipeline works, docs and the runtime prompts

## Machine endpoints (prefer these over scraping HTML)

- [actions.json]({site_url}data/actions.json): START HERE for "what do I do now". Every entry with a do-now task (actions[] or an immediate_action) changed in the last 14 days, any priority, critical first. Per item: id, permalink, markdown_url, priority, kind, headline, summary, last_changed_at, change (new|update|correction|improvement), immediate_action, actions[], exploited, kev, cves[{{id,cvss,cvss_note,cvss_version,status[],affected,fixed}}], affected_products[], product_keys[], techniques[], classification, verification. Act on a new id or a changed last_changed_at
- [cves.json]({site_url}data/cves.json): every CVE the store analyses, keyed by id: cvss (the base score as a string such as "9.8", or null), cvss_note (the scorer, CVSS version or a vendor rating, when stated), cvss_version (such as "4.0", or null), status_union[], exploited, kev, affected, fixed, by_entry[] (each entry's products, affected and fixed when the entries differ. affected and fixed then name each product before its text), products[], max_priority, entry_ids[], last_changed_at, triage, kev_since (the day of the CISA KEV listing, computed from the catalogue. exploited and kev are what the entries say). `kev_catalogue` has that day for every CVE on file. Its `mentions` map gives each CVE an entry only names in its text (no cves[] record) the ids of those entries: context, look there second
- [cve-stream.json]({site_url}data/cve-stream.json): NOT REVIEWED. Leads that rules raised from public CVE records in the last 14 days: last_read, status (ok|source-unread|not-read|unreadable), unread_sources[], leads[] (one per vendor, product, day and rule: vendor, vendor_id, product, product_id, rule, cves[{{id,title,cvss,exploited,automatable,impact}}], disposition, outcome {{reviewed, entries[]}}), carried_over, holes[], unknown_vendors[]. Null means the public record does not say, and a CVE that is absent here is not cleared
- [cve-history.json]({site_url}data/cve-history.json): the triage history of every CVE, keyed by id: state (entry|lead|dropped|named), since, reason (why it was dropped), came_back (when a dropped one returned), events[{{at,what,why,note,facts,entry,url,run,name}}] (what covered: a report was left out while an entry held the CVE, which is no drop). entry is the only published state. A drop is a decision about publishing, not about risk, and a CVE that is missing here is not cleared
- [cves.csv]({site_url}data/cves.csv): the same CVE records as one CSV row each (cve, cvss, exploited, kev, max_priority, status, products, affected, fixed, entry_count, last_changed_at, latest_entry_url, state, came_back, kev_since, cvss_version), lists joined with "|", for a SIEM lookup table
- [hunts.json]({site_url}data/hunts.json): the hunt backlog as JSON, every entry with a Detection line changed in the last 30 days: priority, techniques[], product_keys[], layer_url, detection and triage as Markdown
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
- [STIX 2.1]({site_url}stix/): [bundle.json]({site_url}stix/bundle.json) (full), [recent.json]({site_url}stix/recent.json), [entities.json]({site_url}stix/entities.json) (entity graph) and per-sector bundles, stable ids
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


def self_check(
    *,
    manifest: dict[str, Any],
    feed_files: list[Path],
    site_url: str,
) -> tuple[list[str], list[str]]:
    """Run the post-build self-check.

    Returns ``(errors, warnings)``. Errors block the build (exit 4) —
    they're truly broken-site signals: missing manifest page, inline
    <script> (CSP-fatal), Markdown-renderer placeholder leakage (the
    renderer's fixed-point regressed), XML parse error in a feed,
    secret-shaped token leaked into output. Warnings are cosmetic /
    quality signals · Umami snippet count mismatch on a non-redirect
    page, raw `**Markdown**` or `[..](http..)` surviving into RSS
    `<content:encoded>`, UTM parameters in URLs. They get printed but
    do not abort the build, because the deploy-site workflow blocking
    on a cosmetic regression has historically caused outages · see
    the 2026-05-10 incident where the build failed on a sub-agent's
    verbatim `**Model:**` self-id string inside a `<code>` block."""
    errors: list[str] = []
    warnings: list[str] = []
    # Every page in the manifest exists on disk.
    for url_path, info in manifest.get("pages", {}).items():
        path = OUT / info["path"]
        if not path.exists():
            errors.append(f"manifest page missing on disk: {url_path} -> {info['path']}")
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
    # analytics off, every page must carry ZERO analytics tags.
    expected_umami_count = 1 if ANALYTICS_ENABLED else 0
    # A self-hosted script counts only with its integrity attribute.
    umami_script_host = UMAMI_SCRIPT_HOST or "https://cloud.umami.is"
    umami_tag_re = re.compile(
        rf'<script[^>]*\bsrc="[^"]*assets/vendor/{re.escape(UMAMI_SCRIPT_FILE)}\?[^>]*\bintegrity="{re.escape(UMAMI_INTEGRITY)}"'
        if UMAMI_SCRIPT_FILE else
        r'<script[^>]*\bsrc=(?:"|&quot;)' + re.escape(umami_script_host) + r'/script\.js',
        re.IGNORECASE,
    )
    if UMAMI_SCRIPT_FILE:
        served = OUT / "assets" / "vendor" / UMAMI_SCRIPT_FILE
        got = base64.b64encode(hashlib.sha384(served.read_bytes()).digest()).decode("ascii") if served.is_file() else "no file"
        if f"sha384-{got}" != UMAMI_INTEGRITY:
            errors.append(f"assets/vendor/{UMAMI_SCRIPT_FILE} does not match the integrity hash in the pages · "
                          "every browser would refuse the script")
    # Pages with a `meta http-equiv="refresh"` redirect are intentionally
    # minimal stubs (e.g. /cves/<id>/ → /entities/<key>/ back-compat
    # redirects). Skip them — they're noindex'd, don't load the navbar,
    # and don't load Umami because the visit is forwarded immediately.
    redirect_re = re.compile(r'<meta\s+http-equiv=["\']refresh["\']', re.IGNORECASE)
    code_ph_re = re.compile(r"\bCODE\d+\b")
    link_ph_re = re.compile(r"\bLINK\d+\b(?!\.html)")
    code_ph_strict_re = re.compile(r"(?<![A-Za-z])CODE\d+(?![A-Za-z])")
    umami_warnings: list[str] = []
    for path, text in texts["html"].items():
        if redirect_re.search(text):
            continue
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
        # Markdown-renderer placeholder leakage: `\x00CODE0\x00` markers
        # are stripped to literal "CODE0" text by browsers. If any survive
        # into the published HTML, the renderer's fixed-point substitution
        # is broken.
        # (Substring gates first: a regex that opens with `\b` scans the
        # whole page, and almost no page holds either word.)
        if ("\x00" in text or ("CODE" in text and code_ph_re.search(text))
                or ("LINK" in text and link_ph_re.search(text))):
            # Filter false positives: the literal word "CODE" can appear
            # in legitimate prose. Only flag when adjacent to digits in the
            # exact placeholder shape and not part of a real word.
            if "\x00" in text or ("CODE" in text and code_ph_strict_re.search(text)):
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
        # Strip all CDATA payload comparisons: only inspect content:encoded
        # bodies.
        for m in re.finditer(r"<content:encoded><!\[CDATA\[(.+?)\]\]></content:encoded>", text, re.DOTALL):
            payload = m.group(1)
            # `**...**` and `[..](http..)` inside <code>/<pre> are literal text
            # correctly rendered from backtick-quoted markdown — not unrendered
            # emphasis/link tokens. Strip those spans before scanning so the
            # check only flags genuinely-leaked markdown (e.g. an item body
            # discussing a sub-agent's verbatim `**Model:**` self-id string is
            # rendered as <code>**Model:**</code> and must not false-positive).
            scrub = re.sub(r"<code\b[^>]*>.*?</code>", "", payload, flags=re.DOTALL)
            scrub = re.sub(r"<pre\b[^>]*>.*?</pre>", "", scrub, flags=re.DOTALL)
            # Markdown emphasis tokens that should have rendered to HTML.
            # Any surviving `**` — paired OR orphaned — is a leak: a paired
            # token means unrendered emphasis; a lone one means a renderer
            # half-stripped a bold headline/summary (the .strip("*") class
            # _strip_md_emphasis exists to prevent). Entry style keeps code
            # in backticks, so post-scrub prose never legitimately carries
            # a double asterisk.
            if "**" in scrub:
                warnings.append(f"feed {fp.name}: unrendered/orphaned Markdown `**` in content:encoded")
                break
            if re.search(r"\[[^\]\n]{1,80}\]\((https?://)", scrub):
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
    utm_re = re.compile(r"[?&]utm_[a-z_]+=", re.IGNORECASE)
    utm_pages: list[str] = []
    page_texts = list(texts["html"].items()) + list(texts["xml"].items())
    for path, text in page_texts:
        # Every case variant of `utm_` holds "m_" or "M_": a cheap gate.
        if ("m_" in text or "M_" in text) and utm_re.search(text):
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
    code_span_re = re.compile(r"<(pre|code)\b[^>]*>.*?</\1>", re.DOTALL | re.IGNORECASE)
    for path, text in page_texts:
        # `<pre>` / `<code>` hold verbatim specimens: YAML templates, shell
        # snippets, ASCII diagrams and format specs quoted from the repo's
        # own docs. Their punctuation is data, not copy. (The strip only
        # runs on a file that holds a dash at all.)
        if _EM_DASH in text and _EM_DASH in code_span_re.sub("", text):
            emdash_pages.append(str(path.relative_to(OUT)))
    for rel in ("assets/css/styles.css", "assets/js/app.js", "assets/js/brief.js",
                "assets/js/attack.js", "assets/js/graph.js", "assets/js/search.js",
                "assets/js/theme.js", "assets/js/spa-redirect.js"):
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
            for label, sample in scan_for_secrets(text):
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
    # The state files carry rendered prose too (CVE titles on /cves/, source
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
    # Folded v3 update entries keep a redirect stub at their old permalink.
    _LINK_ENTRY_IDS.update(
        mf for e in entries for rec in (e.get("updates") or [])
        for mf in content_model.merged_ids(rec)
        if content_model.ENTRY_ID_RE.match(mf)
        and all(is_safe_path_segment(x) for x in mf.split("/", 1))
    )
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
    entity_pages = {str(x["key"]) for x in entities_list if is_safe_path_segment(str(x.get("key") or ""))}

    # ---- CVE stream and triage history (before every page that shows them) --
    stream_state = cve_stream.load(ROOT / "state" / "cve_stream.json")
    _KEV.update(cve_history.kev_block(stream_state))
    stored, history_ok = cve_history.load(ROOT / "state" / "cve_history.jsonl", ROOT / "state" / "vuln" / "cve_history.jsonl")
    cves_payload = build_cves_payload(entries, ref_ts=ref, registry=registry, prod_aliases=prod_aliases)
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
    # A CVE that a fire raised or dropped and no entry record holds gets a
    # small page of its own, and no entity record.
    history_only = [cid for cid, r in triage.items() if r["state"] in ("lead", "dropped") and cid not in entity_pages]

    def product_url(key: str) -> str:
        key = content_model.resolve_entity_key(registry, key) or ""
        return _entity_url({"key": key}) if key in entity_pages else ""

    stream = cve_stream.build(
        stream_state, cve_stream.load(ROOT / "state" / "vuln" / "advisories.json"),
        entries=entries, site_url=site_url, cve_pages={str(c["key"]) for c in cves_list} & entity_pages | set(history_only),
        product_url=product_url, mask=mask_secrets)
    lead_of = {str(c["id"]): x for x in reversed(stream["leads"]) for c in x["cves"] if c.get("id")}
    product_names = load_product_names(ROOT / "config" / "product-names.yaml")

    # Store-wide ATT&CK usage: {technique id: [entry ids]} — drives the
    # /attack/ matrix heat, the technique directory, and the search index.
    tech_by_entry_all = techniques_by_entry(entries)
    attack_usage: dict[str, list[str]] = defaultdict(list)
    for eid, tids in tech_by_entry_all.items():
        for tid in tids:
            attack_usage[tid].append(eid)
    attack_usage = {t: sorted(set(v)) for t, v in attack_usage.items()}

    manifest_pages: dict[str, dict[str, Any]] = {}
    sitemap: list[tuple[str, str]] = []

    def emit_html(rel_url: str, html: str, *, lastmod: str = "", index: bool = True) -> None:
        """`rel_url` looks like 'briefs/2026-07-03/' or '' for home. The
        path on disk becomes `<rel_url>index.html`, with percent-encoded
        characters decoded back to literal form (GitHub Pages decodes
        `%3A` → `:` before file lookup).

        `index=False` writes the page but keeps it OUT of sitemap.xml — used
        for the `noindex` meta-refresh redirect stubs (legacy /cves/<id>/ and
        /topics/<key>/ URLs). A sitemap must list only canonical, indexable
        URLs; shipping ~840 noindex redirects in it wastes crawl budget and
        muddies Search Console coverage."""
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
        h = hashlib.sha256(html.encode("utf-8")).hexdigest()
        manifest_pages[rel_url or "/"] = {"path": fs_path, "hash": h}
        if index:
            sitemap.append((site_url + rel_url, lastmod))

    # ---- the live window + briefbook -----------------------------------
    # The live brief itself renders at the site ROOT (emitted below), /live/
    # stays alive as a redirect stub for legacy inbound links.
    briefbook = build_briefbook(entries, runs, ref_ts=ref, prefix="../", site_url=site_url)
    emit_html(
        "live/",
        render_redirect_page(
            target_url="/",
            title=f"Live · {SITE_NAME}",
            site_url=site_url,
            cachebust=cachebust,
        ),
        index=False,  # noindex meta-refresh redirect — the canonical live URL is /
    )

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
                entries_by_id=entries_by_id,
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
        # Folded v3 update entries (docs/pipeline.md § Entry lifecycle,
        # `updates[].merged_from`): their old permalinks redirect to the
        # living entry. noindex, out of the sitemap, never over a real entry.
        for rec, mf in ((rec, mf) for rec in (e.get("updates") or [])
                        for mf in content_model.merged_ids(rec)):
            if not mf or mf in entries_by_id or not content_model.ENTRY_ID_RE.match(mf):
                continue
            mf_date, mf_slug = mf.split("/", 1)
            if not (is_safe_path_segment(mf_date) and is_safe_path_segment(mf_slug)):
                continue
            emit_html(
                f"entries/{mf}/",
                render_redirect_page(
                    target_url=(f"/{rel_url}" if rec.get("internal")
                                else f"/{rel_url}#update-{str(rec.get('at') or '')}"),
                    title=f"{mf} · folded into {e['id']}",
                    site_url=site_url,
                    cachebust=cachebust,
                ),
                lastmod=str(rec.get("at") or "")[:10],
                index=False,
            )

    def tag_or_region_page(facet: str, value: str, bucket: list[dict[str, Any]]) -> str:
        rel_url = f"{facet}/{value}/"
        prefix = "../" * 2
        # Latest activity first, like the live brief: an update re-surfaces.
        ordered = sorted(bucket, key=lambda e: (str(content_model.entry_activity_ts(e) or ""), e["id"]),
                         reverse=True)
        items = [
            (
                _entry_name(e),
                f"{prefix}{entry_url_path(e)}",
                f"{_pri_of(e).capitalize()} · {_facet_name('kind', e.get('kind') or '')} · changed "
                f"{str(content_model.entry_activity_ts(e) or '')[:10]}",
            )
            for e in ordered
        ]
        n_b = len(ordered)
        name = _facet_name(facet, value)
        where = {"tags": f"on the topic {name}", "regions": f"about the region {name}",
                 "sectors": f"about the sector {name}"}[facet]
        return render_index_page(
            title=name,
            parent=(f"All {_FACET_NOUN[facet]}", f"{facet}/"),
            intro=f"{_plural(n_b, 'finding')} {where}, the last change first.",
            items=items,
            site_url=site_url,
            cachebust=cachebust,
            prefix=prefix,
            canonical=site_url + rel_url,
            description=f"Findings {where}.",
        )

    # /tags/, /regions/ and /sectors/ index pages: every value with its entry
    # count. Sector pages give the trends page's sector cohorts (public
    # sector, the shipped profile's constituency) somewhere to click through.
    for facet, index_map, noun in (("tags", tag_index, "topic"), ("regions", region_index, "region"),
                                   ("sectors", sector_index, "sector")):
        vals = sorted(
            ((v, b) for v, b in index_map.items() if is_safe_path_segment(v)),
            key=lambda vb: (-len(vb[1]), vb[0]),
        )
        emit_html(
            f"{facet}/",
            render_index_page(
                title=f"All {_FACET_NOUN[facet]}",
                intro=f"{len(vals)} {_FACET_NOUN[facet]}, the most used first.",
                items=[
                    (_facet_name(facet, v), f"../{facet}/{v}/", _plural(len(b), "finding"))
                    for v, b in vals
                ],
                site_url=site_url,
                cachebust=cachebust,
                prefix="../",
                canonical=site_url + f"{facet}/",
                description=f"Every {noun} of the findings, with counts.",
            ),
        )

    for tag, bucket in tag_index.items():
        if not is_safe_path_segment(tag):
            print(f"warning: skipping tag index with unsafe tag {tag!r}", file=sys.stderr)
            continue
        emit_html(f"tags/{tag}/", tag_or_region_page("tags", tag, bucket))
    for region, bucket in region_index.items():
        if not is_safe_path_segment(region):
            print(f"warning: skipping region index with unsafe region {region!r}", file=sys.stderr)
            continue
        emit_html(f"regions/{region}/", tag_or_region_page("regions", region, bucket))
    for sector, bucket in sector_index.items():
        if not is_safe_path_segment(sector):
            print(f"warning: skipping sector index with unsafe sector {sector!r}", file=sys.stderr)
            continue
        emit_html(f"sectors/{sector}/", tag_or_region_page("sectors", sector, bucket))

    # ---- Entity pages + legacy redirects ---------------------------------
    for ent in entities_list:
        ekey = ent.get("key", "") or ""
        if not is_safe_path_segment(ekey):
            print(f"warning: skipping entity with unsafe key {ekey!r}", file=sys.stderr)
            continue
        rel_url = f"entities/{urllib.parse.quote(ekey, safe='')}/"
        emit_html(
            rel_url,
            render_entity_page(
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
            ),
            lastmod=(ent.get("last_covered") or "")[:10],
            index=bool(ent.get("appearances")),
        )
        # Evidence-bound ATT&CK Navigator layer for every mapped entity —
        # sits next to the page (…/attack-layer.json) so the page's
        # download link is a plain relative href.
        layer = attack_navigator_layer(ent)
        if layer is not None:
            atomic_write_text(
                OUT / urllib.parse.unquote(rel_url) / "attack-layer.json",
                json.dumps(layer, indent=1, sort_keys=True),
            )
        if ent.get("type") == "cve" and CVE_RE.fullmatch(ekey):
            stub_rel = f"cves/{ekey}/"
        else:
            stub_rel = f"topics/{urllib.parse.quote(ekey, safe='')}/"
        emit_html(
            stub_rel,
            render_redirect_page(
                target_url=f"/{rel_url}",
                title=f"{ekey} · moved",
                site_url=site_url,
                cachebust=cachebust,
            ),
            lastmod=(ent.get("last_covered") or "")[:10],
            index=False,  # noindex meta-refresh redirect — not a canonical URL
        )

    for cid in history_only:
        rel_url = f"entities/{cid}/"
        emit_html(rel_url, render_history_page(
            cid, triage[cid], lead=lead_of.get(cid), site_url=site_url, cachebust=cachebust,
            prefix="../../", canonical=site_url + rel_url), index=False)
        emit_html(f"cves/{cid}/", render_redirect_page(
            target_url=f"/{rel_url}", title=f"{cid} · moved", site_url=site_url, cachebust=cachebust), index=False)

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
    history_rows = [cve_history.index_row(cid, triage[cid], lead_of.get(cid)) for cid in history_only
                    if cve_history.in_index(triage[cid], today)]
    emit_html(
        "entities/",
        render_entities_index_page(
            entities_list, site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "entities/",
        ),
    )
    emit_html(
        "cves/",
        render_cve_list_page(
            sorted(cves_list + history_rows, key=lambda c: str(c.get("last_covered") or "")[:10], reverse=True),
            site_url=site_url, cachebust=cachebust, prefix="../", canonical=site_url + "cves/",
            history=triage, left_out=len(history_only) - len(history_rows),
        ),
    )
    atomic_write_text(OUT / "data" / "cve-history.json", json.dumps(history, sort_keys=True))
    emit_html(
        "stream/",
        render_stream_page(stream, site_url=site_url, cachebust=cachebust,
                           prefix="../", canonical=site_url + "stream/"),
        lastmod=str(stream["last_read"] or "")[:10],
    )
    atomic_write_text(OUT / "data" / "cve-stream.json", json.dumps(stream, sort_keys=True))
    # /topics/ was the entity list without CVEs. Its address stays.
    emit_html("topics/", render_redirect_page(
        "/entities/", title="Moved", site_url=site_url, cachebust=cachebust), index=False)
    emit_html(
        "sources/",
        render_source_list_page(
            sources["sources"], site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "sources/",
            reliability_codes=sources.get("reliability_codes"),
        ),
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
        # registry record (merged tombstones keep a page but leave the index).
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

    # ---- /about/** static docs ------------------------------------------
    readme = (
        _read_text_capped(ROOT / "README.md", MAX_BRIEF_BYTES)
        if (ROOT / "README.md").exists()
        else "# About"
    )
    docs_dir = ROOT / "docs"
    prompts_dir = ROOT / "prompts"
    docs_files = sorted(docs_dir.glob("*.md")) if docs_dir.exists() else []
    prompt_files = sorted(p for p in prompts_dir.glob("*.md") if p.name != "CHANGELOG.md") if prompts_dir.exists() else []
    about_landing_md = "# About\n\n"
    about_landing_md += "Two reading paths into how this project works.\n\n"
    about_landing_md += "## [Documentation](docs/)\n\n"
    about_landing_md += "System reference for operators, contributors, and curious readers. The pipeline data model, end-to-end map, runbook, privacy disclosure, open backlog.\n\n"
    for p in docs_files:
        title = _doc_title(p.stem)
        about_landing_md += f"- [{title}](docs/{p.stem}.md)\n"
    about_landing_md += "\n## [Prompts](prompts/)\n\n"
    about_landing_md += "Everything the pipeline loads at runtime · the run prompts, the verification policy, the entry template, the check-run fix recipes, and the version-history changelog.\n\n"
    for p in prompt_files:
        title = _doc_title(p.stem)
        about_landing_md += f"- [{title}](prompts/{p.stem}.md)\n"
    about_landing_md += "- [Prompt CHANGELOG](prompts/CHANGELOG.md) · version-by-version evolution\n\n"
    about_landing_md += "---\n\n## README\n\n"
    # The README is a document in its own right and opens with an `<h1>`.
    # Appended under this page's `## README`, it has to sit below it.
    about_landing_md += _demote_md_headings(readme, by=2)
    emit_html(
        "about/",
        render_static_doc(
            md_text=about_landing_md,
            title=f"About · {SITE_NAME}",
            description="What this project is, how the entries are produced, and how to read them.",
            prefix="../",
            canonical=site_url + "about/",
            site_url=site_url,
            cachebust=cachebust,
            active_page="about",
        ),
    )
    if docs_files:
        docs_index_md = "# Documentation\n\nSystem reference for operators, contributors, and curious readers. Pure docs · none of the files here are loaded by the prompt at runtime (that material lives under [`prompts/`](../prompts/)).\n\n"
        for p in docs_files:
            title = _doc_title(p.stem)
            docs_index_md += f"- [**{title}**](../docs/{p.stem}.md)\n"
        doc_folders = {f: [(p, _md_title(p)) for p in sorted((docs_dir / f).glob("*.md"))] for f in DOC_FOLDERS}
        for folder, pages in doc_folders.items():
            if pages:
                docs_index_md += f"- [**{DOC_FOLDERS[folder]}**](../docs/{folder}/)\n"
        emit_html(
            "about/docs/",
            render_static_doc(
                md_text=docs_index_md,
                title=f"Documentation · {SITE_NAME}",
                description="System reference: pipeline model, architecture, operating, customization.",
                prefix="../../",
                canonical=site_url + "about/docs/",
                site_url=site_url,
                cachebust=cachebust,
                active_page="about",
            ),
        )
        for p in docs_files:
            rel_url = f"about/docs/{p.stem}/"
            title = _doc_title(p.stem)
            emit_html(
                rel_url,
                render_static_doc(
                    md_text=_read_text_capped(p, MAX_BRIEF_BYTES),
                    title=f"{title} · {SITE_NAME}",
                    description=f"{title} · system documentation.",
                    prefix="../../../",
                    canonical=site_url + rel_url,
                    site_url=site_url,
                    cachebust=cachebust,
                    active_page="about",
                    src_dir="docs",
                ),
            )
        for folder, pages in doc_folders.items():
            # The folder's page is its README, or a list when it has none.
            listing = "".join(f"- [{title}]({p.name})\n" for p, title in pages if p.stem != "README")
            docs = [(p.stem, title, _read_text_capped(p, MAX_BRIEF_BYTES)) for p, title in pages]
            if pages and "README" not in {stem for stem, _, _ in docs}:
                docs.append(("README", DOC_FOLDERS[folder], f"# {DOC_FOLDERS[folder]}\n\n{listing}"))
            for stem, title, text in docs:
                rel_url = f"about/docs/{folder}/" + ("" if stem == "README" else f"{stem}/")
                emit_html(
                    rel_url,
                    render_static_doc(
                        md_text=text,
                        title=f"{title} · {SITE_NAME}",
                        description=f"{title} · {DOC_FOLDERS[folder].lower()} of this pipeline.",
                        prefix="../" * rel_url.count("/"),
                        canonical=site_url + rel_url,
                        site_url=site_url,
                        cachebust=cachebust,
                        active_page="about",
                        src_dir=f"docs/{folder}",
                    ),
                )
        for old, new in MOVED_DOCS.items():
            if (docs_dir / f"{new}.md").is_file():
                emit_html(f"about/docs/{old}/", render_redirect_page(
                    f"/about/docs/{new}/", title="Moved", site_url=site_url, cachebust=cachebust), index=False)

    changelog_path = ROOT / "prompts" / "CHANGELOG.md"
    if prompt_files or changelog_path.exists():
        prompts_index_md = "# Prompts\n\nEverything the pipeline loads at runtime. The run prompts drive every fire; the supporting files (verification policy, entry template, check-run fix recipes) are read by the prompts at runtime.\n\n"
        if prompt_files:
            prompts_index_md += "## Prompts and runtime policies\n\n"
            for p in prompt_files:
                title = _doc_title(p.stem)
                prompts_index_md += f"- [**{title}**](../prompts/{p.stem}.md)\n"
            prompts_index_md += "\n"
        prompts_index_md += "## Version history\n\n"
        prompts_index_md += "Every substantive prompt edit ships with a [CHANGELOG](../prompts/CHANGELOG.md) entry explaining *why* the editorial policy shifted. Recent versions:\n\n"
        if changelog_path.exists():
            cl_text = changelog_path.read_text(encoding="utf-8", errors="replace")
            version_headings = re.findall(r"^## (\d+\.\d+ · \d{4}-\d{2}-\d{2}.*)$", cl_text, re.MULTILINE)
            for h in version_headings[:10]:
                prompts_index_md += f"- {h}\n"
            prompts_index_md += "\n[Full version history →](../prompts/CHANGELOG.md)\n"
        emit_html(
            "about/prompts/",
            render_static_doc(
                md_text=prompts_index_md,
                title=f"Prompts · {SITE_NAME}",
                description="The prompts the pipeline loads at runtime, plus their version-history changelog.",
                prefix="../../",
                canonical=site_url + "about/prompts/",
                site_url=site_url,
                cachebust=cachebust,
                active_page="about",
            ),
        )
        for p in prompt_files:
            rel_url = f"about/prompts/{p.stem}/"
            title = _doc_title(p.stem)
            emit_html(
                rel_url,
                render_static_doc(
                    md_text=_read_text_capped(p, MAX_BRIEF_BYTES),
                    title=f"{title} · {SITE_NAME}",
                    description=f"{title} · runtime prompt / policy.",
                    prefix="../../../",
                    canonical=site_url + rel_url,
                    site_url=site_url,
                    cachebust=cachebust,
                    active_page="about",
                    src_dir="prompts",
                ),
            )
        if changelog_path.exists():
            emit_html(
                "about/prompts/changelog/",
                render_static_doc(
                    md_text=_read_text_capped(changelog_path, MAX_BRIEF_BYTES),
                    title=f"Prompt CHANGELOG · {SITE_NAME}",
                    description="Editorial-policy audit trail · every prompt-version change explained.",
                    prefix="../../../",
                    canonical=site_url + "about/prompts/changelog/",
                    site_url=site_url,
                    cachebust=cachebust,
                    active_page="about",
                    src_dir="prompts",
                ),
            )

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
        ),
    )

    # ---- /runs/<run-id>/ — per-run detail pages -------------------------
    # One page per recorded run: the ops detail panel + the record's
    # verification & coverage notes. Linked from the live timeline's run
    # dividers, the ops run log, and the run navigator. One shared palette
    # keeps model colours consistent across the whole page family.
    run_palette: dict[str, str] = {}
    for r in runs:
        run_rid = str(r.get("run_id") or "")
        if not run_rid:
            continue
        rel_url = run_url_path(r)
        emit_html(
            rel_url,
            render_run_detail_page(
                r, run_palette,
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
    emit_html(
        "threat-map/",
        render_redirect_page(target_url="/threat-model/", title=f"Threat model · {SITE_NAME}",
                             site_url=site_url, cachebust=cachebust),
        index=False,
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
    emit_html(
        "feeds/",
        render_feeds_page(
            site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "feeds/",
        ),
        lastmod=ref.strftime("%Y-%m-%d"),
    )

    # ---- /404.html ---------------------------------------------------------
    site_base_path = urllib.parse.urlparse(site_url).path or "/"
    if not site_base_path.endswith("/"):
        site_base_path += "/"
    latest_entries_html = ""
    if recent_entries:
        latest_entries_html = '<h2 class="section-head">Latest findings</h2><ul class="entity-list entity-list--flat">' + "".join(
            f'<li><a class="e-title" href="{site_base_path}{entry_url_path(e)}">{_escape(_entry_name(e))}</a>'
            f'<span class="e-meta"><span>{_escape(_pri_of(e).capitalize())}</span><span>{_escape(e["date"])}</span></span></li>'
            for e in recent_entries[:5]
        ) + "</ul>"
    repo_url = f"https://github.com/{github_repo()}/issues"
    report_to = (
        f'open an issue at\n    <a href="{repo_url}" target="_blank" rel="noopener noreferrer">'
        f"github.com/{github_repo()}</a>"
    ) if github_repo() else "tell the people who run it"
    # app.js fills the CVE line when the address asked for one.
    err_body = f"""
<h1>This page does not exist</h1>
<p class="subtitle" data-404-cve>The address may be wrong, or the page moved. Search finds every finding, CVE and name.</p>
<p><a class="cta" href="{site_base_path}">Live brief</a> <a class="cta cta--secondary" href="{site_base_path}cves/">CVEs</a>
<a class="cta cta--secondary" href="{site_base_path}entities/">Entities</a> <a class="cta cta--secondary" href="{site_base_path}daily/">Archive</a></p>
{latest_entries_html}
<p class="muted">Did a link on this site bring you here? Please {report_to}.</p>
"""
    err = base_template(
        title=f"Page not found · {SITE_NAME}",
        description="The page you requested is not on this site. Search or use the suggested links to find what you were looking for.",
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
    sector_feed_hashes: dict[str, str] = {}
    for fname, xml, _ts in sector_feed_results:
        atomic_write_text(OUT / fname, xml)
        sector_feed_hashes[fname] = hashlib.sha256(xml.encode("utf-8")).hexdigest()

    # ---- Sitemap / robots / security.txt / CNAME -----------------------
    write_sitemap(sorted(sitemap, key=lambda x: x[0]), out_path=OUT / "sitemap.xml")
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
    atomic_write_text(
        OUT / "data" / "briefbook.json", json.dumps(briefbook, sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "timeline.json", json.dumps(briefbook_timeline(briefbook, entries_by_id), sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "changes.json",
        json.dumps(build_changes(entries, ref_ts=ref, site_url=site_url), indent=2, sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "hunts.json", json.dumps(hunts, indent=2, sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "threat-model.json", json.dumps(threat_model, sort_keys=True)
    )
    alerts = build_alerts(entries, ref_ts=ref, site_url=site_url)
    atomic_write_text(
        OUT / "data" / "alerts.json", json.dumps(alerts, indent=2, sort_keys=True)
    )
    actions_payload = build_actions(entries, ref_ts=ref, site_url=site_url,
                                    registry=registry, prod_aliases=prod_aliases)
    atomic_write_text(
        OUT / "data" / "actions.json", json.dumps(actions_payload, indent=2, sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "cves.json", json.dumps(cves_payload, sort_keys=True)
    )
    atomic_write_text(OUT / "data" / "cves.csv", cves_csv(cves_payload, site_url=site_url))
    attack_payload = build_attack_data_payload(
        entities_list, generated_at=ref.strftime("%Y-%m-%dT%H:%M:%SZ")
    )
    atomic_write_text(
        OUT / "data" / "attack.json", json.dumps(attack_payload, sort_keys=True)
    )
    atomic_write_text(
        OUT / "data" / "graph.json", json.dumps(graph_payload, sort_keys=True)
    )
    atomic_write_text(OUT / "data" / "graph-names.json", json.dumps(graph_names(graph_payload), sort_keys=True))

    # ---- STIX 2.1 bundle endpoints (/stix/) ------------------------------
    stix_hashes, stix_counts, stix_rows = write_stix_outputs(
        entries, registry, cves_raw, site_url=site_url, ref=ref
    )
    misp_manifest_sha, misp_counts = write_misp_feed(entries, registry, site_url=site_url)
    stix_counts.update(misp_counts)
    emit_html(
        "stix/",
        render_stix_page(
            stix_rows,
            site_url=site_url, cachebust=cachebust,
            prefix="../", canonical=site_url + "stix/",
        ),
        lastmod=ref.strftime("%Y-%m-%d"),
    )

    # ---- Manifest --------------------------------------------------------
    manifest = {
        "version": 3,
        "site_url": site_url,
        "cachebust": cachebust,
        "feeds": {
            "feed.xml": hashlib.sha256(daily_xml.encode("utf-8")).hexdigest(),
            "feed-items.xml": hashlib.sha256(items_xml.encode("utf-8")).hexdigest(),
            **sector_feed_hashes,
        },
        "pages": manifest_pages,
        "stix": stix_hashes,
        "misp": {"misp/manifest.json": misp_manifest_sha},
        "counts": dict(counts, tags=len(tag_index), regions=len(region_index),
                       sectors=len(sector_index), **stix_counts),
    }
    atomic_write_text(OUT / "data" / "build_manifest.json", json.dumps(manifest, indent=2, sort_keys=True))

    # ---- Search index -----------------------------------------------------
    search_idx = build_search_index(
        day_pages=day_pages, days=days, entries=recent_entries, entities=entities_list,
        attack_usage=attack_usage, sources=sources["sources"], history_rows=history_rows,
        states={cid: cve_history.STATE_WORDS[triage[cid]["state"]] for cid in history_only})
    atomic_write_text(OUT / "data" / "search.json", json.dumps(search_idx))

    # ---- site.json ---------------------------------------------------------
    repo = github_repo()
    github_meta = fetch_github_metadata(repo)
    site_meta = {
        "site_url": site_url,
        "cachebust": cachebust,
        "latest_entry": recent_entries[0]["discovered_at"] if recent_entries else None,
        "counts": manifest["counts"],
        "github": github_meta or ({"url": f"https://github.com/{repo}"} if repo else {}),
    }
    atomic_write_text(OUT / "data" / "site.json", json.dumps(site_meta, indent=2, sort_keys=True))

    # ---- Prune orphans + self-check --------------------------------------
    prune_orphans(OUT)
    feed_files = [OUT / "feed.xml", OUT / "feed-items.xml"] + [
        OUT / fname for fname, _xml, _ts in sector_feed_results
    ]
    errors, warnings = self_check(manifest=manifest, feed_files=feed_files, site_url=site_url)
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
        f"tags={manifest['counts']['tags']} regions={manifest['counts']['regions']} "
        f"sectors={manifest['counts']['sectors']} "
        f"stix_objects={stix_counts['stix_objects']} "
        f"cachebust={cachebust} "
        f"· writes={_WRITE_COUNTER['writes']} skips={_WRITE_COUNTER['skips']}"
    )
    print(f"site size: {n_bytes / 1024 ** 2:.1f} MiB in {n_files} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())



#!/usr/bin/env python3
"""Shared content model for the v3 intelligence pipeline.

The single reference implementation for parsing, serialising and
schema-validating the three v3 content types:

  - entries   (entries/<YYYY-MM-DD>/<slug>.md   — per-finding files)
  - registry  (entities/registry.yaml           — global entity registry)
  - runs      (runs/<YYYY-MM-DD>/<run-id>.md    — per-run records)

Consumed by site/build.py, tools/check_run.py and the other store tools,
so producer and consumers can never drift. Normative contract:
docs/pipeline.md. Stdlib-only — no PyYAML.

The frontmatter format is a strict YAML subset (docs/pipeline.md
§ "Frontmatter — strict YAML subset"): 2-space indentation, block
mappings/lists, `- ` items (scalar or mapping), `>` / `|` block scalars,
inline `[a, b]` lists and `{k: v}` mappings of plain scalars only,
`null`/`true`/`false` literals, full-line comments only.
"""

from __future__ import annotations

import copy
import functools
import json
import posixpath
import re
import sys
import urllib.parse
from typing import Any
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ENTRIES_DIR = ROOT / "entries"
RUNS_DIR = ROOT / "runs"
REGISTRY_PATH = ROOT / "entities" / "registry.yaml"
TAXONOMY_PATH = ROOT / "site" / "taxonomy.yaml"
ATTACK_DATASET_PATH = ROOT / "attack" / "enterprise-attack.json"

# ---------------------------------------------------------------------------
# Characters no page may hold
# ---------------------------------------------------------------------------

# What no text of the site needs and a reader cannot see. The first group turns
# the direction of what follows, so a name or an address reads as another one.
# The tag characters carry hidden words. An XML file with one of the last group
# is broken, and a lone surrogate cannot be written at all: one such character
# in a headline would stop every build.
UNSEEN_RE = re.compile("[\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f\ufffe\uffff\ud800-\udfff]")
# What a text from a stranger loses besides: the marks of direction, the characters without a width and the two
# separators of lines. A finding may need one of them (a joiner inside a sign, a mark in a name written from right to
# left), so they stay in what the pipeline wrote. A public record anybody can write needs none of them.
MARKS_RE = re.compile(UNSEEN_RE.pattern[:-1] + "\u061c\u200b-\u200f\u2028\u2029\ufeff]")


def without_unseen(value: Any, marks: bool = False) -> Any:
    """A parsed structure, every text of it without such a character. `marks`: without the marks of MARKS_RE too."""
    if isinstance(value, str):
        return value if value.isascii() else (MARKS_RE if marks else UNSEEN_RE).sub("", value)
    if isinstance(value, list):
        return [without_unseen(v, marks) for v in value]
    if isinstance(value, dict):
        return {without_unseen(k, marks): without_unseen(v, marks) for k, v in value.items()}
    return value


# ---------------------------------------------------------------------------
# Controlled structural enums (editorial vocabularies live in site/taxonomy.yaml)
# ---------------------------------------------------------------------------

ENTRY_SCHEMA_VERSION = 1
RUN_SCHEMA_VERSION = 1

# `outage`: a service failed and no cited source states an attack. It maps no
# technique and names no attacker (`outage-form` in tools/check_run.py). When a
# source states one, the entry's kind moves to `incident`.
KINDS = (
    "threat",
    "incident",
    "outage",
    "vulnerability",
    "research",
    "annual-report",
    "policy",
)
PRIORITIES = ("critical", "high", "notable", "routine")
VERIFICATIONS = (
    "multi-source",
    "single-source",
    "single-source-national-cert",
    "single-source-victim",
    "contradicted",
)
CONFIDENCES = ("high", "medium", "low")
# `weekly` is LEGACY (v4.0 retired the weekly strategic routine): existing
# weekly run records stay valid history; a v4+ fire is `intel` or `audit`.
RUN_KINDS = ("intel", "weekly", "audit")
ACTIVE_RUN_KINDS = ("intel", "audit")

# Entry changelog (v4.0 — docs/pipeline.md § Entry lifecycle). Every change
# to a published entry is one `updates[]` record; non-internal records pair
# 1:1 with a body section headed `## <Type> — <at>`. An `internal: true`
# record (v4.2) documents a pipeline-internal fix (metadata/frontmatter
# hygiene) in the changelog only — no reader-facing section, never rendered.
# `updated_at` mirrors the last `type: update` non-internal record (v4.2:
# corrections and improvements never move it). The live brief reads the
# change line of an update (v4.159) or of a correction (v4.163).
_CVSS_SCORE_RE = re.compile(r"\s*(\d{1,2}(?:\.\d)?)(?!\d)")


def cvss_score(value: Any) -> str | None:
    """The base score a cves[].cvss value leads with ("9.8"), or None.

    The field holds the score alone (v4.59), but older entries carry a
    scoring note ("9.8 (CVSS 3.1, VulnCheck CNA)"), a vendor rating
    ("Critical 20/25 (Drupal risk score)") or "n/a". The site, data/cves.json
    and the STIX bundle all read the score through this one rule."""
    if value in (None, ""):
        return None
    m = _CVSS_SCORE_RE.match(str(value))
    if not m or float(m.group(1)) > 10:
        return None
    return m.group(1)


def cvss_note(value: Any) -> str | None:
    """The full cvss text when it says more than the bare score, else None."""
    raw = str(value or "").strip()
    if not raw or raw.lower() in ("n/a", "na", "none", "unknown"):
        return None
    return None if raw == cvss_score(raw) else raw


def cvss_version(record: Any) -> str | None:
    """The CVSS version of a cves[] row's score ("4.0"), or None.

    It has its own key because the score field is read as a bare number:
    `cvss_score("4.0/9.3")` would return 4.0. A version without a score says
    nothing, so it is left out."""
    if not isinstance(record, dict) or not cvss_score(record.get("cvss")):
        return None
    m = re.fullmatch(r"\s*([2-4](?:\.\d)?)\s*", str(record.get("cvss_version") or ""))
    return m.group(1) if m else None


UPDATE_TYPES = ("update", "correction", "improvement")
UPDATE_TYPE_HEADINGS = {"update": "Update", "correction": "Correction", "improvement": "Improvement"}
# An update, or a correction of a task or the priority (docs/adr/0060), returns
# its entry to the live feed only with a change block:
# `updates[].change: {kind, line}` (docs/pipeline.md § Entry lifecycle).
# `withdrawn`: a fix the entry named was withdrawn or reissued, or did not hold.
CHANGE_KINDS = ("exploited", "priority", "fix", "withdrawn", "action", "affected", "check")
UPDATE_HEADING_RE = re.compile(
    r"^## (Update|Correction|Improvement) — (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$",
    re.MULTILINE,
)
ENTITY_TYPES = ("actor", "campaign", "malware", "tool", "incident", "report",
                "trend", "policy", "product")
SOURCE_ROLES = ("primary", "corroborating")

# The CVE record may stand beside a primary source, for a fixed version or a
# workaround (docs/adr/0055). It is drawn from the other sources, so it counts
# as none, and every list of references names it for what it is.
CVE_RECORD_LABEL = "CVE record, fix data"


def is_cve_record(url: Any) -> bool:
    """True for the CVE record page on cve.org, in any spelling. The gate decides
    the same with `cve_record_page` in tools/fetch_source.py. The two must agree,
    or a page the gate leaves out would count as a source here."""
    try:
        u = urllib.parse.urlsplit(str(url or "").strip())
        host = urllib.parse.unquote(u.hostname or "").lower().rstrip(".")
    except ValueError:
        return False
    path = urllib.parse.unquote(u.path)
    if path in ("", "/") and u.fragment.startswith("/"):  # the hash-route form of the page
        path = urllib.parse.unquote(u.fragment).partition("?")[0]
    path = "/" + posixpath.normpath(path).strip("/").lower()
    return (host == "cve.org" or host.endswith(".cve.org")) and path.startswith("/cverecord")


def counted_sources(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """The `sources[]` rows that count as a source of the finding: every row
    but a CVE record page."""
    return [s for s in entry.get("sources") or []
            if isinstance(s, dict) and not is_cve_record(s.get("url"))]

# Typed entity relationships — the registry's curated threat-graph edges
# (docs/pipeline.md § Relationships, normative). Directed types read
# subject → object and live on the SUBJECT's registry record; symmetric
# types are stored once, on either endpoint. `label` is the forward
# reading rendered on the subject's page, `inverse` the reading rendered
# on the object's page. `same_type` additionally requires both endpoints
# to share one entity type.
_NON_REPORT_TYPES = tuple(t for t in ENTITY_TYPES if t != "report")
RELATION_TYPES = {
    "attributed-to": {
        "subjects": ("campaign", "incident", "malware", "tool"),
        "objects": ("actor",),
        "symmetric": False, "same_type": False,
        "label": "attributed to", "inverse": "attributed activity",
    },
    "uses": {
        "subjects": ("actor", "campaign", "incident"),
        "objects": ("malware", "tool"),
        "symmetric": False, "same_type": False,
        "label": "uses", "inverse": "used by",
    },
    "exploits": {
        "subjects": ("actor", "campaign", "incident"),
        "objects": ("trend", "product"),
        "symmetric": False, "same_type": False,
        "label": "exploits", "inverse": "exploited by",
    },
    # A product is the thing attacked, never the attacker: `affects` is the
    # only edge that points AT one, and nothing points out of a product
    # except `related-to` / `documented-in`.
    "affects": {
        "subjects": ("campaign", "incident", "malware", "tool", "trend"),
        "objects": ("product",),
        "symmetric": False, "same_type": False,
        "label": "affects", "inverse": "affected by",
    },
    "part-of": {
        "subjects": ("incident", "campaign"),
        "objects": ("campaign", "trend"),
        "symmetric": False, "same_type": False,
        "label": "part of", "inverse": "includes",
    },
    "variant-of": {
        "subjects": ("malware", "tool"),
        "objects": ("malware", "tool"),
        "symmetric": False, "same_type": False,
        "label": "variant of", "inverse": "has variant",
    },
    "successor-of": {
        "subjects": ("actor", "campaign", "malware", "tool", "policy"),
        "objects": ("actor", "campaign", "malware", "tool", "policy"),
        "symmetric": False, "same_type": True,
        "label": "successor of", "inverse": "succeeded by",
    },
    "collaborates-with": {
        "subjects": ("actor",),
        "objects": ("actor",),
        "symmetric": True, "same_type": True,
        "label": "collaborates with", "inverse": "collaborates with",
    },
    "overlaps-with": {
        "subjects": ("actor", "campaign", "malware", "tool"),
        "objects": ("actor", "campaign", "malware", "tool"),
        "symmetric": True, "same_type": False,
        "label": "overlaps with", "inverse": "overlaps with",
    },
    "documented-in": {
        "subjects": _NON_REPORT_TYPES,
        "objects": ("report",),
        "symmetric": False, "same_type": False,
        "label": "documented in", "inverse": "documents",
    },
    "related-to": {
        "subjects": ENTITY_TYPES,
        "objects": ENTITY_TYPES,
        "symmetric": True, "same_type": False,
        "label": "related to", "inverse": "related to",
    },
}

# Which brief render section a kind maps to. Orthogonal override at render
# time: deep_dive -> "deep-dive". The "updates" section is derived from the
# entries' `updates[]` changelog (entries updated in the window/day), not
# from a kind. Every kind maps to a section.
KIND_DAILY_SECTION = {
    "threat": "active-threats",
    "incident": "active-threats",
    "outage": "active-threats",
    "vulnerability": "trending-vulnerabilities",
    "research": "research",
    "annual-report": "research",
    "policy": "research",
}

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,59}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RUN_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9:TZ-]{3,63}$")
ENTITY_KEY_RE = re.compile(
    r"^(actor|campaign|malware|tool|incident|report|trend|policy|product):"
    r"[a-z0-9][a-z0-9-]{0,79}$"
)
ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}/[a-z0-9][a-z0-9-]{0,59}$")
# an intelligence requirement of the threat model (entry `requirements[]`)
REQUIREMENT_ID_RE = re.compile(r"^(?:PIR-\d{3}|RFI-\d{4}-\d{3})$")
CVE_ID_RE = re.compile(r"^CVE-\d{4}-\d{4,7}$")
# MITRE ATT&CK technique id (entry `techniques[]`) — T#### or T####.###
TECHNIQUE_ID_RE = re.compile(r"^T\d{4}(\.\d{3})?$")

# Hosts that serve many unrelated publishers under one domain. A cited URL on
# one of them belongs to a source only when its first path segment (the
# account, owner or channel) is the source's own: a PoC repository on
# github.com is no citation of whichever research repository the catalogue
# tracks there. The site's per-source citation counts and run_summary's
# candidate promotion both match through `cites_source`.
SHARED_HOSTS = frozenset({
    "github.com", "gitlab.com", "bitbucket.org", "codeberg.org",
    "gist.github.com", "raw.githubusercontent.com", "huggingface.co",
    "medium.com", "substack.com", "x.com", "twitter.com", "linkedin.com",
    "youtube.com", "reddit.com", "t.me", "bsky.app", "mastodon.social",
    "infosec.exchange", "docs.google.com", "drive.google.com",
    "sites.google.com", "news.google.com", "web.archive.org", "archive.org",
    "pastebin.com", "npmjs.com", "pypi.org",
})
# raw.githubusercontent.com/<owner>/... and github.com/<owner>/... name the
# same account.
_SHARED_HOST_FAMILY = {"raw.githubusercontent.com": "github.com",
                       "gist.github.com": "github.com"}


def url_host_owner(url: str) -> tuple[str, str]:
    """(host without `www.`, lowercased first path segment) of a URL."""
    rest = (url or "").split("//", 1)[-1]
    host, _, path = rest.partition("/")
    host = host.split("@")[-1].split(":", 1)[0].lower().removeprefix("www.")
    owner = path.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0].lower()
    return host, owner


def cites_source(link_url: str, source_url: str) -> bool:
    """Whether a cited URL falls under a source's host: the same host or a
    subdomain of it, and on a shared host the same account as well."""
    lh, lo = url_host_owner(link_url)
    sh, so = url_host_owner(source_url)
    if not lh or not sh:
        return False
    if sh in SHARED_HOSTS or lh in SHARED_HOSTS:
        return (_SHARED_HOST_FAMILY.get(lh, lh) == _SHARED_HOST_FAMILY.get(sh, sh)
                and bool(lo) and lo == so)
    return lh == sh or lh.endswith("." + sh)


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


# The CVE index shows this much of a CVE's title and clips the rest at a word.
# `tools/state_edit.py cve` prints a note on a longer one. Both read it here.
# Half of the 2,052 stored titles are within it (2027-01-02).
CVE_TITLE_CHARS = 110

ENTRY_SLUG_MAX = 60
# Words a slug never ends on: a cut after them reads as a broken phrase.
SLUG_TAIL_STOPWORDS = frozenset(
    "a an the of in on to for and or with by at from via as is are its into over under than".split())


def entry_slug(title: str, limit: int = ENTRY_SLUG_MAX) -> str:
    """The slug of a new entry: `slugify(title)` cut to at most `limit`
    characters at a word boundary, trailing stopwords dropped. A plain
    `[:60]` cut left ids such as `...-access-to-an-encrypte` and
    `...-session-flaw-in-the`, and entry ids are permanent."""
    full = slugify(title)
    cut = full[:limit]
    if len(full) > limit and full[limit] != "-" and "-" in cut:
        cut = cut.rsplit("-", 1)[0]
    parts = cut.strip("-").split("-")
    while len(parts) > 1 and parts[-1] in SLUG_TAIL_STOPWORDS:
        parts.pop()
    return "-".join(parts)


# ---------------------------------------------------------------------------
# Strict YAML-subset parser
# ---------------------------------------------------------------------------


class YamlSubsetError(ValueError):
    """Raised when a document steps outside the supported YAML subset."""


_BOOL_NULL = {"null": None, "~": None, "true": True, "false": False}
_INT_RE = re.compile(r"^-?\d+$")
_FLOAT_RE = re.compile(r"^-?\d+\.\d+$")


def _parse_scalar(token: str):
    token = token.strip()
    if token == "":
        return None
    if token.startswith('"') and token.endswith('"') and len(token) >= 2:
        return token[1:-1].replace('\\"', '"')
    if token.startswith("'") and token.endswith("'") and len(token) >= 2:
        return token[1:-1].replace("''", "'")
    low = token.lower()
    if low in _BOOL_NULL:
        return _BOOL_NULL[low]
    if _INT_RE.match(token):
        try:
            return int(token)
        except ValueError:
            return token
    if _FLOAT_RE.match(token):
        try:
            return float(token)
        except ValueError:
            return token
    return token


def _split_inline_items(inner: str) -> list:
    """Split a flow collection body on top-level commas (quote-aware)."""
    items, buf, quote = [], [], None
    for ch in inner:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in ("'", '"'):
            quote = ch
            buf.append(ch)
            continue
        if ch in "[]{}":
            raise YamlSubsetError("nested flow collections are not supported")
        if ch == ",":
            items.append("".join(buf))
            buf = []
            continue
        buf.append(ch)
    tail = "".join(buf).strip()
    if tail or items:
        items.append("".join(buf))
    return [i.strip() for i in items if i.strip() != ""]


def _parse_flow(token: str):
    token = token.strip()
    if token == "[]":
        return []
    if token == "{}":
        return {}
    if token.startswith("[") and token.endswith("]"):
        return [_parse_scalar(i) for i in _split_inline_items(token[1:-1])]
    if token.startswith("{") and token.endswith("}"):
        out = {}
        for item in _split_inline_items(token[1:-1]):
            if ":" not in item:
                raise YamlSubsetError(f"flow mapping item without colon: {item!r}")
            k, _, v = item.partition(":")
            out[k.strip()] = _parse_scalar(v)
        return out
    return None


def _parse_value_token(token: str):
    token = token.strip()
    flow = _parse_flow(token)
    if flow is not None or token in ("[]", "{}"):
        return flow
    return _parse_scalar(token)


class _Lines:
    def __init__(self, text: str):
        self.raw = text.splitlines()
        self.items = []  # (indent, content, lineno)
        for n, line in enumerate(self.raw, start=1):
            if "\t" in line:
                raise YamlSubsetError(f"line {n}: tabs are not allowed")
            stripped = line.strip()
            if stripped == "" or stripped.startswith("#"):
                continue
            indent = len(line) - len(line.lstrip(" "))
            self.items.append((indent, line.strip(), n, line))
        self.pos = 0

    def peek(self):
        return self.items[self.pos] if self.pos < len(self.items) else None

    def next(self):
        item = self.items[self.pos]
        self.pos += 1
        return item


def _collect_block_scalar(lines: _Lines, parent_indent: int, style: str) -> str:
    """Collect a `>` (folded) or `|` (literal) block scalar's raw lines."""
    collected = []
    while True:
        nxt = lines.peek()
        if nxt is None or nxt[0] <= parent_indent:
            break
        indent, _stripped, _n, raw = lines.next()
        collected.append(raw)
    if not collected:
        return ""
    base = min(len(l) - len(l.lstrip(" ")) for l in collected if l.strip())
    body = [l[base:] if len(l) >= base else "" for l in collected]
    if style == "|":
        return "\n".join(body).rstrip("\n")
    # folded: blank line -> newline, otherwise join with single space
    out, para = [], []
    for l in body:
        if l.strip() == "":
            if para:
                out.append(" ".join(para))
                para = []
        else:
            para.append(l.strip())
    if para:
        out.append(" ".join(para))
    return "\n".join(out).strip()


def _parse_block(lines: _Lines, indent: int):
    """Parse a block (mapping or list) whose entries sit at `indent`."""
    first = lines.peek()
    if first is None:
        return None
    if first[1].startswith("- "):
        return _parse_list(lines, indent)
    if first[1] == "-":
        return _parse_list(lines, indent)
    return _parse_mapping(lines, indent)


def _parse_mapping(lines: _Lines, indent: int) -> dict:
    out = {}
    while True:
        nxt = lines.peek()
        if nxt is None or nxt[0] < indent:
            break
        if nxt[0] > indent:
            raise YamlSubsetError(f"line {nxt[2]}: unexpected indentation")
        if nxt[1].startswith("- ") or nxt[1] == "-":
            raise YamlSubsetError(f"line {nxt[2]}: list item inside a mapping block")
        _i, content, n, _raw = lines.next()
        m = re.match(r"^([^:#]+?):(?:\s+(.*))?$", content)
        if not m:
            raise YamlSubsetError(f"line {n}: expected `key: value`, got {content!r}")
        key = m.group(1).strip().strip('"').strip("'")
        rest = (m.group(2) or "").strip()
        if rest == "":
            nxt2 = lines.peek()
            if nxt2 is not None and nxt2[0] > indent:
                out[key] = _parse_block(lines, nxt2[0])
            else:
                out[key] = None
        elif rest in (">", "|", ">-", "|-"):
            out[key] = _collect_block_scalar(lines, indent, rest[0])
        else:
            out[key] = _parse_value_token(rest)
    return out


def _parse_list(lines: _Lines, indent: int) -> list:
    out = []
    while True:
        nxt = lines.peek()
        if nxt is None or nxt[0] < indent:
            break
        if nxt[0] > indent:
            raise YamlSubsetError(f"line {nxt[2]}: unexpected indentation in list")
        if not (nxt[1].startswith("- ") or nxt[1] == "-"):
            break
        _i, content, n, _raw = lines.next()
        inner = content[1:].strip()  # after the dash
        if inner == "":
            nxt2 = lines.peek()
            if nxt2 is not None and nxt2[0] > indent:
                out.append(_parse_block(lines, nxt2[0]))
            else:
                out.append(None)
            continue
        m = re.match(r"^([^:#]+?):(?:\s+(.*))?$", inner)
        if m and not inner.startswith(("'", '"', "[", "{")):
            # `- key: value` mapping item; continuation keys sit indented
            # deeper than the dash column.
            item = {}
            key = m.group(1).strip().strip('"').strip("'")
            rest = (m.group(2) or "").strip()
            if rest in (">", "|", ">-", "|-"):
                item[key] = _collect_block_scalar(lines, indent + 1, rest[0])
            elif rest == "":
                nxt2 = lines.peek()
                if nxt2 is not None and nxt2[0] > indent + 1:
                    item[key] = _parse_block(lines, nxt2[0])
                else:
                    item[key] = None
            else:
                item[key] = _parse_value_token(rest)
            nxt2 = lines.peek()
            if nxt2 is not None and nxt2[0] > indent and not (
                nxt2[1].startswith("- ") or nxt2[1] == "-"
            ):
                rest_map = _parse_mapping(lines, nxt2[0])
                item.update(rest_map)
            out.append(item)
        else:
            out.append(_parse_value_token(inner))
    return out


_DUP_KEY_RE = re.compile(r"([A-Za-z_][\w.-]*)\s*:(?:\s|$)")
_DUP_BLOCK_RE = re.compile(r"^[>|][+-]?\d*$")


def duplicate_keys(fm_text: str) -> list[tuple[int, str]]:
    """(line, key) for every key that repeats inside one mapping of a YAML
    block (frontmatter, a keys file), which parse_yaml_subset and PyYAML both
    read as the last value alone. Indentation and list items open mappings,
    block-scalar continuation lines are skipped, quoted and flow scalars are
    never keys."""
    dups: list[tuple[int, str]] = []
    stack: list[tuple[int, set]] = []
    block: int | None = None
    for n, line in enumerate(fm_text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        ind = len(line) - len(line.lstrip(" "))
        if block is not None:
            if ind > block:
                continue
            block = None
        body = line[ind:]
        if body.startswith("- ") or body == "-":
            body = body[2:]
            ind += 2
            while stack and stack[-1][0] >= ind:
                stack.pop()
            stack.append((ind, set()))
        while stack and stack[-1][0] > ind:
            stack.pop()
        m = _DUP_KEY_RE.match(body)
        if not m or body.startswith(("'", '"', "{", "[")):
            continue
        if not stack or stack[-1][0] < ind:
            stack.append((ind, set()))
        keys = stack[-1][1]
        if m.group(1) in keys:
            dups.append((n, m.group(1)))
        keys.add(m.group(1))
        if _DUP_BLOCK_RE.match(body[m.end():].strip()):
            block = ind
    return dups


def parse_yaml_subset(text: str):
    """Parse a strict-subset YAML document into Python primitives."""
    lines = _Lines(text)
    if lines.peek() is None:
        return {}
    value = _parse_block(lines, lines.peek()[0])
    leftover = lines.peek()
    if leftover is not None:
        raise YamlSubsetError(f"line {leftover[2]}: trailing content outside document")
    return value


# ---------------------------------------------------------------------------
# Serialiser (emits the same subset the parser accepts — round-trip safe)
# ---------------------------------------------------------------------------

_PLAIN_SCALAR_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 _./+()&≤≥§·—–-]*$")


def _needs_quotes(s: str) -> bool:
    if s == "":
        return True
    low = s.lower()
    if low in _BOOL_NULL or _INT_RE.match(s) or _FLOAT_RE.match(s):
        return True
    if s != s.strip():
        return True
    if any(ch in s for ch in (":", "#", '"', "'", "[", "]", "{", "}", ",", "\n")):
        return True
    if s.startswith(("-", ">", "|", "*", "&", "!", "%", "@", "`", "?")):
        return True
    return not _PLAIN_SCALAR_RE.match(s)


def _dump_scalar(value) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, (int, float)):
        return str(value)
    s = str(value)
    if _needs_quotes(s):
        return '"' + s.replace('"', '\\"') + '"'
    return s


FOLD_WIDTH = 96


def _fold_lines(s: str, width: int = FOLD_WIDTH) -> list | None:
    """Lines for a `>` folded block scalar that round-trips to exactly `s`
    through `_collect_block_scalar`, or None when folding cannot reproduce
    the string (runs of whitespace, leading/trailing blanks on a paragraph,
    a `#`-led line, an empty paragraph). Paragraphs (`\n`-separated) become
    blank-line-separated groups; each paragraph is wrapped on single spaces."""
    import textwrap
    if not s or s != s.strip():
        return None
    out: list = []
    for para in s.split("\n"):
        if para == "" or para != para.strip() or "  " in para:
            return None
        lines = textwrap.wrap(para, width=width, break_long_words=False,
                              break_on_hyphens=False, drop_whitespace=True)
        if not lines or " ".join(lines) != para or any(l.startswith("#") for l in lines):
            return None
        if out:
            out.append("")
        out.extend(lines)
    return out


def _dump_block(value, indent: int, out: list) -> None:
    pad = "  " * indent
    if isinstance(value, dict):
        if not value:
            out[-1] += " {}"
            return
        for k, v in value.items():
            folded = _fold_lines(v) if isinstance(v, str) and len(v) > FOLD_WIDTH else None
            if folded is not None:
                # Long prose (summary, sourcing_note, rationale) is emitted as
                # a `>` folded scalar so the file stays readable in a diff —
                # the parser folds it back to the identical string.
                out.append(f"{pad}{k}: >")
                for line in folded:
                    out.append(f"{pad}  {line}" if line else "")
            elif isinstance(v, str) and "\n" in v:
                out.append(f"{pad}{k}: |")
                for line in v.split("\n"):
                    out.append(f"{pad}  {line}" if line else "")
            elif isinstance(v, dict) and v:
                out.append(f"{pad}{k}:")
                _dump_block(v, indent + 1, out)
            elif isinstance(v, list) and v:
                out.append(f"{pad}{k}:")
                _dump_block(v, indent + 1, out)
            elif isinstance(v, list):
                out.append(f"{pad}{k}: []")
            elif isinstance(v, dict):
                out.append(f"{pad}{k}: {{}}")
            else:
                out.append(f"{pad}{k}: {_dump_scalar(v)}")
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, dict) and item:
                keys = list(item.keys())
                first_k = keys[0]
                first_v = item[first_k]
                if isinstance(first_v, (dict, list)) and first_v:
                    out.append(f"{pad}- {first_k}:")
                    _dump_block(first_v, indent + 2, out)
                elif isinstance(first_v, str) and "\n" in first_v:
                    out.append(f"{pad}- {first_k}: |")
                    for line in first_v.split("\n"):
                        out.append(f"{pad}    {line}" if line else "")
                else:
                    if isinstance(first_v, list):
                        out.append(f"{pad}- {first_k}: []")
                    elif isinstance(first_v, dict):
                        out.append(f"{pad}- {first_k}: {{}}")
                    else:
                        out.append(f"{pad}- {first_k}: {_dump_scalar(first_v)}")
                rest = {k: item[k] for k in keys[1:]}
                if rest:
                    _dump_block(rest, indent + 1, out)
            elif isinstance(item, list):
                raise YamlSubsetError("cannot serialise a list nested directly in a list")
            else:
                out.append(f"{pad}- {_dump_scalar(item)}")
    else:
        out.append(f"{pad}{_dump_scalar(value)}")


def dump_yaml_subset(value) -> str:
    """Serialise Python primitives into the strict YAML subset."""
    out: list = []
    _dump_block(value, 0, out)
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# Frontmatter documents
# ---------------------------------------------------------------------------

_FM_RE = re.compile(r"\A---\n(.*?)\n---\n?(.*)\Z", re.DOTALL)


def split_frontmatter(text: str):
    """Split a document into (frontmatter_text, body). Raises on missing FM."""
    m = _FM_RE.match(text)
    if not m:
        raise YamlSubsetError("document does not start with a `---` frontmatter block")
    return m.group(1), m.group(2).lstrip("\n")


def compose_frontmatter_doc(frontmatter: dict, body: str) -> str:
    """Serialise a frontmatter dict + Markdown body into a document."""
    return "---\n" + dump_yaml_subset(frontmatter) + "---\n\n" + body.strip() + "\n"


# ---------------------------------------------------------------------------
# Taxonomy (same file format as v2 — flat keys with `- value` lists)
# ---------------------------------------------------------------------------


def parse_taxonomy(path: Path = TAXONOMY_PATH) -> dict:
    """Parse site/taxonomy.yaml into {key: set(values)}."""
    tax: dict = {}
    current = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        m = re.match(r"^([a-z_]+):\s*$", line)
        if m:
            current = m.group(1)
            tax[current] = set()
            continue
        m = re.match(r"^\s+-\s+(.+)$", line)
        if m and current:
            tax[current].add(m.group(1).strip())
    return tax


# ---------------------------------------------------------------------------
# Entry loading
# ---------------------------------------------------------------------------

ENTRY_DEFAULTS = {
    "priority": "notable",
    "immediate_action": None,
    "event_date": None,
    "tags": [],
    "regions": [],
    "sectors": [],
    "entities": [],
    "techniques": [],
    "affected_products": [],
    "cves": [],
    "sources": [],
    "closed_sources": [],
    "evidence": [],
    "verification": "multi-source",
    "sourcing_note": None,
    "confidence": "high",
    "updated_at": None,
    "updates": [],
    "references": [],
    "deep_dive": False,
    "deep_dive_category": None,
    "org_triage": None,
    "rule_advisory": None,   # a rule of the organization admitted the entry, not triage (docs/pipeline.md)
    "rule_admission": None,  # a rule of config/vulnerability-rules.yaml admitted it, not triage (docs/pipeline.md)
    "classification": None,
    "surface_hit": False,
    "actions": [],
    "migrated_from": None,
}

ENTRY_REQUIRED = ("schema", "kind", "title", "headline", "summary", "discovered_at", "run_id")


def surface_hit(entry: dict) -> bool:
    """The entry is in because it names something of the organization's attack surface."""
    return bool(entry.get("surface_hit"))


def load_entry(path: Path, root: Path = ROOT) -> dict:
    """Load one entry file into a dict: frontmatter fields + id/date/slug/path/body."""
    text = path.read_text(encoding="utf-8")
    fm_text, body = split_frontmatter(text)
    fm = parse_yaml_subset(fm_text)
    if not isinstance(fm, dict):
        raise YamlSubsetError(f"{path}: frontmatter is not a mapping")
    # Deep-copy the defaults: the list/dict defaults (`updates`, `tags`, …)
    # must never be shared between entries (a consumer appending to one
    # entry's `updates` would otherwise mutate every entry that lacked the key).
    entry = copy.deepcopy(ENTRY_DEFAULTS)
    entry.update(fm)
    entry["slug"] = path.stem
    entry["date"] = path.parent.name
    entry["id"] = f"{entry['date']}/{entry['slug']}"
    entry["path"] = str(path.relative_to(root)) if path.is_relative_to(root) else str(path)
    entry["body"] = body
    return entry


def collect_entries(entries_dir: Path = ENTRIES_DIR, root: Path = ROOT) -> list:
    """Load every entry, sorted by (discovered_at, id) ascending."""
    entries = []
    if not entries_dir.is_dir():
        return entries
    for day_dir in sorted(entries_dir.iterdir()):
        if not day_dir.is_dir() or not DATE_RE.match(day_dir.name):
            continue
        for path in sorted(day_dir.glob("*.md")):
            entries.append(load_entry(path, root=root))
    entries.sort(key=lambda e: (str(e.get("discovered_at") or ""), e["id"]))
    return entries


def entries_in_window(entries: list, since: datetime, until: datetime | None = None,
                      *, activity: bool = False) -> list:
    """Filter entries whose discovered_at falls in [since, until).

    With `activity=True` the window keys on the entry's ACTIVITY moment —
    `entry_activity_ts` — so an entry that received a
    changelog record inside the window is in the window even when it was
    first published long before it (v4.0: an update floats the entry back
    to the top of the live brief)."""
    out = []
    for e in entries:
        ts = parse_ts(entry_activity_ts(e) if activity else e.get("discovered_at"))
        if ts is None:
            continue
        if ts >= since and (until is None or ts < until):
            out.append(e)
    return out


def returning_correction(rec: object) -> bool:
    """True for a correction that returns its entry to the brief: a task or
    the priority of a critical or high entry was wrong, and the record says
    so in a change line (v4.163). `updated_at` does not move for it, so the
    record alone says when the entry returned."""
    change = rec.get("change") if isinstance(rec, dict) else None
    return (isinstance(change, dict) and rec.get("type") == "correction" and not rec.get("internal")
            and bool(str(change.get("line") or "").strip()))


def entry_activity_ts(entry: dict) -> str | None:
    """The entry's latest activity timestamp as a string: the latest of
    `discovered_at`, `updated_at` and the `at` of a correction that returned
    the entry. All are fixed-width UTC ISO-8601 Z strings, so a lexical max
    is a temporal max. This is the sort key of the live brief and the feed
    order (v4.0)."""
    stamps = [entry.get("discovered_at"), entry.get("updated_at")]
    stamps += [r.get("at") for r in entry.get("updates") or [] if returning_correction(r)]
    return max((s for s in stamps if isinstance(s, str) and s), default=None)


def split_update_sections(body: str) -> tuple[str, list]:
    """Split an entry body into (main analysis, [update sections]).

    Update sections are the trailing `## <Type> — <at>` blocks the entry
    lifecycle appends (docs/pipeline.md § Entry lifecycle), one per
    `updates[]` record. Each returned section is
    `{"type": "update"|"correction"|"improvement", "at": <ts>, "body": <markdown>}`
    in document order. The main analysis is everything before the first
    such heading (stripped). Renderers use this to style each update as a
    timestamped block; the gate uses it to pair sections with records."""
    text = body or ""
    matches = list(UPDATE_HEADING_RE.finditer(text))
    if not matches:
        return text.strip(), []
    main = text[: matches[0].start()].strip()
    sections = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections.append({
            "type": m.group(1).lower(),
            "at": m.group(2),
            "body": text[m.end():end].strip(),
        })
    return main, sections


def update_section_heading(rtype: str, at: str) -> str:
    """The exact body heading that pairs with an `updates[]` record."""
    return f"## {UPDATE_TYPE_HEADINGS.get(rtype, 'Update')} — {at}"


def parse_ts(value) -> datetime | None:
    if not value or not isinstance(value, str):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def classification_code(entry: dict) -> str:
    """Render an entry's intelligence classification as a single token, e.g.
    reliability `B` + credibility `2` -> ``B2``. Empty string when the entry
    carries no `classification` block (vulnerability-kind entries use
    `org_triage` instead)."""
    c = entry.get("classification")
    if not isinstance(c, dict):
        return ""
    rel = str(c.get("reliability") or "").strip()
    cred = str(c.get("credibility") if c.get("credibility") is not None else "").strip()
    return f"{rel}{cred}"


# ---------------------------------------------------------------------------
# Registry loading
# ---------------------------------------------------------------------------


def load_registry(path: Path = REGISTRY_PATH) -> dict:
    """Load entities/registry.yaml → {key: entity-dict}."""
    if not path.exists():
        return {}
    doc = parse_yaml_subset(path.read_text(encoding="utf-8"))
    if not isinstance(doc, dict):
        raise YamlSubsetError(f"{path}: registry document is not a mapping")
    out = {}
    for ent in doc.get("entities") or []:
        if isinstance(ent, dict) and ent.get("key"):
            out[ent["key"]] = ent
    return out


def registry_relations(registry: dict) -> list:
    """Flatten every curated `relations[]` edge into one record per edge:

        {"subject", "object", "type", "source", "note", "symmetric",
         "label", "inverse"}

    Storage direction is preserved (subject = the record carrying the
    edge). Malformed edges are skipped — `validate_registry` is the layer
    that rejects them; this helper is for renderers/exporters operating on
    an already-validated registry."""
    out = []
    for key, ent in registry.items():
        if not isinstance(ent, dict) or ent.get("merged_into"):
            continue
        for rel in ent.get("relations") or []:
            if not isinstance(rel, dict):
                continue
            rtype = rel.get("type")
            spec = RELATION_TYPES.get(rtype)
            to = rel.get("to")
            if spec is None or not isinstance(to, str) or to not in registry:
                continue
            out.append({
                "subject": key,
                "object": to,
                "type": rtype,
                "source": rel.get("source"),
                "note": rel.get("note"),
                "symmetric": spec["symmetric"],
                "label": spec["label"],
                "inverse": spec["inverse"],
            })
    return out


def resolve_entity_key(registry: dict, key: str) -> str:
    """Follow a `merged_into` tombstone to its canonical key (single hop).

    Registry keys are permanent (immutable entries reference them), so a
    duplicate entity is merged by tombstoning it: the record keeps its key
    and gains `merged_into: <canonical-key>`. Consumers call this helper so
    old references keep resolving to the surviving entity."""
    ent = registry.get(key)
    if isinstance(ent, dict):
        merged = ent.get("merged_into")
        if isinstance(merged, str) and merged in registry:
            return merged
    return key


def prose_match_labels(ent: dict) -> list:
    """The labels (name + aliases) that may attach an entry to this entity
    by appearing in its prose: every label EXCEPT the record's
    `ambiguous_labels`.

    Some real entity names are also ordinary vocabulary or another thing's
    name: the actor that calls itself "fingerprint", the alias "Falcon"
    (CrowdStrike's product), "Troy" (Troy Hunt), "Everest" (Everest Forms).
    Phrase matching cannot tell those apart, so a curated record lists them
    in `ambiguous_labels`: they stay display and dedup labels, but only an
    explicit `entities[]` key attaches an entry through them. Comparison is
    case-insensitive (docs/pipeline.md § Entity registry)."""
    blocked = {str(a).strip().lower() for a in (ent.get("ambiguous_labels") or [])
               if isinstance(a, str)}
    out = []
    for label in [ent.get("name")] + list(ent.get("aliases") or []):
        if isinstance(label, str) and label.strip() and label.strip().lower() not in blocked:
            out.append(label)
    return out


# ---------------------------------------------------------------------------
# Affected products as entities (docs/pipeline.md § Products)
# ---------------------------------------------------------------------------
#
# `affected_products[]` is authored per entry with the precision a triage
# reader needs ("Microsoft SharePoint Server 2019"), which is exactly the
# wrong granularity for a pivot: nobody wants one page per release. So the
# string resolves to a PRODUCT ENTITY key, and the entry keeps its precise
# string. Resolution is two-stage:
#
#   1. the registry's own `product:` records — their `name` and `aliases`
#      are the curated merge surface, so an operator merges two spellings by
#      adding an alias, never by rewriting entries;
#   2. a mechanical fallback that drops a trailing release year, dotted
#      version or edition word and slugifies the rest.
#
# Bare integers are NEVER stripped: "Microsoft 365" and "Dynamics 365" are
# product names, not versions, and the 4-digit rule keeps them intact while
# still folding "…Server 2019" and "ColdFusion 2025".

_PRODUCT_VERSION_TAIL = re.compile(
    r"\s+((?:19|20)\d{2}|\d+\.\d+(?:\.\d+)*[a-z]?|v\d+(?:\.\d+)*|r\d+)$",
    re.IGNORECASE,
)
_PRODUCT_EDITION_TAIL = re.compile(
    r"\s+(subscription edition|standard edition|enterprise edition"
    r"|community edition|server core|lts|esr)$",
    re.IGNORECASE,
)
# Strings that name a vendor or a delivery channel rather than a product.
# They stay in `affected_products[]` (the entry said what it said) but never
# become an entity: a "Microsoft" node would attach to a third of the store.
PRODUCT_NON_ENTITIES = frozenset({
    "microsoft", "google", "apple", "cisco", "oracle", "sap", "adobe",
    "siemens", "vmware", "fortinet", "citrix", "ibm", "linux", "windows",
    "various", "multiple", "unknown", "n/a",
})


def product_display_name(raw: str) -> str:
    """`Microsoft SharePoint Server 2019` → `Microsoft SharePoint Server` ·
    the mechanical family name behind one precise product string."""
    name = re.sub(r"\s+", " ", str(raw or "")).strip()
    prev = None
    while prev != name:
        prev = name
        name = _PRODUCT_EDITION_TAIL.sub("", name).strip()
        name = _PRODUCT_VERSION_TAIL.sub("", name).strip()
    return name


def _fold_product_label(label: str) -> str:
    """Comparison key for a product label: case, punctuation and spacing
    all collapse, so `SonicWall SMA1000` and `SonicWall SMA 1000` meet."""
    return re.sub(r"[^a-z0-9]+", "", str(label or "").lower())


def product_alias_index(registry: dict) -> dict:
    """folded label → canonical `product:` key, from every product record's
    name and aliases. Tombstones resolve to their surviving record, so a
    merge never orphans the entries that named the old spelling."""
    index: dict = {}
    for key, ent in (registry or {}).items():
        if not isinstance(ent, dict) or str(ent.get("type") or "") != "product":
            continue
        canonical = resolve_entity_key(registry, key)
        for label in [ent.get("name"), key.split(":", 1)[-1]] + list(ent.get("aliases") or []):
            folded = _fold_product_label(label if isinstance(label, str) else "")
            if folded:
                index.setdefault(folded, canonical)
    return index


def product_key(raw: str, alias_index: dict | None = None) -> str:
    """The `product:<slug>` key one `affected_products[]` string resolves
    to, or "" when the string names a vendor rather than a product."""
    raw = re.sub(r"\s+", " ", str(raw or "")).strip()
    if not raw:
        return ""
    if alias_index:
        hit = alias_index.get(_fold_product_label(raw))
        if hit:
            return hit
    name = product_display_name(raw)
    if not name or name.lower() in PRODUCT_NON_ENTITIES:
        return ""
    if alias_index:
        hit = alias_index.get(_fold_product_label(name))
        if hit:
            return hit
    slug = _cap_slug(slugify(name))
    return f"product:{slug}" if slug else ""


def _cap_slug(slug: str, limit: int = 80) -> str:
    """Registry keys allow 80 slug characters. A product string that
    carries a whole clause ("… OEM rebrand lineage match, implant presence
    unconfirmed") is truncated at a word boundary rather than rejected, so
    one over-long authoring choice never costs the product its entity."""
    if len(slug) <= limit:
        return slug
    cut = slug[:limit]
    head, sep, _tail = cut.rpartition("-")
    return (head if sep and len(head) >= limit // 2 else cut).rstrip("-")


def entry_product_keys(entry: dict, alias_index: dict | None = None) -> list:
    """Every product entity an entry attaches to, in first-seen order and
    de-duplicated (two release-precise strings collapse to one product)."""
    out: list = []
    for raw in (entry or {}).get("affected_products") or []:
        key = product_key(raw, alias_index)
        if key and key not in out:
            out.append(key)
    return out


# ---------------------------------------------------------------------------
# MITRE ATT&CK dataset (attack/enterprise-attack.json — see attack/README.md)
# ---------------------------------------------------------------------------


def load_attack_dataset(path: Path = ATTACK_DATASET_PATH) -> dict | None:
    """Load the pinned ATT&CK dataset written by tools/attack_data.py.

    Returns the whole dataset dict ({attack_version, tactics, techniques, …})
    or None when the file is absent. Consumers must not hardcode tactic or
    technique tables — releases rename tactics and revoke techniques, and
    the pin is updated via `tools/attack_data.py --update`."""
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def resolve_technique_id(attack_techniques: dict, tid: str, max_hops: int = 5) -> str:
    """Follow ATT&CK `revoked_by` forwarding to the surviving technique id.

    The ATT&CK analogue of `resolve_entity_key`: entries are immutable, so a
    T-id cited before MITRE revoked it must keep resolving. Returns the input
    unchanged when the id is unknown or not revoked-forwarded."""
    seen = set()
    cur = tid
    while max_hops > 0:
        max_hops -= 1
        rec = attack_techniques.get(cur)
        nxt = rec.get("revoked_by") if isinstance(rec, dict) else None
        if not nxt or nxt in seen or nxt not in attack_techniques:
            return cur
        seen.add(cur)
        cur = nxt
    return cur


# T-ids as they appear in prose bodies (legacy entries predate the
# `techniques[]` frontmatter field and carry their mappings in prose only).
PROSE_TECHNIQUE_RE = re.compile(r"\bT\d{4}(?:\.\d{3})?\b")


def entry_technique_ids(entry: dict, attack_techniques: dict | None = None) -> list:
    """Effective ATT&CK technique ids for an entry, sorted.

    Union of the canonical `techniques[]` frontmatter field and T-ids
    extracted from the body prose (the only mapping surface of entries that
    predate the field — entries are immutable, so prose extraction stays
    permanently). Prose-extracted ids are kept only when the pinned dataset
    knows them (guards against T-shaped false positives); frontmatter ids
    are kept unconditionally — they may be newer than the pin, which
    `tools/check_run.py` surfaces as a WARN, never silently drops. When a
    dataset is provided, revoked ids resolve forward via `revoked_by`. An
    `outage` has none, whatever an older section of its body names."""
    if entry.get("kind") == "outage":
        return []
    ids = set()
    for t in entry.get("techniques") or []:
        if isinstance(t, str) and TECHNIQUE_ID_RE.match(t):
            ids.add(t)
    body = entry.get("body") or ""
    for m in PROSE_TECHNIQUE_RE.findall(body):
        if attack_techniques is None or m in attack_techniques:
            ids.add(m)
    if attack_techniques:
        ids = {resolve_technique_id(attack_techniques, t) for t in ids}
    return sorted(ids)


# ---------------------------------------------------------------------------
# Run-record loading
# ---------------------------------------------------------------------------


def load_run_record(path: Path, root: Path = ROOT) -> dict:
    text = path.read_text(encoding="utf-8")
    fm_text, body = split_frontmatter(text)
    fm = parse_yaml_subset(fm_text)
    if not isinstance(fm, dict):
        raise YamlSubsetError(f"{path}: run-record frontmatter is not a mapping")
    fm["body"] = body
    fm["date_dir"] = path.parent.name
    fm["path"] = str(path.relative_to(root)) if path.is_relative_to(root) else str(path)
    if not fm.get("run_id"):
        fm["run_id"] = path.stem
    return fm


def collect_runs(runs_dir: Path = RUNS_DIR, root: Path = ROOT) -> list:
    """Load every run record, sorted by (started, run_id) ascending."""
    runs = []
    if not runs_dir.is_dir():
        return runs
    for day_dir in sorted(runs_dir.iterdir()):
        if not day_dir.is_dir() or not DATE_RE.match(day_dir.name):
            continue
        for path in sorted(day_dir.glob("*.md")):
            runs.append(load_run_record(path, root=root))
    runs.sort(key=lambda r: (str(r.get("started") or ""), str(r.get("run_id"))))
    return runs


# ---------------------------------------------------------------------------
# Schema validation (structural — URL liveness / dedup / budgets live in
# tools/check_run.py; this layer is what site/build.py also enforces)
# ---------------------------------------------------------------------------


def _is_str(v) -> bool:
    return isinstance(v, str) and v.strip() != ""


def _is_str_list(v) -> bool:
    return isinstance(v, list) and all(isinstance(i, str) for i in v)


# The versions of a cves[] row as data, beside the reader's `affected` and
# `fixed` texts (docs/pipeline.md § Field semantics). The item keys are those
# of a CVE's facts line (docs/adr/0084), so a consumer reads one shape.
RANGE_ROW_KEYS = ("affected_ranges", "fixed_versions", "ranges_complete")
RANGE_ITEM_KEYS = ("product", "scheme", "introduced", "fixed", "last_affected")
_RANGE_KEY_LIKE_RE = re.compile(r"range|complete|(?:affected|fixed)[_-]?version|(?:affected|fixed)[_-]", re.I)
_NOT_ONE_VERSION_RE = re.compile(r"[<>=≤≥,;]|\b(?:before|prior|through|until|later|earlier|and|or|all|any)\b", re.I)


def _version_defect(where: str, v) -> str | None:
    if not isinstance(v, str):
        return (f"{where} is {v!r}, a YAML {type(v).__name__}: quote every version (\"42.10\"), "
                "a bare 42.10 is read as the number 42.1")
    if not v.strip() or v != v.strip() or not re.search(r"\d", v) or _NOT_ONE_VERSION_RE.search(v):
        return (f"{where} is {v!r}: one version as the cited page prints it. Words, a condition and a range in "
                "words stay in `affected` and `fixed`")
    return None


# A branch written as a pattern ("11.x", "11.0.*") is no version a range can start or end at.
_BRANCH_PATTERN_RE = re.compile(r"(?:^|[.\-_ ])(?:x+|\*+)$", re.I)


def _bound_defect(where: str, v) -> str | None:
    """A bound of a range: one version, and never a pattern for a branch."""
    if why := _version_defect(where, v):
        return why
    if _BRANCH_PATTERN_RE.search(v):
        return (f"{where} is {v!r}, a pattern for a branch and no version. A range needs a start that the cited page "
                "states, and a start is never computed. A bound for a branch whose start the page does not state "
                "gives no range: its fix goes into `fixed_versions`, and `ranges_complete` is `false`")
    return None


def has_range_keys(cve) -> bool:
    """A cves[] row carries one of the structured version keys."""
    return isinstance(cve, dict) and any(k in cve for k in RANGE_ROW_KEYS)


def range_defects(cve: dict, products) -> list:
    """Shape defects of the structured versions of one cves[] row, as fix
    messages. A row without the keys has none: they stand on new entries only,
    and the gate says which entries owe them."""
    out = []
    for k in cve:
        if k not in RANGE_ROW_KEYS and k not in ("affected", "fixed") and _RANGE_KEY_LIKE_RE.search(str(k)):
            out.append(f"key `{k}` is none of {', '.join(RANGE_ROW_KEYS)}: write the key as it is named")
    if not has_range_keys(cve):
        return out
    gone = [k for k in RANGE_ROW_KEYS if k not in cve]
    if gone:
        out.append(f"the three keys come together, {', '.join(f'`{k}`' for k in gone)} missing: `affected_ranges: []` "
                   "and `fixed_versions: []` when no cited page states them, `ranges_complete: false` then")
    ranges = cve.get("affected_ranges")
    if "affected_ranges" in cve and not isinstance(ranges, list):
        out.append(f"`affected_ranges` is {ranges!r}: a list of ranges, `[]` when no cited page states a clear one")
    names = [p for p in products or [] if isinstance(p, str)]
    for i, r in enumerate(ranges if isinstance(ranges, list) else []):
        where = f"affected_ranges[{i}]"
        if not isinstance(r, dict):
            out.append(f"{where} is {r!r}: a mapping of `product`, `introduced` and `fixed` or `last_affected`")
            continue
        for k in r:
            if k not in RANGE_ITEM_KEYS:
                out.append(f"{where} has the key `{k}`, which is none of {', '.join(RANGE_ITEM_KEYS)}")
        if r.get("product") not in names:
            out.append(f"{where}.product {r.get('product')!r} is none of the entry's `affected_products[]`: "
                       "write the name as it stands there")
        if "introduced" not in r:
            out.append(f"{where} has no `introduced`: the start the cited page states, \"0\" only where the page "
                       "gives the bound for the product without naming a branch (\"all versions before 41.3\"). "
                       "Where the page states no start there is no range: the fix goes into `fixed_versions`, and "
                       "`ranges_complete` is `false`")
        if "fixed" in r and "last_affected" in r:
            out.append(f"{where} has `fixed` and `last_affected`: one end only, the first version without the flaw "
                       "or the last version with it")
        for k in ("introduced", "fixed", "last_affected"):
            if k in r and (why := _bound_defect(f"{where}.{k}", r[k])):
                out.append(why)
        if "scheme" in r and not _is_str(r["scheme"]):
            out.append(f"{where}.scheme is {r['scheme']!r}: the name of the version scheme as text, or no key")
    fixed = cve.get("fixed_versions")
    if "fixed_versions" in cve and not isinstance(fixed, list):
        out.append(f"`fixed_versions` is {fixed!r}: a list of versions, `[]` when no cited page states one")
    for i, v in enumerate(fixed if isinstance(fixed, list) else []):
        if why := _version_defect(f"fixed_versions[{i}]", v):
            out.append(why)
        elif v in fixed[:i]:
            out.append(f"fixed_versions[{i}] repeats {v!r}: every first fixed version stands once")
    done = cve.get("ranges_complete")
    if "ranges_complete" in cve and not isinstance(done, bool):
        out.append(f"`ranges_complete` is {done!r}: `true` or `false`, unquoted")
    if done is True and not (isinstance(ranges, list) and ranges):
        out.append("`ranges_complete: true` without a range: `true` says that `affected_ranges` holds every range "
                   "the cited page states, so it needs at least one")
    return out


def products_without_summary(entries, registry: dict) -> list:
    """[(key, name)] of the `product:` records that the `affected_products[]`
    of these entries resolve to and that say nothing about what the product
    is, by name. The gate's note and `tools/sync_products.py --no-summary`."""
    aliases = product_alias_index(registry)
    named = {}
    for e in entries or []:
        for raw in e.get("affected_products") or []:
            key = product_key(str(raw), aliases)
            if key and key in registry and not str((registry[key] or {}).get("summary") or "").strip():
                named.setdefault(key, str(raw))
    return sorted(named.items(), key=lambda kv: kv[1].lower())


def merged_ids(rec: object) -> list[str]:
    """Entry ids a changelog record folded into its entry (`merged_from`).

    A string for the v4.0 migration's one-to-one folds; a list when a later
    consolidation folds several duplicate entries of one finding into the
    surviving entry in a single record (v4.19). Consumers (link
    resolution) always go through this helper."""
    mf = rec.get("merged_from") if isinstance(rec, dict) else None
    if mf is None or mf == "":
        return []
    vals = mf if isinstance(mf, list) else [mf]
    return [str(v) for v in vals if v not in (None, "")]

RULE_ADVISORY_KEYS = ("ids", "component", "product_id", "rule", "computed_at")
ADVISORY_ID_RE = re.compile(r"^adv-[0-9a-f]{8}$")


def rule_advisory_problems(block, kind) -> list:
    """What is wrong with an entry's `rule_advisory`: the computed advisories
    (tools/vuln.py) the entry was written for, and the rule that admitted them.
    Null on every entry that triage admitted."""
    if block is None:
        return []
    if not isinstance(block, dict):
        return ["rule_advisory must be null or {" + ", ".join(RULE_ADVISORY_KEYS) + "}"]
    out = [f"rule_advisory has an unknown key {k!r}" for k in block if k not in RULE_ADVISORY_KEYS]
    if kind != "vulnerability":
        out.append("rule_advisory is allowed on kind vulnerability only")
    ids = block.get("ids")
    if not isinstance(ids, list) or not ids or len(set(map(str, ids))) != len(ids) \
            or not all(ADVISORY_ID_RE.match(str(i)) for i in ids):
        out.append("rule_advisory.ids must list each computed advisory once, as adv-<8 hex digits>")
    out += [f"rule_advisory.{k} missing" for k in ("component", "rule") if not _is_str(block.get(k))]
    if block.get("product_id") is not None and not str(block["product_id"]).startswith("product:"):
        out.append("rule_advisory.product_id must be a product: key or null")
    if not re.match(r"^\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?Z$", str(block.get("computed_at"))):
        out.append("rule_advisory.computed_at must be a UTC time YYYY-MM-DDTHH:MMZ")
    return out


RULE_ADMISSION_KEYS = ("ids", "rule", "family", "computed_at")
DUE_ID_RE = re.compile(r"^due-[0-9a-f]{8}$")


@functools.cache
def rule_names() -> frozenset | None:
    """Every name that `rule_admission.rule` can hold: the rules of config/vulnerability-rules.yaml, and the names that events of
    the CVE history hold, so that an entry stays valid when its rule leaves the file. None when the file cannot be read, which
    `tools/vuln.py check` reports."""
    if (tools := str(ROOT / "tools")) not in sys.path:
        sys.path.append(tools)
    import vuln_rules  # late: it is needed for an entry with the block only
    try:
        names = {r["name"] for r in vuln_rules.load_rules(ROOT / "config" / "vulnerability-rules.yaml").all}
    except (OSError, ValueError):
        return None
    for path in ("state/cve_history.jsonl", "state/vuln/cve_history.jsonl"):
        if (ROOT / path).is_file():
            names.update(re.findall(r'"rule": ?"([a-z0-9-]+)"', (ROOT / path).read_text(encoding="utf-8", errors="replace")))
    return frozenset(names)


def rule_admission_problems(fm: dict) -> list:
    """What is wrong with an entry's `rule_admission`: the due findings of the
    CVE stream (tools/vuln.py) the entry covers, and the rule that admitted
    them. Null on every other entry. It has no word on the priority, which the
    agent sets."""
    block = fm.get("rule_admission")
    if block is None:
        return []
    if not isinstance(block, dict):
        return ["rule_admission must be null or {" + ", ".join(RULE_ADMISSION_KEYS) + "}"]
    out = [f"rule_admission has an unknown key {k!r}" for k in block if k not in RULE_ADMISSION_KEYS]
    out += [f"rule_admission.{k} missing" for k in RULE_ADMISSION_KEYS if k not in block]
    ids = block.get("ids")
    if not isinstance(ids, list) or not ids or len(set(map(str, ids))) != len(ids) \
            or not all(DUE_ID_RE.match(str(i)) for i in ids):
        out.append("rule_admission.ids must list each due finding once, as due-<8 hex digits>")
    rule = str(block.get("rule") or "")
    if rule not in ("score", "exploited") and (not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", rule) or (names := rule_names()) is not None and rule not in names):
        out.append("rule_admission.rule must be the name of a rule in config/vulnerability-rules.yaml")  # "score" and "exploited" were the two rules before the file
    if block.get("family") is not None and not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", str(block.get("family") or "")):
        out.append("rule_admission.family must be the key of a group in config/well-known-products.yaml, or null when the product is in none")
    if not re.match(r"^\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?Z$", str(block.get("computed_at"))):
        out.append("rule_admission.computed_at must be a UTC time YYYY-MM-DDTHH:MMZ")
    if not fm.get("cves"):
        out.append("rule_admission needs the CVEs of the finding in cves[]")
    return out


def validate_entry(entry: dict, taxonomy: dict, registry_keys=None) -> list:
    """Return a list of human-readable schema errors (empty = valid)."""
    errs = []
    eid = entry.get("id", "<unknown>")

    def err(msg):
        errs.append(f"{eid}: {msg}")

    if entry.get("schema") != ENTRY_SCHEMA_VERSION:
        err(f"schema must be {ENTRY_SCHEMA_VERSION}")
    for field in ENTRY_REQUIRED:
        if field == "schema":
            continue
        if not _is_str(entry.get(field)) and not isinstance(entry.get(field), int):
            err(f"required field `{field}` missing or empty")
    if entry.get("kind") not in KINDS:
        err(f"kind {entry.get('kind')!r} not in {KINDS}")
    if entry.get("priority") not in PRIORITIES:
        err(f"priority {entry.get('priority')!r} not in {PRIORITIES}")
    if entry.get("verification") not in VERIFICATIONS:
        err(f"verification {entry.get('verification')!r} not in {VERIFICATIONS}")
    if entry.get("confidence") not in CONFIDENCES:
        err(f"confidence {entry.get('confidence')!r} not in {CONFIDENCES}")

    slug = entry.get("slug", "")
    if not SLUG_RE.match(slug or ""):
        err(f"slug {slug!r} must match {SLUG_RE.pattern}")
    if not DATE_RE.match(entry.get("date") or ""):
        err("folder date is not YYYY-MM-DD")
    ts = parse_ts(entry.get("discovered_at"))
    if ts is None:
        err("discovered_at is not a UTC ISO 8601 `YYYY-MM-DDTHH:MM:SSZ` timestamp")
    elif entry.get("date") and ts.strftime("%Y-%m-%d") != entry["date"]:
        err(f"folder date {entry['date']} != discovered_at date {ts.strftime('%Y-%m-%d')}")
    if entry.get("event_date") is not None and not DATE_RE.match(str(entry["event_date"])):
        err("event_date must be YYYY-MM-DD or null")

    headline = entry.get("headline") or ""
    if len(headline) > 160:
        err(f"headline is {len(headline)} chars (max 160)")

    # priority <-> immediate_action consistency
    ia = entry.get("immediate_action")
    if entry.get("priority") == "critical" and not isinstance(ia, dict):
        err("priority critical requires an immediate_action block")
    if isinstance(ia, dict):
        if entry.get("priority") != "critical":
            err("immediate_action present but priority is not critical")
        if not _is_str(ia.get("title")) or not _is_str(ia.get("action")):
            err("immediate_action requires `title` and `action`")

    # taxonomy-controlled vocab
    themes = taxonomy.get("themes", set()) | taxonomy.get("nexus", set())
    for t in entry.get("tags") or []:
        if t not in themes:
            err(f"tag {t!r} not in taxonomy themes/nexus")
    if not entry.get("tags"):
        err("at least one tag required")
    for r in entry.get("regions") or []:
        if r not in taxonomy.get("regions", set()):
            err(f"region {r!r} not in taxonomy regions")
    if not entry.get("regions"):
        err("at least one region required")
    for s in entry.get("sectors") or []:
        if s not in taxonomy.get("sectors", set()):
            err(f"sector {s!r} not in taxonomy sectors")

    # entities
    for key in entry.get("entities") or []:
        if not isinstance(key, str) or not ENTITY_KEY_RE.match(key):
            err(f"entity key {key!r} is not `<type>:<slug>`")
        elif registry_keys is not None and key not in registry_keys:
            err(f"entity key {key!r} not present in entities/registry.yaml")

    # machine-readable triage layer (optional fields; strict when present)
    for t in entry.get("techniques") or []:
        if not isinstance(t, str) or not TECHNIQUE_ID_RE.match(t):
            err(f"techniques value {t!r} is not an ATT&CK technique id (T#### or T####.###)")
    for p in entry.get("affected_products") or []:
        if not _is_str(p):
            err(f"affected_products value {p!r} is not a non-empty string")

    # CVE records
    for cve in entry.get("cves") or []:
        if not isinstance(cve, dict):
            err(f"cves[] item is not a mapping: {cve!r}")
            continue
        cid = cve.get("id") or ""
        if not CVE_ID_RE.match(str(cid)):
            err(f"cve id {cid!r} is not CVE-YYYY-NNNN…")
        if cve.get("type") is not None and cve.get("type") not in taxonomy.get("cve_types", set()):
            err(f"{cid}: cve type {cve.get('type')!r} not in taxonomy cve_types")
        if cve.get("vector") not in taxonomy.get("cve_vectors", set()):
            err(f"{cid}: vector {cve.get('vector')!r} not in taxonomy cve_vectors")
        if cve.get("auth") not in taxonomy.get("cve_auth", set()):
            err(f"{cid}: auth {cve.get('auth')!r} not in taxonomy cve_auth")
        status = cve.get("status")
        if not isinstance(status, list) or not status:
            err(f"{cid}: status must be a non-empty list")
        else:
            for st in status:
                if st not in taxonomy.get("cve_status", set()):
                    err(f"{cid}: status {st!r} not in taxonomy cve_status")
        for why in range_defects(cve, entry.get("affected_products")):
            err(f"{cid}: {why}")

    # sources
    sources = entry.get("sources") or []
    closed = entry.get("closed_sources") or []
    if not sources and not closed:
        err("entry has neither sources nor closed_sources")
    for i, s in enumerate(sources):
        if not isinstance(s, dict):
            err(f"sources[{i}] is not a mapping")
            continue
        url = s.get("url") or ""
        if not isinstance(url, str) or not url.startswith(("http://", "https://")):
            err(f"sources[{i}].url {url!r} is not an http(s) URL")
        if not _is_str(s.get("publisher")):
            err(f"sources[{i}].publisher missing")
        if s.get("role") not in SOURCE_ROLES:
            err(f"sources[{i}].role {s.get('role')!r} not in {SOURCE_ROLES}")
    if sources and sources[0].get("role") != "primary":
        err("first source must have role: primary")
    for i, c in enumerate(closed):
        if not isinstance(c, dict) or not _is_str(c.get("title")) or not _is_str(c.get("provider")):
            err(f"closed_sources[{i}] requires title + provider")
        # No TLP validation or gating: this pipeline never filters on TLP.
        # Everything the agents can read (including intel/) is fair game.

    # single-source consistency
    if len(sources) <= 1 and not closed and entry.get("verification") == "multi-source":
        err("verification: multi-source with fewer than 2 sources")

    # evidence
    for i, ev in enumerate(entry.get("evidence") or []):
        if not isinstance(ev, dict) or not _is_str(ev.get("quote")) or not _is_str(ev.get("publisher")):
            err(f"evidence[{i}] requires quote + publisher")
    needs_evidence = isinstance(ia, dict) or any(
        isinstance(c, dict) and "exploited" in (c.get("status") or [])
        for c in entry.get("cves") or []
    )
    if needs_evidence and not entry.get("evidence"):
        err("evidence[] required (immediate_action or exploited-status CVE)")

    # reference links
    if entry.get("update_of") is not None:
        err("update_of is retired — developments and corrections are appended "
            "to the existing entry as `updates[]` records, never a second entry")
    for ref in entry.get("references") or []:
        if not ENTRY_ID_RE.match(str(ref)):
            err(f"references value {ref!r} is not an entry id")
    # the threat model requirements this entry answers (optional). The ids
    # must exist too, which the gate checks against threat-model/.
    answers = entry.get("requirements")
    if answers is not None and not isinstance(answers, list):
        err("requirements must be a list of requirement ids")
    else:
        for rid in answers or []:
            if not REQUIREMENT_ID_RE.match(str(rid)):
                err(f"requirements value {rid!r} is not a requirement id (PIR-NNN or RFI-YYYY-NNN)")

    # entry lifecycle — the changelog (docs/pipeline.md § Entry lifecycle)
    updates = entry.get("updates")
    if updates is None:
        updates = []
    if not isinstance(updates, list):
        err("updates must be a list of changelog records")
        updates = []
    prev_at = entry.get("discovered_at") if isinstance(entry.get("discovered_at"), str) else ""
    record_ats: list = []
    visible_ats: list = []   # records that pair with a `## <Type> — <at>` body section
    float_ats: list = []     # records that move `updated_at` (type `update`, not internal)
    for i, rec in enumerate(updates):
        where = f"updates[{i}]"
        if not isinstance(rec, dict):
            err(f"{where} is not a mapping")
            continue
        unknown = set(rec) - {"at", "run_id", "type", "summary", "fields", "merged_from",
                              "internal", "change"}
        if unknown:
            err(f"{where}: unknown field(s) {sorted(unknown)}")
        if "internal" in rec and not isinstance(rec.get("internal"), bool):
            err(f"{where}.internal must be a boolean")
        at = rec.get("at")
        if not isinstance(at, str) or parse_ts(at) is None:
            err(f"{where}.at is not a UTC ISO 8601 `YYYY-MM-DDTHH:MM:SSZ` timestamp")
            at = None
        elif prev_at and at <= prev_at:
            err(f"{where}.at {at} must be later than the previous record / discovered_at ({prev_at})")
        if at:
            prev_at = at
            record_ats.append(at)
            if not rec.get("internal"):
                visible_ats.append(at)
                if rec.get("type") == "update":
                    float_ats.append(at)
        if not _is_str(str(rec.get("run_id") or "")) or not RUN_ID_RE.match(str(rec.get("run_id"))):
            err(f"{where}.run_id missing or not a run id")
        if rec.get("type") not in UPDATE_TYPES:
            err(f"{where}.type {rec.get('type')!r} not in {UPDATE_TYPES}")
        if not _is_str(rec.get("summary")):
            err(f"{where}.summary missing — every changelog record states what changed")
        change = rec.get("change")
        if change is not None and not (
                isinstance(change, dict) and set(change) == {"kind", "line"}
                and change["kind"] in CHANGE_KINDS and _is_str(change["line"])):
            err(f"{where}.change must be {{kind, line}} with a kind in {CHANGE_KINDS} and a text line")
        fields = rec.get("fields")
        if fields is not None and not _is_str_list(fields):
            err(f"{where}.fields must be a list of frontmatter field names (or \"body\")")
        mf = rec.get("merged_from")
        if mf is not None and (not merged_ids(rec) or any(not ENTRY_ID_RE.match(x) for x in merged_ids(rec))):
            err(f"{where}.merged_from {mf!r} is not an entry id (or a list of entry ids)")
    updated_at = entry.get("updated_at")
    if float_ats:
        if updated_at != float_ats[-1]:
            err(f"updated_at {updated_at!r} must equal the last floating changelog record's at "
                f"({float_ats[-1]}) — only `type: update` records (not internal) move updated_at; "
                "corrections, improvements and internal records never move it, and a correction "
                "returns the entry through its change line alone")
    elif updated_at is not None:
        err("updated_at set but no floating changelog record — updated_at mirrors the last "
            "`type: update` (non-internal) record and is null when there is none")
    # body sections pair 1:1 with the VISIBLE (non-internal) records, same order, same `at`;
    # an `internal: true` record is changelog-only and never has a reader-facing section
    _main, sections = split_update_sections(entry.get("body") or "")
    sec_ats = [sc["at"] for sc in sections]
    visible_recs = [r for r in updates if isinstance(r, dict) and not r.get("internal")]
    if sec_ats != visible_ats and not (not sections and not visible_recs):
        err(f"update sections in the body {sec_ats} do not pair 1:1 with the non-internal "
            f"updates[] records {visible_ats} — every non-internal record needs exactly one "
            "`## <Type> — <at>` section, in order; internal records have none")
    else:
        for sc, rec in zip(sections, visible_recs):
            if sc["type"] != rec.get("type"):
                err(f"update section at {sc['at']} is headed {sc['type']!r} but the record's type is "
                    f"{rec.get('type')!r}")
            if not sc["body"].strip():
                err(f"update section at {sc['at']} has an empty body — the section carries the "
                    "cited delta, not just a heading")

    if entry.get("deep_dive") and not _is_str(entry.get("deep_dive_category")):
        err("deep_dive: true requires deep_dive_category")

    ot = entry.get("org_triage")
    if ot is not None and (not isinstance(ot, dict) or not _is_str(ot.get("category"))):
        err("org_triage must be null or {category, rationale}")

    for problem in rule_advisory_problems(entry.get("rule_advisory"), entry.get("kind")) + rule_admission_problems(entry):
        err(problem)

    # classification — structural only (reliability letter + credibility
    # number). Which entry kinds require it and the code vocabulary itself are
    # config-driven and enforced by tools/check_run.py against the org profile
    # (the same split as org_triage), so this layer stays profile-agnostic.
    cls = entry.get("classification")
    if cls is not None:
        if not isinstance(cls, dict):
            err("classification must be null or {reliability, credibility}")
        else:
            if not _is_str(cls.get("reliability")):
                err("classification.reliability missing (source-reliability code)")
            cred = cls.get("credibility")
            if not (_is_str(cred) or isinstance(cred, int)):
                err("classification.credibility missing (information-credibility code)")

    for i, a in enumerate(entry.get("actions") or []):
        if not _is_str(a):
            err(f"actions[{i}] must be a non-empty string")

    if not _is_str(entry.get("body")):
        err("entry body is empty")
    elif not _is_str(_main):
        err("entry body has no main analysis before the first update section")
    return errs


def validate_registry(registry: dict, entry_ids=None) -> list:
    """Validate the loaded registry ({key: entity}); returns error list.

    `entry_ids` (optional set of existing entry ids) additionally verifies
    that every curated relation's `source` entry exists — pass it whenever
    the entry store is loaded (build, gate)."""
    errs = []
    seen_names: dict = {}
    seen_edges: dict = {}
    for key, ent in registry.items():
        if not ENTITY_KEY_RE.match(key):
            errs.append(f"registry key {key!r} is not `<type>:<kebab-slug>`")
            continue
        etype = key.split(":", 1)[0]
        if ent.get("type") != etype:
            errs.append(f"{key}: type {ent.get('type')!r} does not match key prefix")
        if not _is_str(ent.get("name")):
            errs.append(f"{key}: name missing")
        # A product record is an index node derived from the entry store's
        # `affected_products[]`, so it may stand without a summary: a fire
        # writes one, with `summary_source`, only where the vendor's page
        # says what the product is (docs/pipeline.md § Products). Every
        # curated type still must: the summary is what makes an actor or a
        # campaign record worth having.
        if etype != "product" and not _is_str(ent.get("summary")):
            errs.append(f"{key}: summary missing")
        aliases = ent.get("aliases")
        if aliases is not None and not _is_str_list(aliases):
            errs.append(f"{key}: aliases must be a list of strings")
        ambiguous = ent.get("ambiguous_labels")
        if ambiguous is not None:
            if not _is_str_list(ambiguous):
                errs.append(f"{key}: ambiguous_labels must be a list of strings")
            else:
                own = {str(x).strip().lower()
                       for x in [ent.get("name")] + list(aliases or [])
                       if isinstance(x, str)}
                for label in ambiguous:
                    if label.strip().lower() not in own:
                        errs.append(
                            f"{key}: ambiguous_labels value {label!r} is neither "
                            "the record's name nor one of its aliases"
                        )
        merged = ent.get("merged_into")
        if merged is not None:
            if not isinstance(merged, str) or not ENTITY_KEY_RE.match(merged):
                errs.append(f"{key}: merged_into {merged!r} is not `<type>:<kebab-slug>`")
            elif merged == key:
                errs.append(f"{key}: merged_into points at itself")
            elif merged not in registry:
                errs.append(f"{key}: merged_into {merged!r} not present in the registry")
            elif registry[merged].get("merged_into"):
                errs.append(
                    f"{key}: merged_into target {merged!r} is itself a tombstone "
                    "(chains are not allowed — point at the canonical key)"
                )
        if "related" in ent:
            errs.append(
                f"{key}: carries the retired untyped `related` key — "
                "migrate to typed `relations[]` (docs/pipeline.md § Relationships)"
            )
        relations = ent.get("relations")
        if relations is not None and not isinstance(relations, list):
            errs.append(f"{key}: relations must be a list of edge mappings")
            relations = None
        if relations and merged:
            errs.append(
                f"{key}: tombstone carries relations[] — move the edges to "
                f"the canonical record {merged!r}"
            )
        subj_type = key.split(":", 1)[0]
        for i, rel in enumerate(relations or []):
            where = f"{key}: relations[{i}]"
            if not isinstance(rel, dict):
                errs.append(f"{where} is not a mapping")
                continue
            unknown = set(rel) - {"to", "type", "source", "note"}
            if unknown:
                errs.append(f"{where}: unknown field(s) {sorted(unknown)}")
            rtype = rel.get("type")
            spec = RELATION_TYPES.get(rtype)
            if spec is None:
                errs.append(
                    f"{where}: type {rtype!r} not in the relation vocabulary "
                    f"{tuple(RELATION_TYPES)}"
                )
            to = rel.get("to")
            if not isinstance(to, str) or not ENTITY_KEY_RE.match(to):
                errs.append(f"{where}: to {to!r} is not `<type>:<kebab-slug>`")
                to = None
            elif to == key:
                errs.append(f"{where}: edge points at itself")
                to = None
            elif to not in registry:
                errs.append(f"{where}: target {to!r} not present in the registry")
                to = None
            elif registry[to].get("merged_into"):
                errs.append(
                    f"{where}: target {to!r} is a merged tombstone — "
                    f"point at {registry[to]['merged_into']!r}"
                )
                to = None
            if spec is not None and to is not None:
                obj_type = to.split(":", 1)[0]
                if subj_type not in spec["subjects"]:
                    errs.append(
                        f"{where}: `{rtype}` does not accept subject type "
                        f"`{subj_type}` (allowed: {spec['subjects']})"
                    )
                elif obj_type not in spec["objects"]:
                    errs.append(
                        f"{where}: `{rtype}` does not accept object type "
                        f"`{obj_type}` (allowed: {spec['objects']})"
                    )
                elif spec["same_type"] and subj_type != obj_type:
                    errs.append(
                        f"{where}: `{rtype}` requires both endpoints to share "
                        f"one entity type (got `{subj_type}` → `{obj_type}`)"
                    )
                pair = (
                    frozenset((key, to)) if spec["symmetric"] else (key, to)
                )
                dup_key = (rtype, pair)
                if dup_key in seen_edges:
                    errs.append(
                        f"{where}: duplicate `{rtype}` edge with {to!r} "
                        f"(first declared on {seen_edges[dup_key]}"
                        + (
                            " — symmetric edges are stored once, on either endpoint)"
                            if spec["symmetric"] else ")"
                        )
                    )
                seen_edges.setdefault(dup_key, key)
            src = rel.get("source")
            if not isinstance(src, str) or not ENTRY_ID_RE.match(src):
                errs.append(
                    f"{where}: source {src!r} is not an entry id "
                    "(YYYY-MM-DD/slug) — every curated edge is evidence-bound"
                )
            elif entry_ids is not None and src not in entry_ids:
                errs.append(f"{where}: source entry {src!r} does not exist")
            note = rel.get("note")
            if note is not None and not _is_str(note):
                errs.append(f"{where}: note must be null or a non-empty string")
        if merged:
            # Tombstones keep their historical name/aliases, which now
            # legitimately live on the canonical record too — exempt them
            # from the global collision check.
            continue
        for label in [ent.get("name")] + list(aliases or []):
            if not isinstance(label, str):
                continue
            norm = label.strip().lower()
            if norm in seen_names and seen_names[norm] != key:
                errs.append(
                    f"{key}: name/alias {label!r} collides with {seen_names[norm]}"
                )
            seen_names.setdefault(norm, key)
    return errs


RUN_REQUIRED = ("schema", "run_id", "kind", "date", "started", "completed", "prompt_version")


def validate_run_record(run: dict) -> list:
    errs = []
    rid = run.get("run_id", "<unknown>")

    def err(msg):
        errs.append(f"run {rid}: {msg}")

    if run.get("schema") != RUN_SCHEMA_VERSION:
        err(f"schema must be {RUN_SCHEMA_VERSION}")
    for field in RUN_REQUIRED:
        if field == "schema":
            continue
        if not _is_str(str(run.get(field) or "")):
            err(f"required field `{field}` missing")
    if run.get("kind") not in RUN_KINDS:
        err(f"kind {run.get('kind')!r} not in {RUN_KINDS}")
    if not DATE_RE.match(str(run.get("date") or "")):
        err("date is not YYYY-MM-DD")
    if run.get("date_dir") and run.get("date") and run["date_dir"] != run["date"]:
        err(f"folder date {run['date_dir']} != date {run['date']}")
    for f in ("entries_published", "entries_updated", "verification_iterations",
              "verification_residual_count"):
        if not isinstance(run.get(f), int):
            err(f"`{f}` must be an integer")
    # v4.0: the entries this fire appended changelog records to (entry ids).
    # Optional on records that predate the entry lifecycle; when present it
    # must be a list of entry ids and its length must equal entries_updated.
    uei = run.get("updated_entry_ids")
    if uei is not None:
        if not isinstance(uei, list) or not all(
                isinstance(i, str) and ENTRY_ID_RE.match(i) for i in uei):
            err("`updated_entry_ids` must be a list of entry ids (YYYY-MM-DD/slug)")
        elif isinstance(run.get("entries_updated"), int) and len(uei) != run["entries_updated"]:
            err(f"`entries_updated` = {run['entries_updated']} but `updated_entry_ids` lists {len(uei)}")
    # Machine-auditable publish outcome (v3.14; optional — absent on older records)
    ps = run.get("publish_status")
    if ps is not None and ps not in ("pending", "ok", "main-only"):
        err(f"publish_status {ps!r} not in ('pending', 'ok', 'main-only')")
    # `stood_down` (optional): a non-empty string marks a fire that legitimately
    # aborted before Phase 1 spawned any research/verification workers — the
    # duplicate-audit guard (quality-audit Phase 0) or an equivalent preflight
    # stand-down. Such a fire still writes a run record (run-record-per-fire),
    # but it has no sub_agents telemetry because no sub-agents ran. Normal runs
    # (no `stood_down`) must still carry a sub_agents block.
    stood_down = str(run.get("stood_down") or "").strip()
    subs = run.get("sub_agents")
    if not isinstance(subs, dict) or not subs:
        if not stood_down:
            err("sub_agents block missing or empty")
    ver = run.get("verification")
    iters = (ver or {}).get("iterations") if isinstance(ver, dict) else None
    if not isinstance(iters, list) or not iters:
        err("verification.iterations missing or empty")
    else:
        final = iters[-1]
        verdict = (final or {}).get("verdict")
        if verdict not in ("CLEAN", "NEEDS_FIXES"):
            err(f"final verification verdict {verdict!r} must be CLEAN or NEEDS_FIXES")
        residual = run.get("verification_residual_count")
        if isinstance(residual, int) and verdict == "NEEDS_FIXES":
            expect = int(final.get("truth") or 0) + int(final.get("editorial") or 0)
            if residual != expect:
                err(
                    f"verification_residual_count {residual} != final truth+editorial {expect}"
                )
            if residual == 0 and expect != 0:
                err("residual count 0 on a NEEDS_FIXES final iteration")
        if isinstance(residual, int) and verdict == "CLEAN" and residual != 0:
            err("verification_residual_count must be 0 when final verdict is CLEAN")
    if not _is_str(run.get("body")):
        err("run record body (verification & coverage notes) is empty")
    return errs

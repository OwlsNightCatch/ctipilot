#!/usr/bin/env python3
"""Revision watch: which advisories behind recent entries changed since a fire last read them (v4.40).

The audits carried one gap for a month: publisher revisions of advisories the
store already cites (a new exploitation statement, a replaced fix, newly
affected versions) reached the brief only when the weekly truth pass re-read
the page. 9 of 24 and 10 of 24 non-clean entries in two audit windows were
such revisions, one an exploitation statement that stood unrecorded for a
day. An agent re-reading ~100 advisories every fire would cost a sweep's
worth of tokens; this tool reads them mechanically and hands an agent only
the pages that changed, with the lines that were added.

  check <run-id> [--now STARTED] [--days 14] [--workers 8] [--dry-run]
      Phase 0 (plan_sweep runs it): every advisory page that revises in place
      (claim_ledger.LIVING_RE plus WATCH_RE, v4.68) and every first-party page
      of an incident entry (its victim channel, v4.68, rendered for S4) an
      entry active in the last DAYS cites, plus the advisories behind any
      entry that still marks a CVE no-patch (any age, v4.88), is read
      fresh through the bridge into this run's body cache, normalised, and
      compared with the newest earlier snapshot (state/watch_snapshots.json,
      then the advisory-watch.json of each folder still under work/). It first
      folds the folders of the earlier runs into that state file (v4.167).
      A lead names every entry of the store that cites the page, whatever its
      age: older entries are joined to the pages read, they add none.
      Writes work/<run-id>/revisions.json (the leads) and snapshot rows for
      new and changed pages. A page without an earlier snapshot is seeded
      silently, an unreadable one (error, JS shell, under 600 characters) is
      listed and keeps its old snapshot, and a GitHub advisory read without
      the API record its snapshot carried is counted as partial and keeps
      its old snapshot too.
      Cadence: a page an intel fire read in the last cadence.REREAD_HOURS is
      left out, except the pages of a critical, high or incident entry that
      moved in the last HOT_HOURS, so four fires a day do not read 380 pages
      each. An audit reads every page. DAYS grows by the length of a gap, so
      no page leaves the watch unread during a pause.
  snapshot <run-id> [--days 14]
      Phase 6: snapshot rows from this run's cached `extract` bodies of every
      living page an active entry cites, the fire's own new entries included,
      so a revision between this fire and the next shows on the next one.
  render <run-id>
      Print the slice section the leads produce (plan_sweep appends it to
      slice.S1.md).

A snapshot row stores the page's normalised text hash and one 8-hex hash per
distinct line (at most MAX_LINES), never the text: the committed state stays
small, and the added lines are printed from the fresh read. Only rows that
differ from the newest earlier snapshot are written, so an unchanged page
costs nothing in git.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(ROOT / "site"))

import cadence  # noqa: E402
import entry_record  # noqa: E402
import work_state  # noqa: E402
from claim_ledger import LIVING_RE  # noqa: E402

SNAPSHOT = "advisory-watch.json"
LEADS = "revisions.json"
HOT_HOURS = 72   # a story this fresh is re-read by every fire
MAX_LINES = 2000
MIN_CHARS = 600
RERENDER_OVERLAP = 0.2
RERENDER_MIN_LINES = 20
SHOWN_LINES = 8
LINE_CHARS = 220
_RUN_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{4}Z-[a-z0-9-]+$")
# Header lines of `extract` output that move without the page moving.
# `dates_in_text` (v4.46) lists dates from the whole visible page, sidebars
# included: a "recent posts" list moves with every post, and the block's first
# appearance would mark every undated advisory as revised.
_VOLATILE = re.compile(r"^(?:(?:fetched|fingerprint|image|date_guess|hostname|sitename|dates_in_text):"
                       r"|- \"\d{4}-\d{2}-\d{2}: )", re.I)
# Per-request tokens inside otherwise stable lines: Cloudflare's email
# obfuscation (a fresh XOR key per response), CSP nonces, cache busters.
_TOKENS = [
    (re.compile(r"(/cdn-cgi/l/email-protection)#[0-9a-f]+", re.I), r"\1"),
    (re.compile(r"(nonce=)\S+", re.I), r"\1"),
    (re.compile(r"([?&](?:v|ver|cb|_|t|ts|hash)=)[0-9a-z]{6,}", re.I), r"\1"),
]
# v4.52 (`norm: 2` snapshots): a session GUID in every navigation link made
# a Quest KB page report +315/-315 lines on each read. A snapshot without
# `norm` was hashed without these, and is diffed the same way, so the
# upgrade never reports a page as changed by itself.
_TOKENS_V2 = _TOKENS + [
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I), "<guid>"),
]
NORM = 7  # 3 (v4.54): multi-line JSON string fields split into lines (_canon); 4: _VOLATILE_V4, list markers; 5: _EPSS; 6: _EUVD_STAMP; 7: _FORM_TOKEN
# norm 4 (2026-12-06 audit): lines that come and go with the reader, not the
# page. The Belgian CCB Danfoss advisory reported a change on four fires in a
# row from a reader's "Published Time:" header and from its bullets printed as
# "-" on one read and "*" on the next; a Quest KB page from its cookie banner
# and an empty search widget. Bullets compare as "- ", these lines drop.
_VOLATILE_V4 = re.compile(
    r"^(?:published time:.*|manage (?:my )?cookies|reject all(?: cookies)?(?: accept (?:all )?cookies)?|"
    r"accept (?:all )?cookies|our website (?:requires|uses) (?:some )?cookies\b.*|no results for undefined|"
    r"(?:©|\(c\)|copyright)\s*all rights reserved\.?)$", re.I)
_BULLET = re.compile(r"^[*+]\s")
# norm 5 (2026-12-13 audit): an EUVD record carries its EPSS score, which
# moves daily; the score alone reported the page as revised on every fire,
# burying the exploitation-date change that mattered. The score compares as
# a placeholder, every other field of the line still compares.
_EPSS = re.compile(r"\b(EPSS:\s*)[0-9]+(?:\.[0-9]+)?%?", re.I)
# norm 6 (2026-12-20 audit): the record head "Assigner: X. Published <date>,
# updated <date>." moves its updated stamp whenever ENISA re-imports the
# record, with no other line changed: 11 of the 22 EUVD leads of the
# 2026-12-14 to 12-20 fires were the stamp alone (EUVD-2026-141864 on two
# fires running). The stamp compares as a placeholder; a changed field still
# shows on its own line, and stated_update() reads the raw text, not this.
_EUVD_STAMP = re.compile(r"^(Assigner: .*?\bupdated )[A-Z][a-z]{2} \d{1,2}, \d{4}, \d{1,2}:\d{2}:\d{2} [AP]M")
# norm 7 (2026-12-27 audit): a page read as raw markup carries a new form token
# on every read. Evidian's advisory reported a change for its csrf-token meta
# tag alone, and Ivanti's status page for four token lines beside each repost.
# These lines are the form, never the notice, so they drop.
_FORM_TOKEN = re.compile(r'name="(?:csrf-token|csrf-param|authenticity_token|__RequestVerificationToken)"|<meta name="issued" ', re.I)
# GitHub advisories (v4.53): `extract` opens the body with the advisory record
# from GitHub's API (severity, CVSS vector, affected and patched ranges). The
# API allows 60 unauthenticated calls an hour, and a read past the limit comes
# back without the block (as does one the session's GitHub proxy refuses for
# the repository), so the page flipped between "+10 lines" and "-10 lines"
# from one fire to the next. A read that lost the record its last snapshot
# carried is partial (the old snapshot stays), a snapshot without it is
# completed silently by the next full read, and a page never read with it is
# compared prose with prose.
_GHSA_URL = re.compile(r"^https://github\.com/(?:[^/?#]+/[^/?#]+/security/advisories|advisories)/GHSA-", re.I)
GH_RECORD = "## Advisory record (the page's sidebar and header, from GitHub's API)"
_SHELL = re.compile(r"<portal-app|<app-root|enable javascript|you need to enable javascript|"
                    r"<noscript>|just a moment\.\.\.|checking your browser", re.I)
# Words that make an added line worth an analyst's eye first. Ranking only:
# every changed page is listed.
SIGNAL = re.compile(
    r"exploit|in the wild|actively|attack|revis|version history|changelog|updated?\b|"
    r"fixed|\bfix\b|patch|hotfix|workaround|mitigat|affected|vulnerable|severity|cvss|"
    # v4.148: a fixed-build row worded as an instruction ("Upgrade to
    # 7.2.2-72806-11 or above", Synology's revision of 2026-12-11) carried no
    # signal word, and the 2026-12-18 fire passed over it
    r"upgrade|update to|or above|or later|or higher|"
    r"CVE-\d{4}-\d+|known exploited|\bkev\b|withdrawn|supersed|date_modified|last updated|"
    r"ausgenutzt|angegriff|aktualisiert|exploité|corrig|sfruttat|aggiornat", re.I)


# A publisher's own revision-history row that moves a product's status or a fix
# ("1.9 Changed UCS Director from affected to not affected. Added Intersight.
# Updated fixed release information."). The 2026-12-04 fire's S1 read two such
# Cisco rows as churn and the entries kept a wrong affected product and a fixed
# release Cisco no longer listed until the 2026-12-06 audit. Marked `!` in the
# slice so the row is checked against the entry, never waved through.
# a read that failed because the page is no longer there (fetch_source prints
# "upstream HTTP 404 for <url>"), told apart from a reader that failed
GONE = re.compile(r"\bHTTP (?:404|410)\b")
REVNOTE = re.compile(
    r"\b(?:changed|added|removed|updated|corrected|moved)\b[^\n]{0,160}?"
    r"\b(?:not affected|affected|vulnerable|fixed releases?|fixed versions?|first fixed|"
    r"fixed (?:release|software) (?:information|dates?)|products?)\b", re.I)
# A dated revision note that says what the revision added ("Updated Dec. 13,
# 2026 at 2:20 PT to add additional details on attacks observed against our
# unpatched honeypot"). The 2026-12-14 fire's S1 slice showed Unit 42's page
# with +45 lines, eight of them shown in page order: the note sat at the foot,
# among the 37 left out, and the composer dated the honeypot clusters by the
# page's publication day until the verifier read the footer. Ranked first and
# marked `!`, so the revision is named as the page prints it. A bare stamp
# ("Updated 14 Dec 2026", "Last updated: December 13, 2026") is ranked first
# but not marked: it says nothing about what changed.
_MONTH = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sept?|oct|nov|dec)[a-z]*\.?"
DATED_NOTE = re.compile(
    r"\b(?:update[ds]?|revised|revision|last (?:updated|modified)|editor'?s note|aktualisiert|"
    r"mise? à jour|aggiornat[oa])\b[^\n]{0,40}?"
    r"(?:\b20\d\d-\d\d-\d\d\b|\b" + _MONTH + r"\s+\d{1,2}\b|\b\d{1,2}\.?\s+" + _MONTH
    + r"|\b\d{1,2}\.\d{1,2}\.20\d\d\b)", re.I)
_WORD = re.compile(r"[^\W\d_]{2,}")


def revision_note(line: str) -> bool:
    """A dated note that names what the revision changed: four or more words
    follow its date (a stamp has none)."""
    m = DATED_NOTE.search(line)
    return bool(m) and len(_WORD.findall(line[m.end():])) >= 4


def marked(line: str) -> bool:
    """The `!` mark: a revision note to name, or a row moving products or fixes."""
    return bool(REVNOTE.search(line)) or revision_note(line)


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _dt(value) -> datetime | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
    s = str(value).strip().replace("Z", "+00:00")
    try:
        d = datetime.fromisoformat(s)
    except ValueError:
        try:
            d = datetime.strptime(s[:10], "%Y-%m-%d")
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _canon(text: str, norm: int = NORM) -> str:
    """A JSON body (a CSAF document, an API record) pretty-printed with sorted
    keys, so one changed field is one changed line; anything else as is.
    From `norm` 3 (v4.54) a top-level string field that holds several lines
    (an NCSC.ch post's Markdown body) prints as those lines, so a revised
    exploitation line shows as itself, not as the whole body rewritten."""
    body = text
    if body.startswith("<!-- "):
        body = body.partition("\n")[2]
    stripped = body.strip()
    if stripped[:1] in "{[":
        try:
            doc = json.loads(stripped)
        except ValueError:
            return text
        if norm >= 3 and isinstance(doc, dict):
            multi = {k: v for k, v in doc.items() if isinstance(v, str) and "\n" in v}
            rest = {k: v for k, v in doc.items() if k not in multi}
            out = json.dumps(rest, indent=1, sort_keys=True, ensure_ascii=False)
            for k in sorted(multi):
                out += f"\n{k}:\n" + multi[k]
            return out
        return json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False)
    return text


def normalise(text: str, norm: int = NORM) -> list[str]:
    """Distinct-content lines of a body: JSON pretty-printed, whitespace
    collapsed, blanks and volatile header lines dropped, the cache's url
    comment too. `norm` 1 is the scrubbing of snapshots written before v4.52."""
    out = []
    tokens = _TOKENS_V2 if norm >= 2 else _TOKENS
    for raw in _canon(text, norm).splitlines():
        line = " ".join(raw.split())
        for rx, repl in tokens:
            line = rx.sub(repl, line)
        if norm >= 4:
            if _VOLATILE_V4.match(line):
                continue
            line = _BULLET.sub("- ", line)
        if norm >= 5:
            line = _EPSS.sub(r"\1<n>", line)
        if norm >= 6:
            line = _EUVD_STAMP.sub(r"\1<date>", line)
        if norm >= 7 and _FORM_TOKEN.search(line):
            continue
        if not line or _VOLATILE.match(line) or (line.startswith("<!-- ") and line.endswith(" -->")):
            continue
        out.append(line)
    return out


def line_hash(line: str) -> str:
    return hashlib.sha1(line.encode("utf-8")).hexdigest()[:8]


def fingerprint(text: str, at: str) -> dict:
    lines = normalise(text)
    hashes: list[str] = []
    seen = set()
    for line in lines:
        h = line_hash(line)
        if h not in seen:
            seen.add(h)
            hashes.append(h)
    return {"sha": hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()[:16],
            "chars": sum(len(x) for x in lines), "lines": " ".join(hashes[:MAX_LINES]),
            "capped": len(hashes) > MAX_LINES, "at": at, "norm": NORM}


def fingerprint_sha(text: str, norm: int) -> str:
    return hashlib.sha256("\n".join(normalise(text, norm)).encode("utf-8")).hexdigest()[:16]


def readable(text: str | None, url: str = "") -> str | None:
    """None when the read is usable, else why it is not."""
    if not text:
        return "empty read"
    body = "\n".join(normalise(text))
    if len(body) < (STRUCTURED_MIN_CHARS if _STRUCTURED.match(url) else MIN_CHARS):
        return f"{len(body)} characters"
    if _SHELL.search(body[:3000]) and len(body) < 4000:
        return "script shell"
    return None


def partial(url: str, text: str, prior: dict | None) -> str | None:
    """Why a readable body lacks part of what the last snapshot was read with."""
    if prior is not None and GH_RECORD not in text and has_record(url, prior):
        return "GitHub advisory record missing (API limit or refusal), old snapshot kept"
    return None


def has_record(url: str, prior: dict) -> bool:
    return bool(_GHSA_URL.match(url)) and line_hash(GH_RECORD) in (prior.get("lines") or "").split()


def completes(url: str, text: str, prior: dict) -> bool:
    """A full read of a GitHub advisory whose snapshot lacked the API record."""
    return bool(_GHSA_URL.match(url)) and GH_RECORD in text and not has_record(url, prior)


# v4.87: a read through the reader carries this constant line, so a snapshot
# and a fresh read that disagree on it were taken through different
# transports. The 2026-12-06 dry run showed a Danfoss advisory read by
# `extract` at the audit and by the reader at night as +298 added lines, all
# cookie banner and navigation around an unchanged advisory.
READER_LINE = "Markdown Content:"
_MD_LINK = re.compile(r"!?\[[^\]]*\]\([^)]*\)")


def transport_switched(prior: dict, text: str) -> bool:
    old = set((prior.get("lines") or "").split())
    was = line_hash(READER_LINE) in old
    now = READER_LINE in normalise(text, int(prior.get("norm") or 1))
    return was != now


def nav_line(line: str) -> bool:
    """A line of links and little else: a link grid, a menu row, a footer.
    Two links or more and under twenty letters outside them."""
    if len(_MD_LINK.findall(line)) < 2:
        return False
    return sum(ch.isalpha() for ch in _MD_LINK.sub(" ", line)) < 20


def diff(prior: dict, text: str) -> dict:
    """Added lines (not in the prior snapshot's hash set) and the removed
    count. A capped prior only vouches for its first MAX_LINES hashes."""
    old = set((prior.get("lines") or "").split())
    lines = normalise(text, int(prior.get("norm") or 1))
    added, seen = [], set()
    for line in lines:
        h = line_hash(line)
        if h in seen:
            continue
        seen.add(h)
        if prior.get("capped") and len(seen) > MAX_LINES:
            continue  # beyond the prior's hashed head: unknown, never claimed as added
        if h not in old:
            added.append(line)
    removed = len(old - seen)
    common = len(old & seen)
    if int(prior.get("norm") or 1) < 2:
        # A pre-v4.52 snapshot hashed each line with its session GUID, so on
        # the first comparison every such line reads as replaced (a Quest KB
        # page: +315/-315). An added line that differs only by a GUID pairs
        # with one removed line: neither is a revision.
        guid = _TOKENS_V2[-1][0]
        moved = [x for x in added if guid.search(x)]
        if moved:
            added = [x for x in added if not guid.search(x)]
            removed = max(0, removed - len(moved))
    return {"added": added, "removed": removed,
            "overlap": common / (min(len(old), len(seen)) or 1)}


def rank(added: list[str]) -> list[str]:
    """Dated revision notes first, then signal lines, then the rest, each in
    page order."""
    notes = [x for x in added if DATED_NOTE.search(x)]
    sig = [x for x in added if not DATED_NOTE.search(x) and SIGNAL.search(x)]
    rest = [x for x in added if not DATED_NOTE.search(x) and not SIGNAL.search(x)]
    return notes + sig + rest


# ── store side ─────────────────────────────────────────────────

# Pages that revise in place but the verifier need not re-read fresh within a
# fire (claim_ledger.LIVING_RE stays narrow for that). v4.68: 25 such pages
# behind entries active on 2026-12-06 were never watched, among them NCSC-NL
# advisories (versioned, an exploitation line is added as a new version),
# EUVD records (exploitation fields), CERT-EU and Cyber Centre advisories and
# every hyphenated "security-advisories" path. GitHub's listing API is left
# out: one read is a whole repository's advisory list. The 2026-12-06 audit
# added Oracle's security-alerts pages (the CSPU of November gained a Rev 2 with
# new credits) and the explainer pages vendors and labs keep current by design:
# a "-faq" slug (watchTowr), "frequently-asked-questions" (Tenable), "what we
# know" (Previdian revised its Cacti counts on 2026-12-01) and a vendor's
# "remediation update" (N-able's hotfix page); 13 such pages sat behind active
# entries, none watched. CERT-FR alerts (`/alerte/`, the exploitation alerts it
# revises with each new fact) are watched too: ALE-018 on Mitel gained the
# second advisory MISA-2026-0015 on 2026-12-03 and no fire saw it. A file in
# a GitHub disclosure or vulnerability-tracker repository (Mandiant's MNDT
# disclosures, Rapid7's Zimbra tracker: 46 citations, 7 behind entries active
# or still saying no-patch on 2026-12-06) gains its fix and exploitation lines
# as commits. GitHub's own page reads cleanly through `extract` and its
# volatile header lines are dropped, so no raw twin is needed.
WATCH_RE = re.compile(
    r"euvd\.enisa\.europa\.eu/vulnerability/|advisories\.ncsc\.nl/advisory|"
    r"cert\.europa\.eu/publications/security-advisories/|cyber\.gc\.ca/[a-z]{2}/alerts-advisories/|"
    r"security[-_]advisor|/advisory-center/|/xsa/advisory-|support\.citrix\.com/external/article/|"
    r"/security-advisory/|/security[-_]notice|oracle\.com/security-alerts/|"
    r"-faq(?:/|\.html?|$)|frequently-asked-questions|what-we-know|remediation-update|"
    r"cert\.(?:cyber|ssi)\.gouv\.fr/alerte/|cisa\.gov/news-events/ics-advisories/icsa-\d|"
    r"github\.com/[^/]+/[^/]*(?:vulnerabilit|disclosure)[^/]*/blob/|"
    # 2026-12-13 audit: four of the week's publisher revisions sat on pages
    # outside these patterns, a discloser's write-up named for its CVE (Limes
    # on CODESYS, Rapid7 on N-able, hol.org on Ivanti) and a vendor's incident
    # notice (Kubio). Rapid7's `ve-` (vulnerability) and `etr-` (emergent
    # threat) posts are revised in place as exploitation and fixes move.
    r"rapid7\.com/blog/post/(?:ve|etr)-|/security-incident|"
    r"/[^/?#]*cve-\d{4}-\d{4,}[^/?#]*/?$", re.I)
_NOT_WATCHED = re.compile(r"^https://api\.github\.com/", re.I)
# Structured reads (fetch_source.structured_page) are short by nature: an EUVD
# record of one CVE is 500 characters and complete, an Acronis advisory 400
# (2026-12-19).
_STRUCTURED = re.compile(r"^https://(?:euvd\.enisa\.europa\.eu/vulnerability/|advisories\.ncsc\.nl/advisory|"
                         r"security-advisory\.acronis\.com/(?:advisories|updates)/)", re.I)
STRUCTURED_MIN_CHARS = 250


def watched(url: str) -> bool:
    return bool((LIVING_RE.search(url) or WATCH_RE.search(url)) and not _NOT_WATCHED.match(url))


# Victim channels (v4.68): a first-party page an incident entry cites (status
# page, newsroom notice, customer communique) is revised in place as the
# victim learns more, and on 2026-12-06 three of S4's four items were such
# revisions an agent found only by re-reading the primary by hand. A source
# is first party when its host carries a distinctive word of the entry's
# incident or product keys (gl-inet.com for incident:glinet-goodcloud-…).
_KEY_STOP = {
    "security", "incident", "incidents", "data", "breach", "leak", "attack", "cyber", "update",
    "compromise", "intrusion", "github", "account", "customer", "customers", "service", "services",
    "access", "employee", "phishing", "wave", "campaign", "malware", "tampered", "installer",
    "installers", "windows", "backend", "environment", "project", "cloud", "hosting", "daily",
    "news", "blog", "research", "group", "systems", "system", "users", "user", "exposed",
    "stealer", "credential", "package", "exploited", "download", "database", "backup", "server",
    "portal", "online", "network", "devices", "device", "personal", "edition", "software",
}
# leading three-letter words that name no victim (v4.150)
_SHORT_STOP = {"the", "new", "big", "web", "app", "api", "via", "and", "for", "eu", "us", "fake",
               "ddos", "isp", "erp", "crm", "vpn", "sms", "ceo", "hr"}


def victim_tokens(entities) -> set:
    """Distinctive words of an entry's incident and product keys, plus each
    adjacent pair joined (gl-inet → glinet) for hyphenated brand names."""
    toks: set = set()
    for key in entities or []:
        typ, _, name = str(key).partition(":")
        if typ not in ("incident", "product"):
            continue
        words = [w for w in re.split(r"[^a-z0-9]+", name.lower()) if w]
        toks.update(w for w in words if len(w) >= 4 and not w.isdigit() and w not in _KEY_STOP)
        if typ == "incident" and words and len(words[0]) == 3 and words[0].isalpha() \
                and words[0] not in _KEY_STOP and words[0] not in _SHORT_STOP:
            # v4.150: a three-letter victim name that leads the key (SIG, whose
            # notice sits on ww2.sig-ge.ch) matches a whole host label only
            toks.add("=" + words[0])
        toks.update(a + b for a, b in zip(words, words[1:])
                    if len(a + b) >= 5 and not (a + b).isdigit() and (a + b) not in _KEY_STOP
                    and not (a.isdigit() or b.isdigit()))
    return toks


def first_party(url: str, toks: set) -> bool:
    from urllib.parse import urlsplit
    raw = (urlsplit(url).hostname or "").lower()
    host = re.sub(r"[^a-z0-9]", "", raw)
    labels = set(re.split(r"[.\-]+", raw))
    return bool(host) and any((t[1:] in labels) if t.startswith("=") else (t in host) for t in toks)


def standing_negative(fm: dict) -> bool:
    """An entry still telling its reader a CVE has no fix (v4.88). Its
    advisories are watched whatever the entry's age: the vendor's fix is the
    revision that moves a defender, and on 2026-12-06 27 such entries (the
    oldest from July) sat outside the 14-day watch. Legacy (migrated)
    entries stay as they are (operator directive 2026-12-04)."""
    return (not fm.get("migrated_from")
            and any("no-patch" in ((c or {}).get("status") or []) for c in fm.get("cves") or []))


def watched_pages(now: datetime, days: int, hot: set | None = None,
                  joined: dict | None = None) -> tuple[dict, set]:
    """({url: [entry ids]}, victim urls): every advisory page that revises in
    place (`watched`) cited by an entry whose latest activity
    (`content_model.entry_activity_ts`, which a returned correction moves too)
    is within DAYS or that still marks a CVE `no-patch`
    (any age, v4.88), plus every first-party page an active `incident` entry
    cites, plus every page on the vendor's own site an active critical or high
    entry cites. The last group follows the host and no path shape: on
    2026-12-25 the critical SEPPmail entry cited the vendor's status incident,
    its GINA notice and its revision history, no pattern knew one of the three,
    and the note that only hotfix 15.1.2.2 closes the flaw reached no fire.
    `hot`, when given, collects the pages every fire re-reads: those of a
    critical, high or incident entry that moved in the last HOT_HOURS.

    A second pass names every other entry of the store that cites one of these
    pages, whatever its age, after the entries that put the page on the watch.
    It adds no page. On 2026-12-23 Danfoss's DSA-2026-12-01 named the fix 5.5.2,
    the lead listed the active October entry only, and the August entry kept
    saying that no released firmware closes the flaw. `joined`, when given,
    collects {url: [entry ids]} of this pass."""
    from content_model import entry_activity_ts, entry_product_keys, load_entry  # site/content_model.py
    cutoff = now - timedelta(days=days)
    pages: dict = {}
    victim: set = set()
    cites: list = []
    for path in sorted((ROOT / "entries").glob("*/*.md")):
        try:
            fm = load_entry(path)
        except Exception:  # noqa: BLE001 — a broken entry is the gate's business
            continue
        act = _dt(entry_activity_ts(fm))
        if act is None or act > now + timedelta(hours=1):
            continue
        eid = fm.get("id") or path.stem
        urls = [s.get("url") if isinstance(s, dict) else s for s in fm.get("sources") or []]
        urls = [u for u in urls if isinstance(u, str) and u.startswith("http")]
        cites.append((eid, urls))
        active = act >= cutoff
        if not active and not standing_negative(fm):
            continue
        toks = (victim_tokens(fm.get("entities"))
                if active and fm.get("kind") == "incident" else set())
        vendor = (victim_tokens(list(fm.get("entities") or []) + entry_product_keys(fm))
                  if active and fm.get("priority") in ("critical", "high") else set())
        fresh = (act >= now - timedelta(hours=HOT_HOURS)
                 and (fm.get("priority") in ("critical", "high") or fm.get("kind") == "incident"))
        for url in urls:
            if watched(url):
                pass
            elif toks and first_party(url, toks) and not url.lower().split("?")[0].endswith(".pdf"):
                victim.add(url)
            elif vendor and first_party(url, vendor) and not url.lower().split("?")[0].endswith(".pdf"):
                pass
            else:
                continue
            ids = pages.setdefault(url, [])
            if eid not in ids:
                ids.append(eid)
            if fresh and hot is not None:
                hot.add(url)
    # Only a trailing slash is forgiven: a fragment is a page of its own on a
    # single-page site (security-hub.ncsc.admin.ch/#/posts/…).
    same: dict = {}
    for url in pages:
        same.setdefault(url.rstrip("/"), []).append(url)
    for eid, urls in cites:
        for url in (w for u in urls for w in same.get(u.rstrip("/"), [])):
            if eid not in pages[url]:
                pages[url].append(eid)
                if joined is not None:
                    joined.setdefault(url, []).append(eid)
    return pages, victim


def _page_key(url: str) -> str:
    return hashlib.sha1(url.encode("utf-8")).hexdigest()[:8]


def recent_checks(run_id: str, now: datetime) -> list[dict]:
    """The leads files of the intel fires of the last REREAD_HOURS before this
    one, newest first."""
    out = []
    for _, d in cadence.earlier_fires(run_id, now, root=ROOT, hours=cadence.REREAD_HOURS):
        try:
            doc = json.loads((d / LEADS).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(doc, dict):
            out.append(doc)
    return out


def _home_region() -> str:
    return entry_record.home_region(ROOT)


def unfollowed_incidents(now: datetime, hours: int = 72, region: str | None = None) -> list[dict]:
    """Home-region incident entries active in the last HOURS that cite no page
    of the victim's own (v4.126). The watch follows a victim only through its
    statement, incident or status page: the Bedag entry cited press relays
    only, and the provider's 12 December status reached no fire (2026-12-13
    audit)."""
    from content_model import load_entry  # site/content_model.py
    region = _home_region() if region is None else region
    if not region:
        return []
    out = []
    for path in sorted((ROOT / "entries").glob("*/*.md")):
        try:
            fm = load_entry(path)
        except Exception:  # noqa: BLE001
            continue
        if fm.get("kind") != "incident" or region not in (fm.get("regions") or []):
            continue
        act = _dt(fm.get("updated_at") or fm.get("discovered_at"))
        if act is None or not (now - timedelta(hours=hours) <= act <= now + timedelta(hours=1)):
            continue
        toks = victim_tokens(fm.get("entities"))
        urls = [s.get("url") if isinstance(s, dict) else s for s in fm.get("sources") or []]
        if not toks or any(isinstance(u, str) and first_party(u, toks) for u in urls):
            continue
        keys = [str(k).partition(":")[2] for k in fm.get("entities") or [] if str(k).startswith("incident:")]
        from urllib.parse import urlsplit  # noqa: PLC0415
        prim = next((u for u in urls if isinstance(u, str) and u), "")
        out.append({"entry": fm.get("id") or path.stem,
                    "victim": re.sub(r"-(?:19|20)\d\d(?:-\d\d)?$", "", keys[0]).replace("-", " ") if keys else "",
                    # v4.150: the host the entry rests on, so S4 sees at once
                    # whether it is the victim's own under another name
                    "primary": (urlsplit(prim).hostname or "") if prim else ""})
    return out


def active_pages(now: datetime, days: int) -> dict:
    """{url: [entry ids]} for every watched page (watched_pages)."""
    return watched_pages(now, cadence.stretch_days(days, now, root=ROOT))[0]


def fold_work(folders: list[Path]) -> tuple[dict, dict]:
    """(state/watch_snapshots.json, the same with these folders' snapshots): the
    newest row of each page, with the run that read it."""
    old = work_state.load(ROOT / work_state.WATCH, "pages")
    pages = dict(old["pages"])
    for url, row in _folder_snapshots(folders).items():
        if url not in pages or pages[url]["run_id"] <= row["run_id"]:
            pages[url] = row
    return old, {**old, "pages": pages}


def save_work(folders: list[Path]) -> bool:
    return work_state.write(ROOT / work_state.WATCH, work_state.dump(fold_work(folders)[1]))


def prior_snapshots(run_id: str) -> dict:
    """{url: row + run_id} from the newest earlier run's snapshot that has the
    page: the saved rows, and those of the folders still under work/."""
    rows = {u: r for u, r in work_state.load(ROOT / work_state.WATCH, "pages")["pages"].items() if r["run_id"] < run_id}
    for url, row in _folder_snapshots(work_state.run_folders(ROOT, run_id)).items():
        if url not in rows or rows[url]["run_id"] <= row["run_id"]:
            rows[url] = row
    return rows


def _folder_snapshots(folders: list[Path]) -> dict:
    """{url: row + run_id} of the newest of these folders that has the page."""
    rows: dict = {}
    for d in sorted(folders, key=lambda p: p.name, reverse=True):
        f = d / SNAPSHOT
        if not f.is_file():
            continue
        try:
            pages = json.loads(f.read_text(encoding="utf-8")).get("pages") or {}
        except ValueError:
            continue
        for url, row in pages.items():
            if url not in rows and isinstance(row, dict):
                rows[url] = {**row, "run_id": d.name}
    return rows


def _write_snapshot(run_id: str, rows: dict, replace: bool) -> Path:
    path = ROOT / "work" / run_id / SNAPSHOT
    path.parent.mkdir(parents=True, exist_ok=True)
    pages = {}
    if not replace and path.is_file():
        try:
            pages = json.loads(path.read_text(encoding="utf-8")).get("pages") or {}
        except ValueError:
            pages = {}
    pages.update(rows)
    doc = {"run_id": run_id, "note": "revision watch snapshot (tools/revision_watch.py): rows for "
           "pages new or changed since the newest earlier snapshot; line hashes, never text",
           "pages": dict(sorted(pages.items()))}
    path.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


# Cited pages that render only in a browser, read through their machine-readable
# twin: (pattern, twin URL, fetch_source.py subcommand and flags).
_TWINS = [
    (re.compile(r"^https://wid\.cert-bund\.de/portal/wid/securityadvisory\?name=WID-SEC-(\d{4})-(\d+)$", re.I),
     lambda m: f"https://wid.cert-bund.de/.well-known/csaf/white/{m[1]}/wid-sec-w-{m[1]}-{m[2]}.json",
     ["extract"]),
    (re.compile(r"^https://msrc\.microsoft\.com/update-guide/(?:[a-z]{2}-[A-Z]{2}/)?(?:vulnerability|advisory)/"
                r"(CVE-\d{4}-\d+)/?$", re.I),
     lambda m: f"https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/{m[1].upper()}",
     ["url", "--direct"]),
    # v4.88: a CISA ICS advisory page (cisa.gov refuses the container) is
    # read as its CSAF record, which CISA revises with each "Update A" when a
    # vendor ships a fix (14 entries cite one, none was watched).
    (re.compile(r"^https://(?:www\.)?cisa\.gov/news-events/ics-advisories/(icsa-\d{2}-\d{3}-\d{2})/?$", re.I),
     lambda m: m[1].upper(),
     ["cisa", "csaf"]),
    # v4.54: an NCSC.ch Cyber Security Hub post (85 entries cite one) is a
    # script shell. Its API record carries the body and the revision history.
    (re.compile(r"^https://security-hub\.ncsc\.admin\.ch/#/posts/(\d+)/?$"),
     lambda m: f"https://security-hub.ncsc.admin.ch/api/v1/posts/{m[1]}/details",
     ["url", "--direct"]),
]


def _twin(url: str) -> tuple[str, list[str]]:
    for rx, twin, mode in _TWINS:
        m = rx.match(url)
        if m:
            return twin(m), mode
    return url, (["pdf"] if url.lower().split("?")[0].endswith(".pdf") else ["extract"])


def read_url(url: str) -> str:
    """The URL the watch reads for a cited page (its machine-readable twin
    for a portal that is a script shell), so the snapshot tracks content."""
    return _twin(url)[0]


def fetch(run_id: str, url: str, timeout: int = 75) -> tuple[str | None, str | None]:
    """Fresh `extract` read through the bridge, cached under the run so the
    agent that triages the lead reads it without another download."""
    url, mode = _twin(url)
    mode = [*mode, url]
    try:
        proc = subprocess.run([sys.executable, str(TOOLS / "fetch_source.py"), "--run", run_id,
                               "--fresh", "--max-chars", "0", *mode],
                              capture_output=True, text=True, timeout=timeout, cwd=ROOT)
    except subprocess.TimeoutExpired:
        return None, f"timeout after {timeout}s"
    if proc.returncode != 0:
        return None, ((proc.stderr or proc.stdout).strip().splitlines() or [f"exit {proc.returncode}"])[-1][:160]
    return proc.stdout, None


_UPDATE_WORD_RE = re.compile(
    r"\b(?:update[ds]?|updating|revised|revision|modified|aktualisiert|mise à jour|mis à jour|aggiornat[oa])\b",
    re.I)
_DATED_LINE_RE = re.compile(r'^\s*- "(20\d\d-\d\d-\d\d): (.*)"\s*$', re.M)


def stated_update(text: str) -> str:
    """The latest day the page says it changed (v4.124): the metadata
    modification date of the extract head, or a `dates_in_text` line that
    names an update, a revision or a modification ("Update log › 30 November,
    2026: Update"). Empty when the page states none."""
    head = (text or "")[:6000]
    best = ""
    m = re.search(r'^date_modified: "?(20\d\d-\d\d-\d\d)', head, re.M)
    if m:
        best = m.group(1)
    for day, line in _DATED_LINE_RE.findall(head):
        if _UPDATE_WORD_RE.search(line) and day > best:
            best = day
    return best


def last_moved(entry_id: str) -> str:
    """The entry's last reader-facing change: its discovery or its latest
    non-internal record (an internal record fixes metadata, it reads no page)."""
    from content_model import load_entry  # site/content_model.py
    try:
        fm = load_entry(ROOT / "entries" / f"{entry_id}.md")
    except Exception:  # noqa: BLE001
        return ""
    days = [str(fm.get("discovered_at") or "")]
    days += [str(r.get("at") or "") for r in fm.get("updates") or []
             if isinstance(r, dict) and not r.get("internal")]
    return max(days)


def dated_after(url: str, text: str, entries: list, old: dict | None, moved=last_moved) -> dict | None:
    """A lead when the page says it changed after every citing entry last
    moved and no earlier fire was shown that date (v4.124). The 2026-12-13
    audit found Danfoss's DSA-2026-12-02 revised on 2026-11-30 with the
    exploitation of CVE-2026-127057: the page entered the watch on 2026-12-06,
    after the revision, and a comparison with the first snapshot shows
    nothing. Its own update log named the date the whole time."""
    stated = stated_update(text)
    if not stated or stated == str((old or {}).get("shown") or ""):
        return None
    last = max((moved(e) for e in entries), default="")
    if not last or stated <= last[:10]:
        return None
    return {"url": url, "entries": entries, "stated": stated, "moved": last[:10]}


def check(run_id: str, now: datetime, days: int = 14, workers: int = 8, dry_run: bool = False,
          fetcher=None) -> dict:
    days = cadence.stretch_days(days, now, root=ROOT)
    hot: set = set()
    joined: dict = {}
    pages, victim = watched_pages(now, days, hot, joined)
    prior = prior_snapshots(run_id)
    fetcher = fetcher or (lambda u: fetch(run_id, u))
    # an audit re-reads everything: it checks what the fires concluded
    recent = [] if run_id.endswith("-audit") else recent_checks(run_id, now)
    done = {k for d in recent for k in str(d.get("read_keys") or "").split()}
    urls = [u for u in sorted(pages) if u in hot or _page_key(u) not in done]
    rested = len(pages) - len(urls)
    with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
        reads = list(ex.map(fetcher, urls))
    at = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    changed, seeded, unreadable, rerendered, partial_reads, rows = [], [], [], [], [], {}
    dated: list[dict] = []
    unchanged = unchanged_victim = 0
    for url, (text, err) in zip(urls, reads):
        why = err or readable(text, url)
        if why:
            row = {"url": url, "entries": pages[url], "why": why, "victim": url in victim}
            if GONE.search(why):
                # v4.89: removed or moved, not a reader failure (2026-12-07: a
                # watchTowr FAQ an entry cites answered 404 after its rename)
                row.update(gone=True, since=(prior.get(url) or {}).get("run_id"))
            unreadable.append(row)
            continue
        old = prior.get(url)
        if partial(url, text, old):
            partial_reads.append(url)
            continue
        fp = fingerprint(text, at)
        if (old or {}).get("shown"):
            fp["shown"] = old["shown"]
        # judged on the entries that put the page on the watch: a quiet
        # correction of an older one says nothing about them
        late = joined.get(url, [])
        lead = None if url in victim else dated_after(url, text, [e for e in pages[url] if e not in late], old)
        if lead:
            lead["entries"] = pages[url]
            # shown once: the row keeps the date, so the next fire is quiet
            fp["shown"] = lead["stated"]
            rows[url] = fp
            dated.append(lead)
        if old is None or completes(url, text, old):
            seeded.append(url)
            rows[url] = fp
            continue
        if old.get("sha") == fp["sha"] or (int(old.get("norm") or 1) < NORM and old.get("sha") == fingerprint_sha(text, int(old.get("norm") or 1))):
            unchanged += 1
            unchanged_victim += url in victim
            continue
        d = diff(old, text)
        rows[url] = fp
        if not d["added"] and not d["removed"]:
            unchanged += 1
            unchanged_victim += url in victim
            continue
        if not watched(url) and all(nav_line(x) for x in d["added"]) and d["removed"] <= len(d["added"]):
            # v4.87: a victim's or vendor's own page (a vendor download page, a newsroom)
            # whose link grid or footer moved: no statement changed (2026-12-06
            # dry run: softwareok.com +3/-3, a rotating program list).
            unchanged += 1
            unchanged_victim += url in victim
            continue
        if transport_switched(old, text) or (
                d["overlap"] < RERENDER_OVERLAP and len((old.get("lines") or "").split()) >= RERENDER_MIN_LINES):
            # Almost no line survives: a different reader or a new page layout,
            # not a revision (2026-12-02: a Quest KB page through the reader,
            # +314/-314). Re-seeded, listed once, no lines shown.
            rerendered.append({"url": url, "entries": pages[url], "since": old.get("run_id"),
                               "victim": url in victim})
            continue
        ranked = rank(d["added"])
        changed.append({"url": url, "entries": pages[url], "since": old.get("run_id"),
                        "since_at": old.get("at"), "added_count": len(d["added"]),
                        "removed_count": d["removed"],
                        "signal": any(SIGNAL.search(x) for x in d["added"]),
                        "victim": url in victim,
                        "added": [x[:LINE_CHARS] for x in ranked[:SHOWN_LINES]]})
    changed.sort(key=lambda c: (not c["signal"], c["url"]))
    failed = {u["url"] for u in unreadable} | set(partial_reads)
    asked = {u.get("entry") for d in recent for u in d.get("unfollowed") or []}
    doc = {"run_id": run_id, "now": at, "days": days, "pages": len(urls),
           # pages an earlier fire read less than REREAD_HOURS ago, not read again
           "rested": rested, "rested_victim": len(victim - set(urls)),
           # what this fire did read: the next fire's clock
           "read_keys": " ".join(_page_key(u) for u in urls if u not in failed),
           "victim_pages": sorted(victim), "unchanged_victim": unchanged_victim,
           "unchanged": unchanged, "changed": changed, "seeded": seeded, "unreadable": unreadable,
           "rerendered": rerendered, "partial": partial_reads,
           "dated": [d for d in dated if d["url"] not in {c["url"] for c in changed}],
           "unfollowed": [u for u in unfollowed_incidents(
               now, 24 * cadence.stretch_days(3, now, root=ROOT)) if u["entry"] not in asked]}
    if not dry_run:
        out = ROOT / "work" / run_id
        out.mkdir(parents=True, exist_ok=True)
        (out / LEADS).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        _write_snapshot(run_id, rows, replace=False)
        save_work(work_state.run_folders(ROOT, run_id))
    return doc


def snapshot(run_id: str, now: datetime, days: int = 14) -> dict:
    """Rows from this run's cached extract/pdf bodies for active living pages
    whose text differs from the newest earlier snapshot."""
    import fetch_source  # noqa: E402 — the cache layout lives there
    pages = active_pages(now, days)
    prior = prior_snapshots(run_id)
    try:
        # the rows Phase 0's check wrote for this run: a dated lead's `shown`
        # date stays when this snapshot re-writes a first-read page's row
        own = json.loads((ROOT / "work" / run_id / SNAPSHOT).read_text(encoding="utf-8")).get("pages") or {}
    except (OSError, ValueError):
        own = {}
    rows, kept, missing = {}, 0, 0
    for url in sorted(pages):
        text = None
        for mode in ("extract", "pdf", "url", "html"):
            path = fetch_source.body_cache_path(read_url(url), mode, run_id)
            if path is not None and path.is_file():
                text = path.read_text(encoding="utf-8", errors="replace")
                at = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
                break
        old = prior.get(url)
        if text is None or readable(text, url) or partial(url, text, old):
            missing += 1
            continue
        fp = fingerprint(text, at.strftime("%Y-%m-%dT%H:%M:%SZ"))
        if old is not None and old.get("sha") == fp["sha"]:
            kept += 1
            continue
        shown = (own.get(url) or {}).get("shown") or (old or {}).get("shown")
        if shown:
            fp["shown"] = shown
        rows[url] = fp
    if rows:
        _write_snapshot(run_id, rows, replace=False)
    return {"run_id": run_id, "written": len(rows), "unchanged": kept, "not_cached": missing,
            "pages": len(pages)}


def render(doc: dict, victim: bool = False) -> str:
    """The slice section for S1 (and G1 in the audit): the cited advisories.
    With `victim`, the section for S4: the incident entries' own channels."""
    if not doc:
        return ""
    if victim:
        return render_victim(doc)
    mine = lambda rows: [r for r in rows or [] if not r.get("victim")]  # noqa: E731
    ch = mine(doc.get("changed"))
    nv = len(doc.get("victim_pages") or [])
    vrest = int(doc.get("rested_victim") or 0)
    rested = int(doc.get("rested") or 0) - vrest
    nv -= vrest   # `pages` counts the read ones only
    head = (f"# Revised advisories behind covered entries — {len(ch)} changed of {doc.get('pages', 0) - nv + rested} "
            f"watched ({len([u for u in doc.get('seeded') or [] if u not in (doc.get('victim_pages') or [])])} seeded, "
            # v4.122: a gone page (404/410) is no unreadable one
            f"{len([u for u in mine(doc.get('unreadable')) if not u.get('gone')])} unreadable, "
            + (f"{len([u for u in mine(doc.get('unreadable')) if u.get('gone')])} gone, "
               if any(u.get("gone") for u in mine(doc.get("unreadable"))) else "")
            + (f"{len(doc.get('partial') or [])} partial, " if doc.get("partial") else "") + 
            f"{doc.get('unchanged', 0) - doc.get('unchanged_victim', 0)} unchanged"
            + (f", {rested} left out: a fire read them in the last {cadence.REREAD_HOURS} h" if rested else "") + ")")
    out = [head, ""]
    dated = doc.get("dated") or []
    if dated:
        # v4.124: a revision older than the page's first snapshot shows in no
        # comparison, only in the date the page prints for it
        out += ["Dated after its entry last moved (the page says it changed on a day after the last update of "
                "every entry that put it on the watch, and no fire compared that revision: its first snapshot "
                "came later). Read the page's update log or revision notes with `--grep` on the cached copy and triage the change "
                "like a revised advisory below:"]
        out += [f"- {d['url']} ({', '.join(d['entries'])}): the page says {d['stated']}, the entry last moved "
                f"{d['moved']}" for d in dated[:15]]
        if len(dated) > 15:
            out.append(f"- … {len(dated) - 15} more in work/<run-id>/revisions.json")
        out.append("")
    gone = [u for u in mine(doc.get("unreadable")) if u.get("gone")]
    bad = [u for u in mine(doc.get("unreadable")) if not u.get("gone")]
    tail = ([f"Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality "
             f"audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): "
             + "; ".join(f"{u['url']} ({', '.join(u['entries'])}"
                         + (f", last read by {u['since']}" if u.get("since") else "") + ")" for u in gone[:10])
             + (f"; … {len(gone) - 10} more" if len(gone) > 10 else ""), ""] if gone else [])
    tail += ([f"Unreadable this fire (the snapshot keeps the last good read; open one by hand only when "
             f"its entry's exploitation or fix status rests on it): "
             + "; ".join(f"{u['url']} ({u['why']})" for u in bad[:10])
             + (f"; … {len(bad) - 10} more" if len(bad) > 10 else ""), ""] if bad else [])
    rer = mine(doc.get("rerendered"))
    if rer:
        tail += [f"Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not "
                 f"compared; open one by hand only when its entry's fix or exploitation status rests on it): "
                 + "; ".join(f"{r['url']} ({', '.join(r['entries'])})" for r in rer[:10])
                 + (f"; … {len(rer) - 10} more" if len(rer) > 10 else ""), ""]
    part = doc.get("partial") or []
    if part:
        tail += [f"{len(part)} GitHub advisories came back without the API record their snapshot carries: "
                 f"not compared this fire, their last full snapshots stand. Nothing to open.", ""]
    if not ch:
        out.append("No cited advisory changed since an earlier fire read it." if dated else
                   "No cited advisory changed since an earlier fire read it. Nothing to triage here.")
        return "\n".join(out + [""] + tail).rstrip() + "\n"
    out.append(
        "Each page below is cited by every entry named under it and changed since the fire named read it. "
        "An entry that cites a page is named whatever its age, so check each named entry on its own: one may "
        "already carry the change while an older one still states the opposite. The dedup lookup prints an older "
        "one as a single STORE line, so read its file `entries/<entry-id>.md`. "
        "The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` "
        "prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item "
        "only when the change moves what a defender does (exploitation status or attribution, a fixed "
        "version or its date added or replaced, a product or version moved into or out of the affected "
        "list, severity, a workaround withdrawn), after checking the entry does not already carry it, and "
        "name the revision as the page prints it. A line marked `!` is the publisher's own revision note, "
        "a dated note saying what the revision added or a row moving products or fixes: a clause resting on "
        "what it added names that revision and its date, and it is never churn until you have checked every "
        "product and version it names against the entry's wording. "
        "A page whose added lines name a product, a fixed build or an upgrade target is dropped only with "
        "its own reason (v4.148: the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 "
        "V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a "
        "changed fix the entries lacked): name the line you checked and where the entry already says it. "
        "A fix counts as already in the entry only when the entry carries its condition too (a paid subscription, "
        "an edition, a branch, a configuration), not only the fixed version. "
        "Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never "
        "stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added "
        "lines with the entry's own wording, and `--grep` the cached page for the rest "
        "(`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger "
        "row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, "
        "note: \"<host>: <one-word reason>; …\" }`.")
    out.append("")
    for c in ch:
        since = str(c.get("since_at") or "")[:10]
        out.append(f"## {c['url']}" + (f" (read as {read_url(c['url'])})" if read_url(c['url']) != c['url'] else ""))
        out.append(f"entries {', '.join(c['entries'])} · +{c['added_count']}/−{c['removed_count']} lines "
                   f"since {c.get('since')} ({since})" + ("" if c.get("signal") else " · no signal words"))
        for line in c.get("added") or []:
            out.append(f"  {'!' if marked(line) else '+'} {line}")
        if c["added_count"] > len(c.get("added") or []):
            out.append(f"  + … {c['added_count'] - len(c['added'])} more added lines (read the cached page)")
        out.append("")
    return "\n".join(out + tail).rstrip() + "\n"


def render_victim(doc: dict) -> str:
    """The S4 section: first-party pages of active incident entries (status
    pages, newsroom notices, communiques) that changed since a fire read them."""
    vp = doc.get("victim_pages") or []
    loose = doc.get("unfollowed") or []
    if not vp and not loose:
        return ""
    tail = []
    if loose:
        # v4.126: the watch cannot follow what no entry cites
        tail = ["Home-region incident entries that moved in the last days and cite no page of the victim's own, so no "
                "status change of theirs reaches this list. For each, look once for the victim's statement, "
                "incident or status page (its newsroom, or the link the press article gives) and return it as "
                "an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that "
                "adds nothing yet is still returned, as a source-only item the composer adds through an internal "
                "record, so later fires follow it. Record the outcome in one source_ledger row "
                "`{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, "
                "note: \"<victim>: <found|none>; …\" }`:"]
        tail += [f"- {u['entry']} ({u['victim'] or 'victim unnamed'}"
                 + (f"; primary {u['primary']}" if u.get("primary") else "") + ")" for u in loose[:10]] + [""]
    if not vp:
        return "\n".join(["# Victim channels behind covered incidents — no victim page cited", ""] + tail).rstrip() + "\n"
    ch = [c for c in doc.get("changed") or [] if c.get("victim")]
    bad = [u for u in doc.get("unreadable") or [] if u.get("victim")]
    rer = [r for r in doc.get("rerendered") or [] if r.get("victim")]
    seeded = [u for u in doc.get("seeded") or [] if u in vp]
    out = [f"# Victim channels behind covered incidents — {len(ch)} changed of {len(vp)} watched "
           f"({len(seeded)} seeded, {len(bad)} unreadable, {doc.get('unchanged_victim', 0)} unchanged"
           + (f", {doc['rested_victim']} left out: a fire read them in the last {cadence.REREAD_HOURS} h"
              if doc.get("rested_victim") else "") + ")", ""]
    if ch:
        out.append(
            "Each page below is the victim's or vendor's own page an incident entry cites (status page, "
            "newsroom notice, customer communique), changed since the fire named read it. The fresh read "
            "is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an "
            "`update-of:<entry-id>` item only when the change moves what a defender does (a new vector, "
            "scope or data class, an attribution, a containment or reset instruction, a closed or reopened "
            "incident), after checking the entry does not already carry it, and quote the page's own dated "
            "line. A victim's follow-up published as a new page is not here: the press sweep and the "
            "newsroom reads find those. Record the outcome in one source_ledger row "
            "`{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, "
            "returned: <items>, note: \"<host>: <one-word reason>; …\" }`.")
        out.append("")
        for c in ch:
            out.append(f"## {c['url']}")
            out.append(f"entries {', '.join(c['entries'])} · +{c['added_count']}/−{c['removed_count']} lines "
                       f"since {c.get('since')} ({str(c.get('since_at') or '')[:10]})")
            out.extend(f"  + {line}" for line in c.get("added") or [])
            if c["added_count"] > len(c.get("added") or []):
                out.append(f"  + … {c['added_count'] - len(c['added'])} more added lines (read the cached page)")
            out.append("")
    else:
        out += ["No victim page changed since an earlier fire read it. Nothing to triage here.", ""]
    if bad:
        out += ["Unreadable this fire (open one by hand only when its incident is still developing): "
                + "; ".join(f"{u['url']} ({u['why']})" for u in bad[:10]), ""]
    if rer:
        out += ["Re-rendered (re-seeded, not compared): "
                + "; ".join(f"{r['url']} ({', '.join(r['entries'])})" for r in rer[:10]), ""]
    return "\n".join(out + tail).rstrip() + "\n"


def load_leads(run_id: str) -> dict:
    path = ROOT / "work" / run_id / LEADS
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def summary_line(doc: dict) -> str:
    if not doc:
        return "revision watch: not run"
    ch = doc.get("changed") or []
    sig = sum(1 for c in ch if c.get("signal"))
    return (f"revision watch: {doc.get('pages', 0)} cited advisories read, {len(ch)} changed "
            f"({sig} with signal words), {len(doc.get('seeded') or [])} seeded, "
            f"{len([u for u in doc.get('unreadable') or [] if not u.get('gone')])} unreadable"
            + (f", {doc['rested']} left out as read in the last {cadence.REREAD_HOURS} h" if doc.get("rested") else "")
            + (f", {len([u for u in doc.get('unreadable') or [] if u.get('gone')])} gone"
               if any(u.get("gone") for u in doc.get("unreadable") or []) else "")
            + (f", {len(doc['partial'])} partial" if doc.get("partial") else "")
            + (f", {len(doc['dated'])} dated after their entry" if doc.get("dated") else "") + f" → work/{doc.get('run_id')}/{LEADS} "
            "(listed in slice.S1.md"
            + (f", {len(doc['victim_pages'])} incident victim pages among them in slice.S4.md"
               if doc.get("victim_pages") else "") + ")")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="Phase 0: read cited advisories fresh and list the changed ones")
    c.add_argument("run_id")
    c.add_argument("--now", help="the fire's verified start (UTC ISO 8601 Z)")
    c.add_argument("--days", type=int, default=14)
    c.add_argument("--workers", type=int, default=8)
    c.add_argument("--dry-run", action="store_true", help="read and compare, write nothing")
    s = sub.add_parser("snapshot", help="Phase 6: snapshot this run's cached reads of cited advisories")
    s.add_argument("run_id")
    s.add_argument("--now")
    s.add_argument("--days", type=int, default=14)
    r = sub.add_parser("render", help="print the slice section for a run's leads")
    r.add_argument("run_id")
    args = ap.parse_args(argv)
    if not _RUN_RE.match(args.run_id):
        ap.error(f"not a run id: {args.run_id}")
    now = (datetime.strptime(args.now, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
           if getattr(args, "now", None) else _now())
    if args.cmd == "check":
        doc = check(args.run_id, now, args.days, args.workers, args.dry_run)
        print(summary_line(doc))
        for cg in doc["changed"]:
            print(f"  changed: {cg['url']} → {', '.join(cg['entries'])} "
                  f"(+{cg['added_count']}/−{cg['removed_count']}{'' if cg['signal'] else ', no signal words'})")
        return 0
    if args.cmd == "snapshot":
        res = snapshot(args.run_id, now, args.days)
        print(f"revision watch snapshot {res['run_id']}: {res['written']} row(s) written, "
              f"{res['unchanged']} unchanged, {res['not_cached']} of {res['pages']} active pages "
              "not read by this fire (the next fire's check reads them)")
        return 0
    leads = load_leads(args.run_id)
    sys.stdout.write(render(leads) + ("\n" + render(leads, victim=True) if leads.get("victim_pages") else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

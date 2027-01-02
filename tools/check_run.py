#!/usr/bin/env python3
"""tools/check_run.py — the mechanical self-check gate of the entry pipeline
(docs/pipeline.md § "The mechanical gate"). The agent MUST run this script
after writing a run's entries + run record and before the verifier spawn and
before every commit. A non-zero exit is a hard stop on the publishing chain.

Usage:
    python3 tools/check_run.py                     # check the LATEST run (by `started`)
    python3 tools/check_run.py 2026-07-03T0412Z-intel   # check a specific run
    python3 tools/check_run.py --all               # validate the whole content store
    python3 tools/check_run.py --no-build-tests    # skip site/test_build.py and tools/test_*.py
    python3 tools/check_run.py --no-link-check     # skip the live URL check (offline runs)
    python3 tools/check_run.py --root PATH         # resolve entries/runs/registry under PATH
                                                   # (state/sources/taxonomy stay in the repo;
                                                   # used by the self-test fixtures)

Exit codes:
    0   all checks passed (warnings allowed)
    1   one or more FAIL checks
    2   script-level error (no run records, unknown run id, content_model missing)

Scope model (docs/pipeline.md § Entry lifecycle):
    A "run scope" is the run record `runs/<date>/<run-id>.md` plus the NEW
    entries (frontmatter `run_id` == this run) plus the UPDATED entries (an
    `updates[]` changelog record whose `run_id` == this run). Both sets get
    the full content checks; URL liveness covers every source of a new entry
    but only the sources an update ADDED (relative to the committed HEAD copy)
    on an updated entry. Historical entries and records (other run_ids) are
    loaded as *context* for the dedup / composition checks but are not
    re-validated strictly — EXCEPT in --all mode, where every entry gets
    schema validation, changelog-record resolution and registry cross-checks
    (but never URL liveness: that would hammer hundreds of historical URLs)
    and run records carrying `migrated_from` get only a minimal
    parse/identity check.

Design rules:
    - Stdlib-only. No third-party deps.
    - The parsing/validation layer is `site/content_model.py` — the single
      shared loader for entries, registry and run records — so this gate,
      and site/build.py can never drift on what a valid document is. If content_model is missing the script exits 2.
    - Output is line-by-line `PASS / FAIL / WARN  <check>: <detail>` so the
      agent can copy a failure verbatim into the run record's verification
      notes if it commits anyway.
    - The script never modifies any file. It is read-only. The agent fixes
      drift; this script reports it.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import subprocess
import tempfile
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"
STATE_DIR = ROOT / "state"
SOURCES_JSON = ROOT / "sources" / "sources.json"
TAXONOMY = SITE_DIR / "taxonomy.yaml"
TEST_BUILD = SITE_DIR / "test_build.py"
CHANGELOG = ROOT / "prompts" / "CHANGELOG.md"
WORK_DIR = ROOT / "work"
# --fast: the page checks read only bodies already in the per-run cache and
# never fetch (between fix iterations; the full gate runs once before commit).
_CACHE_ONLY = False
INTEL_DIR = ROOT / "intel"

# --- Shared content model (the single parser/validator) --------------------

try:
    sys.path.insert(0, str(SITE_DIR))
    import content_model as cm
except Exception as _exc:  # pragma: no cover — hard dependency
    print(f"FATAL: cannot import site/content_model.py ({_exc}) — "
          "check_run.py builds on the shared loader and cannot run without it")
    sys.exit(2)

# --- Severity counters ------------------------------------------------------

FAILS: list[str] = []
WARNS: list[str] = []
PASSES: list[str] = []
ACKED: list[str] = []

# Acknowledged-warning ledger (zero-warning discipline). A warning on a
# settled run record (a runaway duration, a waived confirmation) cannot be "fixed"
# without falsifying the record — the quality audit reviews each such
# warning and, when it is genuinely unfixable, acknowledges it here with a
# reason. Acknowledged warnings are reported separately and do not count as
# warnings, so `--all` can be held at zero. Discipline (enforced by prompt,
# reviewed in the audit): only the quality audit adds entries, never a run
# for its own fresh warnings; `match` must pin the specific run/subject.
ACK_LEDGER_PATH = STATE_DIR / "warning_acknowledgments.json"
_ACK_LEDGER: list[dict] | None = None


def _ack_ledger() -> list[dict]:
    global _ACK_LEDGER
    if _ACK_LEDGER is None:
        _ACK_LEDGER = []
        try:
            data = json.loads(ACK_LEDGER_PATH.read_text(encoding="utf-8"))
            for rec in data.get("acknowledged", []):
                if (isinstance(rec, dict)
                        and str(rec.get("check") or "").strip()
                        and len(str(rec.get("match") or "").strip()) >= 12
                        and str(rec.get("reason") or "").strip()):
                    _ACK_LEDGER.append(rec)
                else:
                    fail("ack-ledger",
                         f"malformed acknowledgment record {rec!r} — needs "
                         "check, match (≥12 chars, pin the specific subject) "
                         "and reason")
        except FileNotFoundError:
            pass
        except Exception as exc:
            fail("ack-ledger",
                 f"{ACK_LEDGER_PATH.name} unreadable/malformed: {exc}")
    return _ACK_LEDGER


def _print(severity: str, label: str, detail: str = "") -> None:
    msg = f"  {severity:<4} {label}" + (f": {detail}" if detail else "")
    print(msg)


def fail(label: str, detail: str = "") -> None:
    FAILS.append(f"{label}: {detail}" if detail else label)
    _print("FAIL", label, detail)


def warn(label: str, detail: str = "") -> None:
    msg = f"{label}: {detail}" if detail else label
    for rec in _ack_ledger():
        if rec["check"] == label and str(rec["match"]) in msg:
            rec["_hit"] = True
            ACKED.append(
                f"{msg}  [acknowledged {rec.get('acknowledged_at', '?')}: "
                f"{rec['reason']}]")
            _print("ACK", label, detail)
            return
    WARNS.append(msg)
    _print("WARN", label, detail)


def note(label: str, detail: str = "") -> None:
    """A line the fire reads and nothing counts: no warning, no acknowledgment."""
    _print("NOTE", label, detail)


def ok(label: str, detail: str = "") -> None:
    PASSES.append(label)
    _print("PASS", label, detail)


# --- Constants ---------------------------------------------------------------

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}")

# The run record's
# `prompt_version` must match the most recent `## N.M —` heading.
CHANGELOG_HEAD_RE = re.compile(r"^##\s+(\d+\.\d+)\s+—", re.MULTILINE)

# Sources that are NEVER acceptable in an entry's `sources[]` list. NVD and
# MITRE per-CVE pages are derived data sheets — the vendor PSIRT advisory or
# research-lab post is the primary disclosing source and must be cited
# instead. NVD/MITRE still appear automatically as "External references" on
# every per-CVE page in the build.
# Inline Markdown links in an entry body: `[text](https://…)`. PD-2 binds the
# body's links and the frontmatter `sources[]` list together, so the blocked
# patterns apply to both.
_BODY_LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")

BLOCKED_SOURCE_PATTERNS: list[tuple[str, str, str]] = [
    # (host fragment, path regex, reason). Without regard to case: the block is on
    # the page, not on one spelling of its address.
    ("nvd.nist.gov", r"(?i)^/vuln/detail/CVE-",
     "NVD per-CVE pages are derived data sheets — cite the vendor advisory or research blog instead"),
    ("cve.mitre.org", r"(?i)^/cgi-bin/cvename\.cgi",
     "MITRE per-CVE pages are derived data sheets — cite the vendor advisory or research blog instead"),
    # The SAME two databases, reached through their machine-readable
    # APIs. The patterns above match only the human-facing URL forms, so
    # the CVE Services record endpoint and the NVD REST query sailed through a
    # check whose whole point is that a derived data sheet is not a source. The
    # 2026-09-20 audit measured 21 entries citing one of these in `sources[]`,
    # four of them with `role: primary` (PD-12 puts NVD/MITRE below the vendor
    # advisory and the national CERT), and the rate was rising: nine of the 21
    # landed in the two most recent windows. Fires had reasonably concluded the
    # API form was the way to READ a CVE record — which it is, and the bridge
    # reads it — and nothing told them it is still not the way to CITE one.
    # Reading a CVE record to verify an id or a score stays correct and
    # encouraged; what this blocks is putting that endpoint in `sources[]`.
    ("cveawg.mitre.org", r"(?i)^/api/cve/CVE-",
     "the CVE Services API record is the MITRE per-CVE data sheet in JSON — read it to verify, "
     "but cite the vendor advisory or research blog as the source"),
    ("services.nvd.nist.gov", r"(?i)^/rest/json/cves",
     "the NVD REST API is the NVD per-CVE data sheet in JSON — read it to verify, "
     "but cite the vendor advisory or research blog as the source"),
    # The same records as files of the CVE list repository.
    ("github.com", r"(?i)^/CVEProject/cvelistV5(?:/|$)",
     "the CVE list repository holds the CVE records, derived data sheets, as files — read it to verify, "
     "but cite the vendor advisory or research blog as the source"),
    ("raw.githubusercontent.com", r"(?i)^/CVEProject/cvelistV5(?:/|$)",
     "the CVE list repository holds the CVE records, derived data sheets, as files — read it to verify, "
     "but cite the vendor advisory or research blog as the source"),
]

# docs/adr/0055: one form of the CVE record may be cited, for fix data. The fixed builds
# of a flaw sometimes stand only there, and an entry then said they need a login
# (Evidian, 2026-12-23). The page corroborates a fixed version or a workaround
# beside a primary source and counts as no source of its own. What a claim takes
# from it is the verifier's to check.
CVE_RECORD_REFUSED = ("cve.org per-CVE pages are derived data sheets \u2014 cite the vendor advisory or research blog "
                      "instead")


def _cve_record_page(url: object) -> str | None:
    """The citable form of a CVE record page's address in any spelling, None for
    every other page. The fetch tool decides it, so what `extract` reads as the
    page is what the gate judges as the page."""
    return _fetch_source_tool().cve_record_page(url)


def _is_cve_record(url: object) -> bool:
    return _cve_record_page(url) is not None


def counted_sources(entry: dict) -> list[dict]:
    """The sources[] rows that count as a source of the finding: every row but a
    CVE record page, which is a data sheet drawn from the others."""
    return [s for s in entry.get("sources") or [] if isinstance(s, dict) and not _is_cve_record(s.get("url"))]


def _cve_record_form_defect(url: object) -> str | None:
    """Why this address of a CVE record page is not the one citable form of it."""
    page = _cve_record_page(url)
    if str(url) == page and _fetch_source_tool().cve_page_id(url):
        return None
    return f"the only form to cite is {page}, spelled exactly so and with nothing after the id"


def cve_record_defect(entry: dict, src: dict) -> str | None:
    """Why this sources[] row may not cite the CVE record, else None."""
    form = _cve_record_form_defect(src.get("url"))
    if form:
        return form
    if src.get("role") != "corroborating":
        return "its role is `corroborating`, never primary"
    if not any(s.get("role") == "primary" for s in counted_sources(entry)):
        return "the entry needs another source that is primary"
    cve = _fetch_source_tool().cve_page_id(src.get("url"))
    if cve not in _entry_cve_ids(entry):
        return f"{cve} is not in the entry's cves[]"
    return None


# Generic landing / category / index pages — never an acceptable source.
# A source must be a specific article / advisory / blog post / regulator
# filing. Generic landings rot, get reorganised, and don't pin the claim.
BLOCKED_LANDING_PATTERNS: list[tuple[str, str, str]] = [
    ("heise.de", r"^/?$", "Heise homepage is not a source — link the specific article URL"),
    ("heise.de", r"^/news/?$", "Heise news landing is not a source — link the specific article URL"),
    ("heise.de", r"^/security/?$", "Heise Security category is not a source — link the specific article URL"),
    ("nos.nl", r"^/artikel/?$", "NOS article namespace landing is not a source — link the specific article URL"),
    ("nos.nl", r"^/?$", "NOS homepage is not a source — link the specific article URL"),
    ("bleepingcomputer.com", r"^/?$", "BleepingComputer homepage is not a source"),
    ("bleepingcomputer.com", r"^/news/?$", "BleepingComputer news landing is not a source"),
    ("therecord.media", r"^/?$", "The Record homepage is not a source"),
    ("securelist.com", r"^/?$", "Securelist homepage is not a source"),
    ("krebsonsecurity.com", r"^/?$", "Krebs on Security homepage is not a source"),
    ("thehackernews.com", r"^/?$", "The Hacker News homepage is not a source"),
    ("cisa.gov", r"^/news-events/?$", "CISA news-events landing is not a source — link the specific advisory"),
    ("cisa.gov", r"^/known-exploited-vulnerabilities-catalog/?$",
     "CISA KEV catalog root is not a source — link the per-CVE advisory or vendor PSIRT"),
    ("cert.ssi.gouv.fr", r"^/avis/?$", "CERT-FR advisories index is not a source — link the specific avis ID"),
    ("cert.ssi.gouv.fr", r"^/actualite/?$", "CERT-FR actualité index is not a source — link the specific actualité"),
    ("cert.europa.eu", r"^/publications/?$", "CERT-EU publications index is not a source"),
    ("ncsc.admin.ch", r"^/?$", "NCSC.ch homepage is not a source — link the specific advisory"),
    ("ncsc.admin.ch", r"^/ncsc/[a-z]{2}/home(\.html)?/?$",
     "NCSC.ch home page is not a source — link the specific advisory detail page"),
    ("dragos.com", r"^/year-in-review/?$",
     "Dragos year-in-review landing is not a source — link the specific article or PDF"),
    ("abw.gov.pl", r"^/pl/cyberbezpieczenstwo/?$",
     "ABW cybersecurity category landing is not a source — link the specific advisory"),
    ("surf.nl", r"^/?$", "SURF homepage is not a source"),
    ("ico.org.uk", r"^/?$", "UK ICO homepage is not a source"),
]


def _host_path(url: str) -> tuple[str, str]:
    """Return (lowercased host, path-or-'/') for a URL. Tolerates malformed
    input by returning empty strings.

    SPA hash-router carve-out: when the actual URL path is empty/root and
    the fragment looks like a route (starts with `/`), treat the fragment
    as the meaningful path. NCSC-CH's Cyber Security Hub is the canonical
    case — `tools/fetch_source.py` synthesises citation URLs of the form
    `https://security-hub.ncsc.admin.ch/#/posts/12551` because that is the
    public, human-readable post page; the JSON-only `/api/posts/.../details`
    endpoint is the fetch URL, not the citation. Without this carve-out the
    homepage regex `^/?$` for `ncsc.admin.ch` flags every Hub citation."""
    try:
        u = urlsplit(url)
        path = u.path or "/"
        if path in ("", "/") and u.fragment.startswith("/"):
            path = u.fragment
        return u.netloc.lower(), path
    except Exception:
        return "", ""


# News-aggregator host allowlist for the "aggregator-only sourcing" warning.
# These are reputable news outlets per `sources.json`, but they aggregate
# primary research and should NOT be the only sources backing an entry. An
# entry whose sources are ≥2 URLs all from this list meets the literal
# two-source bar but lacks any primary disclosure — flag it so the run
# record carries the reduced-confidence framing instead of silently
# accepting.
NEWS_AGGREGATOR_HOSTS: tuple[str, ...] = (
    "bleepingcomputer.com",
    "thehackernews.com",
    "feeds.feedburner.com",   # hackernews + akamai feedburner namespace
    "securityaffairs.com",
    "securityweek.com",
    "helpnetsecurity.com",
    "therecord.media",
    "cyberscoop.com",
    "darkreading.com",
    "infosecurity-magazine.com",
    "risky.biz",
    "news.risky.biz",
    "krebsonsecurity.com",
    "schneier.com",
    "techcrunch.com",
    "techzine.eu",
    "dutchnews.nl",
    "heise.de",        # news side; their advisory pages are different
    "inside-it.ch",
    "ictjournal.ch",
    "blick.ch",
    "ictjournal.fr",
    "lemondeinformatique.fr",
    "le-monde.fr",
    "lemonde.fr",
    "theguardian.com",
    "spiegel.de",
    "meduza.io",
    "piunikaweb.com",
    "cyberkendra.com",
    "malwarebytes.com",   # they also publish their own research; treat the
                           # "blog/news" half as aggregator and the
                           # "labs"/"threat-intel" half as primary.
)


def _host_is_aggregator(host: str) -> bool:
    h = (host or "").lower()
    return any(h == a or h.endswith("." + a) for a in NEWS_AGGREGATOR_HOSTS)


# The national-CERT carve-out hosts — the editorial policy treats these as
# primary disclosing parties for their own jurisdiction; a single source
# from this set is `verification: single-source-national-cert`, not plain
# `single-source`.
NATIONAL_CERT_HOSTS: tuple[str, ...] = (
    "ncsc.admin.ch", "ncsc.ch", "govcert.ch",
    # The Swiss federal cyber authority migrated its web presence from
    # ncsc.admin.ch to bacs.admin.ch (relaunch noted on its own site
    # 2026-08-20); official federal PDFs are served from the admin.ch
    # news file service. Same disclosing authority, new hosts — added
    # 2026-08-24 when the BACS Halbjahresbericht 2026/I was published
    # only on those two hosts and the carve-out it plainly earns was
    # being reported as unearned.
    "bacs.admin.ch", "cms.news.admin.ch",
    "cert.europa.eu", "enisa.europa.eu",
    "bsi.bund.de", "wid.cert-bund.de", "cert.ssi.gouv.fr",
    "ncsc.gov.uk", "ncsc.nl", "advisories.ncsc.nl",
    "cisa.gov", "www.cisa.gov",
    # Joint US advisories are frequently reachable only from a co-sealing
    # agency's host while cisa.gov itself refuses the routine transports.
    # Same disclosing parties, same document — added 2026-08-20 after the
    # five-agency Siemens S7 advisory was retrievable only from the FBI
    # mirror and cert.lv carried an EU member-state authority's own bulletin.
    "ic3.gov", "www.ic3.gov", "media.defense.gov", "nsa.gov", "www.nsa.gov",
    "cert.lv",
    "csirt.gov.it", "agid.gov.it", "acn.gov.it",
    "cert.at", "govcert.gv.at", "cert.pl", "ccn-cert.cni.es",
    "ccb.belgium.be", "safeonweb.be",
    "jpcert.or.jp",
    "cert.gov.ua",
    # CERT-UA publishes its alerts on the State Service of Special Communications'
    # portal; same disclosing authority, other host (added 2026-11-02 when the Dahua
    # alert was only readable there and its carve-out was reported as unearned).
    "cip.gov.ua",
    # National data-protection / regulatory authorities disclosing their own
    # sanction decisions for their own jurisdiction fit the same carve-out —
    # added 2026-09-04 when CNIL's own sanction page was reporting as unearned.
    "cnil.fr", "www.cnil.fr",
    # Same carve-out, another EU member-state DPA — added 2026-09-17 when
    # AEPD's own blog post disclosing a breach notification for its own
    # jurisdiction was reporting as unearned.
    "aepd.es", "www.aepd.es",
)


def _host_is_national_cert(host: str) -> bool:
    h = (host or "").lower()
    return any(h == c or h.endswith("." + c) for c in NATIONAL_CERT_HOSTS)


# Hosts that reliably 403 the default UA but are otherwise alive — we treat
# 403/429 from these as PASS during the liveness check, since the agent is
# expected to use tools/fetch_source.py, or WebFetch for cisa.gov pages without
# a structured recipe, for them. A 403 here NEVER demotes
# the entry: the WAF is filtering this check container's UA, not telling us
# the content is gone.
KNOWN_UA_BLOCKED: tuple[str, ...] = (
    "www.cisa.gov", "cisa.gov", "ncsc.admin.ch", "www.ncsc.admin.ch",
    "talosintelligence.com", "blog.talosintelligence.com",
    "csirt-italia.it", "www.csirt-italia.it",
    "prodaft.com", "www.prodaft.com",
    "inside-it.ch", "www.inside-it.ch",
    "ico.org.uk", "www.ico.org.uk",
)

# Bridge-allowlist source-id matchers. Source ids in sources.json are stable
# strings; here we list the substrings that identify a bridge-allowlisted
# source (case-insensitive substring match against the lowered source id).
# cisa-news and cisa-directives are not on the list: their working reader is
# the agent-side WebFetch, since the container is walled out of cisa.gov and no structured recipe covers them.
BRIDGE_REQUIRED_SOURCE_IDS = frozenset({
    "cisa-kev", "cisa-advisories",
    "ncsc-ch-security-hub", "ncsc-ch-incidents", "ncsc-ch-focus",
    "enisa-euvd",
    "bsi-de", "wid.cert-bund.de", "cert-bund",
    "advisories-ncsc-nl", "ncsc-nl",
    "anssi-fr", "cert.ssi.gouv.fr",
    "cert-eu", "cert-pl", "ncsc-uk",
    "databreaches-net", "ico-uk",
    "nccgroup", "ncc-research",
    "dragos", "sygnia", "ccn-cert-es", "ccn-cert",
    "talos", "prodaft", "inside-it-ch", "acn", "csirt-acn-it",
})

# Required keys in the rich `fetch_failures` entry shape.
RICH_FAILURE_REQUIRED_KEYS = (
    "id", "url_tried", "fetch_method", "status_code",
    "error_class", "attempted_methods", "mitigation_applied",
    "covered_anyway",
)


def _failure_id_is_bridge_allowlisted(sid: str) -> bool:
    """True iff this source id should be fetched via the bridge."""
    s = (sid or "").lower()
    return any(needle in s for needle in BRIDGE_REQUIRED_SOURCE_IDS)


# Taxonomy keys the gate requires (cve_types included, which the structured
# per-entry cves[] records now reference directly).
TAXONOMY_REQUIRED_KEYS = {
    "themes", "sectors", "regions", "cve_types", "cve_vectors", "cve_auth", "cve_status",
}


# --- Tolerant collectors ----------------------------------------------------
# cm.collect_entries / cm.collect_runs raise on the first malformed file,
# which would turn one bad frontmatter block into an exit-2 crash of the
# whole gate. The gate's job is to REPORT the bad file as a FAIL and keep
# checking everything else — pipeline.md: "check_run.py fails the commit on
# anything the parser rejects".


def collect_entries_tolerant(entries_dir: Path, root: Path) -> tuple[list[dict], list[str]]:
    entries: list[dict] = []
    errors: list[str] = []
    if not entries_dir.is_dir():
        return entries, errors
    for day_dir in sorted(entries_dir.iterdir()):
        if not day_dir.is_dir() or not cm.DATE_RE.match(day_dir.name):
            continue
        for path in sorted(day_dir.glob("*.md")):
            try:
                entries.append(cm.load_entry(path, root=root))
            except Exception as e:  # noqa: BLE001 — every parse error is a finding
                errors.append(f"{day_dir.name}/{path.name}: {e}")
    entries.sort(key=lambda e: (str(e.get("discovered_at") or ""), e["id"]))
    return entries, errors


def collect_runs_tolerant(runs_dir: Path, root: Path) -> tuple[list[dict], list[str]]:
    runs: list[dict] = []
    errors: list[str] = []
    if not runs_dir.is_dir():
        return runs, errors
    for day_dir in sorted(runs_dir.iterdir()):
        if not day_dir.is_dir() or not cm.DATE_RE.match(day_dir.name):
            continue
        for path in sorted(day_dir.glob("*.md")):
            try:
                runs.append(cm.load_run_record(path, root=root))
            except Exception as e:  # noqa: BLE001
                errors.append(f"{day_dir.name}/{path.name}: {e}")
    runs.sort(key=lambda r: (str(r.get("started") or ""), str(r.get("run_id"))))
    return runs, errors


# --- Store-level checks (always run) ----------------------------------------


def check_state_json_valid() -> dict[str, Any]:
    """`state/cves_seen.json` and `sources/sources.json` must parse (they are
    live inputs to cve-sync / sources-schema); `state/source_health.json` is
    parse-if-present (a fire's tools/source_health.py writes it, WARN when missing).
    Returns {filename: parsed_or_None}. Coverage and telemetry are not state:
    they are derived from entries/ and runs/."""
    parsed: dict[str, Any] = {}
    required = [STATE_DIR / "cves_seen.json", SOURCES_JSON]
    optional = [STATE_DIR / "source_health.json"]
    for p in required:
        rel = p.relative_to(ROOT)
        if not p.exists():
            fail("json-parse", f"{rel} missing")
            parsed[p.name] = None
            continue
        try:
            parsed[p.name] = json.loads(p.read_text(encoding="utf-8"))
            ok("json-parse", str(rel))
        except json.JSONDecodeError as e:
            fail("json-parse", f"{rel}: {e}")
            parsed[p.name] = None
    for p in optional:
        rel = p.relative_to(ROOT)
        if not p.exists():
            warn("json-parse", f"{rel} not present (written by the source check of a fire)")
            parsed[p.name] = None
            continue
        try:
            parsed[p.name] = json.loads(p.read_text(encoding="utf-8"))
            ok("json-parse", str(rel))
        except json.JSONDecodeError as e:
            fail("json-parse", f"{rel}: {e}")
            parsed[p.name] = None
    check_threat_model_state(STATE_DIR / "threat_model.json")
    return parsed


def check_threat_model_state(path: Path) -> None:
    """The weekly audit's threat model snapshots and pins (tools/threat_model.py),
    absent until the first audit writes them. A file no reader can load FAILs.
    The landscape itself is built from the entries and never read from here."""
    if not path.is_file():
        return
    text = path.read_text(encoding="utf-8")
    try:
        doc = json.loads(text)
        for snap in doc["snapshots"]:
            assert isinstance(snap["run_id"], str) and isinstance(snap["as_of"], str), "a snapshot without run_id and as_of"
            assert isinstance(snap["top"], dict), "a snapshot without its top rows"
        for pin in doc["pins"]:
            for k in ("kind", "key", "reason", "since", "until", "run_id"):
                assert isinstance(pin[k], str), f"a pin whose {k} is no text"
    except (ValueError, KeyError, TypeError, AssertionError) as exc:
        fail("threat-model-state", f"state/threat_model.json does not load ({type(exc).__name__}: {exc}): "
                                 "restore it from git and write it with tools/threat_model.py only")
        return
    try:
        import threat_model  # noqa: PLC0415
        canonical = threat_model.dump_state(doc) == text
    except Exception:  # noqa: BLE001 (the tool's own tests cover the tool)
        canonical = True
    if not canonical:
        warn("threat-model-state", "state/threat_model.json was edited by hand: write it with tools/threat_model.py")
    else:
        ok("threat-model-state", f"{len(doc['snapshots'])} snapshot(s), {len(doc['pins'])} pin(s)")


_CODE_RE = re.compile(r"^(```|~~~).*?^\1|`[^`\n]+`", re.M | re.S)
_DOC_LINK_RE = re.compile(r"\]\(\s*<?([^)\s>]+)|^ {0,3}\[[^\]\n]+\]:\s*<?([^\s>]+)|\bhref=[\"']([^\"']+)", re.M)
_REPO_LINK_RE = re.compile(r"https?://github\.com/[^/]+/[^/]+/(?:blob|tree|raw)/(?![0-9a-f]{7,40}/)[^/]+/(work/.*)")


def _docs_changed_by(run_id: str) -> set[str]:
    """The files of README.md, docs/ and prompts/ that a fire wrote or changed."""
    where = ("--", "README.md", "docs", "prompts")
    names = [set(got.splitlines()) for ref in _fire_refs(run_id)
             if (got := _git_out("-c", "core.quotepath=off", "diff", "--name-only", ref, *where)) is not None]
    new = (_git_out("-c", "core.quotepath=off", "ls-files", "--others", "--exclude-standard", *where) or "").splitlines()
    return (set.intersection(*names) if names else set()) | set(new)


def check_work_links(root: Path = ROOT, run_id: str | None = None) -> None:
    """No document links into work/. Its folders leave the tree after 14
    days (tools/prune_work.py), so a link into a young one breaks as surely as one
    into an old one. A path in backticks is text and stays readable, and a GitHub
    link that names a commit keeps working. Given a run id, only the documents
    this fire changed are read: a link that somebody else left must never cost a
    fire its run record."""
    bad = []
    mine = None if run_id is None else _docs_changed_by(run_id)
    for path in [root / "README.md", *sorted((root / "docs").rglob("*.md")), *sorted((root / "prompts").glob("*.md"))]:
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if mine is not None and rel not in mine:
            continue
        for hit in _DOC_LINK_RE.finditer(_CODE_RE.sub("", path.read_text(encoding="utf-8"))):
            url = next(filter(None, hit.groups()))
            repo = _REPO_LINK_RE.match(url)
            target = repo[1] if repo else "" if "://" in url else os.path.normpath(os.path.join(os.path.dirname(rel), url))
            if target.startswith("work/"):
                bad.append(f"{rel} → {target}")
    for line in bad:
        fail("work-link", f"{line}: folders under work/ leave after 14 days. State the fact here, or link the commit "
                          "that holds the file (github.com/<owner>/<repo>/blob/<commit>/work/...)")
    if not bad:
        ok("work-link", "no document links into work/" if mine is None else
           f"none of the {len(mine)} document(s) this fire changed links into work/")


def _git_out(*args: str) -> str | None:
    try:
        got = subprocess.run(["git", *args], capture_output=True, text=True, cwd=ROOT, timeout=15)
    except Exception:  # noqa: BLE001 (no git, no comparison)
        return None
    return got.stdout if got.returncode == 0 else None


def _fire_refs(run_id: str) -> list[str]:
    """The commits a fire's own work is measured against, so that a commit in
    the middle of a run hides nothing: its start (`work/<run-id>/base.sha`) and
    the point where the branch meets the main branch, which a merge of what
    another run or the operator put on main moves. The later of the two
    counts, both when neither contains the other."""
    f = WORK_DIR / run_id / "base.sha"
    base = (_git_out("rev-parse", "--verify", "-q", f"{f.read_text(encoding='utf-8').strip()}^{{commit}}") or "").strip() \
        if f.is_file() else ""
    main = (_git_out("merge-base", "HEAD", _main_ref()) or "").strip()
    if base and main:
        if _git_out("merge-base", "--is-ancestor", base, main) is not None:
            return [main]
        if _git_out("merge-base", "--is-ancestor", main, base) is not None:
            return [base]
    return [r for r in (base, main) if r] or ["HEAD"]


def _fire_record_changes(run_id: str) -> tuple[dict[str, str], set[str]]:
    """What a fire did by hand to the records of threat-model/: {file name:
    what is wrong}, and the names of all files it changed. A new record must
    say `origin: agent` and name this run, because a file without them counts
    as the operator's, steers every later fire and may be changed by none."""
    import threat_records as tr  # noqa: PLC0415
    refs = [(r, names.splitlines()) for r in _fire_refs(run_id)
            if (names := _git_out("ls-tree", "-r", "--name-only", r, "--", tr.DIR.name)) is not None]
    files = {f"{tr.DIR.name}/{p.relative_to(tr.DIR).as_posix()}" for p in tr.DIR.glob("*/*.md")}
    files |= {n for _, names in refs for n in names if n.count("/") == 2 and n.endswith(".md")}
    wrong: dict[str, str] = {}
    changed: set[str] = set()
    for name in sorted(files) if refs else []:
        path = tr.DIR.parent / name
        new = path.read_text(encoding="utf-8") if path.is_file() else None
        verdicts = []
        for ref, names in refs:
            old = _git_out("show", f"{ref}:{name}") if name in names else None
            if old == new:
                verdicts = None
                break
            try:
                if old is None:
                    rec = tr.parse(new)
                    mine = rec["origin"] == "agent" and str(rec.get("created_by") or "") == run_id
                    verdicts.append(None if mine else f"a new record of a run says `origin: agent` and "
                                                      f"`created_by: {run_id}`, only the operator writes others")
                else:
                    verdicts.append(tr.tampered(old, new))
            except Exception:  # noqa: BLE001 (a file that does not parse is reported by its form)
                verdicts.append(None)
        if verdicts is None:
            continue
        changed.add(path.name)
        if all(verdicts):
            wrong[path.name] = verdicts[0]
    return wrong, changed


def check_threat_model_records(run_id: str | None) -> None:
    """The records under threat-model/ hold their form, point at entries, keys
    and ids that exist, and an operator's record only gained what a tool may
    append. Given a run id, a defect in a file this fire wrote FAILs. A broken
    file it did not touch WARNs: an operator's typo on the main branch must
    never cost a fire its run record. `review_by` reminders are the audit's
    (`threat_model.py review`) and count for nothing here."""
    try:
        sys.path.insert(0, str(ROOT / "tools"))
        import threat_model  # noqa: PLC0415
        errors, reminders = threat_model.record_problems()
        wrong, changed = _fire_record_changes(run_id) if run_id else ({}, set())
    except Exception as exc:  # noqa: BLE001 (a crash in the gate must never be how a fire dies)
        warn("threat-model-records", f"the records could not be checked ({type(exc).__name__}: {exc})")
        return
    for line in [*errors, *(f"{name}: {why}" for name, why in wrong.items())]:
        name = line.split(": ", 1)[0].rsplit("/", 1)[-1]
        if not run_id or name in changed:
            fail("threat-model-records", f"{line}. A run writes records with tools/threat_model.py only")
        else:
            warn("threat-model-records", f"{line}. This fire did not write the file: leave an operator's "
                                         "record as it is, name it in the notes and accept the warning")
    if not errors and not wrong:
        ok("threat-model-records", "every record is sound"
           + (f", {len(reminders)} reminder(s) for `threat_model.py review`" if reminders else ""))


def _threat_record_ids() -> set[str]:
    sys.path.insert(0, str(ROOT / "tools"))
    import threat_records  # noqa: PLC0415
    return {str(r.get("id")) for r in threat_records.load()[0]}


def check_entry_requirements(run_entries: list[dict], run_id: str) -> None:
    """`requirements` on an entry this fire wrote or changed names records of
    the threat model that exist. An id the entry carried before this fire
    stays: its record may have been deleted since."""
    named = [e for e in run_entries if e.get("requirements")]
    known = _threat_record_ids() if named else set()
    bad = 0
    for e in named:
        ids = e["requirements"]
        if not isinstance(ids, list):
            bad += 1
            fail("entry-requirements", f"{e['id']}: requirements {ids!r} is no list of record ids")
            continue
        loose = [str(i) for i in ids if str(i) not in known]
        if loose:
            before = [_committed_entry(e["id"], ref) for ref in _fire_refs(run_id)]
            carried = {str(x) for b in before if b for x in b[0].get("requirements") or []}
            loose = [i for i in loose if i not in carried]
        if loose:
            bad += 1
            fail("entry-requirements", f"{e['id']}: requirements names no record of threat-model/: {', '.join(loose)}")
    if not bad:
        ok("entry-requirements", f"{len(named)} entr{'y names' if len(named) == 1 else 'ies name'} a threat model record, "
                                 "every one exists")


def check_taxonomy_loadable() -> dict[str, set]:
    if not TAXONOMY.exists():
        fail("taxonomy", f"{TAXONOMY.relative_to(ROOT)} missing")
        return {}
    try:
        tax = cm.parse_taxonomy(TAXONOMY)
    except Exception as e:  # noqa: BLE001
        fail("taxonomy", f"unparseable: {e}")
        return {}
    if not tax:
        fail("taxonomy", "no entries parsed")
        return {}
    missing = TAXONOMY_REQUIRED_KEYS - set(tax.keys())
    if missing:
        fail("taxonomy", f"missing keys: {sorted(missing)}")
    else:
        ok("taxonomy", f"{sum(len(v) for v in tax.values())} terms across {len(tax)} keys")
    return tax


def check_registry(registry_path: Path, entries: list | None = None) -> dict[str, dict]:
    """entities/registry.yaml loads and passes content_model.validate_registry
    (key format, type/prefix match, name+summary present, alias-collision
    detection, typed-relation vocabulary/endpoint constraints/canonical
    targets/duplicate edges/source-entry resolution). Every error is a FAIL —
    a broken registry breaks every entry's `entities:` resolution, the entity
    pages, and the threat graph downstream. Advisory layer: a curated edge
    whose source entry references neither endpoint in its `entities[]` WARNs
    (legal — the establishing entry may predate an endpoint's registration —
    but worth an operator's glance)."""
    rel = Path(*registry_path.parts[-2:])  # entities/registry.yaml, root-agnostic
    if not registry_path.exists():
        # A store with zero entities is legitimate on day one; entries that
        # reference entity keys will FAIL entry-schema instead.
        warn("registry", f"{rel} missing — every entries[].entities value will fail to resolve")
        return {}
    try:
        registry = cm.load_registry(registry_path)
        raw_keys = re.findall(r'^  - key:\s*"?([^"\s]+)"?\s*$',
                              registry_path.read_text(encoding="utf-8"), re.MULTILINE)
    except Exception as e:  # noqa: BLE001
        fail("registry", f"{rel} unparseable: {e}")
        return {}
    # load_registry keeps the LAST record per key, so a duplicate silently
    # drops the first record's aliases and relations before validate_registry
    # can see it (tooling review 2026-09-29).
    dup_keys = sorted({k for k in raw_keys if raw_keys.count(k) > 1})
    if dup_keys:
        fail("registry", f"{rel} carries more than one record for {dup_keys[:6]} — merge them into one "
                         "record (aliases and relations unioned); a key appears once")
    entry_ids = {e["id"] for e in entries} if entries is not None else None
    errs = cm.validate_registry(registry, entry_ids=entry_ids)
    if errs:
        for e in errs:
            fail("registry", e)
    else:
        edges = cm.registry_relations(registry)
        ok("registry", f"{len(registry)} entit{'y' if len(registry) == 1 else 'ies'}, "
                       f"{len(edges)} curated relation(s), keys/aliases consistent")
    if entries is not None:
        by_id = {e["id"]: e for e in entries}

        # Generic words that carry no identity in an entity name — a match on
        # these alone never counts as a mention.
        _generic = {"breach", "ransomware", "incident", "campaign", "attack",
                    "data", "cloud", "leak", "site", "listing", "group",
                    "wave", "the", "and", "confirms", "corporate", "false",
                    "flag", "report", "analysis", "advisory", "disclosure"}

        def _mentions(en: dict, key: str, keys: set) -> bool:
            """Explicit entities[] key, or the entity's name/aliases appear in
            the entry text — full-label match, or ≥ half of the name's
            distinctive tokens (story-entities carry descriptive names that
            rarely appear verbatim)."""
            if key in keys:
                return True
            ent = registry.get(key) or {}
            raw = (str(en.get("title") or "") + " " + str(en.get("headline") or "")
                   + " " + str(en.get("body") or ""))
            hay = raw.lower()
            words = set(re.findall(r"[a-z0-9]+", hay))
            # `ambiguous_labels` (ordinary words, other things' names) never
            # count as a mention. Only the explicit key does.
            for label in cm.prose_match_labels(ent):
                low = label.lower().strip()
                if len(low) >= 4 and re.search(
                        r"(?<![a-z0-9])" + re.escape(low) + r"(?![a-z0-9])", hay):
                    return True
                # short all-caps acronyms ("INC", "CRA") — case-sensitive
                if 2 <= len(label.strip()) <= 3 and re.fullmatch(
                        r"[A-Z0-9]+", label.strip()) and re.search(
                        r"(?<![A-Za-z0-9])" + re.escape(label.strip())
                        + r"(?![A-Za-z0-9])", raw):
                    return True
                # per-label distinctive-token coverage (≥ half)
                tokens = {t for t in re.findall(r"[a-z0-9]+", low)
                          if len(t) >= 4 and t not in _generic}
                if tokens and len(tokens & words) * 2 >= len(tokens):
                    return True
            return False

        for edge in cm.registry_relations(registry):
            src = edge.get("source")
            en = by_id.get(src) if isinstance(src, str) else None
            if en is None:
                continue  # missing/unresolvable source already FAILed above
            keys = {cm.resolve_entity_key(registry, k) for k in en.get("entities") or []}
            missing = [k for k in (edge["subject"], edge["object"])
                       if not _mentions(en, k, keys)]
            if missing:
                warn("registry-relations",
                     f"{edge['subject']} -[{edge['type']}]-> {edge['object']}: "
                     f"source entry {src} neither keys nor names {', '.join(missing)} "
                     "— confirm the entry actually establishes this edge")
    return registry


def check_sources_schema(sources_data: dict[str, Any] | None) -> None:
    """Validate the shape of every entry in `sources/sources.json`.

    The autonomous source-add path has previously produced shape drift that
    built fine *until* the static-site deploy ran and `site/build.py`
    crashed on the malformed entry. The 2026-05-15 regression:
    `"category": "research"` (string) where every other entry has
    `["research"]` (list) — `build.py` iterates `category` and treats each
    character as a category tag, then the gh-pages deploy fails.

    Catch it at the gate. Strict on fields whose drift breaks the build or
    contract; advisory (WARN) on fields that the build tolerates but that
    indicate the autonomous prompt under-specified the shape.
    """
    if not sources_data:
        warn("sources-schema", "sources.json unavailable (json-parse failed)")
        return
    if not isinstance(sources_data, dict):
        fail("sources-schema", f"top-level must be object, got {type(sources_data).__name__}")
        return

    # Top-level controlled vocabularies — sources reference these by key.
    valid_categories: set[str] = set((sources_data.get("categories") or {}).keys())
    valid_statuses: set[str] = set((sources_data.get("statuses") or {}).keys())
    valid_reliability: set[str] = set((sources_data.get("reliability_codes") or {}).keys())
    valid_fetch_methods: set[str] = set((sources_data.get("fetch_methods") or {}).keys())

    missing_top = [
        k for k in ("schema_version", "categories", "reliability_codes",
                    "statuses", "fetch_methods", "sources")
        if k not in sources_data
    ]
    if missing_top:
        fail("sources-schema", f"missing top-level key(s): {missing_top}")
        return  # later checks would all cascade

    if not valid_categories:
        fail("sources-schema", "top-level `categories` is empty — cannot validate per-source `category`")
        return

    src_list = sources_data.get("sources")
    if not isinstance(src_list, list):
        fail("sources-schema", f"`sources` must be a list, got {type(src_list).__name__}")
        return

    errors: list[str] = []
    warnings_: list[str] = []
    seen_ids: dict[str, int] = {}

    for idx, s in enumerate(src_list):
        # Identify the entry in error messages — prefer `id`, fall back to
        # array index.
        if not isinstance(s, dict):
            errors.append(f"#{idx}: entry must be object, got {type(s).__name__}")
            continue
        sid = s.get("id")
        tag = f"#{idx}" if not isinstance(sid, str) or not sid else sid

        # --- id (required, unique, non-empty string) ---
        if not isinstance(sid, str) or not sid:
            errors.append(f"{tag}: missing or non-string `id`")
        else:
            if sid in seen_ids:
                errors.append(f"{tag}: duplicate `id` (also at index {seen_ids[sid]})")
            else:
                seen_ids[sid] = idx

        # --- url (required, http/https string) ---
        url = s.get("url")
        if not isinstance(url, str) or not url:
            errors.append(f"{tag}: missing or non-string `url`")
        elif not (url.startswith("http://") or url.startswith("https://")):
            errors.append(f"{tag}: `url` must start with http:// or https:// (got {url!r})")

        # --- category (required, list[str], every value in vocabulary) ---
        cat = s.get("category")
        if cat is None:
            errors.append(f"{tag}: missing `category` (required — must be a list of strings)")
        elif not isinstance(cat, list):
            # ★ The specific drift the 2026-05-15 deploy regression hit.
            errors.append(
                f"{tag}: `category` must be a list (got {type(cat).__name__}={cat!r}) — "
                f"e.g. [\"research\"] not \"research\""
            )
        elif not cat:
            errors.append(f"{tag}: `category` must contain at least one value")
        else:
            for c in cat:
                if not isinstance(c, str):
                    errors.append(f"{tag}: `category` entry must be string (got {type(c).__name__}={c!r})")
                elif c not in valid_categories:
                    errors.append(
                        f"{tag}: unknown category {c!r} — must be one of "
                        f"{sorted(valid_categories)}"
                    )

        # --- status (required, in vocabulary) ---
        status = s.get("status")
        if not isinstance(status, str) or not status:
            errors.append(f"{tag}: missing or non-string `status`")
        elif status not in valid_statuses:
            errors.append(
                f"{tag}: unknown status {status!r} — must be one of {sorted(valid_statuses)}"
            )

        # --- publisher (required string) ---
        # The build renders `s.get("publisher") or s["id"]`. If a source uses
        # `name` instead (one historical drift), the build falls back to the
        # raw id and the source becomes harder to recognise. Require
        # `publisher`; surface `name`-only entries explicitly.
        publisher = s.get("publisher")
        if not isinstance(publisher, str) or not publisher:
            if isinstance(s.get("name"), str) and s.get("name"):
                errors.append(
                    f"{tag}: uses `name` instead of `publisher` — rename the field "
                    "(the build only reads `publisher`, falling back to `id`)"
                )
            else:
                errors.append(f"{tag}: missing or non-string `publisher`")

        # --- notes (required string, append-only audit trail) ---
        notes = s.get("notes")
        if not isinstance(notes, str):
            errors.append(f"{tag}: missing or non-string `notes`")

        # --- Status-dependent requirements ---
        # `active` and `demoted` sources participate in rotation and bookkeeping;
        # the autonomous prompt promises specific counters and metadata for them.
        # `candidate` sources are newly proposed and may legitimately lack some
        # of these on first append — warn instead of fail so the one-new-
        # candidate-per-run path stays smooth, but flag for next-run promotion.
        is_in_rotation = status in {"active", "demoted"}
        is_candidate = status == "candidate"

        reliability = s.get("reliability")
        if is_in_rotation:
            if not isinstance(reliability, str) or not reliability:
                errors.append(f"{tag}: status={status!r} requires `reliability`")
            elif reliability not in valid_reliability:
                errors.append(
                    f"{tag}: unknown reliability {reliability!r} — must be one of "
                    f"{sorted(valid_reliability)}"
                )
        elif reliability is not None:
            # Candidates may carry a provisional reliability — validate the
            # vocabulary if present.
            if not isinstance(reliability, str) or reliability not in valid_reliability:
                errors.append(
                    f"{tag}: unknown reliability {reliability!r} — must be one of "
                    f"{sorted(valid_reliability)}"
                )

        # --- tier (required on in-rotation sources; drives the daily
        #     essential-coverage guarantee + staleness rotation) ---
        valid_tiers = set((sources_data.get("tiers") or {}).keys()) or {"essential", "standard"}
        tier = s.get("tier")
        if is_in_rotation:
            if not isinstance(tier, str) or not tier:
                errors.append(f"{tag}: status={status!r} requires `tier` "
                              f"(one of {sorted(valid_tiers)})")
            elif tier not in valid_tiers:
                errors.append(f"{tag}: unknown tier {tier!r} — must be one of {sorted(valid_tiers)}")
        elif tier is not None and tier not in valid_tiers:
            errors.append(f"{tag}: unknown tier {tier!r} — must be one of {sorted(valid_tiers)}")

        fetch_method = s.get("fetch_method")
        if is_in_rotation:
            if not isinstance(fetch_method, str) or not fetch_method:
                errors.append(f"{tag}: status={status!r} requires `fetch_method`")
            elif fetch_method not in valid_fetch_methods:
                errors.append(
                    f"{tag}: unknown fetch_method {fetch_method!r} — must be one of "
                    f"{sorted(valid_fetch_methods)}"
                )
        elif fetch_method is not None:
            if not isinstance(fetch_method, str) or fetch_method not in valid_fetch_methods:
                errors.append(
                    f"{tag}: unknown fetch_method {fetch_method!r} — must be one of "
                    f"{sorted(valid_fetch_methods)}"
                )

        language = s.get("language")
        if is_in_rotation:
            if not isinstance(language, list) or not language:
                errors.append(f"{tag}: status={status!r} requires `language` as non-empty list[str]")
            else:
                for lang in language:
                    if not isinstance(lang, str) or not lang:
                        errors.append(f"{tag}: `language` entry must be non-empty string (got {lang!r})")
        elif language is not None and not isinstance(language, list):
            errors.append(f"{tag}: `language` must be a list (got {type(language).__name__})")

        cf = s.get("consecutive_failures")
        if cf is not None and not isinstance(cf, int):
            errors.append(f"{tag}: `consecutive_failures` must be int (got {type(cf).__name__}={cf!r})")

        lsf = s.get("last_successful_fetch")
        if lsf is not None and not (isinstance(lsf, str) and (lsf == "" or re.match(r"^\d{4}-\d{2}-\d{2}$", lsf))):
            errors.append(
                f"{tag}: `last_successful_fetch` must be YYYY-MM-DD or null (got {lsf!r})"
            )

        # --- Advisory: candidates ought to carry the same metadata so they
        # can be promoted without a second drift round. ---
        if is_candidate:
            missing_advisory = [
                k for k in ("publisher", "reliability", "language", "fetch_method")
                if not s.get(k)
            ]
            if missing_advisory:
                warnings_.append(
                    f"{tag}: candidate missing recommended field(s) {missing_advisory} — "
                    "fill these now so promotion to active doesn't need a follow-up edit"
                )

    if errors:
        # Surface up to 12 lines so the agent sees the full picture without
        # overwhelming the summary. Most schema drift cascades — fixing the
        # first error often clears later ones.
        head = errors[:12]
        more = f" (+{len(errors) - 12} more)" if len(errors) > 12 else ""
        fail("sources-schema",
             f"{len(errors)} schema error(s) in sources/sources.json{more}: "
             + "; ".join(head))
    else:
        ok("sources-schema",
           f"{len(src_list)} source(s) — shapes valid, vocab values in range")

    # Warnings flow through `warn()` so they appear in the standard summary.
    for w in warnings_:
        warn("sources-schema-advisory", w)


def _load_org_profile() -> dict[str, Any] | None:
    """Parsed org profile via `compose_prompts.py --dump`, or None when the
    composition is absent/invalid (the org-triage / classification checks
    degrade to n/a when the profile can't be read)."""
    script = ROOT / "tools" / "compose_prompts.py"
    cfg = ROOT / "config" / "org-profile.yaml"
    if not script.exists() or not cfg.exists():
        return None
    try:
        proc = subprocess.run(
            [sys.executable, str(script), "--dump"],
            capture_output=True, text=True, timeout=60,
        )
        if proc.returncode != 0:
            return None
        return json.loads(proc.stdout)
    except Exception:  # noqa: BLE001
        return None


# --- Run-scope checks --------------------------------------------------------


def check_run_record(run: dict[str, Any] | None, run_id: str,
                     pre_verify: bool = False) -> None:
    """The run record `runs/<date>/<run-id>.md` exists and passes
    content_model.validate_run_record (identity, timestamps, counters,
    sub_agents block, verification iterations + residual arithmetic,
    non-empty verification-notes body).

    With `pre_verify=True` (the gate run BEFORE Phase 5.7 has spawned any
    verifier), verification-block completeness errors are downgraded to
    WARN: `verification.iterations` cannot be populated before the first
    verifier iteration returns, and demanding it here would either block
    the run or — worse — invite a fabricated verification block. Every
    other error stays a FAIL. The plain (no-flag) invocation between fix
    iterations and before commit re-enforces the full contract."""
    if run is None:
        fail("run-record",
             f"runs/<date>/{run_id}.md missing — entries reference run_id {run_id!r} "
             "but no run record was written (the record is mandatory even for an empty run)")
        return
    ok("run-record", f"{run.get('path', run_id)} present")
    errs = cm.validate_run_record(run)
    if errs:
        for e in errs:
            if pre_verify and "verification" in e:
                warn("run-record(pre-verify)",
                     f"{e} — expected before Phase 5.7; populated by the verifier loop "
                     "(FAILs without --pre-verify)")
            else:
                fail("run-record", e)
        if pre_verify and all("verification" in e for e in errs):
            ok("run-record", "record passes validate_run_record apart from the "
               "pre-verification block (expected at this stage)")
    else:
        ok("run-record", "record passes content_model.validate_run_record")
    if not _judged(run):
        ok("run-record", f"from before {JUDGED_FROM}: checked for its structure only")
        return
    dur = run.get("duration_seconds")
    if isinstance(dur, (int, float)) and dur > RUNAWAY_RUN_SECONDS:
        warn("run-record",
             f"duration_seconds={int(dur)} (~{dur / 3600:.1f} h) exceeds the "
             f"{RUNAWAY_RUN_SECONDS // 3600} h stall threshold. Runs have no time "
             "limit, but one still going a day later has almost certainly hung rather "
             "than worked (76.8 h and 53.2 h are on record). Surface the cause in the "
             "run record and to the operator")
    check_run_clock(run)
    check_verification_counters(run, pre_verify=pre_verify)


def check_verification_counters(run: dict[str, Any], pre_verify: bool = False) -> int:
    """Every verifier iteration's `truth` / `editorial` / `advisory`
    counters must sum to the length of that iteration's `findings[]` list.

    The counters are the record's summary of the findings beneath them, and
    the whole verification contract is read off them rather than off the
    list: `verification_residual_count` is defined as the FINAL iteration's
    `truth + editorial` (content_model.validate_run_record), the double-CLEAN
    gate and the convergence analysis read them, and the Ops dashboard plots
    them. A transcription slip between the verifier's return and the record
    therefore silently rewrites what the run reports about its own
    verification, and nothing before this check looked at the two together.

    The 2026-09-13 audit noticed one instance in passing; the 2026-09-20
    audit measured the store and found it systematic — 118 of 748 iterations
    across 60 of 181 records, in BOTH directions (50 counters-high, 68
    counters-low, deltas from -22 to +9). Two records demonstrate the
    consequence exactly: `2026-08-05T0412Z-intel` and `2026-08-23T1311Z-audit`
    each end on a NEEDS_FIXES final iteration carrying one finding while
    recording `truth: 0 / editorial: 0`, so `verification_residual_count: 0`
    passed the residual arithmetic although the prompt's rule is that the
    residual count is NEVER 0 on a NEEDS_FIXES final iteration. The published
    record says the run finished with nothing outstanding; its own findings
    list says otherwise.

    Judged from VERIFIER_COUNTERS_FROM on and NOT evaluated in store mode: the 140
    historical mismatches sit on immutable run records, so a FAIL could never
    be cleared and 140 WARNs would swamp the zero-warning discipline for
    drift no fix can reach. Returns the number of mismatched iterations.

    Fixing this is always transcribing the verifier's actual counts, never
    editing the findings list to match a wrong counter."""
    v = _prompt_version_tuple(run.get("prompt_version"))
    if v is None or v < VERIFIER_COUNTERS_FROM:
        return 0
    iters = ((run.get("verification") or {}).get("iterations") or [])
    if not isinstance(iters, list):
        return 0
    bad: list[str] = []
    for n, it in enumerate(iters, 1):
        if not isinstance(it, dict):
            continue
        findings = it.get("findings")
        if not isinstance(findings, list):
            continue
        try:
            total = (int(it.get("truth") or 0) + int(it.get("editorial") or 0)
                     + int(it.get("advisory") or 0))
        except (TypeError, ValueError):
            continue
        if total != len(findings):
            bad.append(
                f"iteration {n}: truth {it.get('truth')} + editorial "
                f"{it.get('editorial')} + advisory {it.get('advisory')} = {total}, "
                f"but findings[] carries {len(findings)}")
    if not bad:
        if iters:
            ok("verification-counters",
               f"{len(iters)} iteration(s): truth+editorial+advisory reconciles "
               "with findings[] on each")
        return 0
    detail = "; ".join(bad)
    msg = (f"{run.get('run_id')}: verifier counters do not reconcile with their own "
           f"findings list — {detail}. verification_residual_count is computed from "
           "the final iteration's truth+editorial, so a wrong counter misreports what "
           "the run left outstanding. Transcribe the verifier's actual counts; never "
           "trim the findings list to match")
    if pre_verify:
        warn("verification-counters(pre-verify)", msg)
    else:
        fail("verification-counters", msg)
    return len(bad)


def _latest_recorded_activity(run: dict[str, Any]) -> tuple[Any, str] | None:
    """The newest `ended_at` the record itself carries, across every verifier
    iteration and every sub-agent block, with a label naming where it came
    from. None when the record carries no parseable sub-timestamp."""
    latest: Any = None
    label = ""
    iters = ((run.get("verification") or {}).get("iterations") or [])
    for n, it in enumerate(iters, 1):
        if not isinstance(it, dict):
            continue
        ts = _parse_iso_utc(it.get("ended_at"))
        if ts is not None and (latest is None or ts > latest):
            latest, label = ts, f"verification.iterations[{n}].ended_at"
    for key, sa in (run.get("sub_agents") or {}).items():
        if not isinstance(sa, dict):
            continue
        ts = _parse_iso_utc(sa.get("ended_at"))
        if ts is not None and (latest is None or ts > latest):
            latest, label = ts, f"sub_agents.{key}.ended_at"
    return (latest, label) if latest is not None else None


def _clock_inversion(run: dict[str, Any]) -> tuple[Any, Any, str] | None:
    """`(completed, latest_activity, label)` when the record's `completed`
    predates its own newest sub-timestamp, else None."""
    completed = _parse_iso_utc(run.get("completed"))
    if completed is None:
        return None
    latest = _latest_recorded_activity(run)
    if latest is None or latest[0] <= completed:
        return None
    return (completed, latest[0], latest[1])


def check_run_clock(run: dict[str, Any], store_mode: bool = False) -> bool:
    """Telemetry-clock integrity: `completed` must be at or after every
    timestamp the record itself reports, so `duration_seconds` covers the whole
    fire, verifier loop included, rather than everything up to the Phase 5
    stamp. An understated duration hides a stalled fire from the runaway
    warning, the Ops dashboard and the audit. Returns True when the record is
    inverted (the store pass reports it itself).

    A FAIL here is fixed by re-stamping `completed` / `duration_seconds` from
    the real end of the run — never by deleting the sub-timestamps that expose
    it."""
    inv = _clock_inversion(run)
    if inv is None:
        if not store_mode:
            ok("run-clock", "completed covers every recorded sub-agent and "
                            "verifier timestamp")
        return False
    completed, latest, label = inv
    started = _parse_iso_utc(run.get("started"))
    true_s = int((latest - started).total_seconds()) if started else None
    detail = (f"completed={run.get('completed')} precedes {label}="
              f"{latest.strftime('%Y-%m-%dT%H:%M:%SZ')} by "
              f"{int((latest - completed).total_seconds())} s")
    if true_s is not None:
        detail += (f"; recorded duration_seconds={run.get('duration_seconds')} "
                   f"understates the fire by ~{true_s - int(run.get('duration_seconds') or 0)} s "
                   f"(true wall clock at least {true_s} s)")
    if not store_mode:
        fail("run-clock",
             f"{run.get('run_id')}: {detail}. Re-stamp `completed` and "
             "`duration_seconds` at the END of the run (Phase 6, after the "
             "verifier loop), not at the Phase 5 telemetry step")
    return True


def _iter_no(it: dict | None):
    """An iteration's number as records write it: `n:` (most records) or
    `iteration:`. None only when neither is present."""
    if not isinstance(it, dict):
        return None
    return it.get("iteration", it.get("n"))


def check_verification_confirmation(run: dict[str, Any], pre_verify: bool = False,
                                    store_mode: bool = False) -> None:
    """The double-CLEAN gate: a run whose final verifier verdict is CLEAN
    must show the previous iteration also CLEAN. An independent second pass
    agreeing is what turns one CLEAN into a publish decision. An unconfirmed
    final CLEAN is a FAIL pre-commit unless the record explains it
    (`verification.confirmation_waived`, or a first CLEAN landing exactly at
    the iteration cap → WARN). NEEDS_FIXES finals are the early-exit / cap
    fail-open path with residuals and are out of scope for the gate.
    `store_mode` (--all) downgrades FAIL to WARN, because a published record
    never changes."""
    rid = run.get("run_id")
    ver = run.get("verification") if isinstance(run.get("verification"), dict) else {}
    iters = [i for i in (ver.get("iterations") or []) if isinstance(i, dict)] \
        if isinstance(ver.get("iterations"), list) else []
    waived = str(ver.get("confirmation_waived") or "").strip()
    if not waived and ver.get("budget_cut") and str(run.get("kind") or "") == "audit":
        # an audit whose verifier budget ran out at an unconfirmed CLEAN
        # records it as budget_cut (quality-audit.md § Budget, item 4)
        waived = f"budget cut: {str(ver.get('budget_cut')).strip()}"
    if not iters:
        if pre_verify and not store_mode:
            ok("verification-confirmation",
               "no iterations yet (--pre-verify) — populated by the Phase 5.7 loop")
        # a missing/empty block on the plain invocation is validate_run_record's FAIL
        return

    def _ident(it: dict[str, Any]) -> str:
        return (str(it.get("subagent_type") or "").strip()
                or str(it.get("model_id") or "").strip()
                or str(it.get("model") or "").strip())

    final = iters[-1]
    if final.get("verdict") != "CLEAN":
        if not store_mode:
            ok("verification-confirmation",
               "final verdict NEEDS_FIXES — early-exit / fail-open path with residuals; "
               "the double-CLEAN gate governs only CLEAN publishes")
        return
    prev = iters[-2] if len(iters) >= 2 else None
    if final.get("role") == "fix-check" and prev is not None and prev.get("verdict") != "CLEAN":
        # decision rule 5: an early exit's fixes re-read by a fix-check pass. The
        # pass before it read every claim (or the changed ones), so every
        # published claim has had a cold read and every fix a second one.
        if not store_mode:
            ok("verification-confirmation",
               f"early exit with a CLEAN fix-check — iteration {_iter_no(final)} re-read the "
               f"fixes of iteration {_iter_no(prev)} (decision rule 5)")
        return
    if prev is None or prev.get("verdict") != "CLEAN":
        if waived:
            warn("verification-confirmation",
                 f"{rid}: final CLEAN is unconfirmed — confirmation waived: {waived!r} "
                 "(recorded fail-open)")
        elif len(iters) >= VERIFIER_ITERATION_CAP:
            warn("verification-confirmation",
                 f"{rid}: first CLEAN landed at the {VERIFIER_ITERATION_CAP}-iteration cap "
                 "with no room for the confirmation pass — fail-open; set "
                 "verification.confirmation_waived with the reason")
        else:
            emit = warn if store_mode else fail
            emit("verification-confirmation",
                 f"{rid}: final verdict CLEAN is unconfirmed — iteration "
                 f"{_iter_no(final)} is the only CLEAN in the chain. A CLEAN publish "
                 "requires two consecutive CLEAN verdicts (Phase 5.7 decision rules "
                 "1–2): spawn the confirmation pass, or record why it was impossible "
                 "in verification.confirmation_waived")
        return

    ia, ib = _ident(prev), _ident(final)
    if not store_mode:
        ok("verification-confirmation",
           f"confirmed CLEAN — iterations {_iter_no(prev)} + {_iter_no(final)} both CLEAN "
           f"on {ia or '?'} + {ib or '?'}")


def _main_branch() -> str:
    """`deployment.main_branch`, `main` unless the deployment names another."""
    sys.path.insert(0, str(ROOT / "tools"))
    import compose_prompts  # noqa: PLC0415
    return compose_prompts.deployment()["main_branch"]


def _main_ref() -> str:
    """`origin/main`: the main branch as the remote this checkout reads from
    holds it. The remote, and the branch where the environment names one, come
    from tools/gitconf.py."""
    sys.path.insert(0, str(ROOT / "tools"))
    import gitconf  # noqa: PLC0415
    git = gitconf.resolve(ROOT)
    return git.name(git.main_branch if git.sources.get("main_branch") == "environment" else _main_branch())


def _was_newest(version: str, run: dict[str, Any], changelog: str) -> bool:
    """Whether a fire of this run's day can have read `version` in its banner:
    the CHANGELOG has it, and the version after it came on that day or later (a
    day of tolerance, because headings carry a local date)."""
    heads = re.findall(r"^##\s+(\d+\.\d+)\s+—\s+(\d{4}-\d{2}-\d{2})", changelog, re.M)
    versions, day = [v for v, _ in heads], _run_day(run)
    if version not in versions or not day:
        return False
    at = versions.index(version)
    return at == 0 or heads[at - 1][1] >= (date.fromisoformat(day) - timedelta(days=1)).isoformat()


def check_prompt_version(run: dict[str, Any], content_root: Path) -> None:
    """The run record's `prompt_version` must match the most recent
    `## N.M —` heading in prompts/CHANGELOG.md.

    The safety net for the versioning rule: a prompt edit must ship the banner bump and
    the CHANGELOG entry in the same commit; a mismatch here means one of the
    two was skipped. Severity depends on when the check runs: FAIL while the
    run record is still uncommitted (the normal pre-commit gate — this is
    the moment the mismatch must be fixed); WARN on a record that is already
    committed clean, whose version legitimately trails a changelog that
    moved on after publication."""
    pv = str(run.get("prompt_version") or "").strip()
    if not pv:
        warn("prompt-version", "run record carries no prompt_version "
             "(validate_run_record flags the missing field)")
        return
    badge = pv.lstrip("vV")
    if not CHANGELOG.exists():
        warn("prompt-version", "prompts/CHANGELOG.md not found — cannot cross-check prompt_version")
        return
    m = CHANGELOG_HEAD_RE.search(CHANGELOG.read_text(encoding="utf-8"))
    if not m:
        warn("prompt-version", "no `## N.M —` heading found in prompts/CHANGELOG.md")
        return
    latest = m.group(1)
    if badge == latest:
        ok("prompt-version", f"prompt_version v{badge} matches the CHANGELOG's most recent entry")
        return

    # Mismatch — decide severity from whether this is the pre-commit gate.
    rec_path = content_root / run.get("path", "") if run.get("path") else None
    pre_commit: bool | None = None
    if rec_path is not None:
        try:
            proc = subprocess.run(
                ["git", "status", "--porcelain", "--", str(rec_path)],
                capture_output=True, text=True, cwd=ROOT, timeout=15)
            pre_commit = bool(proc.stdout.strip()) if proc.returncode == 0 else None
        except Exception:
            pre_commit = None
    if pre_commit is None:  # git unavailable / fixture root — fall back to a date heuristic
        pre_commit = str(run.get("date") or "") == datetime.now(timezone.utc).date().isoformat()

    # A trailing version is only a *versioning-rule* defect when this run
    # actually edited a prompt. When it did not, the changelog moved on under
    # it — another fire bumped the banner while this one was mid-pipeline —
    # and recording the version that genuinely executed is the truthful thing
    # to do, not a skipped bump. Added 2026-08-24 after a run stalled ~4.7 h,
    # was overtaken by two later fires, and was handed a FAIL it could only
    # have "fixed" by claiming to have run a prompt version it never read.
    # The test is against origin/main, not HEAD: a run that syncs with main
    # mid-pipeline inherits another fire's prompt edits as local changes, and
    # those must not read as this run's own. If the working tree's prompts are
    # identical to origin/main, this run edited none of them.
    prompt_edited: bool | None = None
    try:
        proc = subprocess.run(
            ["git", "diff", "--name-only", _main_ref(), "--", "prompts", "agents", ".claude/agents"],
            capture_output=True, text=True, cwd=ROOT, timeout=15)
        prompt_edited = bool(proc.stdout.strip()) if proc.returncode == 0 else None
    except Exception:
        prompt_edited = None

    if pre_commit and not _was_newest(badge, run, CHANGELOG.read_text(encoding="utf-8")):
        fail("prompt-version",
             f"run record prompt_version v{badge} was not the newest version when this fire started "
             f"(CHANGELOG latest: v{latest}). Take it from the banner of the prompt this fire read")
    elif pre_commit and prompt_edited is not False:
        fail("prompt-version",
             f"run record prompt_version v{badge} != CHANGELOG latest v{latest} — the prompt "
             f"banner bump and the CHANGELOG entry must ship in the same commit as the prompt "
             f"edit (versioning rule)")
    elif pre_commit:
        warn("prompt-version",
             f"run record prompt_version v{badge} trails CHANGELOG latest v{latest}, and this run "
             f"edited no prompt or agent definition — the changelog moved on under it (an overtaking "
             f"fire bumped the banner mid-pipeline). Recording the version that actually executed is "
             f"correct; the versioning rule is not in play")
    else:
        warn("prompt-version",
             f"run record prompt_version v{badge} trails CHANGELOG latest v{latest} "
             f"(record already committed; the changelog moved on after publication — informational)")


def check_run_counters(run: dict[str, Any], new_entries: list[dict],
                       updated_entries: list[dict]) -> None:
    """The record's self-reported counters must equal what is actually on
    disk: `entries_published` == NEW entry files carrying this run_id,
    `entries_updated` == existing entries carrying an `updates[]` changelog
    record with this run_id, `updated_entry_ids` (required, [] when none)
    == exactly those entry ids, and a non-null
    `deep_dive` must name a deep_dive: true entry from this run. Counter
    drift means the record was written before composition finished (or an
    entry was added/dropped after the record) — the Ops dashboard, the run
    detail page and the rolling-24 h composition report all key on these."""
    run_id = str(run.get("run_id") or "")
    actual_pub = len(new_entries)
    actual_upd_ids = sorted(e["id"] for e in updated_entries)
    actual_upd = len(actual_upd_ids)
    pub = run.get("entries_published")
    upd = run.get("entries_updated")
    if pub == actual_pub:
        ok("run-counters", f"entries_published = {pub} matches {actual_pub} new entry file(s) on disk")
    else:
        fail("run-counters",
             f"entries_published = {pub!r} but {actual_pub} entry file(s) carry run_id "
             f"{run.get('run_id')!r}")
    if upd == actual_upd:
        ok("run-counters",
           f"entries_updated = {upd} matches {actual_upd} entr{'y' if actual_upd == 1 else 'ies'} "
           "carrying a changelog record from this run")
    else:
        fail("run-counters",
             f"entries_updated = {upd!r} but {actual_upd} existing entr{'y' if actual_upd == 1 else 'ies'} "
             f"carry an updates[] record with run_id {run.get('run_id')!r}: {actual_upd_ids[:6]}")
    uei = run.get("updated_entry_ids")
    if uei is None:
        fail("run-counters",
             "updated_entry_ids missing: a run record lists every entry the fire "
             f"appended a changelog record to ([] when none); on disk: {actual_upd_ids[:6]}")
    elif not isinstance(uei, list):
        fail("run-counters", "updated_entry_ids must be a list of entry ids")
    elif sorted(str(i) for i in uei) != actual_upd_ids:
        fail("run-counters",
             f"updated_entry_ids {sorted(str(i) for i in uei)[:6]} != entries carrying a record "
             f"from this run on disk {actual_upd_ids[:6]}")
    else:
        ok("run-counters", f"updated_entry_ids names exactly the {actual_upd} updated entr"
           f"{'y' if actual_upd == 1 else 'ies'} on disk")
    dd = run.get("deep_dive")
    if dd is None:
        ok("run-counters", "deep_dive: null (no deep-dive entry claimed)")
    else:
        match = [e for e in new_entries if e["id"] == dd and e.get("deep_dive") is True]
        if match:
            ok("run-counters", f"deep_dive {dd} resolves to a deep_dive: true entry of this run")
        else:
            fail("run-counters",
                 f"deep_dive = {dd!r} does not resolve to an entry of this run with deep_dive: true")


def check_entry_schema(run_entries: list[dict], taxonomy: dict, registry_keys) -> None:
    """Every entry of the run passes content_model.validate_entry: required
    fields, structural enums, taxonomy vocabulary, folder-date ==
    discovered_at date, priority ⇔ immediate_action, per-CVE records,
    source shape, evidence presence on exploited/immediate-action entries,
    entity-key resolution against the registry, non-empty body."""
    if not run_entries:
        ok("entry-schema", "run published no entries (empty run — record-only is a healthy outcome)")
        return
    n_errs = 0
    for entry in run_entries:
        for e in cm.validate_entry(entry, taxonomy, registry_keys):
            fail("entry-schema", e)
            n_errs += 1
    if not n_errs:
        ok("entry-schema", f"all {len(run_entries)} entr{'y' if len(run_entries) == 1 else 'ies'} pass validate_entry")


def check_entry_run_binding(run: dict[str, Any], new_entries: list[dict],
                            updated_entries: list[dict]) -> None:
    """Every NEW entry's discovered_at — and every UPDATED entry's changelog
    record `at` for this run — must sit inside the run's wall-clock
    envelope: [started − 5 min, completed + 12 h]. The lower slack absorbs
    clock skew between the record and the first verified finding; the upper
    slack allows a long compose/verify tail (the record's `completed` may be
    written before the final publish phase). Outside the envelope → WARN,
    not FAIL: a wrong-but-plausible timestamp is an editorial defect, and
    backdating is already blocked by folder-date == discovered_at."""
    started = cm.parse_ts(run.get("started"))
    completed = cm.parse_ts(run.get("completed"))
    if started is None or completed is None:
        warn("entry-run-binding",
             "run started/completed unparseable — cannot bind entry timestamps to the run window")
        return
    lo = started - timedelta(minutes=5)
    hi = completed + timedelta(hours=12)
    run_id = str(run.get("run_id") or "")
    outside: list[str] = []
    n_ts = 0
    for e in new_entries:
        ts = cm.parse_ts(e.get("discovered_at"))
        if ts is None:
            continue  # entry-schema already fails the unparseable timestamp
        n_ts += 1
        if not (lo <= ts <= hi):
            outside.append(f"{e['id']} discovered_at {e.get('discovered_at')}")
    for e in updated_entries:
        for rec in _entry_update_records(e, run_id):
            ts = cm.parse_ts(rec.get("at"))
            if ts is None:
                continue
            n_ts += 1
            if not (lo <= ts <= hi):
                outside.append(f"{e['id']} updates[].at {rec.get('at')}")
    # A stamp later than the clock is invented, not skewed (the
    # 2026-11-29 fire wrote discovered_at 04:44-04:47 at 04:37). FAIL.
    now = datetime.now(timezone.utc) + timedelta(minutes=2)
    future = [f"{e['id']} discovered_at {e.get('discovered_at')}" for e in new_entries
              if (ts := cm.parse_ts(e.get("discovered_at"))) is not None and ts > now]
    future += [f"{e['id']} updates[].at {rec.get('at')}" for e in updated_entries
               for rec in _entry_update_records(e, run_id)
               if (ts := cm.parse_ts(rec.get("at"))) is not None and ts > now]
    if future:
        fail("entry-future-timestamp",
             f"{len(future)} timestamp(s) later than the clock: " + "; ".join(future[:5])
             + " — stamp from `date -u` at the moment of writing, never an estimate")
    if outside:
        warn("entry-run-binding",
             f"{len(outside)} timestamp(s) outside "
             f"[{lo.strftime('%Y-%m-%dT%H:%M:%SZ')}, {hi.strftime('%Y-%m-%dT%H:%M:%SZ')}]: "
             + "; ".join(outside[:5]))
    else:
        ok("entry-run-binding",
           f"all {n_ts} discovered_at / changelog timestamps inside the run window (−5 min / +12 h slack)")


def _entry_cve_ids(entry: dict) -> set[str]:
    return {str(c.get("id")) for c in (entry.get("cves") or [])
            if isinstance(c, dict) and c.get("id")}


def check_dedup(run: dict[str, Any], new_entries: list[dict],
                all_entries: list[dict],
                registry: dict[str, Any] | None = None) -> None:
    """Cross-run dedup — the mechanical stage-5 of the pipeline's dedup
    ladder (docs/pipeline.md § Dedup across runs). One living entry per
    finding: a candidate that matches covered ground is an `updates[]`
    record on the existing entry, never a second entry. For each NEW entry
    of this run: FAIL when any of its cves[].id appears in ANY other existing
    entry — store-wide, any age — unless that entry's id is listed in the
    new entry's `references[]` (the explicit, reviewable statement that this
    is a distinct finding building on the older one); WARN when one of its
    entity keys appears on an entry from the prior 14 days, longer after a
    pause of the fires (resolving merged_into tombstones) — forcing the update-vs-new decision to be
    deliberate, except where both entries carry their own disjoint CVEs and
    share only `product` entities. Entries this run UPDATED are
    exempt: the record IS the dedup decision."""
    run_id = run.get("run_id")
    run_date_s = str(run.get("date") or "")
    try:
        run_date = date.fromisoformat(run_date_s)
    except ValueError:
        warn("dedup", f"run date {run_date_s!r} unparseable — dedup window skipped")
        return
    days = 14
    started = _parse_iso_utc(run.get("started"))
    if started:
        sys.path.insert(0, str(ROOT / "tools"))
        import cadence  # noqa: PLC0415
        days = cadence.stretch_days(14, started)  # the window the fire's own index covered
    window_start = (run_date - timedelta(days=days)).isoformat()
    new_ids = {e["id"] for e in new_entries}
    others = [e for e in all_entries if e["id"] not in new_ids]
    # By last activity, not folder date: an entry updated inside the window is
    # live coverage whatever day it was first published.
    recent = [e for e in others
              if window_start <= max(e["date"], (cm.entry_activity_ts(e) or "")[:10]) <= run_date_s]
    reg = registry or {}

    cve_hits: list[str] = []
    entity_hits: list[str] = []
    declared: list[str] = []
    for e in new_entries:
        e_cves = _entry_cve_ids(e)
        e_refs = {str(r) for r in (e.get("references") or []) if r}
        if e_cves:
            for p in others:
                overlap = e_cves & _entry_cve_ids(p)
                if not overlap:
                    continue
                if p["id"] in e_refs:
                    declared.append(f"{e['id']} builds on {p['id']} ({sorted(overlap)})")
                    continue
                cve_hits.append(
                    f"{e['id']}: CVE(s) {sorted(overlap)} already covered by {p['id']} — "
                    "append a changelog record to that entry (the delta), or, if this is a "
                    "genuinely distinct finding, declare the older entry in references[]")
        e_ents = {cm.resolve_entity_key(reg, str(k)) for k in (e.get("entities") or []) if k}
        if e_ents:
            for p in recent:
                if p["id"] in e_refs:
                    continue
                ent_overlap = e_ents & {cm.resolve_entity_key(reg, str(k))
                                        for k in (p.get("entities") or []) if k}
                if (ent_overlap and e_cves and _entry_cve_ids(p)
                        and all(str((reg.get(k) or {}).get("kind")) == "product" for k in ent_overlap)):
                    # Two entries with their own,
                    # disjoint CVEs that share only a product (Debian, Ubuntu,
                    # an Apple OS) are distinct findings by their CVEs; the
                    # warning made the fire link an unrelated entry as "Builds on"
                    continue
                if ent_overlap:
                    entity_hits.append(
                        f"{e['id']}: entity {sorted(ent_overlap)} also on {p['id']} — "
                        "confirm the new-entry decision was deliberate (a distinct story, not a "
                        "delta that belongs in that entry's changelog). A deliberate, distinct "
                        "story declares the older entry in references[] (the reviewable record "
                        "of the decision, rendered as a related-entry link), which clears this "
                        "warning; otherwise append a changelog record to it")
    for h in cve_hits:
        fail("dedup", h)
    for h in entity_hits:
        warn("dedup", h)
    if declared:
        ok("dedup", f"{len(declared)} CVE overlap(s) declared via references[]: "
           + "; ".join(declared[:3]))
    if not (cve_hits or entity_hits):
        ok("dedup",
           f"no undeclared CVE overlap with the {len(others)} other entr{'y' if len(others) == 1 else 'ies'} "
           f"in the store; no entity overlap with the {len(recent)} in the {days}-day window")


def check_entry_updates(scope_entries: list[dict], runs_by_id: dict[str, dict],
                        run_id: str | None = None, *, store_mode: bool = False,
                        enforce: bool = False) -> None:
    """The entry lifecycle's changelog (docs/pipeline.md § Entry lifecycle).
    validate_entry already enforces the record shape, the strictly
    increasing `at`, the `updated_at` mirror and the 1:1 pairing with
    `## <Type> — <at>` body sections. This check adds what needs the run
    store: every record's `run_id` must resolve to an existing run record
    (or be the run under check) — FAIL in run scope, WARN store-wide on
    committed history; an entry carries at most ONE record
    per fire (FAIL); `fields` values must be frontmatter keys or "body"
    (WARN)."""
    # A record says what it changed, and a record of the past stays as it is:
    # it may name a field that has left the schema since.
    known_fields = set(cm.ENTRY_DEFAULTS) | set(cm.ENTRY_REQUIRED) | {"body"} | FORMER_ENTRY_FIELDS
    n_records = 0
    n_entries = 0
    problems_fail: list[str] = []
    problems_warn: list[str] = []
    for e in scope_entries:
        recs = [r for r in (e.get("updates") or []) if isinstance(r, dict)]
        if not recs:
            continue
        n_entries += 1
        per_run: dict[str, int] = {}
        for i, rec in enumerate(recs):
            n_records += 1
            rid = str(rec.get("run_id") or "")
            per_run[rid] = per_run.get(rid, 0) + 1
            if rid and rid not in runs_by_id and rid != str(run_id or ""):
                msg = (f"{e['id']}: updates[{i}].run_id {rid!r} does not resolve to a run "
                       "record — every changelog record names the fire that made it")
                (problems_warn if store_mode else problems_fail).append(msg)
            for f in rec.get("fields") or []:
                if str(f) not in known_fields:
                    problems_warn.append(
                        f"{e['id']}: updates[{i}].fields names {f!r}, which is not a "
                        "frontmatter field (or \"body\")")
        if run_id is not None and enforce and per_run.get(str(run_id), 0) > 1:
            problems_fail.append(
                f"{e['id']}: {per_run[str(run_id)]} changelog records from run {run_id} — one "
                "record per fire per entry; fold this fire's changes into a single record")
    for m in problems_fail:
        fail("entry-updates", m)
    for m in problems_warn:
        warn("entry-updates", m)
    if not problems_fail and not problems_warn:
        if n_records:
            ok("entry-updates",
               f"{n_records} changelog record(s) on {n_entries} entr{'y' if n_entries == 1 else 'ies'}: "
               "every run_id resolves, ≤1 record per fire per entry, fields well-formed")
        else:
            ok("entry-updates", "no changelog records in scope")


def check_silent_edits(run: dict[str, Any] | None, run_id: str,
                       entries_by_id: dict[str, dict], content_root: Path) -> None:
    """No silent edits (docs/pipeline.md § Entry lifecycle rule 2): every
    entry file the working tree has modified or added relative to HEAD must
    be a NEW entry of this run (`run_id` == run) or carry an `updates[]`
    record with this run's id; a DELETED entry file FAILs (entries are never
    removed by a run — a wrong entry is corrected through its changelog)
    unless this fire folded it into its survivor (`merged_from`). Skipped gracefully when git is unavailable (fixture roots).
    FAIL, or WARN while the run record is missing."""
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all", "--", "entries/"],
            capture_output=True, text=True, cwd=content_root, timeout=15)
    except Exception:
        proc = None
    if proc is None or proc.returncode != 0:
        ok("silent-edit", "skipped — git status unavailable for the content root")
        return
    report = fail if _judged(run) else warn
    silent: list[str] = []
    deleted: list[str] = []
    n_ok = 0
    for ln in proc.stdout.splitlines():
        if len(ln) < 4:
            continue
        code, rel = ln[:2], ln[3:].strip().strip('"')
        if " -> " in rel:
            rel = rel.split(" -> ", 1)[1]
        if not rel.startswith("entries/") or not rel.endswith(".md") or rel == "entries/README.md":
            continue  # the folder's README is documentation, no entry
        if "D" in code:
            deleted.append(rel)
            continue
        eid = rel[len("entries/"):-len(".md")]
        e = entries_by_id.get(eid)
        if e is None:
            silent.append(f"{rel} (changed on disk but not loadable as an entry)")
            continue
        if str(e.get("run_id") or "") == run_id or _entry_update_records(e, run_id):
            n_ok += 1
            continue
        silent.append(f"{eid} (modified, run_id {e.get('run_id')!r}, no updates[] record for {run_id})")
    # A duplicate folded into the surviving entry for the same finding
    # (tools/fold_entries.py) is the one sanctioned removal: this
    # fire's record on the survivor names it in `merged_from`. The folded id
    # has no page and no redirect: a link to it leads to the living entry.
    folded = {mf for e in entries_by_id.values() for r in _entry_update_records(e, run_id)
              for mf in cm.merged_ids(r)}
    for d in deleted:
        if d[len("entries/"):-len(".md")] in folded:
            n_ok += 1
            continue
        report("silent-edit", f"{d} deleted in the working tree — entries are never removed by a "
               "run except as a duplicate folded into its survivor (this fire's record there names "
               "it in `merged_from`; tools/fold_entries.py); correct a wrong entry through a "
               "`correction` changelog record")
    for m in silent:
        report("silent-edit", f"{m} — every change to a published entry ships as an updates[] "
               "record whose run_id is this fire (type update|correction|improvement) plus a "
               "`## <Type> — <at>` section")
    if not silent and not [d for d in deleted if d[len("entries/"):-len(".md")] not in folded]:
        ok("silent-edit", f"{n_ok} changed entry file(s) in the working tree, every one a new "
           "entry of this run or carrying this run's changelog record")


def check_append_only_records(run_id: str, content_root: Path,
                              report=fail) -> None:
    """Earlier `updates[]` records are append-only — a later fire never edits
    one (hard invariant #19; `docs/pipeline.md` § Entry lifecycle rule 5).

    `silent-edit` above only asks whether a modified entry carries a record
    for THIS run; it never looks at what changed, so a fire that rewrites a
    past record's `summary` while adding a well-formed record of its own
    sails through. That is not hypothetical: the 2026-09-06 audit corrected
    an EPSS figure with a string replacement that also matched the same
    figure inside a 2026-08-19 record's summary, rewriting settled history,
    and every mechanical check passed. Its own verifier caught it on the
    fifth iteration.

    What the changelog exists to be is a record of what the entry said at
    each point in time. Editing a past record does not correct anything: it
    destroys the evidence that the correction was needed.

    The check diffs each modified entry against HEAD and compares the
    `updates[]` arrays: every record whose `run_id` is not this run must be
    byte-identical to its committed form, and records may only be appended,
    never removed or reordered. Revisable in place, and deliberately not
    flagged here: the frontmatter, the main analysis, and the text of
    earlier `## <Type> — <at>` body sections."""
    try:
        proc = subprocess.run(
            ["git", "diff", "--name-only", "HEAD", "--", "entries/"],
            capture_output=True, text=True, cwd=content_root, timeout=15)
    except Exception:
        proc = None
    if proc is None or proc.returncode != 0:
        ok("append-only-records", "skipped — git diff unavailable for the content root")
        return
    paths = [p for p in proc.stdout.split("\n") if p.strip().endswith(".md")]
    problems: list[str] = []
    n_checked = 0
    for rel in paths:
        try:
            show = subprocess.run(["git", "show", f"HEAD:{rel}"],
                                  capture_output=True, text=True,
                                  cwd=content_root, timeout=15)
            if show.returncode != 0:
                continue  # new file at HEAD: nothing to preserve
            before = cm.parse_yaml_subset(cm.split_frontmatter(show.stdout)[0]) or {}
            after = cm.parse_yaml_subset(cm.split_frontmatter(
                (content_root / rel).read_text(encoding="utf-8"))[0]) or {}
        except Exception:
            continue
        old_recs = [r for r in (before.get("updates") or []) if isinstance(r, dict)]
        new_recs = [r for r in (after.get("updates") or []) if isinstance(r, dict)]
        n_checked += 1
        if len(new_recs) < len(old_recs):
            problems.append(f"{rel}: {len(old_recs)} changelog record(s) at HEAD, {len(new_recs)} now "
                            "— records are never removed")
            continue
        for i, old in enumerate(old_recs):
            new = new_recs[i]
            if str(old.get("at") or "") != str(new.get("at") or ""):
                problems.append(f"{rel}: updates[{i}] was {old.get('at')!r} at HEAD and is now "
                                f"{new.get('at')!r} — records are append-only and keep their order")
                continue
            if str(old.get("run_id") or "") == run_id:
                continue  # this fire's own record, still being written
            changed = sorted(k for k in set(old) | set(new) if old.get(k) != new.get(k))
            if changed:
                problems.append(
                    f"{rel}: updates[{i}] (at {old.get('at')}, run {old.get('run_id')}) was modified "
                    f"in {changed} — an earlier fire's record is settled history; correct the "
                    "frontmatter and the analysis instead and let your own record say what was wrong")
    if problems:
        for p in problems:
            report("append-only-records", p)
    else:
        ok("append-only-records",
           f"{n_checked} modified entr{'y' if n_checked == 1 else 'ies'}: every earlier changelog "
           "record byte-identical to its committed form")


def check_run_kind(run: dict[str, Any] | None) -> None:
    """A fire is `intel` or `audit`. The parser still reads the `weekly`
    records of a routine that no longer runs, so this is what stops a new one."""
    if run is None:
        ok("run-kind", "n/a (no run record)")
    elif run.get("kind") not in cm.ACTIVE_RUN_KINDS:
        fail("run-kind", f"run record kind {run.get('kind')!r}: a fire is one of {cm.ACTIVE_RUN_KINDS}")
    else:
        ok("run-kind", str(run.get("kind")))


RETIRED_ENTRY_KEYS = ("horizon", "weekly_section")
# Fields an old changelog record may name in `fields`, because it removed them.
FORMER_ENTRY_FIELDS = frozenset({"update_of"})


def check_retired_keys(new_entries: list[dict]) -> None:
    """No new entry carries a key that left the schema. The parser takes any
    key and nothing reads these two, so without this check one would pass
    without a word."""
    bad = [f"{e['id']}: `{k}` is no field of an entry, drop it"
           for e in new_entries for k in RETIRED_ENTRY_KEYS if k in e]
    for b in bad:
        fail("entry-schema", b)
    if not bad:
        ok("entry-schema", "no new entry carries a retired key")


def report_rolling_composition(run: dict[str, Any], all_entries: list[dict]) -> None:
    """Relevance discipline (docs/pipeline.md § Relevance discipline): entry
    volume follows the strict relevance/actionability gate, NOT a numeric
    target or ceiling. There is intentionally no count that fails or warns
    here — how many entries a window carries is decided entirely by how much
    of its signal clears PD-11, and more runs must not mean more content
    (dedup enforces that, checked separately in check_dedup).

    This function is purely informational: it reports the rolling-24 h
    composition (operational count, deep dives on the run's UTC date,
    criticals in the window) so the operator can see the shape of the window
    at a glance. `priority: critical` and deep-dive rarity are governed by
    their own qualitative bars in the prompt, not by a count here."""
    completed = cm.parse_ts(run.get("completed"))
    if completed is None:
        ok("composition", "run completed timestamp unparseable — composition report skipped")
        return
    lo = completed - timedelta(hours=24)
    window: list[dict] = []
    for e in all_entries:
        ts = cm.parse_ts(e.get("discovered_at"))
        if ts is not None and lo < ts <= completed:
            window.append(e)
    operational = list(window)
    dd_today = [e for e in all_entries
                if e.get("deep_dive") is True and e.get("date") == run.get("date")]
    critical = [e for e in window if e.get("priority") == "critical"]
    ok("composition",
       f"rolling-24h composition (informational, not gated): {len(operational)} operational, "
       f"{len(dd_today)} deep-dive on {run.get('date')}, {len(critical)} critical")

    # Two editorial-discipline rates the verifier's F16 (priority calibration)
    # and F18 (action-item discipline) are asked to judge with no reference
    # point (from the 2026-08-02 audit's recommendation 4 — the cheap,
    # informational half of it). These are OBSERVATIONS, never gates: hard
    # invariant #20 forbids governing entry volume or composition by a number,
    # and nothing here fails, warns or caps anything. The trailing-28d rate is
    # the baseline the current window is reported against, so a drift is
    # visible to the operator without anyone having to recompute it.
    def _rates(rows: list[dict]) -> tuple[int, float, float, float]:
        ops = list(rows)
        if not ops:
            return 0, 0.0, 0.0, 0.0
        highs = sum(1 for e in ops if e.get("priority") == "high")
        acts = [len(e.get("actions") or []) for e in ops]
        return (len(ops), 100.0 * highs / len(ops), sum(acts) / len(ops),
                100.0 * sum(1 for a in acts if a == 0) / len(ops))

    base_lo = completed - timedelta(days=28)
    baseline = [e for e in all_entries
                if (ts := cm.parse_ts(e.get("discovered_at"))) is not None
                and base_lo < ts <= completed]
    n_w, high_w, act_w, empty_w = _rates(window)
    n_b, high_b, act_b, empty_b = _rates(baseline)
    ok("composition",
       f"editorial rates (informational, not gated): 24h high-share {high_w:.0f}% "
       f"(28d {high_b:.0f}%) · actions/operational-entry {act_w:.2f} (28d {act_b:.2f}) · "
       f"entries with no action {empty_w:.0f}% (28d {empty_b:.0f}%) · n={n_w}/{n_b}")


def _scan_iocs(text: str, known_versions: set[str] | None = None, strict: bool = False) -> list[str]:
    """Return IOC findings for one text blob.

    Patterns checked:
      - SHA-256 / SHA-1 / MD5 hashes (32+ contiguous hex chars).
      - Routable IPv4 addresses (excluding RFC 5737 / 1918 / loopback /
        link-local / broadcast). **Skips version-string contexts** —
        product versions like `12.6.1.1` look like IPs but are not IOCs.

    `strict` is for detection code (`check_detection_code`): no version word and
    no neighbouring number excuses an address there, because a rule or a query
    holds no release notes.
    """
    findings: list[str] = []

    # Hash patterns. 32-char MD5 false-positives are real (Git long SHAs are
    # 40, but mid-text 32-char hex strings can show up in vendor advisory
    # IDs); we still flag them, the agent confirms.
    sha256 = re.findall(r"\b[a-fA-F0-9]{64}\b", text)
    sha1 = re.findall(r"(?<![a-fA-F0-9])[a-fA-F0-9]{40}(?![a-fA-F0-9])", text)
    md5 = re.findall(r"(?<![a-fA-F0-9])[a-fA-F0-9]{32}(?![a-fA-F0-9])", text)
    if sha256:
        findings.append(f"SHA-256 hash(es): {sha256[:3]}")
    if sha1:
        findings.append(f"SHA-1 hash(es): {sha1[:3]}")
    if md5:
        findings.append(f"MD5 hash(es): {md5[:3]}")

    # IPv4 — but skip version-string contexts. A "routable IP" surrounded by
    # words like "version", "branch", "patch", "fixed", "EPMM", or appearing
    # inside a `<` / `≥` / `>=` / `/` separator pattern is almost always a
    # version, not an indicator.
    ipv4_re = re.compile(
        r"\b(?:(?:25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])\.){3}(?:25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])\b"
    )

    def _is_doc_or_private(ip: str) -> bool:
        a = [int(x) for x in ip.split(".")]
        if (a[0], a[1], a[2]) in ((192, 0, 2), (198, 51, 100), (203, 0, 113)):
            return True
        if a[0] in (0, 10, 127):
            return True
        if a[0] == 192 and a[1] == 168:
            return True
        if a[0] == 172 and 16 <= a[1] <= 31:
            return True
        if a[0] == 169 and a[1] == 254:
            return True
        if ip == "255.255.255.255":
            return True
        return False

    version_context_re = re.compile(
        r"(?i)\b(version|versions?|patched|fixed|fix|firmware|build|release|"
        r"releases|builds|branch|trains?|prior\s+to|before|earlier\s+than|≥|>=|<=|≤|EPMM|EPMS|EPSS|patch|"
        r"upgrade|update|hotfix)\b"
    )

    flagged: list[str] = []
    for m in ipv4_re.finditer(text):
        ip = m.group(0)
        if _is_doc_or_private(ip):
            continue
        if known_versions and ip in known_versions and not strict:
            continue  # a release the entry's own cves[] affected/fixed names
        # Skip longer dotted-integer identifiers (SNMP/MIB OIDs such as
        # 1.3.6.1.4.1.9.9.96.1.1, and multi-part version strings): a real
        # IPv4 address is exactly four groups, so a match that continues
        # with another `.<digit>` immediately before or after is part of a
        # longer numeric identifier, not an address. Real routable IOCs are
        # four groups bounded by a non-(dot+digit) neighbour and stay flagged.
        before = text[max(0, m.start() - 1):m.start()]
        after = text[m.end():m.end() + 2]
        if before == "." or re.match(r"\.\d", after) or (after[:1] == "+" and not strict):
            continue  # a longer dotted identifier, or a "5.2.3.16+" version floor
        if strict:
            flagged.append(ip)
            continue
        # Look at the surrounding 80-char window for version-string cues.
        start = max(0, m.start() - 80)
        end = min(len(text), m.end() + 80)
        window = text[start:end]
        if version_context_re.search(window):
            continue
        # Inside a Markdown table cell or paren list of versions ('| 12.6.1.1 |',
        # '< 12.6.1.1 / 12.7.0.1', etc.) — skip if the immediate neighbours are
        # other version-like dotted numbers.
        if re.search(r"[\d.]+\s*[/,]\s*$", text[start:m.start()]) \
           or re.search(r"^\s*[/,]\s*[\d.]+", text[m.end():end]):
            continue
        # A list of release numbers ("9.23.1.47 and 9.24.1.26", "7.0.10 to
        # 10.0.2"): another dotted version within a few words either side.
        near_before = text[max(0, m.start() - 30):m.start()]
        near_after = text[m.end():m.end() + 30]
        if re.search(r"\d+\.\d+\.\d+", near_before) or re.search(r"\d+\.\d+\.\d+", near_after):
            continue
        flagged.append(ip)
    if flagged:
        findings.append(f"routable IPv4 address(es): {flagged[:3]}")

    # Defanged indicators: `evil[.]com`, `45.61.136[.]12`, `hxxps://`.
    # Nobody defangs a benign name, so a defanged token is an indicator by the
    # writer's own admission; two live entries carried attacker domains this
    # way past the scan (tooling review 2026-09-29).
    defanged = re.findall(r"\b[\w-]+(?:\[\.\]|\(\.\)|\{\.\}|\[dot\])[\w.\[\]-]+", text, re.IGNORECASE)
    hxxp = re.findall(r"\bhxxps?://\S+", text, re.IGNORECASE)
    if defanged or hxxp:
        findings.append(f"defanged indicator(s): {(defanged + hxxp)[:3]}")
    return findings


def check_no_iocs(run_entries: list[dict]) -> None:
    """Hard invariant: no IOCs. Heuristic scan over each entry's body +
    headline + summary (title is a headline subset in practice but scanned
    via headline). The agent is still the line of defence — this catches
    the easy cases."""
    hit = False
    for e in run_entries:
        parts = [str(e.get(k) or "") for k in ("title", "headline", "summary", "sourcing_note", "body")]
        parts += [str(a) for a in (e.get("actions") or [])]
        ia = e.get("immediate_action")
        if isinstance(ia, dict):
            parts += [str(ia.get("title") or ""), str(ia.get("action") or "")]
        parts += [str(r.get("summary") or "") for r in (e.get("updates") or []) if isinstance(r, dict)]
        parts += [str(r["change"].get("line") or "") for r in (e.get("updates") or [])
                  if isinstance(r, dict) and isinstance(r.get("change"), dict)]
        blob = "\n".join(parts)
        versions = set()
        for c in e.get("cves") or []:
            if isinstance(c, dict):
                for k in ("affected", "fixed"):
                    versions.update(re.findall(r"\d+(?:\.\d+){3}", str(c.get(k) or "")))
                versions.update(v for _, v in _structured_versions(c) if re.fullmatch(r"\d+(?:\.\d+){3}", v))
        findings = _scan_iocs(blob, versions)
        if findings:
            hit = True
            fail("ioc-scan", f"{e['id']}: " + "; ".join(findings)
                 + " — confirm none are IOCs before publishing")
    if not hit:
        ok("ioc-scan",
           "no obvious IOC patterns detected (version-string false positives skipped)")


# --- Detection code (docs/adr/0083) -----------------------------------------
# The prompt version that made the Detection part a list of `<Class>: <sign>`
# items. Entries first published by a fire of this version or later are held to
# the form. An older entry is never asked for it, also when a later fire updates it.
DETECTION_ITEMS_FROM = (4, 171)
# The formats every deployment reads. An instance adds its own in `detection.formats`
# of config/org-profile.yaml. Only `sigma` has a structure the gate can check.
SHIPPED_CODE_FORMATS = ("sigma", "commands")
_CODE_URL_RE = re.compile(r"\b(?:https?|hxxps?|ftp)://[^\s'\"<>]+", re.I)
# A host-shaped literal: labels joined by dots that end in two letters or more,
# in any case, also behind a dot, a wildcard or a quote. No list of top level
# domains: a pattern cannot tell a provider's service name from an attacker's
# domain, so both are refused and the item's prose names the service.
_CODE_HOST_RE = re.compile(r"(?<![A-Za-z0-9_$])(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+([a-z]{2,24})(?![A-Za-z0-9_-])", re.I)
# The one list of what ends a system file and no domain: none of these is a top
# level domain. An ending that is both (`com`, `sh`, `py`, `pl`, `so`, `zip`, `app`)
# stays out, and such a file passes as a path component, behind its separator.
_CODE_FILE_ENDINGS = frozenset("exe dll sys log conf cfg ini json xml yaml yml txt evtx php asp aspx jsp jar war bat cmd "
                               "vbs hta lnk msi dmp tmp plist service html htm".split())
_CODE_IPV6_RE = re.compile(r"(?<![0-9A-Za-z:.])[0-9a-f]{0,4}(?::[0-9a-f]{0,4}){2,7}(?![0-9A-Za-z:])", re.I)
_CODE_IPV6_OWN = ("::/128", "::1/128", "fe80::/10", "fc00::/7", "2001:db8::/32")   # unspecified, loopback, link-local, local, documentation
# The first three parts of an IPv4 address with the dot that follows, as a rule
# matches a prefix (`startswith: '185.220.101.'`).
_CODE_IPV4_PREFIX_RE = re.compile(r"(?<![\w.])((?:25[0-5]|2[0-4]\d|1?\d?\d)\.(?:25[0-5]|2[0-4]\d|1?\d?\d)\.(?:25[0-5]|2[0-4]\d|1?\d?\d))\.(?![\w.])")
# What the site build stops or warns on, by the name of its row in `table()` of
# site/build_stops.py, with the words of the refusal and what to write instead.
# The gate runs each row's own test (`hits`) and never a copy of a pattern.
# `tools/test_check_run.py` fails when the table has a row without words here
# or without a case that the gate refuses.
_BUILD_STOPS = {
    "placeholder": ("the word `CODE` with a number as a word of its own (`CODE0`, `$CODE1`) or a NUL byte, the shape of a "
                    "renderer placeholder", "match on another part of the text, or say it in the sign"),
    "refresh": ("`http-equiv=refresh` without a quote, which reads as a page that sends the reader on",
                "quote the value as the page writes it (`http-equiv=\"refresh\"`), or say it in the sign"),
    "em-dash": ("an em dash (U+2014)", "write a hyphen, a comma or a colon"),
    "tracking-parameter": ("a tracking parameter (`utm_…=`), on which the build warns",
                           "take the parameter out, or say it in the sign"),
    "key": ("a string in the shape of a key", "describe the value in words (`<token>`), never a sample of one"),
    "feed-emphasis": ("two asterisks that reach the feeds as written (`**`)",
                      "close the pair inside one paragraph, write a glob or a power in an inline code span, and keep "
                      "`title` free of emphasis"),
    "feed-link": ("a Markdown link that reaches the feeds as written",
                  "write it as `[text](https://…)` on one line with no space in the address, and keep links out of "
                  "`title`, `headline`, `summary` and the summary of a changelog record"),
}
# The build takes this out of prose when it loads an entry, so only code is held to it.
_BUILD_STOPS_CODE_ONLY = frozenset({"em-dash"})
_SITE_BUILD: list = []
_SIGMA_CONDITION_WORDS = frozenset({"and", "or", "not", "of", "them", "all"})
_BUILD_KEY_SCAN: list = []
_INLINE_SPAN_RE = re.compile(r"`([^`\n]+)`")


def _site_stops():
    """site/build_stops.py, the table of what the site build stops on. It imports nothing of the site."""
    if str(SITE_DIR) not in sys.path:
        sys.path.insert(0, str(SITE_DIR))
    import build_stops  # noqa: PLC0415
    return build_stops



def _key_shapes(text: str) -> list[str]:
    """The key-shaped strings of `text` by the site build's own function
    (site/text_guard.py, which the build imports it from). Loaded when a text
    is first scanned. A module that does not load clears nothing."""
    if not _BUILD_KEY_SCAN:
        try:
            if str(SITE_DIR) not in sys.path:
                sys.path.insert(0, str(SITE_DIR))
            import text_guard as build  # noqa: PLC0415  (site/text_guard.py holds the build's two functions, without the build)
            _BUILD_KEY_SCAN.extend((build.scan_for_secrets, build._strip_controls))
        except Exception as exc:  # noqa: BLE001
            why = f"the key scan of site/build.py did not load ({type(exc).__name__}), so no block is cleared"
            _BUILD_KEY_SCAN.extend((lambda _text: [(why, "")], lambda text: text))
    return [label for label, _ in _BUILD_KEY_SCAN[0](text)]


def _as_loaded(text: str) -> str:
    """`text` as the site build holds it once it has loaded the entry: without
    the control characters and the direction overrides that `_strip_controls`
    of site/build.py removes. The build's own function, through the import the
    key scan makes."""
    if not _BUILD_KEY_SCAN:
        _key_shapes("")
    return _BUILD_KEY_SCAN[1](text)


def _unseen(text: str, code: bool = False) -> list[str]:
    """The characters of `text` that a reader cannot see, each finding with what
    to do. In any text: what the site removes at load (`_as_loaded`), so the
    page would show another text than the one written and verified. In code
    (`code`) also every other control and format character (zero width, a mark
    of direction, a soft hyphen) and the two line separators: a reader copies a
    block. Tab and line break stay."""
    if text.isascii() and not any(ch < " " and ch not in "\t\n\r" or ch == "\x7f" for ch in text):
        return []
    import unicodedata  # noqa: PLC0415
    removed = {ch for ch in set(text) if _as_loaded(ch) != ch}
    hidden = {ch for ch in set(text) - removed if ch not in "\t\n\r"
              and unicodedata.category(ch) in ("Cc", "Cf", "Zl", "Zp", "Cs")} if code else set()

    def names(chars: set[str]) -> str:
        return ", ".join(f"U+{ord(ch):04X}" + (f" {unicodedata.name(ch).lower()}" if unicodedata.name(ch, "") else " control character")
                         for ch in sorted(chars)[:4]) + (f" and {len(chars) - 4} more" if len(chars) > 4 else "")

    out = []
    if removed:
        out.append(f"character(s) the site removes when it loads the entry ({names(removed)}): take them out. A reader "
                   "cannot see them, and the page would not show the text as it was written and verified")
    if hidden:
        out.append(f"character(s) a reader cannot see ({names(hidden)}): take them out. A reader copies the block, and "
                   "they go with it")
    return out


def sigma_defects(text: str) -> list[str]:
    """What the structure of a Sigma rule lacks, read with the YAML parser the
    gate has: one mapping with `title`, `logsource` and `detection`, and a
    `condition` that names only selections the rule defines. Nobody runs the
    rule: this says that it is whole, never that it finds anything."""
    try:
        doc = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        return [f"it is no YAML a parser reads ({' '.join(str(exc).split())[:140]}): quote a value with a "
                "backslash or a colon in single quotes"]
    if not isinstance(doc, dict):
        return ["it is not one mapping of keys: a rule opens with `title:`"]
    out = []
    if not (isinstance(doc.get("title"), str) and doc["title"].strip()):
        out.append("`title` is missing: one line that says what the rule finds")
    source = doc.get("logsource")
    if not (isinstance(source, dict) and any(source.get(k) for k in ("category", "product", "service"))):
        out.append("`logsource` names no `category`, `product` or `service`: say where the events come from")
    found = doc.get("detection")
    if not isinstance(found, dict) or "condition" not in found or len(found) < 2:
        return out + ["`detection` needs at least one selection and a `condition` that names it"]
    names = [str(k) for k in found if k not in ("condition", "timeframe")]
    if not names:
        return out + ["`detection` needs at least one selection and a `condition` that names it"]
    out += [f"the selection `{k}` is empty: give it the fields and values that must match"
            for k in names if found[k] in (None, "", [], {})]
    conditions = found["condition"] if isinstance(found["condition"], list) else [found["condition"]]
    for cond in conditions:
        if not isinstance(cond, str) or not cond.strip():
            out.append("`condition` is empty: name the selections that must match")
        elif "|" in cond:
            out.append("`condition` holds an aggregation after `|`, which the standard withdrew: state the "
                       "threshold in the sign of the item")
        else:
            import fnmatch  # noqa: PLC0415
            words = re.findall(r"[^\s()]+", cond)
            if all(w.lower() in _SIGMA_CONDITION_WORDS - {"them"} or w.isdigit() for w in words):
                out.append(f"`condition` reads `{cond.strip()}` and names no selection: name the selections that must match")
            for word in words:
                if word.lower() in _SIGMA_CONDITION_WORDS or word.isdigit():
                    continue
                if not any(fnmatch.fnmatchcase(k, word) for k in names):
                    out.append(f"`condition` names `{word}`, which `detection` does not define "
                               f"(it defines {', '.join(names)}): name a selection of the rule")
    return out


def _code_indicators(text: str) -> list[str]:
    """What a block of detection code may not hold. Stricter than the scan of
    prose: a rule or a query describes behaviour, so a host name, an address or
    a link in it is an indicator until the code is rewritten without it."""
    import ipaddress  # noqa: PLC0415
    urls = _CODE_URL_RE.findall(text)
    # a dot escaped for a regex is a dot: `185\.220\.101\.7`, `cdn-telemetry\.example`
    plain = re.sub(r"\\+\.", ".", _CODE_URL_RE.sub(" ", text))
    out = _scan_iocs(plain, strict=True)
    if urls:
        out.append(f"link(s): {urls[:3]}")
    prefixes = [m.group(0) for m in _CODE_IPV4_PREFIX_RE.finditer(plain)
                if not _scan_iocs(m.group(1) + ".1", strict=True) == []]
    if prefixes:
        out.append(f"the start of a routable IPv4 address: {prefixes[:3]}")
    own = [ipaddress.ip_network(n) for n in _CODE_IPV6_OWN]
    v6 = []
    for m in _CODE_IPV6_RE.finditer(plain):
        if len(re.findall(r"[0-9a-f]+", m.group(0), re.I)) < 2:
            continue   # `::`, and the `::Add` of a method call
        try:
            addr = ipaddress.IPv6Address(m.group(0))
        except ValueError:
            continue   # a time of day, a hardware address
        if not any(addr in n for n in own):
            v6.append(m.group(0))
    if v6:
        out.append(f"routable IPv6 address(es): {v6[:3]}")
    hosts = []
    for m in _CODE_HOST_RE.finditer(plain):
        if m.group(1).lower() in _CODE_FILE_ENDINGS:
            continue   # a system file by its ending
        before, twice = plain[max(m.start() - 1, 0):m.start()], plain[max(m.start() - 2, 0):m.start()]
        if before in ("/", "\\") and twice not in ("//", "\\\\"):
            continue   # one component of a path. `\\host\share` and `//host` are none
        if before == "[" and plain[m.end():m.end() + 1] == "]":
            continue   # a type name in square brackets
        hosts.append(m.group(0))
    if hosts:
        out.append(f"host-shaped name(s): {hosts[:3]} (a domain, a service name, or a dotted type or field name that "
                   "reads like one: match on a part without the dot, or name it in the sign and keep the code free of it)")
    return out


def _build_stops(text: str, dash: bool = True) -> list[str]:
    """What in `text` stops the site build, or makes it warn, each with what to
    write instead. The tests are the build's own: every row of `table()` in
    site/build_stops.py that reads a written file, asked of each form in which
    the build writes the text of an entry. A page holds it escaped, a data file
    as a JSON string (where a letter outside ASCII is an escape), the Markdown
    twin as it stands. A tracking parameter is refused behind `&` too, where
    the escaped page hides it from the build. `dash` is False for prose: the
    build takes the em dash out of it and spares it in an inline code span.
    The two rows that read the content of a feed need the rendered entry
    (`_feed_warnings`).

    The build scans what it loaded, and loading removes control characters and
    direction overrides (`_as_loaded`). So the text is read twice, as written
    and as loaded: a pattern with such a character inside it is found too."""
    import html  # noqa: PLC0415
    loaded = _as_loaded(text)
    forms = (text, loaded) if loaded != text else (text,)

    def written(form: str, reads: str) -> tuple[str, ...]:
        escaped = html.escape(form)
        return (escaped,) if reads == "page" else (escaped, form) if reads == "page-or-feed" else (form, escaped, json.dumps(form))

    out = []
    for row in _site_stops().table():
        if row.reads == "feed-content" or (row.name in _BUILD_STOPS_CODE_ONLY and not dash):
            continue
        words, fix = _BUILD_STOPS.get(row.name, (f"what the row `{row.name}` of site/build_stops.py looks for",
                                                 "take it out, or say it in words"))
        if row.name == "key":   # the row's own function, asked for the name of the shape too
            keys = sorted({k for form in forms for w in written(form, row.reads) for k in _key_shapes(w)})
            if keys:
                out.append(f"{words} ({', '.join(keys)}): {fix}")
        elif any(row.hits(w) for form in forms for w in written(form, row.reads)):
            out.append(f"{words}: {fix}")
    return out


def _feed_warnings(entry: dict) -> list[str]:
    """What in the feed items of one entry makes the site build warn, each with
    what to write instead: the rows of site/build_stops.py that read the
    content of a feed (`**` left as written, a link left as written), asked by
    the build's own `entry_feed_warnings`, which renders the items as the build
    writes them. It needs the whole build (about 0.7 s, once), so the gate asks
    it for the entries of a run only. A build that does not load, or that
    cannot render the entry, clears nothing."""
    if not _SITE_BUILD:
        try:
            if str(SITE_DIR) not in sys.path:
                sys.path.insert(0, str(SITE_DIR))
            import build  # noqa: PLC0415
            _SITE_BUILD.append(build.entry_feed_warnings)
        except Exception as exc:  # noqa: BLE001
            _SITE_BUILD.append(exc)
    if isinstance(_SITE_BUILD[0], Exception):
        return [f"feed items the gate could not check: site/build.py did not load ({type(_SITE_BUILD[0]).__name__}). "
                "Run `python3 site/test_build.py` and repair the build first"]
    try:
        rows = list(_SITE_BUILD[0](entry))
    except Exception as exc:  # noqa: BLE001
        return [f"feed items the build cannot render ({type(exc).__name__}: {str(exc)[:80]}): the site build would fail on "
                "this entry too. Check its frontmatter against docs/pipeline.md"]
    return [": ".join(_BUILD_STOPS.get(row, (f"what the row `{row}` of site/build_stops.py looks for", "write it so "
                                                  "that the feed shows no Markdown mark"))) for row in rows]


def _ticket_lines(body: str) -> list[str]:
    """The labelled lines of a body that the ticket text of its page may carry
    as they are, by both readers of labels: the gate's (`word_budget.labelled`,
    a label that opens a paragraph) and the site's (`reader_view.labelled_runs`,
    which also takes a label inside a paragraph and a variant of its words),
    and the takeaway of a changelog section, which the site lifts when the
    main analysis has none."""
    import word_budget as wb  # noqa: PLC0415
    if str(SITE_DIR) not in sys.path:
        sys.path.insert(0, str(SITE_DIR))
    import reader_view  # noqa: PLC0415
    main, sections = cm.split_update_sections(body)
    return ([text for _, text in wb.labelled(main)] + [run["md"] for run in reader_view.labelled_runs(main)[1]]
            + [run["md"] for sec in sections for run in reader_view.labelled_runs(sec.get("body") or "")[1]
               if run["kind"] == "takeaway"])


def _strings(value: Any, name: str):
    """(where, text) for every text inside a frontmatter value."""
    if isinstance(value, str):
        yield name, value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from _strings(v, f"{name}.{k}")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from _strings(v, f"{name}[{i}]")


def check_detection_code(scope_entries: list[dict], profile: dict[str, Any] | None = None, feeds: bool = False) -> None:
    """Detection code stands in one place and says what it is (docs/adr/0083).
    Wherever a fence appears, in a fire's entries and in the whole store: it
    hangs on an item of the `**Detection:**` list of the main analysis, with no
    empty line before or inside it, one block per item. Its fence line reads
    `<format> derived` or `<format> source license=<id>`, the format one this
    deployment reads, and a block taken over has the citation of its source on
    its item. No block holds an indicator or a link. No block, and no other
    text of an entry in scope, holds what the site build stops or warns on
    (`_build_stops`): a fire that passed the gate never breaks the site. No
    text holds a character the site removes at load, and no block one a reader
    cannot see (`_unseen`). With `feeds` (the entries of a run) no entry holds
    what makes the build warn in a feed (`_feed_warnings`). A `sigma` block has
    the structure of a rule
    (`sigma_defects`), which is why the site may call it structure checked.
    All FAIL: each is fixed in the entry in a minute. `profile` is the loaded
    org profile, or None to load it when a block names a format that is not shipped."""
    import word_budget as wb
    blocks = bad = 0
    loaded: list = [profile] if profile is not None else []

    def formats() -> set[str]:
        if not loaded:
            loaded.append(_load_org_profile() or {})
        own = (loaded[0].get("detection") or {}).get("formats") or []
        return set(SHIPPED_CODE_FORMATS) | {str(f).lower() for f in own}

    for e in scope_entries:
        eid, body = e["id"], str(e.get("body") or "")
        # every text of the frontmatter, whatever its key: a fence in a quote or a version field is one too
        fields = [(name, text) for k, v in e.items() if k != "body" and not str(k).startswith("_")
                  for name, text in _strings(v, str(k))]
        problems = [f"{name} holds a code fence: code stands only under an item of the `**Detection:**` list in the "
                    "body. Say it in words here" for name, text in fields
                    if "```" in text or re.search(r"^[ \t]*~~~", text, re.M)]
        # Prose and an inline code span reach the same files of the site as a block does. The build takes
        # the em dash out of prose and spares it in code, but the ticket text of the page carries the
        # labelled lines as they are, so there an em dash in a span stops the build.
        prose = [("the body outside its code blocks", wb.strip_code(body))] + fields
        problems += [f"{name} holds {found}. The site build stops or warns on it"
                     for name, text in prose for found in _build_stops(text, dash=False)]
        problems += [f"{name} holds {found}" for name, text in prose for found in _unseen(text)]
        dash = _site_stops().EM_DASH
        if dash in body and any(dash in span for text in _ticket_lines(body)
                                for span in _INLINE_SPAN_RE.findall(wb.strip_code(text))):
            problems.append("an inline code span of a labelled line holds " + ": ".join(_BUILD_STOPS["em-dash"])
                            + ". The site build stops on it, since the ticket text of the page carries the line as it is")
        if feeds:   # the entries of a run: what makes the build warn in a feed may not be published
            problems += [f"the entry holds {found}. The site build warns on it" for found in _feed_warnings(e)]
        if "```" not in body and not re.search(r"^[ \t]*~~~", body, re.M) and not problems:
            continue
        whole, sections = cm.split_update_sections(body)
        if re.search(r"^[ \t]*~~~", body, re.M):
            problems.append("the body holds a `~~~` fence: write code under its Detection item between lines of "
                            "three backticks")
        problems += [f"the section of {sec['at']} holds code: a changelog section says what was added and from "
                     "which page, and the code stands under its item of the `**Detection:**` list in the main analysis"
                     for sec in sections if wb.fences(sec["body"])]
        problems += wb.detection_defects(whole)
        cited = {str(src.get("url")) for src in e.get("sources") or [] if isinstance(src, dict)}
        for item in wb.detection_items(whole):
            code = item["code"]
            if code is None:
                continue
            blocks += 1
            fmt, text = code["format"], code["text"]
            name = f"the {fmt or 'code'} block under \"{item['sign'][:50]}\""
            # the whole block as the site writes it, the tags and the cited pages of a rule included
            problems += [f"{name} holds {found}. The site build stops or warns on it"
                         for found in _build_stops(f"{fmt} {code['origin']} {code['license'] or ''}\n{text}")]
            problems += [f"{name} holds {found}" for found in _unseen(text, code=True)]
            if fmt not in formats():
                problems.append(f"{name}: `{fmt}` is no format this deployment reads ({', '.join(sorted(formats()))}). "
                                "Write the item as prose, or as `sigma` or `commands` where the sources support it. An "
                                "organization names its own formats in `detection.formats` of config/org-profile.yaml")
            if not _CITE_LINK_RE.search(item["sign"]):
                problems.append(f"{name} hangs on an item without a citation: close the item with the citation of "
                                "the page the code " + ("comes from" if code["origin"] == "source" else
                                                        "rests on. A citation of another item does not cover it"))
            if fmt == "sigma":
                problems += [f"{name}: {d}" for d in sigma_defects(text)]
                try:
                    refs = (yaml.safe_load(text) or {}).get("references") or []
                except (yaml.YAMLError, AttributeError):
                    refs = []
                for tag in re.findall(r"(?m)^[ \t]*-[ \t]+['\"]?((?:attack|cve|car|detection|tlp|stp)\.[a-z0-9_.-]+)['\"]?[ \t]*$", text):
                    text = text.replace(tag, " ")   # a tag of the rule format (`attack.execution`), no host
                for ref in refs if isinstance(refs, list) else [refs]:
                    if str(ref) in cited:
                        text = text.replace(str(ref), " ")
                    else:
                        problems.append(f"{name}: `references` names {str(ref)[:80]!r}, which is none of the entry's "
                                        "`sources[].url`: cite the page in the entry, or take the line out")
            problems += [f"{name} holds {found}: code describes behaviour and carries no indicator, no link and no "
                         "name an attacker chose. Take it out, or keep the item as prose"
                         for found in _code_indicators(text)]
        bad += len(problems)
        for msg in problems:
            fail("detection-code", f"{eid}: {msg}")
    if not bad:
        ok("detection-code", (f"{blocks} code block(s), each under its Detection item, in a known format and free "
                              "of indicators") if blocks else "no entry in scope carries detection code")


def check_blocked_sources(run_entries: list[dict], runs_by_id: dict[str, dict] | None = None) -> None:
    """Hard FAIL when any entry's sources[].url matches a known-bad pattern:
    NVD/MITRE/cve.org per-CVE pages (always derived, never the disclosing
    party) or generic landing / category / index URLs that point at
    navigation, not content.

    **The body's inline links are scanned too.** PD-2 requires the
    frontmatter `sources[]` list and the body's inline links to agree, so a
    URL pattern that is never acceptable in one is never acceptable in the
    other. Scanning only the frontmatter let a blocked URL survive in the
    prose that actually carries the claim: the 2026-09-20 audit removed three
    NVD REST endpoints from one entry's `sources[]`, the gate went green, and
    all three were still cited inline in the analysis, attributed to a
    publisher the entry no longer listed. That run's own Phase 5.7 verifier
    caught what the gate had just passed.

    **The CVE record may be cited for fix data**, under the conditions of
    `cve_record_defect`, in an entry first published by a run from
    ARCH_REVIEW_FROM on (`runs_by_id` says which). The body may cite it when
    `sources[]` holds the row."""
    blocked: list[str] = []
    for e in run_entries:
        first = _prompt_version_tuple(((runs_by_id or {}).get(str(e.get("run_id"))) or {}).get("prompt_version"))
        may_cite = first is not None and first >= ARCH_REVIEW_FROM
        records = {str(s.get("url")): cve_record_defect(e, s) for s in e.get("sources") or []
                   if may_cite and isinstance(s, dict) and _is_cve_record(s.get("url"))}
        srcs: list = [s for s in (e.get("sources") or []) if isinstance(s, dict)]
        srcs += [{"url": u, "inline": True}
                 for u in _BODY_LINK_RE.findall(e.get("body") or "")]
        for src in srcs:
            if not isinstance(src, dict):
                continue
            url = src.get("url", "") or ""
            where = "in the body" if src.get("inline") else "in sources[]"
            if _is_cve_record(url):
                why = records.get(url) if url in records else _cve_record_form_defect(url) or "it is not in sources[]"
                if not may_cite:
                    blocked.append(f"{e['id']} cites {url} {where} \u2014 {CVE_RECORD_REFUSED}")
                elif why:
                    blocked.append(f"{e['id']} cites {url} {where} \u2014 the CVE record may be cited for a fixed version "
                                   f"or a workaround only, and {why}")
                continue
            host, path = _host_path(url)
            matched = False
            for h_frag, p_re, reason in BLOCKED_SOURCE_PATTERNS:
                if h_frag in host and re.search(p_re, path):
                    blocked.append(f"{e['id']} cites {url} {where} — {reason}")
                    matched = True
                    break
            if matched:
                continue
            for h_frag, p_re, reason in BLOCKED_LANDING_PATTERNS:
                if h_frag in host and re.search(p_re, path):
                    blocked.append(f"{e['id']} cites {url} {where} — {reason}")
                    break
    if blocked:
        for b in blocked:
            fail("blocked-source", b)
    else:
        ok("blocked-source", "no source URL matches a known-bad pattern (NVD / landing / index)")


# The record APIs behind two human record pages. A fire READS
# an EUVD or MSRC record through its API (the bridge does), but a reader who
# clicks the citation gets raw JSON. The human pages are JS shells a plain GET
# cannot read, which is why fires cited the API (121 store citations by
# 2026-12-03, one on the newest day). `fetch_source.py extract <page>` now
# serves both pages from the API and caches the text under the page URL, so
# the human page is the citation and the quote check reads it.
RECORD_API_CITATIONS: list[tuple[re.Pattern, str]] = [
    (re.compile(r"^https?://euvdservices\.enisa\.europa\.eu/api/enisaid\?id=(EUVD-\d{4}-\d+)", re.I),
     "https://euvd.enisa.europa.eu/vulnerability/{0}"),
    (re.compile(r"^https?://euvdservices\.enisa\.europa\.eu/api/", re.I),
     "https://euvd.enisa.europa.eu/vulnerability/<EUVD id>"),
    (re.compile(r"^https?://api\.msrc\.microsoft\.com/sug/v2\.0/[a-z-]+/vulnerability/(CVE-\d{4}-\d+)", re.I),
     "https://msrc.microsoft.com/update-guide/vulnerability/{0}"),
    (re.compile(r"^https?://api\.msrc\.microsoft\.com/", re.I),
     "https://msrc.microsoft.com/update-guide/vulnerability/<CVE>"),
]


def record_api_page(url: str) -> str | None:
    """The human record page a record-API URL stands in for, or None."""
    for rx, page in RECORD_API_CITATIONS:
        m = rx.match(url or "")
        if m:
            return page.format(*m.groups())
    return None


# Store-wide, the check covers entries discovered from this date: the 121
# older API citations are past content the audit is not asked to churn, and
# the newest one (the TeamCity entry of the 23:29Z fire, before `extract` read
# the page) goes to the next audit's warning sweep.
RECORD_API_SINCE = "2026-12-02"


def check_record_api_citations(new_entries: list[dict], *, store_mode: bool = False,
                               earlier_entries: list[dict] | None = None) -> None:
    """WARN when an entry cites the EUVD or MSRC record API (in `sources[]`
    or inline) instead of the human record page. In run scope, the fire's new
    entries and every earlier entry discovered since RECORD_API_SINCE
    (`earlier_entries`): those few can be fixed by the next fire through one
    internal improvement record, so the warning does not wait for the weekly
    audit. Older API citations are past content and stay. In store mode
    (`--all`), every entry discovered since RECORD_API_SINCE."""
    if store_mode:
        new_entries = [e for e in new_entries
                       if str(e.get("discovered_at") or "")[:10] >= RECORD_API_SINCE]
    own = {e["id"] for e in new_entries}
    earlier = [e for e in (earlier_entries or [])
               if e["id"] not in own and str(e.get("discovered_at") or "")[:10] >= RECORD_API_SINCE]
    hits: list[str] = []
    for e in list(new_entries) + earlier:
        urls = [s.get("url", "") for s in (e.get("sources") or []) if isinstance(s, dict)]
        urls += _BODY_LINK_RE.findall(e.get("body") or "")
        for url in dict.fromkeys(urls):
            page = record_api_page(url)
            if page:
                how = ("" if e["id"] in own or store_mode else
                       ": an earlier fire's entry, so swap it through one internal improvement record "
                       f"(`entry_record.py add {e['id']} improvement --run-id <run-id> --fields "
                       "sources,body --summary-file F --internal`)")
                hits.append(f"{e['id']} cites the record API {url}: cite {page} "
                            f"(`fetch_source.py extract` reads that page from the API){how}")
    if hits:
        for h in hits:
            warn("record-api-citation", h)
    else:
        ok("record-api-citation", f"no {'new entry or ' if not store_mode else ''}entry discovered since "
           f"{RECORD_API_SINCE} cites the EUVD or MSRC record API")



CVSS_FORMAT_SINCE = "2026-12-03"
_CVSS_VALUE_RE = re.compile(r"\d{1,2}\.\d")


def cvss_format_defect(value: object) -> str | None:
    """Why a cves[].cvss value is not the contract's form (a quoted base
    score such as "9.8", or null), else None."""
    if value is None:
        return None
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return f"{value!r} is a YAML number: quote it (\"{float(value):.1f}\")"
    text = str(value)
    if _CVSS_VALUE_RE.fullmatch(text) and float(text) <= 10:
        return None
    if text.strip().lower() in ("n/a", "na", "", "none", "unknown"):
        return f"{text!r} is not a score: null when no record scores the CVE"
    lead = re.match(r"\s*(\d{1,2}\.\d)(?!\d)", text)
    if lead and float(lead.group(1)) <= 10:
        return (f"{text!r} carries a note: the field holds \"{lead.group(1)}\" alone, the version goes in "
                "`cvss_version`, the scorer or a second score in the body where they are cited")
    return (f"{text!r} is not a CVSS base score: null, with a vendor rating "
            "stated in the body where it is cited")


CVSS_VERSIONS = ("4.0", "3.1", "3.0", "2.0")
_NO_CVSS_VERSION = ("a score without its CVSS version: add `cvss_version` beside `cvss` (\"3.1\", \"4.0\"), as the cited "
                    "page or the vector of the CVE record gives it (`CVSS:3.1/...`, `fetch_source.py cve-record <CVE>`)")


def cvss_version_defect(row: dict) -> str | None:
    """Why a cves[] row does not say which CVSS version scored it, else None.
    `cvss` stays a bare number: every consumer reads the leading decimal, so
    "4.0/9.3" would be read as 4.0."""
    value, score = row.get("cvss_version"), row.get("cvss")
    if value is None:
        if score is None:
            return None
        return _NO_CVSS_VERSION
    if value in CVSS_VERSIONS:
        return None if score is not None else (
            f"`cvss_version` {value!r} stands without a score: drop it, or add the score it belongs to")
    return (f"`cvss_version` {value!r} is none of {', '.join(CVSS_VERSIONS)}: write the version alone, as a quoted "
            "string (\"3.1\")")


def check_cvss_version(new_entries: list[dict], *, enforce: bool) -> None:
    """WARN when a scored CVE row of the fire's own new entries does not say
    which CVSS version its score is on. A 9.3 on 4.0 and a 9.3 on 3.1
    are different statements. Older entries say it in prose and stay so."""
    if not enforce:
        ok("cvss-version", "run predates the cvss_version key (informational)")
        return
    by_defect: dict[tuple[str, str], list[str]] = {}
    for e in new_entries:
        for c in e.get("cves") or []:
            why = cvss_version_defect(c) if isinstance(c, dict) else None
            if why:
                by_defect.setdefault((e["id"], why), []).append(str(c.get("id") or "?"))
    hits = [f"{eid} {', '.join(ids)}: {why}" for (eid, why), ids in by_defect.items()]  # one line per entry
    for h in hits:
        warn("cvss-version", h)
    if not hits:
        ok("cvss-version", "every score in a new entry names its CVSS version")


# The prompt version that gave a cves[] row its versions as data
# (`affected_ranges`, `fixed_versions`, `ranges_complete`). An entry first
# published by a fire of this version or later says `ranges_complete` on every
# row, a row that a later update adds too. An older entry is never asked for the
# keys and never gets them: nothing is backfilled. `entry_record.RANGES_SINCE` is
# the same number, held in step by a test. The shape of the keys is
# `content_model.range_defects`, wherever they are.
STRUCTURED_VERSIONS_FROM = (4, 172)

_VERSION_KEYS_RE = re.compile(r"^[\s-]*(?:affected_ranges|fixed_versions)\s*:", re.M)


def unquoted_versions(front: str) -> list[str]:
    """The structured versions of a frontmatter that stand without quotes and
    that a YAML reader takes as something else than text: `2024-06-01` as a
    date, `1:2` as 62, `0x10` as 16. This repo's own parser keeps them as text
    (a bare `42.10`, which it reads as a number too, fails the shape check), but
    the store is read by other parsers, and a version must be the same string
    in each of them."""
    if not front or not _VERSION_KEYS_RE.search(front):
        return []
    try:
        strict, ours = yaml.safe_load(front), cm.parse_yaml_subset(front)
    except Exception:  # noqa: BLE001 (a frontmatter no parser reads is another check's finding)
        return []

    def rows(doc) -> list[tuple[str, str, object]]:
        out = []
        for c in (doc.get("cves") or []) if isinstance(doc, dict) else []:
            if not isinstance(c, dict):
                continue
            cid = str(c.get("id") or "?")
            ranges, fixed = c.get("affected_ranges"), c.get("fixed_versions")
            for n, r in enumerate(ranges if isinstance(ranges, list) else []):
                out += [(cid, f"affected_ranges[{n}].{k}", r[k]) for k in ("introduced", "fixed", "last_affected")
                        if isinstance(r, dict) and k in r]
            out += [(cid, f"fixed_versions[{n}]", v) for n, v in enumerate(fixed if isinstance(fixed, list) else [])]
        return out

    mine = {(cid, where): v for cid, where, v in rows(ours)}
    return [f"{cid}: {where} stands without quotes, and a YAML reader takes {mine[cid, where]!r} as a "
            f"{type(v).__name__} ({v!r}): quote every version"
            for cid, where, v in rows(strict)
            if not isinstance(v, (str, dict, list)) and isinstance(mine.get((cid, where)), str)]


def _unquoted_in(content_root: Path, entry_id: str) -> list[str]:
    try:
        front, _ = cm.split_frontmatter((content_root / "entries" / f"{entry_id}.md").read_text(encoding="utf-8"))
    except OSError:
        return []
    return unquoted_versions(front or "")


def check_version_quotes(entries: list[dict], content_root: Path = ROOT) -> None:
    """Store mode. FAIL: a structured version without quotes that another YAML
    reader takes as a date or a number (`unquoted_versions`)."""
    keyed = [e for e in entries if any(cm.has_range_keys(c) for c in e.get("cves") or [])]
    bad = [f"{e['id']}: {why}" for e in keyed for why in _unquoted_in(content_root, e["id"])]
    for line in bad:
        fail("structured-versions", line)
    if not bad:
        ok("structured-versions", f"{len(keyed)} entr{'y' if len(keyed) == 1 else 'ies'} with structured versions, "
                                  "every version a quoted string")


def check_structured_versions(new_entries: list[dict], updated_entries: list[dict], owed: set[str],
                              content_root: Path = ROOT) -> None:
    """FAIL: a cves[] row without `ranges_complete` on an entry in `owed`
    (first published from STRUCTURED_VERSIONS_FROM on), whether this fire
    published the entry or added the row to it with an update. FAIL: an older
    entry that a fire gave the keys (`entry_record.ranges_backfill`). FAIL: a
    structured version without quotes that another YAML reader takes as a date
    or a number (`unquoted_versions`)."""
    import entry_record as er
    bad = rows = 0
    new_ids = {e["id"] for e in new_entries}
    for e in [*new_entries, *updated_entries]:
        for why in _unquoted_in(content_root, e["id"]):
            bad += 1
            fail("structured-versions", f"{e['id']}: {why}")
        if e["id"] not in owed:
            continue
        cves = [c for c in e.get("cves") or [] if isinstance(c, dict)]
        rows += len(cves)
        silent = [str(c.get("id") or "?") for c in cves if "ranges_complete" not in c]
        if silent:
            bad += 1
            fail("structured-versions",
                 f"{e['id']}: {', '.join(silent)} without `ranges_complete`. Every cves[] row of "
                 + ("a new entry" if e["id"] in new_ids else "an entry first published with the keys, a row that an "
                    "update adds too,")
                 + " carries `affected_ranges`, `fixed_versions` and `ranges_complete`: the ranges and fixed versions "
                 "a cited page states, `[]`, `[]` and `false` when none states a clear one")
    for e in updated_entries:
        why = er.ranges_backfill(content_root, e["id"])
        if why:
            bad += 1
            fail("structured-versions", f"{e['id']}: {why}")
    if not bad:
        ok("structured-versions", f"{rows} cves[] row(s) of this fire's entries say `ranges_complete`" if rows
           else "no entry of this fire owes structured versions")


# --- What a product is (the `summary` of a `product:` record) ----------------
PRODUCT_SUMMARY_WORDS = 35
_SUMMARY_CITATION_RE = re.compile(r"\s*\(([^()]*\S),\s*(\d{4}-\d{2}-\d{2})\)\s*\.?\s*$")


def product_summary_defects(rec: dict) -> list[str]:
    """Shape defects of a product record that names the page its summary rests
    on. A record without `summary_source` has none: the summaries on file
    before the key stay as they are."""
    if "summary_source" not in rec:
        return []
    out = []
    src, summary = rec.get("summary_source"), str(rec.get("summary") or "").strip()
    if not isinstance(src, str) or not re.match(r"https?://\S+$", src.strip()):
        out.append(f"`summary_source` is {src!r}: the http or https address of the page the summary rests on")
    if not summary:
        out.append("`summary_source` without a `summary`: write what the product is, or take the key out")
        return out
    m = _SUMMARY_CITATION_RE.search(summary)
    if not m:
        out.append("the summary does not close with `(Publisher, YYYY-MM-DD)`: the publisher of the page and its "
                   "date, or the day it was read when the page carries none")
    import word_budget as wb
    n = wb.reader_words(summary[:m.start()] if m else summary)
    if n > PRODUCT_SUMMARY_WORDS:
        out.append(f"the summary has {n} words without its citation, at most {PRODUCT_SUMMARY_WORDS}: what the "
                   "product is and what it does, one or two plain sentences")
    return out


def _registry_at(ref: str, content_root: Path) -> dict[str, dict] | None:
    try:
        show = subprocess.run(["git", "show", f"{ref}:entities/registry.yaml"], capture_output=True, text=True,
                              cwd=content_root, timeout=30)
        if show.returncode != 0:
            return None
        doc = cm.parse_yaml_subset(show.stdout)
    except Exception:  # noqa: BLE001 (no git, no comparison)
        return None
    return {str(r["key"]): r for r in (doc.get("entities") or []) if isinstance(r, dict) and r.get("key")} \
        if isinstance(doc, dict) else None


def check_product_summaries(registry: dict, *, run_id: str | None = None, new_entries: list[dict] | None = None,
                            owed: set[str] | None = None, content_root: Path = ROOT) -> None:
    """What a product is, in the `summary` of its `product:` record. FAIL, on
    every record that carries `summary_source`: no http(s) address, no summary,
    no closing citation, more than PRODUCT_SUMMARY_WORDS words.

    In run scope the registry is held against the commits the fire is measured
    from (`_fire_refs`). A fire writes a summary only for a product of its own
    new entries whose record had none, and it names the page. FAIL: any other
    change of `summary` or `summary_source` on a product record (a summary on
    file rewritten or removed, one given to a product no new entry of this fire
    names), and a summary the fire wrote without `summary_source`, since the
    verifier opens that page. The rule holds for every run id, an audit's too.
    A commit outside a fire has no run id and is read in store mode, which
    judges the form only: that is how the operator corrects a summary.

    NOTE, which counts as nothing: the products of this fire's new entries in
    `owed` (first published from STRUCTURED_VERSIONS_FROM on, every new entry
    when `owed` is None) that have no summary, each by name. An empty summary
    is legal: no page that says what the product is, no summary."""
    products = {k: r for k, r in registry.items() if isinstance(r, dict) and str(k).startswith("product:")}
    bad = 0
    for key, rec in sorted(products.items()):
        for why in product_summary_defects(rec):
            bad += 1
            fail("product-summary", f"{key}: {why}")
    if run_id is not None:
        refs = _fire_refs(run_id) if content_root == ROOT else ["HEAD"]
        befores = [b for ref in refs if (b := _registry_at(ref, content_root)) is not None]
        aliases = cm.product_alias_index(registry)
        mine = {cm.product_key(str(raw), aliases) for e in new_entries or [] for raw in e.get("affected_products") or []}

        def said(rec: dict | None) -> tuple[str, str]:
            return tuple(" ".join(str((rec or {}).get(k) or "").split()) for k in ("summary", "summary_source"))

        for key in sorted(set(products) | {k for b in befores for k in b if str(k).startswith("product:")}) \
                if befores else []:
            now, was = said(products.get(key)), [said(b.get(key)) for b in befores]
            if now in was:
                continue  # as it stood where the fire started, or as a merge of the main branch brought it
            if all(any(w) for w in was):
                bad += 1
                fail("product-summary",
                     f"{key}: this fire changed a summary that stood on the record, or its `summary_source`. A fire "
                     "writes what a product is only for a product of its own new entries whose record had none. Put "
                     "both keys back as they stood, and name a wrong summary in the run record: correcting it is "
                     "the operator's, in a commit outside a fire")
            elif key not in mine:
                bad += 1
                fail("product-summary",
                     f"{key}: this fire gave the record a summary, and no new entry of the fire names the product in "
                     "`affected_products[]`. Nothing is backfilled: take `summary` and `summary_source` out")
            elif now[0] and not now[1]:
                bad += 1
                fail("product-summary",
                     f"{key}: this fire wrote the summary and names no `summary_source`. Add the address of the "
                     "vendor's product page or documentation it rests on, or take the summary out")
        bare = [name for _, name in cm.products_without_summary(
            [e for e in new_entries or [] if owed is None or e["id"] in owed], registry)]
        if bare:
            note("product-summary",
                 f"{len(bare)} product(s) of this fire's new entries have no summary ({', '.join(bare)}): write one "
                 "where the vendor's product page or documentation says what the product is, and leave it empty "
                 "where none does (`python3 tools/sync_products.py --no-summary <run-id>` lists them)")
    if not bad:
        sourced = sum(1 for r in products.values() if r.get("summary_source"))
        ok("product-summary", f"{sourced} product summar{'y' if sourced == 1 else 'ies'} with a source, each in form")


def check_cvss_format(new_entries: list[dict], *, store_mode: bool = False) -> None:
    """WARN when a new entry's cves[].cvss is not a quoted base score or null.
    The site's machine outputs (data/cves.json, the entry feeds) carry the
    score alone, so a note or a vendor rating in the field is lost or
    unsortable there. Run scope: the fire's new entries. Store mode: entries
    discovered since CVSS_FORMAT_SINCE (older values are normalized by the
    build, never rewritten)."""
    if store_mode:
        new_entries = [e for e in new_entries
                       if str(e.get("discovered_at") or "")[:10] >= CVSS_FORMAT_SINCE]
    hits: list[str] = []
    for e in new_entries:
        for cv in e.get("cves") or []:
            if not isinstance(cv, dict):
                continue
            why = cvss_format_defect(cv.get("cvss"))
            if why:
                hits.append(f"{e['id']} {cv.get('id') or '?'}: {why}")
    if hits:
        for h in hits:
            warn("cvss-format", h)
    else:
        ok("cvss-format", f"every {'entry discovered since ' + CVSS_FORMAT_SINCE if store_mode else 'new entry'}"
           "'s cves[].cvss is a quoted base score or null")

def _load_url_liveness_ledger() -> dict[str, str]:
    """URL-liveness cache. Sub-agents append to `work/<run-id>/url-liveness.tsv`
    a tab-separated `<url>\\t<status>\\t<fetched_at>` line for every source URL
    they successfully fetched in-run. We sweep every `work/*/url-liveness.tsv`
    (most recent wins on duplicate URLs) and return `{url: status}` for any
    entry whose status starts with `2` (i.e. 2xx). The live HEAD/GET check
    skips URLs in this dict — the sub-agent has already proved them live, so
    re-fetching them only generates SSL-cert / anti-bot 403 noise on URLs the
    agent has already verified live.

    The cache is conservative: it only short-circuits on positive (2xx)
    cached entries. Cached non-2xx outcomes do NOT short-circuit; the live
    check runs and decides for itself. This keeps the gate strictly stronger
    than (or equal to) the no-cache version."""
    cached: dict[str, tuple[str, str]] = {}  # url -> (status, fetched_at)
    if not WORK_DIR.exists():
        return {}
    for ledger in sorted(WORK_DIR.glob("*/url-liveness.tsv")):
        try:
            for raw in ledger.read_text(encoding="utf-8", errors="replace").splitlines():
                parts = raw.rstrip().split("\t")
                if len(parts) < 2:
                    continue
                url, status = parts[0].strip(), parts[1].strip()
                fetched_at = parts[2].strip() if len(parts) > 2 else ""
                if not url or not status:
                    continue
                # Most-recent wins (sorted glob order is filesystem order; we
                # also key on fetched_at if present).
                prev = cached.get(url)
                if prev is None or (fetched_at and fetched_at > prev[1]):
                    cached[url] = (status, fetched_at)
        except Exception:
            continue
    # Only honour 2xx cached statuses.
    return {u: st for u, (st, _) in cached.items() if st.startswith("2")}


def _run_read_urls(run_id: str | None, content_root: Path, min_chars: int = 300) -> set[str]:
    """URLs this fire read through `fetch_source.py --run`: its body
    cache `work/<run-id>/quote-bodies/`, else the committed `bodies.tsv`, rows
    of at least `min_chars` characters (a 404 never reaches the cache, a
    refused read leaves no body). A page the fire read is live for this check:
    on 2026-12-02 six such pages (github.com tracker pages, a vendor forum) 403'd
    the gate's own bare request and left a WARN no fire could clear."""
    out: set[str] = set()
    if not run_id:
        return out
    work = content_root / "work" / run_id
    cache = work / "quote-bodies"
    if cache.is_dir():
        for path in cache.glob("*.txt"):
            try:
                with path.open(encoding="utf-8", errors="replace") as fh:
                    first = fh.readline().strip()
                    rest = fh.read(min_chars + 1)
            except OSError:
                continue
            if first.startswith("<!-- ") and first.endswith(" -->") and len(rest) > min_chars:
                out.add(first[5:-4].strip())
    tsv = work / "bodies.tsv"
    if tsv.is_file():
        for raw in tsv.read_text(encoding="utf-8", errors="replace").splitlines()[1:]:
            parts = raw.split("\t")
            if len(parts) >= 3 and parts[2].isdigit() and int(parts[2]) > min_chars:
                out.add(parts[0].strip())
    return {u for u in out if u} | {u.rstrip("/") for u in out if u}


def _committed_source_dates(entry: dict, content_root: Path) -> dict[str, str] | None:
    """`sources[]` URL to date of the entry as committed at HEAD (None as for
    `_committed_source_urls`)."""
    rel = f"entries/{entry['id']}.md"
    try:
        proc = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True,
                              text=True, cwd=content_root, timeout=15)
        if proc.returncode != 0:
            return None
        fm = cm.parse_yaml_subset(cm.split_frontmatter(proc.stdout)[0])
    except Exception:
        return None
    return {str(sr.get("url")): str(sr.get("date") or "") for sr in (fm.get("sources") or [])
            if isinstance(sr, dict)}


def _committed_source_urls(entry: dict, content_root: Path) -> set[str] | None:
    """Source URLs of the entry as committed at HEAD (None when HEAD has no
    such file or git is unavailable — the caller then treats every source as
    new). Used to scope liveness on an UPDATED entry to the sources the
    update added; the older sources were checked when they were published
    and their later link rot is not this run's defect."""
    rel = f"entries/{entry['id']}.md"
    try:
        proc = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True,
                              text=True, cwd=content_root, timeout=15)
    except Exception:
        return None
    if proc.returncode != 0:
        return None
    try:
        fm_text, _body = cm.split_frontmatter(proc.stdout)
        fm = cm.parse_yaml_subset(fm_text)
    except Exception:
        return None
    return {str(sr.get("url")) for sr in (fm.get("sources") or []) if isinstance(sr, dict)}


def check_source_urls_resolve(run_entries: list[dict], *, skip: bool,
                              timeout: float = 10.0,
                              updated_entries: list[dict] | None = None,
                              content_root: Path = ROOT, run_id: str | None = None) -> None:
    """Live HEAD/GET every source URL of THIS RUN's entries; FAIL on 404.
    Catches fabricated-URL drift the verifier was designed to find —
    duplicating it here so the operator gets a green/red answer locally
    without spawning a sub-agent. Use `--no-link-check` for offline runs.
    Entries carrying `migrated_from` are skipped entirely — their URLs were
    validated when they were published and historical link rot is not
    this run's defect. For entries this run UPDATED, only
    the sources NOT present in the committed HEAD copy are checked — the
    ones the update added. SSRF
    defences and a pre-flight CA probe come first."""
    if skip:
        warn("source-urls", "skipped (--no-link-check)")
        return

    import ipaddress
    import socket
    import urllib.error
    import urllib.request

    # Defence in depth: even though check_run.py is run by the operator
    # (not from the public web), refuse redirects that would land us on a
    # loopback / link-local / private / cloud-metadata host. Otherwise an
    # allowlisted publisher whose CMS is compromised — or a typo in an
    # entry — could pivot the operator's local URL-liveness check into a
    # request against `http://127.0.0.1:8080/` or
    # `http://169.254.169.254/latest/meta-data/`. Liveness must not
    # become an SSRF foothold.
    def _ip_is_blocked_local(addr: str) -> bool:
        try:
            ip = ipaddress.ip_address(addr)
        except ValueError:
            return True
        return bool(
            ip.is_loopback or ip.is_link_local or ip.is_private
            or ip.is_multicast or ip.is_reserved or ip.is_unspecified
        )

    def _host_is_blocked(host: str) -> bool:
        try:
            infos = socket.getaddrinfo(host, None, socket.AF_UNSPEC, socket.SOCK_STREAM)
        except socket.gaierror:
            return True
        return any(_ip_is_blocked_local(s[4][0]) for s in infos)

    class _SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
        max_redirections = 5

        def redirect_request(self, req, fp, code, msg, headers, newurl):  # type: ignore[override]
            from urllib.parse import urlparse as _up
            parsed = _up(newurl)
            scheme = (parsed.scheme or "").lower()
            host = (parsed.hostname or "").lower()
            if scheme not in ("http", "https"):
                raise urllib.error.HTTPError(
                    newurl, code, f"redirect refused: scheme {scheme!r}",
                    headers, fp,
                )
            if not host or _host_is_blocked(host):
                raise urllib.error.HTTPError(
                    newurl, code, f"redirect refused: host {host!r} resolves to disallowed address",
                    headers, fp,
                )
            return super().redirect_request(req, fp, code, msg, headers, newurl)

    _safe_opener = urllib.request.build_opener(_SafeRedirectHandler())

    urls: dict[str, list[str]] = {}
    migrated_skipped = 0
    for e in run_entries:
        if e.get("migrated_from"):
            migrated_skipped += 1
            continue
        for src in e.get("sources") or []:
            if not isinstance(src, dict):
                continue
            u = src.get("url", "") or ""
            if u.startswith("http://") or u.startswith("https://"):
                urls.setdefault(u, []).append(e["id"])
    n_upd_new = 0
    n_upd_old = 0
    for e in updated_entries or []:
        if e.get("migrated_from"):
            migrated_skipped += 1
            continue
        committed = _committed_source_urls(e, content_root)
        for src in e.get("sources") or []:
            if not isinstance(src, dict):
                continue
            u = src.get("url", "") or ""
            if not (u.startswith("http://") or u.startswith("https://")):
                continue
            if committed is not None and u in committed:
                n_upd_old += 1
                continue
            n_upd_new += 1
            urls.setdefault(u, []).append(e["id"])
    if updated_entries:
        ok("source-urls",
           f"updated entries: {n_upd_new} source URL(s) added by this run queued for the live "
           f"check, {n_upd_old} pre-existing source(s) skipped (checked when first published)")
    if migrated_skipped:
        ok("source-urls",
           f"{migrated_skipped} migrated entr{'y' if migrated_skipped == 1 else 'ies'} skipped "
           "(v2-validated at original publication)")

    if not urls:
        ok("source-urls", "no http(s) source URLs to check")
        return

    # URL-liveness cache — sub-agents that successfully fetched a URL
    # in-run record it as 2xx in `work/<run-id>/url-liveness.tsv`. Trust those
    # entries and skip the live HEAD/GET; the agent has already proved them
    # live. This kills SSL-cert / anti-bot 403 noise on URLs the agent has
    # already verified live, without weakening the gate (cached non-2xx
    # outcomes do NOT short-circuit, and uncached URLs still go through the
    # full live check).
    cached_2xx = _load_url_liveness_ledger()
    read_in_run = _run_read_urls(run_id, content_root)
    cache_hits = [u for u in urls.keys() if u in cached_2xx or u in read_in_run
                  or u.rstrip("/") in read_in_run]
    if cache_hits:
        for u in cache_hits:
            urls.pop(u, None)
        ok(
            "source-urls-cache",
            f"trusted {len(cache_hits)} URL(s) this fire read (its body cache or "
            f"work/<run-id>/url-liveness.tsv); live re-fetch skipped for those URLs",
        )

    if not urls:
        ok("source-urls", f"all source URLs trusted via in-run liveness ledger "
           f"({len(cache_hits)} cached, 0 re-fetched)")
        return

    # Pre-flight: probe a single high-availability host. If the SSL handshake
    # fails because the local Python has no CA trust store (a common macOS
    # footgun where `python3` is the system one without certifi), we emit a
    # single WARN and skip the rest — running 50 of these only to produce 50
    # identical CERTIFICATE_VERIFY_FAILED lines is noise. CI (Linux + bundled
    # certifi) is unaffected.
    try:
        probe = urllib.request.Request(
            "https://www.google.com/",
            headers={"User-Agent": "check_run.py probe"},
            method="HEAD",
        )
        _safe_opener.open(probe, timeout=5).close()
    except Exception as e:
        msg = str(e)
        if "CERTIFICATE_VERIFY_FAILED" in msg or "SSL" in msg:
            warn("source-urls",
                 "local Python has no CA bundle (SSL: CERTIFICATE_VERIFY_FAILED on https probe) — "
                 "skipping live URL check; CI runs unaffected. Pass --no-link-check to silence locally.")
            return
        # Any other pre-flight failure: keep going — the per-URL loop will
        # surface real errors.

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }

    def _check_one(url: str) -> tuple[int | None, str]:
        # Pre-flight: refuse if the initial host already resolves to a
        # blocked address. The redirect handler covers the post-301 path.
        try:
            from urllib.parse import urlparse as _up
            parsed = _up(url)
            host0 = (parsed.hostname or "").lower()
            if not host0 or _host_is_blocked(host0):
                return None, "host blocked (loopback/link-local/private)"
        except Exception:
            pass
        for method in ("HEAD", "GET"):
            try:
                req = urllib.request.Request(url, headers=headers, method=method)
                with _safe_opener.open(req, timeout=timeout) as resp:
                    # Drain a small bounded chunk so the connection closes
                    # cleanly; we only want the status code.
                    try:
                        resp.read(64 * 1024)
                    except Exception:
                        pass
                    return resp.status, ""
            except urllib.error.HTTPError as e:
                if e.code in (405, 501) and method == "HEAD":
                    continue  # retry with GET
                return e.code, ""
            except (urllib.error.URLError, socket.timeout, ConnectionError, Exception) as e:
                return None, str(e)[:80]
        return None, "exhausted methods"

    bad_404: list[tuple[str, list[str]]] = []
    other_errors: list[tuple[str, int | None, str, list[str]]] = []
    ua_blocked: list[str] = []
    checked = 0
    print(f"  ... checking {len(urls)} URL(s) ...")
    for url in sorted(urls.keys()):
        checked += 1
        host, _ = _host_path(url)
        status, err = _check_one(url)
        if status == 200:
            continue
        if status in (403, 429) and host in KNOWN_UA_BLOCKED:
            ua_blocked.append(url)
            continue
        if status == 404:
            bad_404.append((url, urls[url]))
        else:
            other_errors.append((url, status, err, urls[url]))

    # 404s remain per-URL FAILs — these are the actionable editorial
    # signal the composing agent should act on (rewrite citation or drop
    # the entry).
    if bad_404:
        for u, cited_in in bad_404:
            preview = cited_in[:2]
            more = f" + {len(cited_in) - 2} more" if len(cited_in) > 2 else ""
            fail("source-urls",
                 f"{u} returns 404 — cited in: {preview}{more}")
    # Everything else (403/429 from non-allowlisted hosts, 5xx, network
    # errors, timeouts) is transient — the host's WAF filters this
    # check container's UA, the upstream is having a moment, the proxy
    # stalled. The agent already fetched these at run time via
    # WebFetch / fetch_source.py, so there is no actionable leverage
    # here. Aggregate into one summary WARN with a status breakdown +
    # a few examples — operators still see the pattern (e.g. "this
    # host always 403s us") but the composing agent doesn't drown in 30
    # identical warnings of the same shape.
    if other_errors:
        by_status: dict[str, list[tuple[str, list[str]]]] = {}
        for u, status, err, cited_in in other_errors:
            label = f"HTTP {status}" if status else "network/SSL"
            by_status.setdefault(label, []).append((u, cited_in))
        breakdown = ", ".join(
            f"{len(v)}× {k}"
            for k, v in sorted(by_status.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        )
        first_few = [u for u, _, _, _ in other_errors[:3]]
        warn("source-urls",
             f"{len(other_errors)} URL(s) returned non-200 from this check "
             f"({breakdown}) — transient: UA filter / 5xx / timeout / proxy. "
             f"The agent already fetched these at run time. "
             f"Sample: {', '.join(first_few)}")
    if ua_blocked:
        ok("source-urls",
           f"{len(ua_blocked)} URL(s) on UA-blocked hosts (CISA/NCSC.ch/etc.) — "
           "403 from these never demotes; they are fetched via tools/fetch_source.py or the fetch tool of the harness")
    if not bad_404 and not other_errors:
        ok("source-urls", f"all {checked} source URL(s) returned HTTP 200 (or UA-blocked allowlisted)")


def _quote_skeleton(text: str) -> str:
    """Case-folded letters and digits only: the comparison form for the
    quote-literal check. Dropping every space and punctuation mark makes the
    match immune to tag-stripping artefacts, curly-vs-straight quotes, non-
    breaking spaces and markdown link syntax, while any inserted, dropped or
    reordered WORD still breaks the contiguous match (a splice of two source
    sentences, an elided clause, a de-hedged rewrite)."""
    import unicodedata
    # JSON bodies carry non-ASCII as \uXXXX escapes, and a quote stored with
    # a literal backslash escape ("\n" inside code) would otherwise gain a
    # stray letter; decode both before folding.
    text = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), text)
    text = re.sub(r"\\[ntr]", " ", text)
    norm = unicodedata.normalize("NFKC", text).casefold()
    return "".join(ch for ch in norm if ch.isalnum())


_MIN_PAGE_SKELETON = 600
# Hosts whose article text is rendered client-side, so both direct transports
# see navigation chrome that clears the size floor but none of the content.
# Their structured recipes (`bsi-csaf`, `ncsc-nl csaf`, `msrc cve`, `ncsc-csh post`) are the
# real read: where `extract` serves the page through one (fetch_source
# `has_structured_read`) the page checks compare against that text, and
# the verifier checks quotes from the other hosts by hand.
_JS_RENDERED_HOSTS = {"wid.cert-bund.de", "advisories.ncsc.nl", "msrc.microsoft.com",
                      "security-hub.ncsc.admin.ch", "psirt.global.sonicwall.com",
                      # EUVD is an Angular app; git.kernel.org and lore.kernel.org
                      # answer with an Anubis proof-of-work page (2026-09-29 triage).
                      "euvd.enisa.europa.eu", "git.kernel.org", "lore.kernel.org",
                      # a script shell of 170 characters, whose record the CVE API holds
                      "www.cve.org",
                      # Salesforce support portals: 600 to 740 K of markup and no
                      # text to every transport, WebFetch included (2026-12-02).
                      "my.f5.com", "supportportal.juniper.net",
                      # Vue single-page app: every transport but the reader returns the
                      # empty `<div id="app">` shell (2026-12-04, SEC-12645).
                      "security-advisory.acronis.com"}


# Bot-challenge interstitials served in place of the cited page. They clear the
# size floor on their CSS and script text alone, so a quote compared against
# one reads as a false mismatch (2026-10-21 cleanup wave: drupal.org's "Client
# Challenge" wall flagged a verbatim SA-CORE-2026-014 quote and its CVE id).
_CHALLENGE_TITLE_RE = re.compile(
    r"<title>\s*(?:Client Challenge|Just a moment\.\.\.|Attention Required! \| Cloudflare"
    r"|Making sure you(?:'|&#39;|\u2019)re not a bot!?)\s*</title>", re.I)


# The same interstitials as trafilatura renders them: `extract` keeps the wall's
# <h1> as a markdown heading under a metadata head whose title is the site's
# name, so the <title> test above never sees it (2026-12-06 audit: lore.kernel.org's
# Anubis page made a kernel CVE announcement's fixed versions read as absent).
_CHALLENGE_HEADING_RE = re.compile(
    r"(?m)^#\s*(?:Client Challenge|Just a moment\.\.\.|Making sure you(?:'|&#39;|\u2019)re not a bot!?)\s*$",
    re.I)


# Anubis's proof-of-work page as the reader renders it: no heading, only its
# explanation, which names the product (lore.kernel.org, 2026-12-06).
_CHALLENGE_BODY_RE = re.compile(r"Anubis requires the use of modern JavaScript", re.I)


_JS_SHELL_RE = re.compile(
    r'<noscript>\s*<strong>\s*Please enable JavaScript to continue\.?\s*</strong>\s*</noscript>'
    r'\s*<div id="app">\s*</div>', re.I)


def _cached_as_pdf(cache_dir: "Path | None", key: str) -> bool:
    """A PDF served from a path without the `.pdf` suffix (Publica's
    newsletters under /de/dokumente/, 2026-12-13 audit) is read by the
    bridge's `pdf` reader, which caches `<key>.pdf.txt`. When that copy
    exists the page is a PDF: its `extract` cache holds raw PDF bytes, and
    comparing a quote with those reported a verbatim quote as a mismatch."""
    return bool(cache_dir) and (Path(cache_dir) / f"{key}.pdf.txt").is_file()


def _page_text(raw: str, mode: str) -> str | None:
    """The prose of one fetched page, as the page checks compare it; None when
    the read carries no prose to compare (an image-only or near-empty PDF).

    `mode` is the transport that produced `raw`: `html` (the raw page),
    `extract` (trafilatura's markdown), `pdf` (the bridge's `pdf --json`
    record), `jina` (the reader's markdown) or `url` (the raw page or, after a
    walled direct GET, the reader's markdown). Pure function: the page checks' false positives live here and
    tools/test_check_run.py pins each one."""
    import html as _html
    import json as _json
    # The quote-bodies cache prefixes each file with "<!-- url -->"; the URL is
    # not page text (a CVE id in it would vouch for a page that never names it).
    raw = re.sub(r"\A<!-- [^\n]* -->\n", "", raw)
    if mode == "url":
        # `url` caches whichever transport served the page: the raw page, or
        # the reader's markdown when the direct GET was walled
        mode = "jina" if "Markdown Content:" in raw[:4000] else "html"
    if mode == "jina":
        # The reader's rendering of a page no direct transport reads (a
        # single-page app such as security-advisory.acronis.com). Its header's
        # `URL Source:` line is not page text, and the `Links/Buttons:` index
        # after the content is navigation. The title and published-time lines
        # stay (the date checks read them).
        raw = re.sub(r"(?m)^URL Source: .*\n?", "", raw).split("\nLinks/Buttons:", 1)[0]
        mode = "extract"
    if mode != "pdf" and (_CHALLENGE_TITLE_RE.search(raw[:4000])
                          or _CHALLENGE_HEADING_RE.search(raw[:4000])
                          or _CHALLENGE_BODY_RE.search(raw[:4000])
                          or _JS_SHELL_RE.search(raw[:8000])):
        return None  # a challenge wall or an empty single-page-app shell carries no prose
    if mode == "pdf":
        try:
            rec = _json.loads(raw)
        except ValueError:
            return None  # a copy cut short by a stopped fetch says nothing about the page
        notes = str(rec.get("notes") or "")
        # No text objects (a scanned report) or a handful of stray characters
        # is "not extractable", never "the document does not say it": the
        # 2026-10-18 audit had citation-cve report an image-only ANSSI PDF as
        # not mentioning the CVE it carries.
        if not rec.get("content_streams") or "no text objects" in notes \
                or "suspiciously little text" in notes:
            return None
        text = str(rec.get("text") or "")
    else:
        text = raw
    # Script blocks stay: a Next.js-style page ships its article as escaped
    # JSON inside one (Check Point's support pages do). Decode those escapes.
    text = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), text)
    if mode == "html":
        # A JS-shell page (a Mastodon post, for one) carries its whole text
        # only in the description meta tags, whose content the tag strip
        # would delete: keep it as text (2026-10-11 audit, two CERT-Bund
        # quotes falsely flagged on social.bund.de).
        metas = [m.group(2) for m in re.finditer(
            r"<meta\b(?=[^>]*\b(?:name|property)=[\"'](?:og:|twitter:)?description[\"'])"
            r"[^>]*\bcontent=([\"'])(.*?)\1", text, re.I | re.S)]
        text = _html.unescape(re.sub(r"<[^>]+>", "", text) + "\n" + "\n".join(metas))
    elif mode == "extract":
        # trafilatura's output is markdown, not HTML: a literal
        # "<FIRST 4 digits of UUID>" in the article is text, and the tag
        # stripper deleted it (2026-10-18 audit, a verbatim AhnLab quote).
        text = _html.unescape(text)
        # A markdown link's target sits inside the sentence it links from
        # ("…exploited [flaws](https://…) in SMA1000…"), and its letters
        # would break every quote that spans the link.
        text = re.sub(r"\]\([^)\s]*(?:\s+\"[^\"]*\")?\)", "]", text)
    # Screen-reader labels inside link text ("Artifactory(opens in a new
    # window)" on openai.com) are not part of the prose.
    text = re.sub(r"\(\s*opens? in a new (?:window|tab)\s*\)", "", text, flags=re.I)
    return text


def _page_skeletons(urls: list[str], run_id: str) -> dict[str, list[str]]:
    """{url: [skeleton of raw HTML text, skeleton of trafilatura text]} for the
    cited pages, fetched over the bridge's direct transports only (the jina
    keys are stripped from the subprocess environment so no gate run spends
    reader credit) and cached under `work/<run-id>/quote-bodies/` (gitignored
    `.txt`, first line names the URL) so repeated gate runs, the other page
    checks and the verifier reuse one fetch. An empty list means no direct
    transport read the page."""
    import hashlib
    import os
    from concurrent.futures import ThreadPoolExecutor

    cache_dir: Path | None = WORK_DIR / run_id / "quote-bodies"
    try:
        cache_dir.mkdir(parents=True, exist_ok=True)  # type: ignore[union-attr]
    except OSError:
        cache_dir = None
    fetcher = ROOT / "tools" / "fetch_source.py"
    env = {k: v for k, v in os.environ.items() if k != "JINA_API_KEYS"}

    def _reader_copy(key: str) -> list[str]:
        # A reader rendering an agent already paid for (`jina <URL>`, or
        # `url <URL>` after a walled direct GET) is read from the cache, never
        # fetched here: the gate spends no reader credit.
        for mode in ("jina", "url"):
            path = cache_dir / f"{key}.{mode}.txt" if cache_dir else None
            if path is None or not path.is_file():
                continue
            raw = path.read_text(encoding="utf-8", errors="replace")
            if "Markdown Content:" not in raw[:4000]:
                continue  # a direct read, which the html mode below covers
            text = _page_text(raw, "jina")
            if text:
                return [_quote_skeleton(text)]
        return []

    def _one(url: str) -> list[str]:
        key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
        structured = False
        if (urlsplit(url).hostname or "").lower() in _JS_RENDERED_HOSTS or "#/" in url:
            # A page `extract` reads through its API record (a BSI WID or
            # NCSC-NL advisory's CSAF, an EUVD or MSRC record, an NCSC-CH
            # hub post) is compared with that text; any other browser-only page
            # only with a reader copy.
            structured = _fetch_source_tool().has_structured_read(url)
            if not structured:
                return [b for b in _reader_copy(key) if len(b) >= _MIN_PAGE_SKELETON]
        out: list[str] = []
        # A PDF (joint advisories, authority reports) is read with the bridge's
        # `pdf` text extraction, never compared as raw bytes.
        is_pdf = urlsplit(url).path.lower().endswith(".pdf") or _cached_as_pdf(cache_dir, key)
        modes = ((("extract", ["extract", url]),) if structured else
                 (("pdf", ["pdf", url, "--json"]),) if is_pdf else
                 (("html", ["url", url, "--direct"]), ("extract", ["extract", url])))
        for mode, args in modes:
            path = cache_dir / f"{key}.{mode}.txt" if cache_dir else None
            text = ""
            if path is not None and path.is_file():
                text = path.read_text(encoding="utf-8", errors="replace")
            elif _CACHE_ONLY:
                text = ""
            else:
                try:
                    proc = subprocess.run([sys.executable, str(fetcher), *args],
                                          capture_output=True, text=True, timeout=60,
                                          env=env, cwd=ROOT)
                    if proc.returncode == 0:
                        text = proc.stdout
                except Exception:
                    text = ""
                if text and path is not None:
                    try:
                        path.write_text(f"<!-- {url} -->\n{text}", encoding="utf-8")
                    except OSError:
                        pass
            text = _page_text(text, mode) if text else None
            if text:
                out.append(_quote_skeleton(text))
        out += _reader_copy(key)
        # A JS redirect or consent shell ("Redirecting... click here") reads as
        # a page with no content, which would turn every check into a false
        # mismatch. Below ~100 words of text a body counts as unread.
        return [b for b in out if len(b) >= _MIN_PAGE_SKELETON]

    with ThreadPoolExecutor(max_workers=6) as pool:
        return dict(zip(urls, pool.map(_one, urls)))


def _committed_evidence_quotes(entry: dict, content_root: Path) -> set[str] | None:
    """Skeletons of the evidence quotes the entry carried at HEAD (None when
    HEAD has no such file). On an UPDATED entry only the quotes this run
    added are checked, since the older ones were checked when first published."""
    rel = f"entries/{entry['id']}.md"
    try:
        proc = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True,
                              text=True, cwd=content_root, timeout=15)
    except Exception:
        return None
    if proc.returncode != 0:
        return None
    try:
        fm_text, _body = cm.split_frontmatter(proc.stdout)
        fm = cm.parse_yaml_subset(fm_text)
    except Exception:
        return None
    out = set()
    for ev in fm.get("evidence") or []:
        if isinstance(ev, dict):
            out.add(_quote_skeleton(str(ev.get("original") or ev.get("quote") or "")))
    return out


def check_evidence_quotes_literal(run_entries: list[dict], run_id: str, *, skip: bool,
                                  updated_ids: set[str] | None = None,
                                  content_root: Path = ROOT) -> None:
    """Every evidence[] quote of this run is a contiguous passage of the page
    it cites.

    A non-verbatim evidence quote (a splice of two sentences, an elided
    clause, a reworded or truncated sentence) is F4 to the verifier: 40 of the
    529 findings across the fourteen intel fires of 2026-09-15 to 09-29. It is
    purely mechanical, yet each instance cost a ~11-minute verifier iteration
    to surface, because the prompt's `grep -F` duty was not catching it. This check does the
    literal search itself: it fetches each quote's `source_url` (raw HTML via
    the bridge's direct GET, plus the trafilatura capture, never the metered
    reader), saves both bodies under `work/<run-id>/quote-bodies/` so later
    gate runs and the verifier reuse them, and compares letters-and-digits
    skeletons (`_quote_skeleton`). A translated quote is checked on its
    `original:` text. A page no direct transport can read is reported as
    unverifiable, never as a mismatch. WARN, not FAIL: a JS-rendered page can
    hold text neither transport sees, and the zero-warning discipline already
    obliges the run to fix or explain every WARN it causes."""
    if skip:
        return
    todo: list[tuple[str, str, list[str], str]] = []  # (entry_id, publisher, candidate urls, needle)
    for e in run_entries:
        if e.get("migrated_from"):
            continue
        committed = (_committed_evidence_quotes(e, content_root)
                     if updated_ids and e["id"] in updated_ids else None)
        src_urls = [(str(sr.get("publisher") or ""), str(sr.get("url") or ""))
                    for sr in (e.get("sources") or []) if isinstance(sr, dict)]
        src_urls = [(p_, u) for p_, u in src_urls if u.startswith("https://")]
        for ev in e.get("evidence") or []:
            if not isinstance(ev, dict) or ev.get("file") or ev.get("closed_source"):
                continue
            needle = str(ev.get("original") or ev.get("quote") or "")
            if len(_quote_skeleton(needle)) < 12:
                continue
            if committed is not None and _quote_skeleton(needle) in committed:
                continue
            url = str(ev.get("source_url") or ev.get("url") or "")
            pub = str(ev.get("publisher") or "")
            if url.startswith("https://"):
                cands = [url]
            else:
                # Most evidence records name only a publisher. Bind it to the
                # entry's own sources (either name contains the other, the same
                # rule evidence-binding uses) and search those pages; with no
                # binding, search every source of the entry.
                pl = pub.lower()
                bound = [u for p_, u in src_urls
                         if p_ and pl and (p_.lower() in pl or pl in p_.lower())]
                cands = bound or [u for _, u in src_urls]
            if cands:
                # Searched in order: the bound pages first, then every other
                # source of the entry, so a quote is flagged only when it is on
                # none of the entry's own pages (a Cisco quote naming one
                # advisory id bound to the sibling advisories, 2026-09-29).
                rest = [u for _, u in src_urls if u not in cands]
                todo.append((e["id"], pub, (cands, rest), needle))
    if not todo:
        ok("quote-literal", "no web-sourced evidence quotes added by this run")
        return

    urls = sorted({u for _, _, (b, r), _ in todo for u in b + r})
    print(f"  ... fetching {len(urls)} cited page(s) for the literal-quote check ...")
    bodies = _page_skeletons(urls, run_id)

    mismatched, unreadable, matched = [], [], 0

    def _found(skel: str, nodigit: str, us: list[str]) -> bool:
        for u in us:
            for b in bodies.get(u) or []:
                if skel in b:
                    return True
                # PDF text extraction dropped the digit glyphs of Identity-H fonts
                # before the per-font decode (the IC3 WaterPlum advisory,
                # 2026-09-29). Bodies cached before that fix, and PDFs whose fonts
                # carry no usable ToUnicode map, still can, so a PDF page also
                # matches on the digit-free skeleton.
                if urlsplit(u).path.lower().endswith(".pdf") and \
                        nodigit in "".join(ch for ch in b if not ch.isdigit()):
                    return True
        return False

    for eid, pub, (bound, rest), needle in todo:
        skel = _quote_skeleton(needle)
        nodigit = "".join(ch for ch in skel if not ch.isdigit())
        if _found(skel, nodigit, bound) or _found(skel, nodigit, rest):
            matched += 1
        elif any(not bodies.get(u) or urlsplit(u).path.lower().endswith(".pdf") for u in bound):
            # A PDF's text extraction is lossy beyond digits (font maps, ligatures,
            # footnote markers): a miss there is unverifiable, never a defect.
            # The page the quote is attributed to could not be read, so its
            # absence from the entry's other pages proves nothing.
            unreadable.append((eid, next(u for u in bound if not bodies.get(u)
                                          or urlsplit(u).path.lower().endswith(".pdf"))))
        else:
            mismatched.append((eid, pub, ", ".join(bound[:3]), needle))
    for eid, pub, url, needle in mismatched:
        warn("quote-literal",
             f"{eid}: evidence quote attributed to {pub or 'unknown publisher'} is not a "
             f"contiguous passage of {url} (the page(s) it binds to): {needle[:90]!r}… Shorten it to the fragment the "
             "page carries, split it into two records, or drop the quotation. Saved bodies: "
             f"work/{run_id}/quote-bodies/")
    if matched:
        ok("quote-literal", f"{matched} evidence quote(s) found verbatim on their cited page")
    if unreadable:
        # Every such quote by entry and page, so the verifier's brief
        # names exactly the quotes it must check by hand (one example sent it
        # back over every quote of the fire)
        # every one, not the first eight: the verifier brief carries this line
        # as its list of the quotes to check by hand
        named = "; ".join(f"{eid}: {u}" for eid, u in unreadable)
        ok("quote-literal",
           f"{len(unreadable)} quote(s) not machine-checkable, no direct transport read "
           f"the page ({named}), so the verifier checks these by hand")


_CITE_LINK_RE = re.compile(r"\[[^\]\n]+\]\((https?://[^)\s]+)\)")
_CVE_ID_RE = re.compile(r"\bCVE-\d{4}-\d{4,}\b", re.I)
_CITE_JOIN_RE = re.compile(r"^[\s;,()]*(?:and|&)?[\s;,()]*$", re.I)
_SENTENCE_END_RE = re.compile(r"[.!?][)\"'*]*\s+(?=[A-Z(*`\"'\[])")


# where the claim ledger cuts a paragraph into sentences: a list item starts one,
# and closing marks after the full stop (`.**`, `."`, `.)`) belong to the sentence
_CLAIM_SENT_RE = re.compile(r"(?<=[.!?])([)\"'\u201d*]*)\s+(?=[A-Z(*`\"'\u201c\[])|\n[ \t]*(?:[-*]|\d{1,2}[.)])[ \t]+")
_HEADING_LINE_RE = re.compile(r"^#{1,6}[ \t].*$\n?", re.M)
_LIST_START_RE = re.compile(r"(?:^|\n)[ \t]*(?:[-*]|\d{1,2}[.)])[ \t]+")
_LABELLED_RE = re.compile(r"^\*\*\s*(Exposure|Detection|Triage|Defender takeaway|Hunt(?:ing)?)\s*:?\s*\*\*",
                          re.IGNORECASE)


def _prose_blocks(text: str) -> list[tuple[str, bool]]:
    """(block, is it a labelled line) for each paragraph of a text. List
    paragraphs directly below a labelled line are part of it. A heading line is
    no prose, also with its text directly below it, and neither is detection code."""
    import word_budget as wb  # code is no prose: no line of a fenced block is a sentence or a claim
    out: list[tuple[str, bool]] = []
    for para in re.split(r"\n\s*\n", _HEADING_LINE_RE.sub("", wb.strip_code(text))):
        if out and out[-1][1] and _LIST_START_RE.match(para):
            out[-1] = (out[-1][0] + "\n" + para, True)
        else:
            out.append((para, bool(_LABELLED_RE.match(para.strip()))))
    return out


def _citation_groups(block: str) -> list[tuple[int, int, list[str]]]:
    """(start, end, urls) of every run of links separated only by punctuation
    or "and": `([A](u1); [B](u2))` vouches jointly."""
    out: list[tuple[int, int, list[str]]] = []
    for m in _CITE_LINK_RE.finditer(block):
        if out and _CITE_JOIN_RE.match(block[out[-1][1]:m.start()]):
            out[-1] = (out[-1][0], m.end(), out[-1][2] + [m.group(1)])
        else:
            out.append((m.start(), m.end(), [m.group(1)]))
    return out


def _citation_clauses(text: str) -> list[tuple[str, list[str]]]:
    """[(clause, [urls])] for every inline citation group in `text`. Its clause
    is the text since the previous group or the start of the sentence or list
    item, whichever is later: a citation vouches for the clause it terminates,
    and a trailing one claims the whole sentence. The uncited sentences it also
    covers are rows of their own (`_uncited_sentences`)."""
    out: list[tuple[str, list[str]]] = []
    for block, _ in _prose_blocks(text):
        prev_end = 0
        for start, end, urls in _citation_groups(block):
            between = block[prev_end:start]
            cuts = [m.end() for rx in (_SENTENCE_END_RE, _LIST_START_RE) for m in rx.finditer(between)]
            out.append((between[max(cuts, default=0):], urls))
            prev_end = end
    return out


def _uncited_sentences(text: str) -> list[tuple[str, bool, list[str]]]:
    """[(sentence, in a labelled line, [urls])] for every sentence that carries
    no citation of its own, and for the words after a sentence's last citation
    (2026-12-17 retro R1). `urls` is the next citation of the same paragraph or
    labelled line: it covers the uncited sentences before it, so one
    citation after three sentences names the page for all three. The words
    after a citation get that citation's pages too. Empty when none follows."""
    out: list[tuple[str, bool, list[str]]] = []
    for block, labelled in _prose_blocks(text):
        groups = _citation_groups(block)
        cuts = [(0, 0)] + [(m.end(1) if m[1] is not None else m.start(), m.end())
                           for m in _CLAIM_SENT_RE.finditer(block)] + [(len(block), len(block))]
        for (_, start), (end, _) in zip(cuts, cuts[1:]):
            own = [g for g in groups if start <= g[0] < end]
            cited: list[str] = []
            if own:
                start, cited = min(own[-1][1], end), own[-1][2]
                sentence = block[start:end].lstrip(" )]")
                if not re.search(r"[A-Za-z]{3}", sentence):
                    continue
            else:
                sentence = block[start:end]
            cover = next((g[2] for g in groups if g[0] >= start), [])
            out.append((sentence, labelled, list(dict.fromkeys(cited + cover)) if cover else []))
    return out


def _covered_checks(entry: dict, texts: list[str], prior: str) -> list[tuple[str, bool, list[str], list[str]]]:
    """[(sentence, in a labelled line, covering pages, every other page the entry
    cites)] for the uncited sentences a citation covers, so the page
    checks read their numbers and CVE ids too (`_covered_verdict`). `prior` is
    the text the entry already carried: its sentences are not this fire's."""
    pages = list(dict.fromkeys(u for u in
        [str(x.get("url")) for x in entry.get("sources") or [] if isinstance(x, dict)]
        + _BODY_LINK_RE.findall(entry.get("body") or "") if u.startswith("https://")))
    return [(sent.strip(), labelled, https, [p for p in pages if p not in https])
            for text in texts for sent, labelled, urls in _uncited_sentences(text)
            for https in [[u for u in urls if u.startswith("https://")]] if https and sent.strip() not in prior]


def _covered_verdict(labelled: bool, cover: list[str], others: list[str], readable, names) -> tuple[str, str]:
    """(verdict, page) for one value of a covered sentence. `ok`: on a covering
    page, or for a labelled line on any page, since it may restate a fact its
    narrative cites elsewhere. `unread`: a covering page no transport read.
    `elsewhere`: only on that other page. `missing`: on no readable page. An
    unread page beside the covering one is no excuse."""
    if any(readable(u) and names(u) for u in cover):
        return "ok", ""
    other = next((u for u in others if readable(u) and names(u)), "")
    if other and labelled:
        return "ok", ""
    if not all(readable(u) for u in cover):
        return "unread", ""
    return ("elsewhere", other) if other else ("missing", "")


def _prior_body(entry: dict, updated_ids: set[str] | None, content_root: Path = ROOT) -> str:
    """The body HEAD holds of an entry this fire updated, "" for a new one."""
    if not updated_ids or entry["id"] not in updated_ids:
        return ""
    try:
        proc = subprocess.run(["git", "show", f"HEAD:entries/{entry['id']}.md"], capture_output=True,
                              text=True, cwd=content_root, timeout=15)
    except Exception:  # noqa: BLE001
        return ""
    return proc.stdout if proc.returncode == 0 else ""


def _cached_text_names_cve(url: str, run_id: str, cve: str) -> bool:
    """True when a cached page body (raw HTML or extract, under
    `work/<run-id>/quote-bodies/`) names `cve` as a whole id. The skeleton
    comparison strips every delimiter, so an id followed directly by the next
    table cell's digits (a CVE row beside its publication date) fails the
    `(?!\\d)` guard and a page that does carry the id was reported as missing it
    (2026-12-02: CERT@VDE VDE-2026-116 named CVE-2026-127072 four times)."""
    import hashlib
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    pat = re.compile(r"(?<![0-9A-Za-z])" + re.escape(cve) + r"(?!\d)", re.I)
    for mode in ("html", "extract", "jina", "url"):
        path = WORK_DIR / run_id / "quote-bodies" / f"{key}.{mode}.txt"
        try:
            body = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        body = re.sub(r"\A<!-- [^\n]* -->\n", "", body)  # the cache header is not page text
        if mode in ("jina", "url") and "Markdown Content:" in body[:4000]:
            body = _page_text(body, "jina") or ""  # the reader's header names the URL
        elif mode == "html" or mode == "url":
            # Only rendered content vouches for an id — not a script
            # payload, a navigation menu, a related-articles footer, an HTML
            # comment, a hidden element or a tag attribute.
            body = re.sub(r"(?is)<!--.*?-->", " ", body)
            body = re.sub(r"(?is)<(script|style|noscript|template|nav|header|footer|aside|svg)\b.*?</\1\s*>",
                          " ", body)
            body = re.sub(r"(?is)<(\w+)\b[^>]*(?:\bhidden\b|display\s*:\s*none|aria-hidden=\"true\")[^>]*>.*?</\1\s*>",
                          " ", body)
            body = re.sub(r"<[^>]+>", " ", body)
        if pat.search(body):
            return True
    return False


def check_citation_cves(run_entries: list[dict], run_id: str, *, skip: bool,
                        updated_ids: set[str] | None = None) -> None:
    """A clause that names a CVE id cites a page that mentions that id.

    Per-clause attribution is the verifier's largest recurring defect class
    (cti-run.md Phase 4 § Compose from the claim table, item 2: "one source per
    clause"), and its sharpest
    shape is an identifier bound to the wrong page: a CVE named in a clause
    whose citation is the co-cited source that never mentions it, or a
    roundup that carries a different id. CVE ids are the one token class
    precise enough to check mechanically, and they are the one the store's
    dedup index, `/cve/` pages and triage matching all key on. Checked over a
    new entry's whole body and over the sections this fire wrote on an
    updated entry, against the same cached page bodies as `quote-literal`. A
    group whose pages no direct transport reads is unverifiable, never a
    mismatch. WARN: fix by citing the page that carries the id for that
    clause, or by splitting the sentence."""
    if skip:
        return
    todo: list[tuple[str, str, list[str], str]] = []  # (entry, cve, urls, clause)
    covered: list[tuple] = []  # (entry, cve, sentence, labelled, covering pages, other pages)
    for e in run_entries:
        if e.get("migrated_from"):
            continue
        main, sections = cm.split_update_sections(e.get("body") or "")
        if updated_ids and e["id"] in updated_ids:
            own_ats = {str(r.get("at")) for r in (e.get("updates") or [])
                       if str(r.get("run_id") or "") == str(run_id)}
            texts = [sec.get("body") or "" for sec in sections if str(sec.get("at")) in own_ats]
        else:
            texts = [main] + [sec.get("body") or "" for sec in sections]
        for text in texts:
            for clause, urls in _citation_clauses(text):
                https = [u for u in urls if u.startswith("https://")]
                if not https:
                    continue
                for cve in sorted({c.upper() for c in _CVE_ID_RE.findall(clause)}):
                    todo.append((e["id"], cve, https, clause.strip()))
        covered += [(e["id"], cve, *row) for row in _covered_checks(e, texts, _prior_body(e, updated_ids))
                    for cve in sorted({c.upper() for c in _CVE_ID_RE.findall(row[0])})]
    if not todo and not covered:
        ok("citation-cve", "no cited clause names a CVE id")
        return
    urls = sorted({u for _, _, us, _ in todo for u in us} | {u for row in covered for u in row[4] + row[5]})
    print(f"  ... fetching {len(urls)} cited page(s) for the CVE-citation check ...")
    bodies = _page_skeletons(urls, run_id)
    flagged, elsewhere, unreadable, matched = [], [], 0, 0
    for eid, cve, us, clause in todo:
        readable = [b for u in us for b in bodies.get(u) or []]
        if not readable or any(not bodies.get(u) for u in us):
            # A clause citing a page no direct transport could read may carry
            # the id on exactly that page (a JS-rendered EUVD record beside a
            # GHSA that predates the CVE), so a miss on the others proves nothing.
            unreadable += 1
            continue
        # Exact id, not a prefix: "cve202620341" contains "cve20262034".
        pat = re.compile(re.escape(_quote_skeleton(cve)) + r"(?!\d)")
        if any(pat.search(b) for b in readable) or any(
                _cached_text_names_cve(u, run_id, cve) for u in us):
            matched += 1
        else:
            flagged.append((eid, cve, us, clause))
    for eid, cve, sent, labelled, cover, others in covered:
        pat = re.compile(re.escape(_quote_skeleton(cve)) + r"(?!\d)")
        verdict, page = _covered_verdict(
            labelled, cover, others, lambda u: bool(bodies.get(u)),
            lambda u: any(pat.search(b) for b in bodies[u]) or _cached_text_names_cve(u, run_id, cve))
        matched += verdict == "ok"
        unreadable += verdict == "unread"
        if verdict == "missing":
            flagged.append((eid, cve, cover, sent))
        elif verdict == "elsewhere":
            elsewhere.append((eid, cve, cover, sent, page))
    for eid, cve, us, clause, page in elsewhere:
        warn("citation-cve", f"{eid}: the citation that covers {clause[-110:]!r} is {', '.join(us)}, which does not "
                             f"mention {cve}. Another source does, cite that page: {page}")
    for eid, cve, us, clause in flagged:
        warn("citation-cve",
             f"{eid}: a clause naming {cve} cites {', '.join(us)}, which does not mention "
             f"{cve} ({clause[-110:]!r}). Cite the page that carries the id for that clause, "
             "or split the sentence so each citation vouches only for what its page states")
    if matched:
        ok("citation-cve", f"{matched} CVE mention(s) found on the page their clause cites")
    if unreadable:
        ok("citation-cve", f"{unreadable} CVE mention(s) not machine-checkable (no direct "
           "transport read the cited page, or it is an image-only PDF), left to the verifier")


# --- citation-token check -------------------------------------------
# Dates were the largest defect class of the 2026-11-29 audit's verifier loop
# (about 9 of 28 findings: a page's update-post date written as a release
# date, an advisory revision date written as a fix date, a date no cited page
# states, a date carried over by arithmetic), and every one of them is
# checkable against the page body the gate already caches. Versions and CVSS
# scores are the same shape. Checking them here, before the first verifier
# spawn, turns a ~20-minute verifier iteration into a WARN line.

_MONTH_NAMES = {
    1: ("january", "jan", "januar", "janvier", "gennaio", "januari", "enero", "jänner"),
    2: ("february", "feb", "februar", "février", "fevrier", "febbraio", "februari", "febrero"),
    3: ("march", "mar", "märz", "maerz", "mars", "marzo", "maart"),
    4: ("april", "apr", "avril", "aprile", "abril"),
    5: ("may", "mai", "maggio", "mei", "mayo"),
    6: ("june", "jun", "juni", "juin", "giugno", "junio"),
    7: ("july", "jul", "juli", "juillet", "luglio", "julio"),
    8: ("august", "aug", "août", "aout", "agosto", "augustus"),
    9: ("september", "sep", "sept", "septembre", "settembre", "septiembre"),
    10: ("october", "oct", "oktober", "octobre", "ottobre", "octubre", "okt"),
    11: ("november", "nov", "novembre", "noviembre"),
    12: ("december", "dec", "dezember", "décembre", "decembre", "dicembre", "diciembre", "dez"),
}
_EN_MONTHS = "january|february|march|april|may|june|july|august|september|october|november|december"
_EN_MONTHS_ABBR = "jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec"
_MONTH_NUM = {n: i for i, names in _MONTH_NAMES.items() for n in names[:2]} | {"sept": 9}
_TOK_DATE_ISO_RE = re.compile(r"(?<![\d-])(20\d{2})-(\d{2})-(\d{2})(?![\d])")
_TOK_DATE_MDY_RE = re.compile(
    rf"\b({_EN_MONTHS}|(?:{_EN_MONTHS_ABBR})\.?)\s+(\d{{1,2}})(?:st|nd|rd|th)?\b(?:,?\s+(20\d{{2}}))?", re.I)
_TOK_DATE_DMY_RE = re.compile(
    rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s+({_EN_MONTHS}|(?:{_EN_MONTHS_ABBR})\.?)\b(?:,?\s+(20\d{{2}}))?", re.I)
_TOK_VERSION_RE = re.compile(r"(?<![\w.])(\d+\.\d+\.\d+(?:\.\d+)?)(?![\w.]*\d)")
_TOK_CVSS_RE = re.compile(r"\bCVSS(?:\s*v?\d(?:\.\d)?)?(?:\s+(?:base\s+)?score)?(?:\s+of)?[\s:]+(\d{1,2}\.\d)\b",
                          re.I)
# A date the entry states about its own reading ("as of 2026-12-02", "checked
# on …") is the run's observation, not a claim the cited page makes.
_TOK_OWN_READ_RE = re.compile(r"(?:as of|checked(?: on)?|read on|retrieved(?: on)?|"
                              r"at the time of (?:writing|reading)|by)\s*$", re.I)
# A clause that says a value is ABSENT from the page ("9.2.29 appears in
# neither list", "the bulletin names no fix date") legitimately states a value
# the page does not carry.
_TOK_ABSENCE_RE = re.compile(r"\b(?:neither|nor|not (?:listed|named|mentioned|on|in|stated|given)|"
                             r"absent|missing|omits?|omitted|does not (?:list|name|mention|say|state|give)|"
                             r"do not (?:appear|list)|no (?:date|version|fix date))\b", re.I)
_RELEASE_VERB_RE = re.compile(r"\b(?:released|shipped|fixed|patched|published|issued|"
                              r"made available|rolled out|disclosed)\b", re.I)
_REVISION_CTX_RE = re.compile(r"revision|revised|last updated|updated on|update history|"
                              r"modified|change ?log|version history|\bupdated?\b", re.I)
_RELEASE_CTX_RE = re.compile(r"initial|first published|original(?:ly)? (?:published|release)|"
                             r"release date|published|publication date|date released", re.I)


def _date_renderings(y: str | None, m: int, d: int) -> list[str]:
    """Lower-case renderings of one calendar date a page may use."""
    out = []
    for name in _MONTH_NAMES.get(m, ()):
        out += [f"{name} {d}", f"{name}. {d}", f"{d} {name}", f"{d}. {name}", f"{d}er {name}",
                f"{name} {d:02d}", f"{d:02d} {name}", f"{d:02d}. {name}"]
    if y:
        for name in _MONTH_NAMES.get(m, ())[:2]:
            out += [f"{y}-{name}-{d}", f"{y}-{name}-{d:02d}", f"{d}-{name}-{y}", f"{d:02d}-{name}-{y}"]
        out += [f"{y}-{m:02d}-{d:02d}", f"{d}.{m}.{y}", f"{d:02d}.{m:02d}.{y}",
                f"{m}/{d}/{y}", f"{m:02d}/{d:02d}/{y}", f"{y}/{m:02d}/{d:02d}",
                f"{d:02d}/{m:02d}/{y}", f"{y}{m:02d}{d:02d}", f"{y}-{m}-{d}",
                # day-first with hyphens, NCSC-NL's revision tables ("12-08-2026 09:37"), 2026-12-20 audit
                f"{d:02d}-{m:02d}-{y}",
                # CJK pages (Trend Micro Japan's revision table "2026年12月17日"), 2026-12-20 audit
                f"{y}年{m}月{d}日", f"{y}年{m:02d}月{d:02d}日", f"{y}년 {m}월 {d}일"]
    out += [f"{m}月{d}日"]
    return out


def _clause_tokens(clause: str) -> list[tuple[str, str, object]]:
    """[(kind, display, payload)] for the dates, versions and CVSS scores a
    clause states. Dates carry (y, m, d)."""
    toks: list[tuple[str, str, object]] = []
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", clause)  # link labels only
    text = re.sub(r"https?://\S+", " ", text)
    for mm in _TOK_DATE_ISO_RE.finditer(text):
        if _TOK_OWN_READ_RE.search(text[:mm.start()][-30:]):
            continue
        y, mo, d = mm.group(1), int(mm.group(2)), int(mm.group(3))
        if 1 <= mo <= 12 and 1 <= d <= 31:
            toks.append(("date", mm.group(0), (y, mo, d, mm.start())))
    for rx, order in ((_TOK_DATE_MDY_RE, "md"), (_TOK_DATE_DMY_RE, "dm")):
        for mm in rx.finditer(text):
            if _TOK_OWN_READ_RE.search(text[:mm.start()][-30:]):
                continue
            mon_s, day_s = (mm.group(1), mm.group(2)) if order == "md" else (mm.group(2), mm.group(1))
            mo = _MONTH_NUM.get(mon_s.lower().rstrip("."))
            d = int(day_s)
            if not mo or not 1 <= d <= 31:
                continue
            # "May 5" is a date; "may 5 percent" is not — require a capital month.
            if mon_s.lower() == "may" and not mon_s[0].isupper():
                continue
            toks.append(("date", mm.group(0), (mm.group(3), mo, d, mm.start())))
    for mm in _TOK_VERSION_RE.finditer(text):
        toks.append(("version", mm.group(1), mm.group(1)))
    for mm in _TOK_CVSS_RE.finditer(text):
        toks.append(("cvss", f"CVSS {mm.group(1)}", mm.group(1)))
    return toks


def _cached_page_texts(url: str, run_id: str) -> list[str]:
    """Lower-cased texts of the cached bodies of `url` (raw page with tags,
    the tag-stripped page, the extract): raw keeps <time datetime=…> and
    JSON-LD dates that the stripped text loses."""
    import hashlib
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    out = []
    for mode in _CACHE_MODES:
        path = WORK_DIR / run_id / "quote-bodies" / f"{key}.{mode}.txt"
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        txt = _page_text(raw, mode)
        if not txt:
            continue
        if mode == "html":
            out.append(re.sub(r"\A<!-- [^\n]* -->\n", "", raw).lower())
        out.append(" ".join(txt.split()).lower())
    return out


# The cached transports the page checks read (`jina` and `url` too, so
# a page only the reader renders is checked against what the reader read
# instead of failing as an empty shell or being skipped as unread).
_CACHE_MODES = ("html", "extract", "pdf", "jina", "url")


def _token_on_pages(kind: str, payload, texts: list[str]) -> bool:
    if kind == "date":
        y, mo, d, _ = payload
        rends = _date_renderings(y, mo, d)
        # "5 December" in the entry, 2026-12-05 on the page (Unit 42's notes, 2026-12-27 audit)
        if not y and any(re.search(rf"(?<![\d-])20\d\d-{mo:02d}-{d:02d}(?!\d)", t) for t in texts):
            return True
        for t in texts:
            for r in rends:
                for mm in re.finditer(re.escape(r), t):
                    before = t[mm.start() - 1] if mm.start() else " "
                    after = t[mm.end()] if mm.end() < len(t) else " "
                    if not before.isdigit() and not after.isdigit():
                        return True
        return False
    if kind in ("version", "cvss", "whole-version"):
        # A digit, or a digit and a dot, before the token makes it part of a longer
        # number; a letter prefix does not (F5 prints NGINX Plus as `PLS.37.3.1.1`).
        # The value of a structured key is one whole version, so a dot and a digit
        # after it make another one too: "1.1" is not on a page that prints "1.1.5".
        pat = re.compile(r"(?<![\d])(?<!\d\.)" + re.escape(str(payload))
                         + (r"(?![\d]|\.\d)" if kind == "whole-version" else r"(?![\d])"))
        if any(pat.search(t) for t in texts):
            return True
        if kind == "cvss" and str(payload).endswith(".0"):
            # a page may print a whole score without its decimal ("CVSS 10",
            # "score of 9", "10/10"): the integer counts in a score context
            # unless a decimal follows it
            n = re.escape(str(payload)[:-2])
            whole = re.compile(r"(?i)(?:\b(?:cvss(?:v[234](?:\.\d)?)?|score[ds]?|rated|severity)\b[^.\d\n]{0,24}"
                               r"(?<![\d.])" + n + r"(?![\d]|\.\d)|(?<![\d.])" + n + r"\s*/\s*10\b)")
            return any(whole.search(t) for t in texts)
        return False
    return True


def _date_only_in_revision_context(payload, texts: list[str]) -> bool:
    """True when every occurrence of the date on the pages sits in a
    revision / update context and none in a release / publication context."""
    y, mo, d, _ = payload
    rends = _date_renderings(y, mo, d)
    seen = rev = 0
    for t in texts:
        for r in rends:
            for mm in re.finditer(re.escape(r), t):
                before = t[mm.start() - 1] if mm.start() else " "
                after = t[mm.end()] if mm.end() < len(t) else " "
                if before.isdigit() or after.isdigit():
                    continue
                ctx = t[max(0, mm.start() - 160):mm.start()]
                seen += 1
                if _RELEASE_CTX_RE.search(ctx[-60:]):
                    return False
                if _REVISION_CTX_RE.search(ctx[-80:]):
                    rev += 1
    return seen > 0 and rev == seen


def _changed_main_paragraphs(entry: dict, content_root: Path) -> list[str] | None:
    """Main-analysis paragraphs of an updated entry that its committed (HEAD)
    copy does not carry verbatim; None when HEAD has no copy."""
    rel = f"entries/{entry['id']}.md"
    try:
        proc = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True,
                              text=True, cwd=content_root, timeout=15)
    except Exception:
        return None
    if proc.returncode != 0:
        return None
    try:
        _fm, body = cm.split_frontmatter(proc.stdout)
    except Exception:
        return None
    old_main, _ = cm.split_update_sections(body)
    old = {" ".join(p.split()) for p in re.split(r"\n\s*\n", old_main)}
    new_main, _ = cm.split_update_sections(entry.get("body") or "")
    return [p for p in re.split(r"\n\s*\n", new_main) if " ".join(p.split()) not in old]


def check_citation_tokens(run_entries: list[dict], run_id: str, *, skip: bool,
                          updated_ids: set[str] | None = None,
                          content_root: Path = ROOT) -> None:
    """Every date, version and CVSS score a cited clause of this run's text
    states appears on a page that clause cites, and a release-verb
    clause does not date a release by a revision-history date.

    Scope: a new entry's whole body; on an updated entry the sections this run
    wrote plus the main-analysis paragraphs it changed against HEAD. Pages come
    from the shared body cache (`work/<run-id>/quote-bodies/`, written by the
    bridge with `--run` and by the other page checks); a clause whose pages are
    not all cached is skipped as unverifiable. Dates the text states about its
    own reading ("as of 2026-12-02") are exempt. WARN: fix the date to what the
    page states, cite the page that states it, or say what the page shows
    ("the advisory, revised on <date>, lists …")."""
    if skip:
        return
    todo: list[tuple[str, str, list[str]]] = []
    covered: list[tuple] = []  # (entry, sentence, labelled, covering pages, other pages)
    for e in run_entries:
        if e.get("migrated_from"):
            continue
        main, sections = cm.split_update_sections(e.get("body") or "")
        if updated_ids and e["id"] in updated_ids:
            own_ats = {str(r.get("at")) for r in (e.get("updates") or [])
                       if str(r.get("run_id") or "") == str(run_id)}
            texts = [sec.get("body") or "" for sec in sections if str(sec.get("at")) in own_ats]
            texts += _changed_main_paragraphs(e, content_root) or []
        else:
            texts = [main] + [sec.get("body") or "" for sec in sections]
        for text in texts:
            for clause, urls in _citation_clauses(text):
                https = [u for u in urls if u.startswith("https://")]
                if https and _clause_tokens(clause):
                    todo.append((e["id"], clause.strip(), https))
        covered += [(e["id"], *row) for row in _covered_checks(e, texts, _prior_body(e, updated_ids, content_root))
                    if _clause_tokens(row[0])]
    if not todo and not covered:
        ok("citation-tokens", "no cited clause of this run states a date, version or CVSS score")
        return
    urls = sorted({u for _, _, us in todo for u in us} | {u for row in covered for u in row[3] + row[4]})
    if not _CACHE_ONLY:
        print(f"  ... reading {len(urls)} cited page(s) for the citation-token check ...")
        _page_skeletons(urls, run_id)  # fills the cache; the check reads the cached text
    page_texts = {u: _cached_page_texts(u, run_id) for u in urls}
    missing, elsewhere, revision, checked, unreadable = [], [], [], 0, 0
    for eid, clause, us in todo:
        if any(not page_texts.get(u) for u in us):
            unreadable += 1
            continue
        texts = [t for u in us for t in page_texts[u]]
        if _TOK_ABSENCE_RE.search(clause):
            continue
        for kind, shown, payload in _clause_tokens(clause):
            checked += 1
            if not _token_on_pages(kind, payload, texts):
                missing.append((eid, kind, shown, us, clause))
            elif kind == "date" and _RELEASE_VERB_RE.search(clause) and \
                    _date_only_in_revision_context(payload, texts):
                revision.append((eid, shown, us, clause))
    for eid, sent, labelled, cover, others in covered:
        if _TOK_ABSENCE_RE.search(sent):
            continue
        for kind, shown, payload in _clause_tokens(sent):
            verdict, page = _covered_verdict(labelled, cover, others, lambda u: bool(page_texts.get(u)),
                                             lambda u: _token_on_pages(kind, payload, page_texts[u]))
            checked += verdict != "unread"
            unreadable += verdict == "unread"
            on_cover = [t for u in cover for t in page_texts.get(u) or []]
            if verdict == "missing":
                missing.append((eid, kind, shown, cover, sent))
            elif verdict == "elsewhere":
                elsewhere.append((eid, kind, shown, cover, sent, page))
            elif verdict == "ok" and kind == "date" and _RELEASE_VERB_RE.search(sent) \
                    and _token_on_pages(kind, payload, on_cover) and _date_only_in_revision_context(payload, on_cover):
                revision.append((eid, shown, cover, sent))
    for eid, kind, shown, us, clause, page in elsewhere:
        warn("citation-tokens", f"{eid}: the citation that covers {clause[-140:]!r} is {', '.join(us)}, which does not "
                                f"carry the {kind} {shown!r}. Another source does, cite that page: {page}")
    for eid, kind, shown, us, clause in missing:
        warn("citation-tokens",
             f"{eid}: the {kind} {shown!r} is not on the page its clause cites "
             f"({', '.join(us)}) — {clause[-140:]!r}. State what the cited page says, cite the "
             "page that states it, or drop the value (a date derived by arithmetic is not a "
             "date a source states)")
    for eid, shown, us, clause in revision:
        warn("citation-tokens",
             f"{eid}: {shown!r} dates a release/fix, but on {', '.join(us)} it appears only as a "
             f"revision or update date — {clause[-140:]!r}. Write \"the advisory, revised on "
             f"{shown}, lists …\" unless a page dates the release itself")
    if checked and not missing and not elsewhere and not revision:
        ok("citation-tokens", f"{checked} date/version/CVSS token(s) found on the page their clause cites")
    if unreadable:
        ok("citation-tokens", f"{unreadable} clause(s) cite a page the cache does not hold "
           "(not machine-checkable; left to the verifier)")


def _structured_versions(cve: dict) -> list[tuple[str, str]]:
    """[(key path, version)] of the structured versions of one cves[] row
    (`affected_ranges[]`, `fixed_versions[]`). The start "0" is no version of a
    page: it says "from the first version"."""
    out: list[tuple[str, str]] = []
    ranges = cve.get("affected_ranges")
    for n, r in enumerate(ranges if isinstance(ranges, list) else []):
        for k in ("introduced", "fixed", "last_affected"):
            v = r.get(k) if isinstance(r, dict) else None
            if isinstance(v, str) and v.strip() and v.strip() != "0":
                out.append((f"affected_ranges[{n}].{k}", v.strip()))
    fixed = cve.get("fixed_versions")
    out += [(f"fixed_versions[{n}]", v.strip()) for n, v in enumerate(fixed if isinstance(fixed, list) else [])
            if isinstance(v, str) and v.strip()]
    return out


# A whole value of a structured key is one version, whatever its form: the
# tokenizer of running text only sees versions of three parts or more.
_WHOLE_VERSION = "\x00version\x00"


def _field_version_texts(entry: dict) -> list[tuple[str, str]]:
    """[(field, text)] of the structured fields a defender patches from:
    `cves[].fixed` and `cves[].affected`, `actions[]`, `immediate_action`, and
    every version of `cves[].affected_ranges` and `.fixed_versions`, marked
    with `_WHOLE_VERSION` so that it is looked up as it stands."""
    out: list[tuple[str, str]] = []
    for i, c in enumerate(entry.get("cves") or []):
        if not isinstance(c, dict):
            continue
        for k in ("fixed", "affected"):
            v = c.get(k)
            for t in (v if isinstance(v, list) else [v]):
                if isinstance(t, str) and t.strip():
                    out.append((f"cves[{i}].{k}", t))
        out += [(f"cves[{i}].{where}", _WHOLE_VERSION + v) for where, v in _structured_versions(c)]
        # The score too. A verifier F14 class (a score no cited page
        # prints): over the 141 scores of November and December entries whose
        # cited pages this container had cached, 60 were on a readable page and
        # none was missing, 81 sat behind an unreadable one.
        score = c.get("cvss")
        if isinstance(score, (str, int, float)) and str(score).strip():
            out.append((f"cves[{i}].cvss", f"CVSS {str(score).strip()}"))
    for i, a in enumerate(entry.get("actions") or []):
        t = a if isinstance(a, str) else (a.get("text") or a.get("action")) if isinstance(a, dict) else None
        if isinstance(t, str) and t.strip():
            out.append((f"actions[{i}]", t))
    if isinstance(entry.get("immediate_action"), str) and entry["immediate_action"].strip():
        out.append(("immediate_action", entry["immediate_action"]))
    return out


def _head_field_texts(entry: dict, content_root: Path) -> set[tuple[str, str]] | None:
    rel = f"entries/{entry['id']}.md"
    try:
        proc = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True,
                              text=True, cwd=content_root, timeout=15)
        if proc.returncode != 0:
            return None
        fm_text, _body = cm.split_frontmatter(proc.stdout)
        fm = cm.parse_yaml_subset(fm_text)
    except Exception:
        return None
    return set(_field_version_texts(fm)) if isinstance(fm, dict) else None


def check_field_tokens(run_entries: list[dict], run_id: str, *, skip: bool,
                       updated_ids: set[str] | None = None,
                       content_root: Path = ROOT) -> None:
    """Every version a fix field states is on one of the entry's cited pages. `cves[].fixed` and
    `.affected`, `actions[]` and
    `immediate_action` are what a defender patches from, and they carry no
    inline citation, so `citation-tokens` never saw them: the fixes a fire
    makes after its last verifier pass (released builds added to a fixed
    list, a branch moved) reached the brief unchecked. Scope: a new entry's
    fields, an updated entry's fields that differ from HEAD. Pages come from
    the shared cache like the other page checks. A version missing from the
    readable pages of an entry with an unreadable cited page is left
    unverifiable, since it may sit on that one. Measured 2026-12-02 on the
    48 entries discovered 11-22 to 12-02: 391 version tokens and no false
    miss. Over every entry active in that window it found one real gap, a
    vCenter action naming build 9.0.2.0300, which only an advisory the entry
    does not cite carries. WARN: state the version as a cited page gives it,
    cite the page that does, or drop it."""
    if skip:
        return
    todo: list[tuple[str, str, str, list, list[str]]] = []
    for e in run_entries:
        if e.get("migrated_from"):
            continue
        fields = _field_version_texts(e)
        if updated_ids and e["id"] in updated_ids:
            old = _head_field_texts(e, content_root)
            if old is not None:
                fields = [f for f in fields if f not in old]
        urls = [src.get("url") for src in e.get("sources") or []
                if isinstance(src, dict) and str(src.get("url") or "").startswith("https://")]
        for field, text in fields:
            if text.startswith(_WHOLE_VERSION):
                text = text[len(_WHOLE_VERSION):]
                toks = [("whole-version", text, text.lower())]   # the cached pages are lower case
            else:
                toks = [t for t in _clause_tokens(text) if t[0] in ("version", "cvss")]
            if toks and urls:
                todo.append((e["id"], field, text, toks, urls))
    if not todo:
        ok("field-tokens", "no fix field of this run states a version")
        return
    urls = sorted({u for *_, us in todo for u in us})
    if not _CACHE_ONLY:
        print(f"  ... reading {len(urls)} cited page(s) for the field-token check ...")
        _page_skeletons(urls, run_id)
    page_texts = {u: _cached_page_texts(u, run_id) for u in urls}
    missing, checked, unverifiable = [], 0, 0
    for eid, field, text, toks, us in todo:
        texts = [t for u in us for t in page_texts.get(u) or []]
        blind = any(not page_texts.get(u) for u in us)
        for kind, shown, payload in toks:
            if _token_on_pages(kind, payload, texts):
                checked += 1
            elif blind:
                unverifiable += 1
            else:
                checked += 1
                missing.append((eid, field, shown, text))
    for eid, field, shown, text in missing:
        warn("field-tokens",
             f"{eid}: {field} states {'score' if shown.startswith('CVSS') else 'version'} {shown!r}, "
             f"which none of the entry's cited pages carries — {text[:140]!r}. State it as a cited "
             "page gives it, cite the page that does (the CNA or EUVD record for a score), or drop it")
    if checked and not missing:
        ok("field-tokens", f"{checked} version(s) and score(s) in fix fields found on the entry's cited pages")
    if unverifiable:
        ok("field-tokens", f"{unverifiable} version(s) or score(s) not on the readable pages of an entry with an "
           "unreadable cited page (not machine-checkable; left to the verifier)")


_FETCH_SOURCE_MOD = None


def _fetch_source_tool():
    global _FETCH_SOURCE_MOD
    if _FETCH_SOURCE_MOD is None:
        spec = importlib.util.spec_from_file_location("ctipilot_fetch_source",
                                                      ROOT / "tools" / "fetch_source.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _FETCH_SOURCE_MOD = mod
    return _FETCH_SOURCE_MOD


def _visible_page_text(raw_html: str, extract: str | None) -> str:
    """What a reader of the page sees: the raw HTML without scripts, styles,
    `<meta>` tags and markup, plus the trafilatura text without its metadata
    block. Metadata dates (JSON-LD, `<meta>`, the extract's date lines) are
    deliberately absent: `source-date` asks whether a cited date is one the
    page prints, or one only its metadata carries."""
    import html as _html
    body = re.sub(r"\A<!-- [^\n]* -->\n", "", raw_html or "")
    body = re.sub(r"(?is)<(script|style|noscript|template)\b.*?</\1\s*>", " ", body)
    body = re.sub(r"(?is)<meta\b[^>]*>", " ", body)
    body = _html.unescape(re.sub(r"<[^>]+>", " ", body))
    ext = re.sub(r"\A<!-- [^\n]* -->\n", "", extract or "")
    if ext.startswith("---\n"):
        end = ext.find("\n---", 4)
        ext = ext[end + 4:] if end >= 0 else ext
    return " ".join((body + " " + ext).split()).lower()


_STAMP_REV_BEFORE = re.compile(r"(?:last\s+)?(?:updated|modified|revised|revision|aktualisiert|"
                               r"ge(?:ä|ae)ndert|mis\s+(?:à|a)\s+jour|aggiornato)\W*(?:on|am|le|il)?\W*$", re.I)
_STAMP_REV_AFTER = re.compile(r"^\W{0,3}(?:\d{1,2}[:.]\d{2}\W*(?:uhr|h)?\W*)?(?:aktualisiert|ge(?:ä|ae)ndert)", re.I)


def date_stamp_kind(y: int, mo: int, d: int, visible: str) -> str:
    """How a page prints one date: "absent" (only its metadata carries it),
    "revision-only" (every occurrence is labelled as an update stamp:
    "Updated: December 1, 2026", "last modified 20 November 2026",
    "27.11.2026 - 15:46 Uhr aktualisiert"), or "other" (a publication label,
    a changelog row, a date in the prose)."""
    kinds = set()
    for r in _date_renderings(str(y), mo, d):
        for mm in re.finditer(re.escape(r), visible):
            before = visible[mm.start() - 1] if mm.start() else " "
            after = visible[mm.end()] if mm.end() < len(visible) else " "
            if before.isdigit() or after.isdigit():
                continue
            pre, post = visible[max(0, mm.start() - 40):mm.start()], visible[mm.end():mm.end() + 30]
            if _STAMP_REV_BEFORE.search(pre) or _STAMP_REV_AFTER.search(post):
                kinds.add("revision")
            else:
                kinds.add("other")
    if not kinds:
        return "absent"
    return "revision-only" if kinds == {"revision"} else "other"


def source_date_problem(cited: str, dates: dict) -> str | None:
    """Why a `sources[].date` disagrees with the dates its page marks about
    itself (`fetch_source.page_dates`), or None. Only a page that marks a
    publication day is judged. One day apart is a timezone, not a defect
    (40 sources of 2026-11-24 to 12-02: two such pairs, both correct). A
    cited date that is the page's modification stamp, or two or more days
    from its publication date, is the defect: Onapsis cited 2026-12-01
    (modified) for a page published 2026-11-25, Equinor 2026-11-20 for 11-17."""
    from datetime import date as _date
    pub = dates.get("published")
    if not pub or len(pub[0]) != 10 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cited or ""):
        return None
    if cited == pub[0]:
        return None
    mod = dates.get("modified")
    if mod and mod[0] == cited:
        return (f"{cited} is the page's modification date ({mod[1]}); it was published "
                f"{pub[0]} ({pub[1]})")
    try:
        gap = abs((_date.fromisoformat(cited) - _date.fromisoformat(pub[0])).days)
    except ValueError:
        return None
    if gap >= 2:
        return f"the page marks its publication as {pub[0]} ({pub[1]}), {gap} days from {cited}"
    return None


def check_source_dates(run_entries: list[dict], run_id: str, *, skip: bool,
                       updated_entries: list[dict] | None = None,
                       content_root: Path = ROOT) -> None:
    """Every `sources[].date` this run wrote is the publication date its page
    marks. A new entry's sources and the sources an update added are
    read from the shared body cache (raw HTML, where JSON-LD and `<meta>`
    dates live). Inline citation dates must match `sources[].date` already
    (`entry-shape`), so one check covers both. WARN: cite the publication
    date, and write a revision as "revised on <date>" in the prose."""
    if skip:
        return
    import hashlib
    updated_ids = {e["id"] for e in (updated_entries or [])}
    todo: list[tuple[str, str, str]] = []
    for e in run_entries:
        if e.get("migrated_from"):
            continue
        old = _committed_source_dates(e, content_root) if e["id"] in updated_ids else None
        counts: dict[str, int] = {}
        for sr in e.get("sources") or []:
            if isinstance(sr, dict):
                counts[str(sr.get("url") or "")] = counts.get(str(sr.get("url") or ""), 0) + 1
        for sr in e.get("sources") or []:
            if not isinstance(sr, dict):
                continue
            url, cited = str(sr.get("url") or ""), str(sr.get("date") or "")
            if not url.startswith("https://") or not cited or urlsplit(url).path.lower().endswith(".pdf"):
                continue
            if (old is not None and old.get(url) == cited) or counts.get(url, 0) > 1:
                # an unchanged older source was checked when it was published, and
                # an entry citing one living page per revision dates each revision.
                # A date the update moved is checked (2026-12-17 retro R5: CCCS and
                # MSRC sources re-dated to the page's revision stamp)
                continue
            todo.append((e["id"], url, cited))
    if not todo:
        ok("source-date", "no source of this run carries a date to check")
        return
    urls = sorted({u for _, u, _ in todo})
    if not _CACHE_ONLY:
        _page_skeletons(urls, run_id)
    fs = _fetch_source_tool()
    found: dict[str, tuple[dict, list[str]] | None] = {}
    for u in urls:
        key = hashlib.sha1(u.encode("utf-8")).hexdigest()[:16]
        base = WORK_DIR / run_id / "quote-bodies"
        try:
            raw = (base / f"{key}.html.txt").read_text(encoding="utf-8", errors="replace")
        except OSError:
            found[u] = None
            continue
        try:
            ext = (base / f"{key}.extract.txt").read_text(encoding="utf-8", errors="replace")
        except OSError:
            ext = None
        found[u] = (fs.page_dates(raw), [_visible_page_text(raw, ext)])
    bad, judged, unread = 0, 0, 0
    for eid, url, cited in todo:
        got = found.get(url)
        if got is None:
            unread += 1
            continue
        dates, visible = got
        if dates.get("published"):
            judged += 1
        why = source_date_problem(cited, dates)
        if why:
            y, mo, d = (int(x) for x in cited.split("-"))
            kind = date_stamp_kind(y, mo, d, visible[0])
            if kind == "other":
                continue  # the page prints the cited date itself (a changelog row, a dated statement)
            py, pm, pd = (int(x) for x in dates["published"][0].split("-"))
            if date_stamp_kind(py, pm, pd, visible[0]) == "absent":
                continue  # a publication date only the metadata carries is weaker than what the page prints
            why += ("; the page prints it only as an update stamp" if kind == "revision-only"
                    else "; the page prints it nowhere, only its metadata or nothing carries it")
        if why:
            bad += 1
            warn("source-date", f"{eid}: sources[] dates {url} {cited}, but {why}. Cite the "
                 "publication date in sources[] and every inline citation, and write a later "
                 "revision as \"revised on <date>\" in the prose")
    if not bad:
        ok("source-date", f"{judged} source date(s) match the publication date their page marks"
           + (f"; {len(todo) - judged - unread} page(s) mark none" if len(todo) - judged - unread else "")
           + (f"; {unread} not in the cache" if unread else ""))


def check_evidence_binding(run_entries: list[dict]) -> None:
    """Every evidence[] quote's `publisher` should bind back to one of the
    entry's sources[].publisher or closed_sources[].provider (case-
    insensitive substring either way, so 'Talos' binds to 'Cisco Talos').
    WARN — the shape itself (quote + publisher present) is validate_entry's
    concern; content correctness (does the source actually say the quote?)
    stays with the verifier's F13-F15."""
    unbound: list[str] = []
    bound = 0
    for e in run_entries:
        pubs = {str(s.get("publisher") or "").strip().lower()
                for s in (e.get("sources") or []) if isinstance(s, dict)}
        pubs |= {str(c.get("provider") or "").strip().lower()
                 for c in (e.get("closed_sources") or []) if isinstance(c, dict)}
        pubs.discard("")
        for ev in e.get("evidence") or []:
            if not isinstance(ev, dict):
                continue
            p = str(ev.get("publisher") or "").strip().lower()
            if not p:
                continue  # missing publisher is an entry-schema FAIL already
            if any(p in lbl or lbl in p for lbl in pubs):
                bound += 1
            else:
                unbound.append(
                    f"{e['id']}: evidence publisher {ev.get('publisher')!r} matches no "
                    f"sources[].publisher / closed_sources[].provider")
    if unbound:
        for u in unbound[:8]:
            warn("evidence-binding", u)
        if len(unbound) > 8:
            warn("evidence-binding", f"(+{len(unbound) - 8} more unbound quotes)")
    else:
        ok("evidence-binding",
           f"all {bound} evidence quote(s) bind to a listed publisher" if bound
           else "no evidence quotes in this run's entries")


def check_single_source_flags(run_entries: list[dict]) -> None:
    """Consistency between the `verification:` value and the national-CERT
    carve-out:
      - `single-source` on exactly one source whose host IS a national CERT
        → the entry almost certainly wants `single-source-national-cert`
        (the carve-out is a *stronger* guarantee and renders differently);
      - `single-source-national-cert` whose (first) source host is NOT a
        national-CERT host → the carve-out is claimed but unearned.
    The impossible combination (multi-source with < 2 sources) is a
    validate_entry FAIL and not re-checked here, but for one case it cannot
    see: a CVE record page is no second source, a FAIL too."""
    flagged: list[str] = []
    short = [e["id"] for e in run_entries if e.get("verification") == "multi-source" and not e.get("closed_sources")
             and len(counted_sources(e)) < 2 <= len(e.get("sources") or [])]
    for eid in short:
        fail("single-source-flag", f"{eid}: `multi-source`, but a CVE record never counts as a source and fewer than two "
             "others stand beside it: add a second independent source, or label the entry `single-source`")
    for e in run_entries:
        sources = counted_sources(e)
        ver = e.get("verification")
        host = _host_path(sources[0].get("url", ""))[0] if sources else ""
        if ver == "single-source" and len(sources) == 1 and not e.get("closed_sources") \
                and _host_is_national_cert(host):
            flagged.append(
                f"{e['id']}: verification: single-source but the sole source host ({host}) is a "
                f"national-CERT host — should this be single-source-national-cert?")
        if ver == "single-source-national-cert" and sources and not _host_is_national_cert(host):
            flagged.append(
                f"{e['id']}: verification: single-source-national-cert but source host ({host}) "
                f"is not on the national-CERT carve-out list")
    if flagged:
        for f_ in flagged:
            warn("single-source-flag", f_)
    elif not short:
        ok("single-source-flag",
           "verification values consistent with the national-CERT carve-out list")


def check_aggregator_only(run_entries: list[dict]) -> None:
    """An entry with ≥2 sources all from news-aggregator hosts meets the
    literal two-source bar but lacks any primary disclosure (vendor PSIRT,
    research-lab post, regulator filing, victim statement). WARN so the run
    record carries the reduced-confidence framing instead of silently
    accepting."""
    flagged: list[str] = []
    for e in run_entries:
        sources = counted_sources(e)
        if len(sources) < 2:
            continue
        hosts = [_host_path(s.get("url", ""))[0] for s in sources]
        if hosts and all(_host_is_aggregator(h) for h in hosts if h):
            flagged.append(
                f"{e['id']}: {len(sources)} sources, all news-aggregator hosts "
                f"({sorted(set(hosts))[:3]}) — re-pivot to a vendor / research-lab / regulator "
                f"primary, or note reduced confidence in the run record")
    if flagged:
        for f_ in flagged:
            warn("aggregator-only", f_)
    else:
        ok("aggregator-only", "no entry leans on news-aggregator hosts as its only sources")


# Action-item discipline: actions[] is the do-now surface feeding the rendered
# brief's aggregated § Action Items. It holds concrete, finding-derived,
# start-now tasks only, and empty is the normal case. These are the mechanical
# residue of the editorial bar (the verifier's F18 owns the judgment calls):
# list length and canonical generic-advice phrases. WARN severity, because
# genericity is not machine-decidable, so the gate never blocks on it.

# Lowercase substrings that mark canonical generic advice — true independently
# of any specific finding, so never an action item (cti-run.md Phase 4
# § actions[] rule 2). Deliberately short and unambiguous: this list flags
# the textbook phrases, not every weak action.
GENERIC_ACTION_PHRASES = (
    "enable mfa",
    "enable multi-factor",
    "patch regularly",
    "apply patches regularly",
    "keep systems up to date",
    "keep software up to date",
    "raise awareness",
    "user awareness",
    "security awareness training",
    "monitor for suspicious activity",
    "stay vigilant",
    "follow best practices",
    "review your security posture",
    "ensure backups",
    "defense in depth",
)


def check_actions_discipline(run_entries: list[dict]) -> None:
    """actions[] hygiene: WARN on a padded list (> 3 actions
    on one entry — near-certain body restatement per the Phase 4 do-now bar),
    on canonical generic-advice phrases, and on the same action string shipped
    verbatim by two entries of the run (the brief's § Action Items is a union
    — the reader sees the duplicate). Empty actions[] is always fine."""
    flagged: list[str] = []
    seen: dict[str, str] = {}
    total = 0
    for e in run_entries:
        actions = [a.strip() for a in (e.get("actions") or [])
                   if isinstance(a, str) and a.strip()]
        total += len(actions)
        if len(actions) > 3:
            flagged.append(
                f"{e['id']}: {len(actions)} action items — the do-now bar (cti-run.md "
                f"Phase 4 § actions[]) makes >3 near-certain body restatement; keep the "
                f"genuine start-now tasks, fold the rest into the body")
        for a in actions:
            low = a.lower()
            for phrase in GENERIC_ACTION_PHRASES:
                if phrase in low:
                    flagged.append(
                        f"{e['id']}: action {a[:80]!r} contains generic-advice phrase "
                        f"{phrase!r} — an action true independently of this finding is "
                        f"body content at best, never an action item")
                    break
            if a in seen and seen[a] != e["id"]:
                flagged.append(
                    f"{e['id']}: action duplicated verbatim from {seen[a]} — the rendered "
                    f"§ Action Items is a union over the window; state it once")
            seen.setdefault(a, e["id"])
    if flagged:
        for f_ in flagged:
            warn("action-items", f_)
    else:
        ok("action-items",
           f"{total} action item{'s' if total != 1 else ''} across "
           f"{len(run_entries)} entr{'y' if len(run_entries) == 1 else 'ies'} — "
           "no padded list, no generic-advice phrase, no verbatim duplicate")


LABELLED_LINES_FROM = (4, 64)
TRIAGE_QUESTION_FROM = (4, 170)
_LABEL_ORDER = ("Exposure", "Detection", "Triage", "Defender takeaway")
_LABEL_LINE_RE = re.compile(r"^\*\*(Exposure|Detection|Triage|Defender takeaway):\*\*", re.M)
LABEL_SENTENCES_FROM = (4, 122)
# Runs composed before v4.157 are never re-judged by the rules below.
REVIEW_2026_12_25_FROM = (4, 157)
# The checks of the 2026-12-26 architecture review judge runs of this version on.
ARCH_REVIEW_FROM = (4, 163)
# an update of an entry older than 30 days returns it on three cases only
FEED_AGE_FROM = (4, 165)
# the word budget and the change line (docs/adr/0042, 0043)
SHORT_ENTRY_FROM = (4, 159)
# a Detection line whose first clause says what no source gives ("the advisory
# states no ...", "no source publishes ..."), 12 of 111 lines 2026-11-27 to 12-25
_NEGATIVE_OPENING_RE = re.compile(
    r"^(?:(?:so |and )?there (?:is|are) (?:no|nothing)\b|(?:no|nothing|none of|neither)\b|"
    r"(?:[\w'\u2019.-]+\s+){0,8}?(?:gives?|names?|states?|publish(?:es)?|carr(?:y|ies)|describes?|lists?|"
    r"offers?|provides?|contains?|includes?|has|have)\s+(?:no|nothing|neither|none)\b)", re.I)


def _labelled_paragraphs(main: str) -> list[tuple[str, str]]:
    """(label, flattened text) for each labelled paragraph of a main analysis."""
    out = []
    for para in re.split(r"\n\s*\n", main or ""):
        m = re.match(r"\*\*(Exposure|Detection|Triage|Defender takeaway):\*\*\s*(.*)", para.strip(), re.S)
        if m:
            out.append((m.group(1), re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", " ".join(m.group(2).split()))))
    return out


# A bold opening that means the Detection label and is not the fixed string.
_NEAR_DETECTION_LABEL_RE = re.compile(r"(?mi)^[ \t]*(\*\*[ \t]*(?:detection|detecting|hunting|hunt)\b[^*\n]{0,40}\*\*:?)")


def _detection_form_defects(main: str) -> list[str]:
    """What keeps a Detection part from the form of docs/adr/0083: the label,
    at most one sentence of lead-in, then a list of `- <Class>: <sign>` items."""
    import word_budget as wb
    classes = ", ".join(sorted(c.replace("-", " ").capitalize() for c in wb.telemetry_classes()))
    out = []
    for label, text in wb.labelled(main):
        if label != "Detection":
            continue
        prose = wb.strip_code(text)
        first = wb.LIST_ITEM_RE.search(prose)
        if first is None:
            out.append("the `**Detection:**` part is a paragraph: write it as a list below the label, each item "
                       f"`- <Class>: <sign>` with its citation, the class one of: {classes}")
            continue
        lead = wb.split_sentences(wb.plain_prose(prose[:first.start()]))
        if len(lead) > 1:
            out.append(f"the `**Detection:**` list has a lead-in of {len(lead)} sentences: at most one (the period "
                       "to search), every sign stands in an item")
    # Each label once: with two, the site and the gate would have to guess which one is the Detection
    # part. Counted by both readers of labels, since the site also takes a bold `**Hunting …**` as one.
    if str(SITE_DIR) not in sys.path:
        sys.path.insert(0, str(SITE_DIR))
    import reader_view  # noqa: PLC0415
    parts = max(sum(1 for label, _ in wb.labelled(main) if label == "Detection"),
                sum(1 for run in reader_view.labelled_runs(main)[1] if run["kind"] == "detection"))
    if parts > 1:
        out.append(f"the main analysis has {parts} Detection parts (a second `**Detection:**` label, or bold words that "
                   "open with Detection or Hunting, which the site reads as one): merge them into one. One label, at "
                   "most one sentence of lead-in, and one list that holds every item")
    for near in _NEAR_DETECTION_LABEL_RE.findall(main):
        if not _LABEL_LINE_RE.match(near):
            out.append(f"a paragraph opens with `{near}`: the label is the fixed string `**Detection:**`, which the "
                       "site, the gate and triage agents read. Write it so, with the list below it")
    loose = [i["sign"] for i in wb.detection_items(main) if i["class"] is None]
    if loose:
        out.append(f"{len(loose)} Detection item(s) open with no telemetry class (\"{loose[0][:50]}\"): each item is "
                   f"`- <Class>: <sign>`, the class one of: {classes}. A product, a log name or an attack stage "
                   "goes into the sign")
    return out


def check_labelled_lines(run_entries: list[dict], new_ids: set[str],
                         run: dict[str, Any] | None, listed_ids: frozenset[str] | set[str] = frozenset()) -> None:
    """The actionability contract (cti-run.md Phase 4): every entry says what
    to decide or do (`**Defender takeaway:**`, or `actions[]` from v4.159 on,
    where a takeaway beside them repeats them), and the labelled lines it carries stand in
    the fixed order Exposure, Detection, Triage, Defender takeaway, each once.
    A new entry without it FAILs. An entry this fire updated WARNs,
    since the supersession sweep brings an older entry to the contract. A new
    entry with an exploited or KEV-listed CVE and no Detection line WARNs (68
    of 70 such entries from October to December carried one, and an exploited
    flaw always has a telemetry class). Otherwise Exposure, Detection and
    Triage stay source-dependent, so their absence is the verifier's call
    (F8), never the gate's. `listed_ids` are the entries first published from
    DETECTION_ITEMS_FROM on: their Detection part is a list, after at most one
    sentence of lead-in, and every item opens with a telemetry class of the
    taxonomy (`detection-items`, FAIL). No older entry is asked for the form."""
    v = _prompt_version_tuple((run or {}).get("prompt_version"))
    if v is None or v < LABELLED_LINES_FROM:
        ok("labelled-lines", "pre-v4.64 run, labelled-line gate not yet in force (informational)")
        return
    bad = 0
    for e in run_entries:
        main, _ = cm.split_update_sections(e.get("body") or "")
        seq = _LABEL_LINE_RE.findall(main)
        if "Defender takeaway" not in seq and not (v >= SHORT_ENTRY_FROM and e.get("actions")):
            bad += 1
            msg = (f"{e['id']}: no `**Defender takeaway:**` paragraph in the main analysis, "
                   + ("and no `actions[]`: one of the two says what the reader decides or does "
                      if v >= SHORT_ENTRY_FROM else "the decision that changes is required on every entry ") +
                   "(cti-run.md Phase 4 § The actionability contract)")
            (fail if e["id"] in new_ids else warn)("labelled-lines", msg)
        exploited = any(st in ("exploited", "cisa-kev")
                        for c in (e.get("cves") or []) if isinstance(c, dict)
                        for st in (c.get("status") if isinstance(c.get("status"), list)
                                   else [c.get("status")]))
        if e["id"] in new_ids and exploited and "Detection" not in seq:
            bad += 1
            warn("labelled-lines",
                 f"{e['id']}: a CVE is exploited or in KEV but the entry has no `**Detection:**` "
                 "paragraph: the telemetry class the cited mechanism shows in, and the post-patch "
                 "compromise check where patching does not evict (cti-run.md Phase 4 § The "
                 "actionability contract)")
        # One to three sentences each (cti-run.md Phase 4 § The
        # actionability contract). 9 of 147 December labelled lines ran to four
        # to six, and the 2026-12-10 NemesIIS Detection line drew a finding.
        # From v4.159 on `word-budget` bounds the words instead.
        if e["id"] in new_ids and LABEL_SENTENCES_FROM <= v < SHORT_ENTRY_FROM:
            for label, para in _labelled_paragraphs(main):
                n = len([x for x in _STATUS_SENT_RE.split(para) if x.strip()])
                if n > 3:
                    bad += 1
                    warn("labelled-lines",
                         f"{e['id']}: the `**{label}:**` paragraph runs to {n} sentences, the contract "
                         "allows one to three: keep the decision-bearing ones, the rest belong in the "
                         "narrative")
        if e["id"] in new_ids and v >= REVIEW_2026_12_25_FROM:
            for label, para in _labelled_paragraphs(main):
                if label == "Detection" and _NEGATIVE_OPENING_RE.search(para):
                    bad += 1
                    warn("labelled-lines",
                         f"{e['id']}: the `**Detection:**` paragraph opens with what no source gives "
                         f"({para[:70]!r}): start at the telemetry class the mechanism shows in, or drop "
                         "the line when there is none")
        if e["id"] in listed_ids:
            for msg in _detection_form_defects(main):
                bad += 1
                fail("detection-items", f"{e['id']}: {msg}")
        if seq != sorted(seq, key=_LABEL_ORDER.index) or len(seq) != len(set(seq)):
            bad += 1
            warn("labelled-lines",
                 f"{e['id']}: labelled lines {seq} out of the contract order "
                 "(Exposure, Detection, Triage, Defender takeaway) or repeated, "
                 "one paragraph each, in that order")
    # v4.170: the prompt asked for the Triage line and one entry in ten carried
    # it (36% in November). The question, not a duty: some signs have no twin.
    open_ = [e["id"] for e in run_entries if e["id"] in new_ids and v >= TRIAGE_QUESTION_FROM
             and {"Detection", "Triage"} & set(_LABEL_LINE_RE.findall(cm.split_update_sections(e.get("body") or "")[0])) == {"Detection"}]
    if open_:
        note("labelled-lines", f"{len(open_)} new entr{'y has' if len(open_) == 1 else 'ies have'} a Detection line and no Triage line: {', '.join(open_)}. "
             "Would a search for that sign also return normal activity? Then say which, and what separates the two. When nothing normal leaves the sign, leave the line out")
    if not bad:
        ok("labelled-lines", f"{len(run_entries)} entr{'y' if len(run_entries) == 1 else 'ies'} "
                             "carry the Defender takeaway, labels in contract order")


def check_closed_sources(run_entries: list[dict]) -> None:
    """closed_sources[] traceability hygiene. There is NO TLP gate: this
    pipeline never filters on TLP or a public/private flag — every file under
    intel/ is fair game to process. The one remaining concern is that a cited
    closed source should trace to a file under intel/<date>/ so the
    cold-reader verifier and the operator can find the referenced document
    (WARN — a citation referencing nothing on disk is unverifiable)."""
    intel_files = {p.name for p in INTEL_DIR.glob("*/*")} if INTEL_DIR.exists() else set()

    missing_refs: list[str] = []
    total = 0
    for e in run_entries:
        for cs in e.get("closed_sources") or []:
            if not isinstance(cs, dict):
                continue
            total += 1
            tag = f"{e['id']}: \"{str(cs.get('title') or '')[:40]}\""
            ref = str(cs.get("ref") or "")
            if intel_files:
                if not any(ref and ref in name for name in intel_files) \
                        and not any((str(cs.get("title") or "zzz")).lower()[:24]
                                    in name.lower() for name in intel_files):
                    missing_refs.append(f"{tag} ref {ref or cs.get('title', '')!r}")
            elif ref:
                missing_refs.append(f"{tag}: intel/ directory absent but ref cited")

    if missing_refs:
        warn("closed-source",
             f"{len(missing_refs)} closed-source citation(s) not traceable to a file "
             f"under intel/: " + "; ".join(missing_refs[:5]))
    else:
        ok("closed-source",
           f"{total} closed-source citation(s), all traceable to intel/" if total
           else "no closed-source citations in this run's entries")


def _rules_unread(doc: dict) -> str:
    """Why no rule decided in this fire: the loader's text from the fire's own file, else what the files of the configuration say
    now, else "". Then no lead and no due finding means nothing, and no check calls the fire settled."""
    if doc.get("rules_error"):
        return str(doc["rules_error"])
    import vuln_known  # late: only a run with a stream needs it
    try:
        vuln_known.shipped(), vuln_known.shipped_rules()
    except (OSError, ValueError) as exc:
        return str(exc) or type(exc).__name__
    return ""


def check_stream_leads(run_id: str, content_root: Path) -> None:
    """Every lead of the CVE stream (`tools/vuln.py stream`) ends as an entry, an update, covered or
    dropped with a reason. A run without the stream file gets nothing. A run whose rules could not be read says so."""
    path = content_root / "work" / run_id / "cve-stream.json"
    if not path.is_file():
        return
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
        leads, unread = doc["leads"], _rules_unread(doc)
        left = [f"{x['id']} {x.get('vendor') or ''} {x.get('product') or ''} ({', '.join(c['id'] for c in x['cves'][:3])})" for x in leads if not x.get("disposition")]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        warn("stream-leads", f"work/{run_id}/cve-stream.json cannot be read ({type(exc).__name__}): run `tools/vuln.py stream {run_id} --again`")
        return
    if unread:
        warn("stream-leads", f"the vulnerability rules could not be read, so no rule made an entry or a lead: {unread}. Repair the file (`python3 tools/vuln.py check` names "
                             f"what is wrong), then `python3 tools/vuln.py stream {run_id} --again`. What waited is still waiting")
    if left:
        warn("stream-leads", f"{len(left)} lead(s) without a disposition: {'; '.join(left[:15])}. Run `tools/vuln.py stream-close {run_id}`, "
                             "and give what stays open a `stream-drop` with its reason")
    elif not unread:
        ok("stream-leads", f"{len(leads)} leads, each with a disposition")


ADVISORIES_A_FIRE = 10


def check_rule_advisories(run_id: str, content_root: Path, entries: list[dict]) -> None:
    """The first ten computed advisories that are new or changed (`tools/vuln.py advisories`) each have an entry
    that names them in `rule_advisory.ids`, or a line that says what was tried. And the other way round: an id that
    this fire put into a `rule_advisory` block stands in this fire's file, because the block takes the entry past
    the relevance gate. Without a product in the profile there is no file, so no block of this fire can be right."""
    path = content_root / "work" / run_id / "advisories.json"
    mine = [e for e in entries if str(e.get("run_id") or "") == run_id or _entry_update_records(e, run_id)]
    named = {e["id"]: [str(i) for i in block["ids"]] for e in mine if isinstance(block := e.get("rule_advisory"), dict) and isinstance(block.get("ids"), list)}
    rows, broken = [], ""
    if path.is_file():
        try:
            rows = json.loads(path.read_text(encoding="utf-8"))["advisories"]
            due = [a for a in rows if a["state"] in ("new", "changed", "waiting")][:ADVISORIES_A_FIRE]
            # a changed advisory has an entry already: this fire must have written on it
            have = {i for ids in named.values() for i in ids}
            left = [f"{a['id']} {a['component']} ({', '.join(c['id'] for c in a['cves'][:3])})" for a in due
                    if a["id"] not in have and (a.get("wait") or {}).get("run") != run_id]
            rows = {a["id"] for a in rows}
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            rows, broken = [], type(exc).__name__
    made_up = []
    for entry_id, ids in named.items():
        if loose := [i for i in ids if i not in rows]:
            # an id the entry carried before this fire came from an earlier fire's file, and that fire's gate read it
            carried = {str(x) for ref in _fire_refs(run_id) if (b := _committed_entry(entry_id, ref)) for x in (b[0].get("rule_advisory") or {}).get("ids") or []} \
                if content_root == ROOT else set()
            loose = [i for i in loose if i not in carried]
        if loose:
            made_up.append(f"{entry_id} ({', '.join(loose)})")
    if made_up:
        why = "which cannot be read" if broken else "which this fire does not have" if not path.is_file() else "and no row there has the id"
        fail("rule-advisories", f"rule_advisory names what no rule about the attack surface made: {'; '.join(made_up)}. The ids come from work/{run_id}/advisories.json, {why}. "
                                "Remove the block and judge the entry like any other")
    if broken:
        warn("rule-advisories", f"work/{run_id}/advisories.json cannot be read ({broken}): run `python3 tools/vuln.py advisories {run_id}`")
    elif path.is_file() and left:
        warn("rule-advisories", f"{len(left)} computed advisor{'y' if len(left) == 1 else 'ies'} without an entry of this fire: {'; '.join(left)}. Write each by "
                                f"prompts/computed-advisory.md, or say what was tried: `python3 tools/vuln.py advisory-wait {run_id} <id> \"<tried>\"`")
    elif path.is_file() and not made_up:
        ok("rule-advisories", f"{len(due)} due, each with an entry of this fire or a reason to wait")


def check_rule_admissions(run_id: str, content_root: Path, entries: list[dict]) -> None:
    """Every due finding of the CVE stream (`tools/vuln.py stream`), which a rule with the action `entry` made, this fire was given ends in an entry of this
    fire that names it in `rule_admission.ids`, or in a word of `tools/vuln.py due`. The id alone settles nothing: every
    CVE of the finding stands in `cves[]` of an entry, as `stream-close` asks. And the other way round, as for
    `rule_advisory`: an id that this fire put into a block stands in this fire's file, because the block takes the
    entry past the relevance gate. `rule` in the block is the rule of a finding that the block names."""
    path = content_root / "work" / run_id / "cve-stream.json"
    mine = [e for e in entries if str(e.get("run_id") or "") == run_id or _entry_update_records(e, run_id)]
    named = {e["id"]: [str(i) for i in block["ids"]] for e in mine if isinstance(block := e.get("rule_admission"), dict) and isinstance(block.get("ids"), list)}
    due, rows, left, broken, unread = [], {}, [], "", ""
    if path.is_file():
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
            unread = _rules_unread(doc)  # check_stream_leads says it
            due = doc.get("due") or []
            rows = {x["id"]: str(x.get("rule") or "") for x in [*due, *(doc.get("due_carried") or [])]}  # one that waits for the next fire may be written now
            have, store = {i: entry_id for entry_id, ids in named.items() for i in ids}, {e["id"] for e in entries}
            held = {str(c.get("id")) for e in entries for c in e.get("cves") or [] if isinstance(c, dict)}
            for x in due:
                word, _, target = str(x.get("disposition") or "").partition(":")
                if word and word not in ("entry", "update"):
                    continue
                # a verifier can have dropped the entry since `stream-close` wrote the word
                by = have.get(x["id"]) or (target if target in store else "")
                lack = [str(c) for c in x["cves"] if str(c) not in held]
                if not by or lack:
                    left.append(f"{x['id']} {x.get('vendor') or ''} {x.get('product') or ''} ({', '.join(map(str, x['cves'][:3]))}{f': {by} lacks ' + ', '.join(lack[:5]) + ' in `cves[]`' if by else ''})")
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            due, rows, left, broken = [], {}, [], type(exc).__name__
    made_up = []
    for entry_id, ids in named.items():
        if loose := [i for i in ids if i not in rows]:
            # an id the entry carried before this fire came from an earlier fire's file, and that fire's gate read it
            carried = {str(x) for ref in _fire_refs(run_id) if (b := _committed_entry(entry_id, ref)) for x in (b[0].get("rule_admission") or {}).get("ids") or []} \
                if content_root == ROOT else set()
            loose = [i for i in loose if i not in carried]
        if loose:
            made_up.append(f"{entry_id} ({', '.join(loose)})")
    if made_up:
        why = "which cannot be read" if broken else "which this fire does not have" if not path.is_file() else "and no finding there has the id"
        fail("rule-admissions", f"rule_admission names what no rule admitted: {'; '.join(made_up)}. The ids come from `due` in work/{run_id}/cve-stream.json, {why}. "
                                "Remove the block and judge the entry like any other")
    if broken:
        warn("rule-admissions", f"the due findings in work/{run_id}/cve-stream.json cannot be read ({broken}): run `python3 tools/vuln.py stream {run_id} --again`")
    wrong = []
    for e in mine:
        rules = {rows.get(i) for i in named.get(e["id"], ())}
        if rules and rules.isdisjoint({None, ""}) and (said := str(e["rule_admission"].get("rule") or "")) not in rules:  # an id of an earlier fire has no row here, so its rule is not known
            wrong.append(f"{e['id']} says {said!r}, the finding {', '.join(sorted(rules))!r}")
    if wrong:
        warn("rule-admissions", f"rule_admission.rule is not the rule of the due finding: {'; '.join(wrong)}. Copy `rule` from `due` in work/{run_id}/cve-stream.json")
    if left and not broken:
        warn("rule-admissions", f"{len(left)} due finding{'' if len(left) == 1 else 's'} without an entry of this fire: {'; '.join(left)}. Compose each by prompts/rule-admitted.md, "
                                f"or record why not: `python3 tools/vuln.py due {run_id} <due-id> covered|wait|mismatch \"<note>\"`")
    elif path.is_file() and not made_up and not wrong and not broken and not unread:
        ok("rule-admissions", f"{len(due)} due, each with an entry of this fire or a recorded reason")


BACKLOG = "state/coverage_backlog.md"


def check_backlog_ids(run_id: str, content_root: Path, entries: list[dict], before: str | None) -> None:
    """A closed backlog row names an entry that exists. Read are the rows this fire closed: they are not in the
    committed file (`before`), or their last cell names this run."""
    path = content_root / BACKLOG
    if not path.is_file():
        return
    known = {e["id"] for e in entries} | {str(i) for e in entries for i in e.get("merged_from") or []}
    closed = path.read_text(encoding="utf-8").partition("\n## Struck")[2]
    old = set((before or "").splitlines())
    n, wrong = 0, []
    for row in (r for r in closed.splitlines() if r.startswith("| 2")):
        last = row.rstrip().rstrip("|").rsplit(" | ", 1)[-1]
        if run_id not in last and (before is None or row in old):
            continue
        n += 1
        wrong += [f"`{i}`" for i in re.findall(r"`(\d{4}-\d{2}-\d{2}/[a-z0-9][a-z0-9.-]*)`", last) if i not in known]
    if wrong:
        warn("backlog-ids", f"{BACKLOG}: a row this fire closed names {', '.join(sorted(set(wrong)))}, and no such entry exists. "
                            "Correct the id, or put the row back under ## Open when nothing was published")
    else:
        ok("backlog-ids", f"{n} row(s) closed by this fire, each entry id exists")


def check_cve_sync(scope_entries: list[dict], cves_seen: dict[str, Any] | None,
                   *, scope_label: str = "run") -> None:
    """Every CVE this scope's entries carry — structured cves[].id AND any
    `CVE-YYYY-NNNN…` string in an entry BODY (catches body-only CVEs the
    structured records missed) — must exist in state/cves_seen.json. The
    flat index is the dedup/rotation memory; an unsynced CVE silently
    re-qualifies as 'new' on the next run."""
    all_ids: dict[str, list[str]] = {}
    for e in scope_entries:
        ids = _entry_cve_ids(e) | set(CVE_RE.findall(str(e.get("body") or "")))
        for cid in ids:
            all_ids.setdefault(cid, []).append(e["id"])
    if not all_ids:
        ok("cve-sync", f"no CVEs in {scope_label} entries")
        return
    if not cves_seen:
        fail("cve-sync", "state/cves_seen.json unavailable for comparison")
        return
    seen_list = [c.get("id") for c in (cves_seen.get("cves") or []) if isinstance(c, dict)]
    seen_ids = set(seen_list)
    # One record per CVE: a second record for the same id (a hand merge or a
    # whole-file conflict resolution gone wrong) makes first_seen/last_seen
    # ambiguous and a structured merge silently keeps only one of the two.
    dupes = sorted({cid for cid in seen_list if seen_list.count(cid) > 1}) if len(seen_ids) != len(seen_list) else []
    if dupes:
        fail("cve-sync", f"cves_seen.json carries more than one record for {dupes[:8]} — merge them "
                         "(first_seen = earliest, last_seen = latest, title/url from the latest sighting)")
    missing = sorted(set(all_ids) - seen_ids)
    if missing:
        detail = "; ".join(f"{cid} (in {all_ids[cid][:2]})" for cid in missing[:8])
        more = f" (+{len(missing) - 8} more)" if len(missing) > 8 else ""
        fail("cve-sync", f"missing from cves_seen.json: {detail}{more}")
    else:
        ok("cve-sync", f"all {len(all_ids)} CVE(s) in {scope_label} entries are in cves_seen.json")


def _triage_kinds(profile: dict[str, Any] | None) -> set[str]:
    """The entry kinds classified with the vulnerability-triage scheme
    (org_triage) rather than the Admiralty intel classification. Config-driven
    (`classification.triage_kinds`); defaults to {vulnerability}."""
    cl = (profile or {}).get("classification") or {}
    tk = cl.get("triage_kinds")
    if isinstance(tk, list) and tk:
        return {str(k) for k in tk}
    return {"vulnerability"}


def _triage_scheme_configured(profile: dict[str, Any] | None) -> bool:
    """Whether the org profile defines vulnerability-triage categories. The
    triage-kind exemption from the Admiralty classification applies ONLY
    while a scheme exists — with none configured, triage kinds carry the
    Admiralty block like every other kind (no entry ships unrated)."""
    vt = (profile or {}).get("vulnerability_triage") or {}
    return any(isinstance(c, dict) and c.get("id") for c in (vt.get("categories") or []))


# A run record from before this day (prompt v4.1) is checked for its structure
# only (`content_model.validate_run_record`). Its fire worked with another
# verifier setup, another iteration cap and other counters, a record never
# changes after its fire, and no rule here is written for that time.
JUDGED_FROM = "2026-08-28"
# Entries whose fire ran this version or later always carry a rating and, on a
# behavior kind, an ATT&CK mapping, whatever happened to them since
# (`check_store_ratings`). 17 older entries were published without a rating.
RATING_ENFORCED_FROM = (3, 18)
VERIFIER_ITERATION_CAP = 8
# Runs have no time limit (operator directive 2026-09-29): a fire takes as long as its work needs.
# What this still catches is the
# stall class, a container that hung rather than worked (76.8 h and 53.2 h
# are on record): a fire still going a day later has stalled. Surface it,
# never a FAIL, the record itself is the forensic evidence.
RUNAWAY_RUN_SECONDS = 24 * 3600

# The one validate_run_record error that carries store severity under --all.
# Kept as a constant rather than inlined so the string stays pinned to
# site/content_model.py's wording; see the --all run-record loop for why.
_EMPTY_VERIFIER_BLOCK = "verification.iterations missing or empty"
# A verifier iteration's truth/editorial/advisory counters must sum to
# the length of its own `findings[]` list (`check_verification_counters`). The
# counters are what the residual arithmetic, the double-CLEAN gate and every
# audit's convergence review actually read, so a transcription slip rewrites
# what a run reports about its own verification. Measured store-wide by the
# 2026-09-20 audit: 118 of 748 iterations on 60 of 181 records, both
# directions. Records from before this version are immutable history and are exempt entirely
# — not a FAIL, not a WARN — so `--all` stays at zero for drift no fix can
# reach; run scope FAILs, so no future fire ships a mismatch.
VERIFIER_COUNTERS_FROM = (4, 11)

# ATT&CK completeness by kind: these kinds inherently describe attacker
# behavior (a campaign, an intrusion, an exploitable vulnerability's access
# vector), so an empty `techniques[]` is a composition defect, never a
# judgment call, with one exception: a routine incident on the constituency
# whose sources state no behavior (`_constituency_incident`).
# Research/annual-report usually map but may legitimately
# carry no TTP content (statistics, governance) → WARN. Policy entries may
# map nothing at all. An outage maps nothing by definition (`check_outage_form`).
# A changelog record
# must declare everything its fire changed, dedup reaches same-run twins and
# primary-URL republication, reader text carries no em dash / KEV deadline /
# pipeline narration, and the run record's counters and clock are internally
# consistent. Gated so re-checking an older run record reports what its own
# prompt version promised, not rules written after it.
SETUP_REVIEW_FROM = (4, 17)

ATTACK_REQUIRED_KINDS = {"threat", "incident", "vulnerability"}
ATTACK_EXPECTED_KINDS = {"research", "annual-report"}


FLOOR_PROSE_WORDS = 120  # Two sentences plus the transfer ground
_FLOOR_LABEL_RE = re.compile(r"^\*\*(Exposure|Detection|Triage|Defender takeaway):\*\*")
_FLOOR_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def _floor_prose_words(body: str) -> int:
    """Words of the main analysis before the labelled lines (links as their
    text, headings and changelog sections left out)."""
    main, _ = cm.split_update_sections(body or "")
    paras = [p.strip() for p in re.split(r"\n\s*\n", main.strip())]
    prose = [p for p in paras if p and not p.startswith("#") and not _FLOOR_LABEL_RE.match(p)]
    return len(_FLOOR_LINK_RE.sub(r"\1", " ".join(prose)).split())


def _constituency_incident(e: dict, profile: dict[str, Any] | None) -> bool:
    """A `routine` incident whose victim is in the constituency (the
    profile's home region in `regions` and its sector in `sectors`) may ship
    with an empty `techniques[]` when its sources state no behavior beyond the
    impact. The incident floor allows such an entry (two sentences plus its
    relevance ground), and an honest empty mapping beats a bolted-on access
    vector. Everywhere else an empty mapping on a behavior kind still FAILs."""
    if not profile or str(e.get("kind") or "") != "incident" or str(e.get("priority") or "") != "routine":
        return False
    org = profile.get("organization") or {}
    home = str(org.get("home_region") or "")
    sectors = {str(x) for x in [org.get("sector"), *(org.get("additional_sectors") or [])] if x}
    regions = {str(r) for r in (e.get("regions") or [])}
    return bool(home) and home in regions and bool(sectors & {str(x) for x in (e.get("sectors") or [])})

_PV_RE = re.compile(r"^v?(\d+)\.(\d+)")


def _prompt_version_tuple(pv: Any) -> tuple[int, int] | None:
    """`v3.18` / `3.18(.x)` → (3, 18); None when unparseable."""
    m = _PV_RE.match(str(pv or "").strip())
    return (int(m.group(1)), int(m.group(2))) if m else None


def _run_day(run: dict[str, Any]) -> str:
    """The day in the run id, "" when it holds none. The oldest weekly ids hold an ISO week."""
    rid = str(run.get("run_id") or "")
    if m := re.match(r"\d{4}-\d{2}-\d{2}(?=T|-)", rid):
        return m[0]
    m = re.match(r"(\d{4})-W(\d{2})-", rid)
    try:
        return date.fromisocalendar(int(m[1]), int(m[2]), 7).isoformat() if m else ""
    except ValueError:
        return ""


def _judged(run: dict[str, Any] | None) -> bool:
    """True when the rules of this gate were written for this run's fire. An
    older record is checked for its structure only. The era comes from the day
    in the run id, never from `prompt_version`: the fire types that field, and a
    slip in it must not switch a rule off."""
    return run is not None and not "" < _run_day(run) < JUDGED_FROM


def _parse_iso_utc(value: Any) -> datetime | None:
    """`2026-07-09T20:09:30Z` → aware datetime; None when unparseable. A value
    without an offset is read as UTC: comparing a naive datetime with an aware
    one raises, and a crash in the gate must never be how bad data gets past it."""
    try:
        dt = datetime.fromisoformat(str(value or "").replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _entry_update_records(entry: dict, run_id: str) -> list[dict]:
    """The entry's `updates[]` records made by `run_id`."""
    return [r for r in (entry.get("updates") or [])
            if isinstance(r, dict) and str(r.get("run_id") or "") == str(run_id)]


def check_attack_dataset() -> dict[str, Any]:
    """attack/enterprise-attack.json is present and passes the
    tools/attack_data.py invariants. FAIL when missing or broken — the
    pinned ATT&CK release is what entity TTP sections, the /attack/ matrix
    and the technique-id checks below all render and validate against
    (contract: attack/README.md). Always resolved in the repo, like
    state/ and sources/ — never under --root."""
    rel = "attack/enterprise-attack.json"
    path = ROOT / "attack" / "enterprise-attack.json"
    if not path.exists():
        fail("attack-dataset",
             f"{rel} missing — run `python3 tools/attack_data.py --update`")
        return {}
    try:
        ds = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        fail("attack-dataset", f"{rel} unparseable: {e}")
        return {}
    try:
        tools_dir = str(ROOT / "tools")
        if tools_dir not in sys.path:
            sys.path.insert(0, tools_dir)
        import attack_data
        errs = attack_data.selftest(ds)
    except Exception as e:  # noqa: BLE001
        errs = [f"cannot run tools/attack_data.py invariants: {e}"]
    if errs:
        for e in errs[:20]:
            fail("attack-dataset", e)
        if len(errs) > 20:
            fail("attack-dataset", f"… and {len(errs) - 20} more invariant violations")
        return {}
    c = ds.get("counts") or {}
    ok("attack-dataset",
       f"ATT&CK v{ds.get('attack_version')} · {c.get('techniques_active')} active "
       f"techniques · {c.get('tactics')} tactics")
    return ds


OUTAGE_ATTACKER_TYPES = ("actor", "campaign", "malware", "tool")


def check_outage_form(scope_entries: list[dict], attack: dict[str, Any] | None = None) -> None:
    """An `outage` is a failed service of which no cited source states an attack
    (docs/pipeline.md). FAIL: a technique in `techniques[]`, or an entity
    that stands for an attacker. A source that states an attack makes the entry
    an `incident`, a mere suspicion does not. WARN: an ATT&CK id in the main analysis, which says of a
    failure what only an attack has. Every other kind is left alone."""
    outages = [e for e in scope_entries if e.get("kind") == "outage"]
    bad = 0
    for e in outages:
        carried = [str(t) for t in (e.get("techniques") or [])]
        carried += [str(k) for k in (e.get("entities") or [])
                    if str(k).split(":", 1)[0] in OUTAGE_ATTACKER_TYPES]
        if carried:
            bad += 1
            fail("outage-form",
                 f"{e['id']}: an outage carries {', '.join(carried[:6])}, and an outage has no attacker: when a cited "
                 "source states an attack, set `kind: incident` and map what it states. Otherwise take these out of "
                 "techniques[] and entities[]. While an attack is only suspected, the entry stays an outage, and its "
                 "text names who suspects it and as of when")
        main, _ = cm.split_update_sections(e.get("body") or "")
        prose = sorted(set(cm.PROSE_TECHNIQUE_RE.findall(main)) & set((attack or {}).get("techniques") or {}))
        if prose:
            bad += 1
            warn("outage-form", f"{e['id']}: the text of an outage names {', '.join(prose[:6])}: take the ATT&CK id out")
    if outages and not bad:
        ok("outage-form", f"{len(outages)} outage(s), none with a technique or an attacker")


def check_attack_mapping(scope_entries: list[dict], attack: dict[str, Any],
                         *, store_mode: bool = False, enforce: bool = False,
                         strict_ids: bool = False,
                         profile: dict[str, Any] | None = None) -> None:
    """Entry technique ids vs the pinned ATT&CK release, plus mapping
    COMPLETENESS. Id *format* is already a FAIL in entry schema; here:

      - `techniques[]` id unknown to the pin → WARN (typo, or the pin is
        older than the id — run `tools/attack_data.py --check`); FAIL on
        run scope (`strict_ids`) — the pin is on disk at compose
        time, so a new entry shipping a dead id is a composition defect
      - id revoked/deprecated upstream → WARN (forward pointer to
        survivor); FAIL on run scope (`strict_ids`)
      - run scope only: the body names ATT&CK ids in prose but
        `techniques[]` is empty / incomplete → WARN (the machine retrieval
        layer is missing its mirror)
      - run scope only: a behavior-kind entry (ATTACK_REQUIRED_KINDS) with
        an EMPTY `techniques[]` → FAIL under `enforce` (threat /
        incident / vulnerability entries always support at least the access
        or exploitation vector — an empty mapping is a composition defect),
        WARN on older records; research/annual-report empty → WARN.
        Exception: a routine constituency incident whose sources
        state no behavior (`_constituency_incident`) passes with a note.

    In --all/store mode only the frontmatter-id checks run here: legacy
    entries are immutable and carry prose-only mappings by design (the site
    derives them). Store-wide completeness from RATING_ENFORCED_FROM on is enforced by
    check_store_ratings."""
    techniques = attack.get("techniques") or {}
    if not techniques:
        warn("attack-mapping", "skipped — no usable ATT&CK dataset (see attack-dataset)")
        return
    version = attack.get("attack_version")
    n_issues = 0
    n_mapped = 0
    for e in scope_entries:
        eid = e.get("id", "<unknown>")
        fm = [t for t in (e.get("techniques") or []) if isinstance(t, str)]
        if fm:
            n_mapped += 1
        id_report = fail if strict_ids else warn
        for t in fm:
            rec = techniques.get(t)
            if rec is None:
                n_issues += 1
                id_report("attack-mapping",
                          f"{eid}: techniques[] id {t} unknown to pinned ATT&CK v{version} — "
                          "typo, or the pin is stale (python3 tools/attack_data.py --check)")
            elif rec.get("revoked"):
                n_issues += 1
                fwd = rec.get("revoked_by")
                id_report("attack-mapping",
                          f"{eid}: techniques[] id {t} is revoked upstream"
                          + (f" — superseded by {fwd}; reference the surviving id" if fwd else ""))
            elif rec.get("deprecated"):
                n_issues += 1
                id_report("attack-mapping", f"{eid}: techniques[] id {t} is deprecated upstream")
        if store_mode:
            continue
        kind = str(e.get("kind") or "")
        if not fm and kind in ATTACK_REQUIRED_KINDS and _constituency_incident(e, profile):
            words = _floor_prose_words(e.get("body") or "")
            if words > FLOOR_PROSE_WORDS:
                n_issues += 1
                warn("incident-floor",
                     f"{eid}: routine constituency incident with an empty techniques[] runs "
                     f"{words} words before its labelled lines (bound {FLOOR_PROSE_WORDS}): the "
                     "incident floor is two sentences plus the transfer ground")
            else:
                ok("attack-mapping",
                   f"{eid}: routine constituency incident with an empty techniques[] "
                   "(its sources state no behavior beyond the impact)")
        elif not fm and kind in ATTACK_REQUIRED_KINDS:
            n_issues += 1
            msg = (f"{eid}: {kind} entry with empty techniques[] — attacker-behavior "
                   "kinds always support at least one mapping (the access or "
                   "exploitation vector); map every technique the sources support")
            (fail if enforce else warn)("attack-mapping", msg)
        elif not fm and kind in ATTACK_EXPECTED_KINDS:
            n_issues += 1
            warn("attack-mapping",
                 f"{eid}: {kind} entry with empty techniques[] — map the described "
                 "tradecraft unless the piece genuinely carries no TTP content")
        if kind == "outage":
            continue  # `outage-form` judges it: nothing is mirrored into techniques[]
        prose = sorted({
            m for m in cm.PROSE_TECHNIQUE_RE.findall(e.get("body") or "")
            if m in techniques
        })
        if prose and not fm:
            n_issues += 1
            head = ", ".join(prose[:5]) + (" …" if len(prose) > 5 else "")
            warn("attack-mapping",
                 f"{eid}: body names {len(prose)} ATT&CK id(s) ({head}) but techniques[] "
                 "is empty — mirror every mapped behavior into the frontmatter "
                 "(machine retrieval layer)")
        else:
            missing = [t for t in prose if t not in set(fm)]
            if fm and missing:
                n_issues += 1
                warn("attack-mapping",
                     f"{eid}: prose ids missing from techniques[]: {', '.join(missing[:8])}")
    if not n_issues:
        scope_word = "entries" if len(scope_entries) != 1 else "entry"
        ok("attack-mapping",
           f"{len(scope_entries)} {scope_word} consistent with pinned ATT&CK v{version} "
           f"({n_mapped} carrying techniques[])")


def check_org_triage(run_entries: list[dict], profile: dict[str, Any] | None,
                     *, enforce: bool = False) -> None:
    """org_triage consistency with the profiled triage scheme. When the org
    profile defines vulnerability_triage categories, every triage-kind entry
    of this run MUST carry org_triage with a defined category id — FAIL under
    `enforce` (no entry ships unrated), WARN on older records.
    When no scheme is configured, any non-null org_triage is drift (WARN) and
    the rating duty moves to check_classification (triage kinds then carry
    the Admiralty block). Criteria *consistency* (does the category follow
    from the cited facts?) is the verifier's F16 concern — this check is
    mechanical only."""
    if profile is None:
        ok("org-triage", "org profile not available — n/a")
        return
    vt = profile.get("vulnerability_triage") or {}
    cats = {c.get("id") for c in (vt.get("categories") or []) if isinstance(c, dict) and c.get("id")}
    triage_kinds = _triage_kinds(profile)
    problems: list[str] = []
    found = 0
    for e in run_entries:
        ot = e.get("org_triage")
        if not cats:
            if ot is not None:
                problems.append(f"{e['id']}: org_triage present but the profile defines no scheme")
            continue
        if e.get("kind") in triage_kinds:
            if not isinstance(ot, dict):
                problems.append(f"{e['id']}: {e.get('kind')} (triage-kind) entry missing org_triage")
            elif ot.get("category") not in cats:
                problems.append(
                    f"{e['id']}: unknown triage category {ot.get('category')!r} "
                    f"(defined: {sorted(cats)})")
            else:
                found += 1
    if problems:
        # A missing/unknown rating on a scheme-configured deployment is a
        # hard defect under `enforce`; scheme-less drift stays a WARN either way.
        sev = fail if (enforce and cats) else warn
        for p in problems[:8]:
            sev("org-triage", p)
        if len(problems) > 8:
            sev("org-triage", f"(+{len(problems) - 8} more)")
    elif not cats:
        ok("org-triage", "no triage scheme configured and no org_triage values present "
                         "(triage kinds carry the Admiralty classification instead)")
    else:
        ok("org-triage", f"{found} org_triage block(s), all category ids valid")


def check_classification(run_entries: list[dict], profile: dict[str, Any] | None,
                         *, enforce: bool = False) -> None:
    """Intelligence-classification (NATO Admiralty) consistency with the
    profile's configured scheme.

    Which entries MUST carry the block: every non-triage kind always; the
    triage kinds too when NO vulnerability-triage scheme is configured
    (the triage-kind exemption exists only while a triage scheme
    does, so no entry ever ships unrated). A missing block on a required
    entry is a FAIL under `enforce` and a WARN on earlier
    records — historical pre-scheme entries are immutable and stay green.
    An out-of-vocabulary reliability/credibility code is always a FAIL (a
    real defect on a fresh entry). Whether the letter fits the source and
    the number fits the corroboration is the verifier's F17 concern — this
    is mechanical only."""
    if profile is None:
        ok("classification", "org profile not available — n/a")
        return
    cl = profile.get("classification") or {}
    ic = cl.get("intel_classification") or {}
    triage_kinds = _triage_kinds(profile)
    triage_scheme = _triage_scheme_configured(profile)
    rel_codes = {str(c.get("code")) for c in (ic.get("reliability") or []) if isinstance(c, dict)}
    cred_codes = {str(c.get("code")) for c in (ic.get("credibility") or []) if isinstance(c, dict)}
    configured = bool(rel_codes and cred_codes)
    fails: list[str] = []
    missing: list[str] = []
    warns: list[str] = []
    found = 0
    for e in run_entries:
        cls = e.get("classification")
        kind = e.get("kind")
        if not configured:
            if cls is not None:
                warns.append(f"{e['id']}: classification present but no intel-classification scheme is configured")
            continue
        if kind in triage_kinds and triage_scheme:
            # A configured triage scheme owns these kinds (org_triage).
            if cls is not None:
                warns.append(f"{e['id']}: {kind} (triage-kind) entry carries classification — triage kinds use org_triage, not the Admiralty code")
            continue
        if not isinstance(cls, dict):
            hint = (" (no triage scheme is configured, so triage kinds carry the "
                    "Admiralty block too — no entry ships unrated)"
                    if kind in triage_kinds else "")
            missing.append(f"{e['id']}: {kind} entry missing classification "
                           f"(Admiralty reliability + credibility){hint}")
            continue
        rel = str(cls.get("reliability") or "")
        cred = str(cls.get("credibility") if cls.get("credibility") is not None else "")
        bad = False
        if rel not in rel_codes:
            fails.append(f"{e['id']}: reliability {rel!r} not in {sorted(rel_codes)}")
            bad = True
        if cred not in cred_codes:
            fails.append(f"{e['id']}: credibility {cred!r} not in {sorted(cred_codes)}")
            bad = True
        if not bad:
            found += 1
        # Credibility 1 MEANS "corroborated by other independent sources".
        # An entry that simultaneously declares itself single-source is
        # contradicting its own frontmatter — mechanical, not judgment, and
        # therefore the gate's job rather than an expensive verifier
        # iteration's (two of this window's seven F17 findings were
        # exactly this shape, e.g. 2026-08-05).
        if str(cls.get("credibility")) == "1" and str(e.get("verification") or "").startswith("single-source"):
            fails.append(
                f"{e['id']}: credibility 1 (\"corroborated by other independent sources\") "
                f"contradicts verification: {e.get('verification')!r} — a single "
                "uncorroborated claim from a reliable source is credibility 2. "
                "Independence means a second party that observed or assessed, not a "
                "second publisher of the same assessment")
    for p in fails:
        fail("classification", p)
    missing_sev = fail if enforce else warn
    for p in missing[:8]:
        missing_sev("classification", p)
    if len(missing) > 8:
        missing_sev("classification", f"(+{len(missing) - 8} more)")
    for p in warns[:8]:
        warn("classification", p)
    if len(warns) > 8:
        warn("classification", f"(+{len(warns) - 8} more)")
    if not fails and not missing and not warns:
        if not configured:
            ok("classification", "no intel-classification scheme configured and no classification values present")
        else:
            ok("classification", f"{found} entr{'y' if found == 1 else 'ies'} carry a valid Admiralty classification")


def check_source_label(new_entries: list[dict], *, enforce: bool) -> None:
    """WARN when a new entry is `multi-source` with credibility 2, "not
    independently confirmed": 85 of 108 multi-source entries said both. A WARN
    and never a FAIL, because a hard fail pushed composers up to credibility 1
    (audit of 2026-08-02). Only the fire's own new entries, never the store."""
    if not enforce:
        ok("source-label", "run predates the source-label check (informational)")
        return
    hits = [e["id"] for e in new_entries if e.get("verification") == "multi-source"
            and isinstance(e.get("classification"), dict)
            and str(e["classification"].get("credibility")) == "2"]
    for eid in hits:
        warn("source-label", f"{eid}: `multi-source` with credibility 2 (\"not independently confirmed\") contradicts "
             "itself. When every fact traces back to one observer, relabel it `single-source` (keep the other pages "
             "as citations). When a second party observed or assessed it itself, name that party in the body, and "
             "credibility 1 is right. Never raise the number alone to end this warning")
    if not hits:
        ok("source-label", "no new entry is multi-source and unconfirmed at once")


def _rated_runs(runs: list[dict]) -> set[str]:
    """The runs whose entries always carry a rating and a mapping."""
    return {str(r.get("run_id")) for r in runs
            if _judged(r) or (_prompt_version_tuple(r.get("prompt_version")) or (0, 0)) >= RATING_ENFORCED_FROM}


def check_store_ratings(entries: list[dict], runs: list[dict],
                        profile: dict[str, Any] | None,
                        attack: dict[str, Any]) -> None:
    """--all: every entry belonging to a run from RATING_ENFORCED_FROM on must carry its rating
    (the Admiralty classification, or org_triage per the profile's
    triage-kind split) and, on behavior kinds, a non-empty ATT&CK mapping.
    Older entries are immutable history and stay green — this sweep is
    what keeps `--all` permanently guarding every future report."""
    enforced = _rated_runs(runs)
    scoped = [e for e in entries if str(e.get("run_id") or "") in enforced]
    v = f"v{RATING_ENFORCED_FROM[0]}.{RATING_ENFORCED_FROM[1]}"
    if not scoped:
        ok("store-ratings", f"no entries from {v}+ runs yet — nothing to enforce")
        return
    ok("store-ratings",
       f"{len(scoped)} entr{'y' if len(scoped) == 1 else 'ies'} from "
       f"{len(enforced)} {v}+ run(s) under the always-rated / always-mapped gate")
    check_org_triage(scoped, profile, enforce=True)
    check_classification(scoped, profile, enforce=True)
    check_attack_mapping(scoped, attack, enforce=True, profile=profile)


def check_sources_touched(run: dict[str, Any], sources_data: dict[str, Any] | None) -> None:
    """At least one source must have `last_successful_fetch == run.date`.
    Otherwise the Ops dashboard's stale-sources panel cannot move and the
    rotation bookkeeping has clearly been skipped. Skipped for migrated
    runs, whose bookkeeping is history and not this commit."""
    if run.get("migrated_from"):
        ok("sources-touched", "n/a (migrated run record)")
        return
    if not sources_data:
        warn("sources-touched", "sources.json unavailable")
        return
    src_list = sources_data.get("sources") or []
    if not src_list:
        warn("sources-touched", "sources.json contains no sources")
        return
    run_date = str(run.get("date") or "")
    fetched = [s.get("id") for s in src_list if s.get("last_successful_fetch") == run_date]
    if not fetched:
        fail("sources-touched",
             f"no source has last_successful_fetch == {run_date} — "
             "the run's source-bookkeeping phase was not done")
    else:
        ok("sources-touched",
           f"{len(fetched)} source(s) fetched on {run_date} (sample: {fetched[:5]})")


def check_essential_coverage(run: dict[str, Any], sources_data: dict[str, Any] | None) -> None:
    """Every active `tier: essential` source (national CERTs / NCSC / CISA /
    ENISA-class authorities) must be *attempted* on every intel run. Reads
    the union of the record's `sub_agents[*].sources_attempted` and of
    `probe.quiet`, what the tools read themselves (the CVE stream reads EUVD,
    and a fire without a lead has no S8 to say so). WARN, not
    FAIL — the run must publish regardless; the gap is disclosed and the
    next run's rotation self-heals. Audit runs are exempt (their sub-agents
    are retrospective passes, not source slices), as are the legacy weekly
    records. Skipped for migrated records and records without sub_agents
    telemetry."""
    if run.get("migrated_from"):
        ok("essential-coverage", "n/a (migrated run record)")
        return
    if run.get("kind") == "audit":
        ok("essential-coverage",
           "n/a for audit runs (intel-cadence coverage guarantee; "
           "audit sub-agents are retrospective passes, not source slices)")
        return
    if run.get("kind") == "weekly":
        ok("essential-coverage", "n/a (weekly record)")
        return
    subs = run.get("sub_agents")
    if not isinstance(subs, dict) or not subs:
        ok("essential-coverage",
           "skipped — no sub_agents telemetry on this record (run-record check flags the gap)")
        return
    if not sources_data:
        warn("essential-coverage", "sources.json unavailable")
        return
    essential = {s["id"] for s in sources_data.get("sources", [])
                 if s.get("tier") == "essential" and s.get("status") == "active"}
    if not essential:
        warn("essential-coverage", "no active `tier: essential` sources defined in sources.json")
        return
    attempted: set[str] = set()
    for a in subs.values():
        if isinstance(a, dict):
            attempted |= set(a.get("sources_attempted") or [])
    attempted |= set((run.get("probe") or {}).get("quiet") or [])
    missed = sorted(essential - attempted)
    if missed:
        warn("essential-coverage",
             f"{len(missed)} essential source(s) not attempted this run — an intel run "
             f"must query every national-CERT/NCSC/CISA/ENISA-class source: {missed} "
             "(disclose in the run-record notes; the allocation step must include ALL essential sources)")
    else:
        ok("essential-coverage",
           f"all {len(essential)} essential sources attempted this run")


FACTS_LINE_FROM = (4, 26)


def _record_uncommitted(rel: str) -> bool:
    """True while the run record is untracked or differs from HEAD (the
    pre-commit gate); False once the fire's commit holds it."""
    tracked = subprocess.run(["git", "ls-files", "--error-unmatch", rel], cwd=ROOT,
                             capture_output=True).returncode == 0
    if not tracked:
        return True
    return subprocess.run(["git", "diff", "--quiet", "HEAD", "--", rel], cwd=ROOT,
                          capture_output=True).returncode != 0


def check_run_facts(run: dict[str, Any], run_id: str) -> None:
    """The run record's notes carry the line `tools/run_record.py facts`
    generates (new entries, changelog records by type and internal count,
    registry keys, cves_seen adds, KEV window, open backlog rows, re-sweep and
    truth-pass counts). Six of the 28 verifier findings of the 2026-11-29
    audit, and two iterations of the 2026-12-02 fire, were wrong statements
    about the run itself; every one of those values is on disk. The gate
    recomputes the line and WARNs when the record's copy is missing or has
    drifted. Pre-commit only: after the commit the base-to-tree diff the line
    is computed from no longer describes this run alone."""
    v = _prompt_version_tuple(run.get("prompt_version"))
    if v is None or v < FACTS_LINE_FROM or run.get("kind") not in ("intel", "audit"):
        return
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T", run_id)
    if not m:
        return
    rel = f"runs/{m.group(1)}/{run_id}.md"
    if not _record_uncommitted(rel):
        ok("run-facts", "record committed — the facts cross-check runs pre-commit only")
        return
    tools_dir = str(ROOT / "tools")
    if tools_dir not in sys.path:
        sys.path.insert(0, tools_dir)
    try:
        import run_record  # noqa: PLC0415
        expect = run_record.facts_line(run_record.facts(run_id))
    except Exception as exc:  # noqa: BLE001
        warn("run-facts", f"could not compute the facts line: {exc}")
        return
    # The record's entities_added against the registry. A remediation
    # that drops or adds a key left the list stale (2026-11-28 and 2026-12-02
    # verifier F4s). One-sided: `fill --merge-entities` may keep a key the
    # base diff cannot see as new, so only a key the registry no longer has
    # and a new key the list omits are defects.
    try:
        listed = {str(k) for k in (run.get("entities_added") or [])}
        now_keys = set(cm.load_registry().keys())
        new_keys = set(run_record.facts(run_id)["entities_added"])
    except Exception as exc:  # noqa: BLE001
        warn("run-counters", f"could not cross-check entities_added: {exc}")
    else:
        gone, missing = sorted(listed - now_keys), sorted(new_keys - listed)
        if gone or missing:
            fail("run-counters", f"{run_id}: entities_added is stale"
                 + (f", names keys the registry does not have: {gone[:5]}" if gone else "")
                 + (f", omits keys this run added: {missing[:5]}" if missing else "")
                 + f". Run `python3 tools/run_record.py fill {run_id}` after every remediation")
        else:
            ok("run-counters", f"entities_added matches the registry ({len(listed)} key(s))")
    text = (ROOT / rel).read_text(encoding="utf-8")
    stated = next((ln.strip() for ln in text.splitlines()
                   if ln.strip().startswith(run_record.FACTS_PREFIX)), None)
    if stated is None:
        warn("run-facts", f"{run_id}: the notes carry no `{run_record.FACTS_PREFIX}` line — "
             f"run `python3 tools/run_record.py fill {run_id}`, which writes it under the notes "
             "heading, and state counts in the notes only as that line gives them")
    elif stated != expect:
        a, b = stated.split(" · "), expect.split(" · ")
        diff = [f"stated {x!r} / disk {y!r}" for x, y in zip(a, b) if x != y][:3]
        if len(a) != len(b):
            diff.append(f"{len(a)} vs {len(b)} parts")
        warn("run-facts", f"{run_id}: the facts line differs from disk — " + "; ".join(diff)
             + f". Run `python3 tools/run_record.py fill {run_id}` after the last edit, which "
             "replaces the line, and fix any count in the notes that repeats it")
    else:
        ok("run-facts", "generated facts line matches disk")
    if run.get("kind") == "audit":
        _check_report_facts(m.group(1), run_id, expect, run_record.FACTS_PREFIX)


def _check_report_facts(day: str, run_id: str, expect: str, prefix: str) -> None:
    """`quality-audit.md` has the report carry the same pasted line and
    said this check covered it, while it read only the run record."""
    report = ROOT / "docs" / "audits" / f"{day}-quality-audit.md"
    if not report.is_file():
        return
    stated = next((ln.strip() for ln in report.read_text(encoding="utf-8").splitlines()
                   if ln.strip().startswith(prefix)), None)
    rel = report.relative_to(ROOT)
    if stated is None:
        warn("run-facts", f"{rel}: the report carries no `{prefix}` line: paste the line "
             f"`python3 tools/run_record.py facts {run_id}` prints into its header")
    elif stated != expect:
        a, b = stated.split(" · "), expect.split(" · ")
        diff = [f"stated {x!r} / disk {y!r}" for x, y in zip(a, b) if x != y][:3]
        if len(a) != len(b):
            diff.append(f"{len(a)} vs {len(b)} parts")
        warn("run-facts", f"{rel}: the report's facts line differs from disk: " + "; ".join(diff)
             + f". `python3 tools/run_record.py fill {run_id}` refreshes it with the record's line")
    else:
        ok("run-facts", f"{rel}: the report's facts line matches disk")
    _check_report_word_figures(report)


_WORD_FIGURE_RE = re.compile(r"(?<![\d,.])(\d{1,2},\d{3}|\d{1,4})\s*/\s*"
                             r"(550\b|1,?100\b|(?:100|180|220|280|300|360)(?=\s+words?\b))")


def _check_report_word_figures(report: Path) -> None:
    """An audit report's "N/550" and
    "N/1,100" figures are main-analysis word counts, typed while the fixes
    still moved them (three closing-loop findings were such stale numbers). So
    is "N/280 words", a count against the word budget.
    A figure that is no entry's current count WARNs: quote it from the
    `# main analysis words` line `run_record.py facts` prints."""
    text = report.read_text(encoding="utf-8")
    figures = [(m.group(0), int(m.group(1).replace(",", "")), int(m.group(2).replace(",", "")))
               for m in _WORD_FIGURE_RE.finditer(text)]
    if not figures:
        return
    import entry_record as er
    import word_budget as wb
    current: set[tuple[int, int]] = set()
    for path in (ROOT / "entries").rglob("*.md"):
        try:
            fm_text, body = cm.split_frontmatter(path.read_text(encoding="utf-8"))
            fm = cm.parse_yaml_subset(fm_text)
        except Exception:  # noqa: BLE001
            continue
        main, _ = cm.split_update_sections(body)
        current.add((er._words(main), er.DEEP_DIVE_WORDS if fm.get("deep_dive") else er.MAIN_WORDS))
        current.add(tuple(wb.main_count({**fm, "body": body})))
    stale = sorted({shown for shown, n, bound in figures if (n, bound) not in current})
    rel = report.relative_to(ROOT)
    if stale:
        warn("run-facts", f"{rel}: word figure(s) {', '.join(stale)} match no entry's current main-analysis "
             "count: quote each from the `# main analysis words` line `run_record.py facts` prints after "
             "the last fix")
    else:
        ok("run-facts", f"{rel}: {len(figures)} word figure(s) match current main-analysis counts")


RETRO_FROM = (4, 30)        # fires before the retrospective contract carry none
RETRO_DISPOSE_DAYS = 21     # an audit decides each suggestion well inside this
RETRO_KINDS = ("intel", "audit")


def _retro_tool():
    spec = importlib.util.spec_from_file_location("ctipilot_retro", ROOT / "tools" / "retro.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _retro_due(run: dict[str, Any]) -> bool:
    pv = _prompt_version_tuple(run.get("prompt_version"))
    return run.get("kind") in RETRO_KINDS and pv is not None and pv >= RETRO_FROM


def check_retro(run: dict[str, Any], run_id: str, content_root: Path,
                pre_verify: bool = False) -> None:
    """Every intel fire and audit leaves `retros/<date>/<run-id>.md`,
    the agent's own account of the fire (what went well, what broke, what it
    would have liked to know, what it is unsure about, what cost the most)
    with structured suggestions the quality audit decides. Written in Phase 6
    step 0 after the verifier loop, so `--pre-verify` does not ask for it."""
    if not _retro_due(run):
        ok("retro", f"not required for {run.get('kind')} {run.get('prompt_version')} "
           f"(intel and audit fires from v{RETRO_FROM[0]}.{RETRO_FROM[1]})")
        return
    if pre_verify:
        ok("retro", "written in Phase 6 step 0 after the verifier loop; the full gate checks it")
        return
    tool = _retro_tool()
    path = content_root / "retros" / str(run_id)[:10] / f"{run_id}.md"
    if not path.is_file():
        fail("retro", f"{path.relative_to(content_root)} missing: "
             f"`python3 tools/retro.py template {run_id}`, answer every section, add suggestions[]")
        return
    errors, drift = tool.check_file(path, content_root)
    for e in errors:
        fail("retro", f"{path.relative_to(content_root)}: {e}")
    for d in drift:
        warn("retro", f"{path.relative_to(content_root)}: {d}")
    if not errors and not drift:
        ok("retro", f"{path.relative_to(content_root)} answers every question")


def check_all_retros(runs: list[dict], content_root: Path) -> None:
    """--all: every retro well-formed, every v4.30+ fire has one, and no
    suggestion waits past RETRO_DISPOSE_DAYS without a decision (the audit
    decides them with `retro.py dispose`)."""
    tool = _retro_tool()
    paths = tool.all_retros(content_root)
    n_bad = 0
    for path in paths:
        errors, _ = tool.check_file(path, content_root)
        for e in errors:
            n_bad += 1
            fail("retro", f"{path.relative_to(content_root)}: {e}")
    have = {p.stem for p in paths}
    missing = [str(r.get("run_id")) for r in runs if _retro_due(r) and str(r.get("run_id")) not in have]
    if missing:
        warn("retro", f"{len(missing)} v4.30+ fire(s) without a retrospective: {', '.join(missing[:8])}")
    stale = tool.open_since(tool.suggestions(content_root), RETRO_DISPOSE_DAYS)
    if stale:
        ids = ", ".join(f"{r['retro']}#{r['id']}" for r in stale[:10])
        warn("retro-backlog", f"{len(stale)} suggestion(s) undecided for over {RETRO_DISPOSE_DAYS} days "
             f"({ids}): decide each with `python3 tools/retro.py dispose`")
    if not n_bad and not missing and not stale:
        ok("retro", f"{len(paths)} retrospective(s) well-formed, none missing, no suggestion overdue")


def check_fetch_failure_ids(run: dict[str, Any], sources_data: Any) -> None:
    """A fetch_failures[].id that names no sources.json record is a
    phantom — the state digest turns those ids into rotation priorities
    (baselland-ch, f5-k-articles and juniper-support-portal circulated for
    a week). Use the source id the slice gave; a host outside the registry is
    named in `url` with `id: unregistered`."""
    failures = run.get("fetch_failures") or []
    if not isinstance(failures, list) or not isinstance(sources_data, dict):
        return
    known = {str(s.get("id")) for s in sources_data.get("sources") or [] if isinstance(s, dict)}
    bad = sorted({str(f.get("id")) for f in failures if isinstance(f, dict) and f.get("id")
                  and str(f.get("id")) not in known and str(f.get("id")) != "unregistered"})
    v = _prompt_version_tuple(run.get("prompt_version"))
    if bad and v is not None and v >= FACTS_LINE_FROM:
        warn("fetch-failure-ids", f"fetch_failures id(s) {bad} name no sources/sources.json "
             "record — use the slice's source id, or `id: unregistered` with the url")
    elif failures:
        ok("fetch-failure-ids", "every fetch_failures id names a source record"
           if not bad else f"pre-v4.26 record: {len(bad)} unregistered id(s) not enforced")


def check_fetch_failures(run: dict[str, Any]) -> None:
    """The record's fetch_failures[] shape checks:

    1. **Bridge-required FAIL** (`fetch-failure-bridge-required`) — an entry
       whose `id` matches a bridge-allowlisted source AND whose
       `attempted_methods` contains no `bridge:*` method: the agent went
       direct on a host where `tools/fetch_source.py` was the right first
       move.
    2. **Rich-shape WARN** (`fetch-failure-detail`) — an entry missing one
       of the required rich-shape keys; the Ops dashboard renders these as
       yellow 'needs-detail' rows."""
    failures = run.get("fetch_failures")
    if failures is None:
        failures = []
    if not isinstance(failures, list):
        warn("fetch-failure-detail",
             f"fetch_failures must be a list (got {type(failures).__name__}) — use [] when none")
        return

    bridge_skipped: list[str] = []
    for f_ in failures:
        if not isinstance(f_, dict):
            continue
        sid = str(f_.get("id") or "").lower()
        if not _failure_id_is_bridge_allowlisted(sid):
            continue
        attempted = [m for m in (f_.get("attempted_methods") or []) if isinstance(m, str)]
        if not attempted:
            continue  # nothing to judge: the rich-shape WARN below names the missing key
        if not any(m.startswith("bridge:") for m in attempted):
            bridge_skipped.append(
                f"{sid} (attempted_methods={attempted}, no bridge:* present)")
    if bridge_skipped:
        fail(
            "fetch-failure-bridge-required",
            f"bridge subcommand not attempted for bridge-allowlisted source(s): {bridge_skipped}. "
            "These hosts must be fetched via `python3 tools/fetch_source.py …` first; see the "
            "run prompt's per-source subcommand table.",
        )
    elif failures:
        ok("fetch-failure-bridge-required",
           "every fetch_failures entry on the bridge allowlist used a bridge:* method")

    thin_entries: list[str] = []
    for f_ in failures:
        if not isinstance(f_, dict):
            thin_entries.append("non-dict entry")
            continue
        missing = [k for k in RICH_FAILURE_REQUIRED_KEYS if k not in f_]
        if missing:
            thin_entries.append(f"{f_.get('id', '?')} missing {missing}")
    if thin_entries:
        warn(
            "fetch-failure-detail",
            f"{len(thin_entries)} fetch_failures entr{'y' if len(thin_entries) == 1 else 'ies'} "
            f"missing rich-shape detail (sample: {thin_entries[:3]}). "
            "Sub-agents must include url_tried, fetch_method, status_code, error_class, "
            "attempted_methods, mitigation_applied, covered_anyway — see "
            "agents/cti-research.md § fetch_failures.",
        )
    elif failures:
        ok("fetch-failure-detail",
           f"all {len(failures)} fetch_failures entr{'y' if len(failures) == 1 else 'ies'} carry the rich shape")
    else:
        ok("fetch-failure-detail", "no fetch failures recorded")


# Signatures that indicate site/test_build.py crashed while importing (the
# site rewrite may be mid-flight) rather than a test assertion failing.
_IMPORT_CRASH_SIGNATURES = (
    "ImportError", "ModuleNotFoundError", "SyntaxError", "cannot import name",
)


def _suite_env(tmp: str) -> dict:
    """The environment a test suite runs in: TMPDIR points at a directory
    the gate removes afterwards. The suites create fixture trees with
    `tempfile.mkdtemp` and leave them, 46 directories a gate pass, and a
    fire runs the full gate several times against a fixed disk allowance."""
    # A runner's git settings (tools/gitconf.py) never reach a suite: its made-up repositories use the defaults.
    return {**{k: v for k, v in os.environ.items() if not k.startswith("CTIPILOT_")}, "TMPDIR": tmp, "TEMP": tmp, "TMP": tmp}


def check_test_build(skip: bool) -> None:
    """Run site/test_build.py (the build-side smoke tests). Failure here
    means the entries will not render correctly even if their own metadata
    is clean. A missing script or an import-time crash is a WARN, not a
    FAIL — during the v3 site rewrite the test module may legitimately be
    absent or transitional, and the gate must not block the content
    pipeline on the renderer's construction site. A real assertion failure
    stays a FAIL."""
    if skip:
        warn("test-build", "skipped (--no-build-tests)")
        return
    if not TEST_BUILD.exists():
        warn("test-build", f"{TEST_BUILD.relative_to(ROOT)} missing (site rewrite in flight?)")
        return
    try:
        with tempfile.TemporaryDirectory(prefix="gate-tests-", ignore_cleanup_errors=True) as tmp:
            proc = subprocess.run(
                [sys.executable, str(TEST_BUILD)],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
                timeout=120,
                # The gate gives the same verdict with and without a browser on
                # the machine: the parts that drive one take minutes and are run
                # by whoever changes the site (site/README.md).
                env={**_suite_env(tmp), "SITE_TEST_NO_BROWSER": "1"},
            )
    except subprocess.TimeoutExpired:
        fail("test-build", "site/test_build.py timed out after 120s")
        return
    if proc.returncode == 0:
        ok("test-build", "site/test_build.py passed")
        return
    combined = (proc.stderr or "") + (proc.stdout or "")
    if any(sig in combined for sig in _IMPORT_CRASH_SIGNATURES):
        tail = combined.strip().splitlines()[-5:]
        warn("test-build",
             "site/test_build.py crashed at import (site rewrite in flight?) — "
             "not treated as a content failure; tail:\n        " + "\n        ".join(tail))
        return
    tail = (proc.stdout or "").splitlines()[-20:] + (proc.stderr or "").splitlines()[-10:]
    fail("test-build", "site/test_build.py failed; tail:\n        " +
         "\n        ".join(tail))


SLOW_SUITES = ("test_filled_profile.py", "test_vuln.py", "test_fork_sync.py", "test_publish_run.py", "test_ci.py", "test_fire.py")
SUITE_MAX = 240   # seconds for one suite, which shares the cores with three others and the site build


def check_tool_tests(skip: bool) -> None:
    """Run every offline tool suite, tools/test_*.py (the record tool, the
    page checks, the source-health probe, the PDF reader). Until 2026-10-20
    no workflow and no gate ran them, so a regression in a tool surfaced only
    when a fire hit it. Each suite is network-free, most take well under a
    second, and four take 15 to 35 s, so the suites run side by side, one per
    core and the long ones first (113 s one by one). A failing suite
    is a FAIL like a failing site/test_build.py."""
    if skip:
        warn("tool-tests", "skipped (--no-build-tests)")
        return
    suites = sorted((ROOT / "tools").glob("test_*.py"))
    if not suites:
        ok("tool-tests", "no tools/test_*.py suites present")
        return
    suites.sort(key=lambda p: (p.name not in SLOW_SUITES, p.name))

    def one(suite: Path) -> str | None:
        try:
            with tempfile.TemporaryDirectory(prefix="gate-tests-", ignore_cleanup_errors=True) as tmp:
                proc = subprocess.run([sys.executable, str(suite)], cwd=str(ROOT),
                                      capture_output=True, text=True, timeout=SUITE_MAX,
                                      env=_suite_env(tmp))
        except subprocess.TimeoutExpired:
            return f"{suite.name}: timed out after {SUITE_MAX}s"
        if proc.returncode != 0:
            tail = ((proc.stdout or "") + (proc.stderr or "")).strip().splitlines()[-6:]
            return f"{suite.name}:\n        " + "\n        ".join(tail)
        return None

    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        failed = [f for f in pool.map(one, suites) if f]
    for f in failed:
        fail("tool-tests", f)
    if not failed:
        ok("tool-tests", f"{len(suites)} offline tool suite(s) passed: "
           + ", ".join(sorted(s.name for s in suites)))


# --- --all mode (whole-store validation) -------------------------------------


def check_entry_id_uniqueness(entries: list[dict]) -> None:
    """Entry ids are path-derived (YYYY-MM-DD/slug) so the filesystem makes
    duplicates structurally hard — this guards the residual cases (a
    tolerant-collector bug, case-folding filesystems, future non-path id
    sources) so downstream references[] links stay unambiguous."""
    seen: dict[str, int] = {}
    dupes: list[str] = []
    for e in entries:
        seen[e["id"]] = seen.get(e["id"], 0) + 1
    dupes = [i for i, n in seen.items() if n > 1]
    if dupes:
        fail("entry-ids", f"duplicate entry id(s): {dupes[:5]}")
    else:
        ok("entry-ids", f"{len(seen)} entry id(s) unique")


def _setup_review_enforced(run: dict[str, Any] | None) -> bool:
    """True for runs that the SETUP_REVIEW_FROM gate set judges."""
    if run is None:
        return False
    v = _prompt_version_tuple(run.get("prompt_version"))
    return v is not None and v >= SETUP_REVIEW_FROM


READER_FIELDS = ("title", "headline", "summary", "sourcing_note")

# Production-process self-reference: the entry talking about the fire that
# composed it instead of about the threat. `cti-run.md` § Style and output discipline bans it
# by name ("as of this run", "this run's own re-check" — use the date instead).
_SELF_REF_RE = re.compile(
    r"\b(?:as of )?this (?:run|fire|pipeline|store)\b"
    r"|\b(?:read|located|fetched|re-fetched|checked|seen) (?:in )?th(?:is|e) run\b",
    re.IGNORECASE,
)
# "the run" / "the pipeline" / "the store" alone are not matched: they
# fire on the Windows Run dialog (every ClickFix entry), on a poisoned CI/CD
# pipeline and on an app store, i.e. on the threat's own vocabulary.

# The rest of the production-process vocabulary the 2026-09-29 entry
# audit found in 36 of 65 entries, mostly in `sourcing_note`: the entry
# narrating itself ("this entry", "tracked here", "see the 2026-07-31 entry"),
# the rating machinery ("Admiralty B", "credibility 2", "carve-out"), fetch
# transports (the reader pool, "every transport"), the audit, and registry
# keys. A reader needs the provenance in two plain sentences, not the method.
_META_REF_RE = re.compile(
    r"\bthis (?:entry|brief|constituency)\b"
    r"|\btracked here\b"
    r"|\bsee the \d{4}-\d{2}-\d{2} entry\b"
    r"|\bAdmiralty [A-F][1-6]?\b"
    r"|\bcredibility [1-6]\b"
    r"|\bcarve-out\b"
    r"|\bjina\b|\breader(?:-| )pool\b|\bevery (?:fetch )?transport\b"
    r"|\bquality audit\b"
    r"|\b(?:actor|malware|campaign|tool|incident|report|product|trend|policy):[a-z0-9][a-z0-9-]+\b",
    re.IGNORECASE,
)

# The entry narrating its own composition to the reader ("The entry now
# carries", "the section adds", "covered here", "the main analysis", "a second
# action"). The verifier filed it as F11 on every fire of 2026-12-03 to
# 2026-12-06, mostly in record summaries, which render on the revision
# history and in the feed. Checked on text this fire wrote: a new entry, this
# fire's own sections and this fire's record summaries. An ordinal
# action counts only in an editing context, because a kill chain reads "The
# first action after tunnelling through the WAGO controller was" and a
# takedown "a new action against the botnet". The contexts the store
# and the verifier actually show, an edit verb before it ("Removes the old
# action"), "now/item/line/string" after it, "and the triage advice" or
# "and the hotfix sentences" after it, or an ordinal ending its clause
# ("Huntress's hunt for it and a second action.").
# The phrasings 17 of 20 narration findings of the 2026-12-04 to
# 12-13 verifier passes carried past this check: a dated section as subject
# ("the 2026-11-29 section now says"), the entry's own fields as subject
# ("The entry's title now describes", "the entry no longer says", "The entry
# moves to high priority"), the citation list as a place ("no page cited
# here") and pointers to another entry ("under that flaw's entry"). Each
# added form has no hit in threat prose across the 1,243 entries of
# 2026-12-13; the store's hits are all narration in older sections.
# The past tense is left alone. A correction names the statement it
# supersedes ("The 2026-12-01 section said the range was unconfirmed"), as
# a published correction does, and the 2026-12-13 audit declined the
# finding that asked it not to. What it may not do is narrate the edit
# ("now says", "it now gives").
_COMPOSITION_RE = re.compile(
    r"\bthe entry(?:'s)? (?:now |also |still |already )?(?:carries|carry|lists|adds|says|states|names|"
    r"keeps|drops|gives|records|notes|tracks|covers|count|unfixed|own)\b"
    r"|\bthe entry now\b"
    r"|\b(?:this|the|new|update|correction|improvement|(?:the )?\d{4}-\d{2}-\d{2}) section "
    r"(?:now |still |also |no longer )?(?:adds|states|notes|records|says|names|carries|gives|reads)\b"
    r"|\bthe entry(?:'s)? (?:no longer|moves|moved)\b"
    r"|\bthe entry's (?:title|headline|summary|sources|body|exposure line|detection line|takeaway|"
    r"actions?|immediate action)\b"
    r"|\b(?:cited|carried|listed|quoted|of its own) here\b|\breach(?:es|ed)? the entry\b"
    r"|\b(?:that|this) (?:flaw|CVE|incident|campaign|actor|vulnerability)'s entry\b"
    r"|\bthe main analysis\b|\bcovered here\b"
    r"|\b(?:adds?|added|removes?|removed|drops?|dropped|replac(?:e|es|ed)|rewr(?:ite|ites|ote|itten)|"
    r"keeps?|kept|shortens?|shortened|splits?|rewords?|reworded|moves?|moved|merges?|merged|"
    r"updates?|updated|corrects?|corrected) (?:the|a) (?:first|second|third|new|old) action\b"
    r"|\b(?:the|a) (?:first|second|third|new|old) action (?:now|item|line|string)\b"
    r"|\b(?:the|a) (?:first|second|third|new|old) action (?:and|with) the [\w-]+ "
    r"(?:advice|text|lines?|sentences?|paragraphs?|guidance|section|note|wording)\b"
    r"|\b(?:the|a) (?:first|second|third) action(?=\s*[.,;:)])"
    r"|\b(?:the|a) (?:shortened|replaced|reworded) action\b|\bthe action line\b"
    r"|\bthe labelled lines?\b",
    re.IGNORECASE,
)

# PD-13: a KEV remediation deadline is a US-FCEB compliance date, never a
# reason for this constituency to act. Seven entries carried one in the
# 2026-09-16..29 window, one in a critical entry's headline.
_KEV_DEADLINE_RE = re.compile(
    r"\b(?:KEV|CISA)(?:'s)? (?:remediation )?(?:deadline|due date)\b"
    r"|\bremediation (?:deadline|due date)\b"
    r"|\b(?:\d+|two|three|seven|fourteen|twenty-one)-day (?:KEV |remediation )?deadline\b"
    r"|\bdue date of \d{4}-\d{2}-\d{2}\b",
    re.IGNORECASE,
)

# The OTHER half of the same § Style and output discipline sentence, which the 2026-08-30 check
# did not implement: "frontmatter field names (`cves[]`, `techniques[]`,
# `actions[]`, …) never appear" in reader-facing text. The bracket form is what
# makes this unambiguous — "the sources disagree" is English, "the sources[]
# record" is the entry narrating its own schema at a reader who has never seen
# it. Three instances shipped in the 2026-08-30 → 2026-09-06 window alone
# (gitspawn `cves[]`, MoiClient `evidence[]`, Thomson Reuters `techniques[]`),
# which is the second-instance trigger the 2026-08-30 audit's watch item 5 set.
_FIELD_REF_RE = re.compile(
    r"\b(?:cves|techniques|actions|sources|closed_sources|evidence|entities|"
    r"references|affected_products|updates|tags|regions|sectors)\[\]",
)

# The THIRD shape in the same § Style and output discipline sentence: "PD numbers,
# phase names, gate/verifier mechanics". The 2026-09-20 audit found a
# `sourcing_note` shipping the literal "(PD-5)" — a prime-directive number
# that means nothing to a reader and everything to this repo. Neither of the
# two regexes above could see it. Deliberately NARROW: only tokens that
# cannot plausibly be threat-intel prose. "Phase 2" was tried and dropped —
# campaigns and exploit chains have phases, and the pattern fired on "Phase 2
# of the campaign deployed a loader", which is exactly the register the entry
# is supposed to be written in. A dotted phase number (`Phase 5.7`) is this
# repo's numbering and nothing else's, so that form stays.
_HOUSE_REF_RE = re.compile(
    r"\bPD-\d{1,2}\b"
    r"|\bPhase \d\.\d+\b"
    r"|\bcheck_run\.py\b"
    r"|\bprior[- ]coverage index\b"
    r"|\bverifier loop\b",
    re.IGNORECASE,
)


# The verifier's most frequent final-iteration finding since
# 2026-11-20 (F11, at least six fires) was a `sourcing_note` that ran past two
# sentences of provenance, or pointed at another entry of the store. The rule
# lived only in the verifier's checklist, so the composer never saw it and
# every fire paid a verifier iteration to learn it: 40 of the 64 entries
# published from 2026-11-20 to 2026-12-03 carried three or more sentences.
_SOURCING_NOTE_MAX_SENTENCES = 2
# Two sentences stacked with semicolons are still a paragraph. 90 words is
# above the 90th percentile of the store's two-sentence notes (84).
_SOURCING_NOTE_MAX_WORDS = 90
_STORE_XREF_RE = re.compile(
    r"\b(?:an?|the) (?:earlier|later|separate|sibling|companion|existing|previous|prior) "
    r"entr(?:y|ies)\b",
    re.IGNORECASE,
)
# A period that ends an abbreviation or an initial does not end a sentence.
_ABBREV_TAIL_RE = re.compile(
    r"(?:\b(?:e\.g|i\.e|etc|vs|cf|approx|incl|Inc|Ltd|Corp|Co|No|Nr|Dr|Mr|Ms|St|"
    r"Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec|U\.S|U\.K)|\b[A-Z])\.$"
)


def _sentence_count(text: str) -> int:
    """Sentences in a short prose field. Links collapse to their text first,
    so a URL's dots never count, and a period after an abbreviation or an
    initial ("e.g.", "U.S.", "J.") does not end a sentence."""
    flat = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text or "").strip()
    if not flat:
        return 0
    n = 1
    for m in _SENTENCE_END_RE.finditer(flat):
        if not _ABBREV_TAIL_RE.search(flat[:m.start() + 1]):
            n += 1
    return n


def _echoes_source_word(phrase: str, text: str) -> bool:
    """True when a self-reference hit ("the run") is the SOURCE's vocabulary,
    not the pipeline's: the same noun appears inside a quotation in the same
    text. AI-lab incident reports talk about training and agent runs, and an
    entry that quotes OpenAI's "The run was killed 2.5 hours later" and then
    says "the run did not stop automatically" is describing OpenAI's run
    (false positive on 2026-09-29/openai-dns-tunnel-sandbox-escape-self-
    replicating-injection). A genuine self-reference ("as of this run") has
    no such quotation behind it, so it still fires."""
    noun = phrase.split()[-1].lower()
    for q in re.findall(r"[\"\u201c]([^\"\u201d]{3,400})[\"\u201d]", text):
        if re.search(rf"\b{re.escape(noun)}\b", q, re.IGNORECASE):
            return True
    return False


def check_reader_text_internals(run_entries: list[dict], run_id: str | None = None,
                                enforce_v417: bool = False, budgeted: set[str] = frozenset()) -> None:
    """Reader-facing entry text must describe the threat, never the fire.

    `prompts/cti-run.md` § Style and output discipline scopes this to the title, headline,
    summary, sourcing_note, body and changelog sections, and names the exact
    shape: "referencing the production process ('as of this run', 'this run's
    own re-check' — use the date instead)". A reader has no idea what a run is,
    and the phrase silently dates the claim to nothing.

    Deliberately RUN-SCOPE ONLY, and deliberately not applied to `--all`. The
    2026-08-30 audit measured roughly 95 entries store-wide carrying this in a
    `sourcing_note`, accumulated over months. Firing on all of them would light
    up `--all` permanently and drown the zero-warning discipline in backlog;
    what stops the bleeding is catching each fire's own entries before they
    commit. The historical backlog is an audit sweep, one changelog record at a
    time, not a gate.

    WARN, never FAIL: the fix is always a deletion or a date substitution, and
    no claim in the entry is wrong.

    **The body is checked too.** § Style and output discipline scopes the rule to
    "entry title, headline, summary, sourcing_note, body and changelog
    sections", and `READER_FIELDS` holds four of these six. The 2026-09-20
    audit found all three of its window's violations in the body. The body
    walk covers the **main analysis plus the sections this fire itself wrote**
    (matched by their record's `at`), never an earlier fire's section — a
    warning the current fire cannot attribute to its own composition is one it
    will learn to skip."""
    flagged: list[str] = []
    for e in run_entries:
        own_ats = {str(r.get("at")) for r in (e.get("updates") or [])
                   if run_id is None or str(r.get("run_id") or "") == str(run_id)}
        main, sections = cm.split_update_sections(e.get("body") or "")
        surfaces = [(f, e.get(f)) for f in READER_FIELDS]
        surfaces.append(("body", main))
        for sec in sections:
            if str(sec.get("at")) in own_ats:
                surfaces.append((f"body section {sec.get('at')}", sec.get("body")))
        surfaces += [(f"body section {r.get('at')} change line", r["change"].get("line")) for r in e.get("updates") or []
                     if str(r.get("at")) in own_ats and isinstance(r.get("change"), dict)]
        is_new = run_id is not None and str(e.get("run_id") or "") == str(run_id)
        for a in (e.get("actions") or []):
            surfaces.append(("actions", a))
        ia = e.get("immediate_action")
        if isinstance(ia, dict):
            surfaces.append(("immediate_action", f"{ia.get('title') or ''} {ia.get('action') or ''}"))
        own_fields = {str(f) for r in (e.get("updates") or [])
                      if run_id is not None and str(r.get("run_id") or "") == str(run_id)
                      for f in (r.get("fields") or [])}
        note = e.get("sourcing_note")
        if enforce_v417 and isinstance(note, str) and (is_new or "sourcing_note" in own_fields):
            n = _sentence_count(note)
            words = len(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", note).split())
            size = (f"{n} sentences" if n > _SOURCING_NOTE_MAX_SENTENCES
                    else f"{words} words" if words > _SOURCING_NOTE_MAX_WORDS else "")
            if size and e["id"] not in budgeted:  # `word-budget` holds these to 35 words
                flagged.append(f"{e['id']}: sourcing_note runs {size}: it is at most two "
                               "plain sentences of provenance (who reports it, which record owns "
                               "the id or score, the carve-out in plain words or the disagreement), never the "
                               "method, the retrieval or what the body already says, and at most 90 words")
            xhit = _STORE_XREF_RE.search(note)
            if xhit:
                flagged.append(f"{e['id']}: sourcing_note says {xhit.group(0)!r}: a related entry "
                               "goes in references[], the note names only this finding's sources")
        for field, val in surfaces:
            if not isinstance(val, str):
                continue
            if enforce_v417 and (is_new or field.startswith("body section")):
                chit = _COMPOSITION_RE.search(val) or (
                    _STORE_XREF_RE.search(val) if field != "sourcing_note" else None)
                if chit:
                    flagged.append(f"{e['id']}: {field} says {chit.group(0)!r}: the reader gets the "
                                   "finding, not how the entry is put together. State the fact itself")
            if enforce_v417:
                mhit = _META_REF_RE.search(val)
                if mhit:
                    flagged.append(f"{e['id']}: {field} says {mhit.group(0)!r} — provenance and "
                                   "method belong in the run record; the reader gets the fact "
                                   "(a sourcing_note is two plain sentences of provenance)")
                # The site strips em dashes at render, so on an UPDATED entry only
                # this fire's own sections are checked: forcing a legacy clean-up
                # of text the reader never sees would tax every update.
                if "\u2014" in val and (is_new or field.startswith("body section")):
                    flagged.append(f"{e['id']}: {field} carries an em dash — use a comma, colon, "
                                   "semicolon or parentheses (operator directive 2026-08-29)")
                khit = _KEV_DEADLINE_RE.search(val)
                if khit:
                    flagged.append(f"{e['id']}: {field} says {khit.group(0)!r} — a KEV remediation "
                                   "deadline is a US federal compliance date, never a reason to "
                                   "act (PD-13); say what the exploitation means instead")
            hit = _SELF_REF_RE.search(val)
            if hit and _echoes_source_word(hit.group(0), val):
                hit = None
            if hit:
                flagged.append(f"{e['id']}: {field} says {hit.group(0)!r} — "
                               f"state the date or the fact, not the fire that found it")
            fhit = _FIELD_REF_RE.search(val)
            if fhit:
                flagged.append(f"{e['id']}: {field} says {fhit.group(0)!r} — "
                               f"name the thing, not the frontmatter field that holds it")
            hhit = _HOUSE_REF_RE.search(val)
            if hhit:
                flagged.append(f"{e['id']}: {field} says {hhit.group(0)!r} — "
                               f"house rules and pipeline machinery mean nothing to a reader; "
                               f"state the reason in plain language")
        for rec in (e.get("updates") or []):
            if rec.get("internal"):
                continue  # never rendered
            # Only this fire's own records. Earlier ones are append-only (hard
            # invariant #19): flagging them would produce a warning nothing is
            # permitted to clear, which is worse than the defect it names. The
            # historical backlog is reported by the audit, not by the gate.
            if run_id is not None and str(rec.get("run_id") or "") != str(run_id):
                continue
            summ = rec.get("summary")
            if isinstance(summ, str):
                hit = _SELF_REF_RE.search(summ)
                if hit:
                    flagged.append(
                        f"{e['id']}: updates[{rec.get('at')}].summary says {hit.group(0)!r} — "
                        f"record summaries render on the entry's revision history")
                fhit = _FIELD_REF_RE.search(summ)
                if fhit:
                    flagged.append(
                        f"{e['id']}: updates[{rec.get('at')}].summary says {fhit.group(0)!r} — "
                        f"record summaries render on the entry's revision history")
                if enforce_v417:
                    for rx in (_COMPOSITION_RE, _META_REF_RE, _STORE_XREF_RE):
                        chit = rx.search(summ)
                        if chit:
                            flagged.append(
                                f"{e['id']}: updates[{rec.get('at')}].summary says {chit.group(0)!r}: "
                                "a record summary states what changed in the world or in the facts "
                                "(it renders on the revision history and in the feed), never the "
                                "entry's own composition")
                            break

    if flagged:
        for f in flagged:
            warn("reader-text-internals", f)
    else:
        ok("reader-text-internals",
           f"{len(run_entries)} entr{'y' if len(run_entries) == 1 else 'ies'}: "
           f"no production-process self-reference in reader-facing text")


# A vendor status that can change, stated as the reader's present (2026-12-07):
# "no fix yet", "is preparing a fixed build", "fixes pending", "has not released
# a patch". The verifier's rule is that such a status reads "as of <date>"
# (cti-verification.md check 8, F11), and on 2026-12-04 it raised that finding three
# times in one fire, one fix applied to the summary but not the title and
# headline, which cost an iteration. Durable states ("the end-of-life product
# gets no fix", "unpatched Exchange servers" as an entry vector) do not match.
_OPEN_STATUS_RE = re.compile(
    r"\b(?:no (?:security )?(?:patch|fix|update|hotfix|fixed (?:release|version|build))(?:es)?"
    r"(?: is| was)? yet|not yet (?:patched|fixed)|"
    r"(?:is|are) (?:currently |still )?preparing (?:a )?(?:fix|patch|fixed (?:build|release|version)|update)|"
    r"fix(?:es)? (?:is |are )?(?:still )?pending|"
    r"(?:has|have) not (?:yet )?(?:released|shipped|published|issued) (?:a |any )?(?:fix|patch|update)|"
    # "the permanent fix is not yet
    # available", "some branches pending", and a KEV listing state, which CISA
    # changes daily ("CISA's catalogue does not list it", "not in KEV")
    r"(?:fix|patch|update|build|release)(?:es|s)? (?:is |are )?(?:still )?not (?:yet )?(?:available|released|out)|"
    r"(?:branch|branches|version|versions|build|builds|release|releases|platforms?) (?:are |is |remain |remains )?"
    r"(?:still )?pending|"
    r"not (?:yet )?(?:in|on|listed (?:in|on|by)) (?:CISA'?s? )?(?:KEV|Known Exploited)|"
    r"(?:KEV|KEV catalogu?e|CISA'?s? catalogu?e) (?:does|did) not (?:yet )?(?:list|include|carry)|"
    r"CISA (?:does|did) not (?:yet )?list|"
    # 2026-12-16 retro R3: an exploitation or exploit-code state, which the
    # verifier asked to date in two summaries of one fire
    r"no (?:source|vendor|report|advisory|researcher)s? (?:yet )?(?:reports?|reported|confirms?|confirmed|"
    r"mentions?|describes?) (?:any |active |in-the-wild )?(?:exploitation|exploit|attacks?)|"
    r"no (?:public |known |published )?(?:proof[- ]of[- ]concept|PoC|exploit code|public exploit)s?|"
    r"no (?:known|reported|confirmed|observed|public) (?:active |in-the-wild )?exploitation|"
    r"not (?:yet )?(?:known|reported|observed|seen) (?:to be |to have been |as )?exploited)\b",
    re.IGNORECASE)
_STATUS_DATE_RE = re.compile(
    r"\b\d{4}-\d{2}-\d{2}\b|\b(?:January|February|March|April|May|June|July|August|September|"
    r"October|November|December) \d{1,2}, \d{4}\b")
_STATUS_SENT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"'(*])")


def check_status_as_of(run_entries: list[dict], run_id: str | None = None) -> None:
    """A changeable vendor status in text this fire wrote carries its date.

    Run scope only: a new entry's title, headline, summary, actions and main
    analysis, and on an updated entry this fire's own sections plus the fields
    its record names (`body` for the main analysis). WARN: the fix is adding
    "as of <the day the page was read>" to the sentence, or the vendor's own
    dated words, never a guess that the status still holds."""
    flagged: list[str] = []
    for e in run_entries:
        is_new = run_id is not None and str(e.get("run_id") or "") == str(run_id)
        own = [r for r in (e.get("updates") or [])
               if run_id is None or str(r.get("run_id") or "") == str(run_id)]
        if not is_new and not own:
            continue
        named = {str(f).split(".")[0].split("[")[0] for r in own for f in (r.get("fields") or [])}
        main, sections = cm.split_update_sections(e.get("body") or "")
        surfaces = []
        for f in ("title", "headline", "summary"):
            if is_new or f in named:
                surfaces.append((f, e.get(f)))
        if is_new or "actions" in named:
            surfaces += [("actions", a) for a in (e.get("actions") or [])]
        if is_new or "body" in named:
            surfaces.append(("body", main))
        own_ats = {str(r.get("at")) for r in own}
        for sec in sections:
            if str(sec.get("at")) in own_ats:
                surfaces.append((f"body section {sec.get('at')}", sec.get("body")))
        for field, val in surfaces:
            if not isinstance(val, str):
                continue
            flat = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", " ".join(val.split()))
            for sent in _STATUS_SENT_RE.split(flat):
                m = _OPEN_STATUS_RE.search(sent)
                if m and not _STATUS_DATE_RE.search(sent):
                    flagged.append(f"{e['id']}: {field} says {m.group(0)!r} with no date: a status "
                                   "that can change reads \"as of <the day the page was read>\"")
                    break
    if flagged:
        for f in flagged:
            warn("status-as-of", f)
    else:
        ok("status-as-of", f"{len(run_entries)} entr{'y' if len(run_entries) == 1 else 'ies'}: "
           "every open vendor status this fire wrote carries its date")


_TRANSLATED_RE = re.compile(r"\(translated from [A-Z][a-z]+\)")


def check_translation_marker(run_entries: list[dict], run_id: str | None = None) -> None:
    """"(translated from German)" marks a quotation. On a paraphrase it says nothing.

    Run scope only, over the same text as `status-as-of` minus the actions: WARN
    when no quotation mark stands between the previous marker, or the start of
    the paragraph, and the marker."""
    flagged: list[str] = []
    for e in run_entries:
        is_new = run_id is not None and str(e.get("run_id") or "") == str(run_id)
        own = [r for r in (e.get("updates") or [])
               if run_id is None or str(r.get("run_id") or "") == str(run_id)]
        if not is_new and not own:
            continue
        named = {str(f).split(".")[0].split("[")[0] for r in own for f in (r.get("fields") or [])}
        main, sections = cm.split_update_sections(e.get("body") or "")
        surfaces = [(f, e.get(f)) for f in ("title", "headline", "summary") if is_new or f in named]
        if is_new:
            surfaces.append(("body", main))
        own_ats = {str(r.get("at")) for r in own}
        surfaces += [(f"body section {s.get('at')}", s.get("body")) for s in sections if str(s.get("at")) in own_ats]
        for field, val in surfaces:
            for para in re.split(r"\n\s*\n", val if isinstance(val, str) else ""):
                start = 0
                for m in _TRANSLATED_RE.finditer(para):
                    if not re.search("[\"\u201c\u201d\u201e\u00ab\u00bb]", para[start:m.start()]):
                        flagged.append(f"{e['id']}: {field} has {m.group(0)!r} on a sentence without a quotation: "
                                       "take the marker out, or quote the words it stands for")
                    start = m.end()
    if flagged:
        for f in flagged:
            warn("translation-marker", f)
    else:
        ok("translation-marker", "every translation marker this fire wrote stands on a quotation")


_KEV_WORDS_RE = re.compile(r"Known Exploited Vulnerabilit|\bKEV\b", re.I)


def _cached_page_names_kev(url: str, run_id: str, cve: str) -> bool:
    """A run-cached body of `url` names `cve` within 400 characters of the KEV
    catalogue's name."""
    import hashlib
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    pat = re.compile(r"(?<![0-9A-Za-z])" + re.escape(cve) + r"(?!\d)", re.I)
    for mode in ("extract", "html", "jina", "url", "pdf"):
        try:
            body = (WORK_DIR / run_id / "quote-bodies" / f"{key}.{mode}.txt").read_text(
                encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in pat.finditer(body):
            if _KEV_WORDS_RE.search(body[max(0, m.start() - 400):m.end() + 400]):
                return True
    return False


def check_kev_tags(run_entries: list[dict], run_id: str | None = None) -> None:
    """A `cisa-kev` status this fire wrote rests on a cited page that lists it
    (2026-12-13 audit retro R2: 16 entries carried the tag on no page
    that names the listing, found one by one by the audit's verifier passes).
    Run scope: a new entry's cves[], and an updated entry's when this fire's
    record names `cves`. Passes on a cited cisa.gov page (the catalogue feed
    `entry_record.py kev-tag` cites, a KEV alert) or a cited page whose cached
    body names the CVE beside the catalogue. WARN, fixed by `kev-tag` on an
    updated entry or the feed in a new entry's `sources[]`."""
    flagged, checked = [], 0
    for e in run_entries:
        is_new = run_id is not None and str(e.get("run_id") or "") == str(run_id)
        own = [r for r in (e.get("updates") or []) if str(r.get("run_id") or "") == str(run_id)]
        if not is_new and not any(str(f).split("[")[0].split(".")[0] == "cves"
                                  for r in own for f in (r.get("fields") or [])):
            continue
        # a CVE record names the listing too, but it is cited for fix data only
        urls = [str(x.get("url") or "") for x in counted_sources(e)]
        if any(re.match(r"https://(?:www\.)?cisa\.gov/", u) for u in urls):
            continue
        for c in e.get("cves") or []:
            if not isinstance(c, dict) or "cisa-kev" not in (c.get("status") or []):
                continue
            checked += 1
            cve = str(c.get("id") or "")
            if not any(_cached_page_names_kev(u, run_id or "", cve) for u in urls if u.startswith("https://")):
                flagged.append(f"{e['id']}: {cve} carries cisa-kev, and no cited page names its listing "
                               "(no cisa.gov source, no cached cited page naming it beside the catalogue): "
                               f"`python3 tools/entry_record.py kev-tag {e['id']} {cve} --run-id <run-id>` on an "
                               "updated entry, the catalogue feed in a new entry's sources[]")
    for f in flagged:
        warn("kev-tag-cited", f)
    if not flagged:
        ok("kev-tag-cited", f"{checked} cisa-kev status(es) this fire wrote rest on a cited page"
           if checked else "no cisa-kev status written without a cisa.gov source")


_BODY_CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.I)


# A link the text itself marks as unproven. The rule asks cves[] for
# what the primary says the actor used or tried, and the 2026-12-12 Czech
# ministry entry names NemesIIS only as "Deník N's unconfirmed link".
_SUSPECTED_RE = re.compile(
    r"\b(?:unconfirmed|not (?:yet )?confirmed|unverified|suspect(?:ed|s)?|possibl[ey]|"
    r"may have|might have|could have|speculat\w*|alleged(?:ly)?|unclear whether|unproven)\b", re.I)


def _sentence_bounds(text: str, at: int) -> tuple[int, int]:
    """The start and end of the sentence holding offset `at` (a period and a
    space, or a line break, ends one, so version numbers never split it)."""
    start = max(text.rfind(". ", 0, at), text.rfind("\n", 0, at)) + 1
    ends = [x for x in (text.find(". ", at), text.find("\n", at)) if x >= 0]
    return start, (min(ends) if ends else len(text))


def _only_suspected(cve: str, text: str) -> bool:
    """True when every mention of `cve` has an explicit doubt marker within
    150 characters in the same sentence (data/cves.json `mentions` still
    finds the entry by it)."""
    spans = [m.start() for m in re.finditer(re.escape(cve), text, re.I)]
    if not spans:
        return False
    for at in spans:
        start, end = _sentence_bounds(text, at)
        if not _SUSPECTED_RE.search(text[max(start, at - 150): min(end, at + 150)]):
            return False
    return True


# The verbs of a sentence that lists what an advisory fixes or rates.
_FIX_SENTENCE_RE = re.compile(
    r"\b(?:fix(?:es|ed)?|patch(?:es|ed)?|address(?:es|ed)?|resolve[sd]?|remediat\w+|correct(?:s|ed)?|"
    r"rate[sd]?|score[sd]?|assign(?:s|ed)?|disclose[sd]?|publishe[sd])\b", re.I)


def _named_as_fixed(cve: str, text: str) -> bool:
    """True when a sentence naming `cve` says something fixes, rates or
    discloses it, the batch `advisory-cves` asks cves[] to carry. A CVE named
    only as precedent or as an alternative explanation is context."""
    for m in re.finditer(re.escape(cve), text, re.I):
        start, end = _sentence_bounds(text, m.start())
        if _FIX_SENTENCE_RE.search(text[start:end]):
            return True
    return False


def check_campaign_cves(run_entries: list[dict], run_id: str | None = None) -> None:
    """A threat or incident entry this fire wrote lists in `cves[]` every CVE
    its main analysis names (cti-run.md Phase 3
    step 6: an alert on any CVE the actor used or tried must find the campaign).
    The 2026-12-10 GT13 record named six CVEs the sensors saw tried and `cves[]`
    held two. Run scope: a new entry, and an updated one whose record names
    `body`. WARN: add each the cited report says the actor used or tried
    (status `exploited`), or take a CVE named only for contrast out of the
    analysis. A CVE every mention of which the text marks as an unproven
    link ("unconfirmed", "suspected") is no defect."""
    flagged = []
    for e in run_entries:
        if e.get("kind") not in ("threat", "incident"):
            continue
        is_new = run_id is not None and str(e.get("run_id") or "") == str(run_id)
        own = [r for r in (e.get("updates") or []) if str(r.get("run_id") or "") == str(run_id)]
        if not is_new and not any(str(f).split("[")[0] == "body" for r in own for f in (r.get("fields") or [])):
            continue
        main, _ = cm.split_update_sections(e.get("body") or "")
        have = {str(c.get("id") or "").upper() for c in (e.get("cves") or []) if isinstance(c, dict)}
        missing = sorted(c for c in {c.upper() for c in _BODY_CVE_RE.findall(main)} - have
                         if not _only_suspected(c, main))
        if missing:
            flagged.append(f"{e['id']}: the analysis names {', '.join(missing[:6])}"
                           + (f" (+{len(missing) - 6})" if len(missing) > 6 else "")
                           + " and cves[] does not: list each the cited report says the actor used or tried "
                           "(status exploited), so an alert on it finds the campaign")
    for f in flagged:
        warn("campaign-cves", f)
    if not flagged:
        ok("campaign-cves", "every CVE a threat or incident analysis of this fire names is in its cves[]")
    # A vulnerability entry names other CVEs for context (an earlier
    # flaw, a sibling advisory), so one name is no defect. A batch is: the
    # 2026-12-13 audit's nginx update listed six newly fixed flaws by CVE in
    # its section and none in cves[], so data/cves.json and the CVE pages
    # never carried them. Three or more in one text this fire wrote, each named
    # in a sentence that says something fixes, rates or discloses it (the audit's Ivanti entry
    # named two earlier flaws as an alternative cause
    # and a 2024 flaw as precedent, none of them this advisory's).
    batch = []
    for e in run_entries:
        if e.get("kind") != "vulnerability":
            continue
        is_new = run_id is not None and str(e.get("run_id") or "") == str(run_id)
        own_at = {str(r.get("at")) for r in (e.get("updates") or []) if str(r.get("run_id") or "") == str(run_id)}
        main, sections = cm.split_update_sections(e.get("body") or "")
        have = {str(c.get("id") or "").upper() for c in (e.get("cves") or []) if isinstance(c, dict)}
        texts = ([("main analysis", main)] if is_new else []) + [
            (f"section {sec.get('at')}", sec.get("body") or "") for sec in sections
            if is_new or str(sec.get("at")) in own_at]
        for where, text in texts:
            missing = sorted(c for c in {c.upper() for c in _BODY_CVE_RE.findall(text)} - have
                             if _named_as_fixed(c, text))
            if len(missing) >= 3:
                batch.append(f"{e['id']}: its {where} names {len(missing)} CVEs cves[] does not carry "
                             f"({', '.join(missing[:6])}{' ...' if len(missing) > 6 else ''}): list each the "
                             "advisory fixes or rates, with its fixed version, so the CVE index finds it")
    for f in batch:
        warn("advisory-cves", f)
    if not batch:
        ok("advisory-cves", "no vulnerability text of this fire names three or more CVEs outside cves[]")


def check_cve_epss(entries: list[dict], store_mode: bool = False) -> None:
    """`cves[].epss` is the FIRST.org EPSS *probability* — a number in [0, 1].

    Not a percentage, not the EPSS percentile, not a string, and never carrying
    a provenance suffix. New entries carry none: the value moves daily and
    a stored one is stale the next day. The check stays for the entries that have it
    and never asks for one. The store publishes itself as a machine-readable base
    for automated triage, and a consumer reading `epss: 55.85` as a probability,
    or `epss: "0.27 (EUVD)"` as a number, gets nonsense out.

    This exists because the field's units were never written down anywhere in
    the repo — `docs/pipeline.md` and `prompts/entry-template.md` carried only
    `epss: null` — and eight months of fires each decided for themselves. The
    2026-08-30 → 2026-09-06 window published two 100x-wrong values in seven
    days, and the second one was worse than a slip: on 2026-09-01 iteration 1
    set the correct FIRST.org probability and iteration 2 *reverted* it to the
    percentage, reasoning that "the store's convention is a percentage number
    (confirmed by a pre-existing entry with epss: 1.37, impossible as a raw 0-1
    probability)". A wrong legacy value taught a verifier the wrong convention
    and it overrode a correct fix. Undefined units do not stay a small problem.

    Note the deliberate limit: this catches the *unambiguous* violations — a
    value above 1, or one that is not a number at all. A percentage that
    happens to land inside [0, 1] (0.377 for a true 0.00377) is invisible to
    any offline check, which is why `docs/pipeline.md` now states the units and
    requires the FIRST.org value rather than a relay's rendering of it.

    FAIL in run scope (a fire fixes its own before commit); WARN under `--all`,
    where the subject is historical entries the quality audit corrects through
    their changelogs one record at a time."""
    report = warn if store_mode else fail
    problems: list[str] = []
    n_values = 0
    for e in entries:
        for i, rec in enumerate(e.get("cves") or []):
            if not isinstance(rec, dict):
                continue
            raw = rec.get("epss")
            if raw is None or raw == "":
                continue
            n_values += 1
            cid = rec.get("id") or f"cves[{i}]"
            # The store writes this as a quoted decimal ("0.0047"); accept that
            # shape and judge the VALUE, which is what a consumer misreads.
            try:
                val = float(str(raw).strip())
            except (TypeError, ValueError):
                problems.append(
                    f"{e['id']}: {cid} epss={raw!r} does not parse as a decimal — the field "
                    f"carries the FIRST.org EPSS probability alone; a percent sign or a "
                    f"provenance suffix belongs in sourcing_note, not in the value")
                continue
            if not (0.0 <= val <= 1.0):
                problems.append(
                    f"{e['id']}: {cid} epss={raw!r} is outside [0, 1] — EPSS is a probability, "
                    f"not a percentage or a percentile; take the `epss` field from "
                    f"api.first.org/data/v1/epss, not the `percentile` field")
    if problems:
        for p in problems:
            report("cve-epss", p)
    else:
        ok("cve-epss", f"{n_values} epss value(s): every one a number in [0, 1]"
                       if n_values else "no epss values to check")


def check_frontmatter_yaml_portability(targets: list[tuple[str, Path]]) -> None:
    """Frontmatter must parse under a standards-compliant YAML parser, not only
    under this repo's own lenient one.

    `content_model.parse_yaml_subset` is deliberately permissive, so a
    double-quoted scalar carrying a Windows path (`"... C:\\ProgramData\\X\\"`)
    or an unescaped inner quote (`"... a "data breach" in March"`) reads back
    with exactly the intended value here while a compliant parser rejects the
    whole document. Nothing inside this repo trips over it — but the entry store
    is published as a machine-readable knowledge base for downstream triage
    agents, and a file only this parser can read is not that.

    The fix is always local to the scalar and never changes its value: quote it
    single ('...') or use a block scalar, so backslashes and inner double quotes
    stay literal.

    WARN, never FAIL: the value on disk is correct and every consumer in this
    repo reads it correctly — what is wrong is the serialization, and the
    zero-warning discipline is the right deadline for it.

    That parser is PyYAML, which .claude/hooks/setup-deps.sh installs."""
    bad: list[str] = []
    for label, path in targets:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        front, _ = cm.split_frontmatter(text)
        if front is None:
            continue
        try:
            yaml.safe_load(front)
        except Exception as e:  # noqa: BLE001 — any parser complaint is the finding
            first = str(e).splitlines()
            detail = next((ln.strip() for ln in first
                           if "found" in ln or "expected" in ln), first[0].strip())
            bad.append(f"{label}: frontmatter is not standards-compliant YAML — {detail}")

    if bad:
        for b in bad:
            warn("frontmatter-yaml", b)
    else:
        ok("frontmatter-yaml",
           f"{len(targets)} file(s) parse under a standards-compliant YAML parser")


def check_frontmatter_duplicate_keys(targets: list[tuple[str, Path]]) -> None:
    """No key repeats inside one mapping of a frontmatter block.

    Every parser this store meets (content_model.parse_yaml_subset, PyYAML's
    safe_load) keeps the LAST value of a repeated key without a word, so a
    hand edit that adds `change:` to a `sources_changed` item already carrying
    one silently drops the first value. The 2026-12-06 fire's record held
    exactly that and only the verifier, reading the file by eye, saw it.
    FAIL: the file on disk says two things and the reader gets one."""
    bad: list[str] = []
    for label, path in targets:
        try:
            front, _ = cm.split_frontmatter(path.read_text(encoding="utf-8"))
        except OSError:
            continue
        if front is None:
            continue
        for line, key in cm.duplicate_keys(front):
            bad.append(f"{label}: frontmatter line {line} repeats the key {key!r} "
                       "inside one mapping (every parser keeps only the last value). "
                       "Merge the two into one key")
    if bad:
        for b in bad:
            fail("frontmatter-keys", b)
    else:
        ok("frontmatter-keys", f"{len(targets)} file(s) carry no repeated frontmatter key")


def check_product_sync(entries: list[dict], registry: dict) -> None:
    """Every `affected_products[]` string resolves to a registry `product:`
    record, so a reader landing on the product entity sees every release of
    it in one place and the threat graph carries the node.

    WARN, never FAIL: an entry naming a product the registry has not met yet
    is a sync away from correct (`python3 tools/sync_products.py`), and the
    entry itself is not wrong — it said exactly what was affected. Vendor-only
    strings ("Microsoft") are deliberately not entities and never warn."""
    aliases = cm.product_alias_index(registry)
    missing: dict[str, list[str]] = {}
    n_linked = 0
    for e in entries:
        for raw in e.get("affected_products") or []:
            key = cm.product_key(str(raw), aliases)
            if not key:
                continue  # vendor-only string, by design not an entity
            if key in registry:
                n_linked += 1
            else:
                missing.setdefault(str(raw), []).append(e["id"])
    if missing:
        shown = sorted(missing)[:6]
        warn("product-entities",
             f"{len(missing)} affected_products[] spelling(s) resolve to no registry "
             f"product record ({', '.join(shown)}"
             + (", …" if len(missing) > len(shown) else "")
             + ") — run `python3 tools/sync_products.py`")
    else:
        n_products = sum(1 for v in registry.values()
                         if isinstance(v, dict) and v.get("type") == "product")
        ok("product-entities",
           f"{n_linked} affected_products[] reference(s) resolve to "
           f"{n_products} product entit{'y' if n_products == 1 else 'ies'}")


def check_references_resolve(entries: list[dict], entries_by_id: dict[str, dict]) -> None:
    """--all: every references[] value must resolve to an existing entry file
    (globally). Per-run mode covers a new entry's references via the dedup
    check; this is the store-wide sweep.

    Severity follows commit state (same pattern as check_prompt_version): a
    dangling link on an UNCOMMITTED (new/modified) entry FAILs — this is the
    moment it must be fixed, the target was mistyped or never written. A
    dangling link on an already-committed entry WARNs: a historical dangling
    link is repaired through the entry's changelog (an `improvement` record),
    not silently, and a permanent FAIL would keep `--all` red forever —
    training the operator to ignore it and masking NEW failures. The WARN
    keeps the defect visible without poisoning the exit code."""
    dirty: set[str] | None = None
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "--", "entries/"],
            capture_output=True, text=True, cwd=ROOT, timeout=15)
        if proc.returncode == 0:
            dirty = {ln[3:].strip().strip('"') for ln in proc.stdout.splitlines() if ln.strip()}
    except Exception:
        dirty = None  # git unavailable (fixture root) → conservative: treat all as uncommitted
    entry_rel = lambda e: f"entries/{e.get('id', '')}.md"  # noqa: E731 — id is YYYY-MM-DD/slug

    bad_new: list[str] = []
    bad_old: list[str] = []
    for e in entries:
        problems = []
        for ref in e.get("references") or []:
            if str(ref) not in entries_by_id:
                problems.append(f"{e['id']}: references value {ref!r} does not resolve")
        if not problems:
            continue
        committed = dirty is not None and entry_rel(e) not in dirty
        (bad_old if committed else bad_new).extend(problems)
    for b in bad_new[:12]:
        fail("references", b)
    if len(bad_new) > 12:
        fail("references", f"(+{len(bad_new) - 12} more unresolved links on uncommitted entries)")
    for b in bad_old[:12]:
        warn("references", b + " — committed history, grandfathered (WARN, not FAIL; repair via a changelog record)")
    if len(bad_old) > 12:
        warn("references", f"(+{len(bad_old) - 12} more grandfathered unresolved links)")
    if not bad_new and not bad_old:
        ok("references", "all references[] links resolve to existing entries")


NOTIFY_OUTCOMES = ("owed", "sent", "withheld", "failed")


def notification_problems(run: dict, now: datetime) -> tuple[list[str], list[str]]:
    """(FAILs, WARNs) of a record's `publish_notifications`: one row per
    message to the operator, written by `publish_run.py live` as `owed` and closed
    by `notified`. A record without the key passes. What was due is not derived
    from the entries here: a later run can raise one, and `live` wrote the set."""
    if "publish_notifications" not in run:
        return [], []
    rid, rows = run.get("run_id"), run["publish_notifications"]
    if not isinstance(rows, list):
        return [f"{rid}: publish_notifications is no list of rows"], []
    fails, warns = [], []
    started = _parse_iso_utc(run.get("started"))
    for i, row in enumerate(rows):
        where = f"{rid}: publish_notifications[{i}]"
        if not isinstance(row, dict):
            fails.append(f"{where} is no mapping with about, outcome and at")
            continue
        about, outcome = str(row.get("about") or ""), row.get("outcome")
        if about != "pipeline" and not cm.ENTRY_ID_RE.match(about):
            fails.append(f"{where}.about {row.get('about')!r} is no entry id and not `pipeline`")
        if outcome not in NOTIFY_OUTCOMES:
            fails.append(f"{where}.outcome {outcome!r} is not one of {', '.join(NOTIFY_OUTCOMES)}")
        if _parse_iso_utc(row.get("at")) is None:
            fails.append(f"{where}.at {row.get('at')!r} is no UTC timestamp")
        if outcome in ("withheld", "failed") and not str(row.get("reason") or "").strip():
            fails.append(f"{where}: a {outcome} notification needs its reason")
        if outcome == "owed" and started is not None and (now - started).total_seconds() > 86400:
            warns.append(f"{rid}: the notification for {about} is still owed, no outcome was recorded")
    return fails, warns


def check_all_run_records(runs: list[dict]) -> None:
    """--all: strict validate_run_record on every record EXCEPT those
    carrying `migrated_from` — the oldest records predate the telemetry
    contract (sub_agents shape, verification arithmetic) and get only a
    minimal identity check: the file parsed (the tolerant collector already
    failed it otherwise) and run_id / date / kind are present. A record from
    before JUDGED_FROM ends with its structure check."""
    n_err = 0
    n_migrated = 0
    n_structure = 0
    now = datetime.now(timezone.utc)
    for r in runs:
        if r.get("migrated_from"):
            n_migrated += 1
            missing = [f for f in ("run_id", "date", "kind") if not r.get(f)]
            if missing:
                n_err += 1
                fail("run-record", f"{r.get('path', r.get('run_id'))}: migrated record missing {missing}")
            continue
        for e in cm.validate_run_record(r):
            # Store severity for the empty-verifier-block error only (immutable
            # history → WARN, same shape as check_verification_confirmation's
            # store_mode and the cve-epss check). A fire whose Phase 5.7 spawn
            # is killed by the content-safety classifier on every attempt of the
            # retry ladder publishes on the documented fail-open with
            # `iterations: []` — and the record is immutable, so that FAIL can
            # never be cleared by any fix and no ledger row can silence it
            # (`warn()` consults the acknowledgment ledger; `fail()` does not).
            # `--all` would therefore be permanently red for a fire that
            # followed the prompt exactly. Observed: 2026-09-09T1726Z-intel,
            # four blocked spawns with request ids on the record; the 2026-09-13
            # audit reproduced the same trip three more times on the same
            # content before verifying those entries in the main agent instead.
            # The invariant is NOT weakened: in run scope this stays a FAIL, so
            # a fire still cannot publish with an empty verifier block, and the
            # warning still has to be reviewed and acknowledged with a reason
            # rather than passing silently.
            if _EMPTY_VERIFIER_BLOCK in e:
                warn("run-record", f"{r.get('run_id')}: {e}")
                continue
            n_err += 1
            fail("run-record", e)
        if not _judged(r):
            n_structure += 1
            continue
        if r.get("kind") not in cm.ACTIVE_RUN_KINDS:
            n_err += 1
            fail("run-kind", f"{r.get('run_id')}: kind {r.get('kind')!r}: a fire is one of {cm.ACTIVE_RUN_KINDS}")
        if r.get("updated_entry_ids") is None:
            n_err += 1
            fail("run-counters", f"{r.get('run_id')}: record without updated_entry_ids")
        # Phase 7 follow-through: a record still carrying no publish_status a
        # day after it started means the publish-status amendment never landed,
        # so the operator cannot tell from state whether the run reached the site.
        if not r.get("publish_status"):
            started = _parse_iso_utc(r.get("started"))
            if started is not None and (now - started).total_seconds() > 86400:
                warn("run-record",
                     f"{r.get('run_id')}: no publish_status >24 h after the run "
                     "started — the Phase 7 publish-status amendment never landed; "
                     "verify the run reached main and the site, then amend the record")
        bad, late = notification_problems(r, now)
        n_err += len(bad)
        for m in bad:
            fail("run-record", m)
        for m in late:
            warn("run-record", m)
        dur = r.get("duration_seconds")
        if isinstance(dur, (int, float)) and dur > RUNAWAY_RUN_SECONDS:
            warn("run-record",
                 f"{r.get('run_id')}: duration_seconds={int(dur)} (~{dur / 3600:.1f} h) "
                 "exceeded the 24 h stall threshold, see the run's own notes")
        # store severity: a published record never changes, so WARN
        check_verification_confirmation(r, store_mode=True)
        if check_run_clock(r, store_mode=True):
            n_err += 1
            fail("run-clock",
                 f"{r.get('run_id')}: completed={r.get('completed')} precedes the "
                 "record's own last verifier/sub-agent timestamp — duration_seconds "
                 "does not cover the whole fire")
    if not n_err:
        ok("run-record",
           f"{len(runs)} run record(s) valid ({n_migrated} migrated, identity-checked only, "
           f"{n_structure} from before {JUDGED_FROM}, structure only)")


# --- what a fire declares, and duplicates ------------------------------------


def _frontmatter_and_body(text: str) -> tuple[dict, str]:
    fm_text, body = cm.split_frontmatter(text)
    return (cm.parse_yaml_subset(fm_text) or {}), (body or "")


def check_changelog_declares_diff(run: dict[str, Any] | None, run_id: str,
                                  content_root: Path, enforce: bool) -> None:
    """A changelog record declares everything its fire changed.

    `silent-edit` asks only whether a modified entry carries SOME record from
    this fire, so one `internal: true, fields: [tags]` record could carry a
    rewritten analysis and a `cves[].status` moved from exploited to
    patch-available past every check, invisibly: internal records never
    render (reproduced by the 2026-09-29 tooling review on the TeamCity
    entry). This diffs each modified entry against the commit the fire
    started from (`_fire_refs`: against HEAD, a commit in the middle of a run
    hid what it held) and requires every changed top-level frontmatter key (except `updates` / `updated_at`,
    which the changelog itself moves) to be named in this fire's `fields`,
    plus `body` when the main analysis or an earlier section changed; a body
    change carried only by internal records FAILs. The verifier found 38
    `fields` mismatches by hand in September."""
    ref = _fire_refs(run_id)[-1] if content_root == ROOT else "HEAD"
    try:
        proc = subprocess.run(["git", "diff", "--name-only", ref, "--", "entries/"],
                              capture_output=True, text=True, cwd=content_root, timeout=15)
    except Exception:
        proc = None
    if proc is None or proc.returncode != 0:
        ok("changelog-fields", "skipped — git diff unavailable for the content root")
        return
    report = fail if enforce else warn
    problems: list[str] = []
    over: list[str] = []
    n = 0
    for rel in [p for p in proc.stdout.split("\n") if p.strip().endswith(".md")]:
        show = subprocess.run(["git", "show", f"{ref}:{rel}"], capture_output=True, text=True,
                              cwd=content_root, timeout=15)
        path = content_root / rel
        if show.returncode != 0 or not path.is_file():
            continue
        try:
            before, body_before = _frontmatter_and_body(show.stdout)
            after, body_after = _frontmatter_and_body(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if str(after.get("run_id") or "") == str(run_id):
            continue  # this fire's own new entry
        recs = [r for r in (after.get("updates") or [])
                if isinstance(r, dict) and str(r.get("run_id") or "") == str(run_id)]
        if not recs:
            continue  # silent-edit reports it
        n += 1
        changed = {k for k in set(before) | set(after)
                   if k not in ("updates", "updated_at") and before.get(k) != after.get(k)}
        own_ats = {str(r.get("at")) for r in recs}
        main_a, secs_a = cm.split_update_sections(body_after)
        kept = [main_a.strip()] + [f"{sec.get('at')}\n{(sec.get('body') or '').strip()}"
                                   for sec in secs_a if str(sec.get("at")) not in own_ats]
        main_b, secs_b = cm.split_update_sections(body_before)
        prior = [main_b.strip()] + [f"{sec.get('at')}\n{(sec.get('body') or '').strip()}"
                                    for sec in secs_b if str(sec.get("at")) not in own_ats]
        if kept != prior:
            changed.add("body")
        declared = {str(f) for r in recs for f in (r.get("fields") or [])}
        eid = rel[len("entries/"):-len(".md")]
        missing = sorted(changed - declared)
        if missing:
            problems.append(f"{eid}: this fire changed {missing} but its changelog record's "
                            f"`fields` declares {sorted(declared) or 'nothing'} — name every "
                            "changed field (and `body` for an edit to the analysis)")
        # A field the record names but the fire left as it was (a fix
        # reverted it, as the 2026-12-03 03:56Z credibility 1 back to 2) tells
        # the reader and the audit trail of a change that never happened. The
        # fire's fix-check verifier found it by reading the word diff.
        extra = sorted(f for f in declared - changed - {"body", "updated_at", "updates"}
                       if f in before or f in after)
        if extra:
            over.append(f"{eid}: this fire's record names {extra} in `fields` but the field is "
                        "unchanged since the fire began (a later fix reverted it?): drop it with "
                        f"`python3 tools/entry_record.py amend {eid} --run-id {run_id} --fields <the rest>`")
        if "body" in changed and all(r.get("internal") for r in recs):
            # A citation re-pointed or a few words re-attributed is a metadata-
            # grade fix; a rewritten claim is not. Measure the change in the
            # prose itself (link targets stripped), in words.
            import difflib
            def _words(parts):
                # Removing inline ATT&CK ids (techniques[] carries the mapping) or
                # a defanged indicator (never allowed in an entry) is a policy
                # cleanup with nothing to tell the reader: neither counts.
                # An inline citation group added, removed or re-pointed changes
                # no claim either: drop whole "([Publisher, date](url); …)" groups.
                text = re.sub(r"\s*\(\s*\[[^\]\n]+\]\([^)\s]+\)(?:\s*[;·,]\s*\[[^\]\n]+\]\([^)\s]+\))*\s*\)",
                              "", "\n".join(parts))
                text = re.sub(r"\]\([^)]*\)", "]", text)
                text = re.sub(r"\s*\(\s*T\d{4}(?:\.\d{3})?(?:\s*[,;/]\s*T\d{4}(?:\.\d{3})?)*\s*\)", "", text)
                text = re.sub(r"`?\b[\w.-]+\[\.\][\w.\-/]+`?", "", text)
                return text.split()
            # A paragraph moved without a word changed (labelled lines put
            # back into the contract order, 2026-12-13 audit) tells the reader
            # nothing new: paragraphs both sides carry verbatim drop out of the
            # comparison, so only edited, added or removed paragraphs count.
            from collections import Counter
            pa = [p.strip() for p in re.split(r"\n\s*\n", prior[0]) if p.strip()]
            pb = [p.strip() for p in re.split(r"\n\s*\n", kept[0]) if p.strip()]
            shared = Counter(pa) & Counter(pb)
            def _unshared(paras):
                left = Counter(shared)
                out = []
                for p in paras:
                    if left[p]:
                        left[p] -= 1
                    else:
                        out.append(p)
                return "\n\n".join(out)
            prior_cmp = [_unshared(pa)] + prior[1:]
            kept_cmp = [_unshared(pb)] + kept[1:]
            old_words, new_words = _words(prior_cmp), _words(kept_cmp)
            sm = difflib.SequenceMatcher(a=old_words, b=new_words, autojunk=False)
            changed_words = 0
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal":
                    continue
                gone = " ".join(old_words[i1:i2])
                # Deleting pipeline narration ("this entry does not restate…",
                # an Admiralty letter, a registry key) tells the reader nothing;
                # when the cut also re-punctuates the neighbouring word the
                # opcode is a replace, so only what was inserted counts.
                narration = any(rx.search(gone) for rx in (_META_REF_RE, _SELF_REF_RE,
                                                          _FIELD_REF_RE, _HOUSE_REF_RE))
                if narration and tag == "delete":
                    continue
                if narration and tag == "replace" and (j2 - j1) <= 2:
                    changed_words += j2 - j1
                    continue
                changed_words += max(i2 - i1, j2 - j1)
            if changed_words > SMALL_CHANGE_WORDS:
                problems.append(f"{eid}: the analysis changed by {changed_words} words but this fire's "
                                "only record is `internal: true` — a reader-facing change needs a "
                                "non-internal record and its section (internal records may only "
                                "re-point a citation or re-word a few words). No published entry is "
                                "shortened for its length: put back what was cut only for that")
    for m in problems:
        report("changelog-fields", m)
    for m in over:
        warn("changelog-fields", m)
    if not problems and not over:
        ok("changelog-fields", f"{n} updated entr{'y' if n == 1 else 'ies'}: every changed "
           "field is declared in this fire's changelog record, and no unchanged one")


def _title_tokens(text: str) -> set[str]:
    stop = {"the", "a", "an", "and", "of", "in", "on", "for", "to", "with", "by", "via",
            "from", "its", "is", "as", "at", "cve", "new"}
    return {t for t in re.findall(r"[a-z0-9]+", str(text or "").lower())
            if len(t) > 2 and t not in stop}


def check_dedup_extended(new_entries: list[dict],
                         all_entries: list[dict], registry: dict[str, dict],
                         enforce: bool) -> None:
    """Dedup shapes `check_dedup` cannot see. (1) Two NEW entries of
    this fire that share a CVE: `check_dedup` compares new entries only with
    the rest of the store. (2) Republication without a CVE: a new entry whose
    primary source URL is another entry's primary AND that shares an entity
    key or most of its title is the same finding under a new slug (a
    32-day-later republication of an incident passed every check in the
    tooling review's fixture); the same primary URL alone WARNs. Both are
    cleared by declaring the other entry in `references[]`."""
    report = fail if enforce else warn
    reg = registry or {}
    hits: list[str] = []
    soft: list[str] = []
    new_ids = {e["id"] for e in new_entries}

    def refs(e):
        return {str(r) for r in (e.get("references") or []) if r}

    for i, a in enumerate(new_entries):
        for b in new_entries[i + 1:]:
            overlap = _entry_cve_ids(a) & _entry_cve_ids(b)
            if overlap and b["id"] not in refs(a) and a["id"] not in refs(b):
                hits.append(f"{a['id']} and {b['id']} (both new this fire) share {sorted(overlap)} — "
                            "one finding is one entry; merge them, or declare the distinct finding's "
                            "relation in references[]")
    primaries: dict[str, list[dict]] = {}
    for e in all_entries:
        if e["id"] in new_ids:
            continue
        srcs = [x for x in (e.get("sources") or []) if isinstance(x, dict) and x.get("url")]
        if srcs:
            primaries.setdefault(str(srcs[0]["url"]).rstrip("/"), []).append(e)
    for e in new_entries:
        srcs = [x for x in (e.get("sources") or []) if isinstance(x, dict) and x.get("url")]
        if not srcs:
            continue
        url = str(srcs[0]["url"]).rstrip("/")
        e_ents = {cm.resolve_entity_key(reg, str(k)) for k in (e.get("entities") or []) if k}
        e_tok = _title_tokens(e.get("title"))
        for p in primaries.get(url, []):
            if p["id"] in refs(e):
                continue
            p_ents = {cm.resolve_entity_key(reg, str(k)) for k in (p.get("entities") or []) if k}
            p_tok = _title_tokens(p.get("title"))
            jacc = len(e_tok & p_tok) / max(1, len(e_tok | p_tok))
            if (e_ents & p_ents) or jacc >= 0.5:
                hits.append(f"{e['id']}: same primary source as {p['id']} ({url}) and "
                            f"{'shared entity ' + str(sorted(e_ents & p_ents)) if e_ents & p_ents else f'title overlap {jacc:.0%}'}"
                            " — a development on that finding is a changelog record on it; a distinct "
                            "finding declares it in references[]")
            else:
                soft.append(f"{e['id']}: same primary source as {p['id']} ({url}) — confirm this "
                            "is a distinct finding")
    for m in hits:
        report("dedup-extended", m)
    for m in soft:
        warn("dedup-extended", m)
    if not hits and not soft:
        ok("dedup-extended", f"{len(new_entries)} new entr{'y' if len(new_entries) == 1 else 'ies'}: "
           "no same-fire CVE twins, no undeclared primary-source republication")


_NO_EXPLOIT_RE = re.compile(
    r"\bno (?:known |confirmed |public(?:ly reported)? |reported |observed |active |evidence of |"
    r"sign of |indication of )*(?:in[- ]the[- ]wild )?exploitation\b"
    r"(?!\s+(?:narrative|precondition|prerequisite|mechanism|details?|write-?up|path|technique|chain|vector))"
    r"|\bnot (?:known to (?:be|have been)|reported (?:as|to (?:be|have been))|yet) "
    r"(?:actively )?exploited\b"
    r"|\bno (?:reports?|evidence) (?:of|that) (?:active |in-the-wild )?(?:exploitation|exploited)\b"
    r"|\b(?:reports|states|says) no (?:known )?exploitation\b",
    re.IGNORECASE,
)
_NARRATIVE_RE = re.compile(
    r"\b(?:previously|initially|originally|at (?:the time of )?disclosure|had (?:reported|said|stated)|"
    r"until|before (?:CISA|the KEV|it was)|moved from|was then|at publication|"
    r"as of the \d{4}-\d{2}-\d{2} (?:disclosure|advisory|release|bulletin))\b", re.IGNORECASE)


def check_exploitation_consistency(run_entries: list[dict], enforce: bool) -> None:
    """An entry whose `cves[].status` says exploited must not tell the reader
    there is no exploitation. The 2026-09-29 tooling review found
    three entries whose update record moved a CVE to `exploited` while the
    summary kept saying "no known exploitation" (TeamCity, ServiceNow, macOS
    Screen Sharing): the frontmatter a triage agent reads and the summary a
    human reads said opposite things. A sentence is flagged when it denies
    exploitation and names an exploited CVE or no CVE at all; sentences that
    narrate the earlier state ("at disclosure", "previously") pass. WARN on
    the run's own entries (the fire rewrites the stale sentence)."""
    if not enforce:
        return
    problems: list[str] = []
    for e in run_entries:
        exploited = {str(c.get("id") or "").upper() for c in (e.get("cves") or [])
                     if isinstance(c, dict) and "exploited" in (c.get("status") or [])}
        if not exploited:
            continue
        all_cves = {str(c.get("id") or "").upper() for c in (e.get("cves") or []) if isinstance(c, dict)}
        main, _ = cm.split_update_sections(e.get("body") or "")
        for field, text in (("title", e.get("title")), ("headline", e.get("headline")),
                            ("summary", e.get("summary")), ("body", main)):
            for sent in re.split(r"(?<=[.!?])\s+", str(text or "")):
                if not _NO_EXPLOIT_RE.search(sent) or _NARRATIVE_RE.search(sent):
                    continue
                named = {c.upper() for c in CVE_RE.findall(sent)}
                if named and not (named & exploited):
                    continue  # the sentence is about a companion CVE that is not exploited
                if not named and len(all_cves) > len(exploited):
                    continue  # ambiguous: an unexploited companion CVE may be meant
                problems.append(f"{e['id']}: {field} says {sent.strip()[:140]!r} while cves[] marks "
                                f"{sorted(exploited)} exploited — rewrite the stale sentence where it "
                                "stands (supersession sweep)")
                break
    for m in problems:
        warn("exploitation-consistency", m)
    if not problems:
        ok("exploitation-consistency", "no entry denies exploitation of a CVE its cves[] marks exploited")


def check_run_record_integrity(run: dict[str, Any] | None, enforce: bool) -> None:
    """Internal consistency of the run record's own numbers: the
    iteration counter equals the iterations listed, `duration_seconds`
    equals completed − started (±5 min), both stamps are UTC `Z` times, and a
    final NEEDS_FIXES carries at least one truth or editorial finding (an
    advisory-only iteration is a CLEAN). The tooling review found a record
    stating 0 iterations over six listed, and no check comparing the
    re-stamped clock with the duration."""
    if run is None or not enforce:
        return
    problems: list[str] = []
    ver = run.get("verification") if isinstance(run.get("verification"), dict) else {}
    iters = ver.get("iterations") if isinstance(ver.get("iterations"), list) else []
    vi = run.get("verification_iterations")
    if isinstance(vi, int) and vi != len(iters):
        problems.append(f"verification_iterations {vi} != {len(iters)} iteration(s) listed")
    ts_re = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    for k in ("started", "completed"):
        if not ts_re.match(str(run.get(k) or "")):
            problems.append(f"{k} {run.get(k)!r} is not a UTC timestamp YYYY-MM-DDTHH:MM:SSZ")
    st, co = _parse_iso_utc(run.get("started")), _parse_iso_utc(run.get("completed"))
    dur = run.get("duration_seconds")
    if st and co and isinstance(dur, int) and abs((co - st).total_seconds() - dur) > 300:
        problems.append(f"duration_seconds {dur} != completed − started "
                        f"({int((co - st).total_seconds())} s) — re-stamp both: python3 tools/run_record.py restamp <run-id>")
    if iters:
        final = iters[-1] if isinstance(iters[-1], dict) else {}
        if final.get("verdict") == "NEEDS_FIXES" and \
                int(final.get("truth") or 0) + int(final.get("editorial") or 0) == 0:
            problems.append("the final iteration is NEEDS_FIXES with no truth or editorial finding "
                            "— an advisory-only pass is a CLEAN; record the verdict the findings support")
    for m in problems:
        fail("run-integrity", m)
    if not problems:
        ok("run-integrity", "iteration counter, clock stamps, duration and final verdict are consistent")


_MD_LINK_TEXT_RE = re.compile(r"\[([^\]\n]*)\]\((?:https?://)[^)\s]*\)")
_VERSIONISH_RE = re.compile(r"\b\d+(?:\.\d+)+(?:[-_.][0-9A-Za-z]+)*\b")
# `([Publisher, YYYY-MM-DD](URL))` with one level of parentheses allowed inside the URL
# (e.g. OData keys such as Business(ID=…,Language='DE')).
_CITATION_LINK_RE = re.compile(r"\[[^\]\n]*?(\d{4}-\d{2}-\d{2})\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)")


def _main_words(body: str) -> int:
    main, _ = cm.split_update_sections(body or "")
    return len(re.sub(r"\s+", " ", _MD_LINK_TEXT_RE.sub(r"\1", main)).split())


def _committed_entry(entry_id: str, ref: str = "HEAD") -> tuple[dict, str] | None:
    """The entry as committed at `ref` (HEAD: before this fire's working-tree edit), or None."""
    try:
        proc = subprocess.run(["git", "show", f"{ref}:entries/{entry_id}.md"], capture_output=True,
                              text=True, cwd=ROOT, timeout=15)
        return _frontmatter_and_body(proc.stdout) if proc.returncode == 0 else None
    except Exception:
        return None


TITLE_MAX = 160  # The one-line title every list, feed and graph label shows
TITLE_LIMIT_FROM = (4, 27)  # runs composed before the rule are never re-judged by it
SLUG_RULE_FROM = (4, 29)  # entry ids are permanent: older slugs are never re-judged
# The summary is the TL;DR bullet, feed description and notification text.
# Summaries a December record changed had a median of 118 words (27 of 41 over 100,
# the longest 262), each update adding a sentence instead of replacing one.
SUMMARY_MAX_WORDS = 100
SUMMARY_RULE_FROM = (4, 122)
IMMEDIATE_MAX_WORDS = 60
# a bulletin, KB or release id (XRX26-022, KB5071234, CTX697390, FG-IR-26-281)
_UPDATE_ID_RE = re.compile(r"\b(?:KB\d{5,8}|[A-Z]{2,}[A-Z0-9]*-[A-Z0-9-]*\d[A-Z0-9]*|[A-Z]{2,}\d{4,})\b")


def _slug_defect(entry_id: str, title: str) -> str | None:
    """Why a new entry's slug reads as a broken phrase, or None. The
    path rule was `slugify(title)` cut to 60 characters, which left ids such as
    `...-access-to-an-encrypte` and `...-session-flaw-in-the`."""
    slug = entry_id.split("/", 1)[-1]
    base = re.sub(r"-\d+$", "", slug) or slug
    if base.split("-")[-1] in cm.SLUG_TAIL_STOPWORDS:
        return f"ends on the stopword '{base.split('-')[-1]}'"
    full = cm.slugify(title)
    if len(full) > len(base) and full.startswith(base) and full[len(base)] != "-":
        return "is cut inside a word of its title"
    return None


def check_entry_shape_v417(new_entries: list[dict], run_entries: list[dict], run_id: str,
                           enforce: bool, title_limit: bool = True, slug_rule: bool = True,
                           summary_rule: bool = True, immediate_rule: bool = False,
                           budgeted: set[str] = frozenset()) -> None:
    """Composition-shape checks the 2026-09-29 entry audit found missing. New entries: the body
    carries at least one inline citation
    (FAIL); the headline stays within 120 characters, the main analysis within
    550 words (1,100 for a deep dive), every `sources[]` URL is cited inline
    or by an evidence record (WARN). All of this fire's entries: an inline
    citation's date equals its `sources[]` record's date for the same URL
    (23 hand-found mislabels in September); a `no-patch` status beside a
    `fixed` version with no `patch-available`; a critical entry whose
    `immediate_action` names none of the fixed versions its `cves[]` carries
    (WARN). An existing entry this fire rewrote: a main analysis the fire grew
    past the limit, a headline it lengthened past 120 characters (WARN; the
    2026-10-25 audit found 18 of 37 window entries over the limit, every one
    grown through changelog records the new-entry check never saw). A title
    over 160 characters, on a new entry or lengthened by this fire (WARN:
    titles of the entries published 2026-11-15 to 12-02 had a median
    of 308 characters, and every list, feed and graph label shows them). A
    new entry's slug cut inside a word or ending on a stopword (WARN:
    `tools/entry_record.py path` makes the path). A summary over 100 words on a
    new entry or one whose summary this fire changed (WARN). An
    `immediate_action` over 60 words or two sentences, on a new entry or one
    this fire changed (WARN: the 12 blocks of December had a median of
    87 words and a maximum of 163, and 29% of their first-pass claims failed).
    The length rules skip `budgeted` entries: `word-budget` replaces them there."""
    if not enforce:
        return
    fails: list[str] = []
    warns: list[str] = []
    new_ids = {e.get("id") for e in new_entries}
    for e in run_entries:
        if e.get("id") in new_ids or str(e.get("run_id") or "") == str(run_id):
            continue
        own = [r for r in (e.get("updates") or [])
               if isinstance(r, dict) and str(r.get("run_id") or "") == str(run_id)]
        fields = {f for r in own for f in (r.get("fields") or [])}
        if not own or not fields & {"body", "headline", "title"}:
            continue
        before = _committed_entry(e["id"])
        if before is None:
            continue
        fm_before, body_before = before
        limit = 1100 if e.get("deep_dive") else 550
        words, words_before = _main_words(e.get("body") or ""), _main_words(body_before)
        if words > limit and words > words_before and e["id"] not in budgeted:
            warns.append(f"{e['id']}: this fire's record grew the main analysis from "
                         f"{words_before} to {words} words (limit {limit}) — supersede in place: "
                         "replace the sentences the delta disproves instead of adding to them, "
                         "and cut what the labelled lines already carry")
        head, head_before = str(e.get("headline") or ""), str(fm_before.get("headline") or "")
        if len(head) > 120 and len(head) > len(head_before):
            warns.append(f"{e['id']}: this fire's record lengthened the headline to {len(head)} "
                         "characters — keep it within 120")
        title, title_before = str(e.get("title") or ""), str(fm_before.get("title") or "")
        if title_limit and len(title) > TITLE_MAX and len(title) > len(title_before):
            warns.append(f"{e['id']}: this fire's record lengthened the title to {len(title)} "
                         f"characters — keep it within {TITLE_MAX}: identifier, vendor and product, "
                         "the flaw or event; versions and status belong in the summary")
    # A sources[] record an update appends must be cited somewhere too. The new-entry
    # check below never saw these: the 2026-11-15 audit found an EUVD API record the
    # 2026-11-13 fire added to the SCKit entry with no citation in any section.
    for e in run_entries:
        if e.get("id") in new_ids or str(e.get("run_id") or "") == str(run_id):
            continue
        if not any(isinstance(r, dict) and str(r.get("run_id") or "") == str(run_id)
                   for r in (e.get("updates") or [])):
            continue
        before = _committed_entry(e["id"])
        if before is None:
            continue
        prior = {str(x.get("url")) for x in (before[0].get("sources") or [])
                 if isinstance(x, dict) and x.get("url")}
        cited = set(_BODY_LINK_RE.findall(e.get("body") or "")) | \
            {str(ev.get("source_url") or "") for ev in (e.get("evidence") or []) if isinstance(ev, dict)}
        # 2026-11-29 audit: a record that rewrites the text can also remove a source's last
        # citation and leave its sources[] row behind (the 2026-11-29 audit found
        # two: an NCSC.ch hub post on Drupal, a CERT-Bund WID record on MiCollab).
        cited_before = set(_BODY_LINK_RE.findall(before[1] or "")) | \
            {str(ev.get("source_url") or "") for ev in (before[0].get("evidence") or [])
             if isinstance(ev, dict)}
        for src in e.get("sources") or []:
            if not (isinstance(src, dict) and src.get("url")) or src["url"] in cited:
                continue
            if src["url"] not in prior:
                warns.append(f"{e['id']}: this fire added source {src['url']}, which is never cited "
                             "inline or by an evidence record — cite it at the claim it supports or "
                             "drop it (PD-2)")
            elif src["url"] in cited_before:
                warns.append(f"{e['id']}: this fire removed the last citation of source {src['url']} "
                             "but kept its sources[] record — re-cite it at a claim it supports or "
                             "drop the record (PD-2)")
    for e in new_entries:
        main, _ = cm.split_update_sections(e.get("body") or "")
        links = _BODY_LINK_RE.findall(main)
        if not links and not e.get("closed_sources"):
            fails.append(f"{e['id']}: the body carries no inline citation — every claim is "
                         "followed by ([Publisher, YYYY-MM-DD](URL)) (PD-2)")
        if len(str(e.get("headline") or "")) > 120:
            warns.append(f"{e['id']}: headline is {len(str(e.get('headline')))} characters — "
                         "keep it within 120")
        if title_limit and len(str(e.get("title") or "")) > TITLE_MAX:
            warns.append(f"{e['id']}: title is {len(str(e.get('title')))} characters — keep it "
                         f"within {TITLE_MAX}: identifier, vendor and product, the flaw or event; "
                         "versions and status belong in the summary")
        defect = _slug_defect(str(e.get("id") or ""), str(e.get("title") or "")) if slug_rule else None
        if defect:
            warns.append(f"{e['id']}: the slug {defect}. Entry ids are permanent, so rename the file "
                         "before the first commit to the path `tools/entry_record.py path \"<title>\" "
                         "--date <date>` prints")
        words = len(re.sub(r"\s+", " ", _MD_LINK_TEXT_RE.sub(r"\1", main)).split())
        limit = 1100 if e.get("deep_dive") else 550
        if words > limit and e["id"] not in budgeted:
            warns.append(f"{e['id']}: main analysis is {words} words (limit {limit}) — cut "
                         "background, recaps and repetition; the labelled lines carry the "
                         "actionable part")
        cited = set(_BODY_LINK_RE.findall(e.get("body") or "")) | {str(ev.get("source_url") or "") for ev in (e.get("evidence") or [])
                              if isinstance(ev, dict)}
        for src in e.get("sources") or []:
            if isinstance(src, dict) and src.get("url") and src["url"] not in cited:
                warns.append(f"{e['id']}: source {src['url']} is never cited inline or by an "
                             "evidence record — cite it at the claim it supports or drop it (PD-2)")
    for e in run_entries:
        # A page cited in several dated versions carries one sources[] record per
        # version (CERT-FR's alert revisions, 2026-12-13 audit): a label matching
        # any of them is the page's own date, never only the last record's.
        src_dates: dict = {}
        for x in e.get("sources") or []:
            if isinstance(x, dict) and x.get("url"):
                src_dates.setdefault(str(x.get("url")), set()).add(str(x.get("date") or ""))
        own_ats = {str(r.get("at")) for r in (e.get("updates") or [])
                   if str(r.get("run_id") or "") == str(run_id)}
        main, sections = cm.split_update_sections(e.get("body") or "")
        texts = ([main] if str(e.get("run_id") or "") == str(run_id) else []) + \
                [sec.get("body") or "" for sec in sections if str(sec.get("at")) in own_ats]
        # A citation whose page is not a sources[] record escapes the liveness,
        # blocked-URL and date checks (the 2026-09-30 audit lost a sources[] record while
        # five inline citations to it stayed). Checked over the new entry's main text,
        # this fire's sections, and the main text of an entry this fire rewrote (`body`).
        rewrote = any(str(r.get("run_id") or "") == str(run_id) and "body" in (r.get("fields") or [])
                      for r in (e.get("updates") or []) if isinstance(r, dict))
        for text in texts + ([main] if rewrote and main not in texts else []):
            for m in _CITATION_LINK_RE.finditer(text):
                if m.group(2) not in src_dates:
                    warns.append(f"{e['id']}: inline citation {m.group(2)} is not in sources[] — "
                                 "add the record (PD-2) or re-cite the claim to a listed source")
        for text in texts:
            for m in re.finditer(r"\[[^\]\n]*?(\d{4}-\d{2}-\d{2})\]\((https?://[^)\s]+)\)", text):
                d, u = m.group(1), m.group(2)
                known = src_dates.get(u, set()) - {""}
                if known and d not in known:
                    warns.append(f"{e['id']}: inline citation dated {d} for {u}, whose sources[] "
                                 f"record says {', '.join(sorted(known))} — use the page's own publication date")
        for c in e.get("cves") or []:
            if not isinstance(c, dict):
                continue
            st = c.get("status") or []
            fixed = str(c.get("fixed") or "")
            if "no-patch" in st and "patch-available" not in st and _VERSIONISH_RE.search(fixed) \
                    and not re.search(r"\bno\b|none|not (?:yet )?(?:available|fixed|released)|unfixed|n/a",
                                      fixed, re.IGNORECASE):
                warns.append(f"{e['id']}: {c.get('id')} is `no-patch` while `fixed` names "
                             f"{fixed[:60]!r} — add patch-available (keep no-patch only for a "
                             "branch that genuinely has no fix)")
        ia = e.get("immediate_action")
        if e.get("priority") == "critical" and isinstance(ia, dict):
            tokens = {t for c in (e.get("cves") or []) if isinstance(c, dict)
                      for t in _VERSIONISH_RE.findall(str(c.get("fixed") or ""))}
            text = f"{ia.get('title') or ''} {ia.get('action') or ''}"
            # A table of more than four rows stays on its page, and the
            # action names the update by the bulletin or KB id `fixed` carries
            idents = {i for c in (e.get("cves") or []) if isinstance(c, dict)
                      for i in _UPDATE_ID_RE.findall(str(c.get("fixed") or ""))}
            if tokens and not any(t in text for t in tokens | idents) and \
                    not re.search(r"no (?:fix|patch)|mitigat|workaround|isolat|disconnect|shut",
                                  text, re.IGNORECASE):
                warns.append(f"{e['id']}: the immediate_action names none of the fixed versions "
                             f"{sorted(tokens)[:4]} its cves[] carries — the on-call reader acts on "
                             "this block alone")
    if summary_rule:
        for e in run_entries:
            fresh = e.get("id") in new_ids or str(e.get("run_id") or "") == str(run_id)
            touched = fresh or any(
                isinstance(r, dict) and str(r.get("run_id") or "") == str(run_id)
                and "summary" in (r.get("fields") or []) for r in (e.get("updates") or []))
            words = len(str(e.get("summary") or "").split())
            if touched and words > SUMMARY_MAX_WORDS and e["id"] not in budgeted:
                warns.append(f"{e['id']}: summary is {words} words (limit {SUMMARY_MAX_WORDS}): it is "
                             "the TL;DR bullet, feed description and notification text, so keep 1 to 3 "
                             "sentences of the current state and cut what an update outdated or what "
                             "the headline and labelled lines already carry")
    if immediate_rule:
        for e in run_entries:
            ia = e.get("immediate_action")
            touched = e.get("id") in new_ids or any(
                isinstance(r, dict) and str(r.get("run_id") or "") == str(run_id)
                and any(str(f).split(".")[0] == "immediate_action" for f in (r.get("fields") or []))
                for r in (e.get("updates") or []))
            if not touched or not isinstance(ia, dict) or e["id"] in budgeted:
                continue
            words, n = len(str(ia.get("action") or "").split()), _sentence_count(str(ia.get("action") or ""))
            if words > IMMEDIATE_MAX_WORDS or n > 2:
                warns.append(f"{e['id']}: immediate_action runs to {words} words in {n} sentence(s) (limit "
                             f"{IMMEDIATE_MAX_WORDS} words, two sentences): keep the situation and the first "
                             "step, the builds and follow-up checks belong in actions[]")
    for m in fails:
        fail("entry-shape", m)
    for m in warns:
        warn("entry-shape", m)
    if not fails and not warns:
        ok("entry-shape", "citations present and dated like their sources, headline and length "
           "within bounds, patch status and immediate actions consistent")



# one paragraph may log several drops, so a drop ends where the next marker starts
_DROP_LINE_RE = re.compile(r"\b(borderline-drop|out-of-window):\s*(.+?)(?=\s*\b(?:borderline-drop|out-of-window):|$)", re.M)
_SCOPE_REASON_RE = re.compile(r"(?<!of )\bscope:([A-Za-z0-9][A-Za-z0-9_-]*)")  # no space: "out of scope: no ..." is prose
# "outside OpenSSH's threat model" is a finding's own reason, ours is none
_MODEL_REASON_RE = re.compile(r"(?<!'s )(?<!\u2019s )(?<!\bits )(?<!\btheir )(?<!\bvendor )(?<!\bproject )"
                              r"\bthreat[- ](?:map|model)\b|\boff[- ]map\b|"
                              r"\b(?:not|absent|missing|nowhere)\b[^.;]{0,25}\b(?:the|our) map\b|"
                              r"\b(?:not (?:on|in|part of)|absent from|missing from|outside(?: of)?) (?:the|our) landscape\b",
                              re.I)
_EXPLOITED_TEXT_RE = re.compile(r"^\W*(?:yes|true|confirmed|exploited|claimed by|attempts reported|suspected)\b", re.I)


def _active_scope_rules() -> set[str] | None:
    """Ids of the profile's active scope_exclusions rules, None when
    tools/scope_rules.py cannot answer."""
    try:
        sys.path.insert(0, str(ROOT / "tools"))
        import scope_rules  # noqa: PLC0415
        return {str(r.get("id")) for r in scope_rules.load_rules()}
    except Exception:  # noqa: BLE001 (a broken profile is compose_prompts --check's finding)
        return None


# 9 of 39 critical or high entries since 2026-11-27 had been dropped by
# an earlier fire on a reason that states no precondition. The reason is the
# text before its reopen condition.
_GENERIC_DROP_RE = re.compile(
    r"\bpatch(?:ing)?[- ]cycle|\bregular[- ]cycle|\b(?:no|not|without|nor|lacks?)\b[^.;]{0,60}\b(?:exploit\w*|KEV|"
    r"proof[- ]of[- ]concept|PoC|scanning)\b|\bunexploited\b", re.I)
_PRECONDITION_RE = re.compile(
    r"\b(?:(?:needs?|requires?)\b(?! no\b)|precondition|prerequisite|provided that|only (?:if|when|with|where|after)|must be|has to be"
    r"|authenticated|post-auth\w*|logged[- ]in|(?:a|valid|captured|existing) (?:login|account|credentials?|session)"
    r"|non-default|not (?:on |enabled )?by default|default (?:\w+ )?password|default-password|off by default|user interaction|adjacent"
    r"|(?:configuration-)?conditional|local (?:access|attacker|user)|radio range|man-in-the-middle"
    # a named failing part of PD-11 (b)'s own-mechanics test
    r"|rare(?:ly)? deploy\w*"
    # a reason of its own: the store has the finding
    r"|(?:entry|already)\b[^.;]{0,40}\bcover(?:ed|ing|s)|cover(?:ed|ing|s)\b[^.;]{0,40}\b(?:entry|already))\b", re.I)
# "requires no login", "without a valid account": the opposite of a precondition,
# cut from the line before it is searched for one
_NO_PRECONDITION_RE = re.compile(
    r"\b(?:(?:needs?|requires?)\s+)?(?:without|no)\s+(?:(?:an?|any|valid|prior|existing|user)\s+)*(?:authentication|logins?|accounts?|credentials?|sessions?"
    r"|interaction|privileges|preconditions?|prerequisites?)\b|\b(?:pre|non)[- ]?authenticated\b|\bnot authenticated\b", re.I)
# no reach from outside is a failing part too, but never for the identity core (PD-11 (b))
_NO_REACH_RE = re.compile(r"\binternal\b|\bnot (?:internet|publicly)[- ](?:facing|exposed|reachable)\b", re.I)
_IDENTITY_CORE_RE = re.compile(r"\bdomain controllers?\b|\bAD DC\b|\bKDC\b|\bkerberos\b|\bkrb5\b|\bactive directory\b"
                               r"|\bdirectory (?:service|server)s?\b|\bLDAP server\b", re.I)
_UNAUTH_RE = re.compile(r"\bunauthenticated|\bpre-?auth|\bwithout (?:any )?(?:authentication|login|logging in|credentials)", re.I)
# The `auth` field of a findings row (2026-12-27: three bypasses whose rows said
# `auth: "none"` and had no vector string passed). "none stated" says nothing.
_AUTH_NONE_RE = re.compile(
    r"\W*(?:(?:none|not? (?:needed|required))\b(?! (?:stated|known|given|named|specified|disclosed|described))|no\W*$|anonymous\b"
    r"|no (?:authentication|login|account|credentials?|privileges)\b)", re.I)
_AUTH_SILENT_RE = re.compile(r"\W*(?:$|(?:none|not) (?:stated|known|given|named|specified|disclosed|described)\b"
                             r"|un(?:known|clear|mapped|specified|disclosed)\b|n/?[as]\b)", re.I)
# a bypass of authentication needs no login by its nature. An authorization
# bypass may need one, so it is not in here.
_AUTH_BYPASS_RE = re.compile(r"\bauth(?:entication)?[- ]bypass|\bbypass\w*\b[^.;]{0,15}\bauthentication\b|\bmissing authentication\b", re.I)
# what gives the attacker control of the product, the class the rule covers
_CONTROL_RE = re.compile(
    r"\bcode execution|\bRCE\b|\b(?:execut|run)\w*\b[^.;]{0,40}\b(?:code|commands?)\b|\bcommand (?:injection|execution)|\bdeseriali[sz]"
    r"|\b(?:auth|authentication|authorization|authorisation|login|sign-in|session|access[- ]control)\b[^.;]{0,20}\bbypass"
    r"|\bbypass\w*\b[^.;]{0,30}\b(?:authentication|authorization|authorisation|login|sign-in)\b"
    r"|\b(?:missing|weak|improper) (?:authentication|authorization|authorisation)"
    r"|\badmin\w*\b[^.;]{0,25}\b(?:access|account|session|privileges|rights|control)\b|\btakeover\b"
    r"|\bcredentials?\b|\bpassword reset\b", re.I)
_EUVD_ROW_RE = re.compile(r"^\s*- EUVD-\S+ (CVE-\d{4}-\d+) (10\.0|\d\.\d)\b(.*)$", re.M)


def _findings_doc(text: str) -> dict:
    """One findings file, or {} where it does not parse (findings_close.py owns
    its shape). It is written free-form, so the subset parser cannot read it."""
    try:
        doc = yaml.safe_load(text)
    except Exception:  # noqa: BLE001
        return {}
    return doc if isinstance(doc, dict) else {}


def _questioned_score() -> float | None:
    """The score from which a dropped flaw is questioned: `limits.questioned_drop_cvss` in config/vulnerability-rules.yaml. None
    without the key, and when the file cannot be read: then nothing is asked, and `tools/vuln.py check` says so."""
    import vuln_rules  # late: only a run with drops needs it
    try:
        return vuln_rules.shipped().drop_cvss
    except (OSError, ValueError):
        return None


def _stream_criticals(path: Path, bar: float) -> dict[str, str]:
    """{CVE: "<score> (CVE stream) <product> <title>"} for the leads and due findings scored `bar` or more."""
    out: dict[str, str] = {}
    try:
        doc = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        for row in [*(doc.get("leads") or []), *(doc.get("due") or [])]:
            for c in row.get("cves") or []:
                c = c if isinstance(c, dict) else {"id": c, **((row.get("facts") or {}).get(c) or {})}
                score = c.get("score") or (c.get("cvss") or {}).get("score")
                score = score[0] if isinstance(score, list) else score
                if isinstance(score, (int, float)) and score >= bar:
                    out[str(c["id"]).upper()] = f"{float(score)} (CVE stream) {row.get('product') or ''} {c.get('title') or row.get('title') or ''}"
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError):
        pass  # check_stream_leads names a file that cannot be read
    return out


def _unauthenticated_criticals(run_id: str, content_root: Path) -> tuple[list[tuple[str, str, str]], dict[str, str], dict[str, str]]:
    """What the fire's own files say of flaws from the questioned score on (`_questioned_score`) that give a
    network attacker control without a login: (CVE, item title, score) for
    every findings row that says all of it, then the CVE ids with such a
    score in the fire's CVE stream and the ids a findings file calls
    unauthenticated in passing, each with the text that says so. The last two cover an item an agent dropped in
    its ledger, which leaves no row (MongoDB Ops Manager, 2026-12-24)."""
    rows, scored, unauth = [], {}, {}
    if (bar := _questioned_score()) is None:
        return rows, scored, unauth
    work = content_root / "work" / run_id
    for path in sorted(work.glob("slice.S*.md")):
        scored |= {m.group(1): f"{m.group(2)} (EUVD window){m.group(3)}" for m in _EUVD_ROW_RE.finditer(path.read_text(encoding="utf-8")) if float(m.group(2)) >= bar}
    scored |= _stream_criticals(work / "cve-stream.json", bar)
    for path in sorted(work.glob("findings.[SG]*.yaml")):
        text = path.read_text(encoding="utf-8")
        # the words right after the id, up to the next id
        unauth |= {m.group(1): m.group(2) for m in re.finditer(r"(CVE-\d{4}-\d+)((?:(?!CVE-\d)[^\n]){0,100})", text)
                   if _UNAUTH_RE.search(m.group(2))}
        doc = _findings_doc(text)
        items = [i for i in doc.get("items") or [] if isinstance(i, dict)]
        for row, item in [(r, {}) for r in doc.get("cve_table") or []] + \
                         [(r, i) for i in items for r in i.get("cve_table") or []]:
            if not isinstance(row, dict) or not row.get("cve"):
                continue
            cve = str(row["cve"]).upper()
            item = item or next((i for i in items if cve in [str(c).upper() for c in i.get("cves") or []]), {})
            m = re.search(r"\b(10|\d)\.\d\b", str(row.get("cvss") or ""))
            access = " ".join(str(row.get(k) or "") for k in ("vector", "cvss", "auth", "type"))
            if not m or float(m.group(0)) < bar or re.search(r"\bAV:[LAP]\b|\bPR:[LH]\b|\badjacent\b|\blocal\b", access):
                continue
            about = f"{access} {item.get('title') or ''} {item.get('summary') or ''}"
            kind = f"{row.get('type') or ''}. {item.get('title') or ''}"
            auth = str(row.get("auth") or "")
            if (re.search(r"\bPR:N\b", access) or _UNAUTH_RE.search(about) or _AUTH_NONE_RE.match(auth)
                    or _AUTH_SILENT_RE.match(auth) and _AUTH_BYPASS_RE.search(kind)) \
                    and re.search(r"\bAV:N\b|\bnetwork\b|\bremote", about, re.I) \
                    and _CONTROL_RE.search(kind):
                rows.append((cve, str(item.get("title") or row.get("product") or ""), m.group(0)))
    return rows, scored, unauth


def _generic_critical_drops(lines: list[str], run_id: str, content_root: Path) -> list[str]:
    """One message per borderline-drop line of a critical flaw that gives a
    network attacker control without a login, whose reason has a generic
    phrase and names neither a precondition nor another failing part."""
    out: list[str] = []
    known = None
    for line in lines:
        subject, _, reason = line.partition(" \u2014 ")
        reason = re.split(r"\breopen\b", reason, maxsplit=1, flags=re.I)[0]
        generic = _GENERIC_DROP_RE.search(reason)
        stated = _NO_PRECONDITION_RE.sub(" ", line.split(" Reopen ")[0])
        if not generic or _PRECONDITION_RE.search(stated):
            continue
        rows, scored, unauth = known = known or _unauthenticated_criticals(run_id, content_root)
        ids = set(re.findall(r"CVE-\d{4}-\d+", subject.upper()))
        words = _title_tokens(subject)
        hit, title = next(((f"{c} (CVSS {s})", t) for c, t, s in rows if c in ids or (
            not ids and len(words & _title_tokens(t)) >= 3 and len(words & _title_tokens(t)) >= 0.6 * len(words))), (None, ""))
        says = f"describe {hit} as giving a network attacker control without a login"
        high, open_ = sorted(ids & set(scored)), sorted(ids & set(unauth))
        if not hit and high and open_ and _CONTROL_RE.search(
                " ".join([scored[c] for c in high] + [unauth[c] for c in open_])):
            # the two facts may sit on two ids of one line, so both are named
            hit = high[0]
            says = (f"score {high[0]} at {scored[high[0]].partition(')')[0]}) and call {open_[0]} "
                    "reachable without a login")
        if _NO_REACH_RE.search(stated) and not _IDENTITY_CORE_RE.search(f"{line} {title}"):
            continue
        if hit:
            out.append(f"{subject[:90]!r} is dropped on {generic.group(0)[:60]!r}, but the fire's own files {says}: "
                       "name the precondition that stops it (a login, a non-default setting, no network path) or put it through the gate again")
    return out


def _gate_dropped_leads(run_id: str, content_root: Path) -> list[dict]:
    """The leads of the fire's CVE stream that `vuln.py stream-drop` dropped at the relevance gate."""
    try:
        leads = json.loads((content_root / "work" / run_id / "cve-stream.json").read_text(encoding="utf-8")).get("leads") or []
        return [x for x in leads if isinstance(x["cves"], list) and x.get("disposition") == "dropped:gate"]
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return []  # check_stream_leads names a file that cannot be read


def _generic_lead_drops(run_id: str, content_root: Path) -> list[str]:
    """One message for all leads from the questioned score on (`_questioned_score`), open to the network without a login (`way` of the CVE row), whose
    note has a generic phrase and names nothing that stops the attack."""
    ids, phrase, bar = [], "", _questioned_score()
    for lead in _gate_dropped_leads(run_id, content_root) if bar is not None else ():
        note = str(lead.get("note") or "")
        generic = _GENERIC_DROP_RE.search(re.split(r"\breopen\b", note, maxsplit=1, flags=re.I)[0])
        stated = _NO_PRECONDITION_RE.sub(" ", note)
        about = f"{lead.get('vendor')} {lead.get('product')} {note}"
        if not generic or _PRECONDITION_RE.search(stated) or _NO_REACH_RE.search(stated) and not _IDENTITY_CORE_RE.search(about):
            continue
        if any(isinstance(c, dict) and str(c.get("way") or "").startswith("NN") and ((c.get("cvss") or {}).get("score") or 0) >= bar for c in lead["cves"]):
            ids.append(str(lead.get("id")))
            phrase = phrase or generic.group(0)[:60]
    if not ids:
        return []
    more = f" and {len(ids) - 20} more" if len(ids) > 20 else ""
    return [f"{len(ids)} lead{' is' if len(ids) == 1 else 's are'} dropped on a phrase like {phrase!r}, though the CVE stream scores each {bar} or more and open to the network without a login: "
            f"{', '.join(ids[:20])}{more}. Name what stops the attack or which part of PD-11 (b) fails (a non-default setting, a login, a rarely deployed product) with "
            f"`python3 tools/vuln.py stream-drop {run_id} <lead-id> gate \"<reason>\"`, or put it through the gate again"]


def _never_scoped_out(run_id: str, content_root: Path) -> list[tuple[str, str, str]]:
    """(CVE id, item title or product, why) for every CVE of the fire's own
    findings no scope rule may cover: critical (CVSS 9.0 or more, the only
    severity a findings row states), exploited or not, and exploited at CVSS
    7.0 or more. An exploited row with no readable score counts, since an
    unscored exploited flaw is not known to be minor."""
    out = []
    for path in sorted((content_root / "work" / run_id).glob("findings.[SG]*.yaml")):
        doc = _findings_doc(path.read_text(encoding="utf-8"))
        items = [i for i in doc.get("items") or [] if isinstance(i, dict)]
        rows = [(r, "") for r in doc.get("cve_table") or []] + \
               [(r, str(i.get("title") or "")) for i in items for r in i.get("cve_table") or []]
        for row, title in rows:
            if not isinstance(row, dict) or not row.get("cve"):
                continue
            exploited = row.get("kev") is True or _EXPLOITED_TEXT_RE.search(str(row.get("exploited") or ""))
            m = re.search(r"\b(10|\d)\.\d\b", str(row.get("cvss") or ""))
            score = float(m.group(0)) if m else None
            if (score is not None and score < 7.0) or (not exploited and (score is None or score < 9.0)):
                continue
            cve = str(row["cve"]).upper()
            title = title or next((str(i.get("title") or "") for i in items
                                   if cve in [str(c).upper() for c in i.get("cves") or []]),
                                  str(row.get("product") or ""))
            status = "KEV" if row.get("kev") is True else str(row.get("exploited"))[:50]
            out.append((cve, title, f"{'exploited' if exploited else 'critical'} "
                                    f"(CVSS {m.group(0) if m else 'not stated'}, {status})"))
    return out


# 2026-12-26 review (F2): whether a flaw with reported exploitation may be dropped
# because nobody knows of a use in the constituency. It may not: an unlisted
# product is "unknown, never excluded" (ADR 0030, 0054), so
# such a drop line is questioned. The switch covers the gate (runs from
# ARCH_REVIEW_FROM on) and `--drops` alike.
QUESTION_ESTATE_GUESS_DROPS = True
_HOME = r"(?:Swiss|Switzerland|constituency|home[- ]region|public[- ](?:sector|body|bodies)|public administrations?)"
_USE = r"(?:us(?:e|es|ed|age|ers?)|deploy\w*|expos\w*|install\w*|customers?|footprint|estates?|nexus|runs?|running|bod(?:y|ies))"
# A missing victim is no guess about the estate, and neither is "niche product".
# This knows wordings and no meanings: "no constituency nexus" and "no
# constituency path" passed on two KEV-listed flaws (2026-11-14, 2026-12-10).
_ESTATE_GUESS_RE = re.compile(
    rf"\b(?:no|not|nor|without|nobody|neither)\b[^.;]{{0,80}}\b{_HOME}\b[^.;,]{{0,40}}\b{_USE}\b"
    rf"|\b(?:no|not|nor|without)\b[^.;]{{0,60}}\b{_USE}\b[^.;,]{{0,30}}\b{_HOME}\b"
    rf"|\b(?:no|without)\b[^.;,]{{0,30}}\b{_HOME} path\b"
    r"|\b(?:no|without)(?: (?:known|local|stated|evidenced|shown|established))* (?:deployments?|installations?|use|usage)\b"
    rf"|\b{_HOME}\b[^.;,]{{0,30}}\b{_USE}\b[^.;,]{{0,20}}\b(?:unknown|unclear|unproven|not (?:known|shown|established|evidenced))\b", re.I)
_NOT_EXPLOITED_RE = re.compile(
    r"\b(?:no|not|none|without|nor|neither|lacks?)\b[^.;()]{0,60}\b(?:exploit\w*|KEV|attacks?|scanning)\b|\bunexploited\b"
    r"|\bexploitation (?:is )?(?:(?:less|more) likely|unlikely|requires|needs|not|unproven)\b"
    r"|\b(?:likelihood|risk|chance|possibility) of exploitation\b", re.I)
_SAYS_EXPLOITED_RE = re.compile(
    r"\bexploit(?:ed|ation)\b|\bKEV\b|\battacks? (?:observed|reported|seen|confirmed)|\b(?:observed|reported|confirmed|active) attacks?\b",
    re.I)
_FLAW_RE = re.compile(r"\bCVEs?\b|\bGHSA-|\bflaws?\b|\bvulnerabilit|\bzero-day", re.I)


def _says_exploited(text: str) -> bool:
    """Whether a text reports exploitation, denials cut first. A contested
    report counts: the drop has to face it."""
    return bool(_SAYS_EXPLOITED_RE.search(_NOT_EXPLOITED_RE.sub(" ", text)))


def _exploited_rows(run_id: str, content_root: Path) -> dict[str, str]:
    """CVE id -> what the fire's own findings say of its exploitation, for the
    ids they call exploited or KEV-listed."""
    out: dict[str, str] = {}
    for path in sorted((content_root / "work" / run_id).glob("findings.[SG]*.yaml")):
        doc = _findings_doc(path.read_text(encoding="utf-8"))
        items = [i for i in doc.get("items") or [] if isinstance(i, dict)]
        for row in [*(doc.get("cve_table") or []), *(r for i in items for r in i.get("cve_table") or [])]:
            if not isinstance(row, dict) or not row.get("cve"):
                continue
            listed = row.get("kev") is True or re.match(r"\W*(?:yes|true)\b", str(row.get("kev") or ""), re.I)
            said = str(row.get("exploited") or "")
            denied = re.match(r"\W*(?:no|none|not|unknown)\b", said, re.I)
            if listed or not denied and (_EXPLOITED_TEXT_RE.search(said) or _says_exploited(said)):
                out.setdefault(str(row["cve"]).upper(), "KEV-listed" if listed else f"exploited: {said[:60]}")
    return out


def _estate_guess_drops(lines: list[str], run_id: str, content_root: Path) -> list[str]:
    """One message per drop line of an exploited flaw that rests on no known use
    in the constituency. A configured scope rule is the organization's own
    statement and a named precondition is a reason of its own, so neither is
    questioned."""
    out: list[str] = []
    rows = None
    for line in lines:
        subject, _, reason = line.partition(" \u2014 ")
        stated = re.split(r"\bre-?open\b", line, maxsplit=1, flags=re.I)[0]
        reason = re.split(r"\bre-?open\b", reason or line, maxsplit=1, flags=re.I)[0]
        guess = _ESTATE_GUESS_RE.search(reason)
        if not guess or _SCOPE_REASON_RE.search(reason) or not _FLAW_RE.search(stated) \
                or _PRECONDITION_RE.search(_NO_PRECONDITION_RE.sub(" ", stated)):
            continue
        rows = _exploited_rows(run_id, content_root) if rows is None else rows
        hit = next((f"the findings mark {c} {rows[c]}" for c in
                    re.findall(r"CVE-\d{4}-\d+", stated.upper()) if c in rows), None)
        if not hit and _says_exploited(stated):
            hit = "the line itself reports exploitation"
        if hit:
            out.append(f"{subject[:90]!r} is dropped on {guess.group(0)[:80]!r}, but {hit}: an unlisted product is unknown, "
                       "never excluded, so judge the flaw against PD-11 again, name the precondition that stops it "
                       "or another reason that holds alone, or publish")
    return out


def _group_drops(lines: list[str]) -> list[str]:
    """One message per line that drops three or more products, without a CVE id,
    on one generic phrase. No other check can judge it: OpenWrt's unauthenticated
    heap corruption went out inside such a group (2026-12-23)."""
    out = []
    for line in lines:
        subject, _, reason = line.partition(" \u2014 ")
        reason = re.split(r"\breopen\b", reason, maxsplit=1, flags=re.I)[0]
        names = [x for x in re.split(r",\s*(?:and\s+)?|\s+and\s+", re.sub(r"\([^)]*\)", " ", subject)) if x.strip()]
        generic = _GENERIC_DROP_RE.search(reason)
        if len(names) >= 3 and generic and not re.search(r"CVE-\d{4}-\d+", line, re.I) \
                and not _PRECONDITION_RE.search(_NO_PRECONDITION_RE.sub(" ", reason)):
            out.append(f"{subject[:90]!r} drops {len(names)} products on {generic.group(0)[:60]!r}, with no CVE or advisory id: give each its own "
                       "line, its id and what stops the attack, or put it through the gate")
    return out


_BORROWED_REASON_RE = re.compile(r"\bsame (?:reason(?:s|ing)?|grounds?|logic) as\b[^.;]*|\b(?:as|see) above\b", re.I)
_UNNAMED_REST_RE = re.compile(r"CVE-\d{4}-\d+[^\u2014]*?\b(?:and|plus|\+)\s+(?:its\s+)?(?:\d+|two|three|four|five|six|seven|eight|nine|ten|other|several)\s+"
                              r"(?:other\s+|more\s+|further\s+)?(?:siblings?|others|flaws?|CVEs?|related)\b", re.I)


def _borrowed_drops(lines: list[str]) -> list[str]:
    """One message per drop line whose reason points at another line, or that
    drops flaws it does not name. XWiki's guest code execution in a standard
    setup went out on 2026-12-22 as "CVE-2026-152679 and three siblings \u2014 same
    reasoning as Xen Orchestra", so no check read a reason and three CVE pages
    show no decision."""
    out = []
    for line in lines:
        subject, _, reason = line.partition(" \u2014 ")
        borrowed = _BORROWED_REASON_RE.search(re.split(r"\breopen\b", reason, maxsplit=1, flags=re.I)[0])
        if borrowed:
            out.append(f"{subject[:90]!r} gives {borrowed.group(0)[:60]!r} as its reason: name what stops this flaw itself, "
                       "or put it through the gate")
        rest = _UNNAMED_REST_RE.search(subject)
        if rest:
            out.append(f"{subject[:90]!r} drops flaws it does not name: write each CVE id out, because the tools read the ids there")
    return out


def drop_problems(drops: list[tuple[str, str]], run_id: str, content_root: Path, *,
                  estate_guess: bool | None = None) -> list[str]:
    """Every drop line of a fire that rests on a reason the rules refuse.
    `drops` holds (kind, "<subject> \u2014 <reason>. Reopen on <condition>") with
    kind `borderline-drop` or `out-of-window`. The gate and `--drops` both come
    through here, so what a fire hears in Phase 2 is what the gate says later."""
    problems: list[str] = []
    active = severe = None
    for _kind, line in drops:
        subject, _, reason = line.partition(" \u2014 ")
        reason = reason or line
        if _MODEL_REASON_RE.search(reason):
            problems.append(f"{subject[:90]!r} is dropped with the threat model as a reason: absence from "
                            "it excludes nothing, give the finding's own reason or restore the item")
        ids = _SCOPE_REASON_RE.findall(reason)
        if not ids:
            continue
        if severe is None:
            active, severe = _active_scope_rules(), _never_scoped_out(run_id, content_root)
        for rid in ids if active is not None else []:
            if rid not in active:
                problems.append(f"{subject[:90]!r} is dropped under scope:{rid}, which is no active rule of "
                                "config/org-profile.yaml scope_exclusions (unknown, or past its review_by): "
                                "judge the item at the normal gate")
        words = _title_tokens(subject)
        for cve, title, why in severe:
            shared = words & _title_tokens(title)
            if cve in line.upper() or (len(shared) >= 3 and len(shared) >= 0.6 * len(words)):
                problems.append(f"{subject[:90]!r} is dropped under a scope rule, but the fire's findings mark "
                                f"{cve} {why}: a scope rule never covers a critical finding or an exploited "
                                "high one, so it goes through the normal gate")
                break
    borderline = [line for kind, line in drops if kind == "borderline-drop"]
    problems += _generic_critical_drops(borderline, run_id, content_root) + _generic_lead_drops(run_id, content_root) \
        + _group_drops(borderline) + _borrowed_drops(borderline)
    if QUESTION_ESTATE_GUESS_DROPS if estate_guess is None else estate_guess:
        problems += _estate_guess_drops(borderline, run_id, content_root)
    return problems


def record_drops(body: str) -> list[tuple[str, str]]:
    """The logged drops of a run record's notes, one per marker."""
    return [(m.group(1), m.group(2)) for m in _DROP_LINE_RE.finditer(body or "")]


_ITEM_REF_RE = re.compile(r"\b(S\d|G\d*)[#.](\d+)\b")


def triage_drops(run_id: str, content_root: Path) -> list[tuple[str, str]]:
    """The drops of `work/<run-id>/triage.json` in the form of a logged drop
    line. The file has no fixed shape: a fire keeps its drops under a key that
    says so (`drops`, `borderline_drops`, `dropped`) as texts, records or a map
    from item to reason, or marks them by `disposition` in its candidate list.
    A drop that states no reason comes back as its subject alone.
    An item named only by its reference (`S1#5`) takes its title and CVE ids
    from the findings file."""
    try:
        doc = json.loads((content_root / "work" / run_id / "triage.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    found: dict[str, list] = {}

    def item(ref: str, n: int) -> dict:
        if ref not in found:
            path = content_root / "work" / run_id / f"findings.{ref}.yaml"
            found[ref] = (_findings_doc(path.read_text(encoding="utf-8")).get("items") or []) if path.is_file() else []
        row = found[ref][n - 1] if 0 < n <= len(found[ref]) else None
        return row if isinstance(row, dict) else {}

    def text(v: object) -> str:
        return " ".join(str(v or "").split())

    out: list[tuple[str, str]] = []

    def add(name: object, row: object) -> None:
        reopen = ""
        if isinstance(row, dict):
            name = " ".join(filter(None, [text(name), *(text(row.get(k)) for k in ("item", "id", "src", "title"))]))
            reason = text(next((row[k] for k in ("reason", "why", "note") if row.get(k)), ""))
            reopen = text(row.get("reopen"))
        else:
            name, reason = text(name), text(row)
        kind = "out-of-window" if re.search(r"\bout[- ]of[- ]window\b|\boutside (?:the )?(?:\d+ h )?window\b", reason, re.I) \
            else "borderline-drop"
        reason = re.sub(r"^(?:borderline-drop|out-of-window):\s*", "", reason)
        if not name or _ITEM_REF_RE.fullmatch(name.split("+")[0].strip()):
            # "<subject> \u2014 <reason>", "<subject>: <reason>" or "<subject> (<reason>)"
            head = next(filter(None, (re.match(rf"(.{{3,160}}?){sep}(.+)$", reason) for sep in (
                r"\s+[\u2014\u2013]\s+", r":\s+", r"\s+-\s+", r"\s+(?=\((?!S\d))"))), None)
            name, reason = (f"{name} {head.group(1)}".strip(), head.group(2)) if head else \
                (name, reason) if name else (reason, "")
        refs = [item(r, int(n)) for r, n in _ITEM_REF_RE.findall(f"{name} {reason}")]
        if refs and not re.search(r"CVE-\d{4}-\d+", f"{name} {reason}", re.I):
            name += "".join(f" {text(i.get('title'))} {' '.join(str(c) for c in i.get('cves') or [])}".rstrip() for i in refs)
        out.append((kind, name + (f" \u2014 {reason}" if reason else "") + (f". Reopen on {reopen}" if reopen else "")))

    def walk(node: object) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                if "drop" not in str(key).lower():
                    walk(value)
                elif isinstance(value, dict):
                    for name, row in value.items():
                        add(name, row)
                else:
                    for row in value if isinstance(value, list) else []:
                        add("", row)
        elif isinstance(node, list):
            for row in node:
                if isinstance(row, dict) and str(row.get("disposition") or row.get("decision") or "").lower().startswith("drop"):
                    add("", row)
    walk(doc)
    return out


def report_drops(run_id: str, content_root: Path = ROOT) -> int:
    """`--drops`: the gate's drop check on the fire's drops as they stand now, so
    a fire hears the question before it writes. Exit 2 when there is nothing to
    read, since silence would look like a pass."""
    m = re.match(r"\d{4}-\d\d-\d\d", run_id)
    record = content_root / "runs" / (m.group(0) if m else "") / f"{run_id}.md"
    logged = record_drops(record.read_text(encoding="utf-8")) if record.is_file() else []
    # a logged line is the later wording of the same drop
    settled = {c for _kind, line in logged for c in re.findall(r"CVE-\d{4}-\d+", line.upper())}
    drops = [(kind, line) for kind, line in triage_drops(run_id, content_root)
             if not settled & set(re.findall(r"CVE-\d{4}-\d+", line.upper()))]
    bare = [line for _kind, line in drops if " \u2014 " not in line]
    drops += logged
    leads = len(_gate_dropped_leads(run_id, content_root))
    if not drops and not leads:
        print(f"no drop found: work/{run_id}/triage.json is missing, unreadable or names none (keep them under "
              '`drops`, as "<item>": "<subject>: <reason>"), and the run record logs none')
        return 2
    problems = list(dict.fromkeys(drop_problems(drops, run_id, content_root)))
    for p in problems:
        print(f"QUESTION {p}")
    if bare:
        print(f"NO REASON for {len(bare)} drop(s), so nothing could judge them. Add it in triage.json: "
              + " | ".join(line[:60] for line in bare))
    print(f"{len(drops) + leads} drop(s) read, {len(problems)} questioned, {len(bare)} without a reason"
          + (". Judge each questioned flaw against PD-11 again, then name what stops it, or publish" if problems else ""))
    return 0


def check_drop_reasons(run: dict[str, Any] | None, run_id: str, content_root: Path) -> None:
    """The reasons a fire logs for its dropped items. A
    `scope:<rule-id>` reason names an active rule of the profile's
    `scope_exclusions`, and never covers an item the fire's own findings mark
    critical, or exploited at high severity (the rule's first safeguard). The
    threat model raises a match and never excludes, so no reason cites it. The
    rules are in `drop_problems`, which `--drops` runs in Phase 2."""
    v = _prompt_version_tuple((run or {}).get("prompt_version"))
    if v is None or v < REVIEW_2026_12_25_FROM:
        ok("drop-reasons", "pre-v4.157 run, drop-reason checks not yet in force (informational)")
        return
    drops = record_drops(str((run or {}).get("body") or ""))
    problems = drop_problems(drops, run_id, content_root,
                             estate_guess=QUESTION_ESTATE_GUESS_DROPS and v >= ARCH_REVIEW_FROM)
    for m in problems:
        warn("drop-reasons", m)
    if not problems:
        ok("drop-reasons", f"{len(drops)} logged drop(s), every scope reason an active rule, none rests on "
                           "the threat model and no unauthenticated critical on a generic phrase")


def run_all_checks(entries: list[dict], runs: list[dict], taxonomy: dict,
                   registry: dict, parsed_state: dict[str, Any],
                   *, skip_build_tests: bool, content_root: Path = ROOT) -> None:
    """--all mode body: whole-store validation. No URL liveness (hundreds of
    historical URLs — link rot on old entries is not a commit defect), no
    rolling-24 h composition report, no per-run dedup/counter cross-checks."""
    entries_by_id = {e["id"]: e for e in entries}
    registry_keys = set(registry.keys())

    print("\n== all: entry-id uniqueness ==")
    check_entry_id_uniqueness(entries)

    print("\n== all: entry schema (incl. folder-date == discovered_at, registry refs) ==")
    n_err = 0
    for e in entries:
        for err in cm.validate_entry(e, taxonomy, registry_keys):
            fail("entry-schema", err)
            n_err += 1
    if not n_err:
        ok("entry-schema", f"all {len(entries)} entr{'y' if len(entries) == 1 else 'ies'} pass validate_entry")

    print("\n== all: cves[].epss units ==")
    check_cve_epss(entries, store_mode=True)

    print("\n== all: frontmatter YAML portability ==")
    # Run records are checked here too. In RUN scope this check has always
    # covered the fire's own record; under --all it covered entries alone,
    # so a record whose frontmatter no standards-compliant YAML parser can
    # read was invisible to every store sweep (one such record had sat in
    # runs/2026-05-14/ since May). The store is published as a
    # machine-readable knowledge base; a run record is part of it.
    _portability_targets = [
        (e["id"], content_root / "entries" / f"{e['id']}.md") for e in entries
    ]
    for _run in runs:
        _rid, _rdate = _run.get("run_id"), _run.get("date")
        if not _rid or not _rdate:
            continue
        _rpath = content_root / "runs" / str(_rdate) / f"{_rid}.md"
        if _rpath.is_file():
            _portability_targets.append((f"runs/{_rid}", _rpath))
    check_frontmatter_yaml_portability(_portability_targets)

    print("\n== all: references resolution ==")
    check_references_resolve(entries, entries_by_id)

    print(f"\n== all: record-API citations and cvss format (entries since {RECORD_API_SINCE}) ==")
    check_record_api_citations(entries, store_mode=True)
    check_cvss_format(entries, store_mode=True)

    print("\n== all: detection code ==")
    check_detection_code(entries)

    print("\n== all: entry lifecycle — changelog records ==")
    runs_by_id = {str(r.get("run_id")): r for r in runs if r.get("run_id")}
    check_entry_updates(entries, runs_by_id, store_mode=True)

    print("\n== all: CVE sync ==")
    check_cve_sync(entries, parsed_state.get("cves_seen.json"), scope_label="store")

    print("\n== all: product entities ==")
    check_product_sync(entries, registry)
    check_product_summaries(registry, content_root=content_root)
    check_version_quotes(entries, content_root)

    print("\n== all: ATT&CK dataset + techniques[] ids ==")
    attack_ds = check_attack_dataset()
    # v3.18+ entries get the full (completeness-enforcing) pass below;
    # legacy entries get the id-drift pass only.
    enforced_run_ids = _rated_runs(runs)
    legacy_entries = [e for e in entries
                      if str(e.get("run_id") or "") not in enforced_run_ids]
    check_attack_mapping(legacy_entries, attack_ds, store_mode=True)
    check_outage_form(entries, attack_ds)

    print("\n== all: rating + mapping completeness (always-classified gate) ==")
    check_store_ratings(entries, runs, _load_org_profile(), attack_ds)

    print("\n== all: run records ==")
    check_all_run_records(runs)

    print("\n== all: run retrospectives ==")
    check_all_retros(runs, content_root)

    print("\n== build-side smoke tests ==")
    check_test_build(skip_build_tests)
    check_tool_tests(skip_build_tests)


# --- the short entry and the quiet update ----------------------------

_NUM_RE = re.compile(r"(?<![\w.,'\u2019/-])\d+(?:[.,'\u2019]\d+)*(?![\w])")
# in the body a number may close a product name ("Vigor3910"), never an id or a date
_HELD_NUM_RE = re.compile(r"(?<![\d.,'\u2019])(?<!\d-)\d+(?:[.,'\u2019]\d+)*")
_THOUSANDS_RE = re.compile(r"(?<=\d)[,'\u2019\u202f\u00a0 ](?=\d{3}(?!\d))")
_NUM_WORDS = {**{w: str(i) for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen twenty".split())}, "hundred": "100", "thousand": "1000", "million": "1000000"}
# "as of 25 December" is the reading's own date, "CVSS 3.1 9.8" names a scale, and
# "19 and 20 November" is two dates
_LEAD_NOISE_RE = re.compile(r"\b[Aa]s (?:of|at) (?:\d{4}-\d\d-\d\d|\d{1,2} [A-Z][a-z]+(?: \d{4})?|[A-Z][a-z]+ \d{1,2}(?:, \d{4})?)"
                            r"|\bCVSS(?::| )v?[234]\.[01](?= \d)"
                            r"|\b\d{1,2} (?:and|to|or) (?=\d{1,2} (?:%s)\b)" % "|".join(
                                m for m in ("January February March April May June July August September "
                                            "October November December").split()))


def _short_entry_ids(entries: list[dict], runs_by_id: dict[str, dict], run: dict[str, Any] | None = None,
                     since: tuple[int, int] = SHORT_ENTRY_FROM) -> set[str]:
    """The entries first published by a fire of prompt v4.159 or later, or of
    `since` or later. An entry whose run record is missing counts as older."""
    def new_rules(e: dict) -> bool:
        rid = str(e.get("run_id") or "")
        rec = run if run is not None and str(run.get("run_id")) == rid else runs_by_id.get(rid)
        v = _prompt_version_tuple((rec or {}).get("prompt_version"))
        return v is not None and v >= since
    return {e["id"] for e in entries if new_rules(e)}


def _touched_parts(entry: dict, run_id: str):
    """`touched(part)` for `word_budget.over`: every part of an entry this fire
    published, else the fields its record declares and its own section."""
    if str(entry.get("run_id") or "") == str(run_id):
        return lambda part: True
    recs = _entry_update_records(entry, run_id)
    fields = {str(f).split(".")[0] for rec in recs for f in rec.get("fields") or []}
    ats = {str(rec.get("at")) for rec in recs}

    def touched(part: str) -> bool:
        if part.startswith("section "):
            return part[8:] in ats
        return {"main analysis": "body"}.get(part, part.split("[")[0]) in fields
    return touched


def _facts_only_in_the_lead(entry: dict) -> list[str]:
    """Numbers and CVE ids of the headline and summary that neither the body
    nor a field holds. Written-out numbers in the body count, dates count in
    any spelling. What a sentence means is the verifier's, not the gate's."""
    lead = _LEAD_NOISE_RE.sub(" ", f"{entry.get('headline') or ''}\n{' '.join(str(entry.get('summary') or '').split())}")
    fields = {k: entry.get(k) for k in ("cves", "actions", "immediate_action", "affected_products", "evidence",
                                        "sourcing_note", "event_date")}
    held = f"{entry.get('body') or ''}\n{json.dumps(fields, ensure_ascii=False, default=str)}"
    held = re.sub(r"\]\([^)]*\)", "]", held).lower()
    nums = set(_HELD_NUM_RE.findall(_THOUSANDS_RE.sub("", held))) \
        | {_NUM_WORDS[w] for w in re.findall(r"[a-z]+", held) if w in _NUM_WORDS}
    out = [c.upper() for c in _CVE_ID_RE.findall(lead) if c.lower() not in held]
    for kind, shown, payload in _clause_tokens(lead):
        if kind == "date":
            before, _, rest = lead.partition(shown)
            lead = f"{before} {rest}"
            if not (shown.lower() in held or _token_on_pages(kind, payload, [held])
                    or f"-{payload[1]:02d}-{payload[2]:02d}" in held):
                out.append(shown)
    for n in _NUM_RE.findall(_THOUSANDS_RE.sub("", _CVE_ID_RE.sub(" ", lead))):
        if n not in nums and n.removesuffix(".0") not in nums and not any(x.startswith(n + ".") for x in nums):
            out.append(n)
    return list(dict.fromkeys(out))


# words an analysis may change by without a word to the reader, and a published
# part may grow by without a warning: a necessary correction has to fit somewhere
SMALL_CHANGE_WORDS = 12


def _longer_than_published(entry: dict, published: list[dict], touched) -> list[tuple[str, str, bool]]:
    """`word_budget.over` for an entry an earlier fire published: only what this
    fire's record made longer (docs/adr/0066). `published` holds the entry as it
    stood before the fire. The record's own section is new text and judged whole.
    A text that replaces a longer one that is gone has not grown. The flag is
    True (a note, no warning) inside the margin and for a published text that
    grew by at most SMALL_CHANGE_WORDS."""
    import word_budget as wb

    def fresh(now: list[str], was: list[str], size=wb.reader_words) -> dict[str, int]:
        """The new texts that are longer than the one each replaces: {text: its words}, 0 where it replaces none."""
        gone = sorted((size(t) for t in was if t not in now), reverse=True)
        out = {}
        for t in sorted((t for t in now if t not in was), key=size, reverse=True):
            old = gone.pop(0) if gone else 0
            if size(t) > old:
                out[t] = old
        return out

    def small(words: int, old: int) -> bool:
        return 0 < old and words - old <= SMALL_CHANGE_WORDS

    def label_size(link: str) -> int:
        return len(link.split("](")[0].split())  # `reader_words` counts a citation as nothing

    def main(x: dict) -> str:
        return cm.split_update_sections(x.get("body") or "")[0]

    def labels(text: str) -> list[str]:
        return [m[0] for m in wb._ANY_LINK_RE.finditer(text) if wb._CITE_LABEL_RE.search(m[1])]

    before: dict[str, int] = {}
    for x in published:
        for part in wb.parts(x):
            before[part.name] = max(before.get(part.name, 0), part.words)
    had = {cls for x in published for cls, _, _ in wb.over(x)}
    acts = fresh([str(a) for a in entry.get("actions") or []], [str(a) for x in published for a in x.get("actions") or []])
    grew = {f"{part.name} is {part.words} words (bound {part.bound})": (part.words, before.get(part.name, 0))
            for part in wb.parts(entry) if part.cls != "action" and part.words > before.get(part.name, 0)}
    grew |= {f"actions[{i}] is {wb.reader_words(a)} words (bound {wb.ACTION})": (wb.reader_words(a), acts[str(a)])
             for i, a in enumerate(entry.get("actions") or []) if str(a) in acts}
    out = []
    for cls, msg, inside in wb.over(entry, touched):
        if msg.startswith("section "):
            out.append((cls, msg, inside))
        elif not published or cls in ("sentence", "citation-label"):
            continue  # the second pair is judged below, on the new text alone
        elif msg in grew:
            words, old = grew[msg]
            out.append((cls, msg + (f", {old} before this fire" if old else ""), inside or small(words, old)))
        elif cls in ("detection-list", "label-after-depth") and cls not in had:
            out.append((cls, msg, inside))
    if published:
        few, many = {}, {}
        for key, text in (("body", main), ("summary", lambda x: str(x.get("summary") or ""))):
            olds = [text(x) for x in published]
            said = fresh(wb.sentences(text(entry)), [t for o in olds for t in wb.sentences(o)])
            cited = fresh(labels(text(entry)), [k for o in olds for k in labels(o)], label_size)
            few[key] = "\n\n".join(t for t, old in said.items() if small(wb.reader_words(t), old))
            many[key] = "\n\n".join([t for t, old in said.items() if not small(wb.reader_words(t), old)] + list(cited))
        out += [(cls, f"new text: {msg}", inside or new is few) for new in (many, few) for cls, msg, inside in wb.over(new, touched)
                if cls in ("sentence", "citation-label")]
    return out


def check_word_budget(run_entries: list[dict], run_id: str, short_ids: set[str]) -> None:
    """The word budget of an entry first published from v4.159 on
    (docs/adr/0043): each part a fire wrote stays within its bound of
    `tools/word_budget.py`, counted in reader words without citations. Up to
    1.25 times the bound is a note and no warning, room for the facts that are
    never cut, and above it a WARN. On an entry an earlier fire published only
    what this fire's record made longer counts, and the published text is never
    cut for its length (docs/adr/0066). Also a WARN (`lead-facts`): the
    headline and summary state no number or CVE id that body and fields lack.
    Entries of earlier fires keep the checks they were written under."""
    import word_budget as wb
    n = bad = near = 0
    for e in run_entries:
        if e["id"] not in short_ids:
            continue
        n += 1
        touched = _touched_parts(e, run_id)
        own = str(e.get("run_id") or "") == str(run_id)
        if not own:
            published = [{**b[0], "body": b[1]} for ref in _fire_refs(run_id) if (b := _committed_entry(e["id"], ref))]
        for _, msg, inside in wb.over(e, touched) if own else _longer_than_published(e, published, touched):
            if not own and not msg.startswith("section "):
                near += inside
                bad += not inside
                (note if inside else warn)("word-budget", f"{e['id']}: {msg}. {'A note, no warning. ' if inside else ''}Shorten what "
                                           "this record added, or state it in the record's own section. Never cut the published text")
                continue
            if inside:
                near += 1
                note("word-budget", f"{e['id']}: {msg}, inside the margin. The margin is for facts that are never cut: "
                     "without one of them here, cut to the bound")
                continue
            bad += 1
            warn("word-budget", f"{e['id']}: {msg}. Cut what changes no decision, or let a field hold it whole")
        if touched("headline") or touched("summary") or touched("main analysis"):
            alone = _facts_only_in_the_lead(e)
            if alone:
                bad += 1
                warn("lead-facts", f"{e['id']}: headline or summary states {', '.join(alone[:6])}, which neither the body "
                     "nor a field holds: state it in the body with its citation, or take it out of the lead")
    if not n:
        ok("word-budget", "no entry in scope first published from v4.159 on")
    elif not bad:
        ok("word-budget", f"{n} entr{'y' if n == 1 else 'ies'} within the budget"
           + (f" ({near} part(s) inside the margin)" if near else "") + ", headline and summary carried by the body")


def check_change_lines(run: dict[str, Any] | None, run_entries: list[dict], run_id: str,
                       content_root: Path = ROOT) -> None:
    """A fire's changelog records and the live feed (docs/adr/0042). An
    update returns its entry to the feed only with a `change` block, and from
    v4.163 on so does a correction that changes a task or the priority of a
    critical or high entry first published at most
    `entry_record.CORRECTION_RETURN_DAYS` before it. From v4.165 on an update of an
    entry older than `entry_record.UPDATE_RETURN_DAYS` returns it only when a CVE
    is newly exploited, the priority rose (both need the block) or a fix was
    withdrawn or reissued. An advisory made by a rule of the organization may
    carry its `action` line at any age. FAIL: such a correction, or
    an update that makes one of the four moves (newly exploited, priority raised,
    a fix, a new action), without the block, a kind the entry's diff against HEAD
    does not show, a block on any other correction, an improvement or an internal
    record, an internal record that makes one of the four moves, a malformed line.
    WARN: a line over its bound. NOTE, which counts as nothing: a correction or
    improvement that makes one of the four moves. The same rules
    `entry_record.py` refuses on. Records of earlier versions are not judged."""
    v = _prompt_version_tuple((run or {}).get("prompt_version"))
    if v is None or v < SHORT_ENTRY_FROM:
        ok("change-line", "pre-v4.159 run, change lines not yet in force (informational)")
        return
    import entry_record as er
    returned = quiet = bad = 0
    for e in run_entries:
        for rec in _entry_update_records(e, run_id):
            for msg in er.record_problems(content_root, e["id"], run_id, rec=rec, corrections=v >= ARCH_REVIEW_FROM,
                                          aged_updates=v >= FEED_AGE_FROM):
                if isinstance(msg, er.Soft):
                    note("change-line", f"{e['id']}: {msg}")
                    continue
                bad += 1
                # a length never stops a publish
                (warn if "(bound " in msg else fail)("change-line", f"{e['id']}: {msg}")
            returned += rec.get("change") is not None
            quiet += rec.get("change") is None
    if not bad:
        ok("change-line", f"{returned} record(s) return to the feed with a change line, {quiet} quiet record(s)")


# --- Driver ------------------------------------------------------------------


def run_checks(run_arg: str | None, *, all_mode: bool, skip_build_tests: bool,
               skip_link_check: bool, content_root: Path,
               pre_verify: bool = False) -> int:
    entries_dir = content_root / "entries"
    runs_dir = content_root / "runs"
    registry_path = content_root / "entities" / "registry.yaml"

    scope = "--all (whole content store)" if all_mode else (run_arg or "latest run")
    print(f"check_run.py — scope: {scope}")
    if content_root != ROOT:
        print(f"content root: {content_root} (state/sources/taxonomy from {ROOT})")
    print()

    # -- store-level checks (always) --
    print("== store: state / sources JSON ==")
    parsed_state = check_state_json_valid()
    sources_data = parsed_state.get("sources.json")

    print("\n== store: taxonomy ==")
    taxonomy = check_taxonomy_loadable()

    print("\n== store: sources.json schema (shape + controlled-vocab) ==")
    check_sources_schema(sources_data)

    print("\n== store: content parse ==")
    entries, entry_errors = collect_entries_tolerant(entries_dir, content_root)
    runs, run_errors = collect_runs_tolerant(runs_dir, content_root)

    # Registry after content parse: relation source-entry resolution needs
    # the entry-id set.
    print("\n== store: entity registry ==")
    registry = check_registry(registry_path, entries)
    for err in entry_errors:
        fail("entry-parse", f"entries/{err}")
    for err in run_errors:
        fail("run-parse", f"runs/{err}")
    if not entry_errors and not run_errors:
        ok("store-parse", f"{len(entries)} entry file(s) + {len(runs)} run record(s) parse cleanly")

    if all_mode:
        print("\n== store: links into work/ ==")
        check_work_links(content_root)
        print("\n== store: threat model records ==")
        check_threat_model_records(None)
        run_all_checks(entries, runs, taxonomy, registry, parsed_state,
                       skip_build_tests=skip_build_tests, content_root=content_root)
        print("\n== store: repeated frontmatter keys ==")
        check_frontmatter_duplicate_keys(
            [(str(p.relative_to(content_root)), p)
             for d in (entries_dir, runs_dir) for p in sorted(d.glob("*/*.md"))])
        print("\n== acknowledgment ledger hygiene ==")
        report_dead_ack_rows(store_mode=True)
        return _summary()

    # -- run-scope selection --
    run: dict[str, Any] | None = None
    if run_arg is None:
        if not runs:
            print("\nFATAL: no run records found under runs/ — nothing to check "
                  "(after the first v3 run fires, the latest record is selected automatically)")
            return 2
        run = runs[-1]  # collect_runs_tolerant sorts by (started, run_id) ascending
    else:
        for r in runs:
            if r.get("run_id") == run_arg:
                run = r
        if run is None and not any(e.get("run_id") == run_arg for e in entries):
            print(f"\nFATAL: run id {run_arg!r} matches no run record and no entry — "
                  "check the id (runs/<date>/<run-id>.md)")
            return 2

    run_id = str(run.get("run_id")) if run is not None else str(run_arg)
    new_entries = [e for e in entries if e.get("run_id") == run_id]
    updated_entries = [e for e in entries
                       if e.get("run_id") != run_id and _entry_update_records(e, run_id)]
    # Content checks cover both the new entries and the ones this run updated
    # (the whole updated entry is re-validated — its new section and changed
    # fields live in the same file as the rest).
    run_entries = new_entries + updated_entries
    entries_by_id = {e["id"]: e for e in entries}
    runs_by_id = {str(r.get("run_id")): r for r in runs if r.get("run_id")}
    print(f"\nrun scope: {run_id} · {len(new_entries)} new entr{'y' if len(new_entries) == 1 else 'ies'}"
          f" · {len(updated_entries)} updated entr{'y' if len(updated_entries) == 1 else 'ies'}\n")

    print("== threat model records ==")
    check_threat_model_records(run_id)

    print("\n== links into work/ ==")
    check_work_links(content_root, run_id)

    print("\n== run record ==")
    check_run_record(run, run_id, pre_verify=pre_verify)

    if run is not None:
        print("\n== prompt-version vs CHANGELOG ==")
        check_prompt_version(run, content_root)

    if _judged(run):
        print("\n== verification double-CLEAN ==")
        check_verification_confirmation(run, pre_verify=pre_verify)

        print("\n== run counters vs disk ==")
        check_run_counters(run, new_entries, updated_entries)

    short_ids = _short_entry_ids(run_entries, runs_by_id, run)
    print("\n== reader-facing text: no production-process self-reference ==")
    check_reader_text_internals(run_entries, run_id,
                                enforce_v417=_setup_review_enforced(run), budgeted=short_ids)

    print("\n== open vendor status carries its date ==")
    check_status_as_of(run_entries, run_id)
    check_translation_marker(run_entries, run_id)

    print("\n== a cisa-kev status rests on a cited page ==")
    check_kev_tags(run_entries, run_id)

    print("\n== a campaign's CVEs are in its cves[] ==")
    check_campaign_cves(run_entries, run_id)

    print("\n== cves[].epss units ==")
    check_cve_epss(run_entries)

    # 2026-12-18: the product sync ran only in --all, so a fire never saw the two
    # product spellings it introduced and the store gate carried them to the audit.
    print("\n== affected products resolve to registry product records ==")
    check_product_sync(run_entries, registry or {})
    check_product_summaries(registry or {}, run_id=run_id, new_entries=new_entries, content_root=content_root,
                            owed=_short_entry_ids(new_entries, runs_by_id, run, STRUCTURED_VERSIONS_FROM))

    print("\n== frontmatter YAML portability ==")
    _yaml_targets = [(e["id"], content_root / "entries" / f"{e['id']}.md")
                     for e in run_entries]
    if run is not None:
        _rec = content_root / "runs" / str(run.get("date")) / f"{run_id}.md"
        if _rec.is_file():
            _yaml_targets.append((f"runs/{run_id}", _rec))
    check_frontmatter_yaml_portability(_yaml_targets)
    check_frontmatter_duplicate_keys(_yaml_targets)

    print("\n== entry schema ==")
    check_entry_schema(run_entries, taxonomy, set(registry.keys()))
    check_entry_requirements(run_entries, run_id)

    if run is not None:
        print("\n== entry ↔ run time binding ==")
        check_entry_run_binding(run, new_entries, updated_entries)

        print("\n== cross-run dedup (store-wide CVEs, recent entities) ==")
        check_dedup(run, new_entries, entries, registry)

        print("\n== dedup: same-fire CVE twins, primary-source republication ==")
        check_dedup_extended(new_entries, entries, registry,
                             enforce=_setup_review_enforced(run))

        print("\n== run record: counters, clock and verdict consistency ==")
        check_run_record_integrity(run, enforce=_setup_review_enforced(run))

        print("\n== logged drops: scope rules and the threat model ==")
        check_drop_reasons(run, run_id, content_root)

    print("\n== CVE stream: every lead has a disposition ==")
    check_stream_leads(run_id, content_root)
    check_rule_advisories(run_id, content_root, entries)
    check_rule_admissions(run_id, content_root, entries)

    print("\n== coverage backlog: a closed row names an entry ==")
    check_backlog_ids(run_id, content_root, entries, _git_out("show", f"HEAD:{BACKLOG}") if content_root == ROOT else None)

    print("\n== entry lifecycle — changelog records ==")
    check_entry_updates(run_entries, runs_by_id, run_id, enforce=_judged(run))

    print("\n== entry lifecycle — no silent edits ==")
    check_silent_edits(run, run_id, entries_by_id, content_root)

    print("\n== changelog records are append-only ==")
    check_append_only_records(run_id, content_root)

    print("\n== changelog records declare every change ==")
    check_changelog_declares_diff(run, run_id, content_root,
                                  enforce=_setup_review_enforced(run))

    print("\n== exploitation status vs prose ==")
    check_exploitation_consistency(run_entries, enforce=_setup_review_enforced(run))

    print("\n== entry shape: citations, dates, length, patch status ==")
    pv = _prompt_version_tuple((run or {}).get("prompt_version"))
    check_entry_shape_v417(new_entries, run_entries, run_id, enforce=_setup_review_enforced(run),
                           title_limit=pv is not None and pv >= TITLE_LIMIT_FROM,
                           slug_rule=pv is not None and pv >= SLUG_RULE_FROM,
                           summary_rule=pv is not None and pv >= SUMMARY_RULE_FROM,
                           immediate_rule=pv is not None and pv >= REVIEW_2026_12_25_FROM, budgeted=short_ids)

    print("\n== word budget of entries first published from v4.159 on ==")
    check_word_budget(run_entries, run_id, short_ids)

    print("\n== records that return to the live feed say what changed ==")
    check_change_lines(run, updated_entries, run_id, content_root)

    print("\n== run kind ==")
    check_run_kind(run)
    check_retired_keys(new_entries)

    if run is not None:
        print("\n== rolling-24h composition (informational) ==")
        report_rolling_composition(run, entries)

    print("\n== IOC scan ==")
    check_no_iocs(run_entries)

    print("\n== detection code: its place, its fence line, no indicator ==")
    check_detection_code(run_entries, feeds=True)

    print("\n== blocked source patterns (NVD per-CVE / generic landings / indexes) ==")
    check_blocked_sources(run_entries, runs_by_id)
    check_record_api_citations(new_entries, earlier_entries=entries)
    check_cvss_format(new_entries)
    check_cvss_version(new_entries, enforce=pv is not None and pv >= ARCH_REVIEW_FROM)
    check_structured_versions(new_entries, updated_entries,
                              _short_entry_ids([*new_entries, *updated_entries], runs_by_id, run,
                                               STRUCTURED_VERSIONS_FROM), content_root)

    print("\n== evidence binding ==")
    check_evidence_binding(run_entries)

    print("\n== single-source / national-CERT consistency ==")
    check_single_source_flags(run_entries)

    print("\n== aggregator-only sourcing ==")
    check_aggregator_only(run_entries)

    print("\n== action-item discipline (do-now bar) ==")
    check_actions_discipline(run_entries)

    print("\n== labelled lines (actionability contract) ==")
    check_labelled_lines(run_entries, {e["id"] for e in new_entries}, run,
                         _short_entry_ids(run_entries, runs_by_id, run, DETECTION_ITEMS_FROM))

    profile = _load_org_profile()
    if profile is None and (ROOT / "config" / "org-profile.yaml").is_file():
        # Without the profile the rating checks below report "n/a" and the
        # always-rated rule silently switches off.
        fail("org-profile", "config/org-profile.yaml exists but `compose_prompts.py --dump` could "
                            "not load it — fix the config (compose_prompts.py --check) before publishing")
    print("\n== closed-source citations (traceability, no TLP gate) ==")
    check_closed_sources(run_entries)

    # A missing rating or a missing behavior-kind ATT&CK mapping is a hard gate failure.
    enforce_ratings = _judged(run)

    print("\n== org-triage ==")
    check_org_triage(run_entries, profile, enforce=enforce_ratings)

    print("\n== classification (NATO Admiralty) ==")
    check_classification(run_entries, profile, enforce=enforce_ratings)
    check_source_label(new_entries, enforce=pv is not None and pv >= ARCH_REVIEW_FROM)

    print("\n== CVE sync ==")
    check_cve_sync(run_entries, parsed_state.get("cves_seen.json"))

    print("\n== ATT&CK dataset + technique mapping ==")
    attack_ds = check_attack_dataset()
    check_attack_mapping(run_entries, attack_ds, enforce=enforce_ratings,
                         strict_ids=enforce_ratings, profile=profile)
    check_outage_form(run_entries, attack_ds)

    if run is not None:
        print("\n== sources.json bookkeeping ==")
        check_sources_touched(run, sources_data)

        print("\n== essential-source coverage ==")
        check_essential_coverage(run, sources_data)

        print("\n== fetch failures (rich shape + bridge allowlist) ==")
        check_fetch_failures(run)
        check_fetch_failure_ids(run, sources_data)

        print("\n== run-record facts (generated line vs disk) ==")
        check_run_facts(run, run_id)

        print("\n== run retrospective ==")
        check_retro(run, run_id, content_root, pre_verify=pre_verify)

    print("\n== source URL liveness (new entries: every source; updated entries: sources added) ==")
    if _CACHE_ONLY and not skip_link_check:
        ok("source-urls", "skipped in --fast mode (the full gate before commit runs it)")
    else:
        check_source_urls_resolve(new_entries, skip=skip_link_check,
                                  updated_entries=updated_entries, content_root=content_root,
                                  run_id=run_id)

    print("\n== evidence quotes are verbatim on their cited page ==")
    check_evidence_quotes_literal(run_entries, run_id, skip=skip_link_check,
                                  updated_ids={e["id"] for e in updated_entries},
                                  content_root=content_root)

    print("\n== clauses naming a CVE cite a page that carries it ==")
    check_citation_cves(run_entries, run_id, skip=skip_link_check,
                        updated_ids={e["id"] for e in updated_entries})

    print("\n== dates, versions and CVSS scores are on the page their clause cites ==")
    check_citation_tokens(run_entries, run_id, skip=skip_link_check,
                          updated_ids={e["id"] for e in updated_entries},
                          content_root=content_root)

    print("\n== versions in fix fields (cves[], actions[]) are on a cited page ==")
    check_field_tokens(run_entries, run_id, skip=skip_link_check,
                       updated_ids={e["id"] for e in updated_entries},
                       content_root=content_root)

    print("\n== source dates are the publication date their page marks ==")
    check_source_dates(run_entries, run_id, skip=skip_link_check,
                       updated_entries=updated_entries, content_root=content_root)

    print("\n== build-side smoke tests ==")
    check_test_build(skip_build_tests)
    check_tool_tests(skip_build_tests)

    return _summary()


def run_page_checks(since: str, cache_id: str, content_root: Path) -> int:
    """`--page-checks-since`: the cited-page checks over a date range rather
    than one run. The audit runs it over its window so a quote or a
    CVE citation that survived a fire's verifier loop reaches a truth pass as a
    concrete lead. Measured on 2026-09-29 over the 68 entries of 09-15 to
    09-29, it surfaced three non-verbatim Securelist quotes and three quotes
    cited to a landing page instead of the PDF they came from, all published."""
    entries, errors = collect_entries_tolerant(content_root / "entries", content_root)
    for err in errors:
        warn("entry-parse", err)
    scope = []
    # A timestamp bound (the audit window's start) as well as a day
    m = re.fullmatch(r"(\d{4}-\d\d-\d\d)(?:T(\d\d):(\d\d)(?::(\d\d))?Z?)?", since.strip())
    key = (f"{m[1]}T{m[2]}:{m[3]}:{m[4] or '00'}Z" if m and m[2] else since.strip()[:10])

    def _from(t: str) -> bool:
        if len(key) == 10:
            return t[:10] >= key
        n = re.match(r"(\d{4}-\d\d-\d\d)T(\d\d):(\d\d)(?::(\d\d))?", t)
        return (f"{n[1]}T{n[2]}:{n[3]}:{n[4] or '00'}Z" if n else t[:10]) >= key

    for e in entries:
        stamps = [str(e.get("discovered_at") or "")] + [
            str(r.get("at") or "") for r in (e.get("updates") or []) if isinstance(r, dict)]
        if any(_from(t) for t in stamps if t):
            scope.append(e)
    print(f"\npage checks: {len(scope)} entr{'y' if len(scope) == 1 else 'ies'} active since {since}\n")
    print("== evidence quotes are verbatim on their cited page ==")
    check_evidence_quotes_literal(scope, cache_id, skip=False)
    print("\n== clauses naming a CVE cite a page that carries it ==")
    check_citation_cves(scope, cache_id, skip=False)
    print("\n== versions in fix fields (cves[], actions[]) are on a cited page ==")
    check_field_tokens(scope, cache_id, skip=False)
    print("\n== source dates are the publication date their page marks ==")
    check_source_dates(scope, cache_id, skip=False)
    _summary()
    return 0


def _summary() -> int:
    print()
    acked = f" · {len(ACKED)} acknowledged" if ACKED else ""
    print(f"summary: {len(PASSES)} pass · {len(WARNS)} warn · "
          f"{len(FAILS)} fail{acked}")
    if FAILS:
        print("\nFAILURES:")
        for f_ in FAILS:
            print(f"  - {f_}")
    if WARNS:
        print("\nWARNINGS (not blocking, but the zero-warning discipline "
              "applies — fix what this run caused before commit; the quality "
              "audit sweeps the rest to zero):")
        for w in WARNS:
            print(f"  - {w}")
    if ACKED:
        print("\nACKNOWLEDGED (settled history per "
              "state/warning_acknowledgments.json — reviewed by the quality "
              "audit, not counted as warnings):")
        for a in ACKED:
            print(f"  - {a}")
    return 1 if FAILS else 0


def report_dead_ack_rows(store_mode: bool) -> None:
    """Surface acknowledgment rows that silenced nothing on this pass.

    The audit's standing duty is that the ledger never accumulates dead rows —
    an acknowledgment whose underlying warning no longer fires (the check
    changed, the state was repaired) is deleted. Until now nothing reported
    them: `warn()` prints the rows that DID match and is silent about the rest,
    so a stale row could sit in the ledger indefinitely. Only meaningful under
    `--all`, which is the pass that exercises every check across the whole
    store; a single-run invocation legitimately matches almost none of them."""
    if not store_mode:
        return
    dead = [r for r in _ack_ledger() if not r.get("_hit")]
    if not dead:
        ok("ack-ledger",
           f"all {len(_ack_ledger())} acknowledgment row(s) still silence a live "
           "warning — no dead rows to prune")
        return
    for r in dead:
        warn("ack-ledger",
             f"acknowledgment for check '{r['check']}' matching "
             f"{str(r['match'])[:80]!r} silenced nothing on this pass — the "
             "warning it covers no longer fires. The quality audit deletes rows "
             "that have stopped silencing anything; the ledger is not an archive")


# A check that raises must become a visible FAIL, never a crashed script:
# the prompt's fallback for a crashed gate is to proceed, so an exception in
# one check used to be a way for the data that caused it to skip the gate
# (tooling review 2026-09-29: a timestamp without `Z` did exactly that).
_CHECK_DEFAULTS = {"check_state_json_valid": {}, "check_taxonomy_loadable": {},
                   "check_registry": {}, "check_attack_dataset": {},
                   "check_verification_counters": 0, "check_run_clock": False}


def _crash_guard(fn):
    import functools

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except Exception as exc:  # noqa: BLE001
            fail("check-crashed", f"{fn.__name__} raised {type(exc).__name__}: {exc} — a tooling "
                 "defect: fix tools/check_run.py (or the data it choked on) in this run; if that is "
                 "impossible, record it in the run notes (the one FAIL class that never blocks publish)")
            return _CHECK_DEFAULTS.get(fn.__name__)
    return wrapper


for _name, _obj in list(globals().items()):
    if _name.startswith("check_") and callable(_obj):
        globals()[_name] = _crash_guard(_obj)


class _Tee:
    """Write everything printed to stdout to a second stream as well."""

    def __init__(self, primary, secondary):
        self.primary, self.secondary = primary, secondary

    def write(self, s):
        self.secondary.write(s)
        return self.primary.write(s)

    def flush(self):
        self.secondary.flush()
        self.primary.flush()

    def __getattr__(self, name):
        return getattr(self.primary, name)


class _QuietConsole:
    """The console view of a run-scope gate: what the caller must act
    on, not the 60-odd PASS lines. Inline PASS, WARN, FAIL and ACK lines are
    left out (the summary lists every FAIL and WARN in full), a section header
    shows only above other output it carries, and the summary's ACKNOWLEDGED
    list (settled history a fire cannot act on) shrinks to its count. The
    main agent runs the gate several times a fire and every line it prints is
    re-read on every later turn. `--verbose` prints everything, and
    `work/<run-id>/gate.log` keeps everything either way. `--all` uses it too
    (2026-12-06): its console was 51K characters, 35K of them the reasons
    behind 31 acknowledged warnings, and the 2026-12-06 audit's main agent
    carried two such outputs through about 90 calls each."""

    _INLINE = ("  PASS ", "  WARN ", "  FAIL ", "  ACK ")

    def __init__(self, stream):
        self.stream, self.buf, self.header, self.acked = stream, "", None, False

    def write(self, s):
        self.buf += s
        while "\n" in self.buf:
            line, self.buf = self.buf.split("\n", 1)
            self._line(line)
        return len(s)

    def _line(self, line: str) -> None:
        if self.acked:
            return
        if line.startswith("ACKNOWLEDGED ("):
            self.acked = True
            return
        if line.startswith("== ") and line.endswith(" =="):
            self.header = line
            return
        if not line.strip() or line.startswith(self._INLINE) or line.startswith("  ... "):
            return
        if line.startswith(("summary:", "run scope:")):
            self.header = None
        if self.header:
            self.stream.write("\n" + self.header + "\n")
            self.header = None
        self.stream.write(line + "\n")

    def flush(self):
        if self.buf:
            self._line(self.buf)
            self.buf = ""
        self.stream.flush()

    def __getattr__(self, name):
        return getattr(self.stream, name)


def _tee_gate_log(args, content_root: Path) -> None:
    """Keep every run-scope gate output on disk (`work/<run-id>/gate.log`,
    appended per invocation with a header). The 2026-10-25 audit found three
    non-verbatim quotes on fires that run the `quote-literal` check and could
    not tell whether the gate had judged the pages unreadable or the verifier
    had missed them, because no fire kept its gate output. Only an explicit
    run id in the real store is logged (not --all, not --root fixtures), and
    only when the run's work directory already exists.

    `--fast` invocations (the loop-internal re-checks) are not logged,
    and neither is any invocation once the run record is committed — a gate
    re-run after the fire's commit used to rewrite the committed log and
    leave a dirty tree behind the publish (2026-12-01 retrospective)."""
    if not args.run_id or args.all or content_root != ROOT or getattr(args, "fast", False):
        return
    work = WORK_DIR / args.run_id
    if not work.is_dir():
        return
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T", args.run_id)
    if m and not _record_uncommitted(f"runs/{m.group(1)}/{args.run_id}.md"):
        return
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    header = f"\n=== check_run.py {' '.join(sys.argv[1:])} at {stamp} ===\n"
    log = work / "gate.log"
    try:
        # A caller that redirects stdout into the log itself (the 2026-12-02
        # 16:11Z fire) would get every line twice and the header overwritten.
        same = log.is_file() and os.path.samestat(os.fstat(sys.stdout.fileno()), log.stat())
    except (OSError, ValueError, AttributeError):
        same = False
    if same:
        sys.stdout.write(header)
        return
    try:
        fh = open(log, "a", encoding="utf-8")
    except OSError:
        return
    fh.write(header)
    sys.stdout = _Tee(sys.stdout, fh)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("run_id", nargs="?", default=None,
                   help="run id (e.g. 2026-07-03T0412Z-intel); defaults to the latest "
                        "run record by `started`")
    p.add_argument("--all", action="store_true",
                   help="validate the whole content store (every entry + registry + every "
                        "run record; skips liveness, composition report and per-run strict "
                        "checks on migrated records)")
    p.add_argument("--no-build-tests", action="store_true",
                   help="skip running site/test_build.py")
    p.add_argument("--no-link-check", action="store_true",
                   help="skip the live HEAD/GET check on every source URL (offline runs)")
    p.add_argument("--verbose", action="store_true",
                   help="print every PASS line, section and acknowledged warning too (the "
                        "console otherwise shows only what needs action plus the summary; "
                        "work/<run-id>/gate.log keeps everything in run scope)")
    p.add_argument("--fast", action="store_true",
                   help="the in-loop gate: no build/tool test suites, no live URL check, and the "
                        "page checks read only the per-run body cache (never fetch). Use between "
                        "fix iterations; run the full gate (no flag) once before commit")
    p.add_argument("--drops", action="store_true",
                   help="Phase 2, right after triage.json is written: run the gate's drop-reasons "
                        "check on this run's drops (triage.json plus the lines its run record logs), "
                        "print each questioned drop and stop. Exit 0, 2 when no drop is found")
    p.add_argument("--root", default=None, metavar="PATH",
                   help="resolve entries/, runs/ and entities/registry.yaml under PATH "
                        "instead of the repo root (self-test fixtures); state, sources, "
                        "taxonomy, prompts, work/ and intel/ always resolve in the repo")
    p.add_argument("--page-checks-since", metavar="YYYY-MM-DD[THH:MMZ]", default=None,
                   help="run only the two cited-page checks (quote-literal, citation-cve) over "
                        "every entry discovered or updated on/after the date, caching page "
                        "bodies under work/<run_id or 'page-checks'>/quote-bodies/. The "
                        "quality audit's Phase 0 pre-pass; exit 0 always (findings are WARNs)")
    p.add_argument("--pre-verify", action="store_true",
                   help="Phase 5.5 gate run BEFORE the first Phase 5.7 verifier spawn: "
                        "verification-block completeness errors on the run record "
                        "(empty verification.iterations, missing verdict/residual) are "
                        "WARNs instead of FAILs — they can only be populated by the "
                        "verifier loop. Never use between fix iterations or before "
                        "commit; the plain invocation enforces the full contract there")
    args = p.parse_args()
    if args.all and args.run_id:
        print("FATAL: --all and an explicit run id are mutually exclusive")
        return 2
    if args.all and args.pre_verify:
        print("FATAL: --pre-verify applies to a single run's pre-Phase-5.7 gate, not --all")
        return 2
    content_root = Path(args.root).resolve() if args.root else ROOT
    if args.drops:
        if not args.run_id:
            print("FATAL: --drops needs a run id")
            return 2
        return report_drops(args.run_id, content_root)
    if args.fast:
        global _CACHE_ONLY
        _CACHE_ONLY = True
        args.no_build_tests = True
    if not args.verbose and not args.page_checks_since:
        sys.stdout = _QuietConsole(sys.stdout)
    _tee_gate_log(args, content_root)
    if args.page_checks_since:
        return run_page_checks(args.page_checks_since, args.run_id or "page-checks",
                               content_root)
    return run_checks(
        args.run_id,
        all_mode=args.all,
        skip_build_tests=args.no_build_tests,
        skip_link_check=args.no_link_check,
        content_root=content_root,
        pre_verify=args.pre_verify,
    )


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Plan a fire's source sweep: build the S1–S4 slices and probe every feed.

Two jobs that used to cost the main agent and the research agents many turns:

1. **Allocation (cti-run.md Phase 0 step 10, "Plan the sweep").** Every active/candidate
   record of sources/sources.json is assigned to exactly one domain:
     S1 active threats & vulns   category ∋ active-breaking / vulns / vendor-psirt
     S4 incidents & disclosures  category ∋ breaches / ransomware
     S2 home region & sector     category ∋ ch-eu / gov / sanctions
     S3 research & reporting     everything else (research / news / discovery)
   (first rule that matches wins). Essential records sweep `window_hours`;
   standard and candidate records sweep `max(window_hours, rotation
   lookback)` from the rotation cursor (tools/run_summary.py).

2. **Feed probe (the mechanical delta scout).** Every record of the pool with
   a feed (`rss_url`, or `fetch_method: rss`) is read once, in parallel, with
   the bridge's `feed` reader. Items published inside that record's lookback
   are listed; an item whose link an entry already cites is marked
   `seen_in`, and an item an earlier fire of the last two days already
   triaged is marked `triaged_in` (v4.31: it sat in that fire's slice under
   a record its agent attempted, and no entry cites it, so it was dropped).
   The result decides what a research agent has to do:
     new        in-window items neither cited nor triaged before → in the
                agent's slice, with the item list (the agent triages titles
                before drilling)
     quiet      feed read, nothing in-window (or every in-window item already
                cited or triaged) → NOT handed to an agent; the probe's read is the
                sweep and counts as attempted (run record `probe.quiet`)
     undated    feed read but its items carry no parseable date → slice
     failed     feed unreadable on both transports → rotation candidate
                (the agent's fetch ladder may still read the page)
     stale-feed newest item older than the record's `max_staleness_days`
                (default 60) while the source is active → rotation candidate
                (the feed may have moved)
   Records without a feed are rotation candidates. Essential records are in
   their slice every fire whatever the probe says (the probe result rides
   along so the agent starts from it).

   Rotation candidates are ranked oldest rotation cursor first and the top
   `--size` per domain join the slice. Quiet records advance their cursor
   because the run record lists them under `probe.quiet`.

Writes work/<run-id>/slice.S1.json … slice.S4.json (the agent slices) and
work/<run-id>/probe.json (every probed record with its state and items), and
prints a compact plan. Exit 0; a probe failure is data, not an error.

Usage:
    python3 tools/plan_sweep.py <run-id> --window-hours 26 --now 2026-12-02T03:55:52Z \
        [--size 10] [--workers 16] [--no-probe] [--exclude-recent]
    python3 tools/plan_sweep.py <run-id> --attempted S1   # sources_attempted for the run record
"""

from __future__ import annotations

import argparse
import functools
import hashlib
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(ROOT / "site"))
import content_model as cm  # noqa: E402
import run_summary  # noqa: E402
import revision_watch  # noqa: E402
import cadence  # noqa: E402
import coverage_lookup  # noqa: E402
import threat_landscape  # noqa: E402
import threat_model  # noqa: E402
import threat_records  # noqa: E402

DOMAINS = ("S1", "S2", "S3", "S4")
STALE_FEED_DAYS = 60
NOTES_TAIL = 600
NOTES_SHOWN = 400        # notes tail in the agent slice, no working probe
NOTES_READ_FEED = 200    # notes tail where the probe already read the feed


def domain_of(categories) -> str:
    cats = set(categories or [])
    if cats & {"active-breaking", "vulns", "vendor-psirt"} and "breaches" not in cats:
        return "S1"
    if cats & {"breaches", "ransomware"}:
        return "S4"
    if cats & {"ch-eu", "gov", "sanctions"}:
        return "S2"
    return "S3"


def _feed_url(s: dict) -> str | None:
    if s.get("rss_url"):
        return s["rss_url"]
    cmd = s.get("health_cmd")
    if isinstance(cmd, list) and len(cmd) >= 2 and cmd[0] == "feed":
        return str(cmd[1])
    if s.get("fetch_method") == "rss" and s.get("url"):
        return s["url"]
    return None


# Items a probe asks a feed for. The read costs the same at any count; 25
# left nine feeds short of their lookback on 2026-12-02 (BSI's 25 newest
# reached back about three hours of a 26-hour window), so the probe reads
# deeper and flags a feed that still falls short (`assess`, v4.40).
PROBE_ITEMS = 60
# A sitemap lists every page, and a normal day changes few lastmods, so the
# probe asks for nearly all of them: in a site-wide re-save it then lists the
# whole set once, and the next re-save finds every page already listed
# (`bulk_rewrite`). KELA's blog sitemap holds 225 pages.
SITEMAP_PROBE_ITEMS = 400


def _probe_argv(s: dict) -> list | None:
    """fetch_source.py argv that lists a record's dated items: a `--feed`
    listing recipe, a `sitemap` health_cmd (a feedless blog's sitemap, v4.35,
    or a news sitemap that reaches further than the feed), else its feed.
    None when the record has none and stays a rotation candidate."""
    cmd = s.get("health_cmd")
    if isinstance(cmd, list) and cmd and str(cmd[0]) in FEED_LISTINGS and "--feed" in [str(a) for a in cmd]:
        # a listing recipe that reads the whole span itself (v4.56: BSI's feed
        # holds its newest 250 items and the probe asked for 60, about an hour
        # of a weekday batch), ahead of the record's raw feed
        return [str(a) for a in cmd]
    if isinstance(cmd, list) and len(cmd) >= 2 and cmd[0] == "sitemap":
        # a feedless blog's sitemap, or a news sitemap that reaches further
        # than the record's feed (Help Net Security's feed holds ten items,
        # about eight hours, and ignores paging; its news sitemap holds two
        # days, dated and titled), so it goes ahead of the feed
        argv = [str(a) for a in cmd]
        # a record may ask for more (a sitemap without dates is compared page
        # by page with the last read, so the probe must read every page)
        count = max([SITEMAP_PROBE_ITEMS] + [int(a) for a in argv[2:] if a.isdigit()])
        return argv[:2] + [str(count)] + [a for a in argv[2:] if not a.isdigit()]
    url = _feed_url(s)
    if url:
        # A record the container is walled out of reads through WebFetch, and
        # the metered reader relayed the same block every fire (horizon3-ai,
        # 2026-12-05 to 12-07): its probe tries the direct read only.
        return ["feed", url, str(PROBE_ITEMS)] + (["--no-jina"] if s.get("fetch_method") == "webfetch" else [])
    if isinstance(cmd, list) and cmd and FEED_LISTINGS.get(str(cmd[0])):
        # a parsed listing recipe that prints feed-shaped JSON (v4.54: Adobe's
        # bulletin API was read by hand twice in the 2026-12-02 20:49Z fire,
        # and NCSC.ch's listing printed every post whole)
        return FEED_LISTINGS[str(cmd[0])](str(PROBE_ITEMS))
    return None


def _span_argv(argv: list, hours: float) -> list:
    """A listing recipe's own span (`--days N`, `--hours N`) widened to the
    record's lookback. The health_cmd fixes a span fit for one fire (EUVD
    vendor records of 7 days, BSI's 48 h), and the audit sweeps 170 h, so a
    fixed span left the oldest part of the window unread. Feeds and sitemaps
    carry no span and pass through."""
    out = [str(a) for a in argv]
    if not out or out[0] in ("feed", "sitemap"):
        return out
    for flag, unit in (("--days", 24), ("--hours", 1)):
        if flag in out:
            i = out.index(flag)
            if i + 1 < len(out) and out[i + 1].isdigit():
                # an hour's margin: the probe runs minutes after the fire's start
                need = -(-int(hours) // unit) + (1 if unit == 1 else 0)
                out[i + 1] = str(max(int(out[i + 1]), need))
    return out


# fetch_source.py listing recipes whose `--feed` prints `feed`'s item shape.
FEED_LISTINGS = {
    "adobe": lambda n: ["adobe", n, "--feed"],
    "ncsc-csh": lambda n: ["ncsc-csh", "recent", n, "--feed"],
    "bsi-rss": lambda n: ["bsi-rss", "--hours", "48", "--feed"],
    # v4.64: Microsoft's own CVEs and 8-K Item 1.05 filings
    "msrc": lambda n: ["msrc", "recent", n, "--feed"],
    "sec-edgar": lambda n: ["sec-edgar", "8k", "--feed"],
    # v4.64: Broadcom's advisory listing (VMware, Tanzu, Symantec, CA)
    "broadcom": lambda n: ["broadcom", n, "--feed"],
    # v4.102: GitHub's reviewed advisories through the REST API, compact
    "ghsa": lambda n: ["ghsa", "100", "--feed"],
    # v4.102: Red Hat's critical CVEs, the span widened to the lookback
    "redhat-cve": lambda n: ["redhat-cve", "--days", "3", "--feed"],
    # the ICO's news through its listing's search API (25 items a page, about
    # five weeks)
    "ico": lambda n: ["ico", "1", "--feed"],
    # ransomware.live's claims only through a health_cmd that names the
    # deployment's --country and --feed: the global list is about a hundred
    # claims a day
    "ransomware-live": None,
    # v4.64: a feedless PSIRT through its EUVD records, only through a
    # health_cmd that names the vendor (`enisa-euvd vendor VMware … --feed`)
    "enisa-euvd": None,
    # v4.64: a directory listing of advisory files, only through a health_cmd
    # that names the URL (`dirindex <url> 20 --feed`)
    "dirindex": None,
    # v4.147: the Swiss parliament's cyber affairs dated by their last change,
    # only through a health_cmd (`parlament --days 7 --feed`)
    "parlament": None,
}


_DATE_ONLY_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _parse_date(value: str) -> datetime | None:
    v = (value or "").strip()
    if not v:
        return None
    try:
        dt = parsedate_to_datetime(v)
        if dt is not None:
            return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        pass
    try:
        dt = datetime.fromisoformat(v.replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except ValueError:
        pass
    # Drupal's display dates ("2 December 2026 - 22:00", NL Times), local
    # time read as UTC: an hour off at most, a probe signal, never a citation
    for fmt in ("%d %B %Y - %H:%M", "%d %B %Y", "%B %d, %Y"):
        try:
            return datetime.strptime(v, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def _norm_url(url: str) -> str:
    """A page's identity: scheme, `www.` and a trailing slash dropped, lower
    case. A route fragment (`#/posts/13298`, `#!/...`) names the page on a
    hash-router site and is kept. Any other fragment is an anchor and goes
    (v4.114: dropping every fragment turned each NCSC.ch security hub post
    into the bare host, which 91 entries cite, so the hub's new advisories
    read as cited and the hub as quiet whenever it posted)."""
    u = re.sub(r"^https?://(www\.)?", "", str(url or "").strip(), flags=re.I)
    base, _, frag = u.partition("#")
    base = base.rstrip("/")
    if frag.startswith(("/", "!/")):
        base += "#" + frag.lstrip("!").rstrip("/")
    return base.lower()


def _is_page(key: str) -> bool:
    """A normalised URL that names a page, not a bare host: a host-only key
    never marks an item cited or triaged (v4.114)."""
    return "/" in key or "#" in key


URL_KEY_LEN = 8


def _url_key(url: str) -> str:
    """A short key for a normalised URL: a fire keeps one per page of a sitemap
    it read (`work/<run-id>/sitemap-known.json`, v4.62), kept out of
    probe.json, which agents read. Eight hex digits since v4.63 (the file is
    committed with every fire, and a sitemap of 1,500 pages leaves a one in
    three million chance that a new page reads as known)."""
    return hashlib.sha1(_norm_url(url).encode("utf-8")).hexdigest()[:URL_KEY_LEN]


def pack_known(known: dict, feeds: dict) -> dict:
    """sitemap-known.json's shape (v4.63): each source's keys joined into one
    string, and a source that read the same sitemap as an earlier one
    (ncsc-ch-focus and ncsc-ch-incidents share bacs.admin.ch's) stored as
    "=<that source>"."""
    out: dict = {}
    first: dict = {}
    for sid in sorted(known):
        packed = "".join(sorted(known[sid]))
        feed = feeds.get(sid)
        if feed and feed in first and out[first[feed]] == packed:
            out[sid] = "=" + first[feed]
            continue
        first.setdefault(feed, sid)
        out[sid] = packed
    return out


def unpack_known(doc) -> dict:
    """{source id: set of keys} from sitemap-known.json, packed (v4.63) or a
    v4.62 list of 12-digit keys, cut to URL_KEY_LEN."""
    out: dict = {}
    if not isinstance(doc, dict):
        return out
    for sid, val in doc.items():
        if isinstance(val, list):
            out[sid] = {str(k)[:URL_KEY_LEN] for k in val}
        elif isinstance(val, str) and not val.startswith("="):
            out[sid] = {val[i:i + URL_KEY_LEN] for i in range(0, len(val), URL_KEY_LEN)}
    for sid, val in doc.items():
        if isinstance(val, str) and val.startswith("="):
            out[sid] = set(out.get(val[1:]) or ())
    return out


def cited_urls() -> dict:
    """{normalised URL: entry id} over every source any entry cites."""
    out = {}
    for e in cm.collect_entries():
        for s in e.get("sources") or []:
            if isinstance(s, dict) and s.get("url"):
                key = _norm_url(s["url"])
                if _is_page(key):
                    out.setdefault(key, e["id"])
    return out


_CAUSE_RE = re.compile(r"unreadable|failed|HTTP \d{3}|timed out|reset by peer|refus|timeout", re.I)


def _probe_error(text: str, argv: list) -> str:
    """The line of a failed read that names the cause, without the URL the
    slice already shows. The raw tail cut mid-line (the 2026-12-02 slices
    read "probe: failed — l (not a failure; the fetch continues)")."""
    lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    line = next((ln for ln in reversed(lines) if _CAUSE_RE.search(ln)), lines[-1] if lines else "")
    for a in argv:
        if isinstance(a, str) and a.startswith("http"):
            line = line.replace(f" for {a}: ", ": ").replace(f" for {a}", "")
    line = re.sub(r"^fetch_source:\s*", "", line)
    line = re.sub(r"<urlopen error \[Errno \d+\] ([^>]+)>", r"\1", line)
    return line[:300]


def probe_feed(feed_url: str | list, timeout: int = 45) -> dict:
    """Read a feed (a URL, or a `_probe_argv` list) through the bridge, the
    same transport as the agents."""
    argv = list(feed_url) if isinstance(feed_url, list) else ["feed", feed_url, str(PROBE_ITEMS)]
    try:
        proc = subprocess.run([sys.executable, str(TOOLS / "fetch_source.py"), *argv],
                              capture_output=True, text=True, timeout=timeout, cwd=ROOT)
    except subprocess.TimeoutExpired:
        return {"error": f"timeout after {timeout}s"}
    if proc.returncode != 0:
        return {"error": _probe_error(proc.stderr or proc.stdout, argv) or f"exit {proc.returncode}"}
    try:
        return json.loads(proc.stdout)
    except ValueError:
        return {"error": "unparseable feed output"}


_WP_FEED_RE = re.compile(r"/feed/?(?:\?|$)")


_REFUSED_RE = re.compile(r"HTTP 403|HTTP 429|refus|reset by peer|timed out|timeout after")


def listing_fallback(s: dict, argv: list, res: dict, since: datetime) -> tuple[list, dict]:
    """A `sitemap … --prefix P` probe the host refused, read again through the
    record's own listing page with the same prefix, whose links `sitemap`
    parses when the page is HTML (v4.69: Danfoss's sitemap answered 403 to the
    04:00Z probes of 2026-12-05 and -06 while its advisories page listed the
    same nine advisories). Anything else comes back unchanged."""
    listing = str(s.get("url") or "")
    if not (argv and argv[0] == "sitemap" and res.get("error") and "--prefix" in argv and listing
            and listing.rstrip("/") != str(argv[1]).rstrip("/") and _REFUSED_RE.search(str(res["error"]))):
        return argv, res
    retry = ["sitemap", listing] + list(argv[2:])
    again = probe_deep(retry, since)
    if again.get("error"):
        return argv, res
    return retry, dict(again, fallback=f"sitemap refused ({str(res['error'])[:60]})")


def probe_deep(argv: list, since: datetime, max_pages: int = 4) -> dict:
    """`probe_feed`, and where a WordPress feed (`…/feed/`) stops short of the
    lookback start, its `?paged=2…` pages until one reaches back (v4.56). On
    the 2026-12-02 23:29Z fire SecurityWeek's and Help Net Security's feeds
    held ten items each, about eight hours, so both probes came back partial
    and the agent was told to read the listing by hand."""
    res = probe_feed(argv)
    if argv[0] != "feed" or "error" in res or not _WP_FEED_RE.search(str(argv[1])):
        return res
    items = list(res.get("items") or [])
    seen = {i.get("link") for i in items}
    for page in range(2, max_pages + 1):
        dates = [d for d in (_parse_date(i.get("published", "")) for i in items) if d is not None]
        if len(items) < 2 or not dates or min(dates) <= since:
            break
        url = str(argv[1])
        more = probe_feed(["feed", f"{url}{'&' if '?' in url else '?'}paged={page}", *argv[2:]])
        new = [i for i in more.get("items") or [] if i.get("link") not in seen]
        if "error" in more or not new:
            break
        items += new
        seen.update(i.get("link") for i in new)
        res["paged"] = page
    res["items"] = items
    return res


TRIAGE_MEMORY_HOURS = 48
_RUN_DIR_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})T(\d{2})(\d{2})Z-intel$")


def _ledger_rows(path: Path) -> list:
    text = path.read_text(encoding="utf-8")
    try:
        doc = cm.parse_yaml_subset(text)
    except Exception:  # noqa: BLE001 — agents write full YAML at times
        try:
            import yaml  # noqa: PLC0415 — optional dependency
            doc = yaml.safe_load(text)
        except Exception:  # noqa: BLE001
            return []
    rows = doc.get("source_ledger") if isinstance(doc, dict) else None
    return [r for r in rows or [] if isinstance(r, dict)]


def euvd_triaged(run_id: str, now: datetime, hours: int = TRIAGE_MEMORY_HOURS,
                 work_root: Path | None = None) -> dict:
    """{EUVD id: run id} for every critical record an earlier intel fire of the
    last `hours` listed in its S1 slice (probe.json `euvd.listed`) where that
    fire's S1 returned and its ledger marks `enisa-euvd` attempted (v4.48).
    Still uncovered means that fire dropped it: on 2026-12-02 the 20:49Z S1
    spent calls establishing that eight such records were dropped before."""
    base = work_root or (ROOT / "work")
    out: dict = {}
    if not base.is_dir():
        return out
    since = now - timedelta(hours=hours)
    for d in sorted(base.iterdir()):
        m = _RUN_DIR_RE.match(d.name)
        if not m or d.name == run_id:
            continue
        when = datetime.strptime(f"{m.group(1)} {m.group(2)}{m.group(3)}", "%Y-%m-%d %H%M").replace(
            tzinfo=timezone.utc)
        if not since <= when < now:
            continue
        findings = d / "findings.S1.yaml"
        if not findings.is_file():
            continue
        if not any(str(r.get("id")) == "enisa-euvd" and r.get("attempted") is True
                   for r in _ledger_rows(findings)):
            continue
        try:
            listed = (json.loads((d / "probe.json").read_text(encoding="utf-8")).get("euvd") or {}).get("listed")
        except (OSError, ValueError):
            continue
        for eid in listed or []:
            out.setdefault(str(eid), d.name)
    return out


_CVE_IN_TEXT_RE = re.compile(r"CVE-\d{4}-\d{4,}", re.I)


def known_cves(now: datetime, hours: int = TRIAGE_MEMORY_HOURS) -> dict:
    """{CVE: ("triaged", run id) | ("seen", "cves_seen")} for the CVEs an
    earlier intel fire of the last `hours` dropped (its run record's
    `borderline-drop:` lines) and every CVE an entry covers (state/cves_seen.json,
    the EUVD window's own fold rule). An EUVD vendor-probe item names its
    advisory's CVEs, and its link, the vendor page, is one no fire triaged by
    URL: on 2026-12-03 the watch listed GoAnywhere's CVE-2026-18543 advisory,
    which the 2026-12-02 20:49Z fire had dropped from the EUVD window (v4.64)."""
    out: dict = {}
    try:
        rows = json.loads((ROOT / "state" / "cves_seen.json").read_text(encoding="utf-8")).get("cves") or []
    except (OSError, ValueError):
        rows = []
    for r in rows:
        if isinstance(r, dict) and r.get("id"):
            out[str(r["id"]).upper()] = ("seen", "cves_seen")
    days = max(1, -(-int(hours) // 24))
    for rid, text in coverage_lookup.recent_drops(now.strftime("%Y-%m-%d"), days):
        for c in _CVE_IN_TEXT_RE.findall(text):
            out.setdefault(c.upper(), ("triaged", rid))
    return out


def triaged_links(run_id: str, now: datetime, hours: int = TRIAGE_MEMORY_HOURS,
                  work_root: Path | None = None) -> dict:
    """{normalised link: run id} for every probe item an earlier intel fire of
    the last `hours` showed its agent (the first MAX_ITEMS unseen items of a
    record in that fire's slice) under a record the agent's source ledger
    marks attempted. Uncited today means that fire dropped it. A fire whose
    agent left no findings file proves nothing and is skipped."""
    base = work_root or (ROOT / "work")
    out: dict = {}
    if not base.is_dir():
        return out
    since = now - timedelta(hours=hours)
    for d in sorted(base.iterdir()):
        m = _RUN_DIR_RE.match(d.name)
        if not m or d.name == run_id:
            continue
        when = datetime.strptime(f"{m.group(1)} {m.group(2)}{m.group(3)}", "%Y-%m-%d %H%M").replace(
            tzinfo=timezone.utc)
        if not since <= when < now:
            continue
        for sl in sorted(d.glob("slice.S*.json")):
            dom = sl.name.split(".")[1]
            findings = d / f"findings.{dom}.yaml"
            if not findings.is_file():
                continue
            attempted = {str(r.get("id")) for r in _ledger_rows(findings) if r.get("attempted") is True}
            try:
                recs = json.loads(sl.read_text(encoding="utf-8"))
            except ValueError:
                continue
            if isinstance(recs, dict):  # older planners wrapped the list
                recs = recs.get("records") or []
            for rec in recs:
                if not isinstance(rec, dict) or str(rec.get("id")) not in attempted:
                    continue
                items = [i for i in ((rec.get("probe") or {}).get("items") or [])
                         if "seen_in" not in i and "triaged_in" not in i]
                # what the slice showed: a re-saved sitemap's row shows BULK_SHOWN,
                # a low-yield press feed its security headlines and three others
                shown = shown_count(rec.get("probe") or {})
                for i in items[:shown]:
                    if i.get("link") and _is_page(_norm_url(i["link"])):
                        out[_norm_url(i["link"])] = d.name
    return out


def probe_cover(run_id: str, now: datetime, hours: int = TRIAGE_MEMORY_HOURS,
                work_root: Path | None = None) -> dict:
    """{source id: [(reach, probed_at, run id)]}: the spans earlier intel fires
    of the last `hours` probed a source over and left nothing unseen in (v4.62).
    A quiet or partial probe saw every in-window item cited or triaged. A new
    probe counts only where the agent its slice went to marks the record
    attempted and it showed every unseen item (MAX_ITEMS). The reach is the
    probe's `reaches_back_to`, else that fire's window start (a source's own
    lookback is never shorter). Undated, failed and stale probes prove nothing.
    On 2026-12-03 a 24 h floor over a 4.5 h gap left Netzwoche and NL Times
    partial, and S2 read Netzwoche's tag listing for hours earlier fires had
    already swept."""
    base = work_root or (ROOT / "work")
    out: dict = {}
    if not base.is_dir():
        return out
    since = now - timedelta(hours=hours)
    for d in sorted(base.iterdir()):
        m = _RUN_DIR_RE.match(d.name)
        if not m or d.name == run_id:
            continue
        try:
            doc = json.loads((d / "probe.json").read_text(encoding="utf-8"))
            at = _parse_date(str(doc.get("now") or ""))
            window = float(doc.get("window_hours") or 0)
        except (OSError, ValueError, TypeError):
            continue
        if at is None or window <= 0 or not since <= at < now:
            continue
        attempted: set = set()
        for sl in d.glob("slice.S*.json"):
            findings = d / f"findings.{sl.name.split('.')[1]}.yaml"
            if findings.is_file():
                attempted |= {str(r.get("id")) for r in _ledger_rows(findings) if r.get("attempted") is True}
        for sid, pr in (doc.get("probes") or {}).items():
            if not isinstance(pr, dict):
                continue
            state = pr.get("state")
            if state == "quiet" and str(pr.get("note") or "").startswith("undated"):
                continue
            if state == "new":
                unseen = [i for i in pr.get("items") or [] if "seen_in" not in i and "triaged_in" not in i]
                if sid not in attempted or len(unseen) > shown_count(pr):
                    continue
            elif state not in ("quiet", "partial"):
                continue
            reach = _parse_date(str(pr.get("reaches_back_to") or "")) or at - timedelta(hours=window)
            out.setdefault(sid, []).append((reach, at, d.name))
    return out


def _covered(since: datetime, until: datetime, spans: list) -> list | None:
    """The fewest run ids whose spans, with this probe's (run id ""), cover
    [since, until], or None where a gap remains (greedy: from each edge, the
    span reaching furthest)."""
    edge, used = since, []
    while edge < until:
        best = max((t for t in spans if t[0] <= edge and t[1] > edge), key=lambda t: t[1], default=None)
        if best is None:
            return None
        edge = best[1]
        if best[2]:
            used.append(best[2])
    return used


def assess(s: dict, lookback_h: int, now: datetime, cited: dict, result: dict,
           triaged: dict | None = None, cover: list | None = None, known: dict | None = None) -> dict:
    if "error" in result:
        return {"state": "failed", "error": result["error"]}
    items = result.get("items") or []
    if not items:
        return {"state": "quiet", "note": "feed read, zero items"}
    for it in items:
        oracle_link(it)
    since = now - timedelta(hours=lookback_h)
    dated, newest = [], None
    for it in items:
        ts = _parse_date(it.get("published", ""))
        if ts is not None:
            newest = ts if newest is None or ts > newest else newest
        dated.append((ts, it))
    if newest is None:
        # A feed with no dates still lists newest first: what sits above the
        # first item an earlier fire cited or triaged is what it has not seen,
        # and a feed whose newest item it saw is quiet (Europol's newsroom
        # feed carries no dates and was handed to S2 on every fire).
        rows = []
        for _, it in dated:
            row = {"title": (it.get("title") or "")[:200], "link": it.get("link")}
            key = _norm_url(it.get("link") or "")
            if cited.get(key):
                row["seen_in"] = cited[key]
            elif (triaged or {}).get(key):
                row["triaged_in"] = triaged[key]
            rows.append(row)
            if "seen_in" in row or "triaged_in" in row:
                break
        if len(rows) == 1 and ("seen_in" in rows[0] or "triaged_in" in rows[0]):
            return {"state": "quiet", "note": "undated feed: its newest item was cited or triaged by an earlier fire"}
        return {"state": "undated", "items": rows[:8]}
    oldest = min((ts for ts, _ in dated if ts is not None), default=None)
    # A feed whose oldest item is still inside the lookback cannot show what
    # the source published before it: never quiet, and the agent is told
    # where the feed stops (v4.40).
    short = (oldest.strftime("%Y-%m-%dT%H:%MZ")
             if oldest is not None and oldest > since and len(items) >= 2 else None)
    if short and result.get("total_in_sitemap") is not None and int(result["total_in_sitemap"]) <= len(items):
        short = None  # the sitemap listed every page it holds: nothing lies beyond it
    if short and result.get("complete_since"):
        # a recipe that read its whole span (BSI's feed plus the API backfill,
        # which keeps only new, critical and unpatched advisories; EUVD's vendor
        # query by day): an oldest item later than the lookback start is the
        # source's quiet stretch, not a short feed (the 170 h audit sweep told
        # G1 to re-read BSI's listing, v4.64)
        done = _parse_date(str(result["complete_since"]))
        if done is not None and done <= since:
            short = None
    swept = None
    if short and cover:
        # Earlier fires' probes of this source swept the hours before the
        # feed's reach (v4.62): the lookback is covered, nothing to page.
        swept = _covered(since, now, list(cover) + [(oldest, now, "")])
        if swept is not None:
            short = None
    fresh = []
    for ts, it in dated:
        if ts is None:
            continue
        if (_DATE_ONLY_RE.match(str(it.get("published") or "").strip())
                or (ts.hour, ts.minute, ts.second) == (0, 0, 0)):
            # A day with no time (the federal newsd feed) or a midnight stamp
            # (Sophos stamps every post 00:00:00 GMT) is in the window when any
            # part of that day is: read as midnight it fell before a window that
            # starts later the same day, and a feed whose newest items all carry
            # that date was swept as quiet.
            if not since.date() <= ts.date() <= (now + timedelta(hours=12)).date():
                continue
            published = ts.strftime("%Y-%m-%d")
        elif ts < since or ts > now + timedelta(hours=12):
            continue
        else:
            published = ts.strftime("%Y-%m-%dT%H:%MZ")
        row = {"title": " ".join((it.get("title") or "").split())[:200],
               "link": it.get("link"), "published": published,
               **({"feed_link": it["feed_link"]} if it.get("feed_link") else {})}
        key = _norm_url(it.get("link") or "")
        hit = cited.get(key)
        cves = [str(c).upper() for c in it.get("cves") or []]
        if hit:
            row["seen_in"] = hit
        elif (triaged or {}).get(key):
            row["triaged_in"] = triaged[key]
        elif cves and known and not it.get("exploited") and all(c in known for c in cves):
            # an EUVD vendor advisory whose every CVE is covered or was dropped
            # by a recent fire; an exploited listing always stays unseen
            drops = [known[c][1] for c in cves if known[c][0] == "triaged"]
            if drops:
                row["triaged_in"] = max(drops)
            else:
                row["seen_in"] = "cves_seen"
        fresh.append(row)
    unseen = [r for r in fresh if "seen_in" not in r and "triaged_in" not in r]
    if unseen:
        out = {"state": "new", "items": fresh, "via": result.get("method")}
        if short:
            out["reaches_back_to"] = short
        return out
    if short:
        return {"state": "partial", "items": fresh, "reaches_back_to": short,
                "note": f"every item the feed holds is cited or triaged, but it reaches back only to {short}"}
    # the record's own limit, as source_health.py reads it: a publisher of a
    # post a month or a few a year (dfirreport 120 d, exodus-intelligence
    # 260 d) is quiet, not stale, and its row filled the run record's
    # `probe.failed` every fire (2026-12-07)
    if (now - newest).days > int(s.get("max_staleness_days") or STALE_FEED_DAYS) and not fresh:
        return {"state": "stale-feed", "newest": newest.strftime("%Y-%m-%d")}
    note = (f"{len(fresh)} in-window item(s), all already cited or triaged by an earlier fire" if fresh
            else f"newest item {newest.strftime('%Y-%m-%d')}")
    if swept:
        note += (f". The feed reaches back only to {oldest.strftime('%Y-%m-%dT%H:%MZ')}, and the probes of "
                 f"{', '.join(sorted(set(swept)))} swept the lookback before it")
    return {"state": "quiet", "note": note, "items": fresh} if fresh else {"state": "quiet", "note": note}


BULK_REWRITE_MIN = 8
BULK_UNKNOWN_MIN = 30   # one-day pages that read as a re-save with no other evidence (v4.122)
BULK_SHOWN = 3
_URL_YEAR_RE = re.compile(r"(?<![0-9])(20[0-9]{2})(?![0-9])")


def _older_year(link: str, day: str) -> bool:
    """Whether a page's URL path names a year before its lastmod's."""
    path = re.sub(r"^https?://[^/]+", "", link)
    years = [int(y) for y in _URL_YEAR_RE.findall(path)]
    return bool(years) and day[:4].isdigit() and max(years) < int(day[:4])
FEED_GAP_RE = re.compile(
    r"feed (?:misses|omits|lacks|skips|under-?collects|does not carry|doesn't carry|carries only|covers only|only carries|is incomplete)"
    r"|(?:not in|missing from|absent from) (?:the|its) feed", re.I)
PRESS_QUIET_MIN = 15   # unseen general-press headlines with no security word: quiet (v4.65)
PRESS_OTHERS_SHOWN = 3  # headlines without a security word a low-yield press feed still shows


def shown_count(pr: dict) -> int:
    """How many unseen items the slice shows for a probe row: what the triage
    memory marks and the probe cover counts must be the same number."""
    if pr.get("shown"):
        return int(pr["shown"])
    return BULK_SHOWN if pr.get("bulk_rewrite") else MAX_ITEMS


def bulk_rewrite(row: dict, listed: set | None = None) -> dict:
    """A sitemap whose unseen in-window lastmods mostly fall on one day was
    re-saved site-wide, not written anew (2026-12-02: KELA's sitemap gave 60
    "new" pages with 2022 slugs, pwn.ai nine re-saved posts). The row stays in
    the slice with a note to take dates from the listing page, and the slice
    shows only a few slugs.

    `listed` holds the pages an earlier fire's probe of the same sitemap
    already listed: in a re-save they are old posts, not new ones (KELA
    re-saves daily, and 18:23Z, 20:49Z and 23:29Z on 2026-12-02 each handed
    its 48 to 56 pages to an agent). They leave the row, and a row with
    nothing else unseen is quiet. Outside a re-save a relisted page stays: a
    single advisory's new lastmod can be a revision worth reading."""
    unseen = [i for i in row.get("items") or [] if "seen_in" not in i and "triaged_in" not in i]
    if len(unseen) < BULK_REWRITE_MIN:
        return row
    days: dict[str, int] = {}
    for i in unseen:
        d = str(i.get("published") or "")[:10]
        days[d] = days.get(d, 0) + 1
    day, n = max(days.items(), key=lambda kv: kv[1])
    if n < BULK_REWRITE_MIN:
        return row
    known = listed or set()
    relisted = [i for i in unseen if _norm_url(i.get("link") or "") in known
                or _url_key(i.get("link") or "") in known]
    # v4.122: eight pages on one day is also a busy newsroom (the 2026-12-10
    # fire's slice called The Record's news posts a re-save). A re-save needs
    # evidence: half the day's pages listed by an earlier fire, half carrying
    # an older year in their URL (KELA's 2022 slugs), or, with neither memory
    # nor years to go by, more pages than a newsroom writes in a day.
    same = [i for i in unseen if str(i.get("published") or "")[:10] == day]
    listed_same = sum(1 for i in same if i in relisted)
    older = sum(1 for i in same if _older_year(i.get("link") or "", day))
    if not (listed_same * 2 >= len(same) or older * 2 >= len(same) or (not known and n >= BULK_UNKNOWN_MIN)):
        return row
    if relisted:
        drop = {id(i) for i in relisted}
        items = [i for i in row.get("items") or [] if id(i) not in drop]
        left = [i for i in items if "seen_in" not in i and "triaged_in" not in i]
        if not left:
            return {"feed": row.get("feed"), "via": row.get("via"), "state": "quiet",
                    "bulk_rewrite": {"date": day, "count": n, "relisted": len(relisted)},
                    "note": (f"{n} pages carry the lastmod {day}, a site-wide re-save, and an earlier "
                             "fire's probe listed every one of them")}
        row = {**row, "items": items}
        unseen = left
    return {**row, "bulk_rewrite": {"date": day, "count": n, **({"relisted": len(relisted)} if relisted else {})},
            "note": (f"{n} pages carry the lastmod {day}, a site-wide re-save rather than {n} new posts"
                     + (f" ({len(relisted)} listed by an earlier fire's probe and left out)" if relisted else "")
                     + ": take each post's date from the listing page before triaging")}


def mark_relisted(row: dict, listed: set | None = None) -> dict:
    """A lastmod sitemap's unseen page that an earlier fire's probe already
    listed is an old page whose lastmod moved, a revision or a re-save, not a
    new post (2026-12-07 03:55Z: air-security's five "new" pages all carried
    one lastmod and every one sat in the 2026-12-06 fires' known sets, and one
    of gambit's two was an old post). Each such item is marked and goes after
    the new pages. Where every unseen page is one and two or more share one
    lastmod, the sitemap was re-saved and the row is quiet. A single moved page
    stays, since an advisory's revision can matter."""
    if row.get("bulk_rewrite") or not listed:
        return row
    items = row.get("items") or []
    unseen = [i for i in items if "seen_in" not in i and "triaged_in" not in i]
    again = [i for i in unseen if _norm_url(i.get("link") or "") in listed
             or _url_key(i.get("link") or "") in listed]
    if not again:
        return row
    for i in again:
        i["relisted"] = True
    stamps = {str(i.get("published") or "")[:16] for i in again}
    if len(again) == len(unseen) and len(again) >= 2 and len(stamps) == 1:
        return {"feed": row.get("feed"), "via": row.get("via"), "state": "quiet",
                "relisted": len(again),
                "note": (f"its {len(again)} unseen pages all carry the lastmod {stamps.pop()} and an earlier "
                         "fire's probe listed every one of them: a re-save, not new posts")}
    ordered = [i for i in items if not i.get("relisted")] + [i for i in items if i.get("relisted")]
    row = {**row, "items": ordered}
    if len(again) == len(unseen):
        row["note"] = ((row["note"] + " · ") if row.get("note") else "") + (
            "an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision "
            "or a re-save, so open one only where a revision would matter")
    return row


# v4.64: words a security story's headline carries in the constituency's
# press languages. It only orders a busy feed's items (security_first), so a
# false hit costs one shown slot and a miss leaves an item where it was.
_SECURITY_TITLE_RE = re.compile(
    r"cyber|hack|ransom|malware|trojan|phish|spyware|botnet|ddos|darknet|dark ?web|deepfake|"
    r"exploit|zero.?day|vulnerab|sicherheitsl[üu]cke|schwachstelle|faille|vulnérab|vulnerabilit|"
    r"angriff|attacke|attaque|attacco|attaccat|aanval|erpress|l[öo]segeld|rançon|riscatto|gijzel|"
    r"spionage|espionn|spionaggio|datenleck|datendiebstahl|datenabfluss|datenschutz|leak|fuite|"
    r"datalek|\bbreach|data protection|protection des donn[ée]es|protezione dei dati|gegevensbescherming|"
    r"donn[ée]es (?:vol|personn|client)|dati (?:rubat|personal|dei clienti)|rubat[ie] (?:i )?dati|kundendaten|"
    r"compromi|kompromitt|vertraulich|confidenti|riservat|sabot|"
    r"\bpirat|informati(?:k|que|ca)|it-(?:ausfall|st[öo]rung|panne|sicherheit|system)|systemausfall|"
    r"panne informatique|passw|zugangsdaten|mot de passe|password|informationssicherheit|meldepflicht|"
    r"ncsc|bacs|\bcert\b|\bkev\b|\bcve-",
    re.I)


# v4.68: in general press (content_scope general-news) a bare attack word is
# almost always violence or war: 20min's two "security" headlines on
# 2026-12-06 were a knife attack and a subway assault, and tagesschau, SRF and
# VRT matched on strikes in Ukraine. Such a feed decides quiet on the
# vocabulary without the bare words (Cyberangriff, Hackerangriff, attaque
# informatique and an attack on IT systems still match), and leads with what
# that vocabulary matches. Every other feed keeps the broad one.
_BARE_ATTACK = "angriff|attacke|attaque|attacco|attaccat|aanval|"
assert _BARE_ATTACK in _SECURITY_TITLE_RE.pattern
_PRESS_TITLE_RE = re.compile(
    _SECURITY_TITLE_RE.pattern.replace(_BARE_ATTACK, "")
    + r"|(?:angriff|attacke)n? auf (?:die |das |den |ihre |seine )?(?:it\b|it-|server|system|netzwerk|"
      r"rechenzentr|website|webseite|daten)",
    re.I)


# feeds whose every item is security material by construction (advisories,
# CERT notices, research): a headline vocabulary would only reorder them
_ALL_SECURITY_CATEGORIES = {"vulns", "vendor-psirt", "research", "active-breaking", "discovery"}


ORACLE_ADVISORY_RE = re.compile(r"^https://www\.oracle\.com/security-alerts/c(?:s)?pu[a-z]{3}\d{4}\.html$")
_ORACLE_TITLE_RE = re.compile(r"\b(January|February|March|April|May|June|July|August|September|October|"
                              r"November|December)\s+(20\d\d)\b")


def oracle_link(item: dict) -> None:
    """Point an Oracle advisory item at the month its title names. On
    2026-12-15 Oracle's security feed listed "Oracle Critical Security Patch
    Update Advisory - December 2026" with the November advisory's link
    (cspunov2026.html): an entry cites that page, so the item read as already
    cited, the source as quiet, and the December advisory never reached the
    slice with its `oracle triage` pointer (S1 found it through Tenable)."""
    link, title = str(item.get("link") or ""), str(item.get("title") or "")
    m = _ORACLE_TITLE_RE.search(title)
    if not m or not ORACLE_ADVISORY_RE.match(link):
        return
    prefix = "cspu" if re.search(r"security patch update", title, re.I) else "cpu"
    want = f"https://www.oracle.com/security-alerts/{prefix}{m.group(1)[:3].lower()}{m.group(2)}.html"
    if want != link:
        item["feed_link"], item["link"] = link, want


def _release_tag(month: str) -> str:
    """`2026-12` as Microsoft's release tag `2026-Dec`, or the placeholder."""
    try:
        return datetime.strptime(month, "%Y-%m").strftime("%Y-%b")
    except ValueError:
        return "<YYYY-Mon>"


def security_first(row: dict, shown: int | None = None, categories=(), general_news: bool = False) -> dict:
    """A feed with more unseen in-window items than the slice shows puts the
    ones whose title carries a security word first, each group newest first
    (v4.64). General-press feeds (srf-news, tagesschau, vrt-nws, the RTS
    regions, blick-ch) held 16 to 40 in-window headlines a fire while the
    slice showed the newest twelve, so a security story further down reached
    an agent only by another route (SRF's report on BACS's ten confirmed
    AI-agent attacks sat at place 22 of 25 on 2026-12-02 11:35Z, and the fire
    found it through its news search). A security feed whose titles
    nearly all match keeps its order. The triage memory reads the same first
    `shown` items, so what a fire never showed stays unseen for the next.
    Advisory, CERT and research feeds (`categories`) keep their order."""
    if row.get("bulk_rewrite") or _ALL_SECURITY_CATEGORIES & set(categories or ()):
        return row
    shown = shown or MAX_ITEMS
    items = row.get("items") or []
    unseen = [i for i in items if "seen_in" not in i and "triaged_in" not in i]
    hits = [i for i in unseen if _SECURITY_TITLE_RE.search(str(i.get("title") or ""))]
    # the quiet and trim rules are for the press only: an authority's feed
    # (news-admin-ch carries BACS releases and the Federal Council's ordinances)
    # keeps every headline, since a policy step can carry no security word
    press = "news" in (categories or ()) and not {"gov", "sanctions"} & set(categories or ())
    if press and general_news:
        hits = [i for i in unseen if _PRESS_TITLE_RE.search(str(i.get("title") or ""))]
    if press and not hits and len(unseen) >= PRESS_QUIET_MIN and row.get("state") == "new":
        # v4.65: general press with nothing security-related in the window.
        # A security outlet never runs 15 unseen headlines without one word
        # of the vocabulary, and the planner's press sweep (slice.S4.md)
        # searches the home country's press by article text, not by title.
        # The 2026-12-04 S2 read blick-ch, nl-times and the RTS regions line
        # by line for nothing.
        return {**row, "state": "quiet", "quiet_press": len(unseen),
                "note": f"none of its {len(unseen)} unseen in-window headlines carries a security word "
                        "(general press, the press sweep in slice.S4.md covers incident coverage)"}
    low_yield = press and len(hits) * 4 < len(unseen)
    # 2026-12-06: general press trims under the slice cap too, and with no security
    # headline at all. The 2026-12-06 S2 slice carried 10 nl-times and 8
    # swissinfo headlines (football, politics) because each feed held fewer
    # unseen items than the cap, and polizeiticker-ch's 13 blotter lines
    # (a tunnel fire, accidents) because it was not classed as press.
    trim_general = low_yield and general_news and len(unseen) > len(hits) + PRESS_OTHERS_SHOWN
    if (len(unseen) <= shown or not hits) and not trim_general:
        return row
    lead = {id(i) for i in hits}
    out = row if unseen[:len(hits)] == hits else {
        **row, "items": hits + [i for i in items if id(i) not in lead], "security_first": len(hits)}
    if low_yield:
        # a low-yield press feed: its security headlines and three others, the
        # rest one `--items` call away (srf-news, tagesschau and vrt-nws
        # showed 9 to 11 unrelated headlines each on 2026-12-04)
        out = {**out, "shown": min(shown, len(hits) + PRESS_OTHERS_SHOWN)}
    return out


UNDATED_SITEMAP_VIA = "pages new to a sitemap without dates"


def undated_sitemap(result: dict, listed: set, cited: dict, triaged: dict | None = None) -> dict:
    """A sitemap with no lastmod (bacs.admin.ch, the national NCSC's own site,
    hunt.io, Synacktiv) still shows what was added: a page no earlier fire's
    read of the same sitemap held (`listed`, the last LISTED_MEMORY_HOURS) is
    new (v4.63). A first read records the pages and lists nothing, so the
    record stays a rotation candidate that fire."""
    items = result.get("items") or []
    total = int(result.get("total_in_sitemap") or len(items))
    cap = (f". The sitemap holds {total} pages and the probe read {len(items)}: raise the count "
           "in the record's health_cmd" if total > len(items) else "")
    if not listed:
        return {"state": "baseline", "via": UNDATED_SITEMAP_VIA,
                "note": (f"first read of a sitemap without dates: its {len(items)} pages are recorded, "
                         "and the next fire's probe lists the pages added since" + cap)}
    rows = []
    for it in items:
        link = it.get("link") or ""
        key = _norm_url(link)
        if key in listed or _url_key(link) in listed:
            continue
        row = {"title": " ".join((it.get("title") or "").split())[:200], "link": link}
        if cited.get(key):
            row["seen_in"] = cited[key]
        elif (triaged or {}).get(key):
            row["triaged_in"] = triaged[key]
        rows.append(row)
    unseen = [r for r in rows if "seen_in" not in r and "triaged_in" not in r]
    if not unseen:
        return {"state": "quiet", "via": UNDATED_SITEMAP_VIA,
                "note": "sitemap without dates: no page added since an earlier fire's read" + cap,
                **({"items": rows} if rows else {})}
    return {"state": "new", "via": UNDATED_SITEMAP_VIA, "items": rows,
            "note": ("pages added since an earlier fire read this sitemap, which carries no dates: "
                     "titles are URL slugs, so take each page's date from the page" + cap)}


LISTED_MEMORY_HOURS = 7 * 24


def listed_links(run_id: str, now: datetime, hours: int = LISTED_MEMORY_HOURS,
                 work_root: Path | None = None) -> dict:
    """{source id: {normalised link}} for every item an earlier intel fire's
    probe of the last `hours` listed under that source, whatever its state."""
    base = work_root or (ROOT / "work")
    out: dict = {}
    if not base.is_dir():
        return out
    # a pause does not count: after ten quiet days the last fires' reads are
    # still what an undated sitemap is compared with
    since = now - timedelta(days=cadence.stretch_days(hours / 24, now, root=base.parent))
    for d in sorted(base.iterdir()):
        m = _RUN_DIR_RE.match(d.name)
        if not m or d.name == run_id or not (d / "probe.json").is_file():
            continue
        when = datetime.strptime(f"{m.group(1)} {m.group(2)}{m.group(3)}", "%Y-%m-%d %H%M").replace(
            tzinfo=timezone.utc)
        if not since <= when < now:
            continue
        try:
            doc = json.loads((d / "probe.json").read_text(encoding="utf-8"))
        except ValueError:
            continue
        for sid, row in (doc.get("probes") or {}).items():
            for i in (row or {}).get("items") or []:
                if i.get("link"):
                    out.setdefault(sid, set()).add(_norm_url(i["link"]))
        # v4.62: every page of a sitemap that fire read, in or out of its
        # window: KELA re-saves most of its 229 posts within a day, so the
        # in-window items alone left 56 old posts "new" on 2026-12-03.
        try:
            known = unpack_known(json.loads((d / "sitemap-known.json").read_text(encoding="utf-8")))
        except (OSError, ValueError):
            known = {}
        for sid, keys in known.items():
            out.setdefault(sid, set()).update(keys)
    return out


_HEALTH: dict | None = None


def _health_verdict(sid: str) -> str:
    """The source's last content verdict from state/source_health.json, where
    it changes how the agent reads the record (`webfetch-only`: the container
    is walled out, so `WebFetch` is the reader, v4.87)."""
    global _HEALTH
    if _HEALTH is None:
        try:
            _HEALTH = json.loads((ROOT / "state" / "source_health.json").read_text(encoding="utf-8")).get("latest") or {}
        except (OSError, ValueError):
            _HEALTH = {}
    row = _HEALTH.get(sid) if isinstance(_HEALTH, dict) else None
    return str((row or {}).get("content_verdict") or "") if isinstance(row, dict) else ""


def slice_record(s: dict, lookback: int) -> dict:
    notes = str(s.get("notes") or "")
    rec = {k: s.get(k) for k in ("id", "publisher", "url", "rss_url", "tier", "status",
                                  "fetch_method", "reliability", "language", "category")}
    rec["lookback_hours"] = lookback
    if _health_verdict(str(s.get("id") or "")) == "webfetch-only":
        rec["health"] = "webfetch-only"
    if s.get("health_cmd"):
        rec["recipe"] = " ".join(str(a) for a in s["health_cmd"])
    rec["notes_tail"] = notes[-NOTES_TAIL:]
    return rec


CATCH_UP_HOURS = 26   # a window over a day plus PD-7's two hours: the gap was longer than a day


def sweep_window(run_id: str, now: datetime, window_hours: int, key: str) -> int:
    """The hours a planner sweep (`press`, `threat_watch`, `euvd`) covers: the
    fire's window, or back to the last fire whose own sweep of it read without
    an error. The 2026-12-10 fire, 72 h after the last, met 503 on three press
    queries and on the whole threat watch, and the next fire asked for one day."""
    if not str(run_id).endswith("-intel"):
        return window_hours

    def ok(d: Path) -> bool:
        try:
            block = json.loads((d / "probe.json").read_text(encoding="utf-8")).get(key)
        except (OSError, ValueError):
            return False
        return bool(block) and not (block.get("error") or block.get("errors"))
    last = cadence.last_good(run_id, now, ok, root=ROOT)
    return window_hours if last is None else max(window_hours, cadence.window(now, last)["window_hours"])


def press_errors(press: dict) -> dict:
    """The press sweep's failed queries, the neighbour countries' included:
    one window owes both to the next fire."""
    near = press.get("neighbours") or {}
    return {**(press.get("errors") or {}), **(near.get("errors") or {}), **({"neighbours": near["error"]} if near.get("error") else {})}


def take_rotation(ranked: list, size: int, recent: set, catch_up_window: float = 0) -> tuple:
    """(taken, excluded_recent) from a domain's rotation candidates, oldest
    sweep first. The candidates are the records the probe could not read
    (no probe, failed, stale, an undated sitemap's first read), and each is
    read over its own lookback, so one left out waits for a later fire
    without losing what it published. S3 passes its window: when the gap was
    longer than a day (a window over CATCH_UP_HOURS) every one is taken
    (v4.119). A research post of the gap otherwise waited for rotation, and
    the hand sweep of ten research blogs' listing pages that v3.21 added for
    it after a 62 h outage is the probe's work since every one has a feed."""
    if catch_up_window > CATCH_UP_HOURS:
        return list(ranked), []
    taken, excluded = [], []
    for sid in ranked:
        if len(taken) >= size:
            break
        if sid in recent and len(ranked) - len(excluded) > size:
            excluded.append(sid)
            continue
        taken.append(sid)
    return taken, excluded


def _probe_recipe(rec: dict) -> str:
    """The recipe a probe row ran, without the `--feed` the slice line adds."""
    feed = str((rec.get("probe") or {}).get("feed") or "").strip()
    return feed[:-len(" --feed")].rstrip() if feed.endswith(" --feed") else feed


def failed_sweeps(domain: str, run_id: str, *, threats=None, press=None, watch=None, suppliers=None) -> str:
    """A line for each planner sweep of the domain's slice that raised (v4.122:
    the 2026-12-10 S3 never learnt its threat-name watch had failed on a 503,
    and an absent block reads as a quiet window)."""
    out = []
    for dom, doc, title, todo in (
            ("S3", threats, "Active-threat press watch",
             "run `news-search` yourself for the window's most-carried threat names (the coverage brief)"),
            ("S4", suppliers, "Supplier press watch",
             "run `news-search` yourself for the suppliers your slice's tasks name, OR-joined beside incident words"),
            ("S4", press, "Home-country press sweep",
             "run the home country's incident `news-search` yourself, one OR-joined query per language"),
            ("S1", watch, "Revision watch",
             f"run `python3 tools/revision_watch.py check {run_id} --now <STARTED> --dry-run` yourself")):
        if domain == dom and isinstance(doc, dict) and doc.get("error"):
            out.append(f"## {title}: not read\nThe planner's run failed ({doc['error']}), which says nothing "
                       f"about the window: {todo}.\n")
    return "\n".join(out)


def watch_state(doc: dict) -> dict | None:
    """What probe.json keeps of a headline watch: the next fire reads the names."""
    if not doc or doc.get("error"):
        return {"error": doc["error"], "names": doc.get("names")} if doc else None
    return {"names": doc.get("names"), "unsearched": doc.get("unsearched") or [], "why": doc.get("why"),
            "items": len(doc.get("items") or []), "hidden_seen": doc.get("hidden_seen", 0), "older": doc.get("older", 0),
            "off_topic": doc.get("off_topic", 0)}


def build(run_id: str, window_hours: int, now: datetime, size: int, workers: int,
          probe: bool, exclude_recent: bool, revisions: bool = True) -> dict:
    srcs = (json.loads((ROOT / "sources" / "sources.json").read_text(encoding="utf-8"))
            .get("sources") or [])
    runs = [r for r in cm.collect_runs() if r.get("run_id") != run_id]
    rotation = {r["id"]: r for r in run_summary._rotation(srcs, runs, now)}
    recent = set(run_summary._recent_attempts(runs, 2)["ids"]) if exclude_recent else set()
    pool = [s for s in srcs if s.get("id") and s.get("status") in ("active", "candidate")]
    lookback = run_summary.lookbacks(srcs, runs, now, window_hours)

    probes: dict = {}
    watch: dict = {}
    watcher = euvd_job = None
    euvd: dict = {}
    press_job = watch_job = neighbour_job = supplier_job = None
    press: dict = {}
    threats: dict = {}
    suppliers: dict = {}
    # the threat model this fire reads and collects against: the landscape
    # rebuilt from the store, the records as they stand
    records: list = []
    questions: list = []
    try:
        records = threat_model.records()
        questions = threat_model.fire_tasks(run_id, records)
        tmap = threat_model.current(now)
        threat_model.write_digest(run_id, tmap, records)
        model_state = {"as_of": tmap["as_of"], "digest": f"work/{run_id}/threat-model.md", "records": len(records)}
    except Exception as exc:  # noqa: BLE001 (the sweep never fails on the model)
        tmap, model_state = None, {"error": f"{type(exc).__name__}: {exc}"[:200]}
    if probe:
        # v4.46: the window's critical EUVD records, read once for S1.
        eex = ThreadPoolExecutor(max_workers=4)
        euvd_job = eex.submit(euvd_window, now, sweep_window(run_id, now, window_hours, "euvd"))
        press_hours = sweep_window(run_id, now, window_hours, "press")
        press_job = eex.submit(press_sweep, run_id, now, press_hours)
        neighbour_job = eex.submit(neighbour_sweep, run_id, now, press_hours)
        if tmap:
            watch_job = eex.submit(threat_watch, run_id, now, sweep_window(run_id, now, window_hours, "threat_watch"),
                                   names=threat_watch_names(run_id, now, tmap=tmap, records=records))
        else:
            threats = {"names": [], "error": f"threat model not built ({model_state['error']})"}
        ours = supplier_watch_names(run_id)
        if ours:
            supplier_job = eex.submit(threat_watch, run_id, now, sweep_window(run_id, now, window_hours, "supplier_watch"), names=ours)
        eex.shutdown(wait=False)
    if probe and revisions:
        # v4.40: the cited advisories are re-read alongside the feed probes.
        rex = ThreadPoolExecutor(max_workers=1)
        watcher = rex.submit(revision_watch.check, run_id, now)
        rex.shutdown(wait=False)
    if probe:
        cited = cited_urls()
        # v4.64: the memory spans the window at least. The audit sweeps 170 h,
        # and with 48 h of memory the week's fires' triaged items reached its
        # G agents as unseen again (663 in slice.S2.md on 2026-12-03).
        mem = max(TRIAGE_MEMORY_HOURS, int(window_hours))
        triaged = triaged_links(run_id, now, mem)
        listed = listed_links(run_id, now)
        cover = probe_cover(run_id, now, mem)
        cve_memory = known_cves(now, mem)
        known: dict = {}
        targets = [(s, _span_argv(_probe_argv(s), lookback[s["id"]])) for s in pool if _probe_argv(s)]
        with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
            results = list(ex.map(lambda t: probe_deep(t[1], now - timedelta(hours=lookback[t[0]["id"]])),
                                  targets))
        for (s, argv), res in zip(targets, results):
            argv, res = listing_fallback(s, argv, res, now - timedelta(hours=lookback[s["id"]]))
            feed = argv[1] if argv[0] in ("feed", "sitemap") else " ".join(argv[:-1])
            if (argv[0] == "sitemap" and not res.get("error") and res.get("items")
                    and not any(i.get("published") for i in res["items"])):
                row = {"feed": feed, **undated_sitemap(res, listed.get(s["id"]) or set(), cited, triaged)}
                if res.get("fallback"):
                    row["note"] = f"{res['fallback']}, read through the listing page" + (
                        f" · {row['note']}" if row.get("note") else "")
                known[s["id"]] = sorted({_url_key(i["link"]) for i in res["items"] if i.get("link")})
                probes[s["id"]] = row
                continue
            row = {"feed": feed, **assess(s, lookback[s["id"]], now, cited, res, triaged, cover.get(s["id"]), cve_memory)}
            if res.get("fallback"):
                row["note"] = f"{res['fallback']}, read through the listing page" + (
                    f" · {row['note']}" if row.get("note") else "")
            if argv[0] == "sitemap":
                if not res.get("error") and res.get("dated_by") != "news:publication_date":
                    # a lastmod sitemap only: a news sitemap's dates are publication dates
                    known[s["id"]] = sorted({_url_key(i["link"]) for i in res.get("items") or []
                                             if i.get("link")})
                row["via"] = ("news sitemap (publication dates)" if res.get("dated_by") == "news:publication_date"
                              else "sitemap lastmod (slug titles)")
                if res.get("dated_by") != "news:publication_date":
                    # a news sitemap's dates are publication dates: nine on one
                    # day are nine articles, not a re-save (csa-labs, 2026-12-04)
                    row = mark_relisted(bulk_rewrite(row, listed.get(s["id"])), listed.get(s["id"]))
            probes[s["id"]] = security_first(row, categories=s.get("category") or (),
                                             general_news=s.get("content_scope") == "general-news")
    if euvd_job is not None:
        try:
            euvd = euvd_job.result()
        except Exception as exc:  # noqa: BLE001 — the sweep never fails on EUVD
            euvd = {"error": f"{type(exc).__name__}: {exc}"[:200]}
    if press_job is not None:
        try:
            press = press_job.result() or {}
        except Exception as exc:  # noqa: BLE001 (the sweep never fails on the press)
            press = {"error": f"{type(exc).__name__}: {exc}"[:200]}
    if neighbour_job is not None and not press.get("error"):
        try:
            neighbours = neighbour_job.result() or {}
        except Exception as exc:  # noqa: BLE001 (the sweep never fails on the press)
            neighbours = {"error": f"{type(exc).__name__}: {exc}"[:200]}
        if neighbours.get("items") and press.get("items"):
            # a headline the home-country sweep already lists is one line
            both = {str(i.get("title") or "").lower() for i in press["items"]}
            neighbours["items"] = [i for i in neighbours["items"] if i["title"].lower() not in both]
        if neighbours:
            press["neighbours"] = neighbours
    if watch_job is not None:
        try:
            threats = watch_job.result() or {}
        except Exception as exc:  # noqa: BLE001 (the sweep never fails on the watch)
            threats = {"error": f"{type(exc).__name__}: {exc}"[:200]}
    if supplier_job is not None:
        try:
            suppliers = supplier_job.result() or {}
        except Exception as exc:  # noqa: BLE001 (the sweep never fails on the watch)
            suppliers = {"error": f"{type(exc).__name__}: {exc}"[:200]}
    if threats.get("items") and press.get("items"):
        # a headline the home-country sweep already lists is one line
        both = {str(i.get("title") or "").lower() for i in press["items"]}
        threats["items"] = [i for i in threats["items"] if i["title"].lower() not in both]
    if suppliers.get("items"):
        # the organization's own supplier leads: its line stays here and goes elsewhere
        both = {str(i.get("title") or "").lower() for i in suppliers["items"]}
        for other in (press, press.get("neighbours") or {}, threats):
            if other.get("items"):
                other["items"] = [i for i in other["items"] if str(i.get("title") or "").lower() not in both]
    if watcher is not None:
        try:
            watch = watcher.result()
        except Exception as exc:  # noqa: BLE001 — the sweep never fails on the watch
            watch = {"run_id": run_id, "error": f"{type(exc).__name__}: {exc}"[:200]}

    plan = {d: {"essential": [], "new": [], "rotation": [], "quiet": [], "excluded_recent": []}
            for d in DOMAINS}
    rot_candidates = {d: [] for d in DOMAINS}
    for s in pool:
        d = domain_of(s.get("category"))
        pr = probes.get(s["id"])
        state = pr["state"] if pr else "unprobed"
        if s.get("tier") == "essential":
            plan[d]["essential"].append(s["id"])
        elif state in ("new", "undated", "partial"):
            plan[d]["new"].append(s["id"])
        elif state == "quiet":
            plan[d]["quiet"].append(s["id"])
        else:
            rot_candidates[d].append(s)
    for d in DOMAINS:
        ranked = sorted(rot_candidates[d], key=lambda s: (
            (rotation.get(s["id"]) or {}).get("rotation_key") or "0000-00-00", s["id"]))
        # tried less than a day's rest ago: it waits, so more fires a day do
        # not mean more rotation reads
        rested = [s["id"] for s in ranked if (rotation.get(s["id"]) or {}).get("due") is False]
        plan[d]["rested"] = rested
        plan[d]["rotation"], plan[d]["excluded_recent"] = take_rotation(
            [s["id"] for s in ranked if s["id"] not in rested], size, recent, window_hours if d == "S3" else 0)

    euvd_memory = euvd_triaged(run_id, now) if euvd and not euvd.get("error") else {}
    seen_cves = _seen_cves() if euvd and not euvd.get("error") else {}
    euvd_listed = [r["id"] for r in euvd.get("critical") or []
                   if r.get("id") and not any(c in seen_cves for c in r.get("cves") or [])]
    by_id = {s["id"]: s for s in pool}
    out_dir = ROOT / "work" / run_id
    out_dir.mkdir(parents=True, exist_ok=True)
    # v4.69: each unseen probe item that names a covered story carries the
    # term and the entry (coverage_lookup.title_matcher), so the agent skips
    # a coverage check on a story the brief already carries
    # (v4.72: the press sweep's headlines too, where a follow-up on a covered
    # incident otherwise reads like a new one)
    press_items = (press or {}).get("items") or [] if isinstance(press, dict) else []
    watched = list(threats.get("items") or []) + list(suppliers.get("items") or [])
    shown = press_items + watched
    if isinstance(press, dict):
        shown += list((press.get("neighbours") or {}).get("items") or [])
    if shown:
        import fetch_source as fs
        fs.news_remember(run_id, shown, ROOT / "work")
    # v4.122: each mark says whether the entry cites the item's publisher and
    # whether the item is dated after the entry's last update (cover_noter)
    marking = bool(probes or press_items or watched)
    matcher = coverage_lookup.title_matcher(run_id) if marking else (lambda title, link="": [])
    noter = coverage_lookup.cover_noter(run_id) if marking else (lambda entry, link, when: "")
    for pr in probes.values():
        for item in (pr or {}).get("items") or []:
            if "seen_in" in item or "triaged_in" in item:
                continue
            hits = matcher(item.get("title") or "", item.get("link") or "")
            if hits:
                item["covered"] = [f"{term} → {entry}{noter(entry, item.get('link') or '', item.get('published') or '')}"
                                   for term, entry in hits[:2]]
    for item in press_items + watched:
        hits = matcher(item.get("title") or "", item.get("url") or "")
        if hits:
            item["covered"] = [f"{term} → {entry}{noter(entry, item.get('url') or '', item.get('published') or '')}"
                               for term, entry in hits[:2]]
    in_scope = scope_matcher()
    scoped = {d: sum(mark_scope((probes.get(sid) or {}).get("items") or [], in_scope)
                     for g in ("essential", "new", "rotation") for sid in plan[d][g]) for d in DOMAINS}
    scoped["S4"] += mark_scope(press_items, in_scope)
    if isinstance(press, dict):
        scoped["S4"] += mark_scope((press.get("neighbours") or {}).get("items") or [], in_scope)
    scoped["S3"] += mark_scope(threats.get("items") or [], in_scope)
    scoped["S4"] += mark_scope(suppliers.get("items") or [], in_scope)
    euvd_marks = euvd_scope(euvd, in_scope) if euvd else ""
    for d in DOMAINS:
        recs = []
        for group in ("essential", "new", "rotation"):
            for sid in plan[d][group]:
                rec = slice_record(by_id[sid], lookback[sid])
                rec["slice_reason"] = group
                if sid in probes:
                    rec["probe"] = probes[sid]
                recs.append(rec)
        (out_dir / f"slice.{d}.json").write_text(
            json.dumps(recs, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        extra = revision_watch.render(watch) if d == "S1" and watch and not watch.get("error") else ""
        if d == "S1" and not watch:
            # the S1 mission announces the watch, so its absence is said
            extra = "The revision watch did not run for this slice: nothing about it follows.\n"
        if d == "S1" and euvd:
            extra = render_euvd(euvd, euvd_memory) + euvd_marks + ("\n" + extra if extra else "")
        if d == "S4" and press and not press.get("error"):
            extra = render_press(press)
            if press.get("neighbours"):
                extra += "\n" + render_neighbours(press["neighbours"])
        if d == "S4" and watch and not watch.get("error") and (watch.get("victim_pages") or watch.get("unfollowed")):
            extra = (extra + "\n" if extra else "") + revision_watch.render(watch, victim=True)
        if d == "S3" and threats and not threats.get("error"):
            extra = render_threat_watch(threats)
        if d == "S4" and suppliers and not suppliers.get("error"):
            extra = render_supplier_watch(suppliers) + ("\n" + extra if extra else "")
        unread = [f"- {sid}: back to {probes[sid]['reaches_back_to']} of {lookback[sid]} h, "
                  f"{by_id[sid].get('url')}" for sid in plan[d]["quiet"]
                  if (probes.get(sid) or {}).get("reaches_back_to")]
        if unread:
            extra = (extra + "\n" if extra else "") + (
                "## Quiet feeds that do not reach back over the window\nThe probe found no title for you in what "
                "they hold, and nothing says what they published before it. Read the listing page where the "
                "publisher matters here, else name the span in your gaps.\n" + "\n".join(unread) + "\n")
        failed = failed_sweeps(d, run_id, threats=threats, press=press, watch=watch, suppliers=suppliers)
        if failed:
            extra = (extra + "\n" if extra else "") + failed
        if d == "S2" and press and not press.get("error"):
            # v4.146: the sweep is S4's alone. On 2026-12-19 S2 and S4 both
            # drilled three of its stories, a third of S2's calls.
            extra = ("## Home-country press sweep\nThe planner's incident-headline sweep of the home "
                     "country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. "
                     "Use your own `news-search` for a named lead or a term your records raise, and claim "
                     "a story before you drill it.\n")
        if scoped[d] or (d == "S1" and euvd_marks):
            extra = (extra + "\n" if extra else "") + "## Scope marks\n" + SCOPE_NOTE
        (out_dir / f"slice.{d}.md").write_text(
            render_slice(d, recs, window_hours, threat_model.task_section(d, questions)) + ("\n" + extra if extra else ""), encoding="utf-8")
    if probe:
        feeds = {sid: (probes.get(sid) or {}).get("feed") for sid in known}
        (out_dir / "sitemap-known.json").write_text(
            json.dumps(pack_known(known, feeds), separators=(",", ":")) + "\n", encoding="utf-8")
    doc = {"run_id": run_id, "now": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
           "window_hours": window_hours, "probed": len(probes),
           "plan": plan, "probes": probes,
           "euvd": ({"error": euvd["error"]} if euvd.get("error") else
                    {"critical": len(euvd.get("critical") or []),
                     "exploited": len([r for r in euvd.get("exploited") or [] if r.get("id")]),
                     "truncated": euvd.get("truncated"),
                     "listed": euvd_listed,
                     "earlier": len([i for i in euvd_listed if i in euvd_memory])} if euvd else None),
           "press": ({"error": press["error"]} if press.get("error") else
                     {"items": len(press.get("items") or []), "hidden_seen": press.get("hidden_seen", 0),
                      "older": press.get("older", 0), "errors": press_errors(press),
                      "neighbours": len((press.get("neighbours") or {}).get("items") or []),
                      "days": press.get("days"), "unshown": press.get("unshown", 0),
                      "unshown_home": press.get("unshown_home", 0),
                      **({"note": press["note"]} if press.get("note") else {})} if press else None),
           "threat_watch": watch_state(threats),
           **({"supplier_watch": watch_state(suppliers)} if suppliers else {}),
           "threat_model": model_state, "threat_tasks": [q["key"] for q in questions],
           "scope_marks": sum(scoped.values()) + euvd_marks.count("EUVD-"),
           "revisions": ({"error": watch["error"]} if watch.get("error") else
                         {"pages": watch.get("pages", 0), "changed": len(watch.get("changed") or []),
                          "seeded": len(watch.get("seeded") or []),
                          "unreadable": len(watch.get("unreadable") or []),
                          "rested": watch.get("rested", 0)} if watch else None)}
    (out_dir / "probe.json").write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n",
                                        encoding="utf-8")
    return doc


# v4.65: the home country's press, swept once by the planner for S4 (and S2).
# Google News matches every word of a query, so each language is one OR list.
# On 2026-12-04 the Swiss incidents that carried the fire (Roche, the Ticino
# clinics) were in no probed feed and surfaced only through S4's improvised
# queries, after zero-result multi-word ones. DDoS (2026-12-06): a hacktivist
# wave on federal or cantonal sites is reported as "DDoS-Angriff" or "attaque
# DDoS", which no other term matches. About one headline in three days.
# The organization's country comes from config/org-profile.yaml: its home_region
# where that is one country, else the optional `organization.press` block:
#   press: {country: "NL", languages: ["nl"]}   (as a nested block)
PRESS_QUERIES = {
    "de": "Cyberangriff OR Hackerangriff OR Cyberattacke OR Ransomware OR Datenleck OR Datendiebstahl OR DDoS",
    "fr": 'cyberattaque OR piratage OR rançongiciel OR ransomware OR "fuite de données" OR "attaque informatique" OR DDoS',
    "it": '"attacco informatico" OR cyberattacco OR ransomware OR "attacco hacker" OR "furto di dati" OR DDoS',
    "en": 'cyberattack OR "cyber attack" OR ransomware OR "data breach" OR hackers OR DDoS',
    "es": 'ciberataque OR ransomware OR "filtración de datos" OR "ataque informático" OR "robo de datos" OR DDoS',
    "nl": "cyberaanval OR ransomware OR datalek OR hackers OR DDoS",
    "pt": 'ciberataque OR ransomware OR "fuga de dados" OR "ataque informático" OR DDoS',
    "sv": "cyberattack OR ransomware OR dataintrång OR dataläcka OR hackerattack OR överbelastningsattack",
    "no": "cyberangrep OR dataangrep OR løsepengevirus OR ransomware OR datainnbrudd OR DDoS",
    "pl": 'cyberatak OR ransomware OR "wyciek danych" OR "atak hakerski" OR DDoS',
}
# Country -> its languages, for editions Google News serves (2026-12-25: a
# search in the Danish one returned Norwegian pages only, so it is left out).
PRESS_LANGUAGES = {
    "CH": ("de", "fr", "it"), "DE": ("de",), "AT": ("de",), "FR": ("fr",), "IT": ("it",), "GB": ("en",), "IE": ("en",),
    "US": ("en",), "ES": ("es",), "NL": ("nl",), "BE": ("nl", "fr"), "PT": ("pt",), "SE": ("sv",), "NO": ("no",), "PL": ("pl",),
}
REGION_COUNTRY = {"switzerland": "CH", "us": "US", "uk": "GB"}
# Words of a headline that _SECURITY_TITLE_RE does not know in these languages.
# Kept apart, so that the other editions order and filter as before.
PRESS_TITLE_WORDS = {
    "es": r"ciberat|filtraci[oó]n|robo de datos|ataque inform|brecha|estafa",
    "nl": r"oplicht|fraude",
    "pt": r"ciberat|fuga de dados|ataque inform|burla",
    "sv": r"dataintrång|dataläck|överbelastning|bedräg",
    "no": r"angrep|innbrudd|løsepeng|datalekk|svindel",
    "pl": r"\batak|wyciek|oszu[sś]",
}


def press_edition(region: str | None = None) -> dict:
    """The home country's press: `country` (Google News edition), `queries`
    per language, `hosts` (its publishers' suffixes) and `note`, which says
    what the profile must name when the English edition stands in. {} without a
    home region. A `region` given by the caller leaves the profile unread."""
    import fetch_source as fs
    press: dict = {}
    if region is None:
        region = _home_region()
        try:
            text = (ROOT / "config" / "org-profile.yaml").read_text(encoding="utf-8")
            press = ((cm.parse_yaml_subset(text) or {}).get("organization") or {}).get("press") or {}
        except (OSError, ValueError, AttributeError):
            press = {}
    country = str(press.get("country") or "").strip().upper() or REGION_COUNTRY.get(region, "")
    if not (region or country):
        return {}
    wanted = [str(x).strip().lower() for x in press.get("languages") or []] or list(PRESS_LANGUAGES.get(country, ()))
    queries = {x: PRESS_QUERIES[x] for x in wanted if x in PRESS_QUERIES}
    lacking = [x for x in wanted if x not in PRESS_QUERIES]
    known = f"known languages: {', '.join(PRESS_QUERIES)}"
    if country and queries:
        note = (f"No press query for the language(s) {', '.join(lacking)} of `organization.press` ({known}). Search that press yourself."
                if lacking else "")
        return {"country": country, "queries": queries,
                "hosts": fs._NEWS_HOME_TLDS.get(country, (f".{country.lower()}",)), "note": note}
    why = (f"no press query for the language(s) {', '.join(lacking)}" if lacking
           else f"no languages known for the country {country}" if country else f"the home region {region} is not one country")
    return {"country": "US", "queries": {"en": PRESS_QUERIES["en"]},
            "hosts": (f".{country.lower()}",) if country else (),
            "note": f"English edition instead of the home press: {why}. Set `organization.press` (country, languages) in "
                    f"config/org-profile.yaml ({known}), and search the home country's press yourself until then."}


def _title_has(title: str, langs, pattern=_SECURITY_TITLE_RE) -> bool:
    """A headline names an incident: the shared words, and those of `langs`."""
    return bool(pattern.search(title)) or any(
        re.search(PRESS_TITLE_WORDS[x], title, re.I) for x in langs if x in PRESS_TITLE_WORDS)


# An audit's window (about 170 h) gets the sweep too (v4.82, R4 of the
# 2026-12-06 audit: G2 rebuilt the week's Swiss incident sweep by hand in
# three languages): up to seven days, leaving out what the window's intel
# fires already listed.
PRESS_AUDIT_MAX_DAYS = 7
PRESS_MAX_ITEMS = 45
# Every article the edition returns (Google News caps a feed at 100). news-search
# keeps the newest `count`, so a smaller fetch let one big foreign story push the
# home press out before the home-first sort: a dry run on 2026-12-04 listed 45
# headlines with no Swiss outlet while six Swiss articles were in the window.
PRESS_FETCH = 100


def _home_region() -> str:
    try:
        text = (ROOT / "config" / "org-profile.yaml").read_text(encoding="utf-8")
    except OSError:
        return ""
    m = re.search(r"^\s*home_region:\s*[\"']?([a-z0-9-]+)", text, re.M)
    return m.group(1) if m else ""


# v4.151 (R4 of the 2026-12-22 fire): public-sector incidents in the
# neighbour countries, a municipality, a university or a public-sector IT
# supplier, are the patterns the constituency shares. S4 found the Planet IC
# supplier attack and the LMU breach only through its own `--country DE`
# searches, so the planner asks one query per neighbour edition.
NEIGHBOUR_SWEEP = {
    "switzerland": (
        ("DE", "de", "Cyberangriff (Kommune OR Landkreis OR Stadtverwaltung OR Hochschule OR Universität "
                     "OR IT-Dienstleister OR Behörde)"),
        ("AT", "de", "Cyberangriff (Gemeinde OR Land OR Magistrat OR Hochschule OR Universität "
                     "OR IT-Dienstleister OR Behörde)"),
        ("FR", "fr", 'cyberattaque (mairie OR collectivité OR département OR université OR hôpital '
                     'OR "prestataire informatique")'),
        ("IT", "it", '"attacco informatico" (comune OR regione OR università OR ospedale '
                     'OR "pubblica amministrazione")'),
    ),
}
NEIGHBOUR_MAX_ITEMS = 20
# v4.152: a neighbour headline names a cyber incident in its title (Google News
# matches a query on the article body too: "Lago di Como, addio alla
# spiaggetta" and a bare "Articles" on 2026-12-23), and an outlet of the home
# country is left to the home press sweep, which lists it already
NEIGHBOUR_TITLE_RE = re.compile(
    r"cyber|hack|angriff|attacc|attaqu|ransom|erpress|lösegeld|riscatto|rançon|datenleck|datendiebstahl"
    r"|fuite|leak|breach|piraté|pirat|intrusion|violazione|furto di dati|vol de données|sicherheitslücke"
    r"|ausfall|störung|lahmgelegt|offline|hors ligne|hors service|fuori servizio|irraggiungibil|panne"
    r"|guasto|informatico|informatique", re.I)
NEIGHBOUR_HOME_SUFFIX = {"switzerland": ".ch"}


def neighbour_sweep(run_id: str, now: datetime, window_hours: int, *, region: str | None = None,
                    search=None, resolve=None) -> dict:
    """The window's public-sector incident headlines from the neighbour
    countries' Google News editions, one query each, newest first, at most
    NEIGHBOUR_MAX_ITEMS. {} when the region has none."""
    region = region if region is not None else _home_region()
    if region not in NEIGHBOUR_SWEEP:
        return {}
    import fetch_source as fs
    # the build records the lines the slice prints: recorded here, a headline
    # cut by the cap would be hidden from the next fire, unseen by any agent
    search = search or functools.partial(fs.news_search, remember=False)
    resolve = resolve or fs.resolve_items
    days = max(1, -(-int(window_hours) // 24))
    days = min(PRESS_AUDIT_MAX_DAYS, days) if str(run_id).endswith("-audit") else days
    memory = {"memory_hours": int(window_hours) + 1} if str(run_id).endswith("-audit") else {}
    since = now - timedelta(hours=window_hours + 1)
    items: list = []
    seen: set = set()
    errors: dict = {}
    hidden = dropped = 0
    home = NEIGHBOUR_HOME_SUFFIX.get(region, "")
    for country, lang, query in NEIGHBOUR_SWEEP[region]:
        try:
            out = search(query, langs=lang, days=days, count=PRESS_FETCH, country=country, run_id=run_id,
                         **memory)
        except Exception as exc:  # noqa: BLE001 (the sweep never fails the plan)
            errors[country] = f"{type(exc).__name__}: {exc}"[:160]
            continue
        hidden += int(out.get("hidden_seen") or 0)
        errors.update({f"{country} {k}": v for k, v in (out.get("errors") or {}).items()})
        for it in out.get("items") or []:
            try:
                when = parsedate_to_datetime(str(it.get("published") or ""))
            except (TypeError, ValueError):
                when = None
            if when is not None and when.tzinfo and when < since:
                continue
            title = " ".join(str(it.get("title") or "").split())
            if not title or title.lower() in seen:
                continue
            host = re.sub(r"^https?://", "", str(it.get("publisher_site") or "")).split("/")[0].lower()
            if not NEIGHBOUR_TITLE_RE.search(title) or (home and host.endswith(home)):
                dropped += 1
                continue
            seen.add(title.lower())
            it["title"] = title if len(title) <= 220 else title[:217].rstrip() + "..."
            it["_when"] = when
            it["country"] = country
            items.append(it)
    items.sort(key=lambda i: i["_when"] or now, reverse=True)
    items = items[:NEIGHBOUR_MAX_ITEMS]
    if items:
        try:
            resolve(items, 60.0)
        except Exception:  # noqa: BLE001
            pass
    return {"countries": [c for c, _, _ in NEIGHBOUR_SWEEP[region]], "days": days, "items": items,
            "hidden_seen": hidden, "off_topic": dropped, "errors": errors}


def render_neighbours(doc: dict) -> str:
    if doc.get("error"):
        return ("## Neighbour public-sector incidents: not read\n"
                f"The search failed ({doc['error']}). The next fire's window covers it.\n")
    import fetch_source as fs
    lines = [f"## Neighbour public-sector sweep (run by the planner: Google News {', '.join(doc['countries'])} "
             "editions, the window only)",
             "Incident headlines naming a municipality, a regional government, a university, a hospital or a "
             "public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the "
             "constituency shares (a supplier serving many authorities, a university portal), so weigh each "
             "against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an "
             "in-window entry."]
    if doc.get("hidden_seen"):
        lines.append(f"{doc['hidden_seen']} article(s) an earlier fire's agents already saw are left out.")
    if doc.get("off_topic"):
        lines.append(f"{doc['off_topic']} headline(s) naming no cyber incident in the title, or from a home-country "
                     "outlet the press sweep above lists, are left out.")
    if not doc.get("items"):
        lines.append("Nothing in the window.")
    for it in doc.get("items") or []:
        when = it["_when"].astimezone(timezone.utc).strftime("%Y-%m-%d %H:%MZ") if it.get("_when") else "?"
        host = re.sub(r"^www\.", "", re.sub(r"^https?://", "", str(it.get("publisher_site") or "")).split("/")[0])
        lines.append(f"{when} | {it.get('publisher') or '?'} | {host or '?'} | {it.get('country')} | "
                     f"{it.get('title')}" + (f" → {it['url']}" if it.get("url") else "")
                     + fs.redated_note(it)
                     + (f" [covered? {'; '.join(it['covered'])}]" if it.get("covered") else "") + scope_mark(it))
    if doc.get("errors"):
        lines.append("errors: " + "; ".join(f"{k}={v}" for k, v in doc["errors"].items()))
    return "\n".join(lines) + "\n"


def press_sweep(run_id: str, now: datetime, window_hours: int, *, region: str | None = None,
                search=None, resolve=None) -> dict:
    """The window's incident headlines from the home country's Google News
    edition, one OR query per language, articles an earlier intel fire's
    agents saw left out (news-search's own 48 h memory), out-of-window
    articles dropped, publisher URLs resolved where the feed or news sitemap
    has them. {} when the profile names no home region. An intel fire asks for its whole window,
    an audit for up to seven days, and an audit leaves out the articles the intel fires of its window listed
    (v4.82)."""
    edition = press_edition(region)
    audit = str(run_id).endswith("-audit")
    if not edition:
        return {}
    import fetch_source as fs
    # the build records the lines the slice prints: recorded here, a headline
    # cut by the cap would be hidden from the next fire, unseen by any agent
    search = search or functools.partial(fs.news_search, remember=False)
    resolve = resolve or fs.resolve_items
    country, queries, home_hosts = edition["country"], edition["queries"], edition["hosts"]
    days = max(1, -(-int(window_hours) // 24))
    days = min(PRESS_AUDIT_MAX_DAYS, days) if audit else days
    memory = {"memory_hours": int(window_hours) + 1} if audit else {}
    since = now - timedelta(hours=window_hours + 1)
    items: list = []
    hidden = 0
    errors: dict = {}
    seen: set = set()
    old = 0
    batches = []
    for lang, query in queries.items():
        try:
            out = search(query, langs=lang, days=days, count=PRESS_FETCH, country=country, run_id=run_id,
                         **memory)
        except Exception as exc:  # noqa: BLE001 (the sweep never fails the plan)
            errors[lang] = f"{type(exc).__name__}: {exc}"[:160]
            continue
        hidden += int(out.get("hidden_seen") or 0)
        batches.append((lang, out))
        terms = [t.strip() for t in query.split(" OR ") if t.strip()]
        # what Google returned, the articles an earlier fire listed included
        got = len(out.get("items") or []) + int(out.get("hidden_seen") or 0)
        if days > 1 and got >= PRESS_FETCH - 1 and len(terms) > 1:
            # v4.98: Google News answers an OR query with its hundred most
            # relevant articles, not the newest, so a week's sweep is cut
            # across every day. The 2026-12-07 German query returned 99 of 100
            # for seven days; its seven terms asked one by one returned 29
            # Swiss articles against 22, among them the Bernexpo and Maerki
            # Baumann breaches. A saturated multi-day query is asked term by
            # term as well (a day's window stays well under the cap).
            for term in terms:
                try:
                    batches.append((lang, search(term, langs=lang, days=days, count=PRESS_FETCH,
                                                 country=country, run_id=run_id, **memory)))
                except Exception as exc:  # noqa: BLE001
                    errors[f"{lang} {term}"] = f"{type(exc).__name__}: {exc}"[:160]
    for lang, out in batches:
        errors.update(out.get("errors") or {})
        for it in out.get("items") or []:
            try:
                when = parsedate_to_datetime(str(it.get("published") or ""))
            except (TypeError, ValueError):
                when = None
            if when is not None and when.tzinfo and when < since:
                old += 1
                continue
            # a social post's title can run several lines: one line, bounded
            title = " ".join(str(it.get("title") or "").split())
            it["title"] = title if len(title) <= 220 else title[:217].rstrip() + "..."
            key = (it["title"].lower(), it.get("publisher_site"))
            host = re.sub(r"^https?://", "", str(it.get("publisher_site") or "")).split("/")[0].lower()
            # one outlet's translations of one story, published the same minute
            # and returned by the other languages' queries, are one line
            # (informat.ro ran Transnet in de, fr and it on 2026-12-06)
            twin = (host, when, "lang") if when is not None else None
            if key in seen or (twin is not None and twin in seen and twin + (lang,) not in seen):
                continue
            seen.add(key)
            if twin is not None:
                seen.update({twin, twin + (lang,)})
            it["_when"] = when
            it["_home"] = host.endswith(home_hosts)
            items.append(it)
    # the home press first, so foreign news never pushes it past the cap, and
    # among the rest a headline with a security word before one without: the
    # query matches article text, so a stock analysis or an outage report
    # whose body mentions an attack takes a line only where room is left
    # (a dry run on 2026-12-06 listed two "Aktienanalyse" pages)
    for it in items:
        it["_sec"] = _title_has(it["title"], queries)
    items.sort(key=lambda i: (i["_home"], i["_home"] or i["_sec"], i["_when"] or now), reverse=True)
    # every home headline with a security word shows, whatever the cap: over a
    # gap the home press alone fills it
    must = [i for i in items if i["_home"] and i["_sec"]]
    rest = [i for i in items if not (i["_home"] and i["_sec"])]
    shown = {id(i) for i in must + rest[:max(0, PRESS_MAX_ITEMS - len(must))]}
    unshown = [i for i in items if id(i) not in shown]
    items = [i for i in items if id(i) in shown]
    if items:
        try:
            resolve(items, 90.0)
        except Exception:  # noqa: BLE001
            pass
    neighbours = NEIGHBOUR_SWEEP.get(region if region is not None else _home_region(), ())
    return {"country": country, "langs": list(queries), "note": edition["note"],
            "neighbour_editions": [c for c, _, _ in neighbours], "days": days, "items": items,
            "hidden_seen": hidden, "older": old, "errors": errors, "unshown": len(unshown),
            "unshown_home": sum(1 for i in unshown if i["_home"])}


def render_press(doc: dict) -> str:
    import fetch_source as fs
    lines = [f"## Home-country press sweep (run by the planner: Google News {doc['country']} edition, "
             f"{', '.join(doc['langs'])}, the window only)",
             "Incident and leak headlines published in the window, the home country's outlets first, then "
             "headlines with a security word in the title, newest first within each group. Triage the titles here "
             "instead of re-running this sweep: claim a story before you drill it, read a line's → URL, "
             "find the others with `news-resolve \"<title>\" <host>` or `WebSearch \"<title>\" site:<host>`. "
             "Your own `news-search` is for a named lead" + (
                 ", a term this list lacks or a neighbour story the neighbour public-sector list below lacks "
                 f"(`--country {'|'.join(doc['neighbour_editions'])}`)" if doc.get("neighbour_editions")
                 else " or a term this list lacks") + ". A line marked `[covered? <term> → <entry>]` names an incident "
             "or product that in-window entry carries: drill it only for a development the entry lacks. "
             "The parenthesis says whether the entry cites the publisher and whether the article is "
             "dated after the entry's last update: an uncited publisher or a later date is where a "
             "development hides."]
    if doc.get("note"):
        lines.append(doc["note"])
    if doc.get("hidden_seen"):
        lines.append(f"{doc['hidden_seen']} article(s) an earlier fire's agents already saw are left out.")
    if not doc.get("items"):
        lines.append("No in-window article" + (" (the search failed: run it yourself)" if doc.get("errors") else "")
                     + ".")
    for it in doc.get("items") or []:
        when = it["_when"].astimezone(timezone.utc).strftime("%Y-%m-%d %H:%MZ") if it.get("_when") else "?"
        host = re.sub(r"^www\.", "", re.sub(r"^https?://", "", str(it.get("publisher_site") or "")).split("/")[0])
        lines.append(f"{when} | {it.get('publisher') or '?'} | {host or '?'} | {it.get('lang')} | "
                     f"{it.get('title')}" + (f" → {it['url']}" if it.get("url") else "")
                     + fs.redated_note(it)
                     + (f" [covered? {'; '.join(it['covered'])}]" if it.get("covered") else "") + scope_mark(it))
    if doc.get("errors"):
        lines.append("errors: " + "; ".join(f"{k}={v}" for k, v in doc["errors"].items()))
    return "\n".join(lines) + "\n"


# v4.114: the window's active threats in the English press. The home-country
# sweep is local and the probes read publishers, so a development on a covered
# campaign that broke in US newspapers reached no fire: on 2026-12-06 US
# officials told the New York Times that China-linked operators likely used
# ARTEX against CIA, FBI and USDA systems, and the only trace was two foreign
# headlines that did not name the tool. One English query on the names the
# window's threat, incident and research entries carry most finds it.
# 2026-12-25 review: the ten most-carried names hardly moved in six fires, three
# of them came from one entry, and 48 of the 65 printed headlines named ARTEX.
# The names now come from the threat model in three groups (threat_landscape.
# watch_names): what leads the ranking, what is new or rising, and home-region
# actors by rotation. A name is searched back to its last search, so a rotating
# name loses nothing between its turns. An event inside its lead window adds its
# own terms, searched in the home country's editions too.
THREAT_WATCH_FETCH = 60
THREAT_WATCH_MAX_ITEMS = 20
THREAT_WATCH_PER_NAME = 3  # one busy name never fills the list
THREAT_WATCH_REACH_DAYS = 7


def _coined(name: str) -> bool:
    """A name no ordinary headline carries: a digit, or a capital inside a word
    (ARTEX, CyberAv3ngers, GT13, DarkSword). Ordinary words (Coruna, Cairn, The
    Gentlemen, also a television series) count only beside a security word in
    the title."""
    return any(ch.isdigit() for ch in name) or any(ch.isupper() for w in name.split() for ch in w[1:])


def threat_watch_names(run_id: str, now: datetime, *, tmap: dict | None = None,
                       searched: dict | None = None, records: list | None = None) -> list[dict]:
    """The names this fire searches, each with why and when a fire last did,
    the terms of the events in their lead window at the end."""
    tmap = threat_model.current(now) if tmap is None else tmap
    searched = threat_model.searched_names(run_id) if searched is None else searched
    records = threat_model.records() if records is None else records
    return threat_landscape.watch_names(tmap, searched) + [
        {**t, "why": "event", "searched": searched.get(t["name"].lower())} for t in threat_records.watch_terms(records, now)]


def supplier_watch_names(run_id: str, surface: dict | None = None, searched: dict | None = None) -> list[dict]:
    """The organization's suppliers this fire searches. [] without any."""
    surface = threat_model.attack_surface() if surface is None else surface
    if not surface.get("suppliers"):
        return []
    searched = threat_model.searched_names(run_id) if searched is None else searched
    return [{**t, "why": "supplier"} for t in threat_records.supplier_terms(surface, searched)]


# An event's term is a word of daily life, so its search asks for a security
# word beside it, in the language of the edition.
EVENT_QUERY_WORDS = {
    "en": "cyber OR hackers OR phishing OR DDoS OR disinformation",
    "de": "Cyberangriff OR Hacker OR Phishing OR DDoS OR Desinformation OR Betrug",
    "fr": "cyberattaque OR pirates OR hameçonnage OR phishing OR DDoS OR désinformation",
    "it": "cyberattacco OR hacker OR phishing OR DDoS OR disinformazione",
    "es": "ciberataque OR hackers OR phishing OR DDoS OR desinformación OR estafa",
    "nl": "cyberaanval OR hackers OR phishing OR DDoS OR desinformatie OR oplichting",
    "pt": "ciberataque OR hackers OR phishing OR DDoS OR desinformação OR burla",
    "sv": "cyberattack OR hackare OR nätfiske OR överbelastningsattack OR desinformation OR bedrägeri",
    "no": "cyberangrep OR hackere OR phishing OR DDoS OR desinformasjon OR svindel",
    "pl": "cyberatak OR hakerzy OR phishing OR DDoS OR dezinformacja OR oszustwo",
}
EVENT_TITLE_RE = re.compile(NEIGHBOUR_TITLE_RE.pattern + r"|phish|hameçonn|ddos|d[eé]sinform|disinfo|betrug|fraud|frode|scam|fake|gefälscht|security", re.I)


def threat_watch(run_id: str, now: datetime, window_hours: int, *, names: list | None = None,
                 search=None, resolve=None, skip_titles: set | None = None) -> dict:
    """English headlines naming the watched threats (threat_watch_names), from
    Google News' US edition: one OR query for the names the last fire searched
    too, over the window, and one for the others, back to each name's last
    search (seven days at most, and the length of a pause). Articles an earlier fire's agents saw are left
    out (news-search's 48 h memory), and a line needs a watched name in its
    title (an ordinary-word name beside a security word). An event's terms and a
    supplier's name (supplier_watch_names, a call of its own) are searched beside security words, in the home country's edition and languages
    as well. {} when nothing is watched."""
    picked = threat_watch_names(run_id, now) if names is None else names
    picked = [{"name": n} if isinstance(n, str) else n for n in picked]
    if not picked:
        return {}
    names = [p["name"] for p in picked]
    why = {p["name"]: p["why"] for p in picked if p.get("why")}
    import fetch_source as fs
    # the build records the lines the slice prints: recorded here, a headline
    # cut by the cap would be hidden from the next fire, unseen by any agent
    search = search or functools.partial(fs.news_search, remember=False)
    resolve = resolve or fs.resolve_items
    days = max(1, -(-int(window_hours) // 24))
    days = min(PRESS_AUDIT_MAX_DAYS, days) if str(run_id).endswith("-audit") else days
    audit = str(run_id).endswith("-audit")
    memory = {"memory_hours": int(window_hours) + 1} if audit else {}
    start = now - timedelta(hours=window_hours + 1)
    # a pause searched nothing, so the reach grows by it: a rotating name keeps its turn's days
    reach = cadence.stretch_days(THREAT_WATCH_REACH_DAYS, now, root=ROOT)
    floor = min(start, now - timedelta(days=reach))
    since = {}
    for p in picked:
        last = cm.parse_ts(p["searched"]) if p.get("searched") else floor if "searched" in p else start
        since[p["name"]] = max(floor, min(start, last - timedelta(hours=1)))
    found, hidden, errors, failed = [], 0, {}, []
    suppliers = {p["name"] for p in picked if p.get("supplier")}
    events = {p["name"] for p in picked if p.get("event")} | suppliers
    words = PRESS_QUERIES if suppliers else EVENT_QUERY_WORDS
    usual = [n for n in names if n not in events]
    searches = [([n for n in usual if since[n] >= start - timedelta(hours=1)], "US", "en", ""),
                ([n for n in usual if since[n] < start - timedelta(hours=1)], "US", "en", "")]
    home_langs: tuple = ()
    if events:
        home = press_edition()
        home_langs = tuple(home.get("queries") or ())
        editions = dict.fromkeys([("US", "en")] + [(home["country"], x) for x in home_langs])
        searches += [([n for n in names if n in events], country, lang, words[lang]) for country, lang in editions]
    for group, country, lang, beside in searches:
        if not group:
            continue
        back = max((now - since[n]).total_seconds() / 86400 for n in group)
        query = " OR ".join(f'"{n}"' for n in group)
        query = f"({query}) ({beside})" if beside else query
        try:
            out = search(query, langs=lang, days=max(days, min(reach, round(back))),
                         count=THREAT_WATCH_FETCH, country=country, run_id=run_id, **memory)
        except Exception as exc:  # noqa: BLE001 (the watch never fails the plan)
            errors[f"search on {len(group)} name(s)" + (f" {country} {lang}" if beside else "")] = f"{type(exc).__name__}: {exc}"[:200]
            failed += [n for n in group if n not in failed]
            continue
        found += out.get("items") or []
        hidden += int(out.get("hidden_seen") or 0)
        errors.update(out.get("errors") or {})
    if errors and not found and not hidden:
        return {"names": names, "why": why, "error": "; ".join(errors.values())[:200]}
    pats = [(n, re.compile(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", re.I)) for n in names]
    skip = {t.lower() for t in (skip_titles or set())}
    items, seen, old, off = [], set(), 0, 0
    for it in found:
        try:
            when = parsedate_to_datetime(str(it.get("published") or ""))
        except (TypeError, ValueError):
            when = None
        title = " ".join(str(it.get("title") or "").split())
        title = title if len(title) <= 220 else title[:217].rstrip() + "..."
        hit = [n for n, rx in pats if rx.search(title)]
        if when is not None and when.tzinfo and when < min([since[n] for n in hit] or [start]):
            old += 1
            continue
        if not hit or not (any(_coined(n) and n not in events for n in hit) or _SECURITY_TITLE_RE.search(title)
                           or (events & set(hit) and _title_has(title, home_langs, _SECURITY_TITLE_RE if suppliers else EVENT_TITLE_RE))):
            off += 1
            continue
        if title.lower() in seen or title.lower() in skip:
            continue
        seen.add(title.lower())
        items.append({**it, "title": title, "_when": when, "watched": hit})
    items.sort(key=lambda i: i["_when"] or now, reverse=True)
    per: dict = {}
    capped = []
    for it in items:
        lead = it["watched"][0].lower()
        per[lead] = per.get(lead, 0) + 1
        if per[lead] <= THREAT_WATCH_PER_NAME:
            capped.append(it)
    more = {n: per[n.lower()] - THREAT_WATCH_PER_NAME for n in names if per.get(n.lower(), 0) > THREAT_WATCH_PER_NAME}
    items = capped[:THREAT_WATCH_MAX_ITEMS]
    if items:
        try:
            resolve(items, 60.0)
        except Exception:  # noqa: BLE001
            pass
    # `names` is what the next fire counts as searched: a failed query's names keep their lookback
    names = [n for n in names if n not in failed]
    return {"names": names, "unsearched": failed, "why": why,
            "since": {n: since[n] for n in names if since[n] < start - timedelta(hours=1)},
            "days": days, "items": items, "more": more, "hidden_seen": hidden,
            "older": old, "off_topic": off, "errors": errors}


def render_threat_watch(doc: dict) -> str:
    import fetch_source as fs
    since, why = doc.get("since") or {}, doc.get("why") or {}
    groups: dict = {}
    for n in doc.get("names") or []:
        groups.setdefault(why.get(n) or "named", []).append(
            n + (f" from {since[n]:%m-%d}" if n in since else ""))
    lines = ["## Active-threat press watch (run by the planner: Google News, US edition"
             + (", event terms in the home country's edition too)" if groups.get("event") else ")"),
             "Headlines naming threats and upcoming events from the organization's threat model (searched: "
             + "; ".join(f"{g}: {', '.join(ns)}" for g, ns in groups.items())
             + "). A name with a date was not searched by the last fire: its headlines reach back to that day, "
             "which is its lookback. Each line is a candidate development on a covered story: drill it only for "
             "what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority "
             "statement or attribution), claim it first and pivot to the primary (the authority, the lab, the "
             "victim). A line that names a government or critical-infrastructure victim gets a ledger note with "
             "its disposition."]
    if doc.get("hidden_seen"):
        lines.append(f"{doc['hidden_seen']} article(s) an earlier fire's agents already saw are left out.")
    if not doc.get("items"):
        lines.append("No in-window headline" + (" (the search failed: run it yourself)" if doc.get("errors") else "")
                     + ".")
    for it in doc.get("items") or []:
        when = it["_when"].astimezone(timezone.utc).strftime("%Y-%m-%d %H:%MZ") if it.get("_when") else "?"
        host = re.sub(r"^www\.", "", re.sub(r"^https?://", "", str(it.get("publisher_site") or "")).split("/")[0])
        lines.append(f"{when} | {it.get('publisher') or '?'} | {host or '?'} | {it.get('title')}"
                     + (f" → {it['url']}" if it.get("url") else "") + fs.redated_note(it)
                     + (f" [covered? {'; '.join(it['covered'])}]" if it.get("covered") else "") + scope_mark(it))
    if doc.get("more"):
        lines.append(f"Beyond the newest {THREAT_WATCH_PER_NAME} per name: "
                     + ", ".join(f"{n} {k} more" for n, k in doc["more"].items())
                     + ". Run `news-search` on one of them only when its lines above show a live development.")
    if doc.get("unsearched"):
        lines.append(f"Not searched, the query failed: {', '.join(doc['unsearched'])}. Run `news-search` on them yourself.")
    if doc.get("errors"):
        lines.append("errors: " + "; ".join(f"{k}={v}" for k, v in doc["errors"].items()))
    return "\n".join(lines) + "\n"


def render_supplier_watch(doc: dict) -> str:
    """The supplier headlines, for S4. The lines read like the threat watch's."""
    if doc.get("error"):
        return ""
    body = render_threat_watch(doc).split("\n")[2:]
    since = doc.get("since") or {}
    names = ", ".join(n + (f" from {since[n]:%m-%d}" if n in since else "") for n in doc.get("names") or [])
    return "\n".join([
        "## Supplier press watch (run by the planner: Google News, US edition and the home country's)",
        f"Headlines naming a supplier the organization configured beside an incident word (searched: {names or 'none'}). A name with a "
        "date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Check that the line means "
        "this supplier and no namesake, claim it, then pivot to the primary (the supplier's notice, the authority, a customer's "
        "statement) for what was reached and which customers are affected. Each line gets a ledger note with its disposition. An item "
        'that ships because of the name carries `watchlist: ["supplier:<name>"]`.', *body])


# The organization's own scope rules (tools/scope_rules.py): a mark, never a
# drop. A title that reads as exploitation gets none.
_EXPLOITED_TITLE_RE = re.compile(r"exploit|zero-?day|0-?day|in the wild|under attack|\bKEV\b|ransom|compromis|"
                                 r"backdoor|supply[- ]chain|breach|campaign|malware", re.I)


def scope_matcher():
    """`(products, exploited) -> rule id or None` over the active rules, or
    None when the profile sets none (the shipped default)."""
    try:
        import scope_rules
        rules = scope_rules.load_rules()
    except ImportError:
        return None
    except (Exception, SystemExit) as exc:  # noqa: BLE001 (a rule error never costs a fire its slices)
        print(f"  scope rules not read ({type(exc).__name__}: {exc}): nothing is marked")
        return None
    if not rules:
        return None

    def hit(products: list, exploited: bool) -> str | None:
        # severity is unknown here, so an exploited item counts as critical
        rule = scope_rules.match(rules, products, exploited=exploited, severity="critical" if exploited else None)
        return rule["id"] if rule else None
    return hit


def scope_mark(item: dict) -> str:
    return f" [scope? {item['scope']}]" if item.get("scope") else ""


def mark_scope(items: list, hit) -> int:
    """Add `scope` to each headline item a rule matches. The list keeps every
    item, in its order."""
    n = 0
    for item in items if hit else []:
        if "seen_in" in item or "triaged_in" in item:
            continue  # the slice does not show it
        title = str(item.get("title") or "")
        rule = hit([title], bool(_EXPLOITED_TITLE_RE.search(title)))
        if rule:
            item["scope"], n = rule, n + 1
    return n


def euvd_scope(euvd: dict, hit) -> str:
    """One closing line for the EUVD section: its records a rule matches."""
    found: dict = {}
    for r in (euvd.get("critical") or []) if hit else []:
        named = [f"{r.get('vendor') or ''} {p}".strip() for p in r.get("product_names") or r.get("products") or []]
        rule = hit(named, bool(r.get("exploited_since") or r.get("exploited_note"))) if r.get("id") and named else None
        if rule:
            found.setdefault(rule, []).append(r["id"])
    return "".join(f"[scope? {rule}] {', '.join(ids)}\n" for rule, ids in sorted(found.items()))


SCOPE_NOTE = ("A mark `[scope? <rule>]` says the title names a technology the organization declares it does not run "
              "(`python3 tools/scope_rules.py check` prints the rules). It is a question, not a drop: the rule applies "
              "only when every affected product is excluded, and never to a critical item (our priority, not the CVSS "
              "score), a high one exploited or suspected exploited, a supply-chain compromise that reaches the estate, "
              "or an actor that also targets the constituency. Log a drop as "
              "`borderline-drop: <title> — scope:<rule>, <why>`.\n")


MAX_ITEMS = 12
EUVD_MARGIN_H = 1  # EUVD prints its times without a zone; an hour of overlap with the last fire


def euvd_window(now: datetime, window_hours: int) -> dict:
    import fetch_source as fs
    naive = now.astimezone(timezone.utc).replace(tzinfo=None)
    return fs.enisa_euvd_window(naive - timedelta(hours=window_hours + EUVD_MARGIN_H), naive)


def _seen_cves() -> dict:
    try:
        rows = json.loads((ROOT / "state" / "cves_seen.json").read_text(encoding="utf-8")).get("cves") or []
    except (OSError, ValueError):
        return {}
    return {r["id"]: r.get("first_seen") or "?" for r in rows if isinstance(r, dict) and r.get("id")}


def render_euvd(doc: dict, triaged: dict | None = None) -> str:
    """The S1 slice's EUVD section (v4.46): every critical record the window
    published and the exploited listing's updates, one line each, a vendor
    batch as one line, CVEs already in cves_seen folded into a closing line."""
    import fetch_source as fs
    head = ["## enisa-euvd window (read by the planner: do not fetch the listings again)",
            "Triage these lines like probe items: drill a record only when its product and mechanics "
            "can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and "
            "verified scanning, or mechanics that force the timeline, on a product the constituency runs), "
            "through the vendor advisory its record references. A CVE already in cves_seen is covered "
            "ground: `coverage_lookup.py check` before treating it as new."]
    if doc.get("error"):
        return "\n".join(head + [f"the planner's read failed ({doc['error']}): run "
                                 "`fetch_source.py enisa-euvd window --hours <window>` once yourself", ""])
    return "\n".join(head + fs.euvd_lines(doc, _seen_cves(), triaged=triaged) + [""])


MISSIONS = ROOT / "prompts" / "research-missions.md"


def mission(domain: str, path: Path = MISSIONS) -> str:
    """The `## <domain>: …` section of prompts/research-missions.md, heading
    included, or "" when the file or the section is missing (v4.34: each
    research agent reads only its own domain's mission, at the top of its
    slice, instead of all four in its definition)."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return ""
    m = re.search(rf"^## {re.escape(domain)}: .*?(?=^## |\Z)", text, re.M | re.S)
    return m.group(0).strip() if m else ""


def render_slice(domain: str, recs: list, window_hours: int, tasks: str = "") -> str:
    """The agent-facing slice: the domain's mission, the organization's own
    questions for it (threat_model.task_section), then one block per
    record with probe items as titles. About a third of the JSON, which
    stays on disk for the tools."""
    goal = mission(domain)
    head = [f"# Your mission ({domain})", "", goal.split("\n", 1)[1].strip() if "\n" in goal else goal, ""] \
        if goal else []
    out = head + ([tasks] if tasks else []) + [f"# Slice {domain} — {len(recs)} records (window {window_hours} h). "
           "Every record needs a source_ledger row. `probe` lines are the feed items the "
           "planner already read inside the record's lookback, cited by no entry and not "
           "triaged by an earlier fire of the last two days: triage "
           "the titles first and drill only what can clear PD-11; a record whose items all "
           "fail the gate on their titles is attempted with zero items (say so in its row). "
           "An item marked `[covered? <term> → <entry>]` names a story that in-window entry "
           "carries (its parenthesis: whether the entry cites this publisher, and whether the item "
           "is dated after the entry's last update, v4.122): open it only when its title promises "
           "a development the entry lacks, which an uncited publisher or a later date makes likely "
           "(`coverage_lookup.py check` prints the entry), and when the term is a false match, "
           "triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the "
           "coverage window that carries the CVE: news on it is most likely a development, an "
           "update record on that entry when it clears PD-11.", ""]
    for r in recs:
        head = (f"## {r['id']} — {r.get('publisher')} [{r.get('tier')}/{r.get('status')}, "
                f"{r.get('slice_reason')}, lookback {r.get('lookback_hours')} h, "
                f"{r.get('fetch_method')}, rel {r.get('reliability')}"
                + (", health webfetch-only: read it with `WebFetch`" if r.get("health") == "webfetch-only" else "")
                + "]")
        out.append(head)
        out.append(f"url {r.get('url')}" + (f" · feed {r['rss_url']}" if r.get("rss_url") else "")
                   + (f" · recipe `{r['recipe']}`" if r.get("recipe") else "")
                   # v4.89: what the probe ran, where it is not the recipe as written
                   # (the 2026-12-07 S1 re-swept `msrc recent` by hand for the exploited
                   # flag the probe's `msrc recent 60 --feed` lines already carried)
                   # (v4.122: a probe feed that already ends in --feed printed it twice)
                   + (f", probed as `{_probe_recipe(r)} --feed`: the probe lines below are that "
                      "read, so re-run it only for what they leave out"
                      if r.get("recipe") and _probe_recipe(r)
                      and not _probe_recipe(r).startswith("http")
                      and _probe_recipe(r) != r["recipe"] else ""))
        pr = r.get("probe")
        if pr:
            state = pr.get("state")
            if state in ("new", "undated", "quiet", "partial"):
                all_items = pr.get("items") or []
                items = [i for i in all_items if "seen_in" not in i and "triaged_in" not in i]
                seen = sum(1 for i in all_items if "seen_in" in i and i["seen_in"] != "cves_seen")
                covered = sum(1 for i in all_items if i.get("seen_in") == "cves_seen")
                tri = sum(1 for i in all_items if "triaged_in" in i)
                out.append(f"probe: {state}, "
                           + (f"{len(items)} item(s) with no date in the feed, so not known to be in the "
                              "window: take each one's date from its page before triaging"
                              if state == "undated" else
                              f"{len(items)} page(s) new to the sitemap"
                              if pr.get("via") == UNDATED_SITEMAP_VIA else
                              f"{len(items)} unseen in-window item(s)")
                           + (f", {seen} already cited" if seen else "")
                           + (f", {covered} whose every CVE an entry covers" if covered else "")
                           + (f", {tri} triaged and dropped by an earlier fire (`--items {r['id']}` lists them)"
                              if tri else "")
                           + (f" — {pr['note']}" if pr.get("note") else "")
                           + (" (read from the sitemap: titles are URL slugs and dates its lastmod, "
                              "so a re-saved old post can show as new; never cite that date)"
                              if str(pr.get("via") or "").startswith("sitemap") else "")
                           + (f" · the feed reaches back only to {pr['reaches_back_to']}: read the listing "
                              f"for what the source published between the lookback start and then"
                              if pr.get("reaches_back_to") else "")
                           + (f" · the {pr['security_first']} with a security word in the title lead, "
                              "newest first within each group" if pr.get("security_first") else ""))
                shown = shown_count(pr)
                for i in items[:shown]:
                    out.append(f"  - {str(i.get('published') or '')[:10]} {i.get('title')} <{i.get('link')}>"
                               + (f" [covered? {'; '.join(i['covered'])}]" if i.get("covered") else "")
                               + scope_mark(i)
                               + (" [listed before: its lastmod moved, not a new post]"
                                  if i.get("relisted") else ""))
                    if ORACLE_ADVISORY_RE.match(str(i.get("link") or "")):
                        # v4.117: an Oracle advisory carries 600 to 1,300 risk-matrix rows
                        out.append(f"    `python3 tools/fetch_source.py --run <run-id> oracle triage {i['link']}` "
                                   "prints its counts and every row at the bar in one call"
                                   + (f" (the feed linked {i['feed_link']}, another month's advisory: "
                                      "the link follows the title)" if i.get("feed_link") else ""))
                if len(items) > shown and str(pr.get("feed") or "").startswith("msrc"):
                    # v4.115: a Patch Tuesday lists about 1,100 rows, ranked with the
                    # bar first, and `msrc triage` prints the whole bar in one call
                    months = Counter(str(i.get("published") or "")[:7] for i in items)
                    tag = _release_tag(months.most_common(1)[0][0])
                    out.append(f"  - … {len(items) - shown} more in the probe, ranked below these: `python3 tools/fetch_source.py "
                               f"--run <run-id> msrc triage {tag}` prints the release's every row at the bar "
                               "in one call (never `--items` for a release day)")
                elif len(items) > shown:
                    out.append(f"  - … {len(items) - shown} more: `python3 tools/plan_sweep.py "
                               f"<run-id> --items {r['id']}`")
            else:
                detail = pr.get('error') or pr.get('newest') or pr.get('note')
                out.append(f"probe: {state}" + (f" — {str(detail)[:240]}" if detail else ""))
                if state == "failed" and re.search(r"HTTP 403|reset by peer|refus|timed out",
                                                   str(pr.get("error"))):
                    # a host read timeout too (from 2026-12-02 11:00Z every sophos.com
                    # path timed out from the container while WebFetch read the
                    # feed), never the probe's own subprocess timeout
                    out.append("  the host refuses or stalls this container: read the listing with `WebFetch` "
                               "(the record's fetch method, outbound-links template), and each post with "
                               "`extract` first" if r.get("fetch_method") == "webfetch" else
                               # v4.89: a record already pinned to WebFetch (horizon3-ai from
                               # 2026-12-06) cost one walled extract call a fire before it
                               "  the host refuses or stalls this container: read the listing with "
                               "`fetch_source.py extract <url>` once, and where that fails too, with "
                               "`WebFetch` (the reader outside the container, outbound-links template)")
        if r.get("notes_tail"):
            # Recipe notes matter most where the agent must work out how to read a
            # listing. Where the probe already read the feed, the agent only opens
            # item links (header names the fetch method), and a quiet record with
            # nothing unseen is not fetched at all.
            state = (pr or {}).get("state")
            unseen = [i for i in (pr or {}).get("items") or []
                      if "seen_in" not in i and "triaged_in" not in i]
            # A quiet record's notes stay when they say the feed misses part of
            # the source, the one case the research rule reads it anyway (v4.87).
            keep = (0 if state == "quiet" and not unseen and not FEED_GAP_RE.search(r["notes_tail"])
                    else NOTES_SHOWN if pr and pr.get("reaches_back_to")
                    else NOTES_READ_FEED if state in ("new", "undated", "quiet", "partial") else NOTES_SHOWN)
            if keep:
                out.append(f"notes …{' '.join(r['notes_tail'].split())[-keep:]}")
        out.append("")
    return "\n".join(out)


def print_plan(doc: dict) -> None:
    probes = doc["probes"]
    states: dict = {}
    for p in probes.values():
        states[p["state"]] = states.get(p["state"], 0) + 1
    print(f"plan_sweep {doc['run_id']}: window {doc['window_hours']} h, {doc['probed']} feeds probed "
          f"({', '.join(f'{k} {v}' for k, v in sorted(states.items())) or 'none'})")
    for d, p in doc["plan"].items():
        # unseen: neither cited nor triaged by an earlier fire, and a site-wide
        # re-save counted apart (Hadrian's first read: 136 pages of one day)
        items = resaved = 0
        for s in p["essential"] + p["new"]:
            pr = probes.get(s) or {}
            n = len([i for i in pr.get("items") or [] if "seen_in" not in i and "triaged_in" not in i])
            if pr.get("bulk_rewrite"):
                resaved += n
            else:
                items += n
        print(f"  {d}: slice {len(p['essential']) + len(p['new']) + len(p['rotation'])} = "
              f"{len(p['essential'])} essential + {len(p['new'])} probe-new ({items} unseen items"
              + (f", {resaved} more in site-wide re-saves" if resaved else "") + ") + "
              f"{len(p['rotation'])} rotation"
              + (" (catch-up: every record the probe could not read)"
                 if d == "S3" and doc.get("window_hours", 0) > CATCH_UP_HOURS and p["rotation"] else "")
              + f" · {len(p['quiet'])} quiet (probe-swept)"
              + (f" · {len(p['excluded_recent'])} skipped as attempted by the last two fires"
                 if p["excluded_recent"] else ""))
    rv = doc.get("revisions")
    if rv:
        print("  " + (f"revision watch failed: {rv['error']}" if rv.get("error") else
                      f"revision watch: {rv['pages']} cited advisories read, {rv['changed']} changed "
                      f"(listed at the end of slice.S1.md), {rv['seeded']} seeded, "
                      f"{rv['unreadable']} unreadable"))
    ev = doc.get("euvd")
    if ev:
        print("  " + (f"EUVD window read failed: {ev['error']}" if ev.get("error") else
                      f"EUVD window: {ev['critical']} critical, {ev['exploited']} exploited-listing "
                      "record(s) (in slice.S1.md)"
                      + (f", {ev['earlier']} triaged by an earlier fire and folded" if ev.get("earlier") else "")
                      + (", TRUNCATED" if ev.get("truncated") else "")))
    if (doc.get("press") or {}).get("note"):
        print(f"  WARN press: {doc['press']['note']}")
    pr, tw = doc.get("press"), doc.get("threat_watch")
    if pr or tw:
        # v4.115: a sweep that failed or had no names shows here, not only in probe.json
        print("  " + " · ".join(p for p in (
            (f"press sweep failed: {pr['error']}" if pr.get("error") else
             f"press sweep: {pr.get('items', 0)} headline(s)"
             + (f", {pr['neighbours']} neighbour public-sector" if pr.get("neighbours") else "")
             + " (end of slice.S4.md)") if pr else "",
            (f"active-threat watch failed: {tw['error']}" if tw.get("error") else
             f"active-threat watch: {tw.get('items', 0)} headline(s) on {len(tw.get('names') or [])} name(s) "
             "(end of slice.S3.md)") if tw else "") if p))
    sw = doc.get("supplier_watch")
    if sw:
        print("  " + (f"supplier watch failed: {sw['error']}" if sw.get("error") else
                      f"supplier watch: {sw.get('items', 0)} headline(s) on {len(sw.get('names') or [])} supplier(s) (end of slice.S4.md)"))
    tm_doc = doc.get("threat_model")
    if tm_doc:
        asked = len(doc.get("threat_tasks") or [])
        print("  " + (f"threat model failed: {tm_doc['error']}" if tm_doc.get("error") else
                      f"threat model → {tm_doc['digest']} (as of {tm_doc['as_of'][:10]}, {tm_doc['records']} record(s))")
              + (f" · {asked} question(s) at the top of the slices" if asked else "")
              + (f" · {doc['scope_marks']} item(s) carry a scope mark" if doc.get("scope_marks") else ""))
    print(f"  agent slices → work/{doc['run_id']}/slice.S*.md (JSON twins for tools) · "
          f"probe → work/{doc['run_id']}/probe.json")


def attempted(run_id: str, domain: str) -> list:
    """sources_attempted for `sub_agents.<domain>`: the agent ledger's attempted
    rows of its slice. Probe-quiet records are NOT listed here (they go to the
    run record's `probe.quiet`)."""
    path = ROOT / "work" / run_id / f"findings.{domain}.yaml"
    slice_ids = {r["id"] for r in json.loads(
        (ROOT / "work" / run_id / f"slice.{domain}.json").read_text(encoding="utf-8"))}
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    try:
        doc = cm.parse_yaml_subset(text) or {}
    except Exception:  # noqa: BLE001 — fall back to a line scan
        doc = {}
    rows = doc.get("source_ledger") if isinstance(doc, dict) else None
    ids = []
    if isinstance(rows, list):
        for r in rows:
            if isinstance(r, dict) and r.get("attempted") is True and r.get("id") in slice_ids:
                ids.append(r["id"])
    else:
        cur = None
        for line in text.splitlines():
            m = re.match(r"\s*-\s*id:\s*['\"]?([\w.-]+)", line)
            if m:
                cur = m.group(1)
            elif cur and re.match(r"\s*attempted:\s*true", line) and cur in slice_ids:
                ids.append(cur)
    return sorted(set(ids))


def probe_items(run_id: str, ids: list[str]) -> str:
    """Every probed item of the named records, with what the slice leaves out:
    items past the slice's first twelve, and the ones an entry cites (`seen`)
    or an earlier fire triaged (`triaged`), each with the fire that did (v4.43:
    research agents wrote ad hoc Python against probe.json for this)."""
    path = ROOT / "work" / run_id / "probe.json"
    try:
        probes = json.loads(path.read_text(encoding="utf-8")).get("probes") or {}
    except (OSError, ValueError) as exc:
        return f"probe.json unreadable: {exc}\n"
    out = []
    for sid in ids:
        pr = probes.get(sid)
        if not pr:
            out.append(f"## {sid}: not probed this fire")
            continue
        items = pr.get("items") or []
        out.append(f"## {sid}: {pr.get('state')}, {len(items)} item(s)"
                   + (f" via {pr['via']}" if pr.get("via") else "")
                   + (f" — {pr['note']}" if pr.get("note") else ""))
        for i in items:
            mark = (f" [seen in {i['seen_in']}]" if i.get("seen_in")
                    else f" [triaged in {i['triaged_in']}]" if i.get("triaged_in")
                    else f" [covered? {'; '.join(i['covered'])}]" if i.get("covered") else "")
            mark += " [listed before: its lastmod moved]" if i.get("relisted") else ""
            out.append(f"  - {str(i.get('published') or '')[:16]} {i.get('title')} <{i.get('link')}>{mark}")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_id")
    ap.add_argument("--window-hours", type=int)
    ap.add_argument("--now", help="the fire's verified start (UTC ISO 8601 Z)")
    ap.add_argument("--size", type=int, default=10,
                    help="rotation records per domain on top of essential + probe-new (a guide)")
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--no-probe", action="store_true", help="allocation only, no feed reads")
    ap.add_argument("--no-revisions", action="store_true",
                    help="skip the revision watch (tools/revision_watch.py check) of cited advisories")
    ap.add_argument("--exclude-recent", action="store_true",
                    help="skip rotation records the last two fires attempted while the pool "
                         "still has enough others (belt-and-braces; the cursor already does this)")
    ap.add_argument("--attempted", metavar="DOMAIN",
                    help="print the sources_attempted flow list for sub_agents.<DOMAIN> and exit")
    ap.add_argument("--items", metavar="ID[,ID…]",
                    help="print every probed item of these records, seen and triaged ones marked, and exit")
    args = ap.parse_args(argv)
    if args.items:
        sys.stdout.write(probe_items(args.run_id, [x.strip() for x in args.items.split(",") if x.strip()]))
        return 0
    if args.attempted:
        print("[" + ", ".join(attempted(args.run_id, args.attempted)) + "]")
        return 0
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T(\d{2})(\d{2})Z-", args.run_id)
    if args.now:
        now = datetime.strptime(args.now, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    elif m:
        now = datetime.strptime(f"{m.group(1)}T{m.group(2)}:{m.group(3)}", "%Y-%m-%dT%H:%M"
                                ).replace(tzinfo=timezone.utc)
    else:
        now = datetime.now(timezone.utc)
    if args.window_hours is None:
        if not args.run_id.endswith("-intel"):
            ap.error("--window-hours is required for an audit")
        args.window_hours = cadence.window(now, cadence.last_sweep(now, root=ROOT))["window_hours"]
    doc = build(args.run_id, args.window_hours, now, args.size, args.workers,
                not args.no_probe, args.exclude_recent, not args.no_revisions)
    print_plan(doc)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

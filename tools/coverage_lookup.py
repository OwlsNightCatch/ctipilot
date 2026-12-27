#!/usr/bin/env python3
"""Dedup lookups for a fire: a compact coverage brief plus batch checks.

Agents used to `Read` the full prior-coverage file (~56k tokens) and the
entity registry (~800 KB) into context. Every later turn of that agent then
re-reads the same tokens, so a 56k-token file read once costs millions of
cached-input tokens over a long run. This tool replaces both reads:

  brief <run-id>            one line per in-window entry (id, kind/priority,
                            last activity, headline, CVEs, entity keys, the
                            latest development) + the 30-day deep-dive history
                            + the recent fires' borderline drops. About a
                            quarter of the full file. Also written to
                            work/<run-id>/prior_coverage_brief.md, beside
                            prior_coverage_brief.research.md, the research
                            agents' slim view (headline, CVEs, entity keys,
                            borderline drops; about two thirds of the brief).
  check <run-id> ITEM...    batch dedup check. Each ITEM is classified:
                              CVE-YYYY-N   → in-window entries carrying it, every
                                             store entry carrying it, and the
                                             state/cves_seen.json record
                              http(s)://…  → every store entry citing that URL
                              anything else → registry resolution (key, name,
                                             alias; tombstones followed) plus
                                             in-window entries whose entity
                                             keys, title or headline match
                            A matched in-window entry prints its full record
                            (summary, last development, actions), so the full
                            file is never needed. `--file F` reads one item per
                            line. Exit 0 always; "NO MATCH" lines are the signal.
                            A name that an active `scope_exclusions` rule of
                            the org profile covers also prints one
                            `SCOPE <rule-id>` line: a hint, never a decision.
  entity NAME...            registry resolution only (same as the name branch
                            of `check`, no run id needed).
  unkeyed [--min N]         actor designations (APT28, UNC6508, Storm-2561,
                            TA569, Earth Estries, Chatty Spider, NoName057(16)
                            and the other vendor naming schemes) that N or more
                            entries name (default 2) and no registry key, name
                            or alias carries, each with the entries naming it.
                            The audit's entity hygiene registers each one or
                            adds it as an alias (v4.78).

Built on work/<run-id>/prior_coverage.json (tools/build_prior_coverage.py),
state/cves_seen.json, entities/registry.yaml and the entry store.

Usage:
    python3 tools/coverage_lookup.py brief <run-id> [--drops-days 3]
    python3 tools/coverage_lookup.py check <run-id> CVE-2026-1234 "Volt Typhoon" https://… [--file F]
    python3 tools/coverage_lookup.py entity "UNC6240" "Scattered Spider"
    python3 tools/coverage_lookup.py unkeyed [--min 2]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "tools"))
import cadence  # noqa: E402
import content_model as cm  # noqa: E402

WORK_DIR = ROOT / "work"
CVES_SEEN = ROOT / "state" / "cves_seen.json"
CVE_RE = re.compile(r"^CVE-\d{4}-\d{4,}$", re.I)
CVE_ANY_RE = re.compile(r"\bCVE-\d{4}-\d{4,}\b", re.I)
DROP_RE = re.compile(r"borderline-drop:\s*(.+)")


def _clip(text, n: int) -> str:
    s = " ".join(str(text or "").split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(text or "").lower()).strip()


def _norm_url(url: str) -> str:
    """A page's identity: scheme, `www.` and a trailing slash dropped, lower
    case, the query kept. A route fragment (`#/posts/13298`, `#!/...`) names
    the page on a hash-router site and stays, any other fragment is an anchor
    and goes (v4.114: every NCSC.ch security hub post matched every entry
    citing any hub post). `plan_sweep` and `claim` use it too."""
    u = str(url or "").strip()
    u = re.sub(r"^https?://(www\.)?", "", u, flags=re.I)
    base, _, frag = u.partition("#")
    base = base.rstrip("/")
    if frag.startswith(("/", "!/")):
        base += "#" + frag.lstrip("!").rstrip("/")
    return base.lower()


def load_coverage(run_id: str) -> dict:
    path = WORK_DIR / run_id / "prior_coverage.json"
    if not path.is_file():
        raise SystemExit(f"coverage_lookup: {path} missing — run "
                         f"`python3 tools/build_prior_coverage.py {run_id} 14` first")
    return json.loads(path.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# brief
# ---------------------------------------------------------------------------

def _brief_line(r: dict) -> str:
    cves = r.get("cves") or []
    ents = r.get("entities") or []
    cve_s = ",".join(cves[:6]) + (f" +{len(cves) - 6}" if len(cves) > 6 else "")
    ent_s = ",".join(ents[:5]) + (f" +{len(ents) - 5}" if len(ents) > 5 else "")
    when = str(r.get("last_changed_at") or r.get("updated_at") or r.get("discovered_at") or "")
    when = when[:16].replace("T", " ")
    parts = [
        r.get("id") or "?",
        f"{r.get('kind') or '?'}/{r.get('priority') or '?'}"
        + (" DEEP" if r.get("deep_dive") else ""),
        f"act {when}" + (f" ({r.get('update_count')} rec)" if r.get("update_count") else ""),
        _clip(r.get("headline") or r.get("title"), 170),
    ]
    if cve_s:
        parts.append("CVE " + cve_s)
    if ent_s:
        parts.append("ent " + ent_s)
    if r.get("actions"):
        parts.append(f"actions {len(r['actions'])}")
    dev = r.get("last_development") or {}
    if dev.get("summary"):
        parts.append(f"last dev {str(dev.get('at') or '')[:10]}: {_clip(dev.get('summary'), 150)}")
    return " | ".join(parts)


def _research_line(r: dict) -> str:
    """The research agents' view of one entry: enough to recognise a story on a
    title (headline, CVEs, entity keys), none of what only composition needs
    (the id, kind and priority, actions, the latest development: v4.43 cut the
    id and kind, a fifth of each line, which every research call re-read).
    `check` prints the full record, the id an `update-of` names included."""
    cves = r.get("cves") or []
    ents = r.get("entities") or []
    parts = [_clip(r.get("headline") or r.get("title"), 110)]
    if cves:
        parts.append(",".join(cves[:3]) + (f" +{len(cves) - 3}" if len(cves) > 3 else ""))
    if ents:
        parts.append(",".join(ents[:2]) + (f" +{len(ents) - 2}" if len(ents) > 2 else ""))
    return " | ".join(parts)


def recent_drops(today: str, days: int) -> list:
    """`borderline-drop:` lines from intel run records of the last `days` days,
    newest first, as (run_id, text). Lets research agents skip an item an
    earlier fire already judged and dropped, unless something changed."""
    try:
        anchor = datetime.strptime(today, "%Y-%m-%d")
    except ValueError:
        return []
    cutoff = (anchor - timedelta(days=days)).strftime("%Y-%m-%d")
    out = []
    runs_dir = ROOT / "runs"
    if not runs_dir.is_dir():
        return out
    for day_dir in sorted(runs_dir.iterdir(), reverse=True):
        if not day_dir.is_dir() or not (cutoff <= day_dir.name <= today):
            continue
        for path in sorted(day_dir.glob("*.md"), reverse=True):
            if "-intel" not in path.name:
                continue
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                m = DROP_RE.search(line)
                if m:
                    out.append((path.stem, _clip(m.group(1), 900)))
    return out


def drop_days(run_id: str, days: int) -> int:
    """`days` of drops, longer after a pause: the last fire's drops stay in
    view however long ago it ran (tools/cadence.py)."""
    now = cadence.run_time(run_id)
    return cadence.stretch_days(days, now, root=ROOT) if now else days


def _drop_subject(text: str, limit: int = 160) -> str:
    """The part of a `borderline-drop: <subject> — <reason>` line before the
    reason, with any CVE id the reason names that the subject lacks."""
    subject = text.split(" — ", 1)[0].strip()
    cves = [c for c in dict.fromkeys(c.upper() for c in CVE_ANY_RE.findall(text))
            if c not in subject.upper()]
    if cves:
        subject += " [" + ", ".join(cves[:4]) + (f" +{len(cves) - 4}" if len(cves) > 4 else "") + "]"
    return _clip(subject, limit)


def earlier_drop(item: str, drops: list) -> list[str]:
    """The last drop of a CVE that is older than the borderline lines above, from state/cve_history.jsonl, or the
    fire in which the entry rule of the CVE stream admitted it after that drop."""
    cve = item.strip().upper()
    if cve.startswith("GHSA-"):
        cve = "GHSA" + cve[4:].lower()
    try:
        rows = (ROOT / "state" / "cve_history.jsonl").read_text(encoding="utf-8").splitlines()
        events = next((json.loads(r)["events"] for r in rows if r.startswith('{"id":"' + cve + '"')), [])
        if events and (word := [e for e in events if e["what"] in ("lead", "returned", "admitted", "dropped")]) and word[-1]["what"] == "admitted":
            return [f"  ADMITTED in {word[-1]['run']} (rule: {word[-1]['why']}): it gets an entry without triage (prompts/rule-admitted.md). "
                    f"All of it: python3 tools/vuln.py history {cve}"]
        done = [e for e in events if e["what"] == "dropped" and e["run"] not in {rid for rid, _ in drops}]
        return [f"  DROPPED by {done[-1]['run']} (reason: {done[-1]['why']}, reopen only when it no longer holds): "
                f"{done[-1]['note']}. All of it: python3 tools/vuln.py history {cve}"] if done else []
    except (OSError, ValueError, KeyError, TypeError):
        return []


def stream_row(run_id: str, item: str) -> list[str]:
    """The due finding or the lead of this fire's CVE stream that holds the id: its agent (S8) researches it."""
    cve = item.strip().upper()
    try:
        doc = json.loads((ROOT / "work" / run_id / "cve-stream.json").read_text(encoding="utf-8"))
        for due in [*(doc.get("due") or []), *(doc.get("due_carried") or [])]:
            if cve in (str(c).upper() for c in due["cves"]):
                return [f"  DUE FINDING {due['id']} of this fire's CVE stream: it gets an entry without triage (prompts/rule-admitted.md), S8 researches it"]
        for lead in doc.get("leads") or []:
            if cve in (str(c["id"]).upper() for c in lead["cves"]):
                return [f"  LEAD {lead['id']} of this fire's CVE stream, S8 researches it"]
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        pass
    return []


def drop_matches(item: str, drops: list) -> list[str]:
    """Recent borderline drops naming a candidate: by CVE id or URL, or for a
    name by the whole name or every word of it (three letters or more)."""
    low = item.lower()
    words = [w for w in re.findall(r"[a-z0-9][a-z0-9.+-]{2,}", low)]
    out = []
    for rid, text in drops:
        t = text.lower()
        if CVE_RE.fullmatch(item.strip()):
            hit = re.search(re.escape(low.strip()) + r"(?!\d)", t) is not None
        elif re.match(r"^https?://", item, re.I):
            hit = low.strip() in t
        else:
            hit = low in t or (len(words) > 0 and all(w in t for w in words))
        if hit:
            out.append(f"  DROPPED by {rid} (borderline-drop, reopen only when the reason no longer holds): {text}")
    if len(out) > 1:
        # v4.89: a note like "the fifth fire to drop this thread" took the
        # 2026-12-07 verifier several greps over earlier run records
        rids = [ln.split("DROPPED by ", 1)[1].split(" ", 1)[0] for ln in out]
        out.insert(0, f"  DROPPED {len(out)} times by the fires of the drop window ({', '.join(rids)}, newest "
                      "first), each line below with its reason")
    return out


_MONTHS_DAYS = {"january", "february", "march", "april", "june", "july", "august", "september",
                "october", "november", "december", "monday", "tuesday", "wednesday", "thursday",
                "friday", "saturday", "sunday"}
_NAME_WORD_RE = re.compile(r"(?<![.!?:]\s)\b([A-Za-z][A-Za-z0-9-]{4,})\b")
_BODY_NOISE_RE = re.compile(r"\]\([^)]*\)|https?://\S+|`[^`]*`|\b[\w.]+(?:-[\w.]+){2,}\b")


_BRAND_KINDS = {"product", "tool", "malware"}


def _coined(name: str) -> list[str]:
    """The tokens of a name that are coined rather than ordinary words: an
    inner capital (pCloud, TeamCity), letters mixed with digits
    (CyberAv3ngers), or capitals inside a name that is not all capitals
    (ZOHOMURK in "Mustang Panda ZOHOMURK", never BRONZE in "BRONZE
    SANDCASTLE")."""
    toks = re.findall(r"[A-Za-z0-9]+", name)
    styled = all(t.isupper() or t.isdigit() for t in toks)
    return [t for t in toks
            if re.search(r"[a-z][A-Z]", t)
            or (re.search(r"[A-Za-z]", t) and re.search(r"\d", t))
            or (t.isupper() and len(t) >= 5 and not styled)]


def _as_list(value) -> list:
    if isinstance(value, list):
        return value
    if isinstance(value, str) and value.startswith("["):
        return re.findall(r"'([^']+)'", value)
    return []


_CVES_FM_RE = re.compile(r"^\s+- id: (CVE-\d{4}-\d{4,})\s*$", re.MULTILINE)
_LEAK_CLAIM_RE = re.compile(
    r"^.+?\s(?:claims|claimed|revendique|rivendica|reivindica)\s+(.+)$", re.IGNORECASE)


_URL_HOST_RE = re.compile(r"https?://([^/\s)\]>\"']+)")


def _host(url: str) -> str:
    m = _URL_HOST_RE.match(str(url or "").strip())
    host = m.group(1).lower() if m else ""
    return host[4:] if host.startswith("www.") else host


def _iso(value) -> str:
    """An item date as ISO text: news-search items carry RFC 822 dates
    ("Sat, 05 Dec 2026 09:30:00 GMT"), probe items ISO ones."""
    text = str(value or "").strip()
    if not text or re.match(r"^\d{4}-\d\d-\d\d", text):
        return text
    try:
        from email.utils import parsedate_to_datetime  # noqa: PLC0415
        dt = parsedate_to_datetime(text)
    except (TypeError, ValueError, IndexError):
        return ""
    if dt.tzinfo is not None:
        from datetime import timezone as _tz  # noqa: PLC0415
        dt = dt.astimezone(_tz.utc)
    return dt.strftime("%Y-%m-%dT%H:%MZ")


def cover_noter(run_id: str, root: Path = ROOT, *, coverage: dict | None = None):
    """A function (entry id, item link, item date) -> the note a `[covered? …]`
    mark carries for that entry (v4.122): whether the entry already cites the
    item's publisher, and whether the item is dated after the entry's last
    update. A covered story whose publisher the entry never cited, or that
    came out after the entry last moved, may hold a delta; the 2026-12-13 S1
    and S3 grepped entries to learn that SOCRadar, watchTowr and 0patch did."""
    if coverage is None:
        try:
            coverage = load_coverage(run_id) if (WORK_DIR / run_id / "prior_coverage.json").is_file() else {}
        except (SystemExit, ValueError):
            coverage = {}
    updated = {str(r.get("id")): str(r.get("updated_at") or r.get("discovered_at") or "")
               for r in (coverage or {}).get("records") or [] if isinstance(r, dict)}
    hosts: dict[str, set] = {}

    def cited(entry_id: str) -> set:
        if entry_id not in hosts:
            try:
                text = (root / "entries" / f"{entry_id}.md").read_text(encoding="utf-8")
            except OSError:
                text = ""
            hosts[entry_id] = {_host(m.group(0)) for m in _URL_HOST_RE.finditer(text)}
        return hosts[entry_id]

    def note(entry_id: str, link: str, published: str) -> str:
        parts = []
        host = _host(link)
        if host and host not in ("news.google.com",):
            parts.append("publisher cited" if host in cited(entry_id) else "publisher not cited")
        last, when = updated.get(entry_id, ""), _iso(published)
        if last and len(when) >= 10:
            later = when[:16] > last[:16] if len(when) >= 16 else when[:10] > last[:10]
            parts.append("dated after its last update" if later else "older than its last update")
        return f" ({', '.join(parts)})" if parts else ""
    return note


def title_matcher(run_id: str, root: Path = ROOT, *, coverage: dict | None = None,
                  registry: dict | None = None):
    """A function title, link -> [(term, entry id)] naming the in-window
    entries a probe item's title or link points at: a CVE id, a whole
    registry name or alias of an entry's entity key, or a distinctive single
    word of one (v4.69). A single word counts only when few registry records
    carry it (a product family, never a vendor every record names) and the
    entry store writes it capitalized nearly every time, so a product name
    (TeamCity, PingIDM, Acronis) counts and a word that merely sits in an
    alias ("government", "fuite") does not. Product, tool and malware names
    lend any such word. Actor, campaign, incident, report, trend and policy
    names are descriptive ("attack on French supermarkets", "BRONZE
    SANDCASTLE"), so they lend only a coined token (pCloud, CyberAv3ngers),
    held to the entry's title when a product, tool or malware name carries it
    too, and otherwise count only as whole names. Any single word must be
    rare in the entries older than the window (about one in a hundred), which
    keeps platforms out (PowerShell, Kubernetes) and lets a story the
    window's entries carry many times (ARTEX) through. A
    product, tool, malware or actor term points at an entry only when that
    entry's title or headline names it, so an entry that lists Red Hat
    Enterprise Linux among the affected platforms is not the story of every
    RHEL headline (v4.71, refined in v4.73). A plain word that only follows
    a vendor in its names (Comet of GL.iNet Comet KVM) marks only beside
    another word of such a name (v4.75). A pointer for
    the agent, never a
    verdict: a covered story can carry a development the entry lacks. On the
    2026-12-06 fire S3 spent most of its calls proving that seven of eight
    lab notes and six news items were covered stories."""
    if coverage is None:
        try:
            coverage = load_coverage(run_id) if (WORK_DIR / run_id / "prior_coverage.json").is_file() else None
        except (SystemExit, ValueError):
            coverage = None
    if not coverage:
        return lambda title, link="": []
    registry = cm.load_registry() if registry is None else registry
    labels: dict[str, set] = {}
    word_records: dict[str, int] = {}
    singles: dict[str, set] = {}
    product_words: set = set()
    whole_names: set = set()
    coined_words: set = set()
    lead_words: set = set()
    for key, ent in registry.items():
        if not isinstance(ent, dict) or ent.get("merged_into"):
            continue
        raw = [x for x in [ent.get("name")] + list(ent.get("aliases") or []) if isinstance(x, str)]
        names = {_norm(x) for x in raw}
        names.discard("")
        labels[key] = names
        whole_names |= names
        lead_words |= {n.split()[0] for n in names}
        coined_words |= {t.lower() for x in raw for t in _coined(x)}
        for w in {w for n in names for w in n.split()}:
            word_records[w] = word_records.get(w, 0) + 1
        if key.split(":", 1)[0] in _BRAND_KINDS:
            singles[key] = {w for n in names for w in n.split()}
            product_words |= singles[key]
        else:
            singles[key] = {t.lower() for x in raw for t in _coined(x)}
    cap: dict[str, int] = {}
    low: dict[str, int] = {}
    docs: dict[str, int] = {}
    n_entries = 0
    in_window = {r.get("id") for r in coverage.get("records") or []}
    older_cves: dict[str, set] = {}
    for path in (root / "entries").glob("*/*.md"):
        n_entries += 1
        text = path.read_text(encoding="utf-8", errors="replace")
        head, sep, body = text.partition("\n---")
        eid = f"{path.parent.name}/{path.stem}"
        if eid not in in_window:
            for c in _CVES_FM_RE.findall(head):
                older_cves.setdefault(c.upper(), set()).add(eid)
        text = _BODY_NOISE_RE.sub(" ", body if sep else text)
        here = set()
        for m in _NAME_WORD_RE.finditer(text):
            w = m.group(1)
            bucket = cap if any(ch.isupper() for ch in w) else low
            bucket[w.lower()] = bucket.get(w.lower(), 0) + 1
            here.add(w.lower())
        # a word many older entries use is a platform (PowerShell, Kubernetes);
        # the window's own entries do not count, so a story many recent
        # entries carry (ARTEX) is not mistaken for one
        if f"{path.parent.name}/{path.stem}" not in in_window:
            for w in here:
                docs[w] = docs.get(w, 0) + 1
    max_docs = max(8, n_entries // 100)

    def name_like(w: str) -> bool:
        c, lo = cap.get(w, 0), low.get(w, 0)
        return c >= 2 and lo <= 0.1 * (c + lo) and w not in _MONTHS_DAYS

    cves: dict[str, set] = {}
    terms: dict[str, set] = {}
    # a word lent by a longer name -> the other words of each name that lent it
    cowords: dict[str, list] = {}
    for r in coverage.get("records") or []:
        for c in _as_list(r.get("cves")):
            cves.setdefault(c.upper(), set()).add(r["id"])
        ident = f" {_norm(str(r.get('title') or '') + ' ' + str(r.get('headline') or ''))} "
        for key in _as_list(r.get("entities")):
            story = key.split(":", 1)[0] not in _BRAND_KINDS | {"actor"}
            for name in labels.get(key, ()):
                words = name.split()
                found = []  # (term, needs the entry's title or headline to name it)
                if len(name) >= 5 and (len(words) >= 3 or any(word_records.get(w, 0) < 3 for w in words)):
                    found.append((name, not story))
                for w in words:
                    if not (w in singles.get(key, ()) and len(w) >= 5 and not w.isdigit()
                            and word_records.get(w, 0) <= 6 and name_like(w)):
                        continue
                    # a coined token of a descriptive name that a product
                    # carries too (pCloud, SoftwareOK, ARTEX) is held to the
                    # title like the product's own word
                    if docs.get(w, 0) <= max_docs:
                        found.append((w, not story or w in product_words))
                for term, gated in found:
                    if not gated or f" {term} " in ident:
                        terms.setdefault(term, set()).add(r["id"])
                        if term != name:
                            cowords.setdefault(term, []).append(set(words) - {term})

    # the coverage records run newest activity first: a term several entries
    # carry names the most recently active ones first
    order = {r.get("id"): i for i, r in enumerate(coverage.get("records") or [])}

    def recency(entry_id: str) -> tuple:
        return (order.get(entry_id, len(order)), entry_id)

    def match(title: str, link: str = "") -> list[tuple[str, str]]:
        out: list[tuple[str, str]] = []
        for c in sorted({m.upper() for m in CVE_ANY_RE.findall(f"{title} {link}")}):
            out += [(c, e) for e in sorted(cves.get(c, ()), key=recency)]
            if not cves.get(c):
                # an entry older than the coverage window carries the CVE: a
                # development is an update record on it (v4.82: the 12-05
                # fire's S1 slice listed Huntback's analysis of the Zimbra
                # CVE-2026-73570 kit unmarked, the 2026-08-20 entry outside
                # the window, and it reached no entry until the audit)
                out += [(f"{c} (older entry)", e) for e in sorted(older_cves.get(c, ()), reverse=True)[:1]]
        padded = f" {_norm(title)} "
        # a leak-site claim ("<group> claims <victim>") is a story about its
        # victim: the group's name points at an entry about an earlier victim,
        # so only the words after the verb count (2026-12-06 audit: "Booba
        # Project claims The Dureco AG" was marked as the Booba water-plant
        # entry)
        claim = _LEAK_CLAIM_RE.match(title.strip())
        scope = f" {_norm(claim.group(1))} " if claim else padded
        for term in sorted(terms, key=len, reverse=True):
            if f" {term} " not in scope:
                continue
            # a plain word that only ever follows a vendor in its names
            # ("Comet" of "GL.iNet Comet KVM", "Conductor" of "Juniper Session
            # Smart Conductor") is an ordinary word or another vendor's product
            # on its own, so it needs another word of such a name beside it.
            # A leading word (Acronis, Synology), a coined one (vCenter) and a
            # one-word name stand alone (v4.75)
            if (term in cowords and term not in whole_names and term not in coined_words
                    and term not in lead_words
                    and not any(f" {c} " in padded for cw in cowords[term] for c in cw)):
                continue
            out += [(term, e) for e in sorted(terms[term], key=recency)]
        seen, uniq = set(), []
        for term, e in out:
            if e not in seen:
                seen.add(e)
                uniq.append((term, e))
        return uniq
    return match


def cmd_brief(args) -> int:
    doc = load_coverage(args.run_id)
    recs = doc.get("records") or []
    lines = [
        f"# Prior coverage brief — {args.run_id} — {len(recs)} entries active in the last "
        f"{doc.get('window_days')} days, newest activity first",
        "# Format: id | kind/priority | last activity | headline | CVEs | entity keys | "
        "do-now actions | latest development.",
        "# A candidate matching a CVE, entity key or story here is an update record on that "
        "entry or nothing. Full record of a match: "
        f"`python3 tools/coverage_lookup.py check {args.run_id} <CVE|name|URL>`.",
        "",
    ]
    lines += [_brief_line(r) for r in recs]
    dd = doc.get("deep_dive_history") or []
    lines += ["", f"## Deep dives, last 30 days ({len(dd)})"]
    lines += [f"{d.get('date')} {d.get('deep_dive_category') or '-'} {d.get('id')}" for d in dd] or ["none"]
    span = drop_days(args.run_id, args.drops_days)
    drops = recent_drops(doc.get("today") or args.run_id[:10], span)
    lines += ["", f"## Borderline drops of the last {span} days' intel fires "
              "(do not re-research unless the stated reason no longer holds)"]
    lines += [f"{rid}: {text}" for rid, text in drops] or ["none"]
    text = "\n".join(lines) + "\n"
    out = WORK_DIR / args.run_id / "prior_coverage_brief.md"
    out.write_text(text, encoding="utf-8")
    # v4.31: research agents carry their read through every later request, so
    # they get the slim view (about 60 % of the full brief) and look matches up.
    rlines = [
        f"# Coverage for research — {args.run_id} — {len(recs)} entries active in the last "
        f"{doc.get('window_days')} days. Format: headline | CVEs | entity keys.",
        "# Anything close to a line here: `python3 tools/coverage_lookup.py check "
        f"{args.run_id} <CVE|name|URL>` prints the full record and its id. A match is an update-of or a drop.",
        "",
    ] + [_research_line(r) for r in recs]
    rlines += ["", f"## Borderline drops of the last {span} days' intel fires "
               "(subject only: `check <CVE|name>` prints the reason and the reopen condition. "
               "Do not re-research unless the stated reason no longer holds)"]
    # v4.52: the subject only. A 300-character cut lost the reopen condition on
    # more than a tenth of the lines (v4.35), so the reason is never cut: `check`
    # prints it whole on a match, and every candidate goes through `check`
    # anyway. The main agent's brief keeps the full lines (Phase 0 step 2
    # judges which thin-evidence drop to re-check).
    rlines += [f"{rid}: {_drop_subject(t)}" for rid, t in drops] or ["none"]
    rtext = "\n".join(rlines) + "\n"
    rout = WORK_DIR / args.run_id / "prior_coverage_brief.research.md"
    rout.write_text(rtext, encoding="utf-8")
    if args.quiet:
        print(f"brief: {len(recs)} records, {len(text)} chars ≈ {len(text) // 4} tokens → {out}")
        print(f"brief: research view {len(rtext)} chars ≈ {len(rtext) // 4} tokens → {rout}")
    else:
        sys.stdout.write(text)
    return 0


# ---------------------------------------------------------------------------
# check / entity
# ---------------------------------------------------------------------------

class Index:
    def __init__(self, run_id: str | None):
        self.coverage = load_coverage(run_id) if run_id else {"records": []}
        self.window = {r["id"]: r for r in self.coverage.get("records") or []}
        self._entries = None
        self._registry = None
        self._cves_seen = None

    @property
    def entries(self) -> list:
        if self._entries is None:
            self._entries = cm.collect_entries()
        return self._entries

    @property
    def registry(self) -> dict:
        if self._registry is None:
            self._registry = cm.load_registry()
        return self._registry

    @property
    def cves_seen(self) -> dict:
        if self._cves_seen is None:
            try:
                doc = json.loads(CVES_SEEN.read_text(encoding="utf-8"))
                self._cves_seen = {c.get("id", "").upper(): c for c in doc.get("cves") or []
                                   if isinstance(c, dict)}
            except (OSError, ValueError):
                self._cves_seen = {}
        return self._cves_seen

    def resolve_names(self, name: str) -> list:
        """Registry records whose key, name or alias matches `name` exactly
        (normalised), else whose name/alias contains it as a whole phrase."""
        q = _norm(name)
        if not q:
            return []
        exact, partial = [], []
        for key, ent in self.registry.items():
            if not isinstance(ent, dict):
                continue
            labels = [key, key.split(":", 1)[-1], ent.get("name")] + list(ent.get("aliases") or [])
            normed = [_norm(x) for x in labels if isinstance(x, str)]
            if q in normed:
                exact.append(key)
            elif len(q) >= 4 and any(f" {q} " in f" {n} " for n in normed):
                partial.append(key)
        return exact or partial[:8]

    def name_collisions(self, name: str, keys: list) -> list:
        """Live records outside `keys` that carry `name` as a whole word in a
        longer name or alias ("Falcon" in "CrowdStrike Falcon" and "Falcon
        C2" while the exact match is an alias of an actor), and records that
        list it in `ambiguous_labels`. A bare `name` in an entry could mean
        any of them (v4.116: F15 findings of 2026-11-12 and 2026-12-07)."""
        q = _norm(name)
        if len(q) < 3:
            return []
        keys = set(keys)

        def ambiguous_of(ent: dict) -> bool:
            return q in {_norm(x) for x in (ent.get("ambiguous_labels") or []) if isinstance(x, str)}
        out = []
        for key, ent in self.registry.items():
            if key in keys or not isinstance(ent, dict) or ent.get("merged_into"):
                continue
            # a record about the match is no collision: an edge to it, or an
            # incident, campaign, report, trend or policy whose name carries it
            if any(isinstance(r, dict) and r.get("to") in keys for r in (ent.get("relations") or [])):
                continue
            if any(isinstance(r, dict) and r.get("to") == key
                   for k in keys for r in ((self.registry.get(k) or {}).get("relations") or [])):
                continue
            kind = key.split(":", 1)[0]
            if kind in ("incident", "campaign", "report", "trend", "policy") and not ambiguous_of(ent):
                continue
            # a product line and its editions share their names by design
            if kind == "product" and all(k.split(":", 1)[0] == "product" for k in keys):
                continue
            labels = [ent.get("name")] + list(ent.get("aliases") or [])
            normed = [_norm(x) for x in labels if isinstance(x, str)]
            if ambiguous_of(ent) or any(f" {q} " in f" {n} " for n in normed):
                out.append(key)
        return out[:8]


# A name that many in-window entries carry (ARTEX had eight on 2026-12-06)
# prints this many whole, the most relevant first, and a line for each other.
NAME_FULL_RECORDS = 3


def _short_record(r: dict, why: str) -> list:
    return [f"  IN-WINDOW {r['id']} ({r.get('kind')}/{r.get('priority')}, last activity "
            f"{r.get('last_changed_at')}) {why}: {_clip(r.get('title'), 160)}"]


def _full_record(r: dict, printed: set | None = None) -> list:
    """An in-window entry's record, whole the first time a `check` call prints
    it and as a pointer after that (the S1 dedup check of 2026-12-06 printed
    the same ARTEX records once per name it was given, 20,000 characters the
    agent then carried through 61 calls)."""
    if printed is not None:
        if r["id"] in printed:
            return _short_record(r, "printed above")
        printed.add(r["id"])
    out = [f"  IN-WINDOW {r['id']} ({r.get('kind')}/{r.get('priority')}, "
           f"last activity {r.get('last_changed_at')}, {r.get('update_count')} records)",
           f"    title: {r.get('title')}",
           f"    summary: {_clip(r.get('summary'), 1200)}"]
    dev = r.get("last_development")
    if dev:
        out.append(f"    last development {dev.get('at')}: {_clip(dev.get('summary'), 600)}")
    last = r.get("last_update")
    if last and last != dev and last.get("at") != (dev or {}).get("at"):
        out.append(f"    last record ({last.get('type')}) {last.get('at')}: {_clip(last.get('summary'), 300)}")
    if r.get("cves"):
        out.append(f"    cves: {', '.join(r['cves'])}")
    if r.get("entities"):
        out.append(f"    entities: {', '.join(r['entities'])}")
    for a in r.get("actions") or []:
        out.append(f"    action: {_clip(a, 300)}")
    if r.get("primary_source_url"):
        out.append(f"    primary: {r['primary_source_url']}")
    return out


def _window_cutoff(idx: Index) -> str:
    today, days = idx.coverage.get("today"), idx.coverage.get("window_days")
    try:
        anchor = datetime.strptime(str(today), "%Y-%m-%d")
        return (anchor - timedelta(days=int(days))).strftime("%Y-%m-%d")
    except (TypeError, ValueError):
        return ""


def check_cve(idx: Index, cve: str, printed: set | None = None) -> list:
    cve = cve.upper()
    out = [f"{cve}:"]
    hits = [r for r in idx.window.values() if cve in [c.upper() for c in r.get("cves") or []]]
    by_id = {e["id"]: e for e in idx.entries}

    def status(e: dict | None) -> str:
        # v4.87: the entry's own cves[].status for this CVE, which a KEV
        # disposition turns on (PD-13), printed beside the record.
        for c in (e or {}).get("cves") or []:
            if isinstance(c, dict) and str(c.get("id", "")).upper() == cve:
                st = c.get("status")
                st = ", ".join(str(x) for x in st) if isinstance(st, list) else str(st or "none")
                return f"    {cve} status in this entry: {st}"
        return ""

    for r in hits:
        out += _full_record(r, printed)
        if status(by_id.get(r["id"])):
            out.append(status(by_id.get(r["id"])))
    store = [e for e in idx.entries if e["id"] not in idx.window and cve in
             [str(c.get("id", "")).upper() for c in e.get("cves") or [] if isinstance(c, dict)]]
    cutoff = _window_cutoff(idx)
    for e in store:
        act = cm.entry_activity_ts(e) or ""
        why = ("outside the window" if cutoff and act[:10] < cutoff
               else "written after this fire's index was built")
        out.append(f"  STORE {e['id']} ({e.get('kind')}/{e.get('priority')}, last activity "
                   f"{act}, {why}) — an update record on it, not a new entry")
        if status(e):
            out.append(status(e))
    # An entry that names the CVE in its text without listing it in cves[]
    # (a related or chained bug) is the likeliest home for a later story on it.
    listed = {r.get("id") for r in hits} | {e["id"] for e in store}
    pat = re.compile(r"(?<![\w-])" + re.escape(cve) + r"(?!\d)", re.IGNORECASE)
    named = [e for e in idx.entries if e["id"] not in listed and pat.search(
        " ".join(str(e.get(k) or "") for k in ("title", "headline", "summary", "body")))]
    named.sort(key=lambda e: (cm.entry_activity_ts(e) or "", e["id"]), reverse=True)
    for e in named[:3]:
        tag = "IN-WINDOW" if e["id"] in idx.window else "STORE"
        out.append(f"  NAMED {tag} {e['id']} ({e.get('kind')}/{e.get('priority')}, last activity "
                   f"{cm.entry_activity_ts(e)}) names it in its text without listing it: an update "
                   "record there if the candidate is that story, a references[] link if it is distinct")
    if len(named) > 3:
        out.append(f"  NAMED and {len(named) - 3} more entries")
    seen = idx.cves_seen.get(cve)
    if seen:
        out.append(f"  cves_seen: first {seen.get('first_seen')} last {seen.get('last_seen')} — "
                   f"{_clip(seen.get('title'), 200)}")
    if len(out) == 1:
        out.append("  NO MATCH (not in any entry, not in cves_seen)")
    return out


def check_url(idx: Index, url: str, printed: set | None = None) -> list:
    """The entries citing a URL: an in-window one's full record (a pointer
    once the call printed it), an older one as a line."""
    key = _norm_url(url)
    out = [f"{url}:"]
    for e in idx.entries:
        cited = [s.get("url") for s in e.get("sources") or [] if isinstance(s, dict)]
        if any(_norm_url(u) == key for u in cited if u):
            if e["id"] in idx.window:
                out += _full_record(idx.window[e["id"]], printed)
            else:
                out.append(f"  STORE {e['id']} cites it ({e.get('kind')}/{e.get('priority')}, "
                           f"last activity {cm.entry_activity_ts(e)})")
    if len(out) == 1:
        out.append("  NO MATCH (no entry cites this URL)")
    return out


def check_name(idx: Index, name: str, with_window: bool = True,
               printed: set | None = None) -> list:
    out = [f"{name!r}:"]
    keys = idx.resolve_names(name)
    canon = []
    for k in keys:
        ent = idx.registry.get(k) or {}
        target = cm.resolve_entity_key(idx.registry, k)
        tomb = f" → merged into {target}" if target != k else ""
        aliases = ", ".join(str(a) for a in (ent.get("aliases") or [])[:8])
        out.append(f"  REGISTRY {k}{tomb} — {ent.get('name')}"
                   + (f" (aliases: {aliases})" if aliases else "")
                   + (f" — {_clip(ent.get('summary'), 220)}" if ent.get("summary") else ""))
        canon.append(target)
    collide = []
    for k in (idx.name_collisions(name, set(keys) | set(canon)) if keys else []):
        ent = idx.registry.get(k) or {}
        collide.append(f"  SHARES THE NAME {k} — {ent.get('name')}"
                       + (f" — {_clip(ent.get('summary'), 120)}" if ent.get("summary") else ""))
    if collide:
        collide.append("  A bare name in an entry could mean any record above: key the one the source "
                       "describes, and say which one it is where a reader could take it for another.")
    if not with_window and canon:
        # v4.55: the entries that carry the key, newest activity first, with
        # their paths, so an agent never greps the store to find one (an S2
        # spent three calls at 180K context on `ls` and `grep -r`, 2026-12-02).
        aliases = cm.product_alias_index(idx.registry)

        def carries(e: dict) -> bool:
            if any(k in (e.get("entities") or []) for k in canon):
                return True
            # v4.150: products resolve from affected_products[] at render time
            return any(k.startswith("product:") for k in canon) and any(
                cm.product_key(str(x), aliases) in canon for x in e.get("affected_products") or [])

        hits = [e for e in idx.entries if carries(e)]
        hits.sort(key=lambda e: cm.entry_activity_ts(e) or "", reverse=True)
        for e in hits[:5]:
            out.append(f"  ENTRY {e.get('path')} · {(cm.entry_activity_ts(e) or '')[:10]}"
                       f" · {_clip(e.get('title'), 120)}")
        if len(hits) > 5:
            out.append(f"  … {len(hits) - 5} older entries carry it")
    if with_window:
        q = _norm(name)
        hits = []
        for r in idx.window.values():
            by_key = any(k in (r.get("entities") or []) or k in (r.get("products") or []) for k in canon)
            hit = by_key
            if not hit and len(q) >= 4:
                hay = " " + _norm(f"{r.get('title')} {r.get('headline')}") + " "
                hit = f" {q} " in hay
            if hit:
                title = " " + _norm(str(r.get("title") or "")) + " "
                names = {q} | {_norm(str((idx.registry.get(k) or {}).get("name") or "")) for k in canon}
                names.discard("")
                ents = r.get("entities") or []
                rank = (any(title.startswith(f" {n} ") for n in names),   # the entity's own entry
                        any(f" {n} " in title for n in names),
                        bool(ents) and ents[0] in canon,
                        by_key,
                        str(r.get("last_changed_at") or ""))
                hits.append((rank, r))
        hits.sort(key=lambda t: t[0], reverse=True)
        for i, (_rank, r) in enumerate(hits):
            out += (_full_record(r, printed) if i < NAME_FULL_RECORDS
                    else _short_record(r, "also names it"))
        if len(hits) > NAME_FULL_RECORDS:
            out.append(f"  ({len(hits) - NAME_FULL_RECORDS} more carry it, one line each above: "
                       "read entries/<id>.md for one that fits the candidate better)")
    if len(out) == 1:
        out.append("  NO MATCH (no registry key, name or alias; no in-window entry names it)")
    return out + collide


def _items(args) -> list:
    items = list(args.items or [])
    if getattr(args, "file", None):
        items += [ln.strip() for ln in Path(args.file).read_text(encoding="utf-8").splitlines()
                  if ln.strip() and not ln.lstrip().startswith("#")]
    return items


def scope_rules_for(run_id: str) -> tuple:
    """(module, active rules) of the org profile on the fire's day. A broken
    profile prints one line and never stops a dedup check."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import scope_rules
        day = run_id[:10] if re.match(r"\d{4}-\d{2}-\d{2}", run_id) else None
        return scope_rules, scope_rules.load_rules(now=day)
    except Exception as exc:  # noqa: BLE001
        print(f"scope rules not read: {exc}", file=sys.stderr)
        return None, []


def scope_line(module, rules: list, name: str) -> list:
    """The hint line for a candidate name that a scope rule covers."""
    rule = module.match(rules, [name]) if rules else None
    return ["  " + module.mark(rule)] if rule else []


def cmd_check(args) -> int:
    idx = Index(args.run_id)
    scope, rules = scope_rules_for(args.run_id)
    drops = recent_drops(args.run_id[:10], drop_days(args.run_id, 7))
    printed: set = set()
    for item in _items(args):
        if CVE_RE.match(item):
            lines = check_cve(idx, item, printed)
        elif re.match(r"^https?://", item, re.I):
            lines = check_url(idx, item, printed)
        else:
            lines = check_name(idx, item, printed=printed) + scope_line(scope, rules, item)
        dropped = drop_matches(item, drops)
        known_id = CVE_RE.fullmatch(item.strip()) or re.fullmatch(r"GHSA(?:-\w{4}){3}", item.strip(), re.I)
        print("\n".join(lines + (dropped or (earlier_drop(item, drops) if known_id else [])) + (stream_row(args.run_id, item) if known_id else [])))
    return 0


def cmd_entity(args) -> int:
    idx = Index(None)
    for item in _items(args):
        print("\n".join(check_name(idx, item, with_window=False)))
    return 0


# Vendor actor designations: structured enough to match without false hits.
# A designation only some entries carry as a passing mention is no gap: the
# list starts at two entries (--min).
DESIGNATION_RE = re.compile(
    r"\b(APT ?\d{1,3}|UNC\d{3,5}|Storm-\d{4}|TA\d{3,4}|FIN\d{1,2}|TAG-\d{2,3}|DEV-\d{4}"
    r"|UAC-\d{4}|CL-(?:STA|CRI|UNK)-\d{4}|Earth [A-Z][a-z]+"
    r"|[A-Z][a-z]+ (?:Typhoon|Blizzard|Sleet|Sandstorm|Tempest|Hail|Dust|Panda|Bear|Kitten"
    r"|Chollima|Spider|Jackal|Leopard|Tiger|Buffalo|Ocelot)"
    r"|NoName057\(16\))")


def unkeyed_designations(idx: Index, minimum: int = 2) -> list:
    """(designation, [entry ids]) for every designation `minimum` or more
    entries name in their text and no live registry key, name or alias
    carries as a whole word, most entries first."""
    names = []
    for key, ent in idx.registry.items():
        if not isinstance(ent, dict) or ent.get("merged_into"):
            continue
        names.append(str(key))
        names.append(str(ent.get("name") or ""))
        names.extend(str(a) for a in _as_list(ent.get("aliases")))
    blob = " | ".join(names).lower()
    seen: dict = {}
    for e in idx.entries:
        text = " ".join([str(e.get("title") or ""), str(e.get("headline") or ""),
                         str(e.get("summary") or ""), str(e.get("body") or "")])
        for m in set(DESIGNATION_RE.findall(text)):
            seen.setdefault(re.sub(r"^APT ", "APT", m), set()).add(e["id"])
    out = []
    for name, ids in seen.items():
        if len(ids) < minimum:
            continue
        if re.search(r"(?<![a-z0-9])" + re.escape(name.lower()) + r"(?![a-z0-9])", blob):
            continue
        out.append((name, sorted(ids)))
    return sorted(out, key=lambda t: (-len(t[1]), t[0]))


def cmd_unkeyed(args) -> int:
    rows = unkeyed_designations(Index(None), args.min)
    print(f"unkeyed designations named by {args.min}+ entries: {len(rows)}")
    for name, ids in rows:
        print(f"{name} ({len(ids)} entries)")
        for i in ids:
            print(f"  entries/{i}.md")
    if rows:
        print("Register each one that is an entity in its own right, or add it as an alias of the "
              "record it names (a vendor's name for a tracked actor); attach the entries about it "
              "through each entry's own record. An overlap a source claims is a relation, never an alias.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("brief", help="compact one-line-per-entry coverage view")
    b.add_argument("run_id")
    b.add_argument("--drops-days", type=int, default=3)
    b.add_argument("--quiet", action="store_true", help="write the file, print only its size")
    c = sub.add_parser("check", help="batch dedup check of CVEs, names and URLs")
    c.add_argument("run_id")
    c.add_argument("items", nargs="*")
    c.add_argument("--file")
    e = sub.add_parser("entity", help="registry key/name/alias resolution")
    e.add_argument("items", nargs="*")
    e.add_argument("--file")
    u = sub.add_parser("unkeyed", help="actor designations entries name that the registry lacks")
    u.add_argument("--min", type=int, default=2, help="entries that must name it (default 2)")
    args = ap.parse_args(argv)
    return {"brief": cmd_brief, "check": cmd_check, "entity": cmd_entity,
            "unkeyed": cmd_unkeyed}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())

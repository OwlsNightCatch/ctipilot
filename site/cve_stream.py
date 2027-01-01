"""The page /vulnerabilities/ with its data files under data/vulns/: one row
for every CVE the pipeline reads, what public records say about it and what
became of it.

Reads state/cves/ (the rows, through tools/vuln_rows.py), state/cve_facts/ (the
facts of a CVE beside its row, through tools/vuln_facts.py), state/cve_stream.json
(leads, due findings, reads and sources, written by `tools/vuln.py
stream-close` and `watch`), config/vulnerability-rules.yaml,
config/well-known-products.yaml and,
in an organization's own instance, state/vuln/advisories.json (`tools/vuln.py
update`). Nothing here is reviewed, and nothing is judged here: the page shows
the files' values, links them to the site's pages, and says for every row
whether a published entry exists. What became of a CVE over time is
site/cve_history.py. It never concludes that a product is
unaffected or that a flaw is unused, because the data cannot show either.

  load, load_rows      a state file, None when absent. The rows, and what of them could not be read
  build                the state file plus resolved links -> the leads, reads and advisories the pages show
  build_rows, files    rows, decisions and entries -> the rows of the page, cut into data/vulns/*.json
  load_facts           the facts lines of the listed rows (FACTS_ON_SITE, or of the whole store) -> data/vulns/facts/,
                       parts of their own that the page loads for one CVE id. Shown by vulns.js alone
  render_body          both -> the page's HTML. assets/js/vulns.js filters and loads the parts
  row_cells            one row. vulns.js writes the same markup, site/browser_check.js compares them
  short_row            one lead for the landing page
  standard_names       CPE and package URL of a product page, from config/product-names.yaml
  rule_advisory_html, rule_admission_html
                       the line on an entry that a rule admitted

Pure functions but for the two loaders, no import from build.py (like reader_view.py).
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

import components
import content_model

_TOOLS = str(Path(__file__).resolve().parents[1] / "tools")
if _TOOLS not in sys.path:
    sys.path.append(_TOOLS)
import vuln_known as vk  # noqa: E402  (the list of well-known products, and through it the rules)
import vuln_facts as vfa  # noqa: E402  (the facts of a CVE beside its row)
import vuln_rows as vw  # noqa: E402  (the rows, their files and the status)

PAGE_DAYS = 7          # the page opens on what was decided in these days
KEEP_DAYS = 90         # days of rows on the site
# Which facts lines of state/cve_facts/ the site publishes. "listed": the line of every row that stands in a row part,
# so the facts follow the window of the rows (about 70 MiB once the window is full, and flat from then on). "all": every
# line of the store, which grows without an end (about 261 MiB after 12 months). The one place to switch it.
FACTS_ON_SITE = "listed"
FACTS_STORE = "state/cve_facts/"  # the folder of the repository that holds every line, whatever the site holds
UNREAD_DAYS = 3        # after so many days a source that only the watch reads counts as unread
ROWS_SHOWN = 100       # rows in the HTML, the most a reader without JavaScript gets
PORTION = 50           # rows that "Show more" adds
WHY_CHARS = 160        # of a headline in a row, cut at a word
FIX_CHARS = 34         # of a fixed version in a row. A longer one stands on the page of the CVE
TABLE_DAYS = 14        # days in the table of reads
MAX_BYTES = 16 * 1024 * 1024  # of a state file
PART_MAX = 4 * 1024 * 1024    # of one data file under data/vulns/

DROP_WORDS = {
    "borderline": "a close call, with too little urgency or reach for a finding",
    "gate": "not relevant enough for the readers of this site",
    "scope": "it concerns none of the organizations this site is written for",
    "no-detail": "no source says more than the public CVE record",
    "duplicate": "another lead covers the same flaw",
    "not-in-entry": "the published finding on this product does not name it",  # stream-close writes it, for some CVEs of a lead
    "rule-no-longer-met": "the rule that chose it does not hold any more",
    "carried": "not yet researched",
}
GONE = "the finding it names is not on this site"
ENTRY_WORDS = {"update": "updated from this lead", "covered": "published before"}
SOURCE_WORDS = {"cve-list": "the CVE list", "kev": "CISA KEV", "epss": "EPSS", "euvd": "ENISA's EUVD", "msrc": "Microsoft", "github": "GitHub"}
SOURCE_HELP = {
    "cve-list": "every public CVE record, with CISA's assessment", "kev": "flaws CISA lists as exploited", "epss": "a daily estimate of exploitation",
    "euvd": "the EU's vulnerability database", "msrc": "Microsoft's update guide", "github": "reviewed advisories, also those without a CVE. Read by the watch between the runs",
}
SCORER_WORDS = {"cna": "the record's author", "cisa": "CISA", "euvd": "ENISA's EUVD", "vendor": "the vendor", "entry": "our finding"}
# Words of a row. index.json carries them all, so vulns.js holds no copy.
SAYS_WORDS = {"kev": "CISA KEV", "cisa": "CISA", "euvd": "ENISA's EUVD", "msrc": "Microsoft", "entry": "our finding"}
POC_WORDS = {"cisa": "CISA", "cna": "the record's author", "ref": "a reference of the record"}
SRC_WORDS = {"cve": "the CVE list", **{k: v for k, v in SOURCE_WORDS.items() if k != "cve-list"}}
STATUS_WORDS = {"entry": "Published", "due": "Finding due", "lead": "Open lead", "dropped": "Dropped", "tracked": "Tracked"}
DAY_WORDS = {"entry": "", "due": "since", "lead": "since", "dropped": "", "tracked": "record of", "changed": "record changed"}
FIX_WORDS = {"ok": ("Fix available", "ok"), "some": ("Fix for some", "warn"), "soft": ("Mitigation only", "warn"), "none": ("No fix", "crit")}
COLUMNS = ("CVE and product", "Exploitation", "Fix", "CVSS", "Decision")
NO_RULES = "The rules could not be read by this build."
GONE_RULE = "a rule that the list of rules does not hold any more"
SENTENCES = {"none": "No rule chose it", "will": "The next run writes it", "cite": "Waits for a page that can be cited", "waits": "Waits for the next run",
             "again": "Reported as exploited since, an update follows", "named": "Named in", "by": "Chosen by a rule:", "src": "Named by", "gone": "The record was withdrawn on",
             "no_action": "No action for customers, says Microsoft", "exploited": "Exploited", "kev": "Exploited, KEV", "exploit": "Public exploit", "fixed": "Fixed in",
             "says": "Exploited, says", "since": "on record since", "score": "Score by", "poc": "Public exploit, named by", "more": "and {} more", "advisory": "Advisory",
             "back": "Came back on", "gone_rule": GONE_RULE}
RULE_WORDS = {
    "network": "over the network", "no-privileges": "no login", "no-user": "no user action",
    "total": "total impact", "known-vendor": "known vendor",
}
# Words of the facts of one CVE (state/cve_facts/), which vulns.js shows when a reader enters its id. `{}` is where a
# value of the record stands. index.json carries them, like every word of a row.
FACT_WORDS = {
    "title": "What public records state about {}", "label": "Computed from public records, not reviewed.",
    "none": "No facts on file for this CVE.", "since": "Facts are on file for rows first written on or after {}.", "never": "No row has facts on file yet.",
    "nothing": "A row without them says nothing about scores, products or versions.",
    "unread": "The facts of this CVE are on file, and they could not be read.",
    "damaged": "A file of facts that may hold this CVE could not be read in full, so its facts may be missing here.",
    "loading": "Loading the facts", "lost": "The facts of this CVE could not be loaded.", "again": "Try again",
    "score": "Score", "by": "by", "no_score": "No source that was read gives a score.",
    "who": {**SCORER_WORDS, "other": "another party in the record"},
    "kev": "CISA KEV", "added": "Listed on {}", "listed": "Listed", "due": "Action due", "ransomware": "Ransomware use", "own_word": "{}, in the catalogue's word",
    "kev_link": "Behind the listing", "ref": "Tagged as an exploit",
    "products": "Products", "no_products": "The author's part of the record names no product, or the record was not read.",
    "cut": "The record names {} more than are kept here.", "unnamed": "A product without a name", "more_products": "{} more products",
    "ranges": "Affected", "from": "From {}", "first": "From the first version", "fixed": "up to, not including, {}", "last": "up to and including {}", "open": "with no end stated",
    "scheme": "version scheme {}", "versions": "Single versions", "fixed_in": "Fixed in", "rest": "Other versions", "record_word": "{}, in the record's word",
    "stated": "Version data", "complete": "Every statement of the record about affected versions is listed here.",
    "incomplete": "The record says more about affected versions than is listed here, or less than a match needs. A version outside the list is not cleared.",
    "package": "Package", "purl": "Package URL", "collection": "Collection", "cpe": "CPE", "ids": "Ids on this site",
    "more": "and {} more in the record", "fold": "{} more",
}
RETURN_WORDS = {"exploited": "now exploited", "public-exploit": "a public exploit is now known", "critical": "its new score meets a rule"}
# Two holes the page says from their own field, which is newer than the sentence.
_OWN_FIELD_RE = re.compile(r"\d+ leads? carried over to the next fire|\d+ critical flaws? at \d+ vendors? that neither ")
FIELD_WORDS = {
    "version": "Installed version", "version_as_of": "Version as of", "update": "Update", "rule": "Rule",
    "if_installed": "Only if installed", "computed_at": "Computed", "vendor_id": "Vendor id", "product_id": "Product id",
    "id": "Advisory id", "answer": "Answer", "reason": "Reason", "detail": "Detail", "evidence": "Evidence",
    "fixed": "Fixed version", "published": "Published", "epss": "EPSS", "vex_status": "CSAF status",
    "cpe": "CPE", "purl": "Package URL", "vendor_cpe": "CPE vendor",
}


def _e(text: str) -> str:
    """One value of a public record as HTML. A record's words are not ours: what
    would fail the build's self-check (an em dash, a control byte, the shape of a
    renderer placeholder) is rewritten here, so no CVE title can stop a publish.
    The files under data/vulns/ keep the record's own characters."""
    return re.sub(r"CODE(?=\d)", "&#67;ODE", html.escape(_clean(text)))


def _clean(text: str) -> str:
    return re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", " ", text).replace("\u2014", "-")


def plain(text: str) -> str:
    """The same for a component of components.py, which escapes by itself."""
    return re.sub(r"CODE(?=\d)", "CODE ", _clean(text))


# === DATA ==============================================================

def load(path: Path) -> Any:
    """The parsed file, None when absent. A damaged one is announced and never
    fails the build, and the page does not mistake it for "never read"."""
    if not path.is_file():
        return None
    try:
        if path.stat().st_size > MAX_BYTES:
            raise ValueError("file too large")
        return content_model.without_unseen(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        print(f"warning: {path.name} not loaded ({exc}); /vulnerabilities/ says so", file=sys.stderr)
        return {"status": "unreadable"}


def _dicts(v: Any) -> list[dict[str, Any]]:
    return [x for x in v if isinstance(x, dict)] if isinstance(v, list) else []


def _when(stamp: Any) -> datetime:
    try:
        at = datetime.fromisoformat(str(stamp))
    except ValueError:
        return datetime(1, 1, 1, tzinfo=timezone.utc)
    return at if at.tzinfo else at.replace(tzinfo=timezone.utc)


def _unread(state: dict[str, Any]) -> list[str]:
    """The sources the last read missed: `sources` when the file has it, and
    the hole the tool writes for each. One that a fire cannot reach at all is
    the watch's to read, so it is missed only when nobody read it for
    UNREAD_DAYS while others were read (tools/vuln_stream.py `unread`)."""
    src = {k: v for k, v in (state.get("sources") if isinstance(state.get("sources"), dict) else {}).items() if isinstance(v, dict)}
    newest = max(_when(state.get("last_read")), *(_when(v.get("read_at")) for v in src.values()), _when(None))

    def late(v: dict[str, Any]) -> bool:
        at = _when(v.get("read_at") or v.get("unread_since"))
        return at > _when(None) and newest - at > timedelta(days=UNREAD_DAYS)
    bad = {k for k, v in src.items() if not v.get("ok") and (v.get("state") != "unreachable" or late(v))}
    bad |= {k for k in SOURCE_WORDS for h in state.get("holes") or [] if str(h).startswith(f"{k} could not be read")}
    return [SOURCE_WORDS.get(k, k) for k in sorted(bad, key=lambda k: ([*SOURCE_WORDS, k].index(k), k))]


def _masked(v: Any, mask: Callable[[str], str]) -> Any:
    if isinstance(v, str):
        return mask(v)
    if isinstance(v, list):
        return [_masked(x, mask) for x in v]
    if isinstance(v, dict):
        return {mask(str(k)): _masked(x, mask) for k, x in v.items()}
    return v


def _day(lead: dict[str, Any]) -> str:
    """The day of the read that raised the lead: the start of its run id."""
    return str(lead.get("run_id") or lead.get("day") or "")[:10]


def _is_open(lead: dict[str, Any]) -> bool:
    return lead.get("disposition") in (None, "", "dropped:carried")


def _int(v: Any) -> int:
    return v if isinstance(v, int) else 0


def _days(reads: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The reads added up by UTC day, newest first, without a gap: a day nobody
    read stands there with 0 reads."""
    by_day: dict[str, list[dict[str, Any]]] = {}
    for r in reads:
        by_day.setdefault(str(r.get("at") or "")[:10], []).append(r)
    try:
        last, first = date.fromisoformat(max(by_day)), date.fromisoformat(min(d for d in by_day if d))
    except ValueError:
        return []
    out = []
    for i in range(min(TABLE_DAYS, (last - first).days + 1)):
        rows = by_day.get(day := (last - timedelta(days=i)).isoformat(), [])
        out.append({"day": day, "reads": len(rows), **{k: sum(_int(r.get(k)) for r in rows) for k in ("read", "met", "leads", "rows", "due")}})
    return out


def build(state: Any, advisories: Any, *, entries: list[dict[str, Any]], site_url: str,
          cve_pages: set[str], product_url: Callable[[str], str],
          mask: Callable[[str], str]) -> dict[str, Any]:
    """The leads, reads and advisories as the pages show them. `cve_pages` are the CVE
    ids with a page, `product_url` gives a registry key's page or "".
    `mask` removes strings in the shape of a key (build.mask_secrets): one in a
    public record would fail the build's self-check and stop a publish."""
    read = state if isinstance(state, dict) else {}
    by_id = {e["id"]: e for e in entries}
    survivor = {m: e["id"] for e in entries for r in e.get("updates") or [] for m in content_model.merged_ids(r)}
    naming: dict[str, list[str]] = {}
    for e in sorted(entries, key=lambda x: str(x.get("discovered_at") or ""), reverse=True):
        for c in e.get("cves") or []:
            if isinstance(c, dict) and c.get("id"):
                naming.setdefault(str(c["id"]), []).append(e["id"])

    def entry(eid: Any) -> dict[str, Any] | None:
        e = by_id.get(survivor.get(str(eid), str(eid)))
        return e and {"id": e["id"], "headline": str(e.get("headline") or e.get("title") or e["id"]),
                      "permalink": f"{site_url}entries/{e['id']}/"}

    def linked(cves: Any) -> list[dict[str, Any]]:
        return [dict(c, url=f"{site_url}entities/{c['id']}/" if c.get("id") in cve_pages else None) for c in _dicts(cves)]

    def product(key: Any) -> str | None:
        path = product_url(str(key)) if key else ""
        return site_url + path if path else None

    leads = []
    for lead in _dicts(read.get("leads")):
        kind, _, arg = str(lead.get("disposition") or "").partition(":")
        ids = [str(c.get("id")) for c in _dicts(lead.get("cves"))]
        found = [arg] if kind in ("entry", "update", "covered") else []
        found += [x for i in ids for x in naming.get(i, [])[:1]]
        hits = {h["id"]: h for h in map(entry, found) if h}
        named = {str(c.get("id")) for h in hits for c in by_id[h].get("cves") or [] if isinstance(c, dict)}
        leads.append(dict(lead, cves=linked(lead.get("cves")), product_url=product(lead.get("product_id")), outcome={
            "reviewed": bool(hits), "open": _is_open(lead), "entries": list(hits.values()), "cves_named": len(named & set(ids)),
            "words": (ENTRY_WORDS.get(kind, "") if hits else
                      "waits for the next run" if not kind else
                      DROP_WORDS.get(arg, arg) if kind == "dropped" else
                      GONE)}))
    reads = _dicts(read.get("reads"))
    over = read.get("carried_over") if isinstance(read.get("carried_over"), dict) else {}
    return _masked({
        "last_read": read.get("last_read"), "status": str(read.get("status") or ("ok" if read else "not-read")),
        "unread_sources": _unread(read), "leads": leads, "carried_over": dict({"count": 0, "ids": []}, **over),
        "holes": [str(h) for h in read.get("holes") or []], "reads": reads, "days": _days(reads),
        # null: no advisory file, as in every repository without a filled profile.
        "advisories": None if not isinstance(advisories, list) else [
            dict({k: v for k, v in a.items() if k != "priority"}, cves=linked(a.get("cves")), product_url=product(a.get("product_id")), entry_link=entry(a.get("entry")))
            for a in _dicts(advisories)],
    }, mask)


# === THE ROWS ==========================================================

def open_due(state: Any) -> list[dict[str, Any]]:
    """The due findings that no fire has composed yet."""
    rows = _dicts(state.get("due")) if isinstance(state, dict) else []
    return [d for d in rows if d.get("disposition") in (None, "wait") and isinstance(d.get("cves"), list)]


def back_to(day: str, days: int) -> str:
    """The first day of a window of `days` that ends with `day`."""
    return (date.fromisoformat(day) - timedelta(days=days - 1)).isoformat()


def _whole(r: dict[str, Any]) -> bool:
    """Whether every value of a row has its type, so that no damaged line can stop the build."""
    words = lambda v: isinstance(v, list) and all(isinstance(x, str) for x in v)  # noqa: E731
    score, exp = r.get("score"), r.get("exploited")
    return ((not score or len(score) == 3 and isinstance(score[0], (int, float)) and words(score[1:]))
            and (not exp or words(exp.get("by")) and bool(exp["by"]) and isinstance(exp.get("since") or "", str))
            and all(words(r.get(k) or []) for k in ("poc", "src"))
            and all(isinstance(r.get(k) or "", str) for k in ("mod", "vendor", "product", "title", "ref", "known", "rule", "rule_at", "same_as", "gone")))


def load_rows(root: Path, today: str, on_file: set[str]) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """The rows of KEEP_DAYS days, those of older CVEs, and any older row of a
    CVE in `on_file`. A damaged file or line is announced and costs only itself."""
    since = back_to(today, KEEP_DAYS)
    rows, say = vw.load(root, since)
    if any(p.parent.name != "older" and p.stem < since for p in vw.files(root)) and (lack := on_file - set(rows)):
        rows.update({i: r for i, r in vw.pick(root, lambda i, _line: i in lack)[0].items() if i in lack})
    rows = content_model.without_unseen(rows)
    for i in [i for i, r in rows.items() if not _whole(r)]:
        say.append(f"{vw.path_of(rows.pop(i))}: the row of {i} has another shape")
    if say:
        print(f"warning: state/cves: {len(say)} files or lines not readable, first {say[0]}; /vulnerabilities/ says so", file=sys.stderr)
    return rows, say


_FACT_FILE = re.compile(r"(?:(\d{4})/(\1-\d\d-\d\d)|older/(\d{4}-\d\d))\.jsonl")  # a file of state/cve_facts/, as tools/vuln_facts.py names it
_FACT_ID = re.compile(r'\s*\{\s*"id"\s*:\s*"([^"]+)"')  # the id of a line, also of one that cannot be read to its end
NO_FACTS: dict[str, Any] = {"texts": {}, "parts": [], "since": "", "unread": 0, "problems": []}


def load_facts(root: Path, rows_root: Path, mask: Callable[[str], str] = lambda text: text, listed: dict[str, set[str]] | None = None) -> dict[str, Any]:
    """The facts lines of state/cve_facts/ (`root`) as the parts of data/vulns/facts/, the first day of that store and
    what could not be read: {"texts" by file name, "parts" (the list for index.json, each with the `ids` of its lines),
    "since", "unread", "problems"}. `listed` says which lines: {file of the store: the ids of the rows that the site
    lists}, and no other line goes out. None: every line of the store, whether the site lists its row or not. The parts
    are the files of the store: one for the CVEs published on a day, one for a month of CVEs published before the first
    day of the rows. So the day of publication alone says where the line of a CVE stands. One file is read and written
    at a time, and a file without a listed row is only asked for its ids.

    A line or a file that cannot be read is left out and never read as "no facts": its id stands in `unread` of the
    part, and where no id can be read the part is `damaged`. Its id still counts for the first day, which is the
    earliest `seen` of a row that has a line, read from both stores and from no constant, "" while no row has one
    (tools/vuln_facts.py `Since`). `python3 tools/vuln.py check` names such a line or file, so the build prints no
    warning for it. It prints one for a line that holds a number which is no JSON number, which that check lets pass."""
    texts: dict[str, str] = {}
    parts: list[dict[str, Any]] = []
    have: set[str] = set()
    problems: list[str] = []
    loud: list[str] = []
    count = 0
    for path in vfa.files(root):
        store = f"{path.parent.name}/{path.name}"
        wanted = None if listed is None else listed.get(store)
        try:
            raw = [t for t in path.read_text(encoding="utf-8", errors="replace").split("\n") if t.strip()]
        except OSError:
            raw = []
        named = [hit[1] for t in raw if (hit := _FACT_ID.match(t)) and vw.ID.fullmatch(hit[1])]
        have.update(named)
        if listed is not None and not wanted:
            continue  # no row of this file is listed: its ids count for the first day, and nothing of it goes out
        if not (m := _FACT_FILE.fullmatch(store)):
            problems.append(f"{store}: no file of the store has this name")
            count += 1
            continue
        kind, pub = ("day", m[2]) if m[2] else ("older", m[3])
        say: list[str] = []
        lines = vfa._read(path, say)
        have.update(lines)
        # A line whose id nobody can read, or a file that cannot be opened: no CVE can be named for it.
        lost = (len(raw) - len(named) - len(set(lines) - set(named))) if raw else int(bool(say))
        kept: list[tuple[str, str]] = []
        unread = {i for i in set(named) - set(lines) if wanted is None or i in wanted}
        for cid in sorted((i for i in lines if wanted is None or i in wanted), key=vfa.id_order):
            if (text := _fact_text(lines[cid], mask)) is None:
                unread.add(cid)
                loud.append(f"{store}: the line of {cid} holds a number that is no JSON number")
            else:
                kept.append((cid, text))
        problems += say
        count += len(unread) + max(lost, 0)
        if not kept and not unread and lost <= 0:
            continue
        cut, size = [[]], 0
        for cid, text in kept:
            n = len(text.encode()) + 2
            if size + n > PART_MAX - 512 and cut[-1]:
                cut.append([])
                size = 0
            cut[-1].append((cid, text))
            size += n
        for i, some in enumerate(cut):
            name = f"facts/{kind}/{pub}" + (f"-{i + 1}" if i else "") + ".json"
            mine = sorted(unread, key=vfa.id_order) if not i else []
            texts[name] = (f'{{"schema":1,"part":{json.dumps(name.removesuffix(".json"))},"lines":[' + ",\n".join(t for _, t in some)
                           + f'],"unread":{json.dumps(mine, separators=(",", ":"))}}}\n')
            parts.append({"file": name, "kind": kind, "pub": pub, "lines": len(some), **_sized(texts[name]), "unread": len(mine), "damaged": lost > 0 and not i,
                          "ids": [c for c, _ in some]})
    first = vfa.Since()
    if have:  # the row of a line can be older than the rows of the page: every row file is asked for its `seen`
        vw.pick(rows_root, lambda i, text: bool(i in have and first.row(i, text)))
        for i in have:
            first.line(i)
    if loud:
        print(f"warning: state/cve_facts: {len(loud)} lines are left out, first {loud[0]}; /vulnerabilities/ says so", file=sys.stderr)
    parts.sort(key=lambda p: (p["kind"] != "day", [-ord(c) for c in p["pub"]]))  # the newest day first, the pieces of a day in their order
    return {"texts": texts, "parts": parts, "since": first.day, "unread": count, "problems": problems + loud}


def _fact_text(line: dict[str, Any], mask: Callable[[str], str]) -> str | None:
    """One facts line as the store writes it, None when it cannot be written as JSON (a number that is none). It loses
    what no reader can see and every mark of direction or width (content_model.MARKS_RE): a public record anybody can
    write needs none of them. A string in the shape of a key is removed, as from a row."""
    text = vfa.facts_line(line)
    if not text.isascii() and content_model.MARKS_RE.search(text):
        line = content_model.without_unseen(line, marks=True)
        text = vfa.facts_line(line)
    if "NaN" in text or "Infinity" in text:
        try:
            json.dumps(line, allow_nan=False)
        except ValueError:
            return None
    if mask(text) != text:
        text = vfa.facts_line(_masked(line, mask))
    return text.rstrip("\n")


def with_aliases(stored: dict[str, list[dict[str, Any]]], rows: dict[str, dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """The stored events, where a CVE that stood under an id of GitHub first also has the events of that id."""
    out = dict(stored)
    for i, r in rows.items():
        if r.get("same_as") and stored.get(i):
            out[r["same_as"]] = sorted([*out.get(r["same_as"], []), *stored[i]], key=lambda e: str(e["at"]))
    return out


def known_products(path: Path = vk.LIST, rules: Path = vk.vr.RULES) -> dict[str, Any]:
    """The groups of config/well-known-products.yaml and the rules of config/vulnerability-rules.yaml for the page:
    {families[], vendor_run[], rules[], lead, entry, problem}. A damaged file is announced and stops no build."""
    out: dict[str, Any] = {"families": [], "vendor_run": [], "rules": [], "lead": NO_RULES, "entry": NO_RULES, "problem": None}
    lines = lambda rows: [{"vendor": v, "products": "every product" if p == ["*"] else ", ".join(p)} for v, p in map(vk.split, rows)]  # noqa: E731
    problems, groups = [], None
    try:
        known = vk.load_list(path)
        out.update(families=[{"key": f["key"], "name": f["name"], "products": lines(f["products"])} for f in known.families], vendor_run=lines(known.vendor_run))
        groups = known.keys
    except (OSError, ValueError, KeyError, TypeError, AttributeError, vk.cp.ProfileError) as exc:
        print(f"warning: {path.name} not loaded ({exc}); /vulnerabilities/ shows no list of products", file=sys.stderr)
        problems.append(f"{path.name} could not be read")
    try:
        read = vk.vr.load_rules(rules, groups)
        said = [dict(r, words=r["words"].replace("a fire ", "a run ")) for r in vk.vr.described(read)]
        RULE_TEXT.clear()
        RULE_TEXT.update({r["name"]: r["words"] for r in said})
        out.update(rules=said, lead=vk.vr.text_of(read, "lead"), entry=vk.vr.text_of(read, "entry"))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"warning: {rules.name} not loaded ({exc}); /vulnerabilities/ shows no rules", file=sys.stderr)
        problems.append(f"{rules.name} could not be read")
    return {**out, "problem": ". ".join(problems) or None}


def _own_row(cid: str, rec: dict[str, Any], facts: dict[str, Any] | None, name: tuple[str, str]) -> dict[str, Any]:
    """The row of a CVE from before state/cves/: what the entries say of it,
    else what a fire kept of its public record."""
    title, product = name
    was: dict[str, Any] = next((ev["facts"] for ev in reversed(rec.get("events") or []) if ev.get("facts")), {})
    said = facts or {}
    try:
        score = [float(said["cvss"]), str(said.get("cvss_version") or ""), "entry"] if said.get("cvss") else [float(was["score"]), "", str(was.get("by") or "")] if was.get("score") is not None else None
    except (ValueError, TypeError):
        score = None
    by = [w for w, yes in (("kev", was.get("kev")), ("cisa", was.get("cisa") == "active")) if yes] + [str(w) for w in was.get("exploited") or []]
    return {"id": cid, "title": title, "product": product, **({"score": score} if score else {}), **({"exploited": {"by": by, "since": was.get("kev")}} if by else {}),
            **({"poc": ["cisa"]} if was.get("cisa") == "poc" else {})}


def fix_of(facts: dict[str, Any]) -> list[str] | None:
    """[state of the fix, fixed version or ""] of a CVE from what the findings
    say (data/cves.json), None when they say nothing."""
    said = {str(s) for s in facts.get("status_union") or []}
    if "patch-available" in said:
        version = " ".join(str(facts.get("fixed") or "").split())
        state = "some" if said & {"no-patch", "mitigation-only"} else "ok"
        return [state, version if state == "ok" and len(version) <= FIX_CHARS and re.match(r"v?\d", version) else ""]
    return ["none", ""] if "no-patch" in said else ["soft", ""] if "mitigation-only" in said else None


_KEPT = ("id", "pub", "vendor", "product", "more", "title", "score", "exploited", "poc", "no_action", "src", "known", "rule", "ref", "gone")


def build_rows(rows: dict[str, dict[str, Any]], problems: list[str], *, stored: dict[str, list[dict[str, Any]]], history: dict[str, dict[str, Any]],
               state: Any, cves: dict[str, dict[str, Any]], mentions: dict[str, list[str]], entries: list[dict[str, Any]],
               names: dict[str, tuple[str, str]], kev: dict[str, Any], reason: Callable[[dict[str, Any]], str], pages: set[str],
               products: dict[str, Any], today: str, built: str, mask: Callable[[str], str], facts_at: tuple[Path, Path] | None = None,
               facts_on_site: str | None = None) -> dict[str, Any]:
    """Everything data/vulns/ holds: {"index", "rows" by id, "parts" by file name,
    "facts": the text of each facts part by file name}.
    `stored` and `history` are the events and states of site/cve_history.py,
    `cves` and `mentions` those of data/cves.json, `names` gives title and
    product of a CVE without a row, `reason` the words of a drop, `pages` the
    ids with a page here, `facts_at` the folders of the facts and of the rows (None: no
    store), `facts_on_site` which lines go out ("listed" or "all", None: FACTS_ON_SITE)."""
    read = state if isinstance(state, dict) else {}
    by_id = {e["id"]: e for e in entries}
    due = {str(c): d for d in open_due(read) for c in d["cves"]}
    # The history knows which leads wait: site/cve_history.py read the same state file.
    waits = {i for i, rec in history.items() if rec["state"] == "lead"} | set(due)
    also: dict[str, list[str]] = {}
    for i, r in rows.items():
        if r.get("same_as"):
            also.setdefault(r["same_as"], []).append(i)
    head = lambda e: [e["id"], components.cut_sentence(e.get("headline") or e.get("title") or e["id"], WHY_CHARS)]  # noqa: E731
    # One finding can give several CVEs the same general title. It says nothing about one of them.
    shared = {t for t, n in Counter(t for i, (t, _p) in names.items() if t and i not in rows).items() if n > 1}
    first = back_to(today, KEEP_DAYS)
    out: dict[str, dict[str, Any]] = {}
    for cid in sorted({*rows, *history}):
        r, rec = rows.get(cid), history.get(cid) or {"state": "named", "since": None, "came_back": None, "events": []}
        if r and r.get("same_as") in rows:
            continue  # the CVE stands for it
        facts = cves.get(cid)
        src = r or _own_row(cid, rec, facts, names.get(cid) or ("", ""))
        status, rule = vw.status(src, stored.get(cid) or [], cves, waits)
        row = {k: src[k] for k in _KEPT if src.get(k) not in (None, "", [])}
        if not r and row.get("title") in shared:
            del row["title"]
        # A record that lists many products has no main one. The finding says which one it is about.
        if row.get("more") and facts and (own := (names.get(cid) or ("", ""))[1]):
            row.update(product=own, listed=lead_name(row))
            del row["more"]
            row.pop("vendor", None)
        if status == "lead" and cid in due:  # an entry is certain, only not written yet
            status = "due"
        row["status"] = status
        if rule:
            row["rule"] = rule
        by = [str(w) for w in (src.get("exploited") or {}).get("by") or []]
        since = [str((src.get("exploited") or {}).get("since") or ""), kev["listed"].get(cid) or ""]
        by = [w for w in SAYS_WORDS if w in by or w == "kev" and kev["listed"].get(cid) or w == "entry" and not by and not kev["listed"].get(cid) and (facts or {}).get("exploited")]
        if by:
            row["exploited"] = {"by": by, **({"since": day} if (day := min(filter(None, since), default="")) else {})}
        if status == "tracked":
            day, what = (src.get("pub") or "", "tracked") if not r or vw.path_of(r)[:5] != "older" else (r.get("mod") or r["pub"], "changed")
        else:
            day, what = str(rec.get("since") or (due.get(cid) or {}).get("first_day") or src.get("rule_at") or src.get("pub") or "")[:10], status
        row.update(day=day, what=what)
        if cid in pages:
            row["page"] = True
        if also.get(cid):
            row["also"] = also[cid]
        if status == "entry" and facts and (e := by_id.get((facts.get("entry_ids") or [""])[0])):
            row["entry"] = head(e)
            if fix := fix_of(facts):
                row["fix"] = fix
        elif status in ("tracked", "dropped") and (e := by_id.get((mentions.get(cid) or [""])[0])):
            row["named_in"] = head(e)
        if status == "dropped":
            row["why"] = reason(rec)
        elif status == "due":
            wait = due[cid].get("wait")
            row["why"] = SENTENCES["cite"] + (f". Tried so far: {wait['tried']}" if wait.get("tried") else "") if isinstance(wait, dict) else SENTENCES["will"]
        elif status == "lead":
            row["why"] = SENTENCES["waits"]
        elif status == "entry" and (due.get(cid) or {}).get("why") and by:
            row["why"] = SENTENCES["again"]
        if rec.get("came_back"):
            row["back"] = str(rec["came_back"])[:10]
        out[cid] = row
    dumped = json.dumps(list(out.values()), ensure_ascii=False)
    if mask(dumped) != dumped:  # only then is it worth a walk through every string
        out = {i: _masked(x, mask) for i, x in out.items()}
    parts, listed = _parts(out, rows, problems, first)
    # The facts of the rows that stand in a part, or with "all" every line of the store. `rows_listed` says how many
    # lines of a facts part belong to a row that stands in a part here.
    in_parts = {x["id"] for xs in parts.values() for x in xs}
    scope = "all" if (facts_on_site or FACTS_ON_SITE) == "all" else "listed"
    by_file: dict[str, set[str]] = {}
    for i in in_parts:
        if (r := rows.get(i)) and r.get("pub"):
            by_file.setdefault(vw.path_of(r), set()).add(i)
    held = load_facts(facts_at[0], facts_at[1], mask, None if scope == "all" else by_file) if facts_at else NO_FACTS
    complete = first if scope == "listed" and held["since"] else ""
    fact_list = [{**{k: v for k, v in p.items() if k != "ids"}, "rows_listed": sum(i in in_parts for i in p["ids"])} for p in held["parts"]]
    lost = [str(p) for p in held["problems"]]
    sources = read.get("sources") if isinstance(read.get("sources"), dict) else {}
    names_missing = _unread(read)
    counts: dict[str, dict[str, int]] = {}
    for x in out.values():
        if first <= str(x.get("pub") or "") <= today:
            counts.setdefault(x["pub"], dict.fromkeys(STATUS_WORDS, 0))[x["status"]] += 1
    index = _masked({
        "_comment": ROWS_COMMENT, "schema": 1, "built": built, "today": today, "days": KEEP_DAYS,
        "rows_since": min((p["day"] for p in listed if p["kind"] == "day"), default=None),
        "facts_since": held["since"] or None, "facts_parts": fact_list, "facts_unread": held["unread"], "coverage": coverage(held["since"], scope, complete),
        "status": str(read.get("status") or ("ok" if read else "not-read")), "last_read": read.get("last_read"), "unread_sources": names_missing,
        "sources": [{"key": k, "name": w, "gives": SOURCE_HELP[k], "read_at": (sources.get(k) or {}).get("read_at") if isinstance(sources.get(k), dict) else None,
                     "ok": bool(isinstance(sources.get(k), dict) and sources[k].get("ok")), "missed": w in names_missing} for k, w in SOURCE_WORDS.items()],
        "holes": [str(h) for h in read.get("holes") or [] if not _OWN_FIELD_RE.match(str(h))]
                 + [f"Rows on file: {p}" for p in problems[:20]] + ([f"{len(problems) - 20} more lines of rows could not be read"] if len(problems) > 20 else [])
                 + [f"Facts on file: {p}" for p in lost[:20]] + ([f"{len(lost) - 20} more lines of facts could not be read"] if len(lost) > 20 else [])
                 + ([products["problem"]] if products["problem"] else []),
        "rules": {"lead": products.get("lead", NO_RULES), "entry": products.get("entry", NO_RULES), "list": products.get("rules", [])}, "families": products["families"], "vendor_run": products["vendor_run"],
        "totals": {s: sum(x["status"] == s for x in out.values()) for s in STATUS_WORDS},
        "counts": [{"day": d, **counts[d]} for d in sorted(counts, reverse=True)],
        "parts": listed, "words": {"status": STATUS_WORDS, "day": DAY_WORDS, "says": SAYS_WORDS, "poc": POC_WORDS, "src": SRC_WORDS, "score": SCORER_WORDS,
                                   "rule": dict(RULE_TEXT), "sentence": SENTENCES, "fix": {k: list(v) for k, v in FIX_WORDS.items()}, "facts": FACT_WORDS},
    }, mask)
    return {"index": index, "rows": out, "parts": parts, "facts": held["texts"]}


def coverage(since: str, scope: str = "listed", complete: str = "") -> dict[str, Any]:
    """The coverage statement of data/vulns/ as data and in words: what is read, from which day there are rows and
    facts, what a missing row or a missing line says (nothing), which facts lines the site holds and where all of them
    stand. `since` is the first day of the facts, "" for none. `scope` is "listed" or "all" (FACTS_ON_SITE), `complete`
    the day of publication from which the site holds the line of every CVE that has one, "" where no day bounds it."""
    read = and_list([w + (" (read, not stored)" if k == "epss" else "") for k, w in SOURCE_WORDS.items()])
    facts = "every score, the KEV listing, the products with their version ranges"
    store = (f"The repository keeps every line in {FACTS_STORE}, one file for each day of publication and one for each month of older CVEs. "
             "A consumer who needs a line that is not here reads it there.")
    held = ("This site holds every facts line of the pipeline's store, in the files of facts_parts, also for a row it lists no more. "
            f"The same lines stand in the repository in {FACTS_STORE}." if scope == "all" else
            "This site holds the facts line of every row it lists, in the files of facts_parts"
            + (f": of every CVE published on or after {complete}, and of an earlier one while its row is listed. " if complete else ". ") + store)
    return {
        "computed": True, "reviewed": False, "sources": list(SOURCE_WORDS), "rows_from": vw.FIRST_DAY, "row_absent": "no statement", "facts_absent": "no statement",
        "facts_on_site": scope, "facts_complete_from": complete or None, "facts_store": FACTS_STORE,
        "text": [
            f"Six public sources feed one row per CVE: {read}.",
            f"Rows start with the CVEs published on {vw.FIRST_DAY}. An older CVE gets a row only when its record changes after that day.",
            f"This site lists the rows of {KEEP_DAYS} days, every decided row and the older rows that changed in that time. A missing row is no all-clear.",
            *([f"The facts of a CVE ({facts}) exist only for rows first written on or after {since}. A row from before that day has no facts line and gets none."] if since else
              [f"No row has facts yet ({facts}). They exist only for rows first written after the store of the facts started, and an earlier row gets none."]),
            held + " A line that could not be read is left out and counted in facts_unread.",
            "A row without a facts line says nothing: not that it has no score, and not that it names no product.",
            "Rows and facts are computed from public records, without a model. Nobody reviewed them.",
        ]}


ROWS_COMMENT = (
    "Every CVE this site has a row for, from public records, NOT REVIEWED. status: entry (a published entry holds it, researched and verified by "
    "agents) | due (a rule with the action entry admitted it, its entry is not written yet, why says what it waits for) | lead (open) | dropped (a fire decided not to publish it, why says why) | tracked (no rule chose it). parts[] names the files beside "
    "this one: decided (every row of the last 90 days that is not tracked, and older exploited ones), on-file (every other CVE on file: decided "
    "earlier, or named in the text of an entry), day (all rows of the CVEs published on that day), older (CVEs published before the first day "
    "file whose record changed in 90 days). A part of more than 4 MiB is cut into several. A CVE can stand in two parts with the same row. "
    "rows_since is the day of the first day file, null without one. A row: id (CVE or GHSA), pub (day of publication), day and what (the day of the decision, of publication, or of the last change of an older "
    "record), score [number, CVSS version, who gave it], exploited {by[], since: the first day anybody gives}, poc[] (who names a public exploit), "
    "rule (the name of the rule it met first, rules.list[] says what each rule asks for and does today), src[] (which sources name it), known (group of the list of well-known products), no_action (Microsoft says customers have "
    "nothing to do), ref (advisory), fix [ok | some | soft | none, fixed version] (what the published entry says), listed (the first product of a record that lists many, "
    "where product is the one of the entry), entry and named_in [entry id, headline], also[] (GitHub's earlier ids), page (true: /entities/<id>/ exists). "
    "A key without a value is left out, and says nothing: absence is no all-clear. A drop is a decision about publishing, not about risk. "
    "Each part has bytes and sha256 of the file as it is written. facts_parts[] names the files with the facts lines, NOT REVIEWED either, "
    "and no row part holds them. coverage.facts_on_site says which lines: listed (the line of every row that parts[] lists, so of every CVE published on or "
    "after coverage.facts_complete_from, and of an earlier one while its row is listed) or all (every line of the pipeline's store, facts_complete_from is "
    "null). coverage.facts_store is the folder of the repository that holds every line, one file for each day of publication (<YYYY>/<YYYY-MM-DD>.jsonl) "
    "and one for each month of older CVEs (older/<YYYY-MM>.jsonl): a consumer who needs a line that is not here reads it there. A part: {schema, part, lines[], unread[]}, kind day (the CVEs published on the day pub) or older (the CVEs published in the month pub, before "
    "coverage.rows_from), cut like a row part. rows_listed says how many lines of a part belong to a row "
    "that parts[] lists (all of them with listed). unread counts the lines of a part that could not be read and were left out, their ids "
    "stand in unread[] of the part, and damaged is true where a line or a file was left out whose ids nobody could read. facts_unread is the count of all "
    "of them. A CVE named there has facts that this site cannot show, which is not the same as no facts. A line, as the pipeline's store holds it but "
    "without characters that nobody can see: id, cvss[{score, version, severity, vector, by: cna | cisa | other | euvd}], "
    "kev {added, due, ransomware}, links {kev[], ref[]} (addresses a source states behind a claim), affected[{vendor, product, vendor_id, product_id, cpe[], package, "
    "purl, collection, default (what the record says of every version that no range names), ranges[{scheme, introduced, fixed | last_affected}], versions[], "
    "fixed_versions[], ranges_complete (false: the record says more about versions than the ranges hold, or less than a match needs), and cpe_cut, ranges_cut, "
    "versions_cut (how many a list of 50 left out)}], cut (products left out beyond 50), unstated[] (cvss | affected: nobody stated it where the pipeline reads). "
    "facts_since is the first day on which a row with a line was written, null while there is none: the first day of the store, not of this site. "
    "A row without a line says nothing about its scores or "
    "products. coverage says what is read and what an absence means, as data and in words."
)


def _parts(out: dict[str, dict[str, Any]], rows: dict[str, dict[str, Any]], problems: list[str], first: str) -> tuple[dict[str, list[dict[str, Any]]], list[dict[str, Any]]]:
    """The rows by file, each under PART_MAX, and the list of files for index.json."""
    groups: dict[tuple[str, str], list[dict[str, Any]]] = {("decided", ""): [], ("on-file", ""): [], ("older", ""): []}
    broken = {m[1] for p in problems if (m := re.match(r"\d{4}/(\d{4}-\d\d-\d\d)\.jsonl", p)) and m[1] >= first}
    for day in broken:
        groups["day", day] = []
    for cid, x in out.items():
        r = rows.get(cid)
        if x["status"] != "tracked" and (x["day"] >= first or x.get("exploited")):
            groups["decided", ""].append(x)
        elif x["status"] != "tracked" or not r:
            groups["on-file", ""].append(x)
        if r and vw.path_of(r)[:5] != "older" and r["pub"] >= first:
            groups.setdefault(("day", r["pub"]), []).append(x)
        elif r and vw.path_of(r)[:5] == "older" and str(r.get("mod") or "") >= first:
            groups["older", ""].append(x)
    parts, listed = {}, []
    for (kind, day), xs in sorted(groups.items(), key=lambda g: (["decided", "on-file", "older", "day"].index(g[0][0]), [-ord(c) for c in g[0][1]])):
        cut, size = [[]], 0
        for x in sorted(xs, key=order):
            n = len(_line(x).encode()) + 2
            if size + n > PART_MAX - 512 and cut[-1]:
                cut.append([])
                size = 0
            cut[-1].append(x)
            size += n
        for i, some in enumerate(cut):
            name = (f"day/{day}" if day else kind) + (f"-{i + 1}" if i else "") + ".json"
            parts[name] = some
            listed.append({"file": name, "kind": kind, "day": day or None, "rows": len(some), **_sized(part_text(name, some)), "damaged": day in broken})
    return parts, listed


def _sized(text: str) -> dict[str, Any]:
    """Size and sha256 of a file as it is written. Both follow from its bytes alone, so a part that did not change
    leaves the index as it was."""
    data = text.encode()
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def _line(x: Any) -> str:
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def part_text(name: str, rows: list[dict[str, Any]]) -> str:
    return f'{{"schema":1,"part":{json.dumps(name.removesuffix(".json"))},"rows":[' + ",\n".join(map(_line, rows)) + "]}\n"


def files(v: dict[str, Any]) -> dict[str, str]:
    """{path below data/vulns/: text}."""
    return {"index.json": json.dumps(v["index"], ensure_ascii=False, sort_keys=True, separators=(",", ":")), **{n: part_text(n, xs) for n, xs in v["parts"].items()},
            **v.get("facts", {})}


def order(x: dict[str, Any]) -> tuple:
    """Exploited first, then the newest, then the highest score."""
    return (not x.get("exploited"), [-ord(c) for c in x["day"]], -(x.get("score") or [0])[0], x["id"])


def opening(v: dict[str, Any]) -> list[dict[str, Any]]:
    """The rows the page opens on: decided in the last PAGE_DAYS days."""
    first = back_to(v["index"]["today"], PAGE_DAYS)
    return sorted((x for x in v["rows"].values() if x["status"] != "tracked" and x["day"] >= first), key=order)


# === PAGE ==============================================================

def plural(n: int, one: str) -> str:
    return f"{n:,} {one}" if n == 1 else f"{n:,} {one}s"


def _stamp(ts: Any) -> str:
    return re.sub(r"^(\d{4}-\d\d-\d\d)T(\d\d:\d\d).*$", r"\1 \2 UTC", str(ts or ""))


def rule_words(rule: Any, *, short: bool = False) -> str:
    """A query in words, as the profile of an instance can hold one. The name of a rule, and a word this table does not know, stay as written.
    `short` leaves out the conditions of RULE_WORDS, which the page then lists once."""
    def word(w: str) -> str:
        w = re.sub(r"^cvss >= ([\d.]+)$", r"CVSS \1 or more", w)
        return RULE_WORDS.get(w) or ("a public exploit" if w == "public-exploit" else re.sub(r"^cvss > ([\d.]+)$", r"CVSS above \1", w))
    head, colon, tail = str(rule or "").partition(": ")
    words = [word(w)
             for w in (tail if colon else head).split(" + ") if not (short and w in RULE_WORDS)]
    return f"{head}: {', '.join(words)}" if colon else ", ".join(words)


# What each rule of config/vulnerability-rules.yaml asks, in plain words, by its name. `known_products` fills it.
RULE_TEXT: dict[str, str] = {}
# The two rules from before the file, which older findings still name.
_OLD_RULES = {"exploited": "somebody reports exploitation of a product in wide use", "score": "its CVSS score is 9.0 or higher"}


def rule_text(rule: Any, *, short: bool = False) -> str:
    """What a rule asks, in plain words, never its name. A query of an instance
    is put into words by `rule_words`, and a rule that the file does not hold
    any more says so."""
    name = str(rule or "")
    if not name:
        return ""
    if name in RULE_TEXT or name in _OLD_RULES:
        return RULE_TEXT.get(name) or _OLD_RULES[name]
    return GONE_RULE if name not in RULE_WORDS and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)+", name) else rule_words(name, short=short)


def _cve_line(c: dict[str, Any], href: Callable[[Any], str]) -> str:
    """The facts line of one CVE of an advisory, each value with the one who says it."""
    cid = _e(str(c.get("id") or ""))
    bits = [f'<a class="id" href="{_e(href(c["url"]))}">{cid}</a>' if c.get("url") else f'<span class="id">{cid}</span>']
    cvss = c.get("cvss") if isinstance(c.get("cvss"), dict) else {}
    by = str(cvss.get("by") or "")
    bits.append(f'<span>CVSS {_e(str(cvss["score"]))}{f" by {_e(SCORER_WORDS.get(by, by))}" if by else ""}</span>' if cvss.get("score") is not None else "<span>No score yet</span>")
    exp = c.get("exploited") if isinstance(c.get("exploited"), dict) else {}
    if exp.get("by"):
        # `since` is the day of the KEV listing, else of CISA's assessment. Neither is the day of the first attack.
        day, by = str(exp.get("since") or ""), [str(b) for b in exp["by"]]
        on = components.date_words(day)
        words = {"kev": "in CISA KEV" + (f" since {on}" if day else ""),
                 "cisa": "CISA says active" + (f", assessed {on}" if day and "kev" not in by else ""), "entry": "a finding says so",
                 "euvd": "ENISA's EUVD says so", "msrc": "Microsoft says so"}
        bits.append(f'<span class="crit">Exploited: {_e(", ".join(words.get(b, b) for b in by))}</span>')
    if "automatable" in c and c["automatable"] is None:
        bits.append("<span>CISA has not assessed it</span>")
    return f'<p class="facts">{" ".join(bits)}</p>'


def lead_name(lead: dict[str, Any]) -> str:
    """Vendor and product once: many records repeat the vendor in the product's name."""
    vendor, product = (" ".join(str(lead.get(k) or "").split()) for k in ("vendor", "product"))
    return (product if product.lower().startswith(vendor.lower()) else f"{vendor} {product}".strip()) or "Unnamed product"


# Who reports the exploitation, for the facts line of a lead.
WHO_SAYS = {"kev": "CISA KEV", "cisa": "CISA", "entry": "a finding here", "euvd": "ENISA", "msrc": "Microsoft"}


def short_row(lead: dict[str, Any], href: Callable[[Any], str]) -> str:
    """One open lead on the landing page: product, why it is there, CVE,
    exploitation, score, day. It opens the finding that names the CVE already,
    else the page of its first CVE, else the list of the leads."""
    cves, held = lead["cves"], lead["outcome"]["entries"]
    page = held[0]["permalink"] if held else next((c["url"] for c in cves if c.get("url")), "") or lead.get("product_url") or "vulnerabilities/?status=lead"
    said = list(dict.fromkeys(WHO_SAYS.get(str(b), str(b)) for c in cves for b in (c.get("exploited") or {}).get("by") or []))
    top = max((float((c.get("cvss") or {}).get("score") or 0) for c in cves), default=0.0)
    change, why = None, ""
    if lead.get("returned"):
        drop = next((h for h in _dicts(lead.get("history")) if h.get("what") == "dropped"), None)
        back = RETURN_WORDS.get(str(lead["returned"]), str(lead["returned"]))
        reason = str((drop or {}).get("why") or "")
        change = ("Came back", f"{back[:1].upper()}{back[1:]}." + (
            f" Dropped on {components.date_words(str(drop.get('at') or '')[:10])}, "
            f"{DROP_WORDS.get(reason, reason)}." if drop else ""))
    else:
        rule = rule_text(lead.get("rule"), short=True)
        why = (f"{SENTENCES['by']} {rule}." if rule else "") + (f" In the finding \u201c{held[0]['headline']}\u201d already." if held else "")
        if lead.get("found_at"):
            why += " Found between two runs."
    return components.feed_row(
        href=href(page), title=lead_name(lead), change=change, summary=why.strip(),
        facts=components.facts_line(cves=[str(c.get("id") or "") for c in cves], score=f"CVSS {top:g}" if top else "No score yet",
                                    exploited=f"Exploited, says {' and '.join(said[:2])}" if said else False,
                                    when=str(lead.get("found_at") or "") or _day(lead), href=None))


def _fields(d: dict[str, Any], keys: list[str]) -> str:
    """Fields of the file with a value, under their label, values unchanged but for the rule, which stands in words."""
    out = []
    for k in keys:
        v = d.get(k)
        if isinstance(v, list) and all(isinstance(x, str) for x in v):
            v = ", ".join(v)
        if v is None or v == "" or isinstance(v, (dict, list)):
            continue
        v = ("yes" if v else "no") if isinstance(v, bool) else rule_text(str(v).removeprefix("advisory: ")) if k == "rule" else _stamp(v)
        out.append((FIELD_WORDS.get(k, k.replace("_", " ").capitalize()), _e(v)))
    return components.pairs(out)


def _advisory(a: dict[str, Any], href: Callable[[Any], str]) -> str:
    """One computed advisory of an instance: what was computed, then its text or what it waits for."""
    name = _e(str(a.get("component") or a.get("product_id") or "Unnamed component"))
    if a.get("product_url"):
        name = f'<a href="{_e(href(a["product_url"]))}">{name}</a>'
    lead_keys = ["version", "version_as_of", "update", "rule", "computed_at"]
    known = {*lead_keys, "component", "sentences", "cves", "entry", "entry_link", "product_url", "wait"}
    said = "".join(f"<li>{_e(str(s))}</li>" for s in a.get("sentences") or [])
    cves = []
    for c in a["cves"]:
        url, title = str(c.get("vendor_url") or ""), " ".join(str(c.get("title") or "").split())
        vendor = f'<p><a href="{_e(url)}" target="_blank" rel="noopener noreferrer">Vendor page</a></p>' if re.match(r"https?://", url) else ""
        cves.append(_cve_line(c, href) + (f"<p>{_e(title)}</p>" if title else "")
                    + _fields(c, ["answer", "vex_status", "reason", "fixed", "detail", "evidence", "published", "epss"]) + vendor)
    link = a.get("entry_link")
    wait = a["wait"] if isinstance(a.get("wait"), dict) else {}
    if link:
        end = f'<b>Published</b> <a href="{_e(href(link["permalink"]))}">{_e(link["headline"])}</a>. Researched and composed by agents.'
    elif wait:
        end = (f'<b>No text yet.</b> No page to cite was found on {_day_tag(wait.get("at"))}: {_e(str(wait.get("tried") or ""))}. The next run tries again.')
    else:
        end = "<b>No text yet.</b> An agent researches and composes it in one of the next runs."
    return (f'<article class="row more-text" id="{_e(str(a.get("id") or ""))}"><h3 class="row-t">{name}</h3>'
            f'<p class="muted">Computed from public records, not reviewed.</p>{_fields(a, lead_keys)}<div class="prose"><ul>{said}</ul></div><p>{end}</p>'
            + components.closed_block(f"{plural(len(cves), 'CVE')} and all fields", "".join(cves) + _fields(a, [k for k in a if k not in known]), cls="more-text") + "</article>")


def standard_names(doc: Any) -> dict[str, dict[str, list[str]]]:
    """CPE and package URL by registry key, from config/product-names.yaml.
    Several editions can share one key."""
    out: dict[str, dict[str, list[str]]] = {}
    for p in _dicts(doc.get("products") if isinstance(doc, dict) else None):
        if not p.get("registry"):
            continue
        row = out.setdefault(str(p["registry"]), {"cpe": [], "purl": []})
        for kind in row:
            row[kind] += [str(x) for x in p.get(kind) or [] if str(x) not in row[kind]]
    return {k: v for k, v in out.items() if v["cpe"] or v["purl"]}


def rule_advisory_html(entry: dict[str, Any], *, prefix: str) -> str:
    """The line on an entry that a rule about the attack surface admitted, "" on every other."""
    block = entry.get("rule_advisory")
    if not isinstance(block, dict) or not block.get("rule"):
        return ""
    words = rule_text(re.sub(r"^advisory: ", "", str(block["rule"])))
    on = f" for {_e(str(block['component']))}" if block.get("component") else ""
    return (f'<p>Admitted by a rule{on}, not by triage: <b>{_e(words)}</b>. '
            f'<a href="{prefix}vulnerabilities/#advisories">Computed advisories</a></p>')


def rule_admission_html(entry: dict[str, Any], *, prefix: str, families: list[dict[str, Any]] = ()) -> str:
    """The line on an entry that a rule admitted, or that it extended
    later, "" on every other. The block came later when a changelog record of
    another run names it and the finding is younger than the entry."""
    block = entry.get("rule_admission")
    if not isinstance(block, dict) or not block.get("rule"):
        return ""
    family = str(block.get("family") or "")
    name = next((f["name"] for f in families if f["key"] == family), family)
    late = [r for r in _dicts(entry.get("updates")) if "rule_admission" in (r.get("fields") or []) and r.get("run_id") != entry.get("run_id")]
    if late and _when(block.get("computed_at")) > _when(entry.get("discovered_at")):
        how = f"Extended on {_e(max(str(r.get('at') or '') for r in late)[:10])} by the rule"
    else:
        how = "Admitted by a rule, not by triage"
    return (f'<p>{how}: {_e(rule_text(block["rule"]))}'
            f'{f" ({_e(name)})" if name else ""}. <a href="{prefix}vulnerabilities/#rules">How the rules work</a></p>')


def and_list(words: list[str]) -> str:
    return ", ".join(words[:-1]) + " and " + words[-1] if len(words) > 1 else "".join(words)


def score_words(score: list[Any], cid: str = "") -> str:
    """"9.3 (CVSS 4.0, the record's author)": whose score it is always stands beside it."""
    n, version, by = score
    whose = "GitHub" if by == "cna" and cid.startswith("GHSA-") else SCORER_WORDS.get(by, by)
    said = ", ".join(x for x in (f"CVSS {version}" if version else "", whose) if x)
    return f"{n:.1f}" + (f" ({said})" if said else "")


def records_of(cid: str, row: dict[str, Any]) -> list[tuple[str, str]]:
    """Label and address of the public records of an id."""
    out = [("GitHub advisory", f"https://github.com/advisories/{cid}")] if cid.startswith("GHSA-") else [
        ("CVE record", f"https://www.cve.org/CVERecord?id={cid}"), ("NVD", f"https://nvd.nist.gov/vuln/detail/{cid}")]
    ref = str(row.get("ref") or "")
    return out + ([(SENTENCES["advisory"], ref)] if re.match(r"https?://", ref) else [])


def _day_tag(day: Any) -> str:
    return components.time_tag(str(day or "")[:10])


def record_line(x: dict[str, Any]) -> str:
    """Who says what about a CVE: in the row of one without a page here, else on its page."""
    w, said = SENTENCES, []
    if exp := x.get("exploited"):
        said.append(_e(f"{w['says']} {and_list([SAYS_WORDS.get(b, b) for b in exp['by']])}") + (f", {w['since']} {_day_tag(exp['since'])}" if exp.get("since") else ""))
    if x.get("score"):
        _n, version, by = x["score"]
        whose = "GitHub" if by == "cna" and x["id"].startswith("GHSA-") else SCORER_WORDS.get(by, by)
        said.append(_e(f"{w['score']} {whose}" + (f", CVSS {version}" if version else "")))
    if x.get("poc"):
        said.append(_e(f"{w['poc']} {and_list([POC_WORDS.get(p, p) for p in x['poc']])}"))
    if x.get("src"):
        said.append(_e(f"{w['src']} {and_list([SRC_WORDS.get(k, k) for k in x['src']])}"))
    ref = str(x.get("ref") or "")
    link = f'<a href="{_e(ref)}" target="_blank" rel="noopener noreferrer">{w["advisory"]}</a>' if re.match(r"https?://", ref) else ""
    return " ".join(b for b in (". ".join(said) + "." if said else "", link) if b)


def row_cells(x: dict[str, Any], *, prefix: str) -> list[str]:
    """The five cells of a row: what public records say, and last what was
    decided and why. assets/js/vulns.js builds the same elements. Change both."""
    w, cid = SENTENCES, x["id"]
    href = f"{prefix}entities/{cid}/" if x.get("page") else records_of(cid, {})[0][1]
    out = "" if x.get("page") else ' target="_blank" rel="noopener noreferrer"'
    name = _e(lead_name(x)) if x.get("product") or x.get("vendor") else ""
    more = f' <span class="muted">{w["more"].format(x["more"])}</span>' if x.get("more") else ""
    what = (f'<a class="id" href="{_e(href)}"{out}>{cid}</a>{f" {name}" if name else ""}{more}',
            [_e(" ".join(str(x.get("title") or "").split())), "" if x.get("page") else record_line(x)])
    exp = x.get("exploited")
    used = w["kev" if "kev" in exp["by"] else "exploited"] if exp else ""
    fix, cls = "", ""
    if x.get("fix"):
        words, cls = FIX_WORDS[x["fix"][0]]
        fix = f'{w["fixed"]} {x["fix"][1]}' if x["fix"][1] else words
    elif x.get("no_action"):
        fix = w["no_action"]
    link = lambda e: f'<a href="{_e(prefix)}entries/{_e(e[0])}/">{_e(e[1])}</a>'  # noqa: E731
    why = [link(x["entry"])] if x.get("entry") else []
    if x.get("why"):
        why.append(_e(x["why"]))
    if x.get("named_in"):
        why.append(f'{w["named"]} {link(x["named_in"])}')
    if x.get("back"):
        why.append(f'{w["back"]} {_day_tag(x["back"])}')
    if x.get("gone"):
        why.append(f'{w["gone"]} {_day_tag(x["gone"])}')
    if x.get("rule"):
        why.append(f'{w["by"]} {_e(rule_text(x["rule"]))}')
    elif x["status"] == "tracked":
        why.append(w["none"])
    word = DAY_WORDS[x["what"]]
    day = f'{f" {word}" if word else ""} {_day_tag(x["day"])}' if x.get("day") else ""
    c = components.cell
    return [c(what[0], sub_html=what[1]),
            c(_e(used) or (w["exploit"] if x.get("poc") else ""), cls="crit" if exp else "", sub_html=w["exploit"] if exp and x.get("poc") else ""),
            c(_e(fix), cls=cls),
            c(f'{x["score"][0]:.1f}' if x.get("score") else "", cls="num", label="CVSS" if x.get("score") else ""),
            c(f'<b>{STATUS_WORDS[x["status"]]}</b>{day}', cls="said", sub_html=why)]


def _reads_table(days: list[dict[str, Any]]) -> str:
    """What the reads of 14 days took in and what was left of it, by day."""
    if not days:
        return ""
    cols = (("read", "Records read"), ("rows", "Rows written"), ("due", "Findings due"), ("leads", "Leads"))
    c = components.cell
    rows = [[c(_day_tag(d["day"]), sub_html="" if d["reads"] == 1 else f'{d["reads"]} reads' if d["reads"] else "no read, the next one covers this day")]
            + [c(f"{d[k]:,}" if d["reads"] else "", cls="num", label=w if d["reads"] else "") for k, w in cols] for d in days]
    return components.table(["Day (UTC)", *(w for _k, w in cols)], rows, caption="New and changed records by day, and what the rules chose of them")


def _rules_html(rules: list[dict[str, str]]) -> str:
    """Every rule of config/vulnerability-rules.yaml in words, with its action."""
    if not rules:
        return f"<p>{NO_RULES}</p>"
    does = {k: a.does.replace("`", "") for k, a in vk.vr.ACTIONS.items()}
    rows = lambda asked: "".join(f'<li><b>{_e(r["then"].capitalize())}</b> when {_e(r["words"])}.</li>' for r in rules if r["asked"] == asked)  # noqa: E731
    out = ("<p>Each rule asks the public record of a CVE and leads to an action. When several hold, the strongest action wins, then the first rule. "
           + " ".join(f"<b>{_e(k.capitalize())}</b>: {_e(text)}." for k, text in does.items() if any(r["then"] == k for r in rules)) + "</p>")
    for asked, head in (("cve", "Rules about every CVE"), ("surface", "Rules about the products an organization has configured")):
        if any(r["asked"] == asked for r in rules):
            out += f"<h3>{head}</h3><ul>{rows(asked)}</ul>"
    return out


def _products_html(index: dict[str, Any]) -> str:
    line = lambda x: f'<li><b>{_e(x["vendor"])}</b>: {_e(x["products"])}</li>'  # noqa: E731
    fams = "".join(f'<h3>{_e(f["name"])}</h3><ul>{"".join(map(line, f["products"]))}</ul>' for f in index["families"])
    run = (f'<h3>Run by the vendor</h3><p>Services the vendor patches itself. No rule counts them as well known.</p><ul>{"".join(map(line, index["vendor_run"]))}</ul>'
           if index["vendor_run"] else "")
    return ('<p>Products in wide use anywhere, in the groups that a rule can name. The list does not say what an organization runs. '
            f"A product that is missing here is judged by an agent, it is never excluded.</p>{fams}{run}") if index["families"] else "<p>The list could not be read by this build.</p>"


_CHIPS = (("decided", "Decided"), ("entry", "Published"), ("due", "Finding due"), ("lead", "Open lead"), ("dropped", "Dropped"), ("tracked", "Tracked"), ("all", "All"))


def _form(index: dict[str, Any]) -> str:
    """The controls. Each stands in the address under its name (vulns.js). The
    search stays in view, the rest is a panel that the phone closes."""
    chips = "".join(f'<button type="button" class="chip" data-vn-status="{v}" aria-pressed="{"true" if v == "decided" else "false"}">{t}</button>' for v, t in _CHIPS)
    choose = components.select_field
    panel = (f'<fieldset><legend>Status</legend><div class="btns">{chips}</div></fieldset>'
             + choose("Time", "days", [("1", "Last day"), ("7", "Last 7 days"), ("30", "Last 30 days"), ("90", "Last 90 days"), ("all", "Any time")], selected=str(PAGE_DAYS))
             + choose("Exploitation", "exploited", [("", "Any"), ("any", "Exploited"), ("kev", "In CISA KEV"), ("cisa", "Says CISA"), ("euvd", "Says ENISA's EUVD"), ("msrc", "Says Microsoft"), ("poc", "Public exploit")])
             + choose("CVSS", "score", [("", "Any"), ("9", "9.0 and up"), ("7", "7.0 and up"), ("none", "No score")])
             + choose("Well-known product", "family", [("", "Any product"), *((f["key"], f["name"]) for f in index["families"])]))
    return ('<form class="js" data-vn-form role="search">' + components.text_field("Search", hint="CVE, vendor or product", data={"name": "q"})
            + components.filter_box(panel, open=True) + "</form>")


def render_body(v: dict[str, Any], stream: dict[str, Any], *, prefix: str, site_url: str) -> str:
    """The page: one sentence, the controls, the rows. Rules, list, sources and
    reads are closed blocks below them. `stream` is the payload of `build`: its
    reads and, in an organization's own instance, the computed advisories."""
    def href(url: Any) -> str:
        return prefix + str(url or "").removeprefix(site_url)

    ix, advisories = v["index"], stream["advisories"]
    data = f"{prefix}data/vulns/"
    rows = opening(v)
    head = ['<p class="muted">The rows come from public records and are not reviewed. A CVE without a row here is not judged safe. <a href="#rules">How a CVE gets here</a></p>']
    warn = lambda html_text: head.append(f'<p class="warn">{html_text}</p>')  # noqa: E731
    missed = [w[0].upper() + w[1:] for w in [and_list(ix["unread_sources"])] if w]
    if ix["status"] == "not-read":
        warn("No run has read the public records yet. New rows appear after the first one that does.")
    elif ix["status"] == "unreadable":
        warn("The list of open leads could not be read by this build, so leads can be missing.")
    elif missed or ix["status"] != "ok":
        warn(f'{_e(missed[0]) if missed else "A source"} could not be read at the last try, so rows can be missing. The next read starts where the last good one ended.')
    if any(p["damaged"] for p in ix["parts"]) or any(h.startswith("Rows on file: ") for h in ix["holes"]):
        warn('Some rows on file could not be read. <a href="#holes">Which ones</a>')
    if advisories:
        head.append(f'<p><a href="#advisories">{components.plural(len(advisories), "computed advisory", "computed advisories")}</a> for the products of this organization</p>')
    shown = rows[:ROWS_SHOWN]
    count = f"{plural(len(rows), 'CVE')} decided in the last {PAGE_DAYS} days" + (f", {len(shown)} shown" if len(shown) < len(rows) else "")
    total = sum(ix["totals"].values())
    listing = components.table(COLUMNS, [row_cells(x, prefix=prefix) for x in shown], caption="CVEs, exploited ones first, then the newest decision",
                               row_data=[{"data-id": x["id"]} for x in shown])
    body = (f'<p class="muted small" role="status" data-vn-count>{count}</p>'
            '<noscript><p class="muted">The search and the filters need JavaScript. This page shows the newest decisions, '
            '<a href="#data">the data files</a> hold every row.</p></noscript>'
            f'<div class="cve-rows" data-vn-rows data-vn-base="{data}" data-vn-size="{PORTION}" data-vn-all="{len(rows)}"{"" if rows else " hidden"}>{listing}</div>'
            f'<p class="muted" data-vn-empty{" hidden" if rows else ""}>Nothing was decided in the last {PAGE_DAYS} days.</p>'
            '<div class="more-text" data-vn-facts hidden></div>'
            '<div class="btns" data-vn-note role="status" hidden></div>'
            f'<p class="btns">{components.button("Show more", data={"data-vn-more": True}, js=True, hidden=True)}</p>')
    parts = [components.page_head("Vulnerabilities", "Every CVE we looked at, and what we decided.", body="".join(head)),
             components.section("CVEs", body, side_html=_form(ix))]
    if advisories is not None:
        parts.append(components.section("Computed advisories", "".join(_advisory(a, href) for a in advisories) or components.empty("No rule raised one at the last update."),
                                        id="advisories", count=len(advisories)))
    fold = lambda at, title, inner: components.closed_block(title, f'<div class="prose more-text">{inner}</div>', id=at)  # noqa: E731
    good = lambda x: (f'{"Not read at the last try. Last good read" if x["missed"] else "Last good read"} {_when_tag(x["read_at"])}' if x["read_at"] else "No good read on record") + "."  # noqa: E731
    sources = "".join(f'<li><b>{_e(x["name"][0].upper() + x["name"][1:])}</b>: {_e(x["gives"])}. {good(x)}</li>' for x in ix["sources"])
    # The one HTML way to the page of a CVE that was dropped before this week.
    dropped = sorted((x for x in v["rows"].values() if x["status"] == "dropped" and x.get("page")), key=lambda x: (x["day"], x["id"]), reverse=True)
    dropped_list = components.names([(f'<a class="id" href="{prefix}entities/{_e(x["id"])}/">{_e(x["id"])}</a>', _e(lead_name(x)) if x.get("product") or x.get("vendor") else "", _day_tag(x["day"])) for x in dropped])
    since = f"<li>Rows start with the CVEs published on {_day_tag(ix['rows_since'])}.</li>" if ix["rows_since"] else ""
    fw = FACT_WORDS
    since += (f'<li>The search shows every score, the KEV listing and the products with their ranges of a CVE whose id is entered. '
              f'{fw["since"].format(_day_tag(ix["facts_since"])) if ix["facts_since"] else fw["never"]} {fw["nothing"]}</li>')
    fact_files = ((f' The facts of every CVE on file stand in {plural(len(ix["facts_parts"]), "file")} of their own, which index.json lists, also for a CVE that this page lists no more.'
                   if ix["coverage"]["facts_on_site"] == "all" else f' The facts of these rows stand in {plural(len(ix["facts_parts"]), "file")} of their own, which index.json lists.')
                  if ix["facts_parts"] else "")
    parts.append(components.section("How a CVE gets here", (
        (components.closed_block(f"Every dropped CVE, {len(dropped):,}", dropped_list, id="dropped", cls="more-text") if dropped else "")
        + fold("rules", "The rules in full", f'{_rules_html(ix["rules"]["list"])}'
             "<p>Agents research every lead, and only one that meets the same bar as every finding is published. A finding that a rule admitted is researched, "
             "written and verified by agents too, and they set its priority. No human reviews either. Every other CVE keeps its row and nothing else.</p>")
        + fold("products", "The list of well-known products", _products_html(ix))
        + components.closed_block("The six sources and when they were read", f'<div class="prose more-text"><ul>{sources}</ul></div>{_reads_table(stream["days"])}', id="sources", cls="more-text")
        + fold("holes", "What this page cannot show", f"<ul><li>A CVE without a row here is not cleared, and a drop is a decision about publishing, not about risk.</li>{since}"
               f'<li>Rows of CVEs that no rule chose stay {KEEP_DAYS} days.</li>' + "".join(f"<li>{_e(h)}</li>" for h in ix["holes"]) + "</ul>")
        + fold("data", "The rows as data", f'<p><a href="{data}index.json">index.json</a> explains every field and names all parts. '
               f'<a href="{data}decided.json">decided.json</a> holds the decisions of {KEEP_DAYS} days, '
               f'<a href="{data}on-file.json">on-file.json</a> the earlier ones. {total:,} rows in all.{fact_files}</p><p>By day of publication: '
               + ", ".join(f'<a href="{data}{_e(p["file"])}">{_day_tag(p["day"])}</a>' for p in ix["parts"] if p["kind"] == "day") + ".</p>"))))
    return "\n".join(parts)


def _when_tag(ts: Any) -> str:
    return components.time_tag(ts, clock=True) + " UTC"

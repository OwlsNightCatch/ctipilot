"""The page /vulnerabilities/ with its data files under data/vulns/, and
data/cve-stream.json: one row for every CVE the pipeline reads, what public
records say about it and what became of it.

Reads state/cves/ (the rows, through tools/vuln_rows.py), state/cve_stream.json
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
  build                the state file plus resolved links -> data/cve-stream.json, the leads and advisories
  build_rows, files    rows, decisions and entries -> the rows of the page, cut into data/vulns/*.json
  render_body          both -> the page's HTML. assets/js/vulns.js filters and loads the parts
  row_html             one row. vulns.js writes the same markup, site/browser_check.js compares them
  short_row            one lead for the landing page
  standard_names, names_html
                       CPE and package URL of a product page, from config/product-names.yaml
  rule_advisory_html, rule_admission_html
                       the line on an entry that a rule admitted

Pure functions but for the two loaders, no import from build.py (like reader_view.py).
"""

from __future__ import annotations

import html
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

import content_model

_TOOLS = str(Path(__file__).resolve().parents[1] / "tools")
if _TOOLS not in sys.path:
    sys.path.append(_TOOLS)
import vuln_known as vk  # noqa: E402  (the list of well-known products, and through it the rules)
import vuln_rows as vw  # noqa: E402  (the rows, their files and the status)

PAGE_DAYS = 7          # the page opens on what was decided in these days
KEEP_DAYS = 90         # days of rows on the site
UNREAD_DAYS = 3        # after so many days a source that only the watch reads counts as unread
ROWS_SHOWN = 100       # rows in the HTML, the most a reader without JavaScript gets
PORTION = 50           # rows that "Show more" adds
WHY_CHARS = 160        # of a headline in a row
TABLE_DAYS = 14        # days in the table of reads
CVES_OPEN = 3          # CVEs shown per lead before the fold
MAX_BYTES = 16 * 1024 * 1024  # of a state file
PART_MAX = 4 * 1024 * 1024    # of one data file under data/vulns/

COMMENT = (
    "DEPRECATED: this file goes with a later release. Every CVE with its status "
    "stands in data/vulns/ (start at data/vulns/index.json), page /vulnerabilities/. "
    "Leads that rules raised from public CVE records, and what became of "
    "each. Computed, not reviewed. status: ok | source-unread (a source could "
    "not be read, leads can be missing) | not-read (no fire has read the "
    "stream yet) | unreadable (the state file is damaged). unread_sources[] "
    "names what the last read missed. leads[] cover 14 days, one per vendor, "
    "product, day and rule. disposition: null (open) | entry:<id> | "
    "update:<id> | covered:<id> | dropped:<gate|scope|no-detail|duplicate|"
    "carried>. outcome.reviewed says whether a published entry exists today, "
    "outcome.entries[] link it, cves_named counts the lead's CVEs those "
    "entries name. url and product_url open this site's page, null when it "
    "has none. outcome.open is true while nobody has decided the lead. "
    "returned says what brought a dropped CVE back, history[] are its earlier "
    "events, found_at is the time of a read between two fires. cpe[], purl[] "
    "and vendor_cpe are names for other tools, never matched here. reads[] are "
    "the reads of 90 days: records read, records that met a rule, leads, rows "
    "written and findings that a rule with the action entry made (due). days[] adds them up by UTC day. "
    "holes[] and carried_over say what the stream does not show. "
    "unknown_vendors[] gets no rows since 2026-12-27: each such flaw is a row there. A null value means the public record does not say. "
    "exploited.since is the day of the CISA KEV listing or of CISA's "
    "assessment, not of the first attack. [removed] stands for a string in "
    "the shape of a key. Absence of a CVE here is no all-clear. advisories[] is filled only in an "
    "organization's own instance."
)

DROP_WORDS = {
    "gate": "did not meet the inclusion bar",
    "scope": "outside the scope of the profile",
    "no-detail": "no source beyond the CVE record",
    "duplicate": "same finding as another lead",
    "not-in-entry": "not named in the published entry for this lead",  # stream-close writes it, for some CVEs of a lead
    "rule-no-longer-met": "the rule that chose it does not hold any more",
    "carried": "not yet researched",
}
GONE = "the entry it names is not on this site"
ENTRY_WORDS = {"update": "updated from this lead", "covered": "published before"}
SOURCE_WORDS = {"cve-list": "the CVE list", "kev": "CISA KEV", "epss": "EPSS", "euvd": "ENISA's EUVD", "msrc": "Microsoft", "github": "GitHub"}
SOURCE_HELP = {
    "cve-list": "every public CVE record, with CISA's assessment", "kev": "flaws CISA lists as exploited", "epss": "a daily estimate of exploitation",
    "euvd": "the EU's vulnerability database", "msrc": "Microsoft's update guide", "github": "reviewed advisories, also those without a CVE. Read by the watch between the fires",
}
SCORER_WORDS = {"cna": "the record's author", "cisa": "CISA", "euvd": "ENISA's EUVD", "vendor": "the vendor", "entry": "the published entry"}
# Words of a row. index.json carries them all, so vulns.js holds no copy.
SAYS_WORDS = {"kev": "CISA KEV", "cisa": "CISA", "euvd": "ENISA's EUVD", "msrc": "Microsoft", "entry": "the published entry"}
POC_WORDS = {"cisa": "CISA", "cna": "the record's author", "ref": "a reference of the record"}
SRC_WORDS = {"cve": "the CVE list", **{k: v for k, v in SOURCE_WORDS.items() if k != "cve-list"}}
STATUS_WORDS = {"entry": "Published entry", "due": "Entry due", "lead": "Open lead", "dropped": "Dropped", "tracked": "Tracked"}
DAY_WORDS = {"entry": "since", "due": "since", "lead": "since", "dropped": "on", "tracked": "published", "changed": "changed"}
NO_RULES = "The rules could not be read by this build."
SENTENCES = {"none": "No rule chose it", "will": "The next fire writes it", "cite": "Waits for a page that can be cited", "waits": "Waits for the next fire",
             "again": "Reported as exploited since, an update follows", "named": "Named in", "by": "Chosen by", "src": "Named by", "gone": "The record was withdrawn on", "no_action": "no customer action required, says Microsoft",
             "no_score": "no score", "exploited": "exploited, says", "since": "on record since", "poc": "public exploit, named by", "more": "and {} more", "advisory": "Advisory",
             "back": "Came back on"}
RULE_WORDS = {
    "network": "over the network", "no-privileges": "no login", "no-user": "no user action",
    "total": "total impact", "known-vendor": "known vendor",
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
    data/cve-stream.json keeps the record's own characters."""
    clean = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", " ", text).replace("\u2014", "-")
    return re.sub(r"CODE(?=\d)", "&#67;ODE", html.escape(clean))


# === DATA ==============================================================

def load(path: Path) -> Any:
    """The parsed file, None when absent. A damaged one is announced and never
    fails the build, and the page does not mistake it for "never read"."""
    if not path.is_file():
        return None
    try:
        if path.stat().st_size > MAX_BYTES:
            raise ValueError("file too large")
        return json.loads(path.read_text(encoding="utf-8"))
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
        out.append({"day": day, "reads": len(rows), **{k: sum(_int(r.get(k)) for r in rows) for k in ("read", "met", "leads", "unknown", "rows", "due")}})
    return out


def build(state: Any, advisories: Any, *, entries: list[dict[str, Any]], site_url: str,
          cve_pages: set[str], product_url: Callable[[str], str],
          mask: Callable[[str], str]) -> dict[str, Any]:
    """data/cve-stream.json, which the page renders. `cve_pages` are the CVE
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

    def named_rows(rows: Any) -> list[dict[str, Any]]:
        return [dict(u, cves=[{"id": str(c), "url": f"{site_url}entities/{c}/" if c in cve_pages else None}
                              for c in u.get("cves") or [] if isinstance(c, str)]) for u in _dicts(rows)]

    # Fields that rows from before v4.161 do not have.
    empty = {"vendor_cpe": None, "cpe": [], "purl": []}
    leads = []
    for lead in _dicts(read.get("leads")):
        lead = {**empty, "found_at": None, "returned": None, "history": [], **lead}
        kind, _, arg = str(lead.get("disposition") or "").partition(":")
        ids = [str(c.get("id")) for c in _dicts(lead.get("cves"))]
        found = [arg] if kind in ("entry", "update", "covered") else []
        found += [x for i in ids for x in naming.get(i, [])[:1]]
        hits = {h["id"]: h for h in map(entry, found) if h}
        named = {str(c.get("id")) for h in hits for c in by_id[h].get("cves") or [] if isinstance(c, dict)}
        leads.append(dict(lead, cves=linked(lead.get("cves")), product_url=product(lead.get("product_id")), outcome={
            "reviewed": bool(hits), "open": _is_open(lead), "entries": list(hits.values()), "cves_named": len(named & set(ids)),
            "words": (ENTRY_WORDS.get(kind, "") if hits else
                      "waits for the next fire" if not kind else
                      DROP_WORDS.get(arg, arg) if kind == "dropped" else
                      GONE)}))
    reads = [{"unknown": 0, "rows": None, "due": None, **r} for r in _dicts(read.get("reads"))]
    over = read.get("carried_over") if isinstance(read.get("carried_over"), dict) else {}
    return _masked({
        "_comment": COMMENT, "deprecated": True, "version": read.get("version") or 1, "page": f"{site_url}vulnerabilities/",
        "last_read": read.get("last_read"), "status": str(read.get("status") or ("ok" if read else "not-read")),
        "unread_sources": _unread(read), "leads": leads, "carried_over": dict({"count": 0, "ids": []}, **over),
        "holes": [str(h) for h in read.get("holes") or []], "unknown_vendors": named_rows(read.get("unknown_vendors")),
        "reads": reads, "days": _days(reads),
        # null: no advisory file, as in every repository without a filled profile.
        "advisories": None if not isinstance(advisories, list) else [
            dict({"wait": None, **empty, **{k: v for k, v in a.items() if k != "priority"}}, cves=linked(a.get("cves")), product_url=product(a.get("product_id")), entry_link=entry(a.get("entry")))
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
    for i in [i for i, r in rows.items() if not _whole(r)]:
        say.append(f"{vw.path_of(rows.pop(i))}: the row of {i} has another shape")
    if say:
        print(f"warning: state/cves: {len(say)} files or lines not readable, first {say[0]}; /vulnerabilities/ says so", file=sys.stderr)
    return rows, say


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
        out.update(rules=vk.vr.described(read), lead=vk.vr.text_of(read, "lead"), entry=vk.vr.text_of(read, "entry"))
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


_KEPT = ("id", "pub", "vendor", "product", "more", "title", "score", "exploited", "poc", "no_action", "src", "known", "rule", "ref", "gone")


def build_rows(rows: dict[str, dict[str, Any]], problems: list[str], *, stored: dict[str, list[dict[str, Any]]], history: dict[str, dict[str, Any]],
               state: Any, cves: dict[str, dict[str, Any]], mentions: dict[str, list[str]], entries: list[dict[str, Any]],
               names: dict[str, tuple[str, str]], kev: dict[str, Any], reason: Callable[[dict[str, Any]], str], pages: set[str],
               products: dict[str, Any], today: str, built: str, mask: Callable[[str], str]) -> dict[str, Any]:
    """Everything data/vulns/ holds: {"index", "rows" by id, "parts" by file name}.
    `stored` and `history` are the events and states of site/cve_history.py,
    `cves` and `mentions` those of data/cves.json, `names` gives title and
    product of a CVE without a row, `reason` the words of a drop, `pages` the
    ids with a page here."""
    read = state if isinstance(state, dict) else {}
    by_id = {e["id"]: e for e in entries}
    due = {str(c): d for d in open_due(read) for c in d["cves"]}
    # The history knows which leads wait: site/cve_history.py read the same state file.
    waits = {i for i, rec in history.items() if rec["state"] == "lead"} | set(due)
    also: dict[str, list[str]] = {}
    for i, r in rows.items():
        if r.get("same_as"):
            also.setdefault(r["same_as"], []).append(i)
    head = lambda e: [e["id"], " ".join(str(e.get("headline") or e.get("title") or e["id"]).split())[:WHY_CHARS]]  # noqa: E731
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
    sources = read.get("sources") if isinstance(read.get("sources"), dict) else {}
    names_missing = _unread(read)
    counts: dict[str, dict[str, int]] = {}
    for x in out.values():
        if first <= str(x.get("pub") or "") <= today:
            counts.setdefault(x["pub"], dict.fromkeys(STATUS_WORDS, 0))[x["status"]] += 1
    index = _masked({
        "_comment": ROWS_COMMENT, "schema": 1, "built": built, "today": today, "days": KEEP_DAYS,
        "rows_since": min((p["day"] for p in listed if p["kind"] == "day"), default=None),
        "status": str(read.get("status") or ("ok" if read else "not-read")), "last_read": read.get("last_read"), "unread_sources": names_missing,
        "sources": [{"key": k, "name": w, "gives": SOURCE_HELP[k], "read_at": (sources.get(k) or {}).get("read_at") if isinstance(sources.get(k), dict) else None,
                     "ok": bool(isinstance(sources.get(k), dict) and sources[k].get("ok")), "missed": w in names_missing} for k, w in SOURCE_WORDS.items()],
        "holes": [str(h) for h in read.get("holes") or [] if not _OWN_FIELD_RE.match(str(h))]
                 + [f"Rows on file: {p}" for p in problems[:20]] + ([f"{len(problems) - 20} more lines of rows could not be read"] if len(problems) > 20 else [])
                 + ([products["problem"]] if products["problem"] else []),
        "rules": {"lead": products.get("lead", NO_RULES), "entry": products.get("entry", NO_RULES), "list": products.get("rules", [])}, "families": products["families"], "vendor_run": products["vendor_run"],
        "totals": {s: sum(x["status"] == s for x in out.values()) for s in STATUS_WORDS},
        "counts": [{"day": d, **counts[d]} for d in sorted(counts, reverse=True)],
        "parts": listed, "words": {"status": STATUS_WORDS, "day": DAY_WORDS, "says": SAYS_WORDS, "poc": POC_WORDS, "src": SRC_WORDS, "score": SCORER_WORDS,
                                   "rule": {}, "sentence": SENTENCES},
    }, mask)
    return {"index": index, "rows": out, "parts": parts}


ROWS_COMMENT = (
    "Every CVE this site has a row for, from public records, NOT REVIEWED. status: entry (a published entry holds it, researched and verified by "
    "agents) | due (a rule with the action entry admitted it, its entry is not written yet, why says what it waits for) | lead (open) | dropped (a fire decided not to publish it, why says why) | tracked (no rule chose it). parts[] names the files beside "
    "this one: decided (every row of the last 90 days that is not tracked, and older exploited ones), on-file (every other CVE on file: decided "
    "earlier, or named in the text of an entry), day (all rows of the CVEs published on that day), older (CVEs published before the first day "
    "file whose record changed in 90 days). A part of more than 4 MiB is cut into several. A CVE can stand in two parts with the same row. "
    "rows_since is the day of the first day file, null without one. A row: id (CVE or GHSA), pub (day of publication), day and what (the day of the decision, of publication, or of the last change of an older "
    "record), score [number, CVSS version, who gave it], exploited {by[], since: the first day anybody gives}, poc[] (who names a public exploit), "
    "rule (the name of the rule it met first, rules.list[] says what each rule asks for and does today), src[] (which sources name it), known (group of the list of well-known products), no_action (Microsoft says customers have "
    "nothing to do), ref (advisory), entry and named_in [entry id, headline], also[] (GitHub's earlier ids), page (true: /entities/<id>/ exists). "
    "A key without a value is left out, and says nothing: absence is no all-clear. A drop is a decision about publishing, not about risk."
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
            listed.append({"file": name, "kind": kind, "day": day or None, "rows": len(some), "bytes": len(part_text(name, some).encode()), "damaged": day in broken})
    return parts, listed


def _line(x: Any) -> str:
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def part_text(name: str, rows: list[dict[str, Any]]) -> str:
    return f'{{"schema":1,"part":{json.dumps(name.removesuffix(".json"))},"rows":[' + ",\n".join(map(_line, rows)) + "]}\n"


def files(v: dict[str, Any]) -> dict[str, str]:
    """{path below data/vulns/: text}."""
    return {"index.json": json.dumps(v["index"], ensure_ascii=False, sort_keys=True, separators=(",", ":")), **{n: part_text(n, xs) for n, xs in v["parts"].items()}}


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


def _span(text: str, cls: str = "") -> str:
    return f'<span class="{cls}">{text}</span>' if cls else f"<span>{text}</span>"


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


def _cve_line(c: dict[str, Any], href: Callable[[Any], str]) -> str:
    cid = _e(str(c.get("id") or ""))
    bits = [f'<span><a class="fx--cve" href="{_e(href(c["url"]))}">{cid}</a></span>' if c.get("url") else _span(cid, "fx--cve")]
    cvss = c.get("cvss") if isinstance(c.get("cvss"), dict) else {}
    by = str(cvss.get("by") or "")
    bits.append(_span(f'<b>{_e(str(cvss["score"]))}</b>' + (f" by {_e(SCORER_WORDS.get(by, by))}" if by else ""))
                if cvss.get("score") is not None else _span("no score yet"))
    exp = c.get("exploited") if isinstance(c.get("exploited"), dict) else {}
    if exp.get("by"):
        # `since` is the day of the KEV listing, else of CISA's assessment. Neither is the day of the first attack.
        day, by = str(exp.get("since") or ""), [str(b) for b in exp["by"]]
        words = {"kev": "in CISA KEV" + (f" since {day}" if day else ""),
                 "cisa": "CISA says active" + (f", assessed {day}" if day and "kev" not in by else ""), "entry": "an entry says so",
                 "euvd": "ENISA's EUVD says so", "msrc": "Microsoft says so"}
        bits.append(_span(f"exploited: {_e(', '.join(words.get(b, b) for b in by))}", "fx--bad"))
    if "automatable" in c and c["automatable"] is None:
        bits.append(_span("CISA has not assessed it"))
    return "".join(bits)


def _quote(c: dict[str, Any]) -> str:
    """The flaw's title as the record's author wrote it, marked as a quotation."""
    title = " ".join(str(c.get("title") or "").split())
    return f'<p class="row-s"><q>{_e(title)}</q></p>' if title else ""


def _outcome(o: dict[str, Any], n: int, href: Callable[[Any], str], note: str = "") -> str:
    if not o["reviewed"] and o.get("open"):
        return f'<p class="st-out"><b>Open lead</b> <span>{_e(o["words"])}</span></p>'
    if not o["reviewed"]:
        return f'<p class="st-out"><b>{"Dropped" if str(o["words"]) != GONE else "No published entry"}</b> <span>{_e(": ".join(x for x in (o["words"], note) if x))}</span></p>'
    links = " ".join(f'<a href="{_e(href(h["permalink"]))}">{_e(h["headline"])}</a>' for h in o["entries"])
    part = f'names {o["cves_named"]} of {n} CVEs' if 0 < o["cves_named"] < n else ""
    small = ", ".join(x for x in (o["words"], part) if x)
    return (f'<p class="st-out st-out--yes"><b>Published entry</b> {links}' + (f" <span>{small}</span>" if small else "") + "</p>")


def lead_name(lead: dict[str, Any]) -> str:
    """Vendor and product once: many records repeat the vendor in the product's name."""
    vendor, product = (" ".join(str(lead.get(k) or "").split()) for k in ("vendor", "product"))
    return (product if product.lower().startswith(vendor.lower()) else f"{vendor} {product}".strip()) or "Unnamed product"


def _linked_name(lead: dict[str, Any], href: Callable[[Any], str]) -> str:
    name = _e(lead_name(lead))
    return f'<a href="{_e(href(lead["product_url"]))}">{name}</a>' if lead.get("product_url") else name


def _found(lead: dict[str, Any]) -> str:
    """How a lead got here when it was no fire that found it fresh."""
    if lead.get("found_at"):
        return f". Found between two fires on {_e(_stamp(lead['found_at']))}"
    since = str(lead.get("carried_from") or "")
    return f". Waiting since {_e(since[:10])}" if since and _is_open(lead) else ""


def _returned(lead: dict[str, Any], href: Callable[[Any], str]) -> str:
    """The line of a lead whose CVE was dropped before: what is new, and why it was dropped then."""
    if not lead.get("returned"):
        return ""
    # cve_history knows the words for a reason, and it imports this module.
    drop = next((h for h in _dicts(lead.get("history")) if h.get("what") == "dropped"), None)
    why = str(lead["returned"])
    text = f"<b>Came back</b>: {_e(RETURN_WORDS.get(why, why))}."
    if drop:
        reason = str(drop.get("why") or "")
        said = ": ".join(x for x in ({**DROP_WORDS, "borderline": "judged borderline and left out"}.get(reason, reason),
                                     " ".join(str(drop.get("note") or "").split())) if x)
        text += f" Dropped on {_e(str(drop.get('at') or '')[:10])}, {_e(said)}"
    page = next((c["url"] for c in lead["cves"] if c.get("url")), None)
    return f'<p class="st-why st-back">{text}' + (f' <a href="{_e(href(page))}#triage-history">History</a>' if page else "") + "</p>"


def short_row(lead: dict[str, Any], href: Callable[[Any], str]) -> str:
    """One open lead on the landing page: product, CVEs, reason, day."""
    cves = lead["cves"]
    more = f'<p class="st-why">and {plural(len(cves) - CVES_OPEN, "more CVE")}</p>' if len(cves) > CVES_OPEN else ""
    held = lead["outcome"]["entries"]
    entry = (f'<p class="st-why">On file: <a href="{_e(href(held[0]["permalink"]))}">{_e(held[0]["headline"])}</a></p>' if held else "")
    return (f'<article class="row"><h3 class="row-t">{_linked_name(lead, href)}</h3><time class="row-w">{_e(_day(lead))}</time>'
            + "".join(f'<p class="fx-line">{_cve_line(c, href)}</p>' for c in cves[:CVES_OPEN]) + more
            + (_returned(lead, href) or f'<p class="st-why">Rule: {_e(rule_words(lead.get("rule"), short=True))}{_found(lead)}</p>') + entry + "</article>")


def _fields(d: dict[str, Any], keys: list[str]) -> str:
    """Fields of the file with a value, under their label, values unchanged but for the rule, which stands in words."""
    out = []
    for k in keys:
        v = d.get(k)
        if isinstance(v, list) and all(isinstance(x, str) for x in v):
            v = ", ".join(v)
        if v is None or v == "" or isinstance(v, (dict, list)):
            continue
        v = ("yes" if v else "no") if isinstance(v, bool) else rule_words(str(v).removeprefix("advisory: ")) if k == "rule" else _stamp(v)
        out.append(f'<div class="fs"><dt>{_e(FIELD_WORDS.get(k, k.replace("_", " ").capitalize()))}</dt><dd>{_e(v)}</dd></div>')
    return f'<dl class="fstrip">{"".join(out)}</dl>' if out else ""


def _advisory(a: dict[str, Any], href: Callable[[Any], str]) -> str:
    name = _e(str(a.get("component") or a.get("product_id") or "Unnamed component"))
    if a.get("product_url"):
        name = f'<a href="{_e(href(a["product_url"]))}">{name}</a>'
    lead_keys = ["version", "version_as_of", "update", "rule", "computed_at"]
    known = {*lead_keys, "component", "sentences", "cves", "entry", "entry_link", "product_url", "wait"}
    said = "".join(f"<li>{_e(str(s))}</li>" for s in a.get("sentences") or [])
    cves = []
    for c in a["cves"]:
        url = str(c.get("vendor_url") or "")
        vendor = (f'<p class="st-why"><a href="{_e(url)}" target="_blank" rel="noopener noreferrer">Vendor page</a></p>'
                  if re.match(r"https?://", url) else "")
        cves.append(f'<div class="st-cve"><p class="fx-line">{_cve_line(c, href)}</p>{_quote(c)}'
                    f'{_fields(c, ["answer", "vex_status", "reason", "fixed", "detail", "evidence", "published", "epss"])}{vendor}</div>')
    link = a.get("entry_link")
    wait = a["wait"] if isinstance(a.get("wait"), dict) else {}
    if link:
        end = _outcome({"reviewed": True, "entries": [link], "cves_named": 0, "words": "researched and composed by agents"}, 0, href)
    elif wait:
        end = (f'<p class="st-out"><b>No text yet</b> <span>No page to cite was found on {_e(str(wait.get("at") or "")[:10])}: '
               f'{_e(str(wait.get("tried") or ""))}. The next fire tries again.</span></p>')
    else:
        end = '<p class="st-out"><b>No text yet</b> <span>An agent researches and composes it in one of the next fires.</span></p>'
    return (f'<article class="st-adv" id="{_e(str(a.get("id") or ""))}"><h3 class="row-t">{name}</h3>'
            '<p class="st-why">Computed from public records, not reviewed.</p>'
            f'{_fields(a, lead_keys)}<ul class="st-said">{said}</ul>{end}'
            f'<details class="fold"><summary>{plural(len(cves), "CVE")} and all fields</summary>{"".join(cves)}'
            f'{_fields(a, [k for k in a if k not in known])}</details></article>')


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


def names_html(names: dict[str, list[str]] | None, aliases: list[str] = ()) -> str:
    """The line "Also known as" of a product page: the names people use, then
    the ones other tools use. "" without a name."""
    parts = [", ".join(_e(str(a)) for a in aliases)] if aliases else []
    parts += [f"{label} " + ", ".join(f'<span class="mono">{_e(x)}</span>' for x in names[kind])
              for kind, label in (("cpe", "CPE"), ("purl", "Package URL")) if names and names[kind]]
    return f'<p class="muted st-names">Also known as: {". ".join(parts)}</p>' if parts else ""


def rule_advisory_html(entry: dict[str, Any], *, prefix: str) -> str:
    """The line on an entry that a rule about the attack surface admitted, "" on every other."""
    block = entry.get("rule_advisory")
    if not isinstance(block, dict) or not block.get("rule"):
        return ""
    words = rule_words(re.sub(r"^advisory: ", "", str(block["rule"])))
    on = f" for {_e(str(block['component']))}" if block.get("component") else ""
    return (f'<p class="st-admit">Admitted by a rule{on}, not by triage: <b>{_e(words)}</b>. '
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
    return (f'<p class="st-admit">{how}: <b>{_e(str(block["rule"]))}</b>'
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


def _facts(x: dict[str, Any]) -> list[tuple[str, str]]:
    """What the public records say about a row: (words, class)."""
    w, out = SENTENCES, []
    if exp := x.get("exploited"):
        out.append((f"{w['exploited']} {and_list([SAYS_WORDS.get(b, b) for b in exp['by']])}" + (f", {w['since']} {exp['since']}" if exp.get("since") else ""), "fx--bad"))
    out.append((score_words(x["score"], x["id"]) if x.get("score") else w["no_score"], "vn-n" if x.get("score") else ""))
    if x.get("poc"):
        out.append((f"{w['poc']} {and_list([POC_WORDS.get(p, p) for p in x['poc']])}", ""))
    if x.get("no_action"):
        out.append((w["no_action"], ""))
    if x.get("gone"):
        out.append((f"{w['gone']} {x['gone']}", ""))
    return out


def row_html(x: dict[str, Any], *, prefix: str) -> str:
    """One row: left what public records say, right what this platform decided.
    assets/js/vulns.js builds the same elements. Change both."""
    w, cid = SENTENCES, x["id"]
    href = f"{prefix}entities/{cid}/" if x.get("page") else records_of(cid, {})[0][1]
    out = "" if x.get("page") else ' target="_blank" rel="noopener noreferrer"'
    name = _e(lead_name(x)) if x.get("product") or x.get("vendor") else ""
    more = f' <span class="muted">{w["more"].format(x["more"])}</span>' if x.get("more") else ""
    title = _e(" ".join(str(x.get("title") or "").split()))
    quote = f'<p class="row-s">{f"<q>{title}</q>" if x.get("src") else title}</p>' if title else ""
    facts = "".join(f'<span class="{c}">{_e(t)}</span>' if c else f"<span>{_e(t)}</span>" for t, c in _facts(x))
    src = f'{w["src"]} {_e(and_list([SRC_WORDS.get(k, k) for k in x["src"]]))}.' if x.get("src") else ""
    ref = str(x.get("ref") or "")
    ref = f'<a href="{_e(ref)}" target="_blank" rel="noopener noreferrer">{w["advisory"]}</a>' if re.match(r"https?://", ref) else ""
    foot = " ".join(b for b in (src, ref) if b)
    link = lambda e: f'<a href="{_e(prefix)}entries/{_e(e[0])}/">{_e(e[1])}</a>'  # noqa: E731
    said = [link(x["entry"])] if x.get("entry") else []
    if x.get("why"):
        said.append(f'<span>{_e(x["why"])}</span>')
    if x.get("named_in"):
        said.append(f'<span>{w["named"]} {link(x["named_in"])}</span>')
    if x.get("back"):
        said.append(f'<span>{w["back"]} {_e(x["back"])}</span>')
    if x.get("rule"):
        said.append(f'<span>{w["by"]}: {_e(x["rule"])}</span>')
    elif x["status"] == "tracked":
        said.append(f'<span>{w["none"]}</span>')
    day = f' <time>{DAY_WORDS[x["what"]]} {_e(x["day"])}</time>' if x.get("day") else ""
    return (f'<article class="row st-row vn-row" data-id="{cid}"><div class="st-what"><h3 class="row-t"><a class="fx--cve" href="{_e(href)}"{out}>{cid}</a>'
            f'{f" {name}" if name else ""}{more}</h3>{quote}<p class="fx-line">{facts}</p>{f"""<p class="st-why">{foot}</p>""" if foot else ""}</div>'
            f'<div class="st-out vn-out--{x["status"]}"><b>{STATUS_WORDS[x["status"]]}{day}</b>{"".join(said)}</div></article>')


def _reads_table(days: list[dict[str, Any]]) -> str:
    """What the reads of 14 days took in and what was left of it, by day."""
    cols = (("read", "Records read"), ("rows", "Rows written"), ("due", "Entries due"), ("leads", "Leads"))
    rows = "".join(f'<tr><th scope="row">{_e(d["day"])}' + (f' <span>{d["reads"]} reads</span>' if d["reads"] > 1 else "") + "</th>"
                   + ("".join(f"<td>{d[k]:,}</td>" for k, _w in cols) if d["reads"] else '<td colspan="4" class="st-none">no read, the next one covers this day</td>') + "</tr>"
                   for d in days)
    return ('<table class="st-days"><caption>New and changed records by day, and what the rules chose of them</caption><thead><tr><th scope="col">Day (UTC)</th>'
            + "".join(f'<th scope="col">{w}</th>' for _k, w in cols) + f"</tr></thead><tbody>{rows}</tbody></table>") if days else ""


def _rules_html(rules: list[dict[str, str]]) -> str:
    """Every rule of config/vulnerability-rules.yaml with its name, its query in words and its action."""
    if not rules:
        return f"<p>{NO_RULES}</p>"
    does = {k: a.does.replace("`", "") for k, a in vk.vr.ACTIONS.items()}
    rows = lambda asked: "".join(f'<li><b>{_e(r["name"])}</b> ({_e(r["then"])}): {_e(r["words"])}.</li>' for r in rules if r["asked"] == asked)  # noqa: E731
    out = ("<p>Each rule asks the public record of a CVE and leads to an action. When several hold, the strongest action wins, then the first rule. "
           + " ".join(f"<b>{_e(k)}</b>: {_e(text)}." for k, text in does.items() if any(r["then"] == k for r in rules)) + "</p>")
    for asked, head in (("cve", "Rules about every CVE"), ("surface", "Rules about the products an organization has configured")):
        if any(r["asked"] == asked for r in rules):
            out += f'<h3>{head}</h3><ul class="vn-list">{rows(asked)}</ul>'
    return out


def _products_html(index: dict[str, Any]) -> str:
    line = lambda x: f'<li><b>{_e(x["vendor"])}</b>: {_e(x["products"])}</li>'  # noqa: E731
    fams = "".join(f'<h3>{_e(f["name"])}</h3><ul class="vn-list">{"".join(map(line, f["products"]))}</ul>' for f in index["families"])
    run = (f'<h3>Run by the vendor <span class="muted">services the vendor patches itself, no rule counts them as well known</span></h3><ul class="vn-list">{"".join(map(line, index["vendor_run"]))}</ul>'
           if index["vendor_run"] else "")
    return ('<p>Products in wide use anywhere, in the groups that a rule can name. The list does not say what an organization runs. '
            f"A product that is missing here is judged by an agent, it is never excluded.</p>{fams}{run}") if index["families"] else "<p>The list could not be read by this build.</p>"


_CHIPS = (("decided", "Decided"), ("entry", "Published"), ("due", "Entry due"), ("lead", "Open leads"), ("dropped", "Dropped"), ("tracked", "Tracked"), ("all", "All"))


def _form(index: dict[str, Any]) -> str:
    """The controls. Each stands in the address under its name (vulns.js)."""
    def select(name: str, label: str, options: list[tuple[str, str]]) -> str:
        opts = "".join(f'<option value="{_e(v)}"{" selected" if name == "days" and v == str(PAGE_DAYS) else ""}>{_e(t)}</option>' for v, t in options)
        return f'<label class="vn-l"><span>{label}</span><select name="{name}">{opts}</select></label>'
    chips = "".join(f'<button type="button" class="chip{" active" if v == "decided" else ""}" data-vn-status="{v}" aria-pressed="{"true" if v == "decided" else "false"}">{t}</button>'
                    for v, t in _CHIPS)
    return ('<form class="vn-f" data-vn-form role="search"><input class="input" type="search" name="q" aria-label="Search by CVE, vendor, product or title" '
            'placeholder="CVE, vendor, product or title" autocomplete="off" spellcheck="false" />'
            f'<div class="vn-chips" role="group" aria-label="Status">{chips}</div><div class="vn-s">'
            + select("days", "Time", [("1", "Last day"), ("7", "Last 7 days"), ("30", "Last 30 days"), ("90", "Last 90 days"), ("all", "Any time")])
            + select("exploited", "Exploited", [("", "Any"), ("any", "Exploited"), ("kev", "In CISA KEV"), ("cisa", "Says CISA"), ("euvd", "Says ENISA's EUVD"), ("msrc", "Says Microsoft"), ("poc", "Public exploit")])
            + select("score", "Score", [("", "Any"), ("9", "9.0 and up"), ("7", "7.0 and up"), ("none", "No score")])
            + select("family", "Well-known product", [("", "Any product"), *((f["key"], f["name"]) for f in index["families"])])
            + "</div></form><noscript><p class=\"st-warn\">The filters need JavaScript. Without it this page shows the newest decisions, "
              "and the data files at its end hold every row.</p></noscript>")


def render_body(v: dict[str, Any], stream: dict[str, Any], *, prefix: str, site_url: str) -> str:
    """The page. Up to the first row it says one sentence, so that a phone shows
    a CVE without scrolling. Rules, list, sources and reads are closed blocks
    below the rows. `stream` is the payload of `build`: its reads and, in an
    organization's own instance, the computed advisories."""
    def href(url: Any) -> str:
        return prefix + str(url or "").removeprefix(site_url)

    ix, advisories = v["index"], stream["advisories"]
    data = f"{prefix}data/vulns/"
    rows = opening(v)
    parts = ['<h1 class="vtitle">Vulnerabilities</h1>\n<p class="vsub">New and changed CVEs from six public sources, and what was decided about them. '
             '<b>Rows come from public records and are not reviewed.</b> '
             + (f'Rows start with the CVEs published on {_e(ix["rows_since"])}, and a' if ix["rows_since"] else "A")
             + ' CVE without a row here is not judged safe. <a href="#rules">How rows are chosen</a></p>']
    missed = [w[0].upper() + w[1:] for w in [and_list(ix["unread_sources"])] if w]
    if ix["status"] == "not-read":
        parts.append('<p class="st-warn">No fire has read the public records yet. New rows appear after the first one that does.</p>')
    elif ix["status"] == "unreadable":
        parts.append('<p class="st-warn">The stream\'s state file could not be read by this build, so open leads can be missing.</p>')
    elif missed or ix["status"] != "ok":
        parts.append(f'<p class="st-warn">{_e(missed[0]) if missed else "A source"} could not be read at the last try, so rows can be missing. The next read starts where the last good one ended.</p>')
    if any(p["damaged"] for p in ix["parts"]) or any(h.startswith("Rows on file: ") for h in ix["holes"]):
        parts.append('<p class="st-warn">Some rows on file could not be read. <a href="#holes">Which ones</a></p>')
    if advisories:
        parts.append(f'<p class="st-warn"><a href="#advisories">{plural(len(advisories), "computed advisory").replace("advisorys", "advisories")}</a> for the products of this organization</p>')
    shown = rows[:ROWS_SHOWN]
    count = f"{plural(len(rows), 'CVE')} decided in the last {PAGE_DAYS} days" + (f", {len(shown)} shown" if len(shown) < len(rows) else "")
    total = sum(ix["totals"].values())
    parts.append(_form(ix))
    parts.append(f'<p class="muted list-count" role="status" data-vn-count>{count}</p>')
    parts.append(f'<div class="vn-rows" data-vn-rows data-vn-base="{data}" data-vn-size="{PORTION}" data-vn-all="{len(rows)}">' + "".join(row_html(x, prefix=prefix) for x in shown) + "</div>")
    parts.append(f'<p class="filter-empty" data-vn-empty{" hidden" if rows else ""}>Nothing was decided in the last {PAGE_DAYS} days.</p>'
                 '<div class="vn-note" data-vn-note role="status" hidden></div><button type="button" class="loadbtn" data-vn-more hidden></button>')
    if advisories is not None:
        parts.append(f'<section class="esec" id="advisories"><h2 class="esec-h">Computed advisories <span class="esec-n">{len(advisories)}</span></h2>'
                     + ("".join(_advisory(a, href) for a in advisories) or '<p class="feed-empty">No rule raised one at the last update.</p>') + "</section>")

    def fold(at: str, title: str, inner: str) -> str:
        return f'<details class="fold vn-fold"><summary>{title}</summary><div class="vn-in" id="{at}">{inner}</div></details>'
    sources = "".join(f'<li><b>{_e(x["name"][0].upper() + x["name"][1:])}</b>: {_e(x["gives"])}. '
                      + (f'{"Not read at the last try. Last good read" if x["missed"] else "Last good read"} {_e(_stamp(x["read_at"]))}' if x["read_at"] else "No good read on record") + ".</li>"
                      for x in ix["sources"])
    parts.append('<section class="esec vn-help"><h2 class="esec-h">How this page works</h2>'
                 + fold("rules", "How rows are chosen", f'{_rules_html(ix["rules"]["list"])}'
                        "<p>Agents research every lead, and only one that meets the same bar as every finding is published. An entry that a rule admitted is researched, "
                        "written and verified by agents too, and they set its priority. No human reviews either. Every other CVE keeps its row and nothing else.</p>")
                 + fold("products", "The list of well-known products", _products_html(ix))
                 + fold("sources", "The six sources and when they were read", f'<ul class="vn-list">{sources}</ul>{_reads_table(stream["days"])}')
                 + fold("holes", "What this page cannot show", '<ul class="vn-list"><li>A CVE without a row here is not cleared, and a drop is a decision about publishing, not about risk.</li>'
                        f'<li>Rows of CVEs that no rule chose stay {KEEP_DAYS} days.</li>' + "".join(f"<li>{_e(h)}</li>" for h in ix["holes"]) + "</ul>")
                 + fold("data", "The rows as data", f'<p><a class="mono" href="{data}index.json">index.json</a> explains every field and names all parts. '
                        f'<a class="mono" href="{data}decided.json">decided.json</a> holds the decisions of {KEEP_DAYS} days, '
                        f'<a class="mono" href="{data}on-file.json">on-file.json</a> the earlier ones. {total:,} rows in all.</p><p>Published on: '
                        + ", ".join(f'<a class="mono" href="{data}{_e(p["file"])}">{_e(p["day"])}</a>' for p in ix["parts"] if p["kind"] == "day") + "</p>")
                 + "</section>")
    return "\n".join(parts)

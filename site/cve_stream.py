"""The /stream/ page and data/cve-stream.json: leads the pipeline's rules
raised from public CVE records, and what became of each.

Reads state/cve_stream.json (written by `tools/vuln.py stream-close`) and, in
an organization's own instance, state/vuln/advisories.json (`tools/vuln.py
update`). Nothing here is reviewed, and nothing is judged here: the page shows
the files' values, links them to the site's pages, and says for every lead
whether a published entry exists. What became of a CVE over time is
site/cve_history.py. It never concludes that a product is
unaffected or that a flaw is unused, because the data cannot show either.

  load                 a state file, None when absent
  build                both files plus resolved links -> the payload of the page and the data file
  render_body          the payload -> the page's HTML
  short_row            one lead for the landing page
  standard_names, names_html
                       CPE and package URL of a product page, from config/product-names.yaml
  rule_advisory_html   the line on an entry that a rule of the profile admitted

Pure functions, no import from build.py (like reader_view.py).
"""

from __future__ import annotations

import html
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Callable

import content_model

PAGE_DAYS = 7          # days of leads on the page. The state file and data/cve-stream.json hold 14
TABLE_DAYS = 14        # days in the table of reads
TABLE_OPEN = 4         # of them shown before the fold
CVES_OPEN = 3          # CVEs shown per lead before the fold
MAX_BYTES = 16 * 1024 * 1024

COMMENT = (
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
    "the reads of 90 days: records read, records that met a rule, leads, and "
    "critical flaws at unknown vendors. days[] adds them up by UTC day. "
    "holes[], carried_over and unknown_vendors[] say what the "
    "stream does not show. A null value means the public record does not say. "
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
    "carried": "not yet researched",
}
GONE = "the entry it names is not on this site"
ENTRY_WORDS = {"update": "updated from this lead", "covered": "published before"}
SOURCE_WORDS = {"cve-list": "the CVE list", "kev": "CISA KEV", "epss": "EPSS"}
SCORER_WORDS = {"cna": "the record's author", "cisa": "CISA"}
RULE_WORDS = {
    "network": "over the network", "no-privileges": "no login", "no-user": "no user action",
    "total": "total impact", "known-vendor": "known vendor",
}
RETURN_WORDS = {"exploited": "now exploited", "public-exploit": "a public exploit is now known", "critical": "now meets the score rule"}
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
        print(f"warning: {path.name} not loaded ({exc}); /stream/ says so", file=sys.stderr)
        return {"status": "unreadable"}


def _dicts(v: Any) -> list[dict[str, Any]]:
    return [x for x in v if isinstance(x, dict)] if isinstance(v, list) else []


def _unread(state: dict[str, Any]) -> list[str]:
    """The sources the last read missed: `sources` when the file has it, and
    the hole the tool writes for each."""
    src = state.get("sources") if isinstance(state.get("sources"), dict) else {}
    bad = {k for k, v in src.items() if isinstance(v, dict) and not v.get("ok")}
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
        out.append({"day": day, "reads": len(rows), **{k: sum(_int(r.get(k)) for r in rows) for k in ("read", "met", "leads", "unknown")}})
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
    reads = _dicts(read.get("reads"))
    over = read.get("carried_over") if isinstance(read.get("carried_over"), dict) else {}
    return _masked({
        "_comment": COMMENT, "version": read.get("version") or 1, "page": f"{site_url}stream/",
        "last_read": read.get("last_read"), "status": str(read.get("status") or ("ok" if read else "not-read")),
        "unread_sources": _unread(read), "leads": leads, "carried_over": dict({"count": 0, "ids": []}, **over),
        "holes": [str(h) for h in read.get("holes") or []], "unknown_vendors": named_rows(read.get("unknown_vendors")),
        "reads": reads, "days": _days(reads),
        # null: no advisory file, as in every repository without a filled profile.
        "advisories": None if not isinstance(advisories, list) else [
            dict({"priority": None, "wait": None, **empty, **a}, cves=linked(a.get("cves")), product_url=product(a.get("product_id")), entry_link=entry(a.get("entry")))
            for a in _dicts(advisories)],
    }, mask)


# === PAGE ==============================================================

def plural(n: int, one: str) -> str:
    return f"{n:,} {one}" if n == 1 else f"{n:,} {one}s"


def _stamp(ts: Any) -> str:
    return re.sub(r"^(\d{4}-\d\d-\d\d)T(\d\d:\d\d).*$", r"\1 \2 UTC", str(ts or ""))


def _span(text: str, cls: str = "") -> str:
    return f'<span class="{cls}">{text}</span>' if cls else f"<span>{text}</span>"


def rule_words(rule: Any, *, short: bool = False) -> str:
    """The rule line in words. A word this table does not know stays as written.
    `short` leaves out the conditions of RULE_WORDS, which the page then lists once."""
    def word(w: str) -> str:
        w = re.sub(r"^cvss >= ([\d.]+)$", r"CVSS \1 or more", w)
        return RULE_WORDS.get(w) or re.sub(r"^cvss > ([\d.]+)$", r"CVSS above \1", w).replace("public-exploit", "a public exploit")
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
                 "cisa": "CISA says active" + (f", assessed {day}" if day and "kev" not in by else ""), "entry": "an entry says so"}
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


def _lead_row(lead: dict[str, Any], href: Callable[[Any], str]) -> str:
    name, cves = _linked_name(lead, href), lead["cves"]
    lines = [f'<p class="fx-line">{_cve_line(c, href)}</p>' for c in cves]
    more = len(lines) - CVES_OPEN
    fold = (f'<details class="fold"><summary>{more} more</summary>{"".join(lines[CVES_OPEN:])}</details>' if more > 0 else "")
    since = str(lead.get("day") or "")
    why = f"Rule: {_e(rule_words(lead.get('rule'), short=True))}" + (f". Met on {_e(since)}" if since and since != _day(lead) else "") + _found(lead)
    return (f'<article class="row st-row"><div class="st-what"><h3 class="row-t">{name}</h3>{_quote(cves[0]) if len(cves) == 1 else ""}'
            f'{"".join(lines[:CVES_OPEN])}{fold}{_returned(lead, href)}<p class="st-why">{why}</p></div>'
            f'{_outcome(lead["outcome"], len(cves), href, str(lead.get("note") or ""))}</article>')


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


_COLS = (("read", "Records read"), ("met", "Met a rule"), ("leads", "Leads"), ("unknown", "Critical, unknown vendor"))


def _reads_table(p: dict[str, Any], shown_days: set[str]) -> str:
    """What the reads of 14 days took in and what was left of it, by day."""
    if not p["days"]:
        return ""

    def cell(d: dict[str, Any], key: str) -> str:
        n = f"{d[key]:,}"
        to = f"#d-{d['day']}" if key == "leads" and d["day"] in shown_days else f"#u-{d['day']}" if key == "unknown" and d["day"] in unknown_days else ""
        return f'<td><a href="{to}">{n}</a></td>' if d[key] and to else f"<td>{n}</td>"

    unknown_days = {str(u.get("day")) for u in p["unknown_vendors"] if _int(u.get("count"))}
    rows = [f'<tr><th scope="row">{d["day"]}' + (f' <span>{d["reads"]} reads</span>' if d["reads"] > 1 else "") + "</th>"
            + ("".join(cell(d, k) for k, _w in _COLS) if d["reads"] else '<td colspan="4" class="st-none">no read, the next one covers this day</td>') + "</tr>"
            for d in p["days"]]

    def table(some: list[str], caption: str) -> str:
        return (f'<table class="st-days"><caption>{caption}</caption><thead><tr><th scope="col">Day (UTC)</th>'
                + "".join(f'<th scope="col">{w}</th>' for _k, w in _COLS) + f'</tr></thead><tbody>{"".join(some)}</tbody></table>')
    k = TABLE_OPEN if len(rows) - TABLE_OPEN >= 2 else len(rows)
    old = table(rows[k:], "Earlier days")
    return ('<section class="esec" id="reads"><h2 class="esec-h">Public CVE records, day by day</h2>'
            + table(rows[:k], "New and changed records the pipeline read, and what the rules left of them")
            + (f'<details class="fold"><summary>{len(rows) - k} earlier days</summary>{old}</details>' if rows[k:] else "") + "</section>")


def _unknown_section(unknown: list[dict[str, Any]], href: Callable[[Any], str]) -> str:
    """The critical flaws without a lead, because neither the store nor KEV
    names their vendor: by day, with their ids."""
    total = sum(_int(u.get("count")) for u in unknown)
    if not total:
        return ""

    def cve(c: dict[str, Any]) -> str:
        if c.get("url"):
            return f'<a class="fx--cve" href="{_e(href(c["url"]))}">{_e(c["id"])}</a>'
        if not re.fullmatch(r"CVE-\d{4}-\d{4,}", c["id"]):
            return _e(c["id"])
        return f'<a class="fx--cve" href="https://www.cve.org/CVERecord?id={c["id"]}" target="_blank" rel="noopener noreferrer">{c["id"]}</a>'

    days: dict[str, list[str]] = {}
    count: dict[str, int] = {}
    for u in unknown:
        n, day = _int(u.get("count")), str(u.get("day") or "")
        ids = [cve(c) for c in u["cves"]]
        rest = n - len(ids)
        if rest > 0:
            ids.append(f"{rest} more" if ids else plural(rest, "flaw") + ", id not kept")
        days.setdefault(day, []).append(f'<li><b>{_e(str(u.get("vendor") or "Unnamed vendor"))}</b> {", ".join(ids)}</li>')
        count[day] = count.get(day, 0) + n
    folds = "".join(f'<details class="fold" id="u-{_e(day)}"{" open" if i == 0 else ""}><summary>{_e(day)} <span class="muted">{count[day]}</span></summary>'
                    f'<ul class="st-holes">{"".join(days[day])}</ul></details>' for i, day in enumerate(sorted(days, reverse=True)))
    return ('<section class="esec" id="unknown"><h2 class="esec-h">Critical flaws at unknown vendors '
            f'<span class="esec-n">{total}</span></h2><p class="st-why">{plural(total, "critical flaw")} at vendors that neither the store '
            f"nor the KEV catalogue names, in 14 days. No lead was raised. A CVE without a page here opens at cve.org.</p>{folds}</section>")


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
    """The line on an entry that a rule of the profile admitted, "" on every other."""
    block = entry.get("rule_advisory")
    if not isinstance(block, dict) or not block.get("rule"):
        return ""
    words = rule_words(re.sub(r"^advisory: ", "", str(block["rule"])))
    on = f" for {_e(str(block['component']))}" if block.get("component") else ""
    return (f'<p class="st-admit">Admitted by a rule of the profile{on}, not by triage: <b>{_e(words)}</b>. '
            f'<a href="{prefix}stream/">Computed advisories</a></p>')


def render_body(p: dict[str, Any], *, prefix: str, site_url: str) -> str:
    def href(url: Any) -> str:
        return prefix + str(url or "").removeprefix(site_url)

    data = f'<a class="mono" href="{prefix}data/cve-stream.json">cve-stream.json</a>'
    head = ('<h1 class="vtitle">CVE stream</h1>\n<p class="vsub"><b>Computed from public CVE records, not reviewed.</b> '
            "Rules pick leads from new and changed CVE records. Each fire checks them, and only a lead that meets "
            f'the same bar as every finding becomes an entry in the <a href="{prefix}">brief</a>. A published entry has passed research '
            "and verification by agents, not a human.</p>")
    parts = [head]
    advisories = p["advisories"]
    adv_html = ""
    if advisories is not None:
        adv_html = ('<section class="esec" id="advisories"><h2 class="esec-h">Computed advisories '
                    f'<span class="esec-n">{len(advisories)}</span></h2>'
                    + ("".join(_advisory(a, href) for a in advisories) or '<p class="feed-empty">No rule raised one at the last update.</p>')
                    + "</section>")
    if p["status"] in ("not-read", "unreadable"):
        parts += [adv_html, '<p class="feed-empty">' + (
            "No fire has read the stream yet. Leads appear here after the first one that does." if p["status"] == "not-read"
            else "The stream's state file could not be read by this build, so no lead is shown.") + "</p>"]
        return "\n".join(parts)

    last = str(p["last_read"] or max((_day(x) for x in p["leads"]), default=""))
    try:
        first = (date.fromisoformat(last[:10]) - timedelta(days=PAGE_DAYS - 1)).isoformat()
    except ValueError:
        first = ""
    days: dict[str, list[dict[str, Any]]] = {}
    for x in p["leads"]:
        if _day(x) >= first:
            days.setdefault(_day(x), []).append(x)
    shown = [x for xs in days.values() for x in xs]
    done = sum(x["outcome"]["reviewed"] for x in shown)
    wait = sum(x["outcome"]["open"] and not x["outcome"]["reviewed"] for x in shown)
    leads = plural(len(shown), "lead")
    missed = " and ".join(p["unread_sources"])
    missed = f"{missed} {'was' if len(p['unread_sources']) == 1 else 'were'} not read" if missed else ""
    state = (_span(_e(missed), "fx--bad" if p["status"] != "ok" else "") if missed
             else {"ok": _span("every source was read", "fx--ok"),
                   "source-unread": _span("a source was not read", "fx--bad")}.get(p["status"], _span(_e(p["status"]))))
    parts.append(f'<p class="fx-line st-stat">{_span("Last read " + (_e(_stamp(last)) or "at an unknown time"))}{state}'
                 f'{_span(f"{leads} in {PAGE_DAYS} days")}'
                 f'{_span(f"<b>{done} with a published entry</b>")}{_span(f"{wait} open") if wait else ""}{_span(f"{len(shown) - done - wait} dropped")}{_span(f"14 days as {data}")}</p>')
    if p["status"] == "source-unread":
        parts.append('<p class="st-warn">A source could not be read at the last try, so leads can be missing. The next fire reads '
                     "from the last good read on.</p>")
    parts.append(adv_html)
    table = _reads_table(p, set(days))
    parts.append(table)
    if adv_html or table:
        parts.append(f'<h2 class="esec-h st-leads">Leads of {PAGE_DAYS} days</h2>')
    for day in sorted(days, reverse=True):
        xs = days[day]
        n = sum(x["outcome"]["reviewed"] for x in xs)
        parts.append(f'<section class="chg-day tier--run" id="d-{_e(day)}"><h2 class="tier-h">{_e(day)} <span class="tier-n">'
                     f'{plural(len(xs), "lead")}, {n} with a published entry</span></h2>{"".join(_lead_row(x, href) for x in xs)}</section>')
    if not days:
        parts.append(f'<p class="feed-empty">No lead in the last {PAGE_DAYS} days.</p>')

    rules = {rule_words(x.get("rule"), short=True): rule_words(x.get("rule")) for x in shown}
    full = [f"<li><b>{_e(k)}</b>: {_e(v)}</li>" for k, v in sorted(rules.items()) if k != v]
    if full:
        parts.append(f'<section class="esec" id="rules"><h2 class="esec-h">The rules in full</h2><ul class="st-holes">{"".join(full)}</ul></section>')

    parts.append(_unknown_section(p["unknown_vendors"], href))
    gaps = [_e(h) for h in p["holes"] if not _OWN_FIELD_RE.match(h)]
    over = p["carried_over"].get("count") or 0
    if over:
        gaps.append(f"{plural(over, 'lead')} carried over to the next fire")
    if gaps:
        parts.append('<section class="esec" id="holes"><h2 class="esec-h">What this page cannot show</h2><ul class="st-holes">'
                     + "".join(f"<li>{g}</li>" for g in gaps) + "</ul></section>")
    return "\n".join(x for x in parts if x)

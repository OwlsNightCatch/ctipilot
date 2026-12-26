"""The /stream/ page and data/cve-stream.json: leads the pipeline's rules
raised from public CVE records, and what became of each.

Reads state/cve_stream.json (written by `tools/vuln.py stream-close`) and, in
an organization's own instance, state/vuln/advisories.json (`tools/vuln.py
update`). Nothing here is reviewed, and nothing is judged here: the page shows
the files' values, links them to the site's pages, and says for every lead
whether a reviewed entry exists. It never concludes that a product is
unaffected or that a flaw is unused, because the data cannot show either.

  load            a state file, None when absent
  build           both files plus resolved links -> the payload of the page and the data file
  render_body     the payload -> the page's HTML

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
CVES_OPEN = 3          # CVEs shown per lead before the fold
MAX_BYTES = 16 * 1024 * 1024

COMMENT = (
    "Leads that rules raised from public CVE records, and what became of "
    "each. Computed, not reviewed. status: ok | source-unread (a source could "
    "not be read, leads can be missing) | not-read (no fire has read the "
    "stream yet) | unreadable (the state file is damaged). unread_sources[] "
    "names what the last read missed. leads[] cover 14 days, one per vendor, "
    "product, day and rule. disposition: entry:<id> | "
    "update:<id> | covered:<id> | dropped:<gate|scope|no-detail|duplicate|"
    "carried>. outcome.reviewed says whether a reviewed entry exists today, "
    "outcome.entries[] link it, cves_named counts the lead's CVEs those "
    "entries name. url and product_url open this site's page, null when it "
    "has none. holes[], carried_over and unknown_vendors[] say what the "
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
    "carried": "not yet researched",
}
ENTRY_WORDS = {"update": "updated from this lead", "covered": "published before"}
SOURCE_WORDS = {"cve-list": "the CVE list", "kev": "CISA KEV", "epss": "EPSS"}
SCORER_WORDS = {"cna": "the record's author", "cisa": "CISA"}
RULE_WORDS = {
    "network": "over the network", "no-privileges": "no login", "no-user": "no user action",
    "total": "total impact", "known-vendor": "known vendor",
}
# Two holes the page says from their own field, which is newer than the sentence.
_OWN_FIELD_RE = re.compile(r"\d+ leads? carried over to the next fire|\d+ critical flaws? at \d+ vendors? that neither ")
FIELD_WORDS = {
    "version": "Installed version", "version_as_of": "Version as of", "update": "Update", "rule": "Rule",
    "if_installed": "Only if installed", "computed_at": "Computed", "vendor_id": "Vendor id", "product_id": "Product id",
    "id": "Advisory id", "answer": "Answer", "reason": "Reason", "detail": "Detail", "evidence": "Evidence",
    "fixed": "Fixed version", "published": "Published", "epss": "EPSS",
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
    """The day of the fire that read the lead: the start of its run id."""
    return str(lead.get("run_id") or lead.get("day") or "")[:10]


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

    leads = []
    for lead in _dicts(read.get("leads")):
        kind, _, arg = str(lead.get("disposition") or "").partition(":")
        ids = [str(c.get("id")) for c in _dicts(lead.get("cves"))]
        found = [arg] if kind in ("entry", "update", "covered") else []
        found += [x for i in ids for x in naming.get(i, [])[:1]]
        hits = {h["id"]: h for h in map(entry, found) if h}
        named = {str(c.get("id")) for h in hits for c in by_id[h].get("cves") or [] if isinstance(c, dict)}
        leads.append(dict(lead, cves=linked(lead.get("cves")), product_url=product(lead.get("product_id")), outcome={
            "reviewed": bool(hits), "entries": list(hits.values()), "cves_named": len(named & set(ids)),
            "words": (ENTRY_WORDS.get(kind, "") if hits else
                      DROP_WORDS.get(arg, arg) if kind == "dropped" else
                      "the entry it names is not on this site" if arg else "no outcome recorded")}))
    over = read.get("carried_over") if isinstance(read.get("carried_over"), dict) else {}
    return _masked({
        "_comment": COMMENT, "version": read.get("version") or 1, "page": f"{site_url}stream/",
        "last_read": read.get("last_read"), "status": str(read.get("status") or ("ok" if read else "not-read")),
        "unread_sources": _unread(read), "leads": leads, "carried_over": dict({"count": 0, "ids": []}, **over),
        "holes": [str(h) for h in read.get("holes") or []], "unknown_vendors": _dicts(read.get("unknown_vendors")),
        # null: no advisory file, as in every repository without a filled profile.
        "advisories": None if not isinstance(advisories, list) else [
            dict(a, cves=linked(a.get("cves")), product_url=product(a.get("product_id")), entry_link=entry(a.get("entry")))
            for a in _dicts(advisories)],
    }, mask)


# === PAGE ==============================================================

def _plural(n: int, one: str) -> str:
    return f"{n} {one}" if n == 1 else f"{n} {one}s"


def _stamp(ts: Any) -> str:
    return re.sub(r"^(\d{4}-\d\d-\d\d)T(\d\d:\d\d).*$", r"\1 \2 UTC", str(ts or ""))


def _span(text: str, cls: str = "") -> str:
    return f'<span class="{cls}">{text}</span>' if cls else f"<span>{text}</span>"


def rule_words(rule: Any, *, short: bool = False) -> str:
    """The rule line in words. A word this table does not know stays as written.
    `short` leaves out the conditions of RULE_WORDS, which the page then lists once."""
    head, colon, tail = str(rule or "").partition(": ")
    words = [RULE_WORDS.get(w, re.sub(r"^cvss >= ([\d.]+)$", r"CVSS \1 or more", w))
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


def _outcome(o: dict[str, Any], n: int, href: Callable[[Any], str]) -> str:
    if not o["reviewed"]:
        return f'<p class="st-out"><b>No reviewed entry</b> <span>{_e(o["words"])}</span></p>'
    links = " ".join(f'<a href="{_e(href(h["permalink"]))}">{_e(h["headline"])}</a>' for h in o["entries"])
    part = f'names {o["cves_named"]} of {n} CVEs' if 0 < o["cves_named"] < n else ""
    small = ", ".join(x for x in (o["words"], part) if x)
    return (f'<p class="st-out st-out--yes"><b>Reviewed entry</b> {links}' + (f" <span>{small}</span>" if small else "") + "</p>")


def _lead_row(lead: dict[str, Any], href: Callable[[Any], str]) -> str:
    vendor, product = (" ".join(str(lead.get(k) or "").split()) for k in ("vendor", "product"))
    # Many records repeat the vendor in the product's name.
    name = _e(product if product.lower().startswith(vendor.lower()) else f"{vendor} {product}".strip()) or "Unnamed product"
    if lead.get("product_url"):
        name = f'<a href="{_e(href(lead["product_url"]))}">{name}</a>'
    cves = lead["cves"]
    lines = [f'<p class="fx-line">{_cve_line(c, href)}</p>' for c in cves]
    more = len(lines) - CVES_OPEN
    fold = (f'<details class="fold"><summary>{more} more</summary>{"".join(lines[CVES_OPEN:])}</details>' if more > 0 else "")
    since = str(lead.get("day") or "")
    why = f"Rule: {_e(rule_words(lead.get('rule'), short=True))}" + (f". Met on {_e(since)}" if since and since != _day(lead) else "")
    return (f'<article class="row st-row"><div class="st-what"><h3 class="row-t">{name}</h3>{_quote(cves[0]) if len(cves) == 1 else ""}'
            f'{"".join(lines[:CVES_OPEN])}{fold}<p class="st-why">{why}</p></div>'
            f'{_outcome(lead["outcome"], len(cves), href)}</article>')


def _fields(d: dict[str, Any], keys: list[str]) -> str:
    """Fields of the file with a value, under their label, values unchanged."""
    out = []
    for k in keys:
        v = d.get(k)
        if v is None or v == "" or isinstance(v, (dict, list)):
            continue
        v = ("yes" if v else "no") if isinstance(v, bool) else _stamp(v)
        out.append(f'<div class="fs"><dt>{_e(FIELD_WORDS.get(k, k.replace("_", " ").capitalize()))}</dt><dd>{_e(v)}</dd></div>')
    return f'<dl class="fstrip">{"".join(out)}</dl>' if out else ""


def _advisory(a: dict[str, Any], href: Callable[[Any], str]) -> str:
    name = _e(str(a.get("component") or a.get("product_id") or "Unnamed component"))
    if a.get("product_url"):
        name = f'<a href="{_e(href(a["product_url"]))}">{name}</a>'
    lead_keys = ["version", "version_as_of", "update", "rule", "computed_at"]
    known = {*lead_keys, "component", "sentences", "cves", "entry", "entry_link", "product_url"}
    said = "".join(f"<li>{_e(str(s))}</li>" for s in a.get("sentences") or [])
    cves = []
    for c in a["cves"]:
        url = str(c.get("vendor_url") or "")
        vendor = (f'<p class="st-why"><a href="{_e(url)}" target="_blank" rel="noopener noreferrer">Vendor page</a></p>'
                  if re.match(r"https?://", url) else "")
        cves.append(f'<div class="st-cve"><p class="fx-line">{_cve_line(c, href)}</p>{_quote(c)}'
                    f'{_fields(c, ["answer", "reason", "fixed", "detail", "evidence", "published", "epss"])}{vendor}</div>')
    link = a.get("entry_link")
    end = _outcome({"reviewed": bool(link), "entries": [link] if link else [], "cves_named": 0, "words": ""}, 0, href)
    return (f'<article class="st-adv" id="{_e(str(a.get("id") or ""))}"><h3 class="row-t">{name}</h3>'
            '<p class="st-why">Computed from public records, not reviewed.</p>'
            f'{_fields(a, lead_keys)}<ul class="st-said">{said}</ul>{end}'
            f'<details class="fold"><summary>{_plural(len(cves), "CVE")} and all fields</summary>{"".join(cves)}'
            f'{_fields(a, [k for k in a if k not in known])}</details></article>')


def render_body(p: dict[str, Any], *, prefix: str, site_url: str) -> str:
    def href(url: Any) -> str:
        return prefix + str(url or "").removeprefix(site_url)

    data = f'<a class="mono" href="{prefix}data/cve-stream.json">cve-stream.json</a>'
    head = ('<h1 class="vtitle">CVE stream</h1>\n<p class="vsub"><b>Computed from public CVE records, not reviewed.</b> '
            "Rules pick leads from new and changed CVE records. Each fire checks them, and only a lead that meets "
            f'the same bar as every finding becomes an entry in the <a href="{prefix}">brief</a>. A reviewed entry has passed research '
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
    leads = _plural(len(shown), "lead")
    missed = " and ".join(p["unread_sources"])
    missed = f"{missed} {'was' if len(p['unread_sources']) == 1 else 'were'} not read" if missed else ""
    state = (_span(_e(missed), "fx--bad" if p["status"] != "ok" else "") if missed
             else {"ok": _span("every source was read", "fx--ok"),
                   "source-unread": _span("a source was not read", "fx--bad")}.get(p["status"], _span(_e(p["status"]))))
    parts.append(f'<p class="fx-line st-stat">{_span("Last read " + (_e(_stamp(last)) or "at an unknown time"))}{state}'
                 f'{_span(f"{leads} in {PAGE_DAYS} days")}'
                 f'{_span(f"<b>{done} with a reviewed entry</b>")}{_span(f"{len(shown) - done} without")}{_span(f"14 days as {data}")}</p>')
    if p["status"] == "source-unread":
        parts.append('<p class="st-warn">A source could not be read at the last try, so leads can be missing. The next fire reads '
                     "from the last good read on.</p>")
    parts.append(adv_html)
    if adv_html:
        parts.append('<h2 class="esec-h st-leads">Leads</h2>')
    for day in sorted(days, reverse=True):
        xs = days[day]
        n = sum(x["outcome"]["reviewed"] for x in xs)
        parts.append(f'<section class="chg-day tier--run" id="d-{_e(day)}"><h2 class="tier-h">{_e(day)} <span class="tier-n">'
                     f'{_plural(len(xs), "lead")}, {n} with a reviewed entry</span></h2>{"".join(_lead_row(x, href) for x in xs)}</section>')
    if not days:
        parts.append(f'<p class="feed-empty">No lead in the last {PAGE_DAYS} days.</p>')

    rules = {rule_words(x.get("rule"), short=True): rule_words(x.get("rule")) for x in shown}
    full = [f"<li><b>{_e(k)}</b>: {_e(v)}</li>" for k, v in sorted(rules.items()) if k != v]
    if full:
        parts.append(f'<section class="esec" id="rules"><h2 class="esec-h">The rules in full</h2><ul class="st-holes">{"".join(full)}</ul></section>')

    gaps = [_e(h) for h in p["holes"] if not _OWN_FIELD_RE.match(h)]
    over = p["carried_over"].get("count") or 0
    if over:
        gaps.append(f"{_plural(over, 'lead')} carried over to the next fire")
    unknown = p["unknown_vendors"]
    total = sum(int(u.get("count") or 0) for u in unknown)
    if total:
        rows = "".join(f'<li>{_e(str(u.get("day") or ""))}: {_e(str(u.get("vendor") or ""))}, {_e(str(u.get("count") or 0))}</li>'
                       for u in unknown)
        gaps.append(f'{_plural(total, "critical flaw")} at vendors that neither the store nor the KEV catalogue names, in 14 days, so no lead was raised'
                    f'<details class="fold"><summary>By day and vendor</summary><ul>{rows}</ul></details>')
    if gaps:
        parts.append('<section class="esec" id="holes"><h2 class="esec-h">What this page cannot show</h2><ul class="st-holes">'
                     + "".join(f"<li>{g}</li>" for g in gaps) + "</ul></section>")
    return "\n".join(x for x in parts if x)

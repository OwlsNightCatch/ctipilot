"""Wave 3 prototype (lane U1): the landing feed and the entry page.

Import after build.py. `install(build)` replaces three functions in the build
module. Nothing else in the build changes.

Reusable parts:
  change_of(entry, record)   the record's {kind, line, resurface}
  feed_state(entry, since)   new | changed | quiet | None for one window
  facts_html(entry)          the "facts a responder checks first" line
  render_row(...)            one feed row, server side, used by brief.js as is
  cite_numbers(html, entry)  "(Publisher, date)" links become numbered marks
"""
from __future__ import annotations
import html as H
import json
import re
from datetime import timedelta
from pathlib import Path

CHANGES = json.loads(Path("/tmp/U1/proto/changes.json").read_text())
KIND_LABEL = {
    "exploited": "Now exploited", "priority": "Priority raised", "fix": "Fix changed",
    "action": "New step", "affected": "Scope changed", "check": "New check",
}
PRI = ("critical", "high", "notable", "routine")
TIER_LABEL = {"critical": "Critical", "high": "High", "notable": "Notable", "routine": "Routine"}
b = None  # the build module


def esc(s):
    return H.escape(str(s if s is not None else ""), quote=True)


def change_of(entry, rec):
    """The `change` block of a record. The store would carry it as
    `updates[].change: {kind, line}`. A record without one is quiet."""
    c = (CHANGES.get(entry["id"]) or {}).get(str(rec.get("at") or ""))
    if c:
        return c
    words = " ".join(str(rec.get("summary") or "").split()).split()
    return {"kind": "detail", "line": " ".join(words[:24]) + ("…" if len(words) > 24 else ""),
            "resurface": False}


def updates(entry):
    return [r for r in b.visible_updates(entry) if str(r.get("type") or "update") == "update"]


def latest_change(entry, resurface=True):
    for r in reversed(updates(entry)):
        c = change_of(entry, r)
        if c["resurface"] or not resurface:
            return r, c
    return None, None


def headline(entry):
    return b._strip_md_emphasis(str(entry.get("headline") or entry.get("title") or entry["id"]))


def first_sentence(text, limit=34):
    t = " ".join(b._strip_md_emphasis(str(text or "")).split())
    m = re.match(r"(.+?[A-Za-z0-9)\"'%])\.(?=\s+[A-Z0-9])", t)
    s = (m.group(1) + ".") if m else t
    w = s.split()
    return s if len(w) <= limit else " ".join(w[:limit]) + "…"


def fix_state(entry):
    st = set()
    for c in entry.get("cves") or []:
        st |= {str(s) for s in (c.get("status") or [])}
    st |= {str(t) for t in entry.get("tags") or []}
    if "patch-available" in st:
        return "fix available", "ok"
    if "no-patch" in st:
        return "no fix yet", "bad"
    if "mitigation-only" in st:
        return "mitigation only", "bad"
    return "", ""


def facts_html(entry, prefix=""):
    """CVE · exploited · fix state · rating. Plain words, one line."""
    bits = []
    ids = b.entry_cve_ids(entry)
    if ids:
        more = f" +{len(ids) - 1}" if len(ids) > 1 else ""
        bits.append(f'<a class="fx fx--cve" href="{prefix}entities/{esc(ids[0])}/">{esc(ids[0])}</a>{more}')
    if b._entry_exploited(entry):
        bits.append('<span class="fx fx--bad">exploited</span>')
    f, cls = fix_state(entry)
    if f:
        bits.append(f'<span class="fx fx--{cls}">{f}</span>')
    if not ids and entry.get("kind"):
        bits.insert(0, f'<span class="fx">{esc(entry["kind"])}</span>')
    if "switzerland" in (entry.get("regions") or []):
        bits.append('<span class="fx">Switzerland</span>')
    code = b.content_model.classification_code(entry)
    vcls, vlabel = b._verif_meta(entry)
    if code:
        bits.append(f'<span class="fx" title="NATO Admiralty rating, {esc(vlabel)}">{esc(code)} {esc(vlabel)}</span>')
    n = sum(1 for a in entry.get("actions") or [] if isinstance(a, str) and a.strip())
    if n:
        bits.append(f'<span class="fx fx--do">{n} task{"" if n == 1 else "s"}</span>')
    return '<p class="fx-line">' + '<span class="fx-s"> · </span>'.join(bits) + "</p>"


def _attrs(entry, state):
    return (f'data-card data-entry-id="{esc(entry["id"])}" data-state="{state}" '
            f'data-pri="{esc(b._pri_of(entry))}"')


def render_row(entry, state, *, prefix="", rec=None, change=None):
    """One feed row. `new`: headline, one sentence, facts. `changed`: the
    change first, then which finding it is. `quiet`: one line."""
    url = f"{prefix}{b.entry_url_path(entry)}"
    pri = b._pri_of(entry)
    if state == "quiet":
        stamp = b._fmt_stamp(str(rec.get("at"))) if rec else ""
        return (f'<li class="qrow" {_attrs(entry, state)}><a class="row-t" href="{esc(url)}#updates">{esc(headline(entry))}</a>'
                f'<span class="q-l">{esc(change["line"])}</span><span class="row-w">{esc(stamp[:6])}</span></li>')
    if state == "changed":
        stamp = b._fmt_stamp(str(rec.get("at")))
        return (f'<article class="row row--changed" {_attrs(entry, state)}>'
                f'<p class="row-c"><span class="ck ck--{esc(change["kind"])}">{KIND_LABEL.get(change["kind"], "Changed")}</span> '
                f'{esc(change["line"])}</p>'
                f'<h3 class="row-t row-t--sub"><a href="{esc(url)}">{esc(b._alarm_text(entry) if pri == "critical" else headline(entry))}</a></h3>'
                f'<span class="row-w">{esc(stamp)}</span></article>')
    also = ""
    if rec is not None and change:
        also = (f'<p class="row-c"><span class="ck ck--{esc(change["kind"])}">{KIND_LABEL.get(change["kind"], "Changed")}</span> '
                f'{esc(change["line"])}</p>')
    title = b._alarm_text(entry) if pri == "critical" else headline(entry)
    lead = "" if pri == "routine" else f'<p class="row-s">{esc(first_sentence(entry.get("summary")))}</p>'
    return (f'<article class="row row--new" {_attrs(entry, state)}>'
            f'<h3 class="row-t"><a href="{esc(url)}">{esc(title)}</a></h3>'
            f'{also}{lead}{facts_html(entry, prefix)}'
            f'<span class="row-w">{esc(b._fmt_stamp(entry.get("discovered_at")))}</span></article>')


def feed_state(entry, since, until):
    """new: first published in the window. changed: an update that
    resurfaces falls in it. quiet: only other updates do."""
    def inside(ts):
        t = b.parse_ts(ts)
        return bool(t and since <= t <= until)
    rs = [(r, change_of(entry, r)) for r in updates(entry) if inside(str(r.get("at")))]
    hot = [x for x in rs if x[1]["resurface"]]
    if inside(entry.get("discovered_at")):
        return ("new",) + (hot[-1] if hot else (None, None))
    if hot:
        return ("changed",) + hot[-1]
    if rs:
        return ("quiet",) + rs[-1]
    return None


def _when(entry, state, rec):
    return str(entry.get("discovered_at") if state == "new" else rec.get("at"))


def render_feed(entries, since, until, *, prefix=""):
    """Priority first over the whole window, new before changed inside one
    priority, then home region, then latest."""
    items, quiet = [], []
    for e in entries:
        st = feed_state(e, since, until)
        if st:
            (quiet if st[0] == "quiet" else items).append((e,) + st)
    items.sort(key=lambda x: x[0]["id"])
    items.sort(key=lambda x: _when(x[0], x[1], x[2]), reverse=True)
    items.sort(key=lambda x: (PRI.index(b._pri_of(x[0])), 0 if x[1] == "new" else 1,
                              0 if b._entry_region_lens_hit(x[0]) else 1))
    out = []
    for p in PRI:
        rows = [x for x in items if b._pri_of(x[0]) == p]
        if not rows:
            continue
        out.append(f'<section class="tier tier--{p}" data-tier="{p}"><h2 class="tier-h">{TIER_LABEL[p]}'
                   f'<span class="tier-n">{len(rows)}</span></h2>'
                   + "".join(render_row(e, s, prefix=prefix, rec=r, change=c) for e, s, r, c in rows)
                   + "</section>")
    quiet.sort(key=lambda x: (PRI.index(b._pri_of(x[0])), x[0]["id"]))
    out.append(quiet_html([render_row(e, s, prefix=prefix, rec=r, change=c) for e, s, r, c in quiet], prefix))
    return "".join(out), items, quiet


def quiet_html(rows, prefix):
    if not rows:
        return ""
    n = len(rows)
    return (f'<details class="quiet" data-quiet><summary>{n} smaller update{"" if n == 1 else "s"} '
            f'<span class="muted">added detail, nothing new to do</span></summary>'
            f'<ul>{"".join(rows)}</ul><p class="quiet-all"><a href="{prefix}changes/">All changes</a></p></details>')


# --- data/timeline.json: the rows the client needs, rendered once ------
def feed_payload(entry):
    ups = []
    for r in updates(entry):
        c = change_of(entry, r)
        ups.append({"at": str(r.get("at")), "hot": bool(c["resurface"]),
                    "html": render_row(entry, "changed" if c["resurface"] else "quiet", rec=r, change=c)})
    rec, ch = latest_change(entry)
    return {"new": render_row(entry, "new"),
            "new_changed": render_row(entry, "new", rec=rec, change=ch) if rec else None,
            "updates": ups[-6:]}


def landing(window_entries, window_runs, *, all_entries=None, all_runs=None, ref_ts, entries_by_id,
            card_html_by_id, site_url, cachebust, prefix, canonical, counts=None):
    old = OLD["render_live_brief_page"](
        window_entries, window_runs, all_entries=all_entries, all_runs=all_runs, ref_ts=ref_ts,
        entries_by_id=entries_by_id, card_html_by_id=card_html_by_id, site_url=site_url,
        cachebust=cachebust, prefix=prefix, canonical=canonical, counts=counts)
    since = ref_ts - timedelta(hours=b.DEFAULT_WINDOW_HOURS)
    feed, items, quiet = render_feed(all_entries, since, ref_ts, prefix=prefix)
    acts = [x[0] for x in items]
    actions_list, n_act = b.render_action_items(acts, prefix=prefix)
    n_new = sum(1 for x in items if x[1] == "new")
    n_chg = len(items) - n_new
    opts = "".join(f'<option value="{h}"{" selected" if h == 24 else ""}>{lab}</option>' for h, lab in
                   ((6, "6 hours"), (12, "12 hours"), (24, "24 hours"), (48, "2 days"), (72, "3 days"), (168, "7 days")))
    # Reuse the old page's data island, filter chips, pivot band and head.
    island = re.search(r'<script type="application/json" id="brief-config">.*?</script>', old, re.S).group(0)
    note = re.search(r'<section class="sitenote".*?</section>', old, re.S).group(0)
    note = re.sub(r"Everything verified or updated.*?(?=<a )", "An update returns to the feed only when it changes what you do. Smaller updates stay in the short list under the feed. All of them are under ", note, count=1, flags=re.S)
    machine = re.search(r'<p class="machine-line">.*?</p>', old, re.S).group(0)
    fbar = b.render_filter_bar([x[0] for x in items]).replace(
        '<div class="filterbar-in">',
        '<div class="filterbar-in"><div class="fgroup"><span class="fg-l">Order</span>'
        '<span class="viewseg" role="group" aria-label="Order" data-order-toggle>'
        '<button type="button" data-order="priority" aria-pressed="true">Priority</button>'
        '<button type="button" data-order="run" aria-pressed="false">By run</button></span></div>'
        '<div class="fgroup"><span class="fg-l">Show</span>'
        '<span class="viewseg" role="group" aria-label="List density" data-view-toggle>'
        '<button type="button" data-view="full" aria-pressed="true">Summaries</button>'
        '<button type="button" data-view="compact" aria-pressed="false">Headlines</button></span></div>', 1)
    body = f"""
<header class="lh">
  <h1 class="lh-t">{esc(b.LIVE_TITLE)}</h1>
  <p class="lh-s"><span data-window-new>{n_new}</span> new, <span data-window-chg>{n_chg}</span> changed in the last
    <label class="lh-w"><select data-window-select aria-label="Reading window">{opts}</select></label></p>
  <p class="lh-u briefstat"><span class="livedot" aria-hidden="true"><i></i></span><span class="streaming">Live</span>
    <span class="live-updated">last run {ref_ts.strftime('%d %b %H:%M')} UTC</span></p>
</header>
<div class="tabs" data-tabs>
  <div class="tabs-l" role="tablist" aria-label="Brief">
    <button role="tab" type="button" id="tab-f" aria-controls="brief-timeline" aria-selected="true" data-tab="findings">Findings <b data-window-total>{len(items)}</b></button>
    <button role="tab" type="button" id="tab-t" aria-controls="action-items" aria-selected="false" data-tab="tasks">Tasks <b data-window-act>{n_act}</b></button>
  </div>
  {b.render_filter_toggle()}
</div>
{fbar}
{island}
<div id="brief-timeline" class="feed" role="tabpanel" aria-labelledby="tab-f" data-brief-timeline>{feed}</div>
<button class="loadbtn" type="button" data-window-more>Show one more day</button>
<div class="loadmore end" data-window-end hidden>Start of the retained window. <a href="{prefix}daily/">Open the day archive</a></div>
<section class="action-panel landing-actions" id="action-items" role="tabpanel" aria-labelledby="tab-t" data-action-items>
  <h2 class="tier-h act-h">Tasks <span class="tier-n" data-action-count>({n_act})</span></h2>
  <button class="action-panel__copy" type="button" data-copy-actions hidden>Copy as checklist</button>
  {actions_list or '<ul class="action-list" data-action-list></ul>'}
  <p class="muted">A tick stays in this browser. Detection work is on the <a href="{prefix}hunt/">hunt backlog</a>.</p>
</section>
<footer class="lfoot">{machine}{note}</footer>
<script src="{prefix}assets/js/spa-redirect.js?v={cachebust}"></script>
"""
    s = old.index('<main id="main"')
    e = old.index("</main>")
    new = old[:s] + f'<main id="main" class="main"><div class="view">{body}</div>' + old[e:]
    return new.replace('class="reading home-live"', 'class="reading home-live v5"')


# --- entry page --------------------------------------------------------
CITE_RE = re.compile(r'\((?P<links>(?:(?:[a-z ,;:]*?)<a [^>]*href="https?://[^>]*>[^<]*</a>[;, ]*(?:and )?)+)\)')
A_RE = re.compile(r'<a (?P<attrs>[^>]*href="(?P<u>https?://[^"]*)"[^>]*)>(?P<t>[^<]*)</a>')


def cite_numbers(text, entry):
    """`(<a>PaperCut, 2026-12-24</a>)` becomes a small numbered mark. The
    number is the source's place in the source list, the full name stays in
    the title and in the accessible name."""
    idx = {}
    for i, s in enumerate(entry.get("sources") or [], 1):
        if isinstance(s, dict):
            idx.setdefault(H.escape(str(s.get("url") or ""), quote=True), i)

    def group(m):
        marks = []
        for a in A_RE.finditer(m.group("links")):
            n = idx.get(a.group("u"))
            if not n:
                return m.group(0)
            marks.append(f'<a class="cite" {a.group("attrs")} title="{a.group("t")}" aria-label="Source {n}: {a.group("t")}">{n}</a>')
        return '<span class="cites">' + "".join(marks) + "</span>"
    out = CITE_RE.sub(group, text)
    return re.sub(r'\s+<span class="cites">', '<span class="cites">', out)


LABELS = (("exposure", "Affected"), ("detection", "Detect"), ("triage", "Rule out"), ("takeaway", "Decide"))


def split_body(entry):
    """(analysis markdown, {kind: markdown}) from the main analysis."""
    main, _ = b.content_model.split_update_sections(entry.get("body") or "")
    keep, lines = [], {}
    for block in re.split(r"\n\s*\n", main.strip()):
        m = re.match(r"\*\*\s*(Defender\s+\w+|Exposure|Triage|Detection|Hunt\w*)[^*]*\*\*\s*:?\s*", block, re.I)
        if m:
            k = b._insight_kind(m.group(1))
            t = block[m.end():].strip()
            t = t[:1].upper() + t[1:]
            lines[k] = (lines[k] + "\n\n" + t) if k in lines else t
        else:
            keep.append(block)
    return "\n\n".join(keep), lines


def words(md):
    return len(re.sub(r"\]\([^)]*\)", "]", md).split())


def fact_strip(entry, prefix, registry, aliases):
    rows = []

    def add(k, v, cls=""):
        if v:
            rows.append(f'<div class="fs5{" " + cls if cls else ""}"><dt>{k}</dt><dd>{v}</dd></div>')
    prods = b.entry_product_links(entry, registry, aliases)
    if prods:
        import urllib.parse as U
        shown = [f'<a href="{prefix}entities/{U.quote(k, safe="")}/">{esc(p)}</a>' if k else esc(p) for p, k in prods[:3]]
        rest = f' <a class="muted" href="#entry-facts-h">+{len(prods) - 3}</a>' if len(prods) > 3 else ""
        add("Product", ", ".join(shown) + rest)
    cves = [c for c in entry.get("cves") or [] if isinstance(c, dict)]
    if cves:
        hot = sorted(cves, key=lambda c: 0 if {"exploited", "cisa-kev"} & set(c.get("status") or []) else 1)
        c0 = hot[0]
        more = f' <a class="muted" href="#entry-facts-h">+{len(cves) - 1}</a>' if len(cves) > 1 else ""
        cv = b.content_model.cvss_score(c0.get("cvss"))
        add("CVE", f'<a href="{prefix}entities/{esc(c0["id"])}/">{esc(c0["id"])}</a>{more}' + (f' <span class="muted">CVSS {esc(cv)}</span>' if cv else ""))
    ex = b._entry_exploited(entry)
    kev = b._entry_kev(entry)
    add("Exploited", ("Yes" + (", CISA KEV" if kev else "")) if ex else ("Not reported" if entry.get("kind") == "vulnerability" else ""), "fs5--bad" if ex else "")
    f, cls = fix_state(entry)
    if f:
        add("Fix", f.capitalize().replace("Fix available", "Available"), f"fs5--{cls}")
    if cves:
        need = ", ".join(x for x in (str(cves[0].get("auth") or ""), b._CVE_INTERACTION.get(cves[0].get("vector"), "")) if x)
        need = {"pre-auth, none (attacker-initiated)": "No login, no user action"}.get(need, need)
        add("Attacker needs", esc(need))
    vc, vl = b._verif_meta(entry)
    add("Confidence", f'<a href="#entry-facts-h">{esc(b.content_model.classification_code(entry))}</a>, {esc(vl)}')
    return '<dl class="fstrip">' + "".join(rows) + "</dl>"


def entry_page(entry, **kw):
    page = OLD["render_entry_page"](entry, **kw)
    if entry["id"] not in TARGETS:
        return page
    prefix, canonical = kw["prefix"], kw["canonical"]
    links = b._entry_repo_links(entry, prefix)

    def md(t):
        return cite_numbers(b.render_markdown(t, base_url=canonical, heading_base=3, repo_links=links), entry)

    def inl(t):
        return cite_numbers(b.render_inline(t.strip(), base_url=canonical, repo_links=links), entry)
    analysis, lines = split_body(entry)
    title = esc(entry.get("title") or entry["id"])
    # status row
    pri = b._pri_of(entry)
    status = (f'<p class="est"><span class="pri pri--{pri}">{TIER_LABEL[pri]}</span>'
              f'<span>{esc(entry.get("kind"))}</span>'
              f'<span>published {esc(b._fmt_stamp(entry.get("discovered_at"))[:6])}</span>'
              + (f'<span>last change {esc(b._fmt_stamp(entry.get("updated_at"))[:6])}</span>' if entry.get("updated_at") else "")
              + "</p>")
    share = re.search(r'<button class="share".*?</textarea>', page, re.S).group(0)
    rec, ch = latest_change(entry)
    changed = ""
    if rec:
        at = str(rec["at"])
        changed = (f'<p class="echg"><span class="ck ck--{ch["kind"]}">{KIND_LABEL.get(ch["kind"], "Changed")}</span> {esc(ch["line"])} '
                   f'<a href="#update-{esc(at)}">{esc(b._fmt_stamp(at)[:6])}</a></p>')
    # do now
    ia = entry.get("immediate_action") or {}
    acts = [a for a in entry.get("actions") or [] if isinstance(a, str) and a.strip()]
    do = ""
    if acts or ia:
        do = '<section class="edo"><h2>Do now</h2>'
        if ia:
            do += f'<p class="edo-t">{esc(ia.get("title"))}</p>'
        do += '<ol>' + "".join(f"<li>{inl(a)}</li>" for a in acts) + "</ol>"
        if ia and ia.get("action"):
            do += b._fold("Why now", f'<p>{inl(str(ia["action"]))}</p>', "fold5")
        do += "</section>"
    # labelled lines
    lab = ""
    for k, name in LABELS:
        if lines.get(k):
            lab += (f'<div class="ln ln--{k}{" ln--long" if words(lines[k]) > 70 else ""}"><h2>{name}</h2>'
                    f'<div class="ln-b">{md(lines[k])}</div></div>')
    n = words(analysis)
    an = (f'<section class="esec5 esec5--what"><h2>What happened</h2><p class="esum">{b._inline_text(entry.get("summary") or "")}</p>'
          + b._fold(f'Read the full analysis <span class="muted">{n} words, with sources</span>', f'<div class="ebody">{md(analysis)}</div>', "fold5") + "</section>")
    # history: one list, each record opens to its section
    by_at = b.update_sections_by_at(entry)
    hist = []
    recs = b.visible_updates(entry)
    for r in reversed(recs):
        at = str(r.get("at"))
        c = change_of(entry, r)
        typ = str(r.get("type") or "update")
        hot = typ == "update" and c["resurface"]
        line = c["line"] if typ == "update" else " ".join(str(r.get("summary") or "").split())
        sec = by_at.get(at)
        inner = md(sec["body"]) if sec else ""
        rid = str(r.get("run_id") or "")
        inner += (f'<p class="muted mono hist-r"><a href="{prefix}runs/{esc(rid)}/">{esc(rid)}</a>'
                  + (f' changed {esc(", ".join(r.get("fields") or []))}' if r.get("fields") else "") + "</p>")
        hist.append(f'<details class="fold hist{" hist--hot" if hot else ""}" id="update-{esc(at)}"><summary>'
                    f'<time datetime="{esc(at)}">{esc(b._fmt_stamp(at)[:6])}</time>'
                    f'<span class="hist-k">{esc(KIND_LABEL.get(c["kind"], "Detail") if hot else ("Detail" if typ == "update" else typ.capitalize()))}</span>'
                    f'<span class="hist-l">{esc(line)}</span></summary><div class="ebody">{inner}</div></details>')
    history = ""
    if hist:
        head, rest = hist[:5], hist[5:]
        history = (f'<section class="esec5" id="updates"><h2 id="revision-history">History <span class="tier-n">{len(hist)}</span></h2>'
                   + "".join(head) + (b._fold(f"{len(rest)} earlier", "".join(rest), "fold5") if rest else "") + "</section>")
    ev = b.render_entry_evidence(entry)
    nq = sum(1 for q in entry.get("evidence") or [] if isinstance(q, dict) and q.get("quote"))
    evid = b._fold(f'Quoted evidence <span class="muted">{nq}</span>', ev, "fold5 fold5--sec") if ev else ""
    srcs = [s for s in entry.get("sources") or [] if isinstance(s, dict)]
    sl = "".join(f'<li><a href="{esc(b._safe_url(str(s.get("url") or "")))}" target="_blank" rel="noopener noreferrer">{esc(s.get("publisher") or s.get("url"))}</a>'
                 f' <span class="muted">{esc(s.get("role") or "")} {esc(s.get("date") or "")}</span></li>' for s in srcs)
    src = b._fold(f'Sources <span class="muted">{len(srcs)}</span>', f'<ol class="srcs5">{sl}</ol>', "fold5 fold5--sec")
    src = src.replace("<details", '<details id="sources"', 1)
    back = re.search(r'<a class="back".*?</a>', page, re.S).group(0)
    rail = re.search(r'<aside class="erail".*?</aside>', page, re.S).group(0).replace(">Key facts<", ">Details<")
    legacy = b.render_legacy_callout(entry)
    body = f"""{back}
<div class="entry-layout entry-layout--rail e5">
<header class="ehead">{status}<h1 class="etitle">{title}</h1>
{changed}
{fact_strip(entry, prefix, kw["registry"], kw["prod_aliases"])}</header>
<div class="entry-main">{legacy}{do}<div class="eshare">{share}</div>{an}<section class="lns">{lab}</section>{history}{evid}{src}
<p class="muted e5-prov">AI-generated, no human review. Check critical claims against the primary source.</p></div>
{rail}
</div>"""
    s = page.index('<main id="main"')
    e = page.index("</main>")
    return (page[:s] + f'<main id="main" class="main"><div class="view">{body}</div>' + page[e:]).replace(
        'class="reading entry-detail"', 'class="reading entry-detail v5"')


OLD, TARGETS = {}, set()


def install(build, targets):
    global b
    b = build
    TARGETS.update(targets)
    for n in ("render_live_brief_page", "render_entry_page", "briefbook_timeline", "build_briefbook"):
        OLD[n] = getattr(build, n)
    store = {}

    def book(entries, runs, **kw):
        store.update({e["id"]: e for e in entries})
        return OLD["build_briefbook"](entries, runs, **kw)

    def timeline(bk):
        t = OLD["briefbook_timeline"](bk)
        for row in t["entries"]:
            row["feed"] = feed_payload(store[row["id"]])
        return t
    build.build_briefbook = book
    build.briefbook_timeline = timeline
    build.render_live_brief_page = landing
    build.render_entry_page = entry_page

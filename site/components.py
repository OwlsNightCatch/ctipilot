"""The components of the site: every page is built from these functions.

One function writes one component, and one class of `site/assets/css/site.css`
dresses it. The contract, with what a page may not do, is
`.claude/memory/design-system.md`. How a page is put together: `site/README.md`,
"A page is built from components".

Two kinds of arguments, told apart by their name:

- plain text (`title`, `text`, `label`, ...) is escaped here. Pass it raw.
- `*_html` and `body` are HTML that another component or the Markdown renderer
  wrote. They go out as they are, so never pass text from an entry in them.

This module imports nothing of the site, so `site/build.py`, `cve_history.py`,
`cve_stream.py` and `threat_model_page.py` can all use it.
"""

from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Iterable

MAX_FACTS = 4
MAX_ENTRY_FACTS = 6
# The words of `reader_view.fix_state` as the label of a fact, with its colour.
FIX_WORDS = {
    "fix available": ("Fix available", "ok"),
    "fix for some": ("Fix for some", "warn"),
    "mitigation only": ("Mitigation only", "warn"),
    "no fix yet": ("No fix", "crit"),
}


# === TEXT ===============================================================

def esc(text: Any) -> str:
    """Text as HTML, safe inside an element and inside a quoted attribute."""
    return html.escape(str("" if text is None else text), quote=True)


def plural(n: int, one: str, many: str = "") -> str:
    """"1 task", "3 tasks", "2 entries"."""
    return f"{n} {one if n == 1 else many or one + 's'}"


def parse_moment(ts: Any) -> datetime | None:
    """A stored time or day as a UTC datetime, None when it is neither."""
    try:
        t = datetime.fromisoformat(str(ts or "").strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return (t if t.tzinfo else t.replace(tzinfo=timezone.utc)).astimezone(timezone.utc)


def date_words(ts: Any, *, year: bool = True, clock: bool = False) -> str:
    """"26 Dec 2026", "26 Dec", "26 Dec 04:30". Text that is no date stays."""
    t = parse_moment(ts)
    if not t:
        return str(ts or "")
    out = f"{t.day} {t.strftime('%b')}" + (f" {t.year}" if year else "")
    return out + (t.strftime(" %H:%M") if clock and len(str(ts).strip()) > 10 else "")


def time_tag(ts: Any, *, year: bool = True, clock: bool = False) -> str:
    """`date_words` in a `<time>` with the exact stored form. "" without one."""
    return f'<time datetime="{esc(ts)}">{esc(date_words(ts, year=year, clock=clock))}</time>' if ts else ""


LINE_PART = 24     # so many characters fit one line of a phone, in every font of the site
_SHORT = re.compile(r"\bCVE-\d{4}-\d{4,}\b|\b\d{4}-\d\d-\d\d\b|(?<![\w&;])(?:/[\w.-]+){1,6}/?|(?<![\w.%$:&-])[\w.%$:-]*(?:\\[\w.%$-]+)+\\?"
                    r"|\b[\w-]+\.(?:exe|dll|php|sys|js|json|conf)\b")
# What stays as it is (a block of code, a path that has its break points, a tag), a percentage, or one word.
_WORDS = re.compile(r"(?P<keep><(pre|textarea|select|svg|script)\b.*?</\2>|(?:[^\s<>]|<span class=\"nb\">[^<]*</span>)*<wbr>(?:[^\s<>]|<wbr>|<span class=\"nb\">[^<]*</span>)*"
                    r"|<span class=\"nb\">[^<]*</span>|<[^>]*>)|(?P<lead>[^\s<>]{0,24}?)(?P<pct>\b\d{1,9}(?:[.,]\d{1,9})?[ \u00a0]%)|(?P<word>[^\s<>]+)", re.S)


def _nb(text: str) -> str:
    return f'<span class="nb">{text}</span>'


def _break_points(word: str) -> str:
    """A path that no line holds, with a `<wbr>` behind each separator. A part
    that is too long itself gets one behind "." and "_" too, not before a file
    ending. A part with a hyphen is kept whole, else a browser breaks there."""
    first = re.match(r"(?:&#?\w+;|\W)*[^\\/]*[\\/]*", word).group(0)
    out = []
    for part in [first, *re.findall(r"[^\\/]+[\\/]*", word[len(first):])]:
        long = len(html.unescape(part)) > LINE_PART
        for x in re.split(r"(?<=\w[._])(?=\w)(?!\w{1,4}\b[^\w]*$)", part) if long else [part]:
            out.append(_nb(x) if "-" in x and len(html.unescape(x)) <= LINE_PART else x)
    return "<wbr>".join(x for x in out if x)


def _is_long(word: str) -> bool:
    return len(html.unescape(word)) > LINE_PART and bool(re.search(r"[\\/]|\w[._]\w", word))


def break_paths(html_text: str) -> str:
    """HTML in which a path that no line holds has its break points, and nothing
    else is changed. `section` calls it, so every part of every page has them."""
    return _WORDS.sub(lambda m: m.group(0) if m.group("keep") or m.group("pct") or not _is_long(m.group("word")) else _break_points(m.group("word")), html_text)


def keep_whole(html_text: str) -> str:
    """HTML in which a CVE id, a day, a percentage, and a path or file name that
    fits a line never break. A longer path breaks behind a separator, never
    inside a part. The text itself does not change, so a copy gives the path.
    Tags stay as they are, and a second call changes nothing. For pages only:
    a feed and a data file take the text without it."""
    def word(m: re.Match) -> str:
        if m.group("keep"):
            return m.group(0)
        if m.group("pct"):
            return m.group("lead") + _nb(m.group("pct"))
        w = m.group("word")
        if _is_long(w) and "<wbr>" in (soft := _break_points(w)):
            return soft
        return _SHORT.sub(lambda x: _nb(x.group(0)) if 2 < len(x.group(0)) <= LINE_PART else x.group(0), w)
    return _WORDS.sub(word, html_text)


def keep_paths_whole(text: str) -> str:
    """A title or a line as HTML, by the rules of `keep_whole`."""
    return keep_whole(esc(text))


def cut_sentence(text: str, limit: int = 155) -> str:
    """The first whole sentences of `text` within `limit` characters, for the
    description of a page. One sentence that is longer ends at a word, with "…"."""
    text = " ".join(str(text or "").split())
    if len(text) <= limit:
        return text
    ends = [m.end() for m in re.finditer(r"[.!?](?=\s)", text[:limit + 1])]
    if ends and ends[-1] >= limit // 3:
        return text[:ends[-1]]
    return text[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:. ") + "…"


def attrs(values: dict[str, Any] | None) -> str:
    """` name="value"` for each pair, a bare name for True, nothing for None or False."""
    return "".join(f" {k}" if v is True else f' {k}="{esc(v)}"'
                   for k, v in (values or {}).items() if v is not None and v is not False)


# === PAGE AND SECTION ===================================================

def section(name: str, body: str, *, id: str = "", level: int = 2, note: str = "", count: int | str | None = None,
            name_html: str = "", side_html: str = "", stick: bool = False, cls: str = "", data: dict[str, Any] | None = None) -> str:
    """One part of a page: its name in the left margin, `body` beside it, a
    line above. Every part of every page is one. `note` is one small line
    under the name, `count` stands behind it, `side_html` stands below it (a
    filter panel, for example). `stick` keeps the name of a long group in
    view. `name_html` replaces the heading's own text (a label)."""
    head = name_html or esc(name)
    if count is not None:
        head += f' <span class="muted">{esc(count)}</span>'
    tid = f' id="{esc(id)}"' if id else ""
    return (f'<section class="sec{" " + cls if cls else ""}"{tid}{attrs(data)}><div class="name{" stick" if stick else ""}">'
            f"<h{level}>{head}</h{level}>{f'<p>{esc(note)}</p>' if note else ''}{side_html}</div>"
            f'<div class="body">{break_paths(body)}</div></section>')


def page_head(title: str, line: str, *, body: str = "", side_html: str = "") -> str:
    """The first part of a list page: the title in the margin and the one line
    that says what the page is for. `body` follows the line (window, tabs, a
    link to the explanation)."""
    return section(title, f'<p class="lead">{esc(line)}</p>{body}', level=1, side_html=side_html)


def finding_head(title: str, *, margin: Iterable[str]) -> str:
    """The first part of a page about one thing (a finding, a product, a CVE):
    the title beside the margin. `margin` holds ready HTML lines: priority,
    kind, date."""
    lines = "".join(f"<p>{m}</p>" for m in margin if m)
    return (f'<header class="sec"><div class="name meta">{lines}</div>'
            f'<div class="body"><h1 class="title">{keep_paths_whole(title)}</h1></div></header>')


def priority_word(priority: str) -> str:
    """The priority as a word. Critical is the one filled label of the site,
    High is amber, the others have no colour."""
    word = esc(str(priority).capitalize())
    if priority == "critical":
        return f'<span class="label">{word}</span>'
    return f'<span class="warn">{word}</span>' if priority == "high" else word


def priority_mark(priority: str) -> str:
    """The priority in front of a title, in a frame of its own, so that it does
    not read as the first word of the title. Critical keeps its filled label."""
    if priority == "critical":
        return priority_word(priority)
    return f'<span class="mark {"warn" if priority == "high" else "muted"}">{esc(str(priority).capitalize())}</span>'


def priority_section(priority: str, rows: list[str], *, data: dict[str, Any] | None = None) -> str:
    """The rows of one priority, the word and the count in the margin."""
    return section("", "".join(rows), name_html=priority_word(priority), count=len(rows), stick=True, data=data)


def visit_divider(at: str) -> str:
    """The line between what is new and what the reader has seen. brief.js
    writes the same markup, this one documents and tests it."""
    return ('<div class="sec visit" data-visit><div class="name"><h2>Your last visit</h2></div><div class="body">'
            f'<p class="muted">{time_tag(at, year=False, clock=True)}. You have seen everything below this line.</p></div></div>')


# === ROW AND FACTS ======================================================

def facts_line(*, cves: Iterable[str] = (), kind: str = "", exploited: bool | str = False, fix: str = "", tasks: int = 0, score: str = "",
               when: str = "", when_word: str = "", origin: str = "", year: bool = False, href: Any = None) -> str:
    """The facts of a finding on one line. The order is fixed and there are
    never more than four: CVE, exploitation, fix, tasks. The one date stands
    last. `origin` is the one caution of a row and stands before it: "One
    source", "Sources disagree", "Not re-verified". "" means more than one
    source, and nothing is said.

    Without a CVE the first place holds the kind, with several "4 CVEs".
    `href(cve)` gives the address of a CVE page. `exploited` is True, or words
    such as "2 of 4 exploited". `fix` takes the words of
    `reader_view.fix_state`. `score` is for a CVE that has no finding yet
    ("CVSS 9.8") and stands where the fix would. What is unknown is left out."""
    ids = list(cves)
    facts: list[str] = []
    if len(ids) == 1:
        facts.append(f'<a class="id" href="{esc(href(ids[0]))}">{esc(ids[0])}</a>' if href else f'<span class="id">{esc(ids[0])}</span>')
    elif ids:
        facts.append(f"<span>{len(ids)} CVEs</span>")
    elif kind:
        facts.append(f'<span>{esc(kind.replace("-", " ").capitalize())}</span>')
    if exploited:
        facts.append(f'<span class="crit">{esc(exploited if isinstance(exploited, str) else "Exploited")}</span>')
    if fix:
        word, cls = FIX_WORDS.get(fix, (fix.capitalize(), ""))
        facts.append(f'<span{attrs({"class": cls or None})}>{esc(word)}</span>')
    if score:
        facts.append(f"<span>{esc(score)}</span>")
    if tasks:
        facts.append(f"<span>{plural(tasks, 'task')}</span>")
    assert len(facts) <= MAX_FACTS
    # The line starts with a capital, wherever it wraps.
    said = when_word if origin else when_word.capitalize()
    date = " ".join(x for x in (esc(said), time_tag(when, year=year, clock=True)) if x) if when else ""
    end = ", ".join(x for x in (esc(origin), date) if x)
    if end:
        facts.append(f'<span class="when">{end}</span>')
    return f'<p class="facts" data-region="facts">{" ".join(facts)}</p>'


def small_row(*, href: str, title: str, line: str = "", when: str = "", label: str = "", data: dict[str, Any] | None = None) -> str:
    """A finding in a closed list, for `names`-like lists of smaller things:
    the title, the date, one line in small type. `label` says what kind of
    change the line tells, bold as in every other list."""
    kind = f"<b>{esc(label)}.</b> " if label and line else ""
    return (f'<li data-card{attrs(data)}><a class="row-t" href="{esc(href)}">{keep_paths_whole(title)}</a> <span class="when small">{time_tag(when, year=False, clock=True)}</span>'
            + (f'<p class="small">{kind}{keep_paths_whole(line)}</p>' if line else "") + "</li>")


def task_group(*, href: str, title: str, priority: str, tasks_html: Iterable[str], data: dict[str, Any] | None = None) -> str:
    """The tasks of one finding on the Tasks tab: its priority and title, then
    the task box. brief.js puts a tick in front of each task."""
    return (f'<div class="group"{attrs(data)}><h3>{priority_mark(priority)} <a href="{esc(href)}">{keep_paths_whole(title)}</a></h3>'
            f"{task_box(tasks_html)}</div>")


def feed_row(*, href: str, title: str, facts: str, summary: str = "", change: tuple[str, str] | None = None,
             priority: str = "", id: str = "", data: dict[str, Any] | None = None) -> str:
    """One finding in a list: the title, one line, the facts line. The whole
    row opens the finding. `change` is `(what changed, line)` and stands in
    place of the summary. `priority` puts the word in front of the title in a
    list that no priority groups."""
    line = ""
    if change:
        line = f'<p class="row-s"><b>{esc(change[0].rstrip("."))}.</b> {keep_paths_whole(change[1])}</p>'
    elif summary:
        line = f'<p class="row-s">{keep_paths_whole(summary)}</p>'
    word = f"{priority_mark(priority)} " if priority else ""
    tid = f' id="{esc(id)}"' if id else ""
    return (f'<article class="row"{tid} data-card{attrs(data)}><h3 class="row-t">{word}<a class="row-a" href="{esc(href)}">{keep_paths_whole(title)}</a></h3>'
            f"{line}{facts}</article>")


def facts_block(items: Iterable[tuple[str, str] | tuple[str, str, str]]) -> str:
    """The facts of one finding: `(name, value HTML[, class])`, six at most.
    The class is `crit`, `warn` or `ok`, and only on exploitation and fix. A
    value of more than 20 characters takes the full width on the phone, where
    half of it holds no more."""
    cells = []
    for name, value, *cls in list(items)[:MAX_ENTRY_FACTS]:
        wide = len(html.unescape(re.sub(r"<[^>]*>", "", value))) > 20
        cells.append(f'<div{attrs({"class": "wide" if wide else None})}><dt>{esc(name)}</dt>'
                     f'<dd{attrs({"class": (cls or [""])[0] or None})}>{value}</dd></div>')
    return f'<dl class="strip" data-region="facts">{"".join(cells)}</dl>' if cells else ""


def task_box(items_html: Iterable[str], *, data: dict[str, Any] | None = None) -> str:
    """The work to do now, the only filled surface of a page. One item per
    task, as inline HTML. "" without a task: no box and no sentence about it."""
    lis = "".join(f"<li>{keep_whole(x)}</li>" for x in items_html)
    return f'<ul class="tasks"{attrs(data)}>{lis}</ul>' if lis else ""


# === LISTS AND TABLES ===================================================

def prose(html_text: str) -> str:
    """Running text in a line length that reads well. The Markdown renderer
    wrote it. A CVE id, a day and a percentage stay in one piece."""
    return f'<div class="prose">{keep_whole(html_text)}</div>' if html_text else ""


# Detection code (docs/adr/0083). The formats the public setup reads, as a
# reader names them. Any other format is one an organization named in its
# profile and goes by its own name.
CODE_FORMATS = {"sigma": "Sigma rule", "commands": "Commands of a manual check"}
# How far a block was checked. The gate reads the structure of a `sigma` block
# and refuses a broken one, so every published one has passed. It checks no
# other format, and nobody runs any block on live data.
CODE_CHECKED = "structure checked, not tested on live data"
CODE_UNCHECKED = "not checked, not tested"


def code_line(*, format: str, origin: str, license: str = "") -> str:
    """The one line that stands with every block of detection code, as plain
    text: its format, whether it was written from the cited source or taken
    from it (then under which license), and how far it was checked. The page
    and the feed take it from here, so they say the same."""
    where = "written from the cited source"
    if origin == "source":
        where = "taken from the cited source" + (f" under the license {license}" if license else "")
    tested = CODE_CHECKED if format == "sigma" else CODE_UNCHECKED
    return f"{CODE_FORMATS.get(format, format)}, {where}: {tested}."


def code_block(code: str, *, format: str, origin: str, license: str = "") -> str:
    """Detection code under its item, as it was written, with the small line
    that says what it is (`code_line`). The line always stands: a reader must
    see beside the code that nobody has run it."""
    return (f'<figure class="code"><pre><code>{esc(code)}</code></pre>'
            f'<figcaption class="small">{esc(code_line(format=format, origin=origin, license=license))}</figcaption></figure>')


def record(at: str, label: str, line: str, *, body_html: str = "", id: str = "", href: str = "", note_html: str = "") -> str:
    """One record of a changelog: day, kind, one line. It opens to its text
    and to `note_html` (the run). Without a text it is one line, a link when
    the record stands elsewhere (`href`)."""
    said = f"{time_tag(at)} <b>{esc(label)}.</b> {keep_paths_whole(line)}".rstrip()
    note = f'<p class="small">{note_html}</p>' if note_html else ""
    if body_html:
        tid = f' id="{esc(id)}"' if id else ""
        return f'<details{tid}><summary><span>{said}</span></summary>{body_html}{note}</details>'
    return f'<div class="flat"><p>{f"""<a href="{esc(href)}">{said}</a>""" if href else said}</p>{note}</div>'


def quotes(items: Iterable[tuple[Iterable[str], str]]) -> str:
    """Words of the sources: `(quotes as HTML, who said it as HTML)`."""
    return '<ul class="names">' + "".join(
        "<li>" + "".join(f"<blockquote>{q}</blockquote>" for q in qs) + f'<p class="small">{who}</p></li>' for qs, who in items) + "</ul>"


def names(items: Iterable[tuple[str, str, str]], *, ordered: bool = False) -> str:
    """A list of names: `(id or link HTML, name HTML, one muted word HTML)`.
    Techniques, sources, related findings, actors. An empty part is left out.
    `ordered` is for a list whose order the text refers to (the sources).
    Beside an id the name and its muted word share a box, so that a word that
    wraps starts under the name."""
    def item(a: str, b: str, c: str) -> str:
        rest = " ".join(x for x in (f"<span>{b}</span>" if b else "", f'<span class="muted">{c}</span>' if c else "") if x)
        return "<li>" + " ".join(x for x in (a, f"<div>{rest}</div>" if b and c and 'class="id"' in a else rest) if x) + "</li>"
    lis = "".join(item(*x) for x in items)
    tag = "ol" if ordered else "ul"
    return f'<{tag} class="names">{lis}</{tag}>' if lis else ""


def pairs(items: Iterable[tuple[str, str]]) -> str:
    """The record of a finding, a source or a run: `(name, value HTML)` in two
    columns. A pair without a value is left out."""
    cells = "".join(f"<dt>{esc(k)}</dt><dd>{v}</dd>" for k, v in items if v)
    return f'<dl class="pairs">{cells}</dl>' if cells else ""


def cell(value_html: Any, *, cls: str = "", label: str = "", sub_html: str | list[str] = "", sort: Any = None) -> str:
    """One cell for `table`. `cls` is a colour of meaning, `num` for numbers,
    `t` for short text in one line. `label` is the column's name, which the
    phone writes in front of a value that does not explain itself. `sub_html`
    is the small second line of a first cell, a list gives several."""
    sub = "".join(f'<div class="sub">{x}</div>' for x in ([sub_html] if isinstance(sub_html, str) else sub_html) if x)
    return f'<td role="cell"{attrs({"class": cls or None, "data-l": label or None, "data-sort": sort})}>{value_html}{sub}</td>'


def table(columns: Iterable[str], rows: Iterable[Iterable[str]], *, caption: str, row_data: list[dict[str, Any]] | None = None,
          id: str = "") -> str:
    """A table that turns into rows of the list on the phone. `rows` hold
    ready cells from `cell`, the first one with the name of the row. `caption`
    is read by a screen reader. The roles stay when the phone changes the
    display, where a browser would drop them."""
    head = "".join(f'<th scope="col" role="columnheader">{esc(c)}</th>' for c in columns)
    trs = "".join(f'<tr role="row"{attrs(row_data[i]) if row_data else ""}>{"".join(r)}</tr>' for i, r in enumerate(rows))
    tid = f' id="{esc(id)}"' if id else ""
    return (f'<table class="stack" role="table"{tid}><caption class="sr">{esc(caption)}</caption>'
            f'<thead role="rowgroup"><tr role="row">{head}</tr></thead><tbody role="rowgroup">{trs}</tbody></table>')


def pager(newer: tuple[str, str] | None, older: tuple[str, str] | None, *, label: str) -> str:
    """The way to the page before and after: `(address, words)` each."""
    links = "".join(f'<a class="btn" rel="{rel}" href="{esc(x[0])}">{esc(x[1])}</a>'
                    for rel, x in (("prev", older), ("next", newer)) if x)
    return f'<nav class="btns" aria-label="{esc(label)}">{links}</nav>' if links else ""


# === CONTROLS ===========================================================

def button(text: str, *, data: dict[str, Any] | None = None, js: bool = False, hidden: bool = False) -> str:
    """The one kind of button. `js` leaves it out where no script runs."""
    return f'<button class="btn{" js" if js else ""}" type="button"{attrs(data)}{" hidden" if hidden else ""}>{esc(text)}</button>'


def link_button(text: str, href: str, *, outside: bool = False) -> str:
    """A link in the shape of a button."""
    out = ' target="_blank" rel="noopener noreferrer"' if outside else ""
    return f'<a class="btn" href="{esc(href)}"{out}>{esc(text)}</a>'


def hand_over(*, ticket: str = "", priority: str = "", kind: str = "", report_url: str = "") -> str:
    """The buttons under a finding: copy for a ticket, copy the link, report a
    problem. app.js copies, says "Copied" on the button and to a screen
    reader, and shows the text when the browser does not let it copy."""
    who = {"data-priority": priority or None, "data-kind": kind or None}
    out = ""
    if ticket:
        out += button("Copy for ticket", data={"data-copy-ticket": True, **who}, js=True)
    out += button("Copy link", data={"data-copy-link": True, **who}, js=True)
    if report_url:
        out += link_button("Report a problem", report_url, outside=True)
    text = f'<textarea data-ticket hidden readonly aria-label="Text for a ticket">{esc(ticket)}</textarea>' if ticket else ""
    return f'<div class="btns">{out}</div><p class="small" role="status" data-copy-status></p>{text}'


def closed_block(summary: str, body: str, *, open: bool = False, cls: str = "", id: str = "", fold: bool = False,
                 data: dict[str, Any] | None = None) -> str:
    """Text that waits behind one line: explanation, sources, quotes. Never a
    task, an exploitation or a fix. `summary` is a noun and a count ("11
    sources, 1 primary"). `fold` writes it open, and app.js closes it under
    1,040 px."""
    tid = f' id="{esc(id)}"' if id else ""
    klass = f' class="{esc(cls)}"' if cls else ""
    return (f'<details{klass}{tid}{" open" if open or fold else ""}{" data-fold" if fold else ""}{attrs(data)}>'
            f"<summary>{esc(summary)}</summary>{body}</details>")


def empty(text: str, *, action_html: str = "", data: dict[str, Any] | None = None) -> str:
    """An empty list says what is empty and what to do next. `action_html` is
    a button or a link."""
    act = f'<p class="btns">{action_html}</p>' if action_html else ""
    return f'<div{attrs(data)}><p class="muted">{esc(text)}</p>{act}</div>'


def window_control(options: Iterable[tuple[str, str]], selected: str, *, last_run: str) -> str:
    """The time window of the live page and the time of the last run. brief.js
    adds "Since your last visit" as the last choice when it remembers one."""
    opts = "".join(f'<option value="{esc(v)}"{" selected" if v == selected else ""}>{esc(t)}</option>' for v, t in options)
    return ('<div class="window"><select class="js" aria-label="Time window" data-window-select autocomplete="off">'
            f'{opts}</select><span data-last-run>Last update {time_tag(last_run, year=False, clock=True)} UTC</span></div>')


def tabs(items: Iterable[tuple[str, str, str, int]]) -> str:
    """Findings and Tasks: `(key, words, id of the panel, count)`, the first
    one is on. Without a script both panels stand on the page and the tabs do
    not."""
    out = ""
    for i, (key, words, panel, n) in enumerate(items):
        out += (f'<button type="button" role="tab" id="tab-{esc(key)}" aria-controls="{esc(panel)}" data-tab="{esc(key)}" '
                f'aria-selected="{"false" if i else "true"}"{attrs({"tabindex": "-1" if i else None})}>{esc(words)} <span data-count="{esc(key)}">{n}</span></button>')
    return f'<div class="tabs js" role="tablist" aria-label="Findings and tasks" data-tabs>{out}</div>'


@dataclass(frozen=True)
class Group:
    """One group of a filter panel. `items` are `(value, words)`. `kind` is
    "filter" for chips that narrow the list, "view" for a choice of one."""
    name: str
    key: str
    items: tuple[tuple[str, str], ...]
    kind: str = "filter"
    pressed: str = ""


def filter_panel(groups: Iterable[Group], *, open: bool = False) -> str:
    """The filter of a list, closed until the reader opens it. `open` is for a
    list page with a table: open in the margin from 1,040 px, closed below
    (app.js). app.js matches a chip (`data-fk`, `data-fv`) against the
    attributes of each finding, keeps the choice in the address and writes
    how many are on behind the word Filter."""
    body = ""
    for g in groups:
        if not g.items:
            continue
        chips = "".join(
            f'<button class="chip" type="button" data-fk="{esc(g.key)}" data-fv="{esc(v)}" aria-pressed="false">{esc(t)}</button>'
            if g.kind == "filter" else
            f'<button class="chip" type="button" data-{esc(g.key)}="{esc(v)}" aria-pressed="{"true" if v == g.pressed else "false"}">{esc(t)}</button>'
            for v, t in g.items)
        data = f" data-{esc(g.key)}-toggle" if g.kind == "view" else ""
        body += f'<fieldset{data}><legend>{esc(g.name)}</legend><div class="btns">{chips}</div></fieldset>'
    clear = button("Clear filters", data={"data-filter-clear": True}, hidden=True)
    return (f'<details class="filter js" data-filter{" open data-fold" if open else ""}><summary>Filter <span data-filter-count hidden></span></summary>'
            f'<div class="groups">{body}<div>{clear}</div></div></details>')


def text_field(name: str, *, hint: str = "", data: dict[str, Any] | None = None) -> str:
    """The field that filters a list by words, its name above it. It needs a
    script. `hint` gives an example inside the field, never the name."""
    return (f'<label class="field js">{esc(name)}<input type="search" autocomplete="off" spellcheck="false"'
            f'{attrs({"placeholder": hint or None, **(data or {})})}></label>')


def controls(*parts: str) -> str:
    """The line that holds the tabs and the filter."""
    return f'<div class="controls">{"".join(parts)}</div>'


# === CHART ==============================================================

def bar_chart(values: list[int], *, first: str, last: str, scale: int, what: str) -> str:
    """Weekly counts as bars on a line at zero. `scale` is the highest value
    of all charts of the page, so that two can be compared, and stands on the
    line at the top. `first` and `last` name the first and the last week. The running week is never drawn: it
    stands as a number beside the chart (`numbers`). Every value stands in the
    words for a screen reader."""
    if not values:
        return ""
    width, height, head, base = 400, 112, 22, 92
    step = width / len(values)
    top = max(scale, 1)
    bars = "".join(
        f'<rect{attrs({"class": "last" if i == len(values) - 1 else None})} x="{i * step + step * .15:.1f}" '
        f'y="{base - v / top * (base - head):.1f}" width="{step * .7:.1f}" height="{v / top * (base - head):.1f}"/>'
        for i, v in enumerate(values))
    said = f"{what}, {first} to {last}, per week: {', '.join(str(v) for v in values)}"
    return (f'<svg class="chart" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(said)}">{bars}'
            f'<line class="top" x1="0" x2="{width}" y1="{head}" y2="{head}"/><text x="0" y="{head - 6}">{top}</text>'
            f'<line x1="0" x2="{width}" y1="{base}" y2="{base}"/><text x="0" y="{height - 4}">{esc(first)}</text>'
            f'<text x="{width}" y="{height - 4}" text-anchor="end">{esc(last)}</text></svg>')


def numbers(items: Iterable[tuple[str, Any]]) -> str:
    """Numbers with their names: `(name, number)`."""
    cells = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in items)
    return f'<dl class="nums">{cells}</dl>' if cells else ""


def card(title: str, body: str) -> str:
    """One chart with its title and numbers. Only for charts side by side."""
    return f'<div class="card"><h3>{esc(title)}</h3>{body}</div>'


def cards(items: Iterable[str]) -> str:
    """Cards in pairs from 720 px."""
    return f'<div class="cards">{"".join(items)}</div>'


# === SHELL ==============================================================

# (key of the page, address, words). The first list stands in the bar, the
# second one under More.
REFERENCE = (("vulnerabilities", "vulnerabilities/", "Vulnerabilities"), ("hunt", "hunt/", "Hunt"), ("entities", "entities/", "Entities"),
             ("attack", "attack/", "ATT&CK"), ("threat-model", "threat-model/", "Threat model"))
MORE = (("trends", "trends/", "Trends"), ("graph", "graph/", "Graph"), ("sources", "sources/", "Sources"),
        ("ops", "ops/", "Operations"), ("feeds", "feeds/", "Feeds and data"))

BRAND_MARK = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 12a8.5 8.5 0 0 1 17 0M7.5 12a4.5 4.5 0 0 1 9 0" '
              'stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="currentColor"/></svg>')


@dataclass
class Shell:
    """What every page of one site has in common. build.py fills it once from
    config/branding.yaml, so no value of an identity stands in this file."""
    name: str
    strong: str
    accent: str
    notice_html: str
    notice_link: str
    briefs: tuple[tuple[str, str, str], ...]      # (key, address, words) of Live, Daily, Changes
    repo: str = ""                                # owner/name, "" for none
    stars: int | None = None                      # counted by the build, None when it could not
    mark_html: str = BRAND_MARK
    feedback_url: str = ""
    footer: tuple[str, ...] = field(default_factory=tuple)   # sentences, HTML


def bar(shell: Shell, *, pfx: str, active: str = "") -> str:
    """The bar of every page: mark, three briefs, five references, More, the
    star of the repository, search. One list of links serves both sizes. Menu
    and More are popovers, so they open and close without a script."""
    def link(key: str, href: str, words: str) -> str:
        return f'<a href="{(pfx + href) or "./"}"{attrs({"aria-current": "page" if key == active else None})}>{esc(words)}</a>'
    more = "".join(link(*x) for x in MORE)
    more += '<button class="js" type="button" data-display-open>Display</button>' + link("about", "about/", "About")
    star = ""
    if shell.repo:
        repo = f'href="https://github.com/{esc(shell.repo)}" target="_blank" rel="noopener noreferrer"'
        count = f"{shell.stars:,}".replace(",", " ") if shell.stars else ""
        said = "Open source on GitHub" + (f", {plural(shell.stars, 'star')}" if shell.stars else "")
        more += f"<a {repo}>Open source on GitHub</a>"
        star = f'<a class="star" {repo} aria-label="{said}"><b>{count}</b><span>Open source</span></a>'
    here = ' aria-current="true"' if active in {k for k, *_ in MORE} | {"about"} else ""
    return (f'<header class="bar" data-region="menu"><div class="bar-in"><a class="brand" href="{pfx or "./"}" aria-label="{esc(shell.name)}, home">{shell.mark_html}'
            f"<span>{esc(shell.strong)}<em>{esc(shell.accent)}</em></span></a>"
            f'<nav class="briefs" aria-label="Briefs">{"".join(link(*x) for x in shell.briefs)}</nav>'
            f'<nav class="menu" id="menu" popover aria-label="Reference">{"".join(link(*x) for x in REFERENCE)}'
            f'<button type="button" popovertarget="more"{here}>More</button><div class="more-list" id="more" popover>{more}</div></nav>{star}'
            '<button class="icon i-search js" type="button" data-search-open aria-label="Search"></button>'
            '<button class="icon i-menu" type="button" popovertarget="menu" aria-label="Menu"></button></div></header>')


def notice(shell: Shell, *, pfx: str, address: str = "") -> str:
    """The AI notice, once on every page. It cannot be closed. On paper it
    also names the site and `address`, the page it was printed from."""
    paper = f'<span class="paper">{esc(shell.name)}, {esc(address)}</span>' if address else ""
    return f'<p class="notice">{shell.notice_html} <a href="{pfx}about/">{esc(shell.notice_link)}</a>{paper}</p>'


def footer(shell: Shell, *, pfx: str) -> str:
    """Four links and one line of text on every page."""
    links = f'<a href="{pfx}about/">About</a><a href="{pfx}feeds/">Feeds and data</a>'
    if shell.feedback_url:
        links += f'<a href="{esc(shell.feedback_url)}" target="_blank" rel="noopener noreferrer">Give feedback</a>'
    if shell.repo:
        links += f'<a href="https://github.com/{esc(shell.repo)}" target="_blank" rel="noopener noreferrer">Open source on GitHub</a>'
    return (f'<footer class="foot" data-region="footer"><div class="foot-in"><p class="foot-links">{links}</p>'
            f'<p>{" ".join(x.replace("{pfx}", pfx) for x in shell.footer if x)}</p></div></footer>')


# === NAMES IN COLUMNS ===================================================

def name_columns(items: Iterable[tuple[str, str]]) -> str:
    """Many short names with one number each, in columns from 720 px: the
    topics, regions and sectors. `(link HTML, number)`. For names with a
    sentence or a second fact take `names`."""
    lis = "".join(f'<li>{a} <span class="muted num">{esc(n)}</span></li>' for a, n in items)
    return f'<ul class="names cols">{lis}</ul>' if lis else ""


# === VULNERABILITIES, ENTITIES, SOURCES =================================

def select_field(name: str, key: str, options: Iterable[tuple[str, str]], *, selected: str = "") -> str:
    """A choice of one from a list, its name above it: `(value, words)`. For
    a filter with more values than chips can show. `key` is the name of the
    control in its form."""
    opts = "".join(f'<option value="{esc(v)}"{" selected" if v == selected else ""}>{esc(t)}</option>' for v, t in options)
    return f'<label class="field">{esc(name)}<select name="{esc(key)}">{opts}</select></label>'


def filter_box(body: str, *, open: bool = False) -> str:
    """The panel of `filter_panel` for a page whose own script answers the
    controls (`body`: fieldsets of chips and `select_field`). The script writes
    how many are on into `data-filter-on`. `open` as in `filter_panel`."""
    return (f'<details class="filter js"{" open data-fold" if open else ""}><summary>Filter <span data-filter-on hidden></span></summary>'
            f'<div class="groups">{body}</div></details>')


# === DOCUMENTS, STEPS, THE CHART OF THE RUNS ============================

def document_head(title: str, line: str = "", *, margin: Iterable[str] = (), body: str = "") -> str:
    """The first part of a document or of the page of a run: its title beside
    the margin, one line on what it answers, then ready HTML (`body`).
    `margin` holds ready HTML lines: kind, date, the file."""
    lines = "".join(f"<p>{m}</p>" for m in margin if m)
    return (f'<header class="sec"><div class="name meta">{lines}</div><div class="body"><h1 class="title">{keep_paths_whole(title)}</h1>'
            + (f'<p class="lead">{esc(line)}</p>' if line else "") + f"{body}</div></header>")


def document(html_text: str) -> str:
    """The text of a document: running text in a line length that reads well,
    its tables and code as wide as the page."""
    return f'<div class="prose doc">{break_paths(html_text)}</div>' if html_text else ""


def steps(items: Iterable[tuple[str, str]]) -> str:
    """Things that happen in this order: `(name, one or two sentences as HTML)`."""
    return f'<ol class="steps">{"".join(f"<li><b>{esc(a)}</b> {b}</li>" for a, b in items)}</ol>'


def run_chart(values: list[float], *, first: str, last: str, what: str, top: float, top_label: str, words: Iterable[str]) -> str:
    """One bar for each run between a line at zero and a line at `top`, whose
    value (`top_label`) stands above it, so that a bar can be read. A higher
    value is cut off there, and the page says so in words. The labels are text
    beside the picture and keep their size on every screen. `words` are the
    values for a screen reader."""
    if not values:
        return ""
    step = 100 / len(values)
    bars = "".join(
        f'<rect{attrs({"class": "last" if i == len(values) - 1 else None})} x="{i * step + step * .15:.2f}" y="{100 - h:.1f}" width="{step * .7:.2f}" height="{h:.1f}"/>'
        for i, h in enumerate(min(max(v, 0) / (top or 1), 1) * 100 for v in values))
    return (f'<div class="axis"><p class="meta" aria-hidden="true">{esc(top_label)}</p>'
            f'<svg class="chart" viewBox="0 0 100 100" preserveAspectRatio="none" role="img" aria-label="{esc(f"{what}, {first} to {last}: " + ", ".join(words))}">{bars}</svg>'
            f'<p class="meta" aria-hidden="true"><span>{esc(first)}</span> <span>{esc(last)}</span></p></div>')


# === ATT&CK, GRAPH, HUNT, THREAT MODEL, TRENDS ==========================

# Steps of the matrix: a cell with at least so many findings takes that tint.
# attack.js reads the same ones from the page.
HEAT_STEPS = (1, 2, 8, 32, 128)


def heat(n: int) -> int:
    """The step of the matrix scale for `n` findings, 0 for none."""
    return sum(n >= x for x in HEAT_STEPS)


def heat_words() -> list[str]:
    """What each step stands for: "1", "2 to 7", ..., "128 and more"."""
    ends = [f"{a} to {b - 1}" if b - 1 > a else str(a) for a, b in zip(HEAT_STEPS, HEAT_STEPS[1:])]
    return [*ends, f"{HEAT_STEPS[-1]} and more"]


def heat_legend(what: str, *, data: dict[str, Any] | None = None) -> str:
    """The scale of the matrix in words. The number in each cell says the
    same, so the tint is never the only sign."""
    steps = "".join(f'<li><i class="tint heat-{i}"></i>{esc(w)}</li>' for i, w in enumerate(heat_words(), 1))
    return f'<div class="legend"{attrs(data)}><span>{esc(what)}</span><ul>{steps}</ul></div>'


def matrix_cell(tid: str, name: str, n: int, *, total: int, subs: Iterable[str] = ()) -> str:
    """One technique of the ATT&CK matrix: its name, its id and the number of
    findings. It links the row of the technique (`#T1190`), and attack.js opens
    that row in a dialog. `n` counts the last 30 days and `total` all findings.
    A cell without a recent finding stays hidden until the reader asks for all."""
    return (f'<li{attrs({"hidden": not n})}><a class="tech heat-{heat(n)}" href="#{esc(tid)}"'
            f'{attrs({"data-tid": tid, "data-n": n, "data-all": total, "data-subs": ",".join(subs) or None})}>'
            f'<span>{esc(name)}</span><b><span class="sr">Findings: </span><span data-hits>{n}</span></b><span class="id">{esc(tid)}</span></a></li>')


def matrix(cells: Iterable[str]) -> str:
    """The techniques of one tactic, side by side. A tactic is one row of the
    matrix, so nothing has to scroll sideways."""
    return f'<ul class="matrix">{"".join(cells)}</ul>'


def picker(name: str, *, id: str, hint: str, picked: str) -> str:
    """A field that finds names and a line for the ones that are picked.
    pick.js fills both: the arrows walk through the list, Enter takes a name.
    `picked` names the line for a screen reader."""
    return (f'<div class="picker js" data-picker><label class="field" for="{esc(id)}">{esc(name)}</label>'
            f'<input id="{esc(id)}" type="search" role="combobox" aria-expanded="false" aria-autocomplete="list" aria-controls="{esc(id)}-list"'
            f' autocomplete="off" spellcheck="false" placeholder="{esc(hint)}">'
            f'<ul class="hits" id="{esc(id)}-list" role="listbox" aria-label="Names found" hidden></ul>'
            f'<ul class="picks" aria-label="{esc(picked)}" data-picks hidden></ul></div>')


def choice(name: str, key: str, items: Iterable[tuple[str, str]], *, on: Iterable[str]) -> str:
    """A small group of chips with its name in front, for a control that is
    always in view. A script answers `data-<key>`."""
    chips = "".join(f'<button class="chip" type="button" data-{esc(key)}="{esc(v)}" aria-pressed="{"true" if v in on else "false"}">{esc(t)}</button>'
                    for v, t in items)
    return f'<div class="choice js" role="group" aria-label="{esc(name)}"><span>{esc(name)}</span>{chips}</div>'


def graph_box(legend: Iterable[tuple[str, str]], *, view_html: str) -> str:
    """The graph, hidden until a name is picked: the drawing with its zoom
    buttons, its legend (`(type, word)` for each kind of name) and `view_html`
    (what it shows). graph.js draws with the same tokens (`--g-<type>`) and
    writes the picked name into the margin, which stands right below the
    drawing on the phone. A CVE is a square and a technique a triangle, so the kinds
    differ without colour. The part below holds the same connections as a
    list, for the keyboard and a screen reader."""
    dots = "".join(f'<li><i class="dot dot-{esc(t)}"></i>{esc(w)}</li>' for t, w in legend)
    zoom = "".join(f'<button class="btn" type="button" data-graph-zoom="{k}" aria-label="{w}">{s}</button>'
                   for k, w, s in (("in", "Zoom in", "+"), ("out", "Zoom out", "\u2212"), ("fit", "Fit the graph to the view", "Fit")))
    return ('<section class="sec graph" data-graph-shell hidden><div class="body">'
            '<div class="stage" data-graph-stage><canvas data-graph-canvas role="img" aria-label="The graph. The same connections stand in the list below."></canvas>'
            f'<div class="zoom" role="group" aria-label="Zoom">{zoom}</div></div><p class="small" role="status" data-graph-status></p></div>'
            f'<div class="name" data-graph-panel></div><div class="body"><div class="legend"><ul>{dots}<li><i class="dash dash-stated"></i>Stated by a source</li><li><i class="dash"></i>In the same finding</li>'
            f'<li><i class="dot dot-cve ring"></i>Exploited CVE</li></ul></div>{view_html}</div></section>'
            '<section class="sec" data-graph-connections hidden><div class="name"><h2>Connections</h2><p data-graph-count></p></div>'
            '<div class="body"><ul class="names" data-graph-list></ul></div></section>')


def hunt_item(*, href: str, title: str, facts: str, detect_html: str, triage_html: str = "", more_html: str = "", data: dict[str, Any] | None = None) -> str:
    """What to look for from one finding: its title and facts, then Detect and
    Triage beside their names. The title is the link, because the text holds
    links of its own."""
    parts = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in (("Detect", detect_html), ("Triage", triage_html)) if v)
    return (f'<article class="hunt-item"{attrs(data)}><h3><a class="row-t" href="{esc(href)}">{esc(title)}</a></h3>{facts}'
            f'<dl class="look" data-region="body">{parts}</dl>{more_html}</article>')


def dossier(title_html: str, body: str, *, id: str = "", facts_html: str = "") -> str:
    """One record of the threat model (an event, a scenario, a question): its
    title, one small line, then what it says."""
    tid = f' id="{esc(id)}"' if id else ""
    return f'<article class="dossier"{tid}><h3>{title_html}</h3>{f"""<p class="small">{facts_html}</p>""" if facts_html else ""}{body}</article>'


def lines(items_html: Iterable[str], *, ordered: bool = False) -> str:
    """A plain list of sentences."""
    lis, tag = "".join(f"<li>{x}</li>" for x in items_html), "ol" if ordered else "ul"
    return f'<div class="prose"><{tag}>{lis}</{tag}></div>' if lis else ""


def ranking(table_html: str) -> str:
    """A table of the threat model: the name takes half of the width, so the
    columns of all rankings stand under each other."""
    return f'<div class="ranking">{table_html}</div>'

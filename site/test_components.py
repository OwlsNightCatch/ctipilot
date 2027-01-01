"""Tests for site/components.py, site/icons.py, the shell in site/build.py and
the rules of site/assets/css/site.css. `site/test_build.py` runs it.

    python3 site/test_components.py
"""

from __future__ import annotations

import html
import re
import struct
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent
sys.path.insert(0, str(SITE))
import branding_config  # noqa: E402
import components as c  # noqa: E402
import icons  # noqa: E402

FAILED: list[str] = []


def check(name: str, got: object, want: object = True) -> None:
    ok = got == want
    print(f"  {'ok  ' if ok else 'FAIL'} {name}" + ("" if ok else f"\n       got  {got!r}\n       want {want!r}"))
    if not ok:
        FAILED.append(name)


def text(markup: str) -> str:
    return " ".join(re.sub(r"<[^>]*>", " ", markup).split())


BAD = '<img src=x onerror="alert(1)">\' & "'
OUT = "&lt;img src=x onerror=&quot;alert(1)&quot;&gt;&#x27; &amp; &quot;"

print("== text ==")
check("esc covers an element and a quoted attribute", c.esc(BAD), OUT)
check("a date in words", [c.date_words("2026-12-26T04:30:00Z", year=False, clock=True), c.date_words("2026-12-04"), c.date_words("2026-12-04", clock=True),
                          c.date_words("soon"), c.date_words(None)], ["26 Dec 04:30", "4 Dec 2026", "4 Dec 2026", "soon", ""])
check("a time carries its exact form", c.time_tag("2026-12-26T04:30:00Z"), '<time datetime="2026-12-26T04:30:00Z">26 Dec 2026</time>')
check("a path in a title stays in one piece", c.keep_paths_whole("A flaw in /cgi-bin/luci and </b>"), 'A flaw in <span class="nb">/cgi-bin/luci</span> and &lt;/b&gt;')
check("a description ends with a whole sentence", c.cut_sentence("One whole sentence is here. " + "word " * 40, 60), "One whole sentence is here.")
check("or at a word with an ellipsis", (lambda x: (len(x) <= 60, x.endswith("word…")))(c.cut_sentence("word " * 40, 60)), (True, True))

check("so does a CVE id", c.keep_paths_whole("CVE-2026-32996 & x"), '<span class="nb">CVE-2026-32996</span> &amp; x')

print("== every component escapes the text it takes ==")
shell = c.Shell(name=BAD, strong=BAD, accent=BAD, notice_html="N", notice_link=BAD, briefs=(("live", "", BAD),), feedback_url='https://x.example/"')
for name, markup in {
    "section": c.section(BAD, "B", id=BAD, note=BAD, count=BAD, data={"data-x": BAD}),
    "page_head": c.page_head(BAD, BAD),
    "finding_head": c.finding_head(BAD, margin=[]),
    "facts_line": c.facts_line(cves=[BAD], exploited=BAD, fix=BAD, when=BAD, when_word=BAD, href=lambda x: x),
    "facts_line, kind": c.facts_line(kind=BAD),
    "feed_row": c.feed_row(href=BAD, title=BAD, facts="", summary=BAD, id=BAD, data={"data-x": BAD}, priority=BAD),
    "feed_row, change": c.feed_row(href="x", title="T", facts="", change=(BAD, BAD)),
    "facts_block": c.facts_block([(BAD, "v", BAD)]),
    "names": c.table([BAD], [], caption=BAD),
    "cell": c.cell("v", label=BAD, sort=BAD),
    "pager": c.pager((BAD, BAD), (BAD, BAD), label=BAD),
    "hand_over": c.hand_over(ticket=BAD, priority=BAD, kind=BAD, report_url=BAD),
    "closed_block": c.closed_block(BAD, "B", id=BAD, cls=BAD),
    "empty": c.empty(BAD),
    "window_control": c.window_control([(BAD, BAD)], BAD, last_run=BAD),
    "text_field": c.text_field(BAD, hint=BAD, data={"data-x": BAD}),
    "tabs": c.tabs([(BAD, BAD, BAD, 1)]),
    "filter_panel": c.filter_panel([c.Group(BAD, "tag", ((BAD, BAD),)), c.Group(BAD, "view", ((BAD, BAD),), kind="view")]),
    "bar_chart": c.bar_chart([1], first=BAD, last=BAD, scale=1, what=BAD),
    "numbers": c.numbers([(BAD, BAD)]),
    "card": c.card(BAD, ""),
    "visit_divider": c.visit_divider(BAD),
    "code_block": c.code_block(BAD, format=BAD, origin="source", license=BAD),
    "bar": c.bar(shell, pfx=""), "notice": c.notice(shell, pfx=""), "footer": c.footer(shell, pfx=""),
}.items():
    check(name, ("<img" in markup, 'onerror="' in markup), (False, False))

print("== facts line ==")
full = c.facts_line(cves=["CVE-2026-1"], kind="vulnerability", exploited=True, fix="no fix yet", tasks=3,
                    when="2026-12-26T04:30:00Z", when_word="Changed", origin="One source", href=lambda x: f"../entities/{x}/")
check("the order is CVE, exploitation, fix, tasks, then the origin and the date", text(full),
      "CVE-2026-1 Exploited No fix 3 tasks One source, Changed 26 Dec 04:30")
check("never more than four facts and one date", (len(re.findall(r"<(?:a|span)\b", full)), full.count('class="when"')), (5, 1))
check("the CVE links its page", '<a class="id" href="../entities/CVE-2026-1/">' in full)
check("exploited and no fix are red, a fix for some is amber, a fix is green",
      [re.findall(r'class="(crit|warn|ok)"', c.facts_line(exploited=e, fix=f)) for e, f in
       ((True, "no fix yet"), (False, "fix for some"), (False, "fix available"), (False, ""))], [["crit", "crit"], ["warn"], ["ok"], []])
check("several CVEs are a number, none is the kind", (text(c.facts_line(cves=["a", "b"], exploited="1 of 2 exploited")), text(c.facts_line(kind="annual-report"))),
      ("2 CVEs 1 of 2 exploited", "Annual report"))
check("what is unknown is left out", text(c.facts_line()), "")

print("== row, facts block, tasks ==")
row = c.feed_row(href="e/", title="T", facts=full, summary="S")
check("a row is title, one line, facts line", re.findall(r'class="(row-t|row-s|facts)"', row), ["row-t", "row-s", "facts"])
check("a change stands in place of the summary", text(c.feed_row(href="e/", title="T", facts="", summary="S", change=("Now exploited", "In the wild."))),
      "T Now exploited. In the wild.")
check("only a list without groups names the priority", ("label" in row or "mark" in row, 'class="label">Critical' in c.feed_row(href="", title="", facts="", priority="critical")), (False, True))
check("critical is the one label, high is amber, the others have no colour",
      [c.priority_word(p) for p in ("critical", "high", "notable")], ['<span class="label">Critical</span>', '<span class="warn">High</span>', "Notable"])
check("in front of a title the priority stands in a frame, so it is no word of the title, and only high keeps a colour",
      [c.feed_row(href="", title="T", facts="", priority=p).split(' <a class="row-a"')[0].split(">", 2)[2] for p in ("critical", "high", "notable")],
      ['<span class="label">Critical</span>', '<span class="mark warn">High</span>', '<span class="mark muted">Notable</span>'])
check("the group of a finding's tasks has the same mark", '<h3><span class="mark muted">Routine</span> <a' in c.task_group(href="e/", title="T", priority="routine", tasks_html=["x"]))
whole = "Fixed 2026-12-26, 40 % of 10,000 hosts, see CVE-2026-12345 and /etc/passwd"
parts = ['<span class="nb">2026-12-26</span>', '<span class="nb">40 %</span>', '<span class="nb">CVE-2026-12345</span>']
check("a day, a percentage and a CVE id never break, in a title, a line, a task and running text (D-254)",
      [[p in x for p in parts] for x in (c.feed_row(href="", title=whole, facts=""), c.feed_row(href="", title="T", facts="", summary=whole), c.small_row(href="", title=whole),
                                         c.small_row(href="", title="T", line=whole), c.task_box([whole]), c.task_group(href="", title=whole, priority="high", tasks_html=[]),
                                         c.prose(f"<p>{whole}</p>"))], [[True] * 3] * 7)
check("what is kept whole already is not wrapped twice, and an attribute stays as it is",
      (c.keep_whole(c.keep_whole(whole)) == c.keep_whole(whole), c.keep_whole('<a href="/daily/2026-12-26/">x</a>')), (True, '<a href="/daily/2026-12-26/">x</a>'))
reg = r"keys under \Registry\User\Software\Policies\Microsoft\CloudFiles\BlockedApps, too"
soft = r"\Registry\<wbr>User\<wbr>Software\<wbr>Policies\<wbr>Microsoft\<wbr>CloudFiles\<wbr>BlockedApps"
check("a path that no line holds breaks behind a separator, in running text, a title, a line, a task and code",
      [soft in x for x in (c.prose(f"<p>{reg}</p>"), c.prose(f"<p><code>{reg}</code></p>"), c.feed_row(href="", title=reg, facts="", summary=reg), c.small_row(href="", title="T", line=reg),
                           c.task_box([reg]), c.section("N", f"<p>{reg}</p>"), c.section("N", f"<td><code>{reg}</code></td>"))], [True] * 7)
check("a path that fits a line stays in one piece", [c.keep_whole(x) for x in (r"C:\Windows\Temp", "/cgi-bin/luci")], [r'<span class="nb">C:\Windows\Temp</span>', '<span class="nb">/cgi-bin/luci</span>'])
check("a part with a hyphen is no place for a break", '<wbr><span class="nb">to-some/</span><wbr>' in c.keep_whole("/usr/share/really/long/path/to-some/file.json"))
check("a long part breaks behind a dot or a line below, not before a file ending", c.keep_whole("/opt/org.apache.logging.log4j_core_lookup.jar"),
      "/opt/<wbr>org.<wbr>apache.<wbr>logging.<wbr>log4j_<wbr>core_<wbr>lookup.jar")
for x in (reg, f"<code>{reg}</code>", "&quot;/usr/share/really/long/path/to-some/file.json&quot; (67 %)", "org.apache.logging.log4j.core.lookup.JndiLookup", "https://example.org/a-b/c?d=1&amp;e=2"):
    y = c.keep_whole(x)
    check(f"a copy gives the text as it was, and a second call changes nothing: {x[:30]}", (re.sub(r'<wbr>|</?span[^>]*>', "", y), c.keep_whole(y), c.break_paths(y)), (x, y, y))
kept = f"<pre><code>{reg}</code></pre><textarea>{reg}</textarea><a href=\"{reg}\">x</a>"
check("a block of code, a field and an attribute take no tag", c.keep_whole(kept), kept)
check("a long word without a separator is left alone, and fast", (c.keep_whole("x" * 50_000) == "x" * 50_000, len(c.keep_whole("a/" * 20_000)) > 40_000), (True, True))
block = c.facts_block([(f"n{i}", "v" * (30 if i == 1 else 3)) for i in range(9)])
check("a facts block has six at most, a long value is wide", (block.count("<dt>"), block.count('class="wide"')), (6, 1))
check("a value that half a phone does not hold takes the whole width (S-024)", 'class="wide"' in c.facts_block([("Needs", "No login, no user action")]), True)
check("no task, no box", (c.task_box([]), c.task_box(["a", "b"]).count("<li>")), ("", 2))

print("== the parts of a finding ==")
r = c.record("2026-12-26T04:30:00Z", "Update", BAD, body_html="<p>B</p>", id="update-1", href="#x")
check("a record says when, what kind and what changed, and holds its text",
      ("<img" in r, 'id="update-1"' in r, "26 Dec 2026" in text(r), "Update" in text(r), "<p>B</p>" in r), (False, True, True, True, True))
check("a quote names its source under the words", (lambda q: (q.count("<blockquote"), text(q).index("Words") < text(q).index("Source")))(c.quotes([(["Words"], "Source")])), (1, True))
check("names are a list, a numbered one where the text cites numbers", ["<ol" in c.names([("a/", "A", "n")], ordered=o) for o in (False, True)], [False, True])
check("pairs name each value", text(c.pairs([("Fixed in", "v")])), "Fixed in v")
check("a name beside an id keeps its second line under itself (S-023)", '</a> <div><span>A</span> <span class="muted">n</span></div>' in c.names([('<a class="id" href="#T1">T1</a>', "A", "n")]), True)
check("a small row says in bold what kind of change it tells (S-051)", '<b>Correction.</b> L' in c.small_row(href="e/", title="T", label="Correction", line="L"), True)
check("on paper a page names the site and its address (S-006)", [html.unescape(x) for x in re.findall(r'class="paper">([^<]*)<', c.notice(shell, pfx="", address="https://x.example/p/"))], [f"{shell.name}, https://x.example/p/"])
check("a chart writes the value of its top line, not only to a screen reader (S-037)", re.findall(r"<text[^>]*>([^<]*)</text>", c.bar_chart([1, 7], first="W1", last="W2", scale=20, what="F")), ["20", "W1", "W2"])
check("a small row is a link and one line", (lambda x: (x.count("<a "), "<img" in x))(c.small_row(href="e/", title=BAD, line=BAD, when=BAD)), (1, False))
g = c.task_group(href="e/", title=BAD, priority="high", tasks_html=["one", "two"])
check("a group of tasks names its finding and priority", ("<img" in g, g.count("<li"), "High" in text(g)), (False, 2, True))
check("a cell takes several small lines", c.cell("v", sub_html=["a", "", "b"]).count('class="sub"'), 2)

print("== detection code ==")
rule = "title: A rule\ndetection:\n  sel:\n    - Image|endswith: '\\cmd.exe'\n  condition: sel"
block = c.code_block(rule, format="sigma", origin="derived")
check("code stands as it was written, line for line, in a block that scrolls", (html.unescape(re.search(r"<pre><code>(.*?)</code></pre>", block, re.S).group(1)), block.count("<pre>")), (rule, 1))
check("one small line stands with every block: the format, the origin and how far the code was checked",
      [text(c.code_block("x", format=f, origin=o, license=li))[2:] for f, o, li in (("sigma", "derived", ""), ("sigma", "source", "CC-BY-4.0"), ("commands", "derived", ""), ("commands", "source", "MIT"))],
      ["Sigma rule, written from the cited source: structure checked, not tested on live data.",
       "Sigma rule, taken from the cited source under the license CC-BY-4.0: structure checked, not tested on live data.",
       "Commands of a manual check, written from the cited source: not checked, not tested.",
       "Commands of a manual check, taken from the cited source under the license MIT: not checked, not tested."])
check("the line alone is plain text from one function, and the block shows exactly that line, escaped",
      [(c.code_line(format=f, origin=o, license=li), f"<figcaption class=\"small\">{c.esc(c.code_line(format=f, origin=o, license=li))}</figcaption>" in c.code_block("x", format=f, origin=o, license=li))
       for f, o, li in (("sigma", "derived", ""), ("own<query>", "source", "A&B"))],
      [("Sigma rule, written from the cited source: structure checked, not tested on live data.", True),
       ("own<query>, taken from the cited source under the license A&B: not checked, not tested.", True)])
check("the words of the test status are fixed", (c.CODE_CHECKED, c.CODE_UNCHECKED), ("structure checked, not tested on live data", "not checked, not tested"))
check("only a format whose structure the gate reads is called checked: a format of an organization's own goes by its name and is not",
      text(c.code_block("x", format="own-query", origin="derived"))[2:], "own-query, written from the cited source: not checked, not tested.")
check("the line is a caption of the block, and running text puts no tag into the code",
      (block.startswith('<figure class="code"><pre><code>'), block.endswith("</figcaption></figure>"), c.prose(f"<ul><li>x{block}</li></ul>").count(block)), (True, True, 1))
check("it carries no style and no script of its own", (" style=" in block, "<script" in block), (False, False))

print("== table, controls, blocks ==")
t = c.table(["A", "B"], [[c.cell("1"), c.cell("2", label="B", cls="ok")]], caption="Cap", row_data=[{"data-k": "v"}])
check("a table keeps its roles when the phone stacks it",
      [t.count(f'role="{r}"') for r in ("table", "row", "columnheader", "cell", "rowgroup")], [1, 2, 2, 2, 2])
check("it has a caption and column heads", ('<caption class="sr">Cap</caption>' in t, t.count('scope="col"')), (True, 2))
h = c.hand_over(ticket="line", priority="high", kind="threat", report_url="https://x.example/")
check("the buttons under a finding, in their order", text(h.split("</div>")[0]), "Copy for ticket Copy link Report a problem")
check("the ticket text has a name and the status is announced", ('aria-label="Text for a ticket"' in h, 'role="status"' in h), (True, True))
check("a button that needs a script is marked", h.count('class="btn js"'), 2)
f = c.filter_panel([c.Group("Priority", "priority", (("high", "High"),)), c.Group("Order", "order", (("priority", "By priority"), ("run", "By run")), kind="view", pressed="priority"),
                    c.Group("Region", "region", ())])
check("the filter is closed, an empty group is left out", ("<details class=\"filter js\" data-filter><summary>" in f, f.count("<fieldset")), (True, 2))
check("a choice of one says which is on", re.findall(r'data-order="(\w+)" aria-pressed="(\w+)"', f), [("priority", "true"), ("run", "false")])
check("a table's filter stands open and folds on a small screen", "data-filter open data-fold" in c.filter_panel([], open=True))
check("a text field has its name around it", text(c.text_field("Find a CVE", hint="CVE-2026")), "Find a CVE")
check("a chart says its values", "Findings, w1 to w3, per week: 1, 0, 4" in c.bar_chart([1, 0, 4], first="w1", last="w3", scale=4, what="Findings"))
check("without values there is no chart", c.bar_chart([], first="", last="", scale=0, what=""), "")

print("== shell ==")
import build  # noqa: E402
site = build._shell(pfx="../", cachebust="t")
site.repo, site.stars = "owner/name", 1234
b = c.bar(site, pfx="../", active="hunt")
check("the bar holds three briefs, five references, and six pages under More",
      (len(re.findall("<a", b.split('class="menu"')[0])) - 1, len(re.findall("<a", b.split('class="menu"')[1].split('class="more-list"')[0])), len(re.findall("<a", b.split('class="more-list"')[1].split("</div>")[0]))), (3, 5, 7))
check("the page the reader is on is marked once", re.findall(r'<a href="([^"]*)" aria-current="page"', b), ["../hunt/"])
check("menu and More open without a script", (b.count("popovertarget="), b.count(" popover")), (2, 2 + 2))
check("More is marked when its page is open", 'popovertarget="more" aria-current="true"' in c.bar(site, pfx="", active="trends"))
check("the star says how many and that the code is open", ("<b>1 234</b>" in b, 'aria-label="Open source on GitHub, 1234 stars"' in b, b.count("Open source on GitHub</a>")), (True, True, 1))
site.stars = None
check("without a count the link stands alone", ("<b></b>" in c.bar(site, pfx=""), 'aria-label="Open source on GitHub"' in c.bar(site, pfx="")), (True, True))
site.repo = ""
check("without a repository there is no star and no link", "github.com" in c.bar(site, pfx="") + c.footer(c.Shell(**{**site.__dict__, "feedback_url": ""}), pfx=""), False)
page = build.base_template(title="T", description="D", body=c.section("S", "x"), canonical="https://x.example/", site_url="https://x.example/",
                           cachebust="t", home_relative_prefix="../")
check("a page loads the one stylesheet", (re.findall(r'<link rel="stylesheet" href="[^"]*/(\w+)\.css', page)[0], [p.name for p in (SITE / "assets" / "css").iterdir()]), ("site", ["site.css"]))
check("one main, one notice that has no button, one footer", [(p.count("<main"), p.count('class="notice"'), "<button" in p.split('class="notice"')[1].split("</p>")[0], p.count("<footer")) for p in (page,)],
      [(1, 1, False, 1)])
policy = re.search(r'Content-Security-Policy" content="([^"]*)"', page).group(1)
check("a page allows no inline style and no call to GitHub", ("unsafe" in policy, "github" in policy), (False, False))
check("and carries none", (" style=" in page, "<style" in page, re.findall(r"<script(?![^>]*\bsrc=)", page)), (False, False, []))
check("no page asks GitHub from the reader's browser", ["api.github.com" in (SITE / "assets" / "js" / n).read_text(encoding="utf-8") for n in ("app.js", "theme.js", "brief.js")] + ["api.github.com" in page], [False] * 4)
shell_bytes = [len(p.split("<title>")[0]) + len(p.split("</title>")[1]) for p in (page,)]
check("the frame of a page stays under 8,000 bytes", shell_bytes[0] < 8000)

print("== icons ==")
files = icons.files("#e85d75", "#0e1116", name="N", theme="#13171d")
check("the files", sorted(files), ["apple-touch-icon.png", "favicon.ico", "icon-192.png", "icon-512.png", "icon.svg", "site.webmanifest"])
check("a picture is a PNG of its size", [struct.unpack(">II", files[n][16:24])[0] for n in ("apple-touch-icon.png", "icon-192.png", "icon-512.png")], [180, 192, 512])
check("the .ico holds three sizes", struct.unpack("<HHH", files["favicon.ico"][:6]), (0, 1, 3))
check("the page links those that exist", all(f'href="../{n}"' in page for n in ("favicon.ico", "icon.svg", "apple-touch-icon.png", "site.webmanifest")))
letters = branding_config.favicon_text_svg({"logo": {"favicon_text": 'A<"b>cde', "favicon_bg": '#fff"', "favicon_fg": "#000"}})
check("letters of a fork are drawn and escaped", (">Abcd</text>" in letters, '#fff&quot;' in letters), (True, True))

print("== site.css: tokens in :root, one class a component, nothing deep, nothing important ==")
css = re.sub(r"/\*.*?\*/", "", (SITE / "assets" / "css" / "site.css").read_text(encoding="utf-8"), flags=re.S)
rules: list[tuple[str, str]] = []
depth_name: list[str] = []
buf = ""
for ch in css:
    if ch == "{":
        depth_name.append(buf.strip()); buf = ""
    elif ch == "}":
        name = depth_name.pop()
        if not name.startswith("@"):
            rules.append((" ".join(name.split()), buf.strip()))
        buf = ""
    else:
        buf += ch
plain = [(s, d) for s, d in rules if not s.startswith(":root")]
check("the file parses", (len(rules) > 150, depth_name), (True, []))
check("no colour outside :root (the shade behind a dialog excepted)",
      [s for s, d in plain if re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsl", re.sub(r"url\([^)]*\)", "", d)) and "::backdrop" not in s], [])
check("no size in pixels outside :root", [(s, d) for s, d in plain if re.search(r"\d(?:px|pt)\b", re.sub(r"url\(.*?\"\)", "", d))], [])
check("a font size is a token", [d for s, d in plain for d in re.findall(r"font-size:\s*([^;]+)", d) if not d.startswith("var(--t-")], [])
check("two weights", sorted({w for _, d in rules for w in re.findall(r"font(?:-weight)?:\s*(\d{3})\b", d)}), ["400", "600"])


def ratio(one: str, two: str) -> float:
    """WCAG contrast of two colours written as #rrggbb."""
    def light(colour: str) -> float:
        parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        return sum(w * (v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4) for w, v in zip((.2126, .7152, .0722), parts))
    hi, lo = sorted((light(one), light(two)), reverse=True)
    return (hi + .05) / (lo + .05)


themes = [dict(re.findall(r"(--[\w-]+):\s*(#[0-9a-f]{6})", d)) for s, d in rules if s.startswith(":root") and "--bg:" in d]
check("both light blocks say the same", (len(themes), themes[1] == themes[2]), (3, True))
check("every text colour has 4.5 to 1 on both grounds, in both themes",
      [(n, g, round(ratio(t[n], t[g]), 2)) for t in themes for n in ("--text", "--text-muted", "--accent", "--crit", "--warn", "--ok") for g in ("--bg", "--bg-elev") if ratio(t[n], t[g]) < 4.5], [])
check("words on the red label and on a selection too",
      [n for t in themes for n, one, two in (("label", t["--bg"], t["--crit"]), ("selection", t["--text"], t["--selection"])) if ratio(one, two) < 4.5], [])
check("nothing is marked important", "!important" in css, False)


def levels(sel: str) -> int:
    sel = re.sub(r"\([^()]*\)|\[[^\]]*\]", "", re.sub(r"\([^()]*\)", "", sel))
    sel = re.sub(r"\s*[+~]\s*[^\s>+~]+", "", sel.strip())  # a sibling is no level
    return len([x for x in re.split(r"\s*>\s*|\s+", sel) if x])


check("no selector is deeper than two levels", [s for s, _ in plain for s in s.split(",") if levels(s) > 2], [])
known = set(re.findall(r"\.([a-z][\w-]*)", " ".join(s for s, _ in rules)))
written = set()
for m in re.findall(r'class="([^"{}]*)', (SITE / "components.py").read_text(encoding="utf-8")):
    written |= set(m.split())
check("every class the components write has a rule", sorted(x for x in written - known if not x.endswith("-")), [])
check("names in columns: a link, its number, nothing for nothing",
      (c.name_columns([('<a href="x/">DACH &amp; more</a>', "<2")]), c.name_columns([])),
      ('<ul class="names cols"><li><a href="x/">DACH &amp; more</a> <span class="muted num">&lt;2</span></li></ul>', ""))


# === vulnerabilities, entities, sources ===
print("== select field and filter box ==")
check("a select has its name above it, its values escaped and the chosen one marked", c.select_field("CVSS", "score", [("", "Any"), ("9", "9 & <up>")], selected="9"),
      '<label class="field">CVSS<select name="score"><option value="">Any</option><option value="9" selected>9 &amp; &lt;up&gt;</option></select></label>')
check("a filter box is closed by default, needs a script and has a place for the count", c.filter_box("<p>x</p>"),
      '<details class="filter js"><summary>Filter <span data-filter-on hidden></span></summary><div class="groups"><p>x</p></div></details>')
check("open beside a table, where app.js closes it on a small screen", c.filter_box("", open=True).startswith('<details class="filter js" open data-fold>'))


print("== documents, steps, the chart of the runs ==")
_head = c.document_head("T <i>", "L <i>", margin=["<b>Kind</b>", ""], body="<p>B</p>")
check("the head of a document escapes its title and its line, and drops an empty line of the margin",
      ("<i>" in _head, "T &lt;i&gt;</h1>" in _head, _head.count("<p>")), (False, True, 2))
check("a document without text is nothing", (c.document(""), c.document("<p>x</p>")), ("", '<div class="prose doc"><p>x</p></div>'))
check("steps are an ordered list with an escaped name", c.steps([("A <i>", "b <a href='x'>c</a>")]), "<ol class=\"steps\"><li><b>A &lt;i&gt;</b> b <a href='x'>c</a></li></ol>")
_chart = c.run_chart([1, 99, 2], first="1 Jan", last="3 Jan", what="Cost <i>", top=4, top_label="$4", words=["$1", "$99", "$2"])
check("the chart of the runs has its two ends, its scale and every value in words (D-040)",
      [w for w in ("1 Jan", "3 Jan", ">$4<", "Cost &lt;i&gt;, 1 Jan to 3 Jan: $1, $99, $2") if w not in _chart], [])
check("and a value above the scale does not flatten the others", re.findall(r' height="([\d.]+)"', _chart), ["25.0", "100.0", "50.0"])
check("code in a text has no space around it, and a link in a document keeps its line (D-233, D-241, D-274)",
      [x for x, d in plain if re.search(r"(^|[ ,])(code|\.doc a|\.prose a)$", x) and re.search(r"padding|text-decoration:\s*none", d)], [])
check("without a value there is no chart", c.run_chart([], first="", last="", what="", top=1, top_label="", words=[]), "")


print("== ATT&CK, graph, hunt, threat model, trends ==")
check("a CVE, a day and a percentage stay whole, tags stay as they are",
      c.keep_whole('<a href="/x/2026-12-10/">On 2026-12-10</a>, CVE-2026-131524 (67 %)'),
      '<a href="/x/2026-12-10/">On <span class="nb">2026-12-10</span></a>, <span class="nb">CVE-2026-131524</span> (<span class="nb">67 %</span>)')
check("the steps of the matrix", ([c.heat(n) for n in (0, 1, 2, 7, 8, 31, 32, 127, 128, 900)], c.heat_words()),
      ([0, 1, 2, 2, 3, 3, 4, 4, 5, 5], ["1", "2 to 7", "8 to 31", "32 to 127", "128 and more"]))
cell_html = c.matrix_cell("T1190", "Exploit <x>", 9, total=40, subs=["T1190.001"])
check("a cell says its number, links its block and escapes the name",
      [w for w in ('href="#T1190"', "heat-3", 'data-n="9"', 'data-all="40"', "<span data-hits>9</span>", "Exploit &lt;x&gt;") if w not in cell_html], [])
check("a cell without a recent finding waits", " hidden>" in c.matrix_cell("T1", "x", 0, total=3), True)
hunt = c.hunt_item(href="/e/", title="A & B", facts="", detect_html="<p>look</p>")
check("a hunt row has no Triage without one", ("<dt>Detect</dt><dd><p>look</p></dd>" in hunt, "Triage" in hunt, "A &amp; B" in hunt), (True, False, True))
check("and calls it Triage", "<dt>Triage</dt>" in c.hunt_item(href="/e/", title="x", facts="", detect_html="a", triage_html="b"), True)
check("a chip of a choice says whether it is on",
      re.findall(r'data-span="(\w+)" aria-pressed="(\w+)"', c.choice("Count", "span", (("n", "30 days"), ("all", "All")), on=("n",))), [("n", "true"), ("all", "false")])
pick_html = c.picker("Find a name", id="q", hint="x", picked="Picked")
check("the field that finds names is a labelled combobox",
      [w for w in ('for="q"', 'role="combobox"', 'aria-controls="q-list"', 'id="q-list" role="listbox"') if w not in pick_html], [])
graph_html = c.graph_box([("actor", "Actor"), ("cve", "CVE")], view_html="")
check("the graph waits for a pick and has its facts as a list",
      (graph_html.count(" hidden>"), "data-graph-list" in graph_html, 'data-graph-zoom="fit"' in graph_html), (2, True, True))
GRAPH_TYPES = ("actor", "campaign", "malware", "tool", "incident", "product", "report", "trend", "policy", "cve", "technique")
check("every step and every kind of name has its rule", [x for x in [*(f"heat-{i}" for i in range(1, 6)), *(f"dot-{t}" for t in GRAPH_TYPES)] if x not in known], [])
mine = [dict(re.findall(r"(--g-\w+):\s*(#[0-9a-f]{6})", d)) for s, d in rules if s.startswith(":root") and "--g-actor" in d]
check("the graph has a colour for each kind, both light blocks the same", ([sorted(m) == sorted(f"--g-{t}" for t in GRAPH_TYPES) for m in mine], mine[1] == mine[2]), ([True] * 3, True))
check("each stands 3 to 1 on the ground", [(n, round(ratio(c, t["--bg"]), 2)) for m, t in zip(mine, themes) for n, c in m.items() if ratio(c, t["--bg"]) < 3], [])
shares = [int(x) for x in re.findall(r"--heat-\d: color-mix\(in srgb, var\(--text\) (\d+)%", css)]


def mix(one: str, two: str, share: int) -> str:
    return "#" + "".join(f"{round((int(one[i:i + 2], 16) * share + int(two[i:i + 2], 16) * (100 - share)) / 100):02x}" for i in (1, 3, 5))


check("the words of a cell have 4.5 to 1 on every step, in both themes",
      (len(shares), [(i, round(ratio(t["--text"] if i < 4 else t["--bg"], mix(t["--text"], t["--bg"], x)), 2))
                     for t in themes for i, x in enumerate(shares, 1) if ratio(t["--text"] if i < 4 else t["--bg"], mix(t["--text"], t["--bg"], x)) < 4.5]), (5, []))
check("two steps beside each other differ", [i for t in themes for i, (a, b) in enumerate(zip([0, *shares], shares), 1)
                                             if ratio(mix(t["--text"], t["--bg"], a), mix(t["--text"], t["--bg"], b)) < 1.2], [])

print(f"\n{len(FAILED)} failure(s)" if FAILED else "\nAll component tests passed.")
sys.exit(1 if FAILED else 0)

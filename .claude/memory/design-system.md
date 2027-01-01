---
name: design-system
description: The contract of the site's pages, components, tokens and rules, what a page may not do, and the traps any site/build.py or CSS change must respect
type: reference
---

# Design system

Finished 2026-12-27 (D16). Every page of the site is built from it. Code: `site/components.py` (markup), `site/assets/css/site.css` (look, the only stylesheet), `site/icons.py`. Checked by `site/test_components.py`, `site/test_build.py`, `site/page_audit.js` and `site/browser_check.js`. How a page is put together: `site/README.md` § A page is built from components.

**In one line:** a quiet document in one column, with a margin that names each part. Colour, weight and boxes are kept for what a responder must see first.

## Tokens (`:root` of site.css and nowhere else)

- Type: `--t-small` 14, `--t-text` 16, `--t-lead` 18, `--t-title` 22, `--t-page` 28, and `--t-chart` 13 inside a chart only. Weights 400 and 600.
- Space: `--s1` to `--s7` = 4, 8, 12, 16, 24, 32, 48.
- Colour: the names of `config/branding.yaml` `theme:`. A fork's values win. Every text colour has 4.5 to 1 on `--bg` and `--bg-elev` in both themes, calculated in the test.
- Red (`--crit`) is Critical, Exploited, No fix. Amber (`--warn`) is High and a fix for some. Green (`--ok`) is a fix that is available. `--accent` is the mark only. Links are text colour with an underline. Other levels are words.
- Two more sets, each for one job: `--heat-1` to `--heat-5` (one tint of the text colour, the count stands in the cell) and `--g-*` (the kind of a name in the graph, 3 to 1, a CVE is also a square and a technique a triangle).
- Mono is for ids a reader copies (CVE, technique, command). Not for dates, labels or buttons.
- Breakpoints 720 and 1040. From 1040 the margin column (224 px) names the section, below it the name stands above.

## Components

| Need | Function |
|---|---|
| Head of a page, a finding, a document | `page_head(title, line)`, `finding_head(title, margin=[...])`, `document_head` with `document` |
| A part of a page, its name in the margin | `section(name, body, note=, count=)` |
| Rows under a priority | `priority_section(priority, rows)`, `priority_word` |
| Priority in front of a title, in a mixed list | `priority_mark`: a frame, critical keeps the filled label |
| One finding in a list | `feed_row` with `facts_line` (CVE, exploited, fix, tasks, then the date: four facts at most, one date) |
| One small thing in a closed list | `small_row`, with `label` for the kind of change |
| Facts of one thing, six at most | `facts_block` |
| Work to do now, the only filled box | `task_box`, `task_group` |
| Running text, a line of it kept in one piece | `prose`, `keep_whole` (dates, CVE ids, percentages, paths of up to 24 characters). A longer path gets a `<wbr>` behind each separator, in `section` and `document` for every page (`break_paths`), never in a feed or a data field |
| Names with one muted word | `names`, numbered with `ordered=True`. Beside an id the name and its word share a box, so a second line starts under the name. Short names with one number each: `name_columns` |
| Name and value in two columns, numbered steps, plain lines | `pairs`, `steps`, `lines` |
| A table | `table`, `cell`. On the phone each row is a block and `label` names the value. A ranking: `ranking(table)` |
| Words of a source, one changelog record | `quotes`, `record` |
| Detection code under its item | `code_block(code, format=, origin=, license=)`: the code as written, and one small line with its format, its origin and how far it was checked. The line is never left out, and the words of the test status are fixed (`CODE_CHECKED`, `CODE_UNCHECKED`). The card of an entry and a changelog block get it through `render_markdown(code_lines=True)`, so no place shows a block without it |
| Anything a reader needs second | `closed_block` |
| Older and newer | `pager`. More rows of a list: a `button` that a script fills |
| Buttons | `button`, `link_button`, `hand_over` (copy for ticket, copy link, report) |
| Filter, tabs, window | `filter_panel(groups)` with `Group`, `filter_box`, `text_field`, `select_field`, `choice`, `tabs`, `window_control`, `controls` |
| A field that finds names | `picker` with `pick.js` |
| Nothing to show | `empty(text)`: say what it means and where to go |
| Chart, its numbers, two side by side | `bar_chart` or `run_chart` with `numbers`, in `card` and `cards`. A chart has two ends, the value of its top line in view, and its values in words |
| ATT&CK, graph, hunt, threat model | `matrix`, `matrix_cell`, `heat_legend`, `graph_box`, `hunt_item`, `dossier` |
| Frame | `bar`, `notice`, `footer`, called by `base_template` only. On the phone the name of the site always shows, the mark gives way first. On paper `notice` stays and adds the name and the address (`.paper`) |

Text goes in raw and is escaped by the component. A parameter that ends in `_html`, and the values of `names`, `pairs`, `facts_block`, `quotes`, `task_box` and `prose`, are HTML: the caller escapes them.

## Rules

1. One job per page, said in one line under the title. How it works goes into a `closed_block` at the end or behind a link.
2. What to do comes first, then the facts, then the text. At every width.
3. Nothing a responder needs is removed. It moves one level down.
4. One class is one component. No selector deeper than two levels, nothing marked important, no colour and no pixel size outside `:root`.
5. No inline style and no inline script: the policy of every page forbids both. A width that comes from data is SVG geometry or a class.
6. Every control that needs a script has the class `js` and does not show without one. Menus and folds work without a script (`popover`, `details`).
7. A target is 44 px on the phone, 40 px from 720 px. Links in a sentence, citation numbers and links of the record are the exception. A link of a list, a table or a facts line is a target.
8. Nothing is wider than the page. A wide table scrolls in `.scroll` or stacks. Text of a run record goes through `_soft`.
9. A long list opens with its first rows. A block that folds on the phone only carries `data-fold`: the build writes `open`, `app.js` closes it.
10. A list that a drawing shows is there as text too.
11. A list of findings goes by news: `entry_news_at`, the day of the finding or of its last `update`. A correction or an improvement moves nothing and never reads as "changed". Only the page of Changes and the data files go by every record.
12. A number carries its name, and one thing is counted one way: `day_window` for a day (its brief and the archive), `run_words` for the time of a run, a sub-technique into its main technique.
13. No page states a schedule. What a rule or a drop means stands in words of the site, words of an agent stand one level down and say whose they are.
14. When a rule breaks once, a check goes into `page_audit.js` or `test_components.py`.

## A page may not

- carry its own rule or class for one place, or a second stylesheet.
- send a reader on. The site has no redirect (operator, D31). The build fails on one (`redirects`) and warns of a link to something it did not write (`dead_links`).
- link a CVE or a name by hand: `_entity_url(key, prefix=)` knows which has a page. One without leads to `/vulnerabilities/?q=<id>` or to its line on `/entities/`.
- decide for itself whether a search result may show it: `for_search` does, for the head and the sitemap.
- repeat the AI notice, or use a card around a row or a finding.
- print a code of the data (`patch-available`, `rce`), a tag as it is stored (`_facet_name` has the names) or pipeline words outside the pages about runs.
- show two dates in one row.
- offer something that needs an account, or remember more than the last visit, done tasks and the display.
- count anything beyond the seven events of `track.js`, or send words a reader typed. A new place for links gets a `data-region` from its closed list.

## What stays from before

- **One heading outline per page:** one `<h1>`, no skipped level. `render_markdown(..., heading_base=N)` levels embedded text.
- **Ids are unique and every `#anchor` resolves.** `#update-<at>` stands on the entry page only. `app.js` opens every closed block around the target of a hash.
- **Contrast is never lowered with `opacity`.** Use `--text-muted`.
- **`theme.js` loads without `defer`**, so theme, font and density stand before the first paint.
- **The bar is sticky:** `html, body` take `overflow-x: clip`, never `hidden`, and anchors clear it with `scroll-padding-top`.
- **Trends:** the running week is partial and never compared or drawn.
- **Classification words come from the config** (`_load_classification_scheme()`). `_chrome_text()` cleans config strings, see [[ui-writing-style]].
- **Common-word entity names** are handled by `ambiguous_labels` in the registry, not by a heuristic in build.py.
- **/attack/ compare mode** and its Navigator export read the same `passingTechniques()`, so the layer is what is shown. **/graph/** keeps zoom buttons, pinch and `touch-action: pan-y` until the canvas is tapped.
- **A run record that names an unknown source id** renders plain text (`_source_ref`), never a dead link.

## Traps

- What a closed `<details>` holds still reports a size. Ask `checkVisibility()` before you measure.
- `brief.js` writes the same rows as `components.py`. A change of `feed_row`, `priority_mark` or `task_group` is made in both, and a test compares them.
- Entry text may carry a table with an inline `text-align`. `_cite` strips it, the policy would drop it with an error in the console.
- A CVE id inside a row is wrapped in `<span class="nb">`: a test that looks for a whole sentence strips tags first.
- `browser_check.js` runs the audit on one address of each kind (`kinds`). A new kind of page adds one there.

**Why:** the site had 215 KB of rules that overrode each other, 12 to 18 text styles on a page, and defects that came from rules added at the end. See [[customization-framework]] for what a fork may change.

**How to apply:** build a page from the functions. When one is missing, add it to `components.py` with a docstring, a test and one class in `site.css`, and put it in the table above.

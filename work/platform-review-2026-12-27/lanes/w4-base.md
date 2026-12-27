# Lane w4-base: stylesheet, components, shell, live page, entry page

Written for the page lanes and for a successor. State at the top, the contract is `.claude/memory/design-system.md`.

## State

| Step | State |
|---|---|
| 1. `site.css`, `components.py`, `icons.py`, `test_components.py` | done, green |
| 2. Shell on every page (`base_template(rebuilt=...)`), icons as files, star count by the build, dialogs by script, old shell rules out of `styles.css` | done, green |
| 3. Watch list removed (D25) | done |
| 4. Live page and `brief.js`, leads block | done, green, looked at in the pane |
| 5. Entry page | done, green, looked at and measured at five widths, dark and light |
| 6. `browser_check.js`, `page_audit.js`, docs, `design-system.md`, `site/README.md` | done. `browser_check.js` itself never ran here (no browser in the sandbox) |
| 7. Skills, defect rows, kinds table | done |

Baseline before the lane: 402.3 MiB in 20,252 files, frame of a page 15,172 bytes (head 5,254, bar 9,080, foot 837).

After the lane: 342.2 MiB in 20,258 files, frame of a page 7,187 bytes (head 4,613, bar 1,938, foot 636). The star count adds a few bytes where the build reaches GitHub.

## How to move a kind of page

1. Write its body with the functions of `site/components.py` and call `base_template(..., rebuilt=True)`.
2. Add one address of the kind to the list `rebuilt` in `site/browser_check.js`. It is then measured at 360, 390, 720, 1040 and 1440 px.
3. A page that the script changes (`brief.js`, `vulns.js`) writes the same markup in both places.
4. Delete the rules of `styles.css` that no page uses any more. The last kind deletes the file, `shell_css()` and the marks `shell:begin` and `shell:end`.
5. Close the rows in `site-defects.md`.

## Every kind of page

Numbers are those of `inventory.md` § 1. "Missing" is what `components.py` does not have yet.

| # | Kind | State | Uses | Missing |
|---|---|---|---|---|
| 1 | Live `/` | **rebuilt** | all in `components.py` | nothing |
| 2 | Day `/daily/<date>/` | open | `page_head`, `tabs`, `filter_panel`, `priority_section`, `feed_row`, `task_group`, `closed_block` (corrections, run notes), `pager` | nothing. Take the row builder of the live page (`render_feed_row` and the leads block) |
| 3 | Archive `/daily/` | open | `page_head`, `section` per month, `small_row`, `show_more` | nothing |
| 4 | Changes `/changes/` | open | `page_head`, `section` per day, `record`, `show_more`, `closed_block` | a line that names the finding in front of a record. `small_row` does it |
| 5 | Finding | **rebuilt** | all in `components.py` | nothing |
| 6 | Vulnerabilities | open | `page_head`, `text_field`, `filter_panel(open=True)`, `table`, `cell`, `show_more`, `closed_block` (rules, sources) | `vulns.js` builds rows itself: let it write the markup of `table` and `cell`. |
| 7 | CVE with a finding | open | `finding_head`, `facts_block`, `task_box`, `table`, `feed_row`, `pairs` | nothing. `entry_facts`, `render_cve_table` of the finding page fit |
| 8 | CVE only named | open, redirect | none | the redirect to `/vulnerabilities/?q=<id>` |
| 9 | Dropped CVE | open | `finding_head`, `facts_block`, `prose`, `pairs` | nothing |
| 10 | Entity with a finding | open | `page_head`, `facts_block`, `feed_row`, `names`, `show_more`, `closed_block` | nothing. `side_html` of `page_head` is empty now that Watch is gone |
| 11 | Entity without a finding | open, goes into 13 | `small_row` | nothing |
| 12 | Merged entity | open, redirect | none | nothing |
| 13 | Entity list | open | `page_head`, `text_field`, `filter_panel(open=True)`, `table`, `show_more` | nothing |
| 14 | ATT&CK | open | `page_head`, `closed_block`, `table`, `names` | the matrix itself: a component with its own class and a scale of tints as tokens |
| 15 | Graph | open | `page_head`, `text_field`, `button`, `closed_block` | the canvas box and its legend. The colours of the types are tokens of `styles.css` (`--g-*`) and must move |
| 16 | Threat model | open | `page_head`, `section`, `table`, `names`, `closed_block` | nothing seen. The levels are words, not colours |
| 17 | Hunt | open | `page_head`, `priority_section`, `prose`, `names`, `closed_block`, `show_more` | a row that holds Detect and Triage of one finding. Call the section "Triage" (D-145) and resolve "ibid." with `reader_view.cite_numbers` (D-151) |
| 18 | Trends | open | `page_head`, `cards`, `card`, `bar_chart`, `numbers`, `closed_block` | nothing |
| 19 | Topics | open | `page_head`, `section`, `names` | nothing. Regions and sectors stand here too |
| 20 | One topic | open | `page_head`, `feed_row`, `show_more` | nothing |
| 21 | Regions | open, goes into 19 | none | the redirect |
| 22 | One region | open | as 20 | nothing |
| 23 | Sectors | open, goes into 19 | none | the redirect |
| 24 | One sector | open | as 20 | nothing |
| 25 | Sources | open | `page_head`, `text_field`, `filter_panel(open=True)`, `table`, `show_more` | nothing |
| 26 | One source | open | `page_head`, `facts_block`, `small_row`, `pairs` | nothing |
| 27 | Operations | open | `page_head`, `cards`, `bar_chart`, `numbers`, `table`, `closed_block` | the map of runs by day, if it stays |
| 28 | One run | open | `page_head`, `facts_block`, `small_row`, `table`, `prose`, `pager` | nothing |
| 29 | Feeds | open | `page_head`, `section`, `table`, `link_button`, `closed_block` | a copy button for one address: `button` with `data-copy` |
| 30 | STIX | open, goes into 29 | none | the redirect to `/feeds/#stix` (closes D-070 and D-082) |
| 31 | About | open | `page_head`, `prose`, `names`, `closed_block` | nothing. The first paragraphs are `build.what_this_is()`, the same as on the live page |
| 32 | Documentation | open, goes into 31 | none | the redirect |
| 33 | One document | open | `page_head`, `prose`, `closed_block` (contents) | `prose` has no rule yet for a diagram and a deep list. Check a long table in `.scroll` |
| 34 | Decision records, list | open | `page_head`, `table` | nothing |
| 35 | One decision record | open | as 33 | nothing |
| 36 | Measurements, list | open, goes into 31 | none | the redirect |
| 37 | One measurement | open | as 33 | nothing |
| 38 | Prompts | open | as 33 | nothing |
| 39 | Prompt changelog | open | as 33, `show_more` to the repository | nothing |
| 40 | Not found | open | `page_head`, `names`, `button` (search) | nothing |

## Measured

`page_audit.js` ran in the browser pane over the live page (24 hours and 7 days, Findings and Tasks) and 5 findings at the five widths, closed and with all blocks open, and over 45 more findings at 360 and 1040 px with all blocks open. Nothing was found after the last fix. The same script finds the known faults on the old `/hunt/` page, so it does see them.

The dead rules went out of `styles.css` (187 to 161 KB). 23 kinds of old pages were compared element by element with the stylesheet before, at 390 and 1440 px: no difference.

## Outside `site/`

- `tools/fork_sync.py` sets `("site", "footer_tagline"): ""` for a new instance. It should set `("site", "demo_note"): ""` as well, or a new instance calls itself a demo setup.
- No workflow runs `browser_check.js` (D-063).

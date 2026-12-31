# Lane w4-last: shared code, redirects, events, the old stylesheet

2026-12-27, main checkout, branch `claude/steady-heron-w4s2`. Nothing is committed.

## Numbers

| | Old site | Before this lane | After |
|---|---|---|---|
| Files | 20,267 | 20,262 | 15,073 |
| Size | 402.3 MiB | 284.9 MiB | 281.5 MiB |
| HTML files | | 11,555 | 6,370 |
| Files that send a reader on | | 5,186 | 0 |

The build ends without a warning. The code of the site is about 4,500 lines shorter (28 files, 714 added, 5,219 removed, `styles.css` the largest part).

## 1. Shared helpers

- Names: one table `_SLUG_NAME` and one function `_facet_name` ("Russia and CIS", "EU nexus", "US nexus").
- `keep_whole` keeps dates, CVE ids, percentages and paths in one piece in rows, small rows, tasks, records and running text.
- A path that no line holds breaks behind a separator, never inside a part (`break_paths`, called by `section`, so on every page). Added after the browser check failed on a registry path. The tag stands in pages only, and in `feed` of `data/timeline.json`, the rows that `brief.js` puts into the page.
- `priority_mark` sets the priority in front of a title in a frame. Critical keeps the filled label. `brief.js` writes the same.
- The notes of a run left the brief. The line of a day links the page of the run.
- `app.js` writes numbers with a thousands separator. One button and one empty line for every list. `.crumbs a` has one rule.
- `_dedash_sentence` makes no pair across the end of a sentence (D-277).
- `_remap_repo_link` leads to the parts of `/about/`. Operations says what a failing source means in reader words. The dialog heading is an `h2`. The empty result on Hunt has a button that opens the search.
- A page of a name that says no more than its one finding is `noindex` and not in the sitemap (`says_little`, `for_search`): three pages today. The 169 thin pages of the brief were counted before the redesign, the pages now hold facts.
- Above the quoted notes of a dropped CVE stands whose words they are.
- D-278: the note of a rating is read as Markdown, so no page shows two stars.

## 2. No redirect (decision D31)

- Gone: `render_redirect_page` and its callers, `spa-redirect.js`, `wireOpsRunPicker`, `/live/`, `/cves/`, merged names, CVEs that are only named, names without a finding, the old lists.
- `_entity_url` knows which key has a page. Without one a CVE leads to `/vulnerabilities/?q=<id>` and a name to its line on `/entities/`.
- `redirects()` stops the build. `dead_links()` reads pages, data files, feeds, sitemap and `llms.txt`, and warns. Both are tested alone and on a whole small build.
- `dead_links` found two faults: a theme on Trends linked a topic page that did not exist when no finding had the topic, and an empty instance named three ATT&CK layer files that were not written. Both are fixed.
- No decision record was written for D31. The commander may want one.

## 3. Events (record 0076)

All seven names, `data-region` on menu, sources, quote, facts, record and footer. `browser_check.js --tracker` proves each once. A test fails on a mark that the tracker does not know. No number of the analytics is written anywhere.

## 4. The old stylesheet

`styles.css`, `shell_css`, the marks and the `rebuilt` switch are gone, every page has the strict policy. A search for each removed name finds only tests that say it is gone. Every class of every built page has a rule or a script, except `heat-0` (the step without a tint).

Legacy list: L-001, L-008, L-011, L-016, L-017, L-018, L-019, L-031, L-034, L-035 (site part), L-039, L-040, L-043, L-044, L-046, L-047, L-058 done, L-030 for the site, L-003 for the parser (the one error line stays), L-056 for the note on the landing page. L-045 stays about three months. Open: L-003 in `tools/window_review.py` and the other notes of L-056.

Also gone, not in the brief: `data/build_manifest.json` (2.3 MB, nobody read it, D-084).

**Outside the site:** `tools/check_run.py` and `tools/test_check_run.py` take `KINDS` for `ACTIVE_KINDS` (L-011), `prompts/check-run-fixes.md` names it so. That prompt file has no new banner and no changelog line, both are the commander's. The lane w8-clean may touch the same files.

## 5. Checks

| Check | Result |
|---|---|
| `site/test_build.py`, `test_components.py` | all passed |
| `site/test_cve_pages.py` | 189 of 189 |
| `site/test_exports_guidance.py` | 46 of 46 |
| `tools/test_filled_profile.py` | 54 of 54 |
| `tools/test_fork_sync.py` (with `demo_note`) | 29 of 29 |
| `tools/test_check_run.py`, `test_prompt_commands.py`, `test_adr.py` | 112, 8 and 13, all passed |
| `node site/test_track.js`, `node --check` on every script | pass |
| `fork_sync.py check`, `adr.py check` | ok |
| A scan of all 6,370 built pages | no inline style or script, no double id, no missing heading level, every field, link and button has a name |

That scan found 21 tables without a caption. They stand in the text of findings, where the text before them says what they are.

**Tests removed, with the reason: what they tested is gone.** Fix rounds, `reliability_badge`, `verification_flag_badges`, `open_criticals`, `render_fact_strip`, `render_facts_line` and `render_feed_row` (now `finding_row`), the redirect stubs, the type scale of `styles.css`, `.filterbar`, `.data-wrap`, `.ck--withdrawn`, `shell_css`, `show_more`, `names_html`, `data/cve-stream.json`, the run notes in `render_brief_sections`, the retired analytics host, `watchlist_hit`. "No window layer without a mapped entry" now says that an empty layer is written.

**Tests added:** names of regions and tags, `keep_whole`, the rule of D-277, `says_little` and `for_search`, dead links and redirects, the address of a graph node without a page, region marks, bold in a rating note, the blank `demo_note`, no file at an old address.

## Defects

Every row has one state and no row carries "// OTHER LANE:" any more. Open: D-051, D-073, D-109 and D-253 by intent, and D-063 because no workflow runs `browser_check.js`. Each has its sentence. D-066 to D-069 are closed by D31.

One em dash is left inside code, on the page of the finding `2026-06-06/op-512-…`: a string quoted as it was.

## Not checked

Nothing was opened in a browser: `browser_check.js`, with and without `--tracker`, has only been read and parsed. Rows closed by a rule in `site.css` (D-008, D-267) are read, not seen. The count of stars could not be asked.

One early command held a stray `rm -rf /dev/null`. It had no effect.

## Sentences of `CLAUDE.md` that are no longer true

- "What this repo is": "(`/live/` is a legacy redirect)". Delete it. The site has no redirect.

## Pictures wanted

At 390 and 1440, light and dark: a list with priority marks (a topic page, `/changes/`, the Tasks tab), the display and technique dialogs, 404 with a CVE in the address, Hunt without a result, Operations with failing sources, a run page, a dropped CVE with its history, Trends.

## Skills

`design:design-system` and `design:accessibility-review`. Not invoked: `frontend-design:frontend-design` (no new look was made), `engineering:tech-debt` and `engineering:testing-strategy` (`legacy.md` and the brief already gave the list and the tests).

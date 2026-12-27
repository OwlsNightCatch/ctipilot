# Lane `about`: operations, runs, feeds, about, documents

2026-12-27, worktree `/Users/galdor/Local/ctipilot/.claude/worktrees/agent-a5348f0377afa454b`, on `e539eef65`. Nothing is committed.

## State of each kind

| Kind | State |
|---|---|
| 27 Operations `/ops/` | moved |
| 28 One run `/runs/<id>/` | moved, 310 pages |
| 29 Feeds `/feeds/` | moved, now "Feeds and data" |
| 30 STIX `/stix/` | page gone, a part of `/feeds/` (`#stix`). The JSON files stay where they were |
| 31 About `/about/` | moved, new text (D20) |
| 32 Documentation list, 36 Measurements list, 38 list of the prompts | pages gone, parts of `/about/` (`#docs`, `#measurements`, `#prompts`) |
| 33 One document, 35 One record, 37 One measurement, 38 One prompt | moved |
| 34 Decision records `/about/docs/adr/` | moved |
| 39 Prompt changelog | moved, the newest 20 of 273 versions and a link to the file |

**Redirects (D31).** The lane builds none. Six addresses are not built any more: `/stix/`, `/about/docs/`, `/about/docs/measurements/`, `/about/prompts/`, `/about/docs/adr/0000-template/`, `/about/docs/cost-and-quality-v4.26/`. The script that led `/ops/#run=<id>` to the page of a run is gone too, for the same reason. `test_build.py` checks that none is built and that no page, feed or `llms.txt` links one. Redirects of other lanes are untouched. The local test server lists the folder for `/stix/`, because the JSON files are in it. What GitHub Pages answers there was not tested.

## What the old pages showed

**Operations.** Kept: last run, runs by kind, share of clean last checks, the count of checks that ended clean twice, with fixes read again, with open points or clean once, helpers that did not return, pages not read, median, shortest and longest duration, findings and changes in total and on average, sources of the last check with its time, sources that check cannot judge, the failing source, models by role, run log, cost table, link to the cost review. New: when the next run is expected, open problems.
Moved: failures by run and by helper to the page of the run. The heat map of 16 runs became a table of the four research agents over the same 16 runs. The help texts became "What the words mean".
Removed: ring (same numbers as the table), "Latest run" (first row of the log), jump bar, pager and page size (20 runs, then one closed line a month), second count of the kinds.
Run log: 13 columns became 7. Kind, model and version stand under the run id. Window, helpers and the number of checks stand on the page of the run.

**One run.** Kept: kind, date, id, link to the day, new and changed findings, notes, pages not read, duration, publication, version, model, helpers, each check with its points, what the checks took out, finding in depth, changed sources, reads through the page reader. New: what was left out as a list with its number. The raw notes stand behind one line, and stay open when a record has no such list.
Removed: the codes F1 to F18 (their meaning stands instead), and the "no record" cards, now one sentence.

**Feeds and STIX.** Kept: every feed, bundle and file with its address, autodiscovery, ids, changes, confidence, marking, import, MISP. Removed: the second and third description of the same feeds, object lists in the first sentence.

**About.** New: what this is, how a finding is made in five steps, how far to trust it, then the lists. Removed: the README (5,000 words of set-up steps), linked in the repository.

**Lists.** Every document is on `/about/` with one line. "Recent versions" on the prompts page is gone with that page. The changelog page finds every heading of the real file (L-043, tested).

**Documents.** Kept whole. Tables turn into rows on the phone. Left out when a page is drawn: HTML comments and session ids. The files are not changed.

## Defect rows

Closed (55): D-007, 039 to 044, 070, 071, 075, 076, 078, 081 to 083, 093, 118, 216 to 243, 255 to 261, 274 to 276. The state cell names the test.
By eye, wholly or in part: D-225, D-231 (a quote elsewhere), D-256.
Open: D-073 (headlines are longer than 60 characters, unchanged), D-277 (shared helper, below).

## Search engines (D21)

- One rule, `for_search()`, sets both the robots line and the sitemap. One run, one source, one record, one measurement and one prompt are `noindex, follow`. The sitemap went from 6,309 to 5,510 addresses. All are real pages, all have a day, no two share a title.
- `head_words()` in `base_template` fixes bare titles of topics, regions and sectors, product descriptions that were only a name, and descriptions over 155 characters.
- The sitemap is written last. The day of a document is that of its last commit. A shallow clone gives none.
- `config/branding.yaml` has `search.google` and `search.bing`, empty. A value puts the mark on the home page. Described in `docs/customization.md`.
- Structured data, `robots.txt` and the clone sentence were right already and are unchanged.
- Not done: 169 of 3,861 indexed entity pages have under 150 words. The entities lane should decide.

## Shared code

Changed, because D21 gave the head to this lane: `base_template` (title, description, robots, ownership marks), `emit_html` (sitemap), the order at the end of `main`, and `lastmod` for the lists of entities, sources, topics, regions and sectors.

Wanted from the commander:
1. `_remap_repo_link` still sends `docs/`, `prompts/`, `docs/measurements/` and `docs/adr/0000-template.md` to pages that are gone. Today no built page of another lane has such a link, and `_rewrite_about_links` corrects it on mine. Return `about/#docs`, `about/#prompts`, `about/#measurements` and `about/docs/adr/`, then take the correction out.
2. `_dedash_sentence` (D-277) pairs two dashes of different sentences when the first sentence ends inside bold or brackets. Do not pair when the text between them holds a sentence end (`[.!?]["'*)\]]*\s`).
3. `.crumbs a` had 17 px high targets on the phone. The rule is in my block of `site.css` and helps every lane. It belongs beside `.crumbs`.
4. `finding_row` and `quiet_row` were used as they are.

New components: `document_head`, `document`, `steps`, `run_chart`. CSS: `.doc`, `.steps`, `.axis`. Removed from `app.js`: `wireOpsPagers`, `wireOpsRunPicker`. Dead rules stay in `styles.css`.

## New defects

- `/data/cve-stream.json` is still offered on `/feeds/` as "old form". It may go under D31. It is not of this lane.
- Notes of some old runs hold em dashes inside code (21 on `/runs/2026-10-23T0256Z-intel/`). Code is shown as written.
- "What the check says" of a failing source is the text of `state/source_health.json`, written for the agents ("fix the recipe or demote").

## Tests and measurements

- `site/build.py`: no warning, `site size: 340.5 MiB in 20261 files` (before 342.3 in 20,267).
- `test_build.py` and `test_components.py` pass, `test_cve_pages.py` 177 of 177, `test_exports_guidance.py` 46 of 46, `test_filled_profile.py` 52 of 52, `check_run.py --all --fast` 0 fail and 2 warnings (it skips the build and tool tests in this mode).
- `node --check` passes on `browser_check.js` and `app.js`. `browser_check.js` itself never ran here, no browser starts.
- A script over the links of all pages of the lane: none dead, none to a redirect, none to a missing place.
- `page_audit.js` in the pane, blocks closed and open: all 418 pages of the lane at 360, 390, 720, 1,040 and 1,440 px in dark. One page was too wide, was fixed and measured again. After later edits (the document table on `/about/`, the redirects) ten pages were measured again in light, all clean. The other pages were not measured in light, contrast is tested on the colour tokens.
- Seen as pictures: About, Operations, Feeds, a run, a document, a measurement, a record, the changelog, some at 1,440 and some at 390 px.
- Not looked at: a screen reader, a real phone, print, the site without a script.

## For `.claude/memory/design-system.md`

A document is `document_head` and `document`, its tables are `components.table`. Text from a run record goes through `_soft`, else one long address makes a table wider than the page. A chart has two ends, a scale and its values in words. Whether a page is for a search result is decided in `for_search` only.

Skills: frontend-design, design-system, accessibility-review, ux-copy, testing-strategy.

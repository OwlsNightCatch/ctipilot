# Lane w4-last: the last site lane

Read `work/platform-review-2026-12-27/spawn.common.md`, `spawn.w4-common.md` and `spawn.w4-pages.md` (the shared rules of the page lanes) first. Then the four lane reports `lanes/w4-days.md`, `lanes/w4-vulns.md`, `lanes/w4-analyst.md`, `lanes/w4-about.md`, each for its sections on shared helpers, new defects, new components and pictures wanted. Then `lanes/w4-base.md` (the kinds table) and `lanes/w4-track.md` (the events).

You work in the main checkout `/Users/galdor/Local/ctipilot` on the branch that is checked out. All four page lanes are merged there. Nobody else edits the site while you work. Do not commit, do not push, do not switch the branch.

**Goal.** Every page of the site is on the new foundation. You finish what no single page lane could: the shared code, the events, the end of every redirect, the end of the old stylesheet. After you the site has one stylesheet, no redirect and no code for a state it has left.

## 1. Shared helpers, once for all

Apply what the four lanes asked for in shared code, each with a test. Known so far:

- `_region_name` and `_facet_name` print "Russia Cis", `_TAG_NAME` prints "Eu nexus" and "Us nexus". Names read as a person writes them ("Russia and CIS", "EU nexus", "US nexus"). Take the names from one table.
- `feed_row` and `small_row` keep a date whole, as `keep_paths_whole` keeps a path. The same for task text.
- The sentence "notes are on the day page" in `render_brief_sections` (a test pins it): say what is true now.
- `app.js` writes "First 100 of 2004": numbers get their thousands separator the way the build writes them.
- `.loadbtn`, `.list-end`, `.filter-empty`: one button and one empty line for every list, from the shared components (class `btn`), not a second look.
- `.crumbs a` has a tap target of 44 px on the phone on every page.
- "Notable" before a title reads as part of the title: mark it as a label, by the rule that colour is only for priority, exploitation and fix.
- `_dedash_sentence` (D-277) and the rows D-208, D-254.
- The four rows of `site-defects.md` that carry "// OTHER LANE:" get one state.
- The rows that carry "// OTHER LANE:" after the merges (D-075, 076, 078, 110, 111, 117, 171, 181, 205, 246, 254, 264, 267) get one state each.
- From the about lane: `_remap_repo_link` still points at list pages and a template that are gone. One rule for `.crumbs a` beside `.crumbs` (two lanes each wrote one, both stand in `site.css` now). `/data/cve-stream.json` is still offered as "old form": the file, its builder code, its documents and tests go (legacy list L-040, `site/cve_stream.py` keeps what `render_vulnerabilities_page` uses). Old run notes keep em dashes inside code. The text of a failing source on Operations is written for agents. 169 entity pages that search engines may index have under 150 words: the one rule that sets `noindex` and the sitemap decides them too (a page with nothing but a name and one link is not for a search result).
- From the analyst lane: `page_audit.js` skips every `.stack thead`, so it missed a table head broken inside a word. The heading of `siteDialog` is a `span`, it should be an `h2`. The empty result on Hunt names the site search without a link. The entity page takes `attack_text` (D-181). Changes and the entity pages take `keep_whole` (D-254). `docs/pipeline.md` near line 1746 still names `/threat-map/`.
- From the vulns lane: `/entities/?type=cve` now shows all names, so no page may link it. Quoted agent notes on a dropped CVE hold pipeline words: say in one line above them whose words they are, and leave the words.

## 2. No redirect (operator, D31)

> "I not want any redirects and a clean page setuo without legacy."

- Remove every redirect stub the build writes and the code that writes them (`render_redirect_page` and its callers): CVEs that are only named, names without a finding, merged names, `/live/`, `/regions/`, `/sectors/`, and any other. Count the files before and after and say both numbers.
- Every link inside the site, in a page, a feed, a data file or the sitemap, points at a page that exists. A CVE without a page of its own links to `/vulnerabilities/?q=<id>`, a name without a page to its line on `/entities/`, a merged name to its target. Write one build test that reads every built page and fails on a link to a file the build did not write, and one that fails on any `http-equiv="refresh"` or `location.replace` in the output.
- Remove the script helpers for old addresses: `site/assets/js/spa-redirect.js` with its tag and check, and `wireOpsRunPicker` in `app.js` with its marker.
- The not-found page helps a reader who came by an old address: it says in one sentence that the address is gone, and offers the live page, the search of the vulnerabilities and the list of names. A CVE id in the address is offered as a link to its search. Keep the script for that as small as it is.
- Documents: every sentence that calls an address a redirect is corrected (`site/README.md`, `docs/`, `README.md`). `CLAUDE.md` is the commander's: list for me the sentences there that are no longer true, do not edit it.

## 3. The events (D12, record 0076)

Wire the six events that are not wired (`copy-ticket`, `copy-link`, `copy-tasks`, `download`, `filter`, `window`) and the `data-region` marks, by the table and example in `lanes/w4-track.md`. Seven fixed names, nothing that could name a reader or a search word. Extend `node site/browser_check.js --tracker` so that each event is proved once. Drop the note "ships now" in `docs/analytics.md` and `docs/customization.md` where it no longer fits. Nothing from the analytics itself is written anywhere.

## 4. The old stylesheet goes

When no page loads it any more: delete `site/assets/css/styles.css`, `shell_css()`, the `shell:begin` and `shell:end` marks, the `rebuilt` switch of `base_template` (every page is strict now) and the tests that only served the move. Proof: a search for each removed name, and the build test that no page holds an inline style now covers every page.

Also from the legacy list (`legacy.md`): L-043 if the about lane left it, L-046 and L-047.

## 5. What every page shares, checked once

- `python3 site/build.py` without a warning, with the size line. Say the size and the number of files beside the 402.3 MiB and 20,267 files of the old site.
- `python3 site/test_build.py`, `site/test_components.py`, `site/test_cve_pages.py`, `site/test_exports_guidance.py`, and `python3 tools/test_filled_profile.py`.
- `site/browser_check.js`: add every page kind to its list, and make sure `node --check` passes. You cannot start a browser. The commander runs it and sends you what fails.
- `tools/fork_sync.py`: a new instance gets `("site", "demo_note"): ""` beside the values it already blanks (near line 1064), with its test.
- `.claude/memory/design-system.md`: rewrite it for the finished system from `lanes/w4-system.md` and the component paragraphs of the four reports. It must say what a page may not do. Keep it under 120 lines.
- `site-defects.md`: every row has a state. Close what you fixed with its proof. Leave a row open only with a sentence on why, for the cold sweep.

## Rules

- All relevant information stays (the list in `spawn.w4-pages.md`). You remove code, never facts.
- No em dash and no semicolon in any text a reader sees. No site-identity literal in `site/build.py`.
- A test for every behaviour you add or remove. A removed test is named in your report with the reason.
- Skills: `frontend-design`, `design:design-system`, `design:accessibility-review`, `engineering:tech-debt`, `engineering:testing-strategy`. Say which you used.

## Return

`lanes/w4-last.md` and at most 30 lines: what changed per section, the numbers (files, size, redirect files before and after, tests), defects closed and still open, what you could not check, the list of `CLAUDE.md` sentences, pictures the commander should take, confidence.

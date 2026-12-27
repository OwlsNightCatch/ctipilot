# Wave 4, page lanes: move the remaining kinds of pages to the new components

Read first, in this order: `spawn.common.md`, `spawn.w4-common.md`, `lanes/w4-base.md` (state, "How to move a kind of page", the table of all 40 kinds), `.claude/memory/design-system.md` (the contract), `design-system.md` and the mock under `mock/` in this folder, then the rows of `site-defects.md` for your kinds (the tick-off table at its end says which rows belong to which kind).

The base lane built the stylesheet `site/assets/css/site.css`, the components `site/components.py`, the icons, the shell on every page, and rebuilt the live page and the finding page. Those two pages are the reference: your pages must look like parts of the same site. The operator on the mock: "The mock redesigns look very good, keep them simple and professional but with all relevant information. Ensure that all features are tested and that every detail looks good."

## Your worktree

You work in a git worktree of your own. Four page lanes run at the same time, each in its own worktree, and the commander merges them. Your spawn message names the commit to start from. Run first:

    git merge --ff-only <that commit> && git log --oneline -1 && git status --short | head

If that fails, stop and say so. Never write in the main checkout `/Users/galdor/Local/ctipilot` (read from it what your brief names). Commit nothing: the commander commits.

**So that four lanes merge without pain:**

- In `site/build.py` change only the functions that render your kinds, and helpers only you call. A helper that other kinds also call (anything the live page, the finding page or another lane's kind uses): do not change its behaviour. If it must change, write down exactly what and why in your report, and the commander does it once for all lanes.
- Do not delete rules from `site/assets/css/styles.css` and do not delete the file. A last lane does that after the merge. Your pages pass `rebuilt=True` and load only `site.css`.
- A component that is missing: add it to `site/components.py` in a block of its own at the end of the file, under a comment line with your lane's name, with its rules in `site/assets/css/site.css` in a block of its own at the end under the same comment, and its test in `site/test_components.py` at the end. Use the tokens of `site.css`. No new colour, no sixth type size, no second width, no inline style (the pages carry `style-src 'self'`).
- In `site/browser_check.js` add your addresses to the list `rebuilt`, one line each, and your own checks in one block under a comment with your lane's name.
- In `site-defects.md` change only the state cell of your rows. Never renumber, never delete a row. New defects you find go into your report, not into the file.
- `.claude/memory/design-system.md`: do not edit. Put what it should say about your new component into your report.

## What "moved" means for a kind

1. Its body is written with the functions of `components.py` and it calls `base_template(..., rebuilt=True)`.
2. **All relevant information stays.** Before you rebuild a kind, list what the old page shows (every field, link, control, download and state: empty, one item, very many items, a missing value). After, tick each one: kept, moved (where), or removed with the reason. A removal needs a reason a reader would accept. Put the list into your report.
3. Every control works: a filter, a search field, "show more", a tab, a copy button, a link with a hash. A page that a script changes writes the same markup in the script as the build does.
4. Every defect row of the kind is closed with a test or a check that would fail if the defect came back, or stays open with the reason. "Closed by eye" only for what no test can see, and say so in the row.
5. It is right at 360, 390, 720, 1,040 and 1,440 px, dark and light: no sideways scroll, no overlap, no word broken inside itself (a run id, a CVE id and an address may break only at their own separators, and never one letter a line), a tap target of 44 px on the phone, text contrast of at least 4.5 to 1, a table that becomes rows on the phone.
6. Words: plain, no em dash and no semicolon in text a reader sees, a count beside every list that is cut, a real sentence for an empty state. Use `design:ux-copy`.
7. Redirects named for your kinds in the table (`lanes/w4-base.md`) exist and keep the old address working. An address that existed before the wave must not answer 404: check with the list of addresses in `inventory.md` § 1.

## Looking at pages

`spawn.w4-common.md` § Looking at pages holds. Build with `python3 site/build.py` in your worktree (keys blanked, it takes some minutes, no warning allowed). No browser starts in your sandbox. Serve your build on a port of your own and look at it in the app's browser pane on `localhost` only:

    python3 -m http.server <port> --bind 127.0.0.1 --directory site/_site

Ports: days 8101, vulns 8102, analyst 8103, about 8104. Run `site/page_audit.js` in the pane on each of your kinds at the five widths, with closed blocks opened, as the base lane did (`lanes/w4-base.md` § Measured). Stop your server when you finish. Open no page outside `localhost`.

## Tests

In your worktree, keys blanked: `python3 site/build.py` (no warning, give the size line), `python3 site/test_build.py`, `python3 site/test_cve_pages.py`, `python3 site/test_exports_guidance.py`, `python3 site/test_components.py` if it runs alone, `python3 tools/test_filled_profile.py`, `python3 tools/check_run.py --all --fast`. The commander runs `node site/browser_check.js site/_site` in your worktree when you return: check its syntax with `node --check`.

## Skills

`frontend-design:frontend-design`, `design:design-system`, `design:accessibility-review`, `design:ux-copy`, `engineering:testing-strategy`. The repository's rules and the design contract win over a skill's template.

## Return

At most 16 lines, the worktree's path first. Then: each kind with its state (moved, redirect, open with the reason), the list of point 2 in one line per kind (the full list in your report), defect rows closed and rows still open by number, new defects, new components, every change to a shared helper you need from the commander, the size line and the tests, what you measured in the pane and what you could not look at, pictures you want from the commander. Confidence. Skills used. Report: `lanes/w4-<lane>.md` in your worktree.

---

## Lane `days`: the feed's other pages

Kinds 2 Day `/daily/<date>/`, 3 Archive `/daily/`, 4 Changes `/changes/`, 19 Topics (with 21 Regions and 23 Sectors going into it as redirects), 20 One topic, 22 One region, 24 One sector, 40 Not found, and the redirect stubs of the old addresses `/brief/`, `/briefs/`, `/weekly/`, `/live/` and the old feeds (look at them: a stub needs a sentence and a link for a reader without script, and `noindex`).

The day page uses the row builder of the live page (`render_feed_row` and the leads block): the same finding must look the same on both. Known hard rows: D-171 (a finding that never changed is called "changed"), D-268 (171 of 192 change texts are cut), D-264 (11 of 30 "More" folds start with a stray hyphen), D-246 (the text says 21 missed findings, the list names 15), and every row of your kinds.

## Lane `vulns`: vulnerabilities, CVEs, entities, sources

Kinds 6 Vulnerabilities (with `site/assets/js/vulns.js`, which must write the markup of `table` and `cell`), 7 CVE with a finding, 8 CVE only named (redirect to `/vulnerabilities/?q=<id>`), 9 Dropped CVE, 10 Entity with a finding, 11 Entity without a finding (goes into 13), 12 Merged entity, 13 Entity list, 25 Sources, 26 One source.

The vulnerabilities page is the newest page and the operator reads it: the status of a row (entry, lead, nothing, and why) must be readable at a glance without colour alone, the filter works by keyboard, and a search for a CVE id, a product and a vendor finds its row. A row's title now keeps "<" and ">" and may end with "…": check that it is escaped everywhere it becomes HTML and that nothing cuts it a second time. Known hard rows: D-170 (1,783 of 1,979 CVE rows on `/entities/` show no CVE id), D-172 (tasks cut with "…" on 648 entity pages), D-270 (entity rows show no priority), D-142 belongs to the finding page and is closed, and every row of your kinds.

## Lane `analyst`: ATT&CK, graph, hunt, threat model, trends

Kinds 14 ATT&CK, 15 Graph, 16 Threat model, 17 Hunt, 18 Trends.

Three components are missing and are yours: the ATT&CK matrix (a class of its own and a scale of tints as tokens, readable without colour: the count stands in the cell), the graph's canvas box and legend (the colours of the types move from `styles.css` `--g-*` into tokens of `site.css`), and a Hunt row that holds Detect and Triage of one finding (call the section "Triage", D-145, and resolve "ibid." with `reader_view.cite_numbers`, D-151). The opened states had no picture before the wave and need your eye: the graph with a name picked, ATT&CK with a technique picked and with a comparison, the hunt page's filters. The graph must be usable by keyboard or offer the same facts as a list. The threat model page shows what the organization configured: levels are words, not colours. Every row of your kinds.

## Lane `about`: operations, feeds, about, documents

Kinds 27 Operations, 28 One run, 29 Feeds (with 30 STIX as a redirect to `/feeds/#stix`, D-070 and D-082), 31 About (with 32 Documentation and 36 Measurements going into it), 33 One document, 34 Decision records, 35 One record, 37 One measurement, 38 Prompts, 39 Prompt changelog.

Also yours:

- **The page explanation (operator, D20):** "The page should be simple and self explanatory on what it is and how it works." and "Add that this is the demo setup and can be customized for any organisation." `build.what_this_is()` gives the first paragraphs and stands on the live page too. The About page must tell a new reader in under a minute what this is, how a finding is made and checked, that an AI writes it and how it is verified, and that this is a demo setup any organization can configure. Plain and natural sounding. Deep detail stays in the documents it links. The demo sentence comes from `config/branding.yaml` (`site.demo_note`), never a literal in `site/build.py`.
- **Search engines (operator, D21, "ensure that google search is perfectly indexed"):** every page has one title and one description that say what the page is (not the same text on thousands of pages), a canonical address, and Open Graph values. The sitemap lists every page a reader should find, with a true `lastmod`, and leaves out redirects and `noindex` pages. `robots.txt` and `llms.txt` keep the line "For bulk access, clone https://github.com/OwlsNightCatch/ctipilot instead of crawling this site." A verification value for a search console comes from `config/branding.yaml` and is empty as shipped. Structured data only where it is true (`WebSite` on the landing page, `Article` with dates on a finding). The defect rows of class "search engines" are yours, whatever their page: do the parts that touch another lane's page by a shared helper in the head, and name them in your report.
- D-007 and D-257 (run ids broken in the Cost table), D-255 (the run log hides "Pub" and "Verif" at 1,440 px), D-234 (HTML comments printed as text on two prompt pages), D-277 (`_dedash_sentence` breaks a README sentence: it is a shared helper, so describe the fix for the commander unless only your pages call it).

Nothing from the site's analytics is written anywhere, and the operations page shows only what the repository holds.

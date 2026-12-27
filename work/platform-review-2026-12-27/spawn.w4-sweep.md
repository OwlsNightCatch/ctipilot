# Lane w4-sweep: the cold sweep of the redesigned site

Read `work/platform-review-2026-12-27/spawn.common.md` first. Then `brief.md` § 6 (wave 4: the principles and "Every defect, not a sample"), `decisions.md` D12, D13, D20, D21, D25, D26, D31, and `.claude/memory/design-system.md` (the rules the pages claim to follow). You built none of this. Do not read the lane reports under `lanes/` before you have looked at the pages yourself: they are the builders' claims.

**You change nothing.** You write one file: `work/platform-review-2026-12-27/site-sweep2.md`.

**The operator's words on the site.** "The mock redesigns look very good, keep them simple and professional but with all relevant information. Ensure that all features are tested and that every detail looks good." And earlier: the site was "unpolished with a lot of bugs".

## What you have

- **The built site:** `site/_site/` in the main checkout `/Users/galdor/Local/ctipilot` (15,073 files). Another lane may rebuild it while you read. If a file is missing for a moment, read it again.
- **After-pictures:** the folder the spawn message names, with `index.json` (kind, address, width, scheme, file): one page of every kind at 390 px and 1,440 px, dark and light, cut after three screens. The Read tool shows an image.
- **Before-pictures** of the old site, in the folders the spawn message names, same naming: to judge what was lost.
- **The first defect list:** `site-defects.md` (277 rows, every row with a state). A row closed "by eye" or "from reading the CSS" is a claim for you to test.
- **The browser pane**, if your tools offer it (`mcp__Claude_Browser__*`): serve the site yourself on a port between 8111 and 8119 from a subshell (`( cd site/_site && python3 -m http.server 8111 --bind 127.0.0.1 )` in the background) and stop that server at the end. Only `localhost`. If no pane is offered, work from the pictures and the HTML, and say so.
- `node work/platform-review-2026-12-27/shots.js site/_site <dir> --list` prints every kind and its address.

## What to do

1. **Every kind of page, both widths, both themes.** Go through the kinds of `index.json` one by one and tick each off in a table at the end of your file (kind, what you looked at, rows it produced, or "clean" with what you checked). Look for: overlap, a word broken inside itself, sideways scroll, a tap target under 44 px, weak contrast, text or boxes that do not align, uneven spacing, a component that looks different on two pages, wrong or missing text, a dead or missing link, wrong data, a heading order a screen reader would stumble on, anything that looks unfinished.
2. **The states a picture does not show.** The filter open and used, the time window changed, "Since your last visit" with a divider, the Tasks tab, the copy buttons, the search dialog with a result and without, the menu on the phone, the display settings, the graph with a name picked, the ATT&CK comparison and a technique dialog, Hunt filtered to nothing, the vulnerabilities search by CVE id, product and vendor, "show more", a page without scripts, print.
3. **All relevant information stays.** For each kind compare with the before-picture and the old page's content: name everything a responder, hunter or detection engineer could miss that is gone and not one level down (a link or a closed block). The builders removed, among others: registry notes and charts on entity pages, fetch notes on source pages, the short lists and findings 3 to 5 of a row on the threat model, the heat map, ring and pager on Operations, the side column of a finding. Judge each: rightly gone, or to restore.
4. **No redirect and no legacy (D31).** Find any link that leads to a page that does not exist, any text that speaks of an old address, any page that only exists for a state the site has left, any control that does nothing. The not-found page must help someone who came by an old address.
5. **The words.** Every sentence a reader sees: an em dash or a semicolon written by the site (not inside a finding's own text or a quoted source), a sentence that explains the pipeline instead of the page, a name that differs between two pages for the same thing, a number without its name. Operations says "Next one expected about …": the operator ruled that no cadence is assumed (`CLAUDE.md`, "the cadence is operator-tuned at will"). Check where that time comes from and whether the page may say it.
6. **The first-time reader (D20).** Open the landing page and `/about/` as someone who has never seen the site: is it clear within one screen what this is, that it is AI-made, that it is a demo setup any organization can run for itself, and where to go next?
7. **Search engines (D21).** Title, description, canonical, `robots` and structured data of five kinds of pages, `sitemap.xml` (only real pages, each with a date), `robots.txt`, `llms.txt` (it must carry the sentence "For bulk access, clone https://github.com/OwlsNightCatch/ctipilot instead of crawling this site.").
8. **Twenty rows of the first list**, picked by you from those closed "by eye", "seen in the pane" or by a CSS rule: is each really closed?

## The list

`site-sweep2.md`: one table, rows S-001 and up: page and address, where (width, theme, state), what is wrong in one sentence a person can check, the cause (file and line, or "not found"), the picture, the class, and a severity: **fix before ship** (a reader sees it or is misled), **fix** (polish), **note**. One row per cause. A matter of taste is not a defect. Say plainly what is good, in three lines at most, so that the list is not read as the whole picture.

**Skills.** `design:design-critique`, `design:accessibility-review`, `design:ux-copy`. Say which you used.

## Return

At most 25 lines: the count of rows by severity and class, the ten worst, what you judge wrongly removed, which kinds or states you could not look at and why, confidence.

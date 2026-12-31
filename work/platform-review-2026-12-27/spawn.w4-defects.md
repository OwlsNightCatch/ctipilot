# Lane w4-defects: every defect of the site as it stands, as a numbered list

Read `spawn.common.md`, then `spawn.w4-common.md`. Then `brief.md` § 6 (the work list: "Every defect, not a sample"), `review/site.md` whole (the facts of the first review, with B1 to B10), `inventory.md` and `lanes/w4-inventory.md` (every kind of page and how a reader reaches it), `lanes/w4-system.md` § Found on the way, and `decisions.md` D15, D21, D25.

**Skills:** `design:design-critique`, `design:accessibility-review`, `design:ux-copy`.

**You change nothing in `site/`.** You write one file: `site-defects.md` in this folder.

## The pictures

The folder the spawn message names holds pictures of one page of every kind, taken today from the build of Wave 3 at 390 px and 1440 px, dark and light, with `index.json` (kind, address, width, scheme, file). A picture is cut after two screens. Read `index.json` first, then look at every kind at least once at each width (the Read tool shows an image). Where you need the rest of a page or another page of a kind, read the HTML under `site/_site/` and the CSS, and name in your return the pictures you want taken (kinds of `node shots.js --list`).

## The list

`site-defects.md`: one table, one row per defect, numbered D-001 and up.

| Column | Content |
|---|---|
| Id | D-nnn |
| Page | the kind of the inventory and one address |
| Where | phone, desktop, both, and dark, light or both |
| What is wrong | one plain sentence a person can check on the page |
| Cause | the file and line (`site/build.py`, the CSS, a script), or "not found" |
| Picture | the file name |
| Class | overlap, a word broken inside itself, sideways scroll, tap target under 44 px, contrast, alignment, spacing, inconsistent component, wrong or missing text, dead or missing link, invalid HTML, wrong data on the page, search engines (D21), unreachable page, dead code |
| State | open |

Rules:
- **Every defect, not a sample.** Go through the inventory kind by kind and tick each off in a second table at the end (kind, widths looked at, rows it produced, or "clean" with what you checked).
- Take in everything already known, each as its own row with its source: B1 to B10 of `review/site.md` and its other findings, the inventory's findings (741 entry pages with a doubled `class` on citations, the old `/brief/`, `/briefs/`, `/weekly/` addresses and eight old feeds that end on the 404 page, `/stix/` missing from the sitemap, 193 addresses without `lastmod`, the home description of 300 characters, 1,318 of 1,319 finding titles over 60 characters, 1,091 product descriptions that are only the name, 270 pages no page links to, the dead `cves` facets in `app.js`, the `.cve-*` styles, `.st-out--yes`), the design lane's four (the wrong product on three rows of `/vulnerabilities/`: find the line), the missing icon files (`/favicon.ico` answers 404, the icon is a `data:` address), and whatever the operator's screenshots in `brief.md` § 6 name.
- Check each known defect against today's build before you write it: Wave 3 replaced `/cves/` and `/stream/` with `/vulnerabilities/`, so some are gone. A defect that is gone gets its row with the state `gone` and the reason.
- One row per cause, not per page: a defect on 1,280 rows is one row that says so.
- A matter of taste is not a defect. A thing the redesign removes anyway (the side column, the cards) still gets its row, marked "goes with the redesign", so that the sweep after the redesign can check that it is gone.
- For the class "search engines": read `site/_site/sitemap.xml`, `robots.txt`, and the head of five kinds of pages (title, description, canonical, `robots`, the structured data, the icons).
- Text: every sentence a reader sees that has an em dash or a semicolon, that is longer than it has to be, or that explains the pipeline instead of the page.

## Return

At most 15 lines: the count of rows by class and by state, the ten you judge worst, the kinds you could not judge and the pictures you need. Confidence. Skills used.

SU done

# SU: site fixes from RU1, RU2 and RU3

S6 can start. `python3 site/test_build.py` passes, the full build into `site/_site` gave no warning (cachebust `02e09a1276`), and `site/test_cve_pages.py` still passes 93 of 93 on the changed site. Nothing is committed. Screenshots of eight fixes, before and after, at 390 and 1440 px: `wave6/shots/SU/`.

Browser check of 18 to 25 page types at 390, 768 and 1440 px, other hosts blocked: no page scrolls sideways, no script error, no text under 12 px, no text under 4.5 to 1 in either theme. The first load of the landing page at 390 px read 86 KB of body in that check (RU2 had 2,081 KB).

## Deviations

1. A CVE page keeps every fact row even when empty ("Not reported", "No fix on file", "No score on file"). It never says "not affected" or "safe".
2. `/topics/` is a redirect to `/entities/` now (RU3 N6). No address is lost.
3. The hero text at the foot of the landing page shows its small line only when `config/branding.yaml` sets it. The built-in default is empty.
4. The run log and the cost table on Operations scroll inside their box on a phone. They have 11 to 15 number columns that only the operator reads.

## For S6: where to hook in

- **CVE page:** `render_entity_page` in `site/build.py`. The page is the f-string `body`. Put "Triage history" as one `{...}` line right after `{render_fact_strip(entity_facts(...))}`, under `if is_cve`. The state in words is a row of `entity_facts`: its CVE rows are Exploited, Fix, CVSS, Affected.
- **CVE index:** `render_cve_list_page`. A new column is one `<th scope="col">` in the head and one `<td data-l="State">` in the row. Below 1,000 px the label comes from `data-l`. A second filter row is one more `<div class="toolbar">` of `.chip` buttons in `chips` with `data-filter-chip="cve-state"`. Then add `['cve-state', 'cveState']` to `facets.cves` in `applyListFilters` (`app.js`) and `data-cve-state` to the `<tr>`.
- **Landing page:** `render_live_brief_page`. The findings end at the element `data-window-end`. A block "Leads, not reviewed" goes after it with `data-panel="findings"`, so it hides with the Tasks tab.
- **Long lists:** `data-paged="50"` on a list shows it in portions. `_page_help(...)` is the closed "How to read this page". `_fold(...)` is any other fold.
- **New data files** need a line in `site/data_keys.json`. A font size must be one of the `--fs-` variables, a test holds that.

## Changed parts

- `site/build.py`: landing, day page, day index, changes, finding page and its rail, filter panel, base template (menu, notice, breadcrumb, skip links), CVE index, entity index, entity and CVE page, ATT&CK section, tag, region and sector pages, sources, hunt, graph (`graph_names`), ATT&CK (`_evidence_list`), threat model, trends, operations, run page (`_ops_run_panel_parts`), feeds, 404, search index (`build_search_index`). Gone: `render_alarm`, `_alarm_text`, `render_topic_list_page`, `status_badge`.
- `site/assets/css/styles.css`: the type scale at the top, the last block "One frame for every page". About 175 dead rules removed.
- `site/assets/js/`: `app.js` (tabs, lists in portions, search box, hunt filter, 404), `brief.js` (loads `timeline.json` only when needed, dates), `search.js` (ranking), `graph.js` (names first), `attack.js` (time span, sheet).
- `site/reader_view.py`, `site/data_keys.json` (`graph-names:`, `search:[]` gained `meta`), `site/test_build.py`, `site/README.md`.

## RU1

| Finding | State |
|---|---|
| B1 ticket text, B2 exploited flag on the wrong CVE | Fixed |
| B3 search order, B4 search finds nothing | Fixed. Finding, CVE, product, name, technique, day, source. Closest rows when nothing has all words, one wrong letter allowed. All eight queries of the review checked |
| M1 what a changed row is about, M2 one title, M3 changed today in a wide window | Fixed |
| M4 folds name what they hide, M5 side column, M6 menu, M7 filters kept | Fixed |
| M8 priority on Changes, M9 Daily, M10 change labels | Fixed. Old records keep the text they were written with |
| N1 to N13 | Fixed. N5: the notice is one line instead of moving to the footer, because the AI notice must be seen on every page |

## RU2

| Finding | State |
|---|---|
| B1 filter panel cut, B2 CVE index 640 to 1,000 px, B3 Details looks empty | Fixed |
| M1 critical row, M2 search on a phone, M3 head height | Fixed |
| M4 no way back | Fixed with a bar that stays. It does not hide on scroll down: 56 px, and the review calls it good enough |
| M5 manual before the tool, M6 endless pages, M7 tables | Fixed. Portions of 50 or 100. All rows stay in the HTML, so the filter searches all and the page works without script. The CVE index is therefore still 1.6 MB uncompressed |
| M8 tap targets, M9 ATT&CK on touch | Fixed. A cell opens a sheet with a close button |
| Minor 1 to 10 | Fixed. Minor 4: the dot stands before the item, as asked |
| Weight | Fixed. The landing page reads `timeline.json` on the first window change or filter, the graph reads `graph.json` on the first pick |

## RU3

| Finding | State |
|---|---|
| B1 CVE id as title, B2 filter below the fold, B3 links by color alone | Fixed |
| M1 status of a CVE, M2 way back, M3 "Do now" on entity pages, M4 one name, M5 dates in lists | Fixed |
| M6 run page | Fixed. Findings, what it left out and why, sources not read, numbers, one closed fold per check |
| M7 source page, M8 trends, M9 one page head, M10 type scale, M11 one word | Fixed. "Entry" stays on Feeds, STIX and in documents, where it names the record |
| M12 graph, M13 ATT&CK colors | Fixed. Five log steps, last 30 days first |
| N1 to N12 | Fixed. N1: the h1 of a day page keeps the written date. N1: a row in the feed leaves out "UTC", its head says it. N10: a visible or hidden caption only on the CVE index, the other tables stand under a heading that names them |
| N13 dead fragments | Not mine. Text below |
| Two registry records for Microsoft IIS | Not mine (`entities/registry.yaml`) |
| `feed.xml` is 1.9 MB | Not done. Subscribers read the full text from it, and cutting it loses data they have today |
| A `schema` field in every data file | Not done. `data_keys.json` and its test already stop a lost key, and a number would have to be kept by hand |
| State titles cut in mid-word | Data in `state/cves_seen.json`. The site now cuts at a word |

## For DOC

- `docs/architecture.md`, table of pages: `/topics/` redirects to `/entities/`. New row text for `/attack/`, `/graph/`: "ATT&CK techniques seen in the last 30 days or in all findings, and the graph of relations". `/runs/<run-id>/`: "One page per run: what it published, what it left out and why, its numbers and checks".
- `docs/pipeline.md`, "The graph rendering": add "The page searches `data/graph-names.json` (id, label, type, connections) and loads `data/graph.json` with the first pick."
- `docs/pipeline.md`, where the day page is described: it has the layout of the live brief now, with tabs for findings and tasks. There is no red alarm box, the critical group stands first.
- `docs/operating.md`, "Operations dashboard": "The latest-run panel adds ..." becomes "The page of a run adds the findings dropped by verification and what each check found. Operations links the latest run."
- `config/branding.yaml`, comments: `hero_eyebrow` default is empty. `ai_bar_html` default is "<b>AI-generated, no human review.</b> Check critical claims against the linked source." `ai_bar_link_label` default is "How it works". Line 149 names a "critical alarm" that is gone. `trend_cohorts` titles: the site drops a trailing "items / week".
- Dead fragments (RU3 N13): `docs/operating.md` to `routines.md` § 1b, `docs/architecture.md` to `pipeline.md` § the mechanical gate, `docs/architecture.md` to `operating.md` § publishing chain.

No proposal for `CLAUDE.md`.

# After review R9

**What my check missed.** For the filter panel (RU2 B1) I checked that no page scrolls sideways and that the Region chips show. I never compared the panel's own height with its content. `site/browser_check.js` now measures that and X3, X4 and X6. On the build R9 reviewed it failed on all four, on the new one it passes 79 of 79. `site/test_build.py` runs it on its small repository, without a network. Where node or Playwright is missing it prints "skip", so a machine without them is not protected by it. Three text checks in `test_build.py` still cover part of it there.

| Finding | State |
|---|---|
| X2 filter panel | Fixed, no height limit. Topics open, real content, shown = needed: `/` 856 px at 360, 762 at 390, 431 at 1440 with 7 days. `/daily/2026-12-25/` 682, 635, 293 |
| X3 tables | Fixed. The overflow rule stands inside the two stacking queries. At 1,366 all twelve threat model tables fit, because the evidence column got narrower. At 1,024 nine of twelve scroll in their box with the shadow at the edge, `/sources/` at 680 too |
| X4 chips | Fixed, 6 px between type and name |
| X6 filters in the address | Fixed on CVEs, Entities, Sources, Daily, Hunt, day pages and Changes. `/cves/?state=dropped&q=plex`, `/hunt/?q=...`, `?p=high`. Back, reload and a copied address show the same rows. Back and reload keep the opened portions. No filter, no parameter. "Watched only" is `only=watched` and is ignored in a browser without a watch list |
| RU1 M5 side column | Partly. Two CVE cards open, the rest, long version lists, and long lists of products, entities and references in folds. NemesIIS 2,564 px beside 2,587 px of text. Still longer than the text on 40 of 121 December entries (48 before), mostly short ones |
| RU2 M8 tap targets | Fixed for CVE ids and "exploited" links in rows, 24 px. Links inside running text and the line of data files at the foot stay at text height |
| RU3 M1 status of a CVE | Not mine (X1, CVE pages owner) |
| RU3 M3 tasks on product pages | Fixed. A task that names another product of the finding and not this one is left out. It is a word rule (the first two words of the other name), so a task that names neither stays |

Minors:

| Minor | State |
|---|---|
| 1, 2 | Not mine (words of the CVE history and the stream page) |
| 3 half typed CVE id | Fixed. It lists only ids that start with it, else "Nothing here matches" |
| 4 red on the CVE without a report | Fixed |
| 5 topic chips, 6 "Last 30 days" | Fixed |
| 7 ATT&CK rows on an actor page | Fixed, with ids |
| 8 CVE stream in the desktop menu | Fixed. The stream page lights its own item now. The row fits from 861 px |
| 9 source address at 360 px | Fixed. A long registry path left the Windows page in the same way, fixed too |
| 10 | See RU3 M3 |
| 11 CVSS dot | Fixed, "No score" |
| 12 | See RU2 M8 |
| 13 region order | Fixed. The profile's home region, the regions around it, then by name |
| 14 Hunt, Akira date | Fixed. Hunt is 11 screens on a phone, "High" starts closed there. The date in search, the graph and the lists is now the last change of a finding about the entity. A mention in passing no longer moves it |

**Proof.** `python3 site/test_build.py` passes with the browser check. Full build in a temporary copy: exit 0, no warning. 22 pages at 360, 390, 680, 768, 1024, 1366 and 1440 px in both themes (308 views): no script error, nothing off screen. Contrast and text size were not measured again. All other hosts were blocked. `site/_site` was not built. Pictures: `shots/SU/r9-*.png`.

**For DOC.** `docs/pipeline.md` or `docs/operating.md`, where the checks are listed: "`node site/browser_check.js <directory>` checks layout and filters of a built site in Chromium, without a network. `site/test_build.py` runs it where Playwright is installed." `site/README.md` is done. The "last covered" date of an entity (`data/graph.json`, search) leaves mentions out.

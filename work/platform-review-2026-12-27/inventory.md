# Inventory: every kind of page the site writes

Lane w4-inventory, 2026-12-27. For the redesign of Wave 4 (`brief.md` § 6 item 1, D10, D15, D16, D20, D21).

**How it was measured.** One full build of the working tree at 13:27, written to a private folder so that the parallel builds in `site/_site/` could not mix in: 11,550 HTML files, 393.5 MiB, cachebust `c90b6be68f`. A script read every file and counted links, words and head values. The page writers in `main()` of `site/build.py` and the files agree: every HTML file belongs to a row below, and the rows add up to 11,550. "build:N" means line N of `site/build.py` as of 13:40. Wave 3 still edits that file, so trust the function name before the line.

**Words** are the words a reader sees in `<main>` without opening a closed block. **Linked from** counts the pages that link to the kind from their text or side column. The menus stand on every page and are named apart.

The private build was lost after the measurement (see the lane report). A new one takes 51 seconds.

**What this is not.** No browser starts in this sandbox. The judgement in § 2 rests on the HTML, the CSS and the measurements of `review/site.md`, not on pictures. `shots.js` supplies those.

**In short**
- 40 kinds of real pages (6,905 files) and 7 kinds of redirect stubs (4,645 files).
- 270 pages have no link from any page: 248 dropped CVEs, 21 merged entities and the template of the decision records. The dropped CVEs are reached through the rows a script draws and through search.
- 15 kinds stand in a menu, 14 of them on the desktop. `/stix/` is only in the phone menu. The daily archive, topics, regions, sectors, the documents and every single run or source are reached from another page only.
- Proposal: 32 kinds stay (two of them in part), 7 merge into another page and so does the list of prompts, 1 goes as a whole, and with it one template page and the full text of the prompt changelog.

---

## 1. The table

Sitemap column: "yes" means `index` and listed. No page says `noindex` and is listed, and every canonical address equals its page's address.

### Briefs and findings

| # | Kind and address | Pages | Writer | How a reader gets there | Search | Its job in one line | Proposed state |
|---|---|---|---|---|---|---|---|
| 1 | Live page `/` | 1 | `render_live_brief_page` build:4325, written at :15205 | Menu "Live", the logo, "Back to the live brief" on findings | yes | What is new now and what do I do about it | **KEEP**, menu 1 |
| 2 | Day `/daily/<date>/` | 227 | `render_day_page` :4491, at :14889 | Menu "Daily" opens the newest. The others from the archive, 210 findings and every run page | yes | What one day brought, as it stands today | **KEEP**, menu 2 |
| 3 | Archive `/daily/` | 1 | `render_days_index_page` :4609, at :14906 | No menu. From the day pages, some findings and the 404 page (232 pages) | yes | Pick an earlier day | **KEEP**, linked from "Daily". 9,758 words and 613 KB: group by month, open the newest |
| 4 | Changes `/changes/` | 1 | `render_changes_page` :5525, at :15224 | Menu "Changes", 132 pages | yes | What changed in findings I already read | **KEEP**, menu 3 |
| 5 | Finding `/entries/<date>/<slug>/` | 1,319 | `render_entry_page` :5340, at :14925 | Live, days, topics, regions, sectors, entities, runs | yes | What happened, does it touch me, what do I do | **KEEP**, the page the site exists for |

### Knowledge

| # | Kind and address | Pages | Writer | How a reader gets there | Search | Its job in one line | Proposed state |
|---|---|---|---|---|---|---|---|
| 6 | Vulnerabilities `/vulnerabilities/` | 1 | `render_vulnerabilities_page` :6387, at :15153, rows by `cve_stream.build_rows` (`site/cve_stream.py:374`) and `vulns.js` | Menu, 2,247 pages | yes | Look up any CVE and see what was decided about it | **KEEP**, menu. The merge of `/cves/` and `/stream/` is already in the working tree |
| 7 | CVE with a finding `/entities/CVE-…/` | 1,849 | `render_entity_page` :12586, at :15072 | Row on Vulnerabilities, the finding's side column, `/entities/` | yes | Am I affected, is it exploited, what fixes it | **KEEP** |
| 8 | CVE that is only named | 130 | same | `/entities/` (all), a few findings | noindex | Which finding mentions this CVE | **MERGE** into its row on Vulnerabilities, address redirects to `/vulnerabilities/?q=<id>`. Median 80 words, and the page says itself "No triage decision of its own is on record". When in doubt keep it as it is |
| 9 | Dropped CVE | 262 | `render_history_page` :6368, at :15117 | Row on Vulnerabilities (drawn by script) and search. 248 have no link in any HTML | noindex | Why there is no finding about this CVE | **KEEP**, linked from its row. Short and clear, the model for the simple case |
| 10 | Entity with a finding `/entities/<type>:<key>/` | 2,012 | `render_entity_page` :12586, at :15072 | `/entities/`, side column of findings, other entities, the graph | yes | Everything the site knows about one actor, product or incident | **KEEP**, one template for nine types |
| 11 | Entity without a finding | 181 | same | `/entities/` lists all of them | noindex | Cannot be said: "No finding is about this policy yet" | **MERGE** into `/entities/`: name, type and one line there, folded under "Without a finding". 35 words median |
| 12 | Merged entity | 24 | same, branch at :12820 | 21 have no link at all | noindex | None: it says where the reader should go | **REMOVE**, redirect to the record it was merged into |
| 13 | Entity list `/entities/` | 1 | `render_entities_index_page` :11606, at :15145 | Menu, 2,218 pages | yes | Find an actor, product, malware or incident | **KEEP**, menu. 1.66 MB and 61,552 words. It also lists 1,979 CVEs, which have their own page now: leave them out |
| 14 | ATT&CK `/attack/` | 1 | `render_attack_matrix_page` :13481, at :15458 | Menu, 3,511 pages and 1,151 side columns | yes | Which techniques are in use, and where is the evidence | **KEEP**, menu. 1.58 MB, 88,788 words of which 4,960 show |
| 15 | Graph `/graph/` | 1 | `render_graph_page` :13914, at :15491 | Menu, 1,341 entity pages | yes | See what is connected to one entity | **KEEP**, under "More", linked from each entity |
| 16 | Threat model `/threat-model/` | 1 | `render_threat_model_page` :7147, at :15475 | Menu. Only 2 pages link to it | yes | What threatens this organization most, and why | **KEEP**, menu |
| 17 | Hunt `/hunt/` | 1 | `render_hunt_page` :6820, at :15469 | Menu. Only 2 pages link to it | yes | What to look for in my logs this month | **KEEP**, menu. Hunters and detection engineers are two of the three reader groups. Link the "Detect" line of a finding to it |
| 18 | Trends `/trends/` | 1 | `render_trends_page` :7968, at :15446 | Menu. One page links to it | yes | Is a theme rising or falling | **KEEP**, under "More" |

### Lists by facet

| # | Kind and address | Pages | Writer | How a reader gets there | Search | Its job in one line | Proposed state |
|---|---|---|---|---|---|---|---|
| 19 | Topics `/tags/` | 1 | `render_index_page` :6678, at :15032 | No menu. From Trends and the topic pages (48) | yes | Pick a topic | **KEEP** as the one page "Topics, regions, sectors", linked from Entities and Trends |
| 20 | One topic `/tags/<t>/` | 47 | `tag_or_region_page` :14992, at :15053 | Side column of findings, entities | yes | All findings on one topic | **KEEP**, cut to the newest 100 with a link to the rest. `/tags/vulnerabilities/` has 13,147 words |
| 21 | Regions `/regions/` | 1 | as 19 | No menu. From `/entities/` and the region pages (13) | yes | Pick a region | **MERGE** into 19 (46 words) |
| 22 | One region | 12 | as 20, at :15058 | Facts strip of findings, entities | yes | All findings about one region | **KEEP** |
| 23 | Sectors `/sectors/` | 1 | as 19 | No menu. From `/entities/` and the sector pages (16) | yes | Pick a sector | **MERGE** into 19 (55 words) |
| 24 | One sector | 15 | as 20, at :15063 | Facts strip of findings, entities | yes | All findings about one sector | **KEEP** |

### How the site is made

| # | Kind and address | Pages | Writer | How a reader gets there | Search | Its job in one line | Proposed state |
|---|---|---|---|---|---|---|---|
| 25 | Sources `/sources/` | 1 | `render_source_list_page` :6467, at :15169 | Menu, 394 pages | yes | What the site reads, and how far to trust it | **KEEP**, under "More" |
| 26 | One source | 392 | `render_source_page` :6570, at :15130 | Sources, run pages (384 of the 392), entities | yes | How reliable is this source, and what came from it | **KEEP**, out of the index. All 392 show "Fetch notes for the agents", which no reader needs: move them to the repository |
| 27 | Operations `/ops/` | 1 | `render_ops_page` :8800, at :15406 | Menu, 312 pages | yes | Is the pipeline healthy, and what does it cost | **KEEP**, under "More" |
| 28 | One run `/runs/<id>/` | 310 | `render_run_detail_page` :9226, at :15433 | Operations, findings, CVE pages | yes | What one run published and what it left out | **KEEP**, out of the index. It is the transparency record |
| 29 | Feeds `/feeds/` | 1 | `render_feeds_page` :7668, at :15500 | Menu "Feeds" (phone: "Feeds and data"), footer "RSS" | yes | Get the findings into my tools | **KEEP**, under "More", one name on both sizes |
| 30 | STIX `/stix/` | 1 | `render_stix_page` :11154, at :15626 | **Phone menu only**, the foot of the live page and Feeds | `index`, but **not in the sitemap** | The same as 29, for one format | **MERGE** into Feeds, redirect to `/feeds/#stix`. The files stay |
| 31 | About `/about/` | 1 | `render_static_doc` :7919, text built at :15230 to :15262 | Menu, footer, the AI line | yes | What is this, and can I trust it | **KEEP**, under "More", new text (§ 5) |
| 32 | Documentation `/about/docs/` | 1 | as 31, at :15285 | About and the documents (94) | yes | Cannot be said: it repeats a list About already has | **MERGE** into About (45 words) |
| 33 | One document `/about/docs/<name>/` | 10 | as 31, at :15301 | About, 32, other documents | yes | How one part of the platform works | **KEEP**, linked from About as "deep dives" |
| 34 | Decision records, list | 1 | as 31, at :15323 | Documents and records (79) | yes | Why the rules are what they are | **KEEP**, linked from About |
| 35 | One decision record | 75 | as 31, at :15323 | The list, documents | yes | Why one rule is what it is | **KEEP**, out of the index. **REMOVE** the template `0000-template`, which no page links to |
| 36 | Measurements, list | 1 | as 31, at :15323 | 7 pages | yes | Pick a measurement | **MERGE** into About, beside the documents (51 words) |
| 37 | One measurement | 6 | as 31, at :15323 | The list, one from Operations | yes | What one internal cost or quality study found | **KEEP**, out of the index |
| 38 | Prompts, list and prompts `/about/prompts/…` | 1 + 10 | as 31, at :15359 and :15375 | About. The footer links one ("Verification policy") | yes | What the agents are told to do | **MERGE** the list into About (77 words). **KEEP** the prompts, out of the index |
| 39 | Prompt changelog | 1 | as 31, at :15390 | 4 pages | yes | How the prompts changed | **REMOVE** the full text from the site: 157,439 words, 1.3 MB. Keep the newest 20 versions at the same address, with a link to the file in the repository |
| 40 | Not found `/404.html` | 1 | built in `main()`, at :15544 | Any wrong address | noindex | Get me back on track | **KEEP** |

### Redirect stubs (`render_redirect_page` build:11273, all `noindex`, none in the sitemap)

| # | Old address | Files | Goes to | State |
|---|---|---|---|---|
| S1 | `/cves/<id>/` | 2,241 | `/entities/<id>/` | KEEP |
| S2 | `/topics/<key>/` | 2,217 | `/entities/<key>/` | KEEP |
| S3 | `/entries/<old>/` of a folded duplicate | 181 | the surviving finding | KEEP. 15 links on run pages still point to a stub: link the survivor |
| S4 | `/live/` | 1 | `/` | KEEP |
| S5 | `/cves/`, `/stream/` | 2 | `/vulnerabilities/`, with the query | KEEP |
| S6 | `/topics/`, `/threat-map/` | 2 | `/entities/`, `/threat-model/` | KEEP |
| S7 | `/about/docs/cost-and-quality-v4.26/` | 1 | its new address | KEEP |

All stubs together weigh 2.2 MB, so there is no reason to drop any.

### Count of proposals

| State | Rows |
|---|---|
| KEEP | 1 to 7, 9, 10, 13 to 20, 22, 24 to 29, 31, 33 to 35, 37, 38 (the prompts), 39 (shortened), 40 |
| MERGE | 8 into 6, 11 into 13, 21 and 23 into 19, 30 into 29, 32, 36 and the list of 38 into 31 |
| REMOVE with a redirect | 12, the template in 35, the full text of 39 |

**What it saves.** 342 pages become redirects (130 + 181 + 24 + 6 lists + 1 template). The work it saves is larger than the bytes: six list pages less to design.

---

## 2. Judgement per kind

From the structure, by the questions of the design critique: does the first screen do the page's job, is the way on clear, is the order right. What `review/site.md` already lists is not repeated.

| Page | Severity | What is wrong | What to do |
|---|---|---|---|
| Live | Moderate | 53 buttons and 43 filter chips in the HTML for 6 findings. 100 words of explanation and links under the feed | Filter closed, explanation in one closed block |
| Finding | Critical | The facts strip and the side column say the same things (review § 5). Long and short title under each other | One place per fact |
| Vulnerabilities | Moderate | Good first line. Six status chips and four menus stand before the first row | Search and status first, the rest behind "Filter" |
| Entities | Critical | 4,174 links in one page, 1.66 MB. The script shows 100 at a time, the file still carries all. Two ways to a CVE | Leave out the CVEs |
| ATT&CK | Critical | 6,425 links and 1.58 MB. The grid is as wide as its columns (`min-width: max-content`, `styles.css:2727`), so the phone scrolls it sideways | Load the detail of a cell on demand, a list by tactic on the phone |
| Archive | Moderate | 227 days with full headlines on one page, 9,758 words | Months, folded |
| Changes | Moderate | Seven days open and "Earlier days" folded, which is right. The folded part still makes the page 535 KB with 84 closed blocks | Load the earlier days on demand, or link the day pages |
| Hunt | Moderate | 7,991 words before a filter is used. 1,425 links, 1,143 chips | One line per finding, detail in the row |
| Graph | Minor | Starts empty with six examples, which is right. Not seen on a phone | Look at the picture first |
| Trends | Moderate | See review § 6 | Baseline and labels |
| Threat model | Critical | 12 tables, 959 links, 3,137 words | See review § 7 |
| Sources, one source | Minor | Internal fetch notes on a public page | Remove |
| Operations | Moderate | 7,741 words, 857 KB, four tables | Newest 20 runs, the rest on demand |
| Topic, region, sector | Minor | A bare list of titles, up to 728 lines, without the facts a feed row has | Use the feed row |
| Feeds, STIX | Moderate | Two pages for one job. STIX opens with 76 words of format detail | One page, one table: what, format, address |
| About | Critical | Opens with 21 links to internal documents. The first sentence that says what the site is comes after them | § 5 |
| 404 | Works well | Says what happened, offers four ways on, names a CVE that was asked for | Keep |

**True for many pages.** Two body classes give two widths: `reading` for live, days, changes, findings and documents, none for every other page. A reader who goes from a finding to its product changes width. Three words for the line under a title in the CSS (`vsub`, `subtitle`, `help`) carry the same role.

---

## 3. Old addresses

**In the build:** the stubs S1 to S7. Old addresses with a hash (`#/cves/…`) are turned into paths by `assets/js/spa-redirect.js` on the home page.

**Not in the build, so they end on the 404 page.** Nothing in the built site links to them: no page, feed, JSON file or `llms.txt` holds one. `_remap_repo_link` (build:1012) rewrites them inside old texts. Only outside links and bookmarks can still carry them. The dates come from the git history of `site/build.py`.

| Old address | Known pages | Retired | Proposed target |
|---|---|---|---|
| `/briefs/<date>/` | 59 | 2026-07-06 (c93b602c0) | `/daily/<date>/`, which exists for all 59 |
| `/briefs/`, `/brief/` | 2 | 2026-07-06 | `/daily/`, `/` |
| `/briefs/weekly/<week>/`, `/weekly/<week>/` | 8 weeks as files, more were rendered until August | 2026-08-27 (4dafd804e) | `/daily/`, with one sentence that the weekly edition ended |
| `/briefs/weekly/`, `/weekly/` | 2 | 2026-08-27 | `/daily/` |
| `/feed-weekly.xml` | 1 | 2026-08-27 | A feed cannot redirect on a static host. Write a feed with one item that names the new address, or leave it |
| `/feed-healthcare.xml`, `-finance`, `-energy`, `-ot-ics`, `-defense`, `-telco`, `-education` | 7 | 2026-08-29 (589cec6d9) | As above |
| `/data/threat-map.json` | 1 | 2026-12-25 | None. It lived for one version |

**Folders without a page.** `/entries/`, `/runs/`, `/data/` and `/misp/` answer 404. A reader who shortens an address lands there. `llms.txt` names `/entries/YYYY-MM-DD/slug/`, which invites it. Redirect `/entries/` to `/daily/`, `/runs/` to `/ops/`, `/data/` and `/misp/` to `/feeds/`.

---

## 4. Files that are not HTML

"Linked" counts HTML pages that name the file, documents excluded.

| File | Writer (build:) | Size | Who links to it |
|---|---|---|---|
| `feed.xml`, `feed-items.xml` | `build_daily_feed` :10654, `build_items_feed` :10847 | 1.8 MB, 326 KB | The head of every page, Feeds |
| `feed-signal.xml`, `feed-public-sector.xml` | `build_signal_feed` :10922, `build_sector_feeds` :10870 | 377 KB, 370 KB | Feeds only |
| `stix/recent.json` | `write_stix_outputs` :10957 | 3.6 MB | The head of every page, Feeds, STIX |
| `stix/bundle.json`, `entities.json`, `sector-public-sector.json`, `extension-schema.json` | same | 11.2 MB, 1.3 MB, 7.0 MB, 2 KB | STIX page only |
| `entries/…/index.md` (1,319) | `main()` :14948 | as the source | Its finding, `llms.txt` |
| `entries/…/stix.json` (1,319) | :11079 | | Its finding, `llms.txt` |
| `attack-layer.json` beside findings and entities (4,657) | `entry_navigator_layer` :13263, `attack_navigator_layer` :13204 | | Its page |
| `attack/layer-7d.json`, `-30d`, `-all` | `window_navigator_layers` :13301 | 30 to 291 KB | ATT&CK, Hunt (7 and 30 days), Feeds |
| `misp/manifest.json`, `hashes.csv`, 1,319 events | `write_misp_feed` :11091 | 2.5 MB, 896 KB | Feeds names the manifest |
| `data/actions.json`, `alerts.json`, `changes.json`, `hunts.json`, `threat-model.json`, `cves.csv` | :15579 to :15608 | 113 KB to 750 KB | Foot of the live page, Feeds, partly their own page |
| `data/briefbook.json`, `cves.json`, `cve-history.json`, `cve-stream.json` | same block, :15152, :15165 | 5.3 MB, 1.3 MB, 1.8 MB, 3 KB | Feeds. `cve-stream.json` is marked deprecated in `llms.txt` |
| `data/vulns/index.json`, `decided.json`, `on-file.json`, `older.json` | :15164 | up to 492 KB | Vulnerabilities, Feeds (index), `llms.txt` |
| `data/graph.json`, `attack.json` | :15612, :15615 | 6.8 MB, 916 KB | Their page, Feeds |
| `data/timeline.json`, `graph-names.json`, `search.json`, `site.json` | :15583, :15618, :15659, :15671 | 1.8 MB, 470 KB, 2.9 MB, 1 KB | Scripts of the site only. `llms.txt` names search |
| `data/build_manifest.json` | :15652 | 2.3 MB | **Nobody.** The build's own check reads it |
| `llms.txt` | `write_llms_txt` :14187 | 10.7 KB | Foot of the live page, Feeds |
| `robots.txt` | `write_robots` :14158 | 163 B | By convention |
| `sitemap.xml` | `write_sitemap` :14134 | 701 KB | The head of every page, `robots.txt` |
| `.well-known/security.txt` | `write_security_txt` :14167 | 436 B | By convention. It expires 2027-05-08 |

---

## 5. For D20: where the site explains itself

| Place | Words | What it says today |
|---|---|---|
| Line under the AI notice, every page (dismissable) | 14 | "AI-generated, no human review. Check critical claims against the linked source. How it works" |
| Footer, every page | 31 | Copyright, licence, five links, build id, "no cookies · cookieless aggregate analytics" |
| Live page, under the feed (`site.lede` in `config/branding.yaml:56` and the text after it) | 100 | What the site is, when a finding returns, the keys, ten data links |
| About | 4,839 | 92 words and 21 links, then the whole README |
| Documentation, Prompts, Measurements lists | 45, 77, 51 | Lists |
| Vulnerabilities: title line, then three closed blocks | 25, then 228, 126, 53 | The rules, the six sources, the limits |
| Changes, title line | 28 | |
| Day, title line | 19 | |
| Hunt, title line and "How to read this page" | 17 and 56 | |
| Archive | 16 | |
| Sources, title line, then a paragraph | 16 and 50 | The Admiralty scale |
| Entities | 15 | |
| Threat model, line and block | 14 and 38 | |
| Trends, line and block | 14 and 36 | |
| Feeds | 14 | The page itself has 998 |
| Operations, line and block, then notes above its parts | 11 and 56, then 58, 42, 23, 20, 18, 12 | |
| Graph, line and block | 10 and 95 | |
| ATT&CK, line and block | 9 and 96 | |
| STIX | 76 | Format detail as the first sentence |
| Topic, region, sector | 6 to 11 | A count, not a job |
| Finding | 0 | "B2 single-source" stands in the facts strip. What it means stands in the closed "Details" part |

**What the redesign should change**
1. About starts with an answer: what this is, how a finding is made in three steps, how far to trust it, and that this is a demo setup that fits any organization. About says "demonstration setup" today, but only inside the README text, far below the first screen. The README moves to its own place.
2. The live page carries no words of its own that say what the site is until the reader reaches its foot.
3. "How to read this page" is good and stands on six pages. Keep the pattern, at most 60 words.
4. Words to replace: "IOC-free", "source-linked", "act-now slice", "runtime prompts", "per-finding entries".

---

## 6. For D21: what a search engine sees

### Two corrections to `decisions.md` D21
- "181 entries say `noindex`" is wrong. Those are the redirect stubs of folded duplicates (S3). **Every one of the 1,319 findings is indexable and listed.** Of the 5,243 pages with `noindex`, 4,645 are stubs.
- The numbers moved with Wave 3: the sitemap has **6,306** addresses, and **193** lack `lastmod`.

### Defects
1. **`/stix/` is indexable but missing in the sitemap.** The page is written (build:15626) after the sitemap (build:15560). If it merges into Feeds, the cause still stays for the next page added there: write the sitemap last.
2. **193 addresses without `lastmod`:** 75 decision records, 47 topics, 15 sectors, 12 regions, 10 documents, 10 prompts, 6 sources, 6 measurements and 12 single pages (`/about/`, `/entities/`, `/ops/`, `/sources/` and others). Each is a call of `emit_html` without `lastmod=`. Make the argument required.
3. **The icon** is a `data:` address in the head (`FAVICON_DATA_URI` in `site/build.py`), and `/favicon.ico` is not built.
4. **Home page.** Title 56 characters, good. Description **300 characters, cut in the middle: "… Live now: 6"**. A result shows roughly the first 155, which end inside the list of organizations. The number changes with every run.
5. **Titles of findings are too long.** Median 115 characters, 1,318 of 1,319 over 60. They are the headline of the page without the site's name.
6. **Descriptions of findings** have a median of 280 characters, 1,307 of 1,319 over 160.
7. **1,091 of 1,092 product pages describe themselves with their own name** ("TanStack Start" for TanStack Start). Topic, region, sector, document and prompt pages stay under 70 characters.
8. **Two pages share the title "Vulnerabilities · CTIPilot"**: `/vulnerabilities/` and `/tags/vulnerabilities/`. All other titles in the sitemap differ.
9. 416 of the 563 findings with a CVE do not name the CVE id in their title. The CVE page does.

### Share of the sitemap and thin pages (under 150 visible words)

| Kind | In sitemap | Share | Median words | Thin | At most one finding linked |
|---|---|---|---|---|---|
| CVE page | 1,849 | 29.3 % | 462 | 205 (11 %) | 1,656 |
| **Finding** | 1,319 | **20.9 %** | 500 | 2 | |
| Product | 1,092 | 17.3 % | 214 | **389 (36 %)** | 847 |
| One source | 392 | 6.2 % | **85** | **276 (70 %)** | |
| One run | 310 | 4.9 % | 1,596 | 0 | |
| Incident | 230 | 3.6 % | 348 | 10 | 206 |
| Day | 227 | 3.6 % | 806 | 10 | |
| Actor | 209 | 3.3 % | 586 | 2 | 124 |
| Malware | 140 | 2.2 % | 630 | 1 | 122 |
| Tool | 136 | 2.2 % | 548 | 3 | 104 |
| Campaign | 129 | 2.0 % | 465 | 19 (15 %) | 103 |
| Decision record | 75 | 1.2 % | 348 | 1 | |
| Topic, region, sector | 74 | 1.2 % | 1,006 to 1,415 | 5 | |
| Report, trend, policy | 76 | 1.2 % | 218 to 330 | 13 | 63 |
| Documents, prompts, measurements | 26 | 0.4 % | 2,396 to 2,806 | 0 | |
| Prompt changelog | 1 | | 157,439 | | |
| Single and list pages | 21 | 0.3 % | | 5 lists | |
| **All** | **6,306** | | | **941 (15 %)** | |

**The only kind that is thin as a whole is the source page** (median 85). Thin outside the sitemap: entities without a finding (35), merged entities, CVEs only named, dropped CVEs. All carry `noindex` already.

### Proposal: which kinds stay in the index

| Decision | Kinds | Addresses |
|---|---|---|
| Stay | Live, findings, days, archive, changes, Vulnerabilities, Entities, ATT&CK, Hunt, Threat model, Trends, Graph, Feeds, Sources (the list), About, documents, the list of decision records, topics, regions, sectors | about 1,644 |
| Stay from 150 words up | CVE pages | 1,644 of 1,849 |
| Stay from 150 words and two findings up | Actor, product, malware, tool, campaign, incident, report, trend, policy | 440 of 2,012 |
| Leave (`noindex, follow`) | One source, one run, Operations, decision records, prompts, measurements, the changelog, the rest of the entities | 2,578 |

That leaves **about 3,730 addresses**, and findings are 35 % of them instead of 21 %. The reason for the rule on two findings: a page of an entity with one finding repeats that finding's "Affected", "Detect" and "Decide" word for word (example `/entities/product:exim/`), so it competes with the finding. The CVE pages repeat too, but they carry the CVE id in the title, which most findings do not. When finding titles start with the CVE id (`design-system.md` § 9), measure again.

The softer rule, 150 words only, leaves 4,863 addresses and findings at 27 %. **This is a judgement, not a measurement.** Nobody can read from outside why Google holds one page, and fewer addresses do not guarantee more in the index.

---

## 7. The page writers as technical debt

Priority = (impact + risk) x (6 - effort), each 1 to 5.

| # | Item | Type | Impact | Risk | Effort | Priority | When |
|---|---|---|---|---|---|---|---|
| T1 | `lastmod` is optional in `emit_html` (build:14833), so 193 pages lack it unseen. Make it required | Code | 2 | 4 | 1 | **30** | With D21 |
| T2 | The sitemap is written in the middle of `main()`, and a page written later is lost (`/stix/`). Write it last | Code | 2 | 3 | 1 | **25** | With D21 |
| T3 | `index` in `emit_html` and `robots` in the page are two switches that must agree. They do today, and no check holds them together. One value per kind | Code | 3 | 4 | 2 | **28** | With D21 |
| T4 | No table of redirects. Stubs come from five places in `main()`, and the old briefs have none. One table, plus a test that each target exists | Architecture | 3 | 3 | 2 | **24** | First, the merges need it |
| T5 | `main()` holds page texts (About, three lists, 404) in 1,100 lines. Move each into a `render_` function | Code | 4 | 2 | 2 | **24** | With the page |
| T6 | Titles and descriptions are built in each writer without a length rule. One helper that cuts at a sentence | Code | 3 | 3 | 2 | **24** | With D21 |
| T7 | A merged entity is a page with an exception in `render_entity_page` (:12820). Make it a stub | Code | 2 | 2 | 1 | **20** | With T4 |
| T8 | Seven list pages with three ways to write them | Code | 3 | 2 | 2 | **20** | With the merges |
| T9 | Stale comments: `/briefs/` for the archive (:4618), `/brief/` (:3009, :3059) | Documentation | 1 | 1 | 1 | **10** | On the way |

Order of work beside the redesign: T4 and T7 first, then T1, T2, T3 and T6 with D21, then T5 and T8 page by page.

---

## 8. The screenshot script

`shots.js` in this folder. The table at its top has 55 rows: one address for each kind of real page, plus states (menu open, filter open, search open, a returning reader) and two forms of the 404 page. Redirect stubs have no picture.

```
node work/platform-review-2026-12-27/shots.js site/_site <out-dir>
node work/platform-review-2026-12-27/shots.js site/_site <out-dir> --only entry-tall-side,menu
node work/platform-review-2026-12-27/shots.js site/_site <out-dir> --list
```

- 223 pictures: 218 in Chromium and 5 in WebKit (phone, dark).
- A page longer than 16,000 px is cut there, because Chromium cannot draw more in one picture. `index.json` says so (`cut_at_px`) and gives the full height.
- 5 MB for 223 full pages would be 23 KB each, which full pages will not reach. For a set to commit use `--cap 2` and a lower `--quality`, or `--only`.
- Two locks keep test views away from the analytics: a route that aborts and counts, and a proxy that refuses what gets past it. A leak makes the script exit 1.
- After the redesign, a row whose address is gone takes another page of the same folder and says so. A state whose button is gone is reported as failed: name the new selector in `STATES`.

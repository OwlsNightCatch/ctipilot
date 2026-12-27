# Site facts for the redesign

State measured: build of 2026-12-27, cachebust `661a368319`. Nothing was redesigned and no tracked file changed.

Sizes: **phone** is 390 x 844 px, dark theme. **Desktop** is 1440 x 900 px, dark theme. Screenshots are in `/tmp/brief/shots/`, cut into readable pieces in `/tmp/brief/shots/parts/`. "CSS" means `site/assets/css/styles.css`, "build" means `site/build.py`. The measuring scripts are in `/tmp/brief/scripts/`.

Items marked **[bug]** are plain errors with one cause. Items marked **[design]** need a decision. Items marked **[text]** are wording.

---

## 0. The errors with one clear cause

| # | Page | What is wrong | Cause |
|---|---|---|---|
| B1 | every entry page, phone | The heading "DETAILS" breaks into "DETAIL / S" | CSS:443 `.view * { min-width: 0 }` lets it shrink, CSS:458 `overflow-wrap: anywhere` lets it break, CSS:4116 puts it in a flex row beside a 274 px text (build:5068). With `flex: none` on the heading it is one line (67 px wide, 27 px high, tested in the browser) |
| B2 | every entry page, desktop | The text column is **488 px** wide, not the 720 px the code asks for | CSS:3952 and :2898-2900 set 720 + 264 px. CSS:4051 comes later and forces `max-width: 800px` through `body.reading .view`. The entry page has both classes. The same selector list contains `body.reading:not(.entry-detail) .view`, so the entry page was probably meant to be left out. Came with commit 54e342041 (v4.161, 2026-12-26). **Read section 5 before you fix it** |
| B3 | CVEs, desktop | "None confirmed by its sources" prints over the "Fix" column. 35 of the first 50 rows at 1024, 1280, 1440 and 1920 px, 1,280 of all 2,241 rows | CSS:4138 `.cve-exp { white-space: nowrap }` with CSS:4281 `max-width: 17ch`. The text needs 188 px, the cell has 139. Text from `site/cve_history.py:417` `exploited()`. Shot `parts/cves-desktop-1.png` |
| B4 | CVEs, phone | The page grows from 6,658 to 9,487 px while you scroll, so the scroll bar jumps. Rows can be blank for a moment | CSS:3148 `contain-intrinsic-size: auto 56px`. A row on the phone is 167 px on average. Shots `cves-phone-end.png` (blank rows) and `cves-phone-scrolled-bottom.png` |
| B5 | Threat model, desktop | The four short lists stand under each other and leave two thirds of the width empty | build:7716 still writes `<div class="pivotband">`, but commit a7d8adf9c (v4.159) deleted the `.pivotband` grid from the CSS. `grep -c pivotband styles.css` prints 0 |
| B6 | Threat model | A sentence starts in lower case: "… in the last 30 days. **medium** needs 3 findings" | build:7721-7722, `.capitalize()` runs on the joined string, so only the first sentence gets a capital |
| B7 | Operations, phone | The Cost table is 5,247 px high for 20 runs. Each run id stands in a column of two letters over 12 lines ("20 / 26 / -1 / 2- …") | CSS:4262 `td .mono { overflow-wrap: anywhere }`, and `.ops-cost` (build:8900) has no CSS of its own. Shots `parts/ops-phone-3.png`, `ops-phone-end.png` |
| B8 | Landing, CVE page, stream | A wrapped facts line starts with a stray "·" | CSS:3893 draws the separator before each item (`.fx-line > span + span::before`). Shots `landing-phone.png`, `stream-phone.png`, `cve-page-dropped-phone.png` |
| B9 | Trends, desktop | Dates break as "2026- / 12-22" | build:8240 and :8256 write plain cells, CSS:1795 stops the break only for `td.mono` |
| B10 | Landing, light theme | The second date of a row ("new 2026-12-26") has a contrast of 3.77, the usual minimum is 4.5 | CSS:4089 `.row-w time + time { opacity: .85 }` |

---

## 1. Build

`python3 site/build.py`: exit 0, 1 min 08 s, no warning.

```
built … entries=1319 days=227 updates=1222 entities=4173 cves=1979 sources=392 … cachebust=661a368319 · writes=6979 skips=13223
site size: 393.3 MiB in 20202 files
```

## 2. The size riddle: solved

**The build's number is right. The 472 to 476 MB were disk usage (`du`), not file size.**

| How it is counted | Result |
|---|---|
| Sum of the file sizes, the build's way (`site_size()`, build:14359-14363, printed at :15778) | 412,417,254 bytes = **393.3 MiB** = 412.4 MB |
| `du -sb` | 412,417,254 bytes, the same |
| `du -sm --apparent-size` | 394 |
| **`du -sm`** (blocks on disk) | **488** |

The gap: each of the 20,202 files is rounded up to 4 KiB blocks (441.3 MiB), and 11,764 folders take 4 KiB each (46.0 MiB). Together 487.3 MiB. There are no hard links.

- **`du` numbers:** `work/platform-review-2026-12-25/wave6/G6.md:57` "476 MB (du -sm)", `wave6/spawn.R9.md:11` (`du -sh`), `wave6/R9.md:130` 472 MB, `ledger.md:343` 474 MB, `ledger.md:347` 476 MB, and `docs/audits/2026-12-25-platform-review.md:644` "The site has 472 MB".
- **File size numbers:** `docs/audits/2026-12-26-architecture-challenge.md:188` 382 MiB, `docs/audits/2026-12-26-platform-review.md:40` and `:134` 392.5 MiB.
- **Against the limit:** the deploy pushes the files as a git commit to `gh-pages` (`.github/workflows/deploy-site.yml:86-100`), so padding on this disk never gets there. That is my reasoning, the repo holds no GitHub text on how it counts. By file size the site is at 412 MB of 1,000 MB, about 41 %. The build warns above 700 MiB (build:14356).
- **Unit trap:** 393.3 **MiB** is 412.4 **MB**. Name the unit.

**Growth:** 41 to 56 MiB a month (`work/architecture-challenge-2026-12-26/lanes/I.md:33,37`, one slope from two builds). At that rate the 700 MiB warning is about 5 to 8 months away.

**What takes the space (MiB):** entities 172.6 (7,966 files), entries 105.4 (5,289), data 24.9, stix 22.0, runs 16.5, misp 12.5, daily 12.2, sources 7.4, everything else about 20. Entities and entries are 71 %. By kind: HTML 282.3 MB in 11,538 files, JSON 110.7 MB in 7,321.
- Entity pages for CVEs take 73.9 MiB, for products 49.5.
- 3,235 entity pages rest on a single entry and take 118 MB (`work/architecture-challenge-2026-12-26/findings.ranked.md:108`).
- The markup before `<main>`, the same on each page, is 98 MB in total.

---

## 3. Numbers per page

| Page | Phone: height, screens | Words in view | Targets under 44 px | Desktop: height, screens |
|---|---|---|---|---|
| Landing `/` | 2,620 px, 3.1 | 394 | 22 of 32 | 1,933 px, 2.1 |
| Entry, long side column | 2,683 px, 3.2 | 399 | 36 of 39 | 2,848 px, 3.2 |
| Entry, short text | 1,627 px, 1.9 | 169 | 22 of 25 | 1,309 px, 1.5 |
| CVE stream | 1,527 px, 1.8 | 229 | 17 of 17 | 1,247 px, 1.4 |
| CVEs | 6,658 px before scrolling, **9,487 after, 11.2** | 50 rows | 85 of 87 | 4,520 px, 5.0 |
| CVE page | 2,959 px, 3.5 | 373 | 34 of 39 | 2,068 px, 2.3 |
| **Threat model** | **19,311 px, 22.9** | **2,466** | 468 of 469 | 9,687 px, 10.8 |
| Trends | 5,113 px, 6.1 | 412 | 57 of 64 | 2,864 px, 3.2 |
| Operations | 9,950 px, 11.8 | 1,120 | 59 of 60 | 4,625 px, 5.1 |

Pages used: the long side column is `/entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins/`, the short text `/entries/2026-12-25/oberentfelden-utility-customer-data-copied-at-software/`, the CVE page `/entities/CVE-2026-103052/`. Text links inside sentences count as targets.

**True on every page**
- No page scrolls sideways as a whole. Tables wider than the screen sit in their own scroll box: 1 on Trends, 4 on Operations.
- **[design] Small targets.** Top bar buttons 40 px high (CSS:4083, 4317), search and menu 40 x 40 (:4078), close button of the AI bar 36 x 32 (:4323), chips and share buttons 40 (:4317), jump chips 34 (:3381), "How to read this page" 28 (:4063), landing time window 32 (:4320).
- **[design] Many text styles on one page:** 13 on the landing page, 12 to 15 on an entry, 14 on a CVE page, 17 on the threat model, 18 on Operations. The scale has 6 sizes (CSS:54), two more slip in: 13.5 px (inline code) and 17.55 px (h3 in the trend panels).
- **[design] Two fonts without a clear rule.** "Back to the live brief" is mono, "← CVEs" on other pages is sans. The footer is mono and 211 px high on the phone.
- **[design] Two page widths on desktop.** Landing, stream and entry pages are 800 px wide, pinned left, with about 427 px empty on the right (CSS:4051). List pages are 1,228 px wide. Going from page to page the text jumps.

---

## 4. Defects per page

### 4.1 Landing (`render_live_brief_page` build:4304, rows `render_feed_row` :3621, facts `render_facts_line` :3530)
Shots `landing-phone.png`, `landing-desktop.png`.
1. **[design]** Each finding carries 2 to 3 lines of small facts on the phone: a facts line that wraps, then a mono date line. The facts compete with the headline.
2. **[bug]** Stray "·" at a line start (B8). The CVE id sits a few pixels lower than its neighbours (CSS:4322, `inline-block` with 4 px padding).
3. **[text]** "Live" stands three times at the top: the tab, "Live threat brief", "Live last run …".
4. **[text]** "B2 single-source · victim disclosure" is not explained where it stands.
5. **[text]** The closing paragraph "Read the signal, not the noise. CTIPilot is…" has 60 words, on top of the AI bar and the footer.
6. The first finding starts at 303 px of 844.

### 4.2 Entry page (`render_entry_page` build:5319, side column `render_entry_rail` :4835, facts `render_fact_strip` :5079)
Shots `entry-long-side-*.png`, `entry-short-body-*.png`. "DETAIL / S" is in `entry-long-side-phone-end.png` and `entry-short-body-phone.png`.
1. **[bug]** B1 and B2. The line under "DETAILS" is only as wide as the word.
2. **[design]** Two titles under each other: the headline, then the long title (`.etitle-long`, build:5384).
3. **[text]** "+2" or "+3" beside "CVSS 9.8" can be read as part of the score. It means more CVEs.
4. **[design]** Facts are bold 15 px, but a value over 60 characters is regular and smaller (`FACT_BOLD_CHARS`, build:5076), so one strip has two looks.
5. **[design]** Boxed citation numbers of 15 x 22 px interrupt the lines: 13 on the long page, 10 of them in the 76 words of "Affected".
6. **[text]** The AI notice stands twice, in the bar and under the sources.
7. "What happened" starts at 771 px of 844, so the first screen has no text of the finding, only title, facts and tasks. Tasks start at 327 px.

### 4.3 CVEs (`render_cve_list_page` build:6333)
Shots `cves-phone.png`, `parts/cves-desktop-1.png`.
1. **[bug]** B3 and B4.
2. **[design]** On the phone the first CVE stands at 680 px of 844. Before it come 44 words of intro and 13 chips in 6 lines. "Exploited" sits in the row of the years, and two chips ("All" and "All states") are lit at the same time.
3. **[design]** One CVE takes 5 to 7 lines on the phone (167 px on average), so about five fit on one screen.
4. **[design]** The chip "Published entry" is on most rows (1,646 of 2,241), so it says little.
5. **[bug]** The fix is cut at 60 characters ("no Windows update as of…", `_clip_words(fixed, 60)`, build:6380). The full text is only in a hover title, which a phone does not have. Drop notes are cut too.
6. Counts, useful for a merged page: 2,241 in all. 2026: 2,030. 2025: 91. 2024: 29. 2023: 28. 2022: 14. Older: 49. Exploited 461. Published entry 1,646, named in an entry 323, dropped 272, came back 33.

### 4.4 CVE stream (`render_stream_page` build:6499, body `site/cve_stream.py:494` `render_body`)
Shots `stream-phone.png`, `stream-desktop.png`.

**The page was empty in every version so far.** All 4 committed states of `state/cve_stream.json` (2026-12-26 to 2026-12-27) hold 0 leads. So what a reader sees is only explanation:
1. **[text]** 51 words of intro (cve_stream.py:499-503).
2. **[bug]** A status line of 6 parts that wraps to 3 lines on the phone and starts lines with "·" (cve_stream.py:534-536).
3. **[design]** A table with one row (2026-12-27, 2 reads, 344 records, 0, 0, 0). Its 5 headers wrap to 3 lines (`_reads_table`, :405).
4. **[design]** "Leads of 7 days" over "No lead in the last 7 days." with 34 px of empty space above and below (`.feed-empty`, CSS:3907).
5. **[design]** "Critical flaws at unknown vendors 6": six lines "<vendor> 1 flaw, id not kept". No id, no link, nothing to act on (`_unknown_section`, :430).
6. **[text]** "What this page cannot show" with one bullet.

With leads the page gets longer, not shorter: `_lead_row` (:346) prints name, quoted title, CVE line, rule and outcome per lead, and then "The rules in full" (:557).

### 4.5 One CVE's page (`render_entity_page` build:12689, `render_block` site/cve_history.py:367)
Shots `cve-page-phone.png`, `cve-page-dropped-phone.png` (a dropped CVE, short and clear, 1,168 px high: a good model for the simple case).
1. **[design]** Ten facts in the strip: Exploited, Fix, CVSS, Affected, Attacker needs, Triage, Findings, Priority, Sectors, Changed.
2. **[design]** The title of the one finding stands 4 times (Do now, "From …", Triage history, Findings). "Affected" stands twice. "Published entry since 2026-12-26" stands twice, the date about 7 times.
3. **[design]** Three kinds of folds: ▶ at 18 px, ▶ at 15 px, and "+" at the right edge.
4. **[text]** The finding's row says "1 of 2 exploited", the page says "None confirmed". Both are right (the other CVE is the exploited one), but it reads as a contradiction.
5. **[text]** Badge "INCL. SINGLE-SOURCE FINDINGS" and the box "Named together with it" are not explained.

### 4.6 Operations (`render_ops_page` build:8908)
Shots `ops-phone.png`, `parts/ops-phone-1.png` to `-4.png`, `parts/ops-desktop-*.png`.
1. **[bug]** B7: 5,247 of 9,950 px of the phone page are the Cost table.
2. **[design]** Four tables are wider than the phone: 520 px twice, 668 px (Cost) and 882 px (Run log) in a box of 362 px. The "Failing" table has one row that is 218 px high, because its long last column is out of view.
3. **[design]** Eight number tiles and more than five small charts without axis, scale or labels (build:8406-8535, :9692). One outlier ("max 198h 11m") flattens the duration chart.
4. **[design]** The ring chart, its legend and the model table show the same numbers. Sonnet 5.5 and Sonnet 4.5 have the same red.
5. **[text]** "256 intel · 21 weekly (legacy) · 33 audit" stands twice (build:8951). "all 391 sources" (build:9590) beside 392 sources in the build line.

---

## 5. Side column of the entry page

Measured on all **125 December entry pages** at 1440 px (`scripts/rail.js`, results in `rail.json`, elements `.entry-main` and `.erail`).

- **The side column is taller on 41 of 125 pages (33 %).** The earlier review said 40 of 121 (`work/platform-review-2026-12-25/ledger.md:343`).
- On those 41 the middle excess is 165 px, the worst 740 px (one-operator-mass-exploits…: text 1,389, side 2,129). More than 200 px on 20 pages, more than 450 px on 5.
- Next worst: cve-2026-103052-rsa… 540, hpe-central… 516, zimbra… and authentik… 498.

**Warning: fixing B2 alone makes this worse.** With the intended 720 px the text gets shorter, and the side column is taller on **90 of 125 pages**, middle +146 px, worst +1,019 px. Fix both together.

**What takes the height on the 41 pages:**

| Block | Share | Middle height | Pages still too tall without it |
|---|---|---|---|
| CVEs | 27.9 % | 560 px, up to 909 | 7 |
| Assessment | 21.1 % | 302 px | 9 |
| ATT&CK techniques | 13.9 % | 151 px, up to 627 | 20 |
| Builds on | 6.9 % | 202 px | 33 |
| Entities | 6.2 % | not measured | not measured |
| Regions and Sectors | 5.8 % | not measured | 26 |
| Affected products | 2.8 % | not measured | not measured |

The rest is headings and gaps. Without Assessment and ATT&CK together, 3 pages stay too tall.

- The CVE block is what sets these pages apart: 434 px on average on the 41, 179 px on the others. Assessment is the same on both (329 and 327 px).
- The side column **repeats the fact strip** at the top: CVE id, CVSS, exploited, fix, what the attacker needs, confidence, product.
- The limits are constants: `_RAIL_CVE_CARDS = 2`, `_RAIL_CVE_FOLDED = 6`, `_RAIL_ENTITIES = 8`, `_RAIL_REFERENCES = 3`, `_RAIL_FACT_CHARS = 110` (build:4828-4832), `RAIL_TECHNIQUES = 8` (:5073).
- On the phone the column is folded under "Details". Opened, it adds 2,060 px on the long page.

---

## 6. Trends (`render_trends_page` build:8076, cards :8150-8175, line drawing `_ops_svg_sparkline` :8370-8403)
Shots `trends-phone.png`, `trends-desktop.png`, `parts/trends-*.png`.

**One card, read out:** "Public-sector. **14**. was 12, **32** so far this week. 112 in 12 full weeks."
- The big number 14 is **last** week (2026-W51), not now. "was 12" is the week before. 32 is this week, not over yet. 112 is the sum of the 12 weeks in the line.

**Why it confuses**
1. **[design]** Three numbers from three periods, and the biggest is not the newest. No label says "last week".
2. **[design]** The line does not contain this week. It ends at 14 while the bold text says 32. The last point of the line is a **full** week, so a half week is not the problem.
3. **[design]** Each line has its own scale from its lowest to its highest week (`vmin`, `vmax`, build:8380-8389). The lowest week lies on the floor of a filled area and looks like zero. Public-sector's lowest is 4, Supply-chain's is 2.
4. **[design]** Two cards cannot be compared by eye: 2 findings on one card can be as tall as 12 on the next.
5. **[design]** No axis, no week names, no values. The line is 151 x 28 px on the phone. Its only label is for screen readers.
6. **[text]** One finding can count in several themes. The page does not say so.
7. **[design]** The table "Week by week" repeats the cards. On the phone it is 520 px wide in a box of 362 px, so W44 to W48 show and the newest weeks (W49 to W52) are out of view.
8. **[design]** Cards on the phone have three heights (174, 193, 214 px), the numbers do not line up, and the seventh card stands alone.
9. **[design]** Different time windows side by side: 30 days for names, 28 days for techniques.
10. **[design]** "New names" has 12 rows, and each says "Findings 1".
11. **[bug]** B9, the broken dates.

Values, W44 to W51 and then W52 so far: Ransomware 3 4 3 1 2 0 2 2, 1. Exploited 8 6 9 11 8 5 12 10, 13. Public-sector 8 8 5 11 9 4 12 14, 32. Supply-chain 5 4 7 5 4 2 2 6, 10. AI-abuse 2 7 4 4 8 3 1 4, 7. Switzerland + Europe 10 7 5 8 8 5 10 10, 13. Nation-state 4 3 4 5 1 1 2 0, 0.

---

## 7. Threat model (`render_threat_model_page` build:7258-7766, CSS:3771-3838 and 4266-4270)
Shots `threat-model-phone.png`, `threat-model-phone-end.png`, `threat-model-desktop.png`, `parts/threat-model-*.png`.

**2,466 words on 22.9 phone screens, 959 links.** The seven tables are 16 of the 22.9 screens.

| Part, in order | Words | Phone screens |
|---|---|---|
| Title, help, jump chips | 33 | 0.3 |
| Events (1) | 132 | 1.0 |
| Landscape, intro | 32 | 0.2 |
| Short lists: exposures, techniques in our sector, incidents here, actors and tools | 133 | 1.0 |
| What is moving | 179 | 0.8 |
| How well it does, and what it does not know | 187 | 0.8 |
| Table: exposures (135 ranked, 10 shown) | 271 | 2.5 |
| Table: techniques in our sector (379) | 281 | 2.4 |
| Table: incidents here (9) | 212 | 1.7 |
| Table: access vectors (11) | 245 | 2.0 |
| Table: product classes (25) | 349 | 2.6 |
| Table: techniques (443) | 244 | 2.1 |
| Table: actors and tools (93) | 349 | 2.7 |
| Organization | 88 | 0.7 |
| Not filled in yet | 147 | 0.8 |
| How it is made | 185 | 0.8 |

**What repeats**
1. The four short lists are the first five rows of the tables of the same name (`_LANDSCAPE_GLANCE`, build:7247).
2. "What is moving" repeats the Trend column of the tables.
3. An exposure is a product class with an access vector, so that table overlaps the two tables of those names. The two technique tables overlap too.
4. "Exploit Public-Facing Application" stands in nearly every exposure row, "(public sector)" in every row of the sector's techniques.
5. "No attack surface is configured" twice (build:7525, :7528). "Nothing is scanned" twice (:7548, :7752).

**What clutters**
1. **[bug]** B5 and B6.
2. **[design]** On the phone a row is 6 to 8 lines, and the rank number stands alone on its own line (CSS:4267-4269).
3. **[design]** Evidence links are bare dates ("2026-12-17 2026-09-28"). A reader cannot tell what is behind them.
4. **[text]** Internal names on a public page: `EVT-2027-wef-davos`, `attack_surface`, `config/org-profile.yaml`.
5. **[text]** Dense bullets: "How well it does" 79 words with "43 of 64 (67 %)", "Rising" 76 words.

---

## 8. Navigation

- **Top bar, all sizes** (build:2009): Live, Daily, Changes.
- **Desktop, second row** (`_subnav_html` build:2027): Entities, Graph, **CVEs** (3rd), **CVE stream** (4th), ATT&CK, Threat model, Hunt, Sources, Trends, Operations, then Feeds and About on the right.
- **Phone menu** (`_more_menu_links` build:2072): the same ten with grey hints, **CVEs "tracked"** and **CVE stream "leads, not reviewed"**, then About, Feeds and data, STIX bundles, GitHub, Theme and two display switches. It is 938 px high and 787 px are visible (`menu-phone.png`, `menu-phone-scrolled.png`).
- **[text]** Hints like "analysis", "curated", "2.1" explain nothing. Search is there twice (bar and menu). "Feeds" on desktop is "Feeds and data" on the phone. STIX is only in the phone menu.
- **[design]** The menu shows CVEs and CVE stream as equals, the breadcrumb makes the stream a child of CVEs (build:6513). Both pages show what was dropped.

**To merge the two, these places name them:**

| Place | Where |
|---|---|
| Menus | build:2037-2038, :2081-2082 |
| Intro of the CVEs page | build:6439 |
| Breadcrumbs | build:6493, :6513, :13117 |
| Threat model text | build:7861 |
| llms.txt | build:14317-14318 |
| Page writers | build:15228-15239 |
| 404 page | build:15606 |
| Landing "All leads" | `site/cve_history.py:513` |
| Entries that a rule admitted | `site/cve_stream.py:491` |
| Data file `data/cve-stream.json`, with the page address inside | `site/cve_stream.py:225`, build:54 |
| Sitemap | `/cves/` and `/stream/` are both in it |

The old address `/stream/` needs a redirect. `/live/` already has one.

---

## 9. Checks that exist

- `node site/browser_check.js site/_site`: **84 passed, 0 failed**, run today on this build. So the check is green while B1 to B10 are on the site.
- It tests filter panels, tables that hide columns, sideways scroll, tasks before facts, the analytics script, filters in the address, and script errors, at widths from 360 to 1440 px.
- It does **not** test: text over text in a cell, a word broken in a heading, target size, text length, contrast, page height, blank rows.
- `site/test_build.py:4366-4370` runs it on a small test store and skips it (exit 77) without Playwright or node. **No workflow** under `.github/workflows/` runs either of them.
- **Contrast:** nothing checks it. I measured all visible text of the 8 pages in both themes (`scripts/contrast.js`). Dark: everything reaches 4.5, except the switched-off "‹ Prev" button on Operations (3.41). Light: that button (2.43) and B10 (3.77).

---

## 10. Found on the way

- **A product is registered twice:** `product:microsoft-iis` and `product:microsoft-internet-information-services` (`entities/registry.yaml`, around line 9669). Both show in "Most active" on Trends, so their counts are split.

## Not covered

- Only 125 December pages were measured for the side column, not all 1,319 entries.
- Measured in Chromium with an iPhone-sized window, not in Safari on an iPhone.
- The filter panel, the graph, Hunt, Sources, ATT&CK, Daily and Changes were not looked at.
- In `cves-phone-overview.png` the top bar stands in the middle of the picture. I did not find out if that is the screenshot or the page, so it is not listed as a defect.

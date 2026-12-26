# RU2: phone and tablet review (2026-12-26)

Read-only. Chromium with touch and mobile emulation at 360x740, 390x844, 430x932 and 768x1024, dark theme, light theme sampled, landscape 844x390 sampled. 34 page types measured at every width. Not a real device: Safari toolbars, the iOS zoom on focus and real network speed are not reproduced. All outside requests were blocked.

**Count: 3 broken, 9 major, 10 minor. No page scrolls sideways at any of the four widths.**

## The twelve changes, in order

1. Let the filter panel show all of its filters on a phone (B1).
2. Give the CVE table a readable title column from 640 to 1,000 px (B2).
3. Give the "Details" fold on an entry a marker and a name that says what is inside (B3).
4. Name the product first in an updated row, and give it the facts line every new row has (M1).
5. Let search results wrap to two or three lines on a phone (M2).
6. Cut the fixed head: 212 px before the first word on every page (M3).
7. Keep the header reachable on long pages (M4).
8. Put the tool before the manual on Graph, Hunt, ATT&CK, Operations and the run page (M5).
9. Page or cap the long lists: Entities 370 screens, CVEs 183, Hunt 148 (M6).
10. Fold sources and threat model tables into stacked rows below 640 px, as the CVE index already does (M7).
11. Raise tap targets: citations, filter chips, data links (M8).
12. ATT&CK: open the technique next to the matrix, not 1,250 px below it (M9).

## Broken

**B1. Landing filter panel is cut off, 360 to 430 px.** `shots/RU2/filter-390.png`. The panel holds 763 px of controls (845 px at 360) and shows 358. `.filterbar.inline.open { max-height: 360px }` in `site/assets/css/styles.css` line 733, with overflow hidden. A swipe inside it does not move it. All but two topic filters and every region filter (Switzerland and DACH among them) cannot be reached by touch, at 360 the whole topic group too. At 768 the panel fits. The filter on a day page cuts its region group at 390 the same way (407 px of content, 358 shown). Cost: a responder on a phone cannot narrow to Switzerland or ransomware and gets no hint that the choice exists. Fix: below 640 px set `max-height: none` on the open state. Put Criticality, Kind and Region first, and fold the 24 topics under "Topics (24)". That brings the panel to about one screen.

**B2. CVE index is unreadable from 640 to about 1,000 px.** `cves-table-768.png`. The title column is 58 px wide and breaks inside words ("Word / Pres / s"). The first row is 520 px high, the page is 1,277 screens at 768. Still poor at 1024 (title 107 px, row 215 px). Cost: the CVE index is useless on a tablet in either orientation. Fix: use the stacked phone row, which is good, up to 1,000 px. Above that give the title `min-width: 260px`, drop `overflow-wrap: anywhere` there, and drop the "First seen" and the coverage column before the title shrinks.

**B3. The "Details" block of every entry looks empty on a phone.** `entry-details-fold-390.png`. Below 720 px it is a closed fold without a triangle, count or hint, so the page seems to end with a heading over nothing. Behind it stand the affected products, the confidence reason, the ATT&CK techniques, the entities and the downloads. The two folds above it (Quoted evidence, Sources) do have a triangle. Fix: same summary style as those two, and a label such as "Products, techniques, confidence, downloads".

## Major

**M1. The most important row on the landing page does not say what it is about.** `landing-390.png`. In an updated row the change comes first and the product second, in 13.5 px grey. The one critical row today reads "Fix changed. Hotfix 15.1.2.2 is out and is the only version that closes the flaw", and the name SEPPmail stands below it in small grey text. Two rows further down read "Exploited in December: webshell files were stored" and "Exploited since 19 August", with no product in the lead. These rows also lack the CVE, exploited, fix and task count line that a new row has, so a critical update shows less than a notable new finding. Fix: headline first at the normal 17 px weight, then the change label and sentence, then the same facts line. Text and data exist already.

**M2. Search results cannot be told apart on a phone.** `search-netscaler-390.png`. Title and summary are cut to one line each. Six of the first eight results for "netscaler" are "CVE-..., Citrix NetScaler" plus a few letters. The kind label takes a line of its own, so each result costs 82 px for about 40 characters. Fix: title wraps to three lines below 640 px, kind and date share one small line under it, the summary line goes. Use the short headline of the landing row, not the long entry title.

**M3. A quarter of every first screen is head.** Header 60, view switch 64, AI notice 54, gap 34: the first word stands at 212 of 844 px, and the first finding on the landing page at 403 (48%). At 360x740 it is 56%, and in landscape no finding fits (`landing-landscape-844.png`). With the notice dismissed the first finding stands at 350. The first screen shows one critical, one full high and the title of a second high. Fix: put the logo, a compact Live / Daily / Changes switch and the two icons on one 56 px bar from 390 up (drop the word mark, keep the sign), make the AI notice one line ("AI-generated, no human review. How it works"), cut the gap to 16. Gains about 120 px. The AI notice stays, it is an invariant.

**M4. Long pages have no way back.** The header scrolls away below 861 px (`.topbar { position: relative }`, line 4138) and there is no "to top" link. On the 7 day brief (18.5 screens), Hunt (148) or Changes (11.4), menu and search are gone after one swipe. Fix: the 56 px bar of M3 sticks, and hides on scroll down and returns on scroll up. Without script, plain sticky is good enough at 56 px.

**M5. The manual stands before the tool.** `graph-first-390.png`, `hunt-390.png`. Graph has about 20 lines of prose, the drawing starts at y=940. A reader who comes from an entity page (`?focus=actor:clop`) lands on the prose and sees no graph, because the page does not scroll to it. Hunt has about 13 lines before the filter, Operations 8, a run page 10, ATT&CK 13, Feeds 15. Fix: one sentence under each title, the rest in a fold "How to read this page". With `?focus=` scroll the drawing into view.

**M6. Index pages are endless.** Screens at 390: Entities 370, CVEs 183, Hunt 148, Region Europe 71, Daily 69, Operations 57, Run 53, Tag 48, ATT&CK 44, Sources 38. Tag and region pages have no filter at all. On Hunt the High group starts at screen 16 and Notable at 73, with no jump links. Fix: render the first 50 rows and a "Show 50 more" button, the filter still searches all rows (it answers in about 0.1 s at a quarter of the CPU speed). Hunt: jump chips Critical 16, High 60, Notable 86, Routine 3 with fixed place under the filter, and each detection cut to four lines with "more".

**M7. Tables hide their point behind a sideways swipe.** `sources-table-390.png`. Sources shows name, reliability and half of the status badge ("ACTIVE" cut), citations and last date are off screen. Threat model has at least four tables about 1,000 px wide in a 362 px box, showing rank, name and confidence and hiding every other column. There is a faint edge shadow and no other hint. Fix: stacked rows below 640 px as on the CVE index: name, then one line of facts.

**M8. Tap targets.** Smallest of the site at 390 (WCAG 2.2 asks for 24x24 outside running text, 44 is the comfortable size):

| Element | Size | Where |
|---|---|---|
| citation mark `a.cite` | 14x19 | every entry, 148 on the NemesIIS entry. Opens another site in a new tab, so a miss is costly |
| CVE id and date links | 79x17 | CVE index, 1,645 of them |
| ranked names in tables | 90x21 | Threat model, 745 |
| data links, back link | 16 to 21 high | landing foot, entry top |
| entry chips, Copy link | 28 to 30 high | entry, entity |
| filter chips | 32 to 34 high | landing, CVEs, Entities, Sources |
| graph chips | 26 high | Graph |
| window select | 86x26 | landing, the main control of the page |

Fix: `@media (hover: none)`: citations get a transparent `::after` of 28x32, chips and buttons `min-height: 40px`, the select 44, the back link and table links 8 px of block padding.

**M9. ATT&CK on touch.** `attack-after-tap-390.png`. The matrix is a 574 px box that scrolls both ways inside the page. A tap on a cell jumps about 1,250 px down into a list of all techniques, without a way back to the cell. There the evidence is a run of paths ("2026-11-08/workos-artex-agent-escaped-sandbox...") and the entity chips break across lines with torn borders. Fix: open the technique in a sheet at the bottom of the screen with a close button. Show entry headlines, one per line. Set the chips to `inline-block`.

## Minor

1. A CVE page puts "Affected" and "Fix" side by side as 170 px columns of up to ten lines, with a hole beside each (`cve-page-390.png`). Any fact longer than 40 characters should take the full width.
2. An entry opened by a direct link marks "Daily" in the switch and links back to the day. Opened from Live it links to Live, which is right. For an entry younger than a week the direct link should point to Live too.
3. The CVE stream is not in the menu, only linked from the CVE index text. Add it below CVEs.
4. Rows end a line with a lone separator dot before a wrap ("A2 single-source ·"), and "2 tasks" often drops to its own line. Put the dot before the item and let it wrap with it.
5. A day page tells the top finding four times: red box, "TL;DR", section, action items (`day-full-390.png`, 9.4 screens). Drop the TL;DR list on a phone when the red box is there.
6. CVE rows carry the last date twice (top right and "last"). Keep one.
7. The graph seeded on Cl0p draws 123 nodes and 1,478 edges, a grey mass on a phone (`graph-canvas-390.png`). Below 640 px start with curated edges only.
8. The landing foot repeats a paragraph about the site and eleven data links on every visit, 0.7 screen. Two lines and "Data and feeds" are enough.
9. The placeholders in the search box and the graph box are cut ("Search briefs, CVEs, entities, sour"). Use "Search".
10. Text under 12 px (down to 9) carries 22% of the text of a short entry page, mostly labels and dates in monospace. Raise the floor to 12.

## Measurements

Screens of page height (viewport height as above), and what an uncached visit loads at 390. Requests exclude the blocked analytics script. Size is uncompressed, the static server does not compress. In brackets gzip size of the largest file.

| Page | 360 | 390 | 430 | 768 | Requests | KB |
|---|---|---|---|---|---|---|
| Landing, 24 h | 5.6 | 4.6 | 4.0 | 2.7 | 9 | 2,081 (`timeline.json` 1,740, gzip 294) |
| Critical entry | 3.8 | 3.2 | 2.8 | 3.0 | 6 | 300 (CSS 206, gzip 47) |
| Entry, 14 updates | 5.7 | 4.7 | 4.0 | 5.0 | 6 | 422 |
| Entry, 26 updates | 5.9 | 4.9 | 4.1 | 5.2 | 6 | 442 |
| Deep dive | 5.5 | 4.7 | 3.9 | 4.2 | 6 | 327 |
| Routine entry | 3.1 | 2.6 | 2.2 | 2.9 | 6 | 298 |
| Changes | 13.4 | 11.4 | 9.4 | 6.8 | 6 | 555 |
| Day | 11.3 | 9.4 | 7.9 | 5.2 | 6 | 313 |
| CVE page | 7.1 | 5.7 | 5.0 | 3.4 | 6 | 369 |
| Actor page | 10.8 | 9.0 | 7.6 | 4.9 | 6 | 481 |
| CVE index | 209 | 183 | 166 | **1,277** | 6 | 1,935 (gzip 179) |
| Entities | 422 | 370 | 335 | 305 | 6 | 2,308 (gzip 214) |
| ATT&CK | 55 | 44 | 36 | 27 | 8 | 2,637 (page gzip 258) |
| Hunt | 182 | 148 | 123 | 75 | 6 | 697 |
| Threat model | 17.7 | 15.2 | 13.2 | 10.8 | 6 | 495 |
| Sources | 43 | 38 | 34 | 32 | 6 | 534 |
| Operations | 66 | 57 | 51 | 35 | 6 | 1,224 |
| Graph | 5.2 | 4.5 | 3.9 | 3.0 | 8 | 6,961 (`graph.json` 6,625, gzip 511) |
| Stream, empty | 1.6 | 1.4 | 1.1 | 1.0 | 6 | 278 |

Landing by window at 390: 24 h 4.6 screens (13 rows), 2 days 7.8 (26), 3 days 11.4 (39), 7 days 18.5 (64). Tasks tab 6.0 screens for 24 tasks. The 6 h window equals 24 h today because the last run is inside it.

Weight is fine except two points. The landing fetches the full 1.7 MB `timeline.json` on every load, though the 24 h view is already in the page: fetch it on the first window change or filter. The graph fetches 6.6 MB before a start point is chosen: fetch the search names first, the rest on the first pick. With the CPU slowed four times every page I timed loads in at most 1.5 s from the local server.

## Good, keep

- No sideways scroll anywhere, also at 360 with the dyslexia font and wide spacing on.
- The entry page: verdict line, a two column fact block, "Do now", then text. On a critical entry the first task starts inside the first screen. 26 updates fold into 4.9 screens.
- Going into an entry and back keeps the window and the exact scroll place, and the back link names where the reader came from.
- The whole row is tappable, not just the headline.
- The Tasks tab with real checkboxes and "Copy as checklist".
- The stacked CVE row at 390 (`cves-filtered-390.png`), the model for M7. The stream page with data reads well too.
- The menu: 47 px rows, one word of help each, theme and font at the end. Light theme holds up.
- The graph says it takes a drag only after a first tap, and its canvas lets a vertical swipe through (`touch-action: pan-y`), so it should not trap the page scroll.
- The tablet landing and entry at 768 are the best form of the site.

## Limits

Some early scrolled screenshots showed an empty band at the top. I repeated them with waits and with a real swipe and it did not come back, so it is an artifact of the capture and not a finding. `/nope/` was answered by the test server itself, so I read `/404.html` directly, it is fine at 390.

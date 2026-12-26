# RU3: reference pages, consistency, accessibility

Lane RU3, 2026-12-26. Site as built from `main` (build `1aa18e3`). 37 page addresses opened at 1440 x 900 and 390 x 844, dark and light, plus filter, graph, matrix and keyboard trials. Screenshots in `wave6/shots/RU3/`. Numbers come from the rendered page or the built files. Only `127.0.0.1` was requested.

**Counts: 3 broken, 13 major, 13 minor.** No page scrolls sideways at either width. All links work on 523 sampled pages (48,451 links, 0 broken, 3 dead fragments).

## The 12 changes that lift the site most, in order

1. **CVE pages carry their CVE id** in the page title and the h1 (B1).
2. **Index pages open with the filter and the list**, statistics folded below (B2).
3. **Links inside grey prose get an underline** (B3).
4. **CVE pages always state the status**, and the CVEs tab stays lit (M1, M2). This is also the place for the triage timeline.
5. **"Do now" on an entity page shows only tasks about that entity** (M3).
6. **One name per finding everywhere**: the headline (M4).
7. **Lists print the date they sort by** (M5).
8. **Verifier tables on run pages fold**, the run's own notes move up (M6).
9. **Source pages lead with one sentence**, the fetch log folds (M7).
10. **Trend colors mean one thing**, no percentages on small counts (M8).
11. **One page header**: one h1 size, one intro length, six type sizes (M9, M10).
12. **One word per thing**: finding, task, run, exploited (M11).

## Broken

**B1. 1,922 of 1,978 CVE pages do not name their CVE id in the page title or the h1.** `cve-142748-full-1440.png`, `cve-2008-4128-1440.png`, `cve-42099-390.png`.
The h1 is the description. Its median length is 113 characters, 1,225 are over 100, the longest is 793. The id stands below in small grey type. The tab reads "Cisco IOS (end-of-life devices), named by the ... · cve". An analyst with ten tabs open, a browser history or a search engine cannot find the page by id.
Fix: h1 is the id. The description follows as the intro line, cut at a word near 120 characters with the rest in the page. Title: `CVE-2026-142748: Microsoft .NET Framework ASP.NET · CTIPilot`. Use the same pattern for `og:title`.

**B2. On desktop the filter of Entities and CVEs sits below the fold, and typing in it shows nothing.** `entities-1440.png`, `cves-1440.png`, `entities-filter-no-match-1440.png`.
The filter starts at 985 px (Entities), 1,001 px (CVEs), 911 px (Sources) in a 900 px window. The first row is lower still. After typing "zzzz" the visible screen still shows a donut and a curve, and "Nothing matches this filter" is off screen. What fills the first screen is counts: "19317 co-occurrence links", a donut, a bar list by CVE year. The phone already folds this block on Entities and CVEs (filter at about 415 px). Sources does not (1,709 px on the phone).
Fix: order on every index is h1, one line, filter, list. Move the "Overview" block below the list, closed. Drop the tiles "Distinct sources", "Entry mentions" and "Co-occurrence links". Show "N of M" beside the filter, as Hunt already does, with `role="status"`.

**B3. Links inside grey text are marked by color alone, and the color is too close.** `stream-1440.png`, `feeds-1440.png`, `threat-model-1440.png`.
Link against the surrounding text has a contrast of 1.58 in dark and 1.02 in light (`--link` on `--text-muted`). WCAG 1.4.1 needs 3.0 or a second mark. A reader with a color vision deficit does not see the link.
Fix: `.subtitle a, .view p a, .view li a { text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1px }`. Titles, chips and navigation stay as they are.

## Major

**M1. A CVE without its own finding shows no status.** `cve-2008-4128-1440.png`.
The title calls it "an exploited legacy CVE". The facts say only "Findings 0 and 1 mention". Then "Findings 0" and "No published entry is about this entity yet" repeat it. In the index, 1,612 of 1,978 rows show a middle dot under "Exploited", 497 a blank score, 499 a blank fix.
Fix: always print Exploited, Fix, CVSS and Triage. Use words for the empty case: "Not reported", "No fix on file", "No score on file". Open the single mention instead of folding it. A dated status line is where the triage history belongs.

**M2. A CVE page lights "Entities" in the navigation, and no reference page has a way back.** `cve-142748-full-1440.png`, `cve-42099-390.png`.
The reader came from CVEs. On the phone the menu marks no current page at all, so a detail page says nowhere what it belongs to. The breadcrumb exists already, as JSON-LD for search engines only.
Fix: light "CVEs" for every `CVE-` page. Print the breadcrumb as one small line above the h1 on detail pages ("CVEs / CVE-2026-142748", "Entities / Actors / Akira", "Sources / BleepingComputer", "Operations / run id"). Set `aria-current` in the drawer.

**M3. "Do now" on an entity page shows tasks that are not about the entity.** `actor-akira-full-1440.png`, `actor-akira-390.png`, `product-windows-1440.png`.
The Akira page opens with a 200-word task for pension fund helpdesks. The Akira tasks (Safe Mode sweep, SonicWall hardening) are folded as "2 older tasks". The Microsoft Windows page tells the reader to check Roundcube servers. Relationships and techniques start at 2,443 px.
Fix: on actor, malware, tool and campaign pages put "How it works here" first (techniques, access routes, relationships), then findings, then tasks as "Tasks from findings about Akira". On product pages take a task only when the product is the subject of the entry. Show the first sentence, fold the rest.

**M4. The same finding has two names.** `landing-1440.png` and `run-entries-1440.png`, `sector-public-1440.png`.
Landing, Changes, Hunt and entity pages print the headline ("MongoDB Ops Manager: with self-registration on, outsiders can set a local Global Owner password; upgrade"). Run, tag, sector, region and 404 pages print the title ("CVE-2026-155101, MongoDB Ops Manager: unauthenticated password reset of local accounts through a Unicode case mismatch (CVSS 9.3)"). The reader cannot tell that it is one finding. The Java4Shell title is four lines long.
Fix: headline in every list. The title stays on the entry page and in the data files.

**M5. Lists sort by last activity but print the first publish date.** `tag-ransomware-1440.png`, `sector-public-1440.png`, `actor-akira-full-1440.png`.
The ransomware list starts 2026-12-10, 2026-12-20, 2026-08-04. 28 of 137 rows there and 122 of 725 in the public sector list look out of order. On entity pages a row says "Tasks changed" beside "09 Oct".
Fix: print the last change ("changed 2026-12-24"), and the first date only on the entry page.

**M6. A run page is 80% verifier tables.** `run-findings-1440.png`, `run-1440.png`, `run-390.png`.
The findings tables take 15,900 of 19,904 px (35,800 of 44,328 px on the phone, 53 screens). The coverage notes, which say what was dropped and why, come after them, closed. In the tables 137 of 137 rows have an empty item column, 126 of 137 summaries are cut at 200 characters in mid-word ("'Security - Fi"), and remedies break inside words ("Expo sure", "Detect ion"). Operations repeats all of it for the latest run.
Fix: order is published and updated findings, coverage notes (open), coverage gaps, telemetry. Verifier detail in one closed fold per pass. Drop the empty column, cut at a word, remove `word-break: break-all` from `td .mono`. Operations links to the run instead of repeating it.

**M7. A source page opens with the agents' fetch log.** `source-bleepingcomputer-1440.png`.
One grey paragraph, median 1,235 characters, up to 21,713 (`ssd-disclosure`), 327 of 391 over 600. It says "CRITICAL anti-pattern: do NOT guess article slugs" to a reader who asks whether the source can be trusted.
Fix: name, rating in words ("B, usually reliable"), first sentence, citations, last read. The log goes into a closed "Fetch notes for the agents", one line per dated note.

**M8. Trends uses opposite colors for the same arrow, and percentages on tiny counts.** `trends-full-1440.png`, `trends-light-1440.png`.
In the cards up is yellow and down is green. In the two tables up is green and down is red. More attacks look good in one place and bad in the other. "+300%" is 1 to 4, "-100%" is 2 to 0.
Fix: arrows in the muted text color everywhere. Print the counts ("4, was 1"). Remove the percentage. The card title "Ransomware items / week" becomes "Ransomware findings per week".

**M9. Every page family has its own header.** `stream-1440.png`, `cves-1440.png`, `changes-1440.png`, `landing-1440.png`.

| Pages | h1 | Left edge | Intro |
|---|---|---|---|
| Landing | 24 px | 313 | 15 px |
| Changes, Daily, Stream | 32 px | 313 | 16 px, 620 px wide |
| Entities, CVEs, Hunt, Sources, Trends, Operations, Feeds, tags | 27.2 px | 99 | 15.2 px, up to 1,228 px wide (about 180 characters) |
| About and documents | 27.2 px | 313 | 15 px |
| Entry | 28.8 px | 197 | 13.5 px |

From CVEs to CVE stream the page jumps 214 px to the right and the title grows.
Fix: one header block for all pages: h1 28 px (22 px on the phone), intro 16 px, at most 65 characters wide, same left edge as the navigation. Two content widths: list pages 1,228 px, reading pages 800 px, both starting at 99 px.

**M10. The type scale has no steps.** The stylesheet holds more than 60 different `font-size` values, from 8.5 to 32 px. Operations renders 31 sizes on one page, Akira 22. Section headings are 13, 13.5, 14, 15, 15.5, 17.55 and 18.4 px, so on an entity page "Findings" (15 px) is smaller than "Co-occurring entities" (18.4 px), which matters less.
Fix: six variables, 12, 13, 15, 18, 22 and 28 px. Section h2 is always 18, card and row titles 15, meta 13, labels 12. Nothing under 12 px.

**M11. The same thing has several names.** "Finding", "entry", "item", "brief" and "coverage" all mean one published finding (the CVEs filter asks for a "brief date", Trends counts "items"). "Run" and "fire" mix. Landing says "Tasks", entity pages "Do now", Hunt and Feeds "Action Items". Entity pages say "Detect, Rule out, Decide", Hunt says "Detection, Triage". The intro of Entities speaks of "stories that unfolded".
Fix: finding, task, run, "Affected / Detect / Rule out / Decide" on all pages. Keep the field names only on Feeds and in the documents.

**M12. The graph page starts empty and the way in is below the fold.** `graph-empty-1440.png`, `graph-akira-1440.png`, `graph-390.png`.
Six lines of instructions, then a blank 640 px canvas. The list of starting points begins at 1,265 px (1,626 px on the phone, where the instructions fill the first screen). Once a node is chosen, the panel covers the right third of the graph and part of the legend, and "fit" ignores it.
Fix: cut the intro to "Pick an entity to see what is connected to it." and move the rest to a fold under the legend. Show the starting points inside the empty canvas. Put the panel beside the canvas on the desktop, below it on the phone.

**M13. The ATT&CK matrix shows half its cells in one color.** `attack-1440.png`, `attack-light-1440.png`, `attack-cell-open-1440.png`.
The top shade starts at 8 entries. 135 of 259 cells have it, so 9 and 532 look the same and the eye finds nothing. An opened technique lists evidence as raw paths ("2026-12-26/cve-2026-160086-and-...") and chips that carry a full CVE sentence and overlap.
Fix: five steps on a log scale (1, 2 to 7, 8 to 31, 32 to 127, 128 and more). Default view last 30 days with a switch to the whole store. Evidence as headlines with date. CVE chips show the id. `display: inline-block` on the chips.

## Minor

- **N1. Date formats.** Seven in use: `2026-12-26`, `26 Dec 04:30Z`, `26 Dec 06:14 UTC`, `Fri 25 Dec 2026`, `12-16` (Threat model), `2026-12-26T04:41:05Z` (Operations), `0d ago`. Use `2026-12-26` for days, `2026-12-26 04:30 UTC` for times, nothing else.
- **N2. Threat model ranks.** "Mail gateways (11 → 7)" under "Rising" reads as a fall. Write "rank 11 to 7". The page opens with the organization and three empty boxes for the operator. The one event comes at 1,392 px, the landscape at 1,895 px. Put Events and Landscape first and collect the empty parts in one line. `threat-model-moving-1440.png`, `threat-model-390.png`.
- **N3. Links on titles.** White on Landing, Changes, Entities, tags. Blue on Hunt, Sources, run pages. Choose white with an underline on hover.
- **N4. CVEs table.** Three date columns, and 1,617 of 1,978 rows repeat the same date in two of them. 31 titles are cut in mid-word ("that its discov"). Keep "Changed", drop the other two. Give the space to the title. Make the head sticky. No column can be sorted, so add an "exploited" chip beside the years, and one "older" chip for 2008 to 2020. `cves-list-1440.png`, `cves-list-390.png`.
- **N5. Entities list.** 4,168 rows, 346 screens, 32,000 elements. Every row repeats the registry key. Load 100 rows and a "show more", filter over all.
- **N6. Topics.** `/topics/` repeats Entities, no page links to it, and it stands in the sitemap. Redirect it to Entities. The Sectors and Regions indexes have no link either. Link them from the Entities intro. `topics-1440.png`.
- **N7. Sector and tag names.** "Sector: public-sector", "Region: switzerland" print the key. Use the label ("Public sector"), which the entity facts already do.
- **N8. Hunt.** 62 screens on the desktop, 148 on the phone. Without a match the page is blank apart from "0 of 165 shown". Add the sentence the other lists have. Fold Notable and Routine (89 of 165). `hunt-filter-no-match-1440.png`.
- **N9. Field borders.** Filter fields and chips have a border contrast of 1.3 to 1.4. WCAG 1.4.11 asks 3.0 for controls. Use `--text-muted` for the border of inputs.
- **N10. Tables.** Only Threat model has `scope` on its heads (112 of 112). CVEs, Sources, Trends, Operations and runs have none. No table has a caption.
- **N11. Small things.** The graph search field uses Arial (`font: inherit` is missing). "Prev / Next" on Operations shows focus by a border color only. "Fix changed" in light has 4.46 on the red alarm ground (needs 4.5). The canvas needs `role="img"` or a text alternative beside it. The graph moves under reduced motion, because `graph.js` never asks for it.
- **N12. 404.** Good page, but the first line is about multi-CVE links. For an unknown CVE id say "No finding on this CVE" and link to its public record. `404-1440.png`.
- **N13. Dead fragments.** Three links between documents miss their heading: operating to routines § 1b, architecture to pipeline § the mechanical gate, architecture to operating § publishing chain.

Seen on the way, not a page matter: `product:microsoft-iis` and `product:microsoft-internet-information-services` are two registry records for one product. Both appear in the Trends table.

## Machine reader

- Four RSS feeds parse, sorted, no duplicate guid. Titles carry the headline and the type of change. `feed.xml` is 1.9 MB for 14 items, one item is 233 KB. Carry summaries and links, and leave the full text to `feed-items.xml`.
- 6,268 sitemap addresses, all present, none twice. All JSON files parse. `llms.txt` is the best page of its kind on the site: it says where to start and why.
- `data/cves.csv` is clear. `threat-model.json` has a `schema` field, the other data files have none. Add one, so a consumer notices a change.
- The Feeds page explains `<pubDate>` and `guid` before it says what to subscribe to. Start with a table of four rows: name, address, "for whom". `feeds-1440.png`.

## Accessibility: what was measured

- **Text contrast.** Every visible text on 37 addresses, both themes, both widths. Lowest theme pair in dark is 4.66 (accent on raised ground), in light 4.69. One failure (4.46, N11). Disabled buttons are exempt. Text in closed folds and hover states was not measured.
- **Keyboard.** 9 pages, up to 45 tabs each. Skip link first, order follows the page, every stop visible, focus ring 5.6 in dark and 5.9 in light.
- **Headings.** One h1 per page, no skipped level. **Landmarks.** header, two named navigations, main, footer on every page. No image without alt text, no control without a name.
- **Reduced motion.** The stylesheet stops all transitions and smooth scrolling. Only the graph is missed.
- Not tested: a real screen reader, 200% text zoom, Windows high contrast mode.

## What is good and must stay

- The facts band and "Do now" on a CVE page with a finding: exploited, fix, affected, attacker needs, then two tasks, all on one screen. `cve-142748-full-1440.png`
- "Affected / Detect / Rule out / Decide" with small numbered sources.
- The stream page: rule, record, and reason in two columns, and "What this page cannot show". Its quiet layout is the model for the other pages.
- Changes: the kind of change in one colored word.
- Graph relations with source and date, and the difference between curated and derived.
- The empty boxes that say who fills them and how, the light theme, the keyboard work, the AI notice.

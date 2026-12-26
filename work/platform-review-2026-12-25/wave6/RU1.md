# RU1: desktop reading flow

Lane RU1, 2026-12-26. Site at build `1aa18e3`, served on port 8765. Chromium at 1440 x 900, 1920 x 1080 and 1024 x 768 (the 1024 entry shot is 900 high), dark theme everywhere, light theme on the landing page and one entry at 1440. Nothing in the repository changed except this file and `wave6/shots/RU1/`. File names below are in that folder.

**Count: 27 findings. 4 broken, 10 major, 13 minor.**

## Verdict

The base is strong. The landing page reads in about a minute, the entry page puts the task first, both themes are clean and text contrast passes almost everywhere. Four things break trust: the ticket text carries raw program output, the exploited flag can stand on the wrong CVE, search ranks a source page above the finding, and search says "No match" for findings that exist. After that, the largest cost is that changed findings do not say which product they are about.

## The 12 changes that lift the site most, in order

1. Print the immediate action in "Copy for ticket" as text, not as a Python dict (B1).
2. Show the exploited state per CVE when the CVEs of an entry differ (B2).
3. Rank findings first in search and sources last, and show the headline, priority and CVE id in each hit (B3).
4. When not all words match, show the closest findings instead of "No match" (B4).
5. Put the finding's name first in a changed row, then the change (M1).
6. Use the headline as the title of the entry page, with the long title as a small second line (M2).
7. Show when a finding changed, also when it is new in the window (M3).
8. Name what a fold hides. Never fold a clean-up or evidence step (M4).
9. Cut the side column of the entry page: no field twice, long lists folded (M5).
10. Mark the menu by where the reader came from, or mark nothing. Not "Daily" on every older entry (M6).
11. Keep the filters when the reader goes back, as the window already is (M7).
12. Give Changes a priority on each row and sort each day by it. Bring Daily to the landing page's design (M8, M9).

## Broken

**B1. "Copy for ticket" prints program output.** Entry page, every width. `entry-copied.png` shows the button and the toast. The clipboard text holds: `**Immediate action:** {'title': 'Patch and restart every IIS host ...', 'action': "NemesIIS ..."}`. It hits 43 of 43 entries with an immediate action, which are the most urgent ones. The analyst pastes this into a case that others read.
Cause: `site/build.py` line 12346 does `str(entry['immediate_action'])`, and the field is a mapping with `title` and `action`.
Fix: print `**Immediate action: <title>.** <action>`. Accept a plain string too. Add a test that no ticket text contains `{'`. The ticket for NemesIIS also lists 27 technique ids and 12 sources. Cap both at five with a link to the page.

**B2. "Exploited: Yes, CISA KEV" stands on a CVE that is not reported exploited.** RSA Authentication Manager, 1440. `entry-rsa.png`. Title and task are about CVE-2026-103052, whose status in the entry is only `patch-available`. The strip shows `CVE-2026-90436 +1` and "Yes, CISA KEV", which belongs to the older Apache Axis flaw. The landing row reads "CVE-2026-103052 +1 · exploited" (`landing-1440-full.png`). A reader reports the wrong CVE as exploited.
Extent: 54 of 562 entries with CVEs mix exploited and not exploited ones. In 4 of them none of the CVEs named in the title or headline is the exploited one.
Fix: when the states differ, the strip names the CVE: "CVE-2026-90436 (CISA KEV). CVE-2026-103052: not reported". The CVE field leads with the CVE of the title. The landing row says "1 of 2 exploited", and links the exploited CVE.

**B3. Search puts a source page above the finding.** 1440, query `proxmox`, `search-down.png`. The first hit is "Proxmox Server Solutions (forum.proxmox.com)", a source record, and Enter opens `/sources/proxmox-psa/`. The finding changed today is second. `citrix netscaler` does the same. `samba` gives entity, source, then finding. The same list holds three rows with the same text "Proxmox VE console ... code execution", because CVE hits do not show their id.
Fix: a fixed bonus by kind in `search.js` (`kindBoost` exists): finding, then CVE, product, actor, technique, day, source. A small bonus for activity in the last 30 days. A CVE hit starts with its id. A finding hit shows the headline, not the long title, and a second line with priority, exploited, fix state and date.

**B4. Search says "No match" for findings that exist.** 1440, `search-ivanti-credential-theft.png`. "Ivanti cloud ITSM suspended: stolen integration credentials used against Microsoft 365" is a high finding of 22 December. `ivanti credential theft` finds nothing, because every word must stand in the title or the short hint. `webshell detection` and the typing error `stafrace` also find nothing. In a security tool an empty result reads as "we have nothing on this".
Fix: index the headline, the product names and the task text. When no entry holds all words, list the entries that hold most of them under the line "No finding has all words. Closest:". Allow one wrong letter in words of six or more letters. The empty text says "No match is not an all-clear".

## Major

**M1. A changed row does not say what it is about.** Landing, Changes and Daily, all widths. `landing-1440-dark.png`: the most urgent row of the site opens with "Fix changed Hotfix 15.1.2.2 is out and is the only version that closes the flaw". Which product stands below it, small and grey. In the 24 hour view 3 of 5 changed rows do not name the product in the bright line ("Exploited in December: webshell files were stored ...", "Raised to high: ..."). These rows also have no CVE, exploited, fix or task facts, so they look less important than new ones.
Fix: same order as a new row. First the headline in the title style, then the colored label with the change line in the text style, then the facts line. Keep the yellow edge. The keyboard focus then sits on the title, not on the grey line (`kbd-j7.png`).

**M2. The title changes between the list and the page.** The row says "Install SEPPmail hotfix 15.1.2.2 now", the page says "SEPPmail GINA: self-registration flaw exploited in an AI-assisted attack, fixed in hotfix 15.1.2.2". For a second the reader checks whether this is the right page. The long titles also cost space: 92 of the 121 December entries have a title above 120 characters, and the Unit 42 title takes six lines at 30 px (`entry-deepdive-full.png`).
Fix: the page title is the headline. The long title follows as one grey 14 px line. Search, breadcrumb and browser tab use the headline too.

**M3. A wider window hides that a finding changed today.** `landing-7d-full.png`, `by-run-72h.png`. At 24 hours SEPPmail stands as changed on 26 December 04:30Z. At 3 or 7 days the same row shows only "25 Dec 04:22Z", its first publication, beside the line "Fix changed". By run it is listed under the run of 25 December, and the run of 26 December counts 11 findings, not 13. The reader who asks what the last run brought gets a wrong answer.
Fix: the time cell shows two lines, "new 25 Dec" and "changed 26 Dec 04:30Z". By run places each row under the run that last changed it, and the count matches the 24 hour view.

**M4. Folds hide steps and do not say which.** `entry-nemesiis-full.png`, `entry-starface-full.png`. The labels are "25 more words", "42 more words", "136 more words". 41 of 121 December entries have such a fold (median 38 words, most 136). Behind "25 more words" under Detect stands: copy the compilation cache as evidence, then delete it, or the injected code runs again after a restart. On STARFACE the visible part is one sentence, and the whole clean-up order is behind the fold.
Fix: no fold below 60 words, the space saved is not worth the click. Above that, the label is the first words of the hidden text ("More: an update alone leaves an attacker in place ..."). A sentence with "delete", "rotate", "restore", "preserve" or "evidence" stays visible.

**M5. The side column repeats the page and is longer than it.** `entry-nemesiis-full.png`: Details runs 4,000 px beside 2,000 px of text, so half of the page is empty at the left. Products stand three times (strip, Affected products, Entities). Region, sector and event date stand twice. 27 techniques take 1,400 px. In 108 of 121 December entries the column takes more than 70% of the page height.
Fix: remove Affected products when Entities lists the same names. Remove Regions, Sectors and Event date where the strip has them. Techniques become one line each (id and name, no box), grouped by tactic, with the first eight open. Tags and Record go into one closed row at the end.

**M6. The menu says "Daily" on almost every entry.** `journey-live-to-critical.png`. I clicked the critical row on Live. The back link is right ("Back to the live brief"), but the menu marks Daily. 113 of 121 December entries do this, because the entry is not from today.
Fix: set the mark from the same source as the back link. Without one, mark nothing.

**M7. Filters are lost on the way back.** 1440, measured. Window 3 days and filter High show 15 rows. Open a finding, go back: the window is kept, the filter is gone, 39 rows. The back link does the same, and a reload too. Every triage pass starts again after each finding.
Fix: store the filter sets in `sessionStorage` beside `cti-brief-window`. Write window and filters into the address (`?w=72&p=high`), so a view can be shared with a colleague.

**M8. Changes has no priority.** `changes.png`. The page sorts by minute. The fix for the exploited critical SEPPmail flaw is the fifth row, and no row says critical or high. The minute order inside one run means nothing to a reader. There is no filter and the page is 6,554 px long.
Fix: each day in priority order, with the priority word as in "By run". The time in the row goes, because the day is the heading. Add the four priority filters.

**M9. Daily still has the old design.** `daily-full.png`. Critical findings stand four times: red box, "TL;DR", section 02 and Action items. Section 01 opens with a notable breach before the critical flaws of section 02. The intro says "the settled record for this UTC day, in the classic brief order", but the 25 December page shows the hotfix of 26 December, because titles are always the current ones. The tab also opens yesterday without saying why.
Fix: use the landing layout (priority groups, Findings and Tasks tabs) with the date switch on top. Drop TL;DR and the red box. The intro becomes "10 findings and 4 updates of 25 December, in their current state. Today is in the live brief."

**M10. The label "Tasks changed" says too little.** `landing-7d-mid.png`. In the 7 day view 23 of 31 change labels are "Tasks changed", and 24 of 31 lines end in "...". "Tasks changed: Drupal's Security Team reports increased exploitation" does not tell a reader what to do differently. These are records from before v4.159, so the effect fades from the 7 day view by about 2 January. It stays on Changes and in every History.
Fix: for derived lines use the neutral label "Update". Cut at a clause end, or show the full first sentence, which is two lines at most in this column.

## Minor

- **N1. Order inside a group looks random.** `landing-7d-full.png`, High: 24, 23, 22, 26, 26, 26, 25 December. Findings that touch the home region come first, but nothing says so. Fix: a small line "Switzerland and DACH first" above them, or mark the region in bold and sort by time.
- **N2. Three windows show the same.** 6, 12 and 24 hours all give 13 findings, because the windows count back from the last run and there is one run a day. Fix: leave out a window that gives the same rows as the next one.
- **N3. The filter panel is a wall.** `filter-open.png`: 40 chips and 330 px, in code words ("lpe" beside "priv-esc", "poc-public"). "Criticality" is called priority everywhere else. Fix: rename to Priority, show only topics present in the window with their count, words instead of codes, Order and Show outside of the filters.
- **N4. Headlines view keeps the large rows.** `headlines-24h.png`: new rows shrink to the title and lose "exploited", changed rows keep three lines. Fix: one line of title per row plus the word "exploited" where it applies.
- **N5. The first finding starts at 311 of 900 px.** Two menu rows and the notice take 142 px on every page. Fix: put the notice in the line of the page title, or show it as one line in the footer after the reader closed it once.
- **N6. The page does not say when there is no CVE id.** SEPPmail and PaperCut leave the CVE field out. The fact stands in an 11.5 px note at the right. Fix: "CVE: none assigned yet" in the strip.
- **N7. History rows do not look clickable.** `entry-nemesiis-open.png`. Each row opens, but has no arrow, unlike all other folds of the page. "Fix changed" is green at the top and yellow in History. With one update, History repeats the line at the top. Fix: add the arrow, use one color per label, show only the date when the line is the same.
- **N8. Search hits are not links.** Hits are list items with a script, so middle click and Ctrl click do not open a new tab. Fix: a real link in each hit.
- **N9. After "back", the keys start at the top.** The scroll position comes back, the focus does not, and `j` jumps to the first row. Fix: focus the row that was opened, without scrolling.
- **N10. The first finding is Tab stop 25.** The skip link works, but the window control, the tabs and the filter still come before the first finding. Fix: a second skip link "Skip to findings", or let the first one land on the feed.
- **N11. Too many small sizes.** 9, 9.5, 10, 10.5, 10.8, 11, 11.5 px and more. The NemesIIS page has 179 texts at 10 px, all in capitals. Fix: two small sizes, 12 and 13 px, and normal case for the labels of the side column.
- **N12. One contrast miss.** Light theme, "Fix changed" in the red critical box: 4.46 to 1, needs 4.5. Fix: a slightly darker green there. All other text on the four page types checked passes in both themes.
- **N13. Two alignment and wording details.** The menu text starts 10 px right of the logo and the notice (`landing-1440-dark.png`). The anacron row in the closed list says "Ubuntu 26.10 now has a fix" under the label "added detail" (`quiet-open.png`). Fix: align the first menu item, and use "smaller updates" alone as the label.

## Search, seven real queries

| Query | First hit | Verdict |
|---|---|---|
| `proxmox` | a source page | wrong, B3 |
| `CVE-2026-142748` | the CVE page, then the finding | good, but the id is not shown in the first hit |
| `ivanti credential theft` | none | wrong, B4 |
| `citrix netscaler` | a source page | wrong, B3 |
| `webshell detection` | none | wrong, B4 |
| `T1190` | the technique | good |
| `exchange` | a finding on spoofed mail in Exchange Online | weak, two exploited Exchange flaws stand below it |

An eighth query, `stafrace`, tested a typing error. Results appear within 0.3 s from the local server. The index is one file of 2.3 MB, loaded at the first query (RU2 measures the cost on a phone).

## Keyboard

Works: skip link, visible focus on every stop, `/`, arrows and Enter in search, focus kept inside the search window, Escape back to the button, `j`, `k` and `o`, Escape closes the settings. Gaps: N9 and N10.

## Good, must not be lost

- The priority groups and the size of the 24 hour view: 13 findings, 567 words, three screens.
- "Do now" directly under the facts, with short tasks.
- The Tasks tab with ticks, open count and "Copy as checklist".
- "The filters hide 1 critical finding. Clear filters". Few tools do this.
- The empty state that says how many findings are hidden (`filter-routine-empty.png`).
- The strip of six facts, and "Not reported" instead of "No" for exploitation.
- Numbered citations beside the sentence they support.
- Window and scroll position kept on the way back.
- No sideways scroll at 1024, 1440 or 1920. The side column moves under the text at 1024.
- Both themes, the calm colors, red only where it counts.

## Limits

- One reviewer, one store state, one run a day. A day with several runs may show other effects.
- The "3 of 5 changed rows" count in M1 is my reading.
- "Since your last visit", the watch list and the stale notice were not tried, because they need older browser state.
- Only the landing page and one entry were read as images in the light theme. Contrast was computed in both themes on the landing page, NemesIIS, Daily of 25 December and Changes.
- The page scripts were read, not changed. The causes in B1 and B3 come from the code, the other causes are inferred from behavior.

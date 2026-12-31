# Lane w4-days: day, archive, changes, topics, not found

Start commit `e539eef65`. Nothing is committed. Files changed: `site/build.py`, `site/components.py`, `site/assets/css/site.css`, `site/assets/js/app.js`, `site/browser_check.js`, `site/test_build.py`, `site/test_components.py`, `site-defects.md` (28 state cells), this report.

## State of each kind

| Kind | State | Writer |
|---|---|---|
| 2 Day | moved | `render_day_page` (the parameter `entries_by_id` is gone) |
| 3 Archive | moved | `render_days_index_page` |
| 4 Changes | moved | `render_changes_page` |
| 19 Topics | moved, now "Topics, regions and sectors" | `render_topics_page` |
| 21 Regions, 23 Sectors (lists) | redirect to `/tags/#regions` and `/tags/#sectors` | `render_redirect_page` |
| 20, 22, 24 one topic, region, sector | moved | `render_facet_page` |
| 40 Not found | moved | in `main()`, and `wireMissingCve` in `app.js` |
| `/live/` | redirect, has a sentence, a link and `noindex` | `render_redirect_page` |
| `/brief/`, `/briefs/`, `/weekly/`, a weekly feed | no stub written | see below |

**No stubs for `/brief/`, `/briefs/`, `/weekly/`.** The build before the wave had no such address, so none of them stopped working here, and `docs/pipeline.md` line 83 says that there is no backwards compatibility. If the commander wants them, each is one `emit_html(..., render_redirect_page(...))`.

**Addresses.** I compared the file list of the build before the wave with the build of now, for `daily`, `changes`, `tags`, `regions`, `sectors`, `live` and `404.html`: the same 308 files, none missing.

## What the old pages showed

### Day
| Shown before | Now |
|---|---|
| Date, arrows to the days around it, link to all days | kept, the arrows are named buttons with the date, at the head and at the end |
| Sentence of counts | kept, and it now names the smaller updates and corrections too |
| Link to the live brief | kept on the newest day page, where it helps. Removed on older days |
| Tabs Findings and Tasks with counts | kept, `#action-items` still opens Tasks |
| Filter: priority, kind, region, topic | kept, the address keeps it |
| Findings by priority | kept, with `finding_row` of the live page |
| Region word, rating code, second date on a row | removed, as on the live page. They stand on the finding |
| "Do now" on a critical finding that changed | the change takes the line, as on the live page. The immediate action stands on the finding, and in the Tasks tab only when the finding has no `actions[]` (shared `entry_tasks`, not changed) |
| Smaller updates, corrections | kept, each behind one line with its count |
| Run notes in full, with model, window and number of entries | moved to the page of the run, which has the same text. The day lists each run with a sentence and a link |
| Empty day | kept, a sentence, no tabs |

### Archive
| Shown before | Now |
|---|---|
| Every day with its date | kept, by month. The newest months are open until 14 days show, the others wait behind a line with their counts |
| Field to find a day | kept. It also finds "26 December", every headline and every CVE of a day, and it stays in the address |
| Top headline | kept, whole |
| Second line: two more headlines, cut, or "2 CVEs" | removed as text (D-136, D-137). The field still finds them |
| Counts of findings, critical, updates | kept, as columns |
| A day with changes only, a day with nothing | kept, each a sentence |

### Changes
| Shown before | Now |
|---|---|
| Introduction | rewritten (D-139) |
| Chips by priority | kept, with the shared filter panel, in the address |
| One group for each day, rows, smaller changes in a fold | kept |
| Earlier days in folds, `#d-<day>` | kept, a link to a closed day opens it |
| Totals, note about the cap, link to `changes.json` and the feed | kept |
| Colour for each kind of change | removed (D-140), the kind is a word |

### Topics, regions, sectors
| Shown before | Now |
|---|---|
| Three lists with name and count, most used first | one page with three parts, same names, counts and order |
| One topic: title, count, every finding with priority, kind and date | kept. The newest 30 are full rows, all others wait by month behind lines with their counts. No finding is left out |
| "changed" with a date on every finding | removed where nothing changed (D-171). A change that returned shows its line |

### Not found
Sentence, buttons, five newest findings, link to report a broken link: all kept. A wrong CVE address names the CVE, says that this is no all-clear, and links Vulnerabilities (with the id in the search) and the public record.

## Defect rows

- **Closed:** D-076, D-112, D-131, D-132, D-133, D-134, D-136, D-137, D-138, D-139, D-140, D-209, D-210, D-245, D-264, D-268, D-269. D-264 was already right in the base build (`fold_label` drops the mark). I added the test.
- **Closed by eye:** D-135 (columns measured at 1440 px, the same in all eight months), D-244.
- **Closed for my kinds, open for others:** D-008 (Vulnerabilities), D-109 (finding), D-111, D-171 (Entities), D-205 (Trends), D-267 (Hunt, Threat model, entity pages).
- **Open:** D-208, D-246, D-254. The fixes are below.

D-268 is closed for `/changes/` and for the closed lists of a day. A full row on a day page is still clipped with "…", because it must look as it does on the live page.

## What the commander has to change in shared code

1. **D-208, `_region_name`:** `.title()` writes "Russia Cis". Give it a small table, `russia-cis` as "Russia and CIS".
2. **`_facet_name`:** themes read "Eu nexus" and "Us nexus". Add `eu-nexus` as "EU nexus" and `us-nexus` as "US nexus" to `_TAG_NAME`.
3. **D-254, `components.feed_row` and `small_row`:** titles and lines go through `esc`, so a CVE id breaks ("CVE-2026-" and "155101" on `/daily/2026-12-26/` at 390 px). Use `keep_paths_whole` there and let it keep dates (`\d{4}-\d\d-\d\d`) whole. Tasks need the same in `render_inline` or its caller ("2026-" and "12-20" in the Tasks tab).
4. **`.crumbs a` in `site.css`:** the link is 17 px high on the phone, under 44 px. My pages do not use the breadcrumb for that reason. Any lane that uses it has this defect.
5. **D-246, lane analyst, `render_threat_model_page`:** 64 findings less 43 carried leaves 21. The page lists `hits["missed"]` (15) and leaves out `hits["silent"]` (6). Say both numbers in the text.
6. **Feed text in `render_brief_sections`:** "Each run's verification and coverage notes are on the day page" is now one step off, because the notes stand on the run page that the day links. Say "are on the page of each run, linked from the day page". A test in `test_build.py` (near line 3196) pins the old words.
7. **`/entities/` (lane vulns):** its subtitle links `sectors/` and `regions/`, which redirect now. Link `tags/#sectors` and `tags/#regions`.
8. **"Notable" before a title** in a list without priority groups has no colour, so it reads as part of the title ("Notable Atos: a Rhysida affiliate"). It is `priority_word` with `feed_row(show_priority)`. A comma, a muted tone or the facts line would solve it.

**Shared code I did change, all small:**
- `render_redirect_page`: the sentence is now "This page has moved. Go to the new address.", and the canonical address drops a `#part`. All stubs get it.
- `finding_row`: with `filterable`, a row that is not a record link gets its `id`, and the filter attributes come from `_filter_data`. The live page does not use `filterable`.
- `browser_check.js`: I removed the block "the filter panel shows all it holds", which looked for the old markup of the day page, and took `daily/` out of the generic filter loop. My block tests both anew.

**Found, not changed:** redirect stubs point to addresses from the root (`/tags/`), which breaks in a fork that lives below a path.

**Likely merge conflict:** state cells of D-008, D-109, D-111, D-171, D-205, D-246, D-254, D-267, which other lanes may edit too. Mine say which part is closed.

## New component

`components.name_columns(items)`: links with a number, as a list in columns from 720 px. For `design-system.md`: "`name_columns([(link HTML, number)])` is for a long list of short names with one number each, as on `/tags/`. A name that needs a line of text takes `names`." Its rules (`.cols`) and the width of the first column of the archive (`.days`) stand at the end of `site.css` under "lane days". No new colour, size or width.

`app.js` has one lane block: a box with `data-rows` hides when the filter leaves none of its rows, and with `data-rows="count"` its number says "2 of 7".

## Tests

- `python3 site/build.py`: no warning, `site size: 340.8 MiB in 20267 files` (342.3 MiB before).
- `site/test_build.py`: all passed, browser check skipped because no browser starts here. `test_cve_pages.py` 177 of 177, `test_exports_guidance.py` 46 of 46, `test_components.py` all, `tools/test_filled_profile.py` 52 of 52, `tools/check_run.py --all --fast` 0 fail and 2 warnings, both "skipped (--no-build-tests)" from `--fast`.
- All of these ran after the last code edit.
- `node --check` passes for `browser_check.js` and `app.js`. The first run by the commander stopped at line 524, because I had removed the constant `day` that a later block uses. Fixed, and a parser found no other undefined name. The code of my block, of that later block and of the rule loop over my pages then ran word for word in the pane, on a small stand-in for Playwright: 18, 9 and 576 checks passed, none failed. They have not run in Playwright itself.
- One old assertion changed its meaning: the day's tasks no longer have to show the title of the immediate action, they have to show the group of the finding.

## Measured in the pane

`page_audit.js` over a day (26 and 20 December), archive, Changes, topics, `vulnerabilities`, `ransomware`, `russia-cis`, `public-sector` and 404 at 360, 390, 720, 1040 and 1440 px, closed and with every block open: no finding, dark after the last build, light one small edit earlier (`vulnerabilities` was not in the light run). A quiet day (14 December) and the CVE form of the 404 page were in the runs before that.

Controls tried: chips of the day (counts, tasks, no match, clear, address), `#action-items` with a filter, the field of the archive with dates, words, a CVE and no match, reload with `?q=`, Changes with `?p=critical`, `#d-2026-12-10`, `/regions/`, an unknown CVE.

Not looked at: a keyboard-only pass, a screen reader, WebKit, print.

Sizes: archive 448 KB (622 before), all day pages 7.6 MB (10.9), Changes 441 KB (423), topic, region and sector pages 5.4 MB (3.6, because rows now carry facts and a line).

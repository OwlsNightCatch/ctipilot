# Lane vulns: vulnerabilities, CVEs, entities, sources

2026-12-27. Worktree: `/Users/galdor/Local/ctipilot/.claude/worktrees/agent-a875009076d04bf95`, nothing committed.

## State of each kind

| Kind | State | Where |
|---|---|---|
| 6 Vulnerabilities | moved | `cve_stream.render_body`, `site/assets/js/vulns.js` |
| 7 CVE with a finding (1,646) | moved | `render_entity_page`, `cve_history.render_block` |
| 8 CVE only named (323) | redirect to `/vulnerabilities/?q=<id>`, from `/entities/<id>/` and `/cves/<id>/` | `entity_moved_to` |
| 9 Dropped CVE (272) | moved | `render_history_page`, `cve_history.render_page_body` |
| 10 Entity with a finding (2,004) | moved | `render_entity_page` |
| 11 Entity without a finding (189) | redirect to `/entities/#<key>`, a line in a closed block there | `render_entities_index_page` |
| 12 Merged entity (24) | redirect to the page of the target. The list finds it by its old name | `entity_moved_to` |
| 13 Entity list | moved | `render_entities_index_page` |
| 25 Sources (392) | moved | `render_source_list_page` |
| 26 One source | moved | `render_source_page` |

The set of files in the output is the same as before (20,267, compared name by name). No address of `inventory.md` § 1 for these kinds is a 404. A stub leads to a page and never to another stub (tested).

## What the old pages showed

**Vulnerabilities.** Kept: title, the six-sources warning, "not judged safe", the link to the rules, each warning about an unread source or a damaged file, search, seven status chips, four selects, the count, up to 100 rows, "show more", the empty state with the public record, the computed advisories of an instance, rules, products, sources and reads, holes, data files. In a row: id, vendor and product, "and n more", title, exploited (KEV or not), public exploit, fix or "no action for customers", score, status and day, the finding, why, named in, came back on, withdrawn, rule. Moved: who says exploited, who gave the score, the CVSS version and the sources that name it stand on the page of the CVE when it has one, and in the row when it has none. New: a closed block "Every dropped CVE" with 272 links (D-079). Removed: the green line at the left of a row (decoration), the sentence that names its source twice.

**CVE with a finding.** Kept: title, description (whole, in a closed block over 420 characters), exploited, CVSS with version and whose score, fix, affected, fix per finding, products, sectors, regions, topics, tasks with their finding and date, older tasks, guidance lines, what was decided and its history, findings with older ones and those that only name it, connections, link to the graph, techniques with matrix and Navigator layer, sources with their source profile, NVD, cve.org and CISA KEV. Moved: definitions of techniques to `/attack/`, "Named together with it" into Connections. Removed: the badge "incl. single-source findings" (each finding says how many sources it has), the strip of dates and the split by section (both repeat the list of findings), "×n" counters.

**Dropped CVE.** Kept: id, product, title of the record, facts, decision, reason, the agent's note (now quoted and named as such), history, links to the public record. New: the findings that name it. Removed: the sentence about how the pipeline works.

**Entity with a finding.** Kept: all of the list for a CVE that applies, other names, CPE and package names, first finding, count by priority. Rows now show priority and a date with year. New: exploited CVEs of the entity as a fact. Moved: definitions of techniques to `/attack/`. Removed: notes written for the registry (D-174), the donut and the strip of dates (repeat the list), the name of the page among its other names. Findings per week stand in the Record.

**Entity without a finding, merged entity.** Kept: name, type, summary, in the closed block of the list. Removed: the empty page.

**Entity list.** Kept: search, type chips with counts, portions of 100, other names, links to sectors and regions, numbers by type. Removed: the rows of CVEs, which have their own list, and the numbers of CVEs by year.

**Sources.** Kept: search, chips for reliability, status, "not read lately" and topic, table, portions, the legend A to F. New: what Active, Candidate and Demoted mean. Moved: the numbers of ratings and states into the chips. Removed: colour of the rating (D-211), the two charts that repeated these numbers.

**One source.** Kept: name, what it is, address, reliability, status, topics, language, last read, last cited, findings that cite it, citations per week. Removed: the fetch notes and "quiet runs in a row", which are a log for the pipeline (D-214). They stay in `sources/sources.json`.

## Defect rows

State cells are updated in `site-defects.md`.

- Closed: D-014, D-018, D-035 to D-038, D-075, D-076, D-078, D-079, D-080, D-113, D-116, D-120, D-154 to D-170, D-172 to D-180, D-182 to D-184, D-187, D-188, D-211 to D-215, D-270 to D-273.
- Closed on my pages and open for others: D-110 (Graph, ATT&CK), D-111 (Changes), D-114 (other pages with chips), D-117 and D-181 (`/attack/`), D-171 (topics, regions, sectors), D-267 (Hunt, Changes, Threat model).
- By eye only, no test can see them: D-038, D-113, D-160, D-162, D-163, D-175, D-177, D-180. D-157 is closed by the rule for `select`. Nobody looked at it in Safari.

## New defects and open points

1. The count that `app.js` writes over a list has no thousands separator: "First 100 of 2004". The build writes "2,004". Shared script, for the commander.
2. The notes of agents in `state/cve_history.jsonl` hold words of the pipeline ("Reopen when …"). They are quoted as data. A cleaner text needs a rule in the prompt.
3. An old address `/entities/?type=cve` now shows all names, because the list holds no CVE. The line above the list links Vulnerabilities.
4. `_facet_name("regions", …)` prints "Russia Cis".
5. On Microsoft Windows a registry path breaks inside itself at 360 and 390 px in an opened block. It is one string without a space, so I left it.

## For the commander: shared helpers

- `finding_row` has a new parameter `last_change=False`. The default is unchanged, so no other page changes.
- `render_redirect_page` prints the raw address in its fallback text ("/entities/product%3A…"). A name would read better.
- `.loadbtn`, `.list-end` and `.filter-empty` in my CSS block style what `app.js` writes. Every lane with a list needs them, so they belong in the shared part, or `app.js` writes the class `btn`.
- Count in `app.js`: see point 1 above.
- Links of other lanes to a merged record go through its stub and work. `entity_moved_to` gives the final address.
- `site/assets/css/styles.css` is untouched. The rules for `.vn-*`, `.fstrip`, `.esec-h`, `.pivot-panel` and `.cite-details` have no user on my pages any more.

## New components, for `design-system.md`

- `select_field(label, name, options, selected="")`: a select with its name above it.
- `filter_box(panel, open=False)`: the closed block "Filter" with the number of filters that are on. It needs a script and is hidden without one. `open=True` beside a table on the desktop, and `app.js` closes it on the phone.
- A list with filters is `table` plus `text_field` and `filter_box` in the side column.

## Tests

| Command | Result |
|---|---|
| `python3 site/build.py` | exit 0, no warning, `site size: 288.2 MiB in 20267 files` |
| `python3 site/test_build.py` | all passed, browser check skipped |
| `python3 site/test_cve_pages.py` | 192 of 192 |
| `python3 site/test_components.py` | all passed |
| `python3 site/test_exports_guidance.py` | 46 of 46 |
| `python3 tools/test_filled_profile.py` | 52 of 52 |
| `python3 tools/check_run.py --all --fast` | exit 0, 2 warnings that only say `--no-build-tests` |
| `node --check` of `browser_check.js` and `vulns.js` | good |

`site/browser_check.js` was **not run** here: Playwright finds no browser in the sandbox (exit 77). My block and the changed `/vulnerabilities/` checks are therefore new code that has only passed the syntax check. I tried the same steps by hand in the pane, except the pages without a script and the case "data does not load".

Baseline before the lane: 342.3 MiB.

## Measured in the pane

- `page_audit.js` plus a contrast count on 41 pages: the three lists, 8 CVEs, 16 entities, 4 dropped CVEs, 6 sources and the 4 largest pages. Light at 360, 390, 720, 1,040 and 1,440 px, dark at 390 and 1,040, blocks closed and open. Only finding: point 5 above. An earlier round in dark covered 70 pages at all five widths.
- Every built page of these kinds (4,321) read by a script: no dead link, no link to a stub, no dead anchor, no id or attribute twice, no heading level left out, no em dash.
- The rows of `vulns.js` against the rows of the build: 62 of 62 the same.
- Search on Vulnerabilities by CVE id, product and vendor finds the row. An unknown CVE says "That is not an all-clear". The status chips work with Tab and Return.
- Old addresses: `/cves/?q=`, `/cves/?state=dropped&exploited=1`, `/stream/#rules`, a merged name, a name without a finding, a CVE only named. All lead to the right place and open the closed block.
- Entity list: portions, search, address, empty state. Sources: two filters from the address.

**Not looked at:** Safari and Firefox, a real phone, a screen reader, the pages without a script, the computed advisories of an instance with real rows (only in the tests).

**Pictures wanted from the commander:** Vulnerabilities at 390 in WebKit (selects), `/entities/actor%3Athegentlemen/` at 1,440 and 390 in light, `/entities/CVE-2026-103052/` at 390, `/sources/` at 390 with the filter open.

## Docs

The labels that the docs quote follow the page: `docs/operating.md`, `docs/pipeline.md`, `docs/vulnerability-layer.md`, `docs/vulnerability-rules.md`, `docs/architecture.md`, `README.md` (words only).

Skills used: frontend-design, design-system, accessibility-review, ux-copy, testing-strategy.

Confidence: high for content, links and layout in Chromium. Medium for the new browser checks, which no browser has run.

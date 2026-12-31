# Lane w4-analyst: ATT&CK, Graph, Threat model, Hunt, Trends

Worktree `.claude/worktrees/agent-a79d9af02ca9ad9f4` on `e539eef65`. Nothing is committed.

## State

| Kind | State | Page size before and after |
|---|---|---|
| 14 ATT&CK `/attack/` | moved | 1,606,283 to 1,324,098 B |
| 15 Graph `/graph/` | moved | 16,385 to 16,304 B |
| 16 Threat model `/threat-model/` | moved | 256,260 to 185,628 B |
| 17 Hunt `/hunt/` | moved | 415,668 to 456,270 B |
| 18 Trends `/trends/` | moved | 25,757 to 32,833 B |

Build: `site size: 342.0 MiB in 20268 files`, exit 0, no warning. Before the lane: 342.3 MiB in 20,267 files.

## What each page shows (kept, moved, removed)

**ATT&CK**
- Kept: every tactic, the count per technique over 30 days or all findings, the pinned version, how to read it, three Navigator layers, the comparison of up to 8 names with three modes and its layer export, definition, MITRE link, names and findings per technique.
- Moved: techniques without a finding into one closed line per tactic. The count of sub-techniques into the opened technique. A click on a cell opens the technique in a dialog. Without a script it goes to the block below.
- Removed: one row per tactic for the same technique (each stands once now). The box that scrolled in itself.

**Graph**
- Kept: search, starting points, reach, kinds of names, kinds of lines, facts, neighbours, path, zoom, move, the 20 most connected names, how to read it.
- Moved: the facts of the picked name into the margin (below the drawing on the phone). The connections into a list of buttons under the drawing, so the page works by keyboard and without the drawing.
- Removed: the empty frame before a pick. "Pin" is only "Let it move", after a name was dragged.

**Threat model**
- Kept: events, scenarios, requirements, organization, attack surface, exclusions, all seven rankings with every row, trend, confidence, weight, last fact, comparison with the audit, pins, new names, rising and falling, hit rate, blind spots, incidents in the sector, method, link to the data.
- Moved: the order is now what comes up, the landscape, the rankings, then the organization, then the method. Everything that is not set stands once, under "Not filled in yet".
- Removed: the four short lists (they were the first rows of the tables). Findings three to five of a row (the data file has them, and the page says so). "(public sector)" on each row. Names of files and keys. The id of an event or a scenario as text (it stays as the anchor).

**Hunt**
- Kept: all 163 findings by priority, detection and triage text, techniques, layer, CVEs, exploitation, fix, search with `?q=`, data and layer links.
- Moved: from the sixth finding of a priority on behind one line with their number. Long paragraphs are points, one for each sentence. Sources are numbers, as on the finding.
- Changed: "Rule out" is "Triage". The date is the last change.

**Trends**
- Kept: seven themes, 12 full weeks, the running week, most active names, new names, techniques.
- Moved: the numbers of each week into a closed table with a week per row. The total of 12 weeks is its last row.
- Changed: techniques count over 30 days like the names (28 before). Bars on one scale instead of lines.
- Removed: the column "Findings 1" of new names.

## Redirects (D31)

This lane builds none. The jump from `#T1078-TA0003` to `#T1078` that an earlier state of `attack.js` had is out again, with its check. No link on the five pages leads to a redirect or to a missing page or anchor (checked over the whole build, links from other pages into these five included). `/threat-map/` is not mine: `docs/pipeline.md` line 1746 names it and needs an edit with the lane that removes it.

## Defects

Closed (the test stands in the row): D-005, 006, 009, 015, 045 to 050, 052 to 058, 099, 100, 101, 145, 151, 189 to 207, 246 to 252, 262 to 266.
Gone: D-064 (one Microsoft IIS in the registry).
Closed on my pages, open elsewhere: D-016 (closed on the five analyst pages), D-110, D-117, D-181, D-254, D-267.
Open: D-051 in one part (seven themes in two columns leave the seventh alone). D-253 by intent: a kind of technology has no page, so its name is no link.

D-246: the page now says "Of the 21 that were not held, 15 fitted no row and 6 name no way in, product or actor, so no row could fit."

Closed by eye only, and said so in the row: D-054, 056, 099, 100, 193, 195, 196, 198, 199, 206, 207, 248, 252, 263, and the legend of D-189.

## New defects

1. `site/page_audit.js` leaves out every `.stack thead`, also at widths where the head shows. The head "Confidence" broke inside itself at 720 and 1040 px and the audit said nothing. My block in `browser_check.js` checks it for the rankings. The rule should skip the head only below 720 px.
2. The heading of a dialog (`siteDialog` in `theme.js`) is a `span`, so the headings in the technique dialog start at the third level. It should be an `h2`.
3. The search field of `/hunt/` says "or search the whole site" for an empty result without a link to it.

## New components (`site/components.py`, block LANE ANALYST)

`keep_whole`, `heat`, `heat_words`, `heat_legend`, `matrix_cell`, `matrix`, `picker`, `choice`, `graph_box`, `hunt_item`, `dossier`, `lines`, `ranking`. Tokens in `site.css`: `--heat-1` to `--heat-5`, `--cell`, `--pick-h`, `--g-*` for eleven kinds in both themes. New script `site/assets/js/pick.js`: one field that finds names, for ATT&CK and Graph.

## Shared things for the commander

- `config/branding.yaml`: the seven theme titles lost "items / week" and their hyphens. The keys are the same.
- `test_components.py`: the check "every class has a rule" now ignores a name that ends with a hyphen (`heat-`, `dot-`), because the code completes it. The block of the lane checks each full name.
- `attack_text` in `build.py` unescapes a definition of MITRE. The entity page needs it for D-181.
- `keep_whole` keeps a CVE, a day and a percentage on one line. Changes and the entity pages need it for D-254.
- The old `--g-*` tokens in `styles.css` are used by no page of mine. They go with the file.

## What `design-system.md` should say

- ATT&CK cells: five steps of one tint of the text colour. The count stands in the cell, so the tint is never the only sign.
- Graph colours are tokens of `site.css` and mean the kind of a name. A CVE is also a square and a technique a triangle. Each has 3 to 1 on the ground.
- A list that a drawing shows is always there as text too.
- `ranking` sets the first column to 32 % from 720 px and 37 % from 1040 px. Wider breaks "Confidence" at 1040.
- Levels are words. Red, amber and green keep their one meaning.

## Tests

`test_build.py`, `test_cve_pages.py` (177 of 177), `test_exports_guidance.py` (46 of 46), `test_components.py`, `test_filled_profile.py` (52 of 52), `check_run.py --all --fast` (0 fail, 2 warnings that name the skipped tests): green.
`browser_check.js`: five addresses, two opened states and one lane block. It passes `node --check`. **It never ran here**: no browser starts in the sandbox. The steps of the block for Graph, ATT&CK, Hunt, columns and cards were run by hand as a script in the browser pane at 390 and 1440 px and passed. The check of the heads and of the phone targets ran the same way.

## Looked at and measured

`page_audit.js` at 360, 390, 720, 1040 and 1440 px, closed and with all blocks open: nothing found on the five pages, on the graph with Akira picked, on a comparison of two and of three names and on a filtered Hunt page.
Seen by eye: dark at 1440 and 390, light at 1440 and 390 for all or part of each page, 720 light (Threat model, Graph, Trends), 1040 (Threat model, ATT&CK, Hunt). Opened states: name picked, path, technique dialog, comparison, filter with one and with no match.
Not looked at: a real phone, a screen reader, dragging and pinching the graph, scenarios and requirements with real records (the example has none, the tests render them), Trends and Graph at 1040 by eye.

Pictures wanted: graph with a name picked (1440, 390), technique dialog (390), comparison (1440), Hunt with a filter (390), threat model rankings (720).

Skills used: frontend-design, design-system, accessibility-review, ux-copy, testing-strategy.

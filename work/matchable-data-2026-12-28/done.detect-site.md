# Done: stream `detect-site` (Detection items and code on the site, Part 5 site side)

Brief: `work/matchable-data-2026-12-28/spawn.detect-site.md`. Nothing is committed. The tree holds the change.

## Result in short

- The site reads the Detection list with the gate's parser. A code block stands under its item on the finding page, on `/hunt/` and on the page of a name, with one line that names its format, its origin and how far it was checked.
- `data/hunts.json` has `detection_items[]` on a record in the list form. No other export has a new key.
- No entry on file is in the list form yet (0 of 1358), so the store shows no code today. The fixture entry in the small test repository shows it.
- Old output is unchanged: proven on a full build of the store, file by file (below).
- The gate does **not** refuse everything the build stops on. Five gaps are listed below. The gate was not changed.
- `tools/check_run.py --all` exits 1 because of three tool tests that fail on another stream's uncommitted files. None is in a file of this stream.

## Files changed

| File | What |
|---|---|
| `site/reader_view.py` | `labelled_runs` splits with `wb.paragraphs` and knows a hanging fence by `wb._HANGING_FENCE_RE`. New: `detection_items(entry, md=None)`, `detection_lead(md)`, `open_items(lead, items, bound)` |
| `site/components.py` | `code_block(code, *, format, origin, license="")`, the constants `CODE_FORMATS`, `CODE_CHECKED`, `CODE_UNCHECKED` |
| `site/assets/css/site.css` | two rules: `.code`, `.code pre` (tokens only) |
| `site/build.py` | `_fold_line`, `_detect_list`, `_labelled_md`. Used in `_line_section` (finding page), `_hunt_row` (`/hunt/`), `render_entity_guidance` (page of a name), `build_hunts` (`detection_items`), `_feed_guidance_html` and `entry_ticket_md` (label on its own line above a list). `HUNTS_COMMENT` and the `hunts.json` line of `llms.txt` name the new key |
| `site/test_build.py` | two new sections (56 checks), the fixture entry in the small repository of "a whole build", 6 checks on the built files |
| `site/test_components.py` | section "detection code" (6 checks), `code_block` in the table "every component escapes" |
| `site/test_exports_guidance.py` | section "detection code" (7 checks) |
| `docs/pipeline.md` | the `hunts.json` item of the site section, and one sentence in § Detection code (the site is a fourth user of the parser). Only these two places: the file has another stream's edits too |
| `site/README.md` | one paragraph on the list form, the `hunts.json` line of the tree |
| `.claude/memory/design-system.md` | one line in the components table |

Not touched: `site/data_keys.json`, `site/stix_model.py`, `site/misp_model.py`, `tools/`, `prompts/`, `.claude/agents/`, `entries/`, `runs/`, `retros/`, `state/`.

## How the site and the gate share one reading

- There is one parser of items: `detection_items()` in `tools/word_budget.py`. `reader_view.detection_items` calls it and only renames the keys for the export (`class` to `telemetry`, `sign` to `text`).
- `labelled_runs`, which cuts the body into its labelled lines, now splits with the gate's `paragraphs()` (an empty line inside a fence ends no paragraph) and keeps a hanging fence in its list by the gate's own pattern. The site has no fence rule of its own.
- When is a Detection part "in the list form"? The same answer as `tools/entry_record.py outline`: it has items, and the entry's first fire ran prompt v4.171 or later (`wb.ITEMS_SINCE`), or an item carries code. Everything else goes the old way, byte for byte.
- The test: `site/test_build.py`, section "the Detection list and its code". Six texts (a fence under its item, under the last item, with an empty line inside, between two items behind an empty line, a list without code, a paragraph) go through both readers. The Detection text, the items and the other labelled lines must be equal.
- The cut (`reader_view.open_items`) counts the words of the signs only and moves whole items. A block is never counted and never split. Test: 12 items of 14 words, each with a rule, bound 110: 7 open, 5 folded, every block whole on its side.

## The `hunts.json` record of the fixture entry

From a build of a scratch repository with the same text as the fixture of `site/test_build.py` (`entries/2026-06-30/full-detect.md`, run `2026-06-30T0600Z-intel` at v4.171). The gate's `detection-code` check passes this entry.

```json
{
  "affected_products": [],
  "detection": "Search the last 30 days.\n\n- Process creation: `osascript` or `powershell.exe -enc` started under `node` or `npm` (Sysmon EID 1, auditd `execve`) ([Example PSIRT, 2026-06-30](https://example.com/advisory-full-detect)).\n  ```sigma derived\n  title: Interpreter started by a package install\n  status: experimental\n  logsource:\n    category: process_creation\n  detection:\n    selection_parent:\n      ParentImage|endswith:\n        - '/node'\n    selection_child:\n      - Image|endswith: '/osascript'\n    condition: all of selection_*\n  ```\n- Network telemetry: DNS over HTTPS to a resolver that is not the corporate one.\n- File system: a new script in the folder of the package ([Example PSIRT, 2026-06-30](https://example.com/advisory-full-detect)).\n  ```commands source license=CC-BY-4.0\n  find . -path '*/node_modules/*' -name '*.sh' -newer package.json\n  ```",
  "detection_items": [
    {
      "code": {
        "format": "sigma",
        "origin": "derived",
        "text": "title: Interpreter started by a package install\nstatus: experimental\nlogsource:\n  category: process_creation\ndetection:\n  selection_parent:\n    ParentImage|endswith:\n      - '/node'\n  selection_child:\n    - Image|endswith: '/osascript'\n  condition: all of selection_*"
      },
      "telemetry": "process-creation",
      "text": "`osascript` or `powershell.exe -enc` started under `node` or `npm` (Sysmon EID 1, auditd `execve`) ([Example PSIRT, 2026-06-30](https://example.com/advisory-full-detect))."
    },
    {
      "telemetry": "network-telemetry",
      "text": "DNS over HTTPS to a resolver that is not the corporate one."
    },
    {
      "code": {
        "format": "commands",
        "license": "CC-BY-4.0",
        "origin": "source",
        "text": "find . -path '*/node_modules/*' -name '*.sh' -newer package.json"
      },
      "telemetry": "file-system",
      "text": "a new script in the folder of the package ([Example PSIRT, 2026-06-30](https://example.com/advisory-full-detect))."
    }
  ],
  "exploited": false,
  "headline": "Fixture package starts an interpreter",
  "id": "2026-06-30/full-detect",
  "kev": false,
  "kind": "threat",
  "last_changed_at": "2026-06-30T06:00:00Z",
  "layer_url": "https://ctipilot.ch/entries/2026-06-30/full-detect/attack-layer.json",
  "markdown_url": "https://ctipilot.ch/entries/2026-06-30/full-detect/index.md",
  "permalink": "https://ctipilot.ch/entries/2026-06-30/full-detect/",
  "priority": "high",
  "product_keys": [],
  "techniques": ["T1059"],
  "triage": "Builds start interpreters under `node` too. The sign is the interpreter and the foreign resolver in one process tree."
}
```

The line under each block on the pages reads: "Sigma rule, written from the cited source: structure checked, not tested on live data." and "Commands of a manual check, taken from the cited source under the license CC-BY-4.0: not checked, not tested."

`site/data_keys.json` was unchanged at this point. **Correction (see Follow-ups):** the sentence that stood here said the first published entry in the list form would make the key test fail. That was wrong. The test only looked for a promised key that is gone, so an added key never failed it, and it runs on the small repository, not on the store.

## Proof that old output is unchanged

1. **Full build, file by file.** Two copies of the tree in scratch, equal but for four files (`site/build.py`, `site/components.py`, `site/reader_view.py`, `site/assets/css/site.css`), one with them as committed at HEAD, one as they stand now. Both built over the whole store: 1358 entries, 15,732 files each.
   - 8,969 files are byte-identical.
   - 6,760 files (every HTML page) differ only by the version token of the stylesheet in their links (`4b8b02d206` to `e592f4f0d8`). With the token replaced they are byte-identical.
   - 3 files differ otherwise: `assets/css/site.css` (the two new rules), `data/hunts.json` (the `_comment` only: its 175 records are equal as written, and 0 have `detection_items`), `llms.txt` (the one line about `hunts.json`).
   - No feed, no STIX file, no MISP file, no `alerts.json`, no `briefbook.json`, no CSV changed by one byte.
2. **Against the build before the change** (sha256 of all 15,732 files, taken at the start): the same 6,763 files differ, 8,969 are equal, no file is new or gone.
3. **Store test in `site/test_build.py`** ("no entry on file reads differently"): for each of the 1358 entries, the labelled runs of the body and of every changelog section equal those of the old function (kept verbatim in the test), and the guidance of the exports, the hunt record and the ticket text are what they were. Output: `1358 entries on file read as before the list form, 0 are of it`.
4. **Ids**: `site/test_exports_guidance.py` pins the STIX report id and the five MISP text attribute uuids of an old entry to the values the modules gave before this change (computed with the modules as committed). A new Detection text moves only its own MISP attribute uuid, which is seeded by its value, as for any text change. `TEXT_FORMAT_AT` is pinned to `2026-12-26T16:30:00Z`.

The feed label fix (a label on its own line above a text that starts as a list) changes no file of the store: no Detection text in a feed today starts with a list item.

## Last lines of each command

| Command | Result |
|---|---|
| `python3 site/test_build.py` | exit 0, `All tests passed.` (1757 checks. Two browser checks skipped: `no browser starts here`) |
| `python3 site/test_components.py` | exit 0, `All component tests passed.` |
| `python3 site/test_exports_guidance.py` | exit 0, `53/53 passed` |
| `python3 site/test_cve_pages.py` | exit 0, `193 of 193 checks passed` |
| `python3 site/build.py`, first | exit 0, `entries=1358 … cachebust=e592f4f0d8 · writes=6763 skips=8969`, `site size: 294.6 MiB in 15732 files`, no line with a warning |
| `python3 site/build.py`, second | exit 0, `writes=0 skips=15732`, `site size: 294.6 MiB in 15732 files`, no line with a warning. The second run writes nothing |
| `python3 tools/check_run.py --all` | **exit 1**: `summary: 37 pass · 1 warn · 3 fail · 16 acknowledged`. See below |

Size of the built site: 294.6 MiB in 15,732 files before, 294.6 MiB in 15,732 files after.

**The three failures of the gate are not in this stream's files.** All are `tool-tests`:
- `test_filled_profile.py` and `test_vuln_known.py`: `test_no_rule_threshold_or_product_stands_in_a_script` fails on `vuln_stream.py`, `line 206: m.get('src') == 'github'`. That line is in the uncommitted diff of `tools/vuln_stream.py` (another stream).
- `test_vuln_rows.py`: `test_a_line_that_was_not_written_is_owed_named_and_written_when_its_row_is_made_again` (74/75). `tools/test_vuln_rows.py` and `tools/vuln*.py` have uncommitted edits of another stream.

The one warning is the known one: the duration of audit run `2026-12-27T1406Z`. Every site suite the gate runs passes.

## The build's own stops against the gate's scan

Tested with invented code in a small scratch repository: the gate's `check_detection_code` on the entry, then a build.

The gate refuses first, as the brief expects:
- A key-shaped string in a `commands` block (the gate calls `build.scan_for_secrets`, the same patterns).
- A word in the shape of a renderer placeholder (`CODE1`).
- A clean block passes both.

**Gaps: the gate passes, the build stops (exit 4) or warns.** The gate was not changed.

| # | Code holds | Gate | Build | Note |
|---|---|---|---|---|
| 1 | a key-shaped string in a `tags:` line of a Sigma rule | passes | exit 4, secret-shaped token on the page, `/hunt/`, the feeds, the Markdown twin, the JSON files | the gate blanks `tags` and cited `references` of a rule before its key scan |
| 2 | a key-shaped string directly followed by a non-ASCII letter | passes | exit 4 in `data/alerts.json`, `data/briefbook.json`, `data/hunts.json` | the gate scans the text, the build scans JSON, where the letter is an escape and the pattern's end matches |
| 3 | an em dash, for example in a comment line | passes | exit 4, "em dash in 1 rendered file(s)" | the dash check spares `<pre>` and `<code>`, but the ticket text of the page carries the code as Markdown |
| 4 | the words `http-equiv=refresh` without quotes | passes | exit 4, "sends the reader on by itself", on the page and `/hunt/` | with quotes it passes both |
| 5 | `?utm_source=` | passes | exit 0 with a self-check warning | breaks the rule of zero warnings |

Gaps 3, 4 and 5 are older than code blocks: an inline code span with the same content in a paragraph of an older entry stops the build in the same way today (tested). A block only makes such content more likely. Gaps 1 and 2 are new with the gate's key scan of blocks. Until the gate closes them, a fire could publish code that passes the gate and stops the site build.

## Not done, not proven, choices the brief did not make

- **No browser ran.** The layout of a code block (a long line scrolls inside its block, the phone width) is not checked by any tool here. See "by hand" below.
- **The page of a name** (`render_entity_guidance`) shows the list and its code too. The brief names the finding page and `/hunt/` only. Without this, that page would have shown the code without its line.
- **The feed HTML** shows a block as `<pre><code>` without the line about format, origin and test status: the renderer drops the fence line, and the brief says the feeds keep the text as it is. The line exists on the pages only.
- **The ticket text** gets the label on its own line only for an entry in the list form, so no older page moves. The feed gets it for every text that starts as a list, as the brief asks.
- `telemetry` is `null` on an item that opens with no known class. This can only happen on an older entry that gained code, or on an entry the gate fails.
- An entry with a fence the gate refuses (a loose fence, an empty line before it) is not in the list form for the parser. It goes the old way, where a cut could split the block. The gate stops such an entry before it is published.
- `HUNTS_COMMENT` changed, so the `_comment` of `hunts.json` changed. The records did not.
- A format of an organization's own (`detection.formats`) shows by its name and with "not checked, not tested".
- No JSON Schema, no Sigma file per item, no STIX `pattern`, no download button: out of scope.

## By hand, for the operator

On a machine with a browser (Playwright installed):

1. `python3 site/test_build.py`. It runs `site/browser_check.js` on its small repository, which now holds the fixture entry with two code blocks. Whether that check opens this entry's page depends on the pages it picks: it has no check written for a code block.
2. `python3 site/build.py`, then `node site/browser_check.js site/_site`. The store has no code block yet, so this shows only that nothing else moved.
3. Look once at a page with a block, wide and at phone width: the finding page of the fixture entry, `/hunt/`, and the page of a name. The block should scroll sideways inside itself, and the small line should stand directly under it. The quickest way is a scratch copy of the repository with one entry in the list form.

## Open questions

1. `site/data_keys.json`: add `detection_items` now (the key test would then fail, because the store has no such record), or teach the key test an optional key? Today the first published entry in the list form breaks that test.
2. Gaps 1 to 5: should the gate's `detection-code` scan take them (the stream that owns `tools/check_run.py`), or should the build spare code in the ticket text (gap 3) and in `<pre><code>` (gap 4)?
3. Should the feed carry the line about format, origin and test status under a block?
4. Is the list on the page of a name wanted, or should that page show the signs without code?

## Follow-ups

Asked by the coordinator after the first report (decisions D31 to D33, and one must-fix). Nothing is committed.

### Files changed in this round

`site/data_keys.json`, `site/build_stops.py` (new), `site/build.py`, `site/components.py`, `site/test_build.py`, `site/test_components.py`, `site/README.md`, `docs/pipeline.md` (my own sentence in the `hunts.json` item), `docs/architecture.md` (one table line for the new module).

### 1. The key test knows an optional key (D31)

**My first report was wrong on this point.** The key test never failed on an added key: it only looked for a promised key that is gone, and it runs on the small repository. So the first published entry in the list form would have passed anyway. The built store holds 52 keys and 32 record types that `site/data_keys.json` does not name, all legal under the old rule "a key may be added, none removed".

What is built:
- `site/data_keys.json`: `hunts:items[]` names `detection_items?`. Two new types: `hunts:items[].detection_items[]` = `code? telemetry text`, and `hunts:items[].detection_items[].code` = `format license? origin text`.
- A key with `?` is optional: a record may have it, no record must. Inside an optional record the plain keys are promised (`telemetry` and `text` on every item, `format`, `origin` and `text` on every block). This is a little stricter than "all optional", and it is what the build writes.
- A type that names an optional key names all its keys: there a key that is neither promised nor optional fails. A type without one may still gain a key, as before. **I did not make every type closed**: that would fail today on the 52 unnamed keys, among them keys other streams add right now. Say if you want the strict rule everywhere. It needs those keys listed first.
- `data_key_defects()` in `site/test_build.py` holds the rule, with 7 cases. The small repository holds a hunt record with the items and one without, and both pass.
- `site/README.md` says in the line of `data_keys.json` what optional means. `docs/pipeline.md` now says the file names the key with `?`.

### 2. The feed carries the line under each block (D33)

- New `components.code_line(format=, origin=, license=)` returns the line as plain text. `code_block` writes its caption from it, and the feed writes `<p>` + the same line under each `<pre><code>`, inside the item of the block. A test compares the captions of the page with the lines of the feed.
- `_feed_detect_html` in `site/build.py` renders the Detection part of an entry in the list form for the feed. An older Detection text goes the old way: a test compares it with the Markdown rendering.
- Old output: after this round the build rewrote 18 files, none of them a feed, an entry page or a data file of this stream (16 pages under `about/` from changed docs and prompts, `sitemap.xml`, and `data/cve-history.json` of another stream). All four feed files are byte-identical.
- One thing to know: 13 older entries have a Detection text that opens with a list item. None is in a feed file today. The label fix of the first round (label on its own line above a list) would change the feed HTML of such an entry if it were in the feed window. The brief asked for that fix.

### 3. The page of a name

Kept as built: the list with its code and the line.

### 4. What stops the build on a code block today (for D32)

All in `site/build.py`. Line numbers as of this tree.

| Stop | Where | Importable from `tools/` |
|---|---|---|
| Key-shaped string, exit 4 | `scan_for_secrets(text)` l.342, with `_SECRET_PATTERNS` l.269 and `_SECRET_ANCHORS` l.313. Called on every written file in `self_check` l.11807 | Only by `import build`, the whole module. The gate does this already (`_key_shapes`, `tools/check_run.py` l.2198). The import takes 0.8 s. Not moved |
| Renderer placeholder, exit 4 | three patterns, local to `self_check` (l.11658 to 11660). The build stops on a NUL byte or on `(?<![A-Za-z])CODE\d+(?![A-Za-z])`. `LINK\d+` alone only opens the check | Not importable: locals. **Not moved**, see below |
| Em dash, exit 4 | `build_stops.EM_DASH` and `build_stops.CODE_SPAN_RE`, used in `self_check` l.11773 to 11779 | Yes, moved: `site/build_stops.py` |
| Refresh, exit 4 | `build_stops.REFRESH_RE`, used in `redirects(root)` l.11550, called at l.12714. It reads built `.html` files, not text | Yes, moved |
| Tracking parameter, warning | `build_stops.UTM_RE`, used in `self_check` l.11751 | Yes, moved |

`active_markup(page)` (l.11566) does not stop on a code block: code is escaped (tested with a script tag in a block).

**Moved:** `site/build_stops.py` is new. It imports only `re` and holds `EM_DASH`, `CODE_SPAN_RE`, `REFRESH_RE`, `UTM_RE`, which were a constant and three locals of `site/build.py`. The build reads them from there. Behaviour is unchanged: a test pins each pattern letter for letter, and the build's output did not move.

**Not moved: the placeholder patterns.** `tools/test_check_run.py` l.3212 reads `site/build.py` as text and asserts that the gate's `_PLACEHOLDER_SHAPES` stand there as `re.compile(r"…")`. Moving them broke that test (I tried: `test_filled_profile.py` went to 53/54), and the file is not mine. For D32: move the three lines into `build_stops.py`, let `self_check` read them, and change that one assertion in the same commit.

**How each pattern meets a raw block.** The build looks at rendered files, so the gate must apply each pattern to the form the build sees:
- Key: `scan_for_secrets(code)` and also `scan_for_secrets(json.dumps(code))`. The data files are written with ASCII escapes, and there a key followed by a non-ASCII letter matches (checked: raw no hit, as JSON a hit). For `sigma`, scan the whole block: the gate blanks `tags` and `references` first, the build does not.
- Em dash: any `EM_DASH` in the block. `CODE_SPAN_RE` does not help: the ticket text of the page (`<textarea data-ticket>`, `components.hand_over`) carries the Markdown outside `<pre>` and `<code>`.
- Refresh: `REFRESH_RE` on the HTML-escaped block. Raw `http-equiv=refresh` hits. With quotes it does not, because a quote is an entity on the page (checked).
- Tracking parameter: `UTM_RE` on the HTML-escaped block. `?utm_x=` hits, `&utm_x=` does not, because `&` becomes `&amp;`.

The same three stops reach an inline code span of prose today. D32 covers blocks only.

### 5. Must-fix: the store test in an instance

The store test expected more than 1000 entries. In the tree of `tools/test_filled_profile.py` (a filled profile, no entries) it failed. It now compares each entry on file with the old reading and expects no number, so it holds on an empty store and on an organization's own store.

### Commands of this round

| Command | Result |
|---|---|
| `python3 tools/test_filled_profile.py` | exit 0, `54/54 passed in 51 s` |
| `python3 site/test_build.py` | exit 0, `All tests passed.` (1776 checks, browser checks skipped) |
| `python3 site/test_components.py` | exit 0, `All component tests passed.` |
| `python3 site/test_exports_guidance.py` | exit 0, `53/53 passed` |
| `python3 site/build.py`, first | exit 0, `writes=18 skips=15714`, `site size: 294.6 MiB in 15732 files`, no warning |
| `python3 site/build.py`, second | exit 0, `writes=0 skips=15732`, no warning |

`python3 site/test_cve_pages.py` after the last edit: `203 of 203 checks passed`.

`python3 tools/check_run.py --all` after the last edit: exit 0, `summary: 39 pass · 1 warn · 0 fail · 16 acknowledged`. The one warning is the known duration of audit run `2026-12-27T1406Z`. The three tool test failures of the first round are gone (the other stream's files were committed in between).

### Still open

- The strict rule for every type of `data_keys.json` (above).
- No browser ran. The feed line and the code block are checked as markup only.

## Fix round

After `review.detect-site.md`, decisions D42 and D43. Started on a clean tree at `2787ebeb0`. Nothing is committed.

### Files changed in this round

`site/reader_view.py`, `site/build.py`, `site/build_stops.py`, `site/text_guard.py` (new), `site/test_build.py`, `site/README.md`, `docs/pipeline.md`, `docs/architecture.md`, `.claude/memory/design-system.md`, and two edits under `tools/`, both named in part 4: one line in `tools/check_run.py`, one assertion in `tools/test_check_run.py`.

Other streams changed files in the checkout while this round ran (`tools/vuln_engine.py`, `tools/test_vuln.py`, `docs/vulnerability-layer.md`, `docs/adr/0084-…`, one line about `ranges_complete` in `docs/pipeline.md`, `done.facts.md`). None of it is mine.

### 1. M1 (D42): the card says the same about a block as the page

- `render_markdown` takes `code_lines=True`. A fence whose first line says what the block is (`sigma derived`, `commands source license=…`) then renders through `components.code_block`, the function the page uses, so the line comes from `components.code_line` everywhere. Any other fence stays a plain `<pre>`. The rule of the fence line is not written a second time: `reader_view.fence_line` asks the gate's parser (`wb.detection_items`, `wb.detection_defects`) about one item with such a fence.
- The flag is passed for the text of an entry: the card (`render_entry_card`), a changelog block (`render_update_block`), the prose of a finding page (`_entry_prose`), a line of the hunt page (`_hunt_text`) and the feed lines. The docs, the run records and the threat model render as before.
- A block stands once per item. The labelled lines that follow the card in an item feed (`_feed_guidance_html`) show the Detection part of an entry in the list form without its code (`wb.strip_code`). The card above them holds each block with its line. `_feed_detect_html` is gone.
- The empty box: for an entry in the list form the list that follows the Detection label moves into the box of the label (`_callout_takes_list`, a balanced scan of `<ul>`, an inner list included).
- So the daily feed, the item feeds and `html` of `briefbook.json` show each block once, with its line. The test on the small repository counts per feed item `(2 blocks, line 1 once, line 2 once, 0 empty boxes)` and the same in `briefbook.json`.
- Only entries in the list form change. The store test renders, for each of the 1358 entries on file, the card, the feed lines and every changelog block, once as now and once with the old renderer (every fence plain, the box untouched), and compares byte for byte: no entry moved. A second assertion shows that the comparison can fail (the fixture in the list form differs).

### 2. S1: text inside a fence is code

`reader_view.labelled_runs` searches for labels in a copy of the block whose fence lines are blanked (`_without_code`, positions kept) and cuts the original. The test that feeds both readers the same texts has three new cases: `**Triage:**` and a glob with two asterisks in a commands block, `**Detection**` and `**Defender takeaway:**` in the description of a rule, each with the list directly under the label and once behind an empty line. For each case the test now also checks that the hunt record's text holds every item, that the page shows each block whole under its item with its line, and that the whole finding page shows no block twice.

### 3. S3 and S4: the site reads as the gate

- **Depth (S3).** `split_analysis` takes the Depth part from `wb.split_depth`: only a deep dive has one. A labelled line below `## Depth` goes to its part with its code, as `wb.detection_items` reads it, and the Depth part keeps the rest. So the page, `entry_insights` and the items agree. No entry on file has a `## Depth` heading, so nothing moved.
- **Two Detection lines (S4).** `reader_view.detection_runs(entry)` gives one record per Detection line, `{lead, items}`. `detection_items(entry)` is their items in order, equal to `wb.detection_items(body)` (the test compares). The page shows lead, list, lead, list. For an entry in the list form `entry_insights["detection"]` is both lines, so `detection` and `detection_items[]` of one hunt record say the same. An older entry keeps its first line (two entries on file have two Detection lines, and the store test holds them). `detection_items` no longer takes a text, so no caller can read a second text.

**What the gate does with these cases, and what it should do** (nothing changed in `tools/`):

| Case | The gate today | Wrong? |
|---|---|---|
| Detection below `## Depth` of a deep dive | `wb.detection_items` reads the items and the code check holds them. `wb.over` reports `label-after-depth`. No bound counts the words | No. The site now shows what the gate checks |
| Detection below a heading `## Depth` of an entry that is no deep dive | The heading is no border. Detection is a labelled line like any other | No |
| Two Detection lines | `check_labelled_lines` only WARNs (`labelled lines … repeated`). `wb.detection_items` reads the items of both | Yes, in strength. The contract says each label once, and a second Detection line gets a second word bound. The gate should FAIL a repeated label on a new entry. The site's reading is then only a fallback |

### 4. Owed to the gate

**The table.** `site/build_stops.py` has `table()`: one row per check of the self check that the text of an entry can reach, as `Stop(name, effect, reads, patterns, hits)`. `stop(name)` gives one row.

| Row | Effect | Reads | Patterns it reads |
|---|---|---|---|
| `placeholder` | stop | `page` | `PLACEHOLDER_BYTE`, `CODE_PLACEHOLDER_RE`, `LINK_PLACEHOLDER_RE`, `CODE_PLACEHOLDER_STRICT_RE` |
| `refresh` | stop | `page` | `REFRESH_RE` |
| `em-dash` | stop | `page-or-feed` | `EM_DASH`, `CODE_SPAN_RE` |
| `tracking-parameter` | warn | `page-or-feed` | `UTM_RE` |
| `key` | stop | `file` | none (it calls `text_guard.scan_for_secrets`, loaded on first use) |
| `feed-emphasis` | warn | `feed-content` | none |
| `feed-link` | warn | `feed-content` | none |

`self_check` and `redirects` of `site/build.py` take every one of these tests from its row (`build_stops.stop("…").hits`) and keep only the wording of the finding. They read no pattern of the module directly any more. `build_stops.feed_prose(xml)` gives the content of each feed item without `<code>` and `<pre>`, the text the two feed rows read. The row `placeholder` holds the build's whole condition (the loose patterns open, the byte or the strict form decides), so the gate can call the row and need not be stricter than the build on `EXIT_CODE1`. Behaviour is unchanged: a test compares each row with the old lines of the build on 25 texts, and the two feed rows on six.

Constraint I met: the gate's test holds every upper-case name of `build_stops.py` to a row of `_BUILD_STOPS` or `_BUILD_STOPS_NO_STOP`. So the new things there are lower case (`table`, `stop`, `feed_prose`, `Stop`, four private patterns of the feed), and the key scan could not move into that module.

**The two functions.** `_strip_controls` (with `_CONTROL_CHAR_RE`) and `scan_for_secrets` (with `_SECRET_PATTERNS`, `_SECRET_ANCHORS`, `mask_secrets` and their helpers) stand in the new `site/text_guard.py`, moved letter for letter (checked against `HEAD`). It imports `re` and `content_model`. `site/build.py` imports them under the names they had, so `build.scan_for_secrets is text_guard.scan_for_secrets`, and every user of `build.<name>` works unchanged (`tools/vuln_sources.py`, `tools/test_vuln.py`, `site/test_cve_pages.py`). The pins in `site/test_build.py` on both functions still run, and new ones hold the identity, the imports and that the build keeps no copy.

**Edits under `tools/`, exactly:**

1. `tools/check_run.py`, `_key_shapes`, one line: `import build` became `import text_guard as build`. Where the name comes from changes, nothing else. The gate no longer loads the build for the key scan (0.001 s, was about 0.8 s). The docstrings of `_key_shapes` and `_site_stops` are now a little stale ("the build is a large import", "It imports only `re`": the module also imports `functools` and `typing`). I left them.
2. `tools/test_check_run.py`, `test_the_gate_refuses_in_code_what_the_site_build_stops_on`: the assertion `all(f"build_stops.{n}" in site for n in names)` could not hold once the build reads the table. It became two assertions: every upper-case name is read by a row and `self_check` or `redirects` names every row, and the set of row names is the seven above, with a message that says which rows the gate runs and that it does not run the two feed rows yet. A new row in the table fails this test. No number of the record sites in `test_the_scan_sees_what_the_build_sees` changed.

**The two feed warnings: which text causes each.** Measured, not guessed: 32 texts at 19 places of an entry, through the feed items the build writes. `build.entry_feed_warnings(entry)` is new and does this for one entry (its item, one item per visible changelog record, the body of its days in the daily feed) and returns the rows hit. It needs the build (0.7 s to load). All 1358 entries on file return `[]` (5 s for all). `check_detection_code` passes every one of the texts below today. I asked no other check of the gate.

`feed-emphasis` (two asterisks left outside `<code>` and `<pre>`):

- In the body or a changelog section, outside a code span and a fence (story, Detection lead or sign, Triage, takeaway, list item, table cell, heading, quote): two asterisks the renderer cannot pair inside one block. Seen: a lone `**`, a glob `**/logs/*.gz` or `/var/www/**`, an opening without its end, an end without its opening, `****`. In a list item a pair over two lines is no pair when the second line is not indented.
- In `title`: any two asterisks, also a well-formed pair and also inside a code span. The card writes the title as plain text.
- Not in `headline`, `summary`, a record's `summary`, a change line, `actions[]` or a product name: there a stray pair is dropped.
- A pair with a space or a code span inside is bold. `2**10 and 2**20` in one line becomes bold text without a warning: wrong on the page, and no check sees it.

`feed-link` (`[text](http…` left, text of 1 to 80 characters without `]`):

- In the body or a changelog section, outside code: a link the renderer does not take. Seen: a space or a line break in the address, no closing parenthesis, a link inside the text of a link.
- In `title`: any link, also inside a code span.
- In `headline`, `summary` and the `summary` of a changelog record: any link or image. These fields render no link.
- In a change line: a link with a title (`[a](https://x "T")`), and the forms of the first point.
- No warning: a link with `]` in its text, with more than 80 characters of text, in angle brackets, or with an upper-case scheme. They stay as written and the check does not see them.

For the gate: call `build.entry_feed_warnings` on the entries of a fire, or refuse by text: two asterisks or `](http` in `title`, `](http` in `headline`, `summary`, a record's `summary` and a change line, and in each block of the body outside code an odd count of `**` or a `[..](http` that `build.LINK_RE` does not match.

### 5. S7 and S6

- **S7, taken.** `HUNTS_COMMENT` and `docs/pipeline.md` say that `telemetry` is `null` where an item opens with no class (only an older entry that gained code). The key is still always written.
- **S6, not taken on the site.** The review asked the gate to refuse these characters in a block, and it does, on a fire and on `--all`. The site strips at load only what `content_model.UNSEEN_RE` names, on purpose (a finding may need a joiner or a mark of direction in prose). If the site also stripped inside a block, the page, `hunts.json` and the Markdown file of one entry would show three texts of one block, and a block that got past the gate would be repaired in silence.

### Proof that old output is unchanged

`git archive HEAD` into scratch, built there (`writes=15741`), manifest of all 15741 files. Then the changed files laid over that tree and built again: `writes=3 skips=15738`. The manifests differ in three files: `about/docs/architecture/index.html` and `about/docs/pipeline/index.html` (the docs changed) and `data/hunts.json`, where only `_comment` differs and all 175 items are equal. Every feed, `briefbook.json`, every entry page and every other data file is byte for byte the same.

### Commands of this round

| Command | Result |
|---|---|
| `python3 site/test_build.py` | exit 0, `All tests passed.` (1957 checks, two browser checks skipped as before) |
| `python3 site/test_components.py` | exit 0, `All component tests passed.` |
| `python3 site/test_exports_guidance.py` | exit 0, `53/53 passed` |
| `python3 site/test_cve_pages.py` | exit 0, `288 of 288 checks passed` |
| `python3 tools/test_check_run.py` | exit 0, `134/134 passed` |
| `python3 tools/test_filled_profile.py` | exit 0, `54/54 passed in 54 s` |
| `python3 tools/test_vuln.py` (it reads `build._SECRET_PATTERNS`) | exit 0, `136/136 passed` |
| `python3 site/build.py`, first | exit 0, `writes=5 skips=15736`, `296.0 MiB in 15741 files`, no warning |
| `python3 site/build.py`, second | exit 0, `writes=0 skips=15741`, no warning |
| `python3 tools/check_run.py --all` | exit 0, `40 pass · 1 warn · 0 fail · 16 acknowledged`. The warning is the duration of audit run `2026-12-27T1406Z` |

### Not done, and open

- The gate does not run the two feed rows. An orphan `**` still passes the gate and makes the build warn. What it needs is above.
- The gate only warns on a repeated label (part 3).
- No browser ran. The card's box and the code line in it are checked as markup. The stylesheet has no rule for the card's `callout` classes: the card reaches a reader through the feeds and `briefbook.json` only.
- The review's note on the fixture (a logging tool named as the anchor of a platform, copied from `prompts/entry-template.md`) is untouched: the template is not mine.
- The experiment script for the feed warnings is in scratch only. Its result is the list above, and `site/test_build.py` pins one case of each kind through `build.entry_feed_warnings`.

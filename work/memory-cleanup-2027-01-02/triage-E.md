# Triage, group E (2027-01-02)

Line numbers are those of the worktree on 2027-01-02. `N` in "new place" is the note named in the section head.

## site-landing-live-brief.md (N = memory/site-landing-live-brief.md)

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| Head, tabs Findings and Tasks, closed filter, priority groups, at most five leads, "What this is" at the foot | elsewhere | site/README.md:7-14; site/build.py:3837 `what_this_is`, :3863 `render_live_brief_page`; site/cve_history.py:42 `LANDING_ROWS = 5` | none |
| A returned finding leads with its change line | elsewhere | site/README.md:9-11 "returns only when an update changes what a team does ... It then leads with that change" | none |
| Star links the repository, the build writes the count | elsewhere | site/README.md:36-37 "the star with the count of the repository, which the build reads once and writes into the page" | none |
| `/` is the live brief | elsewhere | site/README.md:7 "The main page is the live brief at `/`" | N (first half of the order) |
| No page in front of `/` (2026-08-29: fewest clicks, AI agents, phone) | keep | no record or prompt holds the order | N |
| No second address `/live/`, no redirects | elsewhere | site/test_build.py:1363 "landing never links the retired /live/ page"; ADR 0080 | none |
| Findings lead; nothing between head and findings (2026-09-29) | keep | site/README.md:65-66 only puts explanations into a `closed_block` | N |
| Removed parts, do not bring back | keep | no test forbids them | N |
| Tasks have their own tab | elsewhere | site/README.md:12-13 "The do-now tasks of the window stand on their own tab" | N (half a sentence) |
| `actions.json` 14 days, `alerts.json` 7 days | elsewhere | site/README.md:336-338, 378-382. The old words "changed critical findings" are wrong: :378 says "critical/high entries" | none |
| `/changes/` lists every visible record | elsewhere | site/README.md:262-264 | none |
| Raw Markdown twins and how they are named | elsewhere | site/README.md:274-276 | none |
| `/llms.txt` exists | elsewhere | site/README.md:265 "llms.txt # AI-agent site map" | none |
| It reversed an earlier decision | legacy | history, no session acts on it | none |
| Why: skim and triage in seconds; the old home cost a click | keep | reason of the order above | N |
| Link to the brief with `prefix or "./"` | keep | used at site/build.py:945, :4111, no text states it | N |
| briefbook.json addresses stay `../`-prefixed, brief.js re-bases | elsewhere | site/build.py:5202 `build_briefbook` docstring; site/assets/js/brief.js:109 `rebase` | none |
| Nav labels, hero, live title come from branding | elsewhere | docs/customization.md:16 | none |

## site-analyst-surfaces-2026-12-06.md (N = memory/site-analyst-surfaces.md)

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| Reader's watch list gone, app.js deletes `cti-watch` | elsewhere | ADR 0081; site/assets/js/app.js:23 | none |
| "Since your last visit" stays as one line | elsewhere | site/README.md:16-18 | none |
| No profile watchlist, the attack surface replaced it | elsewhere | ADR 0075 | none |
| briefbook.json is the Phase 7 contract, never slimmed or renamed; landing reads timeline.json | elsewhere | AGENTS.md:119 polls `<site>/data/briefbook.json`; site/README.md:193-194 keys "may be added ... none removed", :367-377 | none |
| `/hunt/` and `hunts.json` content | elsewhere | site/README.md:287-288, 423-424 | none |
| Per-entry `attack-layer.json` and `stix.json` | elsewhere | site/README.md:277-278, 471-473 | none |
| Per-entry files and MISP in or out of the build manifest's hash map | legacy | site/build.py has no build manifest (`grep -i 'build manifest\|hash map'` finds nothing) | none |
| Window layers anchored to `reference_ts` | elsewhere | site/README.md:285-286, 595-598 "the build's "now" is the newest content moment" | none |
| MISP feed: knowledge only, `to_ids: false`, never an indicator type | elsewhere | site/test_build.py:6560 "misp every attribute is to_ids false (no IOCs)"; AGENTS.md:76 | none |
| `/ops/` cost source, `retro.py digest` prints the same load | elsewhere | site/README.md:311-312; tools/retro.py:540 `verifier_load` | none |
| The audit never narrows the verifier scope to lower counts | elsewhere | prompts/quality-audit.md:149 "Never narrow the verifier scope" | none |
| Never tally raw `sources_changed[].change`, never a controlled vocabulary for the panel | keep | site/test_build.py:2485 tests the filing only | N |
| About two thirds are bookkeeping; run log "Src delta" | legacy | a count of 2026-12-07; site/build.py has no `Src` column | none |
| 297 of 1,810 titles over 180 characters | elsewhere | tools/state_edit.py:107-109 | none |
| Whole title in the tooltip and `data-cve-haystack` | legacy | no `data-cve-haystack` anywhere in site/ | none |
| `state_edit.py cve` prints a note, never refuses | elsewhere | tools/state_edit.py (the tool does it) | none |
| Keep `CVE_INDEX_TITLE_CHARS` and `TITLE_CHARS` equal | keep | not met today: site/build.py:8860 = 110, tools/state_edit.py:110 = 180 | N |
| `verification_flag_badges`, "incl. single-source" | legacy | neither name exists in site/ | none |
| Daily archive counts changelog records | elsewhere | site/test_build.py:2475 "leads a routine-only day with its finding and counts a day of updates" | none |
| Trends "New entities" leaves out products, policies, trends | elsewhere | site/build.py:7785 `etype not in {"product", "policy", "trend"}` | none |

## design-system.md (N = memory/design-system.md)

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| Code files, checks, README section | elsewhere | ADR 0079:13; site/README.md:57-79 ("Finished 2026-12-27" is history) | N (links) |
| Quiet one-column document; colour, weight, boxes only for what comes first | keep | nowhere else | N |
| Type sizes, weights, space steps in `:root` | elsewhere | site/assets/css/site.css:6; site/test_components.py:246 "two weights"; site/README.md:67 | none |
| Colours from branding, 4.5 to 1 | elsewhere | site/test_components.py:260 | none |
| Red, amber, green, accent; links underlined; other levels are words | elsewhere | ADR 0079:13 "Colour carries meaning only"; site/test_components.py:87-102; site.css:68-69, :171 | none |
| Heat and graph colour sets | elsewhere | site/test_components.py:341 | none |
| Mono for ids and code only | elsewhere | config/branding.yaml:186 "a fixed-width one for ids and code only" | none |
| Breakpoints 720 and 1040, margin column 224 | elsewhere | site.css:6-49 and its media rules | none |
| Table of components | elsewhere | site/README.md:61 "each has a docstring"; site/components.py docstrings | N (link) |
| Text goes in raw, `_html` parameters are escaped by the caller | elsewhere | site/components.py:8-12 | none |
| One job per page, explanation at the end | elsewhere | site/README.md:64-66 | none |
| What to do, then facts, then text | elsewhere | site/README.md:589 | none |
| Nothing a responder needs is removed, it moves one level down | keep | nowhere else | N |
| One class one component; selectors, important, colours and px | elsewhere | site/test_components.py:242-273 | none |
| No inline style or script | elsewhere | site/README.md:62-63; ADR 0079 | none |
| A width from data is SVG geometry or a class | keep | nowhere else | N |
| `js` class on script controls; menus without script | elsewhere | site/components.py `button` docstring; site/browser_check.js | none |
| Targets 44 and 40 px | elsewhere | site/page_audit.js:65-78 | none |
| Nothing wider than the page; `_soft` | elsewhere | site/page_audit.js 'wide'; site/build.py `_soft` docstring | none |
| Long list opens with first rows; `data-fold` | elsewhere | site/README.md:69; site/components.py:441 `closed_block` (closes under 1,040 px) | none |
| A list in a drawing is there as text | keep | nowhere else | N |
| Lists of findings go by news | elsewhere | site/build.py `entry_news_at` docstring | none |
| A number carries its name; `day_window`, `run_words`, sub-technique | keep | nowhere else | N |
| No page states a schedule | elsewhere | site/test_build.py:1683 | none |
| Rule and drop meaning in site words; agent words one level down | keep | nowhere else | N |
| A broken rule gets a check | keep | nowhere else | N |
| No own rule for one place, no second stylesheet | elsewhere | site/README.md:62, 68 | none |
| No redirect | elsewhere | ADR 0080; site/README.md:86-89 | N (link) |
| Never link a CVE or name by hand | elsewhere | site/build.py:9555 `_entity_url`; site/README.md:89-91 | none |
| `for_search` decides | elsewhere | site/build.py:2149; site/README.md:519 | none |
| Do not repeat the AI notice | elsewhere | site/test_components.py:207 "one main, one notice" | none |
| No card around a row or finding | keep | no check found | N |
| No data codes or pipeline words | keep | no check found | N |
| No tag printed as stored (`_facet_name`) | elsewhere | site/README.md:81-82 | none |
| Never two dates in a row | elsewhere | site/components.py:213 `facts_line` "The one date stands last" | none |
| No account, remember little | elsewhere | ADR 0081 | N (link) |
| Seven events, no typed words, `data-region` | elsewhere | docs/analytics.md:35 | N (link) |
| One `<h1>`, no skipped level | elsewhere | site/test_build.py:214-221 | none |
| Unique ids, anchors resolve, hash opens blocks | elsewhere | site/README.md:86-88; site/assets/js/app.js:553-560 | none |
| No `opacity` for contrast | keep | no check found | N |
| `theme.js` without `defer` | elsewhere | site/README.md:231 "applied before paint" | none |
| Never `overflow-x: hidden` on html or body, bar is sticky | keep | nowhere else | N |
| `html, body` take `overflow-x: clip` | legacy | site.css sets no overflow-x on html or body | none |
| Anchors clear the bar with `scroll-padding-top` | elsewhere | site/assets/css/site.css:163 | none |
| Trends: running week never drawn | elsewhere | site/components.py:526 `bar_chart`; site/test_build.py:5154 | none |
| Classification words from config, `_chrome_text` | elsewhere | site/build.py:2335, :2376 | none |
| `ambiguous_labels` in the registry | elsewhere | docs/pipeline.md:887, 934 | none |
| Compare and export read one function | elsewhere | site/assets/js/attack.js:73-76 "The line of text and the saved layer read it too". The name `passingTechniques()` is legacy, it is `passing()` | none |
| `/graph/` zoom, pinch, `pan-y` | elsewhere | site/assets/js/graph.js:9, :676 | none |
| Unknown source id renders plain text | elsewhere | site/build.py:8872 `_source_ref` | none |
| Closed blocks report a size, ask `checkVisibility()` | elsewhere | site/page_audit.js:13 | none |
| brief.js writes the same rows; change both; a test compares | keep, corrected | brief.js:196-210, :234-263 repeats priority word, mark, section and patches server rows. site/test_build.py:4350 compares only divider and section. It does not write `feed_row` or `task_group` | N |
| `_cite` strips an inline `text-align` of an entry table | legacy | the renderer writes `class="num"` and no inline style (site/build.py:1286); `_cite` (:4483-4486) only swaps the table box | none |
| CVE id is wrapped in `span.nb`, tests take it out | keep | site/test_build.py:1387 `_whole` | N |
| browser_check runs one address per kind | elsewhere | site/browser_check.js:270 "A new kind gets its line here" | none |
| Why: 215 KB of rules | elsewhere | ADR 0079 | none |
| Build from the functions; add docstring, test, one class | keep | site/README.md:68 states the class only | N |

## ui-writing-style.md (dropped whole)

| Statement | Verdict | Evidence |
|---|---|---|
| Never an em dash where a reader sees it | elsewhere | site/build.py:564; prompts/cti-run.md:685; agents/cti-verification.md:174 |
| How `dedash` rewrites (pair, single, bold term) | elsewhere | site/build.py `dedash` does it; site/test_build.py:350 |
| `normalise_entry_text` and skipped keys | elsewhere | site/build.py does it; same tests |
| Render functions dedash at the parse boundary | elsewhere | site/build.py does it |
| Build fails on an em dash in pages and CSS or JS strings | elsewhere | site/build_stops.py:132 `Stop("em-dash", ...)` |
| `<pre>` and `<code>` keep their dash | legacy | wrong for entries: site/build_stops.py:31-34 "an em dash in a code span or in a code block of an entry stops the build all the same" |
| `## <Type> — <at>` is the normative heading | elsewhere | docs/pipeline.md:112; site/test_build.py:373 |
| Store and `index.md` are never rewritten | elsewhere | site/build.py:802-806 |
| Empty cells use `·` | elsewhere | site/build.py:585 `NO_VALUE = "·"` |
| Never type one into build.py, branding, CSS, JS | elsewhere | the build stops on it, as above |
| Why (filler, "mono-separator style") | legacy | reason of a rule that the code and the prompt now hold |

## stix-export-layer.md (N = memory/stix-export-layer.md)

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| Bundles, derived layer, no TAXII, actor to intrusion-set, extension | elsewhere | site/README.md:441-475, :468 "no TAXII surface"; site/stix_model.py:1-44 | N (link) |
| Ids are uuid5 under the canonical URL namespace | elsewhere | site/README.md:465-468 | none |
| Do not change pinned vectors without operator sign-off | keep | site/test_build.py:3136-3137 pins them, says nothing of sign-off | N |
| No mutable text in a uuid5 seed | elsewhere | site/stix_model.py:146 | none |
| Relation collapse table | elsewhere | site/README.md:450-452 | none |
| `object_refs` never empty | elsewhere | site/stix_model.py (publisher identity fallback) | none |
| Millisecond timestamps | elsewhere | site/stix_model.py `stix_ts` | none |
| Pin carries `stix_id` since the 2026-08-29 regeneration, fallback | legacy | a finished transition | none |
| `modified` follows the latest record of any type | elsewhere | site/stix_model.py (the module does it) | none |
| Raise `TEXT_FORMAT_AT` with a change of form, MISP too | keep | only the comment at site/stix_model.py:241-249 says it, no check; misp_model.py:133 uses it | N |
| An audit re-verification moves `modified` and drops the label | elsewhere | site/README.md:459-463 | none |
| Validator is dev-only, never CI | elsewhere | site/README.md:474-475 | none |
| PyPI blocked in the sandbox, manual lint there | keep | not testable here (no network) | N |

## classifier-trips-on-spawns.md (N = memory/classifier-trips-on-spawns.md)

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| A spawn can die with a safeguards message, vocabulary, no structural fault | keep | nowhere else | N |
| Clusters of July and August, Sonnet 5 rate unmeasured | legacy | one-off events, a measurement nobody runs | none |
| Record spawn terminations | elsewhere | prompts/cti-run.md:817 `spawn_attempts[]` | none |
| Defensive role framing | elsewhere | prompts/cti-run.md:817 "re-frame (defensive-role framing, no quoted exploit prose)" | N (link) |
| Reframing is legitimate, hiding the work is not | keep | nowhere else | N |
| Point at the coverage file, do not list names inline (and since v4.26 the brief pointer) | elsewhere | prompts/cti-run.md:373 | none |
| Checkpoint every 3 to 4 items | elsewhere | agents/cti-research.md:42 "partial findings after every few records" | none |
| Ladder: retry, reframe, failed spawn, waiver | elsewhere | prompts/cti-run.md:817, :874 | N (link) |
| Never CLEAN, never block, run record first | elsewhere | prompts/cti-run.md:817; AGENTS.md | none |
| Report as classifier trip with retry count | keep | nowhere else | N |
| Decline has a category (three names) and request id | keep (names) | prompts/cti-run.md:817 has category and request id, not the names | N |
| Asking for written reasoning invites declines | elsewhere | prompts/cti-run.md:817 | N (link) |
| Single pinned verifier, no other-model fallback | legacy | version history; AGENTS.md "There is one verifier definition" | none |
| 2026-08-22: a healthy verifier declared dead | legacy | one-off; the rule is prompts/cti-run.md:35 "a quiet stretch between two progress lines is normal" | N (link) |
| Stall is 60 minutes, progress lines | elsewhere | prompts/cti-run.md:35; agents/cti-verification.md:191 | none |
| Check a recovery spawn can still advance the gate | keep | nowhere else | N |

## state-file-serialization.md (N = memory/state-file-serialization.md)

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| Use `tools/state_edit.py` for the two files | elsewhere | AGENTS.md:39 | N (link) |
| Wrong flags rewrite every line; derive the format from the live file | keep | nowhere else | N |
| `head -3 <file> \| cat -A` | legacy | `cat -A` fails on macOS ("illegal option"); the note says what to look at | none |
| Check `git diff --stat` | keep | nowhere else | N |
| Four state files share one `dump` format | elsewhere | tools/work_state.py:24 | none |
| Never edit them by hand, `prune_work.py --save` refills them | keep | not stated in the docstring | N |
| A tool that remembers over 14 days needs such a file | elsewhere | ADR 0077:25 "must save the fact in `state/`" | N (link) |
| `notes` is append-only | elsewhere | tools/state_edit.py:23, :209 | none |
| `source_health.json` regenerated wholesale, large diff expected | keep | nowhere else | N |
| 2026-10-08: sources.json no longer round-trips, textual edit recipe | legacy | 2027-01-02: load and dump with `indent=1, ensure_ascii=True` plus newline changes 0 lines | none |
| cves_seen.json format | elsewhere | tools/state_edit.py:1-15 docstring | none |
| Slug pattern, 60 characters | elsewhere | site/content_model.py:286; prompts/cti-run.md:541 | none |
| Run record YAML rejects unindented sequences | elsewhere | site/content_model.py:534; prompts/cti-run.md:674 | none |
| Dump with a custom Dumper | legacy | `dump_yaml_subset` (site/content_model.py:783) writes the dialect | none |
| 2026-11-03: mixed key orders, load and dump rewrites lines | legacy | same test as above, 0 lines | none |

## permission-rules-edit-covers-write.md (N = memory/permission-rules-edit-covers-write.md)

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| Only `Edit(path)` is matched, `Write(path)` is never consulted and warns | keep | nowhere else; not testable here | N |
| `Edit(path)` covers all file tools | keep | same | N |
| 2026-08-29: every `Write(...)` rule removed | legacy | history; `.claude/settings.json` has no `Write(` rule | none |
| Never add `Write(...)` rules again | keep | no test forbids it | N |

## build-session-traps.md (N = memory/build-session-traps.md)

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| A merge that replaces `.claude/agents` or `.claude/rules` files fails in the sandbox, and the way around | keep | nowhere else | N |
| Why: the sandbox protects those paths | keep | nowhere else | N |
| Run the gates on the merged tree | keep | tools/publish_run.py and ci.py do it for fires and merges only | N |
| test_build drives a browser and takes minutes | keep | nowhere else (the duration) | N |
| The gate skips it; run it and browser_check after a site change; no workflow does | elsewhere | site/README.md:72-79 | N (link) |
| A green gate says nothing about browser parts, run them in the Terminal panel | keep | nowhere else | N |
| `$TMPDIR` is shared, one `mktemp` folder per brief | keep | nowhere else | N |
| A sub-agent cannot stop its server | keep | nowhere else | N |
| Union merge drops a brace | keep | nowhere else | N |
| A removal wave: search removed names, replay records | keep | nowhere else | N |
| Era of a record from the run id, never `prompt_version` | elsewhere | tools/check_run.py:5330-5335 `_judged` | N (link) |
| Parallel branches take the same numbers, agree first | keep | tools/adr.py finds gaps and doubles only after the merge | N |

## customization-framework.md

| Statement | Verdict | Evidence | New place |
|---|---|---|---|
| branding.yaml carries identity, theme, feeds, analytics; `none` is off | elsewhere | docs/customization.md:16; docs/analytics.md:3 | none |
| Shipped config equals DEFAULTS, byte-identical | elsewhere | docs/customization.md:27-30; site/test_build.py:2544-2546 | none |
| `sector_slices` and `cohorts` have no default | elsewhere | docs/customization.md:33-38 | none |
| org-profile lens; three keys required | elsewhere | docs/customization.md:15, 33-38 | none |
| Compose targets | elsewhere | docs/customization.md:15 | none |
| No identity literals in build.py | elsewhere | AGENTS.md:75 | none |
| No lens phrase outside the blocks, "the profiled constituency" | elsewhere | ADR 0005:13; prompts/research-missions.md:19 uses the phrase | none |
| Shipped profile is a generic demo | elsewhere | AGENTS.md:7; README.md:40 | none |
| Never write an organization's name, estate or affiliation into config, README, prompts, memory | keep | ADR 0004:17 and 0005:13 cover "systems" only, not name or affiliation | memory/operator/public-repo-names-no-organization.md |
| A lens change is config plus compose | elsewhere | ADR 0005; docs/customization.md:37-38 | none |
| `PYTHONHASHSEED=0` for byte diffs, about 30 pages jitter | legacy | 2027-01-02, copy of the tree, seeds 1 and 2: 0 of 15,913 files differ; site/README.md:595-596 | none |
| A fork pulls with fork_sync, never `git merge upstream/main` | elsewhere | docs/customization.md:65; docs/private-deployment.md:282 | none |
| The fork manifest classes paths, instance.yaml, guides | elsewhere | ADR 0036:13; AGENTS.md | none |
| A new config key ships empty | elsewhere | AGENTS.md:74 | none |

## intel-providers-composed-lines.md (dropped whole)

| Statement | Verdict | Evidence |
|---|---|---|
| The `tools:` line is composed from non-MCP entries plus `mcp__<server>__*` | legacy | changed form: the composer writes `provider:<server>` on the `capabilities:` line of `agents/*.md`, tools/harness_files.py writes `tools:` |
| Composed, never edited; another MCP tool needs a change of the rule | elsewhere | ADR 0086:35; .claude/rules/prompt-editing.md (generated definitions) |
| No list of a definition's tools; a hand-added one passes except write on read-only | elsewhere | ADR 0086:19, :35 |
| Do not delete "Read-only" from the description | elsewhere | self-test at tools/compose_prompts.py:2324, run by tools/test_merge_state.py:42-45 |
| It stops with exit 2 | elsewhere | tools/compose_prompts.py:2730-2732 |
| No provider sentence in static prompt text | elsewhere | tools/compose_prompts.py:1389-1393; ADR 0086:19 |
| The first build did and was sent back | elsewhere | ADR 0086:51 |
| A fire's file is known by `run:`, publish_run stages only its own | elsewhere | ADR 0086:23; intel/README.md:27-28 |
| `merge_one` gives base and upstream the grants | elsewhere | ADR 0086:19; tools/fork_sync.py:553-555 |
| Keep the line plain, else a pull stops with exit 2 | elsewhere | the gate catches it: compose_prompts.py:2312-2325 joins a grant to both real definitions (raises on quotes, comment, flow list), tools/harness_files.py refuses a block list (both tried 2027-01-02); tools/fork_sync.py:1118-1120 |
| Nothing was asked yet, four points untested | elsewhere | ADR 0086:39; docs/private-deployment.md:118 |

## Old file to new file

- site-landing-live-brief.md -> memory/site-landing-live-brief.md
- site-analyst-surfaces-2026-12-06.md -> memory/site-analyst-surfaces.md
- design-system.md -> memory/design-system.md
- ui-writing-style.md -> dropped
- stix-export-layer.md -> memory/stix-export-layer.md
- classifier-trips-on-spawns.md -> memory/classifier-trips-on-spawns.md
- state-file-serialization.md -> memory/state-file-serialization.md
- permission-rules-edit-covers-write.md -> memory/permission-rules-edit-covers-write.md
- build-session-traps.md -> memory/build-session-traps.md
- customization-framework.md -> memory/operator/public-repo-names-no-organization.md (one statement)
- intel-providers-composed-lines.md -> dropped

## For the session

- Old paths still named (I edited nothing outside my files):
  - prompts/cti-run.md:35 and :817 name `.claude/memory/classifier-trips-on-spawns.md`. The pointer at :35 can go: the new note no longer carries the quiet-stretch rule, the prompt states it itself. A prompt edit needs the banner and CHANGELOG rule.
  - site/components.py:5, site/assets/css/site.css:1, site/README.md:79 name `.claude/memory/design-system.md`.
- Drift found: `CVE_INDEX_TITLE_CHARS` 110 against `TITLE_CHARS` 180.
- `python3 tools/memory.py index` is still to run. `check` reports no problem in my nine notes.

## Unsure

- `PYTHONHASHSEED`: judged legacy on one two-seed build, not a proof.
- The PyPI and permission-rule statements need network or a trial to confirm. Both are kept as written.
- The landing page orders went to `memory/` with `area: site`, as the task said, although they are operator orders.
- A statement that only a code comment records: judged elsewhere where the code itself does the thing, kept where the comment asks a later editor to act (`TEXT_FORMAT_AT`).
- site/reader_view.py:177 and tools/word_budget.py:35-36 still decide an era by `prompt_version`, which is a display matter, not a gate rule. Not changed.

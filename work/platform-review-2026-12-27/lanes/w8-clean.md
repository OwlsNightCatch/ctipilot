# Lane w8-clean: legacy cleanup, tools and documents

Built on `0dafcb102` (v4.168). Nothing is committed. Skills used: `engineering:tech-debt`, `engineering:testing-strategy`, `engineering:code-review`.

## Per item

| Item | Result | Proof or reason |
|---|---|---|
| L-003, tool part | Removed from `tools/window_review.py`. The rest is for the site lane | No entry has a non-null `update_of`, and the gate FAILs one |
| L-004 | Removed: `last_covered_in_brief` in 76 source records, `fork_sync.py` and its test | Search finds nothing outside `work/` and history |
| L-005 | Removed: the `watchlist` reader in `compose_prompts.py`, its tests, the note in `customization.md`. A filled section is an error that says where its rows belong. Decision 0078 amends 0075 | Self-test: a filled section is refused, an empty one is an unknown key |
| L-006, profile part | Removed: `attack_surface.publish` | Self-test: the key is reported |
| L-006, record part | **Kept**: `LEGACY` in `tools/threat_records.py` (two lines) | Four expectations in `site/test_build.py` write `publish: false` into threat model records and fail without it. Left for the site lane: drop the key from those fixtures and the two lines together |
| L-007 | Removed: the special error for `deployment.visibility` | Self-test: reported as a warning. `deployment` had no list of known keys, it has one now |
| L-009 | `check_legacy_shape` is `check_run_kind` (label `run-kind`) | Test for `intel`, `audit` and a refused `weekly`. A new entry with `horizon` or `weekly_section` still FAILs (`check_retired_keys`, label `entry-schema`), with a test |
| L-012, gate part | Removed: the `{id, code}` form | 0 of the stored rows have it |
| L-013 | Kept | 21 stored run records of kind `weekly` |
| L-014 | Kept, comment corrected | Old records still need it |
| L-015, L-024, L-064 | Removed: ten version constants, the older cap, the model rotation check, the waiver at the top level, with their tests. Records from before 2026-08-28 (v4.1) get structure checks only, by the day in the run id. `word_budget.TRIM_FACTOR`, `NO_TRIM_FROM` and the trim path went too | `check_run.py --all`: 0 warn, 0 fail. Kept: `RATING_ENFORCED_FROM` (3.18), because 17 older entries have no rating and 265 entries of v3.18 to v4.0 stay guarded |
| L-020 | **Kept** (older snapshot forms in `revision_watch.py`) | 195 of the 396 watched pages still have a snapshot of an older form. They can go when no page has a form below 6 |
| L-021 | `stix_id` is required in `attack_data.py` | Self-test passes |
| L-022 | **Kept** (`_same_citation`) | `state/claim_readings.json` holds 3,061 readings in the old form, and the first prune has not run on `main` |
| L-023 | Removed: `JINA_API_KEY` in the reader, gate, tests, documents, memory | Test: the single variable is not read, and one line says so once. No hook or workflow named it |
| L-025 | Patch written: `w8-workflows.patch` | See below |
| L-026, L-027 | Removed: guards around imports that are always there | The commands of the workflows run without PyYAML, and so does the site build |
| L-028 | Removed: the plain-text copy of a PDF | Test: a cut copy is no page text |
| L-030, tool part | Removed in `vuln_rows.py`. `vuln_stream.py` imports from `merge_state` itself | Tests pass |
| L-032, L-033 | Removed: unused constants | Search |
| L-035, tool part | Removed: seven unused parameters | Kept where the signature is shared: `cmd_check`, `handle_starttag`, `base_text` |
| L-037 | Removed: `history --backfill`, its function, test and document line | A new test keeps what the old one also proved: a damaged history is never written over |
| L-038 | Removed: `sections` in `site/taxonomy.yaml` | Nothing reads it. The only file under `site/` that I changed, because the item is on my list |
| L-041 | Removed: the queue, its four commands, the bullet in the audit prompt | `--unaudited --next 30` prints the same bytes before and after. **Deviation:** the 306 `pending` rows stay in `state/legacy_review.json`. The label "not re-verified" on the site, in STIX, MISP, the data files and `lookup.py` is read from them. The inventory missed that |
| L-042 | Removed: the hedge list in `fire_review.py`, its test, the line in `.gitignore` | No such file exists under `work/` |
| L-048, L-053, L-054 | Rewritten: `pipeline.md`, `architecture.md`, `analytics.md`, `prompt-editing.md`, `runs/README.md`, `platform-review.md` | Five version numbers stay in `pipeline.md` as the start of a rule, two in examples. `site/README.md` is for the site lane |
| L-049 | Version tags gone from comments, docstrings and help texts of all tools | 945 tags before, 136 now, 94 of them in tests. The rest state from which version a rule judges, are examples or API addresses |
| L-050 | Removed: "v2 origin" comments and the constants they stood on | Search |
| L-051 | `source_health.py` says when it runs | 12 runs on file span 14 days |
| L-052 | Removed: both notes on the weekly routine | Search |
| L-055 | Done, shipped as v4.169 | Changelog below |
| L-061 | Removed: `revision_prepass.py` and the sentence that names it | Search |
| L-062 | Removed: the table "Closed" in `operator-patches.md`, and a link in `vulnerability-layer.md` that led nowhere | Search |
| Bare repositories | Named with `--git-dir` in `vuln_sources.py` and `fork_sync.py` | All five tests pass with `safe.bareRepository=explicit`, and `test_vuln.py` has a permanent test for it |
| Left for the site lane | L-001, L-003, L-008, L-011, L-012 (page), L-016 to L-019, L-030, L-031, L-034, L-035 (`stix_model.py`), L-039, L-040, L-043, L-044, L-046, L-047, L-056, L-058, the rotation rule in `site/build.py` | |
| L-063 | The commander's | |

## Acknowledged warnings: 30 before, 16 now

All stand on entries or records that never change.

| Count | Check | Why each stays |
|---|---|---|
| 4 | `attack-mapping` | The pieces describe no attacker behavior: 2026-08-04 (BSI and NCSC-NL), 2026-08-28 (Unit 42, Troy Hunt), 2026-09-14 (GTG-27005) |
| 6 | `verification-confirmation` | Recorded fail-opens at the cap or waived: 2026-08-28T1500Z, 09-01T0411Z, 09-20T1308Z, 10-28T0256Z, 11-05T0255Z, 11-19T0355Z |
| 5 | `run-record` | An empty verifier block (2026-09-09T1726Z), and durations that hold a pause (2026-09-30T0639Z, 10-11T1307Z, 10-18T1307Z, 10-21T1148Z) |
| 1 | `frontmatter-yaml` | A path with backslashes in `runs/2026-05-14-e05c6e6e` |

## Size

101 tracked files: 1,631 lines added, 2,368 removed. Of these, tools: 1,289 added, 1,732 removed. New files: decision 0078, this report and two patches.

## Checks (reader keys blanked)

| Check | Result |
|---|---|
| Every `tools/test_*.py` | 51 of 51 files pass |
| The five tests with `safe.bareRepository=explicit` | 5 of 5 pass |
| `check_run.py --all` | 35 pass, 0 warn, 0 fail, 16 acknowledged. Before: 38, 0, 0, 30. Three informational lines about old versions went |
| `compose_prompts.py --check`, `state_edit.py check`, `adr.py check`, `vuln.py check`, `fork_sync.py check`, `test_prompt_commands.py -v` | All pass |
| `site/build.py`, `site/test_build.py` | Both pass. The build and the commands of the workflows also run without PyYAML |

No fire has run on this tree. The new workflow has not run on GitHub.

## After the cold review

| Point | Result |
|---|---|
| 1. A mistyped version | Confirmed and fixed. The era comes from the day in the run id. `check_prompt_version` runs for every record, and a new record FAILs when its version was not the newest at the start of the fire. In a clone with the newest record: unchanged exit 0, `v3.169`, `v0.169` and `v4.16` exit 1. All 161 records below v4.1 are older than 2026-08-28, and none from v4.1 on is |
| 2. The record | 0078, accepted, amends 0075 |
| 3. A filled `watchlist` | An error in `refuse_watchlist`, also where the surface is read alone. An empty section gives a warning |
| 4. Retired entry keys | The gate has no general check for unknown entry keys. `check_retired_keys` FAILs the two. The memory line is corrected |
| 5. Notes | All four done. `state_edit.py` offers no change inside a note, so `sources.json` was edited by hand and `state_edit.py check` passes |
| 6. PyYAML | No workflow and no hook runs either tool. With PyYAML blocked, the tools the workflows call still work: the composer, `vuln.py`, the site build and all 19 merge tests. Two gaps: Phase 0 installed the packages only when `trafilatura` was missing, so both prompts now test for `yaml` too. An own machine without PyYAML cannot run the gate or `fork_sync.py pull`, so `private-deployment.md` says to install it |
| 7. `CLAUDE.md` | Not done, see below |
| 8. `TRIM_FACTOR` | Removed with `NO_TRIM_FROM`, the trim path and its tests. A test keeps that an internal record never shortens an analysis |

## Workflow patch

`w8-workflows.patch` changes `auto-merge-claude.yml`. It removes the block that took whole files with `--ours` or `--theirs` when `tools/merge_state.py` was missing, and the comment on it. The diff also stands in `docs/operator-patches.md` as item 10. The tool is on `main`, so the block cannot run. If the file ever went missing, the job now fails loud. `git apply --check` passes on `origin/main`, the shell parses, and it applies together with item 9 of `operator-patches.md`.

## `CLAUDE.md`

Not changed by this lane: a message of another agent cannot authorize that for a subagent. The first two rows are ready as `w8-claude-md.patch` (`git apply --check` passes). The commander applies it.

| Today | New |
|---|---|
| "The weekly routine is retired (2026-08-27), with `horizon`, `weekly_section`, `synthesis` and `outlook`." | Remove the sentence |
| "The untyped `related` list is retired." | Remove. Still true, but history |
| "(`/live/` is a legacy redirect)" | Remove when the site lane drops that redirect |

`python3 tools/legacy_review.py --unaudited --next 30` works as written.

## Changelog text

In `prompts/CHANGELOG.md` as 4.169. Banners of `cti-run.md`, `quality-audit.md` and `platform-review.md` are set.


# Owner TF: tool fixes

Status: done, 2026-12-26. Nothing committed. Two suites stay red on work of other owners (see Final test run).

shared files free

(`tools/check_run.py`, `run_record.py`, `publish_run.py`, `merge_state.py`, `coverage_lookup.py` and their tests, 2026-12-26 09:50Z. Notes for V7: `publish_run.net()` is the bounded git call. A new step in `push` must stay inside the call's deadline `end`. `check_silent_edits` now skips `entries/README.md`. `merge_state.KNOWN_PATHS` is gone, nothing read it.)

## Majors

- **M1 fixed.** `publish_run.py sync()` calls `merge_state.py resolve` only while a merge is in progress, checks the exit code of the commit, and says `not merged: <what git says, with the file>`. The run is still pushed (a missing record is the worst outcome) and `push` says what was not checked. `merge_state.py resolve` with nothing conflicted and no merge in progress now exits 1, so the hand recipe of `cti-run.md` and the merge workflow no longer go on to `git commit`. Tests: 2 in `test_publish_run.py`, 1 in `test_merge_state.py`.
- **M2 fixed.** One deadline per call: `PUSH_MAX` 570 s, `LIVE_MAX` 585 s. The amendment push gets what the poll left. A poll that hangs is an exit code, not a traceback. Tested on a simulated clock (both `live` calls end within 590 s and the amendment is pushed).
- **M3, gate part fixed.** The suites run four at a time, the long ones first: 113 s before, 28 s now. The full gate on the 2026-12-26 fire without link checks: 39 s. `push` runs no second gate when the sync brought nothing new, which saves one gate in a normal fire.
- **M4 fixed.** `publish_run.net()` runs every fetch, ls-remote (60 s) and push (120 s) through `fork_sync.run_git`, which stops the whole process group. An expiry is a failed command. `run_record.py publish` uses it too.

## Found while fixing (gate)

- `silent-edit` FAILed on a changed `entries/README.md`, because it took the folder's README for an entry. Fixed: that one path is no entry. Test added.
- `run_record.py init` no longer depends on `cadence` (RP-01, tool half): when the last sweep cannot be read it writes the record with the given hours, or 26 h and 24 h, and warns. The prompt text of RP-01 is then only a second safety net.

## Majors, rest of M3

- **`plan_sweep.py`** has its own limit: 420 s for reading feeds and 60 s more for the watches. Feeds not read by then are failed probes in their slice, with one WARN line. Test added. Run live with all feeds: 81 s. With the limit set to 10 s: ended after 22 s with all four slices written, 265 feeds named as not read.
- **`source_health.py --if-older-than`** has a default budget of 450 s. A hand run without that option stays unlimited. Test added.

## Minors of RT.md

| No. | Result |
|---|---|
| 1 | Fixed. `claim.py` keeps the query of a URL and drops only `utm_*`. Test added |
| 2 | `tools/vuln_stream.py`, for V7 |
| 3 | Fixed. PyYAML is imported once, its absence is one warning. Test added |
| 4 | `precompact.sh`, done by P6 |
| 5 | Fixed as text: the header of `.claude/hooks/setup-deps.sh` says for what the pins hold. This comment change is mine. A forced reinstall would cost each session time for no known fault |
| 6 | Fixed in `retro.py` and `sync_products.py`. The third tool is removed |
| 7, 8 | Fixed in `fetch_source.py`: true docstring, readable `--help` (18 KB before, 7.5 KB now) |
| 9 | Fixed. `kev_window_diff.py` looks back a rolling 365 days. Test added |
| 10 | Done, see ATT&CK |
| 11 | `source_candidates.py` removed |
| 12 | The dead code in `tools/` is removed. The names in `site/` are listed below for the site owner |
| 13 | Options removed, see Removals. Others are kept as options a person may pass by hand |
| 14 | One `_norm_url` (`coverage_lookup`), one YAML loader (`run_record`), one `home_region` (`entry_record`). Kept: `KEV_FEED` in `entry_record.py` (one constant, the import would load the whole fetch tool) and the `ico` and `ico-uk` pair (merge when that source is next touched) |
| 15 | Kept, the docs name them |
| 16, 17 | Not mine: tracked raw page bodies and the review's scratch are a decision of the coordinator or operator. `push` now names each staged file over 1 MB under `work/` |

## Removals

- `tools/source_candidates.py`.
- `run_summary.py`: `--recent-days --gap-runs --gap-window --promote-after --attempt-runs --recent-attempts --rotation --rotation-top`, `_recent_attempts()` and the key `runs.recent_attempts`. The first four are constants now.
- `plan_sweep.py`: `--exclude-recent`, `--no-revisions`.
- `source_health.py`: `--history-cap` (constant). `run_record.py`: `publish --interval` (constant).
- `check_run._STAMP_REL_BEFORE`, `merge_state.KNOWN_PATHS`, three copies of helpers (minor 14), a second list of change kinds in `entry_record.py`.

## ATT&CK

Pin updated from v20.1 to v20.2 (`attack/enterprise-attack.json`). Checked in a scratch copy first: only version, dates and URL differ, no technique changed. The store, registry and threat model name 474 ids, and none changes state. `--selftest` and `--check` pass. No doc names v20.1.

16 of the 474 ids were already not active in v20.1 and stay so. Seven are revoked: T1562, T1562.001, T1562.004, T1562.006, T1562.008, T1574.002, T1656. Nine are not in the Enterprise dataset: T0814, T0866, T1417, T1453, T1512, T1516, T1541, T1626, T7250. This count is a text search over whole files, so it includes ids in body text and old changelog records. Not looked at one by one: for the next audit.

## Requests of the coordinator

- `test_prompt_commands.py` reads `prompts/computed-advisory.md`, for commands and for release tags. It now also reads every `docs/*.md` and every README, which no test checked.
- `test_fork_sync.py` asserts the class of `entries/README.md` and `runs/README.md` on the real manifest.

## Fire path (item 5)

Read: each `tools/` command of `cti-run.md`, by its name, with a look at the time limits of the network calls. The long ones are fixed (M2 to M4) or carry `timeout: 600000` in the prompt. For a broken tool P6 wrote "When a tool breaks" and the Phase 0 rule. I did not run every command against a broken network.

## Final test run

All 42 suites under `tools/` except `test_vuln.py`, one at a time: 40 pass. `compose_prompts.py --check` in sync.

- `test_prompt_commands.py` 6/7. Red until V7 adds `vuln.py advisories`, `advisory-wait` and `history`, and DOC removes the three `source_candidates.py` commands from `docs/operating.md`.
- `test_filled_profile.py` 45/46, only because it runs the suite above. An earlier run was 43/46, with `site/test_build.py` red too while the site was being edited.
- Not run, by order: site build, `check_run.py --all`. The full gate on `2026-12-26T0355Z-intel` with `--no-link-check` at the end: 71 pass, 1 warn (links skipped), 2 FAIL, both `tool-tests` for the two red suites above. **Run it again when V7 and DOC are done.**

## Texts for other owners

- **P6**, `prompts/cti-run.md` Phase 6, exit table. Row "1, nothing committed", add: `, or the gate ran past 480 seconds`. Row 3, "Meaning" becomes: `Committed, not pushed, or no time was left for the gate over the merged tree`.
- **DOC**: delete § Source candidates in `docs/operating.md` (line 235) and the row in `docs/architecture.md` (line 234). `docs/operating.md` line 318: `KNOWN_PATHS` becomes `MERGERS`, and the list there loses the cleanup paths when V7 removes that merger.
- **V7**: minor 2. Unused imports: `content_model` and `coverage_lookup` in `tools/vuln_stream.py`, `timezone` in `tools/coverage_lookup.py`.
- **Site**: not used: `render_cve_pill` in `build.py` (only its test calls it), `REGISTRY_SCHEMA_VERSION` and `TS_RE` in `content_model.py`, `_LIST_KEYS` in `branding_config.py`.

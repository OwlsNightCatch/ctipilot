# Lane RT: review of every tool (2026-12-26, read-only)

**Counts.** 0 blockers, 4 majors, 17 minors. 91 files under `tools/`: 48 tools and modules, 43 test suites. All 43 suites pass (113 s one after the other), `site/test_build.py` passes. All 39 command-line tools answer `--help`. 1 tool nothing calls. No hidden write to the tree by any suite.

The four majors: a sync that did not happen is reported as done (M1), the last publish call can outlive its Bash call exactly when a merge is stuck (M2), three fire commands run near or past the default Bash limit with no timeout in the prompt (M3), git network calls on the publish path have no limit (M4).

## Majors

### M1. `publish_run.py push` can report "merged" when nothing was merged
- Where: `tools/publish_run.py` `sync()` (about line 325), with `tools/merge_state.py` `cmd_resolve()` (line 948).
- What happens: `git merge` can fail without a conflict, for example when a changed, uncommitted file would be overwritten. `merge_state.py resolve` then finds no conflicted path and exits 0. `sync()` reads that 0 as success, runs a `git commit` whose exit code it does not check, and returns "merged (state files resolved by merge_state.py)".
- Proof: scratch repository, `origin/main` and the working tree both changed `tools/x.py`. `sync()` returned `merged (state files resolved by merge_state.py)`, `git log` shows no merge, `git merge` itself says "Your local changes to the following files would be overwritten by merge". The `git fetch` step was stubbed, the rest ran for real.
- Effect: the post-sync gate then checks a tree without the other fire's entries, so the duplicate check it exists for sees nothing. `push` already warns that a changed tool was "left out of the commit", which is the state that triggers this.
- Change: after a failed merge, go to `resolve` only if `MERGE_HEAD` exists (`git rev-parse -q --verify MERGE_HEAD`). Check the exit code of the commit. Otherwise return "not merged: <first line of git's error>" and let `cmd_push` print it. Add a test with a dirty file. The hand recipe in `prompts/cti-run.md` line 847 has the same trap.

### M2. The final `live` call can need 960 s inside a 600 s Bash call
- Where: `tools/publish_run.py` `cmd_live()` and `await_merge()` (`MERGE_WAIT = 420`).
- What happens: the second `live` call polls for 540 s. If the run never reached `main`, the remote branch still exists. The amendment push then waits up to 420 s more for a merge that will not come.
- Proof: `push()` with a simulated clock and a remote branch that stays: `slept before the push: 420.0 s, after a final poll of 540 s = 960.0`.
- Effect: the call is cut before the push. That push is what starts the merge again, so the recovery is lost in the one case that needs it. The prompt has no recipe for it.
- Change: in `cmd_live`, call `push` with a bound of about 20 s when the status is `pending` (the poll has already waited). Add a test on the summed waits. `push` itself has the same shape in the worst case (gate, build up to 420 s, a second gate, up to 420 s of waiting), so give the whole command one deadline and pass on what is left.

### M3. Three fire commands run near or past the default Bash limit without a `timeout` in the prompt
`prompts/cti-run.md` gives `timeout: 600000` for the CVE stream, `wait_agents.py` and `push` only. The Bash default is 120 s.

| Command | Line | Measured |
|---|---|---|
| `check_run.py "$RUN_ID" --pre-verify` (full gate) | 724 | the tool suites alone take 113 s here, plus the site test (8 s) and the page checks. Line 843 itself says "about two minutes" |
| `source_health.py --if-older-than 20` (a full sweep in every daily fire) | 678 | its own comment says 2 to 4 minutes, and the fire passes no `--budget` |
| `plan_sweep.py` | 323 | first page read to last page read is 69 to 76 s on the five fires since 2026-12-22, inside a Phase 0 of about 2.5 minutes. 349 feed probes at up to 45 s over 16 workers have no overall bound |

- Change: name the timeout beside each of the three commands. Call `source_health.py --if-older-than 20 --budget 480`. Give `plan_sweep.py` a wall-clock budget that marks the unread feeds as gaps and still writes the slices.
- Cheaper gate: `check_tool_tests` (`tools/check_run.py` line 5225) runs the suites one by one, and its docstring still says each "takes well under a second". `test_filled_profile` takes 34 s, `test_fork_sync` 19 s, `test_publish_run` 17 s. Four at a time on the four cores should end near the longest suite. Not measured.

### M4. Git network calls on the publish path have no time limit
- Where: `tools/publish_run.py`: `git fetch` in `sync()`, `git ls-remote` in `await_merge()`, `git push` in `push()`. `tools/run_record.py` line 1314: `git fetch` in `_poll_main()`. The `ls-remote` in `on_main_branch()` has one (60 s).
- Effect: a stalled connection holds the call until Bash cuts it. In `live` the outer limit is 660 s, above the 600 s of the call, and `TimeoutExpired` is not caught, so it would end as a traceback.
- Change: `timeout=60` for fetch and ls-remote, `timeout=120` for push, and treat an expiry like a failed attempt. `tools/fork_sync.py` `run_git()` already does this and can be imported.

## Minors

### Wrong or misleading behavior
1. `tools/claim.py` line 90 drops the query of a URL, so two different pages of one site count as one claim. Proof: `advisories.ncsc.nl/advisory?id=NCSC-2026-0400` and `?id=NCSC-2026-0501` give `held`, and so do two ServiceNow articles. `--force` does not override `held`. The store cites 115 NCSC-NL advisories in that form. No claim key of December carried a query, so it has not bitten yet. Change: keep the query, as `coverage_lookup.py` and `plan_sweep.py` do.
2. `tools/vuln_stream.py` `_remember()`: a `state/cve_stream.json` that does not parse is read as empty and rewritten. Proof: with a conflict marker in the file, `stream-close` printed "0 leads: none", exited 0, and the earlier lead was gone. Change: stop with exit 2 and keep the file, or restore from `HEAD`. This matters more once the file carries a triage history. `KEEP_DAYS = 14` also ends that history after two weeks (lane D6).
3. `tools/check_run.py` lines 6866 and 6933 import PyYAML inside the `try` that skips a broken findings file. Without PyYAML both checks skip every file in silence. Change: import outside the loop and warn once.
4. `.claude/hooks/precompact.sh` names "the newest fire in this container" by file time. In a fresh clone all files have the clone's time. Here the runner-up was `work/2026-W26-b78503e7`, so an interactive session gets an arbitrary old run. The comment says "started today", the code does not check it. Change: print the line only when the name starts with today's date.
5. `.claude/hooks/setup-deps.sh` ends early when both modules import, so the pins in `tools/requirements.txt` are not enforced. Here PyYAML is 6.0.3 against a pin of 6.0.1, certifi is a `.post1`, and charset-normalizer is not listed by pip. Change: say so in the header, or compare versions and warn.
6. A pipe to `head` ends in a `BrokenPipeError` traceback for `retro.py digest`, `sync_products.py --report` and `source_candidates.py`. `lookup.py`, `recall_check.py` and `vuln.py` handle it. Change: the same one line in the three.

### Stale text and values
7. `tools/fetch_source.py` lines 17 to 20 say "no third-party libraries" and "the whole script is stdlib". It uses trafilatura. Line 6373 says the container has no `pdftotext`, and `/usr/local/bin/pdftotext` exists here. Whether it reads better than the own parser was not tested.
8. `tools/fetch_source.py --help` prints 18 KB with the usage list run together into one paragraph, because the parser has no `RawDescriptionHelpFormatter`. An agent that asks for help pays for it and cannot read it. Change: a short description, the raw formatter, the list as epilog. 43 of the 48 files lack that formatter, but only this one has a docstring long enough to matter much.
9. `tools/kev_window_diff.py` line 86: `RANSOMWARE_SINCE = "2026-01-01"` is fixed, so the window grows for ever. Change: a rolling number of days.
10. The ATT&CK pin is behind: `attack_data.py --check` exits 1 with "local v20.1, upstream v20.2 (published 2026-12-23)". The next audit has this duty (`quality-audit.md` item 5). It can be done in this wave.

### Not used
11. `tools/source_candidates.py` (252 lines). No prompt, agent definition, workflow, tool or test names it, only `README.md`, `docs/architecture.md` and `docs/operating.md`. No run, retro or work file outside this review shows a use (one mention in the cleanup plan). It works, with 117 candidates over 30 days, the top one being `raw.githubusercontent.com`. Recommendation: remove it with its three doc mentions. If it stays, call it from the audit's source item and add a test.
12. Dead code, each found once in all non-test code: `site/build.py` line 2427 `render_cve_pill` (only a test calls it), `site/content_model.py` lines 45 `REGISTRY_SCHEMA_VERSION` and 215 `TS_RE`, `site/branding_config.py` line 181 `_LIST_KEYS`, `tools/check_run.py` line 3751 `_STAMP_REL_BEFORE`, `tools/merge_state.py` line 90 `KNOWN_PATHS` (the merge uses `MERGERS`), the unused imports `content_model` and `coverage_lookup` in `tools/vuln_stream.py` lines 28 and 29, and `Any` in `source_candidates.py`. Remove all. Keep `vuln_engine.URGENT_WORDS`: a test pins it to the list in `compose_prompts.py`, better imported.
13. Options that no prompt, doc, test or other tool passes: `run_summary.py` `--attempt-runs --gap-runs --gap-window --promote-after --recent-attempts --recent-days --rotation --rotation-top`, `plan_sweep.py` `--exclude-recent` (its help calls itself belt and braces) and `--no-revisions`, `coverage_lookup.py` `--drops-days --min`, `threat_model.py` `--weeks`, `source_health.py --history-cap`, `run_record.py --interval`, `wait_agents.py --stall-minutes`. Recommendation: turn the `run_summary.py` thresholds and `--exclude-recent` into constants. Keep `claim_ledger.py --classes --sample --no-brief`, `entry_record.py --at`, `lookup.py --as`, `plan_sweep.py --no-probe --attempted` and `attack_data.py --from-file` as hand tools. Some may be used by hand, which this search cannot see.

### Same thing twice
14. The page identity `_norm_url` exists three times with two results (minor 1). The aggregator host list exists twice and has drifted: `check_run.py` has `le-monde.fr`, `source_candidates.py` does not. `retro._load_yaml` equals `run_record.load_yaml`. `_home_region` is copied between `plan_sweep.py` and `revision_watch.py` and reads the profile with a regular expression instead of the profile reader. `BROWSER_UA` and the client hints are copied between `fetch_source.py` and `source_health.py`, so an update of one leaves the probe testing another browser. `CHANGE_KINDS` and `KEV_FEED` are copied into `entry_record.py`. Change: import from one place, `_norm_url` and the browser headers first.
15. `threat_model.py` `build`, `names` and `hit-rate` and `revision_watch.py render` have no caller in a prompt. They are named in the docs and work. Keep.

### Leftovers in the repository
16. `work/` holds 28,181 tracked files and 656 MB of the 695 MB in the tree. 881 files over 20 KB, 189 MB, do not carry the name of a forensic file, most of them raw page bodies from before the ignore rules. The largest: `work/2026-10-19T0256Z-intel/s1raw/msrc-cvrf-2026-Oct.json` (47.6 MB), `work/2026-11-27T0355Z-intel/v1/divd.pdf` (9.0 MB), `work/2026-08-10T0411Z-intel/clean/cvrf_apr2026.json` (7.4 MB), three ICO sitemaps (15.7 MB), and 14 copies of the KEV catalogue (1.4 to 1.7 MB each). Removing them shrinks the checkout, not the history (`.git` is 131 MB). Since 2026-12-01 only 4.1 MB of this kind came in, so the rules now hold. Removal is a decision for the operator, because these are files of past runs. A size warning in `publish_run.py push` for a staged file under `work/` above 1 MB would stop the next one.
17. `work/2026-10-21T1147Z-audit/audit.claim` belongs to a wave the plan calls withdrawn: remove. `work/platform-review-2026-12-25/scratch/` holds 190 Python files among 461 tracked files of the review: remove the scratch when the review closes, keep the reports and rulings. `work/cleanup/`, `prompts/cleanup-coordinator.md` and `docs/cleanup/STATUS.md` belong to a program on operator hold since 2026-12-04 (30 open rows, 306 legacy entries pending). Keep, or ask the operator to retire it. `state/legacy_review.json` and `legacy_review.py` are in use by the site label and the audit. `work/migration-v4-updates`, `source-admiralty-2026-07-05` and `source-audit-2026-06-20` are small history: keep.

## Checked and fine
- No dead fixture, no dead file under `config/`, `state/`, `sources/`, `entities/`, `attack/`. Every key of the config files and the state files has a reader by name. That search is by word, so a key with a common name could hide.
- `state/cves_seen.json` is no plain copy of the entries: 333 of its 1,978 ids stand in no structured `cves[]`, and the site and the lookups read it.
- Every `fetch_source.py` command is named by the research agent, the planner, the health check, the audit or the publish tool. `ico-uk` (sitemap) stands beside `ico` (search API) for one demoted source: merge them when that source is next touched.
- Every `urlopen` in the tools has a timeout. The CVE stream bounds its reads with an alarm. `wait_agents.py`, the build in `push` and `resolve_items` are bounded.
- The two-line exception handlers that skip a broken file (about 35) belong to optional reads, and the gate reports the same file elsewhere, except minor 3.
- `--check` commands: `adr`, `compose_prompts`, `sync_products`, `state_edit`, `vuln`, `threat_model`, `scope_rules`, `fork_sync`, `cadence` all pass. `check_run.py` on the last fire with `--fast`: 76 pass, 2 warn (both "skipped"), 0 fail, 3 s.
- No tool holds a path of this container except the cache folder `/tmp/ctipilot-jina-cache`.

## Leads from the last fire's retrospective (not verified here)
Six verifier shards of the 2026-12-26 fire name the same cost: the RSA advisory is a script shell, the cache holds no text, and each pass read it again through `WebFetch`. Storing the text the composer read, marked as such, would end that. One shard asks the gate to fail a struck backlog row that names an entry which does not exist.

## Not done
- `check_run.py --all`, `site/build.py`, the full gate with its suites and live network reads of the fetch recipes were not run (brief).
- The time of the full gate is a sum of its parts, not one measured run.
- The workflow files were read only for the tools they call.
- While this lane ran, `config/fork-manifest.yaml`, `config/org-profile.yaml` and `docs/pipeline.md` changed in the working tree. This lane did not change them.

## Inventory
Numbers are files that name the tool (changelog, decision records, audit reports and memory left out). "Other tools" includes docstrings.

| Tool | KB | Prompt | Agent def | CLAUDE.md | Workflow | Docs | Other tools | Site | `--help` | Own test file |
|---|---|---|---|---|---|---|---|---|---|---|
| adr | 10 | 2 | - | 1 | - | 3 | - | 2 | ok | test_adr |
| attack_data | 23 | 2 | 2 | 1 | - | 6 | 1 | 2 | ok | `--selftest` only |
| build_prior_coverage | 10 | 4 | - | 1 | - | 3 | 1 | 1 | ok | test_build_prior_coverage |
| cadence | 6 | - | - | 1 | - | 4 | 13 | - | ok | test_cadence |
| check_run | 402 | 6 | 2 | 1 | - | 13 | 11 | 5 | ok | test_check_run |
| claim | 17 | 1 | 1 | - | - | 4 | 2 | - | ok | test_claim, test_claim_ledger |
| claim_ledger | 153 | 3 | 1 | 1 | - | 9 | 6 | - | ok | test_claim_ledger |
| compose_prompts | 109 | 3 | 2 | 1 | 1 | 7 | 10 | 2 | ok | `--selftest`, test_filled_profile |
| coverage_lookup | 45 | 4 | 2 | 1 | - | 7 | 8 | - | ok | test_coverage_lookup |
| entry_record | 78 | 5 | 1 | 1 | - | 6 | 3 | - | ok | test_entry_record |
| fetch_source | 411 | 3 | 2 | 1 | 1 | 8 | 12 | 1 | ok | test_fetch_source_extract, test_fetch_source_msrc, test_fetch_source_news, test_fetch_source_oracle, test_fetch_source_pdf |
| findings_close | 20 | 2 | 1 | - | - | 2 | 3 | - | ok | test_findings_close |
| findings_digest | 12 | 3 | - | - | - | 2 | 2 | - | ok | test_findings_digest |
| fire_review | 23 | 2 | - | 1 | - | 3 | - | - | ok | test_fire_review |
| fold_entries | 12 | 2 | - | 1 | - | 5 | 3 | - | ok | test_fold_entries |
| fork_sync | 54 | - | - | 1 | - | 5 | 2 | - | ok | test_fork_sync |
| kev_window_diff | 22 | 3 | 1 | 1 | - | 3 | 2 | - | ok | test_kev_window_diff |
| legacy_review | 11 | 2 | - | 1 | - | 4 | 1 | 1 | ok | test_legacy_review |
| lookup | 15 | - | - | 1 | - | 3 | 1 | - | ok | test_lookup |
| merge_state | 59 | 2 | - | 1 | 1 | 7 | 3 | - | ok | test_merge_state |
| plan_sweep | 132 | 4 | 1 | 1 | - | 6 | 3 | - | ok | test_plan_sweep |
| prompt_section | 3 | 1 | - | 1 | - | 2 | - | - | ok | test_prompt_section |
| publish_run | 30 | 5 | - | 1 | - | 4 | 3 | 1 | ok | test_publish_run |
| recall_check | 14 | 1 | - | - | - | 2 | - | - | ok | test_recall_check |
| retro | 35 | 3 | - | 1 | - | 6 | 6 | 1 | ok | test_retro |
| revision_watch | 58 | 1 | - | 1 | - | 3 | 3 | - | ok | test_revision_watch |
| run_record | 69 | 4 | - | 1 | - | 6 | 10 | - | ok | test_run_record |
| run_summary | 45 | 3 | - | 1 | - | 4 | 4 | - | ok | test_run_summary |
| scope_rules | 13 | 2 | - | 1 | - | 5 | 7 | 1 | ok | test_scope_rules |
| session_usage | 21 | 2 | - | - | - | 5 | 3 | 1 | ok | test_session_usage |
| source_candidates | 8 | - | - | - | - | 4 | - | - | ok | **none** |
| source_health | 80 | 2 | - | 1 | 1 | 4 | 2 | 1 | ok | test_source_health |
| state_edit | 23 | 3 | - | 1 | - | 4 | 1 | 1 | ok | test_state_edit |
| suite_profile | 1 | - | - | - | - | 1 | - | - | module | test helper |
| sync_products | 16 | 2 | - | - | - | 4 | 1 | - | ok | test_sync_products |
| threat_model | 60 | 3 | - | 1 | - | 7 | 4 | 3 | ok | test_threat_model |
| threat_records | 47 | - | - | - | - | 2 | 6 | 3 | module | test_threat_model |
| verify_close | 13 | 1 | 1 | - | - | 3 | 2 | - | ok | test_verify_close |
| vuln | 62 | 3 | 1 | 1 | - | 5 | 8 | 3 | ok | test_vuln |
| vuln_engine | 39 | - | - | - | - | 1 | 6 | - | module | test_vuln |
| vuln_names | 8 | - | - | - | - | - | 2 | - | module | test_vuln |
| vuln_readback | 5 | - | - | - | - | - | 1 | - | module | test_vuln |
| vuln_rules | 9 | - | - | - | - | - | 3 | - | module | test_vuln |
| vuln_sources | 21 | - | - | - | - | - | 2 | - | module | test_vuln |
| vuln_stream | 35 | - | - | - | - | - | 1 | - | module | test_vuln |
| wait_agents | 6 | 2 | - | 1 | - | 3 | - | - | ok | test_wait_agents |
| window_review | 12 | 2 | - | 1 | - | 2 | - | - | ok | test_window_review |
| word_budget | 10 | - | - | - | - | 2 | 6 | 2 | module | test_word_budget |

## Test runs
One at a time, `python3 <suite>`, reader keys blank. No suite left a change in the tree. The word "warning" appears in some outputs as the text under test. No unexpected traceback.

| Suite | Exit | Time | Last line |
|---|---|---|---|
| test_adr | 0 | 0.1 s | 12 of 12 passed |
| test_build_prior_coverage | 0 | 0.4 s | 5/5 passed |
| test_cadence | 0 | 0.0 s | 6/6 passed |
| test_check_run | 0 | 3.9 s | 74/74 passed |
| test_claim | 0 | 0.1 s | 17/17 passed |
| test_claim_ledger | 0 | 1.9 s | 60/60 passed |
| test_coverage_lookup | 0 | 0.1 s | 24/24 passed |
| test_entry_record | 0 | 1.7 s | 34/34 passed |
| test_fetch_source_extract | 0 | 0.7 s | 77/77 passed |
| test_fetch_source_msrc | 0 | 0.1 s | 6/6 passed |
| test_fetch_source_news | 0 | 0.6 s | 16/16 passed |
| test_fetch_source_oracle | 0 | 0.1 s | 3/3 passed |
| test_fetch_source_pdf | 0 | 0.1 s | 14/14 passed |
| test_filled_profile | 0 | 33.9 s | 46/46 passed in 34 s |
| test_findings_close | 0 | 0.3 s | 10/10 passed |
| test_findings_digest | 0 | 0.1 s | 5/5 passed |
| test_fire_review | 0 | 0.1 s | 8/8 passed |
| test_fold_entries | 0 | 0.1 s | 5/5 passed |
| test_fork_sync | 0 | 18.7 s | 28/28 passed |
| test_kev_window_diff | 0 | 0.1 s | 5/5 passed |
| test_legacy_review | 0 | 0.1 s | 3/3 passed |
| test_lookup | 0 | 0.1 s | 12/12 passed |
| test_merge_state | 0 | 0.1 s | 2/2 passed |
| test_plan_sweep | 0 | 4.9 s | 63/63 passed |
| test_prompt_commands | 0 | 0.4 s | 7/7 passed |
| test_prompt_section | 0 | 0.0 s | 5/5 passed |
| test_publish_run | 0 | 16.7 s | 21/21 passed |
| test_recall_check | 0 | 0.1 s | 13/13 passed |
| test_retro | 0 | 0.1 s | 14/14 passed |
| test_revision_watch | 0 | 0.3 s | 37/37 passed |
| test_run_record | 0 | 0.2 s | 27/27 passed |
| test_run_summary | 0 | 0.1 s | 16/16 passed |
| test_scope_rules | 0 | 0.9 s | 12/12 passed |
| test_session_usage | 0 | 0.1 s | 9/9 passed |
| test_source_health | 0 | 0.2 s | 23/23 passed |
| test_state_edit | 0 | 0.1 s | 13/13 passed |
| test_sync_products | 0 | 0.1 s | 8/8 passed |
| test_threat_model | 0 | 4.2 s | 42/42 passed |
| test_verify_close | 0 | 0.1 s | 7/7 passed |
| test_vuln | 0 | 20.2 s | 79/79 passed |
| test_wait_agents | 0 | 0.7 s | 8/8 passed |
| test_window_review | 0 | 0.1 s | 9/9 passed |
| test_word_budget | 0 | 0.1 s | 11/11 passed |
| site/test_build.py (run once) | 0 | 8 s | All tests passed. |

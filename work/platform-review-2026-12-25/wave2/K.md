# K: core tools, phase B

## Design

- **A broken record fails only the fire that wrote it.** A defect in a `threat-model/` file that differs from the last commit FAILs. The same defect in a file the fire did not touch WARNs, and `--all` FAILs. An operator's typing error on the main branch must not cost every later fire its run record.
- **`review_by` reminders count for nothing in the gate.** A fire cannot settle them, and each would stop its push. `threat_model.py review` lists them for the audit.
- **The key check compares exact values** of variables ending in `_KEY`, `_KEYS`, `_TOKEN`, `_SECRET` or `_PASSWORD`, 16 characters or more, with the added lines and the paths of the staged diff. Removed lines are ignored, so taking a key out goes through.
- **Platform files are named, never blocked.** One console line and one line in the generated commit message.

## What shipped

| Request | Where | Effect |
|---|---|---|
| F patch | applied whole | `test_run_record` 27/27, compose selftest passes, no prompt byte changed by it |
| F modes | `test_publish_run.py` | `site` and `main` push exactly like the default (console, commits, tree). `none` skips only the wait. One scratch comparison of the v4.157 tool with the new one: identical exit code, output, log and tree |
| T1 | `check_run.py` `check_threat_model_state`, `check_threat_model_records` | state file renamed, records checked against `HEAD` in run scope. Tried on T's fixture records: an edited and a deleted operator record both FAIL |
| T2 | `check_entry_requirements` | an unknown id FAILs. An id the entry already carried stays, its record may be gone |
| T3 | `publish_run.py` `FIXED_PATHS` | stages `state/threat_model.json` and `threat-model/` |
| T4 | `_MODEL_REASON_RE` | "threat model" and "landscape" count. "outside OpenSSH's threat model" is a finding's own reason and does not |
| T5 | `findings_close.py` `unknown_requirements` | an unknown id is a gap. `entry_record.py` took the field already, a test pins it |
| T press | `compose_prompts.py`, `config/org-profile.yaml` | block validated, active value empty. `press_edition()` still gives CH with de, fr, it. All prompt blocks in sync, `test_plan_sweep.py` 61/61 |
| C2 window | `check_dedup`, `claim.py` | 14 days grow by a pause |
| C2 probe rows | `findings_close.py` `unread_probes` | on the 4,202 December ledger rows it refuses 13: the 5 C2 counted on intel fires, and 8 on two audits whose rows say `probe` for a source no probe covers |
| I 1 | `platform_files` | see Design |
| I 2 | `leaked_keys` | see Design |
| I 5 | `fire_review.py` `outcomes` | since 11-27: median 28.8 h over 39 entries, 6 of 39 dropped first by CVE |
| H9 | `test_prompt_commands.py` `VERSION_TAG_CEILING` | `CLAUDE.md` may hold at most its 42 tags of today |

Extra: "threat map" became "threat model" in `config/org-profile.yaml`.

## Not done

- T6, deleting `tools/threat_map.py`: integration deletes it with the last caller (ruling 1).
- H6, a test that `docs/architecture.md` names every tool: not in the brief.
- Q open point 4, a push warning on unread fixes: a recommendation, no request. A warning stops the push, and after the last allowed pass a fire cannot clear it. The audit lists these claims.

## Limits

- The key check sees the staged diff only. A commit an agent made by hand before `push` is not scanned. Encoded values are not found.
- "Dropped first" matches CVE ids only, so the review's 9 of 39 is not reproduced.

## Requests

- **T, `threat_records.context()`:** `fold_entries.py` removes an entry file and changes no record. `evidence` and `answers` that name the folded id then point at no entry, and both lists are append-only, so `check` and `--all` would fail for good. Accept ids found in `updates[].merged_from` as known. I read this in the code and did not run it.
- **P, `prompts/check-run-fixes.md`:** rows for `threat-model-records`, `threat-model-state` and `entry-requirements`.
- **P, `prompts/cti-run.md`:** `push` exit 1 also means a key was found. Changed platform files are named in the notes.
- **Docs (F), `docs/customization.md`:** "`organization.press` names the country and languages of the local press searches. Leave it empty when `home_region` is one country, set it when it is a region such as `dach`." The file also still says "threat map".
- **Integration:** lower `VERSION_TAG_CEILING` after the `CLAUDE.md` trim. At 0, move the file to `VERSION_TAG_FILES`.

## Tests

check_run 62/62, publish_run 18/18, run_record 27/27, entry_record 24/24, findings_close 10/10, claim 17/17, fire_review 6/6, prompt_commands 7/7, plan_sweep 61/61, compose selftest pass. `check_run.py --all`: 37 pass, 0 warn, 0 fail, 30 acknowledged, exit 0, while other owners were still editing.

## Ruling 13

- `config/org-profile.yaml`: `publish` is gone from the block and its example. The comment says that the site and the fires get everything configured, and where a fork hosts its site.
- `compose_prompts.py`: a legacy `publish` key is ignored without an error or a warning (a warning would stop every push). The private markers are gone, and with them the prompt sentence that told agents never to repeat what the organization runs. Self-test cases cover both.
- `scope_rules.py`: `load_attack_surface()` returns no `publish` key, and `check` prints none.
- `check_run.py` and `run_summary.py` held no such check or default. One test fixture of `run_summary.py` changed.
- **Rendering.** A filled surface is already rendered whole into `org-data` (`prompts/cti-run.md`) and `research-org` (the research definition). The verifier's `verify-context` carries products and suppliers, not services. Nothing added.
- **Breaks until its owner follows.** `site/test_build.py` stops with an AttributeError today, so the gate fails. Near line 3406 it uses the removed constants `SURFACE_PRIVATE_BEGIN` and `SURFACE_PRIVATE_END`. `site/build.py` `_strip_private_surface` has no use left. `threat_landscape.published_surface` reads a missing key as "withhold", so a filled surface stays off the site until S and T remove it.
- `docs/architecture.md` near line 994 and `docs/pipeline.md` near lines 1015 and 1361 still describe the flag (P).
- Tests: compose selftest pass, `--check` in sync, scope_rules 9/9, run_summary 15/15, prompt_commands 7/7, plan_sweep 61/61, threat_model 34/34.

## Cold review round 1, M4

- **Base.** `check_run.py` `_fire_refs` measures a fire's record work against `work/<run-id>/base.sha` and the merge base with the main branch. The later one counts, both when neither contains the other. So a commit in the middle of a run hides nothing, and an operator's file that arrives by a merge stays allowed. This replaces the comparison with `HEAD` in row T1 above.
- **New records.** `_fire_record_changes` FAILs a new file that does not say `origin: agent` and name this run in `created_by`. `check_entry_requirements` uses the same base.
- **Tests** in a real git repository: a hand-written requirement, a hand-written operator event, an operator edit and a deletion committed mid-run, each before and after the commit where it matters. Also an operator's files merged from main, a merge that lost the operator's edit, and an operator commit on the branch before the fire. `test_check_run.py` 66/66.
- **`--all`** still checks form and references only.
- **Not changed:** the order says `silent-edit` uses `base.sha`. It compares with `HEAD` (`git status`), so an entry edited without a record and committed mid-run passes it. Same gap, for entries.
- **Not changed:** `threat_model.py check --since-ref` (set T's file) still ignores new files. The gate no longer uses that option.
- **Gate:** `check_run.py --all` at 15:37Z: 36 pass, 0 warn, 1 fail. The one failure is `test_threat_model.py` with 36/41, set T's suite. Its new tests ask for code `tools/threat_records.py` did not have yet (`indicator` among them).

## Cold review round 1, second reviewer (R2)

- **Minor 1, a key in a file name: fixed.** `push` prints the variable and the path with `***` in place of the value. Git errors of the same step are masked too. Tested with a key in a file name.
- **Minor 2, missed names: fixed in part.** The pattern now also takes `GH_PAT`, `DB_PASS`, `TOKEN`, `OPENAI_APIKEY` and `SERVICE_CREDENTIALS`, and quotes around a value are stripped. No key variable of this container has a value in any file of the tree. **Declined for now:** scanning commits made by hand before `push`. A hit there needs a rewrite of the branch history, and no fire has instructions for that. It belongs in the next review.
- **Minor 3, the `["nl"]` example: fixed.** The profile comment and the error message show the block list form. The self-test of `compose_prompts.py` now uncomments all seven example blocks of the profile and validates them.
- **Minor 5, any branch but `main`: fixed.** `push` and `live` refuse the remote's default branch and say to work on a feature branch. They read `origin/HEAD`. This container's checkout does not record it, so they then ask the remote (`git ls-remote --symref`, 0.4 s). If the remote does not answer, only the two names known before are refused. Not required: a `claude/` prefix, because a fork may name its branches otherwise.
- **Blocker B1, `test_scope_rules.py`: my part fixed.** The demo pin is skipped where `config/instance.yaml` exists, also when the instance keeps the demo name.
- **`silent-edit`** still compares with `HEAD`. The commander defers the change to the next review.
- **Tests:** publish_run 21/21 (the 18 earlier ones unchanged), scope_rules 9/9, compose self-test and `--check` pass, check_run 66/66, run_record 27/27, entry_record 24/24, findings_close 10/10, claim 17/17, fire_review 6/6, prompt_commands 7/7, run_summary 15/15, plan_sweep 62/62, threat_model 41/41, retro 14/14. `check_run.py --all --no-link-check`: 37 pass, 0 warn, 0 fail.

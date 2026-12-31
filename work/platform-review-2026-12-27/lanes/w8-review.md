# Cold review of the w8 cleanup wave (v4.169)

Reviewed: the uncommitted diff in worktree `agent-a3f5c9804f5a4456d` against `0dafcb102`. All runs were made in two throwaway clones (`old`, `new`) with the reader keys blanked. The builder's report was read after the diff.

## Defects

### 1. Fix before ship: a mistyped version on a new run record switches the gate off
`tools/check_run.py:7868` puts `check_prompt_version`, `check_verification_confirmation` and `check_run_counters` under `if _judged(run)`. `check_run_record` returns early at line 1163, before the clock and duration checks. `_judged` (4548) is false for any readable version below 4.1.

Proof: the newest record (`2026-12-27T0355Z-intel`), edited and uncommitted, with `prompt_version: "v3.169"` or `"v0.169"`:
- `origin/main`: exit 1, FAIL `prompt-version` (and others).
- the wave: exit 0, 0 FAIL, "from before v4.1: checked for its structure only".

The double-CLEAN gate (a hard invariant), the counters and the clock are then unchecked. `silent-edit` drops to WARN, and `entry-updates`, the ratings and the mapping lose enforcement. The docstring at 4549 says a malformed version never switches a rule off. That holds for "garbage", "4", an empty value and "v4.16", which still FAIL, and not for this case.

Fix: run `check_prompt_version` for every record, outside the `_judged` block. It already FAILs only on an uncommitted record and WARNs on a committed one. Or take the era from the date in the run id. Add the test: an uncommitted record with `v3.169` must FAIL.

### 2. Fix before ship: a decision is reversed without a record
Record 0075 (accepted, operator, 2026-12-27) says: "An instance whose profile still has a `watchlist` keeps working: its products and suppliers are read as components and suppliers, and one warning names the new home of each value." It reopens when "the last instance has moved its values". The wave removes `fold_old_watchlist` (`tools/compose_prompts.py`). `.claude/rules/decision-records.md` asks for a new record in the same commit. `docs/adr/` is unchanged in the diff. The operator's words exist (D31), so the record can be `accepted`.
Fix: `python3 tools/adr.py new "<title>" --amends 0075`, then `index` and `check`, and name it in the CHANGELOG entry. 0026, 0041 and 0053 stay true and need none.

### 3. Fix before ship: an old `watchlist` is dropped with a misleading warning
`tools/compose_prompts.py:691`. An instance with a filled `watchlist` now gets only "unknown top-level key 'watchlist' is ignored (typo?)". Before, the warning said where each value goes. Its products and suppliers leave the S1 and S4 sweeps after the next pull. The key is reported, so the brief is met, but nothing says that watching stopped.
Fix: no code for the old form is needed. Say it in the CHANGELOG entry and the new record: move the rows to `attack_surface.components` and `.suppliers` before the pull.

### 4. Note: the gate no longer refuses a deleted entry field
A new entry with `horizon: strategic` was FAIL `legacy-shape` on `origin/main` and passes now (tested, exit 1 and exit 0). `weekly_section` went the same way (read in the code). Nothing reads either field, so the harm is small. The removal is not in the CHANGELOG entry, and `.claude/memory/entry-lifecycle-v4.md:11` still says "`legacy-shape` now FAILs an entry carrying any of them". Correct the memory line and add half a sentence to the CHANGELOG.

### 5. Note: smaller text defects
- `docs/pipeline.md:1343`: "telemetry record ; the body", a stray space.
- `sources/sources.json:1516` (heise note) still says "`JINA_API_KEY` from env".
- `docs/operator-patches.md` has no row for `w8-workflows.patch` and says item 9 is "the only workflow change that waits". True only if the patch is applied with the wave.
- `check_run.py` and `claim_ledger.py` now stop with an ImportError without PyYAML, where they used to skip or report. `setup-deps.sh` installs it, and the workflow commands do not need it (tested with `yaml` blocked: `vuln.py watch --paths`, `compose_prompts.py --check`, `merge_state.py --selftest`).

## What was asked, and what holds

1. **Callers.** Every removed function, constant and changed signature in `tools/*.py` was listed by comparing the two trees and searched in tools, site and hooks. None is still used ("backfill" remains as an ordinary word). Docs, prompts, agents, hooks and workflows were searched for the main names. Clean, except 4 and 5.
2. **Next fire and audit.** `legacy_review.py --unaudited` with `--next 30`, `--stats`, `--init` and `--done` prints the same bytes on both trees, and the state differs only in `description`. `vuln.py history <run-id>` works. `check_run.py --fast` on two old records (2026-07-13T2009Z, 2026-08-20T0409Z) and the newest gives the same exit code and the same FAILs. The differences are the removed rules, and on the old records also the counters, the clock and the version line. The newest record keeps its 4 warnings.
3. **State and mergers.** `merge_state.py` changed only in comments, a docstring and its self-test. A branch cut before the wave (386 source records and 3 review rows changed) was merged into the wave: `sources.json` conflicted, `resolve` exited 0, both sides' work survived and `last_covered_in_brief` did not come back. The 14 removed acknowledgments are not needed (0 warnings from the run-record, rating and mapping checks). Each of the 16 left still matches a live warning.
4. **Single key.** With only `JINA_API_KEY` set the reader has no key and uses the anonymous tier. `jina-usage` exits 1 and names `JINA_API_KEYS`. An ordinary read does not say that the old variable is ignored. No hook, workflow or agent definition names the single key.
5. **Prompts.** Banner v4.169 in `cti-run.md`, `quality-audit.md` and `platform-review.md`, the CHANGELOG entry has its three parts, `compose_prompts.py --check` is in sync.
6. **Kept items.** All five reasons hold. The site reads the `pending` rows. `site/test_build.py` has `publish: false` in three record fixtures. 341 of 550 stored snapshots have a form below 6 (the builder counts 195 of the 396 watched). Old readings are still in `claim_readings.json` (the builder's 3,061 was not recounted). 265 entries come from v3.18 to v4.0, and no unrated entry is newer than v3.17.
7. **Workflow patch.** It applies to `origin/main`, before and after item 9, and the YAML parses. The removed block ran only when `tools/merge_state.py` was missing, and it is on `main`. No known path loses its resolution.

## Tests

All `tools/test_*.py` pass and `site/test_build.py` passes. The five named tests also pass with `safe.bareRepository=explicit`. `state_edit.py check`, `adr.py check`, `vuln.py check`, `fork_sync.py check` and `test_prompt_commands.py` pass. Not run: `check_run.py --all` (gate agent), `site/build.py`.

Skill used: `engineering:code-review`.

**Ship after fixes** (1, 2 and 3).

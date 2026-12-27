# Cold review of Wave 5 (v4.167)

Read: the whole staged diff, before the lane's report. Tried in a scratch clone (deleted): the prune with and without the saves, every reader before and after, the merges, a gate run, the undo command. `check_run.py --all` and the site build were not run, as ordered.

## Defects

1. **Blocks the wave. `CLAUDE.md:49`.** The new row `adr.py {new "<title>" [--supersedes NNNN \| --amends NNNN] \| index \| check}` breaks `tools/test_prompt_commands.py` (7 of 8, "invalid choice: 'NNNN'"). The full gate runs that suite under `tool-tests`, so every fire would FAIL before its commit. The nested `\|` is split as a further choice. Fix, tried in the clone (8 of 8): `python3 tools/adr.py {new "<title>" \| index \| check}` (`new` takes `--supersedes NNNN` or `--amends NNNN`).

2. **Fix before ship. `tools/prune_work.py:231`, `docs/operating.md:345`.** The printed undo `git restore --staged --worktree work/` also resets the running audit's own folder. Tried: a changed `audit.claim` went back to its committed text, and a new staged `plan.md` was deleted. Fix: restore only the removed paths, for example `git diff --cached --name-only --diff-filter=D -z -- work/ | git restore --staged --worktree --pathspec-from-file=- --pathspec-file-nul`, (tried: the removed folder comes back and the kept one is untouched), and a test with a changed file in a kept folder.

3. **Fix before ship. `tools/publish_run.py:76` (`FIXED_PATHS`).** `state/legacy_review.json` is the only one of the five saves that `push` does not stage. `--save` can write it, the prune check reads the working tree and not the index, and `push` names left-out files only under `tools/`, `prompts/`, `site/`, `docs/`, `.claude/agents/` and `config/`. Tried: the removals were staged and the save stayed unstaged without a message. Only the audit's `git add` of "the files its fixes touched under `state/`" stands between that and a lost save, because the container is discarded. Fix: add the path to `FIXED_PATHS`, or let `--apply` stage the five files itself.

4. **Fix before ship. `tools/check_run.py:8050` (`work-link`).** It stands outside `if all_mode`, so every fire runs it over all of `README.md`, `docs/` and `prompts/`. Tried: one link in an old audit report made the gate of an intel run FAIL. A fire would be stopped by a document it did not write, and an instance by its own old reports after a pull. `docs/pipeline.md:1875` says `--all`, so text and code disagree. Fix: FAIL with `--all`. In a single run, FAIL only for documents this run changed, else WARN or nothing.

5. **Note. `prompts/CHANGELOG.md:24`, record 0077 § Consequences.** `run_summary.py --unconfirmed-since` also loses fires older than 14 days: since 2026-11-01 it lists 49 fires after the prune, 53 before, and the lists of unread claims go, because `base.sha` is gone. The audit asks for its own window (since 2026-12-20: same text), so no routine is hurt. Name it beside `fire_review.py` and `retro.py digest`. The lane tested only 12-13 and 12-20. `tools/run_summary.py:677` then blames the clone and advises `git fetch --deepen`, which cannot help: add "or its folder left `work/`".

6. **Note. `.claude/rules/decision-records.md`** names only `--supersedes`. Add `--amends`.

## The seven questions

1. **Readers.** Own search of `tools/`, `site/`, `prompts/`, `.claude/`: no reader a routine needs is left without a save. The planner's, news and stream memories reach 14 days or less and stretch with a pause as the bound does. The site reads nothing under `work/`. Outside the saves: items in defect 5, `scope_rules.py replay` and `vuln.py` stream review over old dates, on demand only. With the state files removed, the folders alone gave the same answers as state after the prune: 550 page snapshots (same hash), searched names, settled claims, error rates, the unread queue. `--save` rebuilt all five files byte for byte.
2. **Prune.** Without the saves `--apply` stopped, named all five files and removed nothing. With them: 285 folders, only paths under `work/`. Open audits, uncommitted changes, links out and a linked `work/` are held. A fire in another clone is far younger than the bound. This session's folder stays now and leaves 14 days after its last commit, as ordered. An intel fire that died without a record has no claim file and leaves after 14 days, which is right.
3. **Leaked keys.** `--diff-filter=d` drops deletions only. With `--no-renames` a rename is a deletion plus an addition, and the addition is searched. A changed file type is still searched. Clean.
4. **Merges.** Correct in both orders. A reading that was not ok wins, and an unchanged merge gives the same bytes. Clean.
5. **`work-link`:** defect 4.
6. **Audit step.** After `close` and before `git add` and the gate, with "publish without the prune" when it stops. A failed prune cannot stop the run record. Clean, but see defects 2 and 3.
7. **Banner, CHANGELOG, record.** Four banners at v4.167, all three sections, the reason nothing could go, the record named. 0022 changed in its status line only. `adr.py check`: 77 records, 0 problems. Clean but for defects 5 and 6.

## Tests

prune_work 8/8, work_state 11/11, merge_state 18/18, adr 13/13, legacy_review 3/3, publish_run 37/37, state_edit 15/15, fork_sync 29/29, revision_watch 41/41, threat_model 44/44, claim_ledger 69/69, run_summary 17/17. **prompt_commands 7/8 (defect 1).** check_run 111/111. `state_edit.py check` and `compose_prompts.py --check` are clean. No token parameter in a saved URL.

Skill: `engineering:code-review`.

**Verdict: ship after fixes (1 to 4).**

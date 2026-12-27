# Lane w8-clean: the legacy cleanup, tools and documents

Read `work/platform-review-2026-12-27/spawn.common.md` first, then `work/platform-review-2026-12-27/legacy.md` whole (65 items, L-001 to L-065, with a plan), then D30 and D31 in `decisions.md`.

You work in your own worktree, cut from `origin/main`. Do not commit, do not push.

**The operator's words.**

> "If there is old stuff that is not relevant anymore, remove and clean up. We do not want to keep legacy stuff." (D30)
>
> "1. Only multiple keys, single key can go 2. The queue can go, we will not recheck those entries 3. Weekly is gone, only daily intel runs and audits runs weekly 4. You can remove them, ensure these settings if relevant are applied to the new models" (D31)

**Goal.** Remove the code, config and documents that exist only for a state the platform has left, each with proof that nothing still needs it. After you a new reader of the tools and documents meets the platform as it is today.

## Your items

Everything in `legacy.md` with the verdict "remove" or "remove with a migration" that is **not site code**. The site's items (plan part C and L-046, L-047) belong to another lane that runs after you: do not touch `site/`, except where an item names both a tool and a site file and the tool part stands alone.

Plan part A (one sweep): L-004, L-009, L-012 (gate part), L-021, L-026, L-027, L-028, L-032, L-033, L-035 (tools part), L-038, L-048, L-050, L-051, L-053, L-054, L-061, L-062, and from L-030 the import in `vuln_rows.py`.

Plan part B, with the commander's rulings on the questions:

- **L-024 with L-015 and L-064 (Q3: yes).** Run records from before v4.1 are checked for structure only. The rules by prompt version for the old verifier setup go, with their tests. The records stay untouched. Afterwards `python3 tools/check_run.py --all` must end with 0 warn and 0 fail, and every row of `state/warning_acknowledgments.json` that no warning needs any more is removed. Say how many acknowledged warnings remain and why each must.
- **L-020, L-022, L-042.** The 14-day rule for `work/` is on `main` (record 0077, `tools/prune_work.py`). Remove what waited for it, if the state files of that rule carry what the code needs. If an item needs the first prune to have run, leave it and say so.
- **L-005, L-006, L-007, L-037 (Q1: they go).** The old `watchlist` reader, the ignored `publish` key, the special error for `deployment.visibility`, `history --backfill`. An unknown key in a profile must still be reported by the general check, not pass silently: prove it with a test.
- **L-023 (operator: the single key goes).** `JINA_API_KEY` leaves the reader, its comments, tests and documents. `JINA_API_KEYS` is the only variable. Check `docs/operating.md` near line 107 and every hook and workflow that names either.
- **L-041 (operator: the queue goes).** The queue of 306 migrated entries leaves `tools/legacy_review.py` and `state/legacy_review.json` (the key `pending` and what only served it: `--init`, `--done`, `--stats` if nothing else uses them), with the merger in `tools/merge_state.py` and the passage in `prompts/quality-audit.md`. The audit's queue `--unaudited` and its keys stay and work as before: prove it by running it before and after and comparing the output. The entries stay labelled as migrated. `CLAUDE.md` names the command `python3 tools/legacy_review.py --unaudited --next 30`: it must still work as written.
- **L-052 (operator: weekly is gone).** The two notes about the retired weekly routine in `docs/routines.md` and `docs/operating.md` go. The only routines are the intel runs and the weekly audit.
- **L-055** goes with this version (see "Prompts" below).
- **L-049** (version history in code comments): do it for the files you touch anyway and for the ten files with the most such comments. A comment says what the code does and why, never which version brought it. Leave the rest and give the count that remains.
- **L-063** is the commander's (a settings file). **L-025** is a workflow: write the change as a patch file `work/platform-review-2026-12-27/w8-workflows.patch` against the file on `origin/main`, do not edit `.github/`.

Also, not in the list: the tools name the bare copy of the CVE list without `--git-dir`, so `git` refuses it where `safe.bareRepository=explicit` is set (five test files fail in such a shell: `test_vuln_rows`, `test_vuln`, `test_publish_run`, `test_fork_sync`, `test_filled_profile`). Name the repository explicitly in every such call, and prove it by running those five tests with `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.bareRepository GIT_CONFIG_VALUE_0=explicit`.

## What you never touch

Published entries, run records, retrospectives, decision records under `docs/adr/` (an accepted record is never rewritten), `prompts/CHANGELOG.md` history, anything under `work/` except your own files, `.claude/settings.json`, `.github/`, `site/`. `CLAUDE.md` is the commander's: list for me the sentences there that your removals make untrue, with the new wording.

## How to remove

1. For each item: search for every name it carries (code, tests, prompts, agent definitions, documents, hooks, workflows, `config/fork-manifest.yaml`). The inventory was made by search and may have missed a caller. A name built from parts hides from a search: see its section "Where a name could hide".
2. Remove the code with its tests and its documents in one step. A test that only proved the old behaviour goes. A test that also proved something that stays is kept and trimmed.
3. Proof per item: the search that now finds nothing, and the tests of the touched tool passing.
4. If an item turns out to be still needed, keep it and say why in one line. Do not remove on doubt: an unattended fire meets whatever you break.

## Prompts

Edits to `prompts/cti-run.md`, `prompts/quality-audit.md` and the agent definitions: make them, but bump no banner and do not write `prompts/CHANGELOG.md`. The commander assigns the version. Give the changelog text in your report. Never edit an `ORG-PROFILE` managed block by hand: `python3 tools/compose_prompts.py --write` regenerates them, and `--check` must pass.

## Checks before you return (keys blanked: `JINA_API_KEYS= JINA_API_KEY=`)

Every `tools/test_*.py`, `python3 tools/compose_prompts.py --check`, `python3 tools/state_edit.py check`, `python3 tools/adr.py check`, `python3 tools/vuln.py check`, `python3 tools/fork_sync.py check`, `python3 tools/test_prompt_commands.py -v`, `python3 tools/check_run.py --all`, `python3 site/build.py` and `python3 site/test_build.py` (the site must still build on your tree though you did not edit it).

**Skills.** `engineering:tech-debt`, `engineering:code-review`, `engineering:testing-strategy`. Say which you used.

## Return

`work/platform-review-2026-12-27/lanes/w8-clean.md` with one line per item (removed with its proof, kept with its reason, left for the site lane), lines of code removed and added, the remaining acknowledged warnings, the changelog text, the `CLAUDE.md` list, the workflow patch. Then at most 30 lines back to me.

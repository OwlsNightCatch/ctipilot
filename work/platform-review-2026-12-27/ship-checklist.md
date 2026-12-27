# Ship checklist, used before each wave's push

Made with the skill `engineering:deploy-checklist`, fitted to this repository. The repository's gates replace the skill's CI and staging rows.

## Before the push

- [ ] Every lane of the wave has returned, and each return names its test command and result.
- [ ] One cold reviewer (`engineering:code-review`) has read the whole diff. Every defect is fixed or deferred with its evidence.
- [ ] Banners of both master prompts and of `prompts/platform-review.md` carry the wave's version, and `prompts/CHANGELOG.md` has the entry with Why, What changed, What stays.
- [ ] Each record the wave creates or reverses is written with `tools/adr.py`, and `adr.py index` and `adr.py check` pass.
- [ ] A new top-level path has its line in `config/fork-manifest.yaml`.
- [ ] `git fetch origin main` and merge. State files through `python3 tools/merge_state.py resolve`. Version renumbered if `main` took it.
- [ ] Gates on the merged tree, keys blanked: `compose_prompts.py --check`, `state_edit.py check`, `check_run.py --all` (0 warn, 0 fail), `site/build.py` (no warning), `site/test_build.py`.
- [ ] `git status --short`: only named files staged. No `.claude/settings.local.json`, no `.txt` or `.log`, no cache.
- [ ] Replays restored every past fire's folder (`git status --short work/` shows only this build's folder).

## The push

- [ ] Commit with a message that says what changed and why, with the attribution line.
- [ ] Push to the `claude/` branch with an `if/else` retry loop.

## After the push

- [ ] `git fetch origin main` and `git merge-base --is-ancestor <commit> origin/main`.
- [ ] One look at `git ls-remote --heads origin 'claude/*'` for a routine's branch that stands with a failed merge.
- [ ] Ledger: wave row, commit, collisions.
- [ ] Restart the branch from `origin/main`.

## Rollback

A wave is one commit. If a gate on `main` or a fire fails because of it: revert that commit on a new `claude/` branch and push. Never force a push. Entry records are not reverted: a wrong record is corrected with a new one.

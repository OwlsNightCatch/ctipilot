# 0077. Work folders keep 14 days, and state keeps what later fires need of them

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (the 14 days), platform review session of 2026-12-27 (the saves and the rules of the prune)

## Context

[0022](0022-commit-the-reasoning-not-the-page-bodies.md) commits the working folder of every fire and says nothing about when it leaves. On 2026-12-27 `work/` held 308 folders. The review measured 719 MB, growing by 140 to 180 MB a month. The operator: "Clean up the work/ directory after e.g. 14 days, to only keep the work of the last 14 days."

Later fires read old folders. The revision watch compares a page with its newest snapshot, and 55 of 400 pages had theirs only in a folder older than 14 days. The audit reads there which entries an earlier audit answered, the error count of audits whose run record has none, which claims two runs read as correct, and which changes of a fire no verifier has read. The threat model remembers its searches for 21 days and its questions for 100.

## Decision

This amends 0022. A fire still commits its folder. A folder of `work/` older than 14 days leaves the tree, and the weekly audit removes it with `tools/prune_work.py`. The days count back from the newest intel fire that swept, and a gap before that fire adds its length, so a pause ages nothing. A folder whose name does not begin with a date has the date of its last commit. No folder is kept for good.

What later fires need stands in five files under `state/`, each written by the tool that owns the fact: `watch_snapshots.json`, `legacy_review.json`, `audit_results.json`, `claim_readings.json` and `threat_memory.json`. The prune removes nothing while one of them lacks a fact of a folder that would leave, and it stages the five files with the removal.

The reasoning of older fires is found in the history of git: `git log --oneline -- work/<folder>`, then `git show <commit>:work/<folder>/<file>`. No document, prompt or audit report links into `work/`. The gate checks it, on one run only for the documents that run changed.

## Consequences

The first prune takes 285 folders and 547 MB out of the tree and leaves 23 folders and 126 MB. A checkout gets smaller. The history does not, so a full clone stays as large as before. `state/` grows by about 4 MB, most of it the claim readings.

An old folder takes two commands to read, and a shallow clone has to fetch history first. `fire_review.py` and the verifier load in `retro.py digest` cover only fires whose folder is still there. The audit reads both for its own week, and the measured cost of older fires stays in their retrospectives. A new tool that wants to remember more than 14 days must save the fact in `state/`.

## Alternatives rejected

- Keep everything: 719 MB, and 140 to 180 MB more each month, for folders that only four readers and the threat model open again.
- Remove the folders without the saves: the watch loses the baseline of 55 pages, the audit reads settled claims again, and the error rate loses the audits whose record has no count.
- Move old folders to an archive branch: the history of `main` holds the same files, and a second branch needs its own rules for pushing and protection.
- Count the 14 days from today: a pause of two weeks would leave the next fire without a memory.
- Rewrite the history to shrink the clone: it breaks every commit link and the record of what each fire decided.

## Reopen when

An audit or a dispute needs an older folder more than once a month, or the tree under `work/` passes 300 MB with only 14 days in it.

## Links

CHANGELOG 4.167 · `tools/prune_work.py`, `tools/work_state.py`, `tools/merge_state.py` · `docs/pipeline.md` "What `work/` keeps" · `prompts/quality-audit.md` "Phases 5.5 → 7" · [0022](0022-commit-the-reasoning-not-the-page-bodies.md), [0037](0037-the-audit-skips-settled-claims.md)

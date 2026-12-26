# 0053. The store cleanup program is retired

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (request to remove what is not used), session_01L6RbRT2QeEauGKTr7kDpoJ

## Context

In October 2026 a cleanup program repaired entries migrated from the old brief in waves. It had its own coordinator prompt, a plan, a tracker page, a merge rule and two memory notes. On 2026-12-04 the operator decided that the remaining legacy entries keep their label and no further wave runs ([0026](0026-legacy-entries-stay-labelled.md)). Six planned waves never started. The files stayed. Every session that read them had to find out that they no longer apply, and they describe tools and rules that have changed since.

## Decision

The program's files are removed: `prompts/cleanup-coordinator.md`, `docs/cleanup/STATUS.md`, `work/cleanup/`, the merge rule for its plan and two memory notes. Record 0026 stands: legacy entries stay labelled. `tools/legacy_review.py` and `state/legacy_review.json` stay, because the audit and the site read them. The wave reports under `docs/audits/` stay as history. If the operator orders a new program, it is written from the tools and rules of that day, not from the old plan.

## Consequences

One prompt less to keep in step with the pipeline. The old plan is read from git when someone needs it. Two remote branches of the program are left for the operator to delete.

## Alternatives rejected

- Keep the files with a note that they are inactive: the note is one more text to keep true, and the files still turn up in every search.
- Move them to an archive folder: git is the archive.

## Reopen when

The operator orders repairs of the labelled legacy entries.

## Links

CHANGELOG 4.161 · [0026](0026-legacy-entries-stay-labelled.md) · `docs/audits/2026-10-20-cleanup-wave-01.md` · `work/platform-review-2026-12-25/wave6/rulings.md` (ruling 8)

# 0003. Everything reaches main through a feature branch and the auto-merge workflow

- **Status:** accepted, amended by 0088
- **Date:** 2026-05-09
- **Deciders:** operator

## Context

On 2026-05-09 a brief was pushed to its feature branch and never reached `main`. It was an orphan for hours before anyone noticed. The container's clone was stale from the start, so the branch carried an old workflow file, and that file skipped a conflict without an error. The branch rule already blocked force pushes and deletion of `main`, and the operator's intent was that no person and no routine pushes there directly.

## Decision

Every session works on a `claude/**` branch, merges `origin/main` before it pushes, and pushes only that branch. The workflow `auto-merge-claude.yml` is the only thing that writes to `main`. A fire then polls `main` and the live site and records what it saw (`ok`, `main-only` or `pending`). Conflicts in shared state files are merged by structure with `tools/merge_state.py`, never by taking one side whole.

## Consequences

Every change is a reviewable diff, parallel sessions do not overwrite each other, and "published" is a measured fact. Of 38 run records reviewed on 2026-12-25, 35 were `ok`, 3 `main-only` and none `pending`. The price is a chain with more parts, a poll at the end of each fire, and workflow files that the routine's token cannot change.

## Alternatives rejected

- Push to `main` first and fall back to the branch (v2.35): it breaks the repository rule and depends on bypass rights.
- Report success after the push: a pushed branch is a hope, not a publication.
- Resolve state conflicts with `--ours` or `--theirs`: the September review found that this lost CVEs, entities and source fixes.

## Reopen when

Proposed at backfill: when two fires in a month end as `pending`, or when a deployment publishes through another system. The branch rule itself is a hard invariant.

## Links

CHANGELOG 2.35, 2.36, 4.17, 4.44, 4.47 · `tools/publish_run.py` · `docs/audits/2026-12-25-platform-review.md` section 2.6

# 0004. Project memory is committed to the repository

- **Status:** accepted, amended by 0091
- **Date:** 2026-05-09
- **Deciders:** operator

## Context

Claude Code writes its memory to a folder on the local machine. Every routine fire starts in a fresh container that clones `main`, so each fire forgot what the last one learned: blocked hosts, publisher quirks, workarounds. A worktree had its own folder too.

## Decision

Memory lives in `.claude/memory/`, one topic per file with an index in `MEMORY.md`. A session-start hook links the tool's memory folder to it. Every session that touches memory commits it. Memory that does not reach `main` did not happen.

## Consequences

Lessons survive the container, are visible to every session and can be reviewed as a diff. The index loads into every session, so its size is a cost of every call. Memory in a public repository must never name a real organization's systems.

## Alternatives rejected

- The default local folder: it is lost with the container and invisible to other operators.
- Lessons only in the prompts: every fire would re-read all of them, needed or not.

## Reopen when

Proposed at backfill: when the platform offers shared memory for routines that is versioned and reviewable. The memory commit is a hard invariant.

## Links

CHANGELOG 2.39 · `.claude/hooks/setup-memory.sh` · `.claude/memory/MEMORY.md`

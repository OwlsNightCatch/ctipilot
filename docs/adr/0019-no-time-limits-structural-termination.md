# 0019. No time limits, and structure ends every run

- **Status:** accepted
- **Date:** 2026-09-29
- **Deciders:** operator

## Context

Work was cut by the clock: 45 minutes for research, 30 for a verifier, about three hours for a run. The operator ordered: "Remove the time limits and allow a run to take as long as it needs. But ensure that every run ends." A time rule had also misjudged a healthy verifier as dead, because it writes only at the end (2026-08-22).

## Decision

Runs, research agents and verifier passes take as long as the work needs. Every run still ends, because its work is finite: fixed work lists, one continuation per research domain, at most eight verifier iterations with a fail-open, and bounded retries. The only timing rule detects a hang: 60 minutes without a write under `work/<run-id>/` and without a completion notice. Every other number in the prompts is a guide.

## Consequences

Depth is never traded for minutes. Run length varies widely, and an unattended run is limited only by the account's usage limit. A sub-agent must leave a progress line, or it looks stalled.

## Alternatives rejected

- Hard time limits: they cut research and verification in the middle.
- No bound at all: a run without an end writes no record, which is the worst outcome.
- Detect a hang by total duration: a long run is not a stuck run.

## Reopen when

Not on record. Proposed at backfill: when fires regularly overlap the next one, or hit the usage limit before Phase 6. Why the hang limit is 60 minutes and not another value is not on record.

## Links

CHANGELOG 4.14, 4.28 · `prompts/cti-run.md` guard #2 · `tools/wait_agents.py` · `.claude/memory/operator-directives-2026-09-29.md`

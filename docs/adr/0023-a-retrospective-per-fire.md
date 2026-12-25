# 0023. Every fire writes a retrospective, and the audit decides its suggestions

- **Status:** accepted
- **Date:** 2026-12-02
- **Deciders:** operator

## Context

The operator asked the same questions after each fire: what went well, what was missing, what cost most, what is uncertain. The answers were useful and stayed in a chat window. Nobody checked them, and nobody decided on them. Some were wrong: one blamed the test suites for a slow gate, though they took 2 of its 17 seconds.

## Decision

Every intel fire and audit commits `retros/<date>/<run-id>.md`. A tool generates the facts, the agent answers the standing questions, and each improvement is a structured suggestion with evidence. The audit decides every suggestion: adopted, rejected, deferred with a condition, or duplicate. A deferral older than 14 days is decided again. The gate fails a missing or unanswered retrospective.

## Consequences

The platform learns from its own runs, and each decision has a reason. Suggestions need work each week. Without the 14-day rule 18 of 25 deferrals had become stale, and at least 6 of them had already shipped.

## Alternatives rejected

- Notes in the run record: the record is a reader-facing account and stays fixed after the fire.
- Let the fire change its own prompt at once: a suggestion is an opinion until somebody has checked its evidence.

## Reopen when

Proposed at backfill: when two audits in a row adopt none of the suggestions.

## Links

CHANGELOG 4.30, 4.157 · `tools/retro.py` · `docs/pipeline.md` "Run retrospectives" · [0012](0012-the-audit-builds-on-the-intel-run-prompt.md)

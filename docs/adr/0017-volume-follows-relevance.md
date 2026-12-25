# 0017. Volume follows relevance, and no number sets it

- **Status:** accepted
- **Date:** 2026-08-28
- **Deciders:** operator

## Context

v3.0 capped the brief at 14 entries, one deep dive and one critical per day. A count fails both ways: it suppresses real signal on a busy day and invites filler on a quiet one. v3.3 replaced it with a relevance gate. v3.5 then weighed a missed item as heavily as a marginal one. On 2026-08-28 the operator reviewed a fire and ruled the other way for everything below critical and high: a brief that the team has to triage again has failed. A day of about 16 entries had also produced 40 to 60 action items.

## Decision

An entry ships when it is relevant to the constituency and passes one of the four tests of PD-11. No target and no ceiling exists per run or per day, and zero entries is a healthy run. Every entry must be sound. Completeness binds the critical and high signal with full force. Below that, a marginal item is dropped or kept to two sentences. More fires mean lower latency, never more content. `actions[]` follows the same idea: only concrete work that starts now and follows from this finding, and an empty list is normal.

## Consequences

The reader works the brief instead of sorting it. The judgement moves to the composer and can err silently: nine of 39 critical or high entries were first dropped and published later ([0028](0028-a-drop-names-its-precondition.md)). Drops are logged with a reopen condition so that the next fire can check them.

## Alternatives rejected

- Fixed caps (v3.0): wrong in both directions.
- Completeness with equal weight at every severity (v3.5): marginal items dilute the brief.
- Two to five actions per entry: a list that nobody can finish is a list that nobody starts.

## Reopen when

Proposed at backfill: when the audit's sweep finds critical or high items missing in two weeks in a row. The gate itself is a hard invariant.

## Links

CHANGELOG 3.0, 3.3, 3.5, 3.19, 4.2, 4.14 · `prompts/cti-run.md` PD-11 and "`actions[]`" · `docs/pipeline.md` "Relevance discipline"

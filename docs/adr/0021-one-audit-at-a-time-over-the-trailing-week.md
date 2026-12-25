# 0021. One audit at a time, over the trailing week, inside a budget

- **Status:** superseded by 0037
- **Date:** 2026-10-19
- **Deciders:** operator

## Context

The audits of 2026-10-04, 10-11 and 10-19 ran at the same time in separate sessions and used up the account's session limit, which the intel fires share. The 10-11 audit alone spawned 55 sub-agents and stood paused for eight days. Its verifier loop read about 1,900 claims again, mostly old text that the audit had not written, and never settled.

## Decision

An audit claims its slot on `main` before the first spawn, and a second one stands down. Its main work is the trailing week. Spawns are capped (20 in the directive), and the closing loop reads only what this audit changed. Old entries and store-wide scans wait for an audit that the operator orders.

## Consequences

Audits finish and publish. Errors in older entries stay longer: on 2026-12-25, 309 entries from July to September had no audit record, 100 of them high or critical. The budget text drifted: one line spoke of ten research spawns and another of 20 in total.

## Alternatives rejected

- Several audits in parallel: they exhaust the shared limit.
- Read every claim of every touched entry again: each pass found new small points in old text, so the loop had no end.
- Clean the old store inside the weekly audit: this is what overran the limit. A separate cleanup program exists and is on hold.

## Reopen when

The operator approved a change of scope on 2026-12-25. A later record holds it.

## Links

CHANGELOG 4.21, 4.22, 4.129, 4.132 · `prompts/quality-audit.md` "Session budget" · `.claude/memory/operator-directive-2026-10-19-audit-budget.md` · `docs/audits/2026-12-25-platform-review.md` action 4

---
name: usage-limit-shared-budget
description: Open before heavy work in an interactive session, before scheduling a look at a fire, and when an audit's cost is judged
type: project
---

# One usage limit for fires, audits and interactive sessions

## How to apply

- Do no heavy work in an interactive session in a routine's window. The daily intel fire starts at 03:55Z and has ended between 05:05Z and 06:57Z (December 2026). The weekly audit starts Sunday 14:05Z and ran 4 h 40 min on 2026-12-13.
- Stop before a usage block that would reach into a fire's window.
- Schedule a review of a fire after the latest observed end (07:40Z for the intel fire), never while it may still run.
- An audit that costs well above about $100 is itself a usage-limit risk. Its closing loop and the number of main-agent calls are the levers.

## Facts

- The routines run on the operator's account. A 5-hour block starts with the first request after the previous block expired, and every session of the account counts against it.
- A fire that hits the limit before Phase 6 leaves no run record, which is the pipeline's worst outcome.
- 2026-12-13: the audit ended at 18:54Z on "You've hit your 5-hour limit" (`ROUTINE_RUN_FAILURE_REASON_USAGE_LIMIT_REACHED`). It had already pushed, so only the publish-status amendment was lost. An interactive review session was doing heavy work on the same account in the same window.

## Recorded elsewhere

- [platform-review.md](../../prompts/platform-review.md) and [operating.md](../../docs/operating.md): a platform review checks the clock and runs outside a routine's window.

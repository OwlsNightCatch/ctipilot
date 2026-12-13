---
name: Usage limit is shared across sessions
description: Fires, audits and interactive sessions draw on one account's 5-hour usage limit, so interactive work must not overlap a routine's window
type: project
---

# Usage limit is shared across sessions (2026-12-13)

The 2026-12-13 audit ended at 18:54Z on "You've hit your 5-hour limit" (`ROUTINE_RUN_FAILURE_REASON_USAGE_LIMIT_REACHED`). It had already pushed, so only the publish-status amendment was lost. An interactive review session was doing heavy work on the same account in the same window, and both drew on the one 5-hour budget.

**Why:** the routines run on the operator's account. A 5-hour block starts with the first request after the previous block expired, and every session of the account counts against it. A fire that hits the limit before Phase 6 leaves no run record, which is the pipeline's worst outcome.

**How to apply:**
- Interactive sessions do no heavy work in a routine's window: the daily intel fire starts at 03:55Z and has ended between 05:05Z and 06:57Z (December), the weekly audit starts Sunday 14:05Z and ran 4 h 40 min on 2026-12-13.
- Stop before a block that would reach into a fire's window, and schedule fire reviews after the latest observed end (07:40Z for the intel fire), never while it may still run.
- An audit that costs well above about $100 is itself a usage-limit risk. Its closing loop and main-agent call count are the levers.

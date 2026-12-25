# 0035. Work is due by elapsed time, and nothing knows the cadence

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** operator (request), session_01L6RbRT2QeEauGKTr7kDpoJ (design)

## Context

The operator runs one fire a day and wants to change that in the routine alone. Fires must also work more often than daily and fill gaps by themselves. The window already came from the gap to the last run. Around it, each tool had its own idea of "recent". After the 72-hour gap of 2026-12-08 and 12-09 the 48-hour press memory reached no earlier fire, the 14-day index lost two days, and failed press queries were not repeated. In the other direction, a second fire on one day would have read all 380 watched advisory pages again.

## Decision

Nothing in the repository stores a cadence or derives one. Every tool asks `tools/cadence.py`, which reads two facts from committed files: when an intel fire last swept, and when a fire last read a given thing without an error. The window runs from the last sweep. A memory of N days grows by the length of a gap. A slow read is repeated when the last good one is 20 hours old, so that a daily fire that starts early skips no day. Fast sources (feeds, KEV, EUVD, home press) are read by every fire. Counters for quiet or failing sources move once a day at most. One fire runs at a time.

## Consequences

A schedule change needs no edit here. A fire that never published leaves its window open, and the next one takes it. A second fire reads about 100 advisory pages instead of 380 and 9 rotation records instead of 30. After a long pause a fire is longer: in the replay of a 252-hour window the slices grew to 703 KB, against 407 KB for 108 hours. No fire has run on a window above 74 hours, so the cost there is inferred. Two fires at once would take the same window and pay twice.

## Alternatives rejected

- A cadence setting in the profile: two places to change, and wrong after every pause.
- Counting fires: "every third fire" can mean three days or six hours.
- A ceiling on what one fire catches up: the 74-hour fire cost 68.73 USD, and the next two daily fires 73.57 and 62.83. The audit covers seven days and could not take the rest anyway.
- An audit as the start of the next window: an audit checks fires and does not sweep for them.
- A lock against overlapping fires: it needs a push at the start of every fire. The runbook says "one fire at a time" instead.

## Reopen when

Proposed: when a fire after a pause does not finish, or when two fires overlap in practice. Known limit: after about two weeks of pause the press search returns at most 100 articles per term.

## Links

CHANGELOG 4.158 · `tools/cadence.py` · `docs/operating.md` · `work/platform-review-2026-12-25/wave2/C2.md` · [0006](0006-the-brief-is-rendered.md) · [0019](0019-no-time-limits-structural-termination.md)

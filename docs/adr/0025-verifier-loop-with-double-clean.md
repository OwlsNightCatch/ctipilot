# 0025. An independent verifier loop, two CLEAN verdicts, at most eight iterations

- **Status:** accepted
- **Date:** 2026-12-03
- **Deciders:** operator (loop, cap, double CLEAN), the v4.60 session (fix check)

## Context

The brief of 2026-05-08 held invented addresses, links to homepages and numbers that no source stated. A composer cannot see its own errors. One CLEAN verdict was not enough either, because a single reader's blind spot then decided the publication. At a cap of five, half the runs published without the second verdict.

## Decision

Before publishing, a fresh `cti-verification` agent that can only read checks the claims against their sources. The loop repeats until two passes in a row, each reading cold, return CLEAN. After eight iterations the fire publishes anyway and records what is left. If a pass finds only one or two defects and no broken link or invented fact, the fire fixes them, and one small fix-check pass reads those fixes. Verification always runs and never blocks the publication for good.

## Consequences

Most corrections after publication now concern entries from July to September. The loop is the largest cost of a fire (46% since 2026-12-04). Double CLEAN sounds like the normal exit but is the rare one: the 20 fires from 2026-12-04 to 12-25 all left by the early exit or the cap.

## Alternatives rejected

- Two different models or two definitions (v2.47 to v4.0): the value was the second cold read, not the second model, and the second definition was often blocked.
- A cap of three or five: loops ended before they settled. Why eight and not seven or ten is not on record beyond "room to converge".
- No early exit: a full pass for one or two defects costs about as much as the first.
- Block the publication until clean: a missing record is worse than a residual that is written down.

## Reopen when

The cost of a confirmation pass exceeds its yield. The measured baseline is in [0033](0033-double-clean-stays-whole.md). The loop itself is a hard invariant.

## Links

CHANGELOG 2.27, 2.46, 2.50, 3.23, 3.27, 4.1, 4.60 · `prompts/cti-run.md` Phase 5.7 · `docs/measurements/2026-12-02-post-verifier-fixes.md` · [0024](0024-tools-set-the-verifier-scope.md)

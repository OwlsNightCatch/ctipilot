# 0033. The confirmation pass stays whole, on measured evidence

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** session_01L6RbRT2QeEauGKTr7kDpoJ (platform review)

## Context

The verifier is 46% of fire cost, so the review asked whether the second CLEAN pass is worth its price. Since 2026-12-04 the confirmation pass ran five times. It failed five times, with eight real truth defects, among them advice that had lost "domain controllers" and a wrong author. It cost 0.82 USD a fire on average.

## Decision

The confirmation pass stays as it is: a cold reader over every claim, after the first CLEAN. The publish rule of [0025](0025-verifier-loop-with-double-clean.md) is unchanged.

## Consequences

About 2 USD for each real defect is cheap against a published error. Fires that leave by the early exit still get no second cold read, and what they ship with is not measured.

## Alternatives rejected

- Confirm truth claims only: three of the eight defects sat on text without a claim id.
- Skip claims that two passes had read as correct: it would save 444 of 530 readings and lose three of the five defects tied to a claim.
- An extra pass for the last fixes: audits found one defect in 54 such fixes.

## Reopen when

Ten more confirmation passes find fewer than one truth defect in total. The number is proposed at backfill, and `tools/fire_review.py` gives the count.

## Links

CHANGELOG 4.157 · `docs/audits/2026-12-25-platform-review.md` section 2.2 · `work/platform-review-2026-12-25/lanes/L2.md` section 5 · ledger F17, F43

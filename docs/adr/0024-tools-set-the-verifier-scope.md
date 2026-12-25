# 0024. A tool sets each verifier pass's scope, and passes read cached pages

- **Status:** accepted
- **Date:** 2026-12-02
- **Deciders:** operator (cached reads), the sessions behind the linked versions (scope rules)

## Context

Two problems met. In September the verifier sampled: the first pass found 23% of all findings, and 8 of 14 CLEAN verdicts were refuted by the next pass on text that had not changed. In November it was costly: one audit fetched about 75 pages 600 times, although the gate had already cached them. The operator asked for verification that does not fetch every source again, at the same or better quality.

## Decision

`tools/claim_ledger.py` writes the exact list of claims that a pass answers for, split by entry into shards of about 40. A pass is complete only when every claim has a verdict. Statements that a fire writes into the threat model are claims as well ([0034](0034-threat-model-directs-collection.md)). First and confirmation passes read every claim. A post-fix pass reads the changed claims, the surfaces around them, the defect classes of the pass before and a sample of the rest. Pages come from the fire's cache. Only uncached pages and living advisories are fetched fresh, and a missing passage is fetched again before a finding rests on it.

## Consequences

Coverage can be counted, and nobody argues over scope. Independence comes from an empty context, not from a new download. The skip rules lose a little: a replay of the v4.152 rule dropped 3,671 reads and lost 16 truth findings (0.44%). The post-fix rules were rewritten at least three times, so scope and sizing belong in the tool and not in prose.

## Alternatives rejected

- Let each verifier choose what to read: that was the sampling.
- At most four shards, however many claims: shards over 45 claims missed about 36% of the defects, those of 40 or fewer about 14%.
- Fetch everything fresh in every pass: 92% of claims sat on pages that publishers rarely change.

## Reopen when

The yield of skipped or once-read claims rises. `tools/fire_review.py` prints yield by scope reason. The decision on further cuts waits for about 1,000 once-read claims on the current model.

## Links

CHANGELOG 4.17, 4.26, 4.39, 4.85, 4.113, 4.122, 4.134, 4.152 · `docs/measurements/2026-12-17-verifier-scope-yield.md` · [0025](0025-verifier-loop-with-double-clean.md)

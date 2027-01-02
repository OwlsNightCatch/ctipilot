---
name: verifier-loop-convergence
description: Open when the verification loop does not converge, before adding passes or raising the cap
type: feedback
area: pipeline
---

# A verification loop that does not converge

## Rules

- **Look at claim coverage first (`python3 tools/claim_ledger.py <run-id> --coverage N`), not at adding passes.** Why: the loop was once a sampler, whose CLEAN verdicts the next pass refuted (September 2026).

## Recorded elsewhere

- [0024](../docs/adr/0024-tools-set-the-verifier-scope.md): the claim scope of each pass, the measurements and the reasons.

---
name: verification-lessons
description: Open when you decide on verifier findings in a fire or an audit, to see which to check harder and how far to trust them.
type: feedback
area: pipeline
---

# Verifier findings

## Rules

- **Before you apply a finding that adds a caveat, read the passage it rests on, as you would for a reversal.** Why: additive findings are accepted without a check and put unsourced claims into an entry. One did, and the next iteration caught it as a new defect.
- **Do not grow reflexively sceptical of findings.** Why: on 2026-08-07 the truth class of all 26 findings held, and polarity findings on informal sources have run near 100% true here.

## Facts

- Verifiers report false findings at a material rate, most confidently on non-English text. 2026-08-05: 3 of 6 truth findings of iteration 2 were wrong, among them a verbatim quote called "wholly fabricated". 2026-08-06: a vendor's own standfirst figure was called an invented sum, "verified by full-page fetch".

## Recorded elsewhere

- [0025](../docs/adr/0025-verifier-loop-with-double-clean.md): the loop and its two CLEAN verdicts.
- [0024](../docs/adr/0024-tools-set-the-verifier-scope.md): why a tool sets what each pass reads.
- [cti-run.md](../prompts/cti-run.md), Phase 5.7: confirm before you reverse, apply a pass's fixes together, record every decision.

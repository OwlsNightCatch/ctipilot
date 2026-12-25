# 0037. The audit skips settled claims and reads the older entries nobody checked

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** operator (scope), session_01L6RbRT2QeEauGKTr7kDpoJ (rules and spawn count)

## Context

This record replaces [0021](0021-one-audit-at-a-time-over-the-trailing-week.md), because it reverses one sentence of it: old entries no longer wait for an ordered audit. Weekly audits read many claims that earlier passes had already found correct, while high and critical entries from July to September had never been read claim by claim. The operator approved moving the budget on 2026-12-25.

## Decision

**Unchanged from 0021:** one audit at a time, claimed on `main` before the first spawn. The trailing week is its main work. The closing loop reads only what this audit changed, within a claim budget. **New:** a truth pass leaves out a claim that an audit and another fire both read as correct, if its text, citation and page are the same. It always reads critical entries, titles, headlines, summaries, actions, labelled lines, ratings and CVE rows. One in ten of the settled claims is read anyway as a sample. One more truth pass takes a batch from a queue of 96 high and critical entries from July to September. Fixes that no verifier read are marked and read first. At most 20 research and truth spawns run in one audit. Verifier passes are outside that number, under the cap of eight iterations.

## Consequences

The oldest unread risk gets smaller each week, in about seven audits at 15 entries each. It does not pay for itself: the skip saves about 4 USD an audit and a batch costs about 7. On the audit of 2026-12-20 the rule would have left out 309 of 3,636 claims, two of them with a defect. The operator approved the plan on earlier figures (100 entries, 11 to 13 USD saved). The queue in truth holds 16 entries without any audit verdict and 80 with one old verdict for the whole entry. The operator was asked about the spawn count and did not answer that part, so its wording is the review session's reading of the 2026-10-19 directive.

## Alternatives rejected

- Skip CVE rows too: two of the 27 rows left out at first were defects.
- Count a page as unchanged when its length moved by up to 2%: it would skip 106 more claims, but the operator was told that claims on changed pages are always read.
- Leave the old entries to an ordered audit (0021): 14 of 25 source misreads corrected since 2026-11-27 sat on entries filed before October.
- A second state file for the queue: the existing one already merges correctly.

## Reopen when

The sample's defect rate reaches that of the other claims (`python3 tools/claim_ledger.py <run-id> --settled-rate`), or the queue is empty, or audits hit the session limit again.

## Links

CHANGELOG 4.158 · `prompts/quality-audit.md` "Session budget" and Phase 0 · `state/legacy_review.json` · `work/platform-review-2026-12-25/wave2/Q.md` and `rulings.md` · [0012](0012-the-audit-builds-on-the-intel-run-prompt.md) · [0026](0026-legacy-entries-stay-labelled.md)

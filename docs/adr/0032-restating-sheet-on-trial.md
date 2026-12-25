# 0032. The restating sheet replaces the hedge list, on a five-fire trial

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** session_01L6RbRT2QeEauGKTr7kDpoJ (platform review)

## Context

Fields that repeat the entry in short form fail verification most: summary 17.9%, title 14.9%, headline 14.3% and Detection line 21.1%, against 9.6% for the body. Usually the composer had the source's careful words and lost them in the shortening. The earlier help, a list of dropped hedges, hit once in 40 flags on fires it was not tuned on.

## Decision

Before the first verifier pass the fire reads one sheet. For each title, headline, summary, action and labelled line it shows the closest words of the source (`claim_ledger.py <run-id> --sheet`). The composer fixes every field that says more than its source. The hedge list is gone from the tool and the prompt. **Exit rule:** after at least five fires with the sheet it stays only if the restating fields' defect rate on the first pass is at or below that of the other claims over the same fires. Without the sheet the rates were 13.5% and 8.5%.

## Consequences

Errors may be caught before the expensive loop. The sheet costs 13 to 20K tokens a fire. In the replay it showed the needed words for 57% of such defects on three fires and 48% over twelve, so it cannot catch them all.

## Alternatives rejected

- Tune the hedge list further: a stricter match flagged less and found less.
- A list of named terms missing from the cited page: 24 flags, 3 hits.
- A fixed target (under 10%): replaced by the comparison, because the general defect rate moves with the model and the day.

## Reopen when

The trial line of `tools/fire_review.py` gives its verdict after five fires. The audit then keeps or removes the sheet.

## Links

CHANGELOG 4.153, 4.154, 4.157 · `prompts/cti-run.md` Phase 5.7 · `prompts/quality-audit.md` Phase 3 item 16 · ledger F39, F42

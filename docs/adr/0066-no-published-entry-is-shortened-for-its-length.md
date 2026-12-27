# 0066. No published entry is shortened for its length

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decision D4 of 2026-12-27), platform review session of 2026-12-27 (design)

## Context

[0043](0043-every-part-of-an-entry-has-a-word-bound.md) let the audit shorten critical and high entries of its week that exceed 1.5 times a bound, at most ten an audit. The audit of 2026-12-20 also cut background sentences inside corrections to meet a bound. The operator decided on 2026-12-27: "Do not trim the past entries, just leave the as they are." No further reason is on record.

## Decision

Nobody shortens a published entry for its length, neither an audit nor a fire. A correction fixes the wrong statement and cuts no other sentence to meet a bound. A statement that a newer fact replaces still goes, because it is no longer true. The word bounds of 0043 stay for new entries and for the text a fire adds.

## Consequences

Entries above their bound stay long, and the site folds them. The audit loses a step and a queue (`run_summary.py --over-budget-since`), and spends no records and no verifier claims on cuts. For runs from v4.165 on the gate FAILs an `internal` record that cuts more than a few words from an analysis, unless the words are pipeline wording that never belonged there. A cut hidden in a reader-facing record is seen by the verifier only.

## Alternatives rejected

- The audit's trim step as 0043 has it: excluded by the operator.
- Let a correction shorten the part it touches: a true sentence would go for its length, and the reader would learn of it nowhere.
- Drop the word bounds as well: the operator asked for short entries on 2026-08-28 and 2026-12-25, and the order concerns past entries only.

## Reopen when

The operator raises it.

## Links

Amends [0043](0043-every-part-of-an-entry-has-a-word-bound.md) in the sentence on what the audit shortens. The bounds and the rest stay · CHANGELOG 4.101, 4.159, 4.165 · `prompts/cti-run.md` Phase 4 "Updating an existing entry" step 2 · `NO_TRIM_FROM` in `tools/check_run.py` · `work/platform-review-2026-12-27/decisions.md` D4

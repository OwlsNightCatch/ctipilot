# NNNN. The platform measures latency from timestamps and stores the audit's error count

- **Status:** proposed
- **Date:** 2026-12-26
- **Deciders:** operator (pending), architecture challenge 2026-12-26

## Context

**Latency.** `fire_review.py` prints a median of 28.8 hours from `event_date` to `discovered_at`. None of the 1,315 entries has a time in `event_date`, so the tool counts from 00:00. Of 44 critical and high entries since 11-27, 39 were found in the 04 UTC hour and 23 are dated the day before. A day plus 4.8 hours is 28.8 (lane H, section 3). The figure says "published the day after" and nothing finer.

**The 28.8 h figure cannot support the cadence question it was used for.** The platform review of 2026-12-25 told the operator that a second daily fire "would cut the 28.8 h median latency" (`docs/audits/2026-12-25-platform-review.md:346`). A measure that sees only days cannot show a gain in hours. The 76 and 28.6 hours in [0028](0028-a-drop-names-its-precondition.md) come from the same review, and no lane recomputed them.

From the `datePublished` timestamp of the CVE record the median is 12.8 hours, over 26 entries (lane H). A replay of 82 CVEs gives 12.0 hours from signal to live for one fire a day and 9.8 to 10.9 for two. The share ready by the next Swiss office hour is 69% in both cases (lane B, question 3).

**Errors.** In eight weekly audits, 32 of 434 audited entries (7.4%) held a factual error (lane H). The count stands in the prose of each report. The last three audit run records also print it inside a generated sentence. No field holds it and no tool sums it.

## Decision

Latency runs from the timestamp of the newest CVE record of an entry to `discovered_at`. An entry without such a timestamp is marked day-only and stays out of the median in hours. The tool prints how many entries each group holds. The audit writes its final count of entries with a factual error, and of entries read, into a field of its run record. No cadence proposal cites the old median.

## Consequences

The cadence question gets a number that can answer it, and the error rate can be followed over time. About 45 small calls to the CVE API come with each audit (lane H, P1). `fetch_source.py cve-record` and the computed layer cut the timestamp to a day today, so the measure needs the full value. Limits: incidents and campaigns have no CVE record. A vendor may publish hours before the record, so the value can be too low. The error rate covers the entries an audit read, not a random sample.

## Alternatives rejected

- Keep the median and "read the trend": a value that moves in steps of 24 hours has no trend.
- New outcome tiles in place of the activity tiles on the operations page: the cold review dropped the exchange. Its reason is not on record.
- A cap of three suggestions for each fire: nothing piles up. 71% were adopted and five are open.
- An issue link on every entry as a reader channel: it opens a hostile input on every page, against [0038](0038-the-trust-boundary-of-a-fire.md). A row in `state/coverage_backlog.md` works today.

## Reopen when

Proposed: most new critical and high entries of an audit window are day-only, so that the median speaks for a minority. Or a cadence decision depends on incidents, which this measure does not see.

## Links

New record, supersedes nothing · related to [0023](0023-a-retrospective-per-fire.md) and [0035](0035-work-is-due-by-elapsed-time.md) · `tools/fire_review.py` · `truth_pass_counts` in `tools/run_record.py` · `work/architecture-challenge-2026-12-26/findings.ranked.md` R10 and R11 · `lanes/cold.md` R10 and R11

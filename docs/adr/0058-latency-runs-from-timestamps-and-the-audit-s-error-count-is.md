# 0058. Latency runs from timestamps, and the audit's error count is a field

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (order to build the findings of the architecture challenge, 2026-12-26), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

**Latency.** `tools/fire_review.py` printed a median of 28.8 hours from `event_date` to `discovered_at`. No entry has a time in `event_date`, so the tool counted from midnight. With one fire at 03:55 UTC a finding of the day before is a day plus 4.8 hours. The figure says "published the day after" and nothing finer. The platform review of 2026-12-25 used it to tell the operator that a second daily fire would cut the latency. A measure that sees only days cannot show a gain in hours.

**Errors.** Eight weekly audits found a factual error in 32 of 434 entries by a count by hand. The number stood in the prose of each report. No field held it and no tool summed it.

## Decision

Latency runs from the `datePublished` timestamp of the newest CVE record of an entry to `discovered_at`. An entry without such a timestamp stays out of the median, and the tool counts these by reason. The review makes at most 150 calls to the public CVE API and stops after three failures in a row. No proposal about the cadence cites the figure in day precision.

An audit's run record holds `truth_entries_read` and `truth_entries_factual_error`, written by `run_record.py fill` from the truth pass files. A row may carry `final_verdict`, which wins over `verdict` when the audit declined or downgraded a finding. `run_summary.py --error-rate-since` prints the rate per audit and over the period.

## Consequences

The first true figure is 12.8 hours, the median over 26 critical and high entries since 2026-11-27. One week holds about seven such entries, too few for a trend, so four weeks are read. The old audits give 33 of 435 (7.6%) from their files. The one entry more than by hand was read by its audit outside the window. No old record was changed.

Limits: incidents and campaigns have no CVE record. A vendor may publish hours before the record, so the value can be too low. The error rate covers the entries an audit read, which are not a random sample.

## Alternatives rejected

- Keep the old median and read its trend: a value that moves in steps of 24 hours has none.
- Take the timestamps from the cache of the vulnerability layer: the cache is not committed, and its record cuts the timestamp to a day.
- Correct the count in the reports by hand each week: that is the state this record ends.

## Reopen when

Most new critical and high entries of an audit window stay out of the median, so that it speaks for a minority. Or a cadence decision depends on incidents, which this measure does not see.

## Links

Supersedes nothing · corrects the basis of the latency figures in [0028](0028-a-drop-names-its-precondition.md), whose decision does not rest on them · [0023](0023-a-retrospective-per-fire.md) · [0035](0035-work-is-due-by-elapsed-time.md) · CHANGELOG 4.163 · `cve_latency` in `tools/fire_review.py` · `tools/run_record.py` · `tools/run_summary.py` · `docs/audits/2026-12-26-architecture-challenge.md` F6 · `work/platform-review-2026-12-26/impl/T5.md` items 2 and 3

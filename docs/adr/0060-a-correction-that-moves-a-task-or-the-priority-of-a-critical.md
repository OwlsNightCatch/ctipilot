# 0060. A correction that moves a task or the priority of a critical or high entry returns to the brief

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (answers in the question dialog, 2026-12-26 17:28Z and 18:30Z), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

Since the operator's directive of 2026-08-28 a correction never returns an entry to the brief, because a correction is no news about the story ([0016](0016-one-entry-per-finding.md)). [0042](0042-an-update-returns-to-the-feed-only-with-a-change-line.md) kept that and gave the change line to updates alone.

Some corrections change what a team has to do. Of 73 reader-facing corrections since 2026-10-26, 22 moved a task or the priority, 17 of them on critical or high entries. A team that already worked such an entry acted on the wrong task, and learned of it only from a closed list under the feed. No case is on record in which that harmed a reader. The operator was asked and allowed the return on 2026-12-26, for critical and high entries only.

The question had named the 73 corrections as those since October. A replay on the entries as they stood before and after each record then showed the longer window: of 266 reader-facing corrections since 2026-10-01 the rule would have returned 80, and 59 of the 80 fell on two days on which old entries were reviewed (28 on 10-11, 31 on 10-21). The operator got the corrected number and set a limit on the age of the entry.

## Decision

A `correction` returns its entry to the brief when all of this holds: it is not `internal`, the priority is critical or high before or after the record, the entry's `discovered_at` lies at most 30 days before the record's `at`, and it changed `actions`, `immediate_action` or the priority, in either direction. The record then carries the same `change: {kind, line}` block as an update, and the line is required. Outside this case a correction carries no change line, and the entry tool and the gate refuse one. So an older entry is corrected as before. The 30 days are one constant, `CORRECTION_RETURN_DAYS` in `tools/entry_record.py`, which the gate reads too. The feed and the entry page say that it is a correction, so that the reader sees that the earlier task or priority was wrong and not that the threat developed.

`updated_at` does not move. It keeps its meaning, the last development of the finding. The site takes the return from the record itself. The rule holds for records written from v4.163 on, and no older correction is asked for a line.

At any age, such a correction is never marked `internal`, unless only the wording of the task changed. Otherwise no reader would learn of it. This is the composer's duty, because the gate FAILs an `internal` record only when it makes one of the four moves of 0042.

## Consequences

A team that worked an entry hears that its task was wrong. With the limit the rule would have returned 9 entries since 2026-10-01, at most 5 on one day, and 2 of the 17 since 2026-10-26. So the limit keeps out most of the cases that led to the question, and not only the review days: the other 15 entries were between 30 and 217 days old. A team that worked a wrong task of an older entry learns of the correction only from the entry page, the closed list and the feeds. `improvement` records stay quiet. The entry's activity moment follows the return, so the feeds and the coverage index see it. A consumer that watches only `updated_at` does not.

## Alternatives rejected

- Every correction returns: 51 of the 73 moved neither a task nor the priority.
- No limit on the age: 80 returns since 2026-10-01, 59 of them on two review days, some for entries from May to August. Re-rated old entries would fill the brief of such a day and hide its news.
- Notable and routine entries too: excluded by the operator's answer. Five of the 22 were such entries.
- Move `updated_at` for these corrections: it is the date of the last development, and a consumer would take the correction for one.
- Write the correction as an `update`: the reader would believe that something happened in the world.
- Leave it to the composer to mark a changed task `internal`: three internal corrections since October changed the priority of a critical or high entry, and no record told the reader.
- Leave the line optional: whether a reader hears of the error would be a matter of judgement each time.

## Reopen when

An audit finds that more than a third of the returned corrections change nothing for a team that already worked the entry, or that corrections are written so that they miss the condition. Or a reader acted on a wrong task of an entry older than 30 days. A limit of 60 days would have returned 15 entries since 2026-10-01, one of 90 days 20.

## Links

Amends [0042](0042-an-update-returns-to-the-feed-only-with-a-change-line.md) and the sentence of [0016](0016-one-entry-per-finding.md) that only an update returns an entry · CHANGELOG 4.2, 4.159, 4.163 · `docs/pipeline.md` "The change line" · `tools/entry_record.py` · `tools/check_run.py` · `docs/audits/2026-12-26-architecture-challenge.md` F4 and question Q3 · `work/platform-review-2026-12-26/contracts.md` C3 and C3a · `work/platform-review-2026-12-26/impl/T4b.md` section 3 and `impl/T4c.md` section 1 (the replays)

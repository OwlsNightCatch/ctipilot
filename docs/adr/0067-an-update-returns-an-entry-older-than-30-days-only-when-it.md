# 0067. An update returns an entry older than 30 days only when it is newly exploited, raised or its fix is withdrawn

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decision D6 of 2026-12-27), platform review session of 2026-12-27 (design)

## Context

[0042](0042-an-update-returns-to-the-feed-only-with-a-change-line.md) lets an update return its entry to the feed with a change line, at any age. [0060](0060-a-correction-that-moves-a-task-or-the-priority-of-a-critical.md) gave corrections a limit of 30 days. The operator wrote on 2026-12-27: "I would suggest that corrections and updates are only added to the live feed if they are relevant. If something critically changes or if there is an impact on the defender. Otherwise add the updates for documentation purposes. The last 30 days seem like a good rule to me."

In the 60 days to 2026-12-27, 236 updates returned an entry, 51 of them one older than 30 days. A plain cut at 30 days would have hidden two flaws that were newly exploited on 2026-12-26 (Forminator, 128 days old, and Elementor Pro, 119 days). The operator's sentence names a critical change as a reason to return. The exceptions below are the build session's reading of it, and the operator may overrule them.

## Decision

The age runs from `discovered_at` to the record's `at`, as in 0060, and 30 days are included. On an entry at most that old an `update` returns as 0042 says. On an older one it returns in three cases only: a CVE is newly exploited, the priority was raised, or a fix the entry named was withdrawn or reissued. The first two require the change line. The third has a change kind of its own, `withdrawn`, which the composer declares and the verifier checks. Any other change line is refused, and the update is written quietly: it shows on the entry, in the closed list under the feed and on `/changes/`. One exception: a record that adds an advisory made by a rule of the organization ([0049](0049-a-rule-of-the-organization-admits-an-advisory-as-a-verified.md)) keeps its `action` line at any age. The rule judges records from v4.165 on.

## Consequences

Of the 51 returns on older entries 19 would return: 18 newly exploited flaws, seven of them also raised, and one reissued fix (Cisco Secure Email Gateway, 2026-11-04). Both flaws of 2026-12-26 are among them. The 185 returns on younger entries are not touched. Of the 32 that become quiet, six carried a new task or a first fix. The one a team would have wanted is ScreenConnect of 2026-11-17: the flaw was used against service providers, and the entry already called it exploited. The tool sees that a fix's data moved and not why, so `withdrawn` rests on the composer's honesty: 12 of the 51 have a diff that would allow it, and one deserves it.

## Alternatives rejected

- A cut at 30 days without exceptions: it hides newly exploited flaws.
- The kind `fix` on older entries: it lets in every first fix and every newer version.
- The age from the last return instead of `discovered_at`: a long story would never age, and 0060 measures it the other way.
- Applying the rule to records already written: most carry no change line, and the kind the site reads from their text would hide ten cases that should return.

## Reopen when

An audit finds a quiet update on an older entry that a team needed at once (ScreenConnect is the pattern), or `withdrawn` stands on a record whose source names only a newer version.

## Links

Amends [0042](0042-an-update-returns-to-the-feed-only-with-a-change-line.md) (its moves get an age) · uses the age of [0060](0060-a-correction-that-moves-a-task-or-the-priority-of-a-critical.md), which stays · CHANGELOG 4.165 · `docs/pipeline.md` "The change line" · `UPDATE_RETURN_DAYS` and `returning_moves` in `tools/entry_record.py` · `work/platform-review-2026-12-27/lanes/w2-design.md` section B

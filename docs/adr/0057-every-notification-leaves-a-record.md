# 0057. Every notification leaves a record

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (order to build the findings of the architecture challenge, 2026-12-26), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

[0014](0014-notify-only-for-critical-and-broken.md) says when a run notifies. It does not say how anybody knows that it did. The intel prompt never told the agent to send the message, only `CLAUDE.md` held the policy. No run record or retrospective names a sent or withheld message, for 32 critical findings since 2026-09-01. Whether they were sent is unknown. `docs/pipeline.md` and the prompt spoke of notification hooks, and the repository holds none. No case is on record in which a missing message delayed anybody.

## Decision

The two cases of 0014 stay the only ones. After its final poll `publish_run.py live` prints the text for each critical finding this run published or raised to critical, and writes each into the run record under `publish_notifications` as `owed`. The agent sends the texts and records the outcome with `publish_run.py <run-id> notified`: `sent`, `withheld` or `failed`, the last two with a reason. A message about a broken pipeline is recorded the same way with `pipeline` as its id. Each such message keeps its own row. An item in a per-entry feed carries its priority as a category. The sentences about hooks say what exists: feeds and data files that a consumer polls.

## Consequences

The operator can check the channel and an audit can count it. A fire that forgets to send leaves a visible `owed`, and the gate over the whole store (`check_run.py --all`, which each audit runs) warns when a row is still `owed` a day later. Over 150 run records since September the tool would have printed 38 texts in 25 runs, 32 new and 6 raised, and nothing in the other 125. `sent` means that the agent called the channel, not that a person read the message. The texts come with the final poll, so a slow merge delays them by up to about 18 minutes. When the publish chain itself is dead, the record of that message may never reach `main`. After a failed push, a new `--sent pipeline` message is taken for the retry of the first and gets no row of its own. The run record gets one more key that is written after publication, beside the publish keys.

## Alternatives rejected

- Leave the rule in `CLAUDE.md` alone: 32 critical findings left no trace either way.
- Three outcomes without `owed`: a fire that forgets would leave the same silence as before.
- The priority in the feed title: readers that match on titles could break, and a changed priority would show an old item as new.
- Messages for `high` entries: excluded by the operator in 0014, and nothing new speaks for them.
- A webhook from each instance to its on-call channel: a secret and a new point of failure, and no instance exists yet.

## Reopen when

A critical finding stands in a run record as `failed`, or as `sent` while the operator received nothing. Or the first instance asks for a channel of its own.

## Links

Amends [0014](0014-notify-only-for-critical-and-broken.md) (it adds the record, the two cases stay) · CHANGELOG 4.163 · `cmd_live` and `cmd_notified` in `tools/publish_run.py` · `docs/pipeline.md` "Run records" · `CLAUDE.md` "Operator notification policy" · `docs/audits/2026-12-26-architecture-challenge.md` F4 · `work/platform-review-2026-12-26/impl/T5.md` item 1

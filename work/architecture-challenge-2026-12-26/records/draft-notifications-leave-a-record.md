# NNNN. Every notification leaves a record

- **Status:** proposed
- **Date:** 2026-12-26
- **Deciders:** operator (pending), architecture challenge 2026-12-26

## Context

[0014](0014-notify-only-for-critical-and-broken.md) says when a run notifies. It does not say how anybody knows that it did. All of the following is from lane G, section 6.

- `prompts/cti-run.md` never tells the agent to send the message. Only `CLAUDE.md` holds the policy.
- No run record or retrospective names a sent or withheld message, for 32 critical findings since 2026-09-01. Whether the messages were sent is unknown, not disproved.
- `docs/pipeline.md:385` and `prompts/cti-run.md:607` say that notification hooks fire and page on-call. The repository holds no such hook.
- Feed items carry no priority, so a reader cannot filter `feed-signal.xml` for critical findings.

No case is on record in which a missing message delayed anybody (cold review, R7).

**Open questions to the operator, not decided here.** (1) May a correction that moves a task or the priority of a critical or high entry carry a change line and return to the brief? 22 of 73 corrections since 10-26 made such a move, 17 of them on critical or high entries (cold review, R7). It would reverse the directive of 2026-08-28. (2) May an organization's own instance send critical findings to its on-call channel through a webhook? It costs a secret and a new point of failure for each instance.

## Decision

The two cases of 0014 stay the only ones. After its poll, `publish_run.py live` prints the notification text for each new critical finding, also when the poll ends as `main-only`. The agent sends it, and the run record stores the entry id with `sent`, `withheld` or `failed`. A notification about a broken pipeline is recorded the same way. Each feed item carries its priority as a category. The two sentences about hooks say what exists: data files and feeds that a consumer can poll, and no hook in the repository.

## Consequences

The operator can check the channel, and an audit can count it. The agent no longer has to remember a rule from `CLAUDE.md`. `sent` means that the agent called the channel, not that a person read the message. The record gets one more key that is written after publication, beside the publish keys. When the publish chain itself is dead, the record of that message may never reach `main`. No responder is reached who does not poll a feed.

## Alternatives rejected

- Leave the rule in `CLAUDE.md` alone: 32 critical findings left no trace either way.
- The priority in the feed title: readers that match on titles could break (lane G, P2). A category gives the same filter.
- Messages for `high` entries: excluded by the operator in 0014, and nothing new speaks for them.

## Reopen when

A critical finding stands in a run record as `failed`, or as `sent` while the operator received nothing. Or the operator answers one of the two open questions with yes.

## Links

Amends [0014](0014-notify-only-for-critical-and-broken.md) · [0042](0042-an-update-returns-to-the-feed-only-with-a-change-line.md) · `cmd_live` in `tools/publish_run.py` · `CLAUDE.md` "Operator notification policy" · `work/architecture-challenge-2026-12-26/findings.ranked.md` R7 · `lanes/cold.md` R7

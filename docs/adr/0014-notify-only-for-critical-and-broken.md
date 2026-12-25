# 0014. Push notifications only for critical vulnerabilities and a broken pipeline

- **Status:** accepted
- **Date:** 2026-08-24
- **Deciders:** operator

## Context

Notifications reach the operator's phone and inbox. The operator gave this as a standing order during the audit of 2026-08-24. What prompted it is not on record. The README states the principle behind it: a false alarm trains readers to ignore the channel.

## Decision

A run notifies for two things only: a vulnerability of the `priority: critical` class, and a problem that stops ctipilot.ch from working. No summaries, audit findings, coverage notes, warnings or "all clear". A quiet run ends silently, and doubt means no notification.

## Consequences

Every message deserves attention. Everything else must be visible elsewhere: in the run record, the audit report or the operations page. A slow problem such as a missed fire stays silent. No fire ran on 2026-12-08 and 12-09, and no alarm was raised.

## Alternatives rejected

- A summary after each run: excluded by the directive.
- Notifications for `high` entries: excluded by the directive. No volume figure is on record.

## Reopen when

Proposed at backfill: when an outage or a critical finding reached the operator late because nothing notified.

## Links

CHANGELOG 3.33 · `CLAUDE.md` "Operator notification policy" · [0027](0027-exploited-edge-flaws-are-critical.md)

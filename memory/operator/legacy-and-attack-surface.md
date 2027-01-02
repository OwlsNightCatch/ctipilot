---
name: legacy-and-attack-surface
description: Open before a report, retro suggestion or review proposes repairs of the old entries or names for the shipped attack surface
type: project
---

# Settled: old entries stay labelled, the shipped attack surface stays empty

## Order

- 2026-12-04: the entries of the first months that nobody re-verified keep their label only, and no repair wave runs.
- The watchlist stayed empty (2026-12-04). The attack surface that replaced it (2026-12-27) stays empty in the shipped profile.
- Why: the operator chose no extra token spend on the old half of the store, and the shipped profile must name no real organization's systems.

## How to apply

- Do not propose repair waves or a fill of the attack surface again, in an audit report, a retro suggestion or a review session.
- A missing legacy repair or an empty attack surface is not a finding. Reopen only when the operator raises it.

## Recorded elsewhere

- [0026](../../docs/adr/0026-legacy-entries-stay-labelled.md): the label, the export flag and the reasons.
- [0030](../../docs/adr/0030-attack-surface-from-configuration-only.md) and [0075](../../docs/adr/0075-the-attack-surface-replaces-the-watchlist.md): only the organization fills the attack surface, it ships empty, and it replaced the watchlist.
- [0037](../../docs/adr/0037-the-audit-skips-settled-claims.md): the queue of high and critical July to September entries that audits do read is another queue. This order does not cover it.

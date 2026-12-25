# 0007. No TLP gate and no public or private switch

- **Status:** accepted
- **Date:** 2026-07-05
- **Deciders:** operator

## Context

v2.66 added a drop folder for closed reports. Content marked above TLP:CLEAR was kept out of a public deployment by a filter and a `deployment.visibility` switch. Three days later the operator removed both.

## Decision

Everything the agents can read may become an entry, whatever its marking, including every file under `intel/`. A TLP key is ignored. Closed sources are cited by title and provider, never with an invented URL, and each citation must trace to a file the verifier can read. The control is what the operator puts into the repository.

## Consequences

One simple rule, and no agent judges a marking. The full responsibility for closed material sits with the person who drops it. A public instance must not receive restricted files at all, because nothing downstream would hold them back.

## Alternatives rejected

- A gate that filters by marking (v2.66): removed by operator directive. The changelog states the new rule but no measured problem with the old one, so the deeper reason is not on record.
- A visibility switch per deployment: removed with the gate, for the same directive.

## Reopen when

Not on record. Proposed at backfill: when a deployment mixes public output with an automated feed of restricted reports.

## Links

CHANGELOG 2.66, 3.7 · `intel/README.md` · `docs/private-deployment.md`

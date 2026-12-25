# 0006. The brief is rendered from entries and is never a file

- **Status:** accepted
- **Date:** 2026-07-03
- **Deciders:** operator

## Context

Until v2 each day produced one long Markdown brief. A disclosure at 09:00 waited for the next morning's fire. A single daily file also gives a machine nothing to work with: no priority, no CVE, no timestamp per finding.

## Decision

The unit is the finding. Each verified finding is one file under `entries/` with complete metadata, each fire writes one run record under `runs/`, and the site renders the brief over a time window the reader chooses (24 hours by default). The cadence belongs to the operator, and the window always comes from the gap to the last run.

## Consequences

More fires a day lower latency and add no duplicates. Feeds, notifications, entity pages and exports read the same files. There is no single document to send or print, and the site build is part of the product.

## Alternatives rejected

- Several brief files a day: the reader would have to merge them, and duplicates would be likely.
- Keep the daily file and add a machine-readable copy: two sources of truth. This reason is inferred, the changelog names none.

## Reopen when

Not on record. Proposed at backfill: when readers need a fixed, signed-off document per day.

## Links

CHANGELOG 3.0, 3.1 · `docs/pipeline.md` "Why this model exists" and "Rendering" · [0016](0016-one-entry-per-finding.md)

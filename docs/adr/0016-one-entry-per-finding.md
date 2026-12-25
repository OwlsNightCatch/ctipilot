# 0016. A finding has one entry for life, changed through its changelog

- **Status:** accepted
- **Date:** 2026-08-28
- **Deciders:** operator

## Context

In v3 entries were immutable, and each development was a second entry that pointed back. After three months there were 180 update entries for 114 originals. A reader had to hop between files, an agent that read the original saw a stale state, and an update looked like unrelated news. The first version of the new model then leaked internal notes to readers and lifted a 16-day-old entry to the top for a metadata fix.

## Decision

A finding has one entry. Later facts change it in place, and each change adds one dated record to `updates[]`: update, correction or improvement. A change that a reader should know about also gets a dated section. A metadata fix is marked internal and is never shown. Only an update moves the entry back to the top of the live brief. The id, the discovery time, the originating run and the records themselves never change. Everything else may be corrected where it stands, if the record declares it. The gate fails a silent edit.

## Consequences

The entry always shows the current state, with a history that can be checked. Duplicates can be folded into the survivor, and the old address redirects. Updates are harder to write than new entries, because old text must stay true. In September six entries still said what their own update disproved.

## Alternatives rejected

- Immutable entries plus update entries (v3): the three problems above.
- Freeze older sections and only append (v4.0 to v4.2): a wrong earlier sentence stayed in place.
- Let corrections lift the entry too (v4.0): a correction is no news about the story.

## Reopen when

Not on record. The lifecycle is a hard invariant, so only the operator reopens it.

## Links

CHANGELOG 4.0, 4.2, 4.3, 4.19 · `docs/pipeline.md` "Entry lifecycle" · `tools/entry_record.py` · `tools/fold_entries.py`

# 0031. The threat map ranks and explains, and never admits or excludes an item

- **Status:** superseded by 0034
- **Date:** 2026-12-25
- **Deciders:** operator (request), session_01L6RbRT2QeEauGKTr7kDpoJ (design)

## Context

The operator asked for a landscape that agents keep current and use for relevance. The review tested a map built from the store on four past dates. It was stable, but a poor predictor of actors: of 77 entries that named an actor in the following two weeks, 56 named none from the top 15. Most vulnerabilities match some row, so a match says little by itself.

## Decision

A tool derives the map from the entry store on demand. Each fire reads a short digest. A match is an argument that a composer may cite, and the item must still pass PD-11 on its own facts. The map changes no priority, and a drop reason may not name it. Only the weekly audit writes state: a snapshot and a few cited, expiring pins. **Exit rule:** if after four audits neither the share of hits outside the map nor the yield of the headline watch has improved, the audit proposes to take the digest out.

## Consequences

Relevance can be explained, and the headline watch looks at more names (28 instead of 13 over six fires in the replay). No gain in recall has been shown. The map describes this store's coverage and what victims publish, not the world.

## Alternatives rejected

- Filter by the map: it would have hidden 56 of the 77 entries.
- Admit on a match: the first prompt wording allowed it, and the cold review stopped it, because the rows are broad.
- Weight by region and sector: it did not improve the match (19 of 77 instead of 21).
- Commit the map with every fire: 58 KB in each diff for something a rebuild makes in 0.3 seconds.

## Reopen when

The exit rule fires. Baseline: 180 headlines, 5 findings, 1 entry record over 17 fires, and 71% of actor hits outside the map in the 28 days to 2026-12-25.

## Links

CHANGELOG 4.157 · `tools/threat_map.py` and `site/threat_map_model.py` at that version · `prompts/quality-audit.md` Phase 3 item 17 · `work/platform-review-2026-12-25/lanes/L10.md` · `.claude/memory/operator-directive-2026-12-25-threat-model.md`

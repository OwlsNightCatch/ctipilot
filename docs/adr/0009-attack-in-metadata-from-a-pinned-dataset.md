# 0009. ATT&CK lives in metadata, from a pinned dataset

- **Status:** accepted
- **Date:** 2026-07-09
- **Deciders:** operator

## Context

None of 888 entries carried a technique list. The ids stood in prose, where readers skipped them and machines could not use them. No ATT&CK release was fixed either, although v19 had renamed and split tactics.

## Decision

`techniques[]` is the complete mapping of what the sources support, with active ids from `attack/enterprise-attack.json`. The prose describes the behaviour and reads complete without an id. Profiles, the matrix and the exports are derived from this field. Only `tools/attack_data.py` writes the dataset, and nobody hardcodes a tactic table. A threat, incident or vulnerability entry must map something. The one exception (2026-12-06) is a routine incident on the constituency whose sources state no behaviour at all.

## Consequences

Actors and flaws can be compared by technique, and a revoked id fails the gate. When ATT&CK changes, the pin moves and old entries still resolve. Composers must find a supported mapping or a real reason to have none.

## Alternatives rejected

- Weave ids into the prose (v3.13, the same day): it cluttered the text and left the metadata empty.
- Allow an empty mapping with a warning: warnings pile up silently, so v3.18 made it a failure.
- Drop a constituency incident that maps nothing: on 2026-12-03 a schema rule had decided to drop a Swiss wastewater plant's intrusion. An invented access vector would have been worse.

## Reopen when

Proposed at backfill: when more than one floor entry a week ships without a mapping, or when MITRE changes the id scheme.

## Links

CHANGELOG 3.17, 3.18, 4.79, 4.80 · `attack/README.md` · `.claude/memory/attack-layer.md` · `.claude/memory/decision-2026-12-06-constituency-incident-floor.md`

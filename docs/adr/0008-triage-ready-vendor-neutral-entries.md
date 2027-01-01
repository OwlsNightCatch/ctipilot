# 0008. Entries serve responders and triage agents, in vendor-neutral terms

- **Status:** accepted, amended by 0083
- **Date:** 2026-07-09
- **Deciders:** operator

## Context

The operator wanted intelligence that an automated alert-triage agent can use directly, not only a person. An audit of 14 entries showed that the useful behaviour stood only in prose. An agent could look up a CVE or an actor, but not a technique, a product or a behaviour, which is what an alert carries.

## Decision

Every entry has two readers of equal rank: a Tier 2/3 responder and a triage agent. Attacker activity is written as observable behaviour, telemetry class first, with platform artifacts as examples and never as rule code. Metadata carries techniques and official product names. The entry closes with the labelled lines its sources support: Exposure, Detection, Triage and Defender takeaway. A line without support is left out, never invented.

## Consequences

The same text works for any SIEM or EDR and for a machine that reads field by field. Composition is stricter, and each labelled line is one more place that can say more than its source. The Triage line is hard to keep: its share fell from 35 to 41% of entries (August to November) to 12% in December 2026, and v4.157 tightened the rule.

## Alternatives rejected

- Ready-made detection rules: they bind the entry to a product, age quickly and break [0001](0001-no-iocs.md).
- A separate machine version of each entry: not discussed on record.

## Reopen when

Proposed at backfill: when a triage agent in production reports which fields it uses or misses.

## Links

CHANGELOG 3.13, 4.130, 4.157 · `prompts/cti-run.md` Phase 4 "Triage-ready behavioral description" · `.claude/memory/triage-ready-entries.md` · [0009](0009-attack-in-metadata-from-a-pinned-dataset.md)

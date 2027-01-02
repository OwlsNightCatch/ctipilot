---
name: constituency-incident-floor
description: Open before changing the empty techniques[] gate (_constituency_incident, incident-floor) or the incident floor of the intel prompt
type: project
area: pipeline
---

# Constituency incidents with no stated behavior stay at the floor

## Rules

- **Add no frontmatter flag for the floor.** Why: `regions` and `sectors` already carry the constituency (2026-12-06).
- **Add no carve-out for private Swiss companies.** Why: a company such as Roche, or a private clinic, stays a scope call (2026-12-06).

## Facts

- The `incident-floor` warning starts above 120 words of prose before the labelled lines. Measured for that bound on 2026-12-06: floor entries had 84 to 101 words, and the Infomaniak entry that the verifier called too long had 129.

## Recorded elsewhere

- [check_run.py](../tools/check_run.py) `_constituency_incident`: which entry may ship with an empty `techniques[]`. It stays strict without a readable profile, and every other behavior kind still FAILs.
- [cti-run.md](../prompts/cti-run.md), "The incident floor": keep such an incident, map what the sources state. An outage without an attacker has its own rule there.
- [cti-verification.md](../agents/cti-verification.md), check 6: a clearly described behavior with no id is F11.
- [0009](../docs/adr/0009-attack-in-metadata-from-a-pinned-dataset.md): why a schema rule must not drop such an incident.
- [0065](../docs/adr/0065-an-outage-without-an-attacker-has-a-kind-of-its-own.md): the kind `outage`.

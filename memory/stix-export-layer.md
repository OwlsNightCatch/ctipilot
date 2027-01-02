---
name: stix-export-layer
description: Open before changing what the STIX or MISP exports say or how their ids are made, or when a pinned uuid vector test fails
type: project
area: site
---

# STIX export layer

## Rules

- **Do not change the pinned uuid5 vectors in `site/test_build.py` without the operator's sign-off.** Why: the ids are the contract with consumers, and a changed namespace or seed mints every object id again.
- **When the form of the exported text changes, raise `TEXT_FORMAT_AT` in `site/stix_model.py` in the same commit,** to a time later than the newest changelog record and not after the publish. Why: such a change leaves no changelog record, and a consumer reads an object again only when `modified` moves. MISP events with tasks use the same value.

## Facts

- PyPI is blocked in the sandbox, so `stix2-validator` is not installed there: validation in the sandbox is the manual lint pattern.

## Recorded elsewhere

- [site/README.md](../site/README.md): the bundles, the id namespace, the collapsed relation types, the audit label and the optional validator.
- [site/stix_model.py](../site/stix_model.py): the module that compiles the bundles.

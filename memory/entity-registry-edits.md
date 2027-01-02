---
name: entity-registry-edits
description: Open before changing entities/registry.yaml by hand or by script, fixing a mistyped key, or adding a key to product records
type: feedback
area: pipeline
---

# Editing the entity registry

## Rules

- **Give a mistyped key a tombstone that points at a new, correctly typed record.** Why: no key is ever deleted.
- **Teach `tools/sync_products.py` a new key of a product record before you write it.** Why: the tool writes only the keys it knows, so the next sync drops the new one.
- **Never re-dump `entities/registry.yaml` whole.** Why: a full re-dump reflows every record (on 2026-08-29 it took 1692 records from 392 KB to 409 KB). `tools/sync_products.py` owns a marked block at the end of the file and rewrites only that block.

## Recorded elsewhere

- [docs/pipeline.md](../docs/pipeline.md): § Entity registry, with tombstones, aliases and product entities.

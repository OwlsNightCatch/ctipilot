---
name: legacy-corpus
description: Open when linking an entry to one from the old brief migration, or when looking for duplicates among the old entries
type: project
---

# Working next to the migrated entries

## How to apply

- When you link a verified entry and a migrated one with `references[]`, put the reference on the verified side. The link is a record on the entry it lands on, and a record pulls a legacy entry under every current gate (rating, ATT&CK, reader text, evidence binding). Touching the legacy side means re-verifying it whole.
- Do not take the duplicate scan over CVE-sharing pairs as complete. Actor and incident twins with no shared CVE escape it (seen 2026-10-11).
- Do not count an evidence item with the publisher `ctipilot v2 brief (migrated)` as evidence. It is the pipeline quoting itself.

## Recorded elsewhere

- [0026](../../docs/adr/0026-legacy-entries-stay-labelled.md): what the label on the old entries means and why they stay.
- [prompts/quality-audit.md](../../prompts/quality-audit.md): duplicate consolidation.

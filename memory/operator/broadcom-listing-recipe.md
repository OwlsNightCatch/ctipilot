---
name: broadcom-listing-recipe
description: Open before changing or removing the broadcom recipe of tools/fetch_source.py, or when its request is denied or returns nothing
type: project
---

# The Broadcom listing recipe is allowed

## Order

2027-01-02, on the recipe `python3 tools/fetch_source.py broadcom`, which sends a read-only POST to the listing API of Broadcom's support portal: "This is allowed when it works and is normal fetching and something useful returns."

The question came up because a permission check had denied a session that POST on 2026-12-03, a note of that morning said not to retry it, and the recipe was committed under two hours later (commit 1f951beb7) with no allowance on record.

## How to apply

- The recipe and its probe stay as they are. It reads the public advisory listing and nothing else.
- The allowance has three conditions. When the request stops working, when a permission check denies it, or when it returns nothing useful, do not work around it and add no other endpoint of that portal. Probe the vendor through EUVD instead (`python3 tools/fetch_source.py enisa-euvd vendor …`, which carries each VMSA link within hours) and tell the operator.

## Recorded elsewhere

- [sources/sources.json](../../sources/sources.json): the record `broadcom-vmware-security-advisories` and its probe.

---
name: Constituency incidents with no stated behavior stay at the floor
description: Why v4.79 lets a routine home-region public-sector incident ship with an empty techniques[], and the bounds that keep it from becoming a loophole
type: project
---

Platform review, 2026-12-06 (v4.79, v4.80). Keep this when editing the empty-mapping gate (`tools/check_run.py` `_constituency_incident`, `incident-floor`) or the incident floor in `prompts/cti-run.md`.

**Why.** The incident floor always said "routine and two sentences, or dropped". The empty-techniques FAIL plus the ban on invented vectors turned it into "dropped" whenever nothing maps. On 2026-12-03 a Swiss wastewater plant's months-long office-network intrusion (found through a cantonal police warning traced to a file seized in Germany, control system and backups intact, vector unknown) was dropped for that reason only. A comparable communal wastewater case (ARA Lyss-Limpachtal, 2026-10-28) shipped because its leak mapped to extortion. A confirmed constituency incident is the signal CLAUDE.md calls negligent to miss, so a schema rule must not decide it.

**Bounds, all mechanical or verifier-checked.**
- Only `kind: incident`, `priority: routine`, home region in `regions` and the profile sector (or an additional sector) in `sectors`. Without a readable profile the rule stays strict.
- More than 120 words of prose before the labelled lines WARNs (`incident-floor`). Floor entries measured 84 to 101 words, the Infomaniak entry the verifier called too long 129.
- The verifier (check 6) files F11 when a cited page states encryption, extortion, denial of service or an access path the entry left unmapped.
- An outage without an attacker is not a floor incident. It has its own kind, `outage`, with an empty mapping (`docs/adr/` 0065).
- Threat and vulnerability entries, out-of-constituency incidents and constituency incidents above routine still FAIL on an empty mapping.

**Not done, on purpose.** No new frontmatter flag (regions and sectors already carry the constituency), no carve-out for private Swiss companies (Roche, private clinics stay a scope call), no version gate (the change only loosens a FAIL, and no earlier entry is empty).

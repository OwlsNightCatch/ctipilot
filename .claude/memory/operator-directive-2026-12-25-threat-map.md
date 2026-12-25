---
name: Operator directive 2026-12-25, organization threat map
description: The operator asked for a continuously improving threat map per organization, fed by the store, with the attack surface given only by the organization's own configuration and never by scanning
type: project
---

On 2026-12-25 the operator asked, alongside the platform review, for continuous threat mapping: the agents keep a threat landscape for the organization current from incidents, actor activity and vulnerabilities, the loop improves over time, and the fires use it for relevant intel.

**Hard limit from the operator:** never scan, probe or enumerate an organization to map its external attack surface. The organization provides it itself by configuration.

**Shipped in v4.157:** `tools/threat_map.py`, `site/threat_map_model.py`, `site/product_classes.yaml`, the `/threat-map/` page, the `attack_surface` and `scope_exclusions` blocks in `config/org-profile.yaml` (both empty in the demo profile), audit Phase 3 items 17 and 18.

**Why:** relevance should follow what presses on this organization, and the operator wants the map to learn from past incidents.

**How to apply:**
- The map ranks and explains. It never excludes, demotes or by itself admits an item (my reading of the review's evidence: 73% of actor-bearing entries named none of the top 15, so an excluding map would blind the pipeline).
- This reopened the mechanism side of the 2026-12-04 "watchlist stays empty" decision. Values in the shipped demo profile still stay empty, and filling them is the operator's call.
- The audit applies the exit rule: if neither the off-map share nor the headline-watch yield improves after four audits, it proposes taking the digest out of the prompts.

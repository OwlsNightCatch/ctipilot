---
schema: 1
kind: incident
title: "ZeroTier: intruder could have accessed hosted controller keys; vendor tells users to recreate networks"
headline: "ZeroTier breach: create new networks, move all devices and re-enrol MFA"
summary: >
  ZeroTier says an intruder in its systems could have accessed the keys of ZeroTier-hosted network controllers.
  Create new networks, move every device and re-enrol MFA.
discovered_at: "2026-12-26T04:31:00Z"
updated_at: null
event_date: "2026-12-21"
run_id: 2026-12-26T0355Z-intel
priority: high
immediate_action: null
tags: [data-breach, cloud, identity]
regions: [global]
sectors: [public-sector, technology]
entities: ["incident:zerotier-unauthorized-access-2026-12", "product:zerotier"]
techniques: [T1213]
affected_products: ["ZeroTier"]
cves: []
sources:
  - url: "https://status.zerotier.com/api/posts/PEAUZTB"
    publisher: "ZeroTier (status notice)"
    date: "2026-12-25"
    role: primary
  - url: "https://cyberinsider.com/zerotier-data-breach-network-security/"
    publisher: "CyberInsider"
    date: "2026-12-25"
    role: corroborating
closed_sources: []
evidence:
  - quote: "we determined that the threat actor could have accessed ZeroTier-hosted controller keys."
    publisher: "ZeroTier"
    source_url: "https://status.zerotier.com/api/posts/PEAUZTB"
  - quote: "We cannot confirm if these keys were accessed and we have no evidence of this occurring."
    publisher: "ZeroTier"
    source_url: "https://status.zerotier.com/api/posts/PEAUZTB"
verification: single-source-victim
sourcing_note: >
  Only ZeroTier's own account.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Create new ZeroTier networks, move every device to them and stop using the old networks, which sit on the hosted controller keys that may have been accessed."
  - "Remove the ZeroTier MFA setup and enrol again, and check every network for unknown devices, administrators or settings."
updates: []
migrated_from: null
---

ZeroTier says it detected unauthorised access to its systems on 21 December, with a preliminary window of 18 to 22 December that covered its internal network, databases, limited billing data and potentially code repositories ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The actor could have accessed ZeroTier-hosted controller keys, with which an adversary could change a customer's network configuration, including adding unauthorised devices; ZeroTier cannot confirm the keys were accessed and has no evidence of it ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). It says it rotated its own credentials and keys and that traffic in ZeroTier networks stays end-to-end encrypted ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

**Exposure:** networks on ZeroTier-hosted controllers; CyberInsider names the legacy and new Central dashboards, the Controller Pool and Identity Management as affected services ([CyberInsider, 2026-12-25](https://cyberinsider.com/zerotier-data-breach-network-security/)). New networks created after the notice use new keys and are unaffected ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The notice does not address self-hosted controllers.

**Detection:** devices or administrators in ZeroTier Central that nobody on the team added, and network settings nobody on the team changed ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

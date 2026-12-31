---
schema: 1
kind: incident
title: "ZeroTier: intruder could have accessed hosted controller keys; vendor tells users to recreate networks"
headline: "ZeroTier breach: replace every network on ZeroTier-hosted controllers and re-enrol MFA"
summary: >
  ZeroTier says an intruder could have accessed the keys of its hosted network controllers, not those of
  self-hosted ones. Replace every network on a hosted controller, move its devices and re-enrol MFA.
discovered_at: "2026-12-26T04:31:00Z"
updated_at: "2026-12-27T04:38:10Z"
event_date: "2026-12-21"
run_id: 2026-12-26T0355Z-intel
priority: high
immediate_action: null
tags: [data-breach, cloud, identity, zero-day]
regions: [global]
sectors: [public-sector, technology]
entities: ["incident:zerotier-unauthorized-access-2026-12", "product:zerotier"]
techniques: [T1190, T1213]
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
  - quote: "Initial root cause analysis points to a previously unknown zero day vulnerability in the Legacy Central codebase. This is now patched."
    publisher: "ZeroTier"
    source_url: "https://status.zerotier.com/api/posts/PEAUZTB"
  - quote: "If you run your own controller, your controller keys were never held by ZeroTier, and your networks are unaffected."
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
  - "Create a new network for each one on a ZeroTier-hosted controller, move its devices and stop using the old network: its controller key may have been accessed. Networks on your own controllers need no change."
  - "Remove the ZeroTier MFA setup and enrol again, and check every network for unknown devices, administrators or settings."
updates:
  - at: "2026-12-27T04:38:10Z"
    run_id: 2026-12-27T0355Z-intel
    type: update
    change:
      kind: affected
      line: "Self-hosted controllers are unaffected: only existing networks on ZeroTier-hosted controllers need to be recreated."
    summary: >
      A second update to ZeroTier's post says networks on self-hosted controllers are unaffected. It also
      points, in initial analysis, to a zero-day in the Legacy Central codebase, now patched.
    fields: [body, evidence, summary, tags, techniques]
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    change:
      kind: action
      line: Replace only networks on ZeroTier-hosted controllers. Networks on your own controllers need no change.
    summary: >
      The task to create new networks applies to networks on ZeroTier-hosted controllers.
    fields: [actions, headline, summary, body]
migrated_from: null
---

ZeroTier says it detected unauthorised access to its systems on 21 December, with a preliminary window of 18 to 22 December that covered its internal network, databases, limited billing data and potentially code repositories ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The post's second update, a FAQ two days after the first notice, says initial root-cause analysis points to a previously unknown zero-day in the Legacy Central codebase, now patched, and that this was not a supply-chain attack on ZeroTier One ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The actor could have accessed ZeroTier-hosted controller keys, with which an adversary could change a customer's network configuration, including adding unauthorised devices; ZeroTier cannot confirm the keys were accessed and has no evidence of it ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). It says it rotated its own credentials and keys and that traffic in ZeroTier networks stays end-to-end encrypted ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

**Exposure:** networks on ZeroTier-hosted controllers; CyberInsider names the legacy and new Central dashboards, the Controller Pool and Identity Management as affected services ([CyberInsider, 2026-12-25](https://cyberinsider.com/zerotier-data-breach-network-security/)). New networks created after the notice use new keys and are unaffected ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The same FAQ update says self-hosted controllers are unaffected, as ZeroTier never held their keys ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

**Detection:** devices or administrators in ZeroTier Central that nobody on the team added, and network settings nobody on the team changed ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

## Update — 2026-12-27T04:38:10Z

The post's second update, a FAQ two days after the first notice, says networks on self-hosted controllers are unaffected, because ZeroTier never held their keys. It also points, in initial analysis, to a previously unknown zero-day in the Legacy Central codebase, now patched ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

## Correction — 2026-12-31T07:44:21Z

The task to create new networks applies to networks on ZeroTier-hosted controllers. ZeroTier never held the keys of controllers its customers run themselves, and their networks are unaffected ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

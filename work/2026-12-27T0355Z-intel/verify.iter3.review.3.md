# review entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md against a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2 for 2026-12-27T0355Z-intel: current state and every change whole; collapsed: sources 2/2, evidence 2/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "ZeroTier: intruder could have accessed hosted controller keys; vendor tells users to recreate networks"
    5  headline: "ZeroTier breach: create new networks, move all devices and re-enrol MFA"
    6  summary: >
    7    ZeroTier says an intruder could have accessed the keys of its hosted network controllers, not those of
    8    self-hosted ones. Create new networks, move every device and re-enrol MFA.
    9  discovered_at: "2026-12-26T04:31:00Z"
   10  updated_at: "2026-12-27T04:38:10Z"
   11  event_date: "2026-12-21"
   12  run_id: 2026-12-26T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [data-breach, cloud, identity, zero-day]
   16  regions: [global]
   17  sectors: [public-sector, technology]
   18  entities: ["incident:zerotier-unauthorized-access-2026-12", "product:zerotier"]
   19  techniques: [T1190, T1213]
   20  affected_products: ["ZeroTier"]
   21  cves: []
   22  sources:
        … 2 sources record(s) unchanged since a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2, lines 23-30
   31  closed_sources: []
   32  evidence:
        … 2 evidence record(s) unchanged since a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2, lines 33-38
   39    - quote: "Initial root cause analysis points to a previously unknown zero day vulnerability in the Legacy Central codebase. This is now patched."
   40      publisher: "ZeroTier"
   41      source_url: "https://status.zerotier.com/api/posts/PEAUZTB"
   42    - quote: "If you run your own controller, your controller keys were never held by ZeroTier, and your networks are unaffected."
   43      publisher: "ZeroTier"
   44      source_url: "https://status.zerotier.com/api/posts/PEAUZTB"
   45  verification: single-source-victim
   46  sourcing_note: >
   47    Only ZeroTier's own account.
   48  confidence: high
   49  references: []
   50  deep_dive: false
   51  deep_dive_category: null
   52  org_triage: null
   53  classification:
   54    reliability: B
   55    credibility: 2
   56  watchlist_hit: false
   57  actions:
   58    - "Create new ZeroTier networks, move every device to them and stop using the old networks, which sit on the hosted controller keys that may have been accessed."
   59    - "Remove the ZeroTier MFA setup and enrol again, and check every network for unknown devices, administrators or settings."
   60  updates:
   61    - at: "2026-12-27T04:38:10Z"
   62      run_id: 2026-12-27T0355Z-intel
   63      type: update
   64      change:
   65        kind: affected
   66        line: "Self-hosted controllers are unaffected: only existing networks on ZeroTier-hosted controllers need to be recreated."
   67      summary: >
   68        A second update to ZeroTier's post says networks on self-hosted controllers are unaffected. It also
   69        points, in initial analysis, to a zero-day in the Legacy Central codebase, now patched.
   70      fields: [body, evidence, summary, tags, techniques]
   71  migrated_from: null
   72  ---
   73  
   74  ZeroTier says it detected unauthorised access to its systems on 21 December, with a preliminary window of 18 to 22 December that covered its internal network, databases, limited billing data and potentially code repositories ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The post's second update, a FAQ, says initial root-cause analysis points to a previously unknown zero-day in the Legacy Central codebase, now patched, and that this was not a supply-chain attack on ZeroTier One ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The actor could have accessed ZeroTier-hosted controller keys, with which an adversary could change a customer's network configuration, including adding unauthorised devices; ZeroTier cannot confirm the keys were accessed and has no evidence of it ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). It says it rotated its own credentials and keys and that traffic in ZeroTier networks stays end-to-end encrypted ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).
   75  
   76  **Exposure:** networks on ZeroTier-hosted controllers; CyberInsider names the legacy and new Central dashboards, the Controller Pool and Identity Management as affected services ([CyberInsider, 2026-12-25](https://cyberinsider.com/zerotier-data-breach-network-security/)). New networks created after the notice use new keys and are unaffected ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The same FAQ update says self-hosted controllers are unaffected, as ZeroTier never held their keys ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).
   77  
   78  **Detection:** devices or administrators in ZeroTier Central that nobody on the team added, and network settings nobody on the team changed ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).
   79  
   80  ## Update — 2026-12-27T04:38:10Z
   81  
   82  The post's second update, a FAQ, says networks on self-hosted controllers are unaffected, because ZeroTier never held their keys. It also points, in initial analysis, to a previously unknown zero-day in the Legacy Central codebase, now patched ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,2 +7,2 @@ summary: >
  ZeroTier says an intruder[-in its systems-] could have accessed the keys of [-ZeroTier-hosted-]{+its hosted+} network [-controllers.-]{+controllers, not those of+}
{+  self-hosted ones.+} Create new networks, move every device and re-enrol MFA.
@@ -10 +10 @@ discovered_at: "2026-12-26T04:31:00Z"
updated_at: [-null-]{+"2026-12-27T04:38:10Z"+}
@@ -15 +15 @@ immediate_action: null
tags: [data-breach, cloud, [-identity]-]{+identity, zero-day]+}
@@ -19 +19 @@ entities: ["incident:zerotier-unauthorized-access-2026-12", "product:zerotier"]
techniques: [-[T1213]-]{+[T1190, T1213]+}
@@ -38,0 +39,6 @@ evidence:
  {+- quote: "Initial root cause analysis points to a previously unknown zero day vulnerability in the Legacy Central codebase. This is now patched."+}
{+    publisher: "ZeroTier"+}
{+    source_url: "https://status.zerotier.com/api/posts/PEAUZTB"+}
{+  - quote: "If you run your own controller, your controller keys were never held by ZeroTier, and your networks are unaffected."+}
{+    publisher: "ZeroTier"+}
{+    source_url: "https://status.zerotier.com/api/posts/PEAUZTB"+}
@@ -54 +60,11 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-27T04:38:10Z"+}
{+    run_id: 2026-12-27T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: affected+}
{+      line: "Self-hosted controllers are unaffected: only existing networks on ZeroTier-hosted controllers need to be recreated."+}
{+    summary: >+}
{+      A second update to ZeroTier's post says networks on self-hosted controllers are unaffected. It also+}
{+      points, in initial analysis, to a zero-day in the Legacy Central codebase, now patched.+}
{+    fields: [body, evidence, summary, tags, techniques]+}
@@ -58 +74 @@ migrated_from: null
… limited billing data and potentially code repositories ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The {+post's second update, a FAQ, says initial root-cause analysis points to a previously unknown zero-day in the Legacy Central codebase, now patched, and that this was not a supply-chain attack on ZeroTier One ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The+} actor could have accessed ZeroTier-hosted controller keys, with which an …
@@ -60 +76 @@ ZeroTier says it detected unauthorised access to its systems on 21 December, wit
… notice use new keys and are unaffected ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The [-notice does not address-]{+same FAQ update says+} self-hosted [-controllers.-]{+controllers are unaffected, as ZeroTier never held their keys ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).+}
@@ -62,0 +79,4 @@ ZeroTier says it detected unauthorised access to its systems on 21 December, wit

{+## Update — 2026-12-27T04:38:10Z+}

{+The post's second update, a FAQ, says networks on self-hosted controllers are unaffected, because ZeroTier never held their keys. It also points, in initial analysis, to a previously unknown zero-day in the Legacy Central codebase, now patched ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).+}

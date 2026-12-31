# review entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 4/4, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "ZeroTier: intruder could have accessed hosted controller keys; vendor tells users to recreate networks"
    5  headline: "ZeroTier breach: replace every network on ZeroTier-hosted controllers and re-enrol MFA"
    6  summary: >
    7    ZeroTier says an intruder could have accessed the keys of its hosted network controllers, not those of
    8    self-hosted ones. Replace every network on a hosted controller, move its devices and re-enrol MFA.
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
        … 2 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 23-30
   31  closed_sources: []
   32  evidence:
        … 4 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 33-44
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
   58    - "Create a new network for each one on a ZeroTier-hosted controller, move its devices and stop using the old network: its controller key may have been accessed. Networks on your own controllers need no change."
   59    - "Remove the ZeroTier MFA setup and enrol again, and check every network for unknown devices, administrators or settings."
   60  updates:
   61  … 2026-12-27T04:38:10Z update: A second update to ZeroTier's post says networks on self-hosted controllers are unaffected. It also points, in initial analysis, to a zero-day in the Legacy Central codebase, now patched.
   71    - at: "2026-12-27T15:10:03Z"
   72      run_id: 2026-12-27T1406Z-audit
   73      type: correction
   74      change:
   75        kind: action
   76        line: Replace only networks on ZeroTier-hosted controllers. Networks on your own controllers need no change.
   77      summary: >
   78        The task to create new networks applies to networks on ZeroTier-hosted controllers.
   79      fields: [actions, headline, summary, body]
   80  migrated_from: null
   81  ---
   82  
   83  ZeroTier says it detected unauthorised access to its systems on 21 December, with a preliminary window of 18 to 22 December that covered its internal network, databases, limited billing data and potentially code repositories ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The post's second update, a FAQ two days after the first notice, says initial root-cause analysis points to a previously unknown zero-day in the Legacy Central codebase, now patched, and that this was not a supply-chain attack on ZeroTier One ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The actor could have accessed ZeroTier-hosted controller keys, with which an adversary could change a customer's network configuration, including adding unauthorised devices; ZeroTier cannot confirm the keys were accessed and has no evidence of it ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). It says it rotated its own credentials and keys and that traffic in ZeroTier networks stays end-to-end encrypted ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).
   84  
   85  **Exposure:** networks on ZeroTier-hosted controllers; CyberInsider names the legacy and new Central dashboards, the Controller Pool and Identity Management as affected services ([CyberInsider, 2026-12-25](https://cyberinsider.com/zerotier-data-breach-network-security/)). New networks created after the notice use new keys and are unaffected ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)). The same FAQ update says self-hosted controllers are unaffected, as ZeroTier never held their keys ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).
   86  
   87  **Detection:** devices or administrators in ZeroTier Central that nobody on the team added, and network settings nobody on the team changed ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).
   88  
   89  ## Update — 2026-12-27T04:38:10Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 43 words, lines 89-92
   93  ## Correction — 2026-12-27T15:10:03Z
   94  
   95  The task to create new networks applies to networks on ZeroTier-hosted controllers. ZeroTier never held the keys of controllers its customers run themselves, and their networks are unaffected ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "ZeroTier: intruder could have accessed hosted controller keys; vendor te
headline: "ZeroTier breach: [-create new networks, move all devices-]{+replace every network on ZeroTier-hosted controllers+} and re-enrol MFA"
@@ -8 +8 @@ summary: >
  self-hosted ones. [-Create new networks, move-]{+Replace+} every [-device-]{+network on a hosted controller, move its devices+} and re-enrol MFA.
@@ -58 +58 @@ actions:
  - "Create {+a+} new [-ZeroTier networks,-]{+network for each one on a ZeroTier-hosted controller,+} move [-every device to them-]{+its devices+} and stop using the old [-networks, which sit on the hosted-]{+network: its+} controller [-keys that-]{+key+} may have been [-accessed."-]{+accessed. Networks on your own controllers need no change."+}
@@ -70,0 +71,9 @@ updates:
  {+- at: "2026-12-27T15:10:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    change:+}
{+      kind: action+}
{+      line: Replace only networks on ZeroTier-hosted controllers. Networks on your own controllers need no change.+}
{+    summary: >+}
{+      The task to create new networks applies to networks on ZeroTier-hosted controllers.+}
{+    fields: [actions, headline, summary, body]+}
@@ -82,0 +92,4 @@ The post's second update, a FAQ two days after the first notice, says networks o

{+## Correction — 2026-12-27T15:10:03Z+}

{+The task to create new networks applies to networks on ZeroTier-hosted controllers. ZeroTier never held the keys of controllers its customers run themselves, and their networks are unaffected ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB)).+}

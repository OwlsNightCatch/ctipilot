---
schema: 1
kind: threat
title: "Secret Blizzard: Microsoft reverse-engineers the ShadowWraith backdoor, the FrostyStash (STOCKSTAY) framework and the FrostyMorph obfuscator"
headline: "Microsoft details Secret Blizzard's ShadowWraith and FrostyStash .NET implants and GUID-keyed FrostyMorph obfuscation"
summary: >
  Microsoft Threat Intelligence published a reverse-engineering report on three .NET tools of the Russian FSB-linked Secret Blizzard: the ShadowWraith backdoor, operated by Storm-2453, which Microsoft assesses with moderate confidence to be a Secret Blizzard sub-cluster, the three-process FrostyStash framework (also tracked as STOCKSTAY) and the FrostyMorph obfuscator. Secret Blizzard targets a wide array of verticals, most prominently foreign-affairs ministries, embassies, government offices and defence organisations; the report names no victim and gives behaviours to hunt.
discovered_at: "2026-12-12T04:26:40Z"
updated_at: null
event_date: "2026-12-11"
run_id: 2026-12-12T0356Z-intel
priority: notable
immediate_action: null
tags: [nation-state, espionage, russia-nexus]
regions: [global, europe]
sectors: [public-sector, defense]
entities: [actor:secretblizzard, campaign:turla-stockstay, malware:shadowwraith, actor:storm-2453, tool:frostymorph]
techniques: [T1027, T1027.004, T1071.001, T1573, T1113, T1560, T1083, T1082]
affected_products: []
cves: []
sources:
  - url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/"
    publisher: "Microsoft Threat Intelligence"
    date: "2026-12-11"
    role: primary
  - url: "https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering"
    publisher: "Google Threat Intelligence Group"
    date: "2026-06-25"
    role: corroborating
closed_sources: []
evidence: []
verification: single-source
sourcing_note: "Microsoft Threat Intelligence is the only source reviewed for the ShadowWraith and Storm-2453 analysis; Google's earlier STOCKSTAY report independently describes the same framework and the obfuscator under their own names (K1MORPHER). The sub-cluster assignment is Microsoft's moderate-confidence assessment."
confidence: high
references:
  - 2026-06-27/turla-s-stockstay-a-four-component-net-backdoor-for-diplomat
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

Microsoft Threat Intelligence's report covers three custom .NET tools of Secret Blizzard (CISA attributes the actor to Center 16 of Russia's FSB): the backdoor ShadowWraith, the multi-component framework FrostyStash, also known as STOCKSTAY, and the obfuscator FrostyMorph, also known as K1MORPHER ([Microsoft, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/)). ShadowWraith is used by Storm-2453, which Microsoft assesses with moderate confidence to be a Secret Blizzard sub-cluster focused on Asia and the Middle East; FrostyStash belongs to the Kazuar sub-cluster, which mainly targets Europe, Asia and South America, and both sub-clusters target Ukraine ([Microsoft, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/)). ShadowWraith compiles and runs operator-supplied C# in memory, on demand or as persistent modules, and, in the samples Microsoft analysed, sends messages over HTTPS POST with a fresh AES key per message wrapped in RSA and an XOR layer on top, both layers being configurable ([Microsoft, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/)). FrostyStash splits into bridge, network and system components that run as hidden WinForms applications, find each other with `EnumWindows` by window title and exchange messages through `SendMessage` and `COPYDATASTRUCT`; the bridge keeps shared state in an SQLite database, the network component holds the WebSocket to the C2 server, and the system component does host reconnaissance, recursive file discovery, in-memory ZIP staging with Base64 encoding, screen capture and process launch ([Microsoft, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/)). FrostyMorph derives its decryption key from the assembly's GUID metadata stream, and Microsoft released a deobfuscator for it ([Microsoft, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/)). Google's June report describes STOCKSTAY as a multi-component .NET WinForms backdoor that talks to its C2 over a secure WebSocket ([Google Threat Intelligence Group, 2026-06-25](https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering)).

**Exposure:** Windows estates of the organisations Microsoft names as most prominently targeted by Secret Blizzard, which is known to target a wide array of verticals: ministries of foreign affairs, embassies, government offices, defence departments and defence-related companies worldwide ([Microsoft, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/)). Microsoft's report names no victim and no initial access vector; Google reported STOCKSTAY deployed after phishing with malicious RDP configuration files ([Google Threat Intelligence Group, 2026-06-25](https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering)).

**Detection:** Process lineage and window telemetry: several hidden GUI processes that enumerate each other's windows by title and pass messages through window-message APIs. Runtime telemetry: a long-lived process compiling C# at runtime. Network and egress telemetry: HTTPS POSTs with high-entropy bodies to a rarely seen host, and WebSocket sessions from a non-browser process. File and memory telemetry: an SQLite database created by an unexpected process, and ZIP staging that stays in memory, which leaves no archive on disk. Mail and egress telemetry: an RDP configuration file arriving as an attachment or download, followed by a workstation opening an outbound RDP connection to an external host ([Google Threat Intelligence Group, 2026-06-25](https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering)).

**Defender takeaway:** Federal foreign-affairs, defence and diplomatic-staff estates should hunt for the hidden-window, in-memory-compilation and WebSocket-egress behaviours above; Microsoft's report gives no access vector, but Google reported phishing with malicious RDP files for STOCKSTAY and Microsoft's guidance lists restricting outbound RDP to external networks ([Microsoft, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/)), so restrict it and treat `.rdp` attachments as hostile.

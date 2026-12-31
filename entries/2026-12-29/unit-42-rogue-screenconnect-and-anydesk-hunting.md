---
schema: 1
kind: research
title: "Unit 42: rogue ScreenConnect clients and AnyDesk fallback access, with a hunting model for remote-management tool abuse"
headline: "Unit 42: how to hunt rogue ScreenConnect and AnyDesk installs on Windows"
summary: >
  Unit 42 describes two intrusions that abuse legitimate remote-management tools, one installing a rogue ScreenConnect
  client and one adding AnyDesk on a government web server. Hunt for unapproved installs.
discovered_at: "2026-12-29T04:41:00Z"
updated_at: null
event_date: "2026-12-28"
run_id: 2026-12-29T0355Z-intel
priority: notable
immediate_action: null
tags: [organized-crime, infostealer]
regions: [global]
sectors: [public-sector]
entities:
  - actor:cl-cri-1313
  - actor:cl-unk-1332
  - malware:digger
  - product:connectwise-screenconnect
  - product:anydesk
techniques: [T1190, T1219, T1036, T1059.001, T1053.005, T1543.003, T1547.001, T1685, T1505.003, T1105, T1496.001]
affected_products: []
cves: []
sources:
  - url: "https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/"
    publisher: "Palo Alto Networks Unit 42"
    date: "2026-12-28"
    role: primary
closed_sources: []
evidence:
  - quote: "The AnyDesk service, however, kept running and stayed connected to AnyDesk relays for persistence."
    publisher: "Palo Alto Networks Unit 42"
    source_url: "https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/"
verification: single-source
sourcing_note: "Unit 42's own telemetry and analysis."
confidence: high
references: ["2026-05-28/microsoft-defender-experts-ai-chatbot-search-poisoning-exten"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
surface_hit: false
actions: []
updates: []
migrated_from: null
---

In a financially motivated campaign Unit 42 tracks as CL-CRI-1313, trojanised software installs a rogue ScreenConnect client that poses as Microsoft Visual C++ runtime tools and carries the operator's configuration in its Authenticode signature block. An operator-pushed PowerShell script weakens the host's defences and persists through a Run key and a scheduled task, and launches its payload, the Digger RAT, which manages miners and steals credentials, from a one-shot scheduled task that breaks the process chain. In a second case, CL-UNK-1332, attackers who had uploaded web shells through a Southeast Asian government's IIS document portal, whose upload form did not validate file types and ran uploaded scripts as SYSTEM, had the IIS worker process fetch AnyDesk and installed it as a service with an unattended-access password. They then ran AnyDesk's uninstall command (`--remove`) and deleted the web shells, yet the service kept running ([Unit 42, 2026-12-28](https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/)).

**Detection:**

- Windows process creation and service installs: `curl.exe`, `bitsadmin.exe`, `certutil.exe` or quiet `msiexec` installs outside known deployment tooling.
- An installer running under `w3wp.exe` or PowerShell.
- PowerShell or `cmd.exe` started by the remote-access client that disables Defender or logging, or adds Run keys and scheduled tasks.
- AnyDesk still running as a service after its uninstall command (`--remove`) was run.
- A ScreenConnect client command line naming a relay that is not your own instance.
- One remote tool installed from inside another's session ([Unit 42, 2026-12-28](https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/)).

**Triage:** approved IT support uses the same tools. Weigh an unapproved product, a first-seen host, activity outside support hours and an unusual install folder ([Unit 42, 2026-12-28](https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/)).

**Defender takeaway:** keep an inventory of approved remote-access tools and enforce it with application control, so any other one is a finding ([Unit 42, 2026-12-28](https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/)).

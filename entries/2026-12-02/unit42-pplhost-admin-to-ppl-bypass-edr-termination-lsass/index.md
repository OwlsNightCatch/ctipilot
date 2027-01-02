---
schema: 1
kind: research
title: "Unit 42 PPLhost: two administrator-to-PPL techniques, a downgraded service DLL and a custom ServiceMain, run code as a Protected Process Light to terminate protected EDR processes or dump LSASS; Microsoft says they cross no servicing boundary, no fix is stated and a public proof of concept exists"
headline: "PPLhost: public PoC turns local admin into PPL code to kill protected EDR processes or dump LSASS; no fix stated"
summary: >
  Unit 42 published two techniques and a public proof of concept, PPLhost, that let an attacker with local administrator rights run code as a
  Protected Process Light, then terminate protected EDR processes or dump LSASS memory. Microsoft told Unit 42 the techniques need admin rights
  and so cross no security servicing boundary; the article names no fix, no affected build, no EDR product and no use in the wild.
discovered_at: "2026-12-02T04:47:00Z"
updated_at: null
event_date: "2026-12-01"
run_id: 2026-12-02T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, poc-public, priv-esc]
regions: [global]
sectors: []
entities: ["tool:pplhost", "product:microsoft-windows"]
techniques: [T1543.003, T1112, T1685, T1003.001]
affected_products: ["Microsoft Windows"]
cves: []
sources:
  - url: "https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/"
    publisher: "Unit 42 (Palo Alto Networks)"
    date: "2026-12-01"
    role: primary
  - url: "https://github.com/PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information/tree/main/PPLhost"
    publisher: "Unit 42 PPLhost repository (GitHub)"
    date: "2026-11-30"
    role: corroborating
closed_sources: []
evidence:
  - quote: "because the techniques require admin rights, they do not cross a"
    publisher: "Unit 42 (Palo Alto Networks)"
    source_url: "https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/"
  - quote: "The technique of modifying sensitive settings of system services could generate suspicious telemetry."
    publisher: "Unit 42 (Palo Alto Networks)"
    source_url: "https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/"
verification: single-source
sourcing_note: >
  Unit 42 is the discloser and the only source; Microsoft's position is Unit 42's account of it, and the article carries no Windows version,
  event IDs, named EDR product or in-the-wild observation. The repository page carries no date; its latest commit is 2026-11-30.
confidence: medium
references: []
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

Unit 42 describes two techniques, with a public proof of concept named PPLhost, that let an attacker who already holds a compromised administrative account run code as a Protected Process Light (PPL) process, a protection meant to keep LSASS and EDR agents safe even from an administrator, and then terminate protected EDR processes or dump LSASS memory ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)). Unit 42 shared the findings with Microsoft, who noted that because the techniques require admin rights, they do not cross a security servicing boundary; the article states no fix or servicing plan, names no EDR product that was defeated and reports no use in the wild ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)). The PoC repository is public ([Unit 42 PPLhost repository, 2026-11-30](https://github.com/PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information/tree/main/PPLhost)).

The first technique downgrades a service DLL. The Service Control Manager starts a service as PPL when its LaunchProtected registry value is 2, so the attacker copies an older, vulnerable tapisrv.dll (the Windows Telephony Server component of CVE-2024-26230) onto an updated machine, installs its signed catalog file from the older Windows installation so the DLL is accepted as signed, points the service's ServiceDll value at it, changes ObjectName so the service runs as SYSTEM instead of NetworkService, adds SeDebugPrivilege to RequiredPrivileges, sets LaunchProtected to 2 and restarts the service ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)). Unit 42 modified a public exploit for that flaw to run shellcode inside the PPL service, because unsigned DLLs cannot load into a PPL process ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)).

The second needs no vulnerable DLL. A service DLL's entry point is normally the export ServiceMain, a service can be registered with a custom one, and svchost.exe carries a mitigation that stops a PPL process from using a custom ServiceMain; Unit 42 bypasses it by supplying an older svchost.exe that predates the mitigation, and its target is an export of werui.dll that performs a full memory dump of a process ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)). Unit 42 adds that other exports might give arbitrary shellcode execution inside the process ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)).

**Exposure:** any Windows host on which an attacker obtains local administrator rights; the article names no Windows version or build, so which hosts and which EDR agents are susceptible is not established by the article ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)). The PoC repository describes both techniques as driverless admin-to-PPL primitives for Windows 11 and uses a tapisrv.dll of build 22621.1702 and a 22H2 svchost.exe ([Unit 42 PPLhost repository, 2026-11-30](https://github.com/PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information/tree/main/PPLhost)).

**Detection:** Unit 42 lists modifications of ServiceDll and other critical service settings, svchost.exe started from a suspicious path and handles created to sensitive processes ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)). From the mechanism, the registry-write telemetry class also covers LaunchProtected, ObjectName and RequiredPrivileges on a service key, a catalog installation followed by a restart of the Telephony service, and a service host that requests access to lsass.exe or to EDR processes.

**Defender takeaway:** treat any host where an attacker holds administrator rights as one where the EDR agent can be terminated and LSASS read, and do not wait for a Microsoft fix. Unit 42's mitigations are Credential Guard, which runs LSA Isolated in a separate virtualization-based environment so that reading LSASS memory yields no credentials, and detections for tools that target PPL processes ([Unit 42, 2026-12-01](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)).

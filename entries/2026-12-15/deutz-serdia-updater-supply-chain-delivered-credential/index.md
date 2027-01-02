---
schema: 1
kind: threat
title: "DEUTZ SerDia updater supply chain: a compromised update path delivered a credential stealer to over a thousand devices, an agentic framework suspected"
headline: "DEUTZ SerDia updater delivered a stealer to 1,000+ devices; Microsoft says an agentic framework automated all or part"
summary: >
  Microsoft Threat Intelligence reports that in early December 2026 the updater of DEUTZ's SerDia engine-diagnostic software delivered credential-stealing malware to over a thousand devices across hundreds of enterprises, beginning 2026-12-02 at 19:00 UTC.
  Microsoft found that the threat actor used an agentic offensive framework, potentially ARTEX-derived, to fully or partially automate the attack; reinstalling the software does not remove the planted persistence, and stolen credentials stay valid until rotated.
discovered_at: "2026-12-15T04:28:41Z"
updated_at: null
event_date: "2026-12-02"
run_id: 2026-12-15T0355Z-intel
priority: notable
immediate_action: null
tags: [supply-chain, infostealer, ai-abuse]
regions: [global]
sectors: [manufacturing]
entities: ["campaign:deutz-serdia-updater-supply-chain-2026-12"]
techniques: [T1195.002, T1059.005, T1059.001, T1547.001, T1218.011, T1555.003, T1555.004, T1552.001, T1552.004, T1048.002]
affected_products: ["DEUTZ SerDia"]
cves: []
sources:
  - url: "https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/"
    publisher: "Microsoft Threat Intelligence"
    date: "2026-12-14"
    role: primary
  - url: "https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz"
    publisher: "Field Effect"
    date: "2026-12-04"
    role: corroborating
closed_sources: []
evidence:
  - quote: "In total, the attack impacted over a thousand devices across hundreds of enterprises."
    publisher: "Microsoft Threat Intelligence"
    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/"
  - quote: "Reinstalling or updating the diagnostic software does not remove these components."
    publisher: "Microsoft Threat Intelligence"
    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/"
verification: multi-source
sourcing_note: >
  Microsoft and Field Effect each report the stealer from their own endpoint telemetry; Microsoft's finding that an agentic framework was used rests on naming and revision patterns, with lower confidence in naming a specific framework, and Microsoft says ARTEX use does not tie an operation to one actor. Neither source lists victim countries.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Search endpoint inventory for DEUTZ SerDia (DeutzUpdateTool.exe); on every host found remove the campaign's scripts, executable and shortcuts from the all-users Startup folder and the Group Policy machine startup-script folder and check proxy logs for POST requests to the collector path, and on any host that received the payloads rotate browser-stored, cloud, Git and SSH credentials from a clean device, revoking sessions and refresh tokens."
updates: []
migrated_from: null
---

Microsoft Threat Intelligence reports that in early December 2026 a software supply chain attack delivered credential-stealing malware to endpoints across hundreds of organizations through the updater of SerDia, the engine-diagnostic software of the German manufacturer DEUTZ AG ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)). The updater began installing the first beacons on 2026-12-02 at 19:00 UTC, and Microsoft counts over a thousand devices across hundreds of enterprises ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)). The updater pulls updates from a different domain, which also hosts the legitimate update service, not from the vendor's official site; Microsoft could not confirm which update script was compromised but names that update path as the likely one ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)).

The updater placed scripts, an executable and a shortcut in the all-users Startup folder, where at sign-in Explorer launches the executable and `wscript.exe` opens the VBScript files, and a script in the Group Policy machine startup-script folder ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)). The scripts collect browser logins, session cookies and keys, Credential Manager and DPAPI files, registry hives, and AWS and Git credentials, vault tokens, and Kubernetes, Docker and npm configuration, with PowerShell and DLL helpers recovering browser keys ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)). They send the data by HTTPS POST to a collector path on that domain ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)). Field Effect, which first detected the stealer on 2026-12-03, adds stored Wi-Fi keys to the list and saw the update tool uploading more data than it downloads, without determining whether the uploads relate to the malware ([Field Effect, 2026-12-04](https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz)).

Microsoft observed the collection script revised and re-delivered seven times in under two hours through the compromised updater, and found that the threat actor used an agentic offensive framework, potentially ARTEX-derived, to fully or partially automate the attack, citing task-describing file names, an incrementing identifier (its later increment not directly confirmed by Microsoft's own data) and the revision pace ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)). It also says iterative scripts and naming patterns alone do not prove an agentic framework directed the operation, and that ARTEX use does not by itself link an operation to one actor ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)).

**Exposure:** Windows hosts that run the SerDia updater (`DeutzUpdateTool.exe`), including diagnostic and other specialized-software workstations, shown by scripts or shortcuts in the all-users Startup folder or the Group Policy machine startup-script folder that no administrator placed; no Swiss victim is reported ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)).

**Detection:** process lineage where `explorer.exe` launches `wscript.exe` on a script from the all-users Startup folder, PowerShell and `rundll32.exe` helper activity followed by DPAPI access to browser keys, persistence artifacts in the Startup folder, the staging folder under `C:\ProgramData` and the Group Policy startup-script folder, and proxy logs for HTTPS POSTs to the collector path, since domain contacts alone are not evidence of data loss ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)).

**Defender takeaway:** where SerDia's updater runs, review every host that ran it since 2026-12-02 and treat any that received the payloads as exposed: remove the persistence from every launch location, without deleting legitimate Startup content just because it shares a folder, and rotate and revoke from a clean administrative device, because reinstalling or updating the software removes none of the planted components and removing the payload does not invalidate stolen authentication material ([Microsoft Threat Intelligence, 2026-12-14](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)).

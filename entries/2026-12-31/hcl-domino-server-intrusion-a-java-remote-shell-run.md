---
schema: 1
kind: threat
title: "HCL Domino server intrusion: a Java remote shell run by Domino's own JVM, and a signed driver altered to pass SHA-256 blocklists"
headline: "Intruder on an HCL Domino server ran a Java remote shell and tried to load a signed driver with a changed hash"
summary: >
  In an intrusion that Unit 42 describes, an HCL Domino web server started a custom Java remote shell. The intruder then tried to load a signed AMD driver altered to change its SHA-256 while its signature stays valid. Block vulnerable drivers by Authentihash too.
discovered_at: "2026-12-31T07:44:21Z"
updated_at: null
event_date: "2026-12-05"
run_id: 2026-12-27T1406Z-audit
priority: notable
immediate_action: null
tags: [vulnerabilities]
regions: [global]
sectors: [technology]
entities: ["product:hcl-domino"]
techniques: [T1059.001, T1059.003, T1059.006, T1105, T1036.005, T1071.001, T1033, T1543.003]
affected_products: ["HCL Domino"]
cves: []
sources:
  - url: "https://raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-21-Custom-Domino-Implant.txt"
    publisher: "Unit 42 (Palo Alto Networks)"
    date: "2026-12-21"
    role: primary
closed_sources: []
evidence:
  - quote: "bypassing SHA-256 blocklists"
    publisher: "Unit 42 (Palo Alto Networks)"
    source_url: "https://raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-21-Custom-Domino-Implant.txt"
  - quote: "No persistence (scheduled tasks, services, Run keys, new accounts) or new internal connections (SMB, RPC, WinRM, RDP, SSH) were observed in the hours afterward."
    publisher: "Unit 42 (Palo Alto Networks)"
    source_url: "https://raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-21-Custom-Domino-Implant.txt"
verification: single-source
sourcing_note: >
  Unit 42's note on one intrusion is the only source.
confidence: high
references: []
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

On 5 December 2026 the HTTP worker of an HCL Domino server started `cmd.exe` and PowerShell twice within about five minutes. The second script downloaded a Java archive into the folder of Domino's own JVM, named to look like a common library, and ran it with Domino's `javaw.exe`. The archive is a custom remote shell that connects out over a WebSocket and opens an interactive command prompt. About three minutes later the operator had installed Python and used it to try to create a kernel driver service. Unit 42 does not say how the attacker got in, names no actor and saw no persistence or lateral movement in the hours afterwards ([Unit 42, 2026-12-21](https://raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-21-Custom-Domino-Implant.txt)).

The driver is a signed AMD tool driver, already listed as vulnerable in LOLDrivers, with only the four bytes of its PE checksum changed. Windows leaves that field out of the signature hash, so the Microsoft signature and the Authentihash stay valid while the SHA-256 is new. Blocklists by SHA-256 miss it. The altered copies had no detections on VirusTotal on 11 December 2026 ([Unit 42, 2026-12-21](https://raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-21-Custom-Domino-Implant.txt)).

**Detection:** four signs, in process, file, network and driver telemetry ([Unit 42, 2026-12-21](https://raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-21-Custom-Domino-Implant.txt)):

- a web server worker (Domino, IIS, Apache or Tomcat) that starts a shell or a Java process
- a Java process that runs a new archive from a product's own JVM folder, unpacks a terminal helper into a temporary pty4j folder, or starts an interactive `cmd.exe`
- a server JVM that opens outbound WebSocket connections to a newly registered domain
- a kernel driver service whose file lies in the root of a drive, or a signed driver whose PE checksum is wrong

**Triage:** the same AMD driver is common in game-cheat tools, so its service alone does not show this intrusion. Python creating the service as SYSTEM, with the file in the root of the system drive, was the telling context ([Unit 42, 2026-12-21](https://raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/2026-12-21-Custom-Domino-Implant.txt)).

**Defender takeaway:** put the Authentihash of known vulnerable drivers into your block rules. A rule on SHA-256 fails after a four-byte change.

---
schema: 1
kind: vulnerability
title: "Johnson Controls C-CURE 9000 / victor: unauthenticated adjacent-network flaw in access-control servers and connected clients (CVE-2026-21655, CVSS 9.6)"
headline: "CISA publishes an unauthenticated deserialization RCE that can 'impact physical security controls' on a widely deployed access-control platform"
summary: >
  CISA's ICSA-26-204-01 (Update A, 2026-08-11) covers three CVEs in Johnson Controls C-CURE 9000
  and victor. CVE-2026-21655 (CVSS 9.6) could let an unauthenticated, adjacent-network attacker run
  arbitrary code on the C-CURE 9000/victor application server, on victor itself, and on connected
  clients including physical-security-personnel workstations. No known public exploitation. CISA
  lists no vendor fix for the two victor Web flaws, only mitigations.
discovered_at: "2026-08-28T05:38:00Z"
updated_at: null
event_date: "2026-08-11"
run_id: 2026-08-28T0409Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, patch-available, ot-ics]
regions: [global, europe]
sectors: [public-sector, energy, water, transport, healthcare, finance]
entities: []
techniques: [T1210]
affected_products: ["Johnson Controls C-CURE 9000", "Johnson Controls victor Application Server", "Johnson Controls victor", "Johnson Controls victor Web"]
cves:
  - id: CVE-2026-21655
    cvss: "9.6"
    epss: null
    type: deserialization
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "C-CURE 9000 ≤v3.10.1; victor Application Server ≤v4.10; victor ≤v7.0"
    fixed: "C-CURE 9000 v3.20+; victor Application Server v4.20+; victor v8.0+"
  - id: CVE-2026-21653
    cvss: "9.6"
    epss: null
    type: ssrf
    vector: zero-click
    auth: pre-auth
    status: [mitigation-only]
    affected: "victor Web <v7.0"
    fixed: "no vendor fix listed for victor Web, mitigations only"
  - id: CVE-2026-34496
    cvss: "8.0"
    epss: null
    type: priv-esc
    vector: zero-click
    auth: post-auth
    status: [mitigation-only]
    affected: "victor Web ≤v7.1"
    fixed: "no vendor fix listed for victor Web, mitigations only"
sources:
  - url: "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json"
    publisher: "CISA (ICSA-26-204-01, CSAF structured advisory)"
    date: "2026-08-11"
    role: primary
  - url: "https://www.isssource.com/johnson-controls-updates-c-cure-9000-victor/"
    publisher: "ISSSource"
    date: "2026-07-23"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Under certain circumstances, successful exploitation of this vulnerability could allow an unauthenticated attacker on an adjacent network to achieve arbitrary code execution on the C-CURE 9000, victor application server and victor, as well as connected clients (e.g., workstations of physical security personnel). Such attack could impact physical security controls."
    publisher: "CISA (ICSA-26-204-01, CSAF structured advisory)"
  - quote: "Johnson Controls recommends the following upgrades to address the vulnerable deserialization path: Upgrade to C-CURE 9000 v3.20 or later"
    publisher: "CISA (ICSA-26-204-01, CSAF structured advisory)"
verification: single-source
sourcing_note: >
  CISA's structured advisory is the one source, and ISSSource republishes its first version. The
  advisory tags CVE-2026-21655 as CWE-918 (SSRF) while its remediation text names a deserialization
  path.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Block inbound connections to port 8999 from untrusted network segments on every C-CURE 9000 / victor server, then upgrade to C-CURE 9000 v3.20+ / victor Application Server v4.20+ / victor v8.0+. Keep the block in front of victor Web after the upgrade, because the advisory lists no vendor fix for it."
  - "Monitor for .NET deserialization exploit signatures (patterns resembling ysoserial.net gadget chains) in traffic to TCP/8999 on C-CURE 9000/victor application servers, and log SoftwareHouse.CrossFire.Server.exe process activity in detail as a compromise-assessment baseline for any instance that was reachable on an adjacent network before patching."
updates:
  - at: "2026-12-27T14:57:31Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      CISA's advisory lists no vendor fix for the two victor Web flaws, CVE-2026-21653 and CVE-2026-34496,
      only mitigations.
    fields: [actions, body, classification, cves, sourcing_note, summary, title, verification]
migrated_from: null
---

CISA's ICSA-26-204-01 (Update A, released 2026-08-11, tracking an initial release of 2026-07-23) covers three CVEs in Johnson Controls' physical access-control platform. CVE-2026-21655 (CVSS 3.1: 9.6 Critical, `AV:A/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`) affects C-CURE 9000 ≤v3.10.1, victor Application Server ≤v4.10, and victor ≤v7.0. Per Johnson Controls' own remediation text, exploitation of "the vulnerable deserialization path" by an unauthenticated, adjacent-network attacker can achieve arbitrary code execution — and the blast radius extends past the server itself: "successful exploitation of this vulnerability could allow an unauthenticated attacker on an adjacent network to achieve arbitrary code execution on the C-CURE 9000, victor application server and victor, as well as connected clients (e.g., workstations of physical security personnel). Such attack could impact physical security controls" ([CISA / Johnson Controls, ICSA-26-204-01, 2026-08-11](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json)). Fixed by upgrading to C-CURE 9000 v3.20+ / victor Application Server v4.20+ / victor v8.0+.

CVE-2026-21653 (CVSS 3.1: 9.6) affects victor Web <v7.0 and could let an attacker forge server-side HTTP requests to reach internal services. CVE-2026-34496 (CVSS 3.1: 8.0, CWE-250 Execution with Unnecessary Privileges) affects victor Web ≤v7.1 and could let low-privilege users reach unauthorized pages such as Users and Logs. For both victor Web flaws the advisory lists mitigations and no vendor fix: the v8.0 upgrade is named for victor itself. The mitigations are strict firewall rules that block unnecessary inbound connections to port 8999 from untrusted segments, intrusion-prevention signatures for .NET deserialization payloads on that port, application allow-listing on the server and least privilege for the server process ([CISA / Johnson Controls, ICSA-26-204-01, 2026-08-11](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json)). The advisory's exploitation field reads "none" for all three.

Worth flagging rather than silently resolving: CISA's own structured advisory data tags both CVE-2026-21655 and CVE-2026-21653 with CWE-918 (Server-Side Request Forgery), even though the remediation text for CVE-2026-21655 speaks of "the vulnerable deserialization path" — a CWE-502-class mechanism under a CWE-918 label. This is CISA's own document disagreeing with itself rather than a summarisation error introduced downstream, and it means a triage process filtering advisories by CWE class alone could misclassify this flaw's actual mechanism.

Physical access-control systems sit at the boundary between IT and physical security across government and critical-infrastructure facilities, so an unauthenticated code-execution path that names "connected clients" as reachable — explicitly including the workstations physical-security staff use — is a case where a network intrusion has a stated potential to become a physical-security failure. **Triage:** the detection anchor is unexpected inbound connections to TCP/8999 on any C-CURE 9000/victor application server, and process activity for `SoftwareHouse.CrossFire.Server.exe` that deviates from its normal service-account behaviour — a deserialization exploit against this component would manifest as that process spawning child processes or making outbound connections it does not make during ordinary operation.

## Correction — 2026-12-27T14:57:31Z

CISA's advisory lists no vendor fix for the two victor Web flaws, CVE-2026-21653 and CVE-2026-34496, only mitigations. The upgrade to v8.0 first given for them is the fix for victor itself, against CVE-2026-21655 ([CISA / Johnson Controls, ICSA-26-204-01, 2026-08-11](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json)). A site that runs victor Web keeps the firewall block on port 8999 after the upgrade and asks Johnson Controls for the fixed victor Web version. ISSSource republished CISA's first version of the advisory, so the assessment rests on one source.

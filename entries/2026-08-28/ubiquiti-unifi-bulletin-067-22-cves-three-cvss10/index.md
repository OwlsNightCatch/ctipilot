---
schema: 1
kind: vulnerability
title: "Ubiquiti UniFi ecosystem: 22 CVEs in one bulletin, three at CVSS 10.0 — unauthenticated CRLF-injection auth bypass, and unauthenticated command injection in UniFi Protect and UniFi Talk"
headline: "Ubiquiti's August bulletin carries three separate unauthenticated maximum-severity flaws across its OS, video and telephony product lines in one release"
summary: >
  Ubiquiti's Security Advisory Bulletin 067 (2026-08-27) fixes 22 CVEs across the UniFi
  OS/Protect/Talk/Access/Network/Connect ecosystem. Three score CVSS 10.0: an authentication
  bypass via CRLF injection in UniFi OS devices, and unauthenticated command injection each in
  UniFi Protect and UniFi Talk. In NCSC Switzerland's list a further ten score 9.9–9.8. Vendor patches are available for the
  full set. NCSC-CH records the exploitation status as unknown. Heise recalls that criminals attacked
  UniFi OS flaws in late June 2026 that Ubiquiti had fixed in late May.
discovered_at: "2026-08-28T05:55:00Z"
updated_at: null
event_date: "2026-08-27"
run_id: 2026-08-28T0409Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, auth-bypass, patch-available]
regions: [global, europe]
sectors: [public-sector, energy, water, transport, healthcare, finance, telco]
entities: []
techniques: [T1190]
affected_products: ["Ubiquiti UniFi OS Server", "Ubiquiti UniFi Protect", "Ubiquiti UniFi Talk", "Ubiquiti UniFi Access", "Ubiquiti UniFi Network", "Ubiquiti UniFi Connect", "Ubiquiti UniFi Enterprise Audio/Video Bridge"]
cves:
  - id: CVE-2026-77550
    cvss: "10.0"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "UniFi OS Server before 5.1.37; Cloud Keys, NVRs, Enterprise NVRs, Enterprise Network Attached Storage, Dream Machines, Dream Routers, Enterprise Firewall Core, Enterprise Fortress Gateway, Cloud Gateways, Dream Wall and Express 7 before 5.1.31; Network Attached Storage before 5.1.32; Express before 4.0.17"
    fixed: "UniFi OS Server 5.1.37; consoles and gateways 5.1.31; Network Attached Storage 5.1.32; Express 4.0.17"
  - id: CVE-2026-77537
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "UniFi Protect — see Ubiquiti Security Advisory Bulletin 067"
    fixed: "UniFi Protect 7.2.105"
  - id: CVE-2026-77554
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "UniFi Talk — see Ubiquiti Security Advisory Bulletin 067"
    fixed: "UniFi Talk 5.3.2"
sources:
  - url: "https://community.ui.com/releases/Security-Advisory-Bulletin-067/fc4a3488-7c43-4628-8bab-f715e96dbfc9"
    publisher: "Ubiquiti (Security Advisory Bulletin 067)"
    date: "2026-08-27"
    role: primary
  - url: "https://security-hub.ncsc.admin.ch/#/posts/12880"
    publisher: "NCSC Switzerland — Cyber Security Hub"
    date: "2026-08-27"
    role: primary
  - url: "https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html"
    publisher: "Heise Security"
    date: "2026-08-27"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Successful exploitation could allow network-adjacent attackers to completely compromise affected devices, leading to full system takeover via authentication bypass, command injection, or privilege escalation."
    publisher: "NCSC Switzerland — Cyber Security Hub"
verification: single-source
sourcing_note: >
  Ubiquiti's bulletin could not be read directly. NCSC Switzerland and Heise Security each relay it:
  the CVE descriptions come from NCSC Switzerland, the fixed versions from Heise.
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
  - "Patch every UniFi deployment to the fixed releases now: UniFi OS Server 5.1.37, UniFi OS consoles and gateways 5.1.31 (Network Attached Storage 5.1.32, Express 4.0.17), UniFi Protect 7.2.105, UniFi Talk 5.3.2, UniFi Access 4.3.5, UniFi Network 10.5.67, UniFi Connect 3.24.22, Connect Display Cast Pro 1.0.111, Enterprise Audio/Video Bridge 1.0.11, Protect AI Key 2.2.6 and UID Enterprise Agent 1.62.1. Three of the 22 flaws are unauthenticated and score CVSS 10.0."
updates:
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      The hardware consoles, the Enterprise Audio/Video Bridge and other products have their own fixed
      versions, which the first version left out. The remark that criminals attacked earlier UniFi OS
      flaws is Heise's, not NCSC Switzerland's.
    fields: [actions, body, classification, cves, sourcing_note, summary, techniques, verification]
migrated_from: null
---

NCSC Switzerland's Cyber Security Hub relays Ubiquiti's Security Advisory Bulletin 067 ([NCSC Switzerland Cyber Security Hub, 2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880); [Ubiquiti, 2026-08-27](https://community.ui.com/releases/Security-Advisory-Bulletin-067/fc4a3488-7c43-4628-8bab-f715e96dbfc9)): 22 CVEs across the UniFi OS/Protect/Talk/Access/Network/Connect ecosystem, many at maximum severity. The three CVSS 10.0 entries are CVE-2026-77550 (authentication bypass via CRLF injection in UniFi OS devices), CVE-2026-77537 (unauthenticated command injection in UniFi Protect), and CVE-2026-77554 (unauthenticated command injection in UniFi Talk). In NCSC Switzerland's list a further ten CVEs score 9.9–9.8 (CVSS 3.1), spanning authenticated command injection in UniFi Access/Protect, privilege escalation via improper access control in UniFi OS/UniFi Protect AI Key, and unauthenticated command injection in the UniFi Enterprise Audio/Video Bridge. All require only network access to UniFi OS management interfaces or applications; the unauthenticated entries need no privilege at all, while the authenticated command-injection entries need low or high privilege depending on the flaw ([NCSC Switzerland Cyber Security Hub, 2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880)).

Vendor patches are available for the full set — per Heise Security's reporting: UniFi OS Server 5.1.37, UniFi OS consoles and gateways 5.1.31, Network Attached Storage 5.1.32, Express 4.0.17, UniFi Protect 7.2.105, UniFi Talk 5.3.2, UniFi Access 4.3.5, UniFi Network 10.5.67, UniFi Connect 3.24.22, Connect Display Cast Pro 1.0.111, Enterprise Audio/Video Bridge 1.0.11, Protect AI Key 2.2.6 and UID Enterprise Agent 1.62.1 ([Heise Security, 2026-08-27](https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html)). NCSC-CH records current exploitation status as unknown for this batch: "successful exploitation could allow network-adjacent attackers to completely compromise affected devices, leading to full system takeover via authentication bypass, command injection, or privilege escalation" ([NCSC Switzerland Cyber Security Hub, 2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880)). Heise recalls that criminals attacked UniFi OS flaws at the end of June 2026 that Ubiquiti had fixed at the end of May ([Heise Security, 2026-08-27](https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html)), so "unknown" is no reason to wait.

UniFi's product breadth — OS management plane, physical access control, video surveillance, telephony — means this single bulletin touches several distinct functional surfaces in the same estate at once. **Triage:** in the absence of a published exploitation narrative, the defensible detection posture is process- and configuration-anomaly monitoring on UniFi OS management interfaces — unexpected administrative session creation not tied to a known operator login, and command-execution telemetry on the underlying host that does not correspond to a documented UniFi OS operation — since neither NCSC Switzerland nor Heise describes the requests an exploit would use.

## Correction — 2026-12-31T07:44:21Z

The hardware consoles and several other products have their own fixed versions, which the first version left out. For the CVSS 10.0 authentication bypass CVE-2026-77550 it is 5.1.31 for Cloud Keys, video recorders, Enterprise Network Attached Storage, Dream Machines, Dream Routers, Enterprise Firewall Core, gateways, Dream Wall and Express 7, 5.1.32 for Network Attached Storage and 4.0.17 for Express. The Enterprise Audio/Video Bridge, open to command injection, needs 1.0.11 ([Heise Security, 2026-08-27](https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html)). The remark that criminals attacked an earlier set of UniFi OS flaws is Heise's, not NCSC Switzerland's.

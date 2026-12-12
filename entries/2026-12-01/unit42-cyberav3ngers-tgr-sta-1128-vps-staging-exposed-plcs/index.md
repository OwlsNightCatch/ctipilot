---
schema: 1
kind: threat
title: "Unit 42: TGR-STA-1128 (CyberAv3ngers, Storm-0784) staged multi-vendor OT access from rented European VPS hosts, one in Switzerland, to reach internet-exposed PLCs, likely with standard engineering software; Unit 42 calls it exposure, not a product flaw, and no Swiss victim is named"
headline: "CyberAv3ngers staged multi-vendor PLC access from rented VPS hosts, one in Switzerland; remove PLCs from the internet"
summary: >
  Unit 42, with Siemens ProductCERT, describes TGR-STA-1128, which it equates with CyberAv3ngers and
  Storm-0784, reaching internet-exposed PLCs at US water and UK energy organisations, likely with standard
  engineering software, and staging the work from rented European VPS hosts, one of them in Switzerland.
  Unit 42 calls it exposure, not a product flaw, and no Swiss victim is named.
discovered_at: "2026-12-01T04:41:00Z"
updated_at: null
event_date: "2026-11-30"
run_id: 2026-12-01T0356Z-intel
priority: notable
immediate_action: null
tags: [nation-state, ot-ics]
regions: [global, us, uk, europe, switzerland]
sectors: [water, energy, public-sector]
entities: ["actor:cyberav3ngers"]
techniques: [T1595.001, T1583.003]
affected_products: []
cves: []
sources:
  - url: "https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/"
    publisher: "Unit 42 (Palo Alto Networks)"
    date: "2026-11-30"
    role: primary
closed_sources: []
evidence:
  - quote: "The attack pattern is notable because it relied only on PLCs being internet-facing."
    publisher: "Unit 42 (Palo Alto Networks)"
    source_url: "https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/"
  - quote: "Such connections could resemble authorized engineering activity and potentially allow the threat actor to interact with or manipulate OT devices."
    publisher: "Unit 42 (Palo Alto Networks)"
    source_url: "https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/"
  - quote: "Attackers distributed work randomly across all source IP addresses to evade threshold-based port-scan alerts."
    publisher: "Unit 42 (Palo Alto Networks)"
    source_url: "https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/"
verification: single-source
sourcing_note: "Unit 42's infrastructure telemetry is one lab's account, produced with Siemens ProductCERT."
confidence: medium
references:
  - 2026-07-24/cyberav3ngers-plc-aa26-097a-schneider-siemens-expansion
  - 2026-07-29/minnesota-30-water-utilities-coordinated-ot-attack
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-12-06T14:57:08Z"
    run_id: 2026-12-06T1406Z-audit
    type: correction
    summary: >
      Siemens, as quoted by Unit 42, says the attackers exploit potential misconfigurations or insecure
      operations and that it has identified no unknown vulnerabilities in its ICS products; the statement
      that the products are not flawed is Unit 42's alone.
    fields: [body, title, summary]
migrated_from: null
---

Unit 42, working with Siemens ProductCERT, reports on a group it tracks as TGR-STA-1128 and equates with CyberAv3ngers and Storm-0784 ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). The activity targeted internet-exposed industrial control systems at US water and wastewater and UK energy organisations and has moved from HMI defacement to hands-on interference with control and safety logic; Unit 42 says it relies only on controllers being internet-facing and is not a product flaw ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Once connected, the actor could extract device project files, change or delete logic including add-on instructions, and alter values shown on HMI and SCADA displays ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Siemens, quoted by Unit 42, has identified no unknown vulnerabilities and points to potential misconfigurations or insecure operations ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)).

What Unit 42 adds is the actor's staging. Over 18 months it counts more than 65 hosts in the actor's infrastructure that run engineering-workstation software, licensing and administrative services and industrial protocols, which could connect to exposed OT devices over legitimate protocols and resemble authorised engineering activity ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). One host in Switzerland was built up as an engineering workbench, one vendor ecosystem a month from March to July 2026 (OPC UA discovery, a vendor administrator console with ISO-TSAP on TCP 102, EtherNet/IP on TCP 44818, then a SCADA gateway), and closed its administration ports on 2026-07-24 ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). The hosts were cloned from shared Windows images, so their self-signed RDP certificates reuse one subject name, which Unit 42 counts at 11 on the internet and recommends watching through certificate transparency ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). On 2025-11-24 nine hosts sent 4,423 probes across 2,268 ports to 16 organisations, among them US state and local government and healthcare, spreading the work across source addresses to stay under per-source scan thresholds ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Unit 42 reads the pre-positioned infrastructure as access waiting for the next flashpoint and names no Swiss victim.

**Exposure:** any PLC, HMI or engineering workstation reachable from the internet; TCP 44818 (EtherNet/IP) and TCP 102 (ISO-TSAP) are the ports Unit 42 ties to the actor's tooling, and an external scan of the organisation's own address space shows whether they answer ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Swiss communal and cantonal water, wastewater and energy operators with that exposure are in scope.

**Detection:** in industrial network telemetry, EtherNet/IP and ISO-TSAP connections to a controller from any source that is not an engineering workstation or gateway, rented hosting addresses first, including explicit CIP messages such as list-identity discovery and SendRRData transactions; scan detection aggregated per target organisation rather than per source address, because the actor spread probes to stay under per-source thresholds; and running controller logic and add-on instructions compared with a known-good copy, because Unit 42 says the actor could change and delete them ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)).

**Triage:** such connections can resemble authorised engineering activity ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)); the discriminator is whether the source is a known engineering host and the project change was expected.

**Defender takeaway:** no patch applies, because Unit 42 describes exposure, not a product flaw. Unit 42 recommends removing PLCs, HMIs and engineering workstations from public internet routing and using out-of-band management with multi-factor authentication ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)); because the actor could change and delete controller logic, also confirm that controller logic matches a known-good copy. An estate with no internet-reachable controller changes nothing.

## Correction — 2026-12-06T14:57:08Z

Siemens' statement, as Unit 42 quotes it, is hedged: the attackers exploit "potential misconfigurations or insecure operations" that Siemens identified in SSB-104599, and Siemens has not identified increased attack levels or unknown vulnerabilities in its ICS products ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)).

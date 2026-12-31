---
schema: 1
kind: threat
title: >
  FSB Centre 16 (Static Tundra) router-hijacking campaign: 19-agency joint advisory, formal Poland
  energy-grid attribution and first joint EU/UK cyber sanctions
headline: "19 agencies detail how FSB Centre 16 hijacks routers through weak SNMP; UK and EU attribute Poland's grid sabotage to it"
summary: >
  A joint advisory from 19 agencies in 13 countries (2026-07-13) details how Russia's FSB Centre 16 (Static Tundra,
  Berserk Bear) compromises poorly configured internet-facing routers, mainly by scanning for SNMP agents that accept
  default community strings and copying the device configuration. It occasionally exploits Cisco flaws such as
  CVE-2018-0171 in Smart Install. The same day the UK and the EU attributed the attack of 29 December 2025 on Poland's
  energy grid to this unit and imposed joint cyber sanctions. Operators in Switzerland and Europe with exposed Cisco
  devices or legacy SNMP should fix their router hygiene now.
discovered_at: "2026-07-13T12:40:00Z"
updated_at: "2026-07-13T20:35:00Z"
event_date: 2026-07-13
run_id: 2026-07-13T1212Z-intel
priority: high
immediate_action: null
tags:
  - nation-state
  - espionage
  - actively-exploited
  - cisa-kev
  - wiper
  - law-enforcement
  - ot-ics
  - russia-nexus
  - phishing
regions:
  - global
  - europe
  - switzerland
sectors:
  - energy
  - public-sector
  - telco
  - finance
  - healthcare
  - defense
entities:
  - "actor:static-tundra"
  - "actor:secretblizzard"
  - "actor:sandworm"
  - "incident:poland-energy-grid-attack-2025-12-29"
  - "incident:france-eu-turla-fsb-attribution-2026-07"
techniques:
  - T1595.001
  - T1595.002
  - T1027
  - T1602.001
  - T1602.002
  - T1003
  - T1583.003
  - T1090
  - T1071
  - T1048
  - T1584.008
  - T1588.005
  - T1190
  - T1068
  - T1078
  - T1601.001
  - T1485
  - T1566
  - T1189
  - T1204.002
  - T1584.004
affected_products:
  - Cisco IOS
  - Cisco IOS XE
cves:
  - id: CVE-2018-0171
    cvss: "9.8"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status:
      - exploited
      - cisa-kev
      - patch-available
    affected: Cisco IOS / IOS XE devices with the Smart Install (SMI) client feature enabled
    fixed: "Patched by Cisco in 2018; primary mitigation is disabling Smart Install (`no vstack`)"
  - id: CVE-2008-4128
    cvss: null
    epss: null
    type: rce
    vector: user-interaction
    auth: pre-auth
    status: [exploited, cisa-kev]
    affected: "End-of-life Cisco IOS devices only (cross-site request forgery)"
    fixed: "Replace the device"
sources:
  - url: "https://www.ncsc.gov.uk/news/uk-and-allies-urge-critical-sectors-to-improve-defences-against-russian-intelligence-targeting"
    publisher: NCSC-UK
    date: 2026-07-13
    role: primary
  - url: "https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF"
    publisher: "NSA / CISA / FBI / DC3 joint Cybersecurity Advisory (19 agencies, 13 countries)"
    date: 2026-07-13
    role: primary
  - url: "https://www.gov.uk/government/news/uk-and-eu-strike-russian-cyber-networks-with-new-sanctions"
    publisher: UK Government (FCDO)
    date: 2026-07-13
    role: primary
  - url: "https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/"
    publisher: CERT Polska
    date: 2026-01-30
    role: primary
  - url: "https://blog.talosintelligence.com/static-tundra/"
    publisher: Cisco Talos
    date: 2025-08-20
    role: corroborating
  - url: "https://www.bleepingcomputer.com/news/security/eu-and-uk-hit-russia-with-first-joint-cyber-sanctions-package/"
    publisher: BleepingComputer
    date: 2026-07-13
    role: corroborating
  - url: "https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/"
    publisher: BleepingComputer
    date: 2026-01-24
    role: corroborating
  - url: "https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf"
    publisher: "CERT-FR (report of the French C4 agencies)"
    date: 2026-07-13
    role: primary
  - url: "https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/"
    publisher: CERT-FR (ANSSI)
    date: 2026-07-13
    role: primary
  - url: "https://cyber.gouv.fr/actualites/ciblage-et-compromission-dentites-francaises-par-le-fsb/"
    publisher: ANSSI (cyber.gouv.fr)
    date: 2026-07-13
    role: primary
  - url: "https://www.defense.gouv.fr/comcyber/actualites/ciblage-compromission-dentites-francaises-au-moyen-du-mode-du-mode-operatoire-dattaque-turla"
    publisher: "Ministère des Armées / COMCYBER"
    date: 2026-07-13
    role: corroborating
  - url: "https://www.heise.de/en/news/EU-sanctions-Russia-for-serious-cyberattacks-and-sabotage-11363418.html"
    publisher: heise online
    date: 2026-07-13
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-07-13"
    role: corroborating
closed_sources: []
evidence:
  - quote: The actors scan for Internet IP ranges with active Simple Network Management Protocol (SNMP) agents that accept common or default community strings for authentication
    publisher: "NSA / CISA / FBI / DC3 joint Cybersecurity Advisory (19 agencies, 13 countries)"
  - quote: "The UK together with EU member states has also today formally attributed the December 2025 attack on Poland's energy grid to Russia's FSB Centre 16."
    publisher: NCSC-UK
  - quote: "This is, however, the first publicly described destructive activity attributed to this activity cluster."
    publisher: CERT Polska
  - quote: "This reckless attack failed but could have caused 500,000 citizens to lose electricity in the depths of winter."
    publisher: UK Government (FCDO)
  - quote: Members of the Cyber Crisis Coordination Centre (C4) have observed the targeting and compromise of French entities using the Turla intrusion set operated by the 16th Centre of the Federal Security Service of the Russian Federation (FSB).
    publisher: CERT-FR (ANSSI)
  - quote: "Russian technology companies supporting the intelligence service are also affected. For example, Advanced System Technology (AST) and NPP Gamma will no longer be allowed to do business in the EU in the future."
    publisher: heise online (citing EU Council statement)
verification: multi-source
sourcing_note: "ESET attributed the wiper attack on Poland to Sandworm, a GRU unit, while the UK and the EU attribute it to FSB Centre 16 and CERT Polska found infrastructure overlap with the Static Tundra cluster; no source settles the difference. The router tradecraft comes from the joint advisory and from Cisco Talos."
confidence: high
references: []
deep_dive: true
deep_dive_category: apt-campaign
org_triage: null
classification:
  reliability: A
  credibility: 1
watchlist_hit: false
actions:
  - "Disable Cisco Smart Install (`no vstack`) and confirm CVE-2018-0171 is remediated on every internet-facing IOS/IOS XE device, and alert on inbound SNMP Set-Requests that carry the config-copy OIDs the advisory gives as examples (1.3.6.1.4.1.9.9.96.1.1 and 1.3.6.1.4.1.9.9.96.1.1.1.1.5)."
updates:
  - at: "2026-07-13T20:35:00Z"
    run_id: 2026-07-13T2009Z-intel
    type: update
    summary: >
      On 2026-07-13 France (ANSSI/C4) and the EU High Representative formally attributed the Turla
      intrusion set to Russia's FSB 16th Centre, publishing CERT-FR report CERTFR-2026-CTI-005 with
      French victimology (defence, diplomatic, justice and technology entities since 2017) and its
      spearphishing/watering-hole TTPs; the EU sanctioned 9 individuals and 4 organisations (incl. AO
      AST, NPP Gamma) and the UK sanctioned 24. Companion to the morning's Static Tundra
      router-hijacking advisory — the sibling FSB Centre 16 espionage cluster.
    fields:
      - entities
      - evidence
      - regions
      - sources
      - tags
      - techniques
      - body
    merged_from: 2026-07-13/france-eu-turla-fsb-centre-16-attribution-french-victimology
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      The advisory names SNMP scanning as the main method and Cisco flaws as an occasional one, and it
      recommends disabling Smart Install on all devices. The attack on Poland is disputed between two
      Russian services, and France links its 2025 technology case to Turla only potentially.
    fields: [actions, body, cves, headline, sources, sourcing_note, summary]
migrated_from: null
---

**Background.** The FSB Centre 16 network-device cluster is not new — it has a decade-plus public record under the vendor labels Berserk Bear, Energetic Bear, Crouching Yeti, Dragonfly and Ghost Blizzard ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)), and Cisco Talos profiled it in August 2025 as "Static Tundra," documenting long-term compromise of unpatched and end-of-life network gear for configuration theft and persistent collection ([Cisco Talos, 2025-08-20](https://blog.talosintelligence.com/static-tundra/)). What is new is a same-day trio of actions on 2026-07-13: a much fuller TTP disclosure, a formal government attribution of a destructive attack, and the first coordinated EU/UK cyber-sanctions package.

A joint Cybersecurity Advisory carrying 19 authoring and co-sealing agencies across 13 countries — NSA, CISA, FBI and DC3 (US) alongside the cyber and intelligence authorities of Australia, Canada, New Zealand, the UK, Czech Republic, Denmark, Estonia, Finland, France, Italy, Poland and Sweden — describes FSB Centre 16 opportunistically compromising poorly configured routers across communications, defense industrial base, energy, financial services, government (especially state/local), and healthcare sectors ([NSA/CISA/FBI joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF); [NCSC-UK, 2026-07-13](https://www.ncsc.gov.uk/news/uk-and-allies-urge-critical-sectors-to-improve-defences-against-russian-intelligence-targeting)). The advisory notes these TTPs overlap with Salt Typhoon activity, so the hardening below counters more than one actor.

The primary access vector is not a novel exploit but weak SNMP hygiene. The actors scan internet IP ranges for SNMP agents that accept common or default community strings, then issue spoofed-source SNMP Set-Requests carrying object identifiers that instruct the device to copy its running configuration to a file and transfer it, usually over TFTP, to a leased VPS or a compromised FTP server ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). The advisory gives two example OIDs to watch: `1.3.6.1.4.1.9.9.96.1.1` (Cisco Config Copy) and `1.3.6.1.4.1.9.9.96.1.1.1.1.5` (where the copied config is sent) ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). A stolen configuration may reveal credentials and further community strings. Talos's profile records the actor guessing or reusing insecure read-write community strings such as `public` and `anonymous` ([Cisco Talos, 2025-08-20](https://blog.talosintelligence.com/static-tundra/)). Secondarily — "occasionally," per the advisory — the actors exploit known Cisco bugs and the Smart Install (SMI) feature, naming CVE-2018-0171 in Smart Install and CVE-2008-4128, which affects end-of-life devices only ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). CISA lists both as exploited, the first since 2021-11-03 and the second since 2026-07-13 ([CISA KEV catalogue, 2026-07-13](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Persistence has historically included the SYNful Knock IOS firmware implant.

**The Poland grid attribution.** On the same day, the UK together with EU member states formally attributed the destructive December 2025 attack on Poland's energy grid to FSB Centre 16 ([NCSC-UK, 2026-07-13](https://www.ncsc.gov.uk/news/uk-and-allies-urge-critical-sectors-to-improve-defences-against-russian-intelligence-targeting)). CERT Polska's own incident report describes coordinated destructive activity against 30-plus wind and photovoltaic grid-connection substations — RTU, HMI and protection-relay firmware damaged or system files deleted — and a combined heat-and-power plant serving roughly half a million people, where wiper malware was blocked by the operator's EDR before detonation; CERT Polska tied the activity to the Static Tundra / Berserk Bear / Ghost Blizzard / Dragonfly cluster via VPS, router and anonymizing-infrastructure overlap and called it "the first publicly described destructive activity attributed to this activity cluster" ([CERT Polska, 2026-01-30](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/)). The attribution is disputed between services, not only between names: earlier ESET reporting attributed the same DynoWiper attack to Sandworm, a unit of the GRU ([BleepingComputer, 2026-01-24](https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/)), and the EU Council statement names FSB Centre 16 as the parent controlling several groups including Turla — so treat "FSB Centre 16" as an umbrella unit rather than a single team.

The sanctions package is the policy layer: the EU designated 9 individuals and 4 entities and the UK designated 24, covering senior GRU figures, the front company IMPULS accused of recruiting hackers for GRU Unit 29155, Lumma Stealer operators, and the disinformation outlet Rybar LLC ([UK Government, 2026-07-13](https://www.gov.uk/government/news/uk-and-eu-strike-russian-cyber-networks-with-new-sanctions); [BleepingComputer, 2026-07-13](https://www.bleepingcomputer.com/news/security/eu-and-uk-hit-russia-with-first-joint-cyber-sanctions-package/)).

**Detection.** The telemetry classes to prioritise on network gear: network-flow and firewall logs for inbound SNMP Set-Requests (especially with spoofed or unfamiliar source addresses) and for outbound TFTP sessions initiated from a router/switch management interface to non-management destinations; device syslog and AAA/TACACS+ logs for unexpected "config copy" events, new local-account creation, and unexplained drops in logging volume — Talos documents the actor tampering with TACACS+ configuration to blind logging and standing up GRE tunnels to redirect victim traffic ([Cisco Talos, 2025-08-20](https://blog.talosintelligence.com/static-tundra/)); and IDS rules keyed to inbound SNMP Set-Requests carrying the config-copy OIDs above, as the advisory recommends ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). Baseline NetFlow for the new GRE tunnel endpoints Talos describes.

**Defender takeaway.** For a Swiss or European CI operator this is a router-hygiene mandate with a live destructive precedent next door. Disable Smart Install on all devices, confirm CVE-2018-0171 is patched, migrate management SNMP to v3 with authPriv and disable SNMPv1/v2c (or, where legacy SNMP is unavoidable, replace every default/weak community string and enforce read-only), restrict all management protocols to known stations via out-of-band ACLs, use Cisco password hashing type 8 (never 0/4/7), and treat the device configuration held in your management system — not the device itself — as the source of truth so a tampered config is detectable.

**Triage:** legitimate network-management stations poll SNMP on a predictable cadence from a known IP set, almost always read-only GET/GET-NEXT. The signal is a *write* (SNMP Set-Request) — particularly one carrying the config-copy OIDs — from a source outside the management range or with an inconsistent/spoofed source address, followed by an outbound TFTP transfer from the device; either alone is weak, the sequence config-write-then-TFTP-egress is the discriminator.

## Update — 2026-07-13T20:35:00Z

France and the EU formally attributed **Turla**, a sibling FSB Centre 16 cluster, the same day. France's Cyber Crisis Coordination Centre (C4: ANSSI, COMCYBER, DGA, DGSE and DGSI) published the technical report CERTFR-2026-CTI-005 on 2026-07-13, the day on which the French foreign minister and the EU High Representative each formally attributed Turla activity to the FSB's 16th Centre ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/); [ANSSI, 2026-07-13](https://cyber.gouv.fr/actualites/ciblage-et-compromission-dentites-francaises-par-le-fsb/)). France's COMCYBER describes Turla as an FSB 16th Centre attack mode (*mode opératoire*) used for intelligence-gathering since at least 2004 ([COMCYBER, 2026-07-13](https://www.defense.gouv.fr/comcyber/actualites/ciblage-compromission-dentites-francaises-au-moyen-du-mode-du-mode-operatoire-dattaque-turla)). The 16th Centre is the parent unit behind both this Turla/Secret Blizzard espionage set and the Static Tundra/Berserk Bear router-hijacking cluster covered this morning — the EU-sanctions reporting describes the 16th Centre as controlling groups including Turla ([heise online, 2026-07-13](https://www.heise.de/en/news/EU-sanctions-Russia-for-serious-cyberattacks-and-sabotage-11363418.html)).

ANSSI documents French Turla victims including Ministry of Armed Forces webmail accounts compromised since 2017, the network of the French Embassy in Moscow (2018), a justice-sector personnel-training host (2019) and, in 2025, activity "potentially linked" to Turla against an entity working on advanced technologies, plus several intermediate victims between 2019 and 2025, whose systems serve as relays ([CERT-FR, 2026-07-13](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf)). The initial-access tradecraft combines spearphishing and watering-hole attacks that lure targets into downloading malicious files masquerading as legitimate software, plus exploitation of vulnerabilities in webmail/messaging services, browsers, business applications and web servers; the operators favour rented or previously-compromised infrastructure for camouflage ([ANSSI, 2026-07-13](https://cyber.gouv.fr/actualites/ciblage-et-compromission-dentites-francaises-par-le-fsb/)). In coordination, the EU sanctioned 9 individuals and 4 organisations (entry bans and asset freezes), including the enabler firms Advanced System Technology (AST) and NPP Gamma, and the UK sanctioned 24 individuals and organisations; the EU Council statement names Germany, Poland, Cyprus, the Netherlands, Austria, Slovakia, Romania and Finland among affected states ([heise online, 2026-07-13](https://www.heise.de/en/news/EU-sanctions-Russia-for-serious-cyberattacks-and-sabotage-11363418.html)).

**Defender takeaway:** the operational surface for EU/Swiss government, diplomatic and defence entities is Turla's *access* tradecraft, not the diplomacy — hunt for trojanised "legitimate software" delivered via spearphishing or watering-holes, and for exploitation of exposed webmail, browser and web-server surfaces, which is where this set gets in. The relay-through-compromised-third-parties pattern (opportunistic intermediary victims used as infrastructure) means a Swiss or EU organisation may surface as *staging infrastructure* for onward targeting rather than as the final objective — outbound connections from your estate to other victims' networks, and inbound access that pivots onward, are as much the signal as data leaving toward Russia.

## Correction — 2026-12-31T07:44:21Z

The advisory names SNMP scanning as the main method and Cisco flaws, CVE-2018-0171 among them, as an occasional one, and it recommends disabling Smart Install on all devices ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). The dispute about the attack on Poland is between two Russian services: ESET named the GRU's Sandworm ([BleepingComputer, 2026-01-24](https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/)), while CERT Polska found a high infrastructure overlap with the Static Tundra cluster ([CERT Polska, 2026-01-30](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/)). France calls the activity of 2025 against a technology entity only "potentially linked" to Turla ([CERT-FR, 2026-07-13](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf)).

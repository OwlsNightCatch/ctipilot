---
schema: 1
kind: threat
title: "Hyflock ransomware intrusion: FortiGate VPN account to array deletion and encryptor in six days"
headline: "Hyflock ransomware: valid VPN account to encryptor run in six days, with array volumes deleted"
summary: >
  Ransom-ISAC reconstructs a Hyflock intrusion run from the AI attack platform CyberStrikeAI, from a FortiGate
  VPN account to an encryptor run in six days, with about 420 TB of storage-array volumes deleted.
discovered_at: "2026-12-31T04:43:00Z"
updated_at: null
event_date: "2026-12-30"
run_id: 2026-12-31T0355Z-intel
priority: notable
immediate_action: null
tags: [ransomware, organized-crime, ai-abuse]
regions: [global]
sectors: [public-sector, energy]
entities: ["actor:hyflock", "tool:cyberstrikeai", "product:fortinet-fortios"]
techniques: [T1133, T1078, T1003.006, T1210, T1068, T1685, T1567.002, T1485, T1490, T1486, T1021.002, T1190]
affected_products: ["Fortinet FortiOS", "Microsoft Defender"]
cves:
  - id: CVE-2024-21762
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available]
  - id: CVE-2023-27997
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available]
sources:
  - url: "https://ransom-isac.org/blog/hyflock-behind-the-mask/"
    publisher: "Ransom-ISAC"
    date: "2026-12-30"
    role: primary
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-12-30"
    role: corroborating
closed_sources: []
evidence:
  - quote: "This operator moved from VPN access to encryption in six days."
    publisher: "Ransom-ISAC"
    source_url: "https://ransom-isac.org/blog/hyflock-behind-the-mask/"
verification: single-source
sourcing_note: "One community sharing centre read an exposed server of the operator; no victim or vendor confirms."
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: C
  credibility: 3
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

Ransom-ISAC analysed an exposed server of the Hyflock ransomware-as-a-service that held a project of CyberStrikeAI, an AI attack platform that ran the intrusion, and reconstructs an intrusion at Mexican government energy bodies. It began with a FortiGate SSL-VPN sign-in through Tor with a valid account and a copy of the domain passwords the same day. Credentials from a Veeam backup server and DCSync followed, then an Rclone upload of about 190 GB. The operator deleted three storage-array volumes of about 420 TB, one holding live file shares, used a vulnerable K7 driver to stop Microsoft Defender, ran the encryptor and had its scripts send the ransom note to a victim printer, although no log line shows an encrypted file ([Ransom-ISAC, 2026-12-30](https://ransom-isac.org/blog/hyflock-behind-the-mask/)).

A case manual in the operator's storage describes a probable second intrusion, at a manufacturer, through a VPN test account with a trivial password, then ZeroLogon and DCSync; Ransom-ISAC says the manual alone does not confirm a breach. A public exploit kit for the FortiOS SSL-VPN flaws CVE-2024-21762 and CVE-2023-27997 was run against one firewall with no success shown ([Ransom-ISAC, 2026-12-30](https://ransom-isac.org/blog/hyflock-behind-the-mask/)). CISA lists both flaws as exploited ([CISA](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

**Detection:** VPN sessions from Tor exit nodes, DCSync (event 4662 replication rights) by accounts that are not domain controllers, driver loads of a K7 component, deletion commands on storage arrays and print jobs sent to printers from servers ([Ransom-ISAC, 2026-12-30](https://ransom-isac.org/blog/hyflock-behind-the-mask/)).

**Defender takeaway:** enforce MFA on VPN, remove test accounts and keep backup and storage-array administration off the domain ([Ransom-ISAC, 2026-12-30](https://ransom-isac.org/blog/hyflock-behind-the-mask/)).

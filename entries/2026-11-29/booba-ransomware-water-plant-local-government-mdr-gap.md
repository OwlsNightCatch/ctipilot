---
schema: 1
kind: threat
title: "Booba ransomware: a new brand that hit a US water plant and then the local government behind it, in an attack launched from a segment its detection provider could not see, and that has posted mostly healthcare providers, county governments and schools since late September; no entry route is confirmed"
headline: "Booba ransomware hit a water plant, then the local government behind it, from a segment outside MDR coverage"
summary: >
  ThreatDown reports that Booba ransomware, a brand that appeared this summer, hit a US East Coast water plant in November 2026 and
  from there reached the network of the local government that oversees it; ThreatDown says the attack was staged and launched on the plant side, which its
  MDR agent did not cover, and that the encryption came from a computer that never had the agent; it isolated 48 machines on the
  government side and saved 45. No victim has confirmed an
  entry route and no water-service disruption is reported; Proven Data says the group has posted mostly healthcare providers,
  county governments and schools since 2026-09-22.
discovered_at: "2026-11-29T04:34:00Z"
updated_at: null
event_date: "2026-11-25"
run_id: 2026-11-29T0355Z-intel
priority: notable
immediate_action: null
tags: [ransomware]
regions: [us]
sectors: [public-sector, water]
entities: ["actor:booba", "incident:booba-water-plant-local-government-2026-11"]
techniques: [T1486, T1657]
affected_products: []
cves: []
sources:
  - url: "https://www.threatdown.com/blog/ransomware-water-plant-local-government/"
    publisher: "ThreatDown"
    date: "2026-11-25"
    role: primary
  - url: "https://www.provendata.com/blog/booba-project-ransomware"
    publisher: "Proven Data"
    date: "2026-10-16"
    role: corroborating
  - url: "https://therecord.media/ransomware-university-illinois-chicago"
    publisher: "The Record"
    date: "2026-10-05"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The local government’s side, home to its records and personal data, was under the watchful eye of ThreatDown MDR."
    publisher: "ThreatDown"
    source_url: "https://www.threatdown.com/blog/ransomware-water-plant-local-government/"
  - quote: "The water treatment plant’s side, with no ThreatDown oversight, was managed by a separate provider, and that’s where the attack was staged and launched."
    publisher: "ThreatDown"
    source_url: "https://www.threatdown.com/blog/ransomware-water-plant-local-government/"
  - quote: "No public investigation has reconstructed a Booba Project intrusion from first access to encryption."
    publisher: "Proven Data"
    source_url: "https://www.provendata.com/blog/booba-project-ransomware"
verification: single-source
sourcing_note: >
  The water-plant incident rests on ThreatDown alone: the victims are unnamed and ThreatDown had no forensic access to the plant's
  systems. The group's profile rests on Proven Data and The Record, which differ on when it first posted victims (late June per
  Proven Data, the end of July per The Record) and on the Frag link, which Proven Data rates a low-confidence hypothesis.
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

ThreatDown, whose MDR service covered the local government's side, says Booba ransomware hit an East Coast US water treatment plant in November and from there reached the network of the local government that oversees it ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The network was split in two: the local government's side, which held its records and personal data, ran ThreatDown MDR, while the plant's side was managed by a separate provider without ThreatDown's agent, and that is where ThreatDown says the attack was staged and launched ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The first alerts showed nearly every file on one monitored machine renamed to a new extension while the encryption came from another computer on the same network that had never had the agent; ThreatDown isolated 40 workstations and eight servers in one step, three machines were already encrypted and 45 were saved ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). ThreatDown had no forensic access to the plant's systems, found no evidence that water operations were disrupted and says no indicator points to a nation-state actor ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).

Booba steals data before encrypting and publishes the names and data of organisations that do not engage, and from 2026-09-22 it posted mostly healthcare providers, county governments and schools, including a public university ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)). Merrimack County, New Hampshire, a listed victim, lost its dispatchers' access to criminal data ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)). SentinelOne's Brett Williams said the group appears to be a rebrand of the Frag ransomware ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)), which Proven Data treats as a low-confidence hypothesis; no public investigation has reconstructed how Booba gets in, and no victim confirms a route, though an unconfirmed researcher report that Proven Data relays names exposed RDP and phishing and, in one case, fileless execution through an interactive PowerShell session on a host with no EDR agent ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

**Exposure:** a municipal, cantonal or institutional network whose segments include another provider's estate, such as a utility, a school or a hospital run by a third party, where one provider's agent or monitoring does not cover every host; the ThreatDown case shows the lateral step crossing exactly that line ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).

**Detection:** endpoint ransomware alerts for mass file renames to a new extension on a monitored host whose writes arrive over the network from another machine; the machine to find is the remote writer, so compare the hosts that appear as network sources of file writes with the inventory of hosts that run the agent ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). No victim has confirmed an entry route, so the earlier signal is unknown; the unconfirmed reports point to exposed RDP and phishing.

**Defender takeaway:** list the hosts and segments that sit outside your detection coverage, networks shared with a utility or another provider first, and give them an agent or an isolation path before an intruder finds them. When an incident hits one side of a split network, keep the covered side disconnected until the other side is confirmed clean, as ThreatDown advised its customer ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). Proven Data's checklist for the group, built on those unconfirmed routes, is phishing-resistant MFA on all remote access and RDP taken off the internet or placed behind a VPN or gateway that requires such MFA ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

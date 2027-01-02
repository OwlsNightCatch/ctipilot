---
schema: 1
kind: threat
title: "Booba ransomware: a new brand that hit a US water plant and then the local government behind it, from a segment its MDR provider could not see"
headline: "Booba ransomware hit a water plant, then the local government behind it, from a segment outside MDR coverage"
summary: >
  ThreatDown reports that Booba ransomware hit a US East Coast water plant in November 2026 and from there reached the local government that oversees it, from a segment its MDR agent did not cover; the encryption came from a computer that never had the agent.
  No victim has confirmed an entry route, and no water-supply interruption is reported.
  Booba has also hit a Thurgau primary school (discovered 2026-11-21, ransom refused, data restored) and a French water utility (information system down from 2026-12-03, data extracted); Unit 42 says it does not appear to run a RaaS programme.
discovered_at: "2026-11-29T04:34:00Z"
updated_at: "2026-12-15T04:37:10Z"
event_date: "2026-11-25"
run_id: 2026-11-29T0355Z-intel
priority: notable
immediate_action: null
tags: [ransomware]
regions: [us, switzerland, europe]
sectors: [public-sector, water, education]
entities: ["actor:booba", "incident:booba-water-plant-local-government-2026-11", "incident:primarschule-wilen-booba-2026-12", "incident:rese-eau17-booba-ransomware-2026-12"]
techniques: [T1486, T1657, T1078, T1133, T1021.001, T1047]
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
  - url: "https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550"
    publisher: "Nau.ch (Keystone-SDA)"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.rese.fr/actualites/cyberattaque"
    publisher: "RESE (Eau 17 syndicate)"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.ici.fr/nouvelle-aquitaine/charente-maritime-17/le-service-d-eau-potable-de-charente-maritime-victime-d-une-cyberattaque-1033203"
    publisher: "ICI (Radio France)"
    date: "2026-12-11"
    role: corroborating
  - url: "https://fuitesinfos.fr/article/2026-12-11-rese"
    publisher: "Fuites Infos"
    date: "2026-12-12"
    role: corroborating
  - url: "https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214"
    publisher: "Inside IT (school presidency's statement)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://unit42.paloaltonetworks.com/booba-project-extortion/"
    publisher: "Palo Alto Networks Unit 42"
    date: "2026-12-14"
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
  - quote: "This group does not appear to be using ransomware-as-a-service (RaaS) operations at this time."
    publisher: "Palo Alto Networks Unit 42"
    source_url: "https://unit42.paloaltonetworks.com/booba-project-extortion/"
verification: single-source
sourcing_note: "The water-plant incident rests on ThreatDown alone: the victims are unnamed and ThreatDown had no forensic access to the plant's systems. The group's profile rests on Proven Data, The Record and Unit 42, of which the first two differ on when it first posted victims and on the Frag link that Proven Data rates a low-confidence hypothesis; the Swiss school case rests on the school's statement plus the group's own claim, and the French utility case on the victim's statement."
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
updates:
  - at: "2026-12-12T04:35:54Z"
    run_id: 2026-12-12T0356Z-intel
    type: update
    summary: >
      A Thurgau primary school confirmed a cyberattack to Keystone-SDA that the leak-site index
      ransomware.live attributes to Booba Project; the report states no entry vector, data or ransom
      demand. It also dates the group's first activity to the end of June 2026 and lists two earlier Swiss
      company listings.
    fields: [title, summary, regions, sectors, entities, sources, sourcing_note]
  - at: "2026-12-13T04:22:53Z"
    run_id: 2026-12-13T0356Z-intel
    type: update
    summary: >
      RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that
      stopped its whole information system from 2026-12-03 with data extracted, and says drinking-water
      production and wastewater treatment are unaffected, though ICI reports that the data link between its sites was cut. It is a further public-sector victim of the group.
    fields: [body, entities, regions, sources, sourcing_note, summary]
  - at: "2026-12-13T15:08:27Z"
    run_id: 2026-12-13T1406Z-audit
    type: correction
    summary: >
      The researcher report Proven Data relays describes fileless PowerShell execution on a host without
      EDR in at least one case, not in exactly one.
    fields: [body]
  - at: "2026-12-15T04:37:10Z"
    run_id: 2026-12-15T0355Z-intel
    type: update
    summary: >
      The Primarschule Wilen's own account, as Inside IT quotes its presidency, dates discovery to
      2026-11-21 and says data were encrypted, the ransom demand was refused and the data restored; Unit
      42 tracks Booba as CL-CRI-1316, says it does not appear to run a ransomware-as-a-service programme
      and lists stolen credentials, exposed RDP and compromised VPN access as typical entries.
    fields: [body, evidence, sources, sourcing_note, summary, techniques]
migrated_from: null
---

ThreatDown, whose MDR service covered the local government's side, says Booba ransomware hit an East Coast US water treatment plant in November and from there reached the network of the local government that oversees it ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The network was split in two: the local government's side, which held its records and personal data, ran ThreatDown MDR, while the plant's side was managed by a separate provider without ThreatDown's agent, and that is where ThreatDown says the attack was staged and launched ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The first alerts showed nearly every file on one monitored machine renamed to a new extension while the encryption came from another computer on the same network that had never had the agent; ThreatDown isolated 40 workstations and eight servers in one step, three machines were already encrypted and 45 were saved ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). ThreatDown had no forensic access to the plant's systems and says no indicator points to a nation-state actor ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).

Booba steals data before encrypting and publishes the names and data of organisations that do not engage, and from 2026-09-22 it posted mostly healthcare providers, county governments and schools, including a public university ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)). Merrimack County, New Hampshire, a listed victim, lost its dispatchers' access to criminal data ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)). SentinelOne's Brett Williams said the group appears to be a rebrand of the Frag ransomware ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)), which Proven Data treats as a low-confidence hypothesis; no victim confirms a route, though an unconfirmed researcher report that Proven Data relays names exposed RDP and phishing and, in at least one case, fileless execution through an interactive PowerShell session on a host with no EDR agent ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

**Exposure:** a municipal, cantonal or institutional network whose segments include another provider's estate, such as a utility, a school or a hospital run by a third party, where one provider's agent or monitoring does not cover every host; the ThreatDown case shows the lateral step crossing exactly that line ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).

**Detection:** endpoint ransomware alerts for mass file renames to a new extension on a monitored host whose writes arrive over the network from another machine; the machine to find is the remote writer, so compare the hosts that appear as network sources of file writes with the inventory of hosts that run the agent ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). No victim has confirmed an entry route, so the earlier signal is unknown; the unconfirmed reports point to exposed RDP and phishing, and Unit 42 names credentials from infostealer logs and compromised VPN access as typical entries ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)).

**Defender takeaway:** list the hosts and segments that sit outside your detection coverage, networks shared with a utility or another provider first, and give them an agent or an isolation path before an intruder finds them. When an incident hits one side of a split network, keep the covered side disconnected until the other side is confirmed clean, as ThreatDown advised its customer ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). Proven Data's checklist for the group, built on those unconfirmed routes, is phishing-resistant MFA on all remote access and RDP taken off the internet or placed behind a VPN or gateway that requires such MFA ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

## Update — 2026-12-12T04:35:54Z

Nau.ch, relaying Keystone-SDA, reports that the Primarschule Wilen in Thurgau confirmed a cyberattack to the agency and filed a complaint with the Kantonspolizei Thurgau, with the investigation running ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)). The index ransomware.live listed the school on the Thursday morning before this 2026-12-11 article, dates the attack to the Wednesday before it and attributes it to Booba Project; AWP's data journalist Simon Wolanin notes that such a listing rests on the group's own claim on its leak site and is not proof of an attack, which here the school's confirmation supplies ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)). The school says it does not know why it was chosen, and the article names no entry vector, encrypted systems, data types or ransom demand ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)).

The article dates the group's first activity to the end of June 2026 ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)), which agrees with Proven Data's late June 2026 ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)) and not with The Record's end of July ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)). It describes the group as acting mainly in the USA and lists two earlier Swiss listings, both companies: Zynex AG on 24 July and The Dureco AG on 1 December ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)).

## Update — 2026-12-13T04:22:53Z

RESE, the public water and sanitation utility of the Eau 17 syndicate in Charente-Maritime, France, says on its own site that it detected a sophisticated ransomware attack, identified under the name Booba, on Thursday 2026-12-03 at 16:30, combining intrusion, data extraction and system encryption ([RESE, 2026-12-11](https://www.rese.fr/actualites/cyberattaque)). RESE says its entire information system is stopped and the whole operating perimeter affected, that drinking-water production and wastewater treatment installations are not affected, and that regulatory declarations were made to ANSSI and the CNIL because of a personal-data extraction ([RESE](https://www.rese.fr/actualites/cyberattaque)).

ICI reports that data from the sites no longer reached the water manager, and Eau 17's director general told it that, even with an IT intrusion, there is no takeover of the installations; RESE does not yet know the nature or scale of the stolen data and calls its 186,000 customers to vigilance ([ICI, 2026-12-11](https://www.ici.fr/nouvelle-aquitaine/charente-maritime-17/le-service-d-eau-potable-de-charente-maritime-victime-d-une-cyberattaque-1033203)). No entry route is stated in the sources, and as of 2026-12-12 Fuites Infos had spotted no claim against RESE ([Fuites Infos, 2026-12-12](https://fuitesinfos.fr/article/2026-12-11-rese)).

## Correction — 2026-12-13T15:08:27Z

The researcher report Proven Data relays describes fileless execution through an interactive PowerShell session on a host with no EDR agent in at least one case, not in exactly one ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

## Update — 2026-12-15T04:37:10Z

Inside IT quotes Barbara Jaeger of the Primarschule Wilen's presidency: the school discovered the attack on 21 November, data were also encrypted, and devices and the IT infrastructure were unusable or restricted for some days, while teaching largely went on as usual ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)). That discovery precedes the attack date ransomware.live gave, the Wednesday before Nau.ch's article of 2026-12-11 ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)). The school reported the incident to the police with its IT provider and filed a complaint against unknown persons, and says it did not give in to the ransom demand and could restore the data ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)). Booba claims a 28 GB data package and threatens to publish it on the dark web; the school says it is still unclear whether data of teachers and pupils left ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)). Inside IT counts 95 victims published by 14 December, three of them Swiss ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)).

Unit 42 tracks the group as cluster CL-CRI-1316 and says it does not appear to run a ransomware-as-a-service programme, and that researchers found no public affiliate recruitment posts, dark web forum presence or Telegram channels tied to the group ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)). It describes initial access as typically compromised credentials from infostealer logs, exposed RDP or compromised VPN access, with RDP and Windows Management Instrumentation for lateral movement ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)). In its ordering of victim countries the United States leads with roughly 70% of the geographically identified victims, then Canada and Switzerland, and it counts over a dozen municipal and county bodies among the victims ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)).

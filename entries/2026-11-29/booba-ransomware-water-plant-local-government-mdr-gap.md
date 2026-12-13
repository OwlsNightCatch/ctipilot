---
schema: 1
kind: threat
title: "Booba ransomware: a new brand that hit a US water plant and then the local government behind it, from a segment its MDR provider could not see"
headline: "Booba ransomware hit a water plant, then the local government behind it, from a segment outside MDR coverage"
summary: >
  ThreatDown reports that Booba ransomware, a brand that appeared this summer, hit a US East Coast water plant in November 2026 and
  from there reached the network of the local government that oversees it; ThreatDown says the attack was staged and launched on the plant side, which its
  MDR agent did not cover, and that the encryption came from a computer that never had the agent; it isolated 48 machines on the
  government side and saved 45. No victim has confirmed an
  entry route and no interruption of water supply is reported; Proven Data says the group has posted mostly healthcare providers,
  county governments and schools since 2026-09-22.
  A Thurgau primary school confirmed to Keystone-SDA, as reported on 2026-12-11, a cyberattack that ransomware.live attributes to Booba Project. RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that stopped its whole information system from 2026-12-03 with data extracted, and says water production and treatment are unaffected, though ICI reports that the data link between its sites was cut.
discovered_at: "2026-11-29T04:34:00Z"
updated_at: "2026-12-13T04:22:53Z"
event_date: "2026-11-25"
run_id: 2026-11-29T0355Z-intel
priority: notable
immediate_action: null
tags: [ransomware]
regions: [us, switzerland, europe]
sectors: [public-sector, water, education]
entities: ["actor:booba", "incident:booba-water-plant-local-government-2026-11", "incident:primarschule-wilen-booba-2026-12", "incident:rese-eau17-booba-ransomware-2026-12"]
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
  The water-plant incident rests on ThreatDown alone: the victims are unnamed and ThreatDown had no forensic access to the plant's systems. The group's profile rests on Proven Data and The Record, which differ on when it first posted victims and on how firmly it is tied to Frag, which Proven Data rates a low-confidence hypothesis, the Swiss school case rests on the school's own confirmation relayed by Keystone-SDA and on ransomware.live's attribution, and the French utility case rests on RESE's own communiqué.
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
migrated_from: null
---

ThreatDown, whose MDR service covered the local government's side, says Booba ransomware hit an East Coast US water treatment plant in November and from there reached the network of the local government that oversees it ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The network was split in two: the local government's side, which held its records and personal data, ran ThreatDown MDR, while the plant's side was managed by a separate provider without ThreatDown's agent, and that is where ThreatDown says the attack was staged and launched ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The first alerts showed nearly every file on one monitored machine renamed to a new extension while the encryption came from another computer on the same network that had never had the agent; ThreatDown isolated 40 workstations and eight servers in one step, three machines were already encrypted and 45 were saved ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). ThreatDown had no forensic access to the plant's systems and says no indicator points to a nation-state actor ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).

Booba steals data before encrypting and publishes the names and data of organisations that do not engage, and from 2026-09-22 it posted mostly healthcare providers, county governments and schools, including a public university ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)). Merrimack County, New Hampshire, a listed victim, lost its dispatchers' access to criminal data ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)). SentinelOne's Brett Williams said the group appears to be a rebrand of the Frag ransomware ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)), which Proven Data treats as a low-confidence hypothesis; no public investigation has reconstructed how Booba gets in, and no victim confirms a route, though an unconfirmed researcher report that Proven Data relays names exposed RDP and phishing and, in at least one case, fileless execution through an interactive PowerShell session on a host with no EDR agent ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

**Exposure:** a municipal, cantonal or institutional network whose segments include another provider's estate, such as a utility, a school or a hospital run by a third party, where one provider's agent or monitoring does not cover every host; the ThreatDown case shows the lateral step crossing exactly that line ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).

**Detection:** endpoint ransomware alerts for mass file renames to a new extension on a monitored host whose writes arrive over the network from another machine; the machine to find is the remote writer, so compare the hosts that appear as network sources of file writes with the inventory of hosts that run the agent ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). No victim has confirmed an entry route, so the earlier signal is unknown; the unconfirmed reports point to exposed RDP and phishing.

**Defender takeaway:** list the hosts and segments that sit outside your detection coverage, networks shared with a utility or another provider first, and give them an agent or an isolation path before an intruder finds them. When an incident hits one side of a split network, keep the covered side disconnected until the other side is confirmed clean, as ThreatDown advised its customer ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). Proven Data's checklist for the group, built on those unconfirmed routes, is phishing-resistant MFA on all remote access and RDP taken off the internet or placed behind a VPN or gateway that requires such MFA ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

## Update — 2026-12-12T04:35:54Z

Nau.ch, relaying Keystone-SDA, reports that the Primarschule Wilen in Thurgau confirmed a cyberattack to the agency and filed a complaint with the Kantonspolizei Thurgau, with the investigation running ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)). The index ransomware.live listed the school on the Thursday morning before this 2026-12-11 article, dates the attack to the Wednesday before it and attributes it to Booba Project; AWP's data journalist Simon Wolanin notes that such a listing rests on the group's own claim on its leak site and is not proof of an attack, which here the school's confirmation supplies ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)). The school says it does not know why it was chosen, and the article names no entry vector, encrypted systems, data types or ransom demand ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)).

The article dates the group's first activity to the end of June 2026 ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)), which agrees with Proven Data's late June 2026 ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)) and not with The Record's end of July ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)). It describes the group as acting mainly in the USA and lists two earlier Swiss listings, both companies: Zynex AG on 24 July and The Dureco AG on 1 December ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)).

## Update — 2026-12-13T04:22:53Z

RESE, the public water and sanitation utility of the Eau 17 syndicate in Charente-Maritime, France, says on its own site that it detected a sophisticated ransomware attack, identified under the name Booba, on Thursday 2026-12-03 at 16:30, combining intrusion, data extraction and system encryption ([RESE, 2026-12-11](https://www.rese.fr/actualites/cyberattaque)). RESE says its entire information system is stopped and the whole operating perimeter affected, that drinking-water production and wastewater treatment installations are not affected, and that regulatory declarations were made to ANSSI and the CNIL because of a personal-data extraction ([RESE](https://www.rese.fr/actualites/cyberattaque)).

ICI reports that data from the sites no longer reached the water manager, and Eau 17's director general told it that, even with an IT intrusion, there is no takeover of the installations; RESE does not yet know the nature or scale of the stolen data and calls its 186,000 customers to vigilance ([ICI, 2026-12-11](https://www.ici.fr/nouvelle-aquitaine/charente-maritime-17/le-service-d-eau-potable-de-charente-maritime-victime-d-une-cyberattaque-1033203)). No entry route is stated in the sources, and as of 2026-12-12 Fuites Infos had spotted no claim against RESE ([Fuites Infos, 2026-12-12](https://fuitesinfos.fr/article/2026-12-11-rese)).

## Correction — 2026-12-13T15:08:27Z

The researcher report Proven Data relays describes fileless execution through an interactive PowerShell session on a host with no EDR agent in at least one case, not in exactly one ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

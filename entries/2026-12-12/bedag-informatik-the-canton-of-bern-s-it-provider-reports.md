---
schema: 1
kind: incident
title: "Bedag Informatik, the Canton of Bern's IT provider, reports an AI-supported cyberattack; cantonal specialist applications taken offline"
headline: "Bedag, the Canton of Bern's IT provider, reports an AI-supported cyberattack and disconnects specialist applications"
summary: >
  Bedag Informatik AG, the IT provider owned by the Canton of Bern, announced on 2026-12-11 a cyberattack it calls AI-supported against the cantonal administration's systems; some specialist applications were taken off the network, BACS was informed, and no ransom demand has been received. Bedag has not disclosed the vector, the actor or what the AI element was. Its status of 12 December reports no critical activity since 11 December, 09:30, and its status of 13 December says no further critical activity has been detected, all production systems except the fishing and hunting administration application are available, and a data outflow can be neither confirmed nor excluded.
discovered_at: "2026-12-12T04:28:00Z"
updated_at: "2026-12-13T17:23:00Z"
event_date: "2026-12-11"
run_id: 2026-12-12T0356Z-intel
priority: routine
immediate_action: null
tags: [ai-abuse]
regions: [switzerland, dach]
sectors: [public-sector]
entities: [incident:bedag-informatik-cyberattack-2026-12]
techniques: []
affected_products: []
cves: []
sources:
  - url: "https://www.inside-it.ch/cyberangriff-auf-bedag-20261211"
    publisher: "Inside IT"
    date: "2026-12-11"
    role: primary
  - url: "https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs"
    publisher: "watson.ch (Keystone-SDA)"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.bluewin.ch/it/attualita/svizzera/hacker-contro-bedag-colpiti-sistemi-amministrazione-canton-berna-li.3708300"
    publisher: "blue News (Keystone-SDA)"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php"
    publisher: "Bedag Informatik AG"
    date: "2026-12-13"
    role: primary
closed_sources: []
evidence: []
verification: single-source-victim
sourcing_note: "Bedag's own incident page carries its statements of 11 to 13 December; Inside IT and Keystone-SDA relay the first one without an independent finding."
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
  - at: "2026-12-13T17:23:00Z"
    run_id: 2026-12-13T1406Z-audit
    type: update
    summary: >
      Bedag's incident page reports no critical activity since 11 December, 09:30, all production systems
      except the fishing and hunting administration application available, third-party customers' systems
      not affected on current knowledge, and a data outflow still neither confirmed nor excluded as of 13
      December, 14:00.
    fields: [body, sources, summary, sourcing_note]
migrated_from: null
---

Bedag Informatik AG, which works mainly for public authorities, announced on 2026-12-11 an AI-supported cyberattack and disconnected some of the specialist applications it runs for the Canton of Bern ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211)). Keystone-SDA names the fishing and hunting administration, the hydrometry system and the GINA prison-service programme among the affected systems, and reports no ransom demand and that Bedag cannot yet say whether data left ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)). Bedag's communiqué, as Inside IT relays it, says the Federal Office for Cybersecurity was informed ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211)).

**Exposure:** Cantonal and communal bodies that run applications hosted or supplied by Bedag; Keystone-SDA reports that the attack was aimed solely at the Bern cantonal administration and that other clients were not affected ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)), while Keystone-SDA notes that its software is used by numerous other cantons ([blue News, 2026-12-11](https://www.bluewin.ch/it/attualita/svizzera/hacker-contro-bedag-colpiti-sistemi-amministrazione-canton-berna-li.3708300)). The Bern cantonal police say that, on current findings, the police and their applications are not directly affected and that emergency-call handling, dispatch and general police operations are unrestricted ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).

**Detection:** The sources give no vector, actor or attacker behaviour to hunt.

**Defender takeaway:** A body that uses Bedag services should ask Bedag in writing whether its tenant, data and any shared service accounts or interconnects were in scope, because the reported scope is the Bern cantonal administration only.

## Update — 2026-12-13T17:23:00Z

Bedag's incident page says in its status of 12 December, 12:00, that no critical activity has been recorded since 11 December, 09:30, that the affected systems were isolated and the infrastructure is monitored around the clock, and that all production systems except the fishing and hunting administration application are available without restriction; whether data left is being investigated and can be neither confirmed nor excluded, and IT systems of third-party (non-cantonal) customers are, on current knowledge, not affected (translated from German) ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)). Its status of 13 December, 14:00, says the situation continues to stabilise and no further critical activity has been detected, all production systems except the fishing and hunting administration application remain available without restriction, and an unauthorised data outflow can still be neither confirmed nor excluded (translated from German) ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).

---
schema: 1
kind: incident
title: "Bedag Informatik, the Canton of Bern's IT provider, reports an AI-supported cyberattack; six cantons take the shared eFJ2 system offline"
headline: "Bedag reports an AI-supported cyberattack; six cantons take the shared eFJ2 fishing and hunting system offline"
summary: >
  Bedag Informatik, the Canton of Bern's IT provider, announced an AI-supported cyberattack on 2026-12-11 and took specialist applications off the network. On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they had taken their shared eFJ2 fishing and hunting system offline after a cyberattack; Inside IT reports the link between the two is unclear. Bedag said on 2026-12-16 that the attacker activity has stopped and only Bern cantonal systems were affected. No vector or actor is published, whether data left is open, and Solothurn says it repelled the attack and has received no ransom demand.
discovered_at: "2026-12-12T04:28:00Z"
updated_at: "2026-12-18T04:43:10Z"
event_date: "2026-12-11"
run_id: 2026-12-12T0356Z-intel
priority: routine
immediate_action: null
tags: [ai-abuse]
regions: [switzerland, dach]
sectors: [public-sector]
entities: [incident:bedag-informatik-cyberattack-2026-12, incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12, incident:ti-m-cyberattack-2026-12]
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
    date: "2026-12-16"
    role: primary
  - url: "https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html"
    publisher: "Kanton St. Gallen (cantonal press release)"
    date: "2026-12-15"
    role: primary
  - url: "https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215"
    publisher: "Inside IT"
    date: "2026-12-15"
    role: corroborating
  - url: "https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm"
    publisher: "watson.ch (Keystone-SDA)"
    date: "2026-12-15"
    role: corroborating
  - url: "https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217"
    publisher: "Inside IT"
    date: "2026-12-17"
    role: corroborating
closed_sources: []
evidence:
  - quote: "After a cyberattack, the six participating cantons took the shared system for electronic fishing and hunting administration (eFJ2) out of service as a precaution on 11 December 2026. (translated from German)"
    original: "Nach einem Cyberangriff haben die sechs beteiligten Kantone das gemeinsame System für die elektronische Fischerei- und Jagdverwaltung (eFJ2) am 11. Dezember 2026 vorsorglich ausser Betrieb genommen."
    publisher: "Kanton St. Gallen (cantonal press release)"
    source_url: "https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html"
  - quote: "Exclusively the Canton of Bern. Comprehensive analyses confirm that only systems of the Bern cantonal administration were affected. (translated from German)"
    original: "Ausschliesslich der Kanton Bern. Umfassende Analysen bestätigen, dass nur Systeme der Berner Kantonsverwaltung betroffen waren."
    publisher: "Bedag Informatik AG (incident page, status of 2026-12-16)"
    source_url: "https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php"
verification: multi-source
sourcing_note: "Bedag's incident page and the St. Gallen cantonal press release are the primary statements, and Inside IT and Keystone-SDA relay those of Solothurn and Schwyz. No party has published a vector, actor or data category, and Bedag's all-clear for its other customer segments rests on its own statement."
confidence: medium
references:
  - 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based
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
  - at: "2026-12-16T04:50:41Z"
    run_id: 2026-12-16T0355Z-intel
    type: update
    summary: >
      The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich disclosed on 2026-12-15 that
      they took the shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a
      cyberattack; Inside IT reports that the link to the Bedag attack is unclear, and no vector or actor
      is published.
    fields: [body, entities, evidence, headline, sources, sourcing_note, summary, title, verification]
  - at: "2026-12-17T04:39:05Z"
    run_id: 2026-12-17T0355Z-intel
    type: update
    summary: >
      Bedag's incident page, in its status of 16 December at 16:30, says the attacker activity has stopped
      and that comprehensive analyses show only systems of the Bern cantonal administration were affected,
      with a full all-clear for its other customer segments; whether data left is still being
      investigated.
    fields: [body, evidence, sources, sourcing_note, summary]
  - at: "2026-12-18T04:43:10Z"
    run_id: 2026-12-18T0355Z-intel
    type: update
    summary: >
      Ti&m, which announced its own AI-based cyberattack on 2026-12-13 and says it contained it, is the
      supplier that won the 2025 eFJ2 operation, maintenance and support tender; it says it does not
      operate eFJ2 and did not develop the productive solution, and that any link between its own attack
      and the eFJ2 incident is under forensic investigation. This replaces the earlier report that Ti&m
      developed eFJ2.
    fields: [body, entities, references, sources]
migrated_from: null
---

Bedag Informatik, the Canton of Bern's IT provider, announced an AI-supported cyberattack on 2026-12-11 and disconnected specialist applications, among them fishing and hunting administration, hydrometry and the GINA prison-service programme ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211); [watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)); Bedag told Keystone-SDA that no ransom demand had been received ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).

On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they had taken their shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a cyberattack; whether data left is open, and Inside IT reports that the link to the Bedag attack is unclear ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html); [Inside IT, 2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215)).

**Exposure:** Cantonal and communal bodies that run applications hosted or supplied by Bedag, and the six cantons that share eFJ2; Keystone-SDA reported on 2026-12-11 that the attack was aimed solely at the Bern cantonal administration and that other clients were not affected ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)), while Keystone-SDA notes that its software is used by numerous other cantons ([blue News, 2026-12-11](https://www.bluewin.ch/it/attualita/svizzera/hacker-contro-bedag-colpiti-sistemi-amministrazione-canton-berna-li.3708300)).

**Detection:** The sources give no vector, actor or attacker behaviour to hunt.

**Defender takeaway:** A body that uses Bedag services, eFJ2 or another application shared across cantons should ask its provider in writing whether its tenant, data and shared service accounts were in scope: Bedag's all-clear of 2026-12-16 for its other customer segments is its own statement ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).

## Update — 2026-12-13T17:23:00Z

Bedag's incident page says in its status of 12 December, 12:00, that no critical activity has been recorded since 11 December, 09:30, that the affected systems were isolated and the infrastructure is monitored around the clock, and that all production systems except the fishing and hunting administration application are available without restriction; whether data left is being investigated and can be neither confirmed nor excluded, and IT systems of third-party (non-cantonal) customers are, on current knowledge, not affected (translated from German) ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)). Its status of 13 December, 14:00, says the situation continues to stabilise and no further critical activity has been detected, all production systems except the fishing and hunting administration application remain available without restriction, and an unauthorised data outflow can still be neither confirmed nor excluded (translated from German) ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).

## Update — 2026-12-16T04:50:41Z

The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said on 2026-12-15 that after a cyberattack they took the shared eFJ2 system for electronic fishing and hunting administration out of service on 2026-12-11 as a precaution. The web shop, the eFJ2 mobile app and the applications for licence issuing points and the game book are affected; whether data left and when the digital services return are open, and St. Gallen lets licence seekers order a provisional fishing licence while the system is offline ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html)).

Solothurn's State Chancellery told Keystone-SDA that it repelled the attack, cannot say who is behind it and has received no ransom demand, and Schwyz reports no indication of a data outflow at present ([Inside IT, 2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215); [watson.ch, 2026-12-15](https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm)). Inside IT reports that the cantonal IT offices operate eFJ2, that eOperations Schweiz manages the product, and that whether this attack is connected to the one on Bedag is unclear. Bedag's incident page names the fishing and hunting administration application as the one system still offline ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)). No party has published a vector, an actor or the data categories involved.

## Update — 2026-12-17T04:39:05Z

Bedag's incident page, in a status entry of 2026-12-16 at 16:30, says the attacker activity has stopped and no activity of the attackers is registered on the systems any more, and that everything runs except the fishing and hunting administration application, which stays out of operation for now (translated from German) ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)). It says comprehensive analyses confirm that only systems of the Bern cantonal administration were affected and that a full all-clear can be given for all other customer segments, which replaces the statements of 2026-12-11 and 2026-12-12 that third-party customers' systems were not affected on current knowledge; whether data left is still being investigated (translated from German) ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).

## Update — 2026-12-18T04:43:10Z

Ti&m, the Swiss IT supplier that won the 2025 tender for eFJ2, announced on 2026-12-13 that it was hit by its own cyberattack, which it calls AI-based, and says it contained it quickly ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)). The earlier report that Ti&m developed eFJ2 is replaced by Ti&m's own statement: it won the tender titled "operation, maintenance and support" but is not responsible for operating the application, which the cantonal IT providers do, and the productive solution was not developed by Ti&m, whose task is to maintain, further develop and modernise it ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)).

Ti&m says a possible connection between the attack on it and the eFJ2 incident is part of the ongoing forensic investigation and makes no statement on it ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)).

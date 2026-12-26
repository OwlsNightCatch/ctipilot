---
schema: 1
kind: incident
title: "Axpo, Switzerland's largest electricity producer, confirms a cyberattack and says grids and power plants are unaffected"
headline: "Axpo confirms theft of Polish customer data and group staff names and e-mail addresses"
summary: >
  Axpo, the largest Swiss electricity producer, announced a cyberattack on 2026-12-16 and said on 2026-12-22 that customer data in Poland and details such as names and e-mail addresses of Axpo Group employees were stolen. It reports no further signs of unauthorised activity and says grids, power plants and supply are not affected; it names no vector, actor or volume.
discovered_at: "2026-12-17T04:29:43Z"
updated_at: "2026-12-23T04:30:18Z"
event_date: "2026-12-16"
run_id: 2026-12-17T0355Z-intel
priority: routine
immediate_action: null
tags: [ot-ics, data-breach]
regions: [switzerland]
sectors: [energy, public-sector]
entities: ["incident:axpo-cyberattack-2026-12"]
techniques: []
affected_products: []
cves: []
sources:
  - url: "https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html"
    publisher: "Axpo (media release)"
    date: "2026-12-16"
    role: primary
  - url: "https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal"
    publisher: "SRF"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal"
    publisher: "watson.ch (AWP/SDA)"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.aargauerpolitik.ch/cyberangriff-jetzt-auch-auf-axpo-stromversorgung-laut-konzern-nicht-beeintrachtigt/"
    publisher: "Aargauer Politik"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf"
    publisher: "Axpo (follow-up release)"
    date: "2026-12-22"
    role: primary
closed_sources: []
evidence:
  - quote: "The grids and power plants were not affected and ran smoothly, the company said. (translated from German)"
    original: "Die Netze und Kraftwerke seien nicht betroffen und liefen reibungslos, teilte das Unternehmen mit."
    publisher: "SRF"
    source_url: "https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal"
  - quote: "The group initially gave no further details on the type and extent of the cyberattack. (translated from German)"
    original: "Nähere Angaben zur Art und zum Ausmass des Cyberangriffs machte der Konzern zunächst nicht."
    publisher: "SRF"
    source_url: "https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal"
  - quote: "Customer data in Poland was stolen. Axpo is informing the affected people. (translated from German)"
    original: "Es wurden Kundendaten in Polen gestohlen. Axpo informiert derzeit die betroffenen Personen."
    publisher: "Axpo"
    source_url: "https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf"
verification: single-source-victim
sourcing_note: >
  Axpo's own releases of 2026-12-16 and 2026-12-22 are the source; SRF and watson.ch carry agency copy of the first one and Aargauer Politik reprints it.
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
  - at: "2026-12-20T15:25:21Z"
    run_id: 2026-12-20T1406Z-audit
    type: improvement
    internal: true
    summary: >
      Axpo's own media release of 2026-12-16 added as the primary source, with SRF corroborating; the
      sourcing note no longer says the release was not found.
    fields: [sources, sourcing_note, body]
  - at: "2026-12-23T04:30:18Z"
    run_id: 2026-12-23T0355Z-intel
    type: update
    summary: >
      Axpo said on 2026-12-22 that customer data in Poland and details such as names and e-mail addresses
      of Axpo Group employees were stolen; it reports no further signs of unauthorised activity and
      unaffected grids and power plants.
    fields: [body, evidence, headline, sources, sourcing_note, summary, tags]
migrated_from: null
---

Axpo, the largest Swiss electricity producer, which belongs to the north-eastern Swiss cantons and their cantonal utilities ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), announced in the early evening of 2026-12-16 that it had been hit by a cyberattack ([Aargauer Politik, 2026-12-16](https://www.aargauerpolitik.ch/cyberangriff-jetzt-auch-auf-axpo-stromversorgung-laut-konzern-nicht-beeintrachtigt/)). Axpo says its grids and power plants are not affected and the competent authorities were informed ([Axpo, 2026-12-16](https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html); [SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), and at first it declined to tell AWP the type of attack, the business areas and IT systems affected or the time of discovery ([watson.ch, 2026-12-16](https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)). Critical-infrastructure operators in Switzerland have had to report certain cyberattacks to BACS within 24 hours since April 2025 ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)).

**Defender takeaway:** no change to your controls follows from releases that name no vector or actor; treat mail that uses Axpo staff names or addresses with care, and a canton or utility that exchanges data with Axpo can ask which connections were in scope.

## Update — 2026-12-23T04:30:18Z

In a follow-up release of 2026-12-22 Axpo says customer data in Poland was stolen and that it is informing the affected people, that Axpo Group employees' data was also stolen, limited to details such as names and e-mail addresses, and that there are no more signs of unauthorised activity in its systems, which it keeps monitoring with external specialists ([Axpo, 2026-12-22](https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf)). Grids and power plants are not affected and electricity and gas supply continues ([Axpo, 2026-12-22](https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf)).

---
schema: 1
kind: incident
title: "Axpo, Switzerland's largest electricity producer, confirms a cyberattack and says grids and power plants are unaffected"
headline: "Axpo, owned by north-eastern cantons, reports a cyberattack; grids and plants unaffected, no vector given"
summary: >
  Axpo, the largest Swiss electricity producer, owned by the north-eastern Swiss cantons and their cantonal utilities, announced on 2026-12-16 that it had been hit by a cyberattack. It says its grids and power plants are not affected, the competent authorities were informed and it will inform again later; it gave no vector, scope, actor or time of discovery.
discovered_at: "2026-12-17T04:29:43Z"
updated_at: null
event_date: "2026-12-16"
run_id: 2026-12-17T0355Z-intel
priority: routine
immediate_action: null
tags: [ot-ics]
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
verification: single-source-victim
sourcing_note: >
  SRF and watson.ch carry agency copy (SDA, AWP) of one Axpo statement and Aargauer Politik reports the same statement, so the three are one source in substance with Axpo's own media release of 2026-12-16.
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
migrated_from: null
---

Axpo, the largest Swiss electricity producer, which belongs to the north-eastern Swiss cantons and their cantonal utilities ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), announced in the early evening of 2026-12-16 that it had been hit by a cyberattack ([Aargauer Politik, 2026-12-16](https://www.aargauerpolitik.ch/cyberangriff-jetzt-auch-auf-axpo-stromversorgung-laut-konzern-nicht-beeintrachtigt/)). Axpo says its grids and power plants are not affected and the competent authorities were informed ([Axpo, 2026-12-16](https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html); [SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), and it declined to tell AWP the type of attack, the business areas and IT systems affected or the time of discovery ([watson.ch, 2026-12-16](https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)). Relevance: a canton-owned energy group, and critical-infrastructure operators in Switzerland have had to report certain cyberattacks to BACS within 24 hours since April 2025 ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)).

**Defender takeaway:** no change to your own controls follows from a statement that names no vector, scope or actor; a canton or utility that exchanges data with Axpo can ask Axpo which connections are in scope, and Axpo says it will give further information later ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)).

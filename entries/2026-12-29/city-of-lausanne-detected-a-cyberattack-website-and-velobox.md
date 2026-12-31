---
schema: 1
kind: incident
title: "City of Lausanne detected a cyberattack; website and Velobox bike lockers out"
headline: "Lausanne confirms personal data was stolen in the 27 December attack; external access stays closed"
summary: >
  Lausanne confirms personal data was exfiltrated in the cyberattack detected on 27 December 2026 and keeps all
  external access closed. Press reports name the Wasp extortion group.
discovered_at: "2026-12-29T04:39:40Z"
updated_at: "2026-12-31T04:48:33Z"
event_date: "2026-12-27"
run_id: 2026-12-29T0355Z-intel
priority: notable
immediate_action: null
tags: [organized-crime, data-breach]
regions: [switzerland]
sectors: [public-sector]
entities:
  - incident:lausanne-ville-cyberattack-2026-12
  - actor:wasp
techniques: [T1005, T1657]
affected_products: []
cves: []
sources:
  - url: "https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354"
    publisher: "swissinfo (Keystone-ATS)"
    date: "2026-12-28"
    role: primary
  - url: "https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989"
    publisher: "Le Matin"
    date: "2026-12-28"
    role: corroborating
  - url: "https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595"
    publisher: "blue News (Keystone-ATS)"
    date: "2026-12-30"
    role: corroborating
  - url: "https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst"
    publisher: "watson"
    date: "2026-12-30"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The IT service of the City of Lausanne detected a cyberattack on Sunday, the Vaud capital said on Monday in a statement."
    original: "Le service informatique de la Ville de Lausanne a détecté dimanche une attaque informatique, indique lundi la capitale vaudoise dans un communiqué."
    publisher: "swissinfo (Keystone-ATS)"
    source_url: "https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354"
verification: single-source-victim
sourcing_note: "Press relays of two city statements; the Wasp attribution comes from press reporting and is not confirmed by the city."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
surface_hit: false
actions: []
updates:
  - at: "2026-12-31T04:48:33Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    change:
      kind: priority
      line: "Lausanne confirms personal data was stolen: expect notifications to affected people; watson reports the Wasp group threatens to publish it; external access stays closed."
    summary: >
      On 30 December 2026 Lausanne confirmed that personal data was exfiltrated, without saying what data
      or how much, and keeps all external access closed; it does not disclose the confirmed entry point,
      and watson reports the Wasp group's threat to publish the data.
    fields: [body, headline, priority, sources, sourcing_note, summary, tags, techniques]
migrated_from: null
---

The City of Lausanne's IT service detected a cyberattack on 27 December, and a crisis cell is analysing it with the cantonal cyber intervention force. lausanne.ch and the Velobox bike lockers were out the next day ([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).

On 30 December 2026 the city confirmed the data theft without saying what data or how much, and says it has kept police, fire, ambulance, utility and water services running ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). Its statement names no actor ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)); Wasp claimed the city on its leak site, with a countdown ([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).

**Defender takeaway:** expect fraudulent messages that use the stolen data, and keep watching for the city's account of the entry point, which it has confirmed internally but not disclosed.

## Update — 2026-12-31T04:48:33Z

On 30 December 2026 Lausanne confirmed that personal data was exfiltrated, without saying what data or how much; it will notify those affected and keeps all external access closed ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). Its first investigation results confirm the entry point and scenario, which it does not disclose ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). watson names the Wasp extortion group and its threat to publish the data ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)).

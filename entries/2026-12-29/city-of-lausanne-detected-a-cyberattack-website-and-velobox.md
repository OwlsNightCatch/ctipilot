---
schema: 1
kind: incident
title: "City of Lausanne detected a cyberattack; website and Velobox bike lockers out"
headline: "Lausanne: cyberattack detected, website and Velobox lockers out, Wasp claim unconfirmed"
summary: >
  The City of Lausanne detected a cyberattack on 27 December 2026; its website and Velobox bike lockers were out on
  28 December. A group calling itself Wasp lists the city.
discovered_at: "2026-12-29T04:39:40Z"
updated_at: null
event_date: "2026-12-27"
run_id: 2026-12-29T0355Z-intel
priority: routine
immediate_action: null
tags: [organized-crime]
regions: [switzerland]
sectors: [public-sector]
entities:
  - incident:lausanne-ville-cyberattack-2026-12
  - actor:wasp
techniques: []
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
closed_sources: []
evidence:
  - quote: "The IT service of the City of Lausanne detected a cyberattack on Sunday, the Vaud capital said on Monday in a statement."
    original: "Le service informatique de la Ville de Lausanne a détecté dimanche une attaque informatique, indique lundi la capitale vaudoise dans un communiqué."
    publisher: "swissinfo (Keystone-ATS)"
    source_url: "https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354"
verification: single-source-victim
sourcing_note: "Press relays of one city statement; the group's claim is not confirmed."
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
updates: []
migrated_from: null
---

The City of Lausanne's IT service detected a cyberattack on 27 December, and a crisis cell is analysing it with the cantonal cyber intervention force. lausanne.ch and the Velobox bike lockers were out the next day ([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).

The city names no actor and does not tie the site outage to the attack. A group calling itself Wasp claims to hold city data without saying what; no theft of residents' data is confirmed ([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).

**Defender takeaway:** nothing to act on yet, since no access route, actor or data theft is confirmed; watch for the city's updates.

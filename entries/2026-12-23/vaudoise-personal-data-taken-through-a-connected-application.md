---
schema: 1
kind: incident
title: "Vaudoise: personal data of customers and claimants taken through a connected application by attackers using AI agents"
headline: "Lausanne insurer Vaudoise: personal data taken by attackers using AI agents"
summary: >
  Vaudoise, a Lausanne insurer, said on 2026-12-22 that criminals using AI agents took personal data through an application connected to its systems. The data is mainly contact details, birth dates and policyholder numbers, plus some claims data and, per Le Matin, banking details; customer-area passwords were not taken and no victim count is given. It warns of phishing.
discovered_at: "2026-12-23T04:29:00Z"
updated_at: null
event_date: "2026-12-10"
run_id: 2026-12-23T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, ai-abuse]
regions: [switzerland]
sectors: [finance]
entities: ["incident:vaudoise-assurances-cyberattack-2026-12"]
techniques: [T1588.007]
affected_products: []
cves: []
sources:
  - url: "https://www.finanzwire.com/press-release/vaudoise-assurances-etr-la-vaudoise-assurances-confrontee-a-un-vol-de-donnees-gxDwG1VDlAS"
    publisher: "Vaudoise Assurances (press release)"
    date: "2026-12-22"
    role: primary
  - url: "https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498"
    publisher: "blue News (Keystone-SDA)"
    date: "2026-12-22"
    role: corroborating
  - url: "https://www.finews.ch/news/versicherungen/75179-serie-von-cyberangriffen-schweizer-finanzplatz-maerki-baumann-avaloq-und-abacus-vaudoise-datendiebstahl-kuenstliche-intelligenz"
    publisher: "finews.ch"
    date: "2026-12-22"
    role: corroborating
  - url: "https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233"
    publisher: "Le Matin"
    date: "2026-12-22"
    role: corroborating

closed_sources: []
evidence:
  - quote: "Cybercriminals who used artificial-intelligence agents extracted this data through an application connected to its systems. (translated from French)"
    original: "Des cybercriminels ayant utilisé des agents d’intelligence artificielle ont extrait ces données via une application connectée à ses systèmes."
    publisher: "Vaudoise Assurances (press release)"
    source_url: "https://www.finanzwire.com/press-release/vaudoise-assurances-etr-la-vaudoise-assurances-confrontee-a-un-vol-de-donnees-gxDwG1VDlAS"
  - quote: "Criminals used AI agents to take personal data through an application connected to the insurer's systems (translated from German)"
    original: "Kriminelle haben mithilfe von KI-Agenten über eine mit den Systemen des Versicherers verbundene Anwendung personenbezogene Daten entwendet."
    publisher: "blue News (Keystone-SDA), relaying Vaudoise"
verification: single-source-victim
sourcing_note: >
  The outlets relay the company's own release of 22 December (Le Matin also its questions and answers), so this is one source: Vaudoise on its own incident.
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
  - at: "2026-12-25T04:29:22Z"
    run_id: 2026-12-25T0355Z-intel
    type: improvement
    internal: true
    summary: >
      Made Vaudoise's own release of 22 December the primary source, with its statement on how the data
      was taken, and named it in the sourcing note.
    fields: [evidence, sources, sourcing_note]
migrated_from: null
---
Vaudoise says criminals used AI agents to take personal data through an application connected to its systems; after learning of the incident on 10 December it disabled the affected access, restored all systems and informed the authorities ([blue News, 2026-12-22](https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498)). The data is mainly names, addresses, e-mail addresses, phone numbers, birth dates and policyholder numbers of customers and injured parties, plus a limited amount of claims information ([finews.ch, 2026-12-22](https://www.finews.ch/news/versicherungen/75179-serie-von-cyberangriffen-schweizer-finanzplatz-maerki-baumann-avaloq-und-abacus-vaudoise-datendiebstahl-kuenstliche-intelligenz)); Le Matin also names former customers and insured persons and, citing the insurer's questions and answers, adds banking details ([Le Matin, 2026-12-22](https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233)).

**Exposure:** Vaudoise customers and injured parties and, per Le Matin, former customers and insured persons ([Le Matin, 2026-12-22](https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233)); the insurer warns of phishing and identity abuse and says people whose claims data was taken will be told by post in the coming days ([blue News, 2026-12-22](https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498)), and Le Matin reports a form on the insurer's website to check whether one is affected ([Le Matin, 2026-12-22](https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233)).

**Defender takeaway:** warn staff to treat messages about Vaudoise policies or claims with suspicion, and include applications connected to core systems in external-exposure reviews.

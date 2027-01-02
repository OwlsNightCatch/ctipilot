---
schema: 1
kind: incident
title: "EW Berikon: attack on an external service provider exposed utility customer data"
headline: "Berikon utility: customer data taken from an external service provider"
summary: >
  The commune of Berikon (Aargau) says a targeted attack on an external IT service provider of its electricity utility
  took customer and contact data. Power supply was never at risk.
discovered_at: "2026-12-29T04:39:40Z"
updated_at: null
event_date: "2026-12-23"
run_id: 2026-12-29T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, supply-chain]
regions: [switzerland]
sectors: [energy, public-sector]
entities:
  - incident:ew-berikon-service-provider-attack-2026-12
techniques: [T1213]
affected_products: []
cves: []
sources:
  - url: "https://www.berikon.ch/_rte/information/3100099"
    publisher: "Gemeinde Berikon"
    date: "2026-12-27"
    role: primary
  - url: "https://www.berikon.ch/_rte/information/3099892"
    publisher: "Gemeinde Berikon"
    date: "2026-12-23"
    role: corroborating
closed_sources: []
evidence:
  - quote: "An external service provider of the Berikon electricity utility was the victim of a targeted cyberattack."
    original: "Ein externer Dienstleister des Elektrizitätswerks Berikon ist Opfer eines gezielten Cyberangriffs geworden."
    publisher: "Gemeinde Berikon"
    source_url: "https://www.berikon.ch/_rte/information/3099892"
verification: single-source-victim
sourcing_note: "The commune's own notices; the provider and actor are not named."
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

A targeted attack on an external service provider of the Berikon electricity utility took e-mail directories with subject lines, user accounts with contact details and invoice data with amounts, due dates and payment status ([Gemeinde Berikon, 2026-12-23](https://www.berikon.ch/_rte/information/3099892)). As far as known, no bank details, card data or PDF invoices were taken, and power supply was never at risk; the commune asks recipients of its or the utility's invoices not to pay for now ([Gemeinde Berikon, 2026-12-27](https://www.berikon.ch/_rte/information/3100099)).

**Defender takeaway:** treat requests quoting real invoice data as possible fraud.

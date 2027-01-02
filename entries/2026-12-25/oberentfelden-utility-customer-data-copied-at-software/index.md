---
schema: 1
kind: incident
title: "Oberentfelden: customer data of the municipal utility copied in a cyberattack on its software provider"
headline: "Oberentfelden utility customer data copied at its software provider: watch for payment fraud"
summary: >
  The commune of Oberentfelden (AG) says a cyberattack on 21 December 2026 on the software provider of
  its technical utility (TBO) copied customer data, mainly customer and address data as far as known. The commune's and
  utility's own systems were not attacked. Customers are told to check payment IBANs and, as a precaution,
  to change their customer-portal password and the same password wherever else they use it.
discovered_at: "2026-12-25T04:33:00Z"
updated_at: null
event_date: "2026-12-21"
run_id: 2026-12-25T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, supply-chain]
regions: [switzerland]
sectors: [public-sector]
entities: ["incident:oberentfelden-tbo-software-provider-attack-2026-12"]
techniques: [T1213]
affected_products: []
cves: []
sources:
  - url: "https://www.oberentfelden.ch/_rte/information/3100051"
    publisher: "Gemeinde Oberentfelden"
    date: "2026-12-24"
    role: primary
closed_sources: []
evidence:
  - quote: "In the course of the cyberattack, however, TBO customer data was also copied. (translated from German)"
    original: "Im Zuge des Cyberangriffs wurden jedoch auch Kundendaten der TBO kopiert."
    publisher: "Gemeinde Oberentfelden"
verification: single-source-victim
sourcing_note: "The commune's own notice is the only account; it names neither the provider nor an actor or access vector."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

A cyberattack on 21 December 2026 on the software provider of Oberentfelden's technical utility (TBO) led to customer data, mainly customer and address data as far as known, being copied, while the commune's and TBO's own IT were not attacked ([Gemeinde Oberentfelden, 2026-12-24](https://www.oberentfelden.ch/_rte/information/3100051)).

**Exposure:** TBO customers; the utility will write to all active ones by post ([Gemeinde Oberentfelden, 2026-12-24](https://www.oberentfelden.ch/_rte/information/3100051)).

**Defender takeaway:** Be wary of unusual payment or data requests, check any IBAN against the commune's official account, and change the customer-portal password as a precaution, plus any other account that uses the same one ([Gemeinde Oberentfelden, 2026-12-24](https://www.oberentfelden.ch/_rte/information/3100051)).

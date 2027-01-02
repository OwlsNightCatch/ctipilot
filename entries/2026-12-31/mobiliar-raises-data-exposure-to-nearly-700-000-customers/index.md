---
schema: 1
kind: incident
title: "Mobiliar raises the data exposure from its early-December attack to nearly 700,000 customers"
headline: "Mobiliar: attackers accessed data of nearly 700,000 customers, expect targeted phishing"
summary: >
  Swiss insurer Mobiliar now puts the customers whose data attackers could view at nearly 700,000,
  up from more than 10,000. Names, customer numbers and e-mail addresses were exposed, in some cases also contract and claims documents.
discovered_at: "2026-12-31T04:43:00Z"
updated_at: null
event_date: "2026-12-30"
run_id: 2026-12-31T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, phishing]
regions: [switzerland]
sectors: [finance]
entities: ["incident:mobiliar-cyberattack-2026-12"]
techniques: [T1190]
affected_products: []
cves: []
sources:
  - url: "https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538"
    publisher: "cash.ch (AWP)"
    date: "2026-12-30"
    role: primary
  - url: "https://www.srf.ch/news/wirtschaft/nach-cyberangriff-mobiliar-ruft-ihre-kunden-zur-vorsicht-auf"
    publisher: "SRF"
    date: "2026-12-30"
    role: corroborating
  - url: "https://www.netzwoche.ch/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff"
    publisher: "Netzwoche"
    date: "2026-12-11"
    role: corroborating
closed_sources: []
evidence:
  - quote: "ungewöhnliche Zugriffe auf eine technische Schnittstelle zur Kundenidentifikation festgestellt"
    publisher: "cash.ch (AWP)"
    source_url: "https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538"
verification: single-source
sourcing_note: "The reports rest on Mobiliar's own statements; the company release itself was not available."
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

Unknown attackers accessed a technical interface Mobiliar uses to identify customers in early December. The insurer now says nearly 700,000 customers are affected ([cash.ch, 2026-12-30](https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538)), up from the more than 10,000 it gave at first ([Netzwoche, 2026-12-11](https://www.netzwoche.ch/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff)): on current knowledge, names, customer numbers and e-mail addresses could be viewed, in some cases also contract and claims documents, but not passwords ([cash.ch, 2026-12-30](https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538)). Mobiliar does not know who is behind the attack and warns of forged e-mails and text messages ([SRF, 2026-12-30](https://www.srf.ch/news/wirtschaft/nach-cyberangriff-mobiliar-ruft-ihre-kunden-zur-vorsicht-auf)). Its digital customer services remain restricted ([cash.ch, 2026-12-30](https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538)).

**Defender takeaway:** expect targeted phishing that cites Mobiliar policy or claim details against staff and residents, and tell helpdesks to verify such messages through known contacts.

---
schema: 1
kind: incident
title: "Abacus Research AG, ERP supplier to Swiss municipalities, confirms a ransomware attack it stopped before encryption and stolen contact data"
headline: "Abacus says a ransomware attack it stopped before encryption accompanied its 2026-12-09 intrusion; no ransom paid"
summary: >
  Abacus Research AG, the eastern Swiss ERP vendor that counted about 570 Swiss municipalities and cities and six cantonal administrations among its customers in its figures for 2021, said on 2026-12-14 that the attack it reported on 2026-12-09 was accompanied by a ransomware attack whose encryption it prevented, that it faced a ransom demand and paid none, and that its mail server was attacked and contact information of its staff and sales partners taken. It says Abacus ERP customer systems are not affected and, to its present knowledge, no customer data was taken.
discovered_at: "2026-12-20T15:57:44Z"
updated_at: null
event_date: "2026-12-09"
run_id: 2026-12-20T1406Z-audit
priority: notable
immediate_action: null
tags: [ransomware, supply-chain, data-breach]
regions: [switzerland]
sectors: [technology, public-sector]
entities: ["incident:abacus-research-cyberattack-2026-12"]
techniques: [T1486, T1657, T1114]
affected_products: []
cves: []
sources:
  - url: "https://www.abacus.ch/cyberangriff"
    publisher: "Abacus Research AG (incident notices of 2026-12-09 to 2026-12-14)"
    date: "2026-12-14"
    role: primary
  - url: "https://www.itreseller.ch/Artikel/106804/Cyberangriff_auf_Abacus_E-Business-_und_EDI-Dienste_bleiben_offline.html"
    publisher: "IT Reseller"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.netzwoche.ch/news/2022-02-15/abacus-vergroessert-kundenstamm-im-bereich-oeffentlicher-verwaltungen"
    publisher: "Netzwoche"
    date: "2022-02-15"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The attack was accompanied by a ransomware attack. (translated from German)"
    original: "Der Angriff war begleitet von einem Ransomware-Angriff."
    publisher: "Abacus Research AG (incident notices of 2026-12-09 to 2026-12-14)"
    source_url: "https://www.abacus.ch/cyberangriff"
  - quote: "However, contact information of Abacus employees and of its sales partners has been taken. (translated from German)"
    original: "Es sind jedoch Kontaktinformationen von Mitarbeitenden der Abacus und ihrer Vertriebspartner entwendet worden."
    publisher: "Abacus Research AG (incident notices of 2026-12-09 to 2026-12-14)"
    source_url: "https://www.abacus.ch/cyberangriff"
verification: single-source-victim
sourcing_note: >
  Every statement about the attack is Abacus's own, from its incident page, which IT Reseller relays in part, and Abacus does not say what its AI-supported label rests on. The customer figures are Abacus's own for 2021 as Netzwoche reported them, with no current count in any source.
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
updates: []
---

Abacus Research AG said in its first notice on 2026-12-09 that an AI-supported cyberattack on the company was under way, that it had informed the Federal Office for Cyber Security (BACS) and the Federal Data Protection and Information Commissioner, that a number of internal servers had been taken off the network, and that customers were affected only in its e-business and EDI services for the automated exchange of documents between business partners, not in the Abacus ERP software ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)). A notice of 2026-12-14 added that the company's mail server had been attacked too: because it was monitored only a few e-mails left, but contact information of Abacus employees and of its sales partners was taken ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)). The closing notice the same evening says the attack was accompanied by a ransomware attack, that the alarm in the night of Wednesday 2026-12-09 and a quick internal reaction prevented the encryption of its servers, and that Abacus faced a ransom demand and paid no ransom ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)). Abacus says that to its present knowledge no customer data was taken and that it rebuilt the EDI and e-business services in a new environment under round-the-clock monitoring by its security operations centre, reinforced by an external team ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)); customers' ERP software, the Abacus mobile apps and the AbaClock time recording are not affected ([IT Reseller, 2026-12-11](https://www.itreseller.ch/Artikel/106804/Cyberangriff_auf_Abacus_E-Business-_und_EDI-Dienste_bleiben_offline.html)). The notices name no access vector and no actor. The ground for public bodies is the supply chain: by Abacus's figures for 2021, its customers included about 570 municipalities and cities and six cantonal administrations ([Netzwoche, 2022-02-15](https://www.netzwoche.ch/news/2022-02-15/abacus-vergroessert-kundenstamm-im-bereich-oeffentlicher-verwaltungen)).

**Exposure:** municipalities, cantons and firms that exchange invoices or orders through Abacus's EDI and e-business services, and Abacus's sales partners, whose contact information Abacus says was taken ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)).

**Defender takeaway:** no change for Abacus ERP installations on the vendor's statement that customer systems are not affected; an Abacus customer or partner firm should confirm through a known channel any unexpected request that arrives in the name of Abacus staff or an Abacus sales partner, since their contact information is in the attacker's hands ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)).

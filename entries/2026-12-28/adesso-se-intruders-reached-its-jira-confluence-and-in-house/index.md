---
schema: 1
kind: incident
title: "adesso SE: intruders reached Mobile Solutions' Jira, Confluence and in-house access-rights tool Aurum; customers being notified"
headline: "adesso, an IT supplier with a Swiss federal portal contract, reports an intrusion into project tools"
summary: >
  German IT services group adesso reports an attack on the Jira, Confluence and access-rights tool Aurum of its Mobile Solutions unit, detected on 21 December 2026. Customers are being notified; no source says its Swiss subsidiary is affected.
discovered_at: "2026-12-28T04:41:40Z"
updated_at: null
event_date: "2026-12-21"
run_id: 2026-12-28T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, supply-chain]
regions: [dach]
sectors: [technology]
entities: ["incident:adesso-project-tools-cyberattack-2026-12"]
techniques: [T1213]
affected_products: []
cves: []
sources:
  - url: "https://www.adesso.de/de/news/presse/adesso-informiert-ueber-sicherheitsvorfall-im-zusammenhang-mit-projekt-tools.jsp"
    publisher: "adesso SE"
    date: "2026-12-24"
    role: primary
  - url: "https://www.adesso.de/en/news/presse/easygov-2-0-adesso-awarded-seco-contract-to-revamp-the-digital-administration-portal-for-swiss-businesses.jsp"
    publisher: "adesso SE (EasyGov contract release)"
    date: "2026-09-01"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Which specific data was accessed and exfiltrated, and to what extent, is under ongoing forensic review (translated from German)"
    original: "Welche konkreten Daten und in welchem Umfang abgerufen und abgeflossen sind, sind Gegenstand aktueller forensischer Prüfung"
    publisher: "adesso SE"
    source_url: "https://www.adesso.de/de/news/presse/adesso-informiert-ueber-sicherheitsvorfall-im-zusammenhang-mit-projekt-tools.jsp"
verification: single-source-victim
sourcing_note: "adesso's own releases carry the facts."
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

adesso's IT detected on 21 December 2026 an attack on its Mobile Solutions unit's Jira, Confluence and access-rights tool Aurum; preliminary log analysis points to first activity on 18 December, and the data taken is under review ([adesso, 2026-12-24](https://www.adesso.de/de/news/presse/adesso-informiert-ueber-sicherheitsvorfall-im-zusammenhang-mit-projekt-tools.jsp)). According to adesso, its internal systems and the project-management instances of its other business units are not affected, and affected customers and staff have been and are being notified ([adesso, 2026-12-24](https://www.adesso.de/de/news/presse/adesso-informiert-ueber-sicherheitsvorfall-im-zusammenhang-mit-projekt-tools.jsp)).

adesso Schweiz AG was awarded the State Secretariat for Economic Affairs' contract for the EasyGov 2.0 business portal ([adesso, 2026-09-01](https://www.adesso.de/en/news/presse/easygov-2-0-adesso-awarded-seco-contract-to-revamp-the-digital-administration-portal-for-swiss-businesses.jsp)); no source links that work to this incident.

**Defender takeaway:** if your accounts, documents or project spaces sat in adesso Mobile Solutions' Jira, Confluence or Aurum, ask which data was taken and rotate credentials or access tokens stored there.

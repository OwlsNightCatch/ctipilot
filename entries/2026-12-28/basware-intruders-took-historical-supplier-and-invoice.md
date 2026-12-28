---
schema: 1
kind: incident
title: "Basware: invoice-processing provider breached; customers' supplier and invoice records, which may include bank details, taken or exposed"
headline: "Basware breach: supplier and invoice records taken or exposed; verify bank-detail changes by known contact"
summary: >
  Invoice-processing provider Basware told customers that an unauthorised party accessed its systems between 15 and 21 December 2026. Islington Council says its supplier and invoice records, possibly with bank details, were taken; Equans Belux that data may have been exposed. Verify payment-change requests independently.
discovered_at: "2026-12-28T04:42:08Z"
updated_at: null
event_date: "2026-12-15"
run_id: 2026-12-28T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, supply-chain]
regions: [europe]
sectors: [technology, public-sector]
entities: ["incident:basware-data-breach-2026-12"]
techniques: [T1213]
affected_products: []
cves: []
sources:
  - url: "https://www.islington.gov.uk/about-the-council/cyber-security/information-for-suppliers-on-data-security-incident"
    publisher: "Islington Council"
    date: "2026-12-24"
    role: primary
  - url: "https://www.equans.be/en/basware-security-incident"
    publisher: "Equans Belux"
    date: "2026-12-24"
    role: corroborating
  - url: "https://www.ramirent.com/stories/security-incident-at-our-service-provider-basware/"
    publisher: "Ramirent"
    date: "2026-12-22"
    role: corroborating
  - url: "https://basware.com/en/why-basware/customers/rhatische-bahn"
    publisher: "Basware"
    date: null
    role: corroborating
closed_sources: []
evidence:
  - quote: "Basware has confirmed that supplier and invoice information relating to Islington Council was taken from its systems."
    publisher: "Islington Council"
    source_url: "https://www.islington.gov.uk/about-the-council/cyber-security/information-for-suppliers-on-data-security-incident"
  - quote: "According to Basware, an unauthorised third party gained access to its systems between 15 and 21 December 2026."
    publisher: "Equans Belux"
    source_url: "https://www.equans.be/en/basware-security-incident"
verification: single-source-victim
sourcing_note: "No public Basware statement was found; every account relays what Basware told its customers."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
surface_hit: false
actions:
  - "If your organisation uses or has used Basware for incoming or outgoing invoices, ask which records and user accounts are affected, decide whether to suspend any integration, and verify every bank-detail change, even one quoting genuine invoice details, through an independently known contact."
updates: []
migrated_from: null
---

According to Basware as relayed by Equans Belux, an unauthorised third party accessed its systems between 15 and 21 December 2026 ([Equans Belux, 2026-12-24](https://www.equans.be/en/basware-security-incident)), and Islington Council says Basware confirmed that historical supplier and invoice records relating to the council, which may include names, contact details and bank account information, were taken ([Islington Council, 2026-12-24](https://www.islington.gov.uk/about-the-council/cyber-security/information-for-suppliers-on-data-security-incident)). Ramirent listed supplier, invoice and user-account data as possibly affected; its 24.12.2026 update says Basware confirmed only a very limited amount was, with no sign of misuse ([Ramirent, 2026-12-22](https://www.ramirent.com/stories/security-incident-at-our-service-provider-basware/)). Equans disconnected its systems from Basware as a precaution ([Equans Belux, 2026-12-24](https://www.equans.be/en/basware-security-incident)).

Basware's own customer case study, which describes a 2019 rollout, presents Rhätische Bahn as a user of its invoice automation; nothing says RhB is affected ([Basware](https://basware.com/en/why-basware/customers/rhatische-bahn)).

**Exposure:** suppliers and customers whose data passed through a Basware user's invoicing.

---
schema: 1
kind: incident
title: "Datasport: attackers copied online registrations and the myDS athlete database"
headline: "Datasport: about 100,000 registrations and over 1M athlete entries copied"
summary: >
  Datasport, a Swiss sports-event registration service, says attackers copied about 100,000 online registrations and
  a database of over one million athletes on 28 December 2026. Some IBANs were copied.
discovered_at: "2026-12-29T04:39:40Z"
updated_at: null
event_date: "2026-12-28"
run_id: 2026-12-29T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach]
regions: [switzerland]
sectors: [technology]
entities:
  - incident:datasport-cyberattack-2026-12
techniques: [T1190, T1213]
affected_products: []
cves: []
sources:
  - url: "https://datasport.com/en/cyberangriff"
    publisher: "Datasport"
    date: "2026-12-28"
    role: primary
closed_sources: []
evidence:
  - quote: "The attackers gained access to the platform organisers use to handle their online registrations, and to the myDS athlete database."
    publisher: "Datasport"
    source_url: "https://datasport.com/en/cyberangriff"
verification: single-source-victim
sourcing_note: "Datasport's own incident page."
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

On 28 December 2026, attackers copied about 100,000 online registrations and the myDS athlete database with more than one million entries: names, birth dates, contact and registration data, and for some participants the IBAN ([Datasport, 2026-12-28](https://datasport.com/en/cyberangriff)).

Card data and logins are not affected. Datasport says it closed the vulnerability and reported the incident to the Federal Data Protection and Information Commissioner ([Datasport, 2026-12-28](https://datasport.com/en/cyberangriff)).

**Defender takeaway:** Warn staff who entered races that convincing e-mails, texts and calls quoting real registration data may follow; verify payment or login requests through a known channel.

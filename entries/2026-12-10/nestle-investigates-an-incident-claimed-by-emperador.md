---
schema: 1
kind: incident
title: "Nestlé investigates a cybersecurity incident claimed by Emperador and The Cabal, with Entra ID directory records in both samples"
headline: "Nestlé is investigating an incident two extortion groups claim; leaked samples hold Entra ID directory records"
summary: >
  Nestlé said, in a statement reported on 2026-12-08, that it is investigating indications of a cybersecurity incident after Emperador and The Cabal both listed it; BleepingComputer reviewed samples from both and found matching Microsoft Entra ID user records, internal employees and external guest accounts included. Nestlé has not confirmed data theft or said how the incident occurred.
discovered_at: "2026-12-10T04:51:22Z"
updated_at: null
event_date: "2026-12-08"
run_id: 2026-12-10T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach]
regions: [switzerland]
sectors: [manufacturing]
entities: ["actor:emperador", "actor:the-cabal", "incident:nestle-cybersecurity-incident-2026-12"]
techniques: [T1657]
affected_products: ["Microsoft Entra ID"]
cves: []
sources:
  - url: "https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/"
    publisher: "BleepingComputer"
    date: "2026-12-08"
    role: primary
  - url: "https://www.finanzen.ch/nachrichten/aktien/nestle-aktie-tiefer-unternehmen-untersucht-mutmasslichen-cyberangriff-1036831546"
    publisher: "finanzen.ch (Dow Jones)"
    date: "2026-12-08"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Nestlé is currently investigating indications of a cybersecurity incident"
    publisher: "Nestlé (via BleepingComputer)"
    source_url: "https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/"
verification: multi-source
sourcing_note: >
  Nestlé's confirmation reaches the entry through BleepingComputer and Dow Jones; the contents of the data are the groups' claims, checked by BleepingComputer against samples.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 3
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

Nestlé, the Swiss food and beverage group, told BleepingComputer it is investigating indications of a cybersecurity incident with third-party experts and has identified no impact on operations ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)); Dow Jones reports the same external investigation ([finanzen.ch (Dow Jones), 2026-12-08](https://www.finanzen.ch/nachrichten/aktien/nestle-aktie-tiefer-unternehmen-untersucht-mutmasslichen-cyberangriff-1036831546)). Emperador listed it with an $80 million demand and claims 51 GB, including Microsoft Entra ID records, and The Cabal claims an archive of 987,400 Entra ID directory records; BleepingComputer reviewed samples from both and found matching user records, with identical account identifiers, names, email addresses, job titles and departments, for internal employees and for external guest accounts ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)). It cannot say whether the groups are connected, took the data from a common third party or breached Nestlé independently, and Nestlé has not confirmed data theft or said how the incident occurred ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).

**Exposure:** the relevance for a Swiss public body is the directory: records of external guest accounts hold the names, titles and departments of partner staff, so the guest accounts of an organization whose staff hold them in Nestlé's tenant may be among the records the groups claim ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).

**Defender takeaway:** no change to controls unless your staff hold guest accounts at Nestlé; then expect targeted phishing that uses their names, titles and departments, and ask your Nestlé contact whether those accounts were in the affected directory ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).

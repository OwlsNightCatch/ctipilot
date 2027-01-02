---
schema: 1
kind: incident
title: "Nestlé investigates a cybersecurity incident claimed by Emperador and The Cabal, with Entra ID directory records in both samples"
headline: "Nestlé is investigating an incident two extortion groups claim; leaked samples hold Entra ID directory records"
summary: >
  Nestlé said, in a statement reported on 2026-12-08, that it is investigating indications of a cybersecurity incident after Emperador and The Cabal both listed it; BleepingComputer reviewed samples from both and found matching Microsoft Entra ID user records, internal employees and external guest accounts included. Nestlé's statement of 2026-12-10 confirms that unauthorised third parties accessed certain company data and says preliminary findings point, among other things, to information on employees and certain consumer and business-partner data, and does not say how; BleepingComputer reads it as confirming theft, while Inside IT notes that Nestlé does not explicitly confirm that data left the company.
discovered_at: "2026-12-10T04:51:22Z"
updated_at: "2026-12-11T04:46:46Z"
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
  - url: "https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210"
    publisher: "Inside IT"
    date: "2026-12-10"
    role: corroborating
  - url: "https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/"
    publisher: "BleepingComputer"
    date: "2026-12-10"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Nestlé is currently investigating indications of a cybersecurity incident"
    publisher: "Nestlé (via BleepingComputer)"
    source_url: "https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/"
verification: multi-source
sourcing_note: >
  Nestlé's statements are known through BleepingComputer, Inside IT and Dow Jones, and the first two read the statement of 2026-12-10 differently on whether data left the company; the contents of the data are the groups' claims, checked by BleepingComputer against samples.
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
updates:
  - at: "2026-12-11T04:46:46Z"
    run_id: 2026-12-11T0355Z-intel
    type: update
    summary: >
      Nestlé's statement of 2026-12-10 confirms unauthorised access to certain company data and says
      preliminary findings point, among other things, to employee, consumer and business-partner
      information. BleepingComputer reads it as confirming theft while Inside IT says Nestlé does not
      explicitly confirm a data outflow, and the statement names no vector or link to the two groups.
    fields: [body, sources, sourcing_note, summary]
migrated_from: null
---

Nestlé, the Swiss food and beverage group, told BleepingComputer it is investigating indications of a cybersecurity incident with third-party experts and has identified no impact on operations ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)); Dow Jones reports the same external investigation ([finanzen.ch (Dow Jones), 2026-12-08](https://www.finanzen.ch/nachrichten/aktien/nestle-aktie-tiefer-unternehmen-untersucht-mutmasslichen-cyberangriff-1036831546)). Emperador listed it with an $80 million demand and claims 51 GB, including Microsoft Entra ID records, and The Cabal claims an archive of 987,400 Entra ID directory records; BleepingComputer reviewed samples from both and found matching user records, with identical account identifiers, names, email addresses, job titles and departments, for internal employees and for external guest accounts ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)). It cannot say whether the groups are connected, took the data from a common third party or breached Nestlé independently, and Nestlé had not confirmed data theft or said how the incident occurred as of 2026-12-08 ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).

**Exposure:** the relevance for a Swiss public body is the directory: records of external guest accounts hold the names, titles and departments of partner staff, so the guest accounts of an organization whose staff hold them in Nestlé's tenant may be among the records the groups claim ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).

**Defender takeaway:** no change to controls unless your staff hold guest accounts at Nestlé; then expect targeted phishing that uses their names, titles and departments, and ask your Nestlé contact whether those accounts were in the affected directory ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).

## Update — 2026-12-11T04:46:46Z

Nestlé's statement of 2026-12-10, as Inside IT reports it (translated from German), says unauthorised third parties accessed certain company data, and that preliminary findings point, among other things, to information on employees and certain data of consumers and business partners ([Inside IT, 2026-12-10](https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210)). BleepingComputer reads the company's latest update as confirming that data was stolen ([BleepingComputer, 2026-12-10](https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/)), while Inside IT notes that Nestlé does not explicitly confirm a data outflow ([Inside IT, 2026-12-10](https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210)) and that the statement does not say whether the incident is connected to the activities of the two groups ([Inside IT, 2026-12-10](https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210)). BleepingComputer reports that Nestlé has not attributed the attack, disclosed the number of affected individuals or shared how the hackers gained initial access ([BleepingComputer, 2026-12-10](https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/)).

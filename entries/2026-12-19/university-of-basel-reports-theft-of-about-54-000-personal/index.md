---
schema: 1
kind: incident
title: "University of Basel reports theft of about 54,000 personal data records from its UNIverse research portal"
headline: "University of Basel: about 54,000 personal records stolen from the UNIverse research portal; actor unknown"
summary: >
  The University of Basel says a cyberattack detected on Thursday 2026-12-17 affects only its UNIverse research portal so far, and that about 54,000 personal data records, including private phone numbers and e-mail addresses, were stolen. It blocked access to the portal and opened an investigation; the actor and whether the data was published are unknown, and no vector is reported. Phishing by e-mail, text and phone is the stated risk.
discovered_at: "2026-12-19T04:45:18Z"
updated_at: null
event_date: "2026-12-17"
run_id: 2026-12-19T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, phishing]
regions: [switzerland]
sectors: [education, public-sector]
entities: ["incident:university-of-basel-universe-portal-data-theft-2026-12"]
techniques: []
affected_products: []
cves: []
sources:
  - url: "https://onlinereports.ch/a/cyberangriff-auf-uni-basel-hacker-stehlen-54-000-datensaetze"
    publisher: "OnlineReports"
    date: "2026-12-18"
    role: primary
  - url: "https://www.blick.ch/fr/suisse/universite-de-bale-54000-enregistrements-derobes/1jcmdlk"
    publisher: "ATS via Blick"
    date: "2026-12-18"
    role: corroborating
closed_sources: []
evidence:
  - quote: "About 54,000 personal data records were stolen, including private phone numbers and e-mail addresses. (translated from German)"
    original: "Rund 54'000 Personendatensätze wurden entwendet, darunter auch private Telefonnummern und E-Mail-Adressen."
    publisher: "OnlineReports"
    source_url: "https://onlinereports.ch/a/cyberangriff-auf-uni-basel-hacker-stehlen-54-000-datensaetze"
verification: single-source-victim
sourcing_note: >
  Both articles relay the university's own statement of 2026-12-18, which was not reachable on 2026-12-19, so the record count and the scope limited to UNIverse are the university's claims as reported. Neither article says how the attackers got in, who they are or which groups of people the records concern.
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
migrated_from: null
---

The University of Basel says it detected a cyberattack on the Thursday before the reports of 2026-12-18, at 23:42, and that, so far, only its UNIverse research portal is affected, from which about 54,000 personal data records were stolen, among them private phone numbers and e-mail addresses ([OnlineReports, 2026-12-18](https://onlinereports.ch/a/cyberangriff-auf-uni-basel-hacker-stehlen-54-000-datensaetze); [ATS via Blick, 2026-12-18](https://www.blick.ch/fr/suisse/universite-de-bale-54000-enregistrements-derobes/1jcmdlk)). It blocked access to the portal, opened an investigation and informed the Federal Office for Cybersecurity and the cantonal data-protection authority; who is behind the attack and whether the data was published are unknown ([OnlineReports, 2026-12-18](https://onlinereports.ch/a/cyberangriff-auf-uni-basel-hacker-stehlen-54-000-datensaetze); [ATS via Blick, 2026-12-18](https://www.blick.ch/fr/suisse/universite-de-bale-54000-enregistrements-derobes/1jcmdlk)), and the university tells those concerned to be wary of fraudulent e-mails, texts and calls ([OnlineReports, 2026-12-18](https://onlinereports.ch/a/cyberangriff-auf-uni-basel-hacker-stehlen-54-000-datensaetze)).

**Defender takeaway:** a cantonal university or public body with a separate research or web portal holding contact data is a data-theft target in its own right, so expect e-mail, text and phone lures in its name that quote real contact details and brief staff and the people concerned before they arrive; the sources give no vector to hunt for.

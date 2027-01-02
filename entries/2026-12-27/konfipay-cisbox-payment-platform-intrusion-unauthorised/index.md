---
schema: 1
kind: incident
title: "konfipay (cisbox) payment platform intrusion: unauthorised payments reported, EBICS access to be treated as compromised"
headline: "konfipay: intruders had access from 17 December and submitted some unauthorised payments, report says"
summary: >
  Intruders reached the konfipay EBICS payment platform from 17 December and submitted unauthorised payments in some cases, BornCity reports from a cisbox customer e-mail. Customers are told to treat EBICS access as compromised.
discovered_at: "2026-12-27T04:34:00Z"
updated_at: null
event_date: "2026-12-17"
run_id: 2026-12-27T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, cloud]
regions: [dach, switzerland]
sectors: [finance]
entities: ["incident:konfipay-cisbox-2026-12", "product:cisbox-konfipay"]
techniques: [T1657]
affected_products: ["cisbox konfipay"]
cves: []
sources:
  - url: "https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/"
    publisher: "BornCity"
    date: "2026-12-25"
    role: primary
  - url: "https://s-edv.com/news/konfipay-sicherheitsvorfall-dezember-2026-ebics-konten-pruefen"
    publisher: "S-EDV"
    date: "2026-12-26"
    role: corroborating
  - url: "https://www.cisbox.com/konfipay/"
    publisher: "cisbox (product page)"
    date: "2025-03-11"
    role: corroborating
closed_sources: []
evidence:
  - quote: "From 17 December 2026, unauthorised persons gained access to parts of the platform, retrieved data and in individual cases submitted unauthorised payments. (translated from German)"
    original: "Unbefugte haben sich ab dem 17. Dezember 2026 Zugriff auf Teile der Plattform verschafft, Daten abgerufen und in Einzelfällen nicht autorisierte Zahlungen eingereicht."
    publisher: "BornCity (relaying a cisbox customer e-mail)"
    source_url: "https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/"
verification: single-source
sourcing_note: >
  The intrusion details rest on one cisbox customer e-mail relayed by BornCity; the operator's status page confirms an incident, shutdown and investigation, not the period, EBICS or payment details, as S-EDV reads it.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: C
  credibility: 3
watchlist_hit: false
actions:
  - "If your organisation pays through konfipay: check every transaction and open order on connected bank and PayPal accounts since 17 December, report unauthorised payments to the bank, set up EBICS access anew and delete linked PayPal API keys."
updates:
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: improvement
    internal: true
    summary: >
      The data named are the names and e-mail addresses of users, not login names.
    fields: [body]
migrated_from: null
---

A cisbox customer e-mail, relayed by BornCity, says unauthorised parties had access to parts of the konfipay payment platform from 17 December, retrieved data and in some cases submitted unauthorised payments. The company took konfipay offline on 23 December, blocked the abused access, began exchanging EBICS keys and informed the banks and the Baden-Württemberg state criminal police. The data named is users' names and e-mail addresses, bank details and EBICS access, which cisbox treats as compromised; payment data may also be affected ([BornCity, 2026-12-25](https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/)). The operator's status notice of 25 December confirms a security incident, a precautionary shutdown and an investigation, but S-EDV says it does not confirm the period, EBICS or payment details ([S-EDV, 2026-12-26](https://s-edv.com/news/konfipay-sicherheitsvorfall-dezember-2026-ebics-konten-pruefen)). No source states how the intruders got in.

**Exposure:** konfipay customers. cisbox's product page, as of 27 December, lists Swiss and Liechtenstein banks among those integrated ([cisbox, 2025-03-11](https://www.cisbox.com/konfipay/)). BornCity notes that konfipay processes data on customers' behalf, so an affected customer may have its own notification duty (Art. 33 GDPR, 72 hours from awareness) ([BornCity, 2026-12-25](https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/)).

**Defender takeaway:** submit urgent payments directly at the bank after checking konfipay did not already execute them, and expect impersonation of konfipay, cisbox or your bank ([BornCity, 2026-12-25](https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/)). S-EDV also advises halting ERP and accounting runs into konfipay, so orders do not pile up ([S-EDV, 2026-12-26](https://s-edv.com/news/konfipay-sicherheitsvorfall-dezember-2026-ebics-konten-pruefen)).

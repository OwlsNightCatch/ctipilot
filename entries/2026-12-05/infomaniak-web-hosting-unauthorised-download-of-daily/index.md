---
schema: 1
kind: incident
title: "Infomaniak web hosting: unauthorised download of daily database backups of hosted sites detected on 2026-12-04, listed per customer as potentially downloaded"
headline: "Infomaniak: unauthorised download of hosted-site database backups detected 2026-12-04, theft per copy not established"
summary: >
  Infomaniak, the Geneva hosting provider, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the storage space holding the daily copies of web-hosting databases, and Fuites Infos reports the e-mail lists for each customer the databases whose copies were potentially downloaded. Fuites Infos gives no number of customers and no date for the intrusion, and no source names an access vector, an actor or a Swiss public body among the affected.
discovered_at: "2026-12-05T04:47:25Z"
updated_at: null
event_date: "2026-12-04"
run_id: 2026-12-05T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, supply-chain]
regions: [switzerland]
sectors: [technology]
entities: ["incident:infomaniak-webhosting-database-backup-download-2026-12", "product:infomaniak-web-hosting"]
techniques: [T1530]
affected_products: ["Infomaniak Web Hosting"]
cves: []
sources:
  - url: "https://fuitesinfos.fr/article/2026-12-04-infomaniak"
    publisher: "Fuites Infos (relays Infomaniak's customer e-mail of 2026-12-04)"
    date: "2026-12-05"
    role: primary
  - url: "https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj"
    publisher: "French Breaches (relays the same customer notification)"
    date: "2026-12-04"
    role: corroborating
closed_sources: []
evidence: []
verification: single-source-victim
sourcing_note: >
  The only assessor is the victim: Infomaniak's customer e-mail of 2026-12-04, whose full text neither outlet reproduces and which Fuites Infos and French Breaches both relay, so two outlets carry one account. Neither outlet dates the intrusion itself (both give 2026-12-04 as the day Infomaniak detected it and notified customers) or reports an access vector, the actor or a customer count, and French Breaches' list of data fields is its own description of what such databases can hold.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: C
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the protected storage space that holds the daily copies of web-hosting databases, and says it blocked the access and corrected the origin of the problem (translated from French) ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). The e-mail lists for each customer the databases whose copies were potentially downloaded, so actual theft of each copy is not established ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)).

**Exposure:** a Swiss body whose website or application runs on Infomaniak web hosting, which French Breaches says offers its services to public institutions in France, Switzerland and Belgium (translated from French) ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)). The customer e-mail names the affected databases per customer, so the e-mail each customer received shows whether a site is concerned ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)).

**Defender takeaway:** for every database the notice lists, treat its contents as readable by a third party until Infomaniak says otherwise: reset the passwords of accounts stored in it and rotate any credential the site keeps in the database, since a copy of a database holds whatever the site stores in it. French Breaches says that, depending on the site, such databases can hold names, contact details, hashed passwords and order histories ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)).

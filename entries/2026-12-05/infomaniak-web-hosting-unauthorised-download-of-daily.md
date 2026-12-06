---
schema: 1
kind: incident
title: "Infomaniak web hosting: unauthorised download of daily database backups of hosted sites detected on 2026-12-04, listed per customer as potentially downloaded"
headline: "Infomaniak: fewer than 0.2 % of customers potentially hit by a hosted-site database backup download, detected 2026-12-04"
summary: >
  Infomaniak, the Geneva hosting provider, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the storage space holding the daily copies of web-hosting databases, and Fuites Infos reports the e-mail lists for each customer the databases whose copies were potentially downloaded. Infomaniak's status entry of 2026-12-05 says fewer than 0.2 % of all its customers are potentially affected, that it replaced the security keys concerned and fixed the flaw behind the download, and that customers who did not receive the e-mail are not concerned, and no source names an access vector, an actor, the access period or a Swiss public body among the affected.
discovered_at: "2026-12-05T04:47:25Z"
updated_at: "2026-12-06T04:19:02Z"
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
  - url: "https://infomaniakstatus.com/fr/l1jPWM4PEW"
    publisher: "Infomaniak (service status page)"
    date: "2026-12-05"
    role: primary
  - url: "https://fuitesinfos.fr/article/2026-12-04-infomaniak"
    publisher: "Fuites Infos (relays Infomaniak's customer e-mail of 2026-12-04)"
    date: "2026-12-05"
    role: corroborating
  - url: "https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj"
    publisher: "French Breaches (relays the same customer notification)"
    date: "2026-12-04"
    role: corroborating
  - url: "https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/"
    publisher: "DPO Partage"
    date: "2026-12-05"
    role: corroborating
closed_sources: []
evidence: []
verification: single-source-victim
sourcing_note: >
  The only assessor is the victim: Infomaniak's status entry of 2026-12-05 and its customer e-mail of 2026-12-04, which Fuites Infos and French Breaches relay without its full text. None of them dates the intrusion itself (Infomaniak gives 2026-12-04 as the day it detected the download), names an access vector or the actor, or gives an absolute customer count, and French Breaches' list of data fields is its own description of what such databases can hold.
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
updates:
  - at: "2026-12-06T04:19:02Z"
    run_id: 2026-12-06T0355Z-intel
    type: update
    summary: >
      Infomaniak's own status entry of 2026-12-05 says fewer than 0.2 % of all its customers are
      potentially affected by the download of hosted-site database backups, that it replaced the security
      keys concerned and fixed the flaw behind it, and that a customer without its e-mail of 4 December is
      not concerned. It names no vector, actor or access period.
    fields: [body, classification, headline, sources, sourcing_note, summary]
migrated_from: null
---

Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the protected storage space that holds the daily copies of web-hosting databases (translated from French) ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). Its status entry of 2026-12-05 says the download covered part of the database backup copies of customers' websites, that fewer than 0.2 % of all its customers are potentially affected, and that it blocked access at once, replaced the security keys concerned, strengthened backup protection, identified and fixed the flaw behind the download and involved external specialists (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). The e-mail lists for each customer the databases whose copies were potentially downloaded, so actual theft of each copy is not established ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)).

**Exposure:** a Swiss body whose website or application runs on Infomaniak web hosting, which French Breaches says offers its services to public institutions in France, Switzerland and Belgium (translated from French) ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)). Infomaniak says a customer who did not receive its 2026-12-04 e-mail is not concerned, and the e-mail names the databases per customer (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW); [Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). DPO Partage notes that a site built by an agency or web provider may not sit in the organisation's own hosting account, so the e-mail may have reached that provider or an unread technical mailbox, and advises asking the agency, the IT service and the account holder and searching spam folders for it (translated from French) ([DPO Partage, 2026-12-05](https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/)).

**Defender takeaway:** for every database the notice lists, treat its contents as readable by a third party until Infomaniak says otherwise: reset the passwords of accounts stored in it and rotate any credential the site keeps in the database, since a copy of a database holds whatever the site stores in it. French Breaches says that, depending on the site, such databases can hold names, contact details, hashed passwords and order histories ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)).

## Update — 2026-12-06T04:19:02Z

Infomaniak's own status entry of 2026-12-05 10:00 now gives a scope: fewer than 0.2 % of all its customers are potentially affected, it replaced the security keys concerned, strengthened backup protection and identified and fixed the flaw behind the download, and a customer who did not receive its e-mail of 4 December is not concerned (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). Infomaniak's status entry names no access vector, actor, access period or data categories and gives no absolute customer count ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).

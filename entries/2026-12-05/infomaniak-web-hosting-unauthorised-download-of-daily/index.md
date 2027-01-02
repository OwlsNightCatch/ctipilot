---
schema: 1
kind: incident
title: "Infomaniak web hosting: unauthorised download of daily database backups of hosted sites detected on 2026-12-04, listed per customer as potentially downloaded"
headline: "Infomaniak: backup download concerning a few hundred customer accounts; encryption key reached, data treated as exposed"
summary: >
  Infomaniak, the Geneva hosting provider, detected on 2026-12-04 an unauthorised download of daily copies of customers' web-hosting databases, and its status page, which closed the incident on 2026-12-09, says the download was limited to a single backup server, concerned a few hundred customer accounts and reached part of the backup protection mechanism including the encryption key, so it treats the data as exposed. Infomaniak says the flaw pre-dated the attack and was found and exploited with advanced artificial-intelligence tools, names no actor or access period and had seen no ransom demand or publication of the data; it advises replacing the keys and credentials stored in the databases and prompting site users to change passwords.
discovered_at: "2026-12-05T04:47:25Z"
updated_at: "2026-12-10T05:04:38Z"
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
  The only assessor is the victim: Infomaniak's status page, last updated when it closed the incident on 2026-12-09, and its customer e-mail of 2026-12-04, which Fuites Infos and French Breaches relay without its full text. That the flaw was found with artificial-intelligence tools is Infomaniak's own characterisation, and no source names the flaw, an actor, the access period or an exact customer count.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Replace every key and credential stored in the databases that Infomaniak's e-mail lists for your hosted sites (API keys, third-party service tokens, CMS administrator accounts) and have site users change their passwords where a database holds accounts, because Infomaniak says the backup encryption key was reached and treats the data as exposed."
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
  - at: "2026-12-10T05:04:38Z"
    run_id: 2026-12-10T0355Z-intel
    type: update
    summary: >
      Infomaniak's status page now says the download was limited to a single backup server and reached
      part of the backup protection mechanism including the encryption key, so it treats the data as
      exposed; it closed the incident on 2026-12-09 with a few hundred customer accounts concerned and
      advises replacing the keys and credentials stored in the databases.
    fields: [actions, body, headline, sourcing_note, summary]
migrated_from: null
---

Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the protected storage space that holds the daily copies of web-hosting databases (translated from French) ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). Its status entry of 2026-12-05 says the download covered part of the database backup copies of customers' websites, that fewer than 0.2 % of all its customers are potentially affected, and that it blocked access at once, replaced the security keys concerned, strengthened backup protection, identified and fixed the flaw behind the download and involved external specialists (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). The e-mail lists for each customer the databases whose copies were potentially downloaded ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). Infomaniak's later status entries of 2026-12-07 and 2026-12-09 say the download was limited to a single backup server, that the copies were encrypted but the attack reached part of the backup protection mechanism including the encryption key, so it considers the data exposed, that the flaw pre-dated the attack and was found and exploited with advanced artificial-intelligence tools in a highly complex attack, that the incident concerned a few hundred customer accounts, and that no ransom demand or publication of the data had been seen (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).

**Exposure:** a Swiss body whose website or application runs on Infomaniak web hosting, which French Breaches says offers its services to public institutions in France, Switzerland and Belgium (translated from French) ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)). Infomaniak says a customer who did not receive its 2026-12-04 e-mail is not concerned, and the e-mail names the databases per customer (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW); [Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). DPO Partage notes that a site built by an agency or web provider may not sit in the organisation's own hosting account, so the e-mail may have reached that provider or an unread technical mailbox, and advises asking the agency, the IT service and the account holder and searching spam folders for it (translated from French) ([DPO Partage, 2026-12-05](https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/)).

**Detection:** in the site's authentication and CMS audit logs, administrator logins, orders and content changes the owner does not recognise, which Infomaniak says to watch for (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).

**Defender takeaway:** for every database the notice lists, treat its contents as exposed, as Infomaniak now does: replace the keys and credentials stored in it, such as API keys, third-party service tokens and CMS administrator accounts, have the site's users change their passwords where it holds accounts, and check notification duties under the Swiss FADP or the GDPR ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). French Breaches says that, depending on the site, such databases can hold names, contact details, hashed passwords and order histories ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)).

## Update — 2026-12-06T04:19:02Z

Infomaniak's own status entry of 2026-12-05 10:00 now gives a scope: fewer than 0.2 % of all its customers are potentially affected, it replaced the security keys concerned, strengthened backup protection and identified and fixed the flaw behind the download, and a customer who did not receive its e-mail of 4 December is not concerned (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). Infomaniak's status entry names no access vector, actor, access period or data categories and gives no absolute customer count ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).

## Update — 2026-12-10T05:04:38Z

Infomaniak's status entry of 2026-12-07 says its analysis confirms the download was limited to a single backup server and that the flaw pre-dated the attack: like many vulnerabilities found in recent months at digital providers worldwide, it was found and exploited with advanced artificial-intelligence tools in a highly complex attack (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). The copies were encrypted, but the attack reached part of the backup protection mechanism, including the encryption key, so Infomaniak considers the data exposed; the keys concerned were replaced, Infomaniak account credentials are not affected, and no ransom demand or publication of the data had been seen (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).

Its entry of 2026-12-09 closes the incident, which concerned a few hundred customer accounts and never interrupted the hosted sites, and recommends that affected customers replace the keys and credentials stored in the databases (API keys, third-party service tokens, CMS administrator accounts), prompt site users to change their passwords where a database holds accounts, watch for unusual administrator logins, orders or content changes, and check notification duties under the FADP or the GDPR (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).

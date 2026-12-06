# review entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md against 716e72be01b910eda0e6918fca176f61a562b56a for 2026-12-06T0355Z-intel: current state and every change whole; collapsed: updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Infomaniak web hosting: unauthorised download of daily database backups of hosted sites detected on 2026-12-04, listed per customer as potentially downloaded"
    5  headline: "Infomaniak: fewer than 0.2 % of customers potentially hit by a hosted-site database backup download, detected 2026-12-04"
    6  summary: >
    7    Infomaniak, the Geneva hosting provider, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the storage space holding the daily copies of web-hosting databases, and Fuites Infos reports the e-mail lists for each customer the databases whose copies were potentially downloaded. Infomaniak's status entry of 2026-12-05 says fewer than 0.2 % of all its customers are potentially affected, that it replaced the security keys concerned and fixed the flaw behind the download, and that customers who did not receive the e-mail are not concerned, and no source names an access vector, an actor, the access period or a Swiss public body among the affected.
    8  discovered_at: "2026-12-05T04:47:25Z"
    9  updated_at: "2026-12-06T04:19:02Z"
   10  event_date: "2026-12-04"
   11  run_id: 2026-12-05T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [data-breach, supply-chain]
   15  regions: [switzerland]
   16  sectors: [technology]
   17  entities: ["incident:infomaniak-webhosting-database-backup-download-2026-12", "product:infomaniak-web-hosting"]
   18  techniques: [T1530]
   19  affected_products: ["Infomaniak Web Hosting"]
   20  cves: []
   21  sources:
   22    - url: "https://infomaniakstatus.com/fr/l1jPWM4PEW"
   23      publisher: "Infomaniak (service status page)"
   24      date: "2026-12-05"
   25      role: primary
   26    - url: "https://fuitesinfos.fr/article/2026-12-04-infomaniak"
   27      publisher: "Fuites Infos (relays Infomaniak's customer e-mail of 2026-12-04)"
   28      date: "2026-12-05"
   29      role: corroborating
   30    - url: "https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj"
   31      publisher: "French Breaches (relays the same customer notification)"
   32      date: "2026-12-04"
   33      role: corroborating
   34    - url: "https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/"
   35      publisher: "DPO Partage"
   36      date: "2026-12-05"
   37      role: corroborating
   38  closed_sources: []
   39  evidence: []
   40  verification: single-source-victim
   41  sourcing_note: >
   42    The only assessor is the victim: Infomaniak's status entry of 2026-12-05 and its customer e-mail of 2026-12-04, which Fuites Infos and French Breaches relay without its full text. None of them dates the intrusion itself (Infomaniak gives 2026-12-04 as the day it detected the download), names an access vector or the actor, or gives an absolute customer count, and French Breaches' list of data fields is its own description of what such databases can hold.
   43  confidence: medium
   44  references: []
   45  deep_dive: false
   46  deep_dive_category: null
   47  org_triage: null
   48  classification:
   49    reliability: B
   50    credibility: 2
   51  watchlist_hit: false
   52  actions: []
   53  updates:
   54    - at: "2026-12-06T04:19:02Z"
   55      run_id: 2026-12-06T0355Z-intel
   56      type: update
   57      summary: >
   58        Infomaniak's own status entry of 2026-12-05 says fewer than 0.2 % of all its customers are
   59        potentially affected by the download of hosted-site database backups, that it replaced the security
   60        keys concerned and fixed the flaw behind it, and that a customer without its e-mail of 4 December is
   61        not concerned. It names no vector, actor or access period.
   62      fields: [body, classification, headline, sources, sourcing_note, summary]
   63  migrated_from: null
   64  ---
   65  
   66  Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the protected storage space that holds the daily copies of web-hosting databases (translated from French) ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). Its status entry of 2026-12-05 says the download covered part of the database backup copies of customers' websites, that fewer than 0.2 % of all its customers are potentially affected, and that it blocked access at once, replaced the security keys concerned, strengthened backup protection, identified and fixed the flaw behind the download and involved external specialists (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). The e-mail lists for each customer the databases whose copies were potentially downloaded, so actual theft of each copy is not established ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)).
   67  
   68  **Exposure:** a Swiss body whose website or application runs on Infomaniak web hosting, which French Breaches says offers its services to public institutions in France, Switzerland and Belgium (translated from French) ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)). Infomaniak says a customer who did not receive its 2026-12-04 e-mail is not concerned, and the e-mail names the databases per customer (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW); [Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). DPO Partage notes that a site built by an agency or web provider may not sit in the organisation's own hosting account, so the e-mail may have reached that provider or an unread technical mailbox, and advises asking the agency, the IT service and the account holder and searching spam folders for it (translated from French) ([DPO Partage, 2026-12-05](https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/)).
   69  
   70  **Defender takeaway:** for every database the notice lists, treat its contents as readable by a third party until Infomaniak says otherwise: reset the passwords of accounts stored in it and rotate any credential the site keeps in the database, since a copy of a database holds whatever the site stores in it. French Breaches says that, depending on the site, such databases can hold names, contact details, hashed passwords and order histories ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)).
   71  
   72  ## Update — 2026-12-06T04:19:02Z
   73  
   74  Infomaniak's own status entry of 2026-12-05 10:00 now gives a scope: fewer than 0.2 % of all its customers are potentially affected, it replaced the security keys concerned, strengthened backup protection and identified and fixed the flaw behind the download, and a customer who did not receive its e-mail of 4 December is not concerned (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). The entry names no access vector, actor, access period or data categories and gives no absolute customer count ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).
   75  
   76  DPO Partage points out that an organisation whose site an agency built may not hold the hosting account, so the e-mail may have reached the agency or an unread technical mailbox; its first step is to ask the agency, the IT service and the account holder and to look for the 4 December security e-mail, spam folders included (translated from French) ([DPO Partage, 2026-12-05](https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 716e72be01b910eda0e6918fca176f61a562b56a: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -5 +5 @@ title: "Infomaniak web hosting: unauthorised download of daily database backups
headline: "Infomaniak: [-unauthorised download-]{+fewer than 0.2 %+} of {+customers potentially hit by a+} hosted-site database [-backups-]{+backup download,+} detected [-2026-12-04, theft per copy not established"-]{+2026-12-04"+}
@@ -7 +7 @@ summary: >
  Infomaniak, the Geneva hosting provider, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the storage space holding the daily copies of web-hosting databases, and Fuites Infos reports the e-mail lists for each customer the databases whose copies were potentially downloaded. [-Fuites Infos gives no number-]{+Infomaniak's status entry+} of {+2026-12-05 says fewer than 0.2 % of all its+} customers {+are potentially affected, that it replaced the security keys concerned+} and [-no date for-]{+fixed the flaw behind+} the [-intrusion,-]{+download, and that customers who did not receive the e-mail are not concerned,+} and no source names an access vector, an [-actor-]{+actor, the access period+} or a Swiss public body among the affected.
@@ -9 +9 @@ discovered_at: "2026-12-05T04:47:25Z"
updated_at: [-null-]{+"2026-12-06T04:19:02Z"+}
@@ -21,0 +22,4 @@ sources:
  {+- url: "https://infomaniakstatus.com/fr/l1jPWM4PEW"+}
{+    publisher: "Infomaniak (service status page)"+}
{+    date: "2026-12-05"+}
{+    role: primary+}
@@ -25 +29 @@ sources:
    role: [-primary-]{+corroborating+}
@@ -29,0 +34,4 @@ sources:
  {+- url: "https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/"+}
{+    publisher: "DPO Partage"+}
{+    date: "2026-12-05"+}
{+    role: corroborating+}
@@ -34 +42 @@ sourcing_note: >
  The only assessor is the victim: Infomaniak's {+status entry of 2026-12-05 and its+} customer e-mail of 2026-12-04,[-whose full text neither outlet reproduces and-] which Fuites Infos and French Breaches [-both relay, so two outlets carry one account. Neither outlet-]{+relay without its full text. None of them+} dates the intrusion itself [-(both give-]{+(Infomaniak gives+} 2026-12-04 as the day[-Infomaniak detected-] it [-and notified customers) or reports-]{+detected the download), names+} an access [-vector,-]{+vector or+} the [-actor-]{+actor,+} or [-a-]{+gives an absolute+} customer count, and French Breaches' list of data fields is its own description of what such databases can hold.
@@ -41 +49 @@ classification:
  reliability: [-C-]{+B+}
@@ -45 +53,10 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-06T04:19:02Z"+}
{+    run_id: 2026-12-06T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Infomaniak's own status entry of 2026-12-05 says fewer than 0.2 % of all its customers are+}
{+      potentially affected by the download of hosted-site database backups, that it replaced the security+}
{+      keys concerned and fixed the flaw behind it, and that a customer without its e-mail of 4 December is+}
{+      not concerned. It names no vector, actor or access period.+}
{+    fields: [body, classification, headline, sources, sourcing_note, summary]+}
@@ -49 +66 @@ migrated_from: null
Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the protected storage space that holds the daily copies of web-hosting [-databases, and-]{+databases (translated from French) ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). Its status entry of 2026-12-05+} says {+the download covered part of the database backup copies of customers' websites, that fewer than 0.2 % of all its customers are potentially affected, and that+} it blocked[-the-] access {+at once, replaced the security keys concerned, strengthened backup protection, identified+} and [-corrected-]{+fixed+} the [-origin of-]{+flaw behind+} the [-problem-]{+download and involved external specialists+} (translated from French) [-([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)).-]{+([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).+} The e-mail lists for each customer the databases whose copies were potentially downloaded, so actual theft of each copy is not established ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)).
@@ -51 +68 @@ Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mai
**Exposure:** a Swiss body whose website or application runs on Infomaniak web hosting, which French Breaches says offers its services to public institutions in France, Switzerland and Belgium (translated from French) ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)). [-The-]{+Infomaniak says a+} customer {+who did not receive its 2026-12-04 e-mail is not concerned, and the+} e-mail names the[-affected-] databases per[-customer, so the e-mail each-] customer [-received shows whether a site is concerned ([Fuites-]{+(translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW); [Fuites+} Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). {+DPO Partage notes that a site built by an agency or web provider may not sit in the organisation's own hosting account, so the e-mail may have reached that provider or an unread technical mailbox, and advises asking the agency, the IT service and the account holder and searching spam folders for it (translated from French) ([DPO Partage, 2026-12-05](https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/)).+}
@@ -53,0 +71,6 @@ Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mai

{+## Update — 2026-12-06T04:19:02Z+}

{+Infomaniak's own status entry of 2026-12-05 10:00 now gives a scope: fewer than 0.2 % of all its customers are potentially affected, it replaced the security keys concerned, strengthened backup protection and identified and fixed the flaw behind the download, and a customer who did not receive its e-mail of 4 December is not concerned (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). The entry names no access vector, actor, access period or data categories and gives no absolute customer count ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).+}

{+DPO Partage points out that an organisation whose site an agency built may not hold the hosting account, so the e-mail may have reached the agency or an unread technical mailbox; its first step is to ask the agency, the IT service and the account holder and to look for the 4 December security e-mail, spam folders included (translated from French) ([DPO Partage, 2026-12-05](https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/)).+}

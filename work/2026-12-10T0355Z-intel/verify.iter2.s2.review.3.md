# review entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md against 91098b5e37fa886adc72c0ab0830c5799de1c850 for 2026-12-10T0355Z-intel: current state and every change whole; collapsed: sources 4/4, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Infomaniak web hosting: unauthorised download of daily database backups of hosted sites detected on 2026-12-04, listed per customer as potentially downloaded"
    5  headline: "Infomaniak: backup download concerning a few hundred customer accounts; encryption key reached, data treated as exposed"
    6  summary: >
    7    Infomaniak, the Geneva hosting provider, detected on 2026-12-04 an unauthorised download of daily copies of customers' web-hosting databases, and its status page, which closed the incident on 2026-12-09, says the download was limited to a single backup server, concerned a few hundred customer accounts and reached part of the backup protection mechanism including the encryption key, so it treats the data as exposed. Infomaniak says the flaw pre-dated the attack and was found and exploited with advanced artificial-intelligence tools, names no actor or access period and had seen no ransom demand or publication of the data; it advises replacing the keys and credentials stored in the databases and prompting site users to change passwords.
    8  discovered_at: "2026-12-05T04:47:25Z"
    9  updated_at: "2026-12-10T05:04:38Z"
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
        … 4 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 22-37
   38  closed_sources: []
   39  evidence: []
   40  verification: single-source-victim
   41  sourcing_note: >
   42    The only assessor is the victim: Infomaniak's status page, last updated when it closed the incident on 2026-12-09, and its customer e-mail of 2026-12-04, which Fuites Infos and French Breaches relay without its full text. That the flaw was found with artificial-intelligence tools is Infomaniak's own characterisation, and no source names the flaw, an actor, the access period or an exact customer count.
   43  confidence: medium
   44  references: []
   45  deep_dive: false
   46  deep_dive_category: null
   47  org_triage: null
   48  classification:
   49    reliability: B
   50    credibility: 2
   51  watchlist_hit: false
   52  actions:
   53    - "Replace every key and credential stored in the databases that Infomaniak's e-mail lists for your hosted sites (API keys, third-party service tokens, CMS administrator accounts) and have site users change their passwords where a database holds accounts, because Infomaniak says the backup encryption key was reached and treats the data as exposed."
   54  updates:
   55  … 2026-12-06T04:19:02Z update: Infomaniak's own status entry of 2026-12-05 says fewer than 0.2 % of all its customers are potentially affected by the download of hosted-site database backups, that it replaced the security keys concerned and fixed the flaw behind it, and that a customer without its e-mail of 4 December is not concerned. It names no vector, actor or access period.
   64    - at: "2026-12-10T05:04:38Z"
   65      run_id: 2026-12-10T0355Z-intel
   66      type: update
   67      summary: >
   68        Infomaniak's status page now says the download was limited to a single backup server and reached
   69        part of the backup protection mechanism including the encryption key, so it treats the data as
   70        exposed; it closed the incident on 2026-12-09 with a few hundred customer accounts concerned and
   71        advises replacing the keys and credentials stored in the databases.
   72      fields: [actions, body, headline, sourcing_note, summary]
   73  migrated_from: null
   74  ---
   75  
   76  Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mail on 2026-12-04 that its security systems detected an unauthorised download from the protected storage space that holds the daily copies of web-hosting databases (translated from French) ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). Its status entry of 2026-12-05 says the download covered part of the database backup copies of customers' websites, that fewer than 0.2 % of all its customers are potentially affected, and that it blocked access at once, replaced the security keys concerned, strengthened backup protection, identified and fixed the flaw behind the download and involved external specialists (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). The e-mail lists for each customer the databases whose copies were potentially downloaded ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). Infomaniak's later status entries of 2026-12-07 and 2026-12-09 say the download was limited to a single backup server, that the copies were encrypted but the attack reached part of the backup protection mechanism including the encryption key, so it considers the data exposed, that the flaw pre-dated the attack and was found and exploited with advanced artificial-intelligence tools in a highly complex attack, that the incident concerned a few hundred customer accounts, and that no ransom demand or publication of the data had been seen (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).
   77  
   78  **Exposure:** a Swiss body whose website or application runs on Infomaniak web hosting, which French Breaches says offers its services to public institutions in France, Switzerland and Belgium (translated from French) ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)). Infomaniak says a customer who did not receive its 2026-12-04 e-mail is not concerned, and the e-mail names the databases per customer (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW); [Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). DPO Partage notes that a site built by an agency or web provider may not sit in the organisation's own hosting account, so the e-mail may have reached that provider or an unread technical mailbox, and advises asking the agency, the IT service and the account holder and searching spam folders for it (translated from French) ([DPO Partage, 2026-12-05](https://www.dpo-partage.fr/infomaniak-sauvegardes-bases-de-donnees-telechargees-clients-hebergement-web/)).
   79  
   80  **Detection:** in the site's authentication and CMS audit logs, administrator logins, orders and content changes the owner does not recognise, which Infomaniak says to watch for (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).
   81  
   82  **Defender takeaway:** for every database the notice lists, treat its contents as exposed, as Infomaniak now does: replace the keys and credentials stored in it, such as API keys, third-party service tokens and CMS administrator accounts, have the site's users change their passwords where it holds accounts, and check notification duties under the Swiss FADP or the GDPR ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). French Breaches says that, depending on the site, such databases can hold names, contact details, hashed passwords and order histories ([French Breaches, 2026-12-04](https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj)).
   83  
   84  ## Update — 2026-12-06T04:19:02Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 81 words, lines 84-87
   88  ## Update — 2026-12-10T05:04:38Z
   89  
   90  Infomaniak's status entry of 2026-12-07 says its analysis confirms the download was limited to a single backup server and that the flaw pre-dated the attack: like many vulnerabilities found in recent months at digital providers worldwide, it was found and exploited with advanced artificial-intelligence tools in a highly complex attack (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)). The copies were encrypted, but the attack reached part of the backup protection mechanism, including the encryption key, so Infomaniak considers the data exposed; the keys concerned were replaced, Infomaniak account credentials are not affected, and no ransom demand or publication of the data had been seen (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).
   91  
   92  Its entry of 2026-12-09 closes the incident, which concerned a few hundred customer accounts and never interrupted the hosted sites, and recommends that affected customers replace the keys and credentials stored in the databases (API keys, third-party service tokens, CMS administrator accounts), prompt site users to change their passwords where a database holds accounts, watch for unusual administrator logins, orders or content changes, and check notification duties under the FADP or the GDPR (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 91098b5e37fa886adc72c0ab0830c5799de1c850: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Infomaniak web hosting: unauthorised download of daily database backups
headline: "Infomaniak:[-fewer than 0.2 % of customers potentially hit by a hosted-site database-] backup [-download, detected 2026-12-04"-]{+download concerning a few hundred customer accounts; encryption key reached, data treated as exposed"+}
@@ -7 +7 @@ summary: >
  Infomaniak, the Geneva hosting provider, [-told its customers by e-mail-]{+detected+} on 2026-12-04[-that its security systems detected-] an unauthorised download [-from the storage space holding the-]{+of+} daily copies of {+customers'+} web-hosting databases, and [-Fuites Infos reports the e-mail lists for each customer the databases whose copies were potentially downloaded. Infomaniak's-]{+its+} status [-entry of 2026-12-05-]{+page, which closed the incident on 2026-12-09,+} says[-fewer than 0.2 % of all its customers are potentially affected, that it replaced-] the [-security keys-]{+download was limited to a single backup server,+} concerned {+a few hundred customer accounts+} and [-fixed-]{+reached part of the backup protection mechanism including the encryption key, so it treats the data as exposed. Infomaniak says+} the flaw [-behind-]{+pre-dated+} the [-download,-]{+attack+} and [-that customers who did not receive the e-mail are not concerned,-]{+was found+} and [-no source-]{+exploited with advanced artificial-intelligence tools,+} names [-an access vector, an actor, the-]{+no actor or+} access period {+and had seen no ransom demand+} or [-a Swiss public body among-]{+publication of the data; it advises replacing the keys and credentials stored in+} the [-affected.-]{+databases and prompting site users to change passwords.+}
@@ -9 +9 @@ discovered_at: "2026-12-05T04:47:25Z"
updated_at: [-"2026-12-06T04:19:02Z"-]{+"2026-12-10T05:04:38Z"+}
@@ -42 +42 @@ sourcing_note: >
  The only assessor is the victim: Infomaniak's status [-entry of 2026-12-05-]{+page, last updated when it closed the incident on 2026-12-09,+} and its customer e-mail of 2026-12-04, which Fuites Infos and French Breaches relay without its full text. [-None of them dates the intrusion itself (Infomaniak gives 2026-12-04 as the day it detected-]{+That+} the [-download),-]{+flaw was found with artificial-intelligence tools is Infomaniak's own characterisation, and no source+} names[-an access vector or-] the {+flaw, an+} actor, {+the access period+} or[-gives-] an [-absolute-]{+exact+} customer [-count, and French Breaches' list of data fields is its own description of what such databases can hold.-]{+count.+}
@@ -52 +52,2 @@ watchlist_hit: false
actions:
  [-[]-]{+- "Replace every key and credential stored in the databases that Infomaniak's … (53 words, whole in the current state above) … the backup encryption key was reached and treats the data as exposed."+}
@@ -62,0 +64,9 @@ updates:
  {+- at: "2026-12-10T05:04:38Z"+}
{+    run_id: 2026-12-10T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Infomaniak's status page now says the download was limited to a single backup server and reached+}
{+      part of the backup protection mechanism including the encryption key, so it treats the data as+}
{+      exposed; it closed the incident on 2026-12-09 with a few hundred customer accounts concerned and+}
{+      advises replacing the keys and credentials stored in the databases.+}
{+    fields: [actions, body, headline, sourcing_note, summary]+}
@@ -66 +76 @@ migrated_from: null
… lists for each customer the databases whose copies were potentially [-downloaded, so actual theft of each copy is not established-]{+downloaded+} ([Fuites Infos, 2026-12-05](https://fuitesinfos.fr/article/2026-12-04-infomaniak)). {+Infomaniak's later status entries of 2026-12-07 and 2026-12-09 say the download was … (90 words, whole in the current state above) … publication of the data had been seen (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).+}
@@ -70 +80,3 @@ Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mai
{+**Detection:** in the site's authentication and CMS audit logs, administrator logins, orders and content changes the owner does not recognise, which Infomaniak says to watch for (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).+}

… for every database the notice lists, treat its contents as [-readable by a third party until-]{+exposed, as+} Infomaniak [-says otherwise: reset-]{+now does: replace+} the [-passwords of accounts-]{+keys and credentials+} stored in [-it-]{+it, such as API keys, third-party service tokens+} and [-rotate any credential-]{+CMS administrator accounts, have+} the [-site keeps in the database, since a copy of a database-]{+site's users change their passwords where it+} holds [-whatever-]{+accounts, and check notification duties under+} the [-site stores in it.-]{+Swiss FADP or the GDPR ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).+} French Breaches says that, depending on the site, such databases …
@@ -74,0 +87,6 @@ Infomaniak's own status entry of 2026-12-05 10:00 now gives a scope: fewer than

{+## Update — 2026-12-10T05:04:38Z+}

{+Infomaniak's status entry of 2026-12-07 says its analysis confirms the download was … (107 words, whole in the current state above) … publication of the data had been seen (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).+}

{+Its entry of 2026-12-09 closes the incident, which concerned a few hundred … (78 words, whole in the current state above) … duties under the FADP or the GDPR (translated from French) ([Infomaniak, 2026-12-05](https://infomaniakstatus.com/fr/l1jPWM4PEW)).+}

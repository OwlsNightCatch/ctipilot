# review entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Nestlé investigates a cybersecurity incident claimed by Emperador and The Cabal, with Entra ID directory records in both samples"
    5  headline: "Nestlé is investigating an incident two extortion groups claim; leaked samples hold Entra ID directory records"
    6  summary: >
    7    Nestlé said, in a statement reported on 2026-12-08, that it is investigating indications of a cybersecurity incident after Emperador and The Cabal both listed it; BleepingComputer reviewed samples from both and found matching Microsoft Entra ID user records, internal employees and external guest accounts included. Nestlé's statement of 2026-12-10 confirms that unauthorised third parties accessed certain company data and says preliminary findings point, among other things, to information on employees and certain consumer and business-partner data, and does not say how; BleepingComputer reads it as confirming theft, while Inside IT notes that Nestlé does not explicitly confirm that data left the company.
    8  discovered_at: "2026-12-10T04:51:22Z"
    9  updated_at: "2026-12-11T04:46:46Z"
   10  event_date: "2026-12-08"
   11  run_id: 2026-12-10T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [data-breach]
   15  regions: [switzerland]
   16  sectors: [manufacturing]
   17  entities: ["actor:emperador", "actor:the-cabal", "incident:nestle-cybersecurity-incident-2026-12"]
   18  techniques: [T1657]
   19  affected_products: ["Microsoft Entra ID"]
   20  cves: []
   21  sources:
        … 2 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 22-29
   30    - url: "https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210"
   31      publisher: "Inside IT"
   32      date: "2026-12-10"
   33      role: corroborating
   34    - url: "https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/"
   35      publisher: "BleepingComputer"
   36      date: "2026-12-10"
   37      role: corroborating
   38  closed_sources: []
   39  evidence:
        … 1 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 40-42
   43  verification: multi-source
   44  sourcing_note: >
   45    Nestlé's statements reach the entry through BleepingComputer, Inside IT and Dow Jones, and the first two read the statement of 2026-12-10 differently on whether data left the company; the contents of the data are the groups' claims, checked by BleepingComputer against samples.
   46  confidence: medium
   47  references: []
   48  deep_dive: false
   49  deep_dive_category: null
   50  org_triage: null
   51  classification:
   52    reliability: B
   53    credibility: 3
   54  watchlist_hit: false
   55  actions: []
   56  updates:
   57    - at: "2026-12-11T04:46:46Z"
   58      run_id: 2026-12-11T0355Z-intel
   59      type: update
   60      summary: >
   61        Nestlé's statement of 2026-12-10 confirms unauthorised access to certain company data and says
   62        preliminary findings point, among other things, to employee, consumer and business-partner
   63        information. BleepingComputer reads it as confirming theft while Inside IT says Nestlé does not
   64        explicitly confirm a data outflow, and the statement names no vector or link to the two groups.
   65      fields: [body, sources, sourcing_note, summary]
   66  migrated_from: null
   67  ---
   68  
   69  Nestlé, the Swiss food and beverage group, told BleepingComputer it is investigating indications of a cybersecurity incident with third-party experts and has identified no impact on operations ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)); Dow Jones reports the same external investigation ([finanzen.ch (Dow Jones), 2026-12-08](https://www.finanzen.ch/nachrichten/aktien/nestle-aktie-tiefer-unternehmen-untersucht-mutmasslichen-cyberangriff-1036831546)). Emperador listed it with an $80 million demand and claims 51 GB, including Microsoft Entra ID records, and The Cabal claims an archive of 987,400 Entra ID directory records; BleepingComputer reviewed samples from both and found matching user records, with identical account identifiers, names, email addresses, job titles and departments, for internal employees and for external guest accounts ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)). It cannot say whether the groups are connected, took the data from a common third party or breached Nestlé independently, and Nestlé had not confirmed data theft or said how the incident occurred as of 2026-12-08 ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).
   70  
   71  **Exposure:** the relevance for a Swiss public body is the directory: records of external guest accounts hold the names, titles and departments of partner staff, so the guest accounts of an organization whose staff hold them in Nestlé's tenant may be among the records the groups claim ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).
   72  
   73  **Defender takeaway:** no change to controls unless your staff hold guest accounts at Nestlé; then expect targeted phishing that uses their names, titles and departments, and ask your Nestlé contact whether those accounts were in the affected directory ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).
   74  
   75  ## Update — 2026-12-11T04:46:46Z
   76  
   77  Nestlé's statement of 2026-12-10, as Inside IT reports it (translated from German), says unauthorised third parties accessed certain company data, and that preliminary findings point, among other things, to information on employees and certain data of consumers and business partners ([Inside IT, 2026-12-10](https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210)). BleepingComputer reads the company's latest update as confirming that data was stolen ([BleepingComputer, 2026-12-10](https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/)), while Inside IT notes that Nestlé does not explicitly confirm a data outflow ([Inside IT, 2026-12-10](https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210)) and that the statement does not say whether the incident is connected to the activities of the two groups ([Inside IT, 2026-12-10](https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210)). BleepingComputer reports that Nestlé has not attributed the attack, disclosed the number of affected individuals or shared how the hackers gained initial access ([BleepingComputer, 2026-12-10](https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… ID user records, internal employees and external guest accounts included. {+Nestlé's statement of 2026-12-10 confirms that unauthorised third parties accessed certain company … (47 words, whole in the current state above) … how; BleepingComputer reads it as confirming theft, while Inside IT notes that+} Nestlé [-has-]{+does+} not [-confirmed-]{+explicitly confirm that+} data [-theft or said how-]{+left+} the [-incident occurred.-]{+company.+}
@@ -9 +9 @@ discovered_at: "2026-12-10T04:51:22Z"
updated_at: [-null-]{+"2026-12-11T04:46:46Z"+}
@@ -29,0 +30,8 @@ sources:
  {+- url: "https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210"+}
{+    publisher: "Inside IT"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/"+}
{+    publisher: "BleepingComputer"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -37 +45 @@ sourcing_note: >
  Nestlé's [-confirmation reaches-]{+statements reach+} the entry through [-BleepingComputer-]{+BleepingComputer, Inside IT+} and Dow [-Jones;-]{+Jones, and the first two read the statement of 2026-12-10 differently on whether data left the company;+} the contents of the data are the groups' claims, checked …
@@ -48 +56,10 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-11T04:46:46Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Nestlé's statement of 2026-12-10 confirms unauthorised access to certain company data and says+}
{+      preliminary findings point, among other things, to employee, consumer and business-partner+}
{+      information. BleepingComputer reads it as confirming theft while Inside IT says Nestlé does not+}
{+      explicitly confirm a data outflow, and the statement names no vector or link to the two groups.+}
{+    fields: [body, sources, sourcing_note, summary]+}
@@ -52 +69 @@ migrated_from: null
… a common third party or breached Nestlé independently, and Nestlé [-has-]{+had+} not confirmed data theft or said how the incident occurred {+as of 2026-12-08+} ([BleepingComputer, 2026-12-08](https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/)).
@@ -56,0 +74,4 @@ Nestlé, the Swiss food and beverage group, told BleepingComputer it is investig

{+## Update — 2026-12-11T04:46:46Z+}

{+Nestlé's statement of 2026-12-10, as Inside IT reports it (translated from German), … (120 words, whole in the current state above) … affected individuals or shared how the hackers gained initial access ([BleepingComputer, 2026-12-10](https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/)).+}

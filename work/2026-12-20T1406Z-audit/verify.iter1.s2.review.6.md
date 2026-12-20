# review entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 5/6, evidence 1/1, updates 1/2, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "BTEE SA confirms an intrusion at its developer's infrastructure on Infomaniak servers; Ven0m claims data of about 30 organisations"
    5  headline: "Valais staff federation FMEP confirms an attack on its IT provider; Ven0m ties its archives to the BTEE SA claim"
    6  summary: >
    7    The Swiss airport-safety company BTEE SA confirmed on 2026-12-14 an intrusion at its external developer's infrastructure on Infomaniak servers that affected its AWHM application, not its own systems. Ven0m says a dedicated server holds data of about 30 organisations and has published archives it attributes to the Swiss provider JM Contactless SA. The Valais staff federation FMEP confirmed on 2026-12-16 that its IT provider was attacked on 2026-12-09 and that member data may have been extracted; the link to BTEE's developer is Ven0m's claim, and no access vector is disclosed.
    8  discovered_at: "2026-12-16T04:36:30Z"
    9  updated_at: "2026-12-20T04:32:51Z"
   10  event_date: "2026-12-14"
   11  run_id: 2026-12-16T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [data-breach, supply-chain]
   15  regions: [switzerland]
   16  sectors: [aviation, public-sector]
   17  entities: ["incident:btee-awhm-developer-hosting-intrusion-2026-12", "actor:ven0m"]
   18  techniques: [T1657]
   19  affected_products: []
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 22-33
   34    - url: "https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/"
   35      publisher: "FMEP (Fédération des magistrats, des enseignants et du personnel de l'État du Valais), member notice"
   36      date: "2026-12-16"
   37      role: primary
        … 2 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 38-45
   46  closed_sources: []
   47  evidence:
        … 1 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 48-51
   52  verification: single-source-victim
   53  sourcing_note: >
   54    BTEE SA's statement is read through FrenchBreaches' report of it, and the claims about the stolen data originate with Ven0m, whose archives FrenchBreaches and Cyberattaque.org analysed. The FMEP confirmed the attack on its IT provider in its own notice of 2026-12-16; the link Ven0m draws to BTEE's developer is unconfirmed.
   55  confidence: medium
   56  references: ["2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily"]
   57  deep_dive: false
   58  deep_dive_category: null
   59  org_triage: null
   60  classification:
   61    reliability: C
   62    credibility: 3
   63  watchlist_hit: false
   64  actions: []
   65  updates:
   66  … 2026-12-20T04:32:51Z update: Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed and that Ven0m attributes to the Swiss provider JM Contactless SA, naming a Valais state-staff federation and, as potentially concerned, two communal administrations and the Grand-Saint-Bernard tunnel. They cite no public confirmation by the FMEP, the Kimai customers or the tunnel operator.
   75    - at: "2026-12-20T15:15:13Z"
   76      run_id: 2026-12-20T1406Z-audit
   77      type: correction
   78      summary: >
   79        The FMEP had confirmed the attack on its IT provider in its own notice of 2026-12-16, so the
   80        statement that no public confirmation by the FMEP existed is corrected in the headline, summary,
   81        sourcing note and the 2026-12-20 section.
   82      fields: [body, headline, sources, sourcing_note, summary]
   83  migrated_from: null
   84  ---
   85  
   86  BTEE SA, a Swiss company specialised in airport safety, confirmed in a press release of 2026-12-14 an intrusion that affected its AWHM application, which airports use to manage wildlife hazard and analyse collisions between aircraft and animals; it says the attack hit the application's external developer's infrastructure, hosted on Infomaniak servers, and that its own systems were not compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). The group Ven0m claims data on 62 airports and says a dedicated server holds data of about thirty organisations; BTEE says the other organisations' data belongs to other clients of the same developer on that infrastructure ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Claimed items include data of 10,053 Swiss public employees, among them 594 police staff, a population register of 4,566 residents and information on 13 Swiss Air Force members; none is verified, FrenchBreaches could not confirm the extent of the claimed access, and no party discloses how the intruder got in ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Ven0m demands CHF 2,500 from the airports concerned and announced a possible publication for 18 and 19 December 2026 ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). FrenchBreaches says nothing currently shows that Infomaniak's own systems were compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)).
   87  
   88  **Exposure:** Swiss bodies whose applications a developer builds or hosts on shared dedicated servers; BTEE says other clients of the same developer sit on the affected infrastructure, and FrenchBreaches' report of its statement names no developer ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)).
   89  
   90  **Defender takeaway:** ask each application vendor whether it shares hosting with the affected developer, and rotate credentials held in such applications if it does. Ven0m has since published archives that FrenchBreaches says include bcrypt password hashes in the Kimai files: a Valais public body, or a customer of JM Contactless that uses Kimai time tracking, should ask the provider whether its data is among them and reset the credentials concerned if so ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)).
   91  
   92  ## Update — 2026-12-20T04:32:51Z
   93  
   94  Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed. FrenchBreaches reports on 2026-12-20 that the group attributes a new archive to the Swiss provider JM Contactless SA; recalling its earlier BTEE SA report, it writes that the group says the data attributed to JM Contactless comes from the same compromised infrastructure, and it found no public communication by JM Contactless confirming all the claimed information ([FrenchBreaches, 2026-12-20](https://frenchbreaches.com/alertes/jm-contactless-cyberattaque-fuite-donnees-festivals-suisse-mxv8dig6yhf9q9do59k)). FrenchBreaches analysed a 43.7 MB archive that Ven0m says it released after compromising JM Contactless SA; it carries data Ven0m attributes to the federation of magistrates, teachers and staff of the State of Valais (FMEP), with 19,975 distinct e-mail strings, 8,373 of them on the Valais State domain and its subdomains; FrenchBreaches found nothing establishing that the cantonal administration's own systems were compromised ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u)), and the FMEP had confirmed on 2026-12-16 that its IT provider, which manages its member database, was attacked on 2026-12-09 and that part of that database may have been extracted ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)). Six database files from Kimai time-tracking installations hold 446 distinct e-mail addresses, tens of thousands of work records from January 2020 to July 2026 and 445 distinct bcrypt password hashes, and Ven0m claims absence reasons (illness, accident, military service) too; the potentially concerned organisations are two communal administrations, the Grand-Saint-Bernard tunnel and two construction firms, and no confirmation by them was found ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)). Cyberattaque.org analysed a 30.9 MB archive that Ven0m released with data attributed to the tunnel operator, with the source code of a maintenance-management application, private cryptographic keys and certificates, and a 33-table SQL database of personnel data and bcrypt password hashes; it says Ven0m also claims control-room credentials, whose validity is unverified, that nothing establishes control of the tunnel's installations or a disruption of its operation, and that it found no public confirmation by the operator ([Cyberattaque.org, 2026-12-19](https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/)).
   95  
   96  ## Correction — 2026-12-20T15:15:13Z
   97  
   98  The FMEP had in fact confirmed the incident. In a notice of 2026-12-16 it says its IT provider, which manages its member database, was hit by a cyberattack on 2026-12-09 that started in another client's environment and touched several organisations using its services, that it learned of it on 2026-12-14, and that part of the database (names, birth dates, private addresses, e-mail addresses and, for some members, profession) may have been extracted, while bank data and passwords are not concerned on present information ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)). The FMEP does not name the provider, so the link Ven0m draws to BTEE's developer remains its claim.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "BTEE SA confirms an intrusion at its developer's infrastructure on Infom
headline: [-"Ven0m releases archives naming a Valais state-staff-]{+"Valais staff+} federation [-after-]{+FMEP confirms an attack on its IT provider; Ven0m ties+} its {+archives to the+} BTEE SA [-claim; unconfirmed"-]{+claim"+}
@@ -7 +7 @@ summary: >
… Swiss airport-safety company BTEE SA confirmed on 2026-12-14 an intrusion [-that hit-]{+at+} its external developer's [-infrastructure, hosted-]{+infrastructure+} on Infomaniak [-servers, and-]{+servers that+} affected its AWHM [-application; it says-]{+application, not+} its own [-systems were not compromised. Ven0m, which-]{+systems. Ven0m+} says a dedicated server holds data of about 30 [-organisations,-]{+organisations and+} has[-since-] published archives it attributes to the Swiss provider JM Contactless [-SA; FrenchBreaches names a-]{+SA. The+} Valais [-state-staff-]{+staff+} federation [-and, as potentially concerned, two communal administrations-]{+FMEP confirmed on 2026-12-16 that its IT provider was attacked on 2026-12-09+} and {+that member data may have been extracted;+} the [-Grand-Saint-Bernard tunnel. The material-]{+link to BTEE's developer+} is [-unverified-]{+Ven0m's claim,+} and no access vector is disclosed.
@@ -33,0 +34,4 @@ sources:
  {+- url: "https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/"+}
{+    publisher: "FMEP (Fédération des magistrats, des enseignants et du personnel de l'État du Valais), member notice"+}
{+    date: "2026-12-16"+}
{+    role: primary+}
@@ -50 +54 @@ sourcing_note: >
  BTEE SA's statement is read through FrenchBreaches' report of [-it. The-]{+it, and the+} claims about the stolen data originate with [-Ven0m; FrenchBreaches and, for the tunnel archive, Cyberattaque.org later analysed the released-]{+Ven0m, whose+} archives {+FrenchBreaches+} and [-cite no public confirmation by the FMEP, the Kimai customers or the tunnel operator, and the authenticity-]{+Cyberattaque.org analysed. The FMEP confirmed the attack on its IT provider in its own notice+} of [-the data-]{+2026-12-16; the link Ven0m draws to BTEE's developer+} is [-unverified.-]{+unconfirmed.+}
@@ -70,0 +75,8 @@ updates:
  {+- at: "2026-12-20T15:15:13Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The FMEP had confirmed the attack on its IT provider in its own notice of 2026-12-16, so the+}
{+      statement that no public confirmation by the FMEP existed is corrected in the headline, summary,+}
{+      sourcing note and the 2026-12-20 section.+}
{+    fields: [body, headline, sources, sourcing_note, summary]+}
@@ -82 +94,5 @@ BTEE SA, a Swiss company specialised in airport safety, confirmed in a press rel
… on the Valais State domain and its subdomains; FrenchBreaches found[-no public confirmation by the FMEP and-] nothing establishing that the cantonal administration's own systems were compromised ([FrenchBreaches, [-2026-12-19](https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u)).-]{+2026-12-19](https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u)), and the FMEP had confirmed on 2026-12-16 that its IT provider, which manages its member database, was attacked on 2026-12-09 and that part of that database may have been extracted ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)).+} Six database files from Kimai time-tracking installations hold 446 distinct …

{+## Correction — 2026-12-20T15:15:13Z+}

{+The FMEP had in fact confirmed the incident. In a notice of … (103 words, whole in the current state above) … provider, so the link Ven0m draws to BTEE's developer remains its claim.+}

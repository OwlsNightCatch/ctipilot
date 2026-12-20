# review entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md against 49f2002ace9c59da4181c14dd76270732fe1404a for 2026-12-20T0355Z-intel: current state and every change whole; collapsed: sources 1/5, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "BTEE SA confirms an intrusion at its developer's infrastructure on Infomaniak servers; Ven0m claims data of about 30 organisations"
    5  headline: "Ven0m releases archives naming a Valais state-staff federation after its BTEE SA claim; unconfirmed"
    6  summary: >
    7    The Swiss airport-safety company BTEE SA confirmed on 2026-12-14 an intrusion that hit its external developer's infrastructure, hosted on Infomaniak servers, and affected its AWHM application; it says its own systems were not compromised. Ven0m, which says a dedicated server holds data of about 30 organisations, has since published archives it attributes to the Swiss provider JM Contactless SA; FrenchBreaches names a Valais state-staff federation and, as potentially concerned, two communal administrations and the Grand-Saint-Bernard tunnel. The material is unverified and no access vector is disclosed.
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
        … 1 sources record(s) unchanged since 49f2002ace9c59da4181c14dd76270732fe1404a, lines 22-25
   26    - url: "https://frenchbreaches.com/alertes/jm-contactless-cyberattaque-fuite-donnees-festivals-suisse-mxv8dig6yhf9q9do59k"
   27      publisher: "FrenchBreaches (JM Contactless SA alert)"
   28      date: "2026-12-20"
   29      role: corroborating
   30    - url: "https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u"
   31      publisher: "FrenchBreaches (FMEP alert)"
   32      date: "2026-12-19"
   33      role: corroborating
   34    - url: "https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7"
   35      publisher: "FrenchBreaches (Kimai Valais alert)"
   36      date: "2026-12-19"
   37      role: corroborating
   38    - url: "https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/"
   39      publisher: "Cyberattaque.org"
   40      date: "2026-12-19"
   41      role: corroborating
   42  closed_sources: []
   43  evidence:
        … 1 evidence record(s) unchanged since 49f2002ace9c59da4181c14dd76270732fe1404a, lines 44-47
   48  verification: single-source-victim
   49  sourcing_note: >
   50    BTEE SA's statement is read through FrenchBreaches' report of it. The claims about the stolen data originate with Ven0m; FrenchBreaches and, for the tunnel archive, Cyberattaque.org later analysed the released archives and cite no public confirmation by the FMEP, the Kimai customers or the tunnel operator, and the authenticity of the data is unverified.
   51  confidence: medium
   52  references: ["2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily"]
   53  deep_dive: false
   54  deep_dive_category: null
   55  org_triage: null
   56  classification:
   57    reliability: C
   58    credibility: 3
   59  watchlist_hit: false
   60  actions: []
   61  updates:
   62    - at: "2026-12-20T04:32:51Z"
   63      run_id: 2026-12-20T0355Z-intel
   64      type: update
   65      summary: >
   66        Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed and that Ven0m
   67        attributes to the Swiss provider JM Contactless SA, naming a Valais state-staff federation and, as
   68        potentially concerned, two communal administrations and the Grand-Saint-Bernard tunnel. They cite no
   69        public confirmation by the FMEP, the Kimai customers or the tunnel operator.
   70      fields: [body, headline, sources, sourcing_note, summary]
   71  migrated_from: null
   72  ---
   73  
   74  BTEE SA, a Swiss company specialised in airport safety, confirmed in a press release of 2026-12-14 an intrusion that affected its AWHM application, which airports use to manage wildlife hazard and analyse collisions between aircraft and animals; it says the attack hit the application's external developer's infrastructure, hosted on Infomaniak servers, and that its own systems were not compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). The group Ven0m claims data on 62 airports and says a dedicated server holds data of about thirty organisations; BTEE says the other organisations' data belongs to other clients of the same developer on that infrastructure ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Claimed items include data of 10,053 Swiss public employees, among them 594 police staff, a population register of 4,566 residents and information on 13 Swiss Air Force members; none is verified, FrenchBreaches could not confirm the extent of the claimed access, and no party discloses how the intruder got in ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Ven0m demands CHF 2,500 from the airports concerned and announced a possible publication for 18 and 19 December 2026 ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). FrenchBreaches says nothing currently shows that Infomaniak's own systems were compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)).
   75  
   76  **Exposure:** Swiss bodies whose applications a developer builds or hosts on shared dedicated servers; BTEE says other clients of the same developer sit on the affected infrastructure, and FrenchBreaches' report of its statement names no developer ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)).
   77  
   78  **Defender takeaway:** ask each application vendor whether it shares hosting with the affected developer, and rotate credentials held in such applications if it does. Ven0m has since published archives that FrenchBreaches says include bcrypt password hashes in the Kimai files: a Valais public body, or a customer of JM Contactless that uses Kimai time tracking, should ask the provider whether its data is among them and reset the credentials concerned if so ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)).
   79  
   80  ## Update — 2026-12-20T04:32:51Z
   81  
   82  Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed. FrenchBreaches reports on 2026-12-20 that the group attributes a new archive to the Swiss provider JM Contactless SA; recalling its earlier BTEE SA report, it writes that the group says the data attributed to JM Contactless comes from the same compromised infrastructure, and it found no public communication by JM Contactless confirming all the claimed information ([FrenchBreaches, 2026-12-20](https://frenchbreaches.com/alertes/jm-contactless-cyberattaque-fuite-donnees-festivals-suisse-mxv8dig6yhf9q9do59k)). FrenchBreaches analysed a 43.7 MB archive that Ven0m says it released after compromising JM Contactless SA; it carries data Ven0m attributes to the federation of magistrates, teachers and staff of the State of Valais (FMEP), with 19,975 distinct e-mail strings, 8,373 of them on the Valais State domain and its subdomains; FrenchBreaches found no public confirmation by the FMEP and nothing establishing that the cantonal administration's own systems were compromised ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u)). Six database files from Kimai time-tracking installations hold 446 distinct e-mail addresses, tens of thousands of work records from January 2020 to July 2026 and 445 distinct bcrypt password hashes, and Ven0m claims absence reasons (illness, accident, military service) too; the potentially concerned organisations are two communal administrations, the Grand-Saint-Bernard tunnel and two construction firms, and no confirmation by them was found ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)). Cyberattaque.org analysed a 30.9 MB archive that Ven0m released with data attributed to the tunnel operator, with the source code of a maintenance-management application, private cryptographic keys and certificates, and a 33-table SQL database of personnel data and bcrypt password hashes; it says Ven0m also claims control-room credentials, whose validity is unverified, that nothing establishes control of the tunnel's installations or a disruption of its operation, and that it found no public confirmation by the operator ([Cyberattaque.org, 2026-12-19](https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 49f2002ace9c59da4181c14dd76270732fe1404a: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "BTEE SA confirms an intrusion at its developer's infrastructure on Infom
headline: [-"BTEE SA confirms intrusion at-]{+"Ven0m releases archives naming a Valais state-staff federation after+} its [-developer's hosting; Ven0m claims about 30 organisations' data"-]{+BTEE SA claim; unconfirmed"+}
@@ -7 +7 @@ summary: >
… AWHM application; it says its own systems were not compromised. [-The group Ven0m claims-]{+Ven0m, which says a dedicated server holds+} data of about 30 [-organisations from-]{+organisations, has since published archives it attributes to+} the[-same dedicated server, among them-] Swiss [-public employees and a population register, and announced-]{+provider JM Contactless SA; FrenchBreaches names+} a [-possible publication on 18-]{+Valais state-staff federation and, as potentially concerned, two communal administrations+} and [-19 December.-]{+the Grand-Saint-Bernard tunnel.+} The [-claims are-]{+material is+} unverified and no access vector is disclosed.
@@ -9 +9 @@ discovered_at: "2026-12-16T04:36:30Z"
updated_at: [-null-]{+"2026-12-20T04:32:51Z"+}
@@ -25,0 +26,16 @@ sources:
  {+- url: "https://frenchbreaches.com/alertes/jm-contactless-cyberattaque-fuite-donnees-festivals-suisse-mxv8dig6yhf9q9do59k"+}
{+    publisher: "FrenchBreaches (JM Contactless SA alert)"+}
{+    date: "2026-12-20"+}
{+    role: corroborating+}
{+  - url: "https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u"+}
{+    publisher: "FrenchBreaches (FMEP alert)"+}
{+    date: "2026-12-19"+}
{+    role: corroborating+}
{+  - url: "https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7"+}
{+    publisher: "FrenchBreaches (Kimai Valais alert)"+}
{+    date: "2026-12-19"+}
{+    role: corroborating+}
{+  - url: "https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/"+}
{+    publisher: "Cyberattaque.org"+}
{+    date: "2026-12-19"+}
{+    role: corroborating+}
@@ -34 +50 @@ sourcing_note: >
  BTEE SA's statement is read through FrenchBreaches' report of [-it, and every claim-]{+it. The claims+} about the[-extent of the-] stolen data [-comes from Ven0m through-]{+originate with Ven0m; FrenchBreaches and, for+} the [-same aggregator;-]{+tunnel archive, Cyberattaque.org later analysed the released archives and cite+} no [-second outlet was found.-]{+public confirmation by the FMEP, the Kimai customers or the tunnel operator, and the authenticity of the data is unverified.+}
@@ -45 +61,10 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-20T04:32:51Z"+}
{+    run_id: 2026-12-20T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed and that Ven0m+}
{+      attributes to the Swiss provider JM Contactless SA, naming a Valais state-staff federation and, as+}
{+      potentially concerned, two communal administrations and the Grand-Saint-Bernard tunnel. They cite no+}
{+      public confirmation by the FMEP, the Kimai customers or the tunnel operator.+}
{+    fields: [body, headline, sources, sourcing_note, summary]+}
@@ -51 +76 @@ BTEE SA, a Swiss company specialised in airport safety, confirmed in a press rel
… of the same developer sit on the affected infrastructure, and [-the-]{+FrenchBreaches' report of its statement names no+} developer [-is not named.-]{+([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)).+}
@@ -53 +78,5 @@ BTEE SA, a Swiss company specialised in airport safety, confirmed in a press rel
… developer, and rotate credentials held in such applications if it [-does;-]{+does.+} Ven0m [-announced-]{+has since published archives that FrenchBreaches says include bcrypt password hashes in the Kimai files:+} a [-possible publication-]{+Valais public body, or a customer of JM Contactless that uses Kimai time tracking, should ask the provider whether its data is among them and reset the credentials concerned if so ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)).+}

{+## Update — 2026-12-20T04:32:51Z+}

{+Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed. FrenchBreaches reports+} on [-18-]{+2026-12-20 that the group attributes a new archive to the Swiss provider JM Contactless SA; recalling its earlier BTEE SA report, it writes that the group says the data attributed to JM Contactless comes from the same compromised infrastructure,+} and [-19 December 2026,-]{+it found no public communication by JM Contactless confirming all the claimed … (50 words, whole in the current state above) … federation of magistrates, teachers and staff of the State of Valais (FMEP),+} with {+19,975 distinct e-mail strings, 8,373 of them on the Valais State domain … (174 words, whole in the current state above) … disruption of its operation, and that it found no public confirmation by+} the [-exact timing unconfirmed.-]{+operator ([Cyberattaque.org, 2026-12-19](https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/)).+}

# review entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md against a44087da7f52835d40896c394b49e419e9274d48 for 2026-12-21T0355Z-intel: current state and every change whole; collapsed: sources 6/9, evidence 1/1, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "BTEE SA confirms an intrusion at its developer's infrastructure on Infomaniak servers; Ven0m claims data of about 30 organisations"
    5  headline: "Valais IT-provider attack hits staff federation and Liddes commune; Ven0m claims nearly 20,000 addresses"
    6  summary: >
    7    The Valais staff federation FMEP says its IT provider was attacked on 2026-12-09, and Keystone-SDA reports that the commune of Liddes, which uses the same provider, also lost personal data of several hundred people; the Great St Bernard tunnel operator reports no consequences although the actors took its control-room e-mail address. Ven0m claims nearly 20,000 e-mail addresses, almost 600 of them police records, and ties the archives to the provider JM Contactless SA and to the developer in BTEE SA's 2026-12-14 report; no access vector is disclosed.
    8  discovered_at: "2026-12-16T04:36:30Z"
    9  updated_at: "2026-12-21T04:21:07Z"
   10  event_date: "2026-12-14"
   11  run_id: 2026-12-16T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [data-breach, supply-chain]
   15  regions: [switzerland]
   16  sectors: [aviation, public-sector]
   17  entities: ["incident:btee-awhm-developer-hosting-intrusion-2026-12", "actor:ven0m"]
   18  techniques: [T1657, T1199]
   19  affected_products: []
   20  cves: []
   21  sources:
        … 6 sources record(s) unchanged since a44087da7f52835d40896c394b49e419e9274d48, lines 22-45
   46    - url: "https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037"
   47      publisher: "Keystone-SDA via blue News"
   48      date: "2026-12-20"
   49      role: primary
   50    - url: "https://www.20min.ch/story/cyberangriff-im-wallis-hacker-erbeuten-sensible-daten-von-polizisten-und-richtern-103688828"
   51      publisher: "20 Minuten"
   52      date: "2026-12-20"
   53      role: corroborating
   54    - url: "https://www.letemps.ch/de/schweiz/wallis/daten-von-tausenden-walliser-staatsangestellten-bei-cyberangriff-gestohlen"
   55      publisher: "Le Temps (ATS)"
   56      date: "2026-12-20"
   57      role: corroborating
   58  closed_sources: []
   59  evidence:
        … 1 evidence record(s) unchanged since a44087da7f52835d40896c394b49e419e9274d48, lines 60-63
   64  verification: multi-source
   65  sourcing_note: >
   66    The federation's own notice and the statements of the Liddes commune and the tunnel operator, relayed by Keystone-SDA, are first-hand, while BTEE SA's own press release is read only through FrenchBreaches' report of it; the counts and the stolen data originate with Ven0m, whose archives FrenchBreaches and Cyberattaque.org analysed, and the link to BTEE's developer and to JM Contactless is Ven0m's claim. Keystone-SDA's text on blue News and Le Temps is one agency wire.
   67  confidence: medium
   68  references: ["2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily"]
   69  deep_dive: false
   70  deep_dive_category: null
   71  org_triage: null
   72  classification:
   73    reliability: B
   74    credibility: 2
   75  watchlist_hit: false
   76  actions: []
   77  updates:
   78  … 2026-12-20T04:32:51Z update: Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed and that Ven0m attributes to the Swiss provider JM Contactless SA, naming a Valais state-staff federation and, as potentially concerned, two communal administrations and the Grand-Saint-Bernard tunnel. They cite no public confirmation by the FMEP, the Kimai customers or the tunnel operator.
   87  … 2026-12-20T15:15:13Z correction: The FMEP confirmed the attack on its IT provider in its own notice of 2026-12-16, without naming the provider.
   94    - at: "2026-12-21T04:21:07Z"
   95      run_id: 2026-12-21T0355Z-intel
   96      type: update
   97      summary: >
   98        Keystone-SDA and 20 Minuten add statements from the commune of Liddes (personal data of several
   99        hundred people taken), the Great St Bernard tunnel operator (control-room e-mail address obtained,
  100        no ransom demand) and the cantonal police (informed on 2026-12-11), and relay the actors' claim of
  101        nearly 20,000 stolen e-mail addresses, almost 600 of them police records.
  102      fields: [body, classification, headline, sources, sourcing_note, summary, techniques, verification]
  103  migrated_from: null
  104  ---
  105  
  106  BTEE SA, a Swiss company specialised in airport safety, confirmed in a press release of 2026-12-14 an intrusion that affected its AWHM application, which airports use to manage wildlife hazard and analyse collisions between aircraft and animals; it says the attack hit the application's external developer's infrastructure, hosted on Infomaniak servers, and that its own systems were not compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). The group Ven0m claims data on 62 airports and says a dedicated server holds data of about thirty organisations; BTEE says the other organisations' data belongs to other clients of the same developer on that infrastructure ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Claimed items include data of 10,053 Swiss public employees, among them 594 police staff, a population register of 4,566 residents and information on 13 Swiss Air Force members; none is verified, FrenchBreaches could not confirm the extent of the claimed access, and no party discloses how the intruder got in ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Ven0m demands CHF 2,500 from the airports concerned and announced a possible publication for 18 and 19 December 2026 ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). FrenchBreaches says nothing currently shows that Infomaniak's own systems were compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)).
  107  
  108  **Exposure:** Swiss bodies whose applications a developer builds or hosts on shared dedicated servers; BTEE says other clients of the same developer sit on the affected infrastructure, and FrenchBreaches' report of its statement names no developer ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Customers of the IT provider behind the federation's member database are exposed as well: the federation and the commune of Liddes, which uses the same provider, have said they were affected ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). The Great St Bernard tunnel operator reports no consequences although the actors took its control-room e-mail address ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)), and its link to the provider is the actors' claim ([Cyberattaque.org, 2026-12-19](https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/)).
  109  
  110  **Defender takeaway:** ask each application vendor whether it shares hosting with the affected developer, and rotate credentials held in such applications if it does. Ven0m has since published archives that FrenchBreaches says include bcrypt password hashes in the Kimai files: a Valais public body, or a customer of JM Contactless that uses Kimai time tracking, should ask the provider whether its data is among them and reset the credentials concerned if so ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)). The actors claim almost 600 police records among the data ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)), and the federation warns members to be wary of unexpected e-mails, calls or messages that refer to personal information, since exact personal details do not make a message genuine ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)).
  111  
  112  ## Update — 2026-12-20T04:32:51Z   … unchanged since a44087da7f52835d40896c394b49e419e9274d48, 306 words, lines 112-115
  116  ## Correction — 2026-12-20T15:15:13Z   … unchanged since a44087da7f52835d40896c394b49e419e9274d48, 103 words, lines 116-119
  120  ## Update — 2026-12-21T04:21:07Z
  121  
  122  Keystone-SDA reported on 2026-12-20 that the Valais staff federation filed a criminal complaint, informed the cantonal data-protection commissioner and the authorities, and that the police opened an investigation ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). The Kantonspolizei Wallis told 20 Minuten it was informed of the incident on 11 December, and the federation gave no figure for the number of people affected ([20 Minuten, 2026-12-20](https://www.20min.ch/story/cyberangriff-im-wallis-hacker-erbeuten-sensible-daten-von-polizisten-und-richtern-103688828)).
  123  
  124  The commune of Liddes, which uses the same provider, also filed a complaint: its president told Keystone-SDA that personal data of several hundred people was taken, among them municipal employees, property owners and subscribers to an SMS information service, with no particularly sensitive information, and that the commune's systems are not affected ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). Le Temps notes that this assessment contradicts the claim circulated by Cyberattaque.org, which speaks of information on minors ([Le Temps, 2026-12-20](https://www.letemps.ch/de/schweiz/wallis/daten-von-tausenden-walliser-staatsangestellten-bei-cyberangriff-gestohlen)). The managing director of the Great St Bernard tunnel operator said the incident had no consequences for the company although the actors obtained the e-mail address of its control room, that the tunnel's operating system runs separately from the rest of the network, that no ransom demand arrived and that the company is not filing a complaint for now ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)).
  125  
  126  Keystone-SDA relays the perpetrators' darknet statement that almost 20,000 e-mail addresses were stolen, more than 10,000 of them professional, about 5,300 from education, just under 3,000 from the cantonal administration, 212 from social insurance, and that almost 600 records concern police officers; the federation's own data covers names, birth dates, private and e-mail addresses and in part the professional function ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). No outlet or victim names an access vector.

## This fire's changes, word by word (git diff -U0 --word-diff=plain a44087da7f52835d40896c394b49e419e9274d48: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "BTEE SA confirms an intrusion at its developer's infrastructure on Infom
headline: "Valais {+IT-provider attack hits+} staff federation [-FMEP confirms an attack on its IT provider;-]{+and Liddes commune;+} Ven0m [-ties its archives to the BTEE SA claim"-]{+claims nearly 20,000 addresses"+}
@@ -7 +7 @@ summary: >
  The[-Swiss airport-safety company BTEE SA confirmed on 2026-12-14 an intrusion at its external developer's infrastructure on Infomaniak servers that affected its AWHM application, not its own systems. Ven0m says a dedicated server holds data of about 30 organisations and has published archives it attributes to the Swiss provider JM Contactless SA. The-] Valais staff federation FMEP [-confirmed on 2026-12-16 that-]{+says+} its IT provider was attacked on [-2026-12-09-]{+2026-12-09,+} and {+Keystone-SDA reports+} that [-member-]{+the commune of Liddes, which uses the same provider, also lost personal+} data [-may have been extracted;-]{+of several hundred people; the Great St Bernard tunnel operator reports no consequences although the actors took its control-room e-mail address. Ven0m claims nearly 20,000 e-mail addresses, almost 600 of them police records, and ties the archives to+} the [-link-]{+provider JM Contactless SA and+} to [-BTEE's-]{+the+} developer [-is Ven0m's claim, and-]{+in BTEE SA's 2026-12-14 report;+} no access vector is disclosed.
@@ -9 +9 @@ discovered_at: "2026-12-16T04:36:30Z"
updated_at: [-"2026-12-20T04:32:51Z"-]{+"2026-12-21T04:21:07Z"+}
@@ -18 +18 @@ entities: ["incident:btee-awhm-developer-hosting-intrusion-2026-12", "actor:ven0
techniques: [-[T1657]-]{+[T1657, T1199]+}
@@ -45,0 +46,12 @@ sources:
  {+- url: "https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037"+}
{+    publisher: "Keystone-SDA via blue News"+}
{+    date: "2026-12-20"+}
{+    role: primary+}
{+  - url: "https://www.20min.ch/story/cyberangriff-im-wallis-hacker-erbeuten-sensible-daten-von-polizisten-und-richtern-103688828"+}
{+    publisher: "20 Minuten"+}
{+    date: "2026-12-20"+}
{+    role: corroborating+}
{+  - url: "https://www.letemps.ch/de/schweiz/wallis/daten-von-tausenden-walliser-staatsangestellten-bei-cyberangriff-gestohlen"+}
{+    publisher: "Le Temps (ATS)"+}
{+    date: "2026-12-20"+}
{+    role: corroborating+}
@@ -52 +64 @@ evidence:
verification: [-single-source-victim-]{+multi-source+}
@@ -54 +66 @@ sourcing_note: >
  {+The federation's own notice and the statements of the Liddes commune and the tunnel operator, relayed by Keystone-SDA, are first-hand, while+} BTEE SA's [-statement-]{+own press release+} is read {+only+} through FrenchBreaches' report of [-it, and-]{+it;+} the [-claims about-]{+counts and+} the stolen data originate with Ven0m, whose archives FrenchBreaches and Cyberattaque.org [-analysed. The FMEP confirmed the attack on its IT provider in its own notice of 2026-12-16;-]{+analysed, and+} the link[-Ven0m draws-] to BTEE's developer {+and to JM Contactless is Ven0m's claim. Keystone-SDA's text on blue News and Le Temps+} is [-unconfirmed.-]{+one agency wire.+}
@@ -61,2 +73,2 @@ classification:
  reliability: [-C-]{+B+}
  credibility: [-3-]{+2+}
@@ -81,0 +94,9 @@ updates:
  {+- at: "2026-12-21T04:21:07Z"+}
{+    run_id: 2026-12-21T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Keystone-SDA and 20 Minuten add statements from the commune of Liddes (personal data of several+}
{+      hundred people taken), the Great St Bernard tunnel operator (control-room e-mail address obtained,+}
{+      no ransom demand) and the cantonal police (informed on 2026-12-11), and relay the actors' claim of+}
{+      nearly 20,000 stolen e-mail addresses, almost 600 of them police records.+}
{+    fields: [body, classification, headline, sources, sourcing_note, summary, techniques, verification]+}
@@ -87 +108 @@ BTEE SA, a Swiss company specialised in airport safety, confirmed in a press rel
… FrenchBreaches' report of its statement names no developer ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). {+Customers of the IT provider behind the federation's member database are exposed … (70 words, whole in the current state above) … and its link to the provider is the actors' claim ([Cyberattaque.org, 2026-12-19](https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/)).+}
@@ -89 +110 @@ BTEE SA, a Swiss company specialised in airport safety, confirmed in a press rel
… them and reset the credentials concerned if so ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)). {+The actors claim almost 600 police records among the data ([Keystone-SDA via … (46 words, whole in the current state above) … since exact personal details do not make a message genuine ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)).+}
@@ -97,0 +119,8 @@ The FMEP had in fact confirmed the incident. In a notice of 2026-12-16 it says i

{+## Update — 2026-12-21T04:21:07Z+}

{+Keystone-SDA reported on 2026-12-20 that the Valais staff federation filed a criminal … (63 words, whole in the current state above) … gave no figure for the number of people affected ([20 Minuten, 2026-12-20](https://www.20min.ch/story/cyberangriff-im-wallis-hacker-erbeuten-sensible-daten-von-polizisten-und-richtern-103688828)).+}

{+The commune of Liddes, which uses the same provider, also filed a … (142 words, whole in the current state above) … is not filing a complaint for now ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)).+}

{+Keystone-SDA relays the perpetrators' darknet statement that almost 20,000 e-mail addresses were … (73 words, whole in the current state above) … via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). No outlet or victim names an access vector.+}

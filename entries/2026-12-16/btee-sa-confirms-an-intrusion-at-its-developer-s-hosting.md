---
schema: 1
kind: incident
title: "BTEE SA confirms an intrusion at its developer's infrastructure on Infomaniak servers; Ven0m claims data of about 30 organisations"
headline: "Valais IT-provider attack hits staff federation and Liddes commune; Ven0m claims nearly 20,000 addresses"
summary: >
  The Valais staff federation FMEP says its IT provider was attacked on 2026-12-09, and Keystone-SDA reports that the commune of Liddes, which uses the same provider, also lost personal data of several hundred people; the Great St Bernard tunnel operator reports no consequences although the actors took its control-room e-mail address. Ven0m claims nearly 20,000 e-mail addresses, almost 600 of them police records, and ties the archives to the provider JM Contactless SA and to the developer in BTEE SA's 2026-12-14 report; no access vector is disclosed.
discovered_at: "2026-12-16T04:36:30Z"
updated_at: "2026-12-21T04:21:07Z"
event_date: "2026-12-14"
run_id: 2026-12-16T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, supply-chain]
regions: [switzerland]
sectors: [aviation, public-sector]
entities: ["incident:btee-awhm-developer-hosting-intrusion-2026-12", "actor:ven0m"]
techniques: [T1657, T1199]
affected_products: []
cves: []
sources:
  - url: "https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo"
    publisher: "FrenchBreaches (reporting BTEE SA's press release of 2026-12-14)"
    date: "2026-12-15"
    role: primary
  - url: "https://frenchbreaches.com/alertes/jm-contactless-cyberattaque-fuite-donnees-festivals-suisse-mxv8dig6yhf9q9do59k"
    publisher: "FrenchBreaches (JM Contactless SA alert)"
    date: "2026-12-20"
    role: corroborating
  - url: "https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u"
    publisher: "FrenchBreaches (FMEP alert)"
    date: "2026-12-19"
    role: corroborating
  - url: "https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/"
    publisher: "FMEP (Fédération des magistrats, des enseignants et du personnel de l'État du Valais), member notice"
    date: "2026-12-16"
    role: primary
  - url: "https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7"
    publisher: "FrenchBreaches (Kimai Valais alert)"
    date: "2026-12-19"
    role: corroborating
  - url: "https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/"
    publisher: "Cyberattaque.org"
    date: "2026-12-19"
    role: corroborating
  - url: "https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037"
    publisher: "Keystone-SDA via blue News"
    date: "2026-12-20"
    role: primary
  - url: "https://www.20min.ch/story/cyberangriff-im-wallis-hacker-erbeuten-sensible-daten-von-polizisten-und-richtern-103688828"
    publisher: "20 Minuten"
    date: "2026-12-20"
    role: corroborating
  - url: "https://www.letemps.ch/de/schweiz/wallis/daten-von-tausenden-walliser-staatsangestellten-bei-cyberangriff-gestohlen"
    publisher: "Le Temps (ATS)"
    date: "2026-12-20"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The attack targeted the infrastructure of the application's external developer, hosted on Infomaniak servers. (translated from French)"
    original: "L'attaque a ciblé l'infrastructure du développeur externe de l'application, hébergée sur des serveurs d'Infomaniak."
    publisher: "FrenchBreaches (reporting BTEE SA's press release of 2026-12-14)"
    source_url: "https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo"
verification: multi-source
sourcing_note: >
  The federation's own notice and the statements of the Liddes commune and the tunnel operator, relayed by Keystone-SDA, are first-hand, while BTEE SA's own press release is read only through FrenchBreaches' report of it; the claimed counts of about 20,000 addresses and almost 600 police records originate with Ven0m, whose archives FrenchBreaches and Cyberattaque.org analysed, and the link to BTEE's developer and to JM Contactless is Ven0m's claim. Keystone-SDA's text on blue News and Le Temps is one agency wire.
confidence: medium
references: ["2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-12-20T04:32:51Z"
    run_id: 2026-12-20T0355Z-intel
    type: update
    summary: >
      Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed and that Ven0m
      attributes to the Swiss provider JM Contactless SA, naming a Valais state-staff federation and, as
      potentially concerned, two communal administrations and the Grand-Saint-Bernard tunnel. They cite no
      public confirmation by the FMEP, the Kimai customers or the tunnel operator.
    fields: [body, headline, sources, sourcing_note, summary]
  - at: "2026-12-20T15:15:13Z"
    run_id: 2026-12-20T1406Z-audit
    type: correction
    summary: >
      The FMEP confirmed the attack on its IT provider in its own notice of 2026-12-16, without naming the
      provider.
    fields: [body, headline, sources, sourcing_note, summary]
  - at: "2026-12-21T04:21:07Z"
    run_id: 2026-12-21T0355Z-intel
    type: update
    summary: >
      Keystone-SDA and 20 Minuten add statements from the commune of Liddes (personal data of several
      hundred people taken), the Great St Bernard tunnel operator (control-room e-mail address obtained,
      no ransom demand) and the cantonal police (informed on 2026-12-11), and relay the actors' claim of
      nearly 20,000 stolen e-mail addresses, almost 600 of them police records.
    fields: [body, classification, headline, sources, sourcing_note, summary, techniques, verification]
migrated_from: null
---

BTEE SA, a Swiss company specialised in airport safety, confirmed in a press release of 2026-12-14 an intrusion that affected its AWHM application, which airports use to manage wildlife hazard and analyse collisions between aircraft and animals; it says the attack hit the application's external developer's infrastructure, hosted on Infomaniak servers, and that its own systems were not compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). The group Ven0m claims data on 62 airports and says a dedicated server holds data of about thirty organisations; BTEE says the other organisations' data belongs to other clients of the same developer on that infrastructure ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Claimed items include data of 10,053 Swiss public employees, among them 594 police staff, a population register of 4,566 residents and information on 13 Swiss Air Force members; none is verified, FrenchBreaches could not confirm the extent of the claimed access, and no party discloses how the intruder got in ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Ven0m demands CHF 2,500 from the airports concerned and announced a possible publication for 18 and 19 December 2026 ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). FrenchBreaches says nothing currently shows that Infomaniak's own systems were compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)).

**Exposure:** Swiss bodies whose applications a developer builds or hosts on shared dedicated servers; BTEE says other clients of the same developer sit on the affected infrastructure, and FrenchBreaches' report of its statement names no developer ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Customers of the IT provider that manages the federation's member database ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)) are exposed as well: the federation and the commune of Liddes, which uses the same provider, have said they were affected ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). The Great St Bernard tunnel operator reports no consequences although the actors took its control-room e-mail address ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)), and its link to the provider is the actors' claim ([Cyberattaque.org, 2026-12-19](https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/)).

**Defender takeaway:** ask each application vendor whether it shares hosting with the affected developer, and rotate credentials held in such applications if it does. Ven0m has since published archives that FrenchBreaches says include bcrypt password hashes in the Kimai files: a Valais public body, or a customer of JM Contactless that uses Kimai time tracking, should ask the provider whether its data is among them and reset the credentials concerned if so ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)). The actors claim almost 600 police records among the data ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)), and the federation warns members to be wary of unexpected e-mails, calls or messages that refer to personal information, since exact personal details do not make a message genuine ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)).

## Update — 2026-12-20T04:32:51Z

Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed. FrenchBreaches reports on 2026-12-20 that the group attributes a new archive to the Swiss provider JM Contactless SA; recalling its earlier BTEE SA report, it writes that the group says the data attributed to JM Contactless comes from the same compromised infrastructure, and it found no public communication by JM Contactless confirming all the claimed information ([FrenchBreaches, 2026-12-20](https://frenchbreaches.com/alertes/jm-contactless-cyberattaque-fuite-donnees-festivals-suisse-mxv8dig6yhf9q9do59k)). FrenchBreaches analysed a 43.7 MB archive that Ven0m says it released after compromising JM Contactless SA; it carries data Ven0m attributes to the federation of magistrates, teachers and staff of the State of Valais (FMEP), with 19,975 distinct e-mail strings, 8,373 of them on the Valais State domain and its subdomains; FrenchBreaches found nothing establishing that the cantonal administration's own systems were compromised ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u)), and the FMEP had confirmed on 2026-12-16 that its IT provider, which manages its member database, was attacked on 2026-12-09 and that part of that database may have been extracted ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)). Six database files from Kimai time-tracking installations hold 446 distinct e-mail addresses, tens of thousands of work records from January 2020 to July 2026 and 445 distinct bcrypt password hashes, and Ven0m claims absence reasons (illness, accident, military service) too; the potentially concerned organisations are two communal administrations, the Grand-Saint-Bernard tunnel and two construction firms, and no confirmation by them was found ([FrenchBreaches, 2026-12-19](https://frenchbreaches.com/alertes/valais-kimai-fuite-donnees-salaries-communes-mxuyw7aa1un3lguxk7)). Cyberattaque.org analysed a 30.9 MB archive that Ven0m released with data attributed to the tunnel operator, with the source code of a maintenance-management application, private cryptographic keys and certificates, and a 33-table SQL database of personnel data and bcrypt password hashes; it says Ven0m also claims control-room credentials, whose validity is unverified, that nothing establishes control of the tunnel's installations or a disruption of its operation, and that it found no public confirmation by the operator ([Cyberattaque.org, 2026-12-19](https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/)).

## Correction — 2026-12-20T15:15:13Z

The FMEP had in fact confirmed the incident. In a notice of 2026-12-16 it says its IT provider, which manages its member database, was hit by a cyberattack on 2026-12-09 that started in another client's environment and touched several organisations using its services, that it learned of it on 2026-12-14, and that part of the database (names, birth dates, private addresses, e-mail addresses and, for some members, profession) may have been extracted, while bank data and passwords are not concerned on present information ([FMEP, 2026-12-16](https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/)). The FMEP does not name the provider, so the link Ven0m draws to BTEE's developer remains its claim.

## Update — 2026-12-21T04:21:07Z

Keystone-SDA reported on 2026-12-20 that the Valais staff federation filed a criminal complaint, informed the cantonal data-protection commissioner and the authorities, and that the police opened an investigation ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). The Kantonspolizei Wallis told 20 Minuten it was informed of the incident on 11 December, and the federation gave no figure for the number of people affected ([20 Minuten, 2026-12-20](https://www.20min.ch/story/cyberangriff-im-wallis-hacker-erbeuten-sensible-daten-von-polizisten-und-richtern-103688828)).

The commune of Liddes, which uses the same provider, also filed a complaint: its president told Keystone-SDA that personal data of several hundred people was taken, among them municipal employees, property owners and subscribers to an SMS information service, with no particularly sensitive information, and that the commune's systems are not affected ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). Le Temps notes that this assessment contradicts the claim circulated by Cyberattaque.org, which speaks of information on minors ([Le Temps, 2026-12-20](https://www.letemps.ch/de/schweiz/wallis/daten-von-tausenden-walliser-staatsangestellten-bei-cyberangriff-gestohlen)). The managing director of the Great St Bernard tunnel operator said the incident had no consequences for the company although the actors obtained the e-mail address of its control room, that the tunnel's operating system runs separately from the rest of the network, that no ransom demand arrived and that the company is not filing a complaint for now ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)).

Keystone-SDA relays the perpetrators' darknet statement that almost 20,000 e-mail addresses were stolen, more than 10,000 of them professional, about 5,300 from education, just under 3,000 from the cantonal administration, 212 from social insurance, and that almost 600 records concern police officers; the federation's own data covers names, birth dates, private and e-mail addresses and in part the professional function ([Keystone-SDA via blue News, 2026-12-20](https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037)). No outlet or victim names an access vector.

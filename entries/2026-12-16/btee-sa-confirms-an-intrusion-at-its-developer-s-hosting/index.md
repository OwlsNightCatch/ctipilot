---
schema: 1
kind: incident
title: "BTEE SA confirms an intrusion at its developer's infrastructure on Infomaniak servers; Ven0m claims data of about 30 organisations"
headline: "BTEE SA confirms intrusion at its developer's hosting; Ven0m claims about 30 organisations' data"
summary: >
  The Swiss airport-safety company BTEE SA confirmed on 2026-12-14 an intrusion that hit its external developer's infrastructure, hosted on Infomaniak servers, and affected its AWHM application; it says its own systems were not compromised. The group Ven0m claims data of about 30 organisations from the same dedicated server, among them Swiss public employees and a population register, and announced a possible publication on 18 and 19 December. The claims are unverified and no access vector is disclosed.
discovered_at: "2026-12-16T04:36:30Z"
updated_at: null
event_date: "2026-12-14"
run_id: 2026-12-16T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, supply-chain]
regions: [switzerland]
sectors: [aviation, public-sector]
entities: ["incident:btee-awhm-developer-hosting-intrusion-2026-12", "actor:ven0m"]
techniques: [T1657]
affected_products: []
cves: []
sources:
  - url: "https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo"
    publisher: "FrenchBreaches (reporting BTEE SA's press release of 2026-12-14)"
    date: "2026-12-15"
    role: primary
closed_sources: []
evidence:
  - quote: "The attack targeted the infrastructure of the application's external developer, hosted on Infomaniak servers. (translated from French)"
    original: "L'attaque a ciblé l'infrastructure du développeur externe de l'application, hébergée sur des serveurs d'Infomaniak."
    publisher: "FrenchBreaches (reporting BTEE SA's press release of 2026-12-14)"
    source_url: "https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo"
verification: single-source-victim
sourcing_note: >
  BTEE SA's statement is read through FrenchBreaches' report of it, and every claim about the extent of the stolen data comes from Ven0m through the same aggregator; no second outlet was found.
confidence: medium
references: ["2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: C
  credibility: 3
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

BTEE SA, a Swiss company specialised in airport safety, confirmed in a press release of 2026-12-14 an intrusion that affected its AWHM application, which airports use to manage wildlife hazard and analyse collisions between aircraft and animals; it says the attack hit the application's external developer's infrastructure, hosted on Infomaniak servers, and that its own systems were not compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). The group Ven0m claims data on 62 airports and says a dedicated server holds data of about thirty organisations; BTEE says the other organisations' data belongs to other clients of the same developer on that infrastructure ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Claimed items include data of 10,053 Swiss public employees, among them 594 police staff, a population register of 4,566 residents and information on 13 Swiss Air Force members; none is verified, FrenchBreaches could not confirm the extent of the claimed access, and no party discloses how the intruder got in ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). Ven0m demands CHF 2,500 from the airports concerned and announced a possible publication for 18 and 19 December 2026 ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)). FrenchBreaches says nothing currently shows that Infomaniak's own systems were compromised ([FrenchBreaches, 2026-12-15](https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo)).

**Exposure:** Swiss bodies whose applications a developer builds or hosts on shared dedicated servers; BTEE says other clients of the same developer sit on the affected infrastructure, and the developer is not named.

**Defender takeaway:** ask each application vendor whether it shares hosting with the affected developer, and rotate credentials held in such applications if it does; Ven0m announced a possible publication on 18 and 19 December 2026, with the exact timing unconfirmed.

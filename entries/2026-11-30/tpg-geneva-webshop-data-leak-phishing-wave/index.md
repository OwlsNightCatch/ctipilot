---
schema: 1
kind: incident
title: "Transports publics genevois (TPG): an incident on the online shop could have exposed customer contact data that a phishing wave with a cloned TPG page used from 2026-11-24; the shop and the evomoov management platforms for employers and public bodies are offline"
headline: "TPG Geneva: webshop incident may have exposed customer data now used in phishing; evomoov platforms offline"
summary: >
  TPG, the canton of Geneva's autonomous public transport operator, said on 2026-11-27 that a security incident on its online shop could have given unauthorised third parties access to personal data of part of its customers, the source of the data used in a phishing wave that began on 2026-11-24 with e-mails and SMS in TPG's visual identity and a cloned page that asked for personal and bank details. TPG took the shop and, as a precaution, the evomoov management platforms for employers and public bodies offline and has told BACS, the federal data protection commissioner and the prosecutor; it states no access route, customer count or actor.
discovered_at: "2026-11-30T04:27:00Z"
updated_at: null
event_date: "2026-11-27"
run_id: 2026-11-30T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, phishing]
regions: [switzerland]
sectors: [transport, public-sector]
entities: ["incident:tpg-geneva-webshop-data-leak-phishing-2026-11"]
techniques: [T1598.003]
affected_products: []
cves: []
sources:
  - url: "https://www.tdg.ch/tpg-une-fuite-de-donnees-a-lorigine-de-la-campagne-de-hameconnage-775193478168"
    publisher: "Tribune de Genève (relays the TPG statement)"
    date: "2026-11-27"
    role: primary
  - url: "https://libnanews.com/geneve-les-tpg-desactivent-leur-boutique-apres-une-fuite-de-donnees/"
    publisher: "Libnanews (relays the TPG communiqué of 2026-11-27)"
    date: "2026-11-28"
    role: corroborating
  - url: "https://www.watson.ch/fr/suisse/transports/959438299-une-arnaque-vise-les-usagers-des-tpg-a-geneve"
    publisher: "watson.ch (ATS wire, TPG statement)"
    date: "2026-11-26"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Would have allowed unauthorised third parties to access personal information of part of its customer base (translated from French)."
    original: "aurait permis à des tiers non autorisés d’accéder aux informations personnelles d’une partie de sa clientèle"
    publisher: "Tribune de Genève (relays the TPG statement)"
    source_url: "https://www.tdg.ch/tpg-une-fuite-de-donnees-a-lorigine-de-la-campagne-de-hameconnage-775193478168"
  - quote: "A complaint has been filed with the cantonal police and the public prosecutor's office (translated from French)."
    original: "Une plainte a été déposée auprès de la police cantonale et du Ministère public."
    publisher: "Tribune de Genève (relays the TPG statement)"
    source_url: "https://www.tdg.ch/tpg-une-fuite-de-donnees-a-lorigine-de-la-campagne-de-hameconnage-775193478168"
  - quote: "The Federal Office for Cybersecurity and the Federal Data Protection and Information Commissioner have been informed (translated from French)."
    original: "L’Office fédéral de la cybersécurité et le Préposé fédéral à la protection des données ont été informés."
    publisher: "Libnanews (relays the TPG communiqué of 2026-11-27)"
    source_url: "https://libnanews.com/geneve-les-tpg-desactivent-leur-boutique-apres-une-fuite-de-donnees/"
verification: single-source-victim
sourcing_note: >
  Every account is TPG's own statement as relayed by Tribune de Genève, the ATS wire (watson.ch) and Libnanews, so the victim is the single source. TPG's wording is conditional (the incident could have allowed third-party access) and it gives no customer count, access route or actor.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

TPG, the autonomous public transport operator of the canton of Geneva, said on 2026-11-27 that a security incident on its online shop could have allowed unauthorised third parties to access personal data of part of its customers (names, dates of birth, contact details) and is the origin of a phishing wave ([Tribune de Genève, 2026-11-27](https://www.tdg.ch/tpg-une-fuite-de-donnees-a-lorigine-de-la-campagne-de-hameconnage-775193478168)). The wave's e-mails and SMS reached customers on 2026-11-24 and led to a cloned page that asked for personal and bank details ([Libnanews, 2026-11-28](https://libnanews.com/geneve-les-tpg-desactivent-leur-boutique-apres-une-fuite-de-donnees/)), and they used TPG's visual identity ([watson.ch, 2026-11-26](https://www.watson.ch/fr/suisse/transports/959438299-une-arnaque-vise-les-usagers-des-tpg-a-geneve)). TPG switched off the shop and, as a precaution, the evomoov management platforms for employers and public bodies, and filed a complaint with the cantonal police and the public prosecutor ([Tribune de Genève, 2026-11-27](https://www.tdg.ch/tpg-une-fuite-de-donnees-a-lorigine-de-la-campagne-de-hameconnage-775193478168)); it informed the Federal Office for Cybersecurity and the federal data protection commissioner ([Libnanews, 2026-11-28](https://libnanews.com/geneve-les-tpg-desactivent-leur-boutique-apres-une-fuite-de-donnees/)), gave no customer count, and the reports name no access route or actor.

**Exposure:** customers of the TPG online shop, whom TPG says it informed by e-mail; the evomoov platforms for employers and public bodies were switched off as a precaution, and no report says whether data held there was exposed ([Tribune de Genève, 2026-11-27](https://www.tdg.ch/tpg-une-fuite-de-donnees-a-lorigine-de-la-campagne-de-hameconnage-775193478168)).

**Detection:** inbound e-mail and SMS that use TPG's visual identity and link to a cloned page, which surface in mail-gateway and user-reported phishing telemetry and in proxy and DNS logs as clicks to that page ([watson.ch, 2026-11-26](https://www.watson.ch/fr/suisse/transports/959438299-une-arnaque-vise-les-usagers-des-tpg-a-geneve)).

**Triage:** TPG says it never asks for personal or bank data by e-mail or SMS, so a TPG-branded message that does is fraudulent, whatever personal details it quotes ([Tribune de Genève, 2026-11-27](https://www.tdg.ch/tpg-une-fuite-de-donnees-a-lorigine-de-la-campagne-de-hameconnage-775193478168)).

**Defender takeaway:** Geneva communes, cantonal bodies and other employers that use evomoov should tell staff to treat TPG-branded requests for personal or bank data as fraud and to report clicks; no patch or hunt follows from the sources.

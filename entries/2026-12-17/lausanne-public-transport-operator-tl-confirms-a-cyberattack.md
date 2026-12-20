---
schema: 1
kind: incident
title: "Lausanne public transport operator tl confirms a cyberattack and the theft of customer identity, subscription and contact data"
headline: "tl (Lausanne transport) confirms customer data stolen in cyberattack; no bank data or passwords taken"
summary: >
  The Lausanne-region public transport operator tl confirmed on 2026-12-16 a cyberattack on some of its servers, with the first disruption on the evening of 2026-12-15, and said on 2026-12-18 that customer data was stolen: identity and subscription information, postal and e-mail addresses and phone numbers, but no bank details or passwords. tl has seen no fraudulent use, does not state how many customers are affected and the accounts name no vector or actor; as of 2026-12-18, transport runs normally, but traveller information platforms are not fully working.
discovered_at: "2026-12-17T04:29:43Z"
updated_at: "2026-12-19T04:56:10Z"
event_date: "2026-12-15"
run_id: 2026-12-17T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach]
regions: [switzerland]
sectors: [transport, public-sector]
entities: ["incident:transports-publics-lausannois-cyberattack-2026-12"]
techniques: []
affected_products: []
cves: []
sources:
  - url: "https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313"
    publisher: "Le Matin"
    date: "2026-12-16"
    role: primary
  - url: "https://www.20min.ch/fr/story/lausanne-un-gros-couac-informatique-perturbe-les-tl-depuis-mardi-soir-103686234"
    publisher: "20 Minutes"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/"
    publisher: "Radio LFM (ATS)"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"
    publisher: "blue News (Keystone-ATS)"
    date: "2026-12-18"
    role: corroborating
  - url: "https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees"
    publisher: "Watson (FR)"
    date: "2026-12-18"
    role: corroborating
  - url: "https://www.20min.ch/fr/story/vaud-des-donnees-personnelles-volees-lors-d-une-cyberattaque-des-tl-103687923"
    publisher: "20 Minutes"
    date: "2026-12-18"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The company confirmed in a press release on Wednesday morning that some of its servers had been targeted. (translated from French)"
    original: "L'entreprise a confirmé mercredi matin dans un communiqué que certains de ses serveurs avaient été ciblés."
    publisher: "Le Matin"
    source_url: "https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313"
  - quote: "The data concern customer identity and information linked to their subscriptions: postal and e-mail addresses, as well as telephone details. (translated from French)"
    original: "Les données concernent l'identité de clientes et clients et des informations liées à leurs abonnements: adresses postales et électroniques, ainsi que les coordonnées téléphoniques."
    publisher: "blue News (Keystone-ATS)"
    source_url: "https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"
  - quote: "No bank details, passwords or other confidential information were stolen, as tl never asks its customers to send them. (translated from French)"
    original: "Aucune coordonnée bancaire ni aucun mot de passe ou autre information confidentielle n'ont été dérobés, les tl ne demandant jamais à leur clientèle leur transmission"
    publisher: "blue News (Keystone-ATS)"
    source_url: "https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"
verification: single-source-victim
sourcing_note: >
  The press relays tl's own communiqués of 2026-12-16 and 2026-12-18, whose text was not found on t-l.ch (a holding page), so tl's wording is known only through the relays, which are one source in substance; blue News carries the 2026-12-18 communiqué at length and Watson and 20 Minutes repeat it.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-12-19T04:56:10Z"
    run_id: 2026-12-19T0355Z-intel
    type: update
    summary: >
      tl said in a communiqué on 2026-12-18 that customer data was stolen in the cyberattack: identity and
      subscription information, postal and e-mail addresses and telephone numbers, but no bank details or
      passwords, with no fraudulent use seen and the number of customers affected not stated.
    fields: [body, evidence, headline, sources, sourcing_note, summary, title]
  - at: "2026-12-20T15:15:13Z"
    run_id: 2026-12-20T1406Z-audit
    type: correction
    internal: true
    summary: >
      Theme tag ot-ics replaced by data-breach: no source states an operational-technology impact, and the
      entry is about customer-data theft.
    fields: [tags]
migrated_from: null
---

The Lausanne-region public transport operator tl confirmed that a cyberattack targeted some of its servers, with the first disruption on a Tuesday evening ([Le Matin, 2026-12-16](https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313); [20 Minutes, 2026-12-16](https://www.20min.ch/fr/story/lausanne-un-gros-couac-informatique-perturbe-les-tl-depuis-mardi-soir-103686234)). In a Friday communiqué it says customer identity, subscription, postal and e-mail address and telephone data was stolen, but no bank details or passwords, that it has seen no fraudulent use and does not state how many customers are affected ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530); [Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)). No account names a vector or an actor.

**Exposure:** customers and subscribers of tl (canton of Vaud), whom tl could not yet contact individually as of 2026-12-18.

**Defender takeaway:** no vector or actor is named, so no control change follows from the attack itself; the transferable point is notification readiness: tl announced the theft three days after the first disruption while still unable to contact the people concerned directly ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530); [Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)), and its visible outage stems from protective measures taken afterwards ([Radio LFM, 2026-12-16](https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/)), so decide in advance how you would reach customers or citizens whose contact data left and which public-facing systems you would take offline meanwhile.

## Update — 2026-12-19T04:56:10Z

In a communiqué issued on 2026-12-18 and relayed by Keystone-ATS, tl says customer data was stolen in the cyberattack: customer identity and subscription-related information, postal and e-mail addresses and telephone numbers ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)). tl states that no bank details, passwords or other confidential information were taken ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)) and that it has seen no fraudulent use so far; it does not state how many customers are affected and cannot yet contact the people potentially concerned individually ([Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)). It says it reported the incident to the data-protection and cybersecurity authorities and to its partner public authorities, and that the traveller information tools and platforms were still not fully functional while transport ran normally ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)). 20 Minutes dates the attack to Tuesday 15 December ([20 Minutes, 2026-12-18](https://www.20min.ch/fr/story/vaud-des-donnees-personnelles-volees-lors-d-une-cyberattaque-des-tl-103687923)), while blue News writes that tl detected it on Wednesday ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)).

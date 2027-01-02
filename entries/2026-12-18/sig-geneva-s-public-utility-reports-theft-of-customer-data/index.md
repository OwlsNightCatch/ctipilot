---
schema: 1
kind: incident
title: "SIG, Geneva's public utility, reports theft of customer data; no bank data or passwords taken"
headline: "SIG, Geneva's public utility, reports theft of customer data; phishing is the stated risk"
summary: >
  Services industriels de Genève (SIG) says that data of private customers was stolen on 2026-12-16, mainly customer and contract numbers, postal and e-mail addresses and phone numbers; 20 Minutes reports that SIG's first findings count 13,130 of its 225,000 customers. SIG says no bank data or passwords were taken and businesses are not affected; it e-mailed those concerned, suspended some digital services and applied recent security updates. SIG names no vector or actor; the press cites a hedged online-form flaw and an unconfirmed actor suggestion, and phishing in SIG's name is the stated risk.
discovered_at: "2026-12-18T04:33:20Z"
updated_at: "2026-12-20T04:32:51Z"
event_date: "2026-12-16"
run_id: 2026-12-18T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, phishing]
regions: [switzerland]
sectors: [public-sector]
entities: ["incident:sig-geneve-customer-data-theft-2026-12"]
techniques: [T1190]
affected_products: []
cves: []
sources:
  - url: "https://ww2.sig-ge.ch/vol-donnees"
    publisher: "SIG"
    date: "2026-12-18"
    role: primary
  - url: "https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124"
    publisher: "Keystone-ATS via bluewin"
    date: "2026-12-17"
    role: corroborating
  - url: "https://www.20min.ch/fr/story/geneve-apres-les-tpg-les-sig-victimes-d-un-vol-de-donnees-en-ligne-103687386"
    publisher: "20 Minutes"
    date: "2026-12-17"
    role: corroborating
  - url: "https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272"
    publisher: "20 Minutes (second report)"
    date: "2026-12-19"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The data theft only concerns private customers. Businesses are not affected. (translated from French)"
    original: "Le vol de données ne concerne que les clients particuliers. Les entreprises ne sont pas touchées."
    publisher: "SIG"
    source_url: "https://ww2.sig-ge.ch/vol-donnees"
  - quote: "As soon as the incident was identified, SIG cut access and temporarily deactivated the form. (translated from French)"
    original: "Dès que l'incident a été identifié, les SIG ont coupé les accès et désactivé temporairement le formulaire."
    publisher: "Keystone-ATS via bluewin"
    source_url: "https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124"
verification: single-source-victim
sourcing_note: >
  SIG's own notice, which prints no date and was read on 2026-12-18 and again on 2026-12-20, is the primary source; Keystone-ATS and 20 Minutes relay SIG's statement of 2026-12-17, which 20 Minutes calls a communiqué. The notice gives a magnitude of several thousand customers and no vector; 20 Minutes' second report of 2026-12-19 carries the exact count, which it attributes to SIG's first findings, and relays the Tribune de Genève, whose article was not read, for the online-form flaw and an unnamed specialist's actor suggestion.
confidence: medium
references:
  - 2026-11-30/tpg-geneva-webshop-data-leak-phishing-wave
  - 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily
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
      20 Minutes reports that SIG's first findings count 13,130 of its 225,000 customers and, citing the
      Tribune de Genève, that the attackers would have exploited a flaw in an online form on SIG's
      website; a dark-web monitoring specialist suggests a possible link with the Infomaniak attack and
      the group N0M, which neither the authorities nor the companies confirm.
    fields: [body, references, sources, sourcing_note, summary, techniques]
migrated_from: null
---

Services industriels de Genève (SIG) says that on 2026-12-16 data of several thousand private customers, mainly customer and contract numbers, postal and e-mail addresses and phone numbers, was stolen; no bank data or passwords were taken and businesses are not affected ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees)). Keystone-ATS and 20 Minutes place the theft in an online service ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124); [20 Minutes, 2026-12-17](https://www.20min.ch/fr/story/geneve-apres-les-tpg-les-sig-victimes-d-un-vol-de-donnees-en-ligne-103687386)). Neither SIG nor the relays name a vector or an actor ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees); [Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124); [20 Minutes, 2026-12-17](https://www.20min.ch/fr/story/geneve-apres-les-tpg-les-sig-victimes-d-un-vol-de-donnees-en-ligne-103687386)).

SIG warns of follow-on e-mails, texts or WhatsApp messages posing as SIG and advises checking the sender ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees)), and Keystone-ATS reports no fraudulent use observed ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124)).

**Defender takeaway:** a public utility or shared-service portal that runs a customer-facing online form should expect messages in its own name that quote real customer and contract numbers, and brief its staff and customers on that before they arrive; SIG itself gives no vector to hunt for, and the one press report of one, a flaw in an online form, is hedged ([20 Minutes, 2026-12-19](https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272)).

## Update — 2026-12-20T04:32:51Z

20 Minutes reports that SIG's first investigation shows data of 13,130 of its 225,000 customers was taken and, citing the Tribune de Genève, that the attackers would have exploited a flaw in an online form on SIG's website; SIG's own notice gives no exact count and no vector ([20 Minutes, 2026-12-19](https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272); [SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees)). A dark-web monitoring specialist interviewed by the Tribune de Genève suggests a possible link with the early-December Infomaniak attack and the group N0M, which neither the authorities nor the companies concerned confirm; SIG sees no apparent link, and Infomaniak says SIG's customer data does not come from its attack ([20 Minutes, 2026-12-19](https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272)).

---
schema: 1
kind: incident
title: "SIG, Geneva's public utility, reports theft of customer data; no bank data or passwords taken"
headline: "SIG, Geneva's public utility, reports theft of customer data; phishing is the stated risk"
summary: >
  Services industriels de Genève (SIG) says that data of several thousand private customers was stolen on 2026-12-16: customer and contract numbers, postal and e-mail addresses and phone numbers, mainly. SIG says no bank data or passwords were taken and businesses are not affected; it e-mailed the customers concerned, suspended some digital services and applied recent security updates, and told the Confederation. No vector or actor is published and no fraudulent use had been observed; phishing in SIG's name is the stated risk.
discovered_at: "2026-12-18T04:33:20Z"
updated_at: null
event_date: "2026-12-16"
run_id: 2026-12-18T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, phishing]
regions: [switzerland]
sectors: [public-sector]
entities: ["incident:sig-geneve-customer-data-theft-2026-12"]
techniques: []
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
  SIG's own notice, which prints no date and was read on 2026-12-18, is the primary source; Keystone-ATS and 20 Minutes relay SIG's statement of 2026-12-17, which 20 Minutes calls a communiqué. None of the three says what flaw the security fixes closed, and SIG gives a magnitude of several thousand customers, not an exact count.
confidence: medium
references:
  - 2026-11-30/tpg-geneva-webshop-data-leak-phishing-wave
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

Services industriels de Genève (SIG) says that on 2026-12-16 data of several thousand private customers, mainly customer and contract numbers, postal and e-mail addresses and phone numbers, was stolen; no bank data or passwords were taken and businesses are not affected ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees)). Keystone-ATS and 20 Minutes place the theft in an online service ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124); [20 Minutes, 2026-12-17](https://www.20min.ch/fr/story/geneve-apres-les-tpg-les-sig-victimes-d-un-vol-de-donnees-en-ligne-103687386)). SIG e-mailed those concerned and suspended some digital services; neither SIG nor the relays name a vector or an actor ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees); [Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124); [20 Minutes, 2026-12-17](https://www.20min.ch/fr/story/geneve-apres-les-tpg-les-sig-victimes-d-un-vol-de-donnees-en-ligne-103687386)).

SIG warns of follow-on e-mails, texts or WhatsApp messages posing as SIG and advises checking the sender ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees)), and Keystone-ATS reports no fraudulent use observed ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124)).

**Defender takeaway:** a public utility or shared-service portal that runs a customer-facing online form should expect messages in its own name that quote real customer and contract numbers, and brief its staff and customers on that before they arrive; SIG gives no vector to hunt for.

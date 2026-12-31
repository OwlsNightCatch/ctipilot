---
schema: 1
kind: outage
title: "Geneva University Hospitals (HUG): storage failure takes hospital IT down, automatic failover did not trigger"
headline: "HUG outage: one of two mirrored data centres partly failed, and the automatic switch to the second was blocked"
summary: >
  A storage failure took down IT at Geneva University Hospitals on 21 December, and automatic failover to the second data centre did not trigger. HUG postponed 49 operations and rules out a cyberattack as of 22 December. Test failover with a primary that fails only in part.
discovered_at: "2026-12-31T07:44:21Z"
updated_at: null
event_date: "2026-12-21"
run_id: 2026-12-27T1406Z-audit
priority: notable
immediate_action: null
tags: [outage]
regions: [switzerland]
sectors: [healthcare, public-sector]
entities: []
techniques: []
affected_products: []
cves: []
sources:
  - url: "https://www.hug.ch/node/51236"
    publisher: "Geneva University Hospitals (HUG)"
    date: "2026-12-22"
    role: primary
  - url: "https://www.rts.ch/info/regions/geneve/2026/article/hug-une-importante-panne-informatique-perturbe-les-soins-29455754.html"
    publisher: "RTS"
    date: "2026-12-21"
    role: corroborating
  - url: "https://www.rts.ch/info/regions/geneve/2026/article/hug-la-panne-informatique-est-en-grande-partie-resolue-29456341.html"
    publisher: "RTS"
    date: "2026-12-22"
    role: corroborating
  - url: "https://www.bluewin.ch/fr/infos/suisse/hug-un-mat-riel-d-fectueux-l-origine-de-la-panne-li.3727432"
    publisher: "Keystone-ATS via bluewin"
    date: "2026-12-24"
    role: corroborating
closed_sources: []
evidence:
  - quote: "the systems kept detecting residual activity on the main infrastructure (translated from French)"
    original: "les systèmes ont continué à détecter une activité résiduelle sur l'infrastructure principale"
    publisher: "Geneva University Hospitals (HUG)"
    source_url: "https://www.hug.ch/node/51236"
  - quote: "No trace of external malicious activity was found. (translated from French)"
    original: "Aucune trace d’activité malveillante externe n’a été constatée."
    publisher: "Geneva University Hospitals (HUG)"
    source_url: "https://www.hug.ch/node/51236"
  - quote: "in part of the storage system of one of our two operating data centres (translated from French)"
    original: "dans une partie du système de stockage de l'un de nos deux centres de données en opérations"
    publisher: "Keystone-ATS via bluewin"
    source_url: "https://www.bluewin.ch/fr/infos/suisse/hug-un-mat-riel-d-fectueux-l-origine-de-la-panne-li.3727432"
verification: single-source
sourcing_note: >
  Cause and figures come from the hospital itself; RTS adds the redirected patients from its own reporting.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
surface_hit: false
actions: []
updates: []
migrated_from: null
---

At 03:45 on 21 December a central IT component failed at Geneva University Hospitals and had to be replaced. HUG runs two mirrored data centres, but its systems kept detecting residual activity on the main infrastructure, and that blocked the automatic switch to the backup site. Essential systems came back step by step from 23:30. HUG rules out a cyberattack and says it found no trace of external malicious activity ([HUG, 2026-12-22](https://www.hug.ch/node/51236)). The defective hardware sat in part of the storage system of one data centre, where the hospital's applications run. The head of digital transformation says it was under warranty, maintained and not obsolete ([Keystone-ATS via bluewin, 2026-12-24](https://www.bluewin.ch/fr/infos/suisse/hug-un-mat-riel-d-fectueux-l-origine-de-la-panne-li.3727432)). The director general had spoken of an obsolete component on the first day ([RTS, 2026-12-21](https://www.rts.ch/info/regions/geneve/2026/article/hug-une-importante-panne-informatique-perturbe-les-soins-29455754.html)).

HUG postponed 49 planned operations and carried out 23 urgent ones ([RTS, 2026-12-22](https://www.rts.ch/info/regions/geneve/2026/article/hug-la-panne-informatique-est-en-grande-partie-resolue-29456341.html)). Staff worked on paper without e-mail, the public website was still unreachable in the late afternoon, and RTS says about 30 emergency patients went to the Hôpital de la Tour. The outage also hit Plexus Santé, the logistics platform HUG shares with Lausanne's university hospital CHUV ([RTS, 2026-12-21](https://www.rts.ch/info/regions/geneve/2026/article/hug-une-importante-panne-informatique-perturbe-les-soins-29455754.html)).

**Exposure:** any mirrored pair whose failover waits for the primary to go silent. A shared service hosted at one partner, like Plexus Santé here, can affect every partner.

**Defender takeaway:** test failover with a primary that fails only in part, such as storage lost while hosts still answer. Write down who may force the switch by hand, and after how long.

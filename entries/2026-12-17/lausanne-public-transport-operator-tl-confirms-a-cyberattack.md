---
schema: 1
kind: incident
title: "Lausanne public transport operator tl confirms a cyberattack on some servers; its website, app and real-time information are disrupted"
headline: "tl, Lausanne's transport operator, confirms a cyberattack; protective measures disrupt services, tl says contained"
summary: >
  The Lausanne-region public transport operator tl confirmed on 2026-12-16 a cyberattack on some of its servers, with the first disruption on the evening of 2026-12-15; the disruption to its website, app, customer service and real-time information stems from the protective measures it took, and tl says the threat is contained. No source names a vector, an actor or whether data left.
discovered_at: "2026-12-17T04:29:43Z"
updated_at: null
event_date: "2026-12-15"
run_id: 2026-12-17T0355Z-intel
priority: routine
immediate_action: null
tags: [ot-ics]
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
  - url: "https://www.ictjournal.ch/news/2026-12-16/les-transports-publics-lausannois-a-leur-tour-victimes-dune-cyberattaque"
    publisher: "ICTjournal"
    date: "2026-12-16"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The company confirmed in a press release on Wednesday morning that some of its servers had been targeted. (translated from French)"
    original: "L'entreprise a confirmé mercredi matin dans un communiqué que certains de ses serveurs avaient été ciblés."
    publisher: "Le Matin"
    source_url: "https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313"
verification: single-source-victim
sourcing_note: >
  The press relays tl's own communiqué, whose text was not found, so tl's wording is known only through the relays, which are one source in substance.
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
updates: []
migrated_from: null
---

The Lausanne-region public transport operator tl confirmed in a press release that a cyberattack targeted some of its servers ([Le Matin, 2026-12-16](https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313)), and says the disruptions result from the protective measures taken afterwards ([Radio LFM, 2026-12-16](https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/)). In its article of 2026-12-16, 20 Minutes dates the start of the disruption to Tuesday evening, and tl told it that it secured its systems at once and considers the threat now contained, and on 2026-12-16 the website, the app, customer service and real-time information were still affected ([20 Minutes, 2026-12-16](https://www.20min.ch/fr/story/lausanne-un-gros-couac-informatique-perturbe-les-tl-depuis-mardi-soir-103686234)). ICTjournal reports that the nature of the attack and any data compromise are not stated ([ICTjournal, 2026-12-16](https://www.ictjournal.ch/news/2026-12-16/les-transports-publics-lausannois-a-leur-tour-victimes-dune-cyberattaque)). Relevance: a Swiss public transport operator whose passenger-facing systems were still disrupted on 2026-12-16.

**Defender takeaway:** no change to your own controls follows, since no source names a vector, actor or data loss; the transfer point is that, as tl tells it, the visible outage stems from protective measures taken after the attack, so decide in advance which public-facing systems you would restrict or take offline and how passengers or citizens are told.

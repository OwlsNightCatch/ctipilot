---
schema: 1
kind: incident
title: "Swiss IT supplier Ti&m reports a contained, AI-based cyberattack on its own infrastructure and says no productive customer systems were hit"
headline: "Swiss IT supplier Ti&m reports a contained AI-based attack and says productive customer systems were not hit"
summary: >
  Ti&m, a Swiss IT service provider and software maker, announced a cyberattack on 2026-12-13 and told Inside IT, which published on 2026-12-17, that its monitoring detected it, its task force contained it and an external forensic team is investigating. Ti&m calls it AI-based, says productive customer systems were not attacked or compromised and no such data left, and says it informed BACS and contacted possibly affected customers. Inside IT names no vector, actor or data category; Ti&m makes no statement on a link to the eFJ2 incident.
discovered_at: "2026-12-18T04:33:19Z"
updated_at: null
event_date: "2026-12-13"
run_id: 2026-12-18T0355Z-intel
priority: routine
immediate_action: null
tags: [ai-abuse]
regions: [switzerland]
sectors: [technology, public-sector]
entities: ["incident:ti-m-cyberattack-2026-12", "incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12"]
techniques: []
affected_products: []
cves: []
sources:
  - url: "https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217"
    publisher: "Inside IT"
    date: "2026-12-17"
    role: primary
closed_sources: []
evidence:
  - quote: "Productive customer systems were not attacked or compromised. (translated from German)"
    original: "Produktive Kundensysteme seien nicht angegriffen oder kompromittiert worden."
    publisher: "Inside IT, relaying Ti&m"
    source_url: "https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217"
verification: single-source-victim
sourcing_note: >
  Every statement about the attack is Ti&m's own, relayed by Inside IT; Ti&m's own announcement of 2026-12-13 could not be found and no second outlet was found reporting it. Whether the eFJ2 incident is connected to it is something Ti&m says forensics must establish.
confidence: medium
references:
  - 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports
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

Ti&m, a Swiss IT service provider and software maker, announced a cyberattack on 2026-12-13 that it calls AI-based and says it contained; it says productive customer systems were not attacked or compromised and no such data left, and that it informed BACS and proactively contacted possibly affected customers ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)). Why it matters is the supplier role: Ti&m holds the 2025 contract for the eFJ2 system six cantons use, says it neither operates the system nor developed the productive solution, and says any link between the attacks is part of the forensic investigation ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)). Inside IT names no vector, actor or data category.

**Exposure:** organisations that buy services or software from Ti&m: Ti&m says it contacted possibly affected customers proactively, so a notice from Ti&m is the sign that a customer is in scope ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)).

**Defender takeaway:** a Ti&m customer should confirm with Ti&m in writing which of its accounts, tokens and remote-access paths were in scope, because the source says only that productive customer systems were not attacked; every other organisation needs no change, since Inside IT names no vector, actor or data loss.

---
schema: 1
kind: incident
title: "RailAway (SBB subsidiary): data of about 31,000 web-shop customers downloaded via a technology partner's flaw"
headline: "RailAway web shop breach: names, e-mail addresses and birth dates of about 31,000 customers downloaded"
summary: >
  SBB subsidiary RailAway says unknown parties used a security flaw at a technology partner to download
  names, postal and e-mail addresses and birth dates of about 31,000 web-shop customers. Payment data,
  passwords and phone numbers were not compromised, the flaw is closed and customers are warned about
  phishing.
discovered_at: "2026-12-25T04:32:02Z"
updated_at: null
event_date: "2026-12-24"
run_id: 2026-12-25T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, supply-chain]
regions: [switzerland]
sectors: [transport, public-sector]
entities: ["incident:railaway-webshop-data-theft-2026-12"]
techniques: [T1190]
affected_products: []
cves: []
sources:
  - url: "https://www.swissinfo.ch/ger/datenleck-bei-railaway-trifft-rund-31%27000-kunden/92593997"
    publisher: "Swissinfo (Keystone-SDA)"
    date: "2026-12-24"
    role: primary
  - url: "https://www.bluewin.ch/fr/infos/economie/une-faille-informatique-touche-31-000-clients-de-railaway-li.3727687"
    publisher: "blue News (Keystone-ATS)"
    date: "2026-12-24"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The vulnerability at a technology partner was closed immediately, as SBB announced on Thursday. (translated from German)"
    original: "Die Schwachstelle bei einem Technologiepartner wurde umgehend geschlossen, wie die SBB am Donnerstag mitteilten."
    publisher: "Swissinfo (Keystone-SDA)"
verification: single-source-victim
sourcing_note: "A Keystone-SDA report of SBB's statement; SBB names neither the partner nor the flaw."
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

Unknown parties used a security flaw at a technology partner to download names, postal and e-mail addresses and birth dates of about 31,000 web-shop customers of RailAway, an SBB subsidiary, the fields varying by profile; payment data, passwords and phone numbers were not compromised ([blue News, 2026-12-24](https://www.bluewin.ch/fr/infos/economie/une-faille-informatique-touche-31-000-clients-de-railaway-li.3727687)). Only the RailAway web shop was affected, not SBB Mobile or the regular SBB ticket shop, and the flaw is closed and the authorities informed ([Swissinfo, 2026-12-24](https://www.swissinfo.ch/ger/datenleck-bei-railaway-trifft-rund-31%27000-kunden/92593997)).

**Exposure:** People who bought through the RailAway web shop; RailAway has informed those affected directly ([blue News, 2026-12-24](https://www.bluewin.ch/fr/infos/economie/une-faille-informatique-touche-31-000-clients-de-railaway-li.3727687)).

**Defender takeaway:** Expect SBB-themed phishing built on real names, e-mail and postal addresses and birth dates, do not follow links or open attachments in doubtful messages, and verify them through official SBB channels ([blue News, 2026-12-24](https://www.bluewin.ch/fr/infos/economie/une-faille-informatique-touche-31-000-clients-de-railaway-li.3727687)).

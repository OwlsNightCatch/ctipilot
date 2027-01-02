---
schema: 1
kind: incident
title: "dbmilch: attackers reached the Swiss milk database through TSM Solutions, outflow of bank details not excluded"
headline: "Attackers reached Switzerland's milk database dbmilch: data outflow cannot be ruled out"
summary: >
  TSM Solutions, operator of the Swiss milk-producer database dbmilch with the Federal Office for
  Agriculture as its main client, detected on 15 December 2026 an attack on dbmilch's legacy system that
  reached the database. No outflow is proven, but it cannot be excluded; payment and bank details are
  among the stored data. The legacy system was rebuilt and back on 21 December.
discovered_at: "2026-12-25T04:32:02Z"
updated_at: null
event_date: "2026-12-15"
run_id: 2026-12-25T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach]
regions: [switzerland]
sectors: [public-sector]
entities: ["incident:dbmilch-tsm-database-intrusion-2026-12"]
techniques: [T1213.006]
affected_products: []
cves: []
sources:
  - url: "https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitteilung_Cyberangriff_23122026_DE.pdf"
    publisher: "TSM Solutions (press release)"
    date: "2026-12-23"
    role: primary
  - url: "https://www.schweizerbauer.ch/artikel/politik-wirtschaft/milchmarkt/cyberangriff-auf-dbmilch--datenabfluss-moeglich"
    publisher: "Schweizer Bauer"
    date: "2026-12-24"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The analysis showed that the attackers had managed to gain access to the dbmilch database through the affected system. (translated from German)"
    original: "Die Analyse ergab, dass es den Angreifern gelungen war, sich über das betroffene System Zugriff auf die Datenbank von dbmilch zu verschaffen."
    publisher: "TSM Solutions (press release)"
    source_url: "https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitteilung_Cyberangriff_23122026_DE.pdf"
  - quote: "A data outflow cannot be ruled out, however, because of the existing access possibilities and the limited traceability of activities. (translated from German)"
    original: "Ein Datenabfluss kann aufgrund der vorhandenen Zugriffsmöglichkeiten und der eingeschränkten Nachvollziehbarkeit der Aktivitäten jedoch nicht ausgeschlossen werden."
    publisher: "Schweizer Bauer"
verification: single-source-victim
sourcing_note: "TSM Solutions' press release of 23 December is the first-hand account; Schweizer Bauer adds the stored data from the customer letter. No actor is named."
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

TSM Solutions detected an attack on dbmilch's so-called legacy system on 15 December 2026, and its forensic investigation found that the attackers had reached the dbmilch database through that system; there is no concrete evidence of an outflow, but the existing access possibilities and limited traceability of activities mean one cannot be ruled out ([TSM Solutions, 2026-12-23](https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitteilung_Cyberangriff_23122026_DE.pdf)). The legacy system was rebuilt on new infrastructure and back in operation on 21 December, and TSM is in close contact with the responsible federal bodies ([TSM Solutions, 2026-12-23](https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitteilung_Cyberangriff_23122026_DE.pdf)). The Federal Office for Agriculture is TSM's main client ([Schweizer Bauer, 2026-12-24](https://www.schweizerbauer.ch/artikel/politik-wirtschaft/milchmarkt/cyberangriff-auf-dbmilch--datenabfluss-moeglich)).

**Exposure:** All data stored in dbmilch could be affected, including names, contacts, milk volumes and payment and bank details; passwords are not affected ([Schweizer Bauer, 2026-12-24](https://www.schweizerbauer.ch/artikel/politik-wirtschaft/milchmarkt/cyberangriff-auf-dbmilch--datenabfluss-moeglich)).

**Defender takeaway:** Warn affected parties about suspicious e-mails, messages or calls, especially phishing and fraudulent payment requests; for operators, check which legacy systems can reach a production database and whether their activity would be traceable, since here limited traceability left an outflow open ([TSM Solutions, 2026-12-23](https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitteilung_Cyberangriff_23122026_DE.pdf)).

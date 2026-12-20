# review entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 2/4, evidence 2/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Axpo, Switzerland's largest electricity producer, confirms a cyberattack and says grids and power plants are unaffected"
    5  headline: "Axpo, owned by north-eastern cantons, reports a cyberattack; grids and plants unaffected, no vector given"
    6  summary: >
    7    Axpo, the largest Swiss electricity producer, owned by the north-eastern Swiss cantons and their cantonal utilities, announced on 2026-12-16 that it had been hit by a cyberattack. It says its grids and power plants are not affected, the competent authorities were informed and it will inform again later; it gave no vector, scope, actor or time of discovery.
    8  discovered_at: "2026-12-17T04:29:43Z"
    9  updated_at: null
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [ot-ics]
   15  regions: [switzerland]
   16  sectors: [energy, public-sector]
   17  entities: ["incident:axpo-cyberattack-2026-12"]
   18  techniques: []
   19  affected_products: []
   20  cves: []
   21  sources:
   22    - url: "https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html"
   23      publisher: "Axpo (media release)"
   24      date: "2026-12-16"
   25      role: primary
   26    - url: "https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal"
   27      publisher: "SRF"
   28      date: "2026-12-16"
   29      role: corroborating
        … 2 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 30-37
   38  closed_sources: []
   39  evidence:
        … 2 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 40-47
   48  verification: single-source-victim
   49  sourcing_note: >
   50    SRF and watson.ch carry agency copy (SDA, AWP) of one Axpo statement and Aargauer Politik reports the same statement, so the three are one source in substance with Axpo's own media release of 2026-12-16.
   51  confidence: medium
   52  references: []
   53  deep_dive: false
   54  deep_dive_category: null
   55  org_triage: null
   56  classification:
   57    reliability: B
   58    credibility: 2
   59  watchlist_hit: false
   60  actions: []
   61  updates:
   62    - at: "2026-12-20T15:25:21Z"
   63      run_id: 2026-12-20T1406Z-audit
   64      type: improvement
   65      internal: true
   66      summary: >
   67        Axpo's own media release of 2026-12-16 added as the primary source, with SRF corroborating; the
   68        sourcing note no longer says the release was not found.
   69      fields: [sources, sourcing_note, body]
   70  migrated_from: null
   71  ---
   72  
   73  Axpo, the largest Swiss electricity producer, which belongs to the north-eastern Swiss cantons and their cantonal utilities ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), announced in the early evening of 2026-12-16 that it had been hit by a cyberattack ([Aargauer Politik, 2026-12-16](https://www.aargauerpolitik.ch/cyberangriff-jetzt-auch-auf-axpo-stromversorgung-laut-konzern-nicht-beeintrachtigt/)). Axpo says its grids and power plants are not affected and the competent authorities were informed ([Axpo, 2026-12-16](https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html); [SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), and it declined to tell AWP the type of attack, the business areas and IT systems affected or the time of discovery ([watson.ch, 2026-12-16](https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)). Relevance: a canton-owned energy group, and critical-infrastructure operators in Switzerland have had to report certain cyberattacks to BACS within 24 hours since April 2025 ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)).
   74  
   75  **Defender takeaway:** no change to your own controls follows from a statement that names no vector, scope or actor; a canton or utility that exchanges data with Axpo can ask Axpo which connections are in scope, and Axpo says it will give further information later ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -21,0 +22,4 @@ sources:
  {+- url: "https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html"+}
{+    publisher: "Axpo (media release)"+}
{+    date: "2026-12-16"+}
{+    role: primary+}
@@ -25 +29 @@ sources:
    role: [-primary-]{+corroborating+}
@@ -46 +50 @@ sourcing_note: >
… the same statement, so the three are one source in [-substance;-]{+substance with+} Axpo's own [-newsroom page was not found.-]{+media release of 2026-12-16.+}
@@ -57 +61,9 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-20T15:25:21Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Axpo's own media release of 2026-12-16 added as the primary source, with SRF corroborating; the+}
{+      sourcing note no longer says the release was not found.+}
{+    fields: [sources, sourcing_note, body]+}
@@ -61 +73 @@ migrated_from: null
… plants are not affected and the competent authorities were informed [-([SRF,-]{+([Axpo, 2026-12-16](https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html); [SRF,+} 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), and it declined to tell AWP the type of …

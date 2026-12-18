# review entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 7/8, evidence 2/2, updates 3/4, sections 2/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Bedag Informatik, the Canton of Bern's IT provider, reports an AI-supported cyberattack; six cantons take the shared eFJ2 system offline"
    5  headline: "Bedag reports an AI-supported cyberattack; six cantons take the shared eFJ2 fishing and hunting system offline"
    6  summary: >
    7    Bedag Informatik, the Canton of Bern's IT provider, announced an AI-supported cyberattack on 2026-12-11 and took specialist applications off the network. On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they had taken their shared eFJ2 fishing and hunting system offline after a cyberattack; Inside IT reports the link between the two is unclear. Bedag said on 2026-12-16 that the attacker activity has stopped and only Bern cantonal systems were affected. No vector or actor is published, whether data left is open, and Solothurn says it repelled the attack and has received no ransom demand.
    8  discovered_at: "2026-12-12T04:28:00Z"
    9  updated_at: "2026-12-18T04:43:10Z"
   10  event_date: "2026-12-11"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [ai-abuse]
   15  regions: [switzerland, dach]
   16  sectors: [public-sector]
   17  entities: [incident:bedag-informatik-cyberattack-2026-12, incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12, incident:ti-m-cyberattack-2026-12]
   18  techniques: []
   19  affected_products: []
   20  cves: []
   21  sources:
        … 7 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 22-49
   50    - url: "https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217"
   51      publisher: "Inside IT"
   52      date: "2026-12-17"
   53      role: corroborating
   54  closed_sources: []
   55  evidence:
        … 2 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 56-63
   64  verification: multi-source
   65  sourcing_note: "Bedag's incident page and the St. Gallen cantonal press release are the primary statements, and Inside IT and Keystone-SDA relay those of Solothurn and Schwyz. No party has published a vector, actor or data category, and Bedag's all-clear for its other customer segments rests on its own statement."
   66  confidence: medium
   67  references:
   68    - 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based
   69  deep_dive: false
   70  deep_dive_category: null
   71  org_triage: null
   72  classification:
   73    reliability: B
   74    credibility: 2
   75  watchlist_hit: false
   76  actions: []
   77  updates:
   78  … 2026-12-13T17:23:00Z update: Bedag's incident page reports no critical activity since 11 December, 09:30, all production systems except the fishing and hunting administration application available, third-party customers' systems not affected on current knowledge, and a data outflow still neither confirmed nor excluded as of 13 December, 14:00.
   87  … 2026-12-16T04:50:41Z update: The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich disclosed on 2026-12-15 that they took the shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a cyberattack; Inside IT reports that the link to the Bedag attack is unclear, and no vector or actor is published.
   96  … 2026-12-17T04:39:05Z update: Bedag's incident page, in its status of 16 December at 16:30, says the attacker activity has stopped and that comprehensive analyses show only systems of the Bern cantonal administration were affected, with a full all-clear for its other customer segments; whether data left is still being investigated.
  105    - at: "2026-12-18T04:43:10Z"
  106      run_id: 2026-12-18T0355Z-intel
  107      type: update
  108      summary: >
  109        Ti&m, which announced its own AI-based cyberattack on 2026-12-13 and says it contained it, is the
  110        supplier that won the 2025 eFJ2 operation, maintenance and support tender; it says it does not
  111        operate eFJ2 and did not develop the productive solution, and that any link between its own attack
  112        and the eFJ2 incident is under forensic investigation. This replaces the earlier report that Ti&m
  113        developed eFJ2.
  114      fields: [body, entities, references, sources]
  115  migrated_from: null
  116  ---
  117  
  118  Bedag Informatik, the Canton of Bern's IT provider, announced an AI-supported cyberattack on 2026-12-11 and disconnected specialist applications, among them fishing and hunting administration, hydrometry and the GINA prison-service programme ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211); [watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)); Bedag told Keystone-SDA that no ransom demand had been received ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).
  119  
  120  On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they had taken their shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a cyberattack; whether data left is open, and Inside IT reports that the link to the Bedag attack is unclear ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html); [Inside IT, 2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215)).
  121  
  122  **Exposure:** Cantonal and communal bodies that run applications hosted or supplied by Bedag, and the six cantons that share eFJ2; Keystone-SDA reported on 2026-12-11 that the attack was aimed solely at the Bern cantonal administration and that other clients were not affected ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)), while Keystone-SDA notes that its software is used by numerous other cantons ([blue News, 2026-12-11](https://www.bluewin.ch/it/attualita/svizzera/hacker-contro-bedag-colpiti-sistemi-amministrazione-canton-berna-li.3708300)).
  123  
  124  **Detection:** The sources give no vector, actor or attacker behaviour to hunt.
  125  
  126  **Defender takeaway:** A body that uses Bedag services, eFJ2 or another application shared across cantons should ask its provider in writing whether its tenant, data and shared service accounts were in scope: Bedag's all-clear of 2026-12-16 for its other customer segments is its own statement ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).
  127  
  128  ## Update — 2026-12-13T17:23:00Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 136 words, lines 128-131
  132  ## Update — 2026-12-16T04:50:41Z
  133  
  134  The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said on 2026-12-15 that after a cyberattack they took the shared eFJ2 system for electronic fishing and hunting administration out of service on 2026-12-11 as a precaution. The web shop, the eFJ2 mobile app and the applications for licence issuing points and the game book are affected; whether data left and when the digital services return are open, and St. Gallen lets licence seekers order a provisional fishing licence while the system is offline ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html)).
  135  
  136  Solothurn's State Chancellery told Keystone-SDA that it repelled the attack, cannot say who is behind it and has received no ransom demand, and Schwyz reports no indication of a data outflow at present ([Inside IT, 2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215); [watson.ch, 2026-12-15](https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm)). Inside IT reports that the cantonal IT offices operate eFJ2, that eOperations Schweiz manages the product, and that whether this attack is connected to the one on Bedag is unclear. Bedag's incident page names the fishing and hunting administration application as the one system still offline ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)). No party has published a vector, an actor or the data categories involved.
  137  
  138  ## Update — 2026-12-17T04:39:05Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 113 words, lines 138-141
  142  ## Update — 2026-12-18T04:43:10Z
  143  
  144  Ti&m, the Swiss IT supplier that won the 2025 tender for eFJ2, announced on 2026-12-13 that it was hit by its own cyberattack, which it calls AI-based, and says it contained it quickly ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)). The earlier report that Ti&m developed eFJ2 is replaced by Ti&m's own statement: it won the tender titled "operation, maintenance and support" but is not responsible for operating the application, which the cantonal IT providers do, and the productive solution was not developed by Ti&m, whose task is to maintain, further develop and modernise it ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)).
  145  
  146  Ti&m says a possible connection between the attack on it and the eFJ2 incident is part of the ongoing forensic investigation and makes no statement on it ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-12-12T04:28:00Z"
updated_at: [-"2026-12-17T04:39:05Z"-]{+"2026-12-18T04:43:10Z"+}
@@ -17 +17 @@ sectors: [public-sector]
entities: [incident:bedag-informatik-cyberattack-2026-12, [-incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12]-]{+incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12, incident:ti-m-cyberattack-2026-12]+}
@@ -49,0 +50,4 @@ sources:
  {+- url: "https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217"+}
{+    publisher: "Inside IT"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
@@ -63 +67,2 @@ confidence: medium
references:
  [-[]-]{+- 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based+}
@@ -99,0 +105,10 @@ updates:
  {+- at: "2026-12-18T04:43:10Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Ti&m, which announced its own AI-based cyberattack on 2026-12-13 and says it contained it, is the+}
{+      supplier that won the 2025 eFJ2 operation, maintenance and support tender; it says it does not+}
{+      operate eFJ2 and did not develop the productive solution, and that any link between its own attack+}
{+      and the eFJ2 incident is under forensic investigation. This replaces the earlier report that Ti&m+}
{+      developed eFJ2.+}
{+    fields: [body, entities, references, sources]+}
@@ -121 +136 @@ The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said on
… present ([Inside IT, 2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215); [watson.ch, 2026-12-15](https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm)). Inside IT reports that[-Ti&m developed eFJ2, that-] the cantonal IT offices operate [-it (Abraxas for St. Gallen and Zürich),-]{+eFJ2,+} that eOperations Schweiz manages the product, and that whether this …
@@ -125,0 +141,6 @@ Bedag's incident page, in a status entry of 2026-12-16 at 16:30, says the attack

{+## Update — 2026-12-18T04:43:10Z+}

{+Ti&m, the Swiss IT supplier that won the 2025 tender for eFJ2, … (94 words, whole in the current state above) … task is to maintain, further develop and modernise it ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)).+}

{+Ti&m says a possible connection between the attack on it and the eFJ2 incident is part of the ongoing forensic investigation and makes no statement on it ([Inside IT, 2026-12-17](https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217)).+}

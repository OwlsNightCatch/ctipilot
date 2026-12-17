# review entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 6/7, evidence 1/2, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Bedag Informatik, the Canton of Bern's IT provider, reports an AI-supported cyberattack; six cantons take the shared eFJ2 system offline"
    5  headline: "Bedag reports an AI-supported cyberattack; six cantons take the shared eFJ2 fishing and hunting system offline"
    6  summary: >
    7    Bedag Informatik, the Canton of Bern's IT provider, announced an AI-supported cyberattack on 2026-12-11 and took specialist applications off the network. On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they had taken their shared eFJ2 fishing and hunting system offline after a cyberattack; Inside IT reports the link between the two is unclear. Bedag said on 2026-12-16 that the attacker activity has stopped and only Bern cantonal systems were affected. No vector or actor is published, whether data left is open, and Solothurn says it repelled the attack and has received no ransom demand.
    8  discovered_at: "2026-12-12T04:28:00Z"
    9  updated_at: "2026-12-17T04:39:05Z"
   10  event_date: "2026-12-11"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [ai-abuse]
   15  regions: [switzerland, dach]
   16  sectors: [public-sector]
   17  entities: [incident:bedag-informatik-cyberattack-2026-12, incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12]
   18  techniques: []
   19  affected_products: []
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 22-33
   34    - url: "https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php"
   35      publisher: "Bedag Informatik AG"
   36      date: "2026-12-16"
   37      role: primary
        … 3 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 38-49
   50  closed_sources: []
   51  evidence:
        … 1 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 52-55
   56    - quote: "Exclusively the Canton of Bern. Comprehensive analyses confirm that only systems of the Bern cantonal administration were affected. (translated from German)"
   57      original: "Ausschliesslich der Kanton Bern. Umfassende Analysen bestätigen, dass nur Systeme der Berner Kantonsverwaltung betroffen waren."
   58      publisher: "Bedag Informatik AG (incident page, status of 2026-12-16)"
   59      source_url: "https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php"
   60  verification: multi-source
   61  sourcing_note: "Bedag's incident page and the St. Gallen cantonal press release are the primary statements, and Inside IT and Keystone-SDA relay those of Solothurn and Schwyz. No party has published a vector, actor or data category, and Bedag's all-clear for its other customer segments rests on its own analyses."
   62  confidence: medium
   63  references: []
   64  deep_dive: false
   65  deep_dive_category: null
   66  org_triage: null
   67  classification:
   68    reliability: B
   69    credibility: 2
   70  watchlist_hit: false
   71  actions: []
   72  updates:
   73  … 2026-12-13T17:23:00Z update: Bedag's incident page reports no critical activity since 11 December, 09:30, all production systems except the fishing and hunting administration application available, third-party customers' systems not affected on current knowledge, and a data outflow still neither confirmed nor excluded as of 13 December, 14:00.
   82  … 2026-12-16T04:50:41Z update: The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich disclosed on 2026-12-15 that they took the shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a cyberattack; Inside IT reports that the link to the Bedag attack is unclear, and no vector or actor is published.
   91    - at: "2026-12-17T04:39:05Z"
   92      run_id: 2026-12-17T0355Z-intel
   93      type: update
   94      summary: >
   95        Bedag's incident page, in its status of 16 December at 16:30, says the attacker activity has stopped
   96        and that comprehensive analyses show only systems of the Bern cantonal administration were affected,
   97        with a full all-clear for its other customer segments; whether data left is still being
   98        investigated.
   99      fields: [body, evidence, sources, sourcing_note, summary]
  100  migrated_from: null
  101  ---
  102  
  103  Bedag Informatik, the Canton of Bern's IT provider, announced an AI-supported cyberattack on 2026-12-11 and disconnected specialist applications, among them fishing and hunting administration, hydrometry and the GINA prison-service programme ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211); [watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)); Bedag told Keystone-SDA that no ransom demand had been received ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).
  104  
  105  On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they had taken their shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a cyberattack; whether data left is open, and Inside IT reports that the link to the Bedag attack is unclear ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html); [Inside IT, 2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215)).
  106  
  107  **Exposure:** Cantonal and communal bodies that run applications hosted or supplied by Bedag, and the six cantons that share eFJ2; Keystone-SDA reported on 2026-12-11 that the attack was aimed solely at the Bern cantonal administration and that other clients were not affected ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)), while Keystone-SDA notes that its software is used by numerous other cantons ([blue News, 2026-12-11](https://www.bluewin.ch/it/attualita/svizzera/hacker-contro-bedag-colpiti-sistemi-amministrazione-canton-berna-li.3708300)). The Bern cantonal police say that, on current findings, the police and their applications are not directly affected and that emergency-call handling, dispatch and general police operations are unrestricted ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).
  108  
  109  **Detection:** The sources give no vector, actor or attacker behaviour to hunt.
  110  
  111  **Defender takeaway:** A body that uses Bedag services, eFJ2 or another application shared across cantons should still ask its provider in writing whether its tenant, data and any shared service accounts or interconnects were in scope: Bedag's all-clear of 2026-12-16 for its other customer segments is its own statement ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)), and a second, possibly separate attack on a six-canton shared system has been reported that Inside IT calls unclear in its link to the first.
  112  
  113  ## Update — 2026-12-13T17:23:00Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 136 words, lines 113-116
  117  ## Update — 2026-12-16T04:50:41Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 199 words, lines 117-122
  123  ## Update — 2026-12-17T04:39:05Z
  124  
  125  Bedag's incident page, in a status entry of 2026-12-16 at 16:30, says the attacker activity has stopped and no activity of the attackers is registered on the systems any more, and that everything runs except the fishing and hunting administration application, which stays out of operation for now (translated from German) ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)). It says comprehensive analyses confirm that only systems of the Bern cantonal administration were affected and that a full all-clear can be given for all other customer segments, which replaces the statements of 2026-12-11 and 2026-12-12 that third-party customers' systems were not affected on current knowledge; whether data left is still being investigated (translated from German) ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… had taken their shared eFJ2 fishing and hunting system offline[-on 2026-12-11-] after a cyberattack; Inside IT reports the link between the two is unclear. {+Bedag said on 2026-12-16 that the attacker activity has stopped and only Bern cantonal systems were affected.+} No vector or actor is published, whether data left is …
@@ -9 +9 @@ discovered_at: "2026-12-12T04:28:00Z"
updated_at: [-"2026-12-16T04:50:41Z"-]{+"2026-12-17T04:39:05Z"+}
@@ -36 +36 @@ sources:
    date: [-"2026-12-13"-]{+"2026-12-16"+}
@@ -55,0 +56,4 @@ evidence:
  {+- quote: "Exclusively the Canton of Bern. Comprehensive analyses confirm that only systems of the Bern cantonal administration were affected. (translated from German)"+}
{+    original: "Ausschliesslich der Kanton Bern. Umfassende Analysen bestätigen, dass nur Systeme der Berner Kantonsverwaltung betroffen waren."+}
{+    publisher: "Bedag Informatik AG (incident page, status of 2026-12-16)"+}
{+    source_url: "https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php"+}
@@ -57 +61 @@ verification: multi-source
… and the St. Gallen cantonal press release are the primary [-statements;-]{+statements, and+} Inside IT and Keystone-SDA relay those of Solothurn and Schwyz. No party has published a vector, actor or data [-category."-]{+category, and Bedag's all-clear for its other customer segments rests on its own analyses."+}
@@ -86,0 +91,9 @@ updates:
  {+- at: "2026-12-17T04:39:05Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Bedag's incident page, in its status of 16 December at 16:30, says the attacker activity has stopped+}
{+      and that comprehensive analyses show only systems of the Bern cantonal administration were affected,+}
{+      with a full all-clear for its other customer segments; whether data left is still being+}
{+      investigated.+}
{+    fields: [body, evidence, sources, sourcing_note, summary]+}
@@ -98 +111 @@ On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they
… Bedag services, eFJ2 or another application shared across cantons should {+still+} ask its provider in writing whether its tenant, data and any shared service accounts or interconnects were in [-scope, because-]{+scope: Bedag's all-clear of 2026-12-16 for its other customer segments is its own statement ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)), and+} a second, possibly separate attack on a six-canton shared system has been reported [-and-]{+that+} Inside IT calls [-the-]{+unclear in its+} link [-between-]{+to+} the [-two attacks unclear.-]{+first.+}
@@ -108,0 +122,4 @@ Solothurn's State Chancellery told Keystone-SDA that it repelled the attack, can

{+## Update — 2026-12-17T04:39:05Z+}

{+Bedag's incident page, in a status entry of 2026-12-16 at 16:30, says … (113 words, whole in the current state above) … data left is still being investigated (translated from German) ([Bedag Informatik, 2026-12-16](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).+}

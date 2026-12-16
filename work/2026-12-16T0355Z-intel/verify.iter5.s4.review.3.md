# review entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md against 29bd48b087c2e1f368deedca9c6a7c31cc1e1817 for 2026-12-16T0355Z-intel: current state and every change whole; collapsed: sources 4/7, evidence 0/1, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Bedag Informatik, the Canton of Bern's IT provider, reports an AI-supported cyberattack; six cantons take the shared eFJ2 system offline"
    5  headline: "Bedag reports an AI-supported cyberattack; six cantons take the shared eFJ2 fishing and hunting system offline"
    6  summary: >
    7    Bedag Informatik, the Canton of Bern's IT provider, announced an AI-supported cyberattack on 2026-12-11 and took specialist applications off the network. On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they had taken their shared eFJ2 fishing and hunting system offline on 2026-12-11 after a cyberattack; Inside IT reports the link between the two is unclear. No vector or actor is published, whether data left is open, and Solothurn says it repelled the attack and has received no ransom demand.
    8  discovered_at: "2026-12-12T04:28:00Z"
    9  updated_at: "2026-12-16T04:50:41Z"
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
        … 4 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 22-37
   38    - url: "https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html"
   39      publisher: "Kanton St. Gallen (cantonal press release)"
   40      date: "2026-12-15"
   41      role: primary
   42    - url: "https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215"
   43      publisher: "Inside IT"
   44      date: "2026-12-15"
   45      role: corroborating
   46    - url: "https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm"
   47      publisher: "watson.ch (Keystone-SDA)"
   48      date: "2026-12-15"
   49      role: corroborating
   50  closed_sources: []
   51  evidence:
   52    - quote: "After a cyberattack, the six participating cantons took the shared system for electronic fishing and hunting administration (eFJ2) out of service as a precaution on 11 December 2026. (translated from German)"
   53      original: "Nach einem Cyberangriff haben die sechs beteiligten Kantone das gemeinsame System für die elektronische Fischerei- und Jagdverwaltung (eFJ2) am 11. Dezember 2026 vorsorglich ausser Betrieb genommen."
   54      publisher: "Kanton St. Gallen (cantonal press release)"
   55      source_url: "https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html"
   56  verification: multi-source
   57  sourcing_note: "Bedag's incident page and the St. Gallen cantonal press release are the primary statements; Inside IT and Keystone-SDA relay those of Solothurn and Schwyz. No party has published a vector, actor or data category."
   58  confidence: medium
   59  references: []
   60  deep_dive: false
   61  deep_dive_category: null
   62  org_triage: null
   63  classification:
   64    reliability: B
   65    credibility: 2
   66  watchlist_hit: false
   67  actions: []
   68  updates:
   69  … 2026-12-13T17:23:00Z update: Bedag's incident page reports no critical activity since 11 December, 09:30, all production systems except the fishing and hunting administration application available, third-party customers' systems not affected on current knowledge, and a data outflow still neither confirmed nor excluded as of 13 December, 14:00.
   78    - at: "2026-12-16T04:50:41Z"
   79      run_id: 2026-12-16T0355Z-intel
   80      type: update
   81      summary: >
   82        The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich disclosed on 2026-12-15 that
   83        they took the shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a
   84        cyberattack; Inside IT reports that the link to the Bedag attack is unclear, and no vector or actor
   85        is published.
   86      fields: [body, entities, evidence, headline, sources, sourcing_note, summary, title, verification]
   87  migrated_from: null
   88  ---
   89  
   90  Bedag Informatik, the Canton of Bern's IT provider, announced an AI-supported cyberattack on 2026-12-11 and disconnected specialist applications, among them fishing and hunting administration, hydrometry and the GINA prison-service programme ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211); [watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)); Bedag told Keystone-SDA that no ransom demand had been received ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).
   91  
   92  On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said they had taken their shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a cyberattack; whether data left is open, and Inside IT reports that the link to the Bedag attack is unclear ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html); [Inside IT, 2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215)).
   93  
   94  **Exposure:** Cantonal and communal bodies that run applications hosted or supplied by Bedag, and the six cantons that share eFJ2; Keystone-SDA reported on 2026-12-11 that the attack was aimed solely at the Bern cantonal administration and that other clients were not affected ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)), while Keystone-SDA notes that its software is used by numerous other cantons ([blue News, 2026-12-11](https://www.bluewin.ch/it/attualita/svizzera/hacker-contro-bedag-colpiti-sistemi-amministrazione-canton-berna-li.3708300)). The Bern cantonal police say that, on current findings, the police and their applications are not directly affected and that emergency-call handling, dispatch and general police operations are unrestricted ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).
   95  
   96  **Detection:** The sources give no vector, actor or attacker behaviour to hunt.
   97  
   98  **Defender takeaway:** A body that uses Bedag services, eFJ2 or another application shared across cantons should ask its provider in writing whether its tenant, data and any shared service accounts or interconnects were in scope, because a second, possibly separate attack on a six-canton shared system has been reported and Inside IT calls the link between the two attacks unclear.
   99  
  100  ## Update — 2026-12-13T17:23:00Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 136 words, lines 100-103
  104  ## Update — 2026-12-16T04:50:41Z
  105  
  106  The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said on 2026-12-15 that after a cyberattack they took the shared eFJ2 system for electronic fishing and hunting administration out of service on 2026-12-11 as a precaution. The web shop, the eFJ2 mobile app and the applications for licence issuing points and the game book are affected; whether data left and when the digital services return are open, and St. Gallen lets licence seekers order a provisional fishing licence while the system is offline ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html)).
  107  
  108  Solothurn's State Chancellery told Keystone-SDA that it repelled the attack, cannot say who is behind it and has received no ransom demand, and Schwyz reports no indication of a data outflow at present ([Inside IT, 2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215); [watson.ch, 2026-12-15](https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm)). Inside IT reports that Ti&m developed eFJ2, that the cantonal IT offices operate it (Abraxas for St. Gallen and Zürich), that eOperations Schweiz manages the product, and that whether this attack is connected to the one on Bedag is unclear. Bedag's incident page names the fishing and hunting administration application as the one system still offline ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)). No party has published a vector, an actor or the data categories involved.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 29bd48b087c2e1f368deedca9c6a7c31cc1e1817: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: incident
… the Canton of Bern's IT provider, reports an AI-supported cyberattack; [-cantonal specialist applications taken-]{+six cantons take the shared eFJ2 system+} offline"
headline: [-"Bedag, the Canton of Bern's IT provider,-]{+"Bedag+} reports an AI-supported [-cyberattack-]{+cyberattack; six cantons take the shared eFJ2 fishing+} and [-disconnects specialist applications"-]{+hunting system offline"+}
@@ -7 +7 @@ summary: >
  Bedag [-Informatik AG, the IT provider owned by-]{+Informatik,+} the Canton of [-Bern,-]{+Bern's IT provider,+} announced {+an AI-supported cyberattack+} on 2026-12-11 [-a cyberattack it calls AI-supported against the cantonal administration's systems; some-]{+and took+} specialist applications[-were taken-] off the [-network, BACS was informed,-]{+network. On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau+} and [-no ransom demand has been received. Bedag has not disclosed-]{+Zürich said they had taken their shared eFJ2 fishing and hunting system offline on 2026-12-11 after a cyberattack; Inside IT reports+} the [-vector,-]{+link between+} the [-actor-]{+two is unclear. No vector+} or [-what the AI element was. Its status of 12 December reports no critical activity since 11 December, 09:30,-]{+actor is published, whether data left is open,+} and [-its status of 13 December-]{+Solothurn+} says [-no further critical activity has been detected, all production systems except-]{+it repelled+} the [-fishing and hunting administration application are available,-]{+attack+} and [-a data outflow can be neither confirmed nor excluded.-]{+has received no ransom demand.+}
@@ -9 +9 @@ discovered_at: "2026-12-12T04:28:00Z"
updated_at: [-"2026-12-13T17:23:00Z"-]{+"2026-12-16T04:50:41Z"+}
@@ -17 +17 @@ sectors: [public-sector]
entities: [-[incident:bedag-informatik-cyberattack-2026-12]-]{+[incident:bedag-informatik-cyberattack-2026-12, incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12]+}
@@ -37,0 +38,12 @@ sources:
  {+- url: "https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html"+}
{+    publisher: "Kanton St. Gallen (cantonal press release)"+}
{+    date: "2026-12-15"+}
{+    role: primary+}
{+  - url: "https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215"+}
{+    publisher: "Inside IT"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
{+  - url: "https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm"+}
{+    publisher: "watson.ch (Keystone-SDA)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
@@ -39,3 +51,7 @@ closed_sources: []
evidence:
  [-[]-]{+- quote: "After a cyberattack, the six participating cantons took the shared system for electronic fishing and hunting administration (eFJ2) out of service as a precaution on 11 December 2026. (translated from German)"+}
{+    original: "Nach einem Cyberangriff haben die sechs beteiligten Kantone das gemeinsame System für die elektronische Fischerei- und Jagdverwaltung (eFJ2) am 11. Dezember 2026 vorsorglich ausser Betrieb genommen."+}
{+    publisher: "Kanton St. Gallen (cantonal press release)"+}
{+    source_url: "https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html"+}
verification: [-single-source-victim-]{+multi-source+}
sourcing_note: "Bedag's[-own-] incident page [-carries its statements of 11 to 13 December;-]{+and the St. Gallen cantonal press release are the primary statements;+} Inside IT and Keystone-SDA relay [-the first one without an independent finding."-]{+those of Solothurn and Schwyz. No party has published a vector, actor or data category."+}
@@ -61,0 +78,9 @@ updates:
  {+- at: "2026-12-16T04:50:41Z"+}
{+    run_id: 2026-12-16T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich disclosed on 2026-12-15 that+}
{+      they took the shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a+}
{+      cyberattack; Inside IT reports that the link to the Bedag attack is unclear, and no vector or actor+}
{+      is published.+}
{+    fields: [body, entities, evidence, headline, sources, sourcing_note, summary, title, verification]+}
@@ -65 +90,3 @@ migrated_from: null
Bedag [-Informatik AG, which works mainly for public authorities,-]{+Informatik, the Canton of Bern's IT provider,+} announced[-on 2026-12-11-] an AI-supported cyberattack {+on 2026-12-11+} and disconnected[-some of the-] specialist [-applications it runs for the Canton of Bern ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211)). Keystone-SDA names the-]{+applications, among them+} fishing and hunting administration,[-the-] hydrometry[-system-] and the GINA prison-service programme [-among the affected systems, and reports-]{+([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211); [watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)); Bedag told Keystone-SDA that+} no ransom demand {+had been received ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).+}

{+On 2026-12-15 Bern, Solothurn, Schwyz, St. Gallen, Thurgau+} and [-that Bedag cannot yet say-]{+Zürich said they had taken their shared eFJ2 fishing and hunting administration system offline on 2026-12-11 after a cyberattack;+} whether data left [-([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)). Bedag's communiqué, as-]{+is open, and+} Inside IT [-relays it, says-]{+reports that+} the [-Federal Office for Cybersecurity was informed ([Inside-]{+link to the Bedag attack is unclear ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html); [Inside+} IT, [-2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211)).-]{+2026-12-15](https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215)).+}
@@ -67 +94 @@ Bedag Informatik AG, which works mainly for public authorities, announced on 202
… and communal bodies that run applications hosted or supplied by [-Bedag;-]{+Bedag, and the six cantons that share eFJ2;+} Keystone-SDA [-reports-]{+reported on 2026-12-11+} that the attack was aimed solely at the Bern cantonal …
@@ -71 +98 @@ Bedag Informatik AG, which works mainly for public authorities, announced on 202
**Defender takeaway:** A body that uses Bedag [-services-]{+services, eFJ2 or another application shared across cantons+} should ask [-Bedag-]{+its provider+} in writing whether its tenant, data and any shared service accounts or interconnects were in scope, because [-the-]{+a second, possibly separate attack on a six-canton shared system has been+} reported [-scope is-]{+and Inside IT calls the link between+} the [-Bern cantonal administration only.-]{+two attacks unclear.+}
@@ -75,0 +103,6 @@ Bedag's incident page says in its status of 12 December, 12:00, that no critical

{+## Update — 2026-12-16T04:50:41Z+}

{+The cantons of Bern, Solothurn, Schwyz, St. Gallen, Thurgau and Zürich said … (89 words, whole in the current state above) … provisional fishing licence while the system is offline ([Kanton St. Gallen, 2026-12-15](https://www.sg.ch/news/sgch_allgemein/2026/12/digitale-dienste-fuer-fischerei-und-jagd-voruebergehend-nicht-ve0.html)).+}

{+Solothurn's State Chancellery told Keystone-SDA that it repelled the attack, cannot say … (110 words, whole in the current state above) … party has published a vector, an actor or the data categories involved.+}

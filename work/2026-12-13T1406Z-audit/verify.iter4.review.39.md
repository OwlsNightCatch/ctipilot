# review entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 3/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Bedag Informatik, the Canton of Bern's IT provider, reports an AI-supported cyberattack; cantonal specialist applications taken offline"
    5  headline: "Bedag, the Canton of Bern's IT provider, reports an AI-supported cyberattack and disconnects specialist applications"
    6  summary: >
    7    Bedag Informatik AG, the IT provider owned by the Canton of Bern, announced on 2026-12-11 a cyberattack it calls AI-supported against the cantonal administration's systems; some specialist applications were taken off the network, BACS was informed, and no ransom demand has been received. Bedag has not disclosed the vector, the actor or what the AI element was. Its status of 12 December reports no critical activity since 11 December, 09:30, and its status of 13 December says no further critical activity has been detected, all production systems except the fishing and hunting administration application are available, and a data outflow can be neither confirmed nor excluded.
    8  discovered_at: "2026-12-12T04:28:00Z"
    9  updated_at: "2026-12-13T17:23:00Z"
   10  event_date: "2026-12-11"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [ai-abuse]
   15  regions: [switzerland, dach]
   16  sectors: [public-sector]
   17  entities: [incident:bedag-informatik-cyberattack-2026-12]
   18  techniques: []
   19  affected_products: []
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 22-33
   34    - url: "https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php"
   35      publisher: "Bedag Informatik AG"
   36      date: "2026-12-13"
   37      role: primary
   38  closed_sources: []
   39  evidence: []
   40  verification: single-source-victim
   41  sourcing_note: "Bedag's own incident page carries its statements of 11 to 13 December; Inside IT and Keystone-SDA relay the first one without an independent finding."
   42  confidence: medium
   43  references: []
   44  deep_dive: false
   45  deep_dive_category: null
   46  org_triage: null
   47  classification:
   48    reliability: B
   49    credibility: 2
   50  watchlist_hit: false
   51  actions: []
   52  updates:
   53    - at: "2026-12-13T17:23:00Z"
   54      run_id: 2026-12-13T1406Z-audit
   55      type: update
   56      summary: >
   57        Bedag's incident page reports no critical activity since 11 December, 09:30, all production systems
   58        except the fishing and hunting administration application available, third-party customers' systems
   59        not affected on current knowledge, and a data outflow still neither confirmed nor excluded as of 13
   60        December, 14:00.
   61      fields: [body, sources, summary, sourcing_note]
   62  migrated_from: null
   63  ---
   64  
   65  Bedag Informatik AG, which works mainly for public authorities, announced on 2026-12-11 an AI-supported cyberattack and disconnected some of the specialist applications it runs for the Canton of Bern ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211)). Keystone-SDA names the fishing and hunting administration, the hydrometry system and the GINA prison-service programme among the affected systems, and reports no ransom demand and that Bedag cannot yet say whether data left ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)). Bedag's communiqué, as Inside IT relays it, says the Federal Office for Cybersecurity was informed ([Inside IT, 2026-12-11](https://www.inside-it.ch/cyberangriff-auf-bedag-20261211)).
   66  
   67  **Exposure:** Cantonal and communal bodies that run applications hosted or supplied by Bedag; Keystone-SDA reports that the attack was aimed solely at the Bern cantonal administration and that other clients were not affected ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)), while Keystone-SDA notes that its software is used by numerous other cantons ([blue News, 2026-12-11](https://www.bluewin.ch/it/attualita/svizzera/hacker-contro-bedag-colpiti-sistemi-amministrazione-canton-berna-li.3708300)). The Bern cantonal police say that, on current findings, the police and their applications are not directly affected and that emergency-call handling, dispatch and general police operations are unrestricted ([watson.ch, 2026-12-11](https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs)).
   68  
   69  **Detection:** The sources give no vector, actor or attacker behaviour to hunt.
   70  
   71  **Defender takeaway:** A body that uses Bedag services should ask Bedag in writing whether its tenant, data and any shared service accounts or interconnects were in scope, because the reported scope is the Bern cantonal administration only.
   72  
   73  ## Update — 2026-12-13T17:23:00Z
   74  
   75  Bedag's incident page says in its status of 12 December, 12:00, that no critical activity has been recorded since 11 December, 09:30, that the affected systems were isolated and the infrastructure is monitored around the clock, and that all production systems except the fishing and hunting administration application are available without restriction; whether data left is being investigated and can be neither confirmed nor excluded, and IT systems of third-party (non-cantonal) customers are, on current knowledge, not affected (translated from German) ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)). Its status of 13 December, 14:00, says the situation continues to stabilise and no further critical activity has been detected, all production systems except the fishing and hunting administration application remain available without restriction, and an unauthorised data outflow can still be neither confirmed nor excluded (translated from German) ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… disclosed the vector, the actor or what the AI element [-was,-]{+was. Its status of 12 December reports no critical activity since 11 December, 09:30,+} and {+its status of 13 December+} says no [-confirmed indication that personal-]{+further critical activity has been detected, all production systems except the fishing and hunting administration application are available, and a+} data [-was accessed.-]{+outflow can be neither confirmed nor excluded.+}
@@ -9 +9 @@ discovered_at: "2026-12-12T04:28:00Z"
updated_at: [-null-]{+"2026-12-13T17:23:00Z"+}
@@ -33,0 +34,4 @@ sources:
  {+- url: "https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php"+}
{+    publisher: "Bedag Informatik AG"+}
{+    date: "2026-12-13"+}
{+    role: primary+}
@@ -37 +41 @@ verification: single-source-victim
sourcing_note: [-"The statement is Bedag's own, as relayed by-]{+"Bedag's own incident page carries its statements of 11 to 13 December;+} Inside IT and [-Keystone-SDA;-]{+Keystone-SDA relay+} the [-press repeats it-]{+first one+} without an independent finding."
@@ -48 +52,10 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-13T17:23:00Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Bedag's incident page reports no critical activity since 11 December, 09:30, all production systems+}
{+      except the fishing and hunting administration application available, third-party customers' systems+}
{+      not affected on current knowledge, and a data outflow still neither confirmed nor excluded as of 13+}
{+      December, 14:00.+}
{+    fields: [body, sources, summary, sourcing_note]+}
@@ -58,0 +72,4 @@ Bedag Informatik AG, which works mainly for public authorities, announced on 202

{+## Update — 2026-12-13T17:23:00Z+}

{+Bedag's incident page says in its status of 12 December, 12:00, that … (136 words, whole in the current state above) … still be neither confirmed nor excluded (translated from German) ([Bedag Informatik, 2026-12-13](https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php)).+}

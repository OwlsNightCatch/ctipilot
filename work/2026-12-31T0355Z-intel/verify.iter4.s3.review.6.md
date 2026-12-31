# review entries/2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "City of Lausanne detected a cyberattack; website and Velobox bike lockers out"
    5  headline: "Lausanne confirms personal data was stolen in the 27 December attack; external access stays closed"
    6  summary: >
    7    Lausanne confirms personal data was exfiltrated in the cyberattack detected on 27 December 2026 and keeps all
    8    external access closed. Press reports name the Wasp extortion group.
    9  discovered_at: "2026-12-29T04:39:40Z"
   10  updated_at: "2026-12-31T04:48:33Z"
   11  event_date: "2026-12-27"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [organized-crime, data-breach]
   16  regions: [switzerland]
   17  sectors: [public-sector]
   18  entities:
   19    - incident:lausanne-ville-cyberattack-2026-12
   20    - actor:wasp
   21  techniques: [T1005, T1657]
   22  affected_products: []
   23  cves: []
   24  sources:
        … 2 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 25-32
   33    - url: "https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595"
   34      publisher: "blue News (Keystone-ATS)"
   35      date: "2026-12-30"
   36      role: corroborating
   37    - url: "https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst"
   38      publisher: "watson"
   39      date: "2026-12-30"
   40      role: corroborating
   41  closed_sources: []
   42  evidence:
        … 1 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 43-46
   47  verification: single-source-victim
   48  sourcing_note: "Press relays of two city statements; the Wasp attribution comes from press reporting and is not confirmed by the city."
   49  confidence: high
   50  references: []
   51  deep_dive: false
   52  deep_dive_category: null
   53  org_triage: null
   54  classification:
   55    reliability: B
   56    credibility: 2
   57  surface_hit: false
   58  actions: []
   59  updates:
   60    - at: "2026-12-31T04:48:33Z"
   61      run_id: 2026-12-31T0355Z-intel
   62      type: update
   63      change:
   64        kind: priority
   65        line: "Lausanne confirms personal data was stolen: expect notifications to affected people; watson reports the Wasp group threatens to publish it; external access stays closed."
   66      summary: >
   67        On 30 December 2026 Lausanne confirmed that personal data was exfiltrated, without saying what data
   68        or how much, and keeps all external access closed; it does not disclose the confirmed entry point,
   69        and watson reports the Wasp group's threat to publish the data.
   70      fields: [body, headline, priority, sources, sourcing_note, summary, tags, techniques]
   71  migrated_from: null
   72  ---
   73  
   74  The City of Lausanne's IT service detected a cyberattack on 27 December, and a crisis cell is analysing it with the cantonal cyber intervention force. lausanne.ch and the Velobox bike lockers were out the next day ([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).
   75  
   76  On 30 December 2026 the city confirmed the data theft without saying what data or how much, and says it has kept police, fire, ambulance, utility and water services running ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). Its statement names no actor ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)); Wasp claimed the city on its leak site, with a countdown ([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).
   77  
   78  **Defender takeaway:** expect fraudulent messages that use the stolen data, and keep watching for the city's account of the entry point, which it has confirmed internally but not disclosed.
   79  
   80  ## Update — 2026-12-31T04:48:33Z
   81  
   82  On 30 December 2026 Lausanne confirmed that personal data was exfiltrated, without saying what data or how much; it will notify those affected and keeps all external access closed ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). Its first investigation results confirm the entry point and scenario, which it does not disclose ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). watson names the Wasp extortion group and its threat to publish the data ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "City of Lausanne detected a cyberattack; website and Velobox bike locker
headline: [-"Lausanne: cyberattack detected, website and Velobox lockers out, Wasp claim unconfirmed"-]{+"Lausanne confirms personal data was stolen in the 27 December attack; external access stays closed"+}
@@ -7,2 +7,2 @@ summary: >
[-The City of-]  Lausanne [-detected a-]{+confirms personal data was exfiltrated in the+} cyberattack {+detected+} on 27 December [-2026; its website-]{+2026+} and [-Velobox bike lockers were out on-]
[-  28 December. A group calling itself Wasp lists-]{+keeps all+}
{+  external access closed. Press reports name+} the [-city.-]{+Wasp extortion group.+}
@@ -10 +10 @@ discovered_at: "2026-12-29T04:39:40Z"
updated_at: [-null-]{+"2026-12-31T04:48:33Z"+}
@@ -13 +13 @@ run_id: 2026-12-29T0355Z-intel
priority: [-routine-]{+notable+}
@@ -15 +15 @@ immediate_action: null
tags: [-[organized-crime]-]{+[organized-crime, data-breach]+}
@@ -21 +21 @@ entities:
techniques: [-[]-]{+[T1005, T1657]+}
@@ -32,0 +33,8 @@ sources:
  {+- url: "https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595"+}
{+    publisher: "blue News (Keystone-ATS)"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
{+  - url: "https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst"+}
{+    publisher: "watson"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
@@ -40 +48 @@ verification: single-source-victim
sourcing_note: "Press relays of [-one-]{+two+} city [-statement;-]{+statements;+} the [-group's claim-]{+Wasp attribution comes from press reporting and+} is not [-confirmed."-]{+confirmed by the city."+}
@@ -51 +59,12 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-31T04:48:33Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: priority+}
{+      line: "Lausanne confirms personal data was stolen: expect notifications to affected people; watson reports the Wasp group threatens to publish it; external access stays closed."+}
{+    summary: >+}
{+      On 30 December 2026 Lausanne confirmed that personal data was exfiltrated, without saying what data+}
{+      or how much, and keeps all external access closed; it does not disclose the confirmed entry point,+}
{+      and watson reports the Wasp group's threat to publish the data.+}
{+    fields: [body, headline, priority, sources, sourcing_note, summary, tags, techniques]+}
@@ -57 +76,5 @@ The City of Lausanne's IT service detected a cyberattack on 27 December, and a c
[-The city names no actor and does not tie-]{+On 30 December 2026+} the[-site outage to the attack. A group calling itself Wasp claims to hold-] city {+confirmed the+} data {+theft+} without saying [-what; no theft of residents'-]{+what+} data [-is confirmed-]{+or how much, and says it has kept police, fire, ambulance, utility and water services running ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). Its statement names no actor ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)); Wasp claimed the city on its leak site, with a countdown+} ([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).

{+**Defender takeaway:** expect fraudulent messages that use the stolen data, and keep watching for the city's account of the entry point, which it has confirmed internally but not disclosed.+}

{+## Update — 2026-12-31T04:48:33Z+}
@@ -59 +82 @@ The city names no actor and does not tie the site outage to the attack. A group
[-**Defender takeaway:** nothing to act on yet, since no access route, actor or-]{+On 30 December 2026 Lausanne confirmed that personal+} data [-theft is confirmed; watch for-]{+was exfiltrated, without saying what data or how much; it will notify … (43 words, whole in the current state above) … and scenario, which it does not disclose ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). watson names+} the [-city's updates.-]{+Wasp extortion group and its threat to publish the data ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)).+}

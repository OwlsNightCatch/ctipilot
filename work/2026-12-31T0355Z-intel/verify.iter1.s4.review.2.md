# review entries/2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "City of Lausanne detected a cyberattack; website and Velobox bike lockers out"
    5  headline: "Lausanne confirms personal data was stolen in the 27 December attack; external access stays closed"
    6  summary: >
    7    Lausanne confirms personal data was exfiltrated in the cyberattack detected on 27 December 2026 and keeps all
    8    external internet access closed. Press reports name the Wasp extortion group.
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
   21  techniques: [T1005]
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
   48  sourcing_note: "Press relays of one city statement; the group's claim is not confirmed."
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
   65        line: "Lausanne now confirms personal data was stolen: expect notifications and phishing that uses it; external access stays closed."
   66      summary: >
   67        Lausanne confirmed on 30 December 2026 that personal data was exfiltrated, will notify those
   68        affected and keeps all external access closed; its first investigation results confirm the entry
   69        point and scenario, which it does not disclose. watson names the Wasp extortion group and its threat
   70        to publish the data.
   71      fields: [body, headline, priority, sources, summary, tags, techniques]
   72  migrated_from: null
   73  ---
   74  
   75  The City of Lausanne's IT service detected a cyberattack on 27 December, and a crisis cell is analysing it with the cantonal cyber intervention force. lausanne.ch and the Velobox bike lockers were out the next day ([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).
   76  
   77  On 30 December 2026 the city confirmed that personal data was exfiltrated and said affected people will be notified as the law requires. It closed all external access first and keeps it closed, and reports police, fire, ambulance, utility and water services unaffected ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). The city's statement names no actor; watson reports that the Wasp extortion group is behind the attack and threatens to publish the data ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)).
   78  
   79  **Defender takeaway:** expect fraudulent messages that use Lausanne data against residents and staff, and keep watching for the city's account of the entry point, which it has confirmed internally but not disclosed.
   80  
   81  ## Update — 2026-12-31T04:48:33Z
   82  
   83  Lausanne confirmed on 30 December 2026 that personal data was exfiltrated, will notify those affected and keeps all external access closed; its first investigation results confirm the entry point and scenario, which it does not disclose ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). watson names the Wasp extortion group and its threat to publish the data ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "City of Lausanne detected a cyberattack; website and Velobox bike locker
headline: [-"Lausanne: cyberattack detected, website and Velobox lockers out, Wasp claim unconfirmed"-]{+"Lausanne confirms personal data was stolen in the 27 December attack; external access stays closed"+}
@@ -7,2 +7,2 @@ summary: >
[-The City of-]  Lausanne [-detected a-]{+confirms personal data was exfiltrated in the+} cyberattack {+detected+} on 27 December [-2026; its website-]{+2026+} and [-Velobox bike lockers were out on-]
[-  28 December. A group calling itself Wasp lists-]{+keeps all+}
{+  external internet access closed. Press reports name+} the [-city.-]{+Wasp extortion group.+}
@@ -10 +10 @@ discovered_at: "2026-12-29T04:39:40Z"
updated_at: [-null-]{+"2026-12-31T04:48:33Z"+}
@@ -13 +13 @@ run_id: 2026-12-29T0355Z-intel
priority: [-routine-]{+notable+}
@@ -15 +15 @@ immediate_action: null
tags: [-[organized-crime]-]{+[organized-crime, data-breach]+}
@@ -21 +21 @@ entities:
techniques: [-[]-]{+[T1005]+}
@@ -32,0 +33,8 @@ sources:
  {+- url: "https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595"+}
{+    publisher: "blue News (Keystone-ATS)"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
{+  - url: "https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst"+}
{+    publisher: "watson"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
@@ -51 +59,13 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-31T04:48:33Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: priority+}
{+      line: "Lausanne now confirms personal data was stolen: expect notifications and phishing that uses it; external access stays closed."+}
{+    summary: >+}
{+      Lausanne confirmed on 30 December 2026 that personal data was exfiltrated, will notify those+}
{+      affected and keeps all external access closed; its first investigation results confirm the entry+}
{+      point and scenario, which it does not disclose. watson names the Wasp extortion group and its threat+}
{+      to publish the data.+}
{+    fields: [body, headline, priority, sources, summary, tags, techniques]+}
@@ -57 +77,5 @@ The City of Lausanne's IT service detected a cyberattack on 27 December, and a c
[-The-]{+On 30 December 2026 the+} city [-names no actor-]{+confirmed that personal data was exfiltrated+} and [-does not tie-]{+said affected people will be notified as+} the [-site outage to-]{+law requires. It closed all external access first and keeps it closed, and reports police, fire, ambulance, utility and water services unaffected ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). The city's statement names no actor; watson reports that+} the[-attack. A group calling itself-] Wasp [-claims-]{+extortion group is behind the attack and threatens+} to [-hold city-]{+publish the+} data [-without saying what; no theft of residents'-]{+([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)).+}

{+**Defender takeaway:** expect fraudulent messages that use Lausanne+} data [-is-]{+against residents and staff, and keep watching for the city's account of the entry point, which it has+} confirmed [-([Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)).-]{+internally but not disclosed.+}

{+## Update — 2026-12-31T04:48:33Z+}
@@ -59 +83 @@ The city names no actor and does not tie the site outage to the attack. A group
[-**Defender takeaway:** nothing to act-]{+Lausanne confirmed+} on [-yet, since no access route, actor or-]{+30 December 2026 that personal+} data [-theft is confirmed; watch for-]{+was exfiltrated, will notify those affected and keeps all external access closed; its first investigation results confirm the entry point and scenario, which it does not disclose ([blue News, 2026-12-30](https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595)). watson names+} the [-city's updates.-]{+Wasp extortion group and its threat to publish the data ([watson, 2026-12-30](https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst)).+}

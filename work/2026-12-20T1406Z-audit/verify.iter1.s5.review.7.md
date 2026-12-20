# review entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 6/6, evidence 3/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Lausanne public transport operator tl confirms a cyberattack and the theft of customer identity, subscription and contact data"
    5  headline: "tl (Lausanne transport) confirms customer data stolen in cyberattack; no bank data or passwords taken"
    6  summary: >
    7    The Lausanne-region public transport operator tl confirmed on 2026-12-16 a cyberattack on some of its servers, with the first disruption on the evening of 2026-12-15, and said on 2026-12-18 that customer data was stolen: identity and subscription information, postal and e-mail addresses and phone numbers, but no bank details or passwords. tl has seen no fraudulent use, does not state how many customers are affected and the accounts name no vector or actor; as of 2026-12-18, transport runs normally, but traveller information platforms are not fully working.
    8  discovered_at: "2026-12-17T04:29:43Z"
    9  updated_at: "2026-12-19T04:56:10Z"
   10  event_date: "2026-12-15"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [data-breach]
   15  regions: [switzerland]
   16  sectors: [transport, public-sector]
   17  entities: ["incident:transports-publics-lausannois-cyberattack-2026-12"]
   18  techniques: []
   19  affected_products: []
   20  cves: []
   21  sources:
        … 6 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 22-45
   46  closed_sources: []
   47  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 48-59
   60  verification: single-source-victim
   61  sourcing_note: >
   62    The press relays tl's own communiqués of 2026-12-16 and 2026-12-18, whose text was not found on t-l.ch (a holding page), so tl's wording is known only through the relays, which are one source in substance; blue News carries the 2026-12-18 communiqué at length and Watson and 20 Minutes repeat it.
   63  confidence: medium
   64  references: []
   65  deep_dive: false
   66  deep_dive_category: null
   67  org_triage: null
   68  classification:
   69    reliability: B
   70    credibility: 2
   71  watchlist_hit: false
   72  actions: []
   73  updates:
   74  … 2026-12-19T04:56:10Z update: tl said in a communiqué on 2026-12-18 that customer data was stolen in the cyberattack: identity and subscription information, postal and e-mail addresses and telephone numbers, but no bank details or passwords, with no fraudulent use seen and the number of customers affected not stated.
   82    - at: "2026-12-20T15:15:13Z"
   83      run_id: 2026-12-20T1406Z-audit
   84      type: correction
   85      internal: true
   86      summary: >
   87        Theme tag ot-ics replaced by data-breach: no source states an operational-technology impact, and the
   88        entry is about customer-data theft.
   89      fields: [tags]
   90  migrated_from: null
   91  ---
   92  
   93  The Lausanne-region public transport operator tl confirmed that a cyberattack targeted some of its servers, with the first disruption on a Tuesday evening ([Le Matin, 2026-12-16](https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313); [20 Minutes, 2026-12-16](https://www.20min.ch/fr/story/lausanne-un-gros-couac-informatique-perturbe-les-tl-depuis-mardi-soir-103686234)). In a Friday communiqué it says customer identity, subscription, postal and e-mail address and telephone data was stolen, but no bank details or passwords, that it has seen no fraudulent use and does not state how many customers are affected ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530); [Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)). No account names a vector or an actor.
   94  
   95  **Exposure:** customers and subscribers of tl (canton of Vaud), whom tl could not yet contact individually as of 2026-12-18.
   96  
   97  **Defender takeaway:** no vector or actor is named, so no control change follows from the attack itself; the transferable point is notification readiness: tl announced the theft three days after the first disruption while still unable to contact the people concerned directly ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530); [Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)), and its visible outage stems from protective measures taken afterwards ([Radio LFM, 2026-12-16](https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/)), so decide in advance how you would reach customers or citizens whose contact data left and which public-facing systems you would take offline meanwhile.
   98  
   99  ## Update — 2026-12-19T04:56:10Z
  100  
  101  In a communiqué issued on 2026-12-18 and relayed by Keystone-ATS, tl says customer data was stolen in the cyberattack: customer identity and subscription-related information, postal and e-mail addresses and telephone numbers ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)). tl states that no bank details, passwords or other confidential information were taken ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)) and that it has seen no fraudulent use so far; it does not state how many customers are affected and cannot yet contact the people potentially concerned individually ([Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)). It says it reported the incident to the data-protection and cybersecurity authorities and to its partner public authorities, and that the traveller information tools and platforms were still not fully functional while transport ran normally ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)). 20 Minutes dates the attack to Tuesday 15 December ([20 Minutes, 2026-12-18](https://www.20min.ch/fr/story/vaud-des-donnees-personnelles-volees-lors-d-une-cyberattaque-des-tl-103687923)), while blue News writes that tl detected it on Wednesday ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -14 +14 @@ immediate_action: null
tags: [-[ot-ics]-]{+[data-breach]+}
@@ -81,0 +82,8 @@ updates:
  {+- at: "2026-12-20T15:15:13Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    internal: true+}
{+    summary: >+}
{+      Theme tag ot-ics replaced by data-breach: no source states an operational-technology impact, and the+}
{+      entry is about customer-data theft.+}
{+    fields: [tags]+}

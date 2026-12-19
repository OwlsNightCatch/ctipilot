# review entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md against 79e1a7e5c7b683551466e0f3895a0b61c0917cce for 2026-12-19T0355Z-intel: current state and every change whole; collapsed: sources 3/6, evidence 1/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Lausanne public transport operator tl confirms a cyberattack and the theft of customer identity, subscription and contact data"
    5  headline: "tl (Lausanne transport) confirms customer data stolen in cyberattack; no bank data or passwords taken, service runs"
    6  summary: >
    7    The Lausanne-region public transport operator tl confirmed on 2026-12-16 a cyberattack on some of its servers, with the first disruption on the evening of 2026-12-15, and said on 2026-12-18 that customer data was stolen: identity and subscription information, postal and e-mail addresses and phone numbers, but no bank details or passwords. tl has seen no fraudulent use, does not state how many customers are affected and the accounts name no vector or actor; transport runs normally, but traveller information platforms are not fully working.
    8  discovered_at: "2026-12-17T04:29:43Z"
    9  updated_at: "2026-12-19T04:56:10Z"
   10  event_date: "2026-12-15"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [ot-ics]
   15  regions: [switzerland]
   16  sectors: [transport, public-sector]
   17  entities: ["incident:transports-publics-lausannois-cyberattack-2026-12"]
   18  techniques: []
   19  affected_products: []
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 22-33
   34    - url: "https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"
   35      publisher: "blue News (Keystone-ATS)"
   36      date: "2026-12-18"
   37      role: corroborating
   38    - url: "https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees"
   39      publisher: "Watson (FR)"
   40      date: "2026-12-18"
   41      role: corroborating
   42    - url: "https://www.20min.ch/fr/story/vaud-des-donnees-personnelles-volees-lors-d-une-cyberattaque-des-tl-103687923"
   43      publisher: "20 Minutes"
   44      date: "2026-12-18"
   45      role: corroborating
   46  closed_sources: []
   47  evidence:
        … 1 evidence record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 48-51
   52    - quote: "The data concern customer identity and information linked to their subscriptions: postal and e-mail addresses, as well as telephone details. (translated from French)"
   53      original: "Les données concernent l'identité de clientes et clients et des informations liées à leurs abonnements: adresses postales et électroniques, ainsi que les coordonnées téléphoniques."
   54      publisher: "blue News (Keystone-ATS)"
   55      source_url: "https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"
   56    - quote: "No bank details, passwords or other confidential information were stolen, as tl never asks its customers to send them. (translated from French)"
   57      original: "Aucune coordonnée bancaire ni aucun mot de passe ou autre information confidentielle n'ont été dérobés, les tl ne demandant jamais à leur clientèle leur transmission"
   58      publisher: "blue News (Keystone-ATS)"
   59      source_url: "https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"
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
   74    - at: "2026-12-19T04:56:10Z"
   75      run_id: 2026-12-19T0355Z-intel
   76      type: update
   77      summary: >
   78        tl said in a communiqué on 2026-12-18 that customer data was stolen in the cyberattack: identity and
   79        subscription information, postal and e-mail addresses and telephone numbers, but no bank details or
   80        passwords, with no fraudulent use seen and the number of customers affected not stated.
   81      fields: [body, evidence, headline, sources, sourcing_note, summary, title]
   82  migrated_from: null
   83  ---
   84  
   85  The Lausanne-region public transport operator tl confirmed that a cyberattack targeted some of its servers, with the first disruption on a Tuesday evening ([Le Matin, 2026-12-16](https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313); [20 Minutes, 2026-12-16](https://www.20min.ch/fr/story/lausanne-un-gros-couac-informatique-perturbe-les-tl-depuis-mardi-soir-103686234)). In a Friday communiqué it says customer identity, subscription, postal and e-mail address and telephone data was stolen, but no bank details or passwords, that it has seen no fraudulent use and does not state how many customers are affected ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530); [Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)). No account names a vector or an actor.
   86  
   87  **Exposure:** customers and subscribers of tl (canton of Vaud), whom tl cannot yet contact individually.
   88  
   89  **Defender takeaway:** no vector or actor is named, so no control change follows from the attack itself; the transferable point is notification readiness: tl announced the theft three days after the first disruption while still unable to contact the people concerned directly ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530); [Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)), and its visible outage stems from protective measures taken afterwards ([Radio LFM, 2026-12-16](https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/)), so decide in advance how you would reach customers or citizens whose contact data left and which public-facing systems you would take offline meanwhile.
   90  
   91  ## Update — 2026-12-19T04:56:10Z
   92  
   93  In a communiqué issued on 2026-12-18 and relayed by Keystone-ATS, tl says customer data was stolen in the cyberattack: customer identity and subscription-related information, postal and e-mail addresses and telephone numbers ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)). tl states that no bank details, passwords or other confidential information were taken ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)) and that it has seen no fraudulent use so far; it does not state how many customers are affected and cannot yet contact the people potentially concerned individually ([Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)). It says it reported the incident to the data-protection and cybersecurity authorities and to its partner public authorities, and that the traveller information tools and platforms were still not fully functional while transport ran normally ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)). 20 Minutes dates the attack to Tuesday 15 December ([20 Minutes, 2026-12-18](https://www.20min.ch/fr/story/vaud-des-donnees-personnelles-volees-lors-d-une-cyberattaque-des-tl-103687923)), while blue News writes that tl detected it on Wednesday ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 79e1a7e5c7b683551466e0f3895a0b61c0917cce: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: incident
title: "Lausanne public transport operator tl confirms a cyberattack[-on some servers; its website, app-] and [-real-time information are disrupted"-]{+the theft of customer identity, subscription and contact data"+}
headline: [-"tl, Lausanne's transport operator,-]{+"tl (Lausanne transport)+} confirms [-a-]{+customer data stolen in+} cyberattack; [-protective measures disrupt services, tl says contained"-]{+no bank data or passwords taken, service runs"+}
@@ -7 +7 @@ summary: >
… its servers, with the first disruption on the evening of [-2026-12-15; the disruption to its website, app,-]{+2026-12-15, and said on 2026-12-18 that+} customer [-service-]{+data was stolen: identity+} and [-real-time information stems from the protective measures it took,-]{+subscription information, postal+} and {+e-mail addresses and phone numbers, but no bank details or passwords.+} tl [-says-]{+has seen no fraudulent use, does not state how many customers are affected and+} the [-threat is contained. No source names a vector, an actor-]{+accounts name no vector+} or [-whether data left.-]{+actor; transport runs normally, but traveller information platforms are not fully working.+}
@@ -9 +9 @@ discovered_at: "2026-12-17T04:29:43Z"
updated_at: [-null-]{+"2026-12-19T04:56:10Z"+}
@@ -34,3 +34,11 @@ sources:
  - url: [-"https://www.ictjournal.ch/news/2026-12-16/les-transports-publics-lausannois-a-leur-tour-victimes-dune-cyberattaque"-]{+"https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"+}
    publisher: [-"ICTjournal"-]{+"blue News (Keystone-ATS)"+}
    date: [-"2026-12-16"-]{+"2026-12-18"+}
{+    role: corroborating+}
{+  - url: "https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees"+}
{+    publisher: "Watson (FR)"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
{+  - url: "https://www.20min.ch/fr/story/vaud-des-donnees-personnelles-volees-lors-d-une-cyberattaque-des-tl-103687923"+}
{+    publisher: "20 Minutes"+}
{+    date: "2026-12-18"+}
@@ -43,0 +52,8 @@ evidence:
  {+- quote: "The data concern customer identity and information linked to their subscriptions: postal and e-mail addresses, as well as telephone details. (translated from French)"+}
{+    original: "Les données concernent l'identité de clientes et clients et des informations liées à leurs abonnements: adresses postales et électroniques, ainsi que les coordonnées téléphoniques."+}
{+    publisher: "blue News (Keystone-ATS)"+}
{+    source_url: "https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"+}
{+  - quote: "No bank details, passwords or other confidential information were stolen, as tl never asks its customers to send them. (translated from French)"+}
{+    original: "Aucune coordonnée bancaire ni aucun mot de passe ou autre information confidentielle n'ont été dérobés, les tl ne demandant jamais à leur clientèle leur transmission"+}
{+    publisher: "blue News (Keystone-ATS)"+}
{+    source_url: "https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530"+}
@@ -46 +62 @@ sourcing_note: >
  The press relays tl's own [-communiqué,-]{+communiqués of 2026-12-16 and 2026-12-18,+} whose text was not [-found,-]{+found on t-l.ch (a holding page),+} so tl's wording is known only through the relays, which are one source in [-substance.-]{+substance; blue News carries the 2026-12-18 communiqué at length and Watson and 20 Minutes repeat it.+}
@@ -57 +73,9 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-19T04:56:10Z"+}
{+    run_id: 2026-12-19T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      tl said in a communiqué on 2026-12-18 that customer data was stolen in the cyberattack: identity and+}
{+      subscription information, postal and e-mail addresses and telephone numbers, but no bank details or+}
{+      passwords, with no fraudulent use seen and the number of customers affected not stated.+}
{+    fields: [body, evidence, headline, sources, sourcing_note, summary, title]+}
@@ -61 +85,7 @@ migrated_from: null
The Lausanne-region public transport operator tl confirmed[-in a press release-] that a cyberattack targeted some of its [-servers ([Le Matin, 2026-12-16](https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313)), and says the disruptions result from the protective measures taken afterwards ([Radio LFM, 2026-12-16](https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/)). In its article of 2026-12-16, 20 Minutes dates the start of-]{+servers, with+} the {+first+} disruption [-to-]{+on a+} Tuesday [-evening, and tl told-]{+evening ([Le Matin, 2026-12-16](https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313); [20 Minutes, 2026-12-16](https://www.20min.ch/fr/story/lausanne-un-gros-couac-informatique-perturbe-les-tl-depuis-mardi-soir-103686234)). In a Friday communiqué+} it {+says customer identity, subscription, postal and e-mail address and telephone data was stolen, but no bank details or passwords,+} that it [-secured its systems at once-]{+has seen no fraudulent use+} and [-considers the threat now contained,-]{+does not state how many customers are affected ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530); [Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)). No account names a vector or an actor.+}

{+**Exposure:** customers+} and [-on 2026-12-16-]{+subscribers of tl (canton of Vaud), whom tl cannot yet contact individually.+}

{+**Defender takeaway:** no vector or actor is named, so no control change follows from+} the [-website,-]{+attack itself;+} the [-app, customer service and real-time information were still affected ([20 Minutes, 2026-12-16](https://www.20min.ch/fr/story/lausanne-un-gros-couac-informatique-perturbe-les-tl-depuis-mardi-soir-103686234)). ICTjournal reports that-]{+transferable point is notification readiness: tl announced+} the [-nature of-]{+theft three days after+} the [-attack-]{+first disruption while still unable to contact the people concerned directly ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530); [Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)),+} and [-any data compromise are not stated ([ICTjournal, 2026-12-16](https://www.ictjournal.ch/news/2026-12-16/les-transports-publics-lausannois-a-leur-tour-victimes-dune-cyberattaque)). Relevance: a Swiss public transport operator-]{+its visible outage stems from protective measures taken afterwards ([Radio LFM, 2026-12-16](https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/)), so decide in advance how you would reach customers or citizens+} whose [-passenger-facing-]{+contact data left and which public-facing+} systems [-were still disrupted on 2026-12-16.-]{+you would take offline meanwhile.+}

{+## Update — 2026-12-19T04:56:10Z+}
@@ -63 +93 @@ The Lausanne-region public transport operator tl confirmed in a press release th
[-**Defender takeaway:** no change to your own controls follows, since no source names-]{+In+} a [-vector, actor or-]{+communiqué issued on 2026-12-18 and relayed by Keystone-ATS, tl says customer+} data [-loss;-]{+was stolen in+} the [-transfer point is that, as-]{+cyberattack: customer identity and subscription-related information, postal and e-mail addresses and telephone numbers ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)).+} tl [-tells it, the visible outage stems from protective measures taken after the attack, so decide in advance which public-facing systems you would restrict-]{+states that no bank details, passwords+} or [-take offline-]{+other confidential information were taken ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530))+} and {+that it has seen no fraudulent use so far; it does not state+} how [-passengers or citizens-]{+many customers+} are [-told.-]{+affected and cannot yet contact the people potentially concerned individually ([Watson, 2026-12-18](https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees)). … (75 words, whole in the current state above) … blue News writes that tl detected it on Wednesday ([blue News, 2026-12-18](https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530)).+}

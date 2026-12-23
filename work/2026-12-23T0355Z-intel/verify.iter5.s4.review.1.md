# review entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md against adcdeb6cef262eae102234c20298d2624c0c14fc for 2026-12-23T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 2/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Axpo, Switzerland's largest electricity producer, confirms a cyberattack and says grids and power plants are unaffected"
    5  headline: "Axpo confirms theft of Polish customer data and group staff names and e-mail addresses"
    6  summary: >
    7    Axpo, the largest Swiss electricity producer, announced a cyberattack on 2026-12-16 and said on 2026-12-22 that customer data in Poland and details such as names and e-mail addresses of Axpo Group employees were stolen. It reports no further signs of unauthorised activity and says grids, power plants and supply are not affected; it names no vector, actor or volume.
    8  discovered_at: "2026-12-17T04:29:43Z"
    9  updated_at: "2026-12-23T04:30:18Z"
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [ot-ics, data-breach]
   15  regions: [switzerland]
   16  sectors: [energy, public-sector]
   17  entities: ["incident:axpo-cyberattack-2026-12"]
   18  techniques: []
   19  affected_products: []
   20  cves: []
   21  sources:
        … 4 sources record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 22-37
   38    - url: "https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf"
   39      publisher: "Axpo (follow-up release)"
   40      date: "2026-12-22"
   41      role: primary
   42  closed_sources: []
   43  evidence:
        … 2 evidence record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 44-51
   52    - quote: "Customer data in Poland was stolen. Axpo is informing the affected people. (translated from German)"
   53      original: "Es wurden Kundendaten in Polen gestohlen. Axpo informiert derzeit die betroffenen Personen."
   54      publisher: "Axpo"
   55      source_url: "https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf"
   56  verification: single-source-victim
   57  sourcing_note: >
   58    Axpo's own releases of 2026-12-16 and 2026-12-22 are the source; SRF and watson.ch carry agency copy of the first one and Aargauer Politik reprints it.
   59  confidence: medium
   60  references: []
   61  deep_dive: false
   62  deep_dive_category: null
   63  org_triage: null
   64  classification:
   65    reliability: B
   66    credibility: 2
   67  watchlist_hit: false
   68  actions: []
   69  updates:
   70  … 2026-12-20T15:25:21Z improvement internal: Axpo's own media release of 2026-12-16 added as the primary source, with SRF corroborating; the sourcing note no longer says the release was not found.
   78    - at: "2026-12-23T04:30:18Z"
   79      run_id: 2026-12-23T0355Z-intel
   80      type: update
   81      summary: >
   82        Axpo said on 2026-12-22 that customer data in Poland and details such as names and e-mail addresses
   83        of Axpo Group employees were stolen; it reports no further signs of unauthorised activity and
   84        unaffected grids and power plants.
   85      fields: [body, evidence, headline, sources, sourcing_note, summary, tags]
   86  migrated_from: null
   87  ---
   88  
   89  Axpo, the largest Swiss electricity producer, which belongs to the north-eastern Swiss cantons and their cantonal utilities ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), announced in the early evening of 2026-12-16 that it had been hit by a cyberattack ([Aargauer Politik, 2026-12-16](https://www.aargauerpolitik.ch/cyberangriff-jetzt-auch-auf-axpo-stromversorgung-laut-konzern-nicht-beeintrachtigt/)). Axpo says its grids and power plants are not affected and the competent authorities were informed ([Axpo, 2026-12-16](https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html); [SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), and at first it declined to tell AWP the type of attack, the business areas and IT systems affected or the time of discovery ([watson.ch, 2026-12-16](https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)). Axpo is a canton-owned energy group, and critical-infrastructure operators in Switzerland have had to report certain cyberattacks to BACS within 24 hours since April 2025 ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)).
   90  
   91  **Defender takeaway:** no change to your controls follows from releases that name no vector or actor; treat mail that uses Axpo staff names or addresses with care, and a canton or utility that exchanges data with Axpo can ask which connections were in scope.
   92  
   93  ## Update — 2026-12-23T04:30:18Z
   94  
   95  In a follow-up release of 2026-12-22 Axpo says customer data in Poland was stolen and that it is informing the affected people, that Axpo Group employees' data was also stolen, limited to details such as names and e-mail addresses, and that there are no more signs of unauthorised activity in its systems, which it keeps monitoring with external specialists ([Axpo, 2026-12-22](https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf)). Grids and power plants are not affected and electricity and gas supply continues ([Axpo, 2026-12-22](https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain adcdeb6cef262eae102234c20298d2624c0c14fc: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Axpo, Switzerland's largest electricity producer, confirms a cyberattack
headline: [-"Axpo, owned by north-eastern cantons, reports a cyberattack; grids-]{+"Axpo confirms theft of Polish customer data+} and [-plants unaffected, no vector given"-]{+group staff names and e-mail addresses"+}
@@ -7 +7 @@ summary: >
  Axpo, the largest Swiss electricity producer,[-owned by the north-eastern Swiss cantons and their cantonal utilities,-] announced {+a cyberattack+} on 2026-12-16 {+and said on 2026-12-22+} that [-it had been hit by a cyberattack.-]{+customer data in Poland and details such as names and e-mail addresses of Axpo Group employees were stolen.+} It [-says its grids-]{+reports no further signs of unauthorised activity+} and {+says grids,+} power plants {+and supply+} are not [-affected, the competent authorities were informed and-]{+affected;+} it [-will inform again later; it gave-]{+names+} no vector,[-scope,-] actor or [-time of discovery.-]{+volume.+}
@@ -9 +9 @@ discovered_at: "2026-12-17T04:29:43Z"
updated_at: [-null-]{+"2026-12-23T04:30:18Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [-[ot-ics]-]{+[ot-ics, data-breach]+}
@@ -37,0 +38,4 @@ sources:
  {+- url: "https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf"+}
{+    publisher: "Axpo (follow-up release)"+}
{+    date: "2026-12-22"+}
{+    role: primary+}
@@ -47,0 +52,4 @@ evidence:
  {+- quote: "Customer data in Poland was stolen. Axpo is informing the affected people. (translated from German)"+}
{+    original: "Es wurden Kundendaten in Polen gestohlen. Axpo informiert derzeit die betroffenen Personen."+}
{+    publisher: "Axpo"+}
{+    source_url: "https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf"+}
@@ -50 +58 @@ sourcing_note: >
  {+Axpo's own releases of 2026-12-16 and 2026-12-22 are the source;+} SRF and watson.ch carry agency copy[-(SDA, AWP)-] of {+the first+} one[-Axpo statement-] and Aargauer Politik [-reports the same statement, so the three are one source in substance with Axpo's own media release of 2026-12-16.-]{+reprints it.+}
@@ -69,0 +78,8 @@ updates:
  {+- at: "2026-12-23T04:30:18Z"+}
{+    run_id: 2026-12-23T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Axpo said on 2026-12-22 that customer data in Poland and details such as names and e-mail addresses+}
{+      of Axpo Group employees were stolen; it reports no further signs of unauthorised activity and+}
{+      unaffected grids and power plants.+}
{+    fields: [body, evidence, headline, sources, sourcing_note, summary, tags]+}
@@ -73 +89,5 @@ migrated_from: null
… the competent authorities were informed ([Axpo, 2026-12-16](https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html); [SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)), and {+at first+} it declined to tell AWP the type of attack, the … IT systems affected or the time of discovery ([watson.ch, 2026-12-16](https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)). [-Relevance:-]{+Axpo is+} a canton-owned energy group, and critical-infrastructure operators in Switzerland have …

{+**Defender takeaway:** no change to your controls follows from releases that name … (44 words, whole in the current state above) … that exchanges data with Axpo can ask which connections were in scope.+}

{+## Update — 2026-12-23T04:30:18Z+}
@@ -75 +95 @@ Axpo, the largest Swiss electricity producer, which belongs to the north-eastern
[-**Defender takeaway:** no change to your own controls follows from-]{+In+} a [-statement-]{+follow-up release of 2026-12-22 Axpo says customer data in Poland was stolen and+} that [-names no vector, scope or actor; a canton or utility-]{+it is informing the affected people,+} that[-exchanges data with Axpo can ask-] Axpo [-which connections-]{+Group employees' data was also stolen, limited to details such as names and e-mail addresses, and that there+} are {+no more signs of unauthorised activity+} in [-scope, and Axpo says-]{+its systems, which+} it [-will give further information later ([SRF, 2026-12-16](https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal)).-]{+keeps monitoring with external specialists ([Axpo, 2026-12-22](https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf)). Grids and power plants are not affected and electricity and gas supply continues ([Axpo, 2026-12-22](https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf)).+}

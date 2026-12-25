# review entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md against c80cf156a4ec483829dbef5fd9e43e07bc09268c for 2026-12-25T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 1/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Vaudoise: personal data of customers and claimants taken through a connected application by attackers using AI agents"
    5  headline: "Lausanne insurer Vaudoise: personal data taken by attackers using AI agents"
    6  summary: >
    7    Vaudoise, a Lausanne insurer, said on 2026-12-22 that criminals using AI agents took personal data through an application connected to its systems. The data is mainly contact details, birth dates and policyholder numbers, plus some claims data and, per Le Matin, banking details; customer-area passwords were not taken and no victim count is given. It warns of phishing.
    8  discovered_at: "2026-12-23T04:29:00Z"
    9  updated_at: null
   10  event_date: "2026-12-10"
   11  run_id: 2026-12-23T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [data-breach, ai-abuse]
   15  regions: [switzerland]
   16  sectors: [finance]
   17  entities: ["incident:vaudoise-assurances-cyberattack-2026-12"]
   18  techniques: [T1588.007]
   19  affected_products: []
   20  cves: []
   21  sources:
   22    - url: "https://www.finanzwire.com/press-release/vaudoise-assurances-etr-la-vaudoise-assurances-confrontee-a-un-vol-de-donnees-gxDwG1VDlAS"
   23      publisher: "Vaudoise Assurances (press release)"
   24      date: "2026-12-22"
   25      role: primary
   26    - url: "https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498"
   27      publisher: "blue News (Keystone-SDA)"
   28      date: "2026-12-22"
   29      role: corroborating
        … 2 sources record(s) unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, lines 30-38
   39  closed_sources: []
   40  evidence:
   41    - quote: "Cybercriminals who used artificial-intelligence agents extracted this data through an application connected to its systems. (translated from French)"
   42      original: "Des cybercriminels ayant utilisé des agents d’intelligence artificielle ont extrait ces données via une application connectée à ses systèmes."
   43      publisher: "Vaudoise Assurances (press release)"
   44      source_url: "https://www.finanzwire.com/press-release/vaudoise-assurances-etr-la-vaudoise-assurances-confrontee-a-un-vol-de-donnees-gxDwG1VDlAS"
        … 1 evidence record(s) unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, lines 45-47
   48  verification: single-source-victim
   49  sourcing_note: >
   50    The outlets relay the company's own release of 22 December (Le Matin also its questions and answers), so this is one source: Vaudoise on its own incident.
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
   62    - at: "2026-12-25T04:29:22Z"
   63      run_id: 2026-12-25T0355Z-intel
   64      type: improvement
   65      internal: true
   66      summary: >
   67        Made Vaudoise's own release of 22 December the primary source, with its statement on how the data
   68        was taken, and named it in the sourcing note.
   69      fields: [evidence, sources, sourcing_note]
   70  migrated_from: null
   71  ---
   72  Vaudoise says criminals used AI agents to take personal data through an application connected to its systems; after learning of the incident on 10 December it disabled the affected access, restored all systems and informed the authorities ([blue News, 2026-12-22](https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498)). The data is mainly names, addresses, e-mail addresses, phone numbers, birth dates and policyholder numbers of customers and injured parties, plus a limited amount of claims information ([finews.ch, 2026-12-22](https://www.finews.ch/news/versicherungen/75179-serie-von-cyberangriffen-schweizer-finanzplatz-maerki-baumann-avaloq-und-abacus-vaudoise-datendiebstahl-kuenstliche-intelligenz)); Le Matin also names former customers and insured persons and, citing the insurer's questions and answers, adds banking details ([Le Matin, 2026-12-22](https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233)).
   73  
   74  **Exposure:** Vaudoise customers and injured parties and, per Le Matin, former customers and insured persons ([Le Matin, 2026-12-22](https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233)); the insurer warns of phishing and identity abuse and says people whose claims data was taken will be told by post in the coming days ([blue News, 2026-12-22](https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498)), and Le Matin reports a form on the insurer's website to check whether one is affected ([Le Matin, 2026-12-22](https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233)).
   75  
   76  **Defender takeaway:** warn staff to treat messages about Vaudoise policies or claims with suspicion, and include applications connected to core systems in external-exposure reviews.

## This fire's changes, word by word (git diff -U0 --word-diff=plain c80cf156a4ec483829dbef5fd9e43e07bc09268c: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -21,0 +22,4 @@ sources:
  {+- url: "https://www.finanzwire.com/press-release/vaudoise-assurances-etr-la-vaudoise-assurances-confrontee-a-un-vol-de-donnees-gxDwG1VDlAS"+}
{+    publisher: "Vaudoise Assurances (press release)"+}
{+    date: "2026-12-22"+}
{+    role: primary+}
@@ -25 +29 @@ sources:
    role: [-primary-]{+corroborating+}
@@ -33,0 +38 @@ sources:

@@ -35,0 +41,4 @@ evidence:
  {+- quote: "Cybercriminals who used artificial-intelligence agents extracted this data through an application connected to its systems. (translated from French)"+}
{+    original: "Des cybercriminels ayant utilisé des agents d’intelligence artificielle ont extrait ces données via une application connectée à ses systèmes."+}
{+    publisher: "Vaudoise Assurances (press release)"+}
{+    source_url: "https://www.finanzwire.com/press-release/vaudoise-assurances-etr-la-vaudoise-assurances-confrontee-a-un-vol-de-donnees-gxDwG1VDlAS"+}
@@ -41 +50 @@ sourcing_note: >
  [-All three-]{+The+} outlets relay [-one company statement-]{+the company's own release of 22 December+} (Le Matin also [-the insurer's-]{+its+} questions and answers), so this is one source: Vaudoise on …
@@ -52 +61,9 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-25T04:29:22Z"+}
{+    run_id: 2026-12-25T0355Z-intel+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Made Vaudoise's own release of 22 December the primary source, with its statement on how the data+}
{+      was taken, and named it in the sourcing note.+}
{+    fields: [evidence, sources, sourcing_note]+}

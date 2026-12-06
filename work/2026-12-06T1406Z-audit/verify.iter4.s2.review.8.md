# review entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 6/7, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "BACS: AI-agent attacks on Swiss organisations, twelve reports by 2026-12-06, six of them on cantonal authorities, several successful"
    5  headline: "BACS counts twelve AI-agent attack reports, six on cantonal authorities; critical updates within 24 hours"
    6  summary: >
    7    Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of attacks on Swiss companies and critical-infrastructure operators carried out with the support of an AI agent, and on 2026-12-06 a BACS spokesperson told Keystone-SDA it now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme, none named by BACS. Earlier, its director told SRF of five confirmed cases and SRF reported four of the five compromised, while BACS's own page says every known case succeeded, so the counts differ in kind and BACS has published no breakdown itself. BACS says internet-reachable agents such as ARTEX and CyberStrikeAI have almost doubled since October 2026 and recommends critical updates on internet-reachable systems within 24 hours.
    8  discovered_at: "2026-11-25T04:39:00Z"
    9  updated_at: "2026-12-06T15:04:25Z"
   10  event_date: "2026-11-24"
   11  run_id: 2026-11-25T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [ai-abuse]
   15  regions: [switzerland]
   16  sectors: [public-sector, finance, education, technology]
   17  entities: []
   18  techniques: [T1595.002, T1190, T1078.001, T1110.001]
   19  affected_products: []
   20  cves: []
   21  sources:
   22    - url: "https://www.bacs.admin.ch/de/26-ki-agenten-1-de"
   23      publisher: "BACS (NCSC.ch)"
   24      date: "2026-11-24"
   25      role: primary
   26    - url: "https://www.bacs.admin.ch/en/26-ki-agenten-1-en"
   27      publisher: "BACS (NCSC.ch)"
   28      date: "2026-11-24"
   29      role: corroborating
   30    - url: "https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz"
   31      publisher: "SRF"
   32      date: "2026-11-26"
   33      role: corroborating
   34    - url: "https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html"
   35      publisher: "RTS"
   36      date: "2026-11-26"
   37      role: corroborating
   38    - url: "https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme"
   39      publisher: "SRF"
   40      date: "2026-12-02"
   41      role: corroborating
   42    - url: "https://www.netzwoche.ch/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an"
   43      publisher: "Netzwoche"
   44      date: "2026-12-02"
   45      role: corroborating
   46    - url: "https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625"
   47      publisher: "blue News (Keystone-SDA wire)"
   48      date: "2026-12-06"
   49      role: corroborating
   50    - url: "https://www.lfm.ch/actualite/suisse/cyberattaques-impliquant-lia-12-signalements-recus-jusquici/"
   51      publisher: "LFM (Keystone-ATS wire)"
   52      date: "2026-12-06"
   53      role: corroborating
   54  closed_sources: []
   55  evidence:
        … 6 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 56-77
   78    - quote: "Twelve reports of cyberattacks with AI agents on critical infrastructure have now been received by the Federal Office for Cyber Security."
   79      original: "Beim Bundesamt für Cybersicherheit sind mittlerweile zwölf Meldungen zu Cyberangriffen mit KI-Agenten auf kritische Infrastrukturen eingegangen."
   80      publisher: "blue News (Keystone-SDA wire)"
   81      source_url: "https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625"
   82  verification: single-source-national-cert
   83  sourcing_note: >-
   84    BACS is the disclosing authority, and its counts come from its director's interview of 2026-11-26
   85    (five cases, relayed by SRF and RTS with differing success counts), SRF's ten-institution report
   86    of 2026-12-02 and a BACS spokesperson's statement to Keystone-SDA of 2026-12-06 (twelve reports,
   87    eleven of them itemised), which count different things. BACS's own page of 2026-11-24 gives no
   88    case count and names no sector, victim or entry point.
   89  confidence: high
   90  references:
   91    - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
   92    - 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland
   93    - 2026-11-14/cyberstrikeai-aws-cloudtrail-intrusion-one-source-ip
   94    - 2026-11-20/usi-lugano-online-forms-vulnerability-exploited
   95  deep_dive: false
   96  deep_dive_category: null
   97  org_triage: null
   98  classification:
   99    reliability: A
  100    credibility: 2
  101  watchlist_hit: false
  102  actions: []
  103  updates:
  104  … 2026-11-28T04:41:50Z update: BACS director Florian Schütz told SRF on 2026-11-26 that BACS has five confirmed cases of attacks with AI agents, three on critical-infrastructure operators, and SRF reports compromises in four of the five, while RTS reads two successes among three critical-infrastructure attacks and BACS's own page says every case known on 2026-11-24. No framework, victim sector or entry point is named and the actor is unknown.
  114  … 2026-12-02T12:05:43Z update: SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions: six cantonal authorities (one attack successful), two financial firms (not successful), one IT service provider (successful) and one education institution (successful), none named by BACS. The count differs in kind from the earlier five confirmed cases, BACS has published no breakdown itself, and cantonal authorities are now the largest victim class in the counts relayed.
  124    - at: "2026-12-06T15:04:25Z"
  125      run_id: 2026-12-06T1406Z-audit
  126      type: update
  127      summary: >
  128        A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve AI-agent attack
  129        reports, several successful: the ten institutions SRF listed on 2026-12-02 plus a successful attack
  130        in the postal sector inside a bug-bounty programme; the list accounts for eleven of the twelve and
  131        names no victim.
  132      fields: [body, evidence, headline, sources, summary, title, sourcing_note]
  133  migrated_from: null
  134  ---
  135  
  136  BACS reported on 2026-11-24 its first reports of cyberattacks on organisations in Switzerland carried out with the support of an AI agent, against companies and critical-infrastructure operators in at least two sectors, and said that in every case known to it then the AI agent led to a successful compromise of the victim's IT systems ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). BACS says the attackers used so-called "Agentic Offensive Frameworks", agents that independently search for weaknesses, choose attack tools, evaluate the results and plan the next steps ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Its director told SRF on 2026-11-26 of five confirmed cases, three on critical-infrastructure operators, with four of the five compromised per SRF and two successes among three critical-infrastructure attacks per RTS (translated from German and French) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz); [RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)).
  137  
  138  A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme; BACS names no victim (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven of the twelve. These are reports, not the confirmed cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable, and BACS's own page carries no count as of 2026-12-06 ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). SRF on 2026-12-02 quoted the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  139  
  140  Describing the tool class generally, BACS says such agents exploit, for example, standard or easily guessed passwords and known vulnerabilities, often need only a fraction of a human's time and switch methods when they meet a defence; it adds that internet-reachable agents such as ARTEX or CyberStrikeAI have almost doubled since October 2026, with no baseline given, names them only as examples and does not say they were used in the Swiss cases ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)).
  141  
  142  **Exposure:** internet-reachable systems with default or guessable passwords or known, unpatched vulnerabilities, which BACS says such agents exploit; in the counts SRF relays, six of the ten institutions are cantonal authorities, and at the Università della Svizzera italiana the entry was a flaw in form-building software ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  143  
  144  **Detection:** BACS recommends detecting when identities, applications, workloads and infrastructure deviate from their established behaviour patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators without publishing any. At the Università della Svizzera italiana the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  145  
  146  **Defender takeaway:** BACS asks that critical security updates for internet-reachable systems be installed as soon as possible and at the latest 24 hours after release ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en); [SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), that access to exposed systems be limited by allow-list or geo-blocking, and that MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Check the internet-facing estate for default and guessable passwords and for patch lag against that ceiling first.
  147  
  148  ## Update — 2026-11-28T04:41:50Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 218 words, lines 148-151
  152  ## Update — 2026-12-02T12:05:43Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 217 words, lines 152-157
  158  ## Update — 2026-12-06T15:04:25Z
  159  
  160  A BACS spokesperson told Keystone-SDA on 2026-12-06, after the NZZ am Sonntag first reported it, that BACS now holds twelve reports of cyberattacks with AI agents on critical infrastructure and that several of them succeeded (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). The breakdown repeats the ten institutions SRF listed earlier, six cantonal authorities (one attack successful), an IT service provider and an education institution (both successful) and two financial firms (both failed), and adds a successful attack in the postal sector made inside a bug-bounty programme, one in which an organisation pays security researchers to report flaws (translated from German and French) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625); [Keystone-ATS, 2026-12-06](https://www.lfm.ch/actualite/suisse/cyberattaques-impliquant-lia-12-signalements-recus-jusquici/)). That list accounts for eleven of the twelve reports. BACS again names no affected authority or company, saying it treats reports confidentially, and repeats that the number of freely reachable AI agents has almost doubled since October 2026 ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4,2 +4,2 @@ kind: threat
title: "BACS: AI-agent attacks on Swiss organisations, [-ten institutions reported-]{+twelve reports+} by [-2026-12-02 per SRF,-]{+2026-12-06,+} six of them {+on+} cantonal authorities, [-three-]{+several+} successful"
headline: [-"Per SRF, BACS-]{+"BACS+} counts [-ten-]{+twelve+} AI-agent attack reports, six on cantonal authorities; critical updates within 24 hours"
@@ -7 +7 @@ summary: >
  Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of attacks on Swiss companies and critical-infrastructure operators carried out with the support of an AI agent, and on [-2026-12-02 SRF reported that-]{+2026-12-06 a+} BACS {+spokesperson told Keystone-SDA it+} now [-confirms reports against ten institutions:-]{+holds twelve reports, several successful:+} six {+on+} cantonal authorities (one[-attack successful), two financial firms (not-] successful), one {+each on an+} IT service provider[-(successful)-] and [-one-]{+an+} education institution [-(successful),-]{+(both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme,+} none named by BACS. Earlier, its director told SRF of five confirmed cases and SRF reported four of the five compromised, while BACS's own page says every known case succeeded, so the counts differ in kind and BACS has published no breakdown itself. BACS says internet-reachable agents such as ARTEX and CyberStrikeAI have almost doubled since October 2026 and recommends critical updates on internet-reachable systems within 24 hours.
@@ -9 +9 @@ discovered_at: "2026-11-25T04:39:00Z"
updated_at: [-"2026-12-02T12:05:43Z"-]{+"2026-12-06T15:04:25Z"+}
@@ -45,0 +46,8 @@ sources:
  {+- url: "https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625"+}
{+    publisher: "blue News (Keystone-SDA wire)"+}
{+    date: "2026-12-06"+}
{+    role: corroborating+}
{+  - url: "https://www.lfm.ch/actualite/suisse/cyberattaques-impliquant-lia-12-signalements-recus-jusquici/"+}
{+    publisher: "LFM (Keystone-ATS wire)"+}
{+    date: "2026-12-06"+}
{+    role: corroborating+}
@@ -69,0 +78,4 @@ evidence:
  {+- quote: "Twelve reports of cyberattacks with AI agents on critical infrastructure have now been received by the Federal Office for Cyber Security."+}
{+    original: "Beim Bundesamt für Cybersicherheit sind mittlerweile zwölf Meldungen zu Cyberangriffen mit KI-Agenten auf kritische Infrastrukturen eingegangen."+}
{+    publisher: "blue News (Keystone-SDA wire)"+}
{+    source_url: "https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625"+}
@@ -71 +83,6 @@ verification: single-source-national-cert
sourcing_note: [-"BACS-]{+>-+}
{+  BACS+} is the disclosing [-national authority for its own jurisdiction; SRF-]{+authority,+} and [-RTS relay an-]{+its counts come from its director's+} interview of [-its director on 2026-11-26, the same authority speaking again and not an independent observation. The page gives no case count, sectors, victims, framework or entry point for the Swiss cases; the director gave five-]{+2026-11-26+}
{+  (five+} cases, {+relayed by SRF+} and [-the three readings of how many succeeded differ (the page: every case known on 2026-11-24; SRF, in indirect speech-]{+RTS+} with [-no named speaker for that sentence: four of five; RTS: two successes among three critical-infrastructure attacks, without saying whether the count covers all five). The page's description-]{+differing success counts), SRF's ten-institution report+}
  of [-what such agents exploit is-]{+2026-12-02 and+} a [-general-]{+BACS spokesperson's+} statement [-about the tool class, not the access path-]{+to Keystone-SDA+} of [-those cases. The ten-institution breakdown-]{+2026-12-06 (twelve reports,+}
{+  eleven+} of [-2026-12-02 is SRF's report of a conversation with BACS, relayed by Netzwoche, and-]{+them itemised), which count different things.+} BACS's {+own+} page of 2026-11-24 [-carries-]{+gives+} no
  [-count; SRF writes of reports (Meldungen) where its 2026-11-26 piece wrote of confirmed cases, so the ten and the earlier five are different denominators,-]{+case count+} and [-Netzwoche's three successes is its sum of SRF's per-sector figures."-]{+names no sector, victim or entry point.+}
@@ -106,0 +124,9 @@ updates:
  {+- at: "2026-12-06T15:04:25Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve AI-agent attack+}
{+      reports, several successful: the ten institutions SRF listed on 2026-12-02 plus a successful attack+}
{+      in the postal sector inside a bug-bounty programme; the list accounts for eleven of the twelve and+}
{+      names no victim.+}
{+    fields: [body, evidence, headline, sources, summary, title, sourcing_note]+}
@@ -112 +138 @@ BACS reported on 2026-11-24 its first reports of cyberattacks on organisations i
[-On 2026-12-02 SRF reported-]{+A BACS spokesperson told Keystone-SDA on 2026-12-06+} that BACS now [-confirms reports of AI cyberattacks on ten institutions:-]{+holds twelve reports, several successful:+} six {+on+} cantonal authorities (one[-attack successful), two financial firms (not-] successful), one {+each on an+} IT service provider and [-one-]{+an+} education institution (both successful), [-none named by-]{+two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme;+} BACS {+names no victim+} (translated from German) [-([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)); Netzwoche counts three successes in four sectors ([Netzwoche, 2026-12-02](https://www.netzwoche.ch/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an)). The counts are not comparable with the earlier ones: SRF now writes-]{+([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven+} of {+the twelve. These are+} reports, not {+the+} confirmed [-cases,-]{+cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable,+} and BACS's own page carries no count {+as of 2026-12-06+} ([BACS, [-2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)); it was unchanged when re-read on 2026-12-02.-]{+2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)).+} SRF [-also quotes-]{+on 2026-12-02 quoted+} the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
@@ -130,0 +157,4 @@ BACS has not republished a breakdown: its page of 2026-11-24, unchanged when re-

{+## Update — 2026-12-06T15:04:25Z+}

{+A BACS spokesperson told Keystone-SDA on 2026-12-06, after the NZZ am Sonntag first reported it, that BACS now holds twelve reports of cyberattacks with AI agents on critical infrastructure and that several of them succeeded (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). The breakdown repeats the ten institutions SRF listed earlier, six cantonal authorities (one attack successful), an IT service provider and an education institution (both successful) and two financial firms (both failed), and adds a successful attack in the postal sector made inside a bug-bounty programme, one in which an organisation pays security researchers to report flaws (translated from German and French) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625); [Keystone-ATS, 2026-12-06](https://www.lfm.ch/actualite/suisse/cyberattaques-impliquant-lia-12-signalements-recus-jusquici/)). That list accounts for eleven of the twelve reports. BACS again names no affected authority or company, saying it treats reports confidentially, and repeats that the number of freely reachable AI agents has almost doubled since October 2026 ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)).+}

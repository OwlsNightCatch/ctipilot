# review entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md against adcdeb6cef262eae102234c20298d2624c0c14fc for 2026-12-23T0355Z-intel: current state and every change whole; collapsed: sources 12/15, evidence 9/10, updates 5/6, sections 5/6 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "BACS: AI-agent attacks on Swiss organisations, 29 confirmed since November by 2026-12-16, six of twelve earlier reports on cantonal authorities"
    5  headline: "BACS counts 29 confirmed AI-agent attacks in Switzerland since November; critical updates within 24 hours"
    6  summary: >
    7    Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of attacks on Swiss companies and critical-infrastructure operators carried out with an AI agent's support. On 2026-12-16 it announced 29 confirmed AI-agent attacks since November, as Keystone-SDA reported. Its director gave five confirmed cases on 2026-11-26; the twelve cases of 2026-12-06, six of them on cantonal authorities (one successful), are reports, a different count. Basel-Stadt restricts foreign access to its online services from 2026-12-22 over the holidays, following BACS, as Basel-Landschaft has since 2026-12-18.
    8  discovered_at: "2026-11-25T04:39:00Z"
    9  updated_at: "2026-12-23T04:29:13Z"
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
        … 12 sources record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 22-69
   70    - url: "https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein"
   71      publisher: "Kanton Basel-Stadt"
   72      date: "2026-12-22"
   73      role: primary
   74    - url: "https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein"
   75      publisher: "OnlineReports"
   76      date: "2026-12-22"
   77      role: corroborating
   78    - url: "https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974"
   79      publisher: "SWI swissinfo.ch (Keystone-SDA)"
   80      date: "2026-12-22"
   81      role: corroborating
   82  closed_sources: []
   83  evidence:
        … 9 evidence record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 84-117
  118    - quote: "The measure is precautionary and follows recommendations of the Federal Office for Cybersecurity (translated from German)"
  119      original: "Sie erfolgt vorsorglich und stützt sich auf Empfehlungen des Bundesamts für Cybersicherheit (BACS)."
  120      publisher: "Kanton Basel-Stadt"
  121      source_url: "https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein"
  122  verification: single-source-national-cert
  123  sourcing_note: "BACS is the disclosing authority: its counts come from its director's interview of 2026-11-26 (five cases, relayed by SRF and RTS with differing success counts), SRF's report of 2026-12-02 and Keystone-SDA's of 2026-12-06 (twelve reports) and 2026-12-16 (29 confirmed attacks, a count BACS's own page of that day does not give), which count different things. The report and the director's SRF interview of 2026-12-16 differ on who the actors are."
  124  confidence: high
  125  references:
  126    - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  127    - 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland
  128    - 2026-11-14/cyberstrikeai-aws-cloudtrail-intrusion-one-source-ip
  129    - 2026-11-20/usi-lugano-online-forms-vulnerability-exploited
  130  deep_dive: false
  131  deep_dive_category: null
  132  org_triage: null
  133  classification:
  134    reliability: A
  135    credibility: 2
  136  watchlist_hit: false
  137  actions:
  138    - "Before 2026-12-24, limit access from abroad (geo-blocking or an allow-list) on internet-facing administration services that need no users there during the holidays, as BACS recommends and the two Basel cantons are doing until 2027-01-04."
  139  updates:
  140  … 2026-11-28T04:41:50Z update: BACS director Florian Schütz told SRF on 2026-11-26 that BACS has five confirmed cases of attacks with AI agents, three on critical-infrastructure operators, and SRF reports compromises in four of the five, while RTS reads two successes among three critical-infrastructure attacks and BACS's own page says every case known on 2026-11-24. No framework, victim sector or entry point is named and the actor is unknown.
  150  … 2026-12-02T12:05:43Z update: SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions: six cantonal authorities (one attack successful), two financial firms (not successful), one IT service provider (successful) and one education institution (successful), none named by BACS. The count differs in kind from the earlier five confirmed cases, BACS has published no breakdown itself, and cantonal authorities are now the largest victim class in the counts relayed.
  160  … 2026-12-06T15:04:25Z update: A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve AI-agent attack reports, several successful: the ten institutions SRF listed on 2026-12-02 plus a successful attack in the postal sector inside a bug-bounty programme; the list accounts for eleven of the twelve and names no victim.
  169  … 2026-12-17T04:38:29Z update: BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI" on 2026-12-16: mandatory cyberattack reports from critical-infrastructure operators rose from about 40 a month to 82 in November and 101 in the first two weeks of December, BACS notified 17 Swiss companies, and the report lists behavioral signs of agent-run attacks; the report and the BACS director differ on who the actors are.
  179  … 2026-12-20T15:15:13Z update: Keystone-SDA reported on 2026-12-16 that BACS announced 29 confirmed AI-agent attacks in Switzerland since November, a count BACS's own page of that day does not carry.
  186    - at: "2026-12-23T04:29:13Z"
  187      run_id: 2026-12-23T0355Z-intel
  188      type: update
  189      summary: >
  190        Basel-Stadt, citing BACS, and Basel-Landschaft restrict access from abroad to their online services
  191        over the holidays, and the University of Basel limits access without VPN until 2027-01-11.
  192      fields: [actions, evidence, sources, summary]
  193  migrated_from: null
  194  ---
  195  
  196  BACS reported on 2026-11-24 its first reports of cyberattacks on organisations in Switzerland carried out with the support of an AI agent, against companies and critical-infrastructure operators in at least two sectors, and said that in every case known to it then the AI agent led to a successful compromise of the victim's IT systems ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). BACS says the attackers used so-called "Agentic Offensive Frameworks", agents that independently search for weaknesses, choose attack tools, evaluate the results and plan the next steps ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Its director told SRF on 2026-11-26 of five confirmed cases, three on critical-infrastructure operators, with four of the five compromised per SRF and two successes among three critical-infrastructure attacks per RTS (translated from German and French) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz); [RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)).
  197  
  198  A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme; BACS names no victim (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven of the twelve. These are reports, not the confirmed cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable, and BACS's own page carries no count as of 2026-12-06 ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). SRF on 2026-12-02 quoted the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  199  
  200  Describing the tool class generally, BACS says such agents exploit, for example, standard or easily guessed passwords and known vulnerabilities, often need only a fraction of a human's time and switch methods when they meet a defence; it adds that internet-reachable agents such as ARTEX or CyberStrikeAI have almost doubled since October 2026, with no baseline given, names them only as examples and does not say they were used in the Swiss cases ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)).
  201  
  202  **Exposure:** internet-reachable systems with default or guessable passwords or known, unpatched vulnerabilities, which BACS says such agents exploit; in the counts SRF relays, six of the ten institutions are cantonal authorities, and at the Università della Svizzera italiana the entry was a flaw in form-building software ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  203  
  204  **Detection:** BACS recommends detecting when identities, applications, workloads and infrastructure deviate from their established behaviour patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)); its report lists HTTP User-Agent strings whose web requests from unknown external IP addresses should raise an alert ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). At the Università della Svizzera italiana the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  205  
  206  **Defender takeaway:** BACS asks that critical security updates for internet-reachable systems be installed as soon as possible and at the latest 24 hours after release ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en); [SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), that access to exposed systems be limited by allow-list or geo-blocking, and that MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Check the internet-facing estate for default and guessable passwords and for patch lag against that ceiling first.
  207  
  208  ## Update — 2026-11-28T04:41:50Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 218 words, lines 208-211
  212  ## Update — 2026-12-02T12:05:43Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 217 words, lines 212-217
  218  ## Update — 2026-12-06T15:04:25Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 145 words, lines 218-221
  222  ## Update — 2026-12-17T04:38:29Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 358 words, lines 222-229
  230  ## Update — 2026-12-20T15:15:13Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 59 words, lines 230-233
  234  ## Update — 2026-12-23T04:29:13Z
  235  
  236  Basel-Stadt restricts access from abroad to its public online services and IT systems from 2026-12-22, expected until 2027-01-04, as a precaution that follows BACS recommendations; over the holidays it expects AI-agent attacks to intensify, and services stay reachable from Switzerland (translated from German) ([Kanton Basel-Stadt, 2026-12-22](https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein)). Basel-Landschaft introduced the same geo-blocking on 2026-12-18 and offers only the digital services essential to keep state services running over the holidays (translated from German) ([OnlineReports, 2026-12-22](https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein)). The University of Basel leaves only its website, IT site and selected services reachable without VPN from 2026-12-23 to 2027-01-11 (translated from German) ([SWI swissinfo.ch, 2026-12-22](https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain adcdeb6cef262eae102234c20298d2624c0c14fc: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… on cantonal authorities (one successful), are reports, a different count. {+Basel-Stadt restricts foreign access to its online services from 2026-12-22 over the holidays, following BACS, as Basel-Landschaft has since 2026-12-18.+}
@@ -9 +9 @@ discovered_at: "2026-11-25T04:39:00Z"
updated_at: [-"2026-12-20T15:15:13Z"-]{+"2026-12-23T04:29:13Z"+}
@@ -69,0 +70,12 @@ sources:
  {+- url: "https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein"+}
{+    publisher: "Kanton Basel-Stadt"+}
{+    date: "2026-12-22"+}
{+    role: primary+}
{+  - url: "https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein"+}
{+    publisher: "OnlineReports"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
{+  - url: "https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974"+}
{+    publisher: "SWI swissinfo.ch (Keystone-SDA)"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
@@ -105,0 +118,4 @@ evidence:
  {+- quote: "The measure is precautionary and follows recommendations of the Federal Office for Cybersecurity (translated from German)"+}
{+    original: "Sie erfolgt vorsorglich und stützt sich auf Empfehlungen des Bundesamts für Cybersicherheit (BACS)."+}
{+    publisher: "Kanton Basel-Stadt"+}
{+    source_url: "https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein"+}
@@ -121 +137,2 @@ watchlist_hit: false
actions:
  [-[]-]{+- "Before 2026-12-24, limit access from abroad (geo-blocking or an allow-list) on internet-facing administration services that need no users there during the holidays, as BACS recommends and the two Basel cantons are doing until 2027-01-04."+}
@@ -168,0 +186,7 @@ updates:
  {+- at: "2026-12-23T04:29:13Z"+}
{+    run_id: 2026-12-23T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Basel-Stadt, citing BACS, and Basel-Landschaft restrict access from abroad to their online services+}
{+      over the holidays, and the University of Basel limits access without VPN until 2027-01-11.+}
{+    fields: [actions, evidence, sources, summary]+}
@@ -208,0 +233,4 @@ Keystone-SDA reported on 2026-12-16 that BACS had registered 29 confirmed cybera

{+## Update — 2026-12-23T04:29:13Z+}

{+Basel-Stadt restricts access from abroad to its public online services and IT … (99 words, whole in the current state above) … without VPN from 2026-12-23 to 2027-01-11 (translated from German) ([SWI swissinfo.ch, 2026-12-22](https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974)).+}

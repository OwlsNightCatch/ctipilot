# review entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 11/12, evidence 9/9, updates 4/5, sections 4/5 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "BACS: AI-agent attacks on Swiss organisations, 29 confirmed since November by 2026-12-16, six of twelve earlier reports on cantonal authorities"
    5  headline: "BACS counts 29 confirmed AI-agent attacks in Switzerland since November; critical updates within 24 hours"
    6  summary: >
    7    Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of attacks on Swiss companies and critical-infrastructure operators carried out with an AI agent's support. On 2026-12-16 it announced 29 confirmed AI-agent attacks since November, as Keystone-SDA reported. Its director gave five confirmed cases on 2026-11-26; the twelve cases of 2026-12-06, six of them on cantonal authorities (one successful), are reports, a different count.
    8  discovered_at: "2026-11-25T04:39:00Z"
    9  updated_at: "2026-12-20T15:15:13Z"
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
        … 7 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 22-49
   50    - url: "https://www.bluewin.ch/de/news/cyberangriffe-mit-ki-agenten-werden-zum-neuen-standard-li.3713623"
   51      publisher: "blue News (Keystone-SDA wire)"
   52      date: "2026-12-16"
   53      role: corroborating
        … 4 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 54-69
   70  closed_sources: []
   71  evidence:
        … 9 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 72-105
  106  verification: single-source-national-cert
  107  sourcing_note: "BACS is the disclosing authority: its counts come from its director's interview of 2026-11-26 (five cases, relayed by SRF and RTS with differing success counts), SRF's report of 2026-12-02 and Keystone-SDA's of 2026-12-06 (twelve reports) and 2026-12-16 (29 confirmed attacks, a count BACS's own page of that day does not give), which count different things. The report and the director's SRF interview of 2026-12-16 differ on who the actors are."
  108  confidence: high
  109  references:
  110    - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  111    - 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland
  112    - 2026-11-14/cyberstrikeai-aws-cloudtrail-intrusion-one-source-ip
  113    - 2026-11-20/usi-lugano-online-forms-vulnerability-exploited
  114  deep_dive: false
  115  deep_dive_category: null
  116  org_triage: null
  117  classification:
  118    reliability: A
  119    credibility: 2
  120  watchlist_hit: false
  121  actions: []
  122  updates:
  123  … 2026-11-28T04:41:50Z update: BACS director Florian Schütz told SRF on 2026-11-26 that BACS has five confirmed cases of attacks with AI agents, three on critical-infrastructure operators, and SRF reports compromises in four of the five, while RTS reads two successes among three critical-infrastructure attacks and BACS's own page says every case known on 2026-11-24. No framework, victim sector or entry point is named and the actor is unknown.
  133  … 2026-12-02T12:05:43Z update: SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions: six cantonal authorities (one attack successful), two financial firms (not successful), one IT service provider (successful) and one education institution (successful), none named by BACS. The count differs in kind from the earlier five confirmed cases, BACS has published no breakdown itself, and cantonal authorities are now the largest victim class in the counts relayed.
  143  … 2026-12-06T15:04:25Z update: A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve AI-agent attack reports, several successful: the ten institutions SRF listed on 2026-12-02 plus a successful attack in the postal sector inside a bug-bounty programme; the list accounts for eleven of the twelve and names no victim.
  152  … 2026-12-17T04:38:29Z update: BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI" on 2026-12-16: mandatory cyberattack reports from critical-infrastructure operators rose from about 40 a month to 82 in November and 101 in the first two weeks of December, BACS notified 17 Swiss companies, and the report lists behavioral signs of agent-run attacks; the report and the BACS director differ on who the actors are.
  162    - at: "2026-12-20T15:15:13Z"
  163      run_id: 2026-12-20T1406Z-audit
  164      type: update
  165      summary: >
  166        Keystone-SDA reported on 2026-12-16 that BACS announced 29 confirmed AI-agent attacks in Switzerland
  167        since November, a count BACS's own page of that day does not carry.
  168      fields: [headline, sources, sourcing_note, summary, title, body]
  169  migrated_from: null
  170  ---
  171  
  172  BACS reported on 2026-11-24 its first reports of cyberattacks on organisations in Switzerland carried out with the support of an AI agent, against companies and critical-infrastructure operators in at least two sectors, and said that in every case known to it then the AI agent led to a successful compromise of the victim's IT systems ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). BACS says the attackers used so-called "Agentic Offensive Frameworks", agents that independently search for weaknesses, choose attack tools, evaluate the results and plan the next steps ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Its director told SRF on 2026-11-26 of five confirmed cases, three on critical-infrastructure operators, with four of the five compromised per SRF and two successes among three critical-infrastructure attacks per RTS (translated from German and French) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz); [RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)).
  173  
  174  A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme; BACS names no victim (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven of the twelve. These are reports, not the confirmed cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable, and BACS's own page carries no count as of 2026-12-06 ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). SRF on 2026-12-02 quoted the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  175  
  176  Describing the tool class generally, BACS says such agents exploit, for example, standard or easily guessed passwords and known vulnerabilities, often need only a fraction of a human's time and switch methods when they meet a defence; it adds that internet-reachable agents such as ARTEX or CyberStrikeAI have almost doubled since October 2026, with no baseline given, names them only as examples and does not say they were used in the Swiss cases ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)).
  177  
  178  **Exposure:** internet-reachable systems with default or guessable passwords or known, unpatched vulnerabilities, which BACS says such agents exploit; in the counts SRF relays, six of the ten institutions are cantonal authorities, and at the Università della Svizzera italiana the entry was a flaw in form-building software ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  179  
  180  **Detection:** BACS recommends detecting when identities, applications, workloads and infrastructure deviate from their established behaviour patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)); its report lists HTTP User-Agent strings whose web requests from unknown external IP addresses should raise an alert ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). At the Università della Svizzera italiana the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  181  
  182  **Defender takeaway:** BACS asks that critical security updates for internet-reachable systems be installed as soon as possible and at the latest 24 hours after release ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en); [SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), that access to exposed systems be limited by allow-list or geo-blocking, and that MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Check the internet-facing estate for default and guessable passwords and for patch lag against that ceiling first.
  183  
  184  ## Update — 2026-11-28T04:41:50Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 218 words, lines 184-187
  188  ## Update — 2026-12-02T12:05:43Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 217 words, lines 188-193
  194  ## Update — 2026-12-06T15:04:25Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 145 words, lines 194-197
  198  ## Update — 2026-12-17T04:38:29Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 358 words, lines 198-205
  206  ## Update — 2026-12-20T15:15:13Z
  207  
  208  Keystone-SDA reported on 2026-12-16 that BACS had registered 29 confirmed cyberattacks with AI agents in Switzerland since November, as the office announced that day (translated from German) ([blue News (Keystone-SDA), 2026-12-16](https://www.bluewin.ch/de/news/cyberangriffe-mit-ki-agenten-werden-zum-neuen-standard-li.3713623)). BACS's own page of 2026-12-16 gives no such count. The figure counts confirmed attacks, while the twelve of 2026-12-06 were reports, so the two numbers measure different things.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: threat
title: "BACS: AI-agent attacks on Swiss organisations, [-twelve reports-]{+29 confirmed since November+} by [-2026-12-06,-]{+2026-12-16,+} six of [-them-]{+twelve earlier reports+} on cantonal [-authorities, several successful"-]{+authorities"+}
headline: "BACS counts [-twelve-]{+29 confirmed+} AI-agent [-attack reports, six on cantonal authorities;-]{+attacks in Switzerland since November;+} critical updates within 24 hours"
@@ -7 +7 @@ summary: >
… attacks on Swiss companies and critical-infrastructure operators carried out with[-the support of-] an AI [-agent.-]{+agent's support.+} On [-2026-12-06 a BACS spokesperson told Keystone-SDA-]{+2026-12-16+} it [-holds-]{+announced 29 confirmed AI-agent attacks since November, as Keystone-SDA reported. Its director gave five confirmed cases on 2026-11-26; the+} twelve [-reports, several successful,-]{+cases of 2026-12-06,+} six of them on cantonal authorities (one successful), [-none named by BACS. Earlier counts differ in kind: its director told SRF of five confirmed cases, SRF reported four compromised, and BACS's page of 2026-11-24 said every known case succeeded.-]{+are reports, a different count.+}
@@ -9 +9 @@ discovered_at: "2026-11-25T04:39:00Z"
updated_at: [-"2026-12-17T04:38:29Z"-]{+"2026-12-20T15:15:13Z"+}
@@ -49,0 +50,4 @@ sources:
  {+- url: "https://www.bluewin.ch/de/news/cyberangriffe-mit-ki-agenten-werden-zum-neuen-standard-li.3713623"+}
{+    publisher: "blue News (Keystone-SDA wire)"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -103 +107 @@ verification: single-source-national-cert
… relayed by SRF and RTS with differing success counts), SRF's[-ten-institution-] report of 2026-12-02 and [-a spokesperson's statement to Keystone-SDA-]{+Keystone-SDA's+} of 2026-12-06 (twelve [-reports, eleven itemised), which count different things,-]{+reports)+} and[-its page of-] 2026-12-16 [-counts mandatory cyberattack reports and gives no count of-]{+(29+} confirmed [-AI-agent cases, besides indications-]{+attacks, a count BACS's own page+} of [-over 1,000 agent-run incidents.-]{+that day does not give), which count different things.+} The report and the director's SRF interview of [-that day-]{+2026-12-16+} differ on who the actors are."
@@ -157,0 +162,7 @@ updates:
  {+- at: "2026-12-20T15:15:13Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Keystone-SDA reported on 2026-12-16 that BACS announced 29 confirmed AI-agent attacks in Switzerland+}
{+      since November, a count BACS's own page of that day does not carry.+}
{+    fields: [headline, sources, sourcing_note, summary, title, body]+}
@@ -193,0 +205,4 @@ The report states BACS has no indication of the motivation or type of the actors

{+## Update — 2026-12-20T15:15:13Z+}

{+Keystone-SDA reported on 2026-12-16 that BACS had registered 29 confirmed cyberattacks with … (59 words, whole in the current state above) … twelve of 2026-12-06 were reports, so the two numbers measure different things.+}

# review entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 8/11, evidence 7/9, updates 3/4, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "BACS: AI-agent attacks on Swiss organisations, twelve reports by 2026-12-06, six of them on cantonal authorities, several successful"
    5  headline: "BACS counts twelve AI-agent attack reports, six on cantonal authorities; critical updates within 24 hours"
    6  summary: >
    7    Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of attacks on Swiss companies and critical-infrastructure operators carried out with the support of an AI agent. On 2026-12-06 a BACS spokesperson told Keystone-SDA it holds twelve reports, several successful, six of them on cantonal authorities (one successful), none named by BACS. Earlier counts differ in kind: its director told SRF of five confirmed cases, SRF reported four compromised, and BACS's page of 2026-11-24 said every known case succeeded.
    8  discovered_at: "2026-11-25T04:39:00Z"
    9  updated_at: "2026-12-17T04:38:29Z"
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
        … 8 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 22-53
   54    - url: "https://www.bacs.admin.ch/de/26-ki-agenten-2-de"
   55      publisher: "BACS (NCSC.ch)"
   56      date: "2026-12-16"
   57      role: corroborating
   58    - url: "https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf"
   59      publisher: "BACS (NCSC.ch), report Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI"
   60      date: "2026-12-16"
   61      role: corroborating
   62    - url: "https://www.srf.ch/news/wirtschaft/hacker-angriffe-cyber-chef-des-bundes-warnt-vor-automatisierten-ki-attacken"
   63      publisher: "SRF"
   64      date: "2026-12-16"
   65      role: corroborating
   66  closed_sources: []
   67  evidence:
   68    - quote: "In November there were 82 reports, and in December there are already 101 such reports in the first two weeks."
   69      original: "Im November waren es 82 Meldungen, und im Dezember sind es bereits in den ersten zwei Wochen 101 solcher Meldungen."
   70      publisher: "BACS (NCSC.ch)"
   71      source_url: "https://www.bacs.admin.ch/de/26-ki-agenten-2-de"
   72    - quote: "So far BACS has no indications of the motivation or type of the threat actors involved."
   73      original: "Dem BACS liegen bislang keine Hinweise auf die Motivation oder den Typ der involvierten Bedrohungsakteure vor."
   74      publisher: "BACS (NCSC.ch), report"
   75      source_url: "https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf"
        … 7 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 76-101
  102  verification: single-source-national-cert
  103  sourcing_note: "BACS is the disclosing authority: its counts come from its director's interview of 2026-11-26 (five cases, relayed by SRF and RTS with differing success counts), SRF's ten-institution report of 2026-12-02 and a spokesperson's statement to Keystone-SDA of 2026-12-06 (twelve reports, eleven itemised), which count different things, and its page of 2026-12-16 counts mandatory cyberattack reports, not AI-agent cases. The report and the director's SRF interview of that day differ on who the actors are."
  104  confidence: high
  105  references:
  106    - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  107    - 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland
  108    - 2026-11-14/cyberstrikeai-aws-cloudtrail-intrusion-one-source-ip
  109    - 2026-11-20/usi-lugano-online-forms-vulnerability-exploited
  110  deep_dive: false
  111  deep_dive_category: null
  112  org_triage: null
  113  classification:
  114    reliability: A
  115    credibility: 2
  116  watchlist_hit: false
  117  actions: []
  118  updates:
  119  … 2026-11-28T04:41:50Z update: BACS director Florian Schütz told SRF on 2026-11-26 that BACS has five confirmed cases of attacks with AI agents, three on critical-infrastructure operators, and SRF reports compromises in four of the five, while RTS reads two successes among three critical-infrastructure attacks and BACS's own page says every case known on 2026-11-24. No framework, victim sector or entry point is named and the actor is unknown.
  129  … 2026-12-02T12:05:43Z update: SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions: six cantonal authorities (one attack successful), two financial firms (not successful), one IT service provider (successful) and one education institution (successful), none named by BACS. The count differs in kind from the earlier five confirmed cases, BACS has published no breakdown itself, and cantonal authorities are now the largest victim class in the counts relayed.
  139  … 2026-12-06T15:04:25Z update: A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve AI-agent attack reports, several successful: the ten institutions SRF listed on 2026-12-02 plus a successful attack in the postal sector inside a bug-bounty programme; the list accounts for eleven of the twelve and names no victim.
  148    - at: "2026-12-17T04:38:29Z"
  149      run_id: 2026-12-17T0355Z-intel
  150      type: update
  151      summary: >
  152        BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI"
  153        on 2026-12-16: mandatory cyberattack reports from critical-infrastructure operators rose from about
  154        40 a month to 82 in November and 101 in the first two weeks of December, BACS notified 17 Swiss
  155        companies, and the report lists behavioral signs of agent-run attacks; the report and the BACS
  156        director differ on who the actors are.
  157      fields: [body, evidence, sources, sourcing_note, summary]
  158  migrated_from: null
  159  ---
  160  
  161  BACS reported on 2026-11-24 its first reports of cyberattacks on organisations in Switzerland carried out with the support of an AI agent, against companies and critical-infrastructure operators in at least two sectors, and said that in every case known to it then the AI agent led to a successful compromise of the victim's IT systems ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). BACS says the attackers used so-called "Agentic Offensive Frameworks", agents that independently search for weaknesses, choose attack tools, evaluate the results and plan the next steps ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Its director told SRF on 2026-11-26 of five confirmed cases, three on critical-infrastructure operators, with four of the five compromised per SRF and two successes among three critical-infrastructure attacks per RTS (translated from German and French) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz); [RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)).
  162  
  163  A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme; BACS names no victim (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven of the twelve. These are reports, not the confirmed cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable, and BACS's own page carries no count as of 2026-12-06 ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). SRF on 2026-12-02 quoted the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  164  
  165  Describing the tool class generally, BACS says such agents exploit, for example, standard or easily guessed passwords and known vulnerabilities, often need only a fraction of a human's time and switch methods when they meet a defence; it adds that internet-reachable agents such as ARTEX or CyberStrikeAI have almost doubled since October 2026, with no baseline given, names them only as examples and does not say they were used in the Swiss cases ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)).
  166  
  167  **Exposure:** internet-reachable systems with default or guessable passwords or known, unpatched vulnerabilities, which BACS says such agents exploit; in the counts SRF relays, six of the ten institutions are cantonal authorities, and at the Università della Svizzera italiana the entry was a flaw in form-building software ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  168  
  169  **Detection:** BACS recommends detecting when identities, applications, workloads and infrastructure deviate from their established behaviour patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)); its report lists HTTP User-Agent strings whose web requests from unknown external IP addresses should raise an alert ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). At the Università della Svizzera italiana the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  170  
  171  **Defender takeaway:** BACS asks that critical security updates for internet-reachable systems be installed as soon as possible and at the latest 24 hours after release ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en); [SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), that access to exposed systems be limited by allow-list or geo-blocking, and that MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Check the internet-facing estate for default and guessable passwords and for patch lag against that ceiling first.
  172  
  173  ## Update — 2026-11-28T04:41:50Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 218 words, lines 173-176
  177  ## Update — 2026-12-02T12:05:43Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 217 words, lines 177-182
  183  ## Update — 2026-12-06T15:04:25Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 145 words, lines 183-186
  187  ## Update — 2026-12-17T04:38:29Z
  188  
  189  BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI" on 2026-12-16 ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de); [BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). Mandatory reports of cyberattacks from critical-infrastructure operators, about 40 a month before November, came to 82 in November and 101 in the first two weeks of December alone ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)); these count cyberattacks in general, and the page does not say how many involved AI agents. BACS says the confirmed Swiss AI-agent attacks trace mostly to open-source agentic offensive frameworks, that it holds confirmed cases in public administration, education, IT service providers, logistics, energy, finance and insurance, telecommunications and transport, and that it assumes a high dark figure ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)). Its own analyses found indications of more than 1,000 incidents run by AI agents, some with data theft, and BACS identified 17 affected Swiss companies and notified them proactively ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)). The known attacks caused no outages except where systems were taken offline as a precaution, though data flowed out in some cases ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)).
  190  
  191  The report describes what to look for: a characteristic alternation between short pauses and sudden bursts of automated requests, several commands chained with separators in one command line, and, in compromised cloud environments, scanning of neighbouring address ranges and mass queries of secrets such as cloud log services and key vaults ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). It says the affected organisations are mainly large companies, authorities and their IT service providers, and where a patch cannot go in at once it advises restricting access to the system, for example by geoblocking; it also advises blocking outbound connections by default ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). BACS repeats that critical flaws on internet-reachable systems are to be closed at once and within 24 hours at the latest, and asks that every internet-reachable system be protected with multi-factor authentication such as passkeys ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)).
  192  
  193  The report states BACS has no indication of the motivation or type of the actors involved ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)), while BACS director Florian Schütz told SRF that the actors are gangs such as the group Akira and that the successful attacks on critical infrastructure were classic ransomware attacks, extortion attempts among them ([SRF, 2026-12-16](https://www.srf.ch/news/wirtschaft/hacker-angriffe-cyber-chef-des-bundes-warnt-vor-automatisierten-ki-attacken)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… critical-infrastructure operators carried out with the support of an AI [-agent, and on-]{+agent. On+} 2026-12-06 a BACS spokesperson told Keystone-SDA it[-now-] holds twelve reports, several [-successful:-]{+successful,+} six {+of them+} on cantonal authorities (one successful),[-one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme,-] none named by BACS. [-Earlier,-]{+Earlier counts differ in kind:+} its director told SRF of five confirmed [-cases and-]{+cases,+} SRF reported four[-of the five-] compromised, [-while-]{+and+} BACS's[-own-] page [-says-]{+of 2026-11-24 said+} every known case [-succeeded, so the counts differ in kind and BACS has published no breakdown itself. BACS says internet-reachable agents such as ARTEX and CyberStrikeAI have almost doubled since October 2026 and recommends critical updates on internet-reachable systems within 24 hours.-]{+succeeded.+}
@@ -9 +9 @@ discovered_at: "2026-11-25T04:39:00Z"
updated_at: [-"2026-12-06T15:04:25Z"-]{+"2026-12-17T04:38:29Z"+}
@@ -53,0 +54,12 @@ sources:
  {+- url: "https://www.bacs.admin.ch/de/26-ki-agenten-2-de"+}
{+    publisher: "BACS (NCSC.ch)"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf"+}
{+    publisher: "BACS (NCSC.ch), report Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://www.srf.ch/news/wirtschaft/hacker-angriffe-cyber-chef-des-bundes-warnt-vor-automatisierten-ki-attacken"+}
{+    publisher: "SRF"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -55,0 +68,8 @@ evidence:
  {+- quote: "In November there were 82 reports, and in December there are already 101 such reports in the first two weeks."+}
{+    original: "Im November waren es 82 Meldungen, und im Dezember sind es bereits in den ersten zwei Wochen 101 solcher Meldungen."+}
{+    publisher: "BACS (NCSC.ch)"+}
{+    source_url: "https://www.bacs.admin.ch/de/26-ki-agenten-2-de"+}
{+  - quote: "So far BACS has no indications of the motivation or type of the threat actors involved."+}
{+    original: "Dem BACS liegen bislang keine Hinweise auf die Motivation oder den Typ der involvierten Bedrohungsakteure vor."+}
{+    publisher: "BACS (NCSC.ch), report"+}
{+    source_url: "https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf"+}
@@ -83,6 +103 @@ verification: single-source-national-cert
sourcing_note: [->--]
[-  BACS-]{+"BACS+} is the disclosing [-authority, and-]{+authority:+} its counts come from its director's interview of 2026-11-26 (five … differing success counts), SRF's ten-institution report of 2026-12-02 and a[-BACS-] spokesperson's statement to Keystone-SDA of 2026-12-06 (twelve reports, eleven[-of them-] itemised), which count different [-things. BACS's own-]{+things, and its+} page of [-2026-11-24 gives no-]
[-  case count-]{+2026-12-16 counts mandatory cyberattack reports, not AI-agent cases. The report+} and [-names no sector, victim or entry point.-]{+the director's SRF interview of that day differ on who the actors are."+}
@@ -132,0 +148,10 @@ updates:
  {+- at: "2026-12-17T04:38:29Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI"+}
{+      on 2026-12-16: mandatory cyberattack reports from critical-infrastructure operators rose from about+}
{+      40 a month to 82 in November and 101 in the first two weeks of December, BACS notified 17 Swiss+}
{+      companies, and the report lists behavioral signs of agent-run attacks; the report and the BACS+}
{+      director differ on who the actors are.+}
{+    fields: [body, evidence, sources, sourcing_note, summary]+}
@@ -144 +169 @@ Describing the tool class generally, BACS says such agents exploit, for example,
… patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators [-without publishing any.-]{+([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)); its report lists HTTP User-Agent strings whose web requests from unknown external IP addresses should raise an alert ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)).+} At the Università della Svizzera italiana the system logs showed …
@@ -160,0 +186,8 @@ A BACS spokesperson told Keystone-SDA on 2026-12-06, after the NZZ am Sonntag fi

{+## Update — 2026-12-17T04:38:29Z+}

{+BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in … (167 words, whole in the current state above) … as a precaution, though data flowed out in some cases ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)).+}

{+The report describes what to look for: a characteristic alternation between short … (137 words, whole in the current state above) … internet-reachable system be protected with multi-factor authentication such as passkeys ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)).+}

{+The report states BACS has no indication of the motivation or type … (54 words, whole in the current state above) … critical infrastructure were classic ransomware attacks, extortion attempts among them ([SRF, 2026-12-16](https://www.srf.ch/news/wirtschaft/hacker-angriffe-cyber-chef-des-bundes-warnt-vor-automatisierten-ki-attacken)).+}

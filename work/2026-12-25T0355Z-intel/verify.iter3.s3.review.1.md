# review entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md against c80cf156a4ec483829dbef5fd9e43e07bc09268c for 2026-12-25T0355Z-intel: current state and every change whole; collapsed: sources 20/22, evidence 12/12, updates 7/8, sections 7/8 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "BACS: AI-agent attacks on Swiss organisations, 29 confirmed since November by 2026-12-16, six of twelve earlier reports on cantonal authorities"
    5  headline: "BACS counts 29 confirmed AI-agent attacks in Switzerland since November; critical updates within 24 hours"
    6  summary: >
    7    Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of AI-agent-supported attacks on Swiss companies and critical-infrastructure operators, and on 2026-12-16 announced 29 confirmed AI-agent attacks in Switzerland since November, as Keystone-SDA reported. On 2026-12-24 it called the situation still tense, with current attacks largely run by AI agents, and advised companies and critical-infrastructure operators to take unneeded internet systems offline and restrict the rest over the holidays. Geneva, Solothurn, both Basel cantons, Zurich, Aargau, Uri and Appenzell Ausserrhoden are limiting online services.
    8  discovered_at: "2026-11-25T04:39:00Z"
    9  updated_at: "2026-12-25T04:28:17Z"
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
        … 20 sources record(s) unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, lines 22-101
  102    - url: "https://www.bacs.admin.ch/de/26-bedrohung-festtage-de"
  103      publisher: "BACS (NCSC.ch)"
  104      date: "2026-12-24"
  105      role: corroborating
  106    - url: "https://www.watson.ch/schweiz/digital/464397215-solothurn-basel-genf-kantone-schraenken-onlinedienste-temporaer-ein"
  107      publisher: "watson"
  108      date: "2026-12-24"
  109      role: corroborating
  110  closed_sources: []
  111  evidence:
        … 12 evidence record(s) unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, lines 112-157
  158  verification: single-source-national-cert
  159  sourcing_note: "BACS is the disclosing authority: its counts come from its director's interview of 2026-11-26 (five cases, relayed by SRF and RTS with differing success counts), SRF's report of 2026-12-02 and Keystone-SDA's of 2026-12-06 (twelve reports) and 2026-12-16 (29 confirmed attacks, a count BACS's own page of that day does not give), which count different things. The report and the director's SRF interview of 2026-12-16 differ on who the actors are."
  160  confidence: high
  161  references:
  162    - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  163    - 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland
  164    - 2026-11-14/cyberstrikeai-aws-cloudtrail-intrusion-one-source-ip
  165    - 2026-11-20/usi-lugano-online-forms-vulnerability-exploited
  166  deep_dive: false
  167  deep_dive_category: null
  168  org_triage: null
  169  classification:
  170    reliability: A
  171    credibility: 2
  172  watchlist_hit: false
  173  actions:
  174    - "Over the holidays, switch off internet-facing systems that are not needed, restrict the rest (VPN, remote desktop, web portals) by geo-blocking or IP filter, keep EDR and WAF alerts reviewed with staff reachable, and patch critical internet-facing flaws within 24 hours."
  175  updates:
  176  … 2026-11-28T04:41:50Z update: BACS director Florian Schütz told SRF on 2026-11-26 that BACS has five confirmed cases of attacks with AI agents, three on critical-infrastructure operators, and SRF reports compromises in four of the five, while RTS reads two successes among three critical-infrastructure attacks and BACS's own page says every case known on 2026-11-24. No framework, victim sector or entry point is named and the actor is unknown.
  186  … 2026-12-02T12:05:43Z update: SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions: six cantonal authorities (one attack successful), two financial firms (not successful), one IT service provider (successful) and one education institution (successful), none named by BACS. The count differs in kind from the earlier five confirmed cases, BACS has published no breakdown itself, and cantonal authorities are now the largest victim class in the counts relayed.
  196  … 2026-12-06T15:04:25Z update: A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve AI-agent attack reports, several successful: the ten institutions SRF listed on 2026-12-02 plus a successful attack in the postal sector inside a bug-bounty programme; the list accounts for eleven of the twelve and names no victim.
  205  … 2026-12-17T04:38:29Z update: BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI" on 2026-12-16: mandatory cyberattack reports from critical-infrastructure operators rose from about 40 a month to 82 in November and 101 in the first two weeks of December, BACS notified 17 Swiss companies, and the report lists behavioral signs of agent-run attacks; the report and the BACS director differ on who the actors are.
  215  … 2026-12-20T15:15:13Z update: Keystone-SDA reported on 2026-12-16 that BACS announced 29 confirmed AI-agent attacks in Switzerland since November, a count BACS's own page of that day does not carry.
  222  … 2026-12-23T04:29:13Z update: Basel-Stadt, citing BACS, and Basel-Landschaft restrict access from abroad to their online services over the holidays, and the University of Basel limits access without VPN until 2027-01-11.
  229  … 2026-12-24T04:46:04Z update: Geneva and Solothurn joined Basel-Stadt and Basel-Landschaft on 2026-12-23 in cutting back internet-facing services over the holidays as a precaution against cyberattacks, and BACS warned that an attack can succeed before a security team has seen the alerts.
  237    - at: "2026-12-25T04:28:17Z"
  238      run_id: 2026-12-25T0355Z-intel
  239      type: update
  240      summary: >
  241        BACS said on 24 December that AI-agent attacks remain a tense threat over the holidays, gave 149
  242        mandatory cyberattack reports from critical infrastructure in December and advised switching off
  243        unneeded internet systems and restricting the rest; watson reports further canton restrictions in
  244        Zurich, Aargau, Uri and Appenzell Ausserrhoden.
  245      fields: [actions, body, sources, summary]
  246  migrated_from: null
  247  ---
  248  
  249  BACS reported on 2026-11-24 its first reports of cyberattacks on organisations in Switzerland carried out with the support of an AI agent, against companies and critical-infrastructure operators in at least two sectors, and said that in every case known to it then the AI agent led to a successful compromise of the victim's IT systems ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). BACS says the attackers used so-called "Agentic Offensive Frameworks", agents that independently search for weaknesses, choose attack tools, evaluate the results and plan the next steps ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Its director told SRF on 2026-11-26 of five confirmed cases, three on critical-infrastructure operators, with four of the five compromised per SRF and two successes among three critical-infrastructure attacks per RTS (translated from German and French) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz); [RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)).
  250  
  251  A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme; BACS names no victim (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven of the twelve. These are reports, not the confirmed cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable, and BACS's own page carries no count as of 2026-12-06 ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). SRF on 2026-12-02 quoted the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  252  
  253  Describing the tool class generally, BACS says such agents exploit, for example, standard or easily guessed passwords and known vulnerabilities, often need only a fraction of a human's time and switch methods when they meet a defence; it adds that internet-reachable agents such as ARTEX or CyberStrikeAI have almost doubled since October 2026, with no baseline given, names them only as examples and does not say they were used in the Swiss cases ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)).
  254  
  255  **Exposure:** internet-reachable systems with default or guessable passwords or known, unpatched vulnerabilities, which BACS says such agents exploit; in the counts SRF relays, six of the ten institutions are cantonal authorities, and at the Università della Svizzera italiana the entry was a flaw in form-building software ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  256  
  257  **Detection:** BACS recommends detecting when identities, applications, workloads and infrastructure deviate from their established behaviour patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)); its report lists HTTP User-Agent strings whose web requests from unknown external IP addresses should raise an alert ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). At the Università della Svizzera italiana the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  258  
  259  **Defender takeaway:** BACS asks that critical security updates for internet-reachable systems be installed as soon as possible and at the latest 24 hours after release ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en); [SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), that access to exposed systems be limited by allow-list or geo-blocking, and that MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Over the holidays, switch off unneeded internet-facing systems ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)).
  260  
  261  ## Update — 2026-11-28T04:41:50Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 218 words, lines 261-264
  265  ## Update — 2026-12-02T12:05:43Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 217 words, lines 265-270
  271  ## Update — 2026-12-06T15:04:25Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 145 words, lines 271-274
  275  ## Update — 2026-12-17T04:38:29Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 358 words, lines 275-282
  283  ## Update — 2026-12-20T15:15:13Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 59 words, lines 283-286
  287  ## Update — 2026-12-23T04:29:13Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 90 words, lines 287-290
  291  ## Update — 2026-12-24T04:46:04Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 204 words, lines 291-294
  295  ## Update — 2026-12-25T04:28:17Z
  296  
  297  BACS said on 24 December that the threat situation from AI-agent attacks on Swiss companies and critical-infrastructure operators remains tense, that current attacks are largely carried out with AI agents and that it does not expect calm over the holidays ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)). The reports it received in December under the statutory duty to report cyberattacks on critical infrastructure stand at a peak of 149; they cover reported attacks generally, not only AI-agent cases ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)). For the holidays it recommends disconnecting or shutting down internet-facing systems that are not strictly needed, restricting those that are, including VPN, remote-desktop and web portals, by geo-blocking or IP-address filtering, having EDR/XDR and web application firewall alerts reviewed promptly, installing patches for critical internet-facing flaws at once and within 24 hours at the latest, and keeping the responsible staff reachable ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)).
  298  
  299  Further cantons have restricted services: Zurich took its eBaugesucheZH building-permit platform out of operation on 23 December as a precaution, until and including 29 December; Aargau makes certain public online services reachable only from Switzerland, the DACH region, neighbouring countries or Europe and has temporarily taken individual ones off the internet, Uri runs geo-blocking on its online services, and in Appenzell Ausserrhoden the social-insurance online services are reachable only from Switzerland, Liechtenstein, Germany, Austria and Italy until 4 January 2027 ([watson, 2026-12-24](https://www.watson.ch/schweiz/digital/464397215-solothurn-basel-genf-kantone-schraenken-onlinedienste-temporaer-ein)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain c80cf156a4ec483829dbef5fd9e43e07bc09268c: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… confirmed AI-agent attacks in Switzerland since November, as Keystone-SDA reported. [-Its director gave five confirmed cases on 2026-11-26;-]{+On 2026-12-24 it called+} the [-twelve of 2026-12-06, six on cantonal authorities (one successful), are reports, a different count. Over-]{+situation still tense, with current attacks largely run by AI agents, and advised companies and critical-infrastructure operators to take unneeded internet systems offline and restrict the rest over+} the [-holidays-]{+holidays.+} Geneva, [-Solothurn and-]{+Solothurn,+} both Basel [-cantons-]{+cantons, Zurich, Aargau, Uri and Appenzell Ausserrhoden+} are [-taking services offline or restricting access from abroad, as a precaution.-]{+limiting online services.+}
@@ -9 +9 @@ discovered_at: "2026-11-25T04:39:00Z"
updated_at: [-"2026-12-24T04:46:04Z"-]{+"2026-12-25T04:28:17Z"+}
@@ -101,0 +102,8 @@ sources:
  {+- url: "https://www.bacs.admin.ch/de/26-bedrohung-festtage-de"+}
{+    publisher: "BACS (NCSC.ch)"+}
{+    date: "2026-12-24"+}
{+    role: corroborating+}
{+  - url: "https://www.watson.ch/schweiz/digital/464397215-solothurn-basel-genf-kantone-schraenken-onlinedienste-temporaer-ein"+}
{+    publisher: "watson"+}
{+    date: "2026-12-24"+}
{+    role: corroborating+}
@@ -166 +174 @@ actions:
  - [-"Until 2027-01-04, take offline-]{+"Over+} the {+holidays, switch off+} internet-facing [-services-]{+systems+} that [-need-]{+are+} not [-run over-]{+needed, restrict+} the [-holidays and limit access from abroad (geo-blocking-]{+rest (VPN, remote desktop, web portals) by geo-blocking+} or [-an allow-list) on the rest, as Geneva, Solothurn-]{+IP filter, keep EDR+} and [-Basel-Landschaft are doing."-]{+WAF alerts reviewed with staff reachable, and patch critical internet-facing flaws within 24 hours."+}
@@ -228,0 +237,9 @@ updates:
  {+- at: "2026-12-25T04:28:17Z"+}
{+    run_id: 2026-12-25T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      BACS said on 24 December that AI-agent attacks remain a tense threat over the holidays, gave 149+}
{+      mandatory cyberattack reports from critical infrastructure in December and advised switching off+}
{+      unneeded internet systems and restricting the rest; watson reports further canton restrictions in+}
{+      Zurich, Aargau, Uri and Appenzell Ausserrhoden.+}
{+    fields: [actions, body, sources, summary]+}
@@ -242 +259 @@ Describing the tool class generally, BACS says such agents exploit, for example,
… MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). [-Check-]{+Over+} the {+holidays, switch off unneeded+} internet-facing [-estate for default and guessable passwords and for patch lag against that ceiling first.-]{+systems ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)).+}
@@ -276,0 +294,6 @@ Geneva and Solothurn followed the two Basel cantons on 2026-12-23. Geneva switch

{+## Update — 2026-12-25T04:28:17Z+}

{+BACS said on 24 December that the threat situation from AI-agent attacks … (138 words, whole in the current state above) … hours at the latest, and keeping the responsible staff reachable ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)).+}

{+Further cantons have restricted services: Zurich took its eBaugesucheZH building-permit platform out … (82 words, whole in the current state above) … Switzerland, Liechtenstein, Germany, Austria and Italy until 4 January 2027 ([watson, 2026-12-24](https://www.watson.ch/schweiz/digital/464397215-solothurn-basel-genf-kantone-schraenken-onlinedienste-temporaer-ein)).+}

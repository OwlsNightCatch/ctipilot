# review entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md against 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87 for 2026-12-24T0355Z-intel: current state and every change whole; collapsed: sources 15/20, evidence 10/12, updates 6/7, sections 6/7 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "BACS: AI-agent attacks on Swiss organisations, 29 confirmed since November by 2026-12-16, six of twelve earlier reports on cantonal authorities"
    5  headline: "BACS counts 29 confirmed AI-agent attacks in Switzerland since November; critical updates within 24 hours"
    6  summary: >
    7    Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of AI-agent-supported attacks on Swiss companies and critical-infrastructure operators, and on 2026-12-16 announced 29 confirmed such attacks since November, as Keystone-SDA reported. Its director gave five confirmed cases on 2026-11-26; the twelve of 2026-12-06, six on cantonal authorities (one successful), are reports, a different count. Over the holidays Geneva, Solothurn and both Basel cantons are taking services offline or restricting access from abroad, as a precaution.
    8  discovered_at: "2026-11-25T04:39:00Z"
    9  updated_at: "2026-12-24T04:46:04Z"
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
        … 15 sources record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 22-81
   82    - url: "https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/"
   83      publisher: "Kanton Solothurn"
   84      date: "2026-12-23"
   85      role: corroborating
   86    - url: "https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html"
   87      publisher: "RTS"
   88      date: "2026-12-23"
   89      role: corroborating
   90    - url: "https://www.watson.ch/schweiz/digital/811769104-kanton-solothurn-schraenkt-online-dienste-temporaer-ein"
   91      publisher: "watson"
   92      date: "2026-12-23"
   93      role: corroborating
   94    - url: "https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550"
   95      publisher: "NZZ"
   96      date: "2026-12-23"
   97      role: corroborating
   98    - url: "https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4"
   99      publisher: "Blick"
  100      date: "2026-12-23"
  101      role: corroborating
  102  closed_sources: []
  103  evidence:
  104    - quote: "There is no acute security incident. (translated from German)"
  105      original: "Es liegt kein akuter Sicherheitsvorfall vor."
  106      publisher: "Kanton Solothurn"
  107      source_url: "https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/"
  108    - quote: "An attack can therefore succeed before a security team has even been able to see the alerts. (translated from French)"
  109      original: "Une attaque peut donc aboutir avant même qu'une équipe de sécurité n'ait pu prendre connaissance des alertes."
  110      publisher: "Blick (quoting BACS)"
  111      source_url: "https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4"
        … 10 evidence record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 112-149
  150  verification: single-source-national-cert
  151  sourcing_note: "BACS is the disclosing authority: its counts come from its director's interview of 2026-11-26 (five cases, relayed by SRF and RTS with differing success counts), SRF's report of 2026-12-02 and Keystone-SDA's of 2026-12-06 (twelve reports) and 2026-12-16 (29 confirmed attacks, a count BACS's own page of that day does not give), which count different things. The report and the director's SRF interview of 2026-12-16 differ on who the actors are."
  152  confidence: high
  153  references:
  154    - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  155    - 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland
  156    - 2026-11-14/cyberstrikeai-aws-cloudtrail-intrusion-one-source-ip
  157    - 2026-11-20/usi-lugano-online-forms-vulnerability-exploited
  158  deep_dive: false
  159  deep_dive_category: null
  160  org_triage: null
  161  classification:
  162    reliability: A
  163    credibility: 2
  164  watchlist_hit: false
  165  actions:
  166    - "Until 2027-01-04, take offline the internet-facing services that need not run over the holidays and limit access from abroad (geo-blocking or an allow-list) on the rest, as Geneva, Solothurn and Basel-Landschaft are doing."
  167  updates:
  168  … 2026-11-28T04:41:50Z update: BACS director Florian Schütz told SRF on 2026-11-26 that BACS has five confirmed cases of attacks with AI agents, three on critical-infrastructure operators, and SRF reports compromises in four of the five, while RTS reads two successes among three critical-infrastructure attacks and BACS's own page says every case known on 2026-11-24. No framework, victim sector or entry point is named and the actor is unknown.
  178  … 2026-12-02T12:05:43Z update: SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions: six cantonal authorities (one attack successful), two financial firms (not successful), one IT service provider (successful) and one education institution (successful), none named by BACS. The count differs in kind from the earlier five confirmed cases, BACS has published no breakdown itself, and cantonal authorities are now the largest victim class in the counts relayed.
  188  … 2026-12-06T15:04:25Z update: A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve AI-agent attack reports, several successful: the ten institutions SRF listed on 2026-12-02 plus a successful attack in the postal sector inside a bug-bounty programme; the list accounts for eleven of the twelve and names no victim.
  197  … 2026-12-17T04:38:29Z update: BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI" on 2026-12-16: mandatory cyberattack reports from critical-infrastructure operators rose from about 40 a month to 82 in November and 101 in the first two weeks of December, BACS notified 17 Swiss companies, and the report lists behavioral signs of agent-run attacks; the report and the BACS director differ on who the actors are.
  207  … 2026-12-20T15:15:13Z update: Keystone-SDA reported on 2026-12-16 that BACS announced 29 confirmed AI-agent attacks in Switzerland since November, a count BACS's own page of that day does not carry.
  214  … 2026-12-23T04:29:13Z update: Basel-Stadt, citing BACS, and Basel-Landschaft restrict access from abroad to their online services over the holidays, and the University of Basel limits access without VPN until 2027-01-11.
  221    - at: "2026-12-24T04:46:04Z"
  222      run_id: 2026-12-24T0355Z-intel
  223      type: update
  224      summary: >
  225        Geneva and Solothurn joined Basel-Stadt and Basel-Landschaft on 2026-12-23 in cutting back
  226        internet-facing services over the holidays as a precaution against AI-agent attacks, and BACS warned
  227        that an attack can succeed before a security team has seen the alerts.
  228      fields: [actions, evidence, sources, summary, body]
  229  migrated_from: null
  230  ---
  231  
  232  BACS reported on 2026-11-24 its first reports of cyberattacks on organisations in Switzerland carried out with the support of an AI agent, against companies and critical-infrastructure operators in at least two sectors, and said that in every case known to it then the AI agent led to a successful compromise of the victim's IT systems ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). BACS says the attackers used so-called "Agentic Offensive Frameworks", agents that independently search for weaknesses, choose attack tools, evaluate the results and plan the next steps ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Its director told SRF on 2026-11-26 of five confirmed cases, three on critical-infrastructure operators, with four of the five compromised per SRF and two successes among three critical-infrastructure attacks per RTS (translated from German and French) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz); [RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)).
  233  
  234  A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme; BACS names no victim (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven of the twelve. These are reports, not the confirmed cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable, and BACS's own page carries no count as of 2026-12-06 ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). SRF on 2026-12-02 quoted the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  235  
  236  Describing the tool class generally, BACS says such agents exploit, for example, standard or easily guessed passwords and known vulnerabilities, often need only a fraction of a human's time and switch methods when they meet a defence; it adds that internet-reachable agents such as ARTEX or CyberStrikeAI have almost doubled since October 2026, with no baseline given, names them only as examples and does not say they were used in the Swiss cases ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)).
  237  
  238  **Exposure:** internet-reachable systems with default or guessable passwords or known, unpatched vulnerabilities, which BACS says such agents exploit; in the counts SRF relays, six of the ten institutions are cantonal authorities, and at the Università della Svizzera italiana the entry was a flaw in form-building software ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  239  
  240  **Detection:** BACS recommends detecting when identities, applications, workloads and infrastructure deviate from their established behaviour patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)); its report lists HTTP User-Agent strings whose web requests from unknown external IP addresses should raise an alert ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). At the Università della Svizzera italiana the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).
  241  
  242  **Defender takeaway:** BACS asks that critical security updates for internet-reachable systems be installed as soon as possible and at the latest 24 hours after release ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en); [SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), that access to exposed systems be limited by allow-list or geo-blocking, and that MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Check the internet-facing estate for default and guessable passwords and for patch lag against that ceiling first.
  243  
  244  ## Update — 2026-11-28T04:41:50Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 218 words, lines 244-247
  248  ## Update — 2026-12-02T12:05:43Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 217 words, lines 248-253
  254  ## Update — 2026-12-06T15:04:25Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 145 words, lines 254-257
  258  ## Update — 2026-12-17T04:38:29Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 358 words, lines 258-265
  266  ## Update — 2026-12-20T15:15:13Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 59 words, lines 266-269
  270  ## Update — 2026-12-23T04:29:13Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 90 words, lines 270-273
  274  ## Update — 2026-12-24T04:46:04Z
  275  
  276  Geneva and Solothurn followed the two Basel cantons on 2026-12-23. Geneva switches off certain web pages, applications and online procedures from 17:00 that day to 09:00 on 4 January (of its more than 200 online procedures it keeps those that must be available round the clock), geo-blocks what stays reachable and reinforces its maintenance and anti-attack teams day and night (translated from French) ([RTS, 2026-12-23](https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html)). Solothurn restricts selected digital services from 24 December to 4 January, eleven by watson's count, leaves the others reachable only from Switzerland, Liechtenstein, Germany, Austria, Italy, France, Spain and Portugal, reports no acute incident and may take more offline if new critical vulnerabilities appear ([Kanton Solothurn, 2026-12-23](https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/); [watson, 2026-12-23](https://www.watson.ch/schweiz/digital/811769104-kanton-solothurn-schraenkt-online-dienste-temporaer-ein)). Basel-Landschaft also takes exposed services it does not need over the holidays off the network until 4 January ([NZZ, 2026-12-23](https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550)). Jura has restricted access from abroad, and Valais is reinforcing security without giving details ([RTS, 2026-12-23](https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html)). BACS told Blick the situation is tense because AI agents act very fast, so an attack can succeed before a security team has seen the alerts (translated from French) ([Blick, 2026-12-23](https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4)). NZZ reports BACS's general advice to take internet-facing systems off the network preventively when flaws cannot be fixed within 24 hours ([NZZ, 2026-12-23](https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… that it had for the first time received reports of {+AI-agent-supported+} attacks on Swiss companies and critical-infrastructure [-operators carried out with an AI agent's support. On-]{+operators, and on+} 2026-12-16[-it-] announced 29 confirmed [-AI-agent-]{+such+} attacks since November, as Keystone-SDA reported. Its director gave five confirmed cases on 2026-11-26; the twelve[-cases-] of 2026-12-06, six[-of them-] on cantonal authorities (one successful), are reports, a different count. [-Basel-Stadt restricts foreign access to its online-]{+Over the holidays Geneva, Solothurn and both Basel cantons are taking+} services {+offline or restricting access+} from [-2026-12-22 over the holidays, following BACS,-]{+abroad,+} as [-Basel-Landschaft has since 2026-12-18.-]{+a precaution.+}
@@ -9 +9 @@ discovered_at: "2026-11-25T04:39:00Z"
updated_at: [-"2026-12-23T04:29:13Z"-]{+"2026-12-24T04:46:04Z"+}
@@ -81,0 +82,20 @@ sources:
  {+- url: "https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/"+}
{+    publisher: "Kanton Solothurn"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
{+  - url: "https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html"+}
{+    publisher: "RTS"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
{+  - url: "https://www.watson.ch/schweiz/digital/811769104-kanton-solothurn-schraenkt-online-dienste-temporaer-ein"+}
{+    publisher: "watson"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
{+  - url: "https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550"+}
{+    publisher: "NZZ"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
{+  - url: "https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4"+}
{+    publisher: "Blick"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
@@ -83,0 +104,8 @@ evidence:
  {+- quote: "There is no acute security incident. (translated from German)"+}
{+    original: "Es liegt kein akuter Sicherheitsvorfall vor."+}
{+    publisher: "Kanton Solothurn"+}
{+    source_url: "https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/"+}
{+  - quote: "An attack can therefore succeed before a security team has even been able to see the alerts. (translated from French)"+}
{+    original: "Une attaque peut donc aboutir avant même qu'une équipe de sécurité n'ait pu prendre connaissance des alertes."+}
{+    publisher: "Blick (quoting BACS)"+}
{+    source_url: "https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4"+}
@@ -138 +166 @@ actions:
  - [-"Before 2026-12-24,-]{+"Until 2027-01-04, take offline the internet-facing services that need not run over the holidays and+} limit access from abroad (geo-blocking or an allow-list) on[-internet-facing administration services that need no users there during-] the [-holidays,-]{+rest,+} as [-BACS recommends-]{+Geneva, Solothurn+} and [-the two Basel cantons-]{+Basel-Landschaft+} are doing."
@@ -192,0 +221,8 @@ updates:
  {+- at: "2026-12-24T04:46:04Z"+}
{+    run_id: 2026-12-24T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Geneva and Solothurn joined Basel-Stadt and Basel-Landschaft on 2026-12-23 in cutting back+}
{+      internet-facing services over the holidays as a precaution against AI-agent attacks, and BACS warned+}
{+      that an attack can succeed before a security team has seen the alerts.+}
{+    fields: [actions, evidence, sources, summary, body]+}
@@ -236,0 +273,4 @@ Basel-Stadt restricts access from abroad to its public online services and IT sy

{+## Update — 2026-12-24T04:46:04Z+}

{+Geneva and Solothurn followed the two Basel cantons on 2026-12-23. Geneva switches … (204 words, whole in the current state above) … network preventively when flaws cannot be fixed within 24 hours ([NZZ, 2026-12-23](https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550)).+}

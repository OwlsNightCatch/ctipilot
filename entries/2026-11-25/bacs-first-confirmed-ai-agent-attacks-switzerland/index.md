---
schema: 1
kind: threat
title: "BACS: AI-agent attacks on Swiss organisations, 29 confirmed since November by 2026-12-16, six of twelve earlier reports on cantonal authorities"
headline: "BACS counts 29 confirmed AI-agent attacks in Switzerland since November; critical updates within 24 hours"
summary: >
  Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of AI-agent-supported attacks on Swiss companies and critical-infrastructure operators, and on 2026-12-16 announced 29 confirmed AI-agent attacks in Switzerland since November, as Keystone-SDA reported. On 2026-12-24 it called the situation still tense, with current attacks largely run by AI agents, and advised companies and critical-infrastructure operators to take unneeded internet systems offline and restrict the rest over the holidays. Geneva, Solothurn, both Basel cantons, Zurich, Aargau, Uri and Appenzell Ausserrhoden are limiting online services.
discovered_at: "2026-11-25T04:39:00Z"
updated_at: "2026-12-25T04:28:17Z"
event_date: "2026-11-24"
run_id: 2026-11-25T0356Z-intel
priority: high
immediate_action: null
tags: [ai-abuse]
regions: [switzerland]
sectors: [public-sector, finance, education, technology]
entities: []
techniques: [T1595.002, T1190, T1078.001, T1110.001]
affected_products: []
cves: []
sources:
  - url: "https://www.bacs.admin.ch/de/26-ki-agenten-1-de"
    publisher: "BACS (NCSC.ch)"
    date: "2026-11-24"
    role: primary
  - url: "https://www.bacs.admin.ch/en/26-ki-agenten-1-en"
    publisher: "BACS (NCSC.ch)"
    date: "2026-11-24"
    role: corroborating
  - url: "https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz"
    publisher: "SRF"
    date: "2026-11-26"
    role: corroborating
  - url: "https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html"
    publisher: "RTS"
    date: "2026-11-26"
    role: corroborating
  - url: "https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme"
    publisher: "SRF"
    date: "2026-12-02"
    role: corroborating
  - url: "https://www.netzwoche.ch/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an"
    publisher: "Netzwoche"
    date: "2026-12-02"
    role: corroborating
  - url: "https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625"
    publisher: "blue News (Keystone-SDA wire)"
    date: "2026-12-06"
    role: corroborating
  - url: "https://www.bluewin.ch/de/news/cyberangriffe-mit-ki-agenten-werden-zum-neuen-standard-li.3713623"
    publisher: "blue News (Keystone-SDA wire)"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.lfm.ch/actualite/suisse/cyberattaques-impliquant-lia-12-signalements-recus-jusquici/"
    publisher: "LFM (Keystone-ATS wire)"
    date: "2026-12-06"
    role: corroborating
  - url: "https://www.bacs.admin.ch/de/26-ki-agenten-2-de"
    publisher: "BACS (NCSC.ch)"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf"
    publisher: "BACS (NCSC.ch), report Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.srf.ch/news/wirtschaft/hacker-angriffe-cyber-chef-des-bundes-warnt-vor-automatisierten-ki-attacken"
    publisher: "SRF"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein"
    publisher: "Kanton Basel-Stadt"
    date: "2026-12-22"
    role: primary
  - url: "https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein"
    publisher: "OnlineReports"
    date: "2026-12-22"
    role: corroborating
  - url: "https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974"
    publisher: "SWI swissinfo.ch (Keystone-SDA)"
    date: "2026-12-22"
    role: corroborating
  - url: "https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/"
    publisher: "Kanton Solothurn"
    date: "2026-12-23"
    role: corroborating
  - url: "https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html"
    publisher: "RTS"
    date: "2026-12-23"
    role: corroborating
  - url: "https://www.watson.ch/schweiz/digital/811769104-kanton-solothurn-schraenkt-online-dienste-temporaer-ein"
    publisher: "watson"
    date: "2026-12-23"
    role: corroborating
  - url: "https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550"
    publisher: "NZZ"
    date: "2026-12-23"
    role: corroborating
  - url: "https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4"
    publisher: "Blick"
    date: "2026-12-23"
    role: corroborating
  - url: "https://www.bacs.admin.ch/de/26-bedrohung-festtage-de"
    publisher: "BACS (NCSC.ch)"
    date: "2026-12-24"
    role: corroborating
  - url: "https://www.watson.ch/schweiz/digital/464397215-solothurn-basel-genf-kantone-schraenken-onlinedienste-temporaer-ein"
    publisher: "watson"
    date: "2026-12-24"
    role: corroborating
closed_sources: []
evidence:
  - quote: "There is no acute security incident. (translated from German)"
    original: "Es liegt kein akuter Sicherheitsvorfall vor."
    publisher: "Kanton Solothurn"
    source_url: "https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/"
  - quote: "An attack can therefore succeed before a security team has even been able to see the alerts. (translated from French)"
    original: "Une attaque peut donc aboutir avant même qu'une équipe de sécurité n'ait pu prendre connaissance des alertes."
    publisher: "Blick (quoting BACS)"
    source_url: "https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4"
  - quote: "In November there were 82 reports, and in December there are already 101 such reports in the first two weeks."
    original: "Im November waren es 82 Meldungen, und im Dezember sind es bereits in den ersten zwei Wochen 101 solcher Meldungen."
    publisher: "BACS (NCSC.ch)"
    source_url: "https://www.bacs.admin.ch/de/26-ki-agenten-2-de"
  - quote: "So far BACS has no indications of the motivation or type of the threat actors involved."
    original: "Dem BACS liegen bislang keine Hinweise auf die Motivation oder den Typ der involvierten Bedrohungsakteure vor."
    publisher: "BACS (NCSC.ch), report"
    source_url: "https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf"
  - quote: "In all cyberattacks known to the NCSC, the use of AI agents led to the successful compromise of the victim’s IT systems."
    publisher: "BACS (NCSC.ch)"
    source_url: "https://www.bacs.admin.ch/en/26-ki-agenten-1-en"
  - quote: "Critical security updates for systems accessible via the internet should be installed as soon as possible, but no later than 24 hours after release."
    publisher: "BACS (NCSC.ch)"
    source_url: "https://www.bacs.admin.ch/en/26-ki-agenten-1-en"
  - quote: "We currently have five confirmed cases of attacks with AI agents."
    original: "Wir haben aktuell fünf bestätigte Fälle von Angriffen mit KI-Agenten."
    publisher: "SRF (quoting the BACS director)"
    source_url: "https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz"
  - quote: "In four of five cases, systems had been successfully hacked."
    original: "In vier von fünf Fällen seien Systeme erfolgreich gehackt worden."
    publisher: "SRF"
    source_url: "https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz"
  - quote: "confirms in conversation with SRF reports of AI cyberattacks on ten institutions in total"
    original: "bestätigt im Gespräch mit SRF Meldungen von KI-Cyberattacken auf insgesamt zehn Institutionen"
    publisher: "SRF (relaying BACS)"
    source_url: "https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme"
  - quote: "six cantonal authorities (one of those attacks successful)"
    original: "sechs kantonale Behörden (davon sei ein Angriff erfolgreich gewesen)"
    publisher: "SRF (relaying BACS)"
    source_url: "https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme"
  - quote: "Twelve reports of cyberattacks with AI agents on critical infrastructure have now been received by the Federal Office for Cyber Security."
    original: "Beim Bundesamt für Cybersicherheit sind mittlerweile zwölf Meldungen zu Cyberangriffen mit KI-Agenten auf kritische Infrastrukturen eingegangen."
    publisher: "blue News (Keystone-SDA wire)"
    source_url: "https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625"
  - quote: "The measure is precautionary and follows recommendations of the Federal Office for Cybersecurity (translated from German)"
    original: "Sie erfolgt vorsorglich und stützt sich auf Empfehlungen des Bundesamts für Cybersicherheit (BACS)."
    publisher: "Kanton Basel-Stadt"
    source_url: "https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein"
verification: single-source-national-cert
sourcing_note: "BACS is the disclosing authority: its counts come from its director's interview of 2026-11-26 (five cases, relayed by SRF and RTS with differing success counts), SRF's report of 2026-12-02 and Keystone-SDA's of 2026-12-06 (twelve reports) and 2026-12-16 (29 confirmed attacks, a count BACS's own page of that day does not give), which count different things. The report and the director's SRF interview of 2026-12-16 differ on who the actors are."
confidence: high
references:
  - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  - 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland
  - 2026-11-14/cyberstrikeai-aws-cloudtrail-intrusion-one-source-ip
  - 2026-11-20/usi-lugano-online-forms-vulnerability-exploited
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Over the holidays, switch off internet-facing systems that are not needed, restrict the rest (VPN, remote desktop, web portals) by geo-blocking or IP filter, keep EDR and WAF alerts reviewed with staff reachable, and patch critical internet-facing flaws within 24 hours."
updates:
  - at: "2026-11-28T04:41:50Z"
    run_id: 2026-11-28T0355Z-intel
    type: update
    summary: >
      BACS director Florian Schütz told SRF on 2026-11-26 that BACS has five confirmed cases of attacks
      with AI agents, three on critical-infrastructure operators, and SRF reports compromises in four of
      the five, while RTS reads two successes among three critical-infrastructure attacks and BACS's own
      page says every case known on 2026-11-24. No framework, victim sector or entry point is named and
      the actor is unknown.
    fields: [body, evidence, headline, sources, sourcing_note, summary, title]
  - at: "2026-12-02T12:05:43Z"
    run_id: 2026-12-02T1135Z-intel
    type: update
    summary: >
      SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions:
      six cantonal authorities (one attack successful), two financial firms (not successful), one IT
      service provider (successful) and one education institution (successful), none named by BACS. The
      count differs in kind from the earlier five confirmed cases, BACS has published no breakdown itself,
      and cantonal authorities are now the largest victim class in the counts relayed.
    fields: [body, evidence, headline, references, sectors, sources, sourcing_note, summary, title]
  - at: "2026-12-06T15:04:25Z"
    run_id: 2026-12-06T1406Z-audit
    type: update
    summary: >
      A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve AI-agent attack
      reports, several successful: the ten institutions SRF listed on 2026-12-02 plus a successful attack
      in the postal sector inside a bug-bounty programme; the list accounts for eleven of the twelve and
      names no victim.
    fields: [body, evidence, headline, sources, summary, title, sourcing_note]
  - at: "2026-12-17T04:38:29Z"
    run_id: 2026-12-17T0355Z-intel
    type: update
    summary: >
      BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI"
      on 2026-12-16: mandatory cyberattack reports from critical-infrastructure operators rose from about
      40 a month to 82 in November and 101 in the first two weeks of December, BACS notified 17 Swiss
      companies, and the report lists behavioral signs of agent-run attacks; the report and the BACS
      director differ on who the actors are.
    fields: [body, evidence, sources, sourcing_note, summary]
  - at: "2026-12-20T15:15:13Z"
    run_id: 2026-12-20T1406Z-audit
    type: update
    summary: >
      Keystone-SDA reported on 2026-12-16 that BACS announced 29 confirmed AI-agent attacks in Switzerland
      since November, a count BACS's own page of that day does not carry.
    fields: [headline, sources, sourcing_note, summary, title, body]
  - at: "2026-12-23T04:29:13Z"
    run_id: 2026-12-23T0355Z-intel
    type: update
    summary: >
      Basel-Stadt, citing BACS, and Basel-Landschaft restrict access from abroad to their online services
      over the holidays, and the University of Basel limits access without VPN until 2027-01-11.
    fields: [actions, evidence, sources, summary]
  - at: "2026-12-24T04:46:04Z"
    run_id: 2026-12-24T0355Z-intel
    type: update
    summary: >
      Geneva and Solothurn joined Basel-Stadt and Basel-Landschaft on 2026-12-23 in cutting back
      internet-facing services over the holidays as a precaution against cyberattacks, and BACS warned
      that an attack can succeed before a security team has seen the alerts.
    fields: [actions, evidence, sources, summary, body]
  - at: "2026-12-25T04:28:17Z"
    run_id: 2026-12-25T0355Z-intel
    type: update
    summary: >
      BACS said on 24 December that AI-agent attacks remain a tense threat over the holidays, gave 149
      mandatory cyberattack reports from critical infrastructure in December and advised switching off
      unneeded internet systems and restricting the rest; watson reports further canton restrictions in
      Zurich, Aargau, Uri and Appenzell Ausserrhoden.
    fields: [actions, body, sources, summary]
migrated_from: null
---

BACS reported on 2026-11-24 its first reports of cyberattacks on organisations in Switzerland carried out with the support of an AI agent, against companies and critical-infrastructure operators in at least two sectors, and said that in every case known to it then the AI agent led to a successful compromise of the victim's IT systems ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). BACS says the attackers used so-called "Agentic Offensive Frameworks", agents that independently search for weaknesses, choose attack tools, evaluate the results and plan the next steps ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Its director told SRF on 2026-11-26 of five confirmed cases, three on critical-infrastructure operators, with four of the five compromised per SRF and two successes among three critical-infrastructure attacks per RTS (translated from German and French) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz); [RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)).

A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme; BACS names no victim (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven of the twelve. These are reports, not the confirmed cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable, and BACS's own page carries no count as of 2026-12-06 ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). SRF on 2026-12-02 quoted the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).

Describing the tool class generally, BACS says such agents exploit, for example, standard or easily guessed passwords and known vulnerabilities, often need only a fraction of a human's time and switch methods when they meet a defence; it adds that internet-reachable agents such as ARTEX or CyberStrikeAI have almost doubled since October 2026, with no baseline given, names them only as examples and does not say they were used in the Swiss cases ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)).

**Exposure:** internet-reachable systems with default or guessable passwords or known, unpatched vulnerabilities, which BACS says such agents exploit; in the counts SRF relays, six of the ten institutions are cantonal authorities, and at the Università della Svizzera italiana the entry was a flaw in form-building software ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).

**Detection:** BACS recommends detecting when identities, applications, workloads and infrastructure deviate from their established behaviour patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)); its report lists HTTP User-Agent strings whose web requests from unknown external IP addresses should raise an alert ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). At the Università della Svizzera italiana the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).

**Defender takeaway:** BACS asks that critical security updates for internet-reachable systems be installed as soon as possible and at the latest 24 hours after release ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en); [SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), that access to exposed systems be limited by allow-list or geo-blocking, and that MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Over the holidays, switch off unneeded internet-facing systems ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)).

## Update — 2026-11-28T04:41:50Z

BACS director Florian Schütz told SRF on 2026-11-26 that BACS currently has five confirmed cases of attacks with AI agents, all reported in recent days (translated from German) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)). SRF reports that three victims are operators of critical infrastructure and that SMEs that reported voluntarily were also hacked with the help of AI agents, that systems were successfully hacked in four of the five cases (indirect speech, with no named speaker for that sentence), that there had been no larger outages, that it is still unclear who is behind the attacks and that BACS will not name the victims, who have the right to communicate themselves, in Schütz's words ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)). RTS, relaying the interview, reads three attacks on critical infrastructure of which two succeeded, without saying whether that count covers all five cases (translated from French) ([RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)), while BACS's own page of 2026-11-24, unchanged on 2026-11-28, still says that every case known to it ended in a compromise ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). The three readings differ, so no single success ratio is a BACS finding. Neither SRF nor RTS says which sectors the three critical-infrastructure victims belong to, and neither outlet names a framework or a public administration. SRF also reports that BACS recommends installing critical updates at the latest 24 hours after their release ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)).

## Update — 2026-12-02T12:05:43Z

SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions in total: six cantonal authorities (one attack successful), two financial firms (not successful), one IT service provider (successful) and one education institution (successful), and that BACS does not name the victims (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)). Netzwoche, relaying SRF, counts the ten institutions in four sectors and three successful attacks ([Netzwoche, 2026-12-02](https://www.netzwoche.ch/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an)).

BACS has not republished a breakdown: its page of 2026-11-24, unchanged when re-read on 2026-12-02, carries no count and still says every case known to it ended in a compromise ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)), and SRF now writes of reports where it wrote of confirmed cases on 2026-11-26, so the ten and the earlier five are not one count. SRF adds the account of the Università della Svizzera italiana in Lugano, which disclosed its own incident: its chief operating officer says an automated agent found a flaw in the software the university normally uses to build forms and that the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)). BACS names no victim, so linking that case to the ten is SRF's presentation. Cantonal authorities are the largest victim class in the counts as relayed.

## Update — 2026-12-06T15:04:25Z

A BACS spokesperson told Keystone-SDA on 2026-12-06, after the NZZ am Sonntag first reported it, that BACS now holds twelve reports of cyberattacks with AI agents on critical infrastructure and that several of them succeeded (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). The breakdown repeats the ten institutions SRF listed earlier, six cantonal authorities (one attack successful), an IT service provider and an education institution (both successful) and two financial firms (both failed), and adds a successful attack in the postal sector made inside a bug-bounty programme, one in which an organisation pays security researchers to report flaws (translated from German and French) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625); [Keystone-ATS, 2026-12-06](https://www.lfm.ch/actualite/suisse/cyberattaques-impliquant-lia-12-signalements-recus-jusquici/)). That list accounts for eleven of the twelve reports. BACS again names no affected authority or company, saying it treats reports confidentially, and repeats that the number of freely reachable AI agents has almost doubled since October 2026 ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)).

## Update — 2026-12-17T04:38:29Z

BACS published a press release and the report "Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI" on 2026-12-16 ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de); [BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). Mandatory reports of cyberattacks from critical-infrastructure operators, about 40 a month before November, came to 82 in November and 101 in the first two weeks of December alone ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)); these count cyberattacks in general, and the page does not say how many involved AI agents. BACS says the confirmed Swiss AI-agent attacks trace mostly to open-source agentic offensive frameworks, that it holds confirmed cases in public administration, education, IT service providers, logistics, energy, finance and insurance, telecommunications and transport, and that it assumes a high dark figure ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)). Its own analyses found indications of more than 1,000 incidents run by AI agents, some with data theft, and BACS identified 17 affected Swiss companies and notified them proactively ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)). The known attacks caused no outages except where systems were taken offline as a precaution, though data flowed out in some cases ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)).

The report describes what to look for: a characteristic alternation between short pauses and sudden bursts of automated requests, several commands chained with separators in one command line, and, in compromised cloud environments, scanning of neighbouring address ranges and mass queries of secrets such as cloud log services and key vaults ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). It says the affected organisations are mainly large companies, authorities and their IT service providers, and where a patch cannot go in at once it advises restricting access to the system, for example by geoblocking; it also advises blocking outbound connections by default ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)). BACS repeats that critical flaws on internet-reachable systems are to be closed at once and within 24 hours at the latest, and asks that every internet-reachable system be protected with multi-factor authentication such as passkeys ([BACS, 2026-12-16](https://www.bacs.admin.ch/de/26-ki-agenten-2-de)).

The report states BACS has no indication of the motivation or type of the actors involved ([BACS report, 2026-12-16](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf)), while BACS director Florian Schütz told SRF that the actors are gangs such as the group Akira and that the successful attacks on critical infrastructure were classic ransomware attacks, extortion attempts among them ([SRF, 2026-12-16](https://www.srf.ch/news/wirtschaft/hacker-angriffe-cyber-chef-des-bundes-warnt-vor-automatisierten-ki-attacken)).

## Update — 2026-12-20T15:15:13Z

Keystone-SDA reported on 2026-12-16 that BACS had registered 29 confirmed cyberattacks with AI agents in Switzerland since November, as the office announced that day (translated from German) ([blue News (Keystone-SDA), 2026-12-16](https://www.bluewin.ch/de/news/cyberangriffe-mit-ki-agenten-werden-zum-neuen-standard-li.3713623)). BACS's own page of 2026-12-16 gives no such count. The figure counts confirmed attacks, while the twelve of 2026-12-06 were reports, so the two numbers measure different things.

## Update — 2026-12-23T04:29:13Z

Basel-Stadt restricts access from abroad to its public online services and IT systems from 2026-12-22, expected until 2027-01-04, as a precaution that follows BACS recommendations; over the holidays it expects AI-agent attacks to intensify, and services stay reachable from Switzerland ([Kanton Basel-Stadt, 2026-12-22](https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein)). Basel-Landschaft introduced the same geo-blocking on 2026-12-18 and offers only the digital services essential to keep state services running over the holidays ([OnlineReports, 2026-12-22](https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein)). The University of Basel leaves only its website, IT site and selected services reachable without VPN from 2026-12-23 to 2027-01-11 ([SWI swissinfo.ch, 2026-12-22](https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974)).

## Update — 2026-12-24T04:46:04Z

Geneva and Solothurn followed the two Basel cantons on 2026-12-23. Geneva switches off certain web pages, applications and online procedures from 17:00 that day to 09:00 on 4 January (of its more than 200 online procedures it keeps those that must be available round the clock), geo-blocks what stays reachable and reinforces its maintenance and anti-attack teams day and night (translated from French) ([RTS, 2026-12-23](https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html)). Solothurn restricts selected digital services from 24 December to 4 January, eleven by watson's count, leaves the others reachable only from Switzerland, Liechtenstein, Germany, Austria, Italy, France, Spain and Portugal, reports no acute incident and may take more offline if new critical vulnerabilities appear ([Kanton Solothurn, 2026-12-23](https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/); [watson, 2026-12-23](https://www.watson.ch/schweiz/digital/811769104-kanton-solothurn-schraenkt-online-dienste-temporaer-ein)). Basel-Landschaft also takes exposed services it does not need over the holidays off the network until 4 January ([NZZ, 2026-12-23](https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550)). Jura has restricted access from abroad, and Valais is reinforcing security without giving details ([RTS, 2026-12-23](https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html)). BACS told Blick the situation is tense because AI agents act very fast, so an attack can succeed before a security team has seen the alerts (translated from French) ([Blick, 2026-12-23](https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4)). NZZ reports BACS's general advice to take internet-facing systems off the network preventively when flaws cannot be fixed within 24 hours ([NZZ, 2026-12-23](https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550)).

## Update — 2026-12-25T04:28:17Z

BACS said on 24 December that the threat situation from AI-agent attacks on Swiss companies and critical-infrastructure operators remains tense, that current attacks are largely carried out with AI agents and that it does not expect calm over the holidays ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)). The reports it received in December under the statutory duty to report cyberattacks on critical infrastructure stand at a peak of 149; they cover reported attacks generally, not only AI-agent cases ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)). For the holidays it recommends disconnecting or shutting down internet-facing systems that are not strictly needed, restricting those that are, including VPN, remote-desktop and web portals, by geo-blocking or IP-address filtering, having EDR/XDR and web application firewall alerts reviewed promptly, installing patches for critical internet-facing flaws at once and within 24 hours at the latest, and keeping the responsible staff reachable ([BACS, 2026-12-24](https://www.bacs.admin.ch/de/26-bedrohung-festtage-de)).

Further cantons have restricted services: Zurich took its eBaugesucheZH building-permit platform out of operation on 23 December as a precaution, until and including 29 December; Aargau makes certain public online services reachable only from Switzerland, the DACH region, neighbouring countries or Europe and has temporarily taken individual ones off the internet, Uri runs geo-blocking on its online services, and in Appenzell Ausserrhoden the social-insurance online services are reachable only from Switzerland, Liechtenstein, Germany, Austria and Italy until 4 January 2027 ([watson, 2026-12-24](https://www.watson.ch/schweiz/digital/464397215-solothurn-basel-genf-kantone-schraenken-onlinedienste-temporaer-ein)).

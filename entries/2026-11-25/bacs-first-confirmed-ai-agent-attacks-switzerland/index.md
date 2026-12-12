---
schema: 1
kind: threat
title: "BACS: AI-agent attacks on Swiss organisations, twelve reports by 2026-12-06, six of them on cantonal authorities, several successful"
headline: "BACS counts twelve AI-agent attack reports, six on cantonal authorities; critical updates within 24 hours"
summary: >
  Switzerland's Federal Office for Cyber Security (BACS) said on 2026-11-24 that it had for the first time received reports of attacks on Swiss companies and critical-infrastructure operators carried out with the support of an AI agent, and on 2026-12-06 a BACS spokesperson told Keystone-SDA it now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme, none named by BACS. Earlier, its director told SRF of five confirmed cases and SRF reported four of the five compromised, while BACS's own page says every known case succeeded, so the counts differ in kind and BACS has published no breakdown itself. BACS says internet-reachable agents such as ARTEX and CyberStrikeAI have almost doubled since October 2026 and recommends critical updates on internet-reachable systems within 24 hours.
discovered_at: "2026-11-25T04:39:00Z"
updated_at: "2026-12-06T15:04:25Z"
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
  - url: "https://www.lfm.ch/actualite/suisse/cyberattaques-impliquant-lia-12-signalements-recus-jusquici/"
    publisher: "LFM (Keystone-ATS wire)"
    date: "2026-12-06"
    role: corroborating
closed_sources: []
evidence:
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
verification: single-source-national-cert
sourcing_note: >-
  BACS is the disclosing authority, and its counts come from its director's interview of 2026-11-26
  (five cases, relayed by SRF and RTS with differing success counts), SRF's ten-institution report
  of 2026-12-02 and a BACS spokesperson's statement to Keystone-SDA of 2026-12-06 (twelve reports,
  eleven of them itemised), which count different things. BACS's own page of 2026-11-24 gives no
  case count and names no sector, victim or entry point.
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
actions: []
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
migrated_from: null
---

BACS reported on 2026-11-24 its first reports of cyberattacks on organisations in Switzerland carried out with the support of an AI agent, against companies and critical-infrastructure operators in at least two sectors, and said that in every case known to it then the AI agent led to a successful compromise of the victim's IT systems ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). BACS says the attackers used so-called "Agentic Offensive Frameworks", agents that independently search for weaknesses, choose attack tools, evaluate the results and plan the next steps ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Its director told SRF on 2026-11-26 of five confirmed cases, three on critical-infrastructure operators, with four of the five compromised per SRF and two successes among three critical-infrastructure attacks per RTS (translated from German and French) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz); [RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)).

A BACS spokesperson told Keystone-SDA on 2026-12-06 that BACS now holds twelve reports, several successful: six on cantonal authorities (one successful), one each on an IT service provider and an education institution (both successful), two on financial firms (both failed) and a successful attack in the postal sector inside a bug-bounty programme; BACS names no victim (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). That list accounts for eleven of the twelve. These are reports, not the confirmed cases the director counted ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), so the counts are not comparable, and BACS's own page carries no count as of 2026-12-06 ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). SRF on 2026-12-02 quoted the Università della Svizzera italiana in Lugano, which disclosed its own incident: an automated agent found a flaw in its form-building software, and the system logs showed simultaneous, very fast access to all files, while the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).

Describing the tool class generally, BACS says such agents exploit, for example, standard or easily guessed passwords and known vulnerabilities, often need only a fraction of a human's time and switch methods when they meet a defence; it adds that internet-reachable agents such as ARTEX or CyberStrikeAI have almost doubled since October 2026, with no baseline given, names them only as examples and does not say they were used in the Swiss cases ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)).

**Exposure:** internet-reachable systems with default or guessable passwords or known, unpatched vulnerabilities, which BACS says such agents exploit; in the counts SRF relays, six of the ten institutions are cantonal authorities, and at the Università della Svizzera italiana the entry was a flaw in form-building software ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).

**Detection:** BACS recommends detecting when identities, applications, workloads and infrastructure deviate from their established behaviour patterns ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)), and shares technical indicators with critical-infrastructure operators without publishing any. At the Università della Svizzera italiana the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)).

**Defender takeaway:** BACS asks that critical security updates for internet-reachable systems be installed as soon as possible and at the latest 24 hours after release ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en); [SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)), that access to exposed systems be limited by allow-list or geo-blocking, and that MFA or passkeys cover every internet-reachable internal resource ([BACS, 2026-11-24](https://www.bacs.admin.ch/de/26-ki-agenten-1-de)). Check the internet-facing estate for default and guessable passwords and for patch lag against that ceiling first.

## Update — 2026-11-28T04:41:50Z

BACS director Florian Schütz told SRF on 2026-11-26 that BACS currently has five confirmed cases of attacks with AI agents, all reported in recent days (translated from German) ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)). SRF reports that three victims are operators of critical infrastructure and that SMEs that reported voluntarily were also hacked with the help of AI agents, that systems were successfully hacked in four of the five cases (indirect speech, with no named speaker for that sentence), that there had been no larger outages, that it is still unclear who is behind the attacks and that BACS will not name the victims, who have the right to communicate themselves, in Schütz's words ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)). RTS, relaying the interview, reads three attacks on critical infrastructure of which two succeeded, without saying whether that count covers all five cases (translated from French) ([RTS, 2026-11-26](https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html)), while BACS's own page of 2026-11-24, unchanged on 2026-11-28, still says that every case known to it ended in a compromise ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)). The three readings differ, so no single success ratio is a BACS finding. Neither SRF nor RTS says which sectors the three critical-infrastructure victims belong to, and neither outlet names a framework or a public administration. SRF also reports that BACS recommends installing critical updates at the latest 24 hours after their release ([SRF, 2026-11-26](https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz)).

## Update — 2026-12-02T12:05:43Z

SRF reported on 2026-12-02 that BACS confirmed to it reports of AI cyberattacks on ten institutions in total: six cantonal authorities (one attack successful), two financial firms (not successful), one IT service provider (successful) and one education institution (successful), and that BACS does not name the victims (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)). Netzwoche, relaying SRF, counts the ten institutions in four sectors and three successful attacks ([Netzwoche, 2026-12-02](https://www.netzwoche.ch/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an)).

BACS has not republished a breakdown: its page of 2026-11-24, unchanged when re-read on 2026-12-02, carries no count and still says every case known to it ended in a compromise ([BACS, 2026-11-24](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)), and SRF now writes of reports where it wrote of confirmed cases on 2026-11-26, so the ten and the earlier five are not one count. SRF adds the account of the Università della Svizzera italiana in Lugano, which disclosed its own incident: its chief operating officer says an automated agent found a flaw in the software the university normally uses to build forms and that the system logs showed simultaneous, very fast access to all files, and the attacker also left clear traces by altering forms (translated from German) ([SRF, 2026-12-02](https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme)). BACS names no victim, so linking that case to the ten is SRF's presentation. Cantonal authorities are the largest victim class in the counts as relayed.

## Update — 2026-12-06T15:04:25Z

A BACS spokesperson told Keystone-SDA on 2026-12-06, after the NZZ am Sonntag first reported it, that BACS now holds twelve reports of cyberattacks with AI agents on critical infrastructure and that several of them succeeded (translated from German) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)). The breakdown repeats the ten institutions SRF listed earlier, six cantonal authorities (one attack successful), an IT service provider and an education institution (both successful) and two financial firms (both failed), and adds a successful attack in the postal sector made inside a bug-bounty programme, one in which an organisation pays security researchers to report flaws (translated from German and French) ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625); [Keystone-ATS, 2026-12-06](https://www.lfm.ch/actualite/suisse/cyberattaques-impliquant-lia-12-signalements-recus-jusquici/)). That list accounts for eleven of the twelve reports. BACS again names no affected authority or company, saying it treats reports confidentially, and repeats that the number of freely reachable AI agents has almost doubled since October 2026 ([Keystone-SDA, 2026-12-06](https://www.bluewin.ch/de/news/bund-registriert-zwoelf-meldungen-zu-angriffen-mit-ki-agenten-li.3700625)).

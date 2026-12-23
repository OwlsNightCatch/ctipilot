---
schema: 1
kind: incident
title: "Czech Interior Ministry shuts down its network after a cyberattack: register-backed citizen services, eID portals and a fire-service app offline on 2026-12-11"
headline: "Czech Interior Ministry attack came through a trade union's internet-connected application, deputy minister says"
summary: >
  The Czech Ministry of the Interior shut down its whole network after a cyberattack, taking population-register, ID-card, travel-document and driving-licence services, the Citizen Portal, the Public Administration Portal and the eDoklady app offline on 2026-12-11. Register services were being restored by 2026-12-12. A deputy minister said on 2026-12-14 that the attack came through an internet-connected application of a trade union outside the ministry; the reports say an account was used but not how it was obtained, and the minister said rebuilding the internal network may take weeks.
discovered_at: "2026-12-12T04:27:10Z"
updated_at: "2026-12-23T04:29:13Z"
event_date: "2026-12-10"
run_id: 2026-12-12T0356Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities]
regions: [europe]
sectors: [public-sector]
entities: [incident:czech-interior-ministry-cyberattack-2026-12]
techniques: [T1190, T1078, T1199]
affected_products: []
cves: []
sources:
  - url: "https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/"
    publisher: "Lupa.cz (reporting the ministry's press conference)"
    date: "2026-12-12"
    role: primary
  - url: "https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/"
    publisher: "BleepingComputer"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.pozary.cz/clanek/311275-kyberneticky-utok-na-ministerstvo-vnitra-zasahl-i-hasice-mimo-provoz-je-aplikace-rescuenavigator/"
    publisher: "POŽÁRY.cz"
    date: "2026-12-11"
    role: corroborating
  - url: "https://denikn.cz/2287574/utocnici-statni-spravu-ochromili-zrejme-pomoci-predem-zname-chyby-v-systemech-microsoft/"
    publisher: "Deník N"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479"
    publisher: "Novinky.cz"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/"
    publisher: "Lupa.cz"
    date: "2026-12-11"
    role: corroborating
  - url: "https://sukl.gov.cz/dulezite-informace/podezreni-na-kyberneticky-utok-na-system-erecept/"
    publisher: "State Institute for Drug Control (SÚKL)"
    date: "2026-12-12"
    role: corroborating
  - url: "https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/"
    publisher: "Deník.cz (ČTK wire)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek"
    publisher: "forum24.cz (the same ČTK wire)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/"
    publisher: "Lupa.cz (deputy minister's press conference)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.lupa.cz/aktuality/vlada-odvolala-sefa-nukibu-lukase-kintra/"
    publisher: "Lupa.cz"
    date: "2026-12-21"
    role: corroborating
  - url: "https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793"
    publisher: "Ceske noviny (CTK)"
    date: "2026-12-22"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The ministry had only three months of logs at the time (translated from Czech)"
    original: "Logy mělo ministerstvo v té době pouze za tři měsíce."
    publisher: "Lupa.cz (deputy minister Klučka)"
    source_url: "https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/"
verification: multi-source
sourcing_note: "The shutdown and recovery rest on the ministry's own press-conference statements as the Czech trade press reports them and on an announcement BleepingComputer quotes from dia.gov.cz; the route through a trade union's application rests on the deputy minister's remarks as the wire agency ČTK reports them, with no technical account published. The vulnerability link rests on one unnamed source quoted by Deník N, which the ministry has not confirmed."
confidence: medium
references:
  - 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-12-13T04:22:49Z"
    run_id: 2026-12-13T0356Z-intel
    type: update
    summary: >
      The ministry says it is working two hypotheses for the vector and a deputy minister says a link to
      the Microsoft flaws published that week is far from confirmed. It also says that in the past no network
      segmentation took place to limit a shutdown's impact and that register services were being restored by 2026-12-12.
      The update also reports that the drug-control institute and the central bank took their own
      precautions.
    fields: [body, headline, sources, sourcing_note, summary]
  - at: "2026-12-15T04:34:05Z"
    run_id: 2026-12-15T0355Z-intel
    type: update
    summary: >
      Deputy Interior Minister Klučka said on 2026-12-14 that the attack came through an
      internet-connected application of a trade union outside the ministry; ČTK reported that the internal
      network was destroyed, and the minister said rebuilding it may take weeks. Interior Minister Metnar
      said the direction of the attack cannot yet be confirmed, and Klučka sees indications of a relation
      to the intrusion ČTK dates from October 2023. The sources do not say whether a flaw or a valid
      account was used.
    fields: [body, headline, sources, sourcing_note, summary]
  - at: "2026-12-23T04:29:13Z"
    run_id: 2026-12-23T0355Z-intel
    type: update
    summary: >
      The government dismissed the head of the NÚKIB cyber agency (Babiš says the attack was not the main
      reason), who says he warned about poorly separated networks; the ministry had held only three months
      of logs for an intrusion that began in October 2023 and ran undetected until February 2025, kept
      using the potentially compromised infrastructure, and the current attack used an account with a
      password set in 2014.
    fields: [body, evidence, sources, summary, techniques]
migrated_from: null
---

The Czech Ministry of the Interior took its IT systems offline as a precaution after a cyberattack, and BleepingComputer, quoting an announcement it links on dia.gov.cz, reports that the Citizen Portal, the Public Administration Portal and eDoklady were unavailable because the ministry's underlying services were unavailable ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). All procedures for population registration, identity cards, travel documents and driving licences were suspended, and the citizen services that depend on these systems were unavailable on Friday 2026-12-11 ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). Interior Minister Lubomír Metnar said, as BleepingComputer reports, that the attack forced the ministry to shut down its entire network rather than individual systems, and officials did not confirm the attack type or the attackers but noted an unusually high volume of operations ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). POŽÁRY.cz reports that the fire service's operational control systems and the 112 and 150 lines stayed up while the operators of its RescueNavigator app suspended it as a precaution ([POŽÁRY.cz, 2026-12-11](https://www.pozary.cz/clanek/311275-kyberneticky-utok-na-ministerstvo-vnitra-zasahl-i-hasice-mimo-provoz-je-aplikace-rescuenavigator/)). Deník N quotes a source familiar with the public administration's systems saying the primary cause is an attack using one specific flaw in Microsoft software, which the paper identifies as NemesIIS ([Deník N, 2026-12-11](https://denikn.cz/2287574/utocnici-statni-spravu-ochromili-zrejme-pomoci-predem-zname-chyby-v-systemech-microsoft/)); Novinky reports that the ministry has not confirmed that NemesIIS was used against its systems ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)). Metnar believes the rapid disconnection prevented data theft, with forensic analysis ongoing, and Deputy Minister Lukáš Klučka said the attackers did not directly target the basic government registries ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). By the minister's account on 2026-12-11, access to the basic registers was restored overnight and the electronic identity service on Friday morning ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).

**Exposure:** Public bodies whose identity, register and portal services sit on the same internal network as their back office. Deputy Minister Klučka says the attack came through an internet-connected application of a trade union that operates outside the ministry ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)); Deník N's unconfirmed source claim of a known Microsoft flaw is a separate report, and scope is by dependency, not by product.

**Detection:** The sources give no technical account of attacker tooling or on-host behaviour. Klučka says the account from which the attack was activated had a password set in 2014, was last active in August 2025 and was reactivated only during the attack ([Lupa.cz, 2026-12-14](https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/)); the sources do not say how its password was obtained. The telemetry to check is the authentication logs of the administration's network for sign-ins by accounts dormant for months, and the inventory of outside-party applications that face the internet and connect to it. Deník N's unconfirmed link to NemesIIS (CVE-2026-142748) remains a reason to check hosts that were unpatched and reachable since Microsoft announced the flaw and issued its fix, which Novinky.cz reports came two days before the attack ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).

**Defender takeaway:** Map which citizen portals, registers and emergency-service apps depend on one network or one set of agenda servers, and decide beforehand what a whole-network shutdown would cut, because the ministry's precaution took identity-document issuance offline for at least a day. Also inventory the internet-facing applications that outside parties (associations, unions, suppliers) run and that connect to your network, and the accounts that can still sign in after months of inactivity, since the deputy minister names an outside party's application and an account last active in August 2025 in this attack ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)).

## Update — 2026-12-13T04:22:49Z

At its press conference, reported on 2026-12-12, the ministry said it is working two hypotheses for the attack vector, and Deputy Minister Lukáš Klučka said it is not yet certain that the attack exploited the vulnerabilities Microsoft published that week: the information is far from confirmed and the investigation does not point to it as the vector ([Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)). He also said there is no information that the attack is linked to attacks elsewhere in Europe, and the ministry says the attacks on other entities are unrelated to the attack on its systems ([Lupa.cz](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)).

The ministry says that in the past no network segmentation took place that would have significantly reduced the impact of such a shutdown, and Klučka defended the disconnection as active defence that avoided an outage that could have lasted months ([Lupa.cz, 2026-12-11](https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/); [Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)). By 2026-12-12 the population-register agenda was running again, with document issuance due to resume on Monday, the Citizen Portal, the Public Administration Portal and eDoklady were being restored over the weekend, and the ministry's internal case-file systems were still down ([Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)).

Two other Czech bodies took precautions the same days. The State Institute for Drug Control took eRecept offline in the night to 2026-12-12, from 22:00 until 06:00, after deviations in its security monitoring raised suspicion of a cyberattack, and had all services back in normal operation from 19:00 on 2026-12-12 ([SÚKL, 2026-12-12](https://sukl.gov.cz/dulezite-informace/podezreni-na-kyberneticky-utok-na-system-erecept/)). The Czech National Bank restricted access to its web and systems to the Czech Republic and Slovakia until further notice ([Lupa.cz, 2026-12-11](https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/)).

## Update — 2026-12-15T04:34:05Z

The wire agency ČTK reports that Deputy Interior Minister Lukáš Klučka said on the evening of 2026-12-14, after an extraordinary session of the crisis staff, that the cyberattack came through an application of a trade union that operates outside the ministry, and that the application was connected to the external internet ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)). According to Klučka, the address of the account from which the attack was activated dates from 2014 and was last active in August 2025 ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)). The sources do not say whether the application was exploited through a flaw or reached with valid credentials.

ČTK also reports that the attack paralysed the Citizen Portal and destroyed the ministry's internal network, that Interior Minister Lubomír Metnar repeated that remediation and building a new internal network may take weeks, and that internet connections and the case-file system remain down ([Deník.cz (ČTK), 2026-12-14](https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/)). Metnar said it cannot yet be confirmed whether the attack came from the direction of, for example, China or Russia, and Klučka said there are indications of a relation between this attack and the one revealed the year before, which ČTK dates from October 2023, unnoticed until February 2025 and confirmed in June 2025 ([Deník.cz (ČTK), 2026-12-14](https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/)). The State Security Council was to take up the situation on the morning of 2026-12-15 ([Deník.cz (ČTK), 2026-12-14](https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/)).

## Update — 2026-12-23T04:29:13Z

The government dismissed NÚKIB director Lukáš Kintr on 2026-12-21; deputy Tomáš Krejčí leads the office ([Lupa.cz, 2026-12-21](https://www.lupa.cz/aktuality/vlada-odvolala-sefa-nukibu-lukase-kintra/); [Ceske noviny (CTK), 2026-12-22](https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793)). Prime Minister Babiš says the Interior Ministry attack was not the main reason for the dismissal and that he and Kintr differed on how the office should work, and Interior Minister Metnar says the ministry's current leadership is gradually fixing the shortcomings NÚKIB pointed out ([Ceske noviny (CTK), 2026-12-22](https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793)). Kintr says he warned the current and former interior ministers that the ministry's internal networks were insufficiently separated ([Ceske noviny (CTK), 2026-12-22](https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793)). At a press conference reported on 2026-12-14, Deputy Minister Klučka had said that the earlier intrusion began in October 2023 and ran undetected until February 2025, that only three months of logs existed, leaving at least 14 months of attacker movement without data, that the ministry removed infected administrator accounts, changed all administrator passwords and kept using the potentially compromised infrastructure, and that the current attack came through a trade union's application on a virtual server placed inside Czech Police infrastructure and connected to the public internet, using an account whose password was set in 2014; he said no traces of AI agents had been found so far ([Lupa.cz, 2026-12-14](https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/)).

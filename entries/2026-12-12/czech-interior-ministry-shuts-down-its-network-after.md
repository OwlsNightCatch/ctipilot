---
schema: 1
kind: incident
title: "Czech Interior Ministry shuts down its network after a cyberattack: register-backed citizen services, eID portals and a fire-service app offline on 2026-12-11"
headline: "Czech Interior Ministry shuts its network after a cyberattack; vector unconfirmed, register services returning"
summary: >
  The Czech Ministry of the Interior shut down its whole network after a cyberattack, taking population-register, ID-card, travel-document and driving-licence services, the Citizen Portal, the Public Administration Portal and the eDoklady app offline on 2026-12-11. The ministry says it is working two hypotheses for the vector and a deputy minister says a link to the Microsoft flaws published that week is far from confirmed; register services were being restored by 2026-12-12.
discovered_at: "2026-12-12T04:27:10Z"
updated_at: "2026-12-13T04:22:49Z"
event_date: "2026-12-10"
run_id: 2026-12-12T0356Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities]
regions: [europe]
sectors: [public-sector]
entities: [incident:czech-interior-ministry-cyberattack-2026-12]
techniques: [T1190]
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
closed_sources: []
evidence: []
verification: multi-source
sourcing_note: "The shutdown and recovery rest on the ministry's own statements at its press conference, as the Czech trade press reports them, and on an announcement that BleepingComputer quotes and links on dia.gov.cz. The vulnerability link rests on one unnamed source quoted by Deník N, which the ministry has not confirmed."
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
migrated_from: null
---

The Czech Ministry of the Interior took its IT systems offline as a precaution after a cyberattack, and BleepingComputer, quoting an announcement it links on dia.gov.cz, reports that the Citizen Portal, the Public Administration Portal and eDoklady were unavailable because the ministry's underlying services were unavailable ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). All procedures for population registration, identity cards, travel documents and driving licences were suspended, and the citizen services that depend on these systems were unavailable on Friday 2026-12-11 ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). Interior Minister Lubomír Metnar said, as BleepingComputer reports, that the attack forced the ministry to shut down its entire network rather than individual systems, and officials did not confirm the attack type or the attackers but noted an unusually high volume of operations ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). POŽÁRY.cz reports that the fire service's operational control systems and the 112 and 150 lines stayed up, and that the operators of RescueNavigator, the app fire units use to talk to the operations centres, suspended it as a precaution ([POŽÁRY.cz, 2026-12-11](https://www.pozary.cz/clanek/311275-kyberneticky-utok-na-ministerstvo-vnitra-zasahl-i-hasice-mimo-provoz-je-aplikace-rescuenavigator/)). Deník N quotes a source familiar with the public administration's systems saying the primary cause is an attack using one specific flaw in Microsoft software, which the paper identifies as NemesIIS ([Deník N, 2026-12-11](https://denikn.cz/2287574/utocnici-statni-spravu-ochromili-zrejme-pomoci-predem-zname-chyby-v-systemech-microsoft/)); Novinky reports that the ministry has not confirmed that NemesIIS was used against its systems ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)). Metnar believes the rapid disconnection prevented data theft, with forensic analysis ongoing, and Deputy Minister Lukáš Klučka said the attackers did not directly target the basic government registries ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). By the minister's account on 2026-12-11, access to the basic registers was restored overnight and the electronic identity service on Friday morning ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).

**Exposure:** Public bodies whose identity, register and portal services sit on the same internal network as their back office. The only reported vector is Deník N's unconfirmed source claim of an attack through a known Microsoft flaw, so scope is by dependency, not by product.

**Detection:** The sources describe no attacker behaviour beyond the shutdown and an unusually high volume of operations. The only reported access path, an exploited flaw in a public-facing application, is Deník N's unconfirmed link to NemesIIS, CVE-2026-142748, which Microsoft fixed the day it announced it and which Novinky reports as exploited in real attacks ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)); check hosts that were unpatched and reachable since the fix was released for compromise.

**Defender takeaway:** Map which citizen portals, registers and emergency-service apps depend on one network or one set of agenda servers, and decide beforehand what a whole-network shutdown would cut, because the ministry's precaution took identity-document issuance offline for at least a day. The NemesIIS link is unconfirmed, so it is a reason to prioritise patching for that flaw, not a finding.

## Update — 2026-12-13T04:22:49Z

At its press conference, reported on 2026-12-12, the ministry said it is working two hypotheses for the attack vector, and Deputy Minister Lukáš Klučka said it is not yet certain that the attack exploited the vulnerabilities Microsoft published that week: the information is far from confirmed and the investigation does not point to it as the vector ([Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)). He also said there is no information that the attack is linked to attacks elsewhere in Europe, and the ministry says the attacks on other entities are unrelated to the attack on its systems ([Lupa.cz](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)).

The ministry says that in the past no network segmentation took place that would have significantly reduced the impact of such a shutdown, and Klučka defended the disconnection as active defence that avoided an outage that could have lasted months ([Lupa.cz, 2026-12-11](https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/); [Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)). By 2026-12-12 the population-register agenda was running again, with document issuance due to resume on Monday, the Citizen Portal, the Public Administration Portal and eDoklady were being restored over the weekend, and the ministry's internal case-file systems were still down ([Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)).

Two other Czech bodies took precautions the same days. The State Institute for Drug Control took eRecept offline in the night to 2026-12-12, from 22:00 until 06:00, after deviations in its security monitoring raised suspicion of a cyberattack, and had all services back in normal operation from 19:00 on 2026-12-12 ([SÚKL, 2026-12-12](https://sukl.gov.cz/dulezite-informace/podezreni-na-kyberneticky-utok-na-system-erecept/)). The Czech National Bank restricted access to its web and systems to the Czech Republic and Slovakia until further notice ([Lupa.cz, 2026-12-11](https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/)).

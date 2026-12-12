---
schema: 1
kind: incident
title: "Czech Interior Ministry shuts down its network after a cyberattack: register-backed citizen services, eID portals and a fire-service app offline on 2026-12-11"
headline: "Czech Interior Ministry shuts its network after a cyberattack; ID issuance down on 2026-12-11, vector unknown"
summary: >
  The Czech Ministry of the Interior detected a cyberattack on 2026-12-10 and shut down its information systems, mainly the administrative-register systems behind population, ID-card, travel-document and driving-licence services; the Citizen Portal, the Public Administration Portal and the eDoklady app were down on 2026-12-11. The ministry has not named the attack type or the attackers, and has not confirmed a Czech press report that links it to the exploited Microsoft flaw NemesIIS.
discovered_at: "2026-12-12T04:27:10Z"
updated_at: null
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
  - url: "https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu"
    publisher: "Czech Digital and Information Agency (DIA), quoting the Ministry of the Interior"
    date: "2026-12-11"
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
closed_sources: []
evidence: []
verification: multi-source
sourcing_note: "The ministry's own notice, relayed by the national digital agency, is the primary for the shutdown and the affected services. The vulnerability link rests on one unnamed source quoted by Deník N, and the ministry has not confirmed it."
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
updates: []
migrated_from: null
---

The Czech Ministry of the Interior's notice, relayed by the Digital and Information Agency, says it carried out a preventive shutdown of the information systems under its remit after a detected cyberattack, mainly the administrative-register systems, so population-register, ID-card, travel-document and driving-licence services could not be provided on 2026-12-11 ([DIA, 2026-12-11](https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu)). The Citizen Portal, the Public Administration Portal and the eDoklady app were unavailable because the ministry's underlying services were unavailable ([DIA, 2026-12-11](https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu)). Interior Minister Lubomír Metnar said, as BleepingComputer reports, that the attack forced the ministry to shut down its entire network rather than individual systems, and officials did not confirm the attack type or the attackers but noted an unusually high volume of operations ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). POŽÁRY.cz reports that the fire service's operational control systems and the 112 and 150 lines stayed up, and that the operators of RescueNavigator, the app fire units use to talk to the operations centres, suspended it as a precaution ([POŽÁRY.cz, 2026-12-11](https://www.pozary.cz/clanek/311275-kyberneticky-utok-na-ministerstvo-vnitra-zasahl-i-hasice-mimo-provoz-je-aplikace-rescuenavigator/)). Deník N quotes a source familiar with the public administration's systems saying the primary cause is an attack using one specific flaw in Microsoft software, which the paper identifies as NemesIIS ([Deník N, 2026-12-11](https://denikn.cz/2287574/utocnici-statni-spravu-ochromili-zrejme-pomoci-predem-zname-chyby-v-systemech-microsoft/)); Novinky reports that the ministry has not confirmed that NemesIIS was used against its systems ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)). Metnar believes the rapid disconnection prevented data theft, with forensic analysis ongoing, and Deputy Minister Lukáš Klučka said the attackers did not directly target the basic government registries ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). By the minister's account on 2026-12-11, access to the basic registers was restored overnight and the electronic identity service on Friday morning ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).

**Exposure:** Public bodies whose identity, register and portal services sit on the same internal network as their back office. The only reported vector is Deník N's unconfirmed source claim of an attack through a known Microsoft flaw, so scope is by dependency, not by product.

**Detection:** The sources describe no attacker behaviour beyond the shutdown and an unusually high volume of operations. The only reported access path, an exploited flaw in a public-facing application, is Deník N's unconfirmed link to NemesIIS, CVE-2026-142748, which Microsoft fixed the day it announced it and which Novinky reports as exploited in real attacks ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)); check hosts that were unpatched and reachable since the fix was released for compromise.

**Defender takeaway:** Map which citizen portals, registers and emergency-service apps depend on one network or one set of agenda servers, and decide beforehand what a whole-network shutdown would cut, because the ministry's precaution took identity-document issuance offline for at least a day. The NemesIIS link is unconfirmed, so it is a reason to prioritise patching for that flaw, not a finding.

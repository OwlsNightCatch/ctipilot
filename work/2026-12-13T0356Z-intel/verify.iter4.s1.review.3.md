# review entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md against 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec for 2026-12-13T0356Z-intel: current state and every change whole; collapsed: sources 4/7, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Czech Interior Ministry shuts down its network after a cyberattack: register-backed citizen services, eID portals and a fire-service app offline on 2026-12-11"
    5  headline: "Czech Interior Ministry shuts its network after a cyberattack; vector unconfirmed, register services returning"
    6  summary: >
    7    The Czech Ministry of the Interior shut down its whole network after a cyberattack, taking population-register, ID-card, travel-document and driving-licence services, the Citizen Portal, the Public Administration Portal and the eDoklady app offline on 2026-12-11. The ministry says it is working two hypotheses for the vector and a deputy minister says a link to the Microsoft flaws published that week is far from confirmed; register services were being restored by 2026-12-12.
    8  discovered_at: "2026-12-12T04:27:10Z"
    9  updated_at: "2026-12-13T04:22:49Z"
   10  event_date: "2026-12-10"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities]
   15  regions: [europe]
   16  sectors: [public-sector]
   17  entities: [incident:czech-interior-ministry-cyberattack-2026-12]
   18  techniques: [T1190]
   19  affected_products: []
   20  cves: []
   21  sources:
   22    - url: "https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/"
   23      publisher: "Lupa.cz (reporting the ministry's press conference)"
   24      date: "2026-12-12"
   25      role: primary
        … 4 sources record(s) unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, lines 26-41
   42    - url: "https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/"
   43      publisher: "Lupa.cz"
   44      date: "2026-12-11"
   45      role: corroborating
   46    - url: "https://sukl.gov.cz/dulezite-informace/podezreni-na-kyberneticky-utok-na-system-erecept/"
   47      publisher: "State Institute for Drug Control (SÚKL)"
   48      date: "2026-12-12"
   49      role: corroborating
   50  closed_sources: []
   51  evidence: []
   52  verification: multi-source
   53  sourcing_note: "The shutdown and recovery rest on the ministry's own statements at its press conference, as the Czech trade press reports them, and on an announcement that BleepingComputer quotes and links on dia.gov.cz. The vulnerability link rests on one unnamed source quoted by Deník N, which the ministry has not confirmed."
   54  confidence: medium
   55  references:
   56    - 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
   57  deep_dive: false
   58  deep_dive_category: null
   59  org_triage: null
   60  classification:
   61    reliability: B
   62    credibility: 2
   63  watchlist_hit: false
   64  actions: []
   65  updates:
   66    - at: "2026-12-13T04:22:49Z"
   67      run_id: 2026-12-13T0356Z-intel
   68      type: update
   69      summary: >
   70        The ministry says it is working two hypotheses for the vector and a deputy minister says a link to
   71        the Microsoft flaws published that week is far from confirmed. It also says that in the past no network
   72        segmentation took place to limit a shutdown's impact and that register services were being restored by 2026-12-12.
   73        The update also reports that the drug-control institute and the central bank took their own
   74        precautions.
   75      fields: [body, headline, sources, sourcing_note, summary]
   76  migrated_from: null
   77  ---
   78  
   79  The Czech Ministry of the Interior took its IT systems offline as a precaution after a cyberattack, and BleepingComputer, quoting an announcement it links on dia.gov.cz, reports that the Citizen Portal, the Public Administration Portal and eDoklady were unavailable because the ministry's underlying services were unavailable ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). All procedures for population registration, identity cards, travel documents and driving licences were suspended, and the citizen services that depend on these systems were unavailable on Friday 2026-12-11 ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). Interior Minister Lubomír Metnar said, as BleepingComputer reports, that the attack forced the ministry to shut down its entire network rather than individual systems, and officials did not confirm the attack type or the attackers but noted an unusually high volume of operations ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). POŽÁRY.cz reports that the fire service's operational control systems and the 112 and 150 lines stayed up, and that the operators of RescueNavigator, the app fire units use to talk to the operations centres, suspended it as a precaution ([POŽÁRY.cz, 2026-12-11](https://www.pozary.cz/clanek/311275-kyberneticky-utok-na-ministerstvo-vnitra-zasahl-i-hasice-mimo-provoz-je-aplikace-rescuenavigator/)). Deník N quotes a source familiar with the public administration's systems saying the primary cause is an attack using one specific flaw in Microsoft software, which the paper identifies as NemesIIS ([Deník N, 2026-12-11](https://denikn.cz/2287574/utocnici-statni-spravu-ochromili-zrejme-pomoci-predem-zname-chyby-v-systemech-microsoft/)); Novinky reports that the ministry has not confirmed that NemesIIS was used against its systems ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)). Metnar believes the rapid disconnection prevented data theft, with forensic analysis ongoing, and Deputy Minister Lukáš Klučka said the attackers did not directly target the basic government registries ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). By the minister's account on 2026-12-11, access to the basic registers was restored overnight and the electronic identity service on Friday morning ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).
   80  
   81  **Exposure:** Public bodies whose identity, register and portal services sit on the same internal network as their back office. The only reported vector is Deník N's unconfirmed source claim of an attack through a known Microsoft flaw, so scope is by dependency, not by product.
   82  
   83  **Detection:** The sources describe no attacker behaviour beyond the shutdown and an unusually high volume of operations. The only reported access path, an exploited flaw in a public-facing application, is Deník N's unconfirmed link to NemesIIS, CVE-2026-142748, which Microsoft fixed the day it announced it and which Novinky reports as exploited in real attacks ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)); check hosts that were unpatched and reachable since the fix was released for compromise.
   84  
   85  **Defender takeaway:** Map which citizen portals, registers and emergency-service apps depend on one network or one set of agenda servers, and decide beforehand what a whole-network shutdown would cut, because the ministry's precaution took identity-document issuance offline for at least a day. The NemesIIS link is unconfirmed, so it is a reason to prioritise patching for that flaw, not a finding.
   86  
   87  ## Update — 2026-12-13T04:22:49Z
   88  
   89  At its press conference, reported on 2026-12-12, the ministry said it is working two hypotheses for the attack vector, and Deputy Minister Lukáš Klučka said it is not yet certain that the attack exploited the vulnerabilities Microsoft published that week: the information is far from confirmed and the investigation does not point to it as the vector ([Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)). He also said there is no information that the attack is linked to attacks elsewhere in Europe, and the ministry says the attacks on other entities are unrelated to the attack on its systems ([Lupa.cz](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)).
   90  
   91  The ministry says that in the past no network segmentation took place that would have significantly reduced the impact of such a shutdown, and Klučka defended the disconnection as active defence that avoided an outage that could have lasted months ([Lupa.cz, 2026-12-11](https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/); [Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)). By 2026-12-12 the population-register agenda was running again, with document issuance due to resume on Monday, the Citizen Portal, the Public Administration Portal and eDoklady were being restored over the weekend, and the ministry's internal case-file systems were still down ([Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)).
   92  
   93  Two other Czech bodies took precautions the same days. The State Institute for Drug Control took eRecept offline in the night to 2026-12-12, from 22:00 until 06:00, after deviations in its security monitoring raised suspicion of a cyberattack, and had all services back in normal operation from 19:00 on 2026-12-12 ([SÚKL, 2026-12-12](https://sukl.gov.cz/dulezite-informace/podezreni-na-kyberneticky-utok-na-system-erecept/)). The Czech National Bank restricted access to its web and systems to the Czech Republic and Slovakia until further notice ([Lupa.cz, 2026-12-11](https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Czech Interior Ministry shuts down its network after a cyberattack: regi
headline: "Czech Interior Ministry shuts its network after a cyberattack;[-ID issuance down on 2026-12-11,-] vector [-unknown"-]{+unconfirmed, register services returning"+}
@@ -7 +7 @@ summary: >
  The Czech Ministry of the Interior[-detected a cyberattack on 2026-12-10 and-] shut down its [-information systems, mainly the administrative-register systems behind population,-]{+whole network after a cyberattack, taking population-register,+} ID-card, travel-document and driving-licence [-services;-]{+services,+} the Citizen Portal, the Public Administration Portal and the eDoklady app [-were down-]{+offline+} on 2026-12-11. The ministry [-has not named the attack type or-]{+says it is working two hypotheses for+} the [-attackers,-]{+vector+} and[-has not confirmed-] a [-Czech press report that links it-]{+deputy minister says a link+} to the[-exploited-] Microsoft [-flaw NemesIIS.-]{+flaws published that week is far from confirmed; register services were being restored by 2026-12-12.+}
@@ -9 +9 @@ discovered_at: "2026-12-12T04:27:10Z"
updated_at: [-null-]{+"2026-12-13T04:22:49Z"+}
@@ -22,3 +22,3 @@ sources:
  - url: [-"https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu"-]{+"https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/"+}
    publisher: [-"Czech Digital and Information Agency (DIA), quoting-]{+"Lupa.cz (reporting+} the [-Ministry of the Interior"-]{+ministry's press conference)"+}
    date: [-"2026-12-11"-]{+"2026-12-12"+}
@@ -41,0 +42,8 @@ sources:
  {+- url: "https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/"+}
{+    publisher: "Lupa.cz"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://sukl.gov.cz/dulezite-informace/podezreni-na-kyberneticky-utok-na-system-erecept/"+}
{+    publisher: "State Institute for Drug Control (SÚKL)"+}
{+    date: "2026-12-12"+}
{+    role: corroborating+}
@@ -45 +53 @@ verification: multi-source
sourcing_note: "The {+shutdown and recovery rest on the+} ministry's own [-notice, relayed by the national digital agency, is the primary for-]{+statements at its press conference, as+} the [-shutdown-]{+Czech trade press reports them,+} and [-the affected services.-]{+on an announcement that BleepingComputer quotes and links on dia.gov.cz.+} The vulnerability link rests on one unnamed source quoted by Deník N, [-and-]{+which+} the ministry has not [-confirmed it."-]{+confirmed."+}
@@ -57 +65,11 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-13T04:22:49Z"+}
{+    run_id: 2026-12-13T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The ministry says it is working two hypotheses for the vector and a deputy minister says a link to+}
{+      the Microsoft flaws published that week is far from confirmed. It also says that in the past no network+}
{+      segmentation took place to limit a shutdown's impact and that register services were being restored by 2026-12-12.+}
{+      The update also reports that the drug-control institute and the central bank took their own+}
{+      precautions.+}
{+    fields: [body, headline, sources, sourcing_note, summary]+}
@@ -61 +79 @@ migrated_from: null
The Czech Ministry of the [-Interior's notice, relayed by the Digital and Information Agency, says it carried out a preventive shutdown of the information systems under-]{+Interior took+} its [-remit-]{+IT systems offline as a precaution+} after a[-detected-] cyberattack,[-mainly the administrative-register systems, so population-register, ID-card, travel-document-] and [-driving-licence services could not be provided-]{+BleepingComputer, quoting an announcement it links+} on [-2026-12-11 ([DIA, 2026-12-11](https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu)). The-]{+dia.gov.cz, reports that the+} Citizen Portal, the Public Administration Portal and[-the-] eDoklady[-app-] were unavailable because the ministry's underlying services were unavailable [-([DIA, 2026-12-11](https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu)).-]{+([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). All procedures for population registration, identity cards, travel documents and driving licences were suspended, and the citizen services that depend on these systems were unavailable on Friday 2026-12-11 ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)).+} Interior Minister Lubomír Metnar said, as BleepingComputer reports, that the …
@@ -67,0 +86,8 @@ The Czech Ministry of the Interior's notice, relayed by the Digital and Informat

{+## Update — 2026-12-13T04:22:49Z+}

{+At its press conference, reported on 2026-12-12, the ministry said it is … (94 words, whole in the current state above) … on other entities are unrelated to the attack on its systems ([Lupa.cz](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)).+}

{+The ministry says that in the past no network segmentation took place … (86 words, whole in the current state above) … weekend, and the ministry's internal case-file systems were still down ([Lupa.cz, 2026-12-12](https://www.lupa.cz/aktuality/stat-po-kyberutoku-obnovil-vydavani-dokladu-jak-utok-probehl-vnitro-stale-nezverejnilo/)).+}

{+Two other Czech bodies took precautions the same days. The State Institute … (74 words, whole in the current state above) … systems to the Czech Republic and Slovakia until further notice ([Lupa.cz, 2026-12-11](https://www.lupa.cz/aktuality/ceska-narodni-banka-omezuje-pristup-ke-svym-systemum-reaguje-na-hackersky-utok-vedeny-na-stat/)).+}

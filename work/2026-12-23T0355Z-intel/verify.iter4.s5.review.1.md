# review entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md against adcdeb6cef262eae102234c20298d2624c0c14fc for 2026-12-23T0355Z-intel: current state and every change whole; collapsed: sources 9/12, evidence 0/1, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Czech Interior Ministry shuts down its network after a cyberattack: register-backed citizen services, eID portals and a fire-service app offline on 2026-12-11"
    5  headline: "Czech Interior Ministry attack came through a trade union's internet-connected application, deputy minister says"
    6  summary: >
    7    The Czech Ministry of the Interior shut down its whole network after a cyberattack, taking population-register, ID-card, travel-document and driving-licence services, the Citizen Portal, the Public Administration Portal and the eDoklady app offline on 2026-12-11. Register services were being restored by 2026-12-12. A deputy minister said on 2026-12-14 that the attack came through an internet-connected application of a trade union outside the ministry; the reports say an account was used but not how it was obtained, and the minister said rebuilding the internal network may take weeks.
    8  discovered_at: "2026-12-12T04:27:10Z"
    9  updated_at: "2026-12-23T04:29:13Z"
   10  event_date: "2026-12-10"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities]
   15  regions: [europe]
   16  sectors: [public-sector]
   17  entities: [incident:czech-interior-ministry-cyberattack-2026-12]
   18  techniques: [T1190, T1078, T1199]
   19  affected_products: []
   20  cves: []
   21  sources:
        … 9 sources record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 22-57
   58    - url: "https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/"
   59      publisher: "Lupa.cz (deputy minister's press conference)"
   60      date: "2026-12-14"
   61      role: corroborating
   62    - url: "https://www.lupa.cz/aktuality/vlada-odvolala-sefa-nukibu-lukase-kintra/"
   63      publisher: "Lupa.cz"
   64      date: "2026-12-21"
   65      role: corroborating
   66    - url: "https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793"
   67      publisher: "Ceske noviny (CTK)"
   68      date: "2026-12-22"
   69      role: corroborating
   70  closed_sources: []
   71  evidence:
   72    - quote: "The ministry had only three months of logs at the time (translated from Czech)"
   73      original: "Logy mělo ministerstvo v té době pouze za tři měsíce."
   74      publisher: "Lupa.cz (deputy minister Klučka)"
   75      source_url: "https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/"
   76  verification: multi-source
   77  sourcing_note: "The shutdown and recovery rest on the ministry's own press-conference statements as the Czech trade press reports them and on an announcement BleepingComputer quotes from dia.gov.cz; the route through a trade union's application rests on the deputy minister's remarks as the wire agency ČTK reports them, with no technical account published. The vulnerability link rests on one unnamed source quoted by Deník N, which the ministry has not confirmed."
   78  confidence: medium
   79  references:
   80    - 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
   81  deep_dive: false
   82  deep_dive_category: null
   83  org_triage: null
   84  classification:
   85    reliability: B
   86    credibility: 2
   87  watchlist_hit: false
   88  actions: []
   89  updates:
   90  … 2026-12-13T04:22:49Z update: The ministry says it is working two hypotheses for the vector and a deputy minister says a link to the Microsoft flaws published that week is far from confirmed. It also says that in the past no network segmentation took place to limit a shutdown's impact and that register services were being restored by 2026-12-12. The update also reports that the drug-control institute and the central bank took their own precautions.
  100  … 2026-12-15T04:34:05Z update: Deputy Interior Minister Klučka said on 2026-12-14 that the attack came through an internet-connected application of a trade union outside the ministry; ČTK reported that the internal network was destroyed, and the minister said rebuilding it may take weeks. Interior Minister Metnar said the direction of the attack cannot yet be confirmed, and Klučka sees indications of a relation to the intrusion ČTK dates from October 2023. The sources do not say whether a flaw or a valid account was used.
  111    - at: "2026-12-23T04:29:13Z"
  112      run_id: 2026-12-23T0355Z-intel
  113      type: update
  114      summary: >
  115        The government dismissed the head of the NÚKIB cyber agency (Babiš says the attack was not the main
  116        reason), who says he warned about poorly separated networks; the ministry had held only three months
  117        of logs for an intrusion that began in October 2023 and ran undetected until February 2025, kept
  118        using the potentially compromised infrastructure, and the current attack used an account with a
  119        password set in 2014.
  120      fields: [body, evidence, sources, summary, techniques]
  121  migrated_from: null
  122  ---
  123  
  124  The Czech Ministry of the Interior took its IT systems offline as a precaution after a cyberattack, and BleepingComputer, quoting an announcement it links on dia.gov.cz, reports that the Citizen Portal, the Public Administration Portal and eDoklady were unavailable because the ministry's underlying services were unavailable ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). All procedures for population registration, identity cards, travel documents and driving licences were suspended, and the citizen services that depend on these systems were unavailable on Friday 2026-12-11 ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). Interior Minister Lubomír Metnar said, as BleepingComputer reports, that the attack forced the ministry to shut down its entire network rather than individual systems, and officials did not confirm the attack type or the attackers but noted an unusually high volume of operations ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). POŽÁRY.cz reports that the fire service's operational control systems and the 112 and 150 lines stayed up while the operators of its RescueNavigator app suspended it as a precaution ([POŽÁRY.cz, 2026-12-11](https://www.pozary.cz/clanek/311275-kyberneticky-utok-na-ministerstvo-vnitra-zasahl-i-hasice-mimo-provoz-je-aplikace-rescuenavigator/)). Deník N quotes a source familiar with the public administration's systems saying the primary cause is an attack using one specific flaw in Microsoft software, which the paper identifies as NemesIIS ([Deník N, 2026-12-11](https://denikn.cz/2287574/utocnici-statni-spravu-ochromili-zrejme-pomoci-predem-zname-chyby-v-systemech-microsoft/)); Novinky reports that the ministry has not confirmed that NemesIIS was used against its systems ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)). Metnar believes the rapid disconnection prevented data theft, with forensic analysis ongoing, and Deputy Minister Lukáš Klučka said the attackers did not directly target the basic government registries ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). By the minister's account on 2026-12-11, access to the basic registers was restored overnight and the electronic identity service on Friday morning ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).
  125  
  126  **Exposure:** Public bodies whose identity, register and portal services sit on the same internal network as their back office. Deputy Minister Klučka says the attack came through an internet-connected application of a trade union that operates outside the ministry ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)); Deník N's unconfirmed source claim of a known Microsoft flaw is a separate report, and scope is by dependency, not by product.
  127  
  128  **Detection:** The sources give no technical account of attacker tooling or on-host behaviour. Klučka says the account from which the attack was activated had a password set in 2014, was last active in August 2025 and was reactivated only during the attack ([Lupa.cz, 2026-12-14](https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/)); the sources do not say how its password was obtained. The telemetry to check is the authentication logs of the administration's network for sign-ins by accounts dormant for months, and the inventory of outside-party applications that face the internet and connect to it. Deník N's unconfirmed link to NemesIIS (CVE-2026-142748) remains a reason to check hosts that were unpatched and reachable since Microsoft announced the flaw and issued its fix, which Novinky.cz reports came two days before the attack ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).
  129  
  130  **Defender takeaway:** Map which citizen portals, registers and emergency-service apps depend on one network or one set of agenda servers, and decide beforehand what a whole-network shutdown would cut, because the ministry's precaution took identity-document issuance offline for at least a day. Also inventory the internet-facing applications that outside parties (associations, unions, suppliers) run and that connect to your network, and the accounts that can still sign in after months of inactivity, since the deputy minister names an outside party's application and an account last active in August 2025 in this attack ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)).
  131  
  132  ## Update — 2026-12-13T04:22:49Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 254 words, lines 132-139
  140  ## Update — 2026-12-15T04:34:05Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 220 words, lines 140-145
  146  ## Update — 2026-12-23T04:29:13Z
  147  
  148  The government dismissed NÚKIB director Lukáš Kintr on 2026-12-21; deputy Tomáš Krejčí leads the office ([Lupa.cz, 2026-12-21](https://www.lupa.cz/aktuality/vlada-odvolala-sefa-nukibu-lukase-kintra/); [Ceske noviny (CTK), 2026-12-22](https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793)). Prime Minister Babiš says the Interior Ministry attack was not the main reason for the dismissal and that he and Kintr differed on how the office should work, and Interior Minister Metnar says the ministry's current leadership is gradually fixing the shortcomings NÚKIB pointed out ([Ceske noviny (CTK), 2026-12-22](https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793)). Kintr says he warned the current and former interior ministers that the ministry's internal networks were insufficiently separated ([Ceske noviny (CTK), 2026-12-22](https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793)). At a press conference reported on 2026-12-14, Deputy Minister Klučka had said that the earlier intrusion began in October 2023 and ran undetected until February 2025, that only three months of logs existed, leaving at least 14 months of attacker movement without data, that the ministry removed infected administrator accounts, changed all administrator passwords and kept using the potentially compromised infrastructure, and that the current attack came through a trade union's application on a virtual server placed inside Czech Police infrastructure and connected to the public internet, using an account whose password was set in 2014; he said no traces of AI agents had been found so far ([Lupa.cz, 2026-12-14](https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain adcdeb6cef262eae102234c20298d2624c0c14fc: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… application of a trade union outside the ministry; the reports[-do not-] say [-whether a flaw or a valid-]{+an+} account was [-used,-]{+used but not how it was obtained,+} and the minister said rebuilding the internal network may take …
@@ -9 +9 @@ discovered_at: "2026-12-12T04:27:10Z"
updated_at: [-"2026-12-15T04:34:05Z"-]{+"2026-12-23T04:29:13Z"+}
@@ -18 +18 @@ entities: [incident:czech-interior-ministry-cyberattack-2026-12]
techniques: [-[T1190]-]{+[T1190, T1078, T1199]+}
@@ -57,0 +58,12 @@ sources:
  {+- url: "https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/"+}
{+    publisher: "Lupa.cz (deputy minister's press conference)"+}
{+    date: "2026-12-14"+}
{+    role: corroborating+}
{+  - url: "https://www.lupa.cz/aktuality/vlada-odvolala-sefa-nukibu-lukase-kintra/"+}
{+    publisher: "Lupa.cz"+}
{+    date: "2026-12-21"+}
{+    role: corroborating+}
{+  - url: "https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793"+}
{+    publisher: "Ceske noviny (CTK)"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
@@ -59 +71,5 @@ closed_sources: []
evidence:
  [-[]-]{+- quote: "The ministry had only three months of logs at the time (translated from Czech)"+}
{+    original: "Logy mělo ministerstvo v té době pouze za tři měsíce."+}
{+    publisher: "Lupa.cz (deputy minister Klučka)"+}
{+    source_url: "https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/"+}
@@ -94,0 +111,10 @@ updates:
  {+- at: "2026-12-23T04:29:13Z"+}
{+    run_id: 2026-12-23T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The government dismissed the head of the NÚKIB cyber agency (Babiš says the attack was not the main+}
{+      reason), who says he warned about poorly separated networks; the ministry had held only three months+}
{+      of logs for an intrusion that began in October 2023 and ran undetected until February 2025, kept+}
{+      using the potentially compromised infrastructure, and the current attack used an account with a+}
{+      password set in 2014.+}
{+    fields: [body, evidence, sources, summary, techniques]+}
@@ -102 +128 @@ The Czech Ministry of the Interior took its IT systems offline as a precaution a
… account of attacker tooling or on-host behaviour. Klučka says the[-address of the-] account from which the attack was activated [-dates from 2014 and-]{+had a password set in 2014,+} was last active in August 2025 [-([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek));-]{+and was reactivated only during the attack ([Lupa.cz, 2026-12-14](https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/));+} the sources do not say [-whether a flaw or valid credentials were used.-]{+how its password was obtained.+} The telemetry to check is the authentication logs of the …
@@ -104 +130 @@ The Czech Ministry of the Interior took its IT systems offline as a precaution a
… deputy minister names an outside party's application and an account[-address-] last active in August 2025 in this attack ([forum24.cz (ČTK), …
@@ -118,0 +145,4 @@ The wire agency ČTK reports that Deputy Interior Minister Lukáš Klučka said

{+## Update — 2026-12-23T04:29:13Z+}

{+The government dismissed NÚKIB director Lukáš Kintr on 2026-12-21; deputy Tomáš Krejčí … (202 words, whole in the current state above) … no traces of AI agents had been found so far ([Lupa.cz, 2026-12-14](https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/)).+}

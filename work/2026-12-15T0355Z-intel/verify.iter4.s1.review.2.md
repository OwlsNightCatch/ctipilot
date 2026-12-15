# review entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md against 4deca8cb30a3f11e30ef24249d8694d56786546f for 2026-12-15T0355Z-intel: current state and every change whole; collapsed: sources 7/9, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Czech Interior Ministry shuts down its network after a cyberattack: register-backed citizen services, eID portals and a fire-service app offline on 2026-12-11"
    5  headline: "Czech Interior Ministry attack came through a trade union's internet-connected application, deputy minister says"
    6  summary: >
    7    The Czech Ministry of the Interior shut down its whole network after a cyberattack, taking population-register, ID-card, travel-document and driving-licence services, the Citizen Portal, the Public Administration Portal and the eDoklady app offline on 2026-12-11. Register services were being restored by 2026-12-12. A deputy minister said on 2026-12-14 that the attack came through an internet-connected application of a trade union outside the ministry; the reports do not say whether a flaw or a valid account was used, and the minister said rebuilding the internal network may take weeks.
    8  discovered_at: "2026-12-12T04:27:10Z"
    9  updated_at: "2026-12-15T04:34:05Z"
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
        … 7 sources record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 22-49
   50    - url: "https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/"
   51      publisher: "Deník.cz (ČTK wire)"
   52      date: "2026-12-14"
   53      role: corroborating
   54    - url: "https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek"
   55      publisher: "forum24.cz (the same ČTK wire)"
   56      date: "2026-12-14"
   57      role: corroborating
   58  closed_sources: []
   59  evidence: []
   60  verification: multi-source
   61  sourcing_note: "The shutdown and recovery rest on the ministry's own press-conference statements as the Czech trade press reports them and on an announcement BleepingComputer quotes from dia.gov.cz; the route through a trade union's application rests on the deputy minister's remarks as the wire agency ČTK reports them, with no technical account published. The vulnerability link rests on one unnamed source quoted by Deník N, which the ministry has not confirmed."
   62  confidence: medium
   63  references:
   64    - 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
   65  deep_dive: false
   66  deep_dive_category: null
   67  org_triage: null
   68  classification:
   69    reliability: B
   70    credibility: 2
   71  watchlist_hit: false
   72  actions: []
   73  updates:
   74  … 2026-12-13T04:22:49Z update: The ministry says it is working two hypotheses for the vector and a deputy minister says a link to the Microsoft flaws published that week is far from confirmed. It also says that in the past no network segmentation took place to limit a shutdown's impact and that register services were being restored by 2026-12-12. The update also reports that the drug-control institute and the central bank took their own precautions.
   84    - at: "2026-12-15T04:34:05Z"
   85      run_id: 2026-12-15T0355Z-intel
   86      type: update
   87      summary: >
   88        Deputy Interior Minister Klučka said on 2026-12-14 that the attack came through an
   89        internet-connected application of a trade union outside the ministry; ČTK reported that the internal
   90        network was destroyed, and the minister said rebuilding it may take weeks. The sources do not say
   91        whether a flaw or a valid account was used.
   92      fields: [body, headline, sources, sourcing_note, summary]
   93  migrated_from: null
   94  ---
   95  
   96  The Czech Ministry of the Interior took its IT systems offline as a precaution after a cyberattack, and BleepingComputer, quoting an announcement it links on dia.gov.cz, reports that the Citizen Portal, the Public Administration Portal and eDoklady were unavailable because the ministry's underlying services were unavailable ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). All procedures for population registration, identity cards, travel documents and driving licences were suspended, and the citizen services that depend on these systems were unavailable on Friday 2026-12-11 ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). Interior Minister Lubomír Metnar said, as BleepingComputer reports, that the attack forced the ministry to shut down its entire network rather than individual systems, and officials did not confirm the attack type or the attackers but noted an unusually high volume of operations ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). POŽÁRY.cz reports that the fire service's operational control systems and the 112 and 150 lines stayed up while the operators of its RescueNavigator app suspended it as a precaution ([POŽÁRY.cz, 2026-12-11](https://www.pozary.cz/clanek/311275-kyberneticky-utok-na-ministerstvo-vnitra-zasahl-i-hasice-mimo-provoz-je-aplikace-rescuenavigator/)). Deník N quotes a source familiar with the public administration's systems saying the primary cause is an attack using one specific flaw in Microsoft software, which the paper identifies as NemesIIS ([Deník N, 2026-12-11](https://denikn.cz/2287574/utocnici-statni-spravu-ochromili-zrejme-pomoci-predem-zname-chyby-v-systemech-microsoft/)); Novinky reports that the ministry has not confirmed that NemesIIS was used against its systems ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)). Metnar believes the rapid disconnection prevented data theft, with forensic analysis ongoing, and Deputy Minister Lukáš Klučka said the attackers did not directly target the basic government registries ([BleepingComputer, 2026-12-11](https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/)). By the minister's account on 2026-12-11, access to the basic registers was restored overnight and the electronic identity service on Friday morning ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).
   97  
   98  **Exposure:** Public bodies whose identity, register and portal services sit on the same internal network as their back office. Deputy Minister Klučka says the attack came through an internet-connected application of a trade union that operates outside the ministry ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)); Deník N's unconfirmed source claim of a known Microsoft flaw is a separate report, and scope is by dependency, not by product.
   99  
  100  **Detection:** The sources give no technical account of attacker tooling or on-host behaviour. Klučka says the address of the account from which the attack was activated dates from 2014 and was last active in August 2025 ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)); the sources do not say whether a flaw or valid credentials were used. The telemetry to check is the authentication logs of the administration's network for sign-ins by accounts dormant for months, and the inventory of outside-party applications that face the internet and connect to it. Deník N's unconfirmed link to NemesIIS (CVE-2026-142748) remains a reason to check hosts that were unpatched and reachable since Microsoft announced the flaw and issued its fix, which Novinky.cz reports came two days before the attack ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).
  101  
  102  **Defender takeaway:** Map which citizen portals, registers and emergency-service apps depend on one network or one set of agenda servers, and decide beforehand what a whole-network shutdown would cut, because the ministry's precaution took identity-document issuance offline for at least a day. Also inventory the internet-facing applications that outside parties (associations, unions, suppliers) run and that connect to your network, and the accounts that can still sign in after months of inactivity, since the deputy minister names an outside party's application and an account address last active in August 2025 in this attack ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)).
  103  
  104  ## Update — 2026-12-13T04:22:49Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 254 words, lines 104-111
  112  ## Update — 2026-12-15T04:34:05Z
  113  
  114  The wire agency ČTK reports that Deputy Interior Minister Lukáš Klučka said on the evening of 2026-12-14, after an extraordinary session of the crisis staff, that the cyberattack came through an application of a trade union that operates outside the ministry, and that the application was connected to the external internet ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)). According to Klučka, the address of the account from which the attack was activated dates from 2014 and was last active in August 2025 ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)). The sources do not say whether the application was exploited through a flaw or reached with valid credentials.
  115  
  116  ČTK also reports that the attack paralysed the Citizen Portal and destroyed the ministry's internal network, that Interior Minister Lubomír Metnar repeated that remediation and building a new internal network may take weeks, and that internet connections and the case-file system remain down ([Deník.cz (ČTK), 2026-12-14](https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/)). Metnar said it cannot yet be confirmed whether the attack came from the direction of, for example, China or Russia, and Klučka said there are indications of a relation between this attack and the one revealed the year before, which ČTK dates from October 2023, unnoticed until February 2025 and confirmed in June 2025 ([Deník.cz (ČTK), 2026-12-14](https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/)). The State Security Council was to take up the situation on the morning of 2026-12-15 ([Deník.cz (ČTK), 2026-12-14](https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4deca8cb30a3f11e30ef24249d8694d56786546f: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Czech Interior Ministry shuts down its network after a cyberattack: regi
headline: "Czech Interior Ministry [-shuts its network after-]{+attack came through+} a [-cyberattack; vector unconfirmed, register services returning"-]{+trade union's internet-connected application, deputy minister says"+}
@@ -7 +7 @@ summary: >
… Public Administration Portal and the eDoklady app offline on 2026-12-11. [-The ministry says it is working two hypotheses for the vector and a deputy minister says a link to the Microsoft flaws published that week is far from confirmed; register-]{+Register+} services were being restored by 2026-12-12. {+A deputy minister said on 2026-12-14 that the attack came through an … (46 words, whole in the current state above) … used, and the minister said rebuilding the internal network may take weeks.+}
@@ -9 +9 @@ discovered_at: "2026-12-12T04:27:10Z"
updated_at: [-"2026-12-13T04:22:49Z"-]{+"2026-12-15T04:34:05Z"+}
@@ -49,0 +50,8 @@ sources:
  {+- url: "https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/"+}
{+    publisher: "Deník.cz (ČTK wire)"+}
{+    date: "2026-12-14"+}
{+    role: corroborating+}
{+  - url: "https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek"+}
{+    publisher: "forum24.cz (the same ČTK wire)"+}
{+    date: "2026-12-14"+}
{+    role: corroborating+}
@@ -53 +61 @@ verification: multi-source
sourcing_note: "The shutdown and recovery rest on the ministry's own {+press-conference+} statements[-at its press conference,-] as the Czech trade press reports [-them,-]{+them+} and on an announcement[-that-] BleepingComputer quotes [-and links-]{+from dia.gov.cz; the route through a trade union's application rests+} on [-dia.gov.cz.-]{+the deputy minister's remarks as the wire agency ČTK reports them, with no technical account published.+} The vulnerability link rests on one unnamed source quoted by …
@@ -75,0 +84,9 @@ updates:
  {+- at: "2026-12-15T04:34:05Z"+}
{+    run_id: 2026-12-15T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Deputy Interior Minister Klučka said on 2026-12-14 that the attack came through an+}
{+      internet-connected application of a trade union outside the ministry; ČTK reported that the internal+}
{+      network was destroyed, and the minister said rebuilding it may take weeks. The sources do not say+}
{+      whether a flaw or a valid account was used.+}
{+    fields: [body, headline, sources, sourcing_note, summary]+}
@@ -79 +96 @@ migrated_from: null
… operational control systems and the 112 and 150 lines stayed [-up, and that-]{+up while+} the operators of [-RescueNavigator, the-]{+its RescueNavigator+} app[-fire units use to talk to the operations centres,-] suspended it as a precaution ([POŽÁRY.cz, 2026-12-11](https://www.pozary.cz/clanek/311275-kyberneticky-utok-na-ministerstvo-vnitra-zasahl-i-hasice-mimo-provoz-je-aplikace-rescuenavigator/)). Deník N quotes …
@@ -81 +98 @@ The Czech Ministry of the Interior took its IT systems offline as a precaution a
… sit on the same internal network as their back office. [-The only reported vector is-]{+Deputy Minister Klučka says the attack came through an internet-connected application of a trade union that operates outside the ministry ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek));+} Deník N's unconfirmed source claim of[-an attack through-] a known Microsoft [-flaw, so-]{+flaw is a separate report, and+} scope is by dependency, not by product.
@@ -83 +100 @@ The Czech Ministry of the Interior took its IT systems offline as a precaution a
**Detection:** The sources [-describe-]{+give+} no {+technical account of+} attacker [-behaviour beyond-]{+tooling or on-host behaviour. Klučka says+} the [-shutdown and an unusually high volume-]{+address+} of [-operations. The only reported access path, an exploited flaw-]{+the account from which the attack was activated dates from 2014 and was last active+} in {+August 2025 ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)); the sources do not say whether+} a [-public-facing application,-]{+flaw or valid credentials were used. The telemetry to check+} is {+the authentication logs of the administration's network for sign-ins by accounts dormant for months, and the inventory of outside-party applications that face the internet and connect to it.+} Deník N's unconfirmed link to [-NemesIIS, CVE-2026-142748, which Microsoft fixed the day it announced it and which Novinky reports as exploited in real attacks ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479));-]{+NemesIIS (CVE-2026-142748) remains a reason to+} check hosts that were unpatched and reachable since {+Microsoft announced+} the [-fix was released for compromise.-]{+flaw and issued its fix, which Novinky.cz reports came two days before the attack ([Novinky.cz, 2026-12-11](https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479)).+}
@@ -85 +102 @@ The Czech Ministry of the Interior took its IT systems offline as a precaution a
… precaution took identity-document issuance offline for at least a day. [-The NemesIIS link is unconfirmed, so it is a reason-]{+Also inventory the internet-facing applications that outside parties (associations, unions, suppliers) run and that connect+} to [-prioritise patching for-]{+your network, and the accounts+} that [-flaw, not a finding.-]{+can still sign in after months of inactivity, since the deputy minister names an outside party's application and an account address last active in August 2025 in this attack ([forum24.cz (ČTK), 2026-12-14](https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek)).+}
@@ -93,0 +111,6 @@ Two other Czech bodies took precautions the same days. The State Institute for D

{+## Update — 2026-12-15T04:34:05Z+}

{+The wire agency ČTK reports that Deputy Interior Minister Lukáš Klučka said … (99 words, whole in the current state above) … the application was exploited through a flaw or reached with valid credentials.+}

{+ČTK also reports that the attack paralysed the Citizen Portal and destroyed … (121 words, whole in the current state above) … take up the situation on the morning of 2026-12-15 ([Deník.cz (ČTK), 2026-12-14](https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/)).+}

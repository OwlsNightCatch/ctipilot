# review entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md against 29bd48b087c2e1f368deedca9c6a7c31cc1e1817 for 2026-12-16T0355Z-intel: current state and every change whole; collapsed: sources 2/2, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-125690, TeamViewer clients: critical vulnerability chain that could allow code execution over a network, fixed in 15.84.7 on desktop (CVSS 10.0)"
    5  headline: "TeamViewer CVE-2026-125690: knowing a TeamViewer ID and connecting could run code; fixed in 15.84.7 on desktop"
    6  summary: >
    7    TeamViewer bulletin TV-2026-1017 (issued 2026-12-07, last updated 2026-12-15) reports a critical vulnerability chain (CVE-2026-125690, CVSS 3.1 10.0) in its clients that could let an unauthenticated remote attacker execute code with the privileges of the TeamViewer service. An attacker must know the target's TeamViewer ID and be able to initiate a connection, with no authentication or approval required; LAN-only installations may also be affected. The bulletin lists a fixed build for every client it names, including 15.84.7 on desktop, and TeamViewer had no indication of exploitation at publication.
    8  discovered_at: "2026-12-10T04:51:22Z"
    9  updated_at: "2026-12-16T04:44:27Z"
   10  event_date: "2026-12-07"
   11  run_id: 2026-12-10T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, zero-click, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:teamviewer-full-client", "product:teamviewer-host", "product:teamviewer-portable", "product:teamviewer-quick-support"]
   18  techniques: [T1190]
   19  affected_products: ["TeamViewer Full Client", "TeamViewer Host", "TeamViewer Quick Support", "TeamViewer Portable"]
   20  cves:
   21    - id: CVE-2026-125690
   22      cvss: "10.0"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available]
   28      affected: "TeamViewer clients (Full Client, Host, Quick Support, Portable, Windows ARM Client, mobile clients, Assist AR and the Android SDK) not running the fixed builds; the bulletin states no affected range"
   29      fixed: "15.84.7 on the Windows, Linux and macOS desktop clients, Portable and the Windows ARM client; the other clients per the bulletin's fixed-versions table"
   30  sources:
        … 2 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 31-38
   39  closed_sources: []
   40  evidence:
        … 1 evidence record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 41-43
   44  verification: single-source
   45  sourcing_note: >
   46    TeamViewer's bulletin is the only source for the flaw; BleepingComputer relays its statements of 2026-12-07, including that there is no public proof of concept. CISA's catalogue did not list the flaw as of 2026-12-15.
   47  confidence: medium
   48  references: []
   49  deep_dive: false
   50  deep_dive_category: null
   51  org_triage: null
   52  classification:
   53    reliability: A
   54    credibility: 2
   55  watchlist_hit: false
   56  actions:
   57    - "Inventory every TeamViewer installation, LAN-only installs included, and update each to the fixed build for its client and platform (15.84.7 on Windows, Linux and macOS desktops) now; stop the TeamViewer application and service on any endpoint whose update must wait, because an attacker who knows the device's TeamViewer ID and can start a connection needs no authentication or approval."
   58  updates:
   59    - at: "2026-12-16T04:44:27Z"
   60      run_id: 2026-12-16T0355Z-intel
   61      type: update
   62      summary: >
   63        TeamViewer's bulletin TV-2026-1017, last updated 2026-12-15, now publishes the attack requirements:
   64        an attacker must know the target's TeamViewer ID and be able to initiate a connection, with no
   65        authentication or approval required, and LAN-only installations may also be affected. The
   66        fixed-versions table now lists 15.84.2 for the iOS builds of Quick Support and Assist AR.
   67      fields: [actions, body, cves, headline, priority, sourcing_note, summary]
   68  migrated_from: null
   69  ---
   70  
   71  TeamViewer's bulletin TV-2026-1017, last updated on 2026-12-15, reports a critical vulnerability chain in its clients, reported through its bug bounty program, that could let an unauthenticated remote attacker execute arbitrary code on an affected device, and scores it CVSS 3.1 10.0 ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). Its technical background names insufficient authentication validation that could let an attacker bypass certain security checks and out-of-bounds memory access that could be exploited for code execution, which combined could compromise a device without user interaction ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). An attacker needs to know the target's TeamViewer ID and be able to initiate a connection to the affected client; neither prior authentication nor user interaction or approval of a remote-control session is required, and code could run with the privileges of the TeamViewer service or daemon ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). Devices that cannot receive connection requests from an attacker are not exposed to this scenario, and LAN-only installations may also be affected by an attacker inside the network ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).
   72  
   73  TeamViewer says it had no indication of exploitation in the wild at publication ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)), and BleepingComputer relays that, to the vendor's knowledge, the chain was not publicly known before the bulletin ([BleepingComputer, 2026-12-07](https://www.bleepingcomputer.com/news/security/teamviewer-urges-customers-to-patch-max-severity-rce-chain/)). Its fixed-versions table gives 15.84.7 for the Windows, Linux and macOS desktop clients (Full Client, Host, Quick Support), Portable and the Windows ARM client, and separate builds for the mobile, Assist AR and Android SDK clients and for versions 15.64, 14.7 and 13.2, where the Full Client of 14.7 and 13.2 updates only in-product ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). TeamViewer DEX, Frontline and Engage are not affected ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). As a precaution TeamViewer applied temporary server-side measures that restrict new connections to affected devices while certain previously established connection relationships keep working; they do not replace the update, and updating removes them ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).
   74  
   75  **Exposure:** every TeamViewer client without its fixed build whose device can receive a connection request from an attacker, LAN-only installations included; TeamViewer lists a fixed build per client and platform and states no affected range. Customers using Conditional Access have an additional layer, because exploitation is then limited to connections the defined rules permit, provided the rules and devices are properly configured ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).
   76  
   77  **Defender takeaway:** update every TeamViewer client to its fixed build, which TeamViewer urges immediately, LAN-only installations included, and stop the TeamViewer applications and services on any endpoint that cannot be updated yet, as TeamViewer advises; enable automatic updates so later fixes arrive without a campaign ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).
   78  
   79  ## Update — 2026-12-16T04:44:27Z
   80  
   81  TeamViewer's bulletin, whose last-update stamp reads 2026-12-15, now publishes its technical background and attack requirements. An attacker must know the target device's TeamViewer ID and be able to initiate a connection to the affected client; neither prior authentication nor user interaction or approval of a remote-control session is required, and code could run with the privileges of the TeamViewer service or daemon ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). Installations restricted to local network connections may also be affected by an attacker inside the network, and TeamViewer recommends updating those too ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). Customers using Conditional Access get an additional layer, because exploitation is then limited to connections the defined rules permit, provided the rules and devices are properly configured ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).
   82  
   83  The earlier text said TeamViewer was withholding technical details; the bulletin now carries them and states it has no indication of exploitation in the wild at publication ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). The bulletin's fixed-versions table lists 15.84.2 for the iOS builds of Quick Support and Assist AR, replacing the two build numbers given earlier ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 29bd48b087c2e1f368deedca9c6a7c31cc1e1817: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-125690, TeamViewer clients: critical vulnerability chain that c
headline: "TeamViewer CVE-2026-125690: [-code-execution chain-]{+knowing a TeamViewer ID and connecting could run code;+} fixed [-(15.84.7-]{+in 15.84.7+} on [-desktop); no exploitation known, details withheld"-]{+desktop"+}
@@ -7,2 +7 @@ summary: >
  TeamViewer bulletin TV-2026-1017 [-of 2026-12-07-]{+(issued 2026-12-07, last updated 2026-12-15)+} reports a critical vulnerability chain (CVE-2026-125690, CVSS 3.1 10.0) in its[-desktop, mobile and legacy-] clients that could let an {+unauthenticated remote+} attacker execute code [-over-]{+with the privileges of the TeamViewer service. An attacker must know the target's TeamViewer ID and be able to initiate a connection, with no authentication or approval required; LAN-only installations may also be affected. The bulletin lists+} a[-network;-] fixed [-builds exist-]{+build+} for [-all supported platforms,-]{+every client it names, including 15.84.7 on desktop, and+} TeamViewer [-sees-]{+had+} no indication of [-exploitation, and technical details are withheld until users have updated.-]
[-  TeamViewer's server-side measure lets affected versions accept only partners that connected before, so new connections work only after the update.-]{+exploitation at publication.+}
@@ -10 +9 @@ discovered_at: "2026-12-10T04:51:22Z"
updated_at: [-null-]{+"2026-12-16T04:44:27Z"+}
@@ -13 +12 @@ run_id: 2026-12-10T0355Z-intel
priority: [-notable-]{+high+}
@@ -30 +29 @@ cves:
    fixed: "15.84.7 [-(Windows, Linux,-]{+on the Windows, Linux and+} macOS desktop clients, [-Windows ARM); 15.84.325 (Quick Support Android); 15.84.419 (Quick Support iOS); 15.84.326 (Host Android); 15.84.322 (Assist AR Android); 15.84.425 (Assist AR iOS); 15.84.317 (Assist AR Smartglasses); 15.84.316 (Android TeamViewerSDK); 15.64.12 (v15.64 for Windows 7-]{+Portable+} and [-8); 14.7.48883 (v14.7); 13.2.36233 (v13.2 Windows), 13.2.154025 (v13.2 Linux), 13.2.154024 (v13.2 macOS)"-]{+the Windows ARM client; the other clients per the bulletin's fixed-versions table"+}
@@ -47 +46 @@ sourcing_note: >
  TeamViewer's bulletin is the only source for the [-flaw and withholds its technical details;-]{+flaw;+} BleepingComputer relays [-the vendor's-]{+its+} statements [-and adds the unauthenticated, no-interaction characterisation. TeamViewer says-]{+of 2026-12-07, including that+} there is no public proof of [-concept, relayed by BleepingComputer, and-]{+concept.+} CISA's catalogue [-of 2026-12-09 does-]{+did+} not list [-it.-]{+the flaw as of 2026-12-15.+}
@@ -57,2 +56,12 @@ watchlist_hit: false
actions:
  [-[]-]{+- "Inventory every TeamViewer installation, LAN-only installs included, and update each to … (60 words, whole in the current state above) … TeamViewer ID and can start a connection needs no authentication or approval."+}
updates:
  [-[]-]{+- at: "2026-12-16T04:44:27Z"+}
{+    run_id: 2026-12-16T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      TeamViewer's bulletin TV-2026-1017, last updated 2026-12-15, now publishes the attack requirements:+}
{+      an attacker must know the target's TeamViewer ID and be able to initiate a connection, with no+}
{+      authentication or approval required, and LAN-only installations may also be affected. The+}
{+      fixed-versions table now lists 15.84.2 for the iOS builds of Quick Support and Assist AR.+}
{+    fields: [actions, body, cves, headline, priority, sourcing_note, summary]+}
@@ -62 +71 @@ migrated_from: null
TeamViewer's bulletin [-TV-2026-1017 of 2026-12-07-]{+TV-2026-1017, last updated on 2026-12-15,+} reports a critical vulnerability chain in its clients, reported through its bug bounty program, that could let an {+unauthenticated remote+} attacker execute {+arbitrary+} code on {+an+} affected [-devices over a network,-]{+device,+} and scores it CVSS 3.1 10.0 ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). [-BleepingComputer writes-]{+Its technical background names insufficient authentication validation+} that [-unauthenticated attackers can exploit it in low-complexity attacks without user interaction,-]{+could let an attacker bypass certain security checks+} and {+out-of-bounds memory access+} that {+could be exploited for code execution, which combined could compromise a device without user interaction ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). An attacker needs to know the target's+} TeamViewer [-Remote, Tensor-]{+ID+} and [-ONE are-]{+be able to initiate a connection to the+} affected [-while DEX, Frontline-]{+client; neither prior authentication nor user interaction or approval of a remote-control session is required,+} and [-Engage-]{+code could run with the privileges of the TeamViewer service or daemon ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). Devices that cannot receive connection requests from an attacker+} are not [-([BleepingComputer, 2026-12-07](https://www.bleepingcomputer.com/news/security/teamviewer-urges-customers-to-patch-max-severity-rce-chain/)). TeamViewer is withholding technical details for now-]{+exposed to this scenario,+} and [-will publish them in-]{+LAN-only installations may also be affected by+} an [-update to the bulletin once users have had-]{+attacker inside+} the [-opportunity to update-]{+network+} ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).
@@ -64 +73 @@ TeamViewer's bulletin TV-2026-1017 of 2026-12-07 reports a critical vulnerabilit
[-The vendor-]{+TeamViewer+} says [-there is-]{+it had+} no indication of exploitation [-at-]{+in+} the [-time of-]{+wild at+} publication {+([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)),+} and {+BleepingComputer relays+} that, to [-its-]{+the vendor's+} knowledge, the chain was not publicly known before the bulletin ([BleepingComputer, 2026-12-07](https://www.bleepingcomputer.com/news/security/teamviewer-urges-customers-to-patch-max-severity-rce-chain/)). [-Fixed versions are-]{+Its fixed-versions table gives+} 15.84.7 for the Windows, Linux and macOS desktop clients (Full Client, Host, Quick Support), Portable and the Windows ARM client,[-15.84.325-] and [-15.84.419 for Quick Support on Android and iOS, 15.84.326 for Host on Android, 15.84.322 and 15.84.425-]{+separate builds+} for {+the mobile,+} Assist AR[-on Android-] and[-iOS, 15.84.317 for Assist AR Smartglasses, 15.84.316 for the-] Android [-SDK, 15.64.12 for version 15.64 on Windows 7-]{+SDK clients+} and[-8, 14.7.48883-] for [-version-]{+versions 15.64,+} 14.7 and [-13.2.36233, 13.2.154025 and 13.2.154024 for version 13.2 on Windows, Linux and macOS,-]{+13.2,+} where the Full Client {+of 14.7 and 13.2+} updates only in-product ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)). {+TeamViewer DEX, Frontline and Engage are not affected ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).+} As a precaution TeamViewer [-added a-]{+applied temporary+} server-side [-measure: devices running an affected version accept connections only from partners-]{+measures+} that [-have connected to them before, and-]{+restrict+} new connections [-become possible once-]{+to affected devices while certain previously established connection relationships keep working;+} they [-are updated, a measure the vendor says does-]{+do+} not replace the [-update ([BleepingComputer, 2026-12-07](https://www.bleepingcomputer.com/news/security/teamviewer-urges-customers-to-patch-max-severity-rce-chain/)).-]{+update, and updating removes them ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).+}
@@ -66 +75 @@ The vendor says there is no indication of exploitation at the time of publicatio
**Exposure:** {+every TeamViewer client without its fixed build whose device can receive a connection request from an attacker, LAN-only installations included;+} TeamViewer lists a fixed build per client and platform and states no affected [-range or configuration condition; until a device is updated, the server-side measure lets it accept connections only from partners that-]{+range. Customers using Conditional Access+} have [-connected-]{+an additional layer, because exploitation is then limited+} to [-it before-]{+connections the defined rules permit, provided the rules and devices are properly configured+} ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).
@@ -68 +77,7 @@ The vendor says there is no indication of exploitation at the time of publicatio
… TeamViewer client to its fixed build, which TeamViewer urges immediately, {+LAN-only installations included,+} and stop the TeamViewer applications and services on any endpoint … enable automatic updates so later fixes arrive without a campaign [-([BleepingComputer, 2026-12-07](https://www.bleepingcomputer.com/news/security/teamviewer-urges-customers-to-patch-max-severity-rce-chain/)).-]{+([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).+}

{+## Update — 2026-12-16T04:44:27Z+}

{+TeamViewer's bulletin, whose last-update stamp reads 2026-12-15, now publishes its technical background … (117 words, whole in the current state above) … rules permit, provided the rules and devices are properly configured ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).+}

{+The earlier text said TeamViewer was withholding technical details; the bulletin now … (54 words, whole in the current state above) … and Assist AR, replacing the two build numbers given earlier ([TeamViewer, 2026-12-07](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)).+}

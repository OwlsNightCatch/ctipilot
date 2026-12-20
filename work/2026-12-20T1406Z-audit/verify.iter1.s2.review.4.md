# review entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 12/13, evidence 2/2, updates 6/7, sections 6/7 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CODESYS Control CVE-2026-127148: unauthenticated out-of-bounds write in the online protocol gives remote code execution on the controller (CVSS 3.1 9.8)"
    5  headline: "CODESYS Control: unauthenticated RCE (9.8), two public PoCs, honeypot exploit attempt seen; restrict online services"
    6  summary: >
    7    CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30: CVE-2026-127148 (CVSS 3.1 9.8) lets an unauthenticated remote attacker run code on a controller with one crafted packet sent through the CODESYS online protocol. Windows and RTE products are fixed in version 3.5.22.50; the Linux, ARM and PLC-vendor runtimes wait for version 4.24.0.0, planned for December 2026. Ostorlab reports two public proof-of-concept repositories, and Limes Security logged the first exploit attempt on its honeypots on 2026-12-16; the advisory says nothing about exploitation.
    8  discovered_at: "2026-12-01T04:45:00Z"
    9  updated_at: "2026-12-20T15:28:34Z"
   10  event_date: "2026-11-30"
   11  run_id: 2026-12-01T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, ot-ics, rce, pre-auth, poc-public, patch-available]
   15  regions: [global, europe]
   16  sectors: [manufacturing]
   17  entities: ["product:schneider-electric-modicon-m241", "product:schneider-electric-modicon-m251", "product:schneider-electric-modicon-m262", "product:schneider-electric-modicon-m660", "product:schneider-electric-pacdrive-3-lmc", "product:vivavis-acos-750"]
   18  techniques: [T1190, T1210]
   19  affected_products: ["CODESYS Control RTE (SL)", "CODESYS Control Win (SL)", "CODESYS Control for Linux SL", "CODESYS Control for PFC200 SL", "CODESYS Control for PLCnext SL", "Schneider Electric Modicon M241", "Schneider Electric Modicon M251", "Schneider Electric Modicon M262", "Schneider Electric Modicon M660", "Schneider Electric PacDrive 3 LMC", "Schneider Electric Easy Modicon M310", "Schneider Electric HMISCU", "Schneider Electric Battery Energy Storage System (BESS)", "Schneider Electric EcoStruxure Microgrid Operations – Medium (EMO-M)", "VIVAVIS ACOS 750", "Lenze PLC Designer", "Lenze i950", "Lenze c430", "Lenze c520", "Lenze c530", "Lenze c550", "Lenze i650 motec"]
   20  cves:
   21    - id: CVE-2026-127148
   22      cvss: "9.8"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available, mitigation-only]
   28      affected: "CODESYS Control RTE (SL), Control Win (SL), Runtime Toolkit and the other Windows products 3.0.0.0 up to below 3.5.22.50; Control for Linux SL, Linux ARM SL, PFC100, PFC200, PLCnext, Raspberry Pi and the other SL runtimes 3.5.0.0 up to below 4.24.0.0"
   29      fixed: "3.5.22.50 for the Windows and RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL runtimes, planned for December 2026"
   30    - id: CVE-2026-127071
   31      cvss: "8.1"
   32      epss: null
   33      type: memory-corruption
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available, mitigation-only]
   37      affected: "CODESYS Control runtimes with an active web server: Windows and RTE products 3.5.0.0 up to below 3.5.22.50; Linux, ARM and PLC-vendor SL runtimes 3.5.0.0 up to below 4.24.0.0"
   38      fixed: "3.5.22.50 for the Windows and RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL runtimes, planned for December 2026"
   39    - id: CVE-2026-79626
   40      cvss: "7.5"
   41      epss: null
   42      type: dos
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available, mitigation-only]
   46      affected: "CODESYS Control runtimes with an active web server: Windows and RTE products 3.5.0.0 up to below 3.5.22.50; Linux, ARM and PLC-vendor SL runtimes 3.5.0.0 up to below 4.24.0.0"
   47      fixed: "3.5.22.50 for the Windows and RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL runtimes, planned for December 2026"
   48    - id: CVE-2026-127072
   49      cvss: "7.5"
   50      epss: null
   51      type: info-disclosure
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "CODESYS Control runtimes with an active web server: Windows and RTE products 3.5.0.0 up to below 3.5.22.50; Linux, ARM and PLC-vendor SL runtimes 3.5.0.0 up to below 4.24.0.0"
   56      fixed: "3.5.22.50 for the Windows and RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL runtimes, planned for December 2026"
   57  sources:
        … 12 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 58-105
  106    - url: "https://download.se.com/files?p_Doc_Ref=SEVD-2026-341-01&p_enDocType=Security+and+Safety+Notice&p_File_Name=SEVD-2026-341-01.pdf"
  107      publisher: "Schneider Electric (SEVD-2026-341-01)"
  108      date: "2026-12-07"
  109      role: primary
  110  closed_sources: []
  111  evidence:
        … 2 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 112-117
  118  verification: single-source
  119  sourcing_note: >
  120    CERT@VDE's coordinated advisory for CODESYS GmbH is the origin of the CVSS 3.1 9.8 score, which CSIRT Italia, Limes and Ostorlab restate, while the EUVD record of the same CNA data shows CVSS 4.0 9.3. Public proof-of-concept status rests on CSIRT Italia's alert, which names no location for it, and on Ostorlab's revision of 2026-12-05, which describes two public repositories; Limes Security says it withholds its own exploit details.
  121  confidence: medium
  122  references: []
  123  deep_dive: false
  124  deep_dive_category: null
  125  org_triage: null
  126  classification:
  127    reliability: A
  128    credibility: 2
  129  watchlist_hit: false
  130  actions:
  131    - "Restrict the CODESYS online-protocol service and the web-visualization HTTP and WebSocket service of every CODESYS Control runtime to named engineering workstations and operator panels by firewall or segmentation and update the Windows and RTE products to 3.5.22.50, because CVE-2026-127148 gives unauthenticated attackers code execution on the controller and the three web-server flaws could let them crash it, read its memory or potentially run code and the Linux, ARM and PLC-vendor runtimes have no fixed release until 4.24.0.0 in December 2026."
  132  updates:
  133  … 2026-12-02T04:49:52Z update: CERT@VDE's second CODESYS Control advisory, VDE-2026-116, adds three unauthenticated flaws in the runtime's web server (CVSS 3.1 8.1, 7.5 and 7.5), fixed in the same builds, with a WebSocket switch that covers two of them and no mitigation for the third.
  141  … 2026-12-05T04:43:24Z update: CSIRT Italia's alert of 2026-12-04 says a public proof of concept exists for CVE-2026-127148, while Limes Security says it is withholding its exploit details and Ostorlab reported none public as of 2026-12-03. Limes, which says it demonstrated code execution on three runtimes and a Modicon M241, counted 1,094 internet-reachable controllers, none of the 417 in its headline figures with a known version patched.
  151  … 2026-12-06T14:57:35Z update: Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories for CVE-2026-127148 (2026-12-01 and 2026-12-04), one of them claiming network-only code execution against Linux and Windows runtimes, and still no in-the-wild exploitation or CISA KEV listing.
  159  … 2026-12-10T05:03:51Z update: Limes's changelog reports that Schneider Electric lists Modicon M241, M251, M262, M660 and PacDrive 3 LMC as affected in all versions with fixes planned, and VIVAVIS lists ACOS 750 firmware 7.x, 8.x and 9.x with an update in preparation. Limes also reports that a source passed the CODESYS protocol handshake on a honeypot on 5 December; its item of 4 December says no confirmed exploitation in the wild was known.
  169  … 2026-12-13T15:23:22Z correction: Limes' PLC2Shell pages, last modified on 2026-12-10, say it demonstrated code execution on an OEM PLC built on the CODESYS runtime, where Ostorlab's account names a Schneider Electric Modicon M241, and its revised count from the 3 December scan is 1,287 internet-reachable controllers in 44 countries, none of the 591 with a known version patched, against a first count of 1,094 in 43 countries.
  179  … 2026-12-17T04:44:39Z update: Limes Security's changelog reports the first exploit attempt on its honeypots, on 2026-12-16, so its status for CVE-2026-127148 is now exploitation attempts observed, with nothing following; its detection guide of 2026-12-16 adds the network signal for the online-protocol flaw (data blocks sent far out of order before any login, also on encrypted sessions), the default CODESYS ports to watch, signs of a break-in, the file and package versions that mark a fixed runtime, the service request with command ID 0xFFFF that the public exploits also send, and a Zeek analyser's out-of-order-block alert.
  191    - at: "2026-12-20T15:28:34Z"
  192      run_id: 2026-12-20T1406Z-audit
  193      type: update
  194      summary: >
  195        Schneider Electric's revised advisory (version 4.0.0, 2026-12-18) adds Easy Modicon M310, HMISCU,
  196        BESS, EMO-M and HMI tools with a Codesys driver, and Lenze pre-notified that PLC Designer, i950,
  197        c430 to c550 and i650 motec are affected; the action keeps the advisory's possible-impact wording
  198        for the web-server flaws.
  199      fields: [actions, affected_products, sources, body]
  200  migrated_from: null
  201  ---
  202  
  203  CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30 for the CODESYS Control runtime: the CmpChannelMgr and CmpChannelMgrEmbedded components check the length of online service packets improperly, an out-of-bounds write, so one crafted packet sent through the CODESYS online protocol lets an unauthenticated remote attacker execute arbitrary code on the controller (CVE-2026-127148, CVSS 3.1 9.8; the EUVD record of the same CNA data shows CVSS 4.0 9.3) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/); [ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145)). The advisory's four other flaws need authentication and cause denial of service, change redundancy settings or make redundant PLCs stop controlling the process, or alter the persistence of debug breakpoints ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); VDE-2026-170 adds two flaws in the Linux and QNX platform adaptation layer, one giving code execution to an authenticated high-privileged attacker and one disclosing memory information to a low-privileged one ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-170/)), and VDE-2026-171 adds two unauthenticated denial-of-service flaws in the TCP and UDP network stack of CODESYS Control RTE (CVSS 3.1 7.5 each) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-171/)). VDE-2026-116 adds three unauthenticated flaws in the CmpWebServer component that serves web visualizations (CVE-2026-127071, CVE-2026-79626 and CVE-2026-127072), fixed in the same builds ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  204  
  205  Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, Gateway, HMI SL and others) are fixed in 3.5.22.50. The Linux, ARM and PLC-vendor runtimes (Control for Linux SL, Linux ARM SL, PFC100 and PFC200 SL, PLCnext SL, Raspberry Pi SL and others) are fixed in 4.24.0.0, whose release is planned for December 2026 ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). The advisory says nothing about exploitation.
  206  
  207  **Exposure:** any controller or soft PLC that runs a listed CODESYS Control runtime, including the runtimes inside other vendors' PLCs and touch panels named in the product list, whose online-protocol service answers hosts other than engineering workstations ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)), or whose web server is active, which by default requires a running application with an enabled Web Visualization ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  208  
  209  **Detection:** in industrial network monitoring, connections to a controller's online-protocol service from any host other than an engineering workstation or gateway; on a controller that untrusted hosts could reach, compare the running application and settings with a known-good copy, because code execution on the runtime gives the attacker the controller ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); for the web server, HTTP or WebSocket requests to a controller from hosts other than operator panels, and runtime crashes or restarts. Limes Security describes a pre-login signal for the online-protocol flaw: data blocks arriving far out of order, which normal clients never send, even on encrypted sessions ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/detect/)).
  210  
  211  **Defender takeaway:** CERT@VDE's mitigation is to restrict network access to the online-protocol services with firewalls and segmentation, allow only trusted systems, keep devices off the internet and use a VPN with strong authentication where remote access is needed ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). Update the Windows and RTE products to 3.5.22.50 now; for the Linux, ARM and PLC-vendor runtimes that restriction is the advisory's only mitigation until version 4.24.0.0 ships ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)), and two public proof-of-concept repositories now exist; Limes's honeypots logged the first exploit attempt on 2026-12-16, with nothing following ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/changelog/)), and Ostorlab reported no in-the-wild exploitation as of 2026-12-05 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)). For the web server, disabling its WebSocket with WebSocketSupportDisabled=1 in the CmpWebServer section covers CVE-2026-79626 and CVE-2026-127071 only, and the advisory gives no mitigation for CVE-2026-127072 ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  212  
  213  ## Update — 2026-12-02T04:49:52Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 169 words, lines 213-216
  217  ## Update — 2026-12-05T04:43:24Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 263 words, lines 217-224
  225  ## Update — 2026-12-06T14:57:35Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 88 words, lines 225-228
  229  ## Update — 2026-12-10T05:03:51Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 177 words, lines 229-234
  235  ## Correction — 2026-12-13T15:23:22Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 115 words, lines 235-238
  239  ## Update — 2026-12-17T04:44:39Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 270 words, lines 239-244
  245  ## Update — 2026-12-20T15:28:34Z
  246  
  247  Schneider Electric revised its advisory SEVD-2026-341-01 to version 4.0.0 on 2026-12-18. Besides the Modicon PLCs it now lists Easy Modicon M310 (added in version 3.0.0 on 2026-12-09), HMISCU, the Battery Energy Storage System (BESS) and EcoStruxure Microgrid Operations – Medium (EMO-M) as affected in all versions, and GP-Pro EX, Vijeo Designer, EcoStruxure Operator Terminal Expert and Pro-face BLUE in combination with the listed HMIs; it says remediation is planned for future versions and gives mitigations ([Schneider Electric, 2026-12-07](https://download.se.com/files?p_Doc_Ref=SEVD-2026-341-01&p_enDocType=Security+and+Safety+Notice&p_File_Name=SEVD-2026-341-01.pdf)). Limes's changelog also reports a Lenze pre-notification: PLC Designer, i950, the c430, c520, c530 and c550 controllers and i650 motec are affected in all versions, fixes will follow and an advisory will come through CERT@VDE ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/changelog/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-12-01T04:45:00Z"
updated_at: [-"2026-12-17T04:44:39Z"-]{+"2026-12-20T15:28:34Z"+}
@@ -19 +19 @@ techniques: [T1190, T1210]
… M262", "Schneider Electric Modicon M660", "Schneider Electric PacDrive 3 LMC", {+"Schneider Electric Easy Modicon M310", "Schneider Electric HMISCU", "Schneider Electric Battery Energy Storage System (BESS)", "Schneider Electric EcoStruxure Microgrid Operations – Medium (EMO-M)",+} "VIVAVIS ACOS [-750"]-]{+750", "Lenze PLC Designer", "Lenze i950", "Lenze c430", "Lenze c520", "Lenze c530", "Lenze c550", "Lenze i650 motec"]+}
@@ -105,0 +106,4 @@ sources:
  {+- url: "https://download.se.com/files?p_Doc_Ref=SEVD-2026-341-01&p_enDocType=Security+and+Safety+Notice&p_File_Name=SEVD-2026-341-01.pdf"+}
{+    publisher: "Schneider Electric (SEVD-2026-341-01)"+}
{+    date: "2026-12-07"+}
{+    role: primary+}
@@ -127 +131 @@ actions:
… update the Windows and RTE products to 3.5.22.50, because CVE-2026-127148 {+gives unauthenticated attackers code execution on the controller+} and the three web-server flaws [-give unauthenticated attackers code execution, a-]{+could let them+} crash [-or-]{+it, read its+} memory [-disclosure on the controller-]{+or potentially run code+} and the Linux, ARM and PLC-vendor runtimes have no fixed …
@@ -186,0 +191,9 @@ updates:
  {+- at: "2026-12-20T15:28:34Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Schneider Electric's revised advisory (version 4.0.0, 2026-12-18) adds Easy Modicon M310, HMISCU,+}
{+      BESS, EMO-M and HMI tools with a Codesys driver, and Lenze pre-notified that PLC Designer, i950,+}
{+      c430 to c550 and i650 motec are affected; the action keeps the advisory's possible-impact wording+}
{+      for the web-server flaws.+}
{+    fields: [actions, affected_products, sources, body]+}
@@ -230,0 +244,4 @@ Limes's detection guide says the flaw sits in the channel layer and the exploit

{+## Update — 2026-12-20T15:28:34Z+}

{+Schneider Electric revised its advisory SEVD-2026-341-01 to version 4.0.0 on 2026-12-18. Besides … (116 words, whole in the current state above) … will follow and an advisory will come through CERT@VDE ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/changelog/)).+}

# review entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 13/15, evidence 2/2, updates 7/8, sections 6/8 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CODESYS Control CVE-2026-127148: unauthenticated out-of-bounds write in the online protocol gives remote code execution on the controller (CVSS 3.1 9.8)"
    5  headline: "CODESYS Control: unauthenticated RCE (9.8) now fixed on Linux and ARM runtimes too; restrict online services"
    6  summary: >
    7    CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30: CVE-2026-127148 (CVSS 3.1 9.8) lets an unauthenticated remote attacker run code on a controller with one crafted packet sent through the CODESYS online protocol. Windows and RTE products are fixed in version 3.5.22.50, the Linux, ARM and PLC-vendor runtimes in 4.24.0.0 (released 2026-12-17), while devices with an embedded runtime wait for their manufacturer's firmware. Ostorlab reports two public proof-of-concept repositories, and Limes Security logged the first exploit attempt on its honeypots on 2026-12-16; the advisory says nothing about exploitation.
    8  discovered_at: "2026-12-01T04:45:00Z"
    9  updated_at: "2026-12-27T15:02:57Z"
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
   27      status: [poc-public, patch-available]
   28      affected: "CODESYS Control RTE (SL), Control Win (SL), Runtime Toolkit and the other Windows products 3.0.0.0 up to below 3.5.22.50; Control for Linux SL, Linux ARM SL, PFC100, PFC200, PLCnext, Raspberry Pi and the other SL runtimes 3.5.0.0 up to below 4.24.0.0"
   29      fixed: "3.5.22.50 for the Windows and RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL runtimes"
   30    - id: CVE-2026-127071
   31      cvss: "8.1"
   32      epss: null
   33      type: memory-corruption
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "CODESYS Control runtimes with an active web server: Windows and RTE products 3.5.22.0 up to below 3.5.22.50; Linux, ARM and PLC-vendor SL runtimes 4.21.0.0 up to below 4.24.0.0"
   38      fixed: "3.5.22.50 for the Windows and RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL runtimes"
   39    - id: CVE-2026-79626
   40      cvss: "7.5"
   41      epss: null
   42      type: dos
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "CODESYS Control runtimes with an active web server: Windows and RTE products 3.5.22.0 up to below 3.5.22.50; Linux, ARM and PLC-vendor SL runtimes 4.21.0.0 up to below 4.24.0.0"
   47      fixed: "3.5.22.50 for the Windows and RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL runtimes"
   48    - id: CVE-2026-127072
   49      cvss: "7.5"
   50      epss: null
   51      type: info-disclosure
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "CODESYS Control runtimes with an active web server: Windows and RTE products 3.5.0.0 up to below 3.5.22.50; Linux, ARM and PLC-vendor SL runtimes 3.5.0.0 up to below 4.24.0.0"
   56      fixed: "3.5.22.50 for the Windows and RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL runtimes"
   57  sources:
        … 13 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 58-109
  110    - url: "https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf"
  111      publisher: "CODESYS GmbH (Security Advisory 2026-17)"
  112      date: "2026-12-17"
  113      role: primary
  114    - url: "https://www.vivavis.com/update-zu-kritischer-codesys-schwachstelle-cve-2026-127148-plc2shell-neue-erkenntnisse-und-sicherheitsupdate-fuer-release-9-x/"
  115      publisher: "VIVAVIS IT-Security"
  116      date: "2026-12-22"
  117      role: corroborating
  118  closed_sources: []
  119  evidence:
        … 2 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 120-125
  126  verification: single-source
  127  sourcing_note: >
  128    CERT@VDE's coordinated advisory for CODESYS GmbH is the origin of the CVSS 3.1 9.8 score, which CSIRT Italia, Limes and Ostorlab restate, while the EUVD record of the same CNA data shows CVSS 4.0 9.3. Public proof-of-concept status rests on CSIRT Italia's alert, which names no location for it, and on Ostorlab's revision of 2026-12-05, which describes two public repositories; Limes Security says it withholds its own exploit details.
  129  confidence: medium
  130  references: []
  131  deep_dive: false
  132  deep_dive_category: null
  133  org_triage: null
  134  classification:
  135    reliability: A
  136    credibility: 2
  137  watchlist_hit: false
  138  actions:
  139    - "Restrict the CODESYS online-protocol service and the web-visualization HTTP and WebSocket service of every CODESYS Control runtime to named engineering workstations and operator panels by firewall or segmentation and update the Windows and RTE products to 3.5.22.50 and the Linux, ARM and PLC-vendor SL runtimes to 4.24.0.0; for controllers with an embedded runtime, get the firmware from the device maker and keep the restriction until it is installed."
  140  updates:
  141  … 2026-12-02T04:49:52Z update: CERT@VDE's second CODESYS Control advisory, VDE-2026-116, adds three unauthenticated flaws in the runtime's web server (CVSS 3.1 8.1, 7.5 and 7.5), fixed in the same builds, with a WebSocket switch that covers two of them and no mitigation for the third.
  149  … 2026-12-05T04:43:24Z update: CSIRT Italia's alert of 2026-12-04 says a public proof of concept exists for CVE-2026-127148, while Limes Security says it is withholding its exploit details and Ostorlab reported none public as of 2026-12-03. Limes, which says it demonstrated code execution on three runtimes and a Modicon M241, counted 1,094 internet-reachable controllers, none of the 417 in its headline figures with a known version patched.
  159  … 2026-12-06T14:57:35Z update: Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories for CVE-2026-127148 (2026-12-01 and 2026-12-04), one of them claiming network-only code execution against Linux and Windows runtimes, and still no in-the-wild exploitation or CISA KEV listing.
  167  … 2026-12-10T05:03:51Z update: Limes's changelog reports that Schneider Electric lists Modicon M241, M251, M262, M660 and PacDrive 3 LMC as affected in all versions with fixes planned, and VIVAVIS lists ACOS 750 firmware 7.x, 8.x and 9.x with an update in preparation. Limes also reports that a source passed the CODESYS protocol handshake on a honeypot on 5 December; its item of 4 December says no confirmed exploitation in the wild was known.
  177  … 2026-12-13T15:23:22Z correction: Limes' PLC2Shell pages, last modified on 2026-12-10, say it demonstrated code execution on an OEM PLC built on the CODESYS runtime, where Ostorlab's account names a Schneider Electric Modicon M241, and its revised count from the 3 December scan is 1,287 internet-reachable controllers in 44 countries, none of the 591 with a known version patched, against a first count of 1,094 in 43 countries.
  187  … 2026-12-17T04:44:39Z update: Limes Security's changelog reports the first exploit attempt on its honeypots, on 2026-12-16, so its status for CVE-2026-127148 is now exploitation attempts observed, with nothing following; its detection guide of 2026-12-16 adds the network signal for the online-protocol flaw (data blocks sent far out of order before any login, also on encrypted sessions), the default CODESYS ports to watch, signs of a break-in, the file and package versions that mark a fixed runtime, the service request with command ID 0xFFFF that the public exploits also send, and a Zeek analyser's out-of-order-block alert.
  199  … 2026-12-20T15:28:34Z update: Schneider Electric's advisory SEVD-2026-341-01, at version 4.0.0 of 2026-12-18, lists Easy Modicon M310, HMISCU, BESS, EMO-M and HMI tools with a Codesys driver as affected, with remediation planned for future versions, and Lenze pre-notified that PLC Designer, i950, c430 to c550 and i650 motec are affected.
  208    - at: "2026-12-27T15:02:57Z"
  209      run_id: 2026-12-27T1406Z-audit
  210      type: update
  211      change:
  212        kind: fix
  213        line: "CODESYS released 4.24.0.0 on 17 December, the first fix for the Linux, ARM and PLC-vendor runtimes. Update them, and ask device makers for firmware."
  214      summary: >
  215        CODESYS released version 4.24.0.0 on 2026-12-17, so the Linux, ARM and PLC-vendor SL runtimes now
  216        have a fix for CVE-2026-127148 as well. VIVAVIS has a fixpack for ACOS 750 release 9.x and names
  217        CU73x devices on release 5.x as affected.
  218      fields: [actions, body, cves, headline, sources, summary]
  219  migrated_from: null
  220  ---
  221  
  222  CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30 for the CODESYS Control runtime: the CmpChannelMgr and CmpChannelMgrEmbedded components check the length of online service packets improperly, an out-of-bounds write, so one crafted packet sent through the CODESYS online protocol lets an unauthenticated remote attacker execute arbitrary code on the controller (CVE-2026-127148, CVSS 3.1 9.8; the EUVD record of the same CNA data shows CVSS 4.0 9.3) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/); [ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145)). The advisory's four other flaws need authentication and cause denial of service, change redundancy settings or make redundant PLCs stop controlling the process, or alter the persistence of debug breakpoints ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); VDE-2026-170 adds two flaws in the Linux and QNX platform adaptation layer, one giving code execution to an authenticated high-privileged attacker and one disclosing memory information to a low-privileged one ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-170/)), and VDE-2026-171 adds two unauthenticated denial-of-service flaws in the TCP and UDP network stack of CODESYS Control RTE (CVSS 3.1 7.5 each) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-171/)). VDE-2026-116 adds three unauthenticated flaws in the CmpWebServer component that serves web visualizations (CVE-2026-127071, CVE-2026-79626 and CVE-2026-127072), fixed in the same builds ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  223  
  224  Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, Gateway, HMI SL and others) are fixed in 3.5.22.50. The Linux, ARM and PLC-vendor runtimes (Control for Linux SL, Linux ARM SL, PFC100 and PFC200 SL, PLCnext SL, Raspberry Pi SL and others) are fixed in 4.24.0.0 ([CODESYS, 2026-12-17](https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf)), released on 2026-12-17 ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)). The advisory says nothing about exploitation.
  225  
  226  **Exposure:** any controller or soft PLC that runs a listed CODESYS Control runtime, including the runtimes inside other vendors' PLCs and touch panels named in the product list, whose online-protocol service answers hosts other than engineering workstations ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)), or whose web server is active, which by default requires a running application with an enabled Web Visualization ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  227  
  228  **Detection:** in industrial network monitoring, connections to a controller's online-protocol service from any host other than an engineering workstation or gateway; on a controller that untrusted hosts could reach, compare the running application and settings with a known-good copy, because code execution on the runtime gives the attacker the controller ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); for the web server, HTTP or WebSocket requests to a controller from hosts other than operator panels, and runtime crashes or restarts. Limes Security describes a pre-login signal for the online-protocol flaw: data blocks arriving far out of order, which normal clients never send, even on encrypted sessions ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/detect/)).
  229  
  230  **Defender takeaway:** CERT@VDE's mitigation is to restrict network access to the online-protocol services with firewalls and segmentation, allow only trusted systems, keep devices off the internet and use a VPN with strong authentication where remote access is needed ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). Update the Windows and RTE products to 3.5.22.50 and the Linux, ARM and PLC-vendor runtimes to 4.24.0.0 now ([CODESYS, 2026-12-17](https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf)), and keep that restriction on devices still waiting for their maker's firmware: two public proof-of-concept repositories exist; Limes's honeypots logged the first exploit attempt on 2026-12-16, with nothing following ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/changelog/)), and Ostorlab reported no in-the-wild exploitation as of 2026-12-05 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)). For the web server, disabling its WebSocket with WebSocketSupportDisabled=1 in the CmpWebServer section covers CVE-2026-79626 and CVE-2026-127071 only, and the advisory gives no mitigation for CVE-2026-127072 ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  231  
  232  ## Update — 2026-12-02T04:49:52Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 163 words, lines 232-235
  236  ## Update — 2026-12-05T04:43:24Z
  237  
  238  CSIRT Italia's alert of 2026-12-04 states that a proof of concept for CVE-2026-127148 is publicly available online (translated from Italian) ([CSIRT Italia, 2026-12-04](https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148)). The alert names no location for it ([CSIRT Italia, 2026-12-04](https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148)). The discoverer, Limes Security, says it is intentionally withholding exploitation details while affected products are updated ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)), and Ostorlab reports no public exploit code, no in-the-wild exploitation and no CISA KEV listing as of 2026-12-03 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)).
  239  
  240  Limes says its PLC2Shell research found about 40 CODESYS flaws, the first thirteen of them published by CERT@VDE between 17 and 30 November 2026 ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)). It says it demonstrated code execution on Windows, Linux and VxWorks runtimes and on an OEM PLC built on the CODESYS runtime ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)), with an exploit that works with ASLR enabled ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)). On its lab devices Limes says it established persistence that survives a restart and stays on the controller until the firmware is reflashed ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)), and it concludes that integrity checks of the controller and its application belong in the response, because patching alone does not answer what a controller is running ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)). Limes credits Luca Borzacchiello of Nozomi Networks with finding CVE-2026-127148 and one of the advisory's other flaws independently ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)).
  241  
  242  Limes' scan of 3 December, in its revised count, found 1,287 confirmed CODESYS controllers reachable from the internet in 44 countries, and none of the 591 with a known version is patched ([Limes Security, 2026-12-03](https://plc2shell.com/en/plc2shell-vulnerability/internet-exposure/)). On hardware PLCs the runtime is part of the manufacturer's firmware, so operators wait for the device maker's update ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)).
  243  
  244  ## Update — 2026-12-06T14:57:35Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 84 words, lines 244-247
  248  ## Update — 2026-12-10T05:03:51Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 169 words, lines 248-253
  254  ## Correction — 2026-12-13T15:23:22Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 102 words, lines 254-257
  258  ## Update — 2026-12-17T04:44:39Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 261 words, lines 258-263
  264  ## Update — 2026-12-20T15:28:34Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 109 words, lines 264-267
  268  ## Update — 2026-12-27T15:02:57Z
  269  
  270  CODESYS released version 4.24.0.0 on 2026-12-17, so the Linux, ARM and PLC-vendor SL runtimes now have a fix for CVE-2026-127148 as well ([CODESYS, 2026-12-17](https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf); [Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)). Devices with an embedded runtime still need firmware from their manufacturer ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)).
  271  
  272  VIVAVIS has a fixpack for ACOS 750 release 9.x and is preparing updates for 5.x, 7.x and 8.x. It adds CU73x devices on release 5.x as affected in all versions, and says 7.x to 9.x devices are exploitable only where the PLC function was activated through ACOS ET ([VIVAVIS, 2026-12-22](https://www.vivavis.com/update-zu-kritischer-codesys-schwachstelle-cve-2026-127148-plc2shell-neue-erkenntnisse-und-sicherheitsupdate-fuer-release-9-x/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CODESYS Control CVE-2026-127148: unauthenticated out-of-bounds write in
headline: "CODESYS Control: unauthenticated RCE [-(9.8), two public PoCs, honeypot exploit attempt seen;-]{+(9.8) now fixed on Linux and ARM runtimes too;+} restrict online services"
@@ -7 +7 @@ summary: >
… online protocol. Windows and RTE products are fixed in version [-3.5.22.50;-]{+3.5.22.50,+} the Linux, ARM and PLC-vendor runtimes {+in 4.24.0.0 (released 2026-12-17), while devices with an embedded runtime+} wait for [-version 4.24.0.0, planned for December 2026.-]{+their manufacturer's firmware.+} Ostorlab reports two public proof-of-concept repositories, and Limes Security logged …
@@ -9 +9 @@ discovered_at: "2026-12-01T04:45:00Z"
updated_at: [-"2026-12-20T15:28:34Z"-]{+"2026-12-27T15:02:57Z"+}
@@ -27 +27 @@ cves:
    status: [poc-public, [-patch-available, mitigation-only]-]{+patch-available]+}
@@ -29 +29 @@ cves:
… RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL [-runtimes, planned for December 2026"-]{+runtimes"+}
@@ -36,3 +36,3 @@ cves:
    status: [-[patch-available, mitigation-only]-]{+[patch-available]+}
… runtimes with an active web server: Windows and RTE products [-3.5.0.0-]{+3.5.22.0+} up to below 3.5.22.50; Linux, ARM and PLC-vendor SL runtimes [-3.5.0.0-]{+4.21.0.0+} up to below 4.24.0.0"
… RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL [-runtimes, planned for December 2026"-]{+runtimes"+}
@@ -45,3 +45,3 @@ cves:
    status: [-[patch-available, mitigation-only]-]{+[patch-available]+}
… runtimes with an active web server: Windows and RTE products [-3.5.0.0-]{+3.5.22.0+} up to below 3.5.22.50; Linux, ARM and PLC-vendor SL runtimes [-3.5.0.0-]{+4.21.0.0+} up to below 4.24.0.0"
… RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL [-runtimes, planned for December 2026"-]{+runtimes"+}
@@ -56 +56 @@ cves:
… RTE products; 4.24.0.0 for the Linux, ARM and PLC-vendor SL [-runtimes, planned for December 2026"-]{+runtimes"+}
@@ -109,0 +110,8 @@ sources:
  {+- url: "https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf"+}
{+    publisher: "CODESYS GmbH (Security Advisory 2026-17)"+}
{+    date: "2026-12-17"+}
{+    role: primary+}
{+  - url: "https://www.vivavis.com/update-zu-kritischer-codesys-schwachstelle-cve-2026-127148-plc2shell-neue-erkenntnisse-und-sicherheitsupdate-fuer-release-9-x/"+}
{+    publisher: "VIVAVIS IT-Security"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
@@ -131 +139 @@ actions:
… or segmentation and update the Windows and RTE products to [-3.5.22.50, because CVE-2026-127148 gives unauthenticated attackers code execution on the controller and the three web-server flaws could let them crash it, read its memory or potentially run code-]{+3.5.22.50+} and the Linux, ARM and PLC-vendor {+SL+} runtimes [-have no fixed release-]{+to 4.24.0.0; for controllers with an embedded runtime, get the firmware from the device maker and keep the restriction+} until [-4.24.0.0 in December 2026."-]{+it is installed."+}
@@ -199,0 +208,11 @@ updates:
  {+- at: "2026-12-27T15:02:57Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "CODESYS released 4.24.0.0 on 17 December, the first fix for the Linux, ARM and PLC-vendor runtimes. Update them, and ask device makers for firmware."+}
{+    summary: >+}
{+      CODESYS released version 4.24.0.0 on 2026-12-17, so the Linux, ARM and PLC-vendor SL runtimes now+}
{+      have a fix for CVE-2026-127148 as well. VIVAVIS has a fixpack for ACOS 750 release 9.x and names+}
{+      CU73x devices on release 5.x as affected.+}
{+    fields: [actions, body, cves, headline, sources, summary]+}
@@ -205 +224 @@ CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30 for the CO
… PLCnext SL, Raspberry Pi SL and others) are fixed in [-4.24.0.0, whose release is planned for December 2026 ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)).-]{+4.24.0.0 ([CODESYS, 2026-12-17](https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf)), released on 2026-12-17 ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)).+} The advisory says nothing about exploitation.
@@ -211 +230 @@ Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, G
… ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). Update the Windows and RTE products to 3.5.22.50 [-now; for-]{+and+} the Linux, ARM and PLC-vendor runtimes [-that restriction is the advisory's only mitigation until version-]{+to+} 4.24.0.0 [-ships ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)),-]{+now ([CODESYS, 2026-12-17](https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf)),+} and {+keep that restriction on devices still waiting for their maker's firmware:+} two public proof-of-concept repositories[-now-] exist; Limes's honeypots logged the first exploit attempt on 2026-12-16, …
@@ -221 +240 @@ CSIRT Italia's alert of 2026-12-04 states that a proof of concept for CVE-2026-1
Limes says its PLC2Shell research found about 40 CODESYS flaws, [-eleven-]{+the first thirteen+} of them published by CERT@VDE [-on November 24-]{+between 17+} and [-30,-]{+30 November+} 2026 ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)). It says it demonstrated code execution … 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)). Limes credits Luca Borzacchiello of Nozomi Networks with finding {+CVE-2026-127148 and one of+} the [-CODESYS Control-]{+advisory's other+} flaws independently ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)).
@@ -247,0 +267,6 @@ Schneider Electric revised its advisory SEVD-2026-341-01 to version 4.0.0 on 202

{+## Update — 2026-12-27T15:02:57Z+}

{+CODESYS released version 4.24.0.0 on 2026-12-17, so the Linux, ARM and PLC-vendor … (41 words, whole in the current state above) … an embedded runtime still need firmware from their manufacturer ([Limes Security, 2026-12-02](https://plc2shell.com/en/plc2shell-vulnerability/)).+}

{+VIVAVIS has a fixpack for ACOS 750 release 9.x and is preparing … (50 words, whole in the current state above) … only where the PLC function was activated through ACOS ET ([VIVAVIS, 2026-12-22](https://www.vivavis.com/update-zu-kritischer-codesys-schwachstelle-cve-2026-127148-plc2shell-neue-erkenntnisse-und-sicherheitsupdate-fuer-release-9-x/)).+}

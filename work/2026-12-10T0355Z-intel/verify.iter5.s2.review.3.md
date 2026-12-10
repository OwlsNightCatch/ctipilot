# review entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md against 91098b5e37fa886adc72c0ab0830c5799de1c850 for 2026-12-10T0355Z-intel: current state and every change whole; collapsed: sources 9/11, evidence 2/2, updates 3/4, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CODESYS Control CVE-2026-127148: unauthenticated out-of-bounds write in the online protocol gives remote code execution on the controller (CVSS 3.1 9.8)"
    5  headline: "CODESYS Control: unauthenticated RCE (9.8), two public PoCs, Linux fix due December; restrict the online services"
    6  summary: >
    7    CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30: CVE-2026-127148 (CVSS 3.1 9.8) lets an unauthenticated remote attacker run code on a controller with one crafted packet sent through the CODESYS online protocol, and the advisory says nothing about exploitation. Windows and RTE products are fixed in version 3.5.22.50, the Linux, ARM and PLC-vendor runtimes (PFC100 and PFC200, PLCnext, Raspberry Pi and others) wait for version 4.24.0.0, planned for December 2026, and a second advisory, VDE-2026-116, adds three unauthenticated web-server flaws with the same fixed builds. CSIRT Italia said on 2026-12-04 that a public proof of concept exists, while Limes Security says it is withholding its exploit details, and Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories, published on 2026-12-01 and 2026-12-04, and no in-the-wild exploitation; Limes counted 1,094 internet-reachable controllers, none of the 417 with a known version patched.
    8  discovered_at: "2026-12-01T04:45:00Z"
    9  updated_at: "2026-12-10T05:03:51Z"
   10  event_date: "2026-11-30"
   11  run_id: 2026-12-01T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, ot-ics, rce, pre-auth, poc-public, patch-available]
   15  regions: [global, europe]
   16  sectors: [manufacturing]
   17  entities: ["product:schneider-electric-modicon-m241", "product:schneider-electric-modicon-m251", "product:schneider-electric-modicon-m262", "product:schneider-electric-modicon-m660", "product:schneider-electric-pacdrive-3-lmc", "product:vivavis-acos-750"]
   18  techniques: [T1190, T1210]
   19  affected_products: ["CODESYS Control RTE (SL)", "CODESYS Control Win (SL)", "CODESYS Control for Linux SL", "CODESYS Control for PFC200 SL", "CODESYS Control for PLCnext SL", "Schneider Electric Modicon M241", "Schneider Electric Modicon M251", "Schneider Electric Modicon M262", "Schneider Electric Modicon M660", "Schneider Electric PacDrive 3 LMC", "VIVAVIS ACOS 750"]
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
        … 9 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 58-93
   94    - url: "https://www.vivavis.com/kritische-codesys-schwachstelle-cve-2026-127148-plc2shell-betrifft-acos-750/"
   95      publisher: "VIVAVIS IT-Security"
   96      date: "2026-12-07"
   97      role: corroborating
   98    - url: "https://plc2shell.com/en/plc2shell-vulnerability/changelog/"
   99      publisher: "Limes Security GmbH (PLC2Shell changelog)"
  100      date: "2026-12-09"
  101      role: corroborating
  102  closed_sources: []
  103  evidence:
        … 2 evidence record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 104-109
  110  verification: single-source
  111  sourcing_note: >
  112    CERT@VDE's coordinated advisory for CODESYS GmbH is the origin of the CVSS 3.1 9.8 score, which CSIRT Italia, Limes and Ostorlab restate, while the EUVD record of the same CNA data shows CVSS 4.0 9.3. Public proof-of-concept status rests on CSIRT Italia's alert, which names no location for it, and on Ostorlab's revision of 2026-12-05, which describes two public repositories; Limes Security says it withholds its own exploit details.
  113  confidence: medium
  114  references: []
  115  deep_dive: false
  116  deep_dive_category: null
  117  org_triage: null
  118  classification:
  119    reliability: A
  120    credibility: 2
  121  watchlist_hit: false
  122  actions:
  123    - "Restrict the CODESYS online-protocol service and the web-visualization HTTP and WebSocket service of every CODESYS Control runtime to named engineering workstations and operator panels by firewall or segmentation and update the Windows and RTE products to 3.5.22.50, because CVE-2026-127148 and the three web-server flaws give unauthenticated attackers code execution, a crash or memory disclosure on the controller and the Linux, ARM and PLC-vendor runtimes have no fixed release until 4.24.0.0 in December 2026."
  124  updates:
  125  … 2026-12-02T04:49:52Z update: CERT@VDE's second CODESYS Control advisory, VDE-2026-116, adds three unauthenticated flaws in the runtime's web server (CVSS 3.1 8.1, 7.5 and 7.5), fixed in the same builds, with a WebSocket switch that covers two of them and no mitigation for the third.
  133  … 2026-12-05T04:43:24Z update: CSIRT Italia's alert of 2026-12-04 says a public proof of concept exists for CVE-2026-127148, while Limes Security says it is withholding its exploit details and Ostorlab reported none public as of 2026-12-03. Limes, which says it demonstrated code execution on three runtimes and a Modicon M241, counted 1,094 internet-reachable controllers, none of the 417 in its headline figures with a known version patched.
  143  … 2026-12-06T14:57:35Z update: Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories for CVE-2026-127148 (2026-12-01 and 2026-12-04), one of them claiming network-only code execution against Linux and Windows runtimes, and still no in-the-wild exploitation or CISA KEV listing.
  151    - at: "2026-12-10T05:03:51Z"
  152      run_id: 2026-12-10T0355Z-intel
  153      type: update
  154      summary: >
  155        Limes's changelog reports that Schneider Electric lists Modicon M241, M251, M262, M660 and PacDrive
  156        3 LMC as affected in all versions with fixes planned, and VIVAVIS lists ACOS 750 firmware 7.x, 8.x
  157        and 9.x with an update in preparation. Limes also reports that a source passed the CODESYS protocol
  158        handshake on a honeypot on 5 December; its item of 4 December says no confirmed exploitation in the
  159        wild was known.
  160      fields: [affected_products, sources, body, entities]
  161  migrated_from: null
  162  ---
  163  
  164  CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30 for the CODESYS Control runtime: the CmpChannelMgr and CmpChannelMgrEmbedded components check the length of online service packets improperly, an out-of-bounds write, so one crafted packet sent through the CODESYS online protocol lets an unauthenticated remote attacker execute arbitrary code on the controller (CVE-2026-127148, CVSS 3.1 9.8; the EUVD record of the same CNA data shows CVSS 4.0 9.3) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/); [ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145)). The advisory's four other flaws need authentication and cause denial of service, change redundancy settings or make redundant PLCs stop controlling the process, or alter the persistence of debug breakpoints ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); VDE-2026-170 adds two flaws in the Linux and QNX platform adaptation layer, one giving code execution to an authenticated high-privileged attacker and one disclosing memory information to a low-privileged one ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-170/)), and VDE-2026-171 adds two unauthenticated denial-of-service flaws in the TCP and UDP network stack of CODESYS Control RTE (CVSS 3.1 7.5 each) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-171/)). VDE-2026-116 adds three unauthenticated flaws in the CmpWebServer component that serves web visualizations (CVE-2026-127071, CVE-2026-79626 and CVE-2026-127072), fixed in the same builds ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  165  
  166  Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, Gateway, HMI SL and others) are fixed in 3.5.22.50. The Linux, ARM and PLC-vendor runtimes (Control for Linux SL, Linux ARM SL, PFC100 and PFC200 SL, PLCnext SL, Raspberry Pi SL and others) are fixed in 4.24.0.0, whose release is planned for December 2026 ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). The advisory says nothing about exploitation.
  167  
  168  **Exposure:** any controller or soft PLC that runs a listed CODESYS Control runtime, including the runtimes inside other vendors' PLCs and touch panels named in the product list, whose online-protocol service answers hosts other than engineering workstations ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)), or whose web server is active, which by default requires a running application with an enabled Web Visualization ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  169  
  170  **Detection:** in industrial network monitoring, connections to a controller's online-protocol service from any host other than an engineering workstation or gateway; on a controller that untrusted hosts could reach, compare the running application and settings with a known-good copy, because code execution on the runtime gives the attacker the controller ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); for the web server, HTTP or WebSocket requests to a controller from hosts other than operator panels, and runtime crashes or restarts.
  171  
  172  **Defender takeaway:** CERT@VDE's mitigation is to restrict network access to the online-protocol services with firewalls and segmentation, allow only trusted systems, keep devices off the internet and use a VPN with strong authentication where remote access is needed ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). Update the Windows and RTE products to 3.5.22.50 now; for the Linux, ARM and PLC-vendor runtimes that restriction is the only lever until version 4.24.0.0 ships, and two public proof-of-concept repositories now exist, though no in-the-wild exploitation is reported as of 2026-12-05 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)). For the web server, disabling its WebSocket with WebSocketSupportDisabled=1 in the CmpWebServer section covers CVE-2026-79626 and CVE-2026-127071 only, and the advisory gives no mitigation for CVE-2026-127072 ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  173  
  174  ## Update — 2026-12-02T04:49:52Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 169 words, lines 174-177
  178  ## Update — 2026-12-05T04:43:24Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 254 words, lines 178-185
  186  ## Update — 2026-12-06T14:57:35Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 88 words, lines 186-189
  190  ## Update — 2026-12-10T05:03:51Z
  191  
  192  Two device makers have published their own affected lists. Limes's changelog reports that Schneider Electric published advisory SEVD-2026-341-01, which lists Modicon M241, M251, M262, M660 and PacDrive 3 LMC as affected in all versions with fixes planned, while Modicon M258/LMC058 and LMC078 are end of life and will not be fixed ([Limes Security, 2026-12-09](https://plc2shell.com/en/plc2shell-vulnerability/changelog/)). VIVAVIS says in its bulletin of 2026-12-07 that all versions of ACOS 750 firmware 7.x (CU73x, CU74x, GW23x), 8.x (CU33x) and 9.x (CU74, CU33x, GW23x) are affected, that exploitation needs network access to the CODESYS services and that a firmware update is in preparation; until then it recommends restricting access to the CODESYS service interface and disabling it where it is not needed (translated from German) ([VIVAVIS, 2026-12-07](https://www.vivavis.com/kritische-codesys-schwachstelle-cve-2026-127148-plc2shell-betrifft-acos-750/)).
  193  
  194  Limes also reports that on 5 December a source opened a CODESYS channel on a honeypot and was the first to get past the protocol handshake, without listing services or calling any runtime function, and its changelog item of 4 December says it then knew of no confirmed exploitation in the wild ([Limes Security, 2026-12-09](https://plc2shell.com/en/plc2shell-vulnerability/changelog/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 91098b5e37fa886adc72c0ab0830c5799de1c850: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-12-01T04:45:00Z"
updated_at: [-"2026-12-06T14:57:35Z"-]{+"2026-12-10T05:03:51Z"+}
@@ -17 +17 @@ sectors: [manufacturing]
entities: [-[]-]{+["product:schneider-electric-modicon-m241", "product:schneider-electric-modicon-m251", "product:schneider-electric-modicon-m262", "product:schneider-electric-modicon-m660", "product:schneider-electric-pacdrive-3-lmc", "product:vivavis-acos-750"]+}
@@ -19 +19 @@ techniques: [T1190, T1210]
… SL", "CODESYS Control for PFC200 SL", "CODESYS Control for PLCnext [-SL"]-]{+SL", "Schneider Electric Modicon M241", "Schneider Electric Modicon M251", "Schneider Electric Modicon M262", "Schneider Electric Modicon M660", "Schneider Electric PacDrive 3 LMC", "VIVAVIS ACOS 750"]+}
@@ -93,0 +94,8 @@ sources:
  {+- url: "https://www.vivavis.com/kritische-codesys-schwachstelle-cve-2026-127148-plc2shell-betrifft-acos-750/"+}
{+    publisher: "VIVAVIS IT-Security"+}
{+    date: "2026-12-07"+}
{+    role: corroborating+}
{+  - url: "https://plc2shell.com/en/plc2shell-vulnerability/changelog/"+}
{+    publisher: "Limes Security GmbH (PLC2Shell changelog)"+}
{+    date: "2026-12-09"+}
{+    role: corroborating+}
@@ -142,0 +151,10 @@ updates:
  {+- at: "2026-12-10T05:03:51Z"+}
{+    run_id: 2026-12-10T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Limes's changelog reports that Schneider Electric lists Modicon M241, M251, M262, M660 and PacDrive+}
{+      3 LMC as affected in all versions with fixes planned, and VIVAVIS lists ACOS 750 firmware 7.x, 8.x+}
{+      and 9.x with an update in preparation. Limes also reports that a source passed the CODESYS protocol+}
{+      handshake on a honeypot on 5 December; its item of 4 December says no confirmed exploitation in the+}
{+      wild was known.+}
{+    fields: [affected_products, sources, body, entities]+}
@@ -170,0 +189,6 @@ Ostorlab revised its analysis on 2026-12-05: two public repositories now publish

{+## Update — 2026-12-10T05:03:51Z+}

{+Two device makers have published their own affected lists. Limes's changelog reports … (122 words, whole in the current state above) … disabling it where it is not needed (translated from German) ([VIVAVIS, 2026-12-07](https://www.vivavis.com/kritische-codesys-schwachstelle-cve-2026-127148-plc2shell-betrifft-acos-750/)).+}

{+Limes also reports that on 5 December a source opened a CODESYS … (55 words, whole in the current state above) … then knew of no confirmed exploitation in the wild ([Limes Security, 2026-12-09](https://plc2shell.com/en/plc2shell-vulnerability/changelog/)).+}

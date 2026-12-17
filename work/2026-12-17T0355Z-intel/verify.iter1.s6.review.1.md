# review entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 11/12, evidence 2/2, updates 5/6, sections 5/6 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CODESYS Control CVE-2026-127148: unauthenticated out-of-bounds write in the online protocol gives remote code execution on the controller (CVSS 3.1 9.8)"
    5  headline: "CODESYS Control: unauthenticated RCE (9.8), two public PoCs, Linux fix due December; restrict the online services"
    6  summary: >
    7    CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30: CVE-2026-127148 (CVSS 3.1 9.8) lets an unauthenticated remote attacker run code on a controller with one crafted packet sent through the CODESYS online protocol, and the advisory says nothing about exploitation. Windows and RTE products are fixed in version 3.5.22.50, the Linux, ARM and PLC-vendor runtimes (PFC100 and PFC200, PLCnext, Raspberry Pi and others) wait for version 4.24.0.0, planned for December 2026, and a second advisory, VDE-2026-116, adds three unauthenticated web-server flaws with the same fixed builds. CSIRT Italia said on 2026-12-04 that a public proof of concept exists, while Limes Security says it is withholding its exploit details, and Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories, published on 2026-12-01 and 2026-12-04, and no in-the-wild exploitation; Limes' scan of 3 December found 1,287 internet-reachable controllers in 44 countries, none of the 591 with a known version patched.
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
        … 11 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 58-101
  102    - url: "https://plc2shell.com/en/plc2shell-vulnerability/detect/"
  103      publisher: "Limes Security GmbH (PLC2Shell detection guide)"
  104      date: "2026-12-16"
  105      role: corroborating
  106  closed_sources: []
  107  evidence:
        … 2 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 108-113
  114  verification: single-source
  115  sourcing_note: >
  116    CERT@VDE's coordinated advisory for CODESYS GmbH is the origin of the CVSS 3.1 9.8 score, which CSIRT Italia, Limes and Ostorlab restate, while the EUVD record of the same CNA data shows CVSS 4.0 9.3. Public proof-of-concept status rests on CSIRT Italia's alert, which names no location for it, and on Ostorlab's revision of 2026-12-05, which describes two public repositories; Limes Security says it withholds its own exploit details.
  117  confidence: medium
  118  references: []
  119  deep_dive: false
  120  deep_dive_category: null
  121  org_triage: null
  122  classification:
  123    reliability: A
  124    credibility: 2
  125  watchlist_hit: false
  126  actions:
  127    - "Restrict the CODESYS online-protocol service and the web-visualization HTTP and WebSocket service of every CODESYS Control runtime to named engineering workstations and operator panels by firewall or segmentation and update the Windows and RTE products to 3.5.22.50, because CVE-2026-127148 and the three web-server flaws give unauthenticated attackers code execution, a crash or memory disclosure on the controller and the Linux, ARM and PLC-vendor runtimes have no fixed release until 4.24.0.0 in December 2026."
  128  updates:
  129  … 2026-12-02T04:49:52Z update: CERT@VDE's second CODESYS Control advisory, VDE-2026-116, adds three unauthenticated flaws in the runtime's web server (CVSS 3.1 8.1, 7.5 and 7.5), fixed in the same builds, with a WebSocket switch that covers two of them and no mitigation for the third.
  137  … 2026-12-05T04:43:24Z update: CSIRT Italia's alert of 2026-12-04 says a public proof of concept exists for CVE-2026-127148, while Limes Security says it is withholding its exploit details and Ostorlab reported none public as of 2026-12-03. Limes, which says it demonstrated code execution on three runtimes and a Modicon M241, counted 1,094 internet-reachable controllers, none of the 417 in its headline figures with a known version patched.
  147  … 2026-12-06T14:57:35Z update: Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories for CVE-2026-127148 (2026-12-01 and 2026-12-04), one of them claiming network-only code execution against Linux and Windows runtimes, and still no in-the-wild exploitation or CISA KEV listing.
  155  … 2026-12-10T05:03:51Z update: Limes's changelog reports that Schneider Electric lists Modicon M241, M251, M262, M660 and PacDrive 3 LMC as affected in all versions with fixes planned, and VIVAVIS lists ACOS 750 firmware 7.x, 8.x and 9.x with an update in preparation. Limes also reports that a source passed the CODESYS protocol handshake on a honeypot on 5 December; its item of 4 December says no confirmed exploitation in the wild was known.
  165  … 2026-12-13T15:23:22Z correction: Limes' PLC2Shell pages, last modified on 2026-12-10, say it demonstrated code execution on an OEM PLC built on the CODESYS runtime, where Ostorlab's account names a Schneider Electric Modicon M241, and its revised count from the 3 December scan is 1,287 internet-reachable controllers in 44 countries, none of the 591 with a known version patched, against a first count of 1,094 in 43 countries.
  175    - at: "2026-12-17T04:44:39Z"
  176      run_id: 2026-12-17T0355Z-intel
  177      type: improvement
  178      summary: >
  179        Limes Security's detection guide of 2026-12-16 adds the network signal for the online-protocol flaw
  180        (data blocks sent far out of order before any login, also on encrypted sessions), the default
  181        CODESYS ports to watch, signs of a break-in and the file and package versions that mark a fixed
  182        runtime.
  183      fields: [body, sources]
  184  migrated_from: null
  185  ---
  186  
  187  CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30 for the CODESYS Control runtime: the CmpChannelMgr and CmpChannelMgrEmbedded components check the length of online service packets improperly, an out-of-bounds write, so one crafted packet sent through the CODESYS online protocol lets an unauthenticated remote attacker execute arbitrary code on the controller (CVE-2026-127148, CVSS 3.1 9.8; the EUVD record of the same CNA data shows CVSS 4.0 9.3) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/); [ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145)). The advisory's four other flaws need authentication and cause denial of service, change redundancy settings or make redundant PLCs stop controlling the process, or alter the persistence of debug breakpoints ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); VDE-2026-170 adds two flaws in the Linux and QNX platform adaptation layer, one giving code execution to an authenticated high-privileged attacker and one disclosing memory information to a low-privileged one ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-170/)), and VDE-2026-171 adds two unauthenticated denial-of-service flaws in the TCP and UDP network stack of CODESYS Control RTE (CVSS 3.1 7.5 each) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-171/)). VDE-2026-116 adds three unauthenticated flaws in the CmpWebServer component that serves web visualizations (CVE-2026-127071, CVE-2026-79626 and CVE-2026-127072), fixed in the same builds ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  188  
  189  Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, Gateway, HMI SL and others) are fixed in 3.5.22.50. The Linux, ARM and PLC-vendor runtimes (Control for Linux SL, Linux ARM SL, PFC100 and PFC200 SL, PLCnext SL, Raspberry Pi SL and others) are fixed in 4.24.0.0, whose release is planned for December 2026 ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). The advisory says nothing about exploitation.
  190  
  191  **Exposure:** any controller or soft PLC that runs a listed CODESYS Control runtime, including the runtimes inside other vendors' PLCs and touch panels named in the product list, whose online-protocol service answers hosts other than engineering workstations ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)), or whose web server is active, which by default requires a running application with an enabled Web Visualization ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  192  
  193  **Detection:** in industrial network monitoring, connections to a controller's online-protocol service from any host other than an engineering workstation or gateway; on a controller that untrusted hosts could reach, compare the running application and settings with a known-good copy, because code execution on the runtime gives the attacker the controller ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); for the web server, HTTP or WebSocket requests to a controller from hosts other than operator panels, and runtime crashes or restarts. Limes Security describes a pre-login signal for the online-protocol flaw: data blocks arriving far out of order, which normal clients never send, even on encrypted sessions ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/detect/)).
  194  
  195  **Defender takeaway:** CERT@VDE's mitigation is to restrict network access to the online-protocol services with firewalls and segmentation, allow only trusted systems, keep devices off the internet and use a VPN with strong authentication where remote access is needed ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). Update the Windows and RTE products to 3.5.22.50 now; for the Linux, ARM and PLC-vendor runtimes that restriction is the only lever until version 4.24.0.0 ships, and two public proof-of-concept repositories now exist, though no in-the-wild exploitation is reported as of 2026-12-05 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)). For the web server, disabling its WebSocket with WebSocketSupportDisabled=1 in the CmpWebServer section covers CVE-2026-79626 and CVE-2026-127071 only, and the advisory gives no mitigation for CVE-2026-127072 ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  196  
  197  ## Update — 2026-12-02T04:49:52Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 169 words, lines 197-200
  201  ## Update — 2026-12-05T04:43:24Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 263 words, lines 201-208
  209  ## Update — 2026-12-06T14:57:35Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 88 words, lines 209-212
  213  ## Update — 2026-12-10T05:03:51Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 177 words, lines 213-218
  219  ## Correction — 2026-12-13T15:23:22Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 115 words, lines 219-222
  223  ## Improvement — 2026-12-17T04:44:39Z
  224  
  225  Limes Security, which describes its guide as an independent project not affiliated with CODESYS GmbH, says the flaw sits in the channel layer and the exploit sends data blocks far out of order before any login, which normal clients never do. The signal also appears on encrypted sessions because the channel layer sits outside the encryption, and the public exploits also send a service request with command ID 0xFFFF ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/detect/)). The guide lists the default CODESYS ports to watch: 11740 to 11743/tcp (the online protocol between IDE and runtime), 1740 to 1743/udp (mostly the name service), 1217/tcp (the gateway) and 1105/tcp (Schneider Electric M2xx), and notes that vendors sometimes move them while the first bytes stay the same. Its signs after a break-in are a controller that connects out, for example to the Internet, an unexpected runtime restart or crash, new users, changed programs or a stop nobody triggered, and CODESYS connections from hosts that are not engineering stations. Its free Zeek analyser raises an out-of-order-block alert when a block arrives with eight or more earlier blocks of its channel missing, and Limes says an alert is a lead, not proof. To read a device's state, the file version of the Windows runtime service is the runtime version, fixed from 3.5.22.50, and the Linux package version is the one the advisories name, fixed from 4.24.0.0 ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/detect/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -101,0 +102,4 @@ sources:
  {+- url: "https://plc2shell.com/en/plc2shell-vulnerability/detect/"+}
{+    publisher: "Limes Security GmbH (PLC2Shell detection guide)"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -170,0 +175,9 @@ updates:
  {+- at: "2026-12-17T04:44:39Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: improvement+}
{+    summary: >+}
{+      Limes Security's detection guide of 2026-12-16 adds the network signal for the online-protocol flaw+}
{+      (data blocks sent far out of order before any login, also on encrypted sessions), the default+}
{+      CODESYS ports to watch, signs of a break-in and the file and package versions that mark a fixed+}
{+      runtime.+}
{+    fields: [body, sources]+}
@@ -180 +193 @@ Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, G
… hosts other than operator panels, and runtime crashes or restarts. {+Limes Security describes a pre-login signal for the online-protocol flaw: data blocks arriving far out of order, which normal clients never send, even on encrypted sessions ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/detect/)).+}
@@ -208,0 +222,4 @@ Limes' PLC2Shell pages, last modified on 2026-12-10, now say it demonstrated cod

{+## Improvement — 2026-12-17T04:44:39Z+}

{+Limes Security, which describes its guide as an independent project not affiliated … (230 words, whole in the current state above) … is the one the advisories name, fixed from 4.24.0.0 ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/detect/)).+}

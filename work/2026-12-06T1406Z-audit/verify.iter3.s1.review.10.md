# review entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 2/2, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CODESYS Control CVE-2026-127148: unauthenticated out-of-bounds write in the online protocol gives remote code execution on the controller (CVSS 3.1 9.8)"
    5  headline: "CODESYS Control: unauthenticated RCE (9.8), two public PoCs, Linux fix due December; restrict the online services"
    6  summary: >
    7    CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30: CVE-2026-127148 (CVSS 3.1 9.8) lets an unauthenticated remote attacker run code on a controller with one crafted packet sent through the CODESYS online protocol, and the advisory says nothing about exploitation. Windows and RTE products are fixed in version 3.5.22.50, the Linux, ARM and PLC-vendor runtimes (PFC100 and PFC200, PLCnext, Raspberry Pi and others) wait for version 4.24.0.0, planned for December 2026, and a second advisory, VDE-2026-116, adds three unauthenticated web-server flaws with the same fixed builds. CSIRT Italia said on 2026-12-04 that a public proof of concept exists, while Limes Security says it is withholding its exploit details, and Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories, published on 2026-12-01 and 2026-12-04, and no in-the-wild exploitation; Limes counted 1,094 internet-reachable controllers, none of the 417 with a known version patched.
    8  discovered_at: "2026-12-01T04:45:00Z"
    9  updated_at: "2026-12-06T14:57:35Z"
   10  event_date: "2026-11-30"
   11  run_id: 2026-12-01T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, ot-ics, rce, pre-auth, poc-public, patch-available]
   15  regions: [global, europe]
   16  sectors: [manufacturing]
   17  entities: []
   18  techniques: [T1190, T1210]
   19  affected_products: ["CODESYS Control RTE (SL)", "CODESYS Control Win (SL)", "CODESYS Control for Linux SL", "CODESYS Control for PFC200 SL", "CODESYS Control for PLCnext SL"]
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
   58    - url: "https://www.certvde.com/en/advisories/VDE-2026-169/"
   59      publisher: "CERT@VDE"
   60      date: "2026-11-30"
   61      role: primary
   62    - url: "https://www.certvde.com/en/advisories/VDE-2026-171/"
   63      publisher: "CERT@VDE"
   64      date: "2026-11-30"
   65      role: corroborating
   66    - url: "https://www.certvde.com/en/advisories/VDE-2026-170/"
   67      publisher: "CERT@VDE"
   68      date: "2026-11-30"
   69      role: corroborating
   70    - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145"
   71      publisher: "ENISA EUVD"
   72      date: "2026-11-30"
   73      role: corroborating
   74    - url: "https://certvde.com/en/advisories/VDE-2026-116/"
   75      publisher: "CERT@VDE"
   76      date: "2026-11-30"
   77      role: corroborating
   78    - url: "https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148"
   79      publisher: "CSIRT Italia (ACN), alert AL04/261204/CSIRT-ITA"
   80      date: "2026-12-04"
   81      role: corroborating
   82    - url: "https://plc2shell.com/en/plc2shell-vulnerability/"
   83      publisher: "Limes Security GmbH (discoverer, PLC2Shell research)"
   84      date: "2026-12-02"
   85      role: corroborating
   86    - url: "https://plc2shell.com/en/plc2shell-vulnerability/internet-exposure/"
   87      publisher: "Limes Security GmbH (internet exposure scan)"
   88      date: "2026-12-03"
   89      role: corroborating
   90    - url: "https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html"
   91      publisher: "Ostorlab"
   92      date: "2026-12-03"
   93      role: corroborating
   94  closed_sources: []
   95  evidence:
        … 2 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 96-101
  102  verification: single-source
  103  sourcing_note: >
  104    CERT@VDE's coordinated advisory for CODESYS GmbH is the origin of the CVSS 3.1 9.8 score, which CSIRT Italia, Limes and Ostorlab restate, while the EUVD record of the same CNA data shows CVSS 4.0 9.3. Public proof-of-concept status rests on CSIRT Italia's alert, which names no location for it, and on Ostorlab's revision of 2026-12-05, which describes two public repositories; Limes Security says it withholds its own exploit details.
  105  confidence: medium
  106  references: []
  107  deep_dive: false
  108  deep_dive_category: null
  109  org_triage: null
  110  classification:
  111    reliability: A
  112    credibility: 2
  113  watchlist_hit: false
  114  actions:
  115    - "Restrict the CODESYS online-protocol service and the web-visualization HTTP and WebSocket service of every CODESYS Control runtime to named engineering workstations and operator panels by firewall or segmentation and update the Windows and RTE products to 3.5.22.50, because CVE-2026-127148 and the three web-server flaws give unauthenticated attackers code execution, a crash or memory disclosure on the controller and the Linux, ARM and PLC-vendor runtimes have no fixed release until 4.24.0.0 in December 2026."
  116  updates:
  117  … 2026-12-02T04:49:52Z update: CERT@VDE's second CODESYS Control advisory, VDE-2026-116, adds three unauthenticated flaws in the runtime's web server (CVSS 3.1 8.1, 7.5 and 7.5), fixed in the same builds, with a WebSocket switch that covers two of them and no mitigation for the third.
  125  … 2026-12-05T04:43:24Z update: CSIRT Italia's alert of 2026-12-04 says a public proof of concept exists for CVE-2026-127148, while Limes Security says it is withholding its exploit details and Ostorlab reported none public as of 2026-12-03. Limes, which says it demonstrated code execution on three runtimes and a Modicon M241, counted 1,094 internet-reachable controllers, none of the 417 in its headline figures with a known version patched.
  135    - at: "2026-12-06T14:57:35Z"
  136      run_id: 2026-12-06T1406Z-audit
  137      type: update
  138      summary: >
  139        Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories for
  140        CVE-2026-127148 (2026-12-01 and 2026-12-04), one of them claiming network-only code execution
  141        against Linux and Windows runtimes, and still no in-the-wild exploitation or CISA KEV listing.
  142      fields: [body, cves, headline, sourcing_note, summary, tags]
  143  migrated_from: null
  144  ---
  145  
  146  CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30 for the CODESYS Control runtime: the CmpChannelMgr and CmpChannelMgrEmbedded components check the length of online service packets improperly, an out-of-bounds write, so one crafted packet sent through the CODESYS online protocol lets an unauthenticated remote attacker execute arbitrary code on the controller (CVE-2026-127148, CVSS 3.1 9.8; the EUVD record of the same CNA data shows CVSS 4.0 9.3) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/); [ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145)). The advisory's four other flaws need authentication and cause denial of service, change redundancy settings or make redundant PLCs stop controlling the process, or alter the persistence of debug breakpoints ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); VDE-2026-170 adds two flaws in the Linux and QNX platform adaptation layer, one giving code execution to an authenticated high-privileged attacker and one disclosing memory information to a low-privileged one ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-170/)), and VDE-2026-171 adds two unauthenticated denial-of-service flaws in the TCP and UDP network stack of CODESYS Control RTE (CVSS 3.1 7.5 each) ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-171/)). VDE-2026-116 adds three unauthenticated flaws in the CmpWebServer component that serves web visualizations (CVE-2026-127071, CVE-2026-79626 and CVE-2026-127072), fixed in the same builds ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  147  
  148  Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, Gateway, HMI SL and others) are fixed in 3.5.22.50. The Linux, ARM and PLC-vendor runtimes (Control for Linux SL, Linux ARM SL, PFC100 and PFC200 SL, PLCnext SL, Raspberry Pi SL and others) are fixed in 4.24.0.0, whose release is planned for December 2026 ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). The advisory says nothing about exploitation.
  149  
  150  **Exposure:** any controller or soft PLC that runs a listed CODESYS Control runtime, including the runtimes inside other vendors' PLCs and touch panels named in the product list, whose online-protocol service answers hosts other than engineering workstations ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)), or whose web server is active, which by default requires a running application with an enabled Web Visualization ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  151  
  152  **Detection:** in industrial network monitoring, connections to a controller's online-protocol service from any host other than an engineering workstation or gateway; on a controller that untrusted hosts could reach, compare the running application and settings with a known-good copy, because code execution on the runtime gives the attacker the controller ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)); for the web server, HTTP or WebSocket requests to a controller from hosts other than operator panels, and runtime crashes or restarts.
  153  
  154  **Defender takeaway:** CERT@VDE's mitigation is to restrict network access to the online-protocol services with firewalls and segmentation, allow only trusted systems, keep devices off the internet and use a VPN with strong authentication where remote access is needed ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). Update the Windows and RTE products to 3.5.22.50 now; for the Linux, ARM and PLC-vendor runtimes that restriction is the only lever until version 4.24.0.0 ships, and two public proof-of-concept repositories now exist, though no in-the-wild exploitation is reported as of 2026-12-05 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)). For the web server, disabling its WebSocket with WebSocketSupportDisabled=1 in the CmpWebServer section covers CVE-2026-79626 and CVE-2026-127071 only, and the advisory gives no mitigation for CVE-2026-127072 ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
  155  
  156  ## Update — 2026-12-02T04:49:52Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 169 words, lines 156-159
  160  ## Update — 2026-12-05T04:43:24Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 254 words, lines 160-167
  168  ## Update — 2026-12-06T14:57:35Z
  169  
  170  Ostorlab revised its analysis on 2026-12-05: two public repositories now publish proof-of-concept code for CVE-2026-127148, one created on 2026-12-01 that reports network-only code execution against Virtual Control for Linux SL 4.23.0.0 and Control Win 64 3.5.22.40, and one published on 2026-12-04; Ostorlab reports no in-the-wild exploitation and no CISA KEV listing as of 2026-12-05 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)). Its advice is to install 3.5.22.50 where it exists, ask the device manufacturer for firmware on embedded controllers, and restrict the online services to trusted engineering systems until 4.24.0.0 ships ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -5 +5 @@ title: "CODESYS Control CVE-2026-127148: unauthenticated out-of-bounds write in
headline: "CODESYS Control: unauthenticated RCE (9.8), {+two public PoCs,+} Linux fix due December; [-CSIRT Italia flags a public PoC"-]{+restrict the online services"+}
@@ -7 +7 @@ summary: >
  CERT@VDE published CODESYS GmbH's advisory VDE-2026-169 on 2026-11-30: CVE-2026-127148 (CVSS 3.1 9.8) lets an unauthenticated remote attacker run code on a controller with one crafted packet sent through the CODESYS online protocol, and the advisory says nothing about exploitation. Windows and RTE products are fixed in version 3.5.22.50, the Linux, ARM and PLC-vendor runtimes (PFC100 and PFC200, PLCnext, Raspberry Pi and others) wait for version 4.24.0.0, planned for December 2026, and a second advisory, VDE-2026-116, adds three unauthenticated web-server flaws with the same fixed builds. CSIRT Italia said on 2026-12-04 that a public proof of concept exists, while Limes Security says it is withholding its exploit [-details-]{+details,+} and [-Ostorlab reported none public as-]{+Ostorlab's revision+} of [-2026-12-03;-]{+2026-12-05 reports two public proof-of-concept repositories, published on 2026-12-01 and 2026-12-04, and no in-the-wild exploitation;+} Limes counted 1,094 internet-reachable controllers, none of the 417 with a known version patched.
@@ -9 +9 @@ discovered_at: "2026-12-01T04:45:00Z"
updated_at: [-"2026-12-05T04:43:24Z"-]{+"2026-12-06T14:57:35Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, ot-ics, rce, pre-auth, {+poc-public,+} patch-available]
@@ -27 +27 @@ cves:
    status: [-[patch-available,-]{+[poc-public, patch-available,+} mitigation-only]
@@ -104 +104 @@ sourcing_note: >
  CERT@VDE's coordinated advisory for CODESYS GmbH is the origin of the CVSS 3.1 9.8 score, which CSIRT Italia, Limes and Ostorlab restate, while the EUVD record of the same CNA data shows CVSS 4.0 9.3. Public proof-of-concept status rests on CSIRT Italia's alert, which names no location for it, [-while-]{+and on Ostorlab's revision of 2026-12-05, which describes two public repositories;+} Limes Security says it withholds its {+own+} exploit [-details and Ostorlab reported none public as of 2026-12-03.-]{+details.+}
@@ -134,0 +135,8 @@ updates:
  {+- at: "2026-12-06T14:57:35Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Ostorlab's revision of 2026-12-05 reports two public proof-of-concept repositories for+}
{+      CVE-2026-127148 (2026-12-01 and 2026-12-04), one of them claiming network-only code execution+}
{+      against Linux and Windows runtimes, and still no in-the-wild exploitation or CISA KEV listing.+}
{+    fields: [body, cves, headline, sourcing_note, summary, tags]+}
@@ -146 +154 @@ Windows and RTE products (Control RTE SL, Control Win SL, the Runtime Toolkit, G
**Defender takeaway:** CERT@VDE's mitigation is to restrict network access to the online-protocol services with firewalls and segmentation, allow only trusted systems, keep devices off the internet and use a VPN with strong authentication where remote access is needed ([CERT@VDE, 2026-11-30](https://www.certvde.com/en/advisories/VDE-2026-169/)). Update the Windows and RTE products to 3.5.22.50 now; for the Linux, ARM and PLC-vendor runtimes that restriction is the only lever until version 4.24.0.0 [-ships.-]{+ships, and two public proof-of-concept repositories now exist, though no in-the-wild exploitation is reported as of 2026-12-05 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)).+} For the web server, disabling its WebSocket with WebSocketSupportDisabled=1 in the CmpWebServer section covers CVE-2026-79626 and CVE-2026-127071 only, and the advisory gives no mitigation for CVE-2026-127072 ([CERT@VDE, 2026-11-30](https://certvde.com/en/advisories/VDE-2026-116/)).
@@ -158,0 +167,4 @@ Limes' scan counted 1,094 confirmed CODESYS controllers reachable from the inter

{+## Update — 2026-12-06T14:57:35Z+}

{+Ostorlab revised its analysis on 2026-12-05: two public repositories now publish proof-of-concept code for CVE-2026-127148, one created on 2026-12-01 that reports network-only code execution against Virtual Control for Linux SL 4.23.0.0 and Control Win 64 3.5.22.40, and one published on 2026-12-04; Ostorlab reports no in-the-wild exploitation and no CISA KEV listing as of 2026-12-05 ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)). Its advice is to install 3.5.22.50 where it exists, ask the device manufacturer for firmware on embedded controllers, and restrict the online services to trusted engineering systems until 4.24.0.0 ships ([Ostorlab, 2026-12-03](https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html)).+}

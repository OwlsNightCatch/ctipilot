# review entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 30/30, evidence 8/8, updates 11/12, sections 11/12 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Java4Shell, CVE-2026-114938, OpenJDK 17.0.6 and later and Oracle Java SE on x86-64 CPUs with AVX-512 VBMI: a heap overflow in the Base64 decoder that Calif chains into pre-authentication code execution in Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate; fixed in 17.0.21.1, 21.0.13.1, 25.0.5.1 and 27.0.1.1, GreyNoise reports exploitation attempts, none confirmed successful against its sensors (CVSS 3.1 8.1)"
    5  headline: "Java4Shell: OpenJDK Base64 heap overflow chained to pre-auth RCE in Jira and Keycloak; update Java, attempts seen"
    6  summary: >
    7    Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 fix CVE-2026-114938, an out-of-bounds write in the AVX-512 Base64 decoder that Calif, one of its credited reporters, scores CVSS 4.0 9.2 and says it turned into pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate; Oracle scores it CVSS 3.1 8.1 with high attack complexity. Only x86-64 hosts with AVX-512 VBMI are affected, a trigger proof of concept is public, Calif withholds its product chains, a second researcher claims a working exploit with no release stated, GreyNoise reports exploitation attempts without a confirmed success against its sensors, and VulnCheck says a working exploit is available to its customers. NCSC.ch and BACS warn operators to update internet-reachable Java applications and identity services first, and Cisco's advisory, at version 1.6, lists Catalyst Center, IOS XE and ISE as not affected while Siemens still lists Siveillance Control, Siveillance Control Pro and Desigo CC Advanced Reporting with no fix. Atlassian's Critical Security Advisory of 2026-12-01 lists the affected and fixed Data Center versions of Bamboo, Bitbucket, Confluence, Jira and Jira Service Management and says to remove instances from the internet until they are patched or mitigated, if possible, Siemens now fixes Industrial Edge Management Pro and Virtual, and Elastic fixed Elasticsearch, Logstash and Elastic Cloud Enterprise builds.
    8  discovered_at: "2026-11-18T05:03:30Z"
    9  updated_at: "2026-12-10T04:58:21Z"
   10  event_date: "2026-11-17"
   11  run_id: 2026-11-18T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]
   15  regions: [global, switzerland]
   16  sectors: [technology]
   17  entities: ["product:openjdk", "product:oracle-java-se", "product:oracle-graalvm-for-jdk", "product:cisco-secure-network-analytics", "product:cisco-secure-workload", "product:elastic-elasticsearch", "product:elastic-logstash", "product:siemens-siveillance-control", "product:siemens-siveillance-control-pro", "product:siemens-industrial-edge-management-pro", "product:siemens-industrial-edge-management-virtual", "product:citrix-endpoint-management", "product:citrix-analytics", "product:hpe-networking-clearpass-policy-manager", "product:hpe-aruba-networking-sd-wan-orchestrator", "product:siemens-desigo-cc-advanced-reporting", "product:arista-cloudvision-cue", "product:arista-cloudvision-appliance", "product:arista-danz-monitoring-fabric", "product:symantec-endpoint-protection-manager", "product:broadcom-liveupdate-administrator", "product:broadcom-data-loss-prevention", "product:broadcom-data-center-security-manager"]
   18  techniques: [T1190, T1203]
   19  affected_products: ["OpenJDK", "Oracle Java SE", "Oracle GraalVM for JDK", "Cisco Secure Network Analytics", "Cisco Secure Workload", "Elastic Elasticsearch", "Elastic Logstash", "Siemens Siveillance Control", "Siemens Siveillance Control Pro", "Siemens Industrial Edge Management Pro", "Siemens Industrial Edge Management Virtual", "Citrix Endpoint Management", "Citrix Analytics", "HPE Networking ClearPass Policy Manager", "HPE Aruba Networking SD-WAN Orchestrator", "Siemens Desigo CC Advanced Reporting", "Arista CloudVision CUE", "Arista CloudVision Appliance", "Arista DANZ Monitoring Fabric", "Symantec Endpoint Protection Manager", "Broadcom LiveUpdate Administrator", "Broadcom Data Loss Prevention", "Broadcom Data Center Security Manager"]
   20  cves:
   21    - id: CVE-2026-114938
   22      cvss: "8.1"
   23      epss: null
   24      type: memory-corruption
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available]
   28      affected: "OpenJDK 17.0.6 and later, 21, 25 and 27 up to 17.0.21.0.3, 21.0.13.0.3, 25.0.5.0.3 and 27.0.1.0.3 on x86-64 with AVX-512 VBMI; Oracle Java SE 8u511b33-perf"
   29      fixed: "Oracle builds 17.0.21.1, 21.0.13.1, 25.0.5.1, 27.0.1.1 and 8u513-perf; Cisco plans Secure Workload 4.1 for February 2027 and Secure Network Analytics patches in 7.6.1, 7.6.0 and 7.5.3 with the date to be determined, and lists further affected products in its advisory; Atlassian Data Center fixed releases Jira and Jira Service Management 10.3.28 and 11.3.14, Confluence 9.2.30 and 10.2.22, Bitbucket 9.4.28, 10.2.10 and 10.5.3, Bamboo 10.2.27, 12.1.14 and 13.0.2; Elasticsearch and Logstash 8.19.26, 9.4.10 and 9.5.7, Elastic Cloud Enterprise 3.8.7 and 4.2.2; Tanzu Foundation Core 3.1.19, 3.1.20 and 3.3.11, with no fixed 11.0 release; Splunk lists AppDynamics On-Premises Virtual Appliance and Events Service 26.7.2 and Controller and Enterprise Console 26.7.4 as fixed, with Splunk UBA and Observability Cloud in progress; Mitel Performance Analytics 3.6.0 to 3.6.4 affected with an update planned in 3.6.5; Siemens fixes Industrial Edge Management Pro in V1.15.21 and V2.3.3 and Virtual in V3.0.3 and has no fix yet for Siveillance Control, Siveillance Control Pro or Desigo CC Advanced Reporting V8 and V9; HPE has fixed builds for AirWave 8.3.0.8 and SD-WAN Orchestrator 9.7.2.41110 and 9.7.1.42066, a ClearPass 6.14.1-HF3 fix expected 2026-12-01, and no date for its other listed products"
   30  sources:
        … 30 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 31-150
  151  closed_sources: []
  152  evidence:
        … 8 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 153-177
  178  verification: multi-source
  179  sourcing_note: >
  180    Oracle's CVE record scores CVSS 3.1 8.1 with high attack complexity and Calif scores CVSS 4.0 9.2; the Oracle score is the one recorded. The pre-authentication code-execution chains in six products are Calif's own demonstrations: no vendor statement and no released independent reproduction of them was found (Tenable relays a second researcher's claim of a working exploit with no release stated), and Upwind reproduced only the heap overflow. The NCSC.ch hub and Talos say no malicious exploitation is established, while Tenable relays GreyNoise's exploitation attempts (none confirmed successful against its sensors) and VulnCheck's customer exploit.
  181  confidence: medium
  182  references: []
  183  deep_dive: false
  184  deep_dive_category: null
  185  org_triage: null
  186  classification:
  187    reliability: A
  188    credibility: 2
  189  watchlist_hit: false
  190  actions:
  191    - "On every x86-64 host with an AVX-512 VBMI processor that runs Java 17, 21, 25 or 27, update the JDK to 17.0.21.1, 21.0.13.1, 25.0.5.1 or 27.0.1.1 (or 8u513-perf) and restart the Java processes and containers, starting with the internet-reachable applications and the identity, build and artifact servers Calif names (Keycloak, Jira, Confluence, Artifactory, Jenkins, PingFederate), and install the vendor's fixed release where the product bundles its own Java (Atlassian Data Center, Elastic), because Calif chains the flaw into pre-authentication code execution in those servers and GreyNoise reports exploitation attempts."
  192  updates:
  193  … 2026-11-19T05:03:07Z update: GreyNoise reports exploitation attempts against CVE-2026-114938 as of 2026-11-18, none confirmed successful against its sensors, and VulnCheck says a working RCE exploit is available to its customers; Cisco lists 13 products as affected with fixed releases still to be determined, Fortinet is still investigating, BACS's warning adds internal systems and supplier clarification, and Tenable says Red Hat and Ubuntu had released no fix and Debian only an unstable-branch fix as of 2026-11-18, with Keycloak recommending a JVM option as the interim mitigation.
  204  … 2026-11-20T05:12:29Z update: Elastic confirms Elasticsearch 7.17.3 and later is affected, with remote code execution needing an authenticated read-level user and unauthenticated actors limited to denial of service, and announces fixes without dates; Broadcom lists released Tanzu fixes and Palo Alto Networks lists fixed builds, none reporting exploitation.
  213  … 2026-11-21T04:38:58Z update: Siemens lists Siveillance Control, Siveillance Control Pro and Industrial Edge Management Pro and Virtual as affected with no fix, and Cisco's advisory version 1.3 moves Catalyst Center to not affected and shows IOS XE, ISE and UCS Central as not affected, so the earlier Cisco listing of Catalyst Center as affected no longer holds.
  222  … 2026-11-22T04:45:27Z improvement: Ubuntu and Debian list fixed OpenJDK packages and Red Hat has released fixed packages for Red Hat Enterprise Linux; Citrix lists Linux VDA, Analytics, XenMobile Server, App Layering and UniconOS Scout as impacted with no fixed build, and Mitel is still investigating MiCollab, MiVoice Business and most of its other products.
  231  … 2026-11-22T14:51:49Z update: Keycloak shipped 26.8 container images on OpenJDK 21.0.13.1, which carries the fix, and Atlassian will release out-of-cycle Data Center patches once Temurin builds exist, with an interim JVM mitigation; Oracle credits two reporters, Albert Yang and Calif's Quang Luong.
  239  … 2026-11-26T05:07:30Z update: HPE Networking's bulletin HPESBNW05193 lists Central On-Premises, New Central On-Premises, NetEdit, Analytics and Location Engine, AirWave, ClearPass 6.14.x and SD-WAN Orchestrator 9.7.x as affected, with fixes for AirWave and Orchestrator, a ClearPass fix expected on 2026-12-01, a hypervisor-level workaround and a flag check; Cisco's advisory is at version 1.4.
  248  … 2026-11-29T14:44:34Z update: Atlassian's update of 2026-11-25 lists fixed Data Center versions of Jira, Jira Service Management, Confluence, Bitbucket and Bamboo and announces a critical advisory for 2026-12-01; Elastic fixed Elasticsearch, Logstash and Elastic Cloud Enterprise; Broadcom corrected its Tanzu Foundation Core fixes and has no fixed 11.0; Splunk, Mitel and Siemens revised their product status and mitigations.
  257  … 2026-12-02T04:52:10Z update: Atlassian published its Critical Security Advisory on 2026-12-01 with affected and fixed Data Center versions of Bamboo, Bitbucket, Confluence, Jira and Jira Service Management and advice to remove instances from the internet until patched or mitigated; Siemens now lists fixes for Industrial Edge Management Pro and Virtual, Cisco's advisory reached version 1.5 and Splunk added fixed AppDynamics agents.
  267  … 2026-12-02T21:11:41Z update: Cisco's advisory reached version 1.6 (Final) with a statement that workarounds exist for a number of products and still gives no release number for several contact-centre products. Arista's Security Advisory 0228 now lists CloudVision CUE, CloudVision Appliance software, the DANZ Monitoring Fabric appliances and Multi Cloud Director as affected, with no fixed release yet, a vendor script procedure as mitigation for the appliances and no mitigation for CV-CUE.
  277  … 2026-12-06T14:52:20Z update: Oracle's revised advisory (Rev 2, 2026-12-04) credits four reporters for CVE-2026-114938, not two, and Citrix now lists the Linux VDA of Citrix Virtual Apps and Desktops as not impacted, with the distribution's patched OpenJDK and a ctxjproxy restart as the fix. Keycloak's interim JVM option in the 2026-11-19 update is attributed to Tenable's update of 2026-11-18; the distribution status of 2026-11-18, which Tenable's revised FAQ no longer carries, rests on the later update that records Red Hat's and Ubuntu's fixes.
  288  … 2026-12-10T04:58:21Z update: Broadcom's Java4Shell advisory lists Data Loss Prevention, LiveUpdate Administrator and, since 2026-12-08, Symantec Endpoint Protection Manager as affected, with no fixed build stated on the page.
  296    - at: "2026-12-13T15:18:45Z"
  297      run_id: 2026-12-13T1406Z-audit
  298      type: correction
  299      summary: >
  300        Splunk's advisory, revised on 2026-12-10, gives AppDynamics Events Service a fix in 26.7.2, not
  301        26.7.4; Fortinet now lists seven products under investigation, not dozens. Broadcom added Data
  302        Center Security Manager to its affected list on 2026-12-10, and Citrix changed UniconOS Management
  303        (Scout) to not impacted on 2026-12-09.
  304      fields: [affected_products, body, cves, entities]
  305  migrated_from: null
  306  ---
  307  
  308  Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 list CVE-2026-114938 in the hotspot compiler component, which Oracle rates CVSS 3.1 8.1 with high attack complexity ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html); [OpenJDK, 2026-11-17](https://openjdk.org/groups/vulnerability/advisories/2026-11-17)). Calif, one of the reporters Oracle credits ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)), says HotSpot's x86-64 Base64 intrinsic, which uses AVX-512 VBMI instructions, calculates a negative output length for a short padded input and that length becomes a full 64-byte write that sends 62 bytes past the end of the array; only the landing position of the write is controllable, a misplaced write can crash the JVM ([Calif, 2026-11-17](https://calif.io/java4shell)). It scores the flaw CVSS 4.0 9.2 and reports pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate, authenticated execution in several further server products, and a client-side path in which a Java program that opens a TLS connection to a malicious server is compromised ([Calif, 2026-11-17](https://calif.io/java4shell)). Tenable relays Immersive's claim of a working exploit with no release stated ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
  309  
  310  The flaw needs an x86-64 processor with AVX-512 VBMI and affects OpenJDK from 17.0.6 on, ARM64 hosts are not affected ([Calif, 2026-11-17](https://calif.io/java4shell)). CISA published an alert to patch immediately ([CISA, 2026-11-17](https://www.cisa.gov/news-events/alerts/2026/11/17/critical-java-vulnerability-requires-immediate-patching)), and the NCSC.ch Cyber Security Hub says the published research demonstrates exploitation without establishing malicious exploitation ([NCSC.ch, 2026-11-17](https://security-hub.ncsc.admin.ch/#/posts/13198)); Talos has seen no exploitation in the wild yet and expects probing ([Talos, 2026-11-18](https://blog.talosintelligence.com/java4shell/)), while Tenable relays GreyNoise's report of exploitation attempts as of 2026-11-18, none confirmed successful against its sensors, and VulnCheck's statement that a working RCE exploit is available to its customers ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
  311  
  312  **Exposure:** a Java 17, 21, 25 or 27 runtime, or the Java 8 performance build, at or below the affected builds ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)), fixed in Oracle's 17.0.21.1, 21.0.13.1, 25.0.5.1, 27.0.1.1 and 8u513-perf ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)); BACS says to check that the running applications actually use the corrected Java version ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)). The CPU must report the avx512f, avx512bw, avx512vbmi and bmi2 flags, which means Intel Ice Lake to Granite Rapids and AMD Zen 4 or newer ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). Pre-authentication reach depends on the application decoding attacker-controlled Base64 with the basic or URL decoder of java.util.Base64 before it authenticates the caller ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). Cisco's advisory (version 1.6) lists Secure Network Analytics and Secure Workload as affected and Catalyst Center, IOS XE and ISE as not ([Cisco, 2026-11-18](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z)); Fortinet lists none as confirmed affected and seven as under investigation ([Fortinet, 2026-11-18](https://fortiguard.fortinet.com/psirt/FG-IR-26-278)); BACS adds internal systems and supplier-run Java software (translated from German) ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)).
  313  
  314  **Detection:** unexplained hs_err_pid crash logs on internet-facing Java applications, where the log may not name Base64 because the crash comes later ([Equixly, 2026-11-17](https://equixly.com/blog/2026/11/17/cve-2026-114938-pre-auth-heap-overflow-in-java-17-21-and-25/)); child processes of the server and administrative activity on identity, build and artifact platforms follow from Calif's chains. In request and application logs, Upwind suggests Base64-alphabet tokens of 32 or more characters that end in = with a length not a multiple of 4, starting with Authorization headers, and bursts of IllegalArgumentException from java.util.Base64$Decoder or of restarts ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). An update does not remove a compromise that has already happened ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)).
  315  
  316  **Defender takeaway:** update and restart, internet-reachable and identity services first. Where an update waits, Calif gives two JVM options, -XX:-UseBASE64Intrinsics or -XX:UseAVX=2 on x86-64 hosts only, because OpenJDK on ARM does not recognize it and fails to start ([Calif, 2026-11-17](https://calif.io/java4shell)).
  317  
  318  ## Update — 2026-11-19T05:03:07Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 170 words, lines 318-321
  322  ## Update — 2026-11-20T05:12:29Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 272 words, lines 322-327
  328  ## Update — 2026-11-21T04:38:58Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 128 words, lines 328-331
  332  ## Improvement — 2026-11-22T04:45:27Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 219 words, lines 332-337
  338  ## Update — 2026-11-22T14:51:49Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 95 words, lines 338-341
  342  ## Update — 2026-11-26T05:07:30Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 312 words, lines 342-349
  350  ## Update — 2026-11-29T14:44:34Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 222 words, lines 350-353
  354  ## Update — 2026-12-02T04:52:10Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 395 words, lines 354-361
  362  ## Update — 2026-12-02T21:11:41Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 265 words, lines 362-367
  368  ## Update — 2026-12-06T14:52:20Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 103 words, lines 368-371
  372  ## Update — 2026-12-10T04:58:21Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 77 words, lines 372-375
  376  ## Correction — 2026-12-13T15:18:45Z
  377  
  378  Splunk revised SVD-2026-1102 on 2026-12-10: AppDynamics On-Premises Events Service is fixed in 26.7.2, not 26.7.4 as the advisory listed before, while Controller and Enterprise Console stay at 26.7.4 ([Splunk, 2026-11-18](https://advisory.splunk.com/advisories/SVD-2026-1102)). Fortinet's FG-IR-26-278, whose list of products under investigation was last updated on 2026-12-02, lists seven, among them FortiEDR, FortiSIEM and FortiAnalyzer-BigData, and still none as confirmed affected ([Fortinet, 2026-11-18](https://fortiguard.fortinet.com/psirt/FG-IR-26-278)). Broadcom's advisory 39635 moved Data Center Security Manager to affected on 2026-12-10, its fourth affected product, and links a separate advisory (39958) for it ([Broadcom, 2026-11-18](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39635)). Citrix changed UniconOS Management (Scout) to not impacted on 2026-12-09; Citrix Analytics, Endpoint Management (XenMobile Server) and App Layering remain impacted with fixed builds still to be determined ([Citrix, 2026-11-19](https://support.citrix.com/external/article/CTX697367/citrix-security-advisory-for-cve20261149.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -17 +17 @@ sectors: [technology]
… "product:citrix-endpoint-management", "product:citrix-analytics", "product:hpe-networking-clearpass-policy-manager", "product:hpe-aruba-networking-sd-wan-orchestrator", "product:siemens-desigo-cc-advanced-reporting", "product:arista-cloudvision-cue", "product:arista-cloudvision-appliance", "product:arista-danz-monitoring-fabric", "product:symantec-endpoint-protection-manager", "product:broadcom-liveupdate-administrator", [-"product:broadcom-data-loss-prevention"]-]{+"product:broadcom-data-loss-prevention", "product:broadcom-data-center-security-manager"]+}
@@ -19 +19 @@ techniques: [T1190, T1203]
… "Symantec Endpoint Protection Manager", "Broadcom LiveUpdate Administrator", "Broadcom Data Loss [-Prevention"]-]{+Prevention", "Broadcom Data Center Security Manager"]+}
@@ -29 +29 @@ cves:
… no fixed 11.0 release; Splunk lists AppDynamics On-Premises Virtual Appliance[-26.7.2-] and[-Controller,-] Events Service {+26.7.2 and Controller+} and Enterprise Console 26.7.4 as fixed, with Splunk UBA and …
@@ -295,0 +296,9 @@ updates:
  {+- at: "2026-12-13T15:18:45Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Splunk's advisory, revised on 2026-12-10, gives AppDynamics Events Service a fix in 26.7.2, not+}
{+      26.7.4; Fortinet now lists seven products under investigation, not dozens. Broadcom added Data+}
{+      Center Security Manager to its affected list on 2026-12-10, and Citrix changed UniconOS Management+}
{+      (Scout) to not impacted on 2026-12-09.+}
{+    fields: [affected_products, body, cves, entities]+}
@@ -303 +312 @@ The flaw needs an x86-64 processor with AVX-512 VBMI and affects OpenJDK from 17
… not ([Cisco, 2026-11-18](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z)); Fortinet lists none as confirmed affected and [-dozens-]{+seven+} as under investigation ([Fortinet, 2026-11-18](https://fortiguard.fortinet.com/psirt/FG-IR-26-278)); BACS adds internal systems and …
@@ -365,0 +375,4 @@ Broadcom's Enterprise Security Group advisory 39635, rated High and still open,

{+## Correction — 2026-12-13T15:18:45Z+}

{+Splunk revised SVD-2026-1102 on 2026-12-10: AppDynamics On-Premises Events Service is fixed in … (115 words, whole in the current state above) … Layering remain impacted with fixed builds still to be determined ([Citrix, 2026-11-19](https://support.citrix.com/external/article/CTX697367/citrix-security-advisory-for-cve20261149.html)).+}

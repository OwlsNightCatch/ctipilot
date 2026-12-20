# review entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 30/31, evidence 8/8, updates 13/14, sections 12/14 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Java4Shell, CVE-2026-114938, OpenJDK 17.0.6 and later and Oracle Java SE on x86-64 CPUs with AVX-512 VBMI: a heap overflow in the Base64 decoder that Calif chains into pre-authentication code execution in Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate; fixed in 17.0.21.1, 21.0.13.1, 25.0.5.1 and 27.0.1.1, GreyNoise reports exploitation attempts, none confirmed successful against its sensors (CVSS 3.1 8.1)"
    5  headline: "Java4Shell: OpenJDK Base64 heap overflow chained to pre-auth RCE in Jira and Keycloak; update Java, attempts seen"
    6  summary: >
    7    Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 fix
    8    CVE-2026-114938, an out-of-bounds write in the AVX-512 Base64 decoder that affects only x86-64
    9    hosts with AVX-512 VBMI; Oracle scores it CVSS 3.1 8.1, and Calif says it reached
   10    pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence,
   11    Artifactory, Jenkins and PingFederate. A trigger proof of concept is public, GreyNoise reports
   12    exploitation attempts without a confirmed success against its sensors, and VulnCheck says a
   13    working exploit is available to its customers. Atlassian, Elastic and Siemens list fixed builds;
   14    Siemens still lists nine products with no fix.
   15  discovered_at: "2026-11-18T05:03:30Z"
   16  updated_at: "2026-12-20T15:44:06Z"
   17  event_date: "2026-11-17"
   18  run_id: 2026-11-18T0356Z-intel
   19  priority: high
   20  immediate_action: null
   21  tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]
   22  regions: [global, switzerland]
   23  sectors: [technology]
   24  entities: ["product:openjdk", "product:oracle-java-se", "product:oracle-graalvm-for-jdk", "product:cisco-secure-network-analytics", "product:cisco-secure-workload", "product:elastic-elasticsearch", "product:elastic-logstash", "product:siemens-siveillance-control", "product:siemens-siveillance-control-pro", "product:siemens-industrial-edge-management-pro", "product:siemens-industrial-edge-management-virtual", "product:citrix-endpoint-management", "product:citrix-analytics", "product:hpe-networking-clearpass-policy-manager", "product:hpe-aruba-networking-sd-wan-orchestrator", "product:siemens-desigo-cc-advanced-reporting", "product:arista-cloudvision-cue", "product:arista-cloudvision-appliance", "product:arista-danz-monitoring-fabric", "product:symantec-endpoint-protection-manager", "product:broadcom-liveupdate-administrator", "product:broadcom-data-loss-prevention", "product:broadcom-data-center-security-manager"]
   25  techniques: [T1190, T1203]
   26  affected_products: ["OpenJDK", "Oracle Java SE", "Oracle GraalVM for JDK", "Cisco Secure Network Analytics", "Cisco Secure Workload", "Elastic Elasticsearch", "Elastic Logstash", "Siemens Siveillance Control", "Siemens Siveillance Control Pro", "Siemens Industrial Edge Management Pro", "Siemens Industrial Edge Management Virtual", "Citrix Endpoint Management", "Citrix Analytics", "HPE Networking ClearPass Policy Manager", "HPE Aruba Networking SD-WAN Orchestrator", "Siemens Desigo CC Advanced Reporting", "Siemens Sinteso Works", "Siemens SintesoView", "Siemens Cerberus Remote", "Siemens Cerberus Engineering Tool", "Siemens SWING", "Arista CloudVision CUE", "Arista CloudVision Appliance", "Arista DANZ Monitoring Fabric", "Symantec Endpoint Protection Manager", "Broadcom LiveUpdate Administrator", "Broadcom Data Loss Prevention", "Broadcom Data Center Security Manager"]
   27  cves:
   28    - id: CVE-2026-114938
   29      cvss: "8.1"
   30      epss: null
   31      type: memory-corruption
   32      vector: zero-click
   33      auth: pre-auth
   34      status: [poc-public, patch-available]
   35      affected: "OpenJDK 17.0.6 and later, 21, 25 and 27 up to 17.0.21.0.3, 21.0.13.0.3, 25.0.5.0.3 and 27.0.1.0.3 on x86-64 with AVX-512 VBMI; Oracle Java SE 8u511b33-perf"
   36      fixed: "Oracle builds 17.0.21.1, 21.0.13.1, 25.0.5.1, 27.0.1.1 and 8u513-perf; Cisco plans Secure Workload 4.1 for February 2027 and Secure Network Analytics patches in 7.6.1, 7.6.0 and 7.5.3 with the date to be determined, and lists further affected products in its advisory; Atlassian Data Center fixed releases Jira and Jira Service Management 10.3.28 and 11.3.14, Confluence 9.2.30 and 10.2.22, Bitbucket 9.4.28, 10.2.10 and 10.5.3, Bamboo 10.2.27, 12.1.14 and 13.0.2; Elasticsearch and Logstash 8.19.26, 9.4.10 and 9.5.7, Elastic Cloud Enterprise 3.8.7 and 4.2.2; Tanzu Foundation Core 3.1.19, 3.1.20 and 3.3.11, with no fixed 11.0 release; Splunk lists AppDynamics On-Premises Virtual Appliance and Events Service 26.7.2 and Controller and Enterprise Console 26.7.4 as fixed, with Observability Cloud in progress and Splunk UBA now unaffected; Mitel Performance Analytics 3.6.0 to 3.6.4 affected with an update planned in 3.6.5; Siemens fixes Industrial Edge Management Pro in V1.15.21 and V2.3.3 and Virtual in V3.0.3 and has no fix yet for Siveillance Control, Siveillance Control Pro, Desigo CC Advanced Reporting V8 and V9, SWING, Sinteso Works, SintesoView, Cerberus Remote or the Cerberus Engineering tool; HPE lists fixed Central On-Premises 2.5.8.13 and 3.0.4.5, NetEdit 2.20.0, AirWave 8.3.0.8, SD-WAN Orchestrator 9.7.2.41110 and 9.7.1.42066, a ClearPass 6.14.1 hotfix patch and Intune-SCEP extension 1.8.0, and has no date for Analytics and Location Engine 5.2.1"
   37  sources:
        … 12 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 38-85
   86    - url: "https://cert-portal.siemens.com/productcert/csaf/ssa-810379.json"
   87      publisher: "Siemens ProductCERT (SSA-810379, CSAF)"
   88      date: "2026-11-19"
   89      role: corroborating
        … 18 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 90-161
  162  closed_sources: []
  163  evidence:
        … 8 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 164-188
  189  verification: multi-source
  190  sourcing_note: >
  191    Oracle's CVE record scores CVSS 3.1 8.1 with high attack complexity and Calif scores CVSS 4.0 9.2; the Oracle score is the one recorded. The pre-authentication code-execution chains in six products are Calif's own demonstrations: no vendor statement and no released independent reproduction of them was found (Tenable relays a second researcher's claim of a working exploit with no release stated), and Upwind reproduced only the heap overflow. The NCSC.ch hub and Talos say no malicious exploitation is established, while Tenable relays GreyNoise's exploitation attempts (none confirmed successful against its sensors) and VulnCheck's customer exploit.
  192  confidence: medium
  193  references: []
  194  deep_dive: false
  195  deep_dive_category: null
  196  org_triage: null
  197  classification:
  198    reliability: A
  199    credibility: 2
  200  watchlist_hit: false
  201  actions:
  202    - "On every x86-64 host with an AVX-512 VBMI processor that runs Java 17, 21, 25 or 27, update the JDK to 17.0.21.1, 21.0.13.1, 25.0.5.1 or 27.0.1.1 (or 8u513-perf) and restart the Java processes and containers, starting with the internet-reachable applications and the identity, build and artifact servers Calif names (Keycloak, Jira, Confluence, Artifactory, Jenkins, PingFederate), and install the vendor's fixed release where the product bundles its own Java (Atlassian Data Center, Elastic), because Calif chains the flaw into pre-authentication code execution in those servers and GreyNoise reports exploitation attempts."
  203  updates:
  204  … 2026-11-19T05:03:07Z update: GreyNoise reports exploitation attempts against CVE-2026-114938 as of 2026-11-18, none confirmed successful against its sensors, and VulnCheck says a working RCE exploit is available to its customers; Cisco lists 13 products as affected with fixed releases still to be determined, Fortinet is still investigating, BACS's warning adds internal systems and supplier clarification, and Tenable says Red Hat and Ubuntu had released no fix and Debian only an unstable-branch fix as of 2026-11-18, with Keycloak recommending a JVM option as the interim mitigation.
  215  … 2026-11-20T05:12:29Z update: Elastic confirms Elasticsearch 7.17.3 and later is affected, with remote code execution needing an authenticated read-level user and unauthenticated actors limited to denial of service, and announces fixes without dates; Broadcom lists released Tanzu fixes and Palo Alto Networks lists fixed builds, none reporting exploitation.
  224  … 2026-11-21T04:38:58Z update: Siemens lists Siveillance Control, Siveillance Control Pro and Industrial Edge Management Pro and Virtual as affected with no fix, and Cisco's advisory version 1.3 moves Catalyst Center to not affected and shows IOS XE, ISE and UCS Central as not affected, so the earlier Cisco listing of Catalyst Center as affected no longer holds.
  233  … 2026-11-22T04:45:27Z improvement: Ubuntu and Debian list fixed OpenJDK packages and Red Hat has released fixed packages for Red Hat Enterprise Linux; Citrix lists Linux VDA, Analytics, XenMobile Server, App Layering and UniconOS Scout as impacted with no fixed build, and Mitel is still investigating MiCollab, MiVoice Business and most of its other products.
  242  … 2026-11-22T14:51:49Z update: Keycloak shipped 26.8 container images on OpenJDK 21.0.13.1, which carries the fix, and Atlassian will release out-of-cycle Data Center patches once Temurin builds exist, with an interim JVM mitigation; Oracle credits two reporters, Albert Yang and Calif's Quang Luong.
  250  … 2026-11-26T05:07:30Z update: HPE Networking's bulletin HPESBNW05193 lists Central On-Premises, New Central On-Premises, NetEdit, Analytics and Location Engine, AirWave, ClearPass 6.14.x and SD-WAN Orchestrator 9.7.x as affected, with fixes for AirWave and Orchestrator, a ClearPass fix expected on 2026-12-01, a hypervisor-level workaround and a flag check; Cisco's advisory is at version 1.4.
  259  … 2026-11-29T14:44:34Z update: Atlassian's update of 2026-11-25 lists fixed Data Center versions of Jira, Jira Service Management, Confluence, Bitbucket and Bamboo and announces a critical advisory for 2026-12-01; Elastic fixed Elasticsearch, Logstash and Elastic Cloud Enterprise; Broadcom corrected its Tanzu Foundation Core fixes and has no fixed 11.0; Splunk, Mitel and Siemens revised their product status and mitigations.
  268  … 2026-12-02T04:52:10Z update: Atlassian published its Critical Security Advisory on 2026-12-01 with affected and fixed Data Center versions of Bamboo, Bitbucket, Confluence, Jira and Jira Service Management and advice to remove instances from the internet until patched or mitigated; Siemens now lists fixes for Industrial Edge Management Pro and Virtual, Cisco's advisory reached version 1.5 and Splunk added fixed AppDynamics agents.
  278  … 2026-12-02T21:11:41Z update: Cisco's advisory reached version 1.6 (Final) with a statement that workarounds exist for a number of products and still gives no release number for several contact-centre products. Arista's Security Advisory 0228 now lists CloudVision CUE, CloudVision Appliance software, the DANZ Monitoring Fabric appliances and Multi Cloud Director as affected, with no fixed release yet, a vendor script procedure as mitigation for the appliances and no mitigation for CV-CUE.
  288  … 2026-12-06T14:52:20Z update: Oracle's revised advisory (Rev 2, 2026-12-04) credits four reporters for CVE-2026-114938, not two, and Citrix now lists the Linux VDA of Citrix Virtual Apps and Desktops as not impacted, with the distribution's patched OpenJDK and a ctxjproxy restart as the fix. Keycloak's interim JVM option in the 2026-11-19 update is attributed to Tenable's update of 2026-11-18; the distribution status of 2026-11-18, which Tenable's revised FAQ no longer carries, rests on the later update that records Red Hat's and Ubuntu's fixes.
  299  … 2026-12-10T04:58:21Z update: Broadcom's Java4Shell advisory lists Data Loss Prevention, LiveUpdate Administrator and, since 2026-12-08, Symantec Endpoint Protection Manager as affected, with no fixed build stated on the page.
  307  … 2026-12-13T15:18:45Z correction: Splunk's advisory, revised on 2026-12-10, gives AppDynamics Events Service a fix in 26.7.2, not 26.7.4; Fortinet now lists seven products under investigation, not dozens. Broadcom added Data Center Security Manager to its affected list on 2026-12-10, and Citrix changed UniconOS Management (Scout) to not impacted on 2026-12-09.
  316  … 2026-12-16T04:46:24Z update: HPE Networking's bulletin HPESBNW05193 reached Revision 2 on 2026-12-15 with fixed builds for Central On-Premises, NetEdit, AirWave, ClearPass and SD-WAN Orchestrator and no date yet for Analytics and Location Engine, while its status still reads Investigating. Broadcom's advisory 39639 added fixed 11.0.2 releases of the Tanzu Greenplum Operator and Greenplum Ingestion Operator.
  325    - at: "2026-12-20T15:44:06Z"
  326      run_id: 2026-12-20T1406Z-audit
  327      type: update
  328      summary: >
  329        Cisco's advisory reached version 1.7 with updated fix information for four products, Splunk moved
  330        Splunk UBA to unaffected, and Siemens added the Sinteso FS20 EN engineering and SWING tools to
  331        SSA-810379's affected products with no fix.
  332      fields: [affected_products, body, cves, sources, summary]
  333  migrated_from: null
  334  ---
  335  
  336  Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 list CVE-2026-114938 in the hotspot compiler component, which Oracle rates CVSS 3.1 8.1 with high attack complexity ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html); [OpenJDK, 2026-11-17](https://openjdk.org/groups/vulnerability/advisories/2026-11-17)). Calif, one of the reporters Oracle credits ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)), says HotSpot's x86-64 Base64 intrinsic, which uses AVX-512 VBMI instructions, calculates a negative output length for a short padded input and that length becomes a full 64-byte write that sends 62 bytes past the end of the array; only the landing position of the write is controllable, a misplaced write can crash the JVM ([Calif, 2026-11-17](https://calif.io/java4shell)). It scores the flaw CVSS 4.0 9.2 and reports pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate, authenticated execution in several further server products, and a client-side path in which a Java program that opens a TLS connection to a malicious server is compromised ([Calif, 2026-11-17](https://calif.io/java4shell)). Tenable relays Immersive's claim of a working exploit with no release stated ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
  337  
  338  The flaw needs an x86-64 processor with AVX-512 VBMI and affects OpenJDK from 17.0.6 on, ARM64 hosts are not affected ([Calif, 2026-11-17](https://calif.io/java4shell)). CISA published an alert to patch immediately ([CISA, 2026-11-17](https://www.cisa.gov/news-events/alerts/2026/11/17/critical-java-vulnerability-requires-immediate-patching)), and the NCSC.ch Cyber Security Hub says the published research demonstrates exploitation without establishing malicious exploitation ([NCSC.ch, 2026-11-17](https://security-hub.ncsc.admin.ch/#/posts/13198)); Talos has seen no exploitation in the wild yet and expects probing ([Talos, 2026-11-18](https://blog.talosintelligence.com/java4shell/)), while Tenable relays GreyNoise's report of exploitation attempts as of 2026-11-18, none confirmed successful against its sensors, and VulnCheck's statement that a working RCE exploit is available to its customers ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
  339  
  340  **Exposure:** a Java 17, 21, 25 or 27 runtime, or the Java 8 performance build, at or below the affected builds ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)), fixed in Oracle's 17.0.21.1, 21.0.13.1, 25.0.5.1, 27.0.1.1 and 8u513-perf ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)); BACS says to check that the running applications actually use the corrected Java version ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)). The CPU must report the avx512f, avx512bw, avx512vbmi and bmi2 flags, which means Intel Ice Lake to Granite Rapids and AMD Zen 4 or newer ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). Pre-authentication reach depends on the application decoding attacker-controlled Base64 with the basic or URL decoder of java.util.Base64 before it authenticates the caller ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). Cisco's advisory (version 1.7) lists Secure Network Analytics and Secure Workload as affected and Catalyst Center, IOS XE and ISE as not ([Cisco, 2026-11-18](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z)); Fortinet lists none as confirmed affected and seven as under investigation ([Fortinet, 2026-11-18](https://fortiguard.fortinet.com/psirt/FG-IR-26-278)); BACS adds internal systems and supplier-run Java software (translated from German) ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)).
  341  
  342  **Detection:** unexplained hs_err_pid crash logs on internet-facing Java applications, where the log may not name Base64 because the crash comes later ([Equixly, 2026-11-17](https://equixly.com/blog/2026/11/17/cve-2026-114938-pre-auth-heap-overflow-in-java-17-21-and-25/)); child processes of the server and administrative activity on identity, build and artifact platforms follow from Calif's chains. In request and application logs, Upwind suggests Base64-alphabet tokens of 32 or more characters that end in = with a length not a multiple of 4, starting with Authorization headers, and bursts of IllegalArgumentException from java.util.Base64$Decoder or of restarts ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). An update does not remove a compromise that has already happened ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)).
  343  
  344  **Defender takeaway:** update and restart, internet-reachable and identity services first. Where an update waits, Calif gives two JVM options, -XX:-UseBASE64Intrinsics or -XX:UseAVX=2 on x86-64 hosts only, because OpenJDK on ARM does not recognize it and fails to start ([Calif, 2026-11-17](https://calif.io/java4shell)).
  345  
  346  ## Update — 2026-11-19T05:03:07Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 170 words, lines 346-349
  350  ## Update — 2026-11-20T05:12:29Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 272 words, lines 350-355
  356  ## Update — 2026-11-21T04:38:58Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 128 words, lines 356-359
  360  ## Improvement — 2026-11-22T04:45:27Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 219 words, lines 360-365
  366  ## Update — 2026-11-22T14:51:49Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 95 words, lines 366-369
  370  ## Update — 2026-11-26T05:07:30Z
  371  
  372  HPE Networking's bulletin HPESBNW05193 of 2026-11-25 (status Investigating) lists as known affected Central On-Premises 2.5.8 build 12 and below, New Central On-Premises 3.0.4.4 and below, NetEdit 2.19.0 and below, Analytics and Location Engine 5.2.0 and below, AirWave 8.3.0.7 and below, ClearPass Policy Manager 6.14.x and SD-WAN Orchestrator 9.7.x. It says exposure depends on the environment: an instance whose CPU does not expose the avx512vbmi feature is not vulnerable, which HPE checks with a search of /proc/cpuinfo for that flag ([HPE Networking, 2026-11-25](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt)).
  373  
  374  HPE's workaround for virtual machines is to hide the avx512vbmi feature from the guest at the hypervisor (a per-VM mask or an EVC baseline of Skylake or Cascade Lake generation on VMware, and equivalent settings on QEMU/KVM, Proxmox, OpenStack Nova, Xen, VirtualBox and Firecracker), followed by a power cycle; Hyper-V cannot mask a single feature and public clouds need an instance family without VBMI. Central On-Premises, New Central On-Premises and bare-metal ClearPass cannot hide the flag, so HPE says to restrict management access to a dedicated segment or firewall policy, and it names no JVM option. HPE knows of no public discussion or exploit code against its products ([HPE Networking, 2026-11-25](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt)).
  375  
  376  Cisco's advisory at version 1.4: Catalyst Center, ISE, IOS XE, IOS XR and NX-OS read not affected, about 26 other products are listed as affected with the release or date still to be determined, patches for Secure Network Analytics are planned for 7.6.1, 7.6.0 and 7.5.3 ([Cisco, 2026-11-18](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z)). Siemens' advisory SSA-810379, at version 1.1 of 2026-11-23, adds Desigo CC Advanced Reporting V8 and V9 as affected with no fix ([Siemens, 2026-11-19](https://cert-portal.siemens.com/productcert/html/ssa-810379.html)).
  377  
  378  ## Update — 2026-11-29T14:44:34Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 222 words, lines 378-381
  382  ## Update — 2026-12-02T04:52:10Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 395 words, lines 382-389
  390  ## Update — 2026-12-02T21:11:41Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 265 words, lines 390-395
  396  ## Update — 2026-12-06T14:52:20Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 103 words, lines 396-399
  400  ## Update — 2026-12-10T04:58:21Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 77 words, lines 400-403
  404  ## Correction — 2026-12-13T15:18:45Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 115 words, lines 404-407
  408  ## Update — 2026-12-16T04:46:24Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 109 words, lines 408-413
  414  ## Update — 2026-12-20T15:44:06Z
  415  
  416  Cisco's advisory reached version 1.7 on 2026-12-16 with updated fix information for License (Smart Software Manager) On-Prem, Optical Networking Controller, Private 5G and Unified Contact Center Express ([Cisco, 2026-11-18](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z)). Splunk moved Splunk UBA from affected to unaffected on 2026-12-16 ([Splunk, 2026-11-18](https://advisory.splunk.com/advisories/SVD-2026-1102)). Siemens' SSA-810379, at version 1.2 of 2026-12-17, adds the Sinteso FS20 EN engineering and SWING tools (Sinteso Works, SintesoView, Cerberus Remote, Cerberus Engineering tool and SWING) to the affected products, with no fix available and the same interim JVM startup parameter as for the other products ([Siemens ProductCERT, 2026-11-19](https://cert-portal.siemens.com/productcert/csaf/ssa-810379.json)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7,8 @@ summary: >
  Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 fix
  CVE-2026-114938, an out-of-bounds write in the AVX-512 Base64 decoder that [-Calif, one of its credited reporters,-]{+affects only x86-64+}
{+  hosts with AVX-512 VBMI; Oracle+} scores {+it+} CVSS [-4.0 9.2-]{+3.1 8.1,+} and {+Calif+} says it [-turned into-]{+reached+}
  pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence,
  Artifactory, Jenkins and [-PingFederate; Oracle scores it CVSS 3.1 8.1 with high attack complexity. Only x86-64 hosts with AVX-512 VBMI are affected, a-]{+PingFederate. A+} trigger proof of concept is public,[-Calif withholds its product chains, a second researcher claims a working exploit with no release stated,-] GreyNoise reports
  exploitation attempts without a confirmed success against its sensors, and VulnCheck says a
  working exploit is available to its customers. [-NCSC.ch and BACS warn operators to update internet-reachable Java applications and identity services first, and Cisco's advisory, at version 1.6, lists Catalyst Center, IOS XE-]{+Atlassian, Elastic+} and [-ISE as not affected while-]{+Siemens list fixed builds;+}
  Siemens still lists [-Siveillance Control, Siveillance Control Pro and Desigo CC Advanced Reporting-]{+nine products+} with no fix.[-Atlassian's Critical Security Advisory of 2026-12-01 lists the affected and fixed Data Center versions of Bamboo, Bitbucket, Confluence, Jira and Jira Service Management and says to remove instances from the internet until they are patched or mitigated, if possible, Siemens now fixes Industrial Edge Management Pro and Virtual, and Elastic fixed Elasticsearch, Logstash and Elastic Cloud Enterprise builds.-]
@@ -9 +16 @@ discovered_at: "2026-11-18T05:03:30Z"
updated_at: [-"2026-12-16T04:46:24Z"-]{+"2026-12-20T15:44:06Z"+}
@@ -19 +26 @@ techniques: [T1190, T1203]
… "HPE Aruba Networking SD-WAN Orchestrator", "Siemens Desigo CC Advanced Reporting", {+"Siemens Sinteso Works", "Siemens SintesoView", "Siemens Cerberus Remote", "Siemens Cerberus Engineering Tool", "Siemens SWING",+} "Arista CloudVision CUE", "Arista CloudVision Appliance", "Arista DANZ Monitoring Fabric", …
@@ -29 +36 @@ cves:
… 26.7.2 and Controller and Enterprise Console 26.7.4 as fixed, with[-Splunk UBA and-] Observability Cloud in [-progress;-]{+progress and Splunk UBA now unaffected;+} Mitel Performance Analytics 3.6.0 to 3.6.4 affected with an update … and has no fix yet for Siveillance Control, Siveillance Control [-Pro or-]{+Pro,+} Desigo CC Advanced Reporting V8 and [-V9;-]{+V9, SWING, Sinteso Works, SintesoView, Cerberus Remote or the Cerberus Engineering tool;+} HPE lists fixed Central On-Premises 2.5.8.13 and 3.0.4.5, NetEdit 2.20.0, …
@@ -78,0 +86,4 @@ sources:
  {+- url: "https://cert-portal.siemens.com/productcert/csaf/ssa-810379.json"+}
{+    publisher: "Siemens ProductCERT (SSA-810379, CSAF)"+}
{+    date: "2026-11-19"+}
{+    role: corroborating+}
@@ -313,0 +325,8 @@ updates:
  {+- at: "2026-12-20T15:44:06Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Cisco's advisory reached version 1.7 with updated fix information for four products, Splunk moved+}
{+      Splunk UBA to unaffected, and Siemens added the Sinteso FS20 EN engineering and SWING tools to+}
{+      SSA-810379's affected products with no fix.+}
{+    fields: [affected_products, body, cves, sources, summary]+}
@@ -321 +340 @@ The flaw needs an x86-64 processor with AVX-512 VBMI and affects OpenJDK from 17
… before it authenticates the caller ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). Cisco's advisory (version [-1.6)-]{+1.7)+} lists Secure Network Analytics and Secure Workload as affected and …
@@ -357 +376 @@ HPE's workaround for virtual machines is to hide the avx512vbmi feature from the
Cisco's advisory at version [-1.4 (the page has since reached 1.6):-]{+1.4:+} Catalyst Center, ISE, IOS XE, IOS XR and NX-OS read …
@@ -393,0 +413,4 @@ Broadcom's advisory 39639, updated on 2026-12-15, adds fixed 11.0.2 releases of

{+## Update — 2026-12-20T15:44:06Z+}

{+Cisco's advisory reached version 1.7 on 2026-12-16 with updated fix information for … (90 words, whole in the current state above) … interim JVM startup parameter as for the other products ([Siemens ProductCERT, 2026-11-19](https://cert-portal.siemens.com/productcert/csaf/ssa-810379.json)).+}

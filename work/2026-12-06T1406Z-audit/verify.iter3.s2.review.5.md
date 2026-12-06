# review entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 8/8, updates 9/10, sections 8/10 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Java4Shell, CVE-2026-114938, OpenJDK 17.0.6 and later and Oracle Java SE on x86-64 CPUs with AVX-512 VBMI: a heap overflow in the Base64 decoder that Calif chains into pre-authentication code execution in Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate; fixed in 17.0.21.1, 21.0.13.1, 25.0.5.1 and 27.0.1.1, GreyNoise reports exploitation attempts, none confirmed successful against its sensors (CVSS 3.1 8.1)"
    5  headline: "Java4Shell: OpenJDK Base64 heap overflow chained to pre-auth RCE in Jira and Keycloak; update Java, attempts seen"
    6  summary: >
    7    Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 fix CVE-2026-114938, an out-of-bounds write in the AVX-512 Base64 decoder that Calif, one of its credited reporters, scores CVSS 4.0 9.2 and says it turned into pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate; Oracle scores it CVSS 3.1 8.1 with high attack complexity. Only x86-64 hosts with AVX-512 VBMI are affected, a trigger proof of concept is public, Calif withholds its product chains, a second researcher claims a working exploit with no release stated, GreyNoise reports exploitation attempts without a confirmed success against its sensors, and VulnCheck says a working exploit is available to its customers. NCSC.ch and BACS warn operators to update internet-reachable Java applications and identity services first, and Cisco's advisory, at version 1.6, lists Catalyst Center, IOS XE and ISE as not affected while Siemens still lists Siveillance Control, Siveillance Control Pro and Desigo CC Advanced Reporting with no fix. Atlassian's Critical Security Advisory of 2026-12-01 lists the affected and fixed Data Center versions of Bamboo, Bitbucket, Confluence, Jira and Jira Service Management and says to remove instances from the internet until they are patched or mitigated, if possible, Siemens now fixes Industrial Edge Management Pro and Virtual, and Elastic fixed Elasticsearch, Logstash and Elastic Cloud Enterprise builds.
    8  discovered_at: "2026-11-18T05:03:30Z"
    9  updated_at: "2026-12-06T14:52:20Z"
   10  event_date: "2026-11-17"
   11  run_id: 2026-11-18T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]
   15  regions: [global, switzerland]
   16  sectors: [technology]
   17  entities: ["product:openjdk", "product:oracle-java-se", "product:oracle-graalvm-for-jdk", "product:cisco-secure-network-analytics", "product:cisco-secure-workload", "product:elastic-elasticsearch", "product:elastic-logstash", "product:siemens-siveillance-control", "product:siemens-siveillance-control-pro", "product:siemens-industrial-edge-management-pro", "product:siemens-industrial-edge-management-virtual", "product:citrix-endpoint-management", "product:citrix-analytics", "product:hpe-networking-clearpass-policy-manager", "product:hpe-aruba-networking-sd-wan-orchestrator", "product:siemens-desigo-cc-advanced-reporting", "product:arista-cloudvision-cue", "product:arista-cloudvision-appliance", "product:arista-danz-monitoring-fabric"]
   18  techniques: [T1190, T1203]
   19  affected_products: ["OpenJDK", "Oracle Java SE", "Oracle GraalVM for JDK", "Cisco Secure Network Analytics", "Cisco Secure Workload", "Elastic Elasticsearch", "Elastic Logstash", "Siemens Siveillance Control", "Siemens Siveillance Control Pro", "Siemens Industrial Edge Management Pro", "Siemens Industrial Edge Management Virtual", "Citrix Endpoint Management", "Citrix Analytics", "HPE Networking ClearPass Policy Manager", "HPE Aruba Networking SD-WAN Orchestrator", "Siemens Desigo CC Advanced Reporting", "Arista CloudVision CUE", "Arista CloudVision Appliance", "Arista DANZ Monitoring Fabric"]
   20  cves:
   21    - id: CVE-2026-114938
   22      cvss: "8.1"
   23      epss: null
   24      type: memory-corruption
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available]
   28      affected: "OpenJDK 17.0.6 and later, 21, 25 and 27 up to 17.0.21.0.3, 21.0.13.0.3, 25.0.5.0.3 and 27.0.1.0.3 on x86-64 with AVX-512 VBMI; Oracle Java SE 8u511b33-perf"
   29      fixed: "Oracle builds 17.0.21.1, 21.0.13.1, 25.0.5.1, 27.0.1.1 and 8u513-perf; Cisco plans Secure Workload 4.1 for February 2027 and Secure Network Analytics patches in 7.6.1, 7.6.0 and 7.5.3 with the date to be determined, and lists further affected products in its advisory; Atlassian Data Center fixed releases Jira and Jira Service Management 10.3.28 and 11.3.14, Confluence 9.2.30 and 10.2.22, Bitbucket 9.4.28, 10.2.10 and 10.5.3, Bamboo 10.2.27, 12.1.14 and 13.0.2; Elasticsearch and Logstash 8.19.26, 9.4.10 and 9.5.7, Elastic Cloud Enterprise 3.8.7 and 4.2.2; Tanzu Foundation Core 3.1.19, 3.1.20 and 3.3.11, with no fixed 11.0 release; Splunk lists AppDynamics On-Premises Virtual Appliance 26.7.2 and Controller, Events Service and Enterprise Console 26.7.4 as fixed, with Splunk UBA and Observability Cloud in progress; Mitel Performance Analytics 3.6.0 to 3.6.4 affected with an update planned in 3.6.5; Siemens fixes Industrial Edge Management Pro in V1.15.21 and V2.3.3 and Virtual in V3.0.3 and has no fix yet for Siveillance Control, Siveillance Control Pro or Desigo CC Advanced Reporting V8 and V9; HPE has fixed builds for AirWave 8.3.0.8 and SD-WAN Orchestrator 9.7.2.41110 and 9.7.1.42066, a ClearPass 6.14.1-HF3 fix expected 2026-12-01, and no date for its other listed products"
   30  sources:
   31    - url: "https://www.oracle.com/security-alerts/cspunov2026.html"
   32      publisher: "Oracle Critical Security Patch Update"
   33      date: "2026-11-17"
   34      role: primary
   35    - url: "https://openjdk.org/groups/vulnerability/advisories/2026-11-17"
   36      publisher: "OpenJDK Vulnerability Group"
   37      date: "2026-11-17"
   38      role: primary
   39    - url: "https://calif.io/java4shell"
   40      publisher: "Calif"
   41      date: "2026-11-17"
   42      role: primary
   43    - url: "https://security-hub.ncsc.admin.ch/#/posts/13198"
   44      publisher: "NCSC.ch Cyber Security Hub"
   45      date: "2026-11-17"
   46      role: corroborating
   47    - url: "https://www.bacs.admin.ch/de/warnung-java-2-de"
   48      publisher: "BACS (NCSC.ch)"
   49      date: "2026-11-18"
   50      role: corroborating
   51    - url: "https://www.cisa.gov/news-events/alerts/2026/11/17/critical-java-vulnerability-requires-immediate-patching"
   52      publisher: "CISA"
   53      date: "2026-11-17"
   54      role: corroborating
   55    - url: "https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability"
   56      publisher: "Tenable"
   57      date: "2026-11-17"
   58      role: corroborating
   59    - url: "https://blog.talosintelligence.com/java4shell/"
   60      publisher: "Cisco Talos"
   61      date: "2026-11-18"
   62      role: corroborating
   63    - url: "https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/"
   64      publisher: "Upwind"
   65      date: "2026-11-17"
   66      role: corroborating
   67    - url: "https://equixly.com/blog/2026/11/17/cve-2026-114938-pre-auth-heap-overflow-in-java-17-21-and-25/"
   68      publisher: "Equixly"
   69      date: "2026-11-17"
   70      role: corroborating
   71    - url: "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z"
   72      publisher: "Cisco PSIRT"
   73      date: "2026-11-18"
   74      role: corroborating
   75    - url: "https://cert-portal.siemens.com/productcert/html/ssa-810379.html"
   76      publisher: "Siemens ProductCERT (SSA-810379)"
   77      date: "2026-11-19"
   78      role: corroborating
   79    - url: "https://cert-portal.siemens.com/productcert/html/ssa-272816.html"
   80      publisher: "Siemens ProductCERT (SSA-272816)"
   81      date: "2026-11-18"
   82      role: corroborating
   83    - url: "https://fortiguard.fortinet.com/psirt/FG-IR-26-278"
   84      publisher: "Fortinet PSIRT"
   85      date: "2026-11-18"
   86      role: corroborating
   87    - url: "https://discuss.elastic.co/t/java4shell-remote-code-execution-rce-vulnerability-cve-2026-114938/391703"
   88      publisher: "Elastic"
   89      date: "2026-11-19"
   90      role: corroborating
   91    - url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639"
   92      publisher: "Broadcom (Tanzu advisory TNZ-2026-1107)"
   93      date: "2026-11-19"
   94      role: corroborating
   95    - url: "https://security.paloaltonetworks.com/CVE-2026-114938"
   96      publisher: "Palo Alto Networks PSIRT"
   97      date: "2026-11-20"
   98      role: corroborating
   99    - url: "https://ubuntu.com/security/CVE-2026-114938"
  100      publisher: "Ubuntu security"
  101      date: "2026-11-18"
  102      role: corroborating
  103    - url: "https://security-tracker.debian.org/tracker/CVE-2026-114938"
  104      publisher: "Debian security tracker"
  105      date: "2026-11-22"
  106      role: corroborating
  107    - url: "https://lists.debian.org/debian-security-announce/2026/msg00561.html"
  108      publisher: "Debian security announcement (DSA-6639-1)"
  109      date: "2026-11-19"
  110      role: corroborating
  111    - url: "https://lists.debian.org/debian-lts-announce/2026/11/msg00042.html"
  112      publisher: "Debian LTS announcement (DLA-4917-1)"
  113      date: "2026-11-19"
  114      role: corroborating
  115    - url: "https://support.citrix.com/external/article/CTX697367/citrix-security-advisory-for-cve20261149.html"
  116      publisher: "Citrix (CTX697367)"
  117      date: "2026-11-19"
  118      role: corroborating
  119    - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0014"
  120      publisher: "Mitel (MISA-2026-0014)"
  121      date: "2026-11-19"
  122      role: corroborating
  123    - url: "https://www.keycloak.org/2026/11/java4shell-vulnerability-cve-2026-114938"
  124      publisher: "Keycloak"
  125      date: "2026-11-18"
  126      role: corroborating
  127    - url: "https://community.atlassian.com/forums/discussion/3317765/data-center-mitigations-for-cve-2026-114938"
  128      publisher: "Atlassian"
  129      date: "2026-11-18"
  130      role: corroborating
  131    - url: "https://advisory.splunk.com/advisories/SVD-2026-1102"
  132      publisher: "Splunk (SVD-2026-1102)"
  133      date: "2026-11-18"
  134      role: corroborating
  135    - url: "https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt"
  136      publisher: "HPE Networking (HPESBNW05193)"
  137      date: "2026-11-25"
  138      role: corroborating
  139    - url: "https://confluence.atlassian.com/security/cve-2026-114938-memory-corruption-in-openjdk-leading-to-possible-remote-code-execution-in-multiple-products-1899528215.html"
  140      publisher: "Atlassian Critical Security Advisory"
  141      date: "2026-12-01"
  142      role: corroborating
  143    - url: "https://www.arista.com/en/support/advisories-notices/security-advisory/25219-security-advisory-0228"
  144      publisher: "Arista (Security Advisory 0228)"
  145      date: "2026-11-19"
  146      role: corroborating
  147  closed_sources: []
  148  evidence:
        … 8 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 149-173
  174  verification: multi-source
  175  sourcing_note: >
  176    Oracle's CVE record scores CVSS 3.1 8.1 with high attack complexity and Calif scores CVSS 4.0 9.2; the Oracle score is the one recorded. The pre-authentication code-execution chains in six products are Calif's own demonstrations: no vendor statement and no released independent reproduction of them was found (Tenable relays a second researcher's claim of a working exploit with no release stated), and Upwind reproduced only the heap overflow. The NCSC.ch hub and Talos say no malicious exploitation is established, while Tenable relays GreyNoise's exploitation attempts (none confirmed successful against its sensors) and VulnCheck's customer exploit.
  177  confidence: medium
  178  references: []
  179  deep_dive: false
  180  deep_dive_category: null
  181  org_triage: null
  182  classification:
  183    reliability: A
  184    credibility: 2
  185  watchlist_hit: false
  186  actions:
  187    - "On every x86-64 host with an AVX-512 VBMI processor that runs Java 17, 21, 25 or 27, update the JDK to 17.0.21.1, 21.0.13.1, 25.0.5.1 or 27.0.1.1 (or 8u513-perf) and restart the Java processes and containers, starting with the internet-reachable applications and the identity, build and artifact servers Calif names (Keycloak, Jira, Confluence, Artifactory, Jenkins, PingFederate), and install the vendor's fixed release where the product bundles its own Java (Atlassian Data Center, Elastic), because Calif chains the flaw into pre-authentication code execution in those servers and GreyNoise reports exploitation attempts."
  188  updates:
  189  … 2026-11-19T05:03:07Z update: GreyNoise reports exploitation attempts against CVE-2026-114938 as of 2026-11-18, none confirmed successful against its sensors, and VulnCheck says a working RCE exploit is available to its customers; Cisco lists 13 products as affected with fixed releases still to be determined, Fortinet is still investigating, BACS's warning adds internal systems and supplier clarification, and Tenable says Red Hat and Ubuntu had released no fix and Debian only an unstable-branch fix as of 2026-11-18, with Keycloak recommending a JVM option as the interim mitigation.
  200  … 2026-11-20T05:12:29Z update: Elastic confirms Elasticsearch 7.17.3 and later is affected, with remote code execution needing an authenticated read-level user and unauthenticated actors limited to denial of service, and announces fixes without dates; Broadcom lists released Tanzu fixes and Palo Alto Networks lists fixed builds, none reporting exploitation.
  209  … 2026-11-21T04:38:58Z update: Siemens lists Siveillance Control, Siveillance Control Pro and Industrial Edge Management Pro and Virtual as affected with no fix, and Cisco's advisory version 1.3 moves Catalyst Center to not affected and shows IOS XE, ISE and UCS Central as not affected, so the earlier Cisco listing of Catalyst Center as affected no longer holds.
  218  … 2026-11-22T04:45:27Z improvement: Ubuntu and Debian list fixed OpenJDK packages and Red Hat has released fixed packages for Red Hat Enterprise Linux; Citrix lists Linux VDA, Analytics, XenMobile Server, App Layering and UniconOS Scout as impacted with no fixed build, and Mitel is still investigating MiCollab, MiVoice Business and most of its other products.
  227  … 2026-11-22T14:51:49Z update: Keycloak shipped 26.8 container images on OpenJDK 21.0.13.1, which carries the fix, and Atlassian will release out-of-cycle Data Center patches once Temurin builds exist, with an interim JVM mitigation; Oracle credits two reporters, Albert Yang and Calif's Quang Luong.
  235  … 2026-11-26T05:07:30Z update: HPE Networking's bulletin HPESBNW05193 lists Central On-Premises, New Central On-Premises, NetEdit, Analytics and Location Engine, AirWave, ClearPass 6.14.x and SD-WAN Orchestrator 9.7.x as affected, with fixes for AirWave and Orchestrator, a ClearPass fix expected on 2026-12-01, a hypervisor-level workaround and a flag check; Cisco's advisory is at version 1.4.
  244  … 2026-11-29T14:44:34Z update: Atlassian's update of 2026-11-25 lists fixed Data Center versions of Jira, Jira Service Management, Confluence, Bitbucket and Bamboo and announces a critical advisory for 2026-12-01; Elastic fixed Elasticsearch, Logstash and Elastic Cloud Enterprise; Broadcom corrected its Tanzu Foundation Core fixes and has no fixed 11.0; Splunk, Mitel and Siemens revised their product status and mitigations.
  253  … 2026-12-02T04:52:10Z update: Atlassian published its Critical Security Advisory on 2026-12-01 with affected and fixed Data Center versions of Bamboo, Bitbucket, Confluence, Jira and Jira Service Management and advice to remove instances from the internet until patched or mitigated; Siemens now lists fixes for Industrial Edge Management Pro and Virtual, Cisco's advisory reached version 1.5 and Splunk added fixed AppDynamics agents.
  263  … 2026-12-02T21:11:41Z update: Cisco's advisory reached version 1.6 (Final) with a statement that workarounds exist for a number of products and still gives no release number for several contact-centre products. Arista's Security Advisory 0228 now lists CloudVision CUE, CloudVision Appliance software, the DANZ Monitoring Fabric appliances and Multi Cloud Director as affected, with no fixed release yet, a vendor script procedure as mitigation for the appliances and no mitigation for CV-CUE.
  273    - at: "2026-12-06T14:52:20Z"
  274      run_id: 2026-12-06T1406Z-audit
  275      type: update
  276      summary: >
  277        Oracle's revised advisory (Rev 2, 2026-12-04) credits four reporters for CVE-2026-114938, not two,
  278        and Citrix now lists the Linux VDA of Citrix Virtual Apps and Desktops as not impacted, with the
  279        distribution's patched OpenJDK and a ctxjproxy restart as the fix. Keycloak's interim JVM option in
  280        the 2026-11-19 update is attributed to Tenable's update of 2026-11-18; the distribution status of
  281        2026-11-18, which Tenable's revised FAQ no longer carries, rests on the later update that records
  282        Red Hat's and Ubuntu's fixes.
  283      fields: [affected_products, body, entities, summary]
  284  migrated_from: null
  285  ---
  286  
  287  Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 list CVE-2026-114938 in the hotspot compiler component, which Oracle rates CVSS 3.1 8.1 with high attack complexity ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html); [OpenJDK, 2026-11-17](https://openjdk.org/groups/vulnerability/advisories/2026-11-17)). Calif, one of the reporters Oracle credits ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)), says HotSpot's x86-64 Base64 intrinsic, which uses AVX-512 VBMI instructions, calculates a negative output length for a short padded input and that length becomes a full 64-byte write that sends 62 bytes past the end of the array; only the landing position of the write is controllable, a misplaced write can crash the JVM ([Calif, 2026-11-17](https://calif.io/java4shell)). It scores the flaw CVSS 4.0 9.2 and reports pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate, authenticated execution in several further server products, and a client-side path in which a Java program that opens a TLS connection to a malicious server is compromised ([Calif, 2026-11-17](https://calif.io/java4shell)). Tenable relays Immersive's claim of a working exploit with no release stated ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
  288  
  289  The flaw needs an x86-64 processor with AVX-512 VBMI and affects OpenJDK from 17.0.6 on, ARM64 hosts are not affected ([Calif, 2026-11-17](https://calif.io/java4shell)). CISA published an alert to patch immediately ([CISA, 2026-11-17](https://www.cisa.gov/news-events/alerts/2026/11/17/critical-java-vulnerability-requires-immediate-patching)), and the NCSC.ch Cyber Security Hub says the published research demonstrates exploitation without establishing malicious exploitation ([NCSC.ch, 2026-11-17](https://security-hub.ncsc.admin.ch/#/posts/13198)); Talos has seen no exploitation in the wild yet and expects probing ([Talos, 2026-11-18](https://blog.talosintelligence.com/java4shell/)), while Tenable relays GreyNoise's report of exploitation attempts as of 2026-11-18, none confirmed successful against its sensors, and VulnCheck's statement that a working RCE exploit is available to its customers ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
  290  
  291  **Exposure:** a Java 17, 21, 25 or 27 runtime, or the Java 8 performance build, at or below the affected builds ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)), fixed in Oracle's 17.0.21.1, 21.0.13.1, 25.0.5.1, 27.0.1.1 and 8u513-perf ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)); BACS says to check that the running applications actually use the corrected Java version ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)). The CPU must report the avx512f, avx512bw, avx512vbmi and bmi2 flags, which means Intel Ice Lake to Granite Rapids and AMD Zen 4 or newer ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). Pre-authentication reach depends on the application decoding attacker-controlled Base64 with the basic or URL decoder of java.util.Base64 before it authenticates the caller ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). Cisco's advisory (version 1.6) lists Secure Network Analytics and Secure Workload as affected and Catalyst Center, IOS XE and ISE as not ([Cisco, 2026-11-18](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z)); Fortinet lists none as confirmed affected and dozens as under investigation ([Fortinet, 2026-11-18](https://fortiguard.fortinet.com/psirt/FG-IR-26-278)); BACS adds internal systems and supplier-run Java software (translated from German) ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)).
  292  
  293  **Detection:** unexplained hs_err_pid crash logs on internet-facing Java applications, where the log may not name Base64 because the crash comes later ([Equixly, 2026-11-17](https://equixly.com/blog/2026/11/17/cve-2026-114938-pre-auth-heap-overflow-in-java-17-21-and-25/)); child processes of the server and administrative activity on identity, build and artifact platforms follow from Calif's chains. In request and application logs, Upwind suggests Base64-alphabet tokens of 32 or more characters that end in = with a length not a multiple of 4, starting with Authorization headers, and bursts of IllegalArgumentException from java.util.Base64$Decoder or of restarts ([Upwind, 2026-11-17](https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/)). An update does not remove a compromise that has already happened ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)).
  294  
  295  **Defender takeaway:** update and restart, internet-reachable and identity services first. Where an update waits, Calif gives two JVM options, -XX:-UseBASE64Intrinsics or -XX:UseAVX=2 on x86-64 hosts only, because OpenJDK on ARM does not recognize it and fails to start ([Calif, 2026-11-17](https://calif.io/java4shell)).
  296  
  297  ## Update — 2026-11-19T05:03:07Z
  298  
  299  Cisco's product impact: Secure Network Analytics, Secure Workload and further products are affected, and its PSIRT is aware of proof-of-concept code but not of malicious use ([Cisco, 2026-11-18](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z)). Fortinet says it is investigating the impact on its products and lists none as confirmed affected, with dozens under investigation ([Fortinet, 2026-11-18](https://fortiguard.fortinet.com/psirt/FG-IR-26-278)). Tenable relays GreyNoise's report of exploitation attempts as of 2026-11-18, none confirmed successful against its sensors, and VulnCheck's statement that a working RCE exploit is available to its customers ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)). BACS's warning of 2026-11-18 asks operators to prioritise internet-reachable applications and central sign-in services, to include internal systems, to clarify other Java software such as banking software with their suppliers and to have externally operated services confirm the fix, and says an update removes no compromise that has already happened (translated from German) ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)). Tenable's update of 2026-11-18 added that the Keycloak project recommended starting its server with -XX:-UseBASE64Intrinsics as an interim mitigation, its x86-64 container images tagged 26.8.2-1 and 26.8.2-2 carrying an affected Java build ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
  300  
  301  ## Update — 2026-11-20T05:12:29Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 272 words, lines 301-306
  307  ## Update — 2026-11-21T04:38:58Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 128 words, lines 307-310
  311  ## Improvement — 2026-11-22T04:45:27Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 219 words, lines 311-316
  317  ## Update — 2026-11-22T14:51:49Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 95 words, lines 317-320
  321  ## Update — 2026-11-26T05:07:30Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 312 words, lines 321-328
  329  ## Update — 2026-11-29T14:44:34Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 222 words, lines 329-332
  333  ## Update — 2026-12-02T04:52:10Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 395 words, lines 333-340
  341  ## Update — 2026-12-02T21:11:41Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 265 words, lines 341-346
  347  ## Update — 2026-12-06T14:52:20Z
  348  
  349  Oracle revised its November Critical Security Patch Update on 2026-12-04 (Rev 2) with an updated credit statement: it now credits four reporters for CVE-2026-114938, Albert Yang, Chainguard (hunter2), Hyunwoo Kim of bemymarketer and Calif's Quang Luong ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)). Citrix changed the Linux VDA of Citrix Virtual Apps and Desktops to not impacted on 2026-12-03: customers install the patched OpenJDK package from their Linux distribution and restart ctxjproxy, and no Linux VDA package update is needed ([Citrix, 2026-11-19](https://support.citrix.com/external/article/CTX697367/citrix-security-advisory-for-cve20261149.html)). Keycloak's interim JVM option quoted from Tenable in the 2026-11-19 update came from Tenable's update of 2026-11-18, not from its first version of 2026-11-17 ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -7 +7 @@ summary: >
  Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 fix CVE-2026-114938, an out-of-bounds write in the AVX-512 Base64 decoder that Calif, one of its[-two-] credited reporters, scores CVSS 4.0 9.2 and says it turned into pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate; Oracle scores it CVSS 3.1 8.1 with high attack complexity. Only x86-64 hosts with AVX-512 VBMI are affected, a trigger proof of concept is public, Calif withholds its product chains, a second researcher claims a working exploit with no release stated, GreyNoise reports exploitation attempts without a confirmed success against its sensors, and VulnCheck says a working exploit is available to its customers. NCSC.ch and BACS warn operators to update internet-reachable Java applications and identity services first, and Cisco's advisory, at version 1.6, lists Catalyst Center, IOS XE and ISE as not affected while Siemens still lists Siveillance Control, Siveillance Control Pro and Desigo CC Advanced Reporting with no fix. Atlassian's Critical Security Advisory of 2026-12-01 lists the affected and fixed Data Center versions of Bamboo, Bitbucket, Confluence, Jira and Jira Service Management and says to remove instances from the internet until they are patched or mitigated, if possible, Siemens now fixes Industrial Edge Management Pro and Virtual, and Elastic fixed Elasticsearch, Logstash and Elastic Cloud Enterprise builds.
@@ -9 +9 @@ discovered_at: "2026-11-18T05:03:30Z"
updated_at: [-"2026-12-02T21:11:41Z"-]{+"2026-12-06T14:52:20Z"+}
@@ -17 +17 @@ sectors: [technology]
entities: ["product:openjdk", "product:oracle-java-se", "product:oracle-graalvm-for-jdk", "product:cisco-secure-network-analytics", "product:cisco-secure-workload", "product:elastic-elasticsearch", "product:elastic-logstash", "product:siemens-siveillance-control", "product:siemens-siveillance-control-pro", "product:siemens-industrial-edge-management-pro", "product:siemens-industrial-edge-management-virtual",[-"product:citrix-virtual-apps-and-desktops",-] "product:citrix-endpoint-management", "product:citrix-analytics", "product:hpe-networking-clearpass-policy-manager", "product:hpe-aruba-networking-sd-wan-orchestrator", "product:siemens-desigo-cc-advanced-reporting", "product:arista-cloudvision-cue", "product:arista-cloudvision-appliance", "product:arista-danz-monitoring-fabric"]
@@ -19 +19 @@ techniques: [T1190, T1203]
affected_products: ["OpenJDK", "Oracle Java SE", "Oracle GraalVM for JDK", "Cisco Secure Network Analytics", "Cisco Secure Workload", "Elastic Elasticsearch", "Elastic Logstash", "Siemens Siveillance Control", "Siemens Siveillance Control Pro", "Siemens Industrial Edge Management Pro", "Siemens Industrial Edge Management Virtual", "Citrix[-Virtual Apps and Desktops", "Citrix-] Endpoint Management", "Citrix Analytics", "HPE Networking ClearPass Policy Manager", "HPE Aruba Networking SD-WAN Orchestrator", "Siemens Desigo CC Advanced Reporting", "Arista CloudVision CUE", "Arista CloudVision Appliance", "Arista DANZ Monitoring Fabric"]
@@ -272,0 +273,11 @@ updates:
  {+- at: "2026-12-06T14:52:20Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Oracle's revised advisory (Rev 2, 2026-12-04) credits four reporters for CVE-2026-114938, not two,+}
{+      and Citrix now lists the Linux VDA of Citrix Virtual Apps and Desktops as not impacted, with the+}
{+      distribution's patched OpenJDK and a ctxjproxy restart as the fix. Keycloak's interim JVM option in+}
{+      the 2026-11-19 update is attributed to Tenable's update of 2026-11-18; the distribution status of+}
{+      2026-11-18, which Tenable's revised FAQ no longer carries, rests on the later update that records+}
{+      Red Hat's and Ubuntu's fixes.+}
{+    fields: [affected_products, body, entities, summary]+}
@@ -276 +287 @@ migrated_from: null
Oracle's Critical Security Patch Update and the OpenJDK advisory of 2026-11-17 list CVE-2026-114938 in the hotspot compiler component, which Oracle rates CVSS 3.1 8.1 with high attack complexity ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html); [OpenJDK, 2026-11-17](https://openjdk.org/groups/vulnerability/advisories/2026-11-17)). Calif, one of the[-two-] reporters Oracle credits ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)), says HotSpot's x86-64 Base64 intrinsic, which uses AVX-512 VBMI instructions, calculates a negative output length for a short padded input and that length becomes a full 64-byte write that sends 62 bytes past the end of the array; only the landing position of the write is controllable, a misplaced write can crash the JVM ([Calif, 2026-11-17](https://calif.io/java4shell)). It scores the flaw CVSS 4.0 9.2 and reports pre-authentication code execution in the default configurations of Keycloak, Jira, Confluence, Artifactory, Jenkins and PingFederate, authenticated execution in several further server products, and a client-side path in which a Java program that opens a TLS connection to a malicious server is compromised ([Calif, 2026-11-17](https://calif.io/java4shell)). Tenable relays Immersive's claim of a working exploit with no release stated ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
@@ -288 +299 @@ The flaw needs an x86-64 processor with AVX-512 VBMI and affects OpenJDK from 17
Cisco's product impact: Secure Network Analytics, Secure Workload and further products are affected, and its PSIRT is aware of proof-of-concept code but not of malicious use ([Cisco, 2026-11-18](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z)). Fortinet says it is investigating the impact on its products and lists none as confirmed affected, with dozens under investigation ([Fortinet, 2026-11-18](https://fortiguard.fortinet.com/psirt/FG-IR-26-278)). Tenable relays GreyNoise's report of exploitation attempts as of 2026-11-18, none confirmed successful against its sensors, and VulnCheck's statement that a working RCE exploit is available to its customers ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)). BACS's warning of 2026-11-18 asks operators to prioritise internet-reachable applications and central sign-in services, to include internal systems, to clarify other Java software such as banking software with their suppliers and to have externally operated services confirm the fix, and says an update removes no compromise that has already happened (translated from German) ([BACS, 2026-11-18](https://www.bacs.admin.ch/de/warnung-java-2-de)). Tenable's [-first version added that as-]{+update+} of 2026-11-18 [-Red Hat and Ubuntu had released no fix and Debian had fixed only its unstable branch, so hosts on those distributions had no stable vendor build yet, and-]{+added+} that the Keycloak project recommended starting its server with -XX:-UseBASE64Intrinsics as an interim mitigation, its x86-64 container images tagged 26.8.2-1 and 26.8.2-2 carrying an affected Java build ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).
@@ -334,0 +346,4 @@ Arista's Security Advisory 0228, revised on 2026-12-02 (revision 1.1), lists Clo

{+## Update — 2026-12-06T14:52:20Z+}

{+Oracle revised its November Critical Security Patch Update on 2026-12-04 (Rev 2) with an updated credit statement: it now credits four reporters for CVE-2026-114938, Albert Yang, Chainguard (hunter2), Hyunwoo Kim of bemymarketer and Calif's Quang Luong ([Oracle, 2026-11-17](https://www.oracle.com/security-alerts/cspunov2026.html)). Citrix changed the Linux VDA of Citrix Virtual Apps and Desktops to not impacted on 2026-12-03: customers install the patched OpenJDK package from their Linux distribution and restart ctxjproxy, and no Linux VDA package update is needed ([Citrix, 2026-11-19](https://support.citrix.com/external/article/CTX697367/citrix-security-advisory-for-cve20261149.html)). Keycloak's interim JVM option quoted from Tenable in the 2026-11-19 update came from Tenable's update of 2026-11-18, not from its first version of 2026-11-17 ([Tenable, 2026-11-17](https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability)).+}

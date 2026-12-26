# review entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md against f55a481b5f06b4880e0759331a3fcb67f524048e for 2026-12-26T0355Z-intel: current state and every change whole; collapsed: sources 7/8, evidence 5/6, updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Oracle December 2026 Critical Security Patch Update: 27 CVEs at CVSS 9.0 or above are remotely exploitable without authentication"
    5  headline: "Oracle CSPU: 27 CVEs at CVSS 9.0+ need no login; XML DB flaw has a public exploit and is being scanned; Brotli on KEV"
    6  summary: >
    7    Oracle's Critical Security Patch Update of 2026-12-15 carries 305 patches. Counted from its risk matrices, 31 rows covering 27 CVEs score CVSS 3.1 9.0 or above and are remotely exploitable without authentication, among them Database XML DB, Internet Directory, Managed File Transfer and Forms at 9.8 and Communications Unified Assurance at 10.0. Oracle flags no row as exploited; two rows are the Brotli flaw CVE-2026-111497, which CISA lists as exploited. A public exploit exists for the Database XML DB flaw CVE-2026-127507 (Oracle24Shell); Datadog saw no exploitation as of 2026-12-17, but Lupovis logged scans using it.
    8  discovered_at: "2026-12-16T04:36:30Z"
    9  updated_at: "2026-12-19T04:54:54Z"
   10  event_date: "2026-12-15"
   11  run_id: 2026-12-16T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, pre-auth, rce, patch-available, poc-public, actively-exploited, cisa-kev]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:oracle-database-server", "product:oracle-internet-directory", "product:oracle-managed-file-transfer", "product:oracle-forms", "product:oracle-siebel-crm", "product:oracle-communications-unified-assurance", "product:oracle-jd-edwards-enterpriseone-tools", "product:oracle-communications-performance-intelligence-center"]
   18  techniques: [T1190]
   19  affected_products: ["Oracle Database Server", "Oracle Internet Directory", "Oracle Managed File Transfer", "Oracle Forms", "Oracle Siebel CRM", "Oracle Communications Unified Assurance", "Oracle JD Edwards EnterpriseOne Tools", "Oracle Communications Performance Intelligence Center"]
   20  cves:
   21    - id: CVE-2026-127507
   22      cvss: "9.8"
   23      epss: null
   24      type: null
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available]
   28      affected: "Oracle Database Server 19.3 to 19.32, 21.3 to 21.24, 23.4.0 to 23.26.3, XML Database component, reachable over HTTPS"
   29      fixed: "December 2026 Critical Security Patch Update"
   30    - id: CVE-2026-127448
   31      cvss: "9.8"
   32      epss: null
   33      type: null
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "Oracle Internet Directory 12.2.1.4.0, 14.1.2.1.0, OID LDAP Server component, reachable over LDAP"
   38      fixed: "December 2026 Critical Security Patch Update"
   39    - id: CVE-2026-127451
   40      cvss: "9.8"
   41      epss: null
   42      type: null
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "Oracle Internet Directory 12.2.1.4.0, 14.1.2.1.0, OID LDAP Server component, reachable over LDAP"
   47      fixed: "December 2026 Critical Security Patch Update"
   48    - id: CVE-2026-127454
   49      cvss: "9.8"
   50      epss: null
   51      type: null
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "Oracle Internet Directory 12.2.1.4.0, 14.1.2.1.0, OID LDAP Server component, reachable over LDAP"
   56      fixed: "December 2026 Critical Security Patch Update"
   57    - id: CVE-2026-127463
   58      cvss: "9.8"
   59      epss: null
   60      type: null
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [patch-available]
   64      affected: "Oracle Internet Directory 12.2.1.4.0, 14.1.2.1.0, OID LDAP Server component, reachable over LDAP"
   65      fixed: "December 2026 Critical Security Patch Update"
   66    - id: CVE-2026-127438
   67      cvss: "9.8"
   68      epss: null
   69      type: null
   70      vector: zero-click
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "Oracle Managed File Transfer 12.2.1.4.0, 14.1.2.0.0, MFT Runtime Server component, reachable over SOAP"
   74      fixed: "December 2026 Critical Security Patch Update"
   75    - id: CVE-2026-127468
   76      cvss: "9.8"
   77      epss: null
   78      type: null
   79      vector: zero-click
   80      auth: pre-auth
   81      status: [patch-available]
   82      affected: "Oracle Forms 12.2.1.19.0, 14.1.2.0.0, Forms Services component, reachable over HTTP"
   83      fixed: "December 2026 Critical Security Patch Update"
   84    - id: CVE-2026-65905
   85      cvss: "9.8"
   86      epss: null
   87      type: null
   88      vector: zero-click
   89      auth: pre-auth
   90      status: [patch-available]
   91      affected: "Oracle Siebel CRM 17.0 to 26.10, Application Interface (Apache Tomcat) component, reachable over HTTP"
   92      fixed: "December 2026 Critical Security Patch Update"
   93    - id: CVE-2026-47890
   94      cvss: "9.8"
   95      epss: null
   96      type: null
   97      vector: zero-click
   98      auth: pre-auth
   99      status: [patch-available]
  100      affected: "Oracle Siebel CRM 17.0 to 26.10, Siebel Approval Manager (Spring Framework) component, reachable over HTTP"
  101      fixed: "December 2026 Critical Security Patch Update"
  102    - id: CVE-2026-78662
  103      cvss: "10.0"
  104      epss: null
  105      type: null
  106      vector: zero-click
  107      auth: pre-auth
  108      status: [patch-available]
  109      affected: "Oracle Communications Unified Assurance 6.1.1, 7.0.0, Core (Golang Crypto) component, reachable over SSH"
  110      fixed: "December 2026 Critical Security Patch Update"
  111    - id: CVE-2026-111497
  112      cvss: "9.8"
  113      epss: null
  114      type: null
  115      vector: zero-click
  116      auth: pre-auth
  117      status: [exploited, cisa-kev, patch-available]
  118      affected: "JD Edwards EnterpriseOne Tools 9.2.0.0 to 9.2.26.6 (One-Click Provisioning) and Communications Performance Intelligence Center 10.4.0.4.1 to 10.4.0.4.4, 10.5.0.3.0 (Security), both reachable over HTTP"
  119      fixed: "December 2026 Critical Security Patch Update"
  120    - id: CVE-2026-127506
  121      cvss: "9.9"
  122      epss: null
  123      type: null
  124      vector: zero-click
  125      auth: post-auth
  126      status: [patch-available]
  127      affected: "Oracle Database Server 19.3 to 19.33, 21.3 to 21.24, 23.4.0 to 23.26.4, Oracle Text component, reachable over Oracle Net with Create Session"
  128      fixed: "December 2026 Critical Security Patch Update"
  129  sources:
        … 7 sources record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 130-157
  158    - url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0570"
  159      publisher: "NCSC-NL (NCSC-2026-0570)"
  160      date: "2026-12-16"
  161      role: corroborating
  162  closed_sources: []
  163  evidence:
  164    - quote: "A critical vulnerability in Oracle Text component of Oracle Database Server (versions 19.3-19.33, 21.3-21.24, and 23.4.0-23.26.4) allows low-privileged attackers with Create Session privilege and network access to fully compromise the component, rated CVSS 3.1 9.9."
  165      publisher: "NCSC-NL (NCSC-2026-0570)"
  166      source_url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0570"
        … 5 evidence record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 167-181
  182  verification: single-source
  183  sourcing_note: "Oracle is the disclosing vendor and its risk matrices carry every row, from which the counts of 31 rows and 27 CVEs are tallied, and its page states no exploitation beyond a generic note; the only exploitation claimed is CISA's listing of the Brotli flaw CVE-2026-111497. The Database XML DB mechanism comes from its discoverer Xint, whom Censys relays, and Censys notes no reported exploitation of that flaw as of 2026-12-16; Datadog independently reproduced the command execution, saw none as of 2026-12-17 and relays Lupovis for the scanning."
  184  confidence: high
  185  references: ["2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo", "2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi", "2026-10-26/cve-2026-111497-microsoft-net-oob-update-brotli-sockets-fix", "2026-11-18/oracle-november-2026-cspu-56-unauthenticated-critical-rows"]
  186  deep_dive: false
  187  deep_dive_category: null
  188  org_triage: null
  189  classification:
  190    reliability: A
  191    credibility: 2
  192  watchlist_hit: false
  193  actions:
  194    - "Apply the December 2026 Critical Security Patch Update to every Oracle Database on 19.3 to 19.32, 21.3 to 21.24 or 23.4.0 to 23.26.3 (19.33 and 23.26.4 are fixed for CVE-2026-127507 only and still need the update, as does 21.x), and until then allow only trusted clients to reach the database host on any port, because the listener can hand connections to XDB on other ports, and remove the unused XDB entry from the `DISPATCHERS` parameter, because a public exploit exists for CVE-2026-127507 and scanning with it has started."
  195  updates:
  196  … 2026-12-17T04:37:47Z update: Xint, the discoverer of the Database XML DB flaw CVE-2026-127507, published its write-up as Oracle24Shell on 2026-12-16; Censys notes a third-party exploit on GitHub and no reported exploitation as of that date.
  204  … 2026-12-19T04:54:54Z update: Datadog Security Research independently reproduced pre-login command execution as the `oracle` operating-system user through the Database XML DB flaw CVE-2026-127507 and saw no exploitation as of 2026-12-17, but Lupovis reports scanning with the public exploit has started.
  212    - at: "2026-12-26T04:32:06Z"
  213      run_id: 2026-12-26T0355Z-intel
  214      type: improvement
  215      internal: true
  216      summary: >
  217        Added the CVE record for CVE-2026-127506 (Oracle Text, CVSS 9.9, needs Create Session), which the
  218        analysis already named, with the NCSC-NL advisory that describes it.
  219      fields: [cves, sources, evidence]
  220  migrated_from: null
  221  ---
  222  
  223  Oracle's Critical Security Patch Update of 2026-12-15 carries 305 new patches ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); Tenable counts 281 unique CVEs in them ([Tenable, 2026-12-15](https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves)). Its risk matrices mark 31 rows, covering 27 CVEs, as remotely exploitable without authentication at CVSS 3.1 9.0 or above ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Seven of them, at 9.8, sit in four network-reachable Oracle middleware and database components: Database XML DB over HTTPS (CVE-2026-127507; 19.3 to 19.32, 21.3 to 21.24, 23.4.0 to 23.26.3), the Internet Directory LDAP server (CVE-2026-127448, CVE-2026-127451, CVE-2026-127454, CVE-2026-127463), the Managed File Transfer runtime server over SOAP (CVE-2026-127438) and Forms Services over HTTP (CVE-2026-127468) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Siebel CRM 17.0 to 26.10 has two more over HTTP (CVE-2026-65905 in the Application Interface, CVE-2026-47890 in Siebel Approval Manager), and Communications Unified Assurance 6.1.1 and 7.0.0 has one at 10.0 with changed scope in its bundled Golang crypto component over SSH (CVE-2026-78662) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Brotli flaw CVE-2026-111497 is fixed in JD Edwards EnterpriseOne Tools and Communications Performance Intelligence Center rows at 9.8 ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); CISA has listed it as exploited since 2026-10-27 ([CISA, 2026-10-27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The other 19 rows sit at 9.1 to 9.8 and are mostly third-party components bundled in Oracle products: a Linux kernel TCP/IP flaw (CVE-2026-98432) in Session Border Controller, EAGLE Application Processor, Operations Monitor and Performance Intelligence Center, nine more Communications Unified Assurance rows, and rows in Utilities Framework, Business Intelligence Enterprise Edition, Management Cloud Engine, ASAP and Network Analytics Data Director, where the ASAP and Network Analytics Data Director rows are labelled only Security and the Business Intelligence Enterprise Edition row BI Platform Security ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).
  224  
  225  Oracle's page carries only its standing note that it periodically receives reports of attempts to exploit vulnerabilities it has already patched, and flags no December row as exploited ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Further rows at 9.0 to 9.9 are not remotely exploitable without authentication ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Oracle Database XML DB row credits Xint working with Trend Micro's Zero Day Initiative ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).
  226  
  227  **Exposure:** Database XML DB listeners, Internet Directory LDAP, Managed File Transfer SOAP, Forms Services and Siebel HTTP endpoints, and Unified Assurance SSH, on the listed versions, that an untrusted network can reach; the Brotli rows matter wherever JD Edwards Tools or Performance Intelligence Center is deployed.
  228  
  229  **Detection:** LDAP, SOAP and HTTPS access logs on Internet Directory, Managed File Transfer and the Database XML DB HTTP listener for unauthenticated requests from outside the administration network; for Database XML DB also compare Oracle Net listener connections with host process records for unexpected commands run by the `oracle` account, since database login records cannot rule out compromise by a flaw that runs before authentication ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)); listener logs showing `PRESENTATION=HTTP` or an `XDB` service name from unexpected sources, ORA-07445 core dumps in `qmh_error()` and `found dead shared server` lines indicate attempts ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).
  230  
  231  **Defender takeaway:** patch JD Edwards Tools and Performance Intelligence Center first because CISA lists their Brotli flaw as exploited, then the pre-authentication rows on internet-reachable Database, Internet Directory, Managed File Transfer, Forms and Siebel instances, and take those listeners off untrusted networks; Oracle names no per-flaw workaround; where patching waits, Datadog advises allowing only trusted clients to reach the database host on any port, since the listener can hand connections to XDB on other ports, and, if nothing uses XDB, removing its entry from `DISPATCHERS` ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).
  232  
  233  ## Update — 2026-12-17T04:37:47Z   … unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, 190 words, lines 233-238
  239  ## Update — 2026-12-19T04:54:54Z
  240  
  241  Datadog Security Research independently confirmed that CVE-2026-127507 runs commands as the `oracle` operating-system user, before any database login, on a default Oracle Database Free 23.26.3.0.0 installation, and traces it to a 16-bit integer underflow in `qmhParseAuth`, the XDB function that parses HTTP Authorization headers: a malformed header makes the parser compute a username length of -1, which wraps to 65,535 and produces an out-of-bounds write ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). It lists 19c 19.3 to 19.32, 21c 21.3 to 21.24 and 23ai 23.4.0 to 23.26.3 as affected, fixed in 19.33, the December 2026 update and 23.26.4, and calls pre-19c releases unassessed by Oracle ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).
  242  
  243  As of 2026-12-17 Datadog has not observed exploitation and none has been publicly reported, but scanning has started: Lupovis logged probes using the public exploit about ten hours after it was posted on GitHub, including from infrastructure tied to the NemesIIS campaign, and none went past the vulnerability check ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). Datadog notes ordinary SQL*Net clients never ask for the HTTP presentation, so connect data with `PRESENTATION=HTTP` or a service name ending in `XDB` from unexpected sources is the first sign, and each exploit attempt, successful or not, crashes a worker process with an ORA-07445 core dump in `qmh_error()` followed by a `found dead shared server` line ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). On 2026-12-16 Censys counted about 38,800 hosts with an internet-reachable Oracle Net listener, about 5,800 of them reporting 19c or 21c; that measures listener exposure, and the number of vulnerable systems is unknown ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f55a481b5f06b4880e0759331a3fcb67f524048e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -119,0 +120,9 @@ cves:
  {+- id: CVE-2026-127506+}
{+    cvss: "9.9"+}
{+    epss: null+}
{+    type: null+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [patch-available]+}
{+    affected: "Oracle Database Server 19.3 to 19.33, 21.3 to 21.24, 23.4.0 to 23.26.4, Oracle Text component, reachable over Oracle Net with Create Session"+}
{+    fixed: "December 2026 Critical Security Patch Update"+}
@@ -148,0 +158,4 @@ sources:
  {+- url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0570"+}
{+    publisher: "NCSC-NL (NCSC-2026-0570)"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -150,0 +164,3 @@ evidence:
  {+- quote: "A critical vulnerability in Oracle Text component of Oracle Database Server (versions 19.3-19.33, 21.3-21.24, and 23.4.0-23.26.4) allows low-privileged attackers with Create Session privilege and network access to fully compromise the component, rated CVSS 3.1 9.9."+}
{+    publisher: "NCSC-NL (NCSC-2026-0570)"+}
{+    source_url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0570"+}
@@ -195,0 +212,8 @@ updates:
  {+- at: "2026-12-26T04:32:06Z"+}
{+    run_id: 2026-12-26T0355Z-intel+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Added the CVE record for CVE-2026-127506 (Oracle Text, CVSS 9.9, needs Create Session), which the+}
{+      analysis already named, with the NCSC-NL advisory that describes it.+}
{+    fields: [cves, sources, evidence]+}

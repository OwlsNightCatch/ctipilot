# review entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md against 79e1a7e5c7b683551466e0f3895a0b61c0917cce for 2026-12-19T0355Z-intel: current state and every change whole; collapsed: sources 6/7, evidence 4/5, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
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
  120  sources:
        … 6 sources record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 121-144
  145    - url: "https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/"
  146      publisher: "Datadog Security Labs"
  147      date: "2026-12-18"
  148      role: corroborating
  149  closed_sources: []
  150  evidence:
        … 4 evidence record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 151-162
  163    - quote: "As of December 17, 2026, Datadog Security Research has not observed exploitation in the wild, and none has been publicly reported. However, scanning has started."
  164      publisher: "Datadog Security Labs"
  165      source_url: "https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/"
  166  verification: single-source
  167  sourcing_note: "Oracle is the disclosing vendor and its risk matrices carry every row, from which the counts of 31 rows and 27 CVEs are tallied, and its page states no exploitation beyond a generic note; the only exploitation claimed is CISA's listing of the Brotli flaw CVE-2026-111497. The Database XML DB mechanism comes from its discoverer Xint, whom Censys relays, and Censys notes no reported exploitation of that flaw as of 2026-12-16; Datadog independently reproduced the command execution, saw none as of 2026-12-17 and relays Lupovis for the scanning."
  168  confidence: high
  169  references: ["2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo", "2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi", "2026-10-26/cve-2026-111497-microsoft-net-oob-update-brotli-sockets-fix", "2026-11-18/oracle-november-2026-cspu-56-unauthenticated-critical-rows"]
  170  deep_dive: false
  171  deep_dive_category: null
  172  org_triage: null
  173  classification:
  174    reliability: A
  175    credibility: 2
  176  watchlist_hit: false
  177  actions:
  178    - "Apply the December 2026 Critical Security Patch Update to every Oracle Database on 19.3 to 19.32, 21.3 to 21.24 or 23.4.0 to 23.26.3 (19.33 and 23.26.4 are fixed for CVE-2026-127507 only and still need the update, as does 21.x), and until then allow only trusted clients to reach the database host on any port, because the listener can hand connections to XDB on other ports, and remove the unused XDB entry from the `DISPATCHERS` parameter, because a public exploit exists for CVE-2026-127507 and scanning with it has started."
  179  updates:
  180  … 2026-12-17T04:37:47Z update: Xint, the discoverer of the Database XML DB flaw CVE-2026-127507, published its write-up as Oracle24Shell on 2026-12-16; Censys notes a third-party exploit on GitHub and no reported exploitation as of that date.
  188    - at: "2026-12-19T04:54:54Z"
  189      run_id: 2026-12-19T0355Z-intel
  190      type: update
  191      summary: >
  192        Datadog Security Research independently reproduced pre-login command execution as the `oracle`
  193        operating-system user through the Database XML DB flaw CVE-2026-127507 and saw no exploitation as of
  194        2026-12-17, but Lupovis reports scanning with the public exploit has started.
  195      fields: [actions, body, evidence, headline, sources, sourcing_note, summary]
  196  migrated_from: null
  197  ---
  198  
  199  Oracle's Critical Security Patch Update of 2026-12-15 carries 305 new patches ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); Tenable counts 281 unique CVEs in them ([Tenable, 2026-12-15](https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves)). Its risk matrices mark 31 rows, covering 27 CVEs, as remotely exploitable without authentication at CVSS 3.1 9.0 or above ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Seven of them, at 9.8, sit in four network-reachable Oracle middleware and database components: Database XML DB over HTTPS (CVE-2026-127507; 19.3 to 19.32, 21.3 to 21.24, 23.4.0 to 23.26.3), the Internet Directory LDAP server (CVE-2026-127448, CVE-2026-127451, CVE-2026-127454, CVE-2026-127463), the Managed File Transfer runtime server over SOAP (CVE-2026-127438) and Forms Services over HTTP (CVE-2026-127468) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Siebel CRM 17.0 to 26.10 has two more over HTTP (CVE-2026-65905 in the Application Interface, CVE-2026-47890 in Siebel Approval Manager), and Communications Unified Assurance 6.1.1 and 7.0.0 has one at 10.0 with changed scope in its bundled Golang crypto component over SSH (CVE-2026-78662) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Brotli flaw CVE-2026-111497 is fixed in JD Edwards EnterpriseOne Tools and Communications Performance Intelligence Center rows at 9.8 ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); CISA has listed it as exploited since 2026-10-27 ([CISA, 2026-10-27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The other 19 rows sit at 9.1 to 9.8 and are mostly third-party components bundled in Oracle products: a Linux kernel TCP/IP flaw (CVE-2026-98432) in Session Border Controller, EAGLE Application Processor, Operations Monitor and Performance Intelligence Center, nine more Communications Unified Assurance rows, and rows in Utilities Framework, Business Intelligence Enterprise Edition, Management Cloud Engine, ASAP and Network Analytics Data Director, where the ASAP and Network Analytics Data Director rows are labelled only Security and the Business Intelligence Enterprise Edition row BI Platform Security ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).
  200  
  201  Oracle's page carries only its standing note that it periodically receives reports of attempts to exploit vulnerabilities it has already patched, and flags no December row as exploited ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Further rows at 9.0 to 9.9 are not remotely exploitable without authentication ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Oracle Database XML DB row credits Xint working with Trend Micro's Zero Day Initiative ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).
  202  
  203  **Exposure:** Database XML DB listeners, Internet Directory LDAP, Managed File Transfer SOAP, Forms Services and Siebel HTTP endpoints, and Unified Assurance SSH, on the listed versions, that an untrusted network can reach; the Brotli rows matter wherever JD Edwards Tools or Performance Intelligence Center is deployed.
  204  
  205  **Detection:** LDAP, SOAP and HTTPS access logs on Internet Directory, Managed File Transfer and the Database XML DB HTTP listener for unauthenticated requests from outside the administration network; for Database XML DB also compare Oracle Net listener connections with host process records for unexpected commands run by the `oracle` account, since database login records cannot rule out compromise by a flaw that runs before authentication ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)); listener logs showing `PRESENTATION=HTTP` or an `XDB` service name from unexpected sources, ORA-07445 core dumps in `qmh_error()` and `found dead shared server` lines indicate attempts ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).
  206  
  207  **Defender takeaway:** patch JD Edwards Tools and Performance Intelligence Center first because CISA lists their Brotli flaw as exploited, then the pre-authentication rows on internet-reachable Database, Internet Directory, Managed File Transfer, Forms and Siebel instances, and take those listeners off untrusted networks; Oracle names no per-flaw workaround; where patching waits, Datadog advises allowing only trusted clients to reach the database host on any port, since the listener can hand connections to XDB on other ports, and, if nothing uses XDB, removing its entry from `DISPATCHERS` ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).
  208  
  209  ## Update — 2026-12-17T04:37:47Z   … unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, 204 words, lines 209-214
  215  ## Update — 2026-12-19T04:54:54Z
  216  
  217  Datadog Security Research independently confirmed that CVE-2026-127507 runs commands as the `oracle` operating-system user, before any database login, on a default Oracle Database Free 23.26.3.0.0 installation, and traces it to a 16-bit integer underflow in `qmhParseAuth`, the XDB function that parses HTTP Authorization headers: a malformed header makes the parser compute a username length of -1, which wraps to 65,535 and produces an out-of-bounds write ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). It lists 19c 19.3 to 19.32, 21c 21.3 to 21.24 and 23ai 23.4.0 to 23.26.3 as affected, fixed in 19.33, the December 2026 update and 23.26.4, and calls pre-19c releases unassessed by Oracle ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).
  218  
  219  As of 2026-12-17 Datadog has not observed exploitation and none has been publicly reported, but scanning has started: Lupovis logged probes using the public exploit about ten hours after it was posted on GitHub, including from infrastructure tied to the NemesIIS campaign, and none went past the vulnerability check ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). Datadog notes ordinary SQL*Net clients never ask for the HTTP presentation, so connect data with `PRESENTATION=HTTP` or a service name ending in `XDB` from unexpected sources is the first sign, and each exploit attempt, successful or not, crashes a worker process with an ORA-07445 core dump in `qmh_error()` followed by a `found dead shared server` line ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). On 2026-12-16 Censys counted about 38,800 hosts with an internet-reachable Oracle Net listener, about 5,800 of them reporting 19c or 21c; that measures listener exposure, and the number of vulnerable systems is unknown ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 79e1a7e5c7b683551466e0f3895a0b61c0917cce: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Oracle December 2026 Critical Security Patch Update: 27 CVEs at CVSS 9.0
… 9.0+ need no login; XML DB flaw has a public [-write-up-]{+exploit+} and [-reported exploit;-]{+is being scanned;+} Brotli on KEV"
@@ -7 +7 @@ summary: >
… are the Brotli flaw CVE-2026-111497, which CISA lists as exploited. [-Xint published-]{+A public exploit exists for+} the Database XML DB flaw CVE-2026-127507 [-as Oracle24Shell on 2026-12-16, and Censys notes a third-party exploit on GitHub and-]{+(Oracle24Shell); Datadog saw+} no[-reported-] exploitation as of [-that date.-]{+2026-12-17, but Lupovis logged scans using it.+}
@@ -9 +9 @@ discovered_at: "2026-12-16T04:36:30Z"
updated_at: [-"2026-12-17T04:37:47Z"-]{+"2026-12-19T04:54:54Z"+}
@@ -144,0 +145,4 @@ sources:
  {+- url: "https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/"+}
{+    publisher: "Datadog Security Labs"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
@@ -158,0 +163,3 @@ evidence:
  {+- quote: "As of December 17, 2026, Datadog Security Research has not observed exploitation in the wild, and none has been publicly reported. However, scanning has started."+}
{+    publisher: "Datadog Security Labs"+}
{+    source_url: "https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/"+}
@@ -160 +167 @@ verification: single-source
… Censys notes no reported exploitation of that flaw as of [-2026-12-16."-]{+2026-12-16; Datadog independently reproduced the command execution, saw none as of 2026-12-17 and relays Lupovis for the scanning."+}
@@ -171 +178 @@ actions:
… still need the update, as does 21.x), and until then [-restrict TCP/1521 to-]{+allow only+} trusted clients {+to reach the database host on any port, because the listener can hand connections to XDB on other ports,+} and [-block-]{+remove+} the unused [-HTTP presentation path, because-]{+XDB entry from+} the [-write-up-]{+`DISPATCHERS` parameter, because a public exploit exists+} for CVE-2026-127507[-is public-] and [-a third-party exploit-]{+scanning with it+} has [-been reported."-]{+started."+}
@@ -180,0 +188,8 @@ updates:
  {+- at: "2026-12-19T04:54:54Z"+}
{+    run_id: 2026-12-19T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Datadog Security Research independently reproduced pre-login command execution as the `oracle`+}
{+      operating-system user through the Database XML DB flaw CVE-2026-127507 and saw no exploitation as of+}
{+      2026-12-17, but Lupovis reports scanning with the public exploit has started.+}
{+    fields: [actions, body, evidence, headline, sources, sourcing_note, summary]+}
@@ -190 +205 @@ Oracle's page carries only its standing note that it periodically receives repor
… out compromise by a flaw that runs before authentication ([Censys, [-2026-12-16](https://censys.com/advisory/cve-2026-127507/)).-]{+2026-12-16](https://censys.com/advisory/cve-2026-127507/)); listener logs showing `PRESENTATION=HTTP` or an `XDB` service name from unexpected sources, ORA-07445 core dumps in `qmh_error()` and `found dead shared server` lines indicate attempts ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).+}
@@ -192 +207 @@ Oracle's page carries only its standing note that it periodically receives repor
… Forms and Siebel instances, and take those listeners off untrusted [-networks until patched;-]{+networks;+} Oracle names no per-flaw [-workaround, and Xint-]{+workaround; where patching waits, Datadog+} advises [-restricting TCP/1521 to-]{+allowing only+} trusted clients [-and blocking-]{+to reach+} the [-unused `(PRESENTATION=HTTP)`-]{+database host on any port, since the listener can hand connections to+} XDB [-path where patching waits ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)).-]{+on other ports, and, if nothing uses XDB, removing its entry from `DISPATCHERS` ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).+}
@@ -198,0 +214,6 @@ Xint lists 19.33 or later and 23.26.4 or later as fixed and the December 2026 up

{+## Update — 2026-12-19T04:54:54Z+}

{+Datadog Security Research independently confirmed that CVE-2026-127507 runs commands as the `oracle` … (102 words, whole in the current state above) … update and 23.26.4, and calls pre-19c releases unassessed by Oracle ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).+}

{+As of 2026-12-17 Datadog has not observed exploitation and none has been … (144 words, whole in the current state above) … listener exposure, and the number of vulnerable systems is unknown ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).+}
